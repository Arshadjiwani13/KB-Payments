---
document_id: g16-016
title: EBA — Guidelines on fraud reporting under PSD2 (EBA/GL/2018/05, consolidated with GL/2020/01)
group: G16
group_title: Payments Data Platform, Analytics & Reporting
also_in:
- G10
source: European Banking Authority
regulator: EBA
jurisdiction: EU
doc_type: guideline
tier: 1A
status: in-force
effective_date: '2020-07-01'
licence: public
source_url: https://www.eba.europa.eu/sites/default/files/document_library/Final%20Report%20on%20EBA%20Guidelines%20on%20fraud%20reporting%20-%20Consolidated%20version.pdf
format: pdf
page_count: 141
retrieved: '2026-12-10'
retrieval_status: OK
sha256: a6d5c98045e1389237256a6f39cc7452e8d2fe73cdecdda1ed35d9adeb5e0c4c
converter: pymupdf4llm/2.0
tags:
- eba
- eu
- fraud
- g16
- guideline
- psd2
---

# EBA — Guidelines on fraud reporting under PSD2 (EBA/GL/2018/05, consolidated with GL/2020/01)

> **Publisher:** European Banking Authority · **Jurisdiction:** EU · **Type:** guideline · **Tier:** 1A · **Status:** in-force · **Date:** 2020-07-01  
> **Source:** <https://www.eba.europa.eu/sites/default/files/document_library/Final%20Report%20on%20EBA%20Guidelines%20on%20fraud%20reporting%20-%20Consolidated%20version.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 141 · **Original:** [g16-016-eba-guidelines-on-fraud-reporting-under-psd2-ebagl201805-con.pdf](../originals/g16-016-eba-guidelines-on-fraud-reporting-under-psd2-ebagl201805-con.pdf)  
> Replaces dead EBA SREP link: statistical fraud data templates by instrument, channel, SCA/exemption — model for fraud MI

---

<!-- page 1 -->

EBA/GL/2018/05 (consolidated version)

18 July 2018

# Final Report

Guidelines on fraud reporting under the Payment Services Directive 2 (PSD2)

||Application date|
|---|---|
|O|01.01.2019|
|Amended by:||
|A1EBA/GL/20xx/xx|01.07.2020|

<!-- page 2 -->

# Contents

|**1.** **Executive Summary**|**3**|
|---|---|
|**2.** **Abbreviations**|**4**|
|**3.** **Background and rationale**|**5**|
|**4.** **Guidelines**|**11**|
|**5.** **Accompanying documents**|**44**|
|**5.1 Cost benefit analysis**|**44**|
|**5.2 Feedback on the public consultation and on the opinion of the BSG**|**51**|

<!-- page 3 -->

# 1. Executive Summary

Directive (EU) 2015/2366 on payment services in the internal market (Payment Services Directive 2 – PSD2) entered into force in the European Union (EU) on 12 January 2016 and applies since 13 January 2018. One of the PSD2 requirements applicable to all payment service providers (PSPs) relates to the reporting of fraud data on means of payment. More specifically, Article 96(6) PSD2 states that PSPs must provide ‘statistical data on fraud relating to different means of payment to their competent authorities’ and that the competent authorities (CAs) must, in turn, ‘provide EBA and the ECB with such data in an aggregated form’.

In order to ensure that these high-level provisions are implemented consistently among Member States and that the aggregated data provided to the EBA and the ECB are comparable and reliable, the EBA, in close cooperation with the ECB, is proposing two sets of Guidelines (GL) on the reporting requirements of fraudulent payment transactions. On 2 August 2017, the EBA published a consultation paper (CP) and the consultation period closed on 3 November 2017. The EBA received 48 responses to the CP representing a wide range of market participants, regulated and unregulated. The EBA, in close cooperation with the ECB, has assessed the responses and identified approximately 200 different issues or requests for clarification that respondents had raised.

The EBA agreed with some of these proposals, and their underlying rationale, and has made a number of changes to the GL and related annexes as a result. This includes the requirements in relation to the reporting frequency, which the EBA has changed from a set of data on a quarterly frequency and a more detailed set of data on a yearly frequency to one set of data on a semi-annual frequency. The geographical area, too, has been reduced to the same area for all of the requirements in the GL (with no country-by-country data requirement), and the number of categories of fraudulent transactions to be reported has been reduced from three to two, with fraudulent transactions where the payer is the fraudster now no longer within the scope of the GL. Finally, the fraud types have been aligned across the payment services and instruments. The other requirements proposed in the CP remain unchanged, including the exclusion of account information service providers from the fraud statistics reporting obligations.

The EBA has in addition made particular efforts, together with the ECB, to further align the GL with other similar reporting instruments mentioned by the respondents, in particular with the ECB Regulation on payment statistics (ECB/2013/43) applicable to PSPs within the euro area and the complementary ECB Recommendation on payment statistics (ECB/2013/44) addressed to non-euro area national central banks.

## Next steps

The GL will be translated into the official EU languages and published on the EBA website. The deadline for CAs to report whether they comply with the GL will be two months after the publication of the translations. The GL will apply from 1 January 2019.

<!-- page 4 -->

# 2. Abbreviations

|AISP|Account Information Service Provider|
|---|---|
|ASPSP|Account Servicing Payment Service Provider|
|ATM|Automated Teller Machine|
|CA|Competent Authority|
|BSG|Banking Stakeholder Group|
|CBPII|Card-Based Payment Instruments Issuer|
|CP|Consultation Paper|
|CPMI|Committee on Payments and Market Infrastructures|
|CSC|Common and Secure open standards for Communication|
|EBA|European Banking Authority|
|ECB|European Central Bank|
|EEA|European Economic Area|
|EMD|Electronic Money Directive|
|EMI|Electronic Money Institution|
|ESCB|European System of Central Banks|
|EU|European Union|
|GL|Guidelines|
|MS|Member State(s)|
|PI|Payment Institution|
|PISP|Payment Initiation Service Provider|
|POS|Point Of Sale|
|PSD|Payment Services Directive|
|PSP|Payment Service Provider|
|PSU|Payment Service User|
|RTS|Regulatory Technical Standards|
|SCA|Strong Customer Authentication|

<!-- page 5 -->

# 3. Background and rationale

## 3.1 Background

1. Directive (EU) 2015/2366 on payment services in the internal market (Payment Services Directive 2 – PSD2) entered into force on 12 January 2016 and applies since 13 January 2018. One of the objectives of PSD2 is to ensure the security of electronic payments and ‘to reduce, to the maximum extent possible, the risk of fraud’ (recital 95).

2. More specifically, Article 96(6) PSD2 provides that ‘Member States shall ensure that payment service providers provide, at least on an annual basis, statistical data on fraud relating to different means of payment to their competent authorities (CAs). Those CAs shall provide EBA and the ECB with such data in an aggregated form’.

3. Not all Member States (MS) currently collect fraud data for all payment instruments, and those that do tend to use different definitions of what a fraudulent payment transaction is, different methodologies and/or different data breakdowns. In particular, MS that currently _do_ collect fraud data either do not cover transactions using all payment instruments or transactions made through all types of payment service providers (PSPs) within their jurisdiction, or the data categories and/or level of detail differs.

4. The European System of Central Banks (ESCB), in its function as overseer of payment schemes and instruments, collects fraud data too, but those data are limited to card payments and based on non-legally binding reporting requirements. Additional payment statistics are collected by the ECB, with the assistance of the euro area national central banks, from euro area PSPs and these include data on all means of payments but do not, at the moment, include reporting of data related to fraudulent payment transactions.<sup>1</sup>

5. Against this background, the EBA, in close cooperation with the ECB, has developed two sets of Guidelines (GL) on fraud data reporting requirements. The two GL aim to ensure that the highlevel provisions in Article 96(6) PSD2 are implemented consistently across the MS of the European Union (EU) and the European Economic Area (EEA) and that the aggregated data provided to the EBA and the ECB are comparable and reliable.

6. The first set of GL is addressed to PSPs while the second is addressed to CAs. The first set of GL sets out requirements applicable to all PSPs, with the exception of account information service providers (AISPs)<sup>2</sup> , while the second set of GL sets out requirements on providing data in an aggregate form to the ECB and the EBA that are applicable to CAs.

7. On 2 August 2017, the EBA published a consultation paper (CP) for a three-month consultation period. The EBA received 48 responses to the CP representing a wide range of market participants, including PSPs, merchants and technology service providers.

> 1 See ECB _<u>Regulation of the European Central Bank of 28 November 2013 on payments statistics</u>_ <u>, ECB/2013/43</u>

> 2 PSPs that provide only account information services, but no other payment services, as referred to in Article 33 of PSD2

<!-- page 6 -->

8. The EBA, in close cooperation with the ECB, has reviewed and assessed the responses, and has identified in the process approximately 200 different issues or requests for clarification that respondents had raised. Section 3.2 presents an assessment of the four main concerns that were raised, while the feedback table in section 5.2 provides an exhaustive and comprehensive assessment of _all_ of the comments that the EBA received and any changes that the EBA decided to make to the GL as a result, where applicable. Section 4, in turn, presents the final GL themselves.

## 3.2 Rationale

9. Overall, the respondents supported the EBA developing these GL to provide a consistent approach and a level-playing field for all PSPs across all MS.

10. The main concerns that arose during the consultation and that resulted in the EBA making changes to the GL related to: (1) the objectives and the alignment with other instruments, (2) the categories of fraudulent transactions to be reported, (3) the scope and addressees of the GL and (4) the reporting burden (regarding frequency, application date and detailed data breakdown).

### **Objectives and the alignment with other instruments**

11. The respondents generally agreed with the objectives listed in the CP but stated that it was unclear whether a direct link between these GL and the Regulatory technical standards on strong customer authentication and common and secure open standards for communication (RTS on SCA and CSC) existed or not. Some supported such a link while others did not, putting forward arguments accordingly.

12. The EBA considered these arguments and arrived at the view that the GL are a tool for supervisors to monitor compliance with PSD2 itself and the technical standards and GL that the EBA has developed in support of the directive, including the RTS on SCA and CSC.  Most of the respondents who raised this issue specifically queried whether or not there was a link between the GL and the calculation of the fraud rate for the purpose of the transaction-risk analysis (TRA) exemption under Article 18 of the RTS on SCA and CSC. The EBA clarifies that the GL and the RTS on SCA and CSC are aligned to the extent that the same two categories included in the reporting for the purpose of the EBA GL, namely unauthorised transactions and transactions as a result of the manipulation of the payer, should be used to calculate the fraud rate as explained in paragraph 46 of the EBA Opinion published on 13 June 2018.

13. In addition, a number of respondents queried the link between the EBA GL and the ECB Regulation on payment statistics (ECB/2013/43). On the basis of Article 96(6) PSD2, which refers to both the ECB and the EBA, the objectives of the draft GL included an objective for the ESCB oversight of payment schemes and instruments. In parallel, the ECB is currently reviewing its Regulation and has for that purpose conducted a fact-finding exercise. This review is exploring, inter alia, whether the scope of the Regulation can be extended to include fraud statistics to serve the ESCB’s oversight function. In view of this development, the EBA has concluded that the EBA GL should be primarily a tool for the purpose of supervision and that therefore the data required to be reported should be suitable and necessary for those purposes. As a result, the EBA GL no longer require the reporting of data that are _solely_ relevant for oversight purposes.

<!-- page 7 -->

14. This means that it is envisaged that the regulatory requirements related to fraud reporting consist of two components: (i) the EBA GL, which focus on the reporting of data that are relevant mostly for supervisory purposes, which will become applicable from January 2019 and (ii) an appropriate ESCB regulatory tool to outline oversight-only reporting requirements for fraud data on means of payment (e.g. potentially a revised ECB Regulation on payment statistics).

15. The EBA, in close cooperation with the ECB, has endeavoured to ensure that the methodology, definitions, fraud types and categories that are specified in the EBA GL when requiring reporting of the same payment data are consistent with other reporting instruments (e.g. the ECB Regulation on payment statistics), thus minimising the reporting burden on PSPs.

16. The EBA may wish at a later stage to publish aggregate and anonymised statistical data (i.e. not containing any confidential information).

### **Categories of fraudulent transactions to be reported**

17. Some respondents disagreed with the inclusion of ‘manipulation of the payer’ and ‘payer acting fraudulently’ in addition to ‘unauthorised transactions’ within the total of ‘fraudulent payment transactions’, arguing that these data were unreliable or that such fraud was not within the control of PSPs and therefore should not be reported by them. The EBA considered these arguments and arrived at the view that, while it is important to have a complete and accurate picture of payment fraud, fraud that is completely outside of the control of PSPs should not be included, as it is of limited relevance and interest to the supervisors of PSPs (although it may be relevant for other authorities, including law enforcement). The EBA has therefore concluded that the category ‘payer acting fraudulently’ should be excluded.

18. By contrast, and although the reporting of data under the category of ‘fraud by manipulation of the payer’ may not be completely reliable yet, the EBA is of the view that such fraud cases are caused by a third party manipulating a payer into making a payment and that it is, at least partially, the responsibility of the PSP to identify any such potential case. This is particularly the case with regard to the use of transaction monitoring systems, and in particular TRA. This is of particular concern to the EBA, given that this type of fraud has significantly increased in recent years, suggesting that fraudsters may be shifting to this _modus operandi_ . Therefore PSPs and CAs will need to report data to this category alongside data in the category of unauthorised transactions.

19. In addition, and in line with suggestions from a number of respondents, the two categories mentioned above have been aligned with fraud types and sub-types detailed in Annex 2.

20. Regarding the reporting of fraudulent payment transactions in the context of direct debits, the EBA clarifies that refunds under eight weeks should not be automatically reported, as they do not always indicate fraud cases; such transactions should be reported only if they were subject to fraud and the reporting PSP was aware that this was the case, without implying any legal obligation to ask the payment service user whether this was the case.

### **Scope and addressees**

<!-- page 8 -->

21. A significant number of respondents disagreed with the proposal in the CP not to include registered AISPs. Some respondents suggested that these providers should also be monitoring fraud and that, as new providers, it was important for them to report. However, most respondents agreed that these providers could not report any fraudulent payment transactions data and that including them would therefore require a change in the scope of the GL, which is limited to fraudulent payment transactions.

22. Having assessed these responses, the EBA remains of the view that, for the purpose of these GL, registered AISPs remain excluded from the requirement to report on ‘means of payment’ in accordance with Article 96(6) PSD2. For overall supervisory purposes, statistical data from registered AISPs may be relevant to CAs, independently from this reporting.

23. When developing the CP, the EBA had not specifically considered card-based payment instrument issuers (CBPIIs). Having assessed the responses received and having considered the business models of CBPIIs, the EBA has concluded that CBPIIs, too, should report under the card issuer Data Breakdowns C and E in Annex 2 of the GL.

24. A number of respondents also queried if sub-acquirers or acquirers should report. Again, the EBA has assessed the responses received and has concluded that the acquirer that has the contract with the payment service user is the one required to report the transaction and that transactions should be reported under Data Breakdown D on card acquiring.

25. With regard to the scope of the GL, the draft CP included both gross and net fraud. Many respondents were critical of the inclusion of net fraud. They criticised the definition used as well as questioning the practical implementation and raising methodological issues related to calculating net fraud figures. Many of these respondents also disagreed that the inclusion of net fraud would provide CAs, the EBA and the ECB with the information they sought, namely where the responsibility lay and consequently who had borne the losses. They also suggested it was more a prudential measure than a data reporting one, and therefore not relevant to these GL.

26. The EBA has assessed the strength of the arguments put forward and has arrived at the conclusion that net fraud should be removed from the GLs. Instead, the GLs now require PSPs to report the general value of losses borne by them and by the relevant payment service user. Losses borne are understood as the residual loss that is finally registered in the PSP’s books after any recovery of funds has taken place. This differs from net fraud because the EBA expects one single figure for any given period, unrelated to the payment transactions reported during that period. Since refunds by insurance agencies are not related to fraud prevention for the purposes of PSD2, the final fraud loss figures should not take into account such refunds. The GL require PSPs to report losses that have been recorded in their books due to fraud during the period of reporting, irrespective of the transactions reported during that period. Such losses are independent and separate and should be reported under a separate heading from the rest of the data.

27. The EBA also remains of the view that with the exception of data from branches established in other MS, which should be reported by said branches to the host CA, all other data should be reported by the PSPs to their home CA, including payment transaction data from agents.

<!-- page 9 -->

28. Finally, following the consultation and the responses received, the GL, in line with a request put forward by many respondents, continue to exclude attempted fraud data and make no distinction between consumer and corporate transactions.

### **Reporting burden: frequency of reporting, date of application and level of detail**

29. Many respondents commented on the reporting burden placed on PSPs by the GL, in particular for those PSPs that do not currently report under the ECB Regulation on payment statistics. A number of respondents were of the view that the burden was disproportionate, in terms of both the frequency of reporting and the level of detail required. This led a large number of respondents to argue that it would be particularly challenging to have such reporting up and running from H2 2018 as proposed in the CP.

#### **Frequency**

30. Many respondents were critical of quarterly reporting, for example because of the administrative burden of reporting so frequently. These respondents suggested semi-annual or annual reporting instead. A number of respondents also disagreed with reporting different data in terms of granularity depending on the frequency of the reporting and were of the view that reporting the same data at all times would be preferable.

31. The EBA assessed these views and agreed with a number of respondents who suggested reporting the same detailed data, rather than different sets of data with different frequencies, and decided to require that such data be reported on a semi-annual basis. The EBA considers this to be an appropriate compromise, limiting the burden for PSPs and CAs on the one hand and taking into account the need for the EBA and the ECB to have access to relatively timely data on the other.

32. The GL foresee an exception to this rule for the small Payment Institutions (PIs) and Electronic money Institutions (EMIs) that, under the national transposition of Article 32 PSD2 and Article 9 of the Electronic money Directive (EMD), would be able to benefit from an exemption. These PSPs would need to report only annually with a half-yearly breakdown. This has led to changes to GL 3.1, 3.2 and 7 in the set of GL addressed to PSPs. CAs have to provide data to the ECB and the EBA within six months after the end of the reporting period, irrespective of whether that period is semiannual (for most PSPs) or annual (for small PIs and EMIs). The GL do not specify the timeline for PSPs to provide data to CAs, given that CAs use different methodologies and timelines in their existing payment statistics collection.

#### **Date of application**

33. Related to the above, many respondents also suggested that collecting and reporting the required data would not be possible immediately after the date of application of the GL and argued that they needed to adapt their systems, noting the delay in publishing the GL themselves.

34. The EBA considers these arguments to be valid and has therefore agreed to postpone the first reporting period. Given the changes expected from market participants (and in particular from those that are not yet collecting payment data under the ECB Regulation on payment statistics), the detailed data breakdowns and the implementation work required, the EBA has decided to

<!-- page 10 -->

change the GL so that they now require the data collection to start in January 2019, with the exception of the data breakdown on exemptions used when SCA was not applied, for which data collection will start only from the date of application of the RTS on SCA and CSC on 14 September 2019. The EBA clarifies that fraudulent transactions should be assigned to a specific exemption and thus reported under one exemption only, even though in theory more than one exemption could have been applicable. This means that the sum of the data reported under non-SCA exemption fields should equal the total provided separately under non-SCA field.

35. This means that the first reporting period will be H1 2019 for CAs to report data on to the ECB and the EBA by the end of 2019. This will ensure that consistent and comparable data are collected ahead of the date of application of the RTS on SCA and CSC for CAs and will enable the EBA to compare the evolution of fraud across payment services and instruments. This has led to a change in the date of application in paragraph 14 of the GL under the heading ‘Date of application’ (page 16 of this document).

36. The obligation under Article 96(6) PSD2 applies from the time PSD2 is transposed in any given MS. This means that, for the period between 13 January 2018 (or the date of application of the national legislation transposing PSD2 if this is later) and 31 December 2018, PSPs will not be required to report the data foreseen under the EBA GL.

#### **Level of detail**

37. A number of respondents had queries about the geographical breakdown and expressed confusion because there did not seem to be a full alignment with the ECB Regulation on payment statistics. A large number of respondents also disagreed with the need for country-level data for a large number of the data breakdowns proposed in the CP. The EBA has assessed the concerns raised and has decided to simplify the geographical reporting.

38. Given that the aim of these GL is to provide a tool mostly for supervisors and regulators, the EBA concluded that there was no strong need for the GL to include country-by-country data. Instead, the revised EBA GL require a geographical breakdown only between domestic, cross-border within the EEA and cross-border outside of the EEA.

- 39.Furthermore, the EBA has assessed the responses commenting that the level of data proposed in the CP was overly burdensome and has arrived at the view that the GL should be changed so as no longer to include breakdowns under ‘non-electronic transactions’.

- 40.The updated GL have also simplified the reporting of data breakdowns for money remittance and PISPs and have as a result amended Data breakdowns G and H respectively. Finally, the EBA has deleted the data breakdown on ‘reason for applying SCA’ while adding the category ‘card details theft’ for card payments. Other changes are highlighted in the feedback table under Section 5.2 (Pages 54 to 134).

<!-- page 11 -->

# 4. Guidelines

<!-- page 12 -->

EBA/GL/2018/05 (consolidated version)

18 July 2018

# Guidelines

on reporting requirements for fraud data under Article 96(6) PSD2

<!-- page 13 -->

####  **O**

# 1. Compliance and reporting obligations

## Status of these Guidelines

1. This document contains Guidelines issued pursuant to Article 16 of Regulation (EU) No 1093/2010<sup>3</sup> . In accordance with Article 16(3) of Regulation (EU) No 1093/2010, competent authorities and financial institutions must make every effort to comply with the Guidelines.

2. Guidelines set out the EBA’s view of appropriate supervisory practices within the European System of Financial Supervision or of how Union law should be applied in a particular area. Competent authorities as defined in Article 4(2) of Regulation (EU) No 1093/2010 to whom Guidelines apply should comply by incorporating them into their practices as appropriate (e.g. by amending their legal framework or their supervisory processes), including where Guidelines are directed primarily at institutions.

## Reporting requirements

3. According to Article 16(3) of Regulation (EU) No 1093/2010, competent authorities must notify the EBA that they comply or intend to comply with these Guidelines or otherwise give reasons for non-compliance, by ([dd.mm.yyyy]). In the absence of any notification by this deadline, competent authorities will be considered by the EBA to be non-compliant. Notifications should be sent by submitting the form available on the EBA website to compliance@eba.europa.eu with the reference ‘EBA/GL/2018/05’. Notifications should be submitted by persons with appropriate authority to report compliance on behalf of their competent authorities.  Any change in the status of compliance must also be reported to the EBA.

4. Notifications will be published on the EBA website, in line with Article 16(3).

> 3 Regulation (EU) No 1093/2010 of the European Parliament and of the Council of 24 November 2010 establishing a European Supervisory Authority (European Banking Authority), amending Decision No 716/2009/EC and repealing Commission Decision 2009/78/EC, (OJ L 331, 15.12.2010, p.12).

<!-- page 14 -->

# 2. Subject matter, scope and definitions

## Subject matter

5. These Guidelines provide detail on statistical data on fraud related to different means of payment that payment service providers have to report to their competent authorities, as well as on the aggregated data that the competent authorities have to share with the EBA and the ECB, in accordance with Article 96(6) of Directive (EU) 2015/2366 (PSD2).

## Scope of application

6. These Guidelines apply in relation to the reporting by payment service providers to competent authorities of statistical data on fraud for payment transactions that have been initiated and executed (including acquired where applicable), including the acquiring of payment transactions for card payments, identified by reference to: (a) fraudulent payment transactions data over a defined period of time and (b) payment transactions over the same defined period.

7. Data reported under the credit transfers breakdown should include credit transfers performed via automated teller machines with a credit transfer function. Credit transfers used to settle outstanding balances of transactions using cards with a credit or delayed debit function should also be included.

8. Data reported under the direct debit breakdown should include direct debits used to settle outstanding balances of transactions using cards with a credit or delayed debit function.

9. Data reported under the card payments breakdowns should include data on all payment transactions by means of payment cards (electronic and non-electronic). Payments with cards with an e-money function only (e.g. prepaid cards) should not be included in card payments but be reported as e-money.

10. These Guidelines also set out how competent authorities should aggregate the data mentioned in paragraph 6 that shall be provided to the ECB and the EBA in accordance with Article 96(6) PSD2.

11. The Guidelines are subject to the principle of proportionality, which means that all payment service providers within the scope of the Guidelines are required to be compliant with each Guideline, but the precise requirements, including on frequency of reporting, may differ between payment service providers, depending on the payment instrument used, the type of services provided or the size of the payment service provider.

<!-- page 15 -->

## Addressees

12. These Guidelines are addressed to:

   - payment service providers as defined in Article 4(11) of Directive (EU) 2015/2366 (PSD2) and as referred to in the definition of ‘financial institutions’ in Article 4(1) of Regulation (EU) No 1093/2010, except account information service providers, and to

   - competent authorities as defined in point (i) of Article 4(2) of Regulation (EU) No 1093/2010.

## Definitions

13. Unless otherwise specified, terms used and defined in Regulation (EU) 2015/751 of the European Parliament and of the Council of 29 April 2015 on interchange fees for card-based payment transactions, in Regulation (EU) No 260/2012 of the European Parliament and of the Council establishing technical and business requirements for credit transfers and direct debit in euro, in Directive (EU) 2015/2366 of 25 November 2015 on payment services in the internal market and in Directive 2009/110/EC of the European Parliament and of the Council on the taking up, pursuit and prudential supervision of the business of electronic money institutions have the same meaning in these Guidelines.

## Date of application

14. These Guidelines apply from 1 January 2019, with the exception of the reporting of data related to the exemptions to the requirement to use strong customer authentication provided for in Commission Delegated Regulation (EU) 2018/389 supplementing Directive (EU) 2015/2366 of the European Parliament and of the Council with regard to regulatory technical standards for strong customer authentication and common and secure open standards of communication, which will be applicable from 14 September 2019. ►A1 The data relating to these exemptions are detailed in Annex 2 in Data Breakdowns A (1.3.1.2.4 to 1.3.1.2.9 and 1.3.2.2.4 to 1.3.2.2.8), C (3.2.1.3.4 to 3.2.1.3.10 and 3.2.2.3.4 to 3.2.2.3.8), D (4.2.1.3.4 to 4.2.1.3.8 and 4.2.2.3.4 to  4.2.2.3.7) and F (6.1.2.4 to 6.1.2.11 and 6.2.2.4 to 6.2.2.8).

<!-- page 16 -->

# 3.1 Guidelines on fraud data reporting applicable to Payment Service Providers

## Guideline 1: Payment transactions and fraudulent payment transactions

- 1.1. For the purposes of reporting statistical data on fraud in accordance with these Guidelines, the payment service provider should report for each reporting period:

   - a. unauthorised payment transactions made, including as a result of the loss, theft or misappropriation of sensitive payment data or a payment instrument, whether detectable or not to the payer prior to a payment and whether or not caused by gross negligence of the payer or executed in the absence of consent by the payer (‘unauthorised payment transactions’); and

   - b. payment transactions made as a result of the payer being manipulated by the fraudster to issue a payment order, or to give the instruction to do so to the payment service provider, in good-faith, to a payment account it believes belongs to a legitimate payee (‘manipulation of the payer’).

- 1.2. For the purposes of Guideline 1.1, the payment service provider (including the payment instrument issuer where applicable) should report only payment transactions that have been initiated and executed (including acquired where applicable). The payment service provider should not report data on payment transactions that, however linked to any of the circumstances referred to in Guideline 1.1, have not been executed and have not resulted in a transfer of funds in accordance with PSD2 provisions.

- 1.3. In the case of money remittance services where funds were transferred from a payer’s payment service provider to a payer’s money remitter payment service provider (as part of a money remittance payment transaction), it is the payer’s payment service provider, rather than the money remitter payment service provider, who should report the payment transactions from the payer’s payment service provider to the money remitter. Such transactions should not be reported by the payment service provider of the beneficiary of the money remittance payment transaction.

- 1.4. Transactions and fraudulent transactions where funds have been transferred by a money remitter payment service provider from its accounts to a beneficiary account, including through arrangements offsetting the value of multiple transactions (netting arrangements), should be reported by the money remitter payment service provider in accordance with Data Breakdown G in Annex 2.

<!-- page 17 -->

- 1.5. Transactions and fraudulent transactions where e-money has been transferred by an e- money provider to a beneficiary account, including where the payer's payment service provider is identical to the payee's payment service provider, should be reported by the e- money provider in accordance with Data Breakdown F in Annex 2. Where the payment service providers are different, payment is only reported by the payer’s payment service provider to avoid double counting.

- 1.6. Payment service providers should report all payment transactions and fraudulent payment transactions in accordance with the following:

   - a. ‘Total fraudulent payment transactions’ refer to all transactions mentioned in Guideline 1.1, regardless of whether the amount of the fraudulent payment transaction has been recovered.

   - b. ‘Losses due to fraud per liability bearer‘ refers to the losses by the reporting payment service provider, its payment service user or others, reflecting the actual impact of fraud on a cash flow basis. Since the registering of financial losses borne may be disassociated time-wise from the actual fraudulent transactions and in order to avoid revisions of reported data purely due to this immanent time lag, the final fraud losses should be reported in the period when they are recorded in the payment service provider’s books. The final fraud loss figures should not take into account refunds by insurance agencies because they are not related to fraud prevention for the purposes of PSD2.

   - c. ‘Modification of a payment order by the fraudster’ is a type of unauthorised transaction as defined in Guideline 1.1(a) and refers to a situation where the fraudster intercepts and modifies a legitimate payment order at some point during the electronic communication between the payer’s device and the payment service provider (for instance through malware or attacks allowing attackers to eavesdrop on the communication between two legitimately communicating hosts (man-in-the middle attacks)) or modifies the payment instruction in the payment service provider’s system before the payment order is cleared and settled.

   - d. ‘Issuance of a payment order by the fraudster’ is a type of unauthorised transaction as defined in Guideline 1.1(a) and refers to a situation where a fake payment order is issued by the fraudster after having obtained the payer/payee's sensitive payment data through fraudulent means.

## Guideline 2: General data requirements

- 2.1. The payment service provider should report statistical information on:

   - a. total payment transactions in line with the different breakdowns in Annex 2 and in accordance with Guideline 1; and

<!-- page 18 -->

- b. total fraudulent payment transactions in line with the different breakdowns in Annex 2 and as defined in Guideline 1.6(a).

- 2.2. The payment service provider should report the statistical information specified in Guideline 2.1 in terms of both volume (i.e. number of transactions or fraudulent transactions) and value (i.e. amount of transactions or fraudulent transactions). They should report volumes and values in actual units, with two decimals for values.

- 2.3. A payment service provider authorised, or a branch established, in a Member State of the euro area should report the values in euro currency, whereas a payment service provider authorised, or a branch established, in a Member State not participating in the euro area should report in the currency of that Member State. The reporting payment service providers should convert data for values of transactions or fraudulent transactions denominated in a currency other than the euro currency or the relevant Member State’s official currency into the currency they should report in, using the relevant exchange rates applied to these transactions or the average ECB reference exchange rate for the applicable reporting period.

- 2.4. The payment service provider should report only payment transactions that have been executed, including those transactions that have been initiated by a payment initiation service provider. Prevented fraudulent transactions that are blocked before they are executed due to suspicion of fraud should not be included.

- 2.5. The payment service provider should report the statistical information with a breakdown in accordance with the breakdowns specified in Guideline 7 and compiled in Annex 2.

- 2.6. The payment service provider should identify the applicable data breakdown(s), depending on the payment service(s) and payment instrument(s) provided, and submit the applicable data to the competent authority.

- 2.7. The payment service provider should ensure that all data reported to the competent authority can be cross-referenced in accordance with Annex 2.

- 2.8. The payment service provider should allocate each transaction to only one sub-category for each row of each data breakdown.

- 2.9. In the case of a series of payment transactions being executed, or fraudulent payment transactions being executed, the payment service provider should consider each payment transaction or fraudulent payment transaction in the series to count as one.

- 2.10. The payment service provider can report zero (‘0’) where there were no transactions or fraudulent transactions taking place for a particular indicator in the reporting period established. Where the payment service provider cannot report data for a specific breakdown because that particular data breakdown is not applicable to that PSP, the data should be reported as ‘NA’.

- 2.11. For the purpose of avoiding double-counting, the payer’s payment service provider should submit data in its issuing (or initiating) capacity. As an exception, data for card payments should be reported both by the payer’s payment service provider and by the payee’s

<!-- page 19 -->

payment service provider acquiring the payment transaction. The two perspectives should be reported separately, with different breakdowns as detailed in Annex 2. In the event that there is more than one acquiring payment service provider involved, the provider that has the contractual relationship with the payee should report. In addition, for direct debits, transactions must be reported by the payee’s payment service provider only, given that these transactions are initiated by the payee.

- 2.12. In order to avoid double counting when calculating the total transactions and fraudulent transactions across all payment instruments, the payment service provider that executes credit transfers initiated by a payment initiation service provider should indicate the breakdown for the volume and value of the total transactions and fraudulent payment transactions that have been initiated via a payment initiation service provider when reporting under Data Breakdown A.

## Guideline 3: Frequency, reporting timelines and reporting period

- 3.1. The payment service provider should report data every six months based on the applicable data breakdown(s) in Annex 2.

- 3.2. The payment service provider that benefit from an exemption under Article 32 PSD2 and e- money institutions that benefit from the exemption under Article 9 Directive 2009/110/EC on the taking up, pursuit and prudential supervision of the business of electronic money institutions should only report the set of data requested under the applicable form(s) in Annex 2 on an annual basis with data broken down in two periods of six months.

- 3.3. The payment service provider should submit their data within the timelines set by the respective competent authorities.

## Guideline 4: Geographical breakdown

- 4.1 The payment service provider should report data for transactions that are domestic, cross border within the European Economic Area (EEA), and cross-border outside the EEA.

- 4.2 For non-card based payment transactions, and remote card based payment transactions, ‘domestic payment transactions’ refer to payment transactions initiated by a payer, or by or through a payee, where the payer’s payment service provider and the payee’s payment service provider are located in the same Member State.

- 4.3 For non-remote card-based payment transactions, ‘domestic payment transactions’ refer to payment transactions where the payer’s payment service provider (issuer), the payee’s payment service provider (acquirer) and the point of sale (POS) or automated teller machine (ATM) used are located in the same Member State.

- 4.4 For EEA branches, domestic payment transactions refer to the payment transactions where both the payer’s and the payee’s payment service providers are in the host Member State where the branch is established.

<!-- page 20 -->

- 4.5 For non-card based payment transactions and remote card based payment transactions, ‘crossborder payment transaction within the EEA’ refers to a payment transaction initiated by a payer, or by or through a payee, where the payer’s payment service provider and the payee’s payment service provider are located in different Member States.

- 4.6 For non-remote card-based payment transactions, ‘cross-border payment transactions within the EEA’ refer to payment transactions where the payer’s payment service provider (issuer) and the payee’s payment service provider (acquirer) are in different member states or the payer’s payment service provider (issuer) is  located in a Member State different from that of the POS or ATM.

- 4.7 ‘Cross-border payment transactions outside the EEA’ refer to payment transactions initiated by a payer, or by or through a payee, where either the payer’s or the payee’s payment service provider is located outside the EEA while the other is located within the EEA.

- 4.8 A payment service provider offering payment initiation services should report the executed payment transactions it initiated and the executed fraudulent transactions it initiated in accordance with the following:

a. ‘Domestic payment transactions’ refer to payment transactions, where the payment initiation service provider and the account servicing payment service provider are located in the same Member State;

b. ‘Cross-border payment transactions within the EEA’ refer to payment transactions, where the payment initiation service provider and the account servicing payment service provider are located in different Member States;

c. ‘Cross-border payment transactions outside the EEA’ refer to payment transactions, where the payment initiation service provider is within the EEA and the account servicing payment service provider is located outside the EEA.

## Guideline 5: Reporting to the competent authority

- 5.1. The payment service provider shall report to the competent authority of the home Member State.

- 5.2. The payment service provider should record data from all its agents, providing payment services in the EEA and aggregate these data with the rest of the data before reporting to the home competent authority. When doing so, the location of the agent is irrelevant for determining the geographical perspective.

- 5.3. Within the framework of the monitoring and reporting set out in Article 29(2) PSD2 and in Article 40 of Directive 2013/36/EU of the European Parliament and of the Council on access to the activity of credit institutions and the prudential supervision of credit institutions and investment firms, an established branch of an EEA’s payment service provider should report to the competent authority of the host Member State where it is established, separately from the reporting data of the payment service provider in the home Member State.

<!-- page 21 -->

- 5.4. When reporting data to the corresponding competent authority, a payment service provider should mention the identification details mentioned in Annex 1.

## Guideline 6: Recording/reference dates

- 6.1 The date to be considered by payment service providers for recording payment transactions and fraudulent payment transactions for the purpose of this statistical reporting is the day the transaction has been executed in accordance with PSD2. In the case of a series of transactions, the date recorded should be the date when each individual payment transaction was executed.

- 6.2 The payment service provider should report all fraudulent payment transactions from the time fraud has been detected, such as through a customer complaint or other means, regardless of whether or not the case related to the fraudulent payment transaction has been closed by the time the data are reported.

- 6.3 The payment service provider should report all adjustments to the data referring to any past reporting period at least up to one year old during the next reporting window after the information necessitating the adjustments is discovered. It should indicate that the data reported are revised figures applicable to the past period and should report this revision according to the methodology established by the relevant competent authority.

## Guideline 7: Data breakdown

- 7.1 For e-money payment transactions as defined in Directive 2009/110/EC, the payment service provider should provide data in accordance with Data Breakdown F in Annex 2.

- 7.2 When providing data on e-money transactions, the payment service provider should include e-money payment transactions

   - a. where the payer’s PSP is identical to the payee’s PSP, or

   - b. where a card with an e-money functionality is used.

- 7.3 The payment service provider for the purpose of e-money payment transactions should report data on volumes and values of all payment transactions, as well as volumes and values of fraudulent payment transactions, with the following breakdowns:

   - a. geographical perspective,

   - b. payment channel,

   - c. authentication method,

   - d. reason for not applying strong customer authentication (referring to the exemptions to strong customer authentication detailed in chapter 3 of the Regulatory technical standards on strong customer authentication and common and secure communication, Commission Delegated Regulation (EU) 2018/389►A1,

<!-- page 22 -->

or to either of the categories “Merchant initiated transactions” and “Other”, where applicable), and

   - e. fraud types.

- 7.4 For money remittance services, the payment service provider should provide data in accordance with Data Breakdown G in Annex 2 and as specified in Guideline 1.3. The payment service provider offering these services should report data on volumes and values of all payment transactions and fraudulent payment transactions in Guideline 2.1 with the geographical perspective.

- 7.5 When providing provides payment initiation services, the payment service provider should provide data in accordance with Data Breakdown H in Annex 2. The payment service provider should report the executed payment transactions it initiated and the executed fraudulent transactions it initiated, both by volume and value.

- 7.6 For those payment transactions that qualify for Data Breakdown H in Annex 2, the payment service provider offering payment initiation services should record and report data on volumes and values with the following breakdowns:

   - a. geographical perspective,

   - b. payment instrument,

   - c. payment channel, and

   - d. authentication method.

- 7.7 A payment service provider that does not manage the account of the payment service user but issues and executes card-based payments (a card-based payment instrument issuer) should provide data on volumes and values, in accordance with Data Breakdown C and/or E in Annex 2. When such data are provided, the account service payment service provider should ensure that no double-reporting of such transactions occur.

- 7.8 The payment service provider offering credit transfer and card based payment services should provide data in accordance with Data Breakdowns A, C and/or D in Annex 2, depending on the payment instrument used for a given payment transaction and on the role of the payment service provider. The data include:

   - a. geographical perspective,

   - b. payment channel,

   - c. authentication method,

   - d. reason for not applying strong customer authentication (referring to exemptions to strong customer authentication detailed in chapter 3 of the RTS on SCA and CSC, ►A1 or to either of the categories “Merchant initiated transactions” and “Other”, where applicable),

<!-- page 23 -->

- e. fraud types,

   - f. card function for Data Breakdowns C and D, and

   - g. payment transactions initiated via a payment initiation service provider for Data Breakdown A.

- 7.9 The payment service provider should provide data in accordance with Data Breakdown A in Annex 2 for all payment transactions and fraudulent payment transactions executed using credit transfers.

- 7.10 The payment service provider should provide data in accordance with Data Breakdown B in Annex 2 for all payment transactions and fraudulent payment transactions executed using direct debits. The data include:

   - a. geographical perspective,

   - b. channel used for the consent to be given, and

   - c. fraud types.

- 7.11 The payment service provider should provide data in accordance with Data Breakdown C in Annex 2 for all payment transactions and fraudulent payment transactions on the issuer side where a payment card was used and the payment service provider was the payer’s payment service provider.

- 7.12 The payment service provider should provide data in accordance with Data Breakdown D in Annex 2 for all payment transactions and fraudulent payment transactions on the acquiring side where a payment card was used and the payment service provider is the payee’s payment service provider.

- 7.13 The payment service provider providing data in accordance with Data Breakdowns A to F in Annex 2 should report all losses due to fraud per liability bearer during the reporting period.

- 7.14 The payment service provider reporting card payment transactions in accordance with Data Breakdowns C and D in Annex 2 should exclude cash withdrawals and cash deposits.

- 7.15 The payment service provider (issuer) should provide data in accordance with Data Breakdown E in Annex 2 for all cash withdrawals and fraudulent cash withdrawals **►A1** at ATMs (including via apps), at bank counters and through retailers (‘cash back’) using a card.

<!-- page 24 -->

# 3.2 Guidelines on aggregate fraud data reporting  by competent authorities to the EBA and the ECB

## Guideline 1: Payment transactions and fraudulent payment transactions

- 1.1. For the purposes of reporting statistical data on fraud to the EBA and the ECB in accordance with these Guidelines and with Article 96(6) PSD2, the competent authority should report for each reporting period:

   - a. unauthorised payment transactions made, including as a result of the loss, theft or misappropriation of sensitive payment data or a payment instrument, whether detectable or not to the payer prior to a payment and whether or not caused by gross negligence of the payer or executed in the absence of consent by the payer (‘unauthorised payment transaction’); and

   - b. payment transactions made as a result of the payer being manipulated by the fraudster to issue a payment order, or to give the instruction to do so to the payment service provider, in good-faith, to a payment account it believes belongs to a legitimate payee (‘manipulation of the payer’).

- 1.2. For the purposes of Guideline 1.1, the competent authority should report only payment transactions that have been initiated and executed (including acquired where applicable) by payment service providers (including card based payment instrument issuers where applicable). The competent authority should not report data on payment transactions that, however linked to any of the circumstances referred to in Guideline 1.1, have not been executed and have not resulted in a transfer of funds in accordance with PSD2 provisions.

- 1.3. The competent authority should report all payment transactions and fraudulent payment transactions in accordance with the following:

   - a. For non-card based payment transactions and remote card based payment transactions, ‘domestic payment transactions’ refer to payment transactions initiated by a payer, or by or through a payee, where the payer’s payment service provider and the payee’s payment service provider are located in the same Member State,

   - b. For EEA branches, domestic payment transactions refer to the payment transactions where both the payer’s and the payee’s payment service providers are in the host Member State where the branch is established.

<!-- page 25 -->

- c. For non-card based payment transactions and remote card based payment transactions, ‘cross-border payment transactions within the EEA’ refer to payment transactions initiated by a payer, or by or through a payee, where the payer’s payment service provider and the payee’s payment service provider are located in different Member States.

   - d. For non-remote card-based payment transactions, ‘domestic payment transactions’ refer to payment transactions where the payer’s payment service provider (issuer), the payee’s payment service provider (acquirer) and the POS or ATM used are located in the same Member State. If the payer’s payment service provider and the payee’s payment service provider are in different Member States or the payer’s payment service provider (issuer) is located in a Member State different from that of the POS or ATM, the transaction is a ‘cross-border payment transaction within the EEA’.

   - e. ‘Cross-border payment transactions outside the EEA’ refer to payment transactions initiated by a payer, or by or through a payee, where either the payer’s or the payee’s payment service provider is located outside the EEA while the other is located within the EEA.

   - f. ‘Total fraudulent payment transactions’ refer to all the transactions mentioned in Guideline 1.1, regardless of whether the amount of the fraudulent payment transaction has been recovered.

   - g. ‘Modification of a payment order by the fraudster’ is a type of unauthorised transaction as defined in Guideline 1.1(a) and refers to a situation where the fraudster intercepts and modifies a legitimate payment order at some point during the electronic communication between the payer’s device and the payment service provider (for instance through malware or man-in-the middle attacks) or modifies the payment instruction in the payment service provider’s system before the payment order is cleared and settled.

   - h. ‘Issuance of a payment order by the fraudster’ is a type of unauthorised transaction as defined in Guideline 1.1(a) and refers to a situation where a fake payment order is issued by the fraudster after having obtained the payer’s/payee's sensitive payment data through fraudulent means.

- 1.4. Competent authorities should report data from payment service providers offering payment initiation services in accordance with the following:

a. ‘Domestic payment transactions’ refer to payment transactions, where the payment initiation service provider and the account servicing payment service provider are located in the same Member State.

- b. ‘Cross-border payment transactions within the EEA’ refer to payment transactions, where the payment initiation service provider and the account servicing payment service provider are located in different Member States.

<!-- page 26 -->

c. ‘Cross-border payment transactions outside the EEA’ refer to payment transactions, where the payment initiation service provider is located within the EEA and the account servicing payment service provider is located outside the EEA.

## Guideline 2: Data collection and aggregation

- 2.1. The competent authority should report statistical information on:

- a. total payment transactions in line with the different breakdowns in Annex 2 and in accordance with Guideline 1.2; and

- b. total fraudulent payment transactions in line with the different breakdowns in Annex 2 and as defined under Guideline 1.3(f).

- 2.2. The competent authority should report the statistical information in Guideline 2.1 both in volume (i.e. number of transactions or fraudulent transactions) and value (i.e. amount of transactions or fraudulent transactions). It should report volumes and values in actual units, with two decimals for values.

- 2.3. The competent authority should report the values in euro currency. It should convert data for values of transactions or fraudulent transactions denominated in a currency other than the euro, using the relevant exchange rates applied to these transactions or the average ECB reference exchange rate for the applicable reporting period.

- 2.4. The competent authority can report zero (‘0’) where there were no transactions or fraudulent transactions taking place for a particular indicator in the reporting period established.

- 2.5. The competent authority should aggregate the data collected within its Member State from the addressees of this Guidelines by summing the figures reported for each individual payment service provider in line with the data breakdowns in Annex 2.

- 2.6. The competent authority should define the secure communication procedures and the format for the reporting of the data by payment service providers. The competent authority should also ensure that an appropriate deadline is given to payment service providers to ensure the quality of the data and to account for the potential delay in reporting fraudulent payment transactions.

- 2.7. The competent authority should ensure that the data reported under these Guidelines can be cross-referenced and used by the EBA and the ECB in accordance with the data breakdowns in Annex 2.

## Guideline 3: Practical data reporting

- 3.1. The competent authority should report the volumes and values of payment transactions and fraudulent payment transactions in line with Guidelines 2.1 and 2.2. To avoid double counting, data should not be aggregated across the different data breakdowns in Annex 2.

<!-- page 27 -->

- 3.2. The competent authority should report adjustments to data on any payment transaction and fraudulent payment transaction reported in any past reporting period during the next reporting window after the information necessitating the adjustments is obtained from given payment service provider(s) and up to 13 months after the transaction was executed (and/or acquired) to enable the payment service user to exercise its right to notify the payment service provider no later than 13 months after the transaction was executed in accordance with Article 71 PSD2.

- 3.3. The competent authority should at all times ensure the confidentiality and integrity of the information stored and exchanged and the proper identification when submitting data to the ECB and the EBA.

- 3.4. The competent authority should send the aggregated data to the ECB and the EBA within six months from the day after the end of the reporting period.

- 3.5. The competent authority should agree with the ECB and the EBA the secure communication procedures and the specific format in which the competent authority should report the data.

## Guideline 4: Cooperation among competent authorities

- 4.1. Where there is more than one competent authority in a Member State under PSD2, the competent authorities should co-ordinate the data collection to ensure that only one set of data is reported for that Member State to the ECB and the EBA.

- 4.2. Upon request by the competent authority in a home Member State, the competent authority in a host Member State should make available information and data that established branches have reported to them.

<!-- page 28 -->

# Annex 1 – General data to be provided by all reporting payment service <u>providers</u>

General identification data on the reporting payment service provider

**Name:** full name of the payment service provider subject to the data reporting procedure as it appears in the applicable national register for credit institutions, payment institutions or electronic money institutions.

**Unique identification number:** the relevant unique identification number used in each Member State to identify the payment service provider, where applicable.

**Authorisation number:** home Member State authorisation number, where applicable.

**Country of authorisation:** home Member State where the licence has been issued.

**Contact person:** name and surname of the person responsible for reporting the data or, if a third party provider reports on behalf of the payment service provider, name and surname of the person in charge of the data management department or similar area, at the level of the payment service provider.

**Contact e-mail:** email address to which any requests for further clarification should be addressed, if needed. It can be either a personal or a corporate e-mail address.

**Contact telephone:** telephone number through which any requests for further clarification should be addressed, if needed. It can be either a personal or a corporate phone number.

## Data breakdown

All data reported by PSPs using the different breakdowns in Annex 2 should follow the geographical breakdown defined below and should provide both number of transactions _(Actual units, total for the period)_ and value of transactions _(EUR/local currency actual units, total for the period)_ .

||Value and volume|
|---|---|
|Area|Domestic;|
||Cross-border_within the EEA; and_|
||Cross-border_outside the EEA_|

<!-- page 29 -->

# Annex 2 – Data reporting requirements for payment service <u>providers</u>

## A- Data breakdown for credit transfers

||**Item**|**Payment**<br>**transactions**|**Fraudulent**<br>**payment**<br>**transactions**|
|---|---|---|---|
|**1**|**Credit transfers**|**X**|**X**|
|**1.1**|Of which initiated by payment initiation service providers|X|X|
|**1.2**|Of which initiated non-electronically|X|X|
|**1.3**|Of which Initiated electronically|X|X|
|**1.3.1**|Of which initiated via remote payment channel|X|X|
|**1.3.1.1**|**Of which authenticated via strong customer authentication**|X|X|
||_of which fraudulent credit transfers by fraud types:_|||
|**1.3.1.1.1**|Issuance of a payment order by the fraudster||X|
|**1.3.1.1.2**|Modification of a payment order by the fraudster||X|
|**1.3.1.1.3**|Manipulation of the payer by the fraudster to issue a payment order||X|
|**1.3.1.2**|**Of which authenticated via non-strong customer authentication**|X|X|
||_of which fraudulent credit transfers by fraud types:_|||
|**1.3.1.2.1**|Issuance of a payment order by the fraudster||X|
|**1.3.1.2.2**|Modification of a payment order by the fraudster||X|
|**1.3.1.2.3**|Manipulation of the payer by the fraudster to issue a payment order||X|
||_of which broken down by reason for authentication via non-strong customer authentication_|||
|**1.3.1.2.4**|Low value (Art.16 RTS)|X|X|
|**1.3.1.2.5**|Payment to self (Art.15 RTS)|X|X|

<!-- page 30 -->

|**1.3.1.2.6**|Trusted beneficiary (Art.13 RTS)|X|X|
|---|---|---|---|
|**1.3.1.2.7**|Recurring transaction (Art.14 RTS)|X|X|
|**1.3.1.2.8**|Use of secure corporate payment processes or protocols (Art. 17 RTS)|X|X|
|**1.3.1.2.9**|Transaction risk analysis (Art.18 RTS)|X|X|
|**1.3.2**<br>|Of which initiated via non-remotepayment channel|X|X|
|**1.3.2.1**|**Of which authenticated via strong customer authentication**|X|X|
||_of which fraudulent credit transfers by fraud types:_|||
|**1.3.2.1.1**|Issuance of a payment order by the fraudster||X|
|**1.3.2.1.2**|Modification of a payment order by the fraudster||X|
|**1.3.2.1.3**|Manipulation of the payer by the fraudster to issue a payment order||X|
|**1.3.2.2**|**Of which authenticated via non-strong customer authentication**|X|X|
||_of which fraudulent credit transfers by fraud types:_|||
|**1.3.2.2.1**|Issuance of a payment order by the fraudster||X|
|**1.3.2.2.2**|Modification of a payment order by the fraudster||X|
|**1.3.2.2.3**|Manipulation of the payer by the fraudster to issue a payment order||X|
||_of which broken down by reason for non-strong customer authentication_|||
|**1.3.2.2.4**|Payment to self (Art.15 RTS)|X|X|
|**1.3.2.2.5**|Trusted beneficiary (Art.13 RTS)|X|X|
|**1.3.2.2.6**|Recurring transaction (Art.14 RTS)|X|X|
|**1.3.2.2.7**|Contactless low value (Art. 11 RTS)|X|X|
|**1.3.2.2.8**|Unattended terminal for transport or parking fares (Art. 12 RTS)|X|X|

|**Losses due to fraudper liability bearer:**|Total losses|
|---|---|
|The reporting payment serviceprovider|X|
|The Payment service user(payer)|X|
|Others|X|

<!-- page 31 -->

#### **Validation**

|1.2 + 1.3 = 1;1.1 does not equate 1 but is a subset of 1|
|---|
|1.3.1 + 1.3.2 = 1.3|
|1.3.1.1 + 1.3.1.2 = 1.3.1|
|1.3.2.1 + 1.3.2.2 = 1.3.2|
|1.3.1.1.1 + 1.3.1.1.2 + 1.3.1.1.3 = fraudulent payment transaction figure of 1.3.1.1; 1.3.1.2.1 + 1.3.1.2.2 + 1.3.1.2.3 = fraudulent payment transaction<br>figure of 1.3.1.2; 1.3.2.1.1 + 1.3.2.1.2 + 1.3.2.1.3 = fraudulent payment transaction figure of 1.3.2.1; 1.3.2.2.1 + 1.3.2.2.2 + 1.3.2.2.3 = fraudulent<br>payment transaction figure of 1.3.2.2|
|1.3.1.2.4 + 1.3.1.2.5 + 1.3.1.2.6 + 1.3.1.2.7 + 1.3.1.2.8 + 1.3.1.2.9 = 1.3.1.2|
|1.3.2.2.4 + 1.3.2.2.5 + 1.3.2.2.6 + 1.3.2.2.7 + 1.3.2.2.8 = 1.3.2.2|

<!-- page 32 -->

## B – Data breakdown for direct debits

||**Item**|**Payment**<br>**transactions**|**Fraudulent payment**<br>**transactions**|
|---|---|---|---|
|**2**|**Direct debits**|X|X|
|**2.1**|Of which consentgiven via an electronic mandate|X|X|
||_of which fraudulent direct debits by fraud type:_|||
|**2.1.1.1**|Unauthorised payment transactions||X|
|**2.1.1.2**|Manipulation of the payer by the fraudster to consent to a direct debit||X|
|**2.2**|Of which consentgiven in another form than an electronic mandate|X|X|
||_of which fraudulent direct debits by fraud type:_|||
|**2.2.1.1**|Unauthorised payment transactions||X|
|**2.2.1.2**|Manipulation of the payer by the fraudster to consent to a direct debit||X|

|**Lossesdue to fraudper liability bearer:**|Total losses|
|---|---|
|The reporting payment serviceprovider|X|
|Thepayment service user(payee)|X|
|Others|X|

|**Validation**|
|---|
|2.1 + 2.2 = 2|
|2.1.1.1 + 2.1.1.2 = fraudulent payment transaction figure of 2.1|
|2.2.1.1 + 2.2.1.2 = fraudulent payment transaction figure of 2.2|

<!-- page 33 -->

## C- Data breakdown for card-based payment transactions to be reported by the ►A1 issuing payment service provider

||**Item**|**Payment**<br>**transactio**<br>**ns**|**Fraudulent**<br>**payment**<br>**transactions**|
|---|---|---|---|
|**3**|**Card payments (except cards with an e-money function only)**|X|X|
|**3.1**|Of which initiated non-electronically|X|X|
|**3.2**|Of which initiated electronically|X|X|
|**3.2.1**|Of which initiated via remotepayment channel|X|X|
||_of which broken down by card function:_|||
|**3.2.1.1.1**|Payments with cards with a debit function|X|X|
|**3.2.1.1.2**|Payments with cards with a credit or delayed debit function|X|X|
|**3.2.1.2**|**Of which authenticated via strong customer authentication**|X|X|
||_of which fraudulent cardpayments by fraud types:_|||
|**3.2.1.2.1**|Issuance of apayment order bya fraudster||X|
|**3.2.1.2.1.1**|Lost or stolen card||X|
|**3.2.1.2.1.2**|Card not received||X|
|**3.2.1.2.1.3**|Counterfeit card||X|
|**3.2.1.2.1.4**|Card details theft||X|
|**3.2.1.2.1.5**|Other||X|
|**3.2.1.2.2**|Modification of apayment order bythe fraudster||X|
|**3.2.1.2.3**|Manipulation of thepayer to make a cardpayment||X|
|**3.2.1.3**|**Of which Authenticated via non-strong customer authentication**|X|X|
||_of which fraudulent cardpayments by fraud types:_|||
|**3.2.1.3.1**|Issuance of apayment order bya fraudster||X|
|**3.2.1.3.1.1**|Lost or stolen card||X|
|**3.2.1.3.1.2**|Card not received||X|
|**3.2.1.3.1.3**|Counterfeit card||X|
|**3.2.1.3.1.4**|Card details theft||X|

<!-- page 34 -->

|**3.2.1.3.1.5**|Other||X|
|---|---|---|---|
|**3.2.1.3.2**|Modification of apayment order bythe fraudster||X|
|**3.2.1.3.3**|Manipulation of thepayer to make a cardpayment||X|
||_of which broken down by reason for non-strong customer authentication_|||
|**3.2.1.3.4**<br>|Low value(Art.16 RTS)|X|X|
|**3.2.1.3.5**<br>|Trusted beneficiary (Art.13 RTS)|X|X|
|**3.2.1.3.6**<br>|Recurringtransaction(Art.14 RTS)|X|X|
|**3.2.1.3.7**<br>|Use of secure corporatepaymentprocesses orprotocols(Art. 17 RTS)|X|X|
|**3.2.1.3.8**<br>|Transaction risk analysis(Art.18 RTS)|X|X|
|**►A1 3.2.1.3.9**|Merchant initiated transactions<sup>4</sup>|X|X|
|**►A1 3.2.1.3.10**<br>|Other|X|X|
|**3.2.2**<br>|Of which initiated via non-remote payment channel|X|X|
||_of which broken down by card function:_|||
|**3.2.2.1.1**|Payments with cards with a debit function|X|X|
|**3.2.2.1.2**|Payments with cards with a credit or delayed debit function|X|X|
|**3.2.2.2**<br>|**Of which authenticated via strong customer authentication**|X|X|
||_of which fraudulent cardpayments by fraud types:_|||
|**3.2.2.2.1**|Issuance of apayment order bya fraudster||X|
|**3.2.2.2.1.1**|Lost or stolen card||X|
|**3.2.2.2.1.2**|Card not received||X|
|**3.2.2.2.1.3**|Counterfeit card||X|
|**3.2.2.2.1.4**|Other||X|
|**3.2.2.2.2**|Modification of apayment order bythe fraudster||X|
|**3.2.2.2.3**|Manipulation of thepayer to make a cardpayment||X|
|**3.2.2.3**|**Of which authenticated via non-strong customer authentication**|X|X|
||_of which fraudulent cardpayments by fraud types:_|||
|**3.2.2.3.1**|Issuance of apayment order bya fraudster||X|
|**3.2.2.3.1.1**|Lost or stolen card||X|
|**3.2.2.3.1.2**|Card not received||X|

> 4 **►A1** i.e, card-based payment transactions that meet the conditions specified by the European Commission in Q&A 2018_4131 and Q&A 2018_4031 and which are, as a result, considered as payee initiated and not subject to the requirement in Article 97 PSD2 to apply SCA

<!-- page 35 -->

|**3.2.2.3.1.3**|Counterfeit card||X|
|---|---|---|---|
|**3.2.2.3.1.4**|Other||X|
|**3.2.2.3.2**|Modification of apayment order bythe fraudster||X|
|**3.2.2.3.3**|Manipulation of thepayer to make a cardpayment||X|
||_of which broken down by reason for non-strong customer authentication_|||
|**3.2.2.3.4**|Trusted beneficiary (Art.13 RTS)|X|X|
|**3.2.2.3.5**|Recurringtransaction(Art.14 RTS)|X|X|
|**3.2.2.3.6**|Contactless low value(Art.11 RTS)|X|X|
|**3.2.2.3.7**|Unattended terminal for transport orparkingfares(Art.12 RTS)|X|X|
|**►A1 3.2.2.3.8**|Other|X|X|

|**Losses due to fraudper liability bearer:**|Total losses|
|---|---|
|The reporting payment serviceprovider|X|
|The Payment service user(payer)|X|
|Others|X|

#### **Validation**

3.1 + 3.2 = 3

3.2.1 + 3.2.2 = 3.2

3.2.1.1.1 + 3.2.1.1.2 = 3.2.1; 3.2.2.1.1 + 3.2.2.1.2 = 3.2.2

3.2.1.2 + 3.2.1.3 = 3.2.1; 3.2.2.2 + 3.2.2.3 = 3.2.2

3.2.1.2.1 + 3.2.1.2.2 + 3.2.1.2.3 = fraudulent payment transaction figure of 3.2.1.2; 3.2.1.3.1 + 3.2.1.3.2 + 3.2.1.3.3 = fraudulent payment transaction figure of 3.2.1.3; 3.2.2.2.1 + 3.2.2.2.2 + 3.2.2.2.3 = fraudulent payment transaction figure of 3.2.2.2; 3.2.2.3.1 + 3.2.2.3.2 + 3.2.2.3.3 = fraudulent <u>payment transaction figure of 3.2.2.3</u> 3.2.1.2.1.1 + 3.2.1.2.1.2 + 3.2.1.2.1.3 + 3.2.1.2.1.4 + 3.2.1.2.1.5 = fraudulent payment transaction figure of 3.2.1.2.1; 3.2.1.3.1.1 + 3.2.1.3.1.2 + 3.2.1.3.1.3 + 3.2.1.3.1.4 + 3.2.1.3.1.5 = fraudulent payment transaction figure of 3.2.1.3.1; 3.2.2.2.1.1 + 3.2.2.2.1.2 + 3.2.2.2.1.3 + 3.2.2.2.1.4 = fraudulent payment transaction figure of 3.2.2.2.1; 3.2.2.3.1.1 + 3.2.2.3.1.2 + 3.2.2.3.1.3 + 3.2.2.3.1.4 = fraudulent payment transaction figure of 3.2.2.3.1 ► **A1** 3.2.1.3.4 + 3.2.1.3.5 + 3.2.1.3.6 + 3.2.1.3.7 + 3.2.1.3.8 + 3.2.1.3.9 + 3.2.1.3.10 = 3.2.1.3; 3.2.2.3.4 + 3.2.2.3.5 + 3.2.2.3.6 + 3.2.2.3.7 + 3.2.2.3.8 = 3.2.2.3

<!-- page 36 -->

D- Data breakdown for card-based payments transactions to be reported by the ►A1 acquiring payment service provider (with a contractual relationship with the payment service user)

||**Item**|**Payment**<br>**transactions**|**Fraudulent**<br>**payment**<br>**transactions**|
|---|---|---|---|
|**4**|**Card payments acquired (except cards with an e-money function only)**|X|X|
|**4.1**|Of which initiated non-electronically|X|X|
|**4.2**|Of which initiated electronically|X|X|
|**4.2.1**|Of which acquired via a Remote channel|X|X|
||_of which broken down by card function:_|||
|**4.2.1.1.1**|Payments with cards with a debit function|X|X|
|**4.2.1.1.2**|Payments with cards with a credit or delayed debit function|X|X|
|**4.2.1.2**|**Of which authenticated via strong customer authentication**|X|X|
||_of which fraudulent cardpayments by fraud types:_|||
|**4.2.1.2.1**|Issuance of apayment order bya fraudster||X|
|**4.2.1.2.1.1**|Lost or stolen card||X|
|**4.2.1.2.1.2**|Card not received||X|
|**4.2.1.2.1.3**|Counterfeit card||X|
|**4.2.1.2.1.4**|Card details theft||X|
|**4.2.1.2.1.5**|Other||X|
|**4.2.1.2.2**|Modification of apayment order bythe fraudster||X|
|**4.2.1.2.3**|Manipulation of thepayer to make a cardpayment||X|
|**4.2.1.3**|**Of which authenticated via non-strong customer authentication**|X|X|
||_of which fraudulent cardpayments by fraud types:_|||
|**4.2.1.3.1**|Issuance of apayment order bya fraudster||X|
|**4.2.1.3.1.1**|Lost or stolen card||X|
|**4.2.1.3.1.2**|Card not received||X|
|**4.2.1.3.1.3**|Counterfeit card||X|
|**4.2.1.3.1.4**|Card details theft||X|
|**4.2.1.3.1.5**|Other||X|

<!-- page 37 -->

|**4.2.1.3.2**|Modification of apayment order bythe fraudster||X|
|---|---|---|---|
|**4.2.1.3.3**|Manipulation of thepayer to make a cardpayment||X|
||_of which broken down by reason for non-strong customer authentication_|||
|**4.2.1.3.4**|Low value(Art.16 RTS)|X|X|
|**4.2.1.3.5**|Recurringtransaction(Art.14 RTS)|X|X|
|**4.2.1.3.6**|Transaction risk analysis(Art.18 RTS)|X|X|
|**►A1 4.2.1.3.7**|Merchant initiated transactions<sup>5</sup>|X|X|
|**►A1 4.2.1.3.8**|Other|X|X|
|**4.2.2**<br>|Of which acquired via a non-remote channel|X|X|
||_of which broken down by card function:_|||
|**4.2.2.1.1**|Payments with cards with a debit function|X|X|
|**4.2.2.1.2**|Payments with cards with a credit or delayed debit function|X|X|
|**4.2.2.2**|**Of which Authenticated via strong customer authentication**|X|X|
||_of which fraudulent cardpayments by fraud types:_|||
|**4.2.2.2.1**|Issuance of apayment order bya fraudster||X|
|**4.2.2.2.1.1**|Lost or stolen card||X|
|**4.2.2.2.1.2**|Card not received||X|
|**4.2.2.2.1.3**|Counterfeit card||X|
|**4.2.2.2.1.4**|Other||X|
|**4.2.2.2.2**|Modification of apayment order bythe fraudster||X|
|**4.2.2.2.3**|Manipulation of thepayer to make a cardpayment||X|
|**4.2.2.3**|**Of which authenticated via non-strong customer authentication**|X|X|
||_of which fraudulent cardpayments by fraud types:_|||
|**4.2.2.3.1**|Issuance of apayment order bya fraudster||X|
|**4.2.2.3.1.1**|Lost or stolen card||X|
|**4.2.2.3.1.2**|Card not received||X|
|**4.2.2.3.1.3**|Counterfeit card||X|
|**4.2.2.3.1.4**|Other||X|
|**4.2.2.3.2**|Modification of apayment order bythe fraudster||X|
|**4.2.2.3.3**|Manipulation of thepayer to make a cardpayment||X|

<!-- page 38 -->

_<mark>of which broken down by reason for non-strong customer authentication</mark>_

|**4.2.2.3.4**|Recurringtransaction(Art.14 RTS)|X<br>X|
|---|---|---|
|**4.2.2.3.5**|Contactless low value(Art.11 RTS)|X<br>X|
|**4.2.2.3.6**|Unattended terminal for transport orparkingfares(Art.12 RTS)|X<br>X|
|**►A1 4.2.2.3.7**|Other|X<br>X|

|**Losses due to fraudper liability bearer:**|Total losses|
|---|---|
|The reporting payment serviceprovider|X|
|The Payment service user(payee)|X|
|Others|X|

#### **Validation**

4.1 + 4.2 = 4 4.2.1 + 4.2.2 = 4.2 4.2.1.1.1 + 4.2.1.1.2 = 4.2.1; 4.2.2.1.1 + 4.2.2.1.2 = 4.2.2 4.2.1.2 + 4.2.1.3 = 4.2.1; 4.2.2.2 + 4.2.2.3 = 4.2.2 4.2.1.2.1 + 4.2.1.2.2 + 4.2.1.2.3 = fraudulent payment transaction figure of 4.2.1.2; 4.2.1.3.1 + 4.2.1.3.2 + 4.2.1.3.3 = fraudulent payment transaction figure of 4.2.1.3; 4.2.2.2.1 + 4.2.2.2.2 + 4.2.2.2.3 = fraudulent payment transaction figure of 4.2.2.2; 4.2.2.3.1 + 4.2.2.3.2 + 4.2.2.3.3 = fraudulent <u>payment transaction figure of 4.2.2.3</u> 4.2.1.2.1.1 + 4.2.1.2.1.2 + 4.2.1.2.1.3 + 4.2.1.2.1.4 + 4.2.1.2.1.5 = fraudulent payment transaction figure of 4.2.1.2.1; 4.2.1.3.1.1 + 4.2.1.3.1.2 + 4.2.1.3.1.3 + 4.2.1.3.1.4 + 4.2.1.3.1.5 = fraudulent payment transaction figure of 4.2.1.3.1; 4.2.2.2.1.1 + 4.2.2.2.1.2 + 4.2.2.2.1.3 + 4.2.2.2.1.4 = fraudulent payment transaction figure of 4.2.2.2.1; 4.2.2.3.1.1 + 4.2.2.3.1.2 + 4.2.2.3.1.3 + 4.2.2.3.1.4 = fraudulent payment transaction figure of 4.2.2.3.1 **►A1** 4.2.1.3.4 + 4.2.1.3.5 + 4.2.1.3.6 + 4.2.1.3.7 + 4.2.1.3.8 = 4.2.1.3; 4.2.2.3.4 + 4.2.2.3.5+ 4.2.2.3.6 + 4.2.2.3.7 = 4.2.2.3

<!-- page 39 -->

## E- Data Breakdown for cash withdrawals using cards to be reported by the card ►A1  issuing payment service provider

### **▼A1**

||**Item**|**Payment**<br>**transactions**|**Fraudulent**<br>**payment**<br>**transactions**|
|---|---|---|---|
|**5**|**Cash withdrawals**|X|X|
||_Of which broken down by card function_|||
|5.1|Of which cash withdrawals with cards with a debit function|X|X|
|5.2|Of which  cash withdrawals with cards with a credit or delayed debit function|X|X|
||_of which fraudulent cash withdrawals by fraud types:_|||
|5.3.1|Issuance of apayment order(cash withdrawal)bythe fraudster||X|
|5.3.1.1|Lost or stolen card||X|
|5.3.1.2|Card not received||X|
|5.3.1.3|Counterfeit card||X|
|5.3.1.4|Other||X|
|5.3.2|Manipulation of thepayer to make a cash withdrawal||X|

|**Losses due to fraudper liability bearer:**|Total losses|
|---|---|
|The reporting payment serviceprovider|X|
|The Payment service user(account holder)|X|
|Others|X|

#### **Validation**

### **▼A1**

|5.1 + 5.2 = 5|
|---|
|5.3.1 + 5.3.2 = 5|
|5.3.1.1 + 5.3.1.2 + 5.3.1.3 + 5.3.1.4 = 5.3.1|

<!-- page 40 -->

## F – Data Breakdown to be provided for e-money payment transactions

||**Item**|**Payment**<br>**transactions**|**Fraudulent payment**<br>**transactions**|
|---|---|---|---|
|**6**|**E-money payment transactions**|**X**|**X**|
|**6.1**|**Of which via remote payment initiation channel**|X|X|
|**6.1.1**|**of which authenticated via strong customer authentication**|X|X|
||_of which fraudulent e-money payment transactions by fraud types:_|||
|**6.1.1.1**|Issuance of a payment order by the fraudster||X|
|**6.1.1.2**|Modification of a payment order by the fraudster||X|
|**6.1.1.3**|Manipulation of the payer by the fraudster to issue a payment order||X|
|**6.1.2**|**of which authenticated via non-strong customer authentication**|X|X|
||_of which fraudulent e-money payment transactions by fraud types:_|||
|**6.1.2.1**|Issuance of a payment order by the fraudster||X|
|**6.1.2.2**|Modification of a payment order by the fraudster||X|
|**6.1.2.3**|Manipulation of the payer by the fraudster to issue a payment order||X|
||_of which broken down by reason for non-strong customer authentication_|||
|**6.1.2.4**|Low value (Art.16 RTS)|X|X|
|**6.1.2.5**|Trusted beneficiary (Art.13 RTS)|X|X|
|**6.1.2.6**|Recurring transaction (Art.14 RTS)|X|X|
|**6.1.2.7**|Payment to self (Art. 15 RTS)|X|X|
|**6.1.2.8**|Use of secure corporate payment processes or protocols (Art. 17 RTS)|X|X|
|**6.1.2.9**|Transaction risk analysis (Art.18 RTS)|X|X|
|**►A1 6.1.2.10**|Merchant initiated transactions<sup>6</sup>|X|X|
|**►A1 6.1.2.11**|Other|X|X|
|**6.2**|**Of which via non-remotepayment initiation channel**|X|X|

<!-- page 41 -->

|**6.2.1**|**Of which authenticated via strong customer authentication**|X|X|
|---|---|---|---|
||_of which fraudulent e-money payment transactions by fraud types:_|||
|**6.2.1.1**|Issuance of a payment order by the fraudster||X|
|**6.2.1.2**|Modification of a payment order by the fraudster||X|
|**6.2.1.3**|Manipulation of the payer by the fraudster to issue a payment<br>order||X|
|**6.2.2**|**Of which authenticated via non-strong customer authentication**|X|X|
||_of which fraudulent e-money payment transactions by fraud types:_|||
|**6.2.2.1**|Issuance of a payment order by the fraudster||X|
|**6.2.2.2**|Modification of a payment order by the fraudster||X|
|**6.2.2.3**|Manipulation of the payer by the fraudster to issue a payment<br>order||X|
||_of which broken down by reason for non-strong customer_<br>_authentication_|||
|**6.2.2.4**|Trusted beneficiary (Art.13 RTS)|X|X|
|**6.2.2.5**|Recurring transaction (Art.14 RTS)|X|X|
|**6.2.2.6**|Contactless low value (Art.11 RTS)|X|X|
|**6.2.2.7**|Unattended terminal for transport or parking fares (Art.12 RTS)|X|X|
|**►A1 6.2.2.8**|Other|X|X|

|**Losses due to fraudper liability bearer:**|Total losses|
|---|---|
|The reporting payment serviceprovider|X|
|The Payment service user|X|
|Others|X|

#### **Validation**

|6.1 + 6.2 = 6||
|---|---|
|6.1.1 + 6.1.2 =|6.1;6.2.1 + 6.2.2 = 6.2|

<!-- page 42 -->

6.1.1.1 + 6.1.1.2 + 6.1.1.3 = fraudulent payment transaction figure of 6.1.1; 6.1.2.1+ 6.1.2.2 + 6.1.2.3 = fraudulent payment transaction figure of 6.1.2; 6.2.1.1 + 6.2.1.2 + 6.2.1.3 = fraudulent payment transaction figure of 6.2.1; 6.2.2.1 + 6.2.2.2 + 6.2.2.3 = fraudulent payment transaction figure of 6.2.2 **►A1** 6.1.2.4 + 6.1.2.5 + 6.1.2.6 + 6.1.2.7 + 6.1.2.8 + 6.1.2.9 + 6.1.2.10 + 6.1.2.11 = 6.1.2; 6.2.2.4 + 6.2.2.5 + 6.2.2.6 + 6.2.2.7 + 6.2.2.8 = 6.2.2

- G – Data breakdown to be provided for money remittance payment transactions

|**Item**|**Payment**|**Fraudulent payment**|
|---|---|---|
||**transactions**|**transactions**|
|**7**<br>**Money remittances**|**X**|**X**|

<!-- page 43 -->

## H – Data breakdown for transactions initiated by payment initiation services providers

||**Item**|**Payment transactions**|**Fraudulent payment**<br>**transactions**|
|---|---|---|---|
|**8**|**Payment transactions initiated by payment initiation service providers**|**X**|**X**|
|**8.1**|Of which initiated via remote payment channel|X|X|
|**8.1.1**|Of which authenticated via strong customer authentication|X|X|
|**8.1.2**|Of which authenticated via non-strong customer authentication|X|X|
|**8.2**|Of which initiated via non-remote payment channel|X|X|
|**8.2.1**|Of which authenticated via strong customer authentication|X|X|
|**8.2.2**|Of which authenticated via non-strong customer authentication|X|X|
||of which broken down by payment instrument|||
|**8.3.1**|Credit transfers|X|X|
|**8.3.2**|Other|X|X|

#### **Validation**

|8.1 + 8.|2|= 8|
|---|---|---|
|8.3.1 +|8|.3.2 = 8|
|8.1.1 +|8|.1.2 = 8.1|
|8.2.1 +|8|.2.2=8.2|

<!-- page 44 -->

# 5. Accompanying documents

## 5.1 Cost-benefit analysis

Article 16(2) of the EBA Regulation provides that the EBA should carry out an analysis of ‘the potential related costs and benefits’ of any GL it develops. This analysis should provide an overview of the findings regarding the problem to be dealt with, the solutions proposed and the potential impact of these options’.

A. Problem identification and baseline scenario

PSD2 provides a set of rules in order to enhance transparency, security, efficiency and confidence within the EU/EEA-wide single market for payments. The Directive updated the existing rules with a view to creating a more effective regulatory framework for payment services.

In particular, one of the objectives of the Directive is to improve the protection of consumers by reducing the risk of fraud and other payment-related problems.

In view of the above, Article 96(6) PSD2 states that ‘Member States shall ensure that payment service providers provide, at least on an annual basis, statistical data on fraud relating to different means of payment to their CAs. Those CAs shall provide the EBA and the ECB with such data in an aggregated form’.

The growth of innovative payment services in recent years raises concerns about the way in which consumer data are used by PSPs; consumers’ lack of understanding of security risks when inputting personal information; and, for the purpose of payments, weak authentication requirements established by merchants or PSPs, which can result in a significant rise in fraud or alleged fraud.<sup>7</sup>

The security of payment services plays a key role in fostering the exchange of goods and services within the EU single market. Consumers are particularly sensitive to payment security issues<sup>8</sup> and the development of the European payment services market will depend to a great extent on the level of safety and confidence among the stakeholders involved.

The current framework for fraud data reporting is fragmented and differs across the EU. Not all MS collect data on payment services in the same way. Differences include the different definitions of ‘fraudulent payment transaction’ used across countries and different reporting methodologies applied. Moreover, the level of detail varies widely across the EU.

> 7 EBA Consumer Trends Report 2016,

> http://www.eba.europa.eu/documents/10180/1360107/Consumer+Trends+Report+2016.pdf

> 8 European Commission, Green Paper: Towards an integrated European market for card, internet and mobile payments, 11 January 2012.

<!-- page 45 -->

In conclusion, the lack of uniform and effective fraud data reporting covering all payment services and instruments within the EU could result in an uneven playing field across MS and could also adversely affect consumer protection against fraud as a result of weak monitoring activity.

#### B. Policy objectives

These GL aim to ensure that the reporting of fraud data by PSPs to CAs is comparable and reliable within all MS and at EU level. This will contribute to enhancing consumer protection, promoting innovation and improving the security of electronic payment services across the EU<sup>9</sup> and the EEA.

Analysing and comparing fraud data on different PSPs, payment instruments and services will contribute to assessing the effectiveness of applicable regulations, identifying fraud trends and potential risks and informing any future regulatory or supervisory change or action. The recording of fraud data should also enable PSPs to better assess security incidents or emerging fraud trends and threats and contribute to monitoring fraud, including by type of service and payment instrument.

Furthermore, if the aggregate and anonymised information were to be published, consumers would have access to reliable and up-to-date data providing a good illustration of the current state of payment frauds within the EU and the EEA, which could in turn increase the level of confidence in the payment services market.

- C. Options considered and preferred options

The EBA GL contain two sets of GL: GL applicable to PSPs and GL applicable to CAs. Each is considered in turn.

<u>GL on fraud data reporting applicable to PSPs</u>

#### <u>Guideline 2: General data requirements</u>

PSPs could report the information in accordance with the following options:

- Option 2.1.1: providing fraudulent payment transaction data only;

- Option 2.1.2: providing data on fraudulent payment transactions as well as total payment transactions;

- Option 2.1.3: providing data on fraudulent payment transactions, attempted fraudulent payment transactions and total payment transactions.

Option 2.1.1 would be less costly for both services providers and CAs.

Data on total transactions, however, are essential to understand the relative dimension of the information to be reported, compile percentages and make comparisons. Option 2.1.2 addresses

> 9 EBA Annual Report 2015,

> <u>http://www.eba.europa.eu/documents/10180/1495214/EBA+Annual+report+2015.pdf/9bd71d6b-002f-4b8b-8ff5d7b85238f8d8</u>

<!-- page 46 -->

this issue, although it may entail higher costs than Option 2.1.1. The EBA notes, however, that most providers should already be recording at least some of these data.

Option 2.1.3 would imply the highest compliance costs and it could also make the assessment of the information more complicated compared with the other options due to the amount of data to be provided and recorded.

Option 2.1.2 has been selected.

Alternative options have been also considered with regard to the type of fraudulent payment transactions data to be provided:

- Option 2.2.1: providing only gross fraudulent payment transactions data;

- Option 2.2.2: providing gross and net fraudulent payment transactions data;

- Option 2.2.3: providing gross fraudulent payment transactions data, limiting the net data to only the amount of a transactions that has been recovered by the reporting PSPs (excluding other parties to the payment chain recovering part of the amount);

- Option 2.2.4: Providing gross fraudulent payment transactions data with high-level losses data across the given reporting period.

Option 2.2.1 would not allow CAs to understand and assess the responsibilities of the different PSPs that were part of the payment chain.

Option 2.2.2 would somewhat address this issue by adding net fraudulent payment data. However, any given PSP would not be able to know the overall net figure for any given payment transaction. The PSP would mostly be able to provide data with regard to whether it had been able to recover some of the funds.

Option 2.2.3 takes this practical challenge into account, requiring providers to report only data on funds that they have been able to recover. This would allow CAs to get some understanding of the amount recovered. However, it would not enable CAs to form a reliable view on the allocation of responsibilities and would, rather, provide information of a prudential nature, focusing on exposure.

Option 2.2.4, by requiring the reporting of data on high-level losses in addition to fraudulent payment transactions data would enable CAs to understand and assess the responsibility of the reporting provider. Delinking the losses figures from specific transactions provides a solution to the weaknesses identified in options 2.2.2 and 2.2.3.

Option 2.2.4 has been selected.

#### <u>Guideline 3: Frequency and reporting timelines</u>

PSPs could report the data required with the following frequencies:

   - Option 3.1: all data are reported quarterly;

- Option 3.2: all data are reported annually;

<!-- page 47 -->

- Option 3.3: high level data are reported quarterly and detailed data are reported annually for all PSPs, except for small PSPs<sup>10</sup> ; or

   - Option 3.4.: all data are reported semi-annually by all PSPs, except for small PSPs.

According to Article 96(6) PSD2, ‘Member States shall ensure that payment service providers provide, at least on an annual basis, statistical data on fraud relating to different means of payment to their competent authorities’. This means that PSD2 does not prevent reporting more frequently than annually.

In order to enable CAs to act quickly, it is reasonable to require some data more frequently than annually.

However, Option 3.1 is considered infeasible, as it would entail excessively high compliance costs for PSPs and CAs.

Option 3.2 is also considered infeasible as it would prevent CAs from acting quickly and prevent the identification of any potential issue before it worsened.

Option 3.3 complies with Article 96(6) PSD2 and is more proportionate but it brings a degree of complexity by requiring different types of data depending on frequency, which may be costly and cumbersome to implement.

Option 3.4 complies with Article 96(6) PSD2, and is more proportionate than Option 3.1 as well as simpler and more straightforward to implement. Furthermore, Option 3.4 is consistent with the proportionality principle as it excludes some small PSPs from reporting data more frequently than on an annual basis.

Option 3.4 has been selected.

<u>Guideline 4: Geographical breakdown and reporting</u>

PSPs could report the data required in accordance with the following geographical breakdowns:

- Option 4.1.1: PSPs do not provide any geographical breakdown;

- Option 4.1.2: PSPs distinguish only between transactions within the EEA and cross-border outside the EEA;

- Option 4.1.3: PSPs distinguish between domestic, cross border within the EEA and cross-border outside the EEA.

- Option 4.1.4: PSPs break the data down country by country.

Option 4.1.1 does not provide any information about cross-border payments. This option would not allow CAs to understand where frauds originate. Option 4.1.4 would be very burdensome on providers and not proportionate to the supervisory objective of the GL.

Options 4.1.2 and 4.1.3 provide important information about the value and volume of cross-border payments. However, Option 4.1.2 would provide a more limited picture of the issue addressed in Guideline 4 than would Option 4.1.3.

Option 4.1.3 has been selected.

> 10 Payment service providers that may benefit from an exemption under Article 32 PSD2 and e-money institutions that may benefit from the exemption under Article 9 directive 2009/110/EC on the taking up, pursuit and prudential supervision of the business of electronic money institutions should only report the full set of data requested under the applicable form(s) under Annex 1 on an annual basis.

<!-- page 48 -->

#### <u>Guideline 5: Reporting to the competent authority</u>

PSPs could report the data required in accordance with the following geographical reporting options:

- Option 5.1.1: PSPs, including all established branches and agents, report all data to the home MS.

- Option 5.1.2: established branches outside the home MS report data separately to the host Member State and PSPs report data excluding data from established branches but including data from agents to their home Member State;

- Option 5.1.3: established branches outside the home MS and agents report data separately to their host Member State and PSPs report data excluding data from established branches and agents to their home Member State.

Option 5.1.1 would not provide accurate information on the number of payment transactions in each MS given that all transactions are reported to the home authority regardless of where their main business is conducted (which might be through branches outside of the home authority’s territory). Options 5.1.2 and 5.1.3 are both better able to represent the current status of payment transactions in each MS. Nevertheless, it is reasonable to assume that Option 5.1.3 would be excessively costly and difficult to apply for CAs and PSPs alike. In addition, agents are not authorised by CAs and would not be able to separately report to host authorities under the EU legislative framework.

Option 5.1.2 has been selected.

#### <u>Guideline 6: Reporting dates</u>

PSPs could report all fraudulent payment transactions in accordance with the following options for reporting dates:

- Option 6.1: fraudulent payment transactions are reported for the reporting period in which fraud is detected;

- Option 6.2: fraudulent payment transactions are reported for the reporting period in which a case is closed.

Option 6.1 would allow PSPs to report timely and fairly accurate data. In contrast, Option 6.2 could entail significant delays in reporting cases of fraudulent payment transaction.

Option 6.1 has been selected.

#### <u>Guideline 7: Detailed data breakdown</u>

PSPs could report the data required at the following levels of detail:

- Option 7.1: data breakdowns that differ depending on services and payment instruments used apply;

- Option 7.2: the same data breakdown applies for all;

- Option 7.3: the lowest common denominator of data detail applies.

<!-- page 49 -->

Option 7.1 is consistent with the proportionality principle and would address the potential unavailability of data to some PSPs.

In contrast, Option 7.2 would not be feasible due to the inability of all PSPs to report data at the same level of detail. This option would also entail higher compliance costs.

Option 7.3 would not allow CAs to record all fraudulent transaction cases, resulting in a lack of information for supervisory purposes.

Option 7.1 has been selected.

<u>GL on aggregate fraud data reporting by competent authorities to the EBA and the ECB Guideline 3: Practical data reporting</u>

CAs could report to the EBA and the ECB the data provided by PSPs in accordance with the following options:

- Option 3.1: PSPs must send data to CAs within a specific timeline and CAs must also send the aggregate data to the EBA and the ECB within a specific timeline;

- Option 3.2: CAs must send the aggregate data to the EBA and the ECB in accordance with a general timeline, allowing MS discretion to decide the most appropriate timeline for PSPs to report to them.

Option 3.1 is not considered feasible due to differences in CAs’ data reporting processes across MS. The number of PSPs that have to report data also varies across MS.

Option 3.2 addresses the issues mentioned above, allowing CAs to take into account the specificities of their market when data has to be reported to the EBA and the ECB.

Option 3.2 has been selected.

#### <u>Guideline 4: Cooperation among CAs</u>

- Option 4.1: different CAs at national level report independently to the EBA and the ECB;

- Option 4.2: different CAs coordinate and only one reports for all to the EBA and the ECB.

Option 4.1 would be easier for CAs to implement, given that it would not require any cooperation. However, the lack of coordination might lead to a lack of comparability and unnecessary complexities for the ECB and the EBA as well as the PSPs.

As a result, Option 4.2 has been selected.

D. Cost-benefit analysis

The aim of these GL is to define the set of payment transactions fraud data to be reported to comply with the requirement under Article 96(6) PSD2. The GL define fraudulent payment transactions for

<!-- page 50 -->

the purpose of data reporting, and they set out reporting methodologies and processes to be applied, in addition to the data breakdowns to be provided. They will affect PSPs and CAs.

The expected benefits relate to the possibility of improving the effectiveness and the quality of fraud data reporting across MS. More harmonised reporting processes would allow CAs to better monitor payment fraud within the EU and the EEA and to undertake actions to address arising payment fraud issues.

In particular, improving the quality of data and its reliability and comparability will facilitate the monitoring of payment fraud and the information exchange between CAs, the ECB and the EBA, ultimately contributing to an improved level of confidence in the EEA payment services market.

Identifying and monitoring payment fraud will contribute to the better supervision and regulation of PSPs, which in turn will contribute to more effective mechanisms for fighting against payment fraud, positively affecting consumers. Consumer protection against payment fraud plays a key role in fostering the use of payment services. The future development of the EU single market will also depend on consumers’ confidence and the capacity of the payment services market to facilitate the safe exchange of goods and services across Europe.

A safer and better supervised payment services market will also benefit PSPs. The use of payment services, especially innovative means of payment, across MS will depend to a great extent on ability to reduce the risk of fraud in the market.

On the other hand, the implementation of these GL will entail compliance costs for both CAs and PSPs. These costs will mainly relate to the additional reporting standards to be set out by CAs and to the increased administrative burden for PSPs.

It is reasonable to assume that most of the costs for PSPs of complying with these Guidelines will be one-off costs in order to set up new reporting and data recording processes. For CAs, it is reasonable to assume that a large part of the costs will be one-off costs to set up the process, with regular minimum ongoing costs arising from aggregating data. In addition, a number of CAs and PSPs already record fraud data, albeit using different methodologies and following different definitions. This means that the overall cost impact would be bearable, and for some Member States in particular not too significant. In addition, a number of PSPs already record fraud data for the purpose of complying either with national requirements or with industry requirements; although the data breakdowns and methodologies may differ, the overall cost impact is likely to be bearable and, in some cases, not too significant.

In conclusion, the benefits expected from better consumer protection against fraud would exceed the costs that both CAs and PSPs could face. A safer payment services market could increase the

<!-- page 51 -->

use of payment services, creating new opportunities for all the stakeholders involved,<sup>11</sup> and contribute to economic growth<sup>12</sup> .

- 5.2 Feedback on the public consultation and on the opinion of the BSG

The EBA publicly consulted on the draft proposal contained in this paper.

The consultation period lasted for three months and ended on 3 November 2017. The EBA also held a public hearing, which took place at the EBA’s premises on 5 October 2017 and was attended by around 30 representatives of various market participants.

On 2 August 2017, the EBA published a CP, and the consultation period closed on 3 November 2017. The EBA received 48 responses to the CP, representing a wide range of market participants, predominantly trade associations, payment institutions and credit institutions. Thirtyfive of these responses were published on the EBA website.

The EBA, in close cooperation with the ECB, has reviewed and assessed the responses, and has identified in the process approximately 200 different issues or requests for clarification that respondents had raised, submitting proposals to address the issues. The EBA agreed with some of these proposals, and their underlying rationale, and has made a number of changes to the GL and related annexes as a result.

In many cases, several industry bodies made similar comments or the same body repeated its comments in response to different questions. In such cases, the comments, and the EBA’s analysis are included in the section of this paper where the EBA considers them most appropriate.

Changes to the draft GL have been incorporated as a result of the responses received during the public consultation.

**Summary of key issues and the EBA’s response**

The main concerns that arose during the consultation and that resulted in the EBA making changes to the GL related to: (1) the objectives and the alignment with other instruments, (2) the categories of fraudulent transactions to be reported, (3) the scope and addressees of the GL and (4) the reporting burden (regarding frequency, date of application and detailed data breakdown).

The EBA reviewed the GL in the light of the comments received and made a number of changes, acknowledging that a number of the proposals were too burdensome with limited added value (e.g.

> 11 European Commission, Green Paper on retail financial services: better products, more choice, and greater opportunities for consumers and businesses, 10 December 2015.

> 12 See also: Hasan I., De Renzis T. and Schmiedel H. (2013), Retail payments and the real economy, ECB Working Paper Series No.1572.

<!-- page 52 -->

country-by-country reporting), not sufficiently clear or accurate, or simply not relevant. In some other areas, the EBA has retained its original views and made no substantial changes.

The changes made include:

15. a change in the reporting frequency from quarterly for high-level data and annual for more detailed data to a homogenous set of data on a half-yearly basis;

16. a change in the geographical breakdown from distinguishing between three levels of geographical breakdown, including country-by-country reporting in a number of instances to a homogenous and consistent geographical reporting area for all transactions. The reporting requires a distinction between payment transactions that are domestic, cross-border within the EEA and cross-border outside the EEA;

17. a reduction in the number of categories of fraud from three to two with the exclusion of the reporting of fraudulent transactions where the payer is the fraudster;

18. a reduction in the number of data points with a focus on supervisory data;

19. the addition of specific reporting for cash withdrawals;

20. the deletion of the requirement to provide data on ‘net fraud’, with the PSPs required instead to report losses, independently from the transactions being reported in the same reporting period.

As stated above, a number of of the proposed requirements remain unchanged. This includes the exclusion of AISPs from the reporting obligations, the exclusion of data on prevented fraud, and the absence of a requirement to break the data down into consumer and corporate categories. The responses to all comments and queries received are included in the feedback table (pages 54 to 134).

**EBA’s response to the Banking Stakeholder Group’s submission**

The Banking Stakeholder Group (BSG) made a number of comments on the draft GL which are addressed below.

The BSG agreed with some alignment with the RTS on SCA and CSC but questioned the inclusion of all fraud categories in the calculation of the fraud rate under the RTS. They also favoured aligning fraud types in the GL with existing fraud categories in the industry. The EBA is of the view that, with the reduction from three to two fraud categories, the categories under the EBA GL are now aligned with the categories to be included for the purpose of the calculation of the fraud rate. The EBA is also of the view that an alignment with the EBA GL on incident reporting would not be achievable, given that in the latter case the reporting is event-driven and of a qualitative nature, while the fraud

<!-- page 53 -->

Guidelines focus on quantitative information to be provided at regular interval, in line with Article 96(6) PSD2.

The BSG found the quarterly reporting excessive and favoured annual reporting, with possible more frequent ad hoc reporting. The EBA reflected on the BSG’s comments and those of many other industry participants and reached the view that an appropriate and balanced frequency would be half-yearly, so that data remain relevant and up-to-date without reporting being overly burdensome.

The BSG reminded the EBA of the balance to be struck when identifying the level of data breakdown required and questioned, for instance, the need for country-by-country reporting. The EBA agreed that in some instances the level of detail would be costly, complex and not always consistent, and with only limited added value. For instance, the geographical breakdown has been harmonised to one breakdown differentiating between domestic, cross-border within the EEA and cross-border outside the EEA transactions. The revised Guidelines no longer require country-by-country data.

The BSG also suggested that the EBA limit the reporting to either the payer’s PSP reporting or the payee’s reporting, but not both, in order to avoid double reporting. The EBA considered the BSG’s suggestion and agreed that in principle only one side of the payment chain should report. However, the EBA concluded that, for card payment transactions, both the issuer and the acquirer should report, on the basis that they would provide complementary information to the CAs, the EBA and the ECB, and concluded that acquirers should therefore also report data. The EBA has, however, clarified that in the event of the existence of acquirer and sub-acquirer, only the provider that has the relationship with the customer should report.

With regard to the exemption of AISPs, the exclusion of attempted fraud, the inclusion of net fraud and the absence of a breakdown distinguishing between consumers and corporate users, the BSG expressed diverging views, with some members agreeing with the EBA’s proposals while others did not. Apart from the inclusion of net fraud, all other areas have remained as proposed in the CP. For net fraud, the EBA, after reviewing the comments received, reached the view that it would probably be unduly burdensome and would not provide regulators and supervisors with the information sought, namely the information required to enable them to form a view on losses and providers’ responsibilities.

<!-- page 54 -->

### **Summary of responses to the consultation and the EBA’s analysis**

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|**General co**|**mments**||||
|[3]|General<br>responses|One respondent highlighted a general<br>concern with regard to the proliferation of<br>multiple reporting systems under different<br>pieces of upcoming EU legislation and their<br>impact on small PSPs.|The EBA acknowledges that a number of EU<br>requirements require PSPs to collect and report data.<br>Where appropriate, and in particular with regard to the<br>relationship between the EBA GL and the ECB<br>Regulation on payment statistics, the EBA has worked<br>closely with the ECB to ensure that reporting<br>requirements are aligned.|_No change_|
|[4]|General<br>responses|One respondent expressed its preference for<br>a harmonised communication method for<br>both fraud and incident reporting in order to<br>ensure uniformity among MS and to minimise<br>the risk of PSPs having to develop multiple<br>reporting mechanisms for each jurisdiction in<br>which they are active.|The natures of, on the one hand, collecting regular<br>statistical data and, on the other hand, reporting a<br>major incident differ significantly. The latter is event-<br>driven, while the former takes place at regular and<br>recurring intervals. In addition, one relates only to<br>quantitative data while the other one handles<br>qualitative data as well. For these reasons, the EBA is of<br>the opinion that the reporting mechanisms cannot be<br>harmonised.|_No change_|
|[5]|General<br>responses|One respondent suggested that national CAs<br>should share information gathered under the<br>GL on operational and security risks and<br>incident reporting with market participants.<br>This could contribute to the objectives of the<br>fraud GL by enhancing the capacity of PSPs to<br>manage fraud.|The EBA notes, as mentioned in the Final Report on GL<br>on incident reporting<sup>13</sup>, that sharing with other PSPsis<br>not in the scope of Article 96(6) PSD2 and can therefore<br>not be covered by the GL.|_No change_|

> 13 <u>Final Report Guidelines on major incident reporting</u> under Directive (EU) 2015/2366 (PSD2), EBA/GL/2017/10, page 13

<!-- page 55 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[6]|General<br>responses|Some respondents requested further detail<br>on the application of the principle of<br>proportionality. More specifically, these<br>respondents asked whether more<br>information could be provided on the<br>particular procedures, the decision-making<br>powers and the identities of those who may<br>apply this principle, such that a level-playing<br>field is ensured.|The EBA is of the opinion that the principle of<br>proportionality is included in the GL themselves, as they<br>detail the level of information to be reported for each<br>instrument or service. In addition, the frequency of<br>reporting is more limited for small PIs and EMIs. The<br>EBA does not expect any discretionary use of the<br>proportionality principle beyond the differences that are<br>already set out in the GL.|_No change_|
|[7]|General<br>responses|One respondent noted that leaving the<br>decision on the communication method<br>between PSPs and CAs to CAs could result in<br>an uneven EU playing field, i.e. PSPs could<br>have different fraud reporting obligations<br>depending on their location of establishment.<br>The respondent’s preference was for the EBA<br>to align the requirements on CAs.|While the EBA acknowledges the potential downside of<br>allowing the CAs discretion on this matter, the EBA is of<br>the view that CAs should be able to integrate this<br>reporting with their other regulatory reporting<br>mechanisms. The EBA also notes that setting out<br>procedures under the GL would prevent CAs from<br>having the flexibility to adapt the procedures where<br>necessary. For these reasons, the EBA is of the view that<br>the discretion allowed the CAs on this point should be<br>retained.|_No change_|
|[8]|General<br>responses|Some respondents argued that the different<br>schemes and/or processors (Visa,<br>MasterCard, Amex, etc.) are already collecting<br>data on card fraud. As a result, the<br>respondents argued, these actors could be<br>considered subsidiary obligated parties and<br>could fulfil the reporting obligation for fraud<br>involving card-based transactions for their<br>associated PSPs.|The EBA understands the practical benefits of the<br>proposal from the respondents. However, the EBA notes<br>that Article 96(6) PSD2 specifically requires PSPs to<br>collect and report data and that this responsibility<br>cannot be delegated. In addition, a scheme approach<br>would provide piecemeal and incomplete data, given<br>that many PSPs are likely to use payment instruments<br>other than cards.|_No change_|
|[9]|General<br>responses|One respondent recommended that the<br>taxonomy and terminology relating to fraud<br>andpayment instruments be aligned with the|The Directive on combating fraud considers fraud from a<br>criminal perspective with different objectives and a<br>different scope from the EBA GL. Given that the GL are|_No change_|

<!-- page 56 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||equivalents mentioned in COM (2017)<br>proposal 489 on the EU Directive on<br>combating fraud and falsifying means of<br>payment other than cash, which repeals<br>Council Framework Decision 2001/413/JHA.|drafted under Article 96(6) PSD2, they must be aligned<br>with the terminology used in PSD2 first and foremost.||
|[10]|General<br>responses|One respondent suggested that the European<br>Commission, the EBA and the ECB should<br>agree on common definitions of ‘fraud’ to<br>ensure that the concept is applied<br>consistently across Europe and to provide<br>greater clarity to supervisors and other<br>market participants. The respondent also<br>argued that the European Commission, the<br>EBA and the ECB should agree on common<br>reporting templates and practices for fraud<br>reporting.|The EBA notes that, given that the GL are drafted under<br>Article 96(6) PSD2, they must be aligned with the<br>terminology used in PSD2. The EBA and the ECB have<br>been working closely to align terminology and criteria<br>where possible and applicable, including by aligning<br>terminology with other relevant payment EU<br>instruments such as the Interchange Fee Regulation<br>(Regulation (EU) 2015/751), as referred to in the GL.|_No change_|
|[11]|General<br>responses|Some respondents argued that merchants<br>should be able to monitor and report fraud<br>and highlighted that the current PSD2 text<br>precludes merchants from carrying out and<br>potentially benefiting from the SCA<br>exemption for TRA.|It is the EBA’s view that PSD2, and therefore all EBA<br>instruments under PSD2, do not preclude merchants<br>from having fraud detection mechanisms in place and<br>that such mechanisms would be valuable for the<br>protection of their customers and to prevent their own<br>financial exposure. However, merchants are not<br>included within the scope of PSD2 and cannot therefore<br>be included in the EBA GL or any other instrument<br>developed under PSD2, such as the RTS on SCA and CSC.|_No change_|
|[12]|General<br>responses|Some respondents expressed the view that<br>card schemes were better placed to identify<br>and act on fraud trends than individual PSPs;<br>they noted that card schemes are already<br>covered by card payment fraud reporting and<br>the ESCB’s oversight of payment systems.|While the EBA appreciates that card schemes may have<br>valuable information on fraud and fraud trends, the EBA<br>also notes that PSD2 requires PSPs themselves to collect<br>and report fraud data. In addition, the EBA is of the view<br>that PSPs should be monitoring fraud without relying<br>solely on schemes. The EBA also notes that the<br>objectives of the EBA GL areprimarilysupervisory,by|_No change_|

<!-- page 57 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||||contrast with the oversight objectives of the ESCB<br>Regulation, and, while the objectives may overlap, they<br>will not all be the same.||
|[13]|General<br>responses|A number of respondents highlighted that<br>PSPs are already obliged to report most of the<br>required statistical information on the<br>volumes and values of the different types of<br>payment transactions they process, due the<br>reporting obligations set out in the ECB<br>Regulation on payment statistics (Regulation<br>(EU) No 1409/2013 of the ECB of<br>28 November 2013 on payments statistics<br>(ECB/2013/43)). This implies an overlap in the<br>data to be reported by PSPs. Respondents<br>therefore suggested that the GL should refer<br>to the ECB Regulation on payment statistics.<br>Those respondents also noted that the ECB<br>Regulation was to be revised.|The EBA is aware of the potential overlap of the EBA GL<br>with the ECB Regulation on payment statistics with<br>respect to reporting payment transactions by payment<br>service/instrument. Therefore, the EBA has been<br>working in close cooperation with the ECB to ensure<br>that the data required by the two entities are aligned.<br>When finalising the EBA GL, the EBA and the ECB have<br>also taken into account the feedback provided by PSPs<br>in the context of the fact-finding conducted by the ESCB<br>with respect to the potential revision of the ECB<br>Regulation on payment statistics. In addition, please<br>also see our response to comment [12].|_No change_|
|[14]|General<br>responses|A number of respondents expressed the view<br>that the data under the ECB Regulation on<br>payment statistics and under the EBA GL<br>should be reported only once to CAs and that<br>duplication of reports should be avoided.|The EBA agrees that the risk of double reporting should<br>be minimised, wherever possible. The EBA notes that<br>the obligation to report to the ECB and the EBA in PSD2<br>lies with the CAs rather than the PSPs. The EBA also<br>notes that the CAs recognised as competent under PSD2<br>may differ from the reporting authorities for the<br>purpose of the ECB Regulation on payment statistics.<br>Where appropriate, national authorities designated as<br>competent under PSD2 and those designated as<br>competent under other legislation on statistical<br>reporting may decide at their discretion to collect data<br>only once as suggested in the comment. This is not,<br>however, within the scope of these GL.|No change|

<!-- page 58 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[15]|General<br>responses|One respondent noted that it was unclear<br>how actual fraud cases should be mapped in<br>alignment with the data breakdowns and<br>which parties were actually required to report<br>the fraud.|The EBA acknowledges that this may not always have<br>been clear in the draft and has made some changes in a<br>number of areas, as described in sections 3.2 and 4 (GL<br>themselves) of the Final Report, for example to<br>Guideline 1, including by linking Guideline 1.6(c) and<br>1.6(d) to Guideline 1.1(a); changes have also been made<br>to the different breakdowns in Annex 2.<br>On the question of which parties are actually required to<br>report the fraud, the EBA clarifies that as a general rule<br>for all types of payment services, the payer’s PSP has to<br>report, except for direct debit transactions, which are<br>reported by the payee’s PSP. In addition, card payments<br>are reported both by the payer’s PSP (the issuer) and the<br>payee’s PSP (the acquirer).<br>In addition, Guideline 1.2 clarifies that only transactions<br>that have been initiated and executed should be<br>reported, meaning, inter alia, that ‘simple book entry’-<br>type transactions should not be taken into account, since<br>they have been executed without a specific transaction<br>order, i.e. without the use of a payment service.|Guideline 1.6.c: ‘Modification of a payment order<br>by the fraudster’**is a type of unauthorised**<br>**transaction as defined in Guideline 1.1(a) and**<br>refers to**a situation**where the fraudster<br>intercepts and modifies a legitimate payment<br>order at some point during the electronic<br>communication between the payer’s device and<br>the payment service provider (for instance<br>through malware or attacks allowing attackers to<br>eavesdrop on the communication between two<br>legitimately communicating hosts (man-in-the<br>middle attacks)) or modifies the payment<br>instruction in the payment service provider’s<br>system before the payment order is cleared and<br>settled;<br>Guideline 1.6.d: ‘Issuance of a payment order by<br>the fraudster’**is a type of unauthorised**<br>**transaction as defined in Guideline 1.1(a) and**<br>refers to**a situation**where a fake payment order<br>is issued by the fraudster after having obtained<br>the payer’s/payee's sensitive payment data<br>through fraudulent means.|
|[16]|General<br>responses|One respondent expressed the view that<br>high-level, infrequent reporting requirements<br>would not add value, given that PSPs are<br>already incentivised to fight fraud (for the<br>benefit of their customers and merchants).<br>Furthermore, these respondents added that|The EBA notes that the reporting of fraud statistics is a<br>requirement under Article 96(6) PSD2. The EBA does not<br>agree with the comment that the fraud reporting will<br>not add any value, as it will provide both supervisors<br>and PSPs with relevant insights into fraud patterns and<br>fraud affecting particular payment instruments.<br>Nonetheless, the EBA agrees that a balance has to be<br>found with regard to the frequencyof reporting.|58<br>GL 3.1 and 3.2 have been changed as follows:<br>3.1 The payment service provider should report<br>data~~on~~**every six months based on the applicable**<br>**data breakdown(s) in Annex**2~~an annual basis~~<br>~~based on the applicable data breakdown(s) in~~<br>~~Annex 2, and data, on a quarterly basis, based on~~|

<!-- page 59 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||these reporting requirements would only<br>create an additional burden for PSPs.|Therefore, the EBA has altered the proposed quarterly<br>reporting to half-yearly reporting and annual reporting<br>for small PSPs.|~~the applicable data breakdown(s) in Annex 3,~~<br>~~depending on the service provided and the~~<br>~~payment(s) instrument(s) used.~~<br>3.2 The payment service provider that~~may~~<br>benefit**s**from an exemption under Article 32 PSD2<br>and e-money institutions that may benefit from<br>the exemption under Article 9 of Directive<br>2009/110/EC on the taking up, pursuit and<br>prudential supervision of the business of<br>electronic money institutions (EMD) should report<br>the~~full s~~et of data required in the applicable<br>form(s)**in**~~under~~Annex~~1~~**~~2~~** **only**on an annual basis.<br>Annex 3 has been deleted and the references to<br>‘quarterly’ in Guideline 7 and GL 2.8, 3.1, 9.6 and<br>10.4 have been deleted.|
|**Feedback o**|**n responses**|**to question 1**|||
|[18]|GL’<br>objectives|One respondent was of the opinion that the<br>objective of the CAs, and ultimately the EBA,<br>should be not only to gather information on<br>fraud but also to enhance the strategies of<br>PSPs to manage fraud.|The EBA is of the view that collecting and reporting fraud<br>data in compliance with the GL will contribute to the<br>capacity of PSPs to identify fraud. However, it remains<br>the responsibility of PSPs, not of public authorities, to<br>develop strategies to manage fraud.|_No change_|
|[19]|GL’<br>objectives|One respondent proposed that an additional<br>objective should be added with the aim of<br>encouraging PSPs to use the fraud reporting<br>under the Guidelines to optimise their use of<br>TRA.|The EBA is of the view that the GL will enable PSPs to have<br>high-level information on the usage of any of the<br>exemptions provided for under the RTS on SCA and CSC.|_No change_|

<!-- page 60 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[20]|GL’<br>objectives|One respondent was of the view that<br>statistical data could only provide information<br>on long-term trends rather than specific fraud<br>scenarios and would not help to enhance<br>understanding of changes in fraud patterns on<br>a continuous basis (or in the short term). In the<br>respondent’s view, the required data may help<br>only in assessing the general effectiveness of<br>what PSD2 is intended to achieve (i.e. the level<br>of overall security).|The EBA is of the view that real-time continuous fraud<br>monitoring is for PSPs to undertake. The data required by<br>the GL will provide information on yearly and half-yearly<br>trends. It will enhance understanding of changes in fraud<br>patterns over these periods and help in identifying<br>potential issues specific to firms and specific to particular<br>means of payment.|_No change_|
|[21]|GL’<br>objectives|A number of respondents questioned the link<br>made with the RTS on SCA and CSC and<br>suggested removing the link with the fraud<br>rate calculation and with the monitoring of<br>the use of the TRA exemption. They argued<br>that CAs can access other data, such as<br>annual audit reports, in relation to the RTS on<br>SCA and CSC.|The EBA does not agree that the link to the fraud rate<br>calculation should be completely removed given that<br>supervisory authorities need to have a view on the fraud<br>levels related to the payment services provided. The GL<br>are a tool for these authorities to monitor compliance<br>with PSD2 itself and the technical standards and GL that<br>the EBA has developed in support of the Directive,<br>including the RTS on SCA and CSC. This link is important<br>and we have clarified it in section 3.2 of the Final Report.|_Reference to the RTS on SCA and CSC in section 3.2_<br>_of the report, paragraph 12_|
|[22]|GL’<br>objectives|One respondent encouraged the EBA to<br>include further detail in the GL to ensure<br>accurate and consistent reporting, arguing<br>that the GL as currently drafted (with regard<br>to both the annual and the quarterly reports)<br>do not give the level of granularity required.|The EBA is of the view that not all possible detail can or<br>should be included in the GL, given that the EBA has to<br>strike an appropriate balance between the competing<br>demands of obtaining accurate data and ensuring a<br>proportionate compliance burden for firms. The EBA<br>therefore disagrees with the view that further detail<br>should be included.|_No change_|
|[23]|GL’<br>objectives|While a number of respondents expressed<br>reservations, a large number of respondents<br>supported the publication of aggregate data,<br>mostlyon the basis that it could be a useful|The EBA agrees with the respondents that data should<br>only ever be published in an anonymised form and on a<br>confidential basis. The EBA has therefore emphasised|_Paragraph 15 of section 3.2 of the report clarifies_<br>_that any publication would be of anonymised_<br>_aggregate data_|

<!-- page 61 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||tool for PSPs to benchmark themselves<br>against.<br>A number of respondents, however, queried<br>whether the data published would provide<br>specific information on providers and<br>suggested explicitly stating in the objectives<br>that the statistics made available to the<br>authorities by the PSPs should be treated as<br>confidential and anonymised if/when<br>published.<br>Some respondents also asked that the EBA<br>consult prior to publication with the industry<br>and the ECB on common quality and<br>reporting standards.<br>Some respondents also suggested that reports<br>should be published only once the measures<br>are reliably set up in each Member State.|this anonymity in section 3.2 of the Final Report. The<br>decision on whether or not to publish any data by CAs,<br>the EBA or the ECB would be a decision independent of<br>these GL; it has not been made yet, and no publication is<br>currently envisaged.||
|[24]|GL’<br>objectives|A number of respondents stated that setting<br>up the exchange of fraudulent data (such as<br>ID documents, names, IBANs, phone numbers<br>or other information used for committing<br>fraud) between PSPs, ideally via CAs, should<br>be an objective.|Information exchange between PSPs is not within the<br>scope of the mandate conferred on the EBA in<br>Article 96(6) PSD2, which refers only to reporting from<br>PSPs to the EBA and the ECB. No objective of the kind<br>suggested by the respondent can therefore be added.|_No change_|
|[25]|GL’<br>objectives|One respondent was of the opinion that the<br>objectives should include automated<br>reporting to law enforcement authorities for<br>information purposes.|The EBA is of the view that given the statistical and<br>quantitative nature of the reporting, it is unclear what an<br>automatic link to law enforcement would achieve (or,<br>furthermore, how it could be achieved). Information<br>exchange between the EBA and other EU authorities is<br>not within the scope of the mandate conferred on the<br>EBA in Article 96(6)PSD2,which refers onlyto reporting|_No change_|

<!-- page 62 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||||from PSPs to the EBA and the ECB. No objective of the<br>kind suggested by the respondent can therefore be<br>added.<br>By way of comparison, the EBA would like to refer to the<br>separate mandate conferred on the EBA in PSD2 to<br>develop GL on major incident reporting under PSD2<br>(EBA/GL/2017/10). Here the EU legislators did include in<br>the scope of the mandate a requirement for the EBA and<br>the ECB to share the reports received with other relevant<br>EU authorities, and this is reflected accordingly in the GL.||
|[26]|GL’<br>objectives|One respondent suggested that the objectives<br>should take into account the needs of other<br>European authorities and that the EBA should<br>be clear on how data will be shared across<br>the EEA, what institutions will have access to<br>the data (including EU institutions), in what<br>manner and on what terms.|As expressed in more detail in response to comment [25],<br>Article 96(6) PSD2 specifically requires PSPs to provide<br>data to CAs and for these authorities to provide<br>aggregated data to the EBA and the ECB. There is no<br>mention of further EU authorities and, for this reason,<br>the EBA does not wish to add such an objective.|_No change_|
|[27]|GL’<br>objectives|A number of respondents argued that a<br>harmonised application of requirements<br>across all MS was essential to ensure<br>consistent compliance with the GL and that<br>therefore, this should be explicitly added to<br>the objectives of the GL.|Convergence and harmonisation is the primary objective<br>of the GL and of the EBA more generally. The EBA<br>Regulation specifies the legal standing of GL, including<br>the comply-or-explain procedure and that financial<br>institutions have to make every effort to comply with GL.<br>The EBA therefore sees no need to add an additional<br>objective in this regard.|_No change_|
|[28]|GL’<br>objectives|A number of respondents expressed the view<br>that the design of the fraud reporting<br>requirements should be aligned with the<br>calculation of fraud rates and monitoring<br>articles under the RTS on SCA and CSC and<br>any other relevant EBA GL.|The EBA is of the view that the EBA GL should specify a<br>broad set of data with the required breakdown to<br>provide some read-across with other EBA instruments.<br>Where applicable, the terminology used should be<br>aligned. The EBA would also like to clarify that the same<br>two categories included in the reportingfor thepurpose|_Clarification in paragraph 12 of section 3.2 of the_<br>_report_|

<!-- page 63 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||||of the EBA Guidelines, namely unauthorised transactions<br>and transactions as a result of the manipulation of the<br>payer, should be used to calculate the fraud rate under<br>Article 18 of the RTS on SCA and CSC, as mentioned in<br>paragraph 46 of theEBA Opinion on the implementation<br>of the RTS on SCA and CSC.The EBA has amended<br>section 3.2 of the Final Report to clarify this.||
|[29]|GL’<br>objectives|One respondent highlighted the contradiction<br>between the objective ‘to proactively identify<br>fraud trends for future risk identification and<br>proactive mitigation’ and the Guidelines<br>being a supervisory tool used to understand<br>whether there are market-wide or PSP-<br>specific issues related to fraud, with the<br>former requiring day-to-day monitoring while<br>the latter requires annual reporting.|The EBA is of the view that the statements are not<br>contradictory. While the GL will not enable day-to-day<br>monitoring of fraud trends, the data obtained will enable<br>CAs to identify fraud trends as they emerge over the<br>collection periods and take necessary action. Day-to-day<br>monitoring remains the responsibility of firms. The EBA is<br>of the view that it has reached an appropriate balance<br>between competing demands, by requiring half-yearly<br>reporting of data broken down by quarter to enable the<br>identification of trends intra-year, which can then be<br>acted on by CAs.|_No change_|
|[30]|GL’<br>objectives|One respondent was of the view that the<br>objectives lacked a description of the scope of<br>Article 96(6) PSD2, particularly clarification on<br>whether PSD2 calls for statistical data for<br>macroprudential oversight of payment<br>markets or microprudential supervision of<br>individual PSPs.|The EBA is of the view that the data are for both macro<br>and micro purposes, given the variety of roles of the EBA<br>and the ECB, ranging from supervision of PSPs to market<br>monitoring and oversight of payment systems.|_No change_|
|[31]|GL’<br>objectives|One respondent expressed the view that the<br>EBA had no mandate to collect payment<br>statistics to enhance the oversight of the<br>ESCB of payment systems.|Article 96(6) PSD2 provides that fraud statistics data on<br>means of payments have to be reported to both the ECB<br>and the EBA. These GL are aimed at CAs, who are to<br>provide data to both the EBA and the ECB, but they focus<br>on data mostlyrelevant for regulatoryand supervisory|_Changes include the deletion of country-by-_<br>_country data with the introduction of a new_<br>_homogenous geographical area highlighted in_<br>_Guideline 4.1 and Annex 1._|

<!-- page 64 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||||functions. The EBA, in close cooperation with the ECB,<br>has concluded that the Guidelines do not cover needs<br>that are exclusive to overseers of payment systems and<br>instruments. More detailed data for the exclusive<br>purpose of oversight of payment systems and<br>instruments may be further required by the ECB by<br>means of other legal instruments. The EBA is of the view<br>that Article 96(6) PSD2 provides such a mandate, given<br>that these Guidelines are aimed at CAs, who are to<br>provide data to both the EBA and the ECB. Following the<br>assessment of the consultation responses, the ECB and<br>the EBA agreed that the more detailed and granular data<br>required for oversight purposes would be best covered in<br>the separate and pending ECB Regulations, and that the<br>EBA Guidelines should stay at a higher level. Changes<br>have therefore been made to the final Guidelines.|Guideline 4.1:<br>Payment service providers should report data for<br>transactions that are domestic, cross border<br>within the EEA, and cross-border~~one-leg~~outside<br>the EEA~~by breaking the transactions down per~~<br>~~country for EEA countries, and as an aggregate for~~<br>~~non-EEA countries.~~<br>Annex 1:<br>~~Geographical A~~rea~~1:~~<br>**Domestic;  Cross-border within the EEA; and**<br>Cross-border**outside the EEA**|
|[32]|GL’<br>objectives|A number of respondents expressed concern<br>about the fact that one of the objectives is to<br>assist PSPs with the monitoring of compliance<br>with the requirements of the RTS on SCA and<br>CSC, as these draft GL are linked to Articles 18<br>and 20 of the draft RTS. While such an<br>alignment of definitions and approaches is<br>generally welcomed and may be helpful for<br>PSPs in theory, it is not clear how this would<br>work in practical terms. The respondents<br>were of the view that the proposed linking of<br>the two issues might, in practice, add an<br>unwelcome element of complexity to what<br>should be a standard regulatory reporting<br>exercise.|The EBA has reflected on the question of the relationship<br>with the RTS on SCA and CSC and agrees that a direct link<br>for PSPs with the RTS as an objective might have<br>unintended consequences, as practical considerations<br>may vary. The EBA is, however, of the view that such a<br>link should remain for CAs as well as the EBA. Indeed, the<br>Guidelines aim to contribute to CAs’ supervision of PSPs’<br>application of, and compliance with, the RTS for CAs. The<br>GL also aim to contribute to providing information on the<br>use of exemptions and the application of SCA in the<br>context of the EBA review of the RTS, scheduled for<br>18 months after its date of application. In addition, the<br>categories of transactions to be taken into account for<br>the purpose of calculating the fraud rate are the same as<br>those defined in Guideline 1 and mentioned in paragraph<br>46 of theEBA Opinion on the implementation of the RTS|_Clarification_<br>_provided_<br>_in_<br>_paragraph 12_<br>_of_<br>_section 3.2._|

<!-- page 65 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||||on SCA and CSC.Both are specified in paragraph 12 of<br>section 3.2 of the Final Report. See also comments [21]<br>and [28]||
|[33]|GL’<br>objectives|One respondent argued that if the Guidelines<br>were for informational and statistical<br>purposes, the required information would be<br>far too detailed. The respondent also stated<br>that if the objectives of the Guidelines were<br>to contribute to improving the strategies of<br>PSPs for handling fraud, the proposed data<br>breakdown could be considered appropriate.|The EBA is of the view that these GL have two objectives:<br>(i) to provide statistical information to supervisors and (ii)<br>to enhance the awareness of PSPs and help them<br>improve their strategies for handling fraud. In order to<br>find a more proportionate balance between these two<br>objectives, the EBA has reviewed the data breakdown<br>required in Annex 2 and Guideline 7.|_Guideline 7:_Data breakdown<br>7.1 For**e-money** **payment transactions**~~e-money~~<br>~~transactions~~<br>~~a~~s<br>defined<br>in<br>Directive<br>2009/110/EC, the payment service provider<br>should provide data in accordance with Data<br>Breakdown**~~F~~**~~A~~in Annex 2~~and Data~~<br>~~Breakdown E in Annex 3.~~<br>7.2 When providing data on e-money**payment**<br>transactions, the payment service provider<br>should cover e-money~~account~~payment<br>transactions<br>a. where the payer’s PSP is identical to that<br>of the payee; and<br>b. where<br>a<br>card<br>with<br>an<br>e-money<br>function**ality**is used.<br>7.3 The payment service provider for the purpose<br>of**e-money payment transactions**~~e-money~~<br>~~transactions s~~hould report data on volumes<br>and values of all payment transactions, as<br>well as volumes and values of fraudulent<br>payment transactions~~(net and gross),~~with<br>the following breakdowns:<br>a. geographical perspective,<br>b. payment channel,<br>c.<br>authentication method,<br>d. reason<br>for<br>authentication<br>choice<br>(referring to the exemptions to strong<br>customer authentication detailed**in**<br>~~under~~Chapter 3 of the Regulatory|

<!-- page 66 -->

##### **Reference Response Summary of responses received EBA analysis and feedback number reference**

|**Am**|**endments to the proposals**|
|---|---|
||Technical Standards on Strong customer<br>authentication and common and secure<br>communication,**Commission Delegated**<br>**Regulation**<br>**(EU)**<br>**2018/389**<br>~~EBA/RTS/2017-02)~~, and<br>e. fraud types.<br>~~For the purpose of quarterly reporting, the~~<br>~~payment service provider executing e-~~<br>~~money transactions is not required to~~<br>~~report the data specified in points (d) and~~|
||~~(e) of Guideline 7.3 nor data on net~~<br>~~fraudulent payment transactions.~~|
|7.4|For money remittance services, the<br>payment service provider should provide<br>data in accordance with Data Breakdown<br>**~~G~~**~~B~~in Annex 2~~and Data Breakdown F in~~<br>~~Annex 3~~**and as specified**in~~line with the~~|
||Guideline 1.3. The payment service|
||provider offering these services should<br>report data on volumes and values of all|
||payment transactions and fraudulent<br>payment transactions~~(net and gross)~~in<br>~~line with~~Guideline 2.1 and with**the**<br>geographical~~breakdown~~**~~p~~erspective**.|
|7.5|When<br>providing<br>payment<br>initiation|
||services, the payment service provider<br>should provide data in accordance with<br>Data Breakdown**~~G~~**~~C~~in Annex 2~~and G in~~|
||~~Annex 3.~~The payment service provider|
||should report the executed payment|
||transactions it initiated and the executed|
||fraudulent transactions~~(net and gross) i~~t<br>initiated,both in volume and value.|

<!-- page 67 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||||7.6<br>For those payment transactions that<br>qualify under Data Breakdown**~~G~~**~~C~~in Annex<br>2~~and G in Annex 3,~~ **the payment service**<br>**provider** ~~PSPs~~offering payment initiation<br>services should record and report data on<br>volumes and values with the following<br>breakdowns:<br>a. geographical perspective,<br>b. payment instrument,<br>c.<br>payment channel, and<br>d. authentication method.<br>~~For the purpose of quarterly reporting, the~~<br>~~payment~~<br>~~service~~<br>~~provider~~<br>~~offering~~<br>~~payment initiation services is not required~~<br>~~to provide data under point (b) of~~<br>~~Guideline 7.7.~~<br>**7.7**<br>**A payment service provider that does not**<br>**manage the account of the payment**<br>**service user but issues and executes card-**<br>**based payments (a card-based payment**<br>**instrument issuer) should provide data**<br>**both in volumes and values, in accordance**<br>**with Data Breakdown C and/or E in Annex**<br>**2. When such data are provided, the**<br>**provider should ensure that no double-**<br>**reporting occurs.**<br>7.8<br>The payment service provider offering<br>credit transfer and card**based**payment<br>~~based s~~ervices should provide data**in**<br>**accordance**<br>**with**<br>~~included~~<br>~~in~~<br>Data<br>Breakdowns**A, C and D**~~D1, D3 and D4~~in<br>Annex 2~~and Data Breakdown H1, H3 and~~<br>~~H4 in Annex 3,~~dependingon thepayment|

<!-- page 68 -->

##### **Reference Response Summary of responses received EBA analysis and feedback number reference**

|**Amend**|**ments to the proposals**|
|---|---|
||instrument used for a given payment<br>|
||transaction as well as the role of the|
||payment service provider. The data|
||include:|
|a.|geographical~~breakdown~~**~~p~~erspective**,|
|b.|payment channel,<br>|
|c.|authentication method,|
|d. <br>|reason for authentication (referring to<br>exemptions to strong customer<br>authentication detailed under Chapter 3<br>of the RTS on SCA and CSC),<br>|
|e.|fraud types,|
|f.|**card function for** **Data Breakdowns** **C**<br>**and D**, and|
|g.|payment transactions initiated via a|
||payment initiation service provider**for**<br>**Data Breakdown D**.<br>~~For the purpose of quarterly reporting the~~<br>~~payment service provider is not required to~~<br>~~provide the data listed under points c), d)~~|
||~~and e).~~|
|7.9|The payment service provider should<br>provide data**in accordance with**~~included~~|
||~~in~~Data Breakdown**~~A~~**~~D1~~in Annex 2~~for~~|
||~~annual reporting and Data Breakdown H1~~|
||~~in Annex 3 for quarterly reporting~~for all|
||payment transactions and fraudulent|
||payment transactions executed using|
||credit transfers.|
|**7.10 **|**The payment service provider should**|
||**provide data in accordance with Data**|
||**Breakdown C in Annex 2 for all payment**|
||**transactions and fraudulentpayment**|

<!-- page 69 -->

##### **Reference Response Summary of responses received EBA analysis and feedback number reference**

|**Amend**|**ments to the proposals**|
|---|---|
|**a. **|**transactions executed using direct debits.**<br>**The data include:**<br> **geographical perspective,**|
|**b. **|**channel through which consent was**<br>**given, and**<br>|
|**c.**|**fraud types.**|
|7.11|The payment service provider should<br>provide data~~included in~~**in accordance**<br>**with**Data Breakdown**C**~~D3~~in Annex 2~~for~~<br>~~annual reporting and Data Breakdown H3~~|
||~~in Annex 3 for quarterly reporting~~for all<br>~~the p~~ayment transactions on the~~sending~~<br>**issuer**side where a**payment**card was<br>used and the payment service provider|
||was the payer’s payment service provider.|
|7.12|The payment service provider should<br>provide data~~included~~in**accordance with**<br>Data Breakdown~~D4~~in Annex 2~~for annual~~<br>~~reporting and Data Breakdown H4 in Annex~~|
||~~3 for quarterly reporting~~for all payment|
||transactions on the~~receiving~~**~~a~~cquiring**<br>side where a**payment**card was used and<br>the payment service provider~~is~~**was**the<br>payee’s payment service provider.|
|**7.13 **|**The payment service provider providing**<br>**data in accordance with Data Breakdown**|
||**A to D and Data Breakdown F in Annex 2**|
||**should report all losses due to fraud per**|
||**liability bearer during the reporting**<br>**period.**<br>~~The payment services provider PSP should~~<br>~~provide data in Data Breakdown D2 in~~|
||~~Annex 2 for annual reporting and Data~~|

<!-- page 70 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||||~~Breakdown H2 in Annex 3 for quarterly~~<br>~~reporting for all payment transactions and~~<br>~~fraudulent payment transactions executed~~<br>~~using direct debits. Data included are less~~<br>~~detailed than for credit transfers and card~~<br>~~based payment based services.~~<br>**7.14 The payment service provider reporting**<br>**card payment transactions in accordance**<br>**with Data Breakdowns C and D in Annex 2**<br>**should exclude cash withdrawals and cash**<br>**deposits.**<br>**7.15 The payer’s payment service provider**<br>**(issuer) should provide data included in**<br>**Data Breakdown E in Annex 2 for all cash**<br>**withdrawals**<br>**and**<br>**fraudulent**<br>**cash**<br>**withdrawals through apps, at ATMs, at**<br>**bank counters and retailers (‘cash back’)**<br>**using a card.**|

#### **Feedback on responses to question 2**

|[34]|Clarity on<br>the link<br>between<br>fraudulent<br>categories<br>and the<br>breakdow<br>n by fraud<br>types|A number of respondents were of the view<br>that further clarity on the link between the<br>fraudulent payment transactions that have to<br>be reported under these GL, as defined in<br>GL 1.1 and 8.1, and the fraud types that are<br>required in different sections of Annex 2<br>should be provided (e.g. four types are listed<br>under section A, Table 5).<br>Some respondents also argued that further<br>clarity with regard to the link between GL 1.1<br>and 1.6(i) and (ii) should also be provided.|The EBA agrees that the link could have been clearer.<br>Therefore, a number of changes were made as a result to<br>Guideline 1.6 and Annex 2.|Guideline 1.6:<br>c)‘Modification of a payment order by the<br>fraudster’**is a type of unauthorised transaction**<br>**as defined in Guideline 1.1(a) and**refers to**a**<br>**situation**where the fraudster intercepts and<br>modifies a legitimate payment order at some<br>point during the electronic communication<br>between the payer’s device and the payment<br>service provider (for instance through malware or<br>attacks allowing attackers to eavesdrop on the|
|---|---|---|---|---|

<!-- page 71 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||||communication<br>between<br>two<br>legitimately<br>communicating<br>hosts<br>(man-in-the<br>middle<br>attacks)) or modifies the payment instruction in<br>the payment service provider’s system before the<br>payment order is cleared and settled;<br>d)‘Issuance of a payment order by the fraudster’<br>**is a type of unauthorised transaction as defined**<br>**in Guideline 1.1(a) and**refers to**a situation**where<br>a fake payment order is issued by the fraudster<br>after<br>having<br>obtained<br>the<br>payer’s/payee's<br>sensitive payment data through fraudulent<br>means.|
|[35]|Scope and<br>definition<br>of the GL|With reference to the TRA and the reason for<br>authentication choice reporting, some<br>respondents queried whether it was possible<br>to separate out the payment instruments for<br>the TRA calculation (e.g. private cards versus<br>bank cards, digital wallet versus card) to<br>enable the exemption from SCA to apply<br>depending on the payment instrument.|The EBA is of the view that any further breakdown on<br>authentication would not be proportionate and would<br>result in the GL creating an excessive burden. The EBA<br>also notes that the RTS on SCA and CSC do not require<br>any such breakdown and distinguish only between credit<br>transfers and card payment transactions.|_No change_|
|[36]|Scope of<br>the GL|One respondent queried whether a fraud<br>when opening a payment instrument (‘false<br>customer’) was within the scope of GL on<br>fraud reporting or whether they covered only<br>fraud when a ‘real’ customer contested a<br>payment transaction.|The GL cover payment transactions that are fraudulent<br>that were unauthorised or the result of the manipulation<br>of the payer. The GL do not cover the setting up of a<br>payment account. Furthermore, the GL do not require<br>reporting on cases where the payer is the fraudster.|_No change_|
|[37]|Scope of<br>the GL|One respondent queried the categorisation of<br>revolving cash reserve dissociated from a<br>card.|The EBA agrees that further clarity was needed with<br>regard to the fraud types included in Annex 2. The EBA<br>has made a number of changes to clearly align those<br>types with the definition;it is an ancillaryservice to the|_No change_|

<!-- page 72 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||||provision of payment services and therefore need not<br>be reported.||
|[38]|Scope of<br>the GL|Another respondent queried whether credit<br>repayments and money recovery were within<br>the scope of the GL.|The GL cover all payment transactions that have been<br>executed and/or acquired (whether or not they have<br>been initiated by a different PSP). The EBA is therefore of<br>the view that credit repayments and money recovery are<br>within the scope of the GL and are to be included<br>providing payment transactions were executed to carry<br>out those repayments and recovery. Similarly, payment<br>transactions executed to refund a customer are included.|_No change_|
|[39]|Clarifying<br>fraud<br>types|One respondent suggested clarifying the<br>fraud types to be reported in relation to the<br>definition of ‘fraudulent payment<br>transaction’.|The EBA agrees that further clarity was needed with<br>regard to the fraud types included in Annex 2. The EBA<br>has made a number of changes to clearly align those<br>types to the categories provided in Guideline 1.1. See<br>also comment [34]|_Guideline 1.6(h) on manipulation of the payer has_<br>_been deleted and former Guideline 1.1(c) (now_<br>_1.1.(b)) has been redrafted as follows:_<br>‘payment transactions made as a result of the<br>payer being manipulated**by the fraudster to issue**<br>**a payment order, or to give the instruction to do**<br>**so to the payment service provider, in good faith,**<br>**to a payment account it believes belongs to a**<br>**legitimate payee (‘manipulation of the payer’)**.’<br>_Changes to the sub-categories of fraud type in_<br>_Annex 2, Data breakdowns A to D and F._|
|[40]|Clarity of<br>definitions|One respondent argued that many areas of<br>the GL were open to different interpretations,<br>encouraging the EBA to provide greater<br>clarity on definitions for each of the data<br>elements being sought, as well as further<br>guidance on reporting.|With regard to the terminology that is used and defined<br>in PSD2, the GL cannot legally provide any further<br>clarification, and therefore no changes were made. With<br>regard to other terminology, the EBA agrees that some<br>terminology used needed to be clearer, in particular with<br>regard to the definition of ‘fraud’. As a result, the<br>definition of ‘manipulation of the payer’ has been refined|_Guideline 1.6(h) on manipulation of the payer has_<br>_been deleted and former Guideline 1.1(c) (now_<br>_1.1.(b)) has been redrafted as follows:_<br>‘payment transactions made as a result of the<br>payer being manipulated**by the fraudster to issue**<br>**a payment order, or to give the instruction to do**<br>**so to thepayment serviceprovider, ingood faith,**|

<!-- page 73 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||||in Guideline 1.1(b) and Guideline 1.6(h) has been<br>deleted.|**to a payment account it believes belongs to a**<br>**legitimate payee (‘manipulation of the payer’)’**.|
|[41]|The<br>inclusion<br>of the<br>categories<br>of ‘payer<br>being the<br>fraudster’<br>and<br>‘fraudulent<br>transactio<br>n due to<br>the<br>manipulati<br>on of the<br>payer’|A number of respondents were of the view<br>that the focus of the GL should be on<br>unauthorised transactions only.<br>In the view of these respondents, for the<br>purposes of fraud reporting within the scope<br>of PSD2, the inclusion of transactions carried<br>out by the genuine account holder acting<br>fraudulently or being manipulated would<br>distort any assessment of the effectiveness of<br>using SCA.<br>For example, they argued that where the<br>payer/genuine account holder has acted<br>fraudulently, otherwise known as first party<br>fraud, this would not demonstrate the<br>effectiveness of the customer authentication<br>method undertaken by the PSP.<br>Respondents argued that the same principle<br>applied to the manipulation of the payer,<br>commonly recorded in the UK as APP<br>(authorised push payments).<br>Reasons for excluding these types of fraud<br>included:<br><br>The manipulation targets only the payer<br>as an individual person; the payment<br>transaction itself is not affected, so such<br>fraudulent actions (fraudulent actions<br>prior topayments)do not fall within the|As stated in the CP, the EBA is of the view that recording<br>all types of fraud is very important in order to be able to<br>identify whether the types of fraud used evolve, but also<br>to be able to identify the efficiency of regulatory<br>intervention (e.g. the requirement to use SCA) for each<br>type of fraud. That being said, the EBA has reflected on<br>the comments and has reached the view that fraud<br>where the payer was the fraudster (also known as first<br>party fraud) should not be included, on the basis that it<br>does not reflect on the effectiveness of payment<br>systems.<br>The EBA, however, remains of the view that manipulation<br>of the payer is a relevant category for assessing such<br>effectiveness. Indeed, such fraud cases are caused by a<br>third party manipulating a payer into making a payment<br>and it is, at least partially, the responsibility of the PSP to<br>identify such cases. This is particularly the case with<br>regard to the use of transaction monitoring systems, and<br>in particular TRA. This is of particular concern to the EBA<br>given that this type of fraud has significantly increased.<br>The EBA acknowledges that the data for the two<br>categories of fraud listed in Guidelines 1.1(a) and 1.1(b)<br>may not be equally reliable and comparable at the outset<br>and that it may take time for the data set on<br>manipulation of the payer to mature.|_Guideline 1.6(h) has been deleted_<br>~~payment transactions made and authorised by~~<br>~~the payer that acted dishonestly or by~~<br>~~misrepresentation, whether or not with intent to~~<br>~~make a gain for himself or another, and that~~<br>~~denies~~<br>~~having~~<br>~~authorised~~<br>~~the~~<br>~~payment~~<br>~~transaction;~~<br>_Former Guideline 1.1(c) (now 1.1.(b)) has been_<br>_redrafted as follows:_<br>‘payment transactions made as a result of the<br>payer being manipulated**by the fraudster to issue**<br>**a payment order, or to give the instruction to do**<br>**so to the payment service provider, in good faith,**<br>**to a payment account it believes belongs to a**<br>**legitimate payee (‘manipulation of the payer’)**.’<br>_Changes to the sub-categories of fraud type in_<br>_Annex 2, Data breakdowns A to D and F._|

<!-- page 74 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**<br>**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|
|||scope of PSD2, and the transactions will in<br>fact have been executed correctly.<br><br>It would be impossible for PSPs to prevent<br>those fraud activities by means of SCA or<br>by authentication means with even higher<br>security standards.<br><br>PSPs do not have information on those<br>types of fraud and would not be able to<br>provide data. It is very difficult to identify<br>where<br>the<br>exact<br>origin<br>of<br>social<br>engineering is. Although they are morally<br>and ethically questionable, counting these<br>transactions as fraudulent would increase<br>the fraud rate associated with a payment<br>service.||
|||<br>Identification of social engineering-based<br>frauds often takes place a considerable<br>time after the fraud has taken place, and<br>these<br>frauds<br>may<br>therefore<br>be<br>underreported as a result.<br><br>The burden imposed on PSPs seems<br>disproportionate. So-called ‘CEO fraud’,<br>for example, is in the respondents’<br>opinion not payment fraud, but a fraud<br>scheme using social engineering, similar<br>to fraud types such as the so-called<br>‘grandchild fraud’.||
|||<br>Such transactions are not covered by<br>Article 96(6) PSD2.||

<!-- page 75 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||If the EBA keeps the payer manipulation<br>category, one of the respondents suggested<br>that it clarify that this refers only to<br>manipulation of systems or mechanisms<br>applied or controlled by a PSP.|||
|[42]|Scope of<br>the GL|A number of respondents specifically<br>suggested that the definition in the GL<br>exclude (operational) errors.|The EBA agrees with the respondent and would like to<br>highlight that operational errors are not covered by the<br>GL. However, the EBA is not of the view that this needs<br>to be explicitly reflected in the definition.|_No change_|
|[43]|Scope of<br>the GL|One respondent was of the view that fraud<br>reporting would be more meaningful if the<br>data collection was based on the correlation<br>between the fraudulent event, the payment<br>instrument and the specific channel used.|The EBA notes that the breakdown of data includes fraud<br>types and also cross-referencing distinguishing between<br>remote and non-remote transactions. In addition, the<br>EBA notes that the GL specify different breakdowns<br>depending on the instrument used. The EBA is therefore<br>of the view that such correlations are made to the extent<br>possible.|_No change_|
|[44]|Scope of<br>the GL|One respondent queried whether mule<br>accounts were within the scope of the GL or<br>not.|The GL include all executed fraudulent payment<br>transactions. If payment transactions from a mule<br>account are fraudulent in accordance with the definition<br>provided in Guideline 1.1, these transactions should be<br>included in the reporting.|_No change_|
|[45]|Definition<br>of delayed<br>debit cards|One respondent queried the definition of a<br>‘delayed debit card’.|‘Delayed debit card’ in the EBA GL has the same meaning<br>as in the ECB Regulation on payment statistics, namely ‘a<br>card enabling cardholders to have their purchases<br>charged to an account with the card issuer, up to an<br>authorised limit with the balance on the account settled<br>in full at the end of a pre-defined period’. This is<br>commonly referred to as a ‘charge card’.|_No change_|

<!-- page 76 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[46]|Definition<br>of fraud|One respondent suggested that the EBA<br>review the definitions of ‘fraud’ provided in<br>Guideline 1 to ensure that they are complete<br>and encompass all fraud types on which PSPs<br>must report.|In Guideline 1.1, the EBA identifies two categories of<br>fraudulent transactions. The EBA cross-referenced<br>existing fraud types used in the industry and on that basis<br>identified a number of sub-categories within the<br>category of unauthorised transactions, detailed in the<br>data breakdown in Annex 2.|_Guideline 1.6(h) has been deleted_<br>~~payment transactions made and authorised by~~<br>~~the payer that acted dishonestly or by~~<br>~~misrepresentation, whether or not with intent to~~<br>~~make a gain for himself or another, and that~~<br>~~denies~~<br>~~having~~<br>~~authorised~~<br>~~the~~<br>~~payment~~<br>~~transaction;~~<br>_Former Guideline 1.1(c) (now 1.1.(b)) has been_<br>_redrafted as follows:_<br>‘payment transactions made as a result of the<br>payer being manipulated**by the fraudster to issue**<br>**a payment order, or to give the instruction to do**<br>**so to the payment service provider, in good faith,**<br>**to a payment account it believes belongs to a**<br>**legitimate payee (‘manipulation of the payer’)**.’<br>_Changes to the sub-categories of fraud type in_<br>_Annex 2, Data breakdowns A to D and F_|
|[47]|Fraud rate<br>under the<br>RTS on SCA<br>and CSC|A number of respondents argued that<br>counting other transactions in addition to<br>unauthorised transactions as fraudulent<br>would increase the fraud rate associated with<br>a payment service and hinder the PSP’s ability<br>to exempt certain transactions from SCA,<br>even though the so-called ‘fraudulent<br>transaction’ had been subject to SCA.|The Guidelines include two categories of fraudulent<br>payment transactions. While these categories are<br>defined for the purpose of the Guidelines, there is a link<br>with the RTS on SCA and CSC, as detailed in paragraph 12<br>of<br>section 3.2<br>of<br>the<br>Final<br>Report.<br>See<br>also<br>comments [21], [28] and [32].<br>The EBA adds that, given the wording ‘unauthorised or<br>fraudulent’ in PSD2 and the RTS on SCA and CSC, the EBA<br>is of the view that the calculation should include both<br>categories of fraud,as explained inparagraph 46 of the|_No change_|

<!-- page 77 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||||EBAOpinion on the implementation of the RTS on SCA<br>and CSC.||
|[48]|Geographi<br>cal scope<br>of the GL|One respondent argued that transactions<br>where the payee is resident outside the EEA<br>or where the POS is deployed outside the EEA<br>are ‘one-leg-out’ transactions and that such<br>cases should be reflected in the definitions.|The EBA notes that one-leg-out transactions are included<br>in transactions outside the EEA, as defined in<br>Guideline 1.1(f) (former Guideline 1.1(e)). The EBA<br>agrees that the distinction regarding geographical area<br>was not clear. Therefore, the requirements regarding the<br>geographical area and the corresponding Guideline 4.1<br>have been refined to clearly distinguish between one-leg-<br>out transactions, cross-border transactions within the<br>EEA and domestic transactions as defined in Annex 1.|_Guideline 4.1:_<br>Payment service providers should report data for<br>transactions that are domestic, cross border<br>within the EEA, and cross-border~~one-leg~~outside<br>EEA~~by breaking the transactions down per~~<br>~~country for EEA countries, and as an aggregate for~~<br>~~non-EEA countries.~~<br>_Annex 1:_<br>~~Geographical A~~rea~~1:~~<br>**Domestic;  Cross-border within the EEA; and**<br>Cross-border**outside the EEA**|
|[49]|Definition|One respondent asked the EBA to further<br>clarify what is meant by ‘executed’ in the<br>context of a transaction.|The term ‘executed’ should be understood in the sense<br>of PSD2, i.e. when the account servicing payment service<br>provider (ASPSP) has processed (or acquired) the<br>payment transaction and the funds have been<br>transferred to the payee’s PSP. Guideline 1.2 now<br>includes a reference to acquiring also.|_Guideline 1.2:_<br>For the purposes of**Guideline**~~paragraph~~1.1<br>above, the payment service provider**(including**<br>**the payment issuer where applicable)**should<br>report only payment transactions that have been<br>initiated and executed**(including acquired where**<br>**applicable)**|
|[50]|Definition|One respondent requested a more detailed<br>description of fraud where the payer has<br>acted fraudulently.|As stated in the response to comment [41], this category<br>is no longer to be reported under the Guidelines.|_Guideline 1.1.b deleted_|
|[51]|Fraud<br>types|Some respondents considered that, given that<br>fraud was dynamic, adding an ‘other’|The EBA has reflected on these suggestions and has<br>decided not to include an ‘other’ categoryon the basis|_No change_|

<!-- page 78 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||category to the fraud types in Annex 2 would<br>be appropriate.<br>Other respondents preferred the adoption of<br>a broad approach to the categories to ensure<br>that all future forms of fraudulent payment<br>transactions would be included in the<br>reporting.|that adding such a category would lead to a risk of<br>skewing the data and making the statistics less<br>understandable. The EBA agreed with those respondents<br>who favoured a broader approach to the definition of the<br>categories of fraud types.||
|[52]|Scope|One respondent was of the view that the GL<br>should clarify the link and connection with<br>sensitive payment data under PSD2.|The EBA notes that ‘sensitive payment data’ is defined by<br>PSD2 and cannot be further clarified in the GL. In<br>addition, rather than focusing on qualitative data, the GL<br>focus on payment transactions and related quantitative<br>data.|_No change_|
|[53]|Definition<br>and fraud<br>types|Some respondents suggested customising the<br>definitions and breakdown of types of fraud<br>for each payment instrument.|The EBA considered these comments and reached the<br>view that for the purpose of ensuring the consistency and<br>transparency of the GL, they should include general<br>categories regardless of the instrument or type of<br>service. However, the EBA agrees that the link between<br>these two categories and the sub-categories of named<br>fraud types in Annex 2 was not always clear. The EBA has,<br>as a result, refined and updated these fraud types. The<br>fraud types are specific to each payment instrument.|_Changes to the fraud type sub-categories in Annex_<br>_2, Data breakdowns A to D and F_|
|[54]|Scope and<br>definition|One respondent encouraged the EBA to<br>clarify in the fraud-type section that any<br>disputes between payer and payee with<br>respect to the underlying business<br>transaction should not be considered fraud or<br>fraudulent transaction.|The EBA agrees that a dispute is not synonymous with<br>fraud but is not of the view that this specifically needs to<br>be reflected in the categories of fraud defined in<br>Guideline 1.1.|_No change_|

<!-- page 79 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[55]|Scope and<br>relation<br>with the<br>RTS on SCA<br>and CSC|Some respondents argued that the only<br>reasonable definition of ‘fraudulent payment<br>transactions’ to be counted to calculate the<br>fraud levels for the TRA exemption were<br>those related to the security features of the<br>means of payment and, specifically, those<br>situations in which the legitimate payer did<br>not authorise the execution of payment.<br>These are defined in PSD2 (Article 74) as<br>‘unauthorised payment transactions’ where<br>the payments result from the ‘loss, theft or<br>misappropriation of a payment instrument’.<br>Irrespective of whether the EBA decides to<br>maintain a broader definition of ‘fraudulent<br>payment transaction’ for reporting purposes,<br>it should be clarified that this definition does<br>not apply for the purposes of Articles 18 and<br>20 of the RTS on SCA and CSC (i.e. for the<br>calculation of ETV fraud thresholds for TRA).|The EBA disagrees that only unauthorised transactions<br>relate to the security features of the means of payment<br>and indeed is of the view that manipulation of the payer<br>also relates to those features. The EBA, however, agrees<br>that the payer being the fraudster himself would be of a<br>different nature and this type of fraud has therefore been<br>excluded. See the response to comment [41].|_See the response to comment [41] in reference to_<br>_the deletion of former Guideline 1.1.b_|
|[56]|Definition|A number of respondents asked the EBA to<br>clarify the definition of ‘manipulation of the<br>payer’ to ensure that data are comparable.<br>Some suggested including specific examples<br>or user stories to further mitigate that risk.<br>One respondent specifically suggested that<br>the definition could have three characteristics:<br>(a) the payer instructs payment in good faith<br>at the time of payment; (b) at the time of<br>payment, the payer confirms the payment<br>destination; and (c) (possibly) the fraudster|The EBA has provided some clarification of the definition<br>but is not of the view that further detail should be<br>provided.<br>See also comment [41].|_See the response to comment [41] in reference to_<br>_the deletion of former Guideline 1.1(b)_<br>_Guideline 1.6(h) on manipulation of the payer has_<br>_been deleted and former Guideline 1.1(c) (now_<br>_1.1.b) has been redrafted as follows:_<br>‘payment transactions made as a result of the<br>payer being manipulated**by the fraudster to issue**<br>**a payment order, or to give the instruction to do**<br>**so to the payment service provider, in good faith,**<br>**to a payment account it believes belongs to a**<br>**legitimate payee (‘manipulation of the payer’)**.’|

<!-- page 80 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||impersonates a payee or the payee himself is<br>fraudulent.|||
|[57]|Fraud<br>categories|One respondent was of the view that an<br>additional category for payee fraud should be<br>added (i.e. merchant fraud, where, for<br>example, a seller (payee) may advertise goods<br>at an attractively low price without actually<br>having any such goods or any intention to<br>deliver them). These sorts of frauds, which<br>originate with the payee, tend to occur less<br>frequently than attacks on the payer’s<br>accounts, but can be significant in terms of<br>financial impact, and deserve their own<br>category.|As highlighted in the response to comment [41], the EBA<br>has reached the view that cases where the payer himself<br>is fraudulent (also known as first party fraud) should be<br>excluded from the reporting, on the basis that such fraud<br>does not reflect on the effectiveness of payment<br>systems. In a consistent manner, the EBA is of the view<br>that fraud on the part of the payee should also be<br>excluded, unless the fraud has occurred through the use<br>of a means of payment.|_No change_|
|[58]|Practical<br>specificati<br>ons|More detailed definitions are needed for<br>various terms that are used, for example<br>‘Transactions initiated electronically’, ‘remote<br>card-based payments’, ‘MOTO’, ‘paper<br>based’.|The EBA notes that the terms ‘MOTO’ and ‘paper-based’<br>have been removed from the Guidelines, on the basis<br>that the breakdown of non-electronic payment<br>transactions was not relevant for the purpose of this<br>statistical data collection and reporting, as the scope of<br>PSD2 is limited to electronic payment transactions. The<br>EBA is unable to define ‘Transactions initiated<br>electronically’ or ‘remote card-based payments’ because<br>they are defined by PSD2 itself.|_The sub-categories of MOTO and paper-based_<br>_payments_<br>_under_<br>_non-electronic_<br>_payment_<br>_transactions have been removed from Annex 2_|
|[59]|Scope and<br>relation<br>with the<br>RTS on SCA<br>and CSC|One respondent argued that the fraud rate<br>definition should be left to the PSP in<br>accordance with Article 17 of the final draft<br>RTS on SCA and CSC, whereas implicitly the<br>fraud rate is defined by this CP.|The EBA disagrees and is of the view that PSD2 refers to<br>‘unauthorised or fraudulent’ transactions and that this is<br>term is linked to the scope of the Guidelines and includes<br>both unauthorised transactions and manipulation of the<br>payer, as explained in paragraph 12 of section 3.2 of the<br>Final Report. See the responses to comments [47] and<br>[55].|_Clarification provided in section 3.2 of the report,_<br>_paragraph 12_|

<!-- page 81 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[60]|Fraud<br>types|A number of respondents suggested that the<br>fraud types should be aligned with those used<br>internationally by the industry.<br>These respondents pointed out that actual<br>fraud-type codes used by payment schemes<br>are:<br>Lost/Stolen<br>Never Received Issue<br>Fraudulent Application<br>Counterfeit Card Fraud<br>Account Takeover Fraud<br>Card Not Present Fraud<br>Multiple Imprint Fraud<br>Bust-out Collusive Merchant|The EBA is of the view that the sub-categories (fraud<br>types) in the data breakdown are, wherever possible and<br>to the extent compatible with PSD2, aligned with the<br>terminology and main categories used by the industry.<br>Nevertheless, the EBA has identified some areas where<br>improvements could be made. For instance, for the card<br>fraud breakdown, the category ‘Card details theft’ has<br>been added. The EBA has also made changes to the fraud<br>types to align them with the general categories in<br>Guideline 1.1. See the response to comment [46].|_Changes to the sub-categories of fraud type in_<br>_Annex 2, Data breakdowns A to D and F_|
|[61]|Definition|One respondent queried the relationship<br>between the definition of fraud in the EBA GL<br>and the definition used by the UK Financial<br>Conduct Authority, explaining that the EBA<br>definition was broader and less specific and<br>that it did not specifically include account<br>takeover or fraud related to authorised push<br>payments.<br>The same respondent also noted that the EBA<br>CP refers to ‘payment transactions that have<br>been initiated and executed’ and does not<br>expressly include ‘acquired’.<br>Finally, while the EBA GL indicate that fraud<br>reportingshould applyto_all_ payment types,|The EBA is of the view that the reference to manipulation<br>of the payer includes the specific category ‘authorised<br>push payment’ applicable to credit transfers in the UK.<br>The EBA notes that such terminology could not be<br>replicated at European level, as it is not a concept that is<br>easily understood and/or applicable outside of the UK<br>and does not necessarily reflect available technical<br>solutions. The EBA has therefore not followed the<br>suggestion to amend the GL.<br>By contrast, the EBA agrees with the comment about the<br>absence of ‘acquired’ and has remedied this by amending<br>the definition in Guideline 1.2, as mentioned in the<br>response to comment [49].|_Guideline 1.2:_<br>‘For the purposes of Guideline 1.1 above, the<br>payment service provider**(including the payment**<br>**instrument issuer where applicable)**should<br>report only payment transactions that have been<br>initiated and executed**(including acquired where**<br>**applicable)**.”|

<!-- page 82 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||but only certain payment types are listed, it is<br>the respondent’s view that the Guidelines<br>include only some types.|Finally, the GL include all payment types and the EBA<br>clarifies that, for instance, ‘instant payments’ are a sub-<br>category of credit transfers and should therefore be<br>reported there.||
|[62]|Scope|One respondent expressed the view that each<br>PSP should report only the fraud that it is<br>currently experiencing and a statement to<br>this effect in the GL would be welcome.|The EBA agrees with this principle and is of the view that<br>it has followed it in the data breakdowns.|_No change_|
|[63]|Fraud<br>types|One respondent argued that it would be<br>helpful if the fraud types were aligned with<br>the fraud types identified in other payment<br>industry initiatives.|As mentioned in comments [46] and [60], the EBA has<br>done so to the extent possible in the framework of PSD2<br>and other relevant EU regulations and directives. In<br>general, however, a number of such initiatives exist<br>across the EU, each of which uses slightly different<br>definitions. So it would be impossible for the EBA to align<br>its terms with all of them at the same time and in every<br>detail.|_Changes to the sub-categories of fraud type in_<br>_Annex 2, Data breakdowns A to D and F_|
|[64]|Definition|A number of respondents queried the<br>meaning of the definition of ‘executed’<br>payments. More specifically, they queried<br>whether funds that are blocked after leaving<br>the payer’s account but before they either<br>leave the PSP or arrive in the payee’s account<br>should be considered executed or not.|In the EBA’s view, in line with PSD2, a payment cannot be<br>deemed ‘executed’ if the payment transaction was<br>blocked. The EBA considers there to be no need for<br>further explanation and has therefore not amended the<br>Guidelines.|_No change_|
|[65]|Definition|A number of respondents suggested changing<br>the terminology ‘sender’ and ‘receiver’ to<br>‘issuing’ and ‘acquiring’ sides or something<br>similar, in particular with regard to<br>Guidelines 2.14 and 2.15|The EBA has considered this request and agrees with the<br>respondents that the terms ‘sender’ and ‘receiver’<br>should be replaced with ‘issuing’ and ‘acquiring’.|_Changes throughout the GLs_<br>_For example change of Guideline 2.14 (now 2.11):_<br>“For the purpose of avoiding double-counting~~as~~<br>~~much as possible and maintaining the quality of~~<br>~~the data,~~the**payer’s**payment service provider<br>should submit data in~~their~~**its issuing (or**|

<!-- page 83 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||||**initiating)**capacity~~as the sending participant in a~~<br>~~transaction.~~”|
|**Feedback o**|**n responses**|**to question 3**|||
|[66]|Exclusion<br>of AISPs|Many respondents agreed with the EBA’s<br>proposal not to include AISP providers.<br>Respondents noted that AISPs were also<br>obliged to comply with the EBA GL on major<br>incident reporting and have to report major<br>operational and security incidents they may<br>suffer.|The EBA, in agreement with the respondents, confirms<br>that AISPs have to comply with the EBA GL on major<br>incident reporting, which requires having procedures for<br>both, handling and reporting operational and security<br>incidents in place.|_No change_|
|[67]|Exclusion<br>of AISPs|Other respondents also agreed with the EBA’s<br>proposal but suggested that the exclusion<br>should also include payment initiation service<br>providers (PISPs) for the following reasons:<br><br>PISPs do not hold funds.<br><br>PIS and banks do not provide the<br>same services, and so do not possess<br>the same level of information or face<br>the same level of risk.<br><br>PISPs do not execute payment<br>services; they only initiate the<br>payment. In other words, they<br>activate a request of the payment<br>service user (PSU) regarding a<br>payment account held at another<br>PSP.|A PISP initiates payment transactions and is part of the<br>payment chain. The EBA is therefore of the view that<br>PISPs must be included in the reporting. This will enable<br>CAs to gain an insight into the amount of fraudulent<br>transactions initiated by a PISP. The EBA is, however, also<br>of the view that the data breakdown required from PISPs<br>should be more limited than a number of other<br>breakdowns on the basis of the information held and<br>proportionality. This is why the CP proposed a more<br>limited Data Breakdown H in Annex 2 for PISPs, which the<br>EBA has decided to retain in the final GL.|_No change_|

<!-- page 84 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||<br>PISPs have very limited information<br>on fraud and cannot provide any<br>added value.|||
|[68]|Exclusion<br>of AISPs|Some of the respondents who agreed with<br>the proposal suggested that specific<br>guidelines be drafted for AISPs or that they<br>should be enabled to do some reporting<br>through other PSPs.|It is the EBA’s view that any such reporting should not be<br>included in the EBA GL. However, as mentioned in<br>paragraph 21 of section 3.2 of the Final Report, for<br>overall supervisory purposes, statistical data from<br>registered AISPs may be relevant to CAs, independently<br>from this reporting.|_No change_|
|[69]|Exclusion<br>of AISPs|Other respondents who agreed with the<br>EBA’s proposal to exclude AISPs were,<br>however, of the view that having visibility of<br>incidents against AISPs such as the<br>breach/compromise of customer data was<br>important and that early notification of any<br>such incident should be shared with the rest<br>of the market.|According to the separate EBA GL on major incident<br>reporting, an AISP has to report security incidents to the<br>CA, which in turn will forward the report to the EBA and<br>the ECB. The EBA is of the view that this will provide an<br>opportunity for earlier notification than statistical data<br>would be able to provide under these GL (the GL on<br>reporting fraud data).|_No change_|
|[70]|Exclusion<br>of AISPs|Other respondents disagreed with the EBA’s<br>proposal and argued that it was important for<br>AISPs to report for the following reasons:<br>-<br>to enable authorities and PSPs to learn<br>the potential risks arising from this new<br>type of service;<br>-<br>to evaluate the effectiveness of the<br>provisions made in Article 67 PSD2 (and<br>PSD2 requirements more generally);<br>-<br>to provide information to the market.|The EBA notes that, as mentioned in response to<br>comment [69], AISPs are included in and have to report<br>under the EBA GL on major incident reporting.<br>In addition, the EBA remains of the view that registered<br>AISPs should be excluded, for the purposes of these GL,<br>from the reporting on ‘means of payment’ in accordance<br>with Article 96(6) PSD2. However, and in line with the<br>response to comment [68], the EBA is of the view that,<br>for overall supervisory purposes, statistical data from<br>registered AISPs may be relevant to CAs, independently<br>from this reporting.|_No change_|

<!-- page 85 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**<br>**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|
|||Furthermore, they argued that the exclusion<br>of AISPs would cause the following issues:<br>-<br>It would go against the Directive to<br>exclude<br>these<br>providers<br>(Article 33(2) PSD2 in particular).<br>-<br>The reporting could fail to show a key<br>element, such as data and identity theft,<br>that<br>could<br>result<br>in<br>fraudulent<br>transactions.<br>Today,<br>the<br>greatest<br>threats/fraudulent<br>methods<br>start<br>precisely with data/identity theft and<br>social engineering techniques.<br>-<br>Preparatory activity would be omitted<br>from the reporting system.<br>-<br>The effectiveness of the fraud reporting<br>would be fundamentally compromised, as<br>the first point of entry would not be<br>recorded.<br>-<br>Fraudsters are expected to target AISPs.<br>-<br>The reporting would fail to capture the<br>fraudulent use of online credentials in<br>practice.<br>-<br>There may be consistency challenges with<br>GDPR and cyber security regulations.<br>In the view of these respondents, AISPs<br>should report cases where fraudsters have<br>accessed or gathered data for an individual<br>PSU and should also record data with regard||

<!-- page 86 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||to the cases in which SCA was used versus<br>cases where SCA was not used.<br>Some respondents considered that reporting<br>should be done using similar breakdowns to<br>those required for payments, i.e. whether the<br>user was manipulated or a technical method<br>of attack was used.<br>A number of these respondents suggested that<br>the EBA propose a specific template for fraud<br>reporting by AISPs that would be more<br>suitable to the nature and business activity of<br>these market operators, with an appropriate<br>explanation of how to identify non-authorised<br>fraudulent access or use of a payment<br>account.|||
|**Feedback o**|**n responses**|**to question 4**|||
|[71]|Exclusion<br>of<br>attempted<br>fraud|A large number of respondents agreed with<br>the EBA’s proposal not to include_attempted_<br>fraud data. Reasons included that:<br>-<br>The resulting reporting requirements<br>incumbent on the PSPs would be even<br>more burdensome.<br>-<br>It<br>would<br>harm<br>the<br>principle<br>of<br>proportionality.<br>-<br>There is little that a PSP can do to<br>influence its rate of attempted fraud.<br>-<br>It could be hard for a PSP to accurately<br>calculate the rate of attempted fraud and|In line with the majority of the responses received, and<br>as stated in the cost-benefit analysis, the EBA considers<br>that including attempted fraud data would entail higher<br>compliance costs and could make the assessment of the<br>information<br>provided<br>more<br>burdensome<br>and<br>disproportionate. Furthermore, the EBA agrees with<br>other reasons expressed by the respondents, such as the<br>challenges in terms of the definition and consistency<br>among PSPs.<br>Nevertheless, as part of the PSD2 requirements, the EBA<br>expects PSPs to monitor the effectiveness of their risk<br>and fraud monitoring systems, including by measuring|_No change_|

<!-- page 87 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||would therefore be of limited value to<br>CAs, the EBA and the ECB.<br>-<br>It is outside the scope of the Guidelines.<br>A number of respondents also mentioned the<br>lack of a definition, which would prevent the<br>collection of comparable data.<br>Some respondents stated that information on<br>attempted fraud should nevertheless be<br>captured by PSPs for internal purposes and<br>that this is something that could potentially be<br>provided for in future.|the number of fraudulent transaction attempts blocked<br>in an effective manner.||
|[72]|Exclusion<br>of<br>attempted<br>fraud|A number of respondents disagreed with the<br>EBA’s proposal to exclude attempted fraud,<br>encouraging the inclusion of a high-level<br>breakdown of prevented (as opposed to<br>attempted) fraud figures  on the basis that:<br>-<br>It would further enhance and better serve<br>the EBA’s objectives by providing a more<br>accurate and comprehensive picture of<br>the scale of fraud and the rate of success<br>in preventing it.<br>-<br>Failure to do so would leave a significant<br>proportion of fraud activity unreported.<br>-<br>It could help in identifying trends and<br>assist other entities that might have<br>different strategies for fraud prevention,<br>or might be more vulnerable to fraud.|See response to comment [71].|_No change_|

<!-- page 88 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**<br>**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|
|||-<br>It would provide valuable information on<br>the type of attacks that a PSP is suffering<br>during a certain period of time.<br>-<br>Sharing<br>such<br>information<br>would<br>contribute to enhancing the level of<br>preparedness of all PSPs to fight against<br>fraud and better prepare themselves<br>against attacks.<br>-<br>It would add context to the reported gross<br>and net fraud rates.<br>-<br>It would enable CAs to assess the<br>effectiveness of the internal controls of<br>the PSP in blocking transactions before<br>they are executed (one PSP’s internal<br>fraud reports show that attempted fraud<br>currently accounts for as much as 98.89%<br>of all gross fraud).<br>-<br>It<br>would<br>enable<br>PSPs<br>to<br>identify<br>underlying weaknesses in the fraud<br>control framework that is used by a large<br>number of PSPs.<br>-<br>Given that, according to the EBA, PSPs<br>must monitor attempted fraud, they<br>should also report it.<br>-<br>It would help to create an understanding<br>of the real fraud risk picture in the EU<br>payment market.<br>-<br>The reporting would not be challenging,<br>as many PSPs already collect these data.||

<!-- page 89 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[73]|Exclusion<br>of<br>attempted<br>fraud|A number of respondents suggested changing<br>the reference from ‘attempted’ to ‘prevented’<br>fraud, i.e. the value of the attempted fraud<br>prevented as opposed to the potential value of<br>loss from the victim’s account.<br>Others expressed the view that an explicit and<br>unambiguous definition of ‘attempted fraud’<br>should be provided, in particular in relation to<br>attempted<br>fraud<br>by<br>customers<br>acting<br>dishonestly.|The EBA has taken note of the different comments and<br>suggestions regarding the concept of attempted<br>fraudulent transactions and agrees to change the<br>terminology to ‘prevented fraudulent transactions’, so as<br>to make it clearer that it refers to those transactions that<br>were attempted but prevented from occurring.<br>By the same token, the EBA is of the view that this change<br>clarifies the meaning of the reference. The focus of the<br>Guidelines is on executed transactions, and the EBA is of<br>the view that no further definition or detail is needed.|_Guideline 2.5 (now Guideline 2.4):_<br>‘The payment service provider should report only<br>payment transactions that have been executed**,**<br>**including those transactions that have been**<br>**initiated by a payment initiation service**<br>**provider**.<br>~~Attempted~~<br>**~~P~~revented**<br>fraudulent<br>transactions that are~~suspected for fraud and~~<br>blocked before they are executed**due to**<br>**suspicion of fraud**should not be included.’|
|[74]|Exclusion<br>of<br>attempted<br>fraud|To ensure that data on attempted fraud can be<br>made available in the future and to provide<br>value for the whole market, a number of<br>respondents asked the EBA to require CAs to<br>share relevant information on attempted<br>fraud with PSPs in the market and harmonise<br>the rules and procedures for doing so. In order<br>not to delay the implementation of PSD2, the<br>EBA should address this request at a later<br>stage, once these GL are applied in the market.|The EBA considers that this requirement would be<br>outside the scope of the GL.<br>Another EBA legal instrument, however, covers this type<br>of information sharing, but from PSPs to CAs. In<br>particular, PSPs should report to their CA those<br>operational or security incidents, including fraud<br>attempts, that are considered major, providing they<br>meet specific thresholds set out in the EBA GL on incident<br>reporting.|_No change_|
|[75]<br>**Feedback o**|Exclusion<br>of<br>attempted<br>fraud<br>**n responses**|A number of respondents also expressed the<br>view that if attempted fraud was to be<br>included, it should be excluded for the<br>purposes of the calculation of fraud levels in<br>the context of the TRA exemption.<br>**to question 5**|The EBA notes that prevented fraud is outside the scope<br>of the GL.|_No change_|

<!-- page 90 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[76]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|A large number of respondents were of the<br>view that reporting ‘gross fraud’ rather than<br>‘net fraud’ would be more appropriate. They<br>argued as follows:<br>– Collecting data on gross fraud would create<br>an inventory of fraudulent operations that<br>could not be prevented by the PSP, and<br>would have multiple benefits in terms of<br>relevance and feasibility.<br>– It would take into account only real cases of<br>fraud having impacted a payer, excluding<br>fraud attempts thwarted before payment.<br>– It would enable the homogeneous<br>collection of the amount of fraud ‘equivalent<br>to the nominal values of payments’.<br>– It would measure the amount of funds<br>misappropriated by fraudsters.<br>– It would facilitate data collection on fraud<br>and the assessment and comparison of<br>performance in the matter of prevention and<br>mitigation of fraud across countries.|The EBA agrees with the view expressed by those<br>respondents arguing that only gross fraud should be<br>reported. The GL no longer refer to net fraud. Indeed, the<br>EBA is of the view that it would be overly burdensome<br>and would not provide any indication of the true net<br>damage or loss incurred by PSPs. Instead, the GL require<br>providers to collect and report data on losses on a cash<br>flow basis.<br>The revised GL introduce separate reporting on losses<br>during the reporting period (irrespective of the link<br>between those losses and the transactions reported for<br>that same given period).|_Articles 1.6(g) and 8.3(g) defining net fraudulent_<br>_transactions have been entirely deleted._<br>_The reference to net fraud in GL has been deleted_<br>_in guideline 7.4 and under the data breakdown_<br>_under Annex 2._<br>_A new item on ‘losses borne’, separate from the_<br>_actual transactions data has been introduced in_<br>_the GL reporting framework._<br>_New guideline 1.6(b) has been introduced:_<br>**‘Losses due to fraud per liability bearer‘ refers to**<br>**the losses by the reporting payment service**<br>**provider, its payment service user or others,**<br>**reflecting the actual impact of fraud on a cash**<br>**flow basis. Since the registering of financial**<br>**losses borne may be disassociated time-wise**<br>**from the actual fraudulent transactions and in**<br>**order to avoid revisions of reported data purely**<br>**due to this immanent time lag, the final fraud**<br>**losses should be reported in the period when**<br>**they are recorded in the payment service**<br>**provider’s books. The final fraud loss figures**<br>**should not take into account refunds by**<br>**insurance agencies because they are not related**<br>**to fraud prevention for the purposes of PSD2.’**<br>_New guideline 7.13 has been introduced:_<br>**‘The payment service provider providing data in**<br>**accordance with Data Breakdowns A to F in**|

<!-- page 91 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||||**Annex 2 should report all losses due to fraud per**<br>**liability bearer during the reporting period.’**<br>_Separate reporting has been introduced in data_<br>_breakdowns in Annex 2_|
|[77]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|A large number of respondents were of the<br>view that the EBA GL should not include net<br>fraud transactions data for the following<br>reasons:<br>-<br>There might be practical difficulties<br>leading to the likelihood of unreliable and<br>misleading data.<br>-<br>Net transactions would be difficult to<br>calculate due to missing data or matching<br>options.<br>-<br>There is a time lag between the fraudulent<br>transaction and recovery (especially for<br>smaller PSPs) and payments may be made<br>in<br>instalments<br>over<br>several<br>years.<br>Recovering funds can take 60 days or<br>more.<br>-<br>Insurance companies or other third<br>parties may not reimburse a PSP on the<br>basis of individual transactions, meaning<br>that<br>recovered<br>funds<br>cannot<br>be<br>reconciled with individual transactions.<br>-<br>The data would not reflect the true net<br>damage or loss incurred by the PSP.|The EBA has reflected on the comments and agrees with<br>the view of the respondents that net fraud reporting<br>should not be included for the reasons highlighted by<br>them. See the response to comment [76].|_See the changes to the Guidelines highlighted in_<br>_the response to comment [76]_|

<!-- page 92 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**<br>**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|
|||-<br>The payer might recover money by a<br>different means (other than through the<br>PSP).<br>-<br>The burden of providing the information<br>outweighs its limited interest.<br>-<br>A study mentioned by one respondent<br>suggests that the difference between<br>gross and net fraud is narrow in terms of<br>value of funds actually misappropriated<br>by criminals.||
|||-<br>It would not contribute to the overarching<br>goal of fraud reporting, as the net figure is<br>the measure of effectiveness of another<br>process, i.e. the ability to recover the<br>amounts that are the object of fraud<br>cases, which depends on many factors<br>other than technological aspects, such as<br>interbank cooperation, collaboration with<br>law enforcement, insurance coverage,<br>etc.||
|||-<br>Gross fraud seems sufficient to estimate<br>fraud level and meet the requirements of<br>PSD2.<br>-<br>The collection of net fraud data would<br>vary from one PSP to another and would<br>not allow benchmarking of performance<br>on prevention and mitigation of fraud at<br>country level.||

<!-- page 93 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**<br>**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|
|||-<br>There are too many parameters for fund<br>recovery.<br>-<br>Microprudential supervision: operational<br>risk for banks is already assessed and<br>monitored by the regulator through the<br>operational risk reporting under Basel II. If<br>the<br>EU<br>co-legislators,<br>in<br>further<br>developing microprudential supervisory<br>activity,<br>identify<br>the<br>relevance<br>of<br>analysing net fraudulent data at individual<br>PSP level, the establishment of such a<br>requirement would need to be considered<br>at Level 1;<br>-<br>It would monitor the financial impact of<br>fraud and the need to allocate capital<br>rather than monitoring the effectiveness<br>of prevention and risk reduction<br>measures.<br>A number of respondents explained that<br>several factors of a very different nature cause<br>variations in the ‘net fraud’ total, namely the<br>extent of funds allocated to amicable or<br>contentious<br>recovery,<br>the<br>extent<br>of<br>reimbursements from insurance, the financial<br>responsibility in the event of fraud as agreed<br>with non-consumers contractually, and the<br>fraudster’s or beneficiary’s solvency (i.e. if<br>reimbursement can be obtained).<br>Some respondents described net fraud as a<br>‘nice-to-have’ rather than an ‘essential’.||

<!-- page 94 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[78]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|One respondent suggested instead requiring<br>PSPs to provide the monetary value of funds<br>recovered or losses encountered, regardless of<br>when the fraud happened or if it can be<br>assigned to any particular case.|The EBA agrees with this suggestion. The revised GL<br>introduce separate reporting on losses during the<br>reporting period (irrespective of the links between those<br>losses and the transactions reported for that same given<br>period). See the response to comment [76].|_See the changes to the Guidelines highlighted in_<br>_the response to comment [76]_|
|[79]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|A number of respondents agreed with the<br>EBA’s proposal that both gross and net fraud<br>transactions should be reported, on the basis<br>that it could be a strong enabler in creating<br>transparency and awareness around fraud for<br>the European payment sector as a whole.<br>However, they also highlighted that the<br>recovery of any amount by the PSP may take<br>place in a different reporting period from that<br>in which the fraud case was initially reported<br>and argued that the EBA should provide detail<br>on how such reporting after the event should<br>take place; the maximum extent of the period<br>during which recovery should be reported; and<br>the form these recoveries should take.|Due to the inherent problems with reporting accurate<br>and high quality net fraud and the likely burden, as<br>presented in comments [76] and [77], the EBA<br>abandoned the reference to net fraud, requiring the<br>reporting of data on losses borne on a cash flow basis<br>instead.|_See the changes to the Guidelines highlighted in_<br>_the response to comment [76]_|
|[80]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|A number of respondents highlighted that it<br>was necessary to provide more detail and a<br>methodology in relation to recovery, covering<br>previous reports, the exchange rate to be<br>used, the maximum period during which<br>recovery should be reported back and the<br>form to be used.|The EBA came to the decision that the provision of<br>accurate and high-quality data related to the recovery of<br>funds would be very difficult and therefore has<br>abandoned the reference to net fraud and recovery of<br>funds.|_See the changes to the Guidelines highlighted in_<br>_the response to comment [76]_|

<!-- page 95 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[81]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|Other respondents highlighted that the<br>interpretation of funds recovered was very<br>open and sought clarification from the EBA.<br>They<br>wondered<br>whether<br>it<br>included<br>chargebacks<br>and<br>gross<br>negligence<br>(i.e.<br>customer-borne liability due to negligence).|The EBA came to the decision that the provision of<br>accurate and high-quality data related to the recovery of<br>funds would be very difficult and therefore has<br>abandoned the reference to net fraud and recovery of<br>funds.|_See the changes to the Guidelines highlighted in_<br>_the response to comment [76]_|
|[82]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|A number of respondents asked for the<br>definition<br>of<br>‘net<br>fraudulent<br>payment<br>transactions’ to be standardised, citing<br>differences<br>between<br>paragraph 31<br>of<br>section 3.2 of the Final Report and GL 1.6(g)<br>and 8.3(g).|Due to the inherent problems in reporting accurate and<br>high-quality net fraud data, as highlighted in the previous<br>comments, the EBA has abandoned the reference to net<br>fraud. The GL now require the reporting of data on losses<br>borne on a cash flow basis instead.|_See the changes to the Guidelines highlighted in_<br>_the response to comment [76]_|
|[83]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|Other respondents were still of the view that<br>the distinction between gross and net loss<br>was not sufficiently clearly explained.|The EBA agreed that the distinction between net and<br>gross loss was not sufficiently precise.<br>The current GL require the reporting of only ‘gross’ fraud<br>as far as the actual transactions are concerned, as well as<br>separate reporting on losses borne split between the<br>PSP, the PSP’s PSU and ‘others’, reflecting the actual<br>economic damage impacting them. Losses borne may be<br>disassociated time-wise from the actual transactions that<br>incurred them, as there may be a significant time lag<br>between the individual fraudulent transaction and the<br>registering of the resulting economic loss in the PSP’s<br>books.|_See the changes to the Guidelines highlighted in_<br>_the response to comment [76]_|
|[84]|Gross and<br>net<br>fraudulent<br>payment|Some respondents thought that excluding<br>damages that were refunded by insurance<br>companies was not appropriate either from a|The EBA came to the decision that the provision of<br>accurate and high-quality data related to the recovery of<br>funds would be very difficult and therefore has|_See the changes to the Guidelines highlighted in_<br>_the response to comment [76]_|

<!-- page 96 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||transactio<br>ns|national economic viewpoint or for the<br>purpose of statistical comparison.<br>Others thought the recovered amount should<br>only include the amount recovered from the<br>fraudster himself, the rest being irrelevant.|abandoned the reference to net fraud and recovery of<br>funds.||
|[85]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|On the basis that the reconciliation and<br>tracking of these could be onerous, with a<br>single transaction potentially subject to two<br>or more adjustments in subsequent reporting<br>periods, some respondents suggested<br>reviewing Guideline 1 and the<br>recording/reference dates.<br>They suggested considering net fraud<br>reporting on a cash flow basis (losses and<br>recoveries recouped during a given period)<br>rather than on an accounting/accruals basis<br>(matching transactions across different<br>periods).|The EBA agrees with the view expressed by the<br>respondents and has abandoned the reference to net<br>fraud, requiring the reporting of data on losses borne on<br>a cash flow basis instead.<br>See the responses to comments [76], [77] and [84].|_See the changes to the Guidelines highlighted in_<br>_the response to comment [76]_|
|[86]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|The cost-benefit analysis states that the<br>choice to include net and gross data on<br>fraudulent payments allows CAs to gain<br>information about the effectiveness of the<br>security processes applied by PSPs, which is<br>incorrect. In the respondent’s view, it is the<br>fraudulent transactions that are blocked by<br>PSPs that provide an indication of the<br>effectiveness of the security processes<br>applied by PSPs.|The EBA agrees with the respondent to the extent that<br>data on net fraud will not provide information about the<br>effectiveness of the security processes applied.<br>References to net fraud have been deleted from the GL.|_See the changes to the Guidelines highlighted in_<br>_the response to comment [76]_|
|[87]|Gross and<br>net<br>fraudulent|Some respondents suggested that if the<br>proposal in the CP was to be maintained, a|The EBA came to the decision that the provision of<br>accurate and high-quality data related to the recovery of|_No change_|

<!-- page 97 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||payment<br>transactio<br>ns|clear distinction between transferred and<br>recovered funds should be made.|funds would be very difficult and therefore has<br>abandoned the reference to net fraud and recovery of<br>funds.||
|[88]|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns|Some respondents highlighted that there was<br>an incorrect cross-reference that should<br>probably be to Guideline 1.6(f) and (g).|Due to the reorganisation of the Guidelines, the<br>numbering has significantly changed. Furthermore, the<br>EBA has removed the reference to net fraud,<br>consequently deleting Guideline 1.6(g).|_Guideline 1.6(g) has been deleted. See the changes_<br>_to the Guidelines highlighted in the response to_<br>_comment [76]_|
|[89]<br>**Feedback o**|Gross and<br>net<br>fraudulent<br>payment<br>transactio<br>ns<br>**n responses**|One respondent disagreed with the definition<br>of ‘gross fraud’ and argued that payment<br>transaction that are processed and<br>subsequently reversed within minutes or<br>hours (detected through other systems as<br>fraudulent) should not be included. In these<br>sorts of cases, where the fraudster has not<br>gained and the genuine account holder has<br>not lost, it seems wrong that the transaction<br>should be reported as a gross loss. This<br>approach towards reporting fraud losses<br>affords no credit to asynchronous fraud<br>detection strategies, which are common<br>throughout the industry.<br>**to question 6**|According to the GL’ definitions, if a fraudulent<br>transaction has been executed, it will have to be reported<br>as gross fraud, regardless of whether the funds have<br>been recovered afterwards or not. Nevertheless, if the<br>transaction becomes reversed, as suggested by the<br>respondent, the PSP is not to include any loss related to<br>this particular transaction in the overall losses borne<br>figures, which are reported separately. In such cases, the<br>fraudulent transaction has been prevented and therefore<br>is not included in the scope of the Guidelines. See the<br>response to comment [73].|_No change_|

<!-- page 98 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[90]|Reporting<br>frequency|A large number of respondents (62%)<br>disagreed with quarterly reporting for a<br>number of reasons, including the following:<br>-<br>Given that the collection is already<br>burdensome, such frequent reporting<br>would<br>dramatically<br>increase<br>reporting/compliance and systems costs<br>for all stakeholders, while the benefits of<br>this frequency might not be substantial.<br>PSPs’ resources could better be expended<br>on promoting innovation and user<br>convenience and on fighting actively<br>against fraud instead.<br>-<br>It offers very limited benefits for CAs,<br>since each PSP must already, under<br>Article 96 PSD2, report all major incidents<br>to its CA without undue delay; and under<br>the<br>draft<br>RTS<br>on<br>SCA<br>and<br>CSC<br>(Article 95 PSD2): (i) immediately report<br>to its CA where one of its monitored fraud<br>rates, for any given payment instrument,<br>exceeds the applicable reference fraud<br>rate set by the RTS and (ii) make the<br>results of its fraud monitoring available to<br>the CA upon its request.<br>-<br>Article 96(6) PSD2 refers to at least annual<br>reporting and does not require quarterly<br>reporting, so annual reporting would be<br>fully compliant with the requirements set<br>in this Article.|The EBA has considered these views and has concluded<br>that a balance needs to be struck between supervisory<br>and regulatory needs and the reporting burden on the<br>industry.<br>The EBA, on balance, agrees that quarterly reporting<br>would be too burdensome and agrees with the<br>respondent who suggested a compromise in the form of<br>half-yearly reporting.<br>The EBA considers this to be an appropriate compromise<br>between limiting the burden on PSPs and CAs on the one<br>hand and the need for the EBA and the ECB to have<br>access to relatively timely data on the other.<br>This has led to changes to Guidelines 2.8, 3.1, 7, 9.6 and<br>10.4, as well as to the deletion of Annex 3.<br>See the response to comment [16].|_Guideline 3.1:_<br>‘The payment service provider should report data<br>**every six months** ~~on an annual basis~~based on the<br>applicable data breakdown(s) in Annex 2~~and data,~~<br>~~on a quarterly basis, based on the applicable data~~<br>~~breakdown(s) in Annex 3, depending on the~~<br>~~service~~<br>~~provided~~<br>~~and~~<br>~~the~~<br>~~payment(s)~~<br>~~instrument(s) used.~~’<br>_Guideline 3.2:_<br>‘The payment service provider that~~may~~benefit**s**<br>from an exemption under Article 32 PSD2 and e-<br>money institutions that~~may b~~enefit**s**from the<br>exemption<br>under<br>Article<br>9<br>**of**<br>Directive<br>2009/110/EC on the taking up, pursuit and<br>prudential supervision of the business of<br>electronic money institutions (EMD) should~~only~~<br>report the~~full~~set of data**required in** ~~requested~~<br>~~under~~the applicable form(s) under Annex~~1~~**~~2~~** **only**<br>on an annual basis**with data broken down into**<br>**two periods of six months**.<br>_Annex 3 has been deleted and the references to_<br>_quarterly in Guideline 7 and GL 2.8, 3.1, 9.6 and_<br>_10.4 have been deleted_|

<!-- page 99 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**<br>**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|
|||-<br>The evolution of fraud is relatively slow<br>and annual reporting for all PSPs, be they<br>small or large, is sufficient to analyse<br>trends in fraud.<br>-<br>The reporting will include seasonal<br>effects, including peaks in the amount of<br>transactions (i.e. during the Christmas<br>period), and therefore could result in<br>misleading reports.<br>-<br>Less frequent reporting would limit the<br>need for corrections.<br>-<br>Quarterly data would require a significant<br>amount of resources also from CAs and<br>the ECB and the EBA, and, if they do not<br>have these resources, then PSPs should<br>not be required to report with that<br>frequency.<br>-<br>The data would not be significantly<br>different from draft annual data.<br>-<br>Quarterly reporting would not add any<br>value to the fight against fraud, as fraud<br>detection and mitigation have to be done<br>in a short period of time, much faster than<br>on a quarterly basis, and exceptional cases<br>must already be declared, so the regulator<br>will be informed of any event of systemic<br>importance.||

<!-- page 100 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**<br>**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|
|||-<br>It would go against the principle of<br>proportionality and would not support the<br>EBA’s wider objectives.<br>-<br>Annual reporting would be in line with<br>existing national practices (in a number of<br>Member<br>States)<br>and<br>aligned<br>with<br>Article 96(6) PSD2.<br>-<br>Quarterly reporting would most likely not<br>achieve the outcome expected by the EBA<br>(frequent reporting would not improve<br>quality,<br>instead<br>requiring<br>frequent<br>corrections to previous reports) and<br>would not allow the authorities to draw<br>any meaningful conclusions on the<br>sources or methods of frauds, or any<br>other complex insights into fraud, which<br>cannot be deduced from aggregated data.<br>-<br>The amount and extent of the detail of the<br>data required on a quarterly basis appear<br>to be greater and more costly to<br>implement than would be necessary to<br>calculate the requirements of the RTS on<br>SCA and CSC and, specifically, to apply the<br>TRA.<br>-<br>The linking of the Guidelines to the RTS on<br>SCA and CSC would not make sense in<br>practice and would add another layer of<br>uncertainty to what should be a standard<br>regulatory reporting exercise.||

<!-- page 101 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||One respondent suggested, as an alternative,<br>that the EBA consider changing the frequency<br>of reporting from a quarterly to a half-yearly<br>basis to ensure more meaningful statistics, and<br>more stable and complete fraud data, while<br>minimising the need for adjustments. A half-<br>yearly frequency would meet the key aim of<br>showing the trends in specific ongoing fraud<br>events, while enabling, for example, a specific<br>focus on types of products or types of attack<br>(data breaches, stolen credentials, specific<br>attack campaigns, etc.). If the half-yearly<br>reporting were the only frequency established<br>by the EBA, this would allow PSPs to set up a<br>single reporting system and have a single<br>timeline to refer to every six months.<br>Some respondents agreed with the quarterly<br>reporting<br>requirement,<br>given<br>the<br>requirements for quarterly data in the RTS on<br>SCA and CSC.<br>-<br>A number of respondents also disagreed<br>with reporting different data in terms of<br>granularity depending on the frequency of<br>reporting.|||
|[91]|Reporting<br>frequency|A number of respondents disagreed with the<br>exemption from quarterly reporting for small<br>electronic money and payment institutions,<br>on the basis that fraud applies with no<br>exceptions. They argued that fraudsters may<br>focus on smaller institutions if they are|The EBA clarifies that the Guidelines do not exempt small<br>payment institutions and EMIs from reporting fraud data.<br>The Guidelines provide for an exception to the reporting<br>frequency for small institutions. Small payment<br>institutions and EMIs that benefit from an exemption<br>under Article 32 PSD2 or Article 9 of the EMD would be|_No change_|

<!-- page 102 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||exempted, and that the exemption might<br>constitute a point of vulnerability.<br>These respondents suggested that the CA<br>should have the right to require that such<br>PSPs also report their data every quarter.<br>They also suggested an intermediate solution<br>whereby small PSPs would be required to<br>report on a quarterly basis until the first<br>annual reporting period in 2020.|required to report only annual data. The principle<br>remains in the revised Guidelines.||
|[92]|Data<br>breakdow<br>n|A number of respondents also disagreed with<br>reporting different sets of data, considering it<br>overly complex and burdensome.|The EBA agreed with these respondents and has revised<br>the Guidelines to require the reporting of the same<br>detailed data, rather than different sets of data with a<br>different<br>frequency,<br>on<br>a<br>semi-annual<br>basis.<br>Guidelines 3.1 and 3.2 have been changed and Annex 3<br>deleted. See the response to comment [90].|_See the changes highlighted in the response to_<br>_comment [90]_|
|[93]|Date of<br>application|A number of respondents disagreed with the<br>suggested starting date on the basis of some<br>of the data not being**available.**In particular,<br>respondents argued that:<br>– Data on PISPs would not be available from<br>April 2018 as the service would ‘not yet be<br>available under PSD2 and the respective RTS<br>on SCA and CSC’.<br>– Data on SCA and the relevant exemptions<br>would ‘still be in the process of being<br>implemented’; it would not yet be possible to<br>‘tag’ transactions as ‘SCA’ or ‘no SCA’, or<br>differentiate them on the basis of the<br>exemptions under the RTS.|The EBA considered the arguments against a 2018<br>starting date to be valid and therefore agreed to<br>postpone the first reporting period. Given the changes<br>expected from market participants, and in particular<br>from those that are not yet collecting similar data under<br>other legislation on payment statistics, the detailed data<br>breakdowns and the implementation work required, the<br>EBA decided to change the date of application to<br>1 January 2019, with the exception of the data<br>breakdown on exemptions used when SCA was not<br>applied, which will start only from the date of application<br>of the RTS on SCA and CSC on 14 September 2019.|_Paragraph 15 of the GL, under the heading ‘Date_<br>_of application’, now reads:_<br>These GL apply from**1 January 2019** ~~13 January~~<br>~~2018~~**~~,~~ with the exception of the reporting of data**<br>**related to the exemptions to the requirement to**<br>**use strong customer authentication provided for**<br>**in Commission Delegated Regulation (EU)**<br>**2018/389**<br>**supplementing**<br>**Directive**<br>**(EU)**<br>**2015/2366 of the European Parliament and of**<br>**the Council with regard to regulatory technical**<br>**standards for strong customer authentication**<br>**and common and secure open standards of**<br>**communication, which will be applicable from**<br>**14 September 2019.**|

<!-- page 103 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|
|---|---|---|---|
|||Overall, a significant number of respondents<br>were of the view that the start of reporting<br>should be delayed, on the following grounds:<br>– the final version of the GL was not yet<br>available;<br>– the ‘very limited time’ for PSPs to adapt their<br>monitoring systems;<br>– the need to ‘tag’ transactions on the basis of<br>the final RTS;<br>– the significant IT work required due to<br>different payment channels being located in<br>different systems;<br>– in some countries there have been no<br>comparable<br>reporting<br>requirements<br>whatsoever<br>to<br>date,<br>requiring<br>the<br>development of methodologies, processes<br>and reporting procedures from the scratch;<br>and<br>– potential manual input.<br>Some of these respondents pointed out that<br>the data being sought by the EBA significantly<br>exceeded those currently collected and<br>reported by PSPs, leading to the need for<br>significant investment, especially given the<br>reliance and dependency on matching of data<br>across different systems, the need to liaise<br>with third party software providers and<br>potential changes to scheme data, which will<br>be particularly complex for large PSPs.<br> Some of these respondents<br>therefore suggested that the starting||

##### **Amendments to the proposals**

<!-- page 104 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||date should be 2019, others 2020<br>and still others from the time when<br>the RTS apply.|||
|[94]|Date of<br>application|<sup>A number of respondents expressed confusion</sup><br>about the first reporting period, querying the<br>references to H2 2018 and Q2 2018.|The GL now apply from 1 January 2019, with the first<br>period to be reported on being H1 2019. Aggregate data<br>will have to be provided to the EBA and the ECB by CAs<br>at the latest six months after the end of H1 2019, i.e.<br>31 December 2019.|_See the changes to paragraph 15 of the GL_<br>_highlighted in the response to comment [93]_|
|[95]|Date of<br>application|A number of respondents sought clarity on<br>reporting timelines for PSPs to CAs and some<br>disagreed with CAs being allowed the<br>discretion to establish these timelines.|The EBA considers that the GL should not define the<br>timeline for PSPs to provide the data to CAs, given that<br>CAs may have existing payment statistics collection<br>timelines and that this reporting may be integrated with<br>other existing national reporting. Under Guideline 10.4<br>(now Guideline 3.4), CAs must provide data to the ECB<br>and the EBA within six months after the end of the<br>reporting period.|_No change_|
|[96]|Reporting<br>open cases|Some respondents argued that the term<br>‘detected’ was not appropriate and, in order<br>to avoid confusion and misreporting, they<br>suggested using ‘confirmed’, ‘reported’ or<br>‘notified’ instead, in line with current industry<br>fraud reporting.|The EBA remains of the view that ‘detected’ is the<br>appropriate<br>terminology<br>to<br>use<br>given<br>that<br>it<br>encompasses both cases that have been notified or<br>reported to the PSP and cases that the PSP has identified<br>itself.|_No change_|
|[97]|Reporting<br>open cases|A number of respondents asked the EBA to<br>change the reporting from open cases to<br>closed cases to ensure certainty and clarity<br>and to avoid potential non-fraud cases being<br>included.<br>They also argued that reporting on open<br>cases would require adjustments to past data<br>and that,in conjunction with thequarterly|The EBA is of the opinion that reporting from the time<br>fraud has been detected allows the authorities receiving<br>the data to have a more accurate idea of the security<br>issues closer to the reporting period and allows them to<br>investigate in more detail in a timely manner if necessary.<br>The EBA has retained in the Guidelines the principle of<br>reporting on open cases, allowing the possibility for|_No change_|

<!-- page 105 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||reporting obligations, it would lead to<br>retroactive reporting regarding recovered<br>amounts, which result in double counting of<br>some transactions.|reporting agents to provide corrections to the figures for<br>those fraud cases that are later found not to be fraud.<br>The EBA is of the view that a risk of overestimating the<br>number of fraud cases is better than the risk of<br>underestimating that would result from reporting on<br>closed cases, which might lead to misjudgement and<br>misinterpretation, as well as a significant time delay.||
|[98]|Date of<br>application|A number of respondents were of the view<br>that any retroactive reporting would be of<br>limited value, as the data do not vary a great<br>deal in practice, and would be burdensome<br>for PSPs.<br>Some respondents expressed the view that<br>revised data submissions going back three<br>years were of little use, as they would not<br>allow any analysis of the evolution of fraud<br>methods or the efficiency of measures to<br>combat fraud.<br>Some respondents asked the EBA whether<br>only the updated data for a past period should<br>be sent or whether a new complete report<br>should be sent. They also sought clarity on<br>Guideline 6.3, referring to ‘at least up to one<br>year old’.|The EBA notes that it is important to allow revisions of<br>fraud data, as there may be some changes until the case<br>is closed, especially under PSD2, which provides the<br>customer with up to 13 months to report an<br>unauthorised transaction. The EBA agreed that three<br>years was a long period and has concluded that<br>13 months, in line with PSD2, will be sufficient, as<br>reflected in Guideline 3.2 addressed to CAs.<br>Guideline 6.3 (formerly Guideline 6.4) addressed to PSPs<br>states that they ‘should report all adjustments to the<br>data referring to any past reporting period at least up to<br>one year old during the next reporting window after the<br>information necessitating the adjustments is discovered’.<br>The exact period is to be defined by CAs.|_Guideline 3.2:_<br>‘The<br>competent<br>authority<br>should<br>report<br>adjustments**to data on any fraudulent payment**<br>**transaction reported in** ~~for~~any past reporting<br>period~~s for any fraudulent payment transaction~~<br>~~dated up to 13 months old~~during the next<br>reporting<br>window<br>after<br>the<br>information<br>necessitating the adjustments is discovered**and**<br>**up to 13 months after the transaction was**<br>**executed (and/or acquired) to enable the**<br>**payment service user to exercise its right to**<br>**notify the payment service provider no later than**<br>**13 months after the transaction was executed in**<br>**accordance with Article 71 PSD2**~~, by submitting~~<br>~~revised data with an explanatory note and within~~<br>~~three years.~~’|
|**Feedback o**|**n responses**|**to question 7**|||
|[99]|Data<br>breakdow<br>n|A number of respondents agreed with the<br>degree of detail required and found it<br>important from a customer communications<br>perspective.|On balance, the EBA has streamlined the reporting to<br>further limit the burden imposed while enabling access<br>to the necessary data (excluding the nice-to-have).|_Changes throughout Annex 2_|

<!-- page 106 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[100]|Data<br>breakdow<br>n|A number of respondents highlighted that the<br>geographical breakdown criteria used did not<br>match those used for the statistical data on<br>payments and statistics on card fraud<br>gathered by the ECB.|The EBA agrees that the geographical breakdown was not<br>clearly aligned with the ECB Regulation on payment<br>statistics. For ease of use, the EBA has specified a single<br>geographical area with transactions to be broken down<br>into domestic, cross-border within the EEA and cross-<br>border outside the EEA. See the response to<br>comment [48].|_See the changes highlighted in the response to_<br>_comment [48]_|
|[101]|Data<br>breakdow<br>n|A number of respondents were of the view<br>that card schemes rather than PSPs should<br>change their current reporting on fraud to<br>comply with these Guidelines and report to<br>CAs, to limit the burden and costs in terms of<br>technology and operations developments for<br>PSPs.|The EBA understands the practical benefits of the<br>proposal from the respondents. However, the EBA notes<br>that PSD2 specifically requires PSPs to collect and report<br>data and that this responsibility cannot be delegated. In<br>addition, a scheme approach would provide piecemeal<br>data, given that many PSPs are likely to use payment<br>instruments other than cards.|_No change_|
|[102]|Data<br>breakdow<br>n|A number of respondents argued that<br>investment would be needed to support data<br>reporting on credit transfers and direct<br>debits, as they are not currently captured by<br>schemes or PSPs.|The EBA appreciates that the change from the current<br>reporting will entail some one-off costs to set up the<br>system.|_No change_|
|[103]|Data<br>breakdow<br>n|Some respondents expressed the view that<br>the plethora of data might be misleading, as<br>the breakdown would not match real-life<br>cases.<br>They further explained that in the absence of<br>automatic collection, the result becomes<br>unreliable and ‘in an accumulated form’.<br>They highlighted that many of the data<br>required by the Guidelines are not available<br>today,for instance data broken down byfraud|The EBA acknowledges that the reporting will require<br>one-off systems set-up costs, as well as ongoing<br>compliance monitoring.<br>The EBA is also of the view that more limited<br>requirements regarding data breakdown will contribute<br>to a better balance.|_No change_|

<!-- page 107 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||type, and argued that, in practice, attacks are<br>usually based on two or more types of these<br>fraud categories. For example, a fraudster may<br>use a technical modification in order to<br>manipulate the payer, or a fraudster may<br>manipulate the payer to gain access to<br>credentials that allow the fraudster to issue a<br>payment order on his behalf.<br>Categories that require further information<br>from a PSU or a (subjective) classification by a<br>PSP employee should be added only after a<br>more thorough consultation process.<br>Where PSP employees are required to assign<br>categories, possibly by questioning PSUs or<br>other parties, procedures and objective<br>criteria need to be developed to specify how<br>PSPs should make such judgments and how<br>unreliable data should be treated.|||
|[104]|Data<br>breakdow<br>n|A number of respondents argued that the<br>payee’s PSP would not be able to provide a<br>reason for the application of SCA, given that<br>this decision would have been made by the<br>merchant.<br>They also explained that there was no need to<br>specify the reason for using SCA and pointed<br>out that the reason is not usually associated<br>with any individual transaction.|The EBA agreed with the comments and concluded that<br>the column headed ‘Reason for performing SCA’ should<br>be deleted.|_The column headed ‘Reason for performing SCA’_<br>_has_<br>_been_<br>_deleted_<br>_from_<br>_Annex 2,_<br>_Data_<br>_Breakdowns A, C, D and F_|
|[105]|Data<br>breakdow<br>n|Some respondents argued that the decision<br>on authentication of non-remote POS<br>payments was a matter decided on by|The EBA agrees that, in the context of cards, decisions on<br>some exemptions will be made by the payee’s merchant,<br>with the last wordgoingto thepayer’s PSP. The use of|_No change_|

<!-- page 108 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||merchants and information in this regard<br>should therefore be provided by the acquirer<br>rather than the issuer.|exemptions may therefore differ between the payer’s<br>and the payee’s PSP.||
|[106]|Data<br>breakdow<br>n|A number of respondents argued that, while<br>the reasons for using non-SCA, distinguishing<br>between remote and non-remote channels,<br>could be interesting, it is likely to be difficult<br>to produce statistics automatically and<br>substantial developments efforts will be<br>needed.|The EBA acknowledges that some of the data are likely to<br>require some changes on the part of the reporting PSPs<br>but is of the view that the information on exemptions and<br>whether a transaction is remote or non-remote is<br>relevant and valuable for supervisors and should<br>therefore be reported.|_No change_|
|[107]|Data<br>breakdow<br>n|One respondent queried the fact that ASPSPs<br>would be reporting fraudulent payments via a<br>PISP in 2018, as they would not always able to<br>determine whether it was a PISP or a PSU<br>making the payment, and argued that ASPSPs<br>should therefore be exempted from reporting<br>that information until the RTS applied.|The EBA agrees that until the RTS apply in 2019 the data<br>reported with regard to PISPs by providers executing<br>credit transfers may be of limited reliability. The EBA,<br>however, remains of the view that such data should be<br>provided to give an insight into the developing market.<br>The EBA also notes that card issuers or acquirers do not<br>have to report data on PISPs.|_No change_|
|[108]|Data<br>breakdow<br>n|A few respondents ask for debit and<br>credit/charge card fraud to be reported<br>separately, given their different profiles and<br>processing set-ups, and because the types of<br>fraud committed may vary.|The EBA agrees that it would be sensible to distinguish<br>between debit and credit cards and Data Breakdowns D3,<br>D4 and E in Annex 2 make this distinction.|_Inclusion of a distinction between debit and credit_<br>_card data in Data Breakdowns C, D and E in_<br>_Annex 2._|
|[109]|Data<br>breakdow<br>n|A significant number of respondents<br>expressed the view that the data breakdown<br>was very burdensome.<br>In particular:<br>– The geographical breakdown was too<br>detailed and too complex, compared with<br>other, similar, categories of data required, as<br>well as entailinga significant additional|With regard to the geographical area, the EBA considered<br>the arguments and agreed to simplify the geographical<br>reporting by consistently using only one geographical<br>area. As a result, Guideline 4.1 has been revised. See the<br>response to comment [48].|_See the changes highlighted in the response to_<br>_comment [48]._|

<!-- page 109 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||workload. They thought that the requirement<br>to break down reported fraud data separately<br>for each EEA country would introduce a<br>significant additional workload for many PSPs<br>that offer their services across the EEA. Some<br>suggested a simple distinction between<br>‘within the EEA’ and ‘outside the EEA’, or<br>between ‘domestic/cross-border within the<br>EEA’ and ‘one leg in or out’. Respondents also<br>highlighted that it was not always possible to<br>correctly identify the country. One<br>respondent argued, furthermore, that there<br>was limited added value in distinguishing<br>between domestic and cross-border data.<br>-The detailed breakdown based on<br>authentication method was too burdensome.<br>In both cases, some respondents suggested<br>that the breakdown in question should not be<br>compulsory.|The breakdown based on the reason for applying SCA has<br>been removed from Annex 2.||
|[110]|Data<br>breakdow<br>n|A large number of respondents were opposed<br>to reporting a country-by-country breakdown.<br>Some of these respondents queried the<br>reason for requiring a country-by-country<br>breakdown and cautioned against imposing<br>the burden that would be entailed by doing<br>so, arguing that it would be labour intensive<br>and costly; they expressed their preference<br>for the removal of this requirement.<br>Others also highlighted that such a<br>breakdown risked inflatingthe volume of data|The EBA considered these arguments and revised the GL,<br>which now require only a geographical breakdown of<br>domestic, cross-border within the EEA and cross-border<br>outside the EEA transactions. This has led to the<br>redrafting of Guideline 4.1|_See the changes highlighted in the response to_<br>_comment [48]_|

<!-- page 110 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||and could result in the provision of misleading<br>information.|||
|[111]|Data<br>breakdow<br>n|One respondent asked for the breakdown<br>based on the authentication method (SCA or<br>non-SCA) to be combined with the<br>remote/non remote breakdown for Geo 2<br>and for the breakdown by payment channel<br>for ‘Geo 3’ to be removed.|The EBA considered these arguments and revised the GL,<br>which now require only a breakdown of domestic, cross-<br>border within the EEA and cross-border outside the EEA<br>transactions.|_See the changes highlighted in the response to_<br>_comment [48]_|
|[112]|Data<br>breakdow<br>n|One respondent suggested that some<br>information was missing, namely:<br>– rules to identify and/or avoid the impact of<br>double reporting, especially for card<br>transactions;<br>– rules to identify and/or avoid the impact of<br>later corrected volumes/values (due to early<br>reporting);<br>– rules for multiple possibilities to avoid<br>multiple reports (e.g. a payment can be<br>exempted for more than one reason);<br>– separate channels or types (e.g. a<br>distinction between credit institutions and<br>payment institutions);<br>– cash-in or -out channels only were not<br>sufficient, as remittance covers cash-in_and_-<br>out channels;<br>The respondent suggested combining all the<br>separate tables into one flat structure.|The EBA is of the view that the suggestions for further<br>clarification and detail on implementation cannot be<br>added to the GL but could be addressed through the Q&A<br>tool once the process has been formally implemented.<br>The EBA clarifies that cash withdrawals are not within the<br>scope of the GL and has decided to add a category of<br>breakdown (Data Breakdown E) for cash withdrawal.|_New Guideline 7.14:_<br>**Payment service providers reporting card**<br>**payment transactions in accordance with Data**<br>**Breakdowns C and D in Annex 2 should exclude**<br>**cash withdrawals and cash deposits.**<br>_New Data Breakdown E in Annex 2_|

<!-- page 111 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[113]|Data<br>breakdow<br>n|Some respondents suggested removing the<br>fraud types and enriching the breakdown<br>tables in accordance with the SCA or non-SCA<br>authentication method.<br>Respondents suggested that breakdowns<br>based on the authentication method (SCA or<br>non-SCA) should be combined with the<br>remote/non remote breakdowns for Geo 2.<br>In their view, this would enable better<br>identification of the operating modes.<br>They argued that the fraud types should be<br>removed because the difference between<br>different types is more legal than operational<br>and often misunderstood by managers, and<br>they would impose a significant<br>administrative burden.<br>With regard to manipulation of the payer to<br>issue a payment order, they were of the view<br>that the payer was unlikely to admit he had<br>been manipulated out of fear of that a refund<br>would be denied.<br>Instead, they suggested ‘automated<br>measurement of the fraud supplemented by a<br>qualitative analysis of the procedures’.|The EBA disagrees with the views of those respondents<br>suggesting not reporting any data by fraud type. The EBA<br>is of the view that fraud types are essential in order to<br>understand, for instance, new trends in fraud, the most<br>common fraud types, etc. The fraud types therefore<br>remain in the Guidelines.|_No change_|
|[114]|Data<br>breakdow<br>n|One respondent was of the view that for<br>PISPs Tables 3 and 4 on page 37 should be<br>grouped together.|The EBA has made a number of changes to Data<br>Breakdown C for PISPs.|_Changes to Data Breakdown H in Annex 2; the_<br>_data breakdown by instrument has been_<br>_simplified_|

<!-- page 112 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[115]|Data<br>breakdow<br>n|A number of respondents were of the view<br>that not all broken down data could be<br>provided.<br>For example, the location of the acquirer or<br>the location of the payee’s payment account<br>is currently not collected, as all credit card<br>transactions are settled through card<br>schemes and not directly with the acquirer.|The EBA is of the view that the GL are likely to require a<br>number of changes, including that providers will have to<br>start collecting data that they do not currently collect.|_No change_|
|[116]|Data<br>breakdow<br>n|A significant number of respondents were of<br>the view that general guidance on the<br>methodology for fraud reporting should be<br>provided centrally by the EBA, as opposed to<br>by CAs, to ensure a harmonised approach and<br>consistent timelines across the EU.|The EBA is of the view that detailed implementation<br>questions are outside the scope of the GL, but agrees that<br>this is something that the EBA may wish to address.|_No change_|
|[117]|Data<br>breakdow<br>n|One respondent was of the view that one of<br>the exemptions to SCA, on credit transfers<br>between accounts held by the same natural<br>or legal person, was missing and should be<br>added.|The EBA notes that this is covered by ‘payment to self’.|_No change_|
|[118]|Data<br>breakdow<br>n|One respondent expressed concerns about<br>some of the reporting, especially with regard<br>to PIS. The respondent was of the view that<br>the payee’s PSP may not be able to detect<br>that the entity that initiates a transaction is a<br>PISP acting on behalf of the payer rather than<br>the payer’s ASPSP.<br>The respondent also suggested that, where<br>the payee’s PSP itself acts as a PIS, it may be<br>particularly confusing.|The EBA agrees that until the RTS apply in 2019 the data<br>reported with regard to PISPs by providers executing<br>credit transfers may be of limited reliability. The EBA,<br>however, remains of the view that such data should be<br>provided to give an insight into the developing market.<br>The EBA also notes that card issuers or acquirers do not<br>have to report data on PISPs.|_Changes to Annex 2, Data Breakdowns D3 and D4_<br>_(now Data Breakdowns C and D); references to_<br>_transactions via PISPs (Tables A7 and A6) have_<br>_been deleted_|

<!-- page 113 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||The respondent therefore suggested that the<br>payee’s PSPs not be required to report PIS-<br>initiated transactions.|||
|[119]|Data<br>breakdow<br>n|One respondent sought greater clarity on the<br>reporting for money remitters, asking in<br>particular for confirmation of whether<br>‘account-based money transfers’, where the<br>agent on the sending side authenticates<br>consumers by requiring them to log in to<br>access their account, should be reported as<br>credit transfers or as money remittances.|Guideline 1.3 states that, in the case of money<br>remittance services where funds were transferred from a<br>payer’s PSP to a payer’s money remitter PSP (as part of a<br>money remittance payment transaction), it is the payer’s<br>PSP, rather than the money remitter PSP, who should<br>report the payment transactions from the payer’s PSP to<br>the money remitter.|No change|
|[120]|Data<br>breakdow<br>n|A number of respondents explained that<br>acquirers only detect fraud where losses are<br>charged back.|The EBA acknowledges the potential limitation in terms<br>of reporting but is of the view that the requirement for<br>acquirers to report should remain in the GL.|_No change_|
|[121]|Data<br>breakdow<br>n|As recurring card-based payments are<br>repeatedly drawn by the payee from the card<br>account of the payer and are based on an<br>authorisation of the payer by the payee, one<br>respondent considered a recurring<br>transaction to be fraudulent when the<br>authorisation was fraudulent. If one of the<br>subsequent particular payments is disputed<br>for reasons relating to the underlying<br>business transaction, this would not be<br>considered fraudulent.|The EBA is of the view that a recurring transaction could<br>be fraudulent at a stage other than the authorisation<br>stage. Guideline 6.1 states that, in the case of a series of<br>transactions, the date recorded should be the date when<br>each individual payment transaction was executed.|_No change_|
|[122]|Data<br>breakdow<br>n|Several respondents pointed out that it was<br>not possible to identify the location of the<br>payee’s PSP/the card acquirer through the<br>data and automated IT mechanisms that are|The EBA appreciates that there may currently be<br>technical limitations that will need to be addressed. The<br>EBA also notes that a country-by-country data<br>breakdown is no longer required.|_No change_|

<!-- page 114 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||available for issuers in the credit card<br>schemes MasterCard and Visa.|||
|[123]|Data<br>breakdow<br>n|Others were of the view that, for the<br>purposes of fraud reporting in the card<br>payment market, the location of the payee’s<br>PSP was irrelevant. The respondents<br>suggested including reporting on the payee’s<br>location instead. The location of the relevant<br>payee or POS is much easier to trace than the<br>location of the payee’s PSP/the card acquirer,<br>and it would provide a better understanding<br>of the locations where fraud actually occurs.|The EBA agrees that the primary indicator should be the<br>location of the payee for non-remote card payments.<br>This is particularly relevant for country-by-country data,<br>which are no longer required under the GL.|_No change_|
|[124]|Data<br>breakdow<br>n|A number of respondents asked for further<br>clarification on the exact meaning of the<br>‘location of the fraud’.|The EBA is of the view that the sufficient level of detail is<br>included in Guideline 1.6(a) to (f).|_No change_|
|[125]|Data<br>breakdow<br>n|One respondent suggested that the data<br>breakdown for credit transfers for<br>transactions where TRA was used should<br>differentiate only between transactions<br>above and below the threshold of EUR 500.|The EBA agrees that monetary thresholds would<br>probably have been too burdensome, with limited added<br>value for supervisors, and all monetary thresholds under<br>the Article 18 TRA exemption have as a result been<br>deleted.|_Change to Annex 2, Deletion of tables 4.2.1.a_<br>_under Data Breakdown A, D1 and D4 [now data_<br>_breakdown C, D and F] and table 5.2.1.a under_<br>_Data Breakdown D3 [now data breakdown C]._|
|[126]|Data<br>breakdow<br>n|One respondent was of the view that many<br>payment processing systems are not capable<br>of differentiating between online, paper-<br>based and mail order/telephone order<br>(MOTO) transactions.|The sub-categories ‘paper’ and ‘MOTO’ have been<br>removed from the GL The reporting now distinguishes<br>only between electronic and non-electronic transactions.|_Change to Annex 2, Deletion of Table B in Data_<br>_breakdown D1, D3 and D4 [Now Data Breakdown_<br>_A, C and D]_|
|[127]|Data<br>breakdow<br>n|One respondent asked for every field in the<br>annexes to have an explanation on how it<br>should be filled in.<br>With regard to card reporting, the respondent<br>specifically queried ifpayment transactions|While the EBA acknowledges the merit of practical<br>explanation, explanations for each field cannot be<br>provided in the GL. In addition, it is not possible to further|_No change_|

<!-- page 115 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||should include all types of card transactions<br>(ATM, POS, e-commerce, etc.), the difference<br>between remote and non-remote, the<br>definition of ‘SCA’, etc.|define ‘remote’ or ‘SCA’, given that both terms are<br>defined at Level 1 in PSD2.||
|[129]|Data<br>breakdow<br>n|One respondent queried whether Article 7.9<br>should be reworded to allow for product-level<br>segmentation, and if Annex 3 should allow for<br>SCA TRA exemption thresholds to be applied<br>at product level.|The EBA considered these queries and arrived at the view<br>that the recording of fraud data should:<br>(i) contribute to assessing the effectiveness of applicable<br>regulations, identifying fraud trends and potential risks,<br>assessing and comparing fraud data between different<br>payment instruments;<br>(ii) enable PSPs to better assess security incidents or<br>emerging fraud trends and threats and contribute to<br>monitoring fraud, including by type of service and<br>payment instrument.<br>Therefore, the data should be collected by payment<br>instruments and not by payment products.|_No change_|
|[130]|Data<br>breakdow<br>n|Another respondent expressed the view that<br>Data Breakdown D3, Table A5.1, and Data<br>Breakdown D4, Table A4.1, seemed<br>problematic, as the categorisation of the rows<br>did not seem clear.|The breakdown has been deleted|_No change_|
|[131]|Data<br>breakdow<br>n|One respondent was not clear about whether<br>cash withdrawals were included in the<br>reporting or not.|The EBA clarifies that cash withdrawals are within the<br>scope of the Guideline, but only cash withdrawals<br>through cards. The EBA agrees that this may not have<br>been clearly stated in the draft Guidelines. For<br>transparency, the EBA has included a new Data<br>Breakdown E for cash withdrawals by card.|_New guideline 7.15:_<br>**The payer’s payment service provider (issuer)**<br>**should provide data in accordance with Data**<br>**Breakdown E in Annex 2 for all cash withdrawals**<br>**and fraudulent cash withdrawals through apps,**<br>**at ATMs, at bank counters and through retailers**<br>**(‘cashback’) using a card.**|

<!-- page 116 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[132]|Data<br>breakdow<br>n|Some respondents were unsure how they<br>would be able to distinguish between SCA<br>and non-SCA transactions.|The EBA is of the view that a number of changes will need<br>to be applied to PSPs’ existing systems in order to report<br>and collect the required data.|_No change_|
|[133]|Data<br>breakdow<br>n|One respondent queried the accuracy of<br>fraud data generally, given that there is no<br>certainty that fraud has occurred in the<br>absence of objective evidence, such as the<br>results of a police investigation. The<br>respondent was also of the view that the data<br>would result in underestimation of the<br>occurrence of fraud.|Fraudulent payment transactions should be reported as<br>soon as fraud is detected in order to allow CAs and PSPs<br>access to timely and fairly accurate data.<br>PSPs should report adjustments to the data referring to<br>any past reporting period at least up to one year old<br>during the next reporting window after the information<br>necessitating the adjustments is discovered.|_No change_|
|[134]|Data<br>breakdow<br>n|One respondent suggested adding the<br>category ‘card number usurpation’, as this is<br>the most frequent type of fraud encountered<br>in online payments and should not be<br>included in the ‘other’ category.|The EBA agrees and has added this category, although it<br>is referred to as ‘card details theft’.|_Change to Annex 2_|
|[135]|Data<br>breakdow<br>n|A number of respondents asked for<br>clarification regarding the various<br>geographical breakdowns, especially<br>regarding 1 and 2.|The revised EBA GL require only a geographical<br>breakdown of domestic, cross-border within the EEA and<br>cross-border outside the EEA transactions.|_See the changes highlighted in the response to_<br>_comment [48]_|
|[136]|Data<br>breakdow<br>n|One respondent was confused about the<br>requirement for transactions and fraudulent<br>transactions data and asked whether in Data<br>Breakdown D1 Tables A2 onwards must be<br>replicated.|The reporting format in Annex 2 has been changed to<br>make it clearer.|_Change to Annex 2_|
|[137]|Data<br>breakdow<br>n|Another respondent highlighted that it is not<br>always appropriate or practical to consider<br>each and every transaction as a separate case<br>of fraud. If the data from a card is intercepted<br>or the card is forged and then used to make a|The EBA considered these arguments and arrived at the<br>view that to report transactions by grouping them under<br>the same fraud event would not offer a clear picture of<br>how efficient a PSP’s monitoring mechanisms are.|_No change_|

<!-- page 117 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||number of transactions before it is blocked, it<br>is more appropriate to add the amounts and<br>group them under the same fraud event, as<br>they relate to the same card and the same<br>breach. Similarly, it is unclear, where fraud is<br>committed against multiple customers<br>through a single case of tampering with a<br>POS/ATM or a single instance of unauthorised<br>access to a system (of the PSP or a third<br>party), whether or not this should be counted<br>as a single event for the purposes of the fraud<br>reporting data collection.|Therefore, the principle remains that PSPs should report<br>on a transaction-by-transaction basis.||
|[138]|Data<br>breakdow<br>n|One respondent asked for alignment of the<br>terms ‘EEA Cross-border transactions’<br>(page 22 of the CP) and ‘Cross-border within<br>the EEA’ (page 33 of the CP).|The EBA has made the terminology used consistent<br>throughout the Guidelines.|_Changes throughout the Guidelines_|
|[139]|Data<br>breakdow<br>n|One respondent argued that PISPs cannot<br>initiate direct debits or card transactions and<br>therefore suggested that these should be<br>deleted.|The breakdown has been changed. Under the revised<br>Guidelines, data reported by PISPs in accordance with<br>Annex 2, Data Breakdown C (now H), should be broken<br>down only into credit transfers and others.|_Change to Annex 2, Data Breakdown H_|
|[140]|Data<br>breakdow<br>n|One respondent suggested that, should the<br>EBA decide to require the collection of data<br>on the cases specified in Guideline 1.1(b) and<br>(c), these fraud types could be managed<br>separately to gain a clearer and more<br>consistent picture of the effectiveness of the<br>security measures put in place by PSPs.|The fraud type included in Guideline 1.1(b), payer acting<br>fraudulently, has been excluded from the fraud<br>taxonomy set out in the Guidelines.<br>With regard to the other categories, the reporting<br>distinguishes between the two remaining categories, but<br>not for every data point.|_Change to Annex 2, Data Breakdown H_|

<!-- page 118 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[141]|Data<br>breakdow<br>n|One respondent suggested that it would be<br>useful to provide practical examples and an<br>operating compilation guide, together with a<br>dedicated taxonomy.|The EBA may wish to consider providing such documents<br>at the implementation stage of the Guidelines once they<br>have been adopted.|_No change_|
|[142]|Data<br>breakdow<br>n|Another respondent suggested removing the<br>contactless and unattended terminal<br>exemption from the credit transfer data<br>breakdown, as the view was that such<br>transactions did not exist.|These types of transactions are specified in the provisions<br>of Articles 11 and 12 of the RTS on SCA and CSC. These<br>exemptions are channel-agnostic, meaning that, while<br>there may not be business models catering for additional<br>options, they should not be excluded.|_No change_|
|[143]|Data<br>breakdow<br>n|A few respondents highlighted that the ASPSP<br>would not be able to provide data on PISP-<br>initiated transactions, given that there is no<br>requirement for identification until the RTS<br>apply.|The EBA considered this argument and arrived at the<br>view that ASPSPs should report fraudulent payments via<br>a PISP on a best-effort basis until the RTS become<br>applicable, as they will not always be able to determine<br>whether it is a PISP or a PSU making the payment.||
|[144]|Data<br>breakdow<br>n|References to the articles of the RTS on SCA<br>and CSC should be updated.|The EBA has updated the references.|_Changes in references to the relevant articles of_<br>_the RST on SCA and CSC_|
|[145]|Data<br>breakdow<br>n|A large number of respondents were<br>concerned about the different geographical<br>breakdowns. Some suggested keep Geo 3 for<br>everything; others using Geo 2 only; others<br>still suggested distinguishing between EE and<br>non-EEA transactions without making a<br>distinction between cross-border and<br>domestic transactions; and one respondent<br>suggested expanding the country-by-country<br>breakdown to all countries, rather than just<br>EEA countries, on the basis that the additional<br>work would be minimal.|The EBA considered these arguments and revised the GL,<br>which now require only a geographical breakdown of<br>domestic, cross-border within the EEA and cross-border<br>outside the EEA transactions. See the response to<br>comment [48].|_See the changes highlighted in the response to_<br>_comment [48]_|

<!-- page 119 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||Some of these respondents also expressed<br>concerns about the articulation between the<br>different levels and detailed ‘Geo 3’ while<br>sums may be at ‘Geo 1’ or ‘Geo 2’.|||
|[146]|Data<br>breakdow<br>n|One respondent asked for more clarity on the<br>distinctions between the data required in<br>quarterly reporting and those required in<br>annual reporting.|The revised GL no longer require quarterly data<br>reporting.|_Annex 3 has been deleted_|
|[147]|Data<br>breakdow<br>n|One respondent queried whether<br>transactions in a currency other than that<br>used by the Member State in question should<br>be considered domestic payment transactions<br>if the payer’s and the payee’s PSPs are<br>located in the same Member State.|The geographical breakdown does not take into account<br>currency when considering whether a payment<br>transaction is domestic or not. The definition of<br>‘domestic’ is included in Guideline 1.6(b) and (c).|_No change_|
|[148]|Data<br>breakdow<br>n|One respondent explained that the<br>determination of whether a transaction are<br>SCA or non-SCA and of the reasons for the<br>decision is made in real time and not stored<br>as part of the transaction information.<br>The respondent also highlighted the fact that<br>one-leg-in/-out transactions are not within the<br>scope of SCA but are still to be reported on the<br>data breakdown.<br>The respondent also queried whether all<br>cross-border transactions need to be reported<br>with a breakdown by country for EEA<br>countries.<br>The respondent also queried whether a<br>transaction was domestic if the payer’s and|The EBA agrees that the reporting may require some<br>changes to existing systems.<br>The EBA is of the view that including one-leg-out<br>transactions will provide valuable information.<br>The revised Guidelines require only a geographical<br>breakdown of domestic, cross-border within the EEA and<br>cross-border outside the EEA transactions. See the<br>response to comment [48].<br>The definition of ‘domestic transactions’ is provided in<br>Guideline 1.6(a) and (b).||

<!-- page 120 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||the payee’s PSPs were located in the same<br>Member State.<br>The respondent mentioned that paragraph 24<br>of section 3.2 of the Final Report refers to<br>placing funds falling under PSD2 and queried<br>where these should be reported.<br>The respondent also highlighted that a<br>country-by-country breakdown is not<br>specifically required under Guideline 4.<br>The respondent asked for the requirement for<br>distinction between remote and non-remote<br>for transactions falling under different types of<br>exemptions to be deleted, arguing that it was<br>unnecessary.<br>The respondent finally asked for clarification<br>of the meaning of ‘SCA and non-SCA<br>authentication methods’ in the context of<br>fraud reporting.|The EBA is of the view that placing funds should not be<br>included.<br>The country-per-country breakdown has been deleted.<br>The requirement for a distinction between remote and<br>non-remote for transactions falling under different types<br>of exemptions has been deleted.<br>‘SCA’ and ‘non-SCA’ refer to the definition of ‘SCA’ under<br>PSD2 and the obligations under the RTS that will apply<br>from September 2019.|_Changes to the geographical breakdown as_<br>_highlighted in Annex 1_<br>_Changes throughout Annex 2_|
|[149]|Data<br>breakdow<br>n|A number of respondents ask for clarification<br>regarding the use of the term ‘MOTO’.|The EBA notes that this term has been deleted from the<br>Guidelines.|_See the response to comment [58]_|
|[150]|Data<br>breakdow<br>n|A number of respondents were of the view<br>that the types of fraud for card reporting did<br>not correspond to existing codes for fraud<br>defined by card schemes.|See the response to comment [60].|_No change_|
|[151]|Data<br>breakdow<br>n|A number of respondents expressed concerns<br>about the differences in the concept of<br>‘domestic’ depending on the payment|The EBA disagrees with the comments and is of the view<br>that explanations are provided in the Guidelines.|_No change_|

<!-- page 121 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**<br>**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|
|||instrument and channel, as specified in<br>Guideline 1.6:<br>–<br>for non-card-based payments and<br>remote card-based payment transactions,<br>‘domestic’ refers to situations where the<br>payer’s PSP and the payee’s PSP are both in<br>the same Member State;<br>–<br>for non-remote card-based<br>payments, ‘domestic’ means ‘where the<br>issuer, the acquirer and the location of the<br>point of sale (POS) or automated teller<br>machine (ATM) used are located in the same<br>Member State’.<br>The respondents were of the view that this<br>geographical breakdown was not consistent<br>with other explanations, as it ignores cases in<br>which the terminal (ATM or POS) is in a<br>different Member State from the issuer and<br>acquirer. It also presents issues when the<br>payer’s PSP and the terminal are both<br>Member States but the payee’s PSP is outside<br>the EEA, for example in Switzerland, or where<br>the payee’s PSP and the terminal are both in<br>Member States but the payer’s PSP is not.<br>Some of these respondents asked the EBA to<br>clarify the geographical breakdowns for non-<br>remote card-based transactions. Others asked<br>the EBA to define ‘domestic’ solely based on<br>the location of the issuer and location of the<br>POS or ATM on the acquiring side.||

<!-- page 122 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[152]|Data<br>breakdow<br>n|One respondent expressed concerns about<br>the mismatch between the EBA Guidelines,<br>referring to EEA countries, and the ECB<br>Regulation on payment statistics, which<br>focuses on the EU only.|See the response to comment [10].|_No change_|
|[153]|Data<br>breakdow<br>n|One respondent expressed the view that the<br>low-value exemption should apply to the<br>payee’s PSP as well as the payer’s PSP.|The EBA agrees and these exemptions have been<br>included in the final Guidelines in Annex 2, Data<br>Breakdown D.|_Additional row in Data Breakdown C under_<br>_exemptions (formerly Data Breakdown D4)_|
|[154]|Data<br>breakdow<br>n|Another respondent asked for clarification<br>regarding the TRA exemption and whether<br>the payee’s PSP should report instances<br>where the issuer uses this exemption and the<br>link with liability under Article 74(2) PSD2.|The EBA clarifies that the payee’s PSP should report<br>under the TRA exemption only those cases where the<br>payee’s PSP has used this exemption (the decision made<br>by the payer’s PSP is not relevant).|_No change_|
|[155]|Data<br>breakdow<br>n|One respondent argued that recurring<br>transactions are not relevant and should not<br>be counted given that they are initiated by<br>the payee and not the payer and therefore<br>not within the scope of SCA.|The EBA is of the view that card transactions are initiated<br>by the payer through the payee and are therefore within<br>the scope of SCA, as explained in the Final Report on the<br>draft RTS on SCA and CSC.|_No change_|
|[156]|Data<br>breakdow<br>n|Another respondent argued that direct debits<br>should be excluded, as they are payee-<br>initiated and therefore within the scope of<br>SCA.|While direct debits are indeed outside the scope of SCA,<br>they are important payment instruments and fraud may<br>take place. The EBA has therefore deleted the SCA<br>breakdown but kept the general table for direct debits.|_No change_|
|[157]|Data<br>breakdow<br>n|One respondent queried what non-remote<br>credit transfers initiated electronically were<br>and suggested this might need to be deleted.|It is the EBA’s understanding that, for instance, in some<br>countries credit transfers can be initiated at the POS.|_No change_|
|[158]|Data<br>breakdow<br>n|One respondent queried whether the payee’s<br>PSP would have the information on the form|The question of consent is outside the scope of these<br>Guidelines.|_No change_|

<!-- page 123 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||of consent and suggested it might need to<br>retrieve this from the payer’s PSP.|||
|[159]|Data<br>breakdow<br>n|One respondent was unclear about the type<br>of fraud the following case should be<br>reported as: the fraudulent payer has given<br>stolen payment data to the payee in order<br>not to be debited.|As mentioned in comment 41, the revised GL fraud<br>resulting from the payer being a fraudster should no<br>longer be reported. On that basis, the case mentioned by<br>the respondent should not be reported.|_See the response to comment [41] in reference to_<br>_the deletion of former Guideline 1.1.b_|
|[160]|Data<br>breakdow<br>n|One respondent was unclear about the<br>specific fraud cases that correspond to<br>‘modification of a payment order by the<br>fraudster’ or ‘manipulation of the payer to<br>issue a payment order’ for card payments and<br>how they can be identified. In the<br>respondent’s view, card issuers only register<br>the fraud type corresponding to ‘card not<br>present’ transactions, without any other<br>details.<br>The respondent also suggested that the<br>payee’s PSP would not know whether SCA had<br>been applied or not. In the respondent’s view,<br>it would not be possible to fill in any of Table<br>A4 (page 44).|The EBA is of the view that the Guidelines may require<br>providers to adapt their systems.|_No change_|
|[161]|Data<br>breakdow<br>n|One respondent suggested that PSPs would<br>not be able to report the information<br>contained in Table A7 of Data Breakdown D3<br>or Table A6 of Data Breakdown D4 in Annex 2,<br>i.e. initiation of card-based transactions via<br>PISPs.|The breakdown has been deleted.|_No change_|

<!-- page 124 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[162]|Data<br>breakdow<br>n|Table 4.2. in Annex 2, Data Breakdown D4,<br>requires payees’ PSPs to report the reasons<br>for authentication via non-SCA. The<br>respondent suggested deleting the category<br>‘recurring transaction’ as recurring<br>transactions are not initiated by the payer.<br>The respondent also suggested deleting<br>references to the TRA exemption on the basis<br>that it could not be used by payees’ PSPs.|Recurring card transactions, like card payments more<br>generally, are initiated by the payer through the payee.<br>Therefore, the EBA is of the view that this category<br>should not be deleted.<br>The EBA also clarifies that the TRA exemption may be<br>used by the payee’s PSP.|_No change_|
|[163]|Data<br>breakdow<br>n|One respondent highlighted the erroneous<br>blank line or typo in Table A5.2.1.a, Annex 2,<br>‘Transaction intervals’, page 42.|The EBA has addressed this formatting issue.|_Change to Annex 2_|
|[164]|Data<br>breakdow<br>n|Given that direct debit recalls can happen<br>over a long period (eight weeks<br>unconditional, 13 months with evidence), this<br>is likely to lead to updates to previous<br>reporting periods.|As specified in paragraph 20 of section 3.2 of the Final<br>Report, refunds under eight weeks should not be<br>automatically reported, as they do not always indicate<br>fraud cases; such transactions should be reported only if<br>they were subject to fraud and the reporting PSP was<br>aware that this was the case, without implying any legal<br>obligation to ask the payment service user whether this<br>was the case.|_Clarification provided in paragraph 20 of section_<br>_3.2_|
|**Feedback o**|**n responses**|**to question 8**|||
|[165]|Double<br>counting<br>and<br>double<br>reporting|A number of respondents agreed with the<br>EBA that the Guidelines achieved an<br>acceptable compromise between the<br>competing needs to receive comprehensive<br>data and minimise double counting and<br>double reporting.|The EBA concurs with the view expressed by these<br>respondents.|_No change_|

<!-- page 125 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[166]|Double<br>counting<br>and<br>double<br>reporting|One respondent queried whether on-us<br>transactions (i.e. transactions where the<br>payer and the payee use the same PSP) were<br>included.|It is the EBA’s view that PSPs should report all total and<br>fraudulent payment transactions, including on-us<br>transactions, that have been initiated and executed<br>and/or acquired.|_No change_|
|[167]|Double<br>counting<br>and<br>double<br>reporting|Some respondents argued that, given the lack<br>of information, rare data sharing and risk of<br>double reporting and double analysis, PISPs<br>should be exempt from reporting fraud<br>information in order to ensure the efficiency<br>of the framework.|Please see the response to comment [67].|_No change_|
|[168]|Double<br>counting<br>and<br>double<br>reporting|One respondent did not agree with the<br>requirement for PSPs to retrospectively<br>restate net losses, as money is recovered with<br>regard to any past reporting period at least<br>up to one year old.|The EBA came to the decision that the provision of<br>accurate and high-quality data relating to the recovery of<br>funds would be very difficult due to the lack of<br>harmonised practices for recording such data, and has<br>therefore abandoned the references to net fraud and<br>recovery of funds.|_All references to net fraud and recovery of funds_<br>_have been removed_|
|[169]|Double<br>counting<br>and<br>double<br>reporting|One respondent suggested referring to<br>‘initiation’ and ‘acquiring’ rather than ‘sender’<br>and ‘receiver’.|Please see the response to comment [65].|_See the response to comment [65]_|
|[170]|Double<br>counting<br>and<br>double<br>reporting|To avoid double counting in the area of cards,<br>one respondent suggested that the issuer<br>report fraud for transactions outside the EEA<br>while the acquirer report for all its merchants<br>within the EEA.<br>Other respondents suggested that only the<br>initiating side (card issuer) should report.|The EBA is of the view that, in order for CAs to be in a<br>position to obtain a comprehensive view of fraudulent<br>transactions in card payments, the PSP of both the issuer<br>and the acquirer should report data. This will prevent CAs<br>having only a partial view of any fraudulent payment flow<br>and enable them to more comprehensively capture and<br>identify the origin, source and destination of fraudulent<br>payment transactions.|125<br>_Guideline 3.1 in the GL addressed to NCAs_<br>‘The competent authority should report the<br>**volumes and**values of payment transactions and<br>fraudulent payment transactions in line with GL<br>2.1 and 2.2. To avoid double counting, data should<br>not be aggregated across**the**different**data**<br>**breakdowns in Annex 2**~~payment service~~<br>~~categories~~**~~.~~’**|

<!-- page 126 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||They explained that varying data quality and<br>interpretation ambiguities as well as differing<br>time delays between the payer’s and the<br>payee’s PSPs might lead to different numbers<br>and thus unclear double counting calculations.<br>Others simply asked for greater clarity and<br>examples to show why both sides should<br>report.|Guideline 3.1 of the Guidelines addressed to CAs clarify<br>that the data obtained from the issuer’s and the<br>acquiring side should not be added to ensure that there<br>is no double counting. Guideline 3.1 has been slightly<br>rephrased for clarity.||
|[171]|Double<br>counting<br>and<br>double<br>reporting|Focusing on payments from money mule<br>accounts (i.e. accounts created for the sole<br>purpose of transferring money that is the<br>product of crime), one respondent argued<br>that such payments could be subject to<br>double counting. A payment leaving an<br>account could be reported as third party<br>fraud and the same funds could subsequently<br>be reported as first party fraud at another<br>end point.|See the response to comment [44]. The EBA notes that<br>first party fraud is no longer part of the reporting and<br>that, as mentioned in the response to comment [170],<br>CAs are not to add the data received across the different<br>data breakdowns. It is therefore the EBA’s view that the<br>risk of double counting would be minimal.|_No change_|
|[172]|Double<br>counting<br>and<br>double<br>reporting|One respondent argued that transfers<br>between two internally held accounts by the<br>same customer should be excluded to avoid<br>double counting.|It is the EBA’s view that PSPs should report all payment<br>transactions and fraudulent payment transactions that<br>have been initiated and executed (including acquired).<br>This includes transfers between two internally held<br>accounts by the same customer. The EBA also notes that<br>there is a specific exemption from applying SCA for such<br>transactions and that data on the use of such exemptions<br>is to be reported under Data Breakdowns A, C, D and F.|_No change_|
|[173]|Double<br>counting<br>and|One respondent expressed the view that the<br>payee’s PSP, in the case of money remittance<br>or e-moneytransactions under GL 1.3 to 1.5,|As explained in the GL, the data to be reported by the<br>money remitter includes only transactions where funds<br>have been transferred bya moneyremitter PSP from its|_Guideline 1.3:_<br>In the case of money remittance services where<br>funds were transferred from apayer’spayment|

<!-- page 127 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||double<br>reporting|should not report, on the basis that no<br>further evidence could be gained through<br>double reporting.|accounts to a beneficiary account and e-money<br>transactions. It is therefore the EBA’s view that no double<br>reporting will take place. Guidelines 1.3 to 1.5 have been<br>amended to provide more clarity.|service provider to a payer’s money remitter<br>payment service provider**(as part of a money**<br>**remittance payment transaction)**, it is the payer’s<br>payment service provider, rather than the money<br>remitter payment service provider, who should<br>report the payment transactions from the payer’s<br>payment service provider to the money remitter<br>~~as the former executed the payment transaction.~~<br>~~These~~**Such**transactions should not be reported<br>by the payment service provider of the beneficiary<br>**of the money remittance payment transaction**.<br>_Guideline 1.4:_<br>~~The tr~~ansactions and fraudulent transactions<br>where funds have been transferred by a money<br>remitter payment service provider from its<br>accounts to a beneficiary account,**including**<br>**through arrangements offsetting the value of**<br>**multiple transactions (netting arrangements),**<br>should be reported by the money remitter<br>payment service provider~~via the form~~**in**<br>**accordance with Data Breakdown G** **in Annex****~~2~~**~~/F.~~<br>~~These transactions should not be reported by the~~<br>~~payment service provider of the beneficiary.~~<br>_Guideline 1.5:_<br>~~The tr~~ansactions and fraudulent transactions<br>where e-money ha~~ve~~**s**been transferred by an e-<br>money provider to a beneficiary account,<br>including~~the case~~where the payer's**payment**<br>**service provider**~~PSP~~is identical to the payee's<br>payment service provider, should be reported by<br>the e-money provider**in accordance with** ~~using~~|

<!-- page 128 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||||Data Breakdown**F**~~A~~**in Annex****~~2~~**~~/E.~~Where the<br>**payment service providers**~~PSPs a~~re**different**<br>~~distinct,~~payment is~~only r~~eported**only**by the<br>payer’s PSP to avoid double counting.|
|[174]|Double<br>counting<br>and<br>double<br>reporting|One respondent expressed the view that<br>there was a risk of double counting when<br>reporting the fraud types ‘modification of a<br>payment order by the fraudster’ and<br>‘issuance of a payment order by the<br>fraudster’. In the respondent’s view, in both<br>cases, the payment order has not been issued<br>by the payer.<br>The respondent invited the EBA to clarify that<br>‘modification of a payment order by the<br>fraudster’ is only a sub-type of ‘issuance of a<br>payment order by the fraudster’.|The<br>EBA<br>disagrees<br>with<br>the<br>respondent<br>that<br>‘modification of a payment order by the fraudster’ is only<br>a sub-type of ‘issuance of a payment order by the<br>fraudster’. In the EBA’s view, the categories are mutually<br>exclusive and refer to two different processes, one<br>relating to issuance and the other to modification (i.e. the<br>issuance was not fraudulent).<br>The EBA therefore disagrees that any double counting<br>will take place.|_No change_|
|[175]|Double<br>counting<br>and<br>double<br>reporting|One respondent asked for further clarification<br>on how to avoid double counting when<br>aggregating data.|The EBA is unclear on what the respondent means by<br>‘aggregating’ data. Data aggregation in the GL refers to<br>CAs aggregating data from all PSPs to provide<br>anonymised data to the ECB and the EBA.|_No change_|
|[176]|Double<br>counting<br>and<br>double<br>reporting|One respondent asked for clarification on<br>whether the acquirer is required to report all<br>fraud where it has observed an alleged<br>financial loss or only in cases where it<br>receives a notification from the user.|Guideline 6.2 states that PSPs should report all<br>fraudulent payment transactions from the time fraud has<br>been detected, such as through a customer complaint or<br>other means, regardless of whether or not the case<br>related to the fraudulent payment transaction has been<br>closed bythe time the data are reported.|_No change_|
|[177]|Double<br>counting<br>and|One respondent expressed confusion about<br>how to identify where to deduct double<br>reporting from the payee’s PSP side.|The EBA is of the view that the payee’s PSP should not<br>need to deduct any transactions, given that any double<br>reportingwould takeplace through differentproviders|_No change_|

<!-- page 129 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||double<br>reporting||reporting, rather than through reporting from the same<br>provider.||
|[178]|Double<br>counting<br>and<br>double<br>reporting|A number of respondents suggested clarifying<br>that only the ASPSP (i.e. the payer’s PSP)<br>should report whenever a fraudulent<br>transaction is executed; PISPs and the payee’s<br>PSP should not report.|The EBA acknowledges that PISPs’ data may increase the<br>risk of double counting and that therefore PISPs data<br>should be reported individually under a separate heading<br>from the data of the ASPSP. The number or value of<br>transactions that are recorded under different headings<br>should not be summed, eliminating the risk of double<br>counting.|_No change_|
|[179]|Double<br>counting<br>and<br>double<br>reporting|One respondent expressed the view that<br>PISPs should report data but that the payer’s<br>PSP should not to avoid double reporting.|In the EBA’s view, the PSP reporting credit transfers<br>should report the amount of those that were initiated by<br>PISPs. These data would not be summed with data from<br>PISPs by CAs under Guideline 3.1 of the Guidelines to CAs<br>(see the response to comment [170]), and it is therefore<br>the EBA’s view that there no double counting will take<br>place.|_No change_|
|[180]|Double<br>counting<br>and<br>double<br>reporting|Another respondent explained that<br>fraudulent transactions where an SCA was<br>required (e.g. 3D Secure) cannot be charged<br>back and will always be reported as fraud<br>only by a payer’s PSP, suggesting that perhaps<br>the focus should therefore be on the payer’s<br>PSP reporting rather than the payee’s PSP.|The EBA notes that for most payment services (credit<br>transfers, e-money operations and others) only the<br>payer’s PSP is required to report data in its issuing (or<br>initiating) capacity (with the exception of card payments<br>data and PISPs’ data), and there is no requirement for the<br>payee’s PSP to report. Further clarification has been<br>provided in Guideline 2.11.|_Guideline 2.11:_<br>For the purpose of avoiding double-counting~~as~~<br>~~much as possible and maintaining the quality of~~<br>~~the data,~~the**payer’s**payment service**provider**<br>should submit data in~~their~~ **its issuing (or**<br>**initiating) capacity** ~~as the sending participant in a~~<br>~~transaction.~~As an exception,**data**for card<br>payments~~, data~~should be**reported both by the**<br>~~submitted by payment service providers in their~~<br>~~capacity as both~~payer’s payment service provider<br>~~(i.e. counted on the issuing side in the country~~<br>~~where the transaction originates)~~and**by the**<br>payee’s payment service provider**acquiring the**<br>**payment transaction** ~~(i.e. counted on the~~|

<!-- page 130 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||||~~acquiring side in the country in which the~~<br>~~transaction is received).~~The two perspectives<br>should be reported separately, with different<br>**breakdowns** ~~forms a~~s detailed in Anne~~xes~~2~~and 3~~<br>~~respectively.~~ **In the event that there is more than**<br>**one**<br>**acquiring**<br>**payment**<br>**service**<br>**provider**<br>**involved, the provider that has the contractual**<br>**relationship with the payee should report.**<br>~~competent authorities may wish to require both~~<br>~~acquirers and sub-acquirers to report and to do so~~<br>~~separately.~~ **In addition, for direct debits,**<br>**transactions must be reported by the payee’s**<br>**payment service provider only, given that these**<br>**transactions are initiated by thepayee.**|
|[181]|Double<br>counting<br>and<br>double<br>reporting|Another respondent still highlighted the risk<br>of overreporting of fraud transactions<br>through multiple PSPs (payer ASPSPs, PISPs<br>acting on behalf of the payer or the payee,<br>PSPs acting as transactions acquirers on<br>behalf of the payee), with a specific emphasis<br>on PISPs being affected by ‘overreporting’.|See the responses to comments [180], [170] and [179].|_No change_|
|[182]|Double<br>counting<br>and<br>double<br>reporting|One respondent highlighted that the<br>requirement to report both gross and net<br>fraudulent transactions would lead to further<br>overreporting of fraudulent transactions.|As mentioned in the responses to comments [76] and<br>[77] the EBA has concluded following the responses<br>received to the consultation that net fraud should not be<br>reported.|_Deletion_<br>_of_<br>_references_<br>_to_<br>_net_<br>_fraud_<br>_in_<br>_Guidelines 1.6(g), 2.4, 7, 8.3(g) and 9.4, as well as_<br>_Annex 2 in all the data breakdowns_|
|[183]|Double<br>counting<br>and<br>double<br>reporting|One respondent queried which data<br>breakdown a PSP that is both acquirer and<br>issuer should use.|A PSP that is both acquirer and issuer should report<br>different data under Data Breakdowns C and D,<br>depending on the service provided.|_No change_|

<!-- page 131 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[184]|Double<br>counting<br>and<br>double<br>reporting|Another respondent queried whether the<br>acquirer should report a fraudulent payment<br>transactions when an economic loss is<br>detected or only when it receives a PSU’s<br>notification.|PSPs should report fraudulent payment transactions that<br>have been executed, regardless of whether any financial<br>loss has been incurred.|_No change_|
|[185]|Double<br>counting<br>and<br>double<br>reporting|Another respondent still cautioned against<br>theoretical clear-cut delineations between<br>the different categories, arguing that they<br>may not always be clear in real-world<br>scenarios. For example, in a scenario where a<br>bank acting as a money agent in the<br>transaction chain, is subject to hacking or a<br>cyber-breach that results in funds being sent<br>out of a bank account through a money<br>remitter, who would have to report? The<br>bank or the money remitter?|Please see the response to comment [173].|_No change_|
|[186]|Double<br>counting<br>and<br>double<br>reporting|One respondent argued that reporting on<br>payment transactions was already required<br>under the ECB Regulation on payment<br>statistics (Regulation EU 1409/2013) and that<br>reporting on net fraud was already required<br>as part of operational risk reporting under<br>Basel II agreements.|The EBA is aware of the existing overlaps with the ECB<br>Regulation on payment statistics and has for this reason<br>been working in close cooperation with the ECB to ensure<br>that the data required are consistent with the ECB<br>Regulation where there is an overlap. The EBA and the<br>ECB have also taken into account the outcome of the<br>fact-finding exercise carried out by the ECB for a potential<br>revision of the ECB Regulation. The proposed reporting<br>under the Guidelines differs in some areas from the<br>reporting required under the ECB Regulation on payment<br>statistics and Basel II. This reflects the different rationales<br>for reporting. The EBA also notes that the Guidelines no<br>longer require the reporting of net fraud.|_No change_|

<!-- page 132 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[187]|Double<br>counting<br>and<br>double<br>reporting|One respondent explained that, contrary to<br>the EBA’s argument that double counting can<br>be avoided by not adding up figures, it is<br>technically impossible for issuers and<br>acquirers to distinguish those actions that<br>have already been reported by other issuers<br>or acquirers with reference to individual cases<br>of fraud or individual fraudulent transactions.<br>Some respondents argued that double<br>counting and double reporting  could not be<br>avoided following the EBA’s approach with<br>respect to credit card payments and asked<br>the EBA to explicitly exclude credit card<br>acquirers from fraud reporting.<br>One respondent further suggested that<br>acquirers should deduct reports sent by<br>issuers from their counting of fraud reporting,<br>so that double reporting would be avoided in<br>total. Without taking into account fraud<br>reports by the issuer, the acquirer is obliged to<br>report only frauds from sources other than the<br>issuer, and double counting may be avoided.|PSPs should report all executed fraudulent transactions<br>either from the issuer or from the acquirer or both. As<br>these breakdowns will not be summed up, there is no<br>need for the issuer to verify if the transaction was also<br>reported by the acquirer and vice versa. Credit card<br>acquirers are not excluded from the reporting.|_No change_|
|[188]|Double<br>counting<br>and<br>double<br>reporting|One respondent disagreed with the EBA that<br>established branches could report separately<br>to the host authority, given that often<br>branches simply act as sales offices with<br>centralised data processing at the home<br>Member State PSP headquarters, particularly<br>for multinational B2B customers. Separating<br>fraud-related data would be very<br>burdensome for PSPs with branches.|In line with the monitoring and reporting set out in<br>Article 29(2) PSD2 and in Article 40 CRDIV for credit<br>institutions, the established branch of an EEA’s PSP<br>should report to the CA of the host Member State where<br>it is established, separately from the data of the PSP in<br>the home Member State.|_No change_|

<!-- page 133 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||If, however, the EBA were to retain the<br>concept of separate reporting through<br>established branches, the respondent asked<br>that the EBA clarify whether those fraudulent<br>transactions that are reported by the branch<br>to the host country CA should be deducted<br>from the central reporting of the PSP to the<br>home country CA.|The EBA believes that this option will ensure accurate<br>information on the number of payment transactions and<br>will not be excessively costly or difficult to apply.<br>The EBA also confirms that data from established<br>branches should be deducted from central reporting. The<br>EBA notes, finally, that this is in line with current practice<br>under the ECB Regulation on payment statistics.||
|**Feedback o**|**n responses**|**to question 9**|||
|[189]|Separating<br>corporate<br>from<br>consumers<br>’<br>transactio<br>ns|A number of respondents agreed with the<br>EBA that an additional breakdown was not<br>necessary, as the difference is not relevant<br>for PSPs and would be difficult, thus<br>increasing the reporting burden.<br>In their view, the introduction of this<br>additional distinction for all services and<br>payment instruments identified by the EBA to<br>the current reporting model would entail a<br>heavy implementation cost that would<br>outweigh the potential benefits.<br>They also argued that such a distinction could<br>not be accurately or consistently applied. In<br>some cases, the distinction would be relatively<br>straightforward, for example for cards, but for<br>P2P platform payments, for example, the<br>distinction could be more difficult. The<br>requirement to break fraud data down on this<br>basis would then be more onerous and give<br>rise to inaccurate data.|The EBA agrees with the comments and maintains its<br>view that an additional breakdown into consumer and<br>corporate transactions would be overly complex and<br>burdensome with limited added value. The EBA has<br>therefore not introduced such an additional breakdown<br>into the revised GL.|_No change_|

<!-- page 134 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[190]|Separating<br>corporate<br>from<br>consumers<br>’<br>transactio<br>ns|Others disagreed with this view and thought<br>that:<br>-<br>Such a breakdown is essential to<br>understanding exactly where consumer<br>detriment is taking place (avoiding<br>misleading data).<br>-<br>Commercial card business reported<br>under PSD2 should be split into personal<br>and non-personal.<br>-<br>A separate commercial card reporting<br>line for non-cardholder-linked products,<br>such as virtual and lodge commercial<br>card products, would be required. These<br>products experience extremely low levels<br>of fraud.<br>-<br>The difference in scope, frequency,<br>average amount and purpose<br>(statistically) between the payment<br>transactions made by consumers and<br>those made by other PSUs should lead to<br>different monitoring criteria for<br>payments made by consumers and those<br>made by other PSUs.<br>-<br>There are differences between these<br>services from liability and service<br>perspectives.<br>-<br>Fraud methods are more sophisticated<br>and targeted in relation to larger PSUs<br>than in the consumer segment.|The EBA maintains its view that an additional breakdown<br>into consumer and corporate transactions would be<br>overly complex and burdensome with limited added<br>value. The EBA has therefore not introduced such an<br>additional breakdown into the revised GL.|_No change_|

<!-- page 135 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||In those respondents’ view, such a distinction<br>would help PSPs to better target their efforts<br>on fraud prevention, and would fill a gap in the<br>data that are currently monitored and<br>reported. In addition, some respondents<br>stated that the distinction might be helpful in<br>the context of a potential new corporate<br>exemption under the RTS on SCA and CSC.|||
|[191]|Separating<br>corporate<br>from<br>consumers<br>’<br>transactio<br>ns|Some respondents suggested adding data on<br>the category of merchant involved in the<br>transaction (where known) as an alternative,<br>based on the merchant category codes<br>already used for card-based and some digital<br>wallet transactions, although possibly at a<br>higher level and with fewer codes to facilitate<br>reporting.|The proposal of using merchant category codes was<br>considered. However, the EBA concluded that such an<br>additional breakdown would be overly burdensome with<br>limited added value and therefore should not be<br>introduced.|_No change_|
|[192]|Separating<br>corporate<br>from<br>consumers<br>’<br>transactio<br>ns|Other respondents asked for clarification on<br>what was meant by ‘other PSUs’.|The EBA agrees that greater clarity would have been<br>needed in this regard. ‘Other PSUs’ referred to corporate<br>or business consumers.|_No change_|
|[193]|Separating<br>corporate<br>from<br>consumers<br>’<br>transactio<br>ns|A number of respondents disagreed with the<br>suggestion by EBA that there had been<br>reports of an increase in fraud figures at<br>corporate level.|The EBA has noted the comment. It was decided that the<br>additional breakdown was not required.|_No change_|

<!-- page 136 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[194]|Separating<br>corporate<br>from<br>consumers<br>’<br>transactio<br>ns|Some respondents suggested defining<br>corporate versus SME payment transactions,<br>highlighting that these definitions might vary<br>across Member States.|The suggestion that corporate versus SME payment<br>transactions should be defined was considered.<br>However, it was decided that the additional breakdown<br>was not required.|_No change_|
|**Other com**|**ments**||||
|[195]|Other<br>comments|One respondent expressed concern that the<br>RTS on SCA and CSC do not provide for<br>immediate legal recourse in a situation where<br>an ASPSP (bank) has built and got approval<br>for a dedicated API but this API, once<br>approved, fails to deliver as expected.|This comment is not related to the EBA GL on fraud<br>reporting and cannot therefore be addressed in this<br>feedback table.|_No change_|
|[196]|Other<br>comments|One respondent suggested that the EBA<br>review its GL in the context of the Bank for<br>International Settlements Committee on<br>Payments and Market Infrastructures (CPMI)<br>Methodology of the statistics on payments<br>and financial market infrastructures in the<br>CPMI countries, published in August 2017.|The EBA is of the view that the GL cannot be fully aligned<br>with the CPMI methodology due to the following<br>considerations:<br>-<br>Terminology: the EBA GL are secondary EU<br>legislation and should be aligned with the<br>terminology<br>and<br>definitions<br>used<br>in<br>PSD2,<br>Regulation<br>(EU)<br>2015/751,<br>Regulation<br>(EU)<br>No 260/2012 and Directive 2009/110/EC.<br>-<br>Geographical perspective: the EBA GL are intended<br>to take an EU/EEA perspective while the CPMI<br>methodology has a global perspective.<br>In response to a number of comments by respondents,<br>the EBA has further aligned the GL as far as possible with<br>the methodology in the ECB Regulation on payment<br>statistics,which also has some similarities with the CPMI|_No change_|

<!-- page 137 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||||methodology, thus also ensuring some alignment with<br>the latter.||
|[197]|Other<br>comments|One respondent shared its view that<br>Article 80(2) PSD2 should be complied with<br>from 13 January 2018, given that fraud is<br>measured by PISPs on the basis of the<br>revocation of the payment order after the<br>PSU has consented to the initiation.|Article 80(2) PSD2<br>has<br>been<br>applicable<br>since<br>13 January 2018.|_No change_|
|[198]|Other<br>comments|One respondent queried how transactions in<br>branches should be reported (electronic or<br>non-electronic). For instance, a customer may<br>sign a form to consent for an electronic credit<br>transfer to then be executed.|The EBA notes that PSD2 refers to electronic payment<br>transactions. The GL cannot legally redefine terminology<br>defined at Level 1.|_No change_|
|[199]|Other<br>comments|Some respondents sought further guidance<br>on how PSPs with multiple brands and<br>product portfolios should report under the<br>GL.|The general principles of PSD2 apply. No reporting by<br>brands or product portfolio is envisaged.|_No change_|
|[200]|Other<br>comments|A number of respondents sought further<br>clarity on providing a breakdown of<br>contactless and unattended terminals<br>exemptions, authentication method and<br>reason for authentication method.|The respondents did not explain precisely what<br>clarifications they were seeking and the EBA was as a<br>result unable to address the comment.|_No change_|
|[201]|Other<br>comments|A number of respondents queried whether<br>prepaid cards should be included in the<br>reporting.|As<br>specified<br>in<br>Guideline 7.2(b),<br>prepaid<br>card<br>transactions are counted in e-money services.|_No change_|
|[202]|Other<br>comments|Some respondents disagreed with the<br>inclusion of reporting data outside the scope<br>of PSD2, for example MOTO.|For statistical purposes, the GL require data on electronic<br>and non-electronic transactions. However, the EBA<br>agrees with the respondents to the extent that the detail|_Changes to the data breakdowns in Annex 2_|

<!-- page 138 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
||||on non-electronic transactions is not necessary and the<br>related material has been deleted from Annex 2.||
|[203]|Other<br>comments|Some respondents queried the use of the<br>term ‘payer’s payment service provider’ in<br>the context of credit cards.|The EBA agrees that the reference may not be clear and<br>has added references to card issuing and acquiring to the<br>revised GL.|_Guideline 1.2:_<br>For the purposes of**Guideline** ~~paragraph 1~~.1<br>above, the payment service provider**(including**<br>**the**<br>**payment**<br>**instrument**<br>**issuer**<br>**where**<br>**applicable)**<br>should<br>report<br>only<br>payment<br>transactions that have been initiated and<br>executed**(including acquired where applicable)**.<br>Payment service providers should not report data<br>on payment transactions**that** ~~which,~~however<br>linked to any of the circumstances referred to in<br>**Guideline**~~paragraph 1~~.1, have not been executed<br>and have not**resulted in** ~~determined~~a transfer of<br>funds in accordance with PSD2 provisions.<br>_Guideline 1.6.b:_<br>For<br>non-remote<br>card-based<br>payment<br>transactions, ‘domestic payment transaction’<br>refers to a payment transaction where the**payer’s**<br>**payment service provider (**issuer**)**,**the payee’s**<br>**payment service provider (**acquirer**)**and the<br>~~location of the~~point of sale (POS) or automated<br>teller machine (ATM) used are located in the same<br>Member State.|
|[204]|Other<br>comments|A number of respondents asked for further<br>clarification on several terms and definitions:<br>– transactions initiated electronically;<br>– remote and non-remote;|The terms referred to in the respondent’s comment all<br>originate from Level 1 regulations or directives and<br>cannot legally be redefined in EBA GL. In addition as<br>mentioned in comment 58 paper based and MOTO have<br>been deleted from the guidelines.|_The sub-categories of MOTO and paper-based_<br>_payments_<br>_under_<br>_non-electronic_<br>_payment_<br>_transactions have been removed from Annex 2_|

<!-- page 139 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|||– paper-based;<br>– e-money;<br>– MOTO transactions.|||
|[205]|Other<br>comments|One respondent suggested combining all the<br>separate tables into one flat structure to<br>make it possible to slice and dice the data<br>across the various dimensions.|The EBA has reached the view that a flat structure would<br>probably be confusing for many PSPs and has therefore<br>kept the different tables.|_No change_|
|[206]|Other<br>comments|A few respondents expressed the view that<br>the average ECB reference exchange rate was<br>not available in the credit card processing<br>data settings.<br>They also argued that the use of average ECB<br>reference exchange rate constituted a very<br>broad approach to converting currencies.|The EBA agrees that this rate is not available for credit<br>cards and has therefore added further text to<br>Guideline 2.3, in line with the ECB regulations.|Guideline 2.3: A payment service provider<br>authorised, or a branch established, in a Member<br>State of the euro-area should report the values in<br>euro currency, whereas a payment service<br>provider authorised, or a branch established, in a<br>Member State  in the non-euro area should report<br>in the currency of that Member State.~~They~~ **The**<br>**reporting payment service providers**should<br>convert data for values of transactions or<br>fraudulent<br>transactions<br>denominated<br>in<br>a<br>currency other than the**euro currency or the**<br>**relevant**Member State’s official currency into<br>~~either the official~~**the**currency**they are supposed**<br>**to report in** ~~of the Member State of establishment~~<br>~~or the Euro currency,~~using**the relevant exchange**<br>**rates applied to these transactions or**the average<br>ECB reference exchange rate for the applicable<br>reporting period.|
|[207]|Other<br>comments|Some respondents expressed the view that<br>the distinction between remote and non-<br>remote was not relevant for credit transfers.|The EBA disagrees, on the basis that, in a number of<br>European countries, customers can make credit transfers<br>from an ATM. Such transactions would be considered<br>non-remote. The EBA has concluded that this breakdown<br>should therefore be included.|_No change_|

<!-- page 140 -->

|**Reference**<br>**number**|**Response**<br>**reference**|**Summary of responses received**|**EBA analysis and feedback**|**Amendments to the proposals**|
|---|---|---|---|---|
|[208]|Other<br>comments|Some respondents suggested that the use of<br>SCA or non-SCA data should also include<br>breakdowns by remote or non-remote and by<br>channel.|The EBA has considered this suggestion and has clarified<br>the cross-referencing of the data points by adding<br>numbering to the breakdowns in Annex 2.|_Changes to cross-referencing in data breakdowns_<br>_in Annex 2_|
|[209]|Other<br>comments|If a transaction where the payee’s PSP used<br>the TRA exemption turns out to be fraudulent,<br>the payer’s PSP should not count that<br>transaction in its fraud levels. By the same<br>token, it should be clarified that, if it is the<br>payer’s PSP using the TRA exemption and the<br>transaction turns out to be fraudulent, the<br>payee’s PSP’s fraud levels should not be<br>impacted.|The EBA is of the view that all fraudulent transactions<br>should be reported. Section 3.2 of the Final Report also<br>clarifies that, in the case of transactions processed by<br>more than one PSP (e.g. card transactions), the<br>fraudulent transactions included in the calculation for a<br>given PSP’s fraud rate should be based on (i) the<br>unauthorised transactions for which the PSP has borne<br>liability,<br>as<br>determined<br>in<br>accordance<br>with<br>Article 74 PSD2, and (ii) the fraudulent transactions that<br>have not been prevented by the PSP.|_Clarification_<br>_provided_<br>_in_<br>_paragraph 12_<br>_of_<br>_section 3.2_|
|[210]|Other<br>comments|A number of respondents recommended<br>adding a reference to the GL to the way in<br>which CAs will share in a timely manner with<br>all PSPs in the market relevant information on<br>the major incidents that small payment<br>institutions and small e-money institutions<br>have suffered.|The EBA is of the view that this is not relevant to the EBA<br>GL on fraud reporting.|No change|

<!-- page 141 -->
