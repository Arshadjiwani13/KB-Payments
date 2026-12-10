---
document_id: g13-001
title: Wikipedia — Hardware security module
group: G13
group_title: Payment Technology Stack
also_in:
- G04
source: Wikipedia
regulator: WIKI
jurisdiction: GLOBAL
doc_type: overview
tier: '0'
status: reference
licence: public
source_url: https://en.wikipedia.org/wiki/Hardware_security_module
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 71e0f855f2492affb0b0644656e85a6276f7fad595873cd7616797b5245d0e9f
converter: trafilatura/2.0
tags:
- g13
- global
- overview
- pci-dss
- wiki
---

# Wikipedia — Hardware security module

> **Publisher:** Wikipedia · **Jurisdiction:** GLOBAL · **Type:** overview · **Tier:** 0 · **Status:** reference  
> **Source:** <https://en.wikipedia.org/wiki/Hardware_security_module>  
> **Retrieved:** 2026-12-10  
> HSM concepts — key storage, PIN processing, FIPS 140 / PCI HSM certification context

---

# Hardware security module

A **hardware security module** (**HSM**) is a physical computing device that safeguards and manages secrets (most importantly [digital keys](https://en.wikipedia.org/wiki/Digital_keys)), and performs [encryption](https://en.wikipedia.org/wiki/Encryption) and decryption functions for [digital signatures](https://en.wikipedia.org/wiki/Digital_signature), strong authentication and other cryptographic functions.<sup>[\[1\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-1)</sup> These modules traditionally come in the form of a plug-in card or an external device that attaches directly to a [computer](https://en.wikipedia.org/wiki/Computer) or [network server](<https://en.wikipedia.org/wiki/Server_(computing)>). A hardware security module contains one or more [secure cryptoprocessor](https://en.wikipedia.org/wiki/Secure_cryptoprocessor) [chips](https://en.wikipedia.org/wiki/Integrated_circuit).[\[2\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-2)[\[3\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-3)

## Design

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=1)\]

HSMs may have features that provide tamper evidence such as visible signs of tampering or logging and alerting, or tamper resistance which makes tampering difficult without making the HSM inoperable, or tamper responsiveness such as deleting keys upon tamper detection.<sup>[\[4\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-4)</sup> Each module contains one or more [secure cryptoprocessor](https://en.wikipedia.org/wiki/Secure_cryptoprocessor) chips to prevent tampering and [bus probing](https://en.wikipedia.org/wiki/Bus_analyzer), or a combination of chips in a module that is protected by the tamper evident, tamper resistant, or tamper responsive packaging. A vast majority of existing HSMs are designed mainly to manage secret keys. In physical infrastructure, cryptographic functions are often implemented through a hardware service layer, such as the Crypto Service Engine (CSE).<sup>[\[5\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-US8831221B2-5)</sup> The CSE architectural framework separates bulk cryptographic operations from the processor firmware. Many HSM systems have means to securely back up the keys they handle outside of the HSM. Keys may be backed up in wrapped form and stored on a [computer disk](https://en.wikipedia.org/wiki/Disk_storage) or other media, or externally using a secure portable device like a [smartcard](https://en.wikipedia.org/wiki/Smartcard) or some other [security token](https://en.wikipedia.org/wiki/Security_token).[\[6\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-6)

HSMs are used for real time authorization and authentication in critical infrastructure thus are typically engineered to support standard high availability models including [clustering](https://en.wikipedia.org/wiki/Computer_cluster), automated [failover](https://en.wikipedia.org/wiki/Failover), and redundant [field-replaceable components](https://en.wikipedia.org/wiki/Field-replaceable_unit).

A few of the HSMs available in the market have the capability to execute specially developed modules within the HSM's secure enclosure. Such an ability is useful, for example, in cases where special algorithms or business logic has to be executed in a secured and controlled environment. The modules can be developed in native [C language](<https://en.wikipedia.org/wiki/C_(programming_language)>), .NET, [Java](<https://en.wikipedia.org/wiki/Java_(programming_language)>), or other programming languages.

## Certification

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=2)\]

Due to the critical role they play in securing applications and infrastructure, general purpose HSMs and/or the cryptographic modules are typically certified according to internationally recognized standards such as [Common Criteria](https://en.wikipedia.org/wiki/Common_Criteria) (e.g. using Protection Profile EN 419 221-5, "Cryptographic Module for Trust Services") or [FIPS 140](https://en.wikipedia.org/wiki/FIPS_140) (currently the 3rd version, often referred to as [FIPS 140-3](https://en.wikipedia.org/wiki/FIPS_140-3)).

The [FIPS 140](https://en.wikipedia.org/wiki/FIPS_140) series of standards provide four increasing, qualitative levels of security: Levels 1 (lowest) through 4 (highest).[\[7\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-7)[\[8\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-8)<sup>[\[9\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-9)</sup> The majority of HSMs with [FIPS 140](https://en.wikipedia.org/wiki/FIPS_140) certification are certified to level 3, with a limited number being certified to level 4.

In the Common Criteria system the highest EAL (Evaluation Assurance Level) is EAL7; most of the HSMs have EAL4+ certification. When used in financial payments applications, the security of an HSM is often validated against the HSM requirements defined by the [Payment Card Industry Security Standards Council](https://en.wikipedia.org/wiki/Payment_Card_Industry_Security_Standards_Council).[\[10\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-10)

## Uses

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=3)\]

A hardware security module can be employed in any application that uses digital keys. Typically, the keys would be of high value - meaning there would be a significant, negative impact to the owner of the key if it were compromised.

The functions of an HSM are:

- onboard secure cryptographic key generation,
- onboard secure cryptographic key storage, at least for the top level and most sensitive keys, which are often called master keys,
- key management,
- use of cryptographic and sensitive data material, for example, performing decryption or digital signature functions,
- onboard secure deletion of cryptographic and other sensitive data material that was managed by it.

HSMs are also deployed to manage [transparent data encryption](https://en.wikipedia.org/wiki/Transparent_data_encryption) keys for databases and keys for storage devices such as [disk](https://en.wikipedia.org/wiki/Disk_encryption) or [tape](https://en.wikipedia.org/wiki/Magnetic_tape_data_storage).<sup>\[*[citation needed](https://en.wikipedia.org/wiki/Wikipedia:Citation_needed)* \]</sup>

Some HSM systems are also hardware [cryptographic accelerators](https://en.wikipedia.org/wiki/SSL_acceleration). They usually cannot beat the performance of hardware-only solutions for symmetric key operations. However, with performance ranges from 1 to 10,000 1024-bit [RSA](<https://en.wikipedia.org/wiki/RSA_(algorithm)>) signatures per second, HSMs can provide significant CPU offload for asymmetric key operations. Since the [National Institute of Standards and Technology](https://en.wikipedia.org/wiki/National_Institute_of_Standards_and_Technology) (NIST) is recommending the use of 2,048 bit RSA keys from year 2010,<sup>[\[11\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-11)</sup> performance at longer key sizes has become more important. To address this issue, most HSMs now support [elliptic curve cryptography](https://en.wikipedia.org/wiki/Elliptic_curve_cryptography) (ECC), which delivers stronger encryption with shorter key lengths.

### PKI environment (CA HSMs)

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=4)\]

In [PKI](https://en.wikipedia.org/wiki/Public_Key_Infrastructure) environments, the HSMs may be used by [certification authorities](https://en.wikipedia.org/wiki/Certification_authority) (CAs) and [registration authorities](https://en.wikipedia.org/wiki/Registration_authority) (RAs) to generate, store, and handle asymmetric key pairs. In these cases, there are some fundamental features a device must have, namely:

- Logical and physical high-level protection
- Multi-part user authorization schema (see [secret sharing](https://en.wikipedia.org/wiki/Secret_sharing))
- Full audit and log traces
- Secure key backup

On the other hand, device performance in a PKI environment is generally less important, in both online and offline operations, as Registration Authority procedures represent the performance bottleneck of the Infrastructure.

### Card payment system HSMs (bank HSMs)

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=5)\]

Specialized HSMs are used in the payment card industry. HSMs support both general-purpose functions and specialized functions required to process transactions and comply with industry standards. They normally do not feature a standard [API](https://en.wikipedia.org/wiki/Application_programming_interface).

Typical applications are transaction authorization and payment card personalization, requiring functions such as:

- verify that a user-entered PIN matches the reference PIN known to the card issuer
- verify credit/debit card transactions by checking card security codes or by performing host processing components of an [EMV](https://en.wikipedia.org/wiki/EMV) based transaction in conjunction with an [ATM controller](https://en.wikipedia.org/wiki/ATM_controller) or [POS terminal](https://en.wikipedia.org/wiki/Payment_terminal)
- support a crypto-API with a [smart card](https://en.wikipedia.org/wiki/Smart_card) (such as an [EMV](https://en.wikipedia.org/wiki/EMV))
- re-encrypt a PIN block to send it to another authorization host
- perform secure [key management](https://en.wikipedia.org/wiki/Key_management)
- support a protocol of POS ATM network management
- support de facto standards of host-host key | data exchange API
- generate and print a "PIN mailer"
- generate data for a magnetic stripe card (PVV, [CVV](https://en.wikipedia.org/wiki/Card_Verification_Value))
- generate a card keyset and support the personalization process for [smart cards](https://en.wikipedia.org/wiki/Smart_card)

The major organizations that produce and maintain standards for HSMs on the banking market are the [Payment Card Industry Security Standards Council](https://en.wikipedia.org/wiki/Payment_Card_Industry_Security_Standards_Council), [ANS X9](https://en.wikipedia.org/wiki/ASC_X9), and [ISO](https://en.wikipedia.org/wiki/International_Organization_for_Standardization).

### SSL connection establishment

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=6)\]

Performance-critical applications that have to use [HTTPS](https://en.wikipedia.org/wiki/HTTPS) ([SSL](https://en.wikipedia.org/wiki/Secure_Sockets_Layer)/[TLS](https://en.wikipedia.org/wiki/Transport_Layer_Security)), can benefit from the use of an SSL Acceleration HSM by moving the RSA operations, which typically requires several large integer multiplications, from the host CPU to the HSM device. Typical HSM devices can perform about 1 to 10,000 1024-bit RSA operations/second.[\[12\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-12)<sup>[\[13\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-13)</sup> Some performance at longer key sizes is becoming increasingly important.

### DNSSEC

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=7)\]

An increasing number of registries use HSMs to store the key material that is used to sign large [zonefiles](https://en.wikipedia.org/wiki/Zonefile). [OpenDNSSEC](https://en.wikipedia.org/wiki/OpenDNSSEC) is an open-source tool that manages signing DNS [zone files](https://en.wikipedia.org/wiki/Zone_file).

On January 27, 2007, [ICANN](https://en.wikipedia.org/wiki/ICANN) and [Verisign](https://en.wikipedia.org/wiki/Verisign), with support from the [U.S. Department of Commerce](https://en.wikipedia.org/wiki/U.S._Department_of_Commerce), started deploying [DNSSEC](https://en.wikipedia.org/wiki/Domain_Name_System_Security_Extensions) for [DNS root zones](https://en.wikipedia.org/wiki/DNS_root_zone).<sup>[\[14\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-14)</sup> Root signature details can be found on the Root DNSSEC's website.[\[15\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-root_dnssec-15)

### Blockchain and HSMs

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=8)\]

[Blockchain](https://en.wikipedia.org/wiki/Blockchain) technology depends on cryptographic operations. Safeguarding private keys is essential to maintain the security of blockchain processes that utilize asymmetric cryptography. The private keys are often stored in a [cryptocurrency wallet](https://en.wikipedia.org/wiki/Cryptocurrency_wallet) like the hardware wallet in the image.

The synergy between HSMs and blockchain is mentioned in several papers, emphasizing their role in securing private keys and verifying identity, e.g. in contexts such as blockchain-driven mobility solutions.[\[16\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-16)[\[17\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-17)

### Automotive HSMs

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=9)\]

Automotive hardware security modules (HSMs) are embedded cryptographic coprocessors integrated into [electronic control units (ECUs)](https://en.wikipedia.org/wiki/Electronic_control_unit) to protect in-vehicle systems and communication buses against manipulation and misuse.[\[18\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-WoGe12-18)

They act as a hardware [root of trust](https://en.wikipedia.org/wiki/Root_of_trust) by securely generating and storing cryptographic keys and offloading security-critical operations such as [secure boot](https://en.wikipedia.org/wiki/Secure_boot), encryption, decryption, authentication and attestation.[\[18\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-WoGe12-18)[\[19\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-cunha2025-19)

In modern ECU designs, HSMs are one of several hardware primitives that can underpin a hardware root of trust alongside secure elements, [trusted platform modules (TPMs)](https://en.wikipedia.org/wiki/Trusted_platform_module), one-time programmable (OTP) and read-only memories (ROM), and physical unclonable functions (PUFs). Their use provides dedicated hardware support for cryptographic operations, but also introduces trade-offs in die area, power consumption and latency, so they are typically integrated into mid- and high-end automotive domain controllers rather than the smallest microcontrollers.[\[19\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-cunha2025-19)

#### HSM software

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=10)\]

Automotive HSMs are typically accompanied by dedicated firmware and software components that manage access to cryptographic services. These include HSM firmware, secure boot loaders, cryptographic libraries, and middleware that expose security services to the operating system and application software.<sup>[\[20\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-Pott2021-20)</sup> In [AUTOSAR](https://en.wikipedia.org/wiki/AUTOSAR)-based systems, HSM firmware may interface with standardized service layers to provide cryptographic operations to applications.<sup>[\[21\]](https://en.wikipedia.org/wiki/Hardware_security_module#cite_note-Kandimala2012-21)</sup>
Commercial HSM firmware implementations are available from several automotive software vendors, often as components integrated into AUTOSAR platforms or OEM security frameworks.

Commercial implementations include:

- wolfSSL – wolfHSM
- ETAS – CycurHSM
- Elektrobit – EB zentur

## See also

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=11)\]

## Notes and references

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=12)\]

1. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-1) Sommerhalder, Maria (2023), "Hardware Security Module", in Mulder, Valentin; Mermoud, Alain; Lenders, Vincent; Tellenbach, Bernhard (eds.), *Trends in Data Protection and Encryption Technologies*, Cham: Springer Nature Switzerland, pp. 83–87, [doi](<https://en.wikipedia.org/wiki/Doi_(identifier)>):[10.1007/978-3-031-33386-6\_16](https://doi.org/10.1007%2F978-3-031-33386-6_16), [ISBN](<https://en.wikipedia.org/wiki/ISBN_(identifier)>) [978-3-031-33386-6](https://en.wikipedia.org/wiki/Special:BookSources/978-3-031-33386-6)
2. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-2) Ramakrishnan, Vignesh; Venugopal, Prasanth; Mukherjee, Tuhin (2015). [*Proceedings of the International Conference on Information Engineering, Management and Security 2015: ICIEMS 2015*](https://books.google.com/books?id=Gw9pCwAAQBAJ&pg=PA9). Association of Scientists, Developers and Faculties (ASDF). p. 9. [ISBN](<https://en.wikipedia.org/wiki/ISBN_(identifier)>) [9788192974279](https://en.wikipedia.org/wiki/Special:BookSources/9788192974279).
3. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-3) Gregg, Michael (2014). [*CASP CompTIA Advanced Security Practitioner Study Guide: Exam CAS-002*](https://books.google.com/books?id=LKPCBwAAQBAJ&pg=PA246). [John Wiley & Sons](https://en.wikipedia.org/wiki/John_Wiley_&_Sons). p. 246. [ISBN](<https://en.wikipedia.org/wiki/ISBN_(identifier)>) [9781118930847](https://en.wikipedia.org/wiki/Special:BookSources/9781118930847).
4. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-4) ["Electronic Tamper Detection Smart Meter Reference Design"](http://www.freescale.com/webapp/sps/site/prod_summary.jsp?code=RDELECTRONICTAMPER). freescale. [Archived](https://web.archive.org/web/20150614080911/http://www.freescale.com/webapp/sps/site/prod_summary.jsp?code=RDELECTRONICTAMPER) from the original on 14 June 2015. Retrieved 26 May 2015.
5. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-US8831221B2_5-0) [US 8831221B2](https://worldwide.espacenet.com/textdoc?DB=EPODOC&IDX=US8831221B2), Bolotov, A. A., "Unified architecture for crypto functional units", published 9 September 2014,  assigned to LSI Corporation/Avago Technologies
6. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-6) ["YubiHSM 2: Backup and Restore — YubiHSM 2 User Guide documentation"](https://docs.yubico.com/hardware/yubihsm-2/hsm-2-user-guide/hsm2-backup-restore.html). *docs.yubico.com*. Retrieved 19 May 2025.
7. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-7) ["Federal Information Processing Standard (FIPS) 140-1: Security Requirements for Cryptographic Modules"](https://csrc.nist.rip/publications/fips/fips140-1/fips1401.htm). NIST. 11 January 1994. Retrieved 15 September 2026.
8. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-8) ["SECURITY REQUIREMENTS FOR CRYPTOGRAPHIC MODULES"](http://csrc.nist.gov/publications/fips/fips140-2/fips1402.pdf) (PDF). National Institute of Standards and Technology. 25 May 2001. Retrieved 15 September 2026.
9. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-9) ["FIPS PUB 140-3: Security Requirements for Cryptographic Modules"](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.140-3.pdf) (PDF). [NIST](https://en.wikipedia.org/wiki/NIST). 22 March 2019. Retrieved 15 September 2026.
10. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-10) ["Official PCI Security Standards Council Site - Verify PCI Compliance, Download Data Security and Credit Card Security Standards"](https://www.pcisecuritystandards.org/). *www.pcisecuritystandards.org*. [Archived](https://web.archive.org/web/20190902032456/https://www.pcisecuritystandards.org/) from the original on 2 September 2019. Retrieved 1 May 2018.
11. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-11) ["Transitions: Recommendation for Transitioning the Use of Cryptographic Algorithms and Key Lengths"](https://csrc.nist.gov/publications/detail/sp/800-131a/rev-1/final). NIST. January 2011. [Archived](https://web.archive.org/web/20180501225620/https://csrc.nist.gov/publications/detail/sp/800-131a/rev-1/final) from the original on 1 May 2018. Retrieved 29 March 2011.
12. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-12) F. Demaertelaere. ["Hardware Security Modules"](https://web.archive.org/web/20150906093444/http://secappdev.org/handouts/2010/Filip%20Demaertelaere/HSM.pdf) (PDF). Atos Worldline. Archived from [the original](http://secappdev.org/handouts/2010/Filip%20Demaertelaere/HSM.pdf) (PDF) on 6 September 2015. Retrieved 26 May 2015.
13. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-13) ["Preparing to Issue 200 Million Certificates in 24 Hours - Let's Encrypt"](https://letsencrypt.org/2021/02/10/200m-certs-24hrs.html). *[Let's Encrypt](https://en.wikipedia.org/wiki/Let's_Encrypt)*. 10 February 2021. [Archived](https://web.archive.org/web/20220319075102/https://letsencrypt.org/2021/02/10/200m-certs-24hrs.html) from the original on 19 March 2022. Retrieved 19 May 2021.
14. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-14) ["ICANN Begins Public DNSSEC Test Plan for the Root Zone"](http://www.circleid.com/posts/20100127_icann_begins_public_dnssec_test_plan_for_the_root_zone/). *www.circleid.com*. [Archived](https://web.archive.org/web/20150923203650/http://www.circleid.com/posts/20100127_icann_begins_public_dnssec_test_plan_for_the_root_zone/) from the original on 23 September 2015. Retrieved 17 August 2015.
15. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-root_dnssec_15-0) ["Root DNSSEC"](http://www.root-dnssec.org/). [Archived](https://web.archive.org/web/20170910160611/http://www.root-dnssec.org/) from the original on 10 September 2017. Retrieved 17 August 2015.
16. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-16) Shbair, Wazen M.; Gavrilov, Eugene; State, Radu (May 2021). ["HSM-based Key Management Solution for Ethereum Blockchain"](https://web.archive.org/web/20220706193730/https://orbilu.uni.lu/handle/10993/46760). [*2021 IEEE International Conference on Blockchain and Cryptocurrency (ICBC)*](http://orbilu.uni.lu/handle/10993/46760). pp. 1–3. [doi](<https://en.wikipedia.org/wiki/Doi_(identifier)>):[10.1109/ICBC51069.2021.9461136](https://doi.org/10.1109%2FICBC51069.2021.9461136). [ISBN](<https://en.wikipedia.org/wiki/ISBN_(identifier)>) [978-1-6654-3578-9](https://en.wikipedia.org/wiki/Special:BookSources/978-1-6654-3578-9). [S2CID](<https://en.wikipedia.org/wiki/S2CID_(identifier)>) [235637476](https://api.semanticscholar.org/CorpusID:235637476). Archived from [the original](https://ieeexplore.ieee.org/document/9461136) on 6 July 2022. Retrieved 13 August 2023.
17. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-17) Pirker, Dominic; Fischer, Thomas; Witschnig, Harald; Steger, Christian (January 2021). ["Velink - A Blockchain-based Shared Mobility Platform for Private and Commercial Vehicles utilizing ERC-721 Tokens"](https://ieeexplore.ieee.org/document/9357605). [*2021 IEEE 5th International Conference on Cryptography, Security and Privacy (CSP)*](https://zenodo.org/record/4564041). pp. 62–67. [doi](<https://en.wikipedia.org/wiki/Doi_(identifier)>):[10.1109/CSP51677.2021.9357605](https://doi.org/10.1109%2FCSP51677.2021.9357605). [ISBN](<https://en.wikipedia.org/wiki/ISBN_(identifier)>) [978-1-7281-8621-4](https://en.wikipedia.org/wiki/Special:BookSources/978-1-7281-8621-4). [S2CID](<https://en.wikipedia.org/wiki/S2CID_(identifier)>) [232072116](https://api.semanticscholar.org/CorpusID:232072116).
18. [1](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-WoGe12_18-0) [2](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-WoGe12_18-1) Marko Wolf and Timo Gendrullis (2009). [*Design, Implementation, and Evaluation of a Vehicular Hardware Security Module*](http://www.marko-wolf.de/files/WoGe12_Automotive_HSM.pdf) (PDF).
19. [1](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-cunha2025_19-0) [2](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-cunha2025_19-1) Luis Cunha, João Sousa, José Azevedo, Sandro Pinto, and Tiago Gomes (27 May 2025). ["Security First, Safety Next: The Next-Generation Embedded Sensors for Autonomous Vehicles"](https://www.mdpi.com/2079-9292/14/11/2172). *Electronics*. **14**.`{{`[cite journal](https://en.wikipedia.org/wiki/Template:Cite_journal)}}
:  CS1 maint: multiple names: authors list ([link](https://en.wikipedia.org/wiki/Category:CS1_maint:_multiple_names:_authors_list))
20. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-Pott2021_20-0) Claudius Pott, Philipp Jungklass, David Jacek Csejka, Thomas Eisenbarth, and Marco Siebert (30 April 2021). ["Firmware Security Module"](https://link.springer.com/article/10.1007/s41635-021-00114-4). *Hardware and Systems Security*. **5**.`{{`[cite journal](https://en.wikipedia.org/wiki/Template:Cite_journal)}}
:  CS1 maint: multiple names: authors list ([link](https://en.wikipedia.org/wiki/Category:CS1_maint:_multiple_names:_authors_list))
21. [↑](https://en.wikipedia.org/wiki/Hardware_security_module#cite_ref-Kandimala2012_21-0) Nagarjuna Rao Kandimala, and Michal Sojka (15 November 2012). [*Safety and Security Features in AUTOSAR*](https://rtime.felk.cvut.cz/publications/public/autosar-safety-security.pdf) (PDF).

## External links

\[
[edit](https://en.wikipedia.org/w/index.php?title=Hardware_security_module&action=edit&section=13)\]

[Hardware security modules](https://commons.wikimedia.org/wiki/Category:Hardware%20security%20modules).
