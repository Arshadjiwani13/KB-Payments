---
document_id: g04-006
title: EMVCo — EMV 3-D Secure specifications overview
group: G04
group_title: Card Payments
also_in:
- G10
- G15
source: EMVCo
regulator: EMVCO
jurisdiction: GLOBAL
doc_type: specification
tier: 1A
status: in-force
licence: public
source_url: https://www.emvco.com/emv-technologies/3-d-secure/
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: ae466a3bf24e513ffa837756fe707f8f04abd7107007febf41e57b356d096101
converter: trafilatura/2.0
tags:
- 3ds
- cards
- emv
- emvco
- g04
- global
- specification
---

# EMVCo — EMV 3-D Secure specifications overview

> **Publisher:** EMVCo · **Jurisdiction:** GLOBAL · **Type:** specification · **Tier:** 1A · **Status:** in-force  
> **Source:** <https://www.emvco.com/emv-technologies/3-d-secure/>  
> **Retrieved:** 2026-12-10  
> EMVCo landing page for EMV 3DS 2.x protocol and SDK specs used for card-not-present authentication

---

EMV<sup>®</sup> 3-D Secure (EMV 3DS) helps payment card issuers and merchants around the world prevent card-not-present (CNP) fraud and increase the security of e-commerce payments.

Fighting payment fraud and checkout friction is key to businesses delivering a safe and convenient digital shopping experience for their customers. Payment card issuers and merchants use EMV 3DS to seamlessly authenticate consumers and safeguard against card-not-present (CNP) fraud.

EMV 3DS enables the exchange of data, or messages, between the merchant and the issuer to authenticate the consumer and approve the transaction. The data includes information about the transaction, payment method and device. Using this data, issuers can identify and prevent fraudulent card transactions quickly and accurately, without adding unnecessary friction to the payment process that often leads to abandoned purchases.

The EMV 3DS Specifications provide a common set of requirements that product providers can use to integrate this technology into their solutions to support seamless and secure e-commerce payments.

EMVCo maintains the EMV 3DS Specifications and supporting approval processes, and collaborates with the [PCI Security Standards Council](https://listings.pcisecuritystandards.org/assessors_and_solutions/vpa_agreement?return=%2Fassessors_and_solutions%2F3ds_sdks) on the security evaluation of EMV 3DS solutions.

Fraud Prevention

EMV 3DS helps issuers, acquirers and merchants prevent fraud across e-commerce channels and devices, while optimising the user experience for consumers.

Enhanced Security

An additional layer of security helps issuers, acquirers and merchants better prevent CNP fraud and ensure that the payment process is seamless for their customers.

Streamlined Authentication

Rich data and flexible authentication methods help improve the decision-making process for issuers to determine the legitimacy of a transaction. This results in increased transaction approval rates and fewer false declines.

Optimised Payment Experience

Consumers can use their preferred devices to shop online and expect quicker, easier authentication, fewer purchases inaccurately declined, and confidence in the safety of the transaction.

What is EMV 3DS?

EMV 3DS is an e-commerce fraud prevention protocol that enables consumer authentication for CNP purchases, without adding unnecessary friction to the checkout process.

How does EMV 3DS work?

EMV 3DS helps payment card issuers identify unauthorised e-commerce transactions quickly and accurately to prevent CNP fraud. It enables the exchange of data between the merchant and the payment card issuer to verify that the individual making a purchase with a payment card is the legitimate user of the card.

For e-commerce purchases where EMV 3DS solutions are used, the process works as follows:

- A consumer uses a payment card to make an online purchase on a mobile phone, tablet, laptop or other device.
- To confirm that the consumer making the purchase is the actual cardholder, the merchant uses EMV 3DS for authentication. The authentication process involves the merchant sending data or messages to the card issuer, which include details about the transaction, payment method and device information.
- The issuer uses this data to authenticate the consumer and approve the transaction. For many transactions, this means consumers simply click “Buy” and the payment is approved. For higher-risk transactions, issuers may choose to require further authentication as an added layer of security. In these cases, consumers must authenticate themselves using a challenge, such as a one-time passcode, knowledge-based questions, biometrics, or other methods.

What do the EMV 3DS Specifications provide?

The EMV 3DS Specifications provide a common set of requirements that product providers can use to integrate EMV 3DS technology into their solutions to support seamless and secure e-commerce payments.

The EMV 3DS Specifications:

- Support app-based purchases on mobile and other consumer devices
- Enable merchants to integrate authentication into their checkout process for both app- and browser-based implementations
- Specify use of multiple options for step-up authentication
- Specify a non-payment message category
- Enable merchant-initiated account verification
- Are flexible to accommodate global and local needs
- Are available royalty-free from the EMVCo website

Is EMV 3DS consistent with consumer privacy principles?

An EMV 3DS transaction utilises consumer data for the purpose of evaluating risk to prevent fraud. Merchants and issuers using this data for this purpose are responsible for complying with applicable privacy laws.

How does EMV 3DS support Strong Customer Authentication (SCA) requirements as described in the Second Payment Services Directive (PSD2) by the European Commission?

The Opinion of the European Banking Authority (EBA) published on 21 June 2019 recognised that protocols such as EMV 3DS provide a means for merchants and issuers to support the use of SCA.

Specifically, EMV 3DS supports SCA by enabling the use of two-factor authentication.

Its flexibility allows issuers to accommodate their authentication preferences. Moreover, issuers can consider risk and regulatory factors in deciding how the customer will be authenticated – for example, using a one-time passcode, knowledge-based questions or biometrics.

Does it matter which version of EMV 3DS is used to meet PSD2 SCA requirements?

The EBA notes that versions 2.0 and newer support a variety of SCA methods, while trying to ensure customer convenience, limiting fraud through data sharing and transaction risk analysis, and enable the use of exemptions set out in the Regulatory Technical Standards (RTS).

While EMV 3DS 2.1 supports SCA, EMVCo recommends that v2.2 (or higher) should be considered to access the optimum functionality.

EMV<sup>®</sup> 3-D Secure Whitepaper

The EMV 3-D Secure whitepaper is designed to help the 3DS community to better understand all the capabilities offered by the 3DS specification and provide use cases that highlight their benefits.

[View whitepaper](https://www.emvco.com/dynamic/emv-3-d-secure-whitepaper-v2/)

EMV 3DS UI/UX Guidelines

EMVCo maintains interactive EMV 3DS UI/UX Design Guidelines to help card issuers, merchants and solution providers optimise the EMV 3DS payment authentication experience for e-commerce consumers.

[View guidelines](https://3ds-ux-guidelines.emvco.com/)

EMV 3DS Secure Browser Best Practices

The Browser Best Practices are designed to help merchants and issuers better leverage the security features of EMV 3DS to ensure that all parties are protected during the transaction process, and consumers can expect a smooth and consistent checkout.

[View best practices](https://www.emvco.com/resources/emv-3-d-secure-browser-flow-best-practices/)

Use of FIDO Data in 3DS Messages Whitepaper

Developed in collaboration with FIDO Alliance, this EMVCo Whitepaper provides guidance to merchants, card issuers, acquirers and processors on how FIDO Authentication Data can be used in EMV 3DS messages to reduce fraud and friction for consumers in the payment process.

[View whitepaper](https://www.emvco.com/resources/emv-3-d-secure-white-paper-use-of-fido-data-in-3-d-secure-messages/)

More than a hundred organisations – including merchants, issuers, acquirers, payment networks, financial institutions, manufacturers, technology providers and testing laboratories – contribute their knowledge and expertise to the development of EMV Specifications.

EMVCo Associates can contribute their knowledge and expertise to shape the development of EMV Specifications.

EMVCo Subscribers can receive notice of pending EMV Specification developments and participate in a formal dialogue with EMVCo.

All industry participants can review and provide comments on new EMV Specifications and major updates before final publication.

Please login below. If you have forgotten your password, please click the [Lost your password?](https://www.emvco.com/wp-login.php?action=lostpassword) link.

EMVCo Associates, Subscribers and public users of EMVCo.com can create accounts to manage their engagement and participation with EMVCo. Using your EMVCo account, you can monitor queries and responses, and manage your profile.
