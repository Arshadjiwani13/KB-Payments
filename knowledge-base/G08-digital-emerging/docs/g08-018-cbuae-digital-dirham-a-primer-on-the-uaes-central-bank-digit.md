---
document_id: g08-018
title: 'CBUAE — Digital Dirham: a primer on the UAE''s central bank digital currency (Policy Paper 1/2025)'
group: G08
group_title: Digital & Emerging Payments
also_in:
- G01
- G05
source: Central Bank of the UAE
regulator: CBUAE
jurisdiction: AE
doc_type: report
tier: 1C
status: reference
effective_date: 2025-07
licence: public
source_url: https://www.centralbank.ae/media/lczb23l4/cbdc-short-report_july.pdf
resolved_url: https://centralbank.ae/media/lczb23l4/cbdc-short-report_july.pdf
format: pdf
page_count: 15
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 5627d4c5f667b72e7c56e50af4c9dd09b8f6dade1647881462534756852c96e2
converter: pymupdf4llm/2.0
tags:
- ae
- cbuae
- g08
- report
---

# CBUAE — Digital Dirham: a primer on the UAE's central bank digital currency (Policy Paper 1/2025)

> **Publisher:** Central Bank of the UAE · **Jurisdiction:** AE · **Type:** report · **Tier:** 1C · **Status:** reference · **Date:** 2025-07  
> **Source:** <https://www.centralbank.ae/media/lczb23l4/cbdc-short-report_july.pdf> (retrieved from <https://centralbank.ae/media/lczb23l4/cbdc-short-report_july.pdf>)  
> **Retrieved:** 2026-12-10 · **Pages:** 15 · **Original:** [g08-018-cbuae-digital-dirham-a-primer-on-the-uaes-central-bank-digit.pdf](../originals/g08-018-cbuae-digital-dirham-a-primer-on-the-uaes-central-bank-digit.pdf)  
> CBUAE design and policy choices for the retail and wholesale Digital Dirham under the FIT programme

---

<!-- page 1 -->

**Digital Dirham -** A Primer on the UAE’s Central Bank Digital Currency

Policy Paper No. 1/2025 July 2025

<!-- page 2 -->

# **TABLE OF CONTENTS**

|**1**<br>Executive Summary|
|---|
|**2**<br>موجز تنفيذي|
|**1.**Introduction<br>**3**|
|**2.**Policy Choices and Impact Analysis<br>**5**|
|**3.**Design Choices and Risk Mitigation for the Digital Dirham<br>**7**|
|**4.**Current Status of Digital Dirham Development and Implementation<br>**10**|
|**5.**Conclusion<br>**13**|

<!-- page 3 -->

## **Executive Summary**

**The Central Bank of the UAE (CBUAE) will soon be launching the UAE’s central bank digital currency (CBDC) – the “Digital Dirham” in all formats (wholesale and retail)**<sup>**1**</sup> **– in response to the evolving needs of a digital economy while also future-proofing central bank money for the digital era.** The Digital Dirham will serve as a digital version of the UAE’s national currency, enabling instant settlements and widespread accessibility with the security and trust of traditional central bank-backed money.

**The Digital Dirham is a core element of the CBUAE’s multi-year Financial Infrastructure Transformation (FIT) programme, which aims at modernising the UAE’s payment system and monetary framework.** The CBUAE has explored the possibility of issuing a CBDC since 2019, recognising that the use of alternative forms of money could marginalise access to central bank money, and, thereby, impede the ability of central banks to meet their policy mandates. In January 2024, the first Digital Dirham as legal tender was issued on the issuance platform, when His Highness Sheikh Mansour bin Zayed Al Nahyan, Chairman of the CBUAE, initiated the first crossborder payment on the mBridge minimum viable product (MVP) using the Digital Dirham. Project mBridge was collaboration between the BIS Innovation Hub, the Bank of Thailand, Hong Kong Monetary Authority, the Digital Currency Institute of the People’s Bank of China and the CBUAE. During the same time, the CBUAE also carried out a real-value retail pilot to evaluate the future design, technology and advantages of the Digital Dirham and developed four digital economy use cases to assess the feasibility and effectiveness of the Digital Dirham as an innovative universal payment method, which – in its planned configuration – can open up new business models and spur financial innovation through flexible interoperability, accessibility, and programmability.

**The CBUAE will introduce the Digital Dirham in phases, with key design features aimed at mitigating risks while enabling innovation, including an intermediated two-tier distribution model and wallet-based access.** The Digital Dirham at launch will be a non-interest bearing CBDC to encourage the primary use as a means of payment (rather than a substitute for savings) and will be fully fungible with other forms of the Dirham (cash, deposits). A cautious, flexible and collaborative approach aims to maximise the Digital Dirham’s success based on effective use cases for retail, wholesale, and cross-border transactions.

**This report summarises the key policy and design factors that informed the development of the Digital Dirham as secure, trusted and convenient form of money.** It also provides an update on the current progress and preparatory steps before the full roll out to the general public, business, and government entities in the near future. A detailed analysis of the relevant policy issues and the CBUAE’s impact analysis of introducing the Digital Dirham can be in found in a working paper (“Digital <u>Dirham: Selected Issues and Policy Considerations”).</u>

<!-- page 4 -->

### **الدرهم الرقمي: تمهيد حول العملة الرقمية لمصرف اإلمارات العربية المتحدة المركزي**

#### **موجز تنفيذي**

**يسـعى مصـرف اإلمـارات العربيـة المتحـدة المركـزي )"المصـرف المركـزي"( لمواكبـة الحتياجـات المتغيـرة لالقتصـاد الرقمــي وضمــان مواكبــة أمــوال المصــرف المركــزي لمتطلبــات العصــر الرقمــي. ولتحقيــق هــذا الهــدف ســيُطلق** م **ـ** يكون الدره **ـ** . س<sup>**1**</sup> **(المصـرف المركـزي قريبـاً عملتـه الرقميـة "الدرهـم الرقمـي"، بجميـع أش�لـه )للجملـة وللتجزئـة** الرقماق **ـ** ى نط **ـ** تخدامها عل **ـ** ة واس **ـ** ويات فوري **ـ** راء تس **ـ** ح إج **ـ** ا يتي **ـ** ارات، مم **ـ** ة اإلم **ـ** ة لدول **ـ** ة الوطني **ـ** ن العمل **ـ** ة م **ـ** خة رقمي **ـ** ي نس **ـ** .واسع، مع الحفاظ على خاصية األمان والثقة التي تتمتع بها األموال التقليدية المدعومة من المصرف المركزي

**يُعــد الدرهــم الرقمــي عنصــراً أساســياً فــي برنامــج                                                   متعــدد الســنوات، والــذي أطلقــه** ث **ـ** دد، بح **ـ** ذا الص **ـ** ي ه **ـ** وف **المصـرف المركـزي بهـدف  تحديـث نظـام الدفـع وإطـار العمليـات النقديـة بدولـة اإلمـارات.** ة 2019 المص **ـ** تخدام أش�ل بديل **ـ** أن اس **ـ** ن ش **ـ** أن م **ـ** ه ب **ـ** ، إدرا�ً من نة **ـ** ذ س **ـ** ة من **ـ** ة الرقمي **ـ** دار العمل **ـ** ة إص **ـ** ي إم�ني **ـ** زي ف **ـ** رف المرك **ـ** ا **ـ** ذ مهامه **ـ** ى تنفي **ـ** ة عل **ـ** ارف المركزي **ـ** درة المص **ـ** ق ق **ـ** د يعي **ـ** ا ق **ـ** زي، مم **ـ** رف المرك **ـ** وال المص **ـ** ة أم **ـ** ن أهمي **ـ** ل م **ـ** د أن يقل **ـ** ن النق **ـ** م دار، 2024 المح **ـ** ة اإلص **ـ** ى منص **ـ** ة عل **ـ** ة قانوني **ـ** ي كعمل **ـ** م رقم **ـ** دار أول دره **ـ** م إص **ـ** ، ت ر **ـ** ي يناي **ـ** ة. وف **ـ** ات النقدي **ـ** ي السياس **ـ** ددة ف **ـ** وذلر **ـ** ة عب **ـ** ذ أول دفع **ـ** زي، بتنفي **ـ** رف المرك **ـ** س إدارة المص **ـ** س مجل **ـ** ان، رئي **ـ** د آل نهي **ـ** ن زاي **ـ** ور ب **ـ** يخ منص **ـ** مو الش **ـ** ام س **ـ** ا ق **ـ** ك عندم **ـ** الحاون **ـ** ار التع **ـ** د ثم **ـ** ر أح **ـ** ة الجس **ـ** روع منص **ـ** ل مش **ـ** ر. ويمث **ـ** ة الجس **ـ** ي منص **ـ** ق ف **ـ** ل للتطبي **ـ** ى القاب **ـ** د األدن **ـ** ج الح **ـ** ى منت **ـ** دود عل **ـ** مالت **ـ** د الع **ـ** ج، ومعه **ـ** ج كون **ـ** ي هون **ـ** د ف **ـ** لطة النق **ـ** د، وس **ـ** ك تايالن **ـ** ة، وبن **ـ** ويات الدولي **ـ** ك التس **ـ** ع لبن **ـ** ت�ر التاب **ـ** لب **ا** ز **ـ** ن مرك **ـ** بي الرقمية **ـ** ة فعلي **ـ** اً تجرب **ـ** زي أيض **ـ** رف المرك **ـ** رى المص **ـ** ه، أج **ـ** ت ذات **ـ** ي الوق **ـ** زي. وف **ـ** رف المرك **ـ** ي والمص **ـ** عب الصين **ـ** ك الش **ـ** ع لبن **ـ** ة التاب **ـ** ذات قيمــة حقيقيــة علــى مســتوى التجزئــة لتقييــم التصميــم والتكنولوجيــات المســتخدمة والمزايــا الخاصــة بالدرهــم لت اســتخدام لالقتصــاد الرقمــي بهــدف دراســة جــدوى اســتخدام الرقمــي مســتقبالً، باإلضافــة إلــى تطويــر أربــع حــ **ا** ه **ـ** ط ل **ـ** ه المخط **ـ** ي ش� **ـ** ي ف **ـ** م الرقم **ـ** ع الدره **ـ** ا يتمت **ـ** رة. كم **ـ** املة ومبتك **ـ** ع ش **ـ** يلة دف **ـ** ه كوس **ـ** دى فعاليت **ـ** ي وم **ـ** م الرقم **ـ** الدره هولة **ـ** ة، وس **ـ** ادل بمرون **ـ** غيل المتب **ـ** ن خالل التش **ـ** ي م **ـ** ت�ر المال **ـ** لب **ا** ز **ـ** ال وتعزي **ـ** اذج األعم **ـ** دة لنم **ـ** اق جدي **ـ** ح آف **ـ** ى فت **ـ** درة عل **ـ** بالق **ا**

**ا** لستخدام، وقابلية البرمجة. **ا**

**سـيقوم المصـرف المركـزي بطـرح الدرهـم الرقمـي علـى مراحـل، مـع تضميـن مزايـا رئيسـية فـي تصميمـه تُهـدف إلـى تقليـل المخاطـر والتمكّـن مـن البـت�ر، بمـا فـي ذلـك نمـوذج توزيـع مكـوّن مـن مسـتويين وإم�نيـة وصـول** ك **ـ** دة، وذل **ـ** ة بفائ **ـ** ر محمّل **ـ** ة  غي **ـ** ة رقمي **ـ** ن عمل **ـ** ارة ع **ـ** ه عب **ـ** د إطالق **ـ** ي عن **ـ** م الرقم **ـ** يكون الدره **ـ** وس **قائمـة علـى المحفظـة.** ل **ـ** تبدال بال�م **ـ** ابالً لالس **ـ** يكون ق **ـ** ار(، وس **ـ** ديالً لالدخ **ـ** ون ب **ـ** ع )دون أن يك **ـ** يلة للدف **ـ** ي كوس **ـ** ش� أساس **ـ** تخدامه ب **ـ** جيع اس **ـ** لتش من **ـ** در م **ـ** ر ق **ـ** ق أكب **ـ** ى تحقي **ـ** ي إل **ـ** ش� تعاون **ـ** رن وب **ـ** ذر وم **ـ** ج ح **ـ** اع نه **ـ** دف اتب **ـ** ع(. يه **ـ** د، والودائ **ـ** رى )النق **ـ** م األخ **ـ** ع أش�ل الدره **ـ** .النجاح للدرهم الرقمي استناداً إلى ح لستخدام الفعالة لمعامالت التجزئة والجملة والعابرة للحدود **ا** لت **ا**

**يُلخّـص هـذا التقريـر السياسـات الرئيسـية وعوامـل التصميـم التـي سـاهمت فـي تطويـر الدرهـم الرقمي �حـد أش�ل** داده **ـ** وات إع **ـ** اً وخط **ـ** رز حالي **ـ** دّم المح **ـ** ول التق **ـ** تجدات ح **ـ** ر المس **ـ** ى آخ **ـ** تمل عل **ـ** ا يش **ـ** كم **النقـد اآلمنـة والموثوقـة والمالئمـة.** قبــل طرحــه بــش� �مــل علــى الجمهــور بــش� عــام وشــر�ت األعمــال والجهــات الحكوميــة فــي المســتقبل القريــب. ن **ـ** د م **ـ** ي، المع **ـ** م الرقم **ـ** رح الدره **ـ** ر ط **ـ** ل تأثي **ـ** ة وتحلي **ـ** ة ذات الصل **ـ** ا السياس **ـ** يالً لقضاي **ـ** ر تفص **ـ** ل أكث **ـ** ى تحلي **ـ** لطالع عل **ا** ن **ـ** ويمك

**ا** "(.: القضايا المختارة واعتبارات السياسة العامةي الرقممالدرهقبل المصرف المركزي، في وثيقة منفصلة عن هذا التقرير )"

<!-- page 5 -->

## **1. Introduction**

**Like many other central banks, the CBUAE has explored the possibility of issuing a CBDC as safe and programmable “digital version” of cash that can better cater to the requirements of an increasingly digital economy while upholding public confidence in the national currency.**<sup>2</sup> The goal of the Digital Dirham is to foster innovation in the financial system by utilising the latest technology to improve payment system efficiency and effectiveness, promote access, usage and quality  of  financial services, and reinforce monetary policy execution. The Digital Dirham will provide an integrated and secure platform for retail, wholesale, and cross-border transactions, which effectively targets endusers and intermediary involvement through various use cases to encourage innovation and adoption.<sup>3</sup>

**In 2023, the CBUAE initiated the development of the Digital Dirham as part of its multi-year Financial Infrastructure Transformation (FIT) programme.**<sup>4</sup> This initiative is part of a long-term strategy to modernise and adjust current payment systems and the monetary framework to meet the needs of a digital economy and enhance financial inclusion. During the first phase of implementation, the CBUAE has made substantial progress in designing, building, testing and deploying the Digital Dirham as a universal payment instrument for retail, wholesale and cross-border use. The CBUAE provisioned the core infrastructure for the Digital Dirham and can now issue, redeem and distribute the Digital Dirham to licensed financial institutions (LFIs) through a custom-built issuance platform utilising Distributed Ledger Technology (DLT). The CBUAE also successfully conducted a real-value retail pilot to evaluate the future design, technology and advantages of the Digital Dirham, which followed several successful proofs-of-concept (PoCs) and pilots by the CBUAE, such as “Project Aber” in 2019 with the Saudi Central Bank and the real-value cross-border CBDC pilot of Project mBridge in 2022.<sup>5</sup>

**Figure 1.** Key Benefits of the Digital Dirham

<!-- Start of picture text -->
Monetary Policy Compliance<br>Improve resilience of the monetary regime through currency  Facilitate more secure AML/CFT- and KYC-compliant<br>sovereignty and liqudity management transactions and counter financial crime<br>Financial Stability Digitalisation and Innovation<br>Ensure safety and smooth operations of the financial system Accelerate the digital economy through new functionalities and features such as tokenisation and smart contracts<br>Resilience and Competition<br>Efficiency<br>Enhance national resilience through provision of robust CBDC  Reduce costs, increase efficiency and address payment<br>infrastructure while increasing payments choice pain points, in turn boosting economic growth<br>Global Outreach Financial Inclusion<br>Strengthen international cooperation and trade by  Serve unmet needs and promote financial inclusion by<br>improving cross-border payments reducing barriers and increasing access<br><!-- End of picture text -->

> _2. A total of 134 countries representing 98 percent of the global economy are now exploring digital versions of their currencies (Atlantic Council, 2024. Central Bank Digital Currency Tracker. September (Washington, D.C.: Atlantic Council))._

> _3. See Koonprasert, Tayo Tunyathon, Shiho Kanada, Natsuki Tsuda, and Edona Reshidi, 2024, “Central Bank Digital Currency Adoption: Inclusive Strategies for Intermediaries and Users,” FinTech Note, October (Washington, D.C.: International Monetary Fund)._

> _4. CBUAE, 2023, “CBUAE Launches a Financial Infrastructure Transformation Programme to Accelerate the Digital Transformation of the Financial Services Sector,” Press Release, 12 February (Abu Dhabi: Central Bank of the UAE). 5. Project mBridge represents a multi-jurisdictional effort aimed at exploring the operationalisation of a multi-CBDC common platform for wholesale cross-border payments to address issues such as high costs, slow processing times, lack of transparency, and operational complexities. The project also prioritises maintaining currency sovereignty and ensuring monetary and financial stability for each participating jurisdiction, following the principles of “do no harm,” compliance, and interoperability. See also: Bank for International Settlements (BIS), 2023, “Project mBridge: Experimenting with a multi-CBDC Platform for Cross-border Payments,” BIS Innovation Hub (31 October); Bank for International Settlements (BIS), 2022, “Project mBridge: Connecting Economies through CBDC,” BIS Innovation Hub (26 October)._

<!-- page 6 -->

**The adoption of the Digital Dirham offers a wide range of benefits as a secure, trusted and convenient form of money (Figure 1).** It is expected to enhance the efficiency of the local payment system, safeguard the stability of the monetary system, enhance financial inclusion and promote greater international use of the Dirham. The Digital Dirham will simplify processes by reducing payment costs and enabling immediate settlement of retail, wholesale, and cross-border payments in central bank money. A widely accessible Digital Dirham could also expand access to financial services for unbanked or underbanked individuals, ensuring equitable distribution of digitalisation benefits and serving as a primary means for their remittance flows. Moreover, the Digital Dirham could help the UAE enhance its position as a regional financial centre by offering efficient clearing, settlement and innovative financial services as digital technologies progress. Additionally, it will support initiatives for combatting illicit financial activities.

**In the coming years, the CBUAE will introduce various forms of the Digital Dirham in a phased approach.** The CBUAE – in partnership with relevant government entities and industry stakeholders – will continue to advance preparations for the full launch of both the retail and wholesale versions of the Digital Dirham. Maintaining open communication with intermediaries and users, establishing clear guidelines, understanding their motivations, business models, and requirements will promote adoption. A gradual and controlled rollout will ensure that key policy principles and considerations are addressed at each stage of development; it also aligns with CBDC initiatives in other countries, fostering confidence in a secure and widespread introduction of the Digital Dirham. This approach allows for ongoing monitoring of technological advances in payment systems and CBDCs around the world, enabling the timely identification of emerging insights and lessons learned.

**The remainder of this paper provides an overview of the key considerations that have informed the development of the Digital Dirham to this point.** Detailed analysis and explanations can be found in the working paper (“Digital Dirham: Selected Issues and Policy Considerations“), which serves as background note to this report.

<!-- page 7 -->

## **2. Policy Choices and Impact Analysis**

**The CBUAE has considered relevant risks and put in place necessary policies and measures to mitigate against unintended consequences of introducing the Digital Dirham.** The impact of the Digital Dirham on the UAE’s financial system varies, depending on how quickly and extensively it is implemented and based on core design and policy considerations. It can enhance the functioning of the UAE’s financial system, mainly by improving payment system efficiency, enhancing monetary policy transmission, and enabling new digital economy applications. However, the Digital Dirham – like any other CBDC – could also present potential risks to financial and monetary stability as well as challenges related to privacy, cybersecurity, and illicit financing, which could outweigh its benefits. The CBUAE has completed a comprehensive analysis of key risks to assess the impact of fundamental design aspects of the Digital Dirham, which will help mitigate potential risks:

- **_Financial stability._** A high adoption rate of the Digital Dirham could impact financial intermediation by displacing bank deposits. Also, as a new, rapidly accessible “safe haven” asset, the Digital Dirham could amplify potentially destabilising deposit pressure during times of stress. Therefore, from a policy perspective, the CBUAE will encourage the use of Digital Dirham primarily for payments (rather than a substitute for savings). Appropriate limits and non-remuneration are considered to ensure that the Digital Dirham is utilised mainly for transactional purposes. Holding limits would constrain deposit outflows in the periods of macro-financial stress. Under these conditions, results from CBUAE simulations suggest that the Digital Dirham could reach a share of 5% of M3 money supply, which is in line with estimates from similar studies in other countries. While the Digital Dirham could displace some bank deposits, structural excess reserves in the banking sector help mitigate the risk of disintermediation.

- **_Monetary policy._** The introduction of the Digital Dirham will expand access to non-cash central bank money to the general public, which could impact monetary policy transmission channels if it influences saving and borrowing decisions; however, monetary stability remains unaffected as long as the (non-remunerated) Digital Dirham does not compete with banks for deposits. In fact, by increasing participation in the payment system and lowering cash handling costs, the Digital Dirham might enhance the effectiveness of monetary policy. Thus, the Digital Dirham should be fully interchangeable with cash and bank deposits at par value as well as reserves held by banks at the CBUAE to ensure consistency of central bank money, regardless of its form, while preserving currency stability. While the CBUAE's balance sheet will remain largely unchanged with the Digital Dirham's introduction, operational adjustments will be necessary for key operations such as liquidity forecasting and rules governing the CBUAE’s liquidity facilities.<sup>6</sup>

<!-- page 8 -->

• **_Financial inclusion and accessibility._** The Digital Dirham could inadvertently exclude individuals who lack access to digital infrastructure or the necessary technological literacy, thereby widening the gap between those who can participate in the digital economy and those who cannot. A widely accessible and accepted Digital Dirham can offer financial services for the unbanked and underbanked, as well as serve as a channel for remittances of a large expatriate workforce. Additionally, it should incorporate features that encourage widespread usage (without disintermediating banks), including supporting new use cases and innovative business models for both the end-user and intermediaries. Digital financial literacy programmes should be implemented to ensure the effective usage of the Digital Dirham. The Digital Dirham should serve as public good like cash and reduce the cost of payments for consumers and businesses alike.<sup>7</sup>

- **_Privacy and financial crime._** Excessive privacy of the Digital Dirham could facilitate criminal behaviour, while excessive surveillance could lead to restrictive financial monitoring. Thus, the CBUAE will protect user privacy and user data with strong safeguards while ensuring adherence to anti-money laundering/combating the financing of terrorism (AML/CFT) and know-your-customer (KYC) requirements. User data will be held by LFIs as wallet providers, and no personal identifiable information (PII) is stored on the ledger. Pseudonymity of users and encryption will further safeguard privacy. To prevent financial crime and support law enforcement, digital identity/ KYC protocols and payment traceability will facilitate suspicious transaction reporting in case of a reporting entity suspects a financial crime, such as money laundering or financing of terrorism.

- **_Cyber-security and operational risk._** The Digital Dirham could face cyber threats, potentially undermining trust in the UAE’s financial system and the CBUAE. The level of risk will not only hinge on the effectiveness of cyber security and cyber resilience measures but also depend on privacy governance (see above), such as Digital Dirham’s digital identity framework. The Digital Dirham has been designed and tested to minimise cyber security risks while ensuring adequate privacy protections.

<!-- page 9 -->

## **3. Design Choices and Risk Mitigation for the Digital Dirham**

**The Digital Dirham is at the forefront of CBDC development globally, boasting high security, reliability, flexibility, and scalability, with a view to encouraging effective adoption without disintermediating the banking sector.** Its design and governance incorporates lessons learned from successful CBDC launches in other jurisdictions while also incorporating unique features not typically seen in other CBDCs, such as access for non-residents, offline availability, and cross-border payment capabilities. Similar to other jurisdictions with CBDCs, the Digital Dirham follows an intermediated distribution model with appropriate limits on CBDC holdings and transaction values. Figure 2 below provides a summary of the main design considerations.

**Figure 2.** Overview of Key Design Considerations for the Digital Dirham

<!-- Start of picture text -->
Operating Model<br>Approach (token, account vs.  combination ); issuance (direct vs.  indirect ); architecture ( two tier  vs. one tier);<br>interoperability ( integration with existing payment systems, interoperability with other networks  vs. separate)<br>Design Features and Governance<br>Monetary ( reserve coverage, no interest and size limits );  programmability  (smart contracts);<br>cross-border interoperability<br>Technology<br>Architecture (DLT v conventional systems), ledger (Blockchain vs. traditional database technology),<br>blockchain permissioned vs. public)<br>Legal Foundations<br>Legal nature of CBDC  (status as legal tender) ,  Central Bank Law reform/amendment , legal recourse to<br>private elements<br>Project Implementation<br>Organisation, staffing and design of pilot (incl. stress testing), communication<br><!-- End of picture text -->

##### **Network effects will depend on design features, legal framework, and regulation.**

Sources: Söderberg and others (2022) and authors.<sup>8</sup> Note: DLT=distributed ledger technology; RTGS=real-time gross settlement system; attributes in bold font indicate the distinct policy choices the CBUAE has made regarding the issuance of the Digital Dirham in terms of operating model, design, governance, legal status and technological platform.

<!-- page 10 -->

**The Digital Dirham will be distributed using an intermediated CBDC model, with hybrid wallet-based access.** As a digital alternative to physical cash and equivalent to reserves, the Digital Dirham represents a liability of the CBUAE. However, LFIs manage its distribution by providing user wallets and managing customer payments. Digital Dirham wallet providers will include LFIs (banks, exchange houses, payment service providers) as well as FinTechs with SVF licences (store value facility). By involving the private sector in such an “intermediated model”, the CBUAE can focus on its core mandate of monetary and financial stability while delegating certain tasks to the private sector. The Digital Dirham will be based on a hybrid architecture that combines account- and token-based approaches. Users will have wallets with account identifiers with all transactions recorded on the permissioned distributed ledger. DLT will ensure immutability and strong privacy safeguards through pseudonymity, while also enabling integration with existing payment systems and new digital asset networks. Digital identification protocols for system access and payment traceability will deter the misuse of the Digital Dirham for illicit activities. The CBUAE leverages private sector expertise in areas such as KYC-AML verification and user interface development for the Digital Dirham, while maintaining control over critical functions like issuance and transaction validation using a private, permissioned DLT. This model helps mitigate disintermediation risks (including by setting appropriate limits) and encourages LFIs to innovate based on the capabilities of the Digital Dirham.

**The Digital Dirham will be launched as an unremunerated, tiered CBDC with appropriate user limits** . Providing positive remuneration could encourage adoption, enhance competition in the deposit market, and serve as an additional policy tool. Nevertheless, this strategy may not be in line with the Digital Dirham's primary purpose of being a payment method rather than a store of value or investment. If the advantages of offering remuneration are deemed to outweigh the disadvantages, this choice could be revisited at a later time. The wallets service and platform the CBUAE is developing will support and enforce holding and (potentially)transaction limits to avoid disruptive fluctuations in the Digital Dirham. These limits will be thoughtfully established and adjusted to ensure a seamless transition. Various levels of holding limits (“tiers”) will be set for local residents, businesses, and tourists/visitors. By linking Digital Dirham wallets to bank accounts, transactions that exceed pre-defined limits could still be processed by automatically drawing any excess debits from ordinary current accounts. This “reverse waterfall process” would allow users to also purchase large value goods and services using their Digital Dirham.

**The Digital Dirham will be fully convertible with other forms of Dirham-denominated money.** Monetary stability requires that all forms of money, such as cash, bank deposits, and central bank reserves, are interchangeable and valued equally, including the Digital Dirham. LFIs’ own holdings of Digital Dirham can be used to meet reserve requirements and access the CBUAE’s Overnight Deposit Facility, which encourages LFIs to maintain a sufficient balance of Digital Dirham at all times. The CBUAE is also developing overnight and intraday lending facilities in Digital Dirham (as well as term lending facilities if needed) to provide liquidity support.

**The CBUAE will develop bilateral and multilateral CBDC arrangements to facilitate cross-border payments and offshore holdings of the Digital Dirham.** As part of the first phase of implementation of the Digital Dirham, the CBUAE demonstrated that multi-CBDC platforms can improve the efficiency of cross-border payments. Given the intensifying trade and capital flow connectivity between the UAE and other markets, especially in the MENA region, the cross-border application of the Digital Dirham is becoming increasingly attractive. Risks associated with the cross-border Digital Dirham can be effectively managed through technological solutions and access restrictions.

<!-- page 11 -->

**The issuance and distribution of the Digital Dirham requires a robust legal and regulatory framework.** During the first phase of the Digital Dirham implementation, the CBUAE worked with several ministries to identify and make legal provisions to issue the Digital Dirham with full legal certainty. On 2 October 2023, the UAE enacted Federal Law No. 54 of 2023, amending Federal Law No. 14 of 2018 regarding the _Central Bank and the Regulation of Financial Institutions and Financial Activities_ (“CBUAE Law”), expanding the definition of currency to include digital currency. Article 56 of the CBUAE Law, as amended, now states that “currency notes and digital currency issued by the Central Bank shall be legal tender for payment of any amount up to their full face value”. The UAE legislature has also tasked the CBUAE’s Board of Directors with managing technical aspects related to the issuance of CBDC. A detailed legal gap analysis was completed, including reviewing other laws, and providing recommendations as part of a comprehensive CBDC legal and regulatory framework. The CBUAE and relevant authorities will ensure full legal protection of the Digital Dirham at all times.

<!-- page 12 -->

## **4. Current Status of Digital Dirham Development and Implementation**

**The CBUAE has now completed Phase I of implementing the Digital Dirham (Figure 3), which included all relevant workstreams across retail, wholesale and cross-border CBDC applications.** In January 2024, His Highness Sheikh Mansour bin Zayed Al Nahyan, Chairman of the Board of the CBUAE, authorised the first issuance of the Digital Dirham as legal tender for completing the first crossborder CBDC payment on the mBridge minimum viable product (MVP) platform. During the same month, the CBUAE also conducted a retail pilot to evaluate the future design, technology and benefits of a retail CBDC. As part of the retail pilot  in collaboration with several LFIs, the CBUAE tested the CBDC lifecycle and four digital economy use cases to assess the feasibility and effectiveness of the Digital Dirham. These use cases included fractional ownership of tokenised assets, a smart tourist wallet, smart social benefit payments, and a parent/child sub-wallet. This demonstrated how the Digital Dirham can accelerate the evolution of the digital economy through its various functions and attributes, such as tokenisation, smart contracts, and programmability (Figure 4). For example, in the “smart social” use case, the Ministry of Community Development (MOCD) distributed food subsidies via programmable Digital Dirham. The MOCD could also programme where such Digital Dirham could be spent and monitor the distribution and usage of government benefits in real time. In addition, the CBUAE created a prototype Digital Dirham App, which allows test end-users to select their wallet provider, conduct payments, top up their accounts, acquire the Digital Dirham, redeem it, and carry out specified use cases (Figure 5).

**Figure 3.** CBUAE’s Comprehensive Digital Dirham Project (Phase I)

<!-- Start of picture text -->
Legal and Regulatory Analysis and Policies Strategy and Governance<br>Legal, Regulatory,  Review of existing legislation and regulations; amendments to allow for  Monetary policy, financial stability and economic impact assessments/  Business and use cases design, benchmarking to other jurisdictions,<br>Governance and  future launches, with full legal certainty; develop rulebooks for issuance  simulation, feasibility studies and development of policy principles business case/ financial planning, communications and roll-out strategy<br>Policy platform and mBridge MVP<br>Issuance and Distribution Platform<br>Automated issuance, redemption and transfer of CBDC,  mBridge MVP<br>Technical and  distribution channel for all future forms of CBDC,  Development and soft launch of mBridge MVP with<br>Implementation integrated with RTGS and nodes for the CBUAE and LFIs  BIS Innovation Hub and several other jurisdictions<br>for ledger validation<br>Domestic POCs  Domestic POCs and Pilots<br>Domestic proofs of concept (POCs) and CBDC pilots: aid decision for potential full-scale roll-out (if warranted),<br>and Pilots<br>including testing of future design, technology and use cases with industry and other stakeholders<br>Duration 15 months (March 2023 – June 2024)<br><!-- End of picture text -->

<!-- page 13 -->

**Aside from completing the first issuance of the Digital Dirham and the retail CBDC pilot in early 2024, the CBUAE helped Project mBridge reach a minimum viable product (MVP) stage in collaboration with the Bank for International Settlements (BIS) and three other central banks.** Project mBridge is now the world’s first operational multi-CBDC platform, facilitating efficient, cost-effective, and instant cross-border payment and settlement in central bank money. After the CBUAE deployed the mBridge MVP platform and on-boarded UAE LFIs, the Digital Dirham can now be used for cross-border settlement and payment-versus-payment. The CBUAE will continue to assess the benefits and risks of Project mBridge, explore alternative bilateral and multilateral agreements, and ensure interoperability with other CBDCs to support cross-border payments while maintaining control and restrictions in the technical design of the Digital Dirham.

**Figure 4.** Overview of Digital Dirham Pilot Use Cases

|**1**|Demonstrating the power of tokenisation and smart contracts, providing fractionalised ownership of assets for retail investors in real estate,<br>with settlement in Digital Dirham<br>**Fractional Ownership**|
|---|---|
|**2**|**Smart Social**<br>Programmable government payments for effectively distributing social transfers with greater controls and transparency|
|**3**|**Parent-child Sub-wallets**<br>Offering parents the ability to create sub-wallets for their children (for purposes of financial education), which can be combined with programmable<br>spending rules and allowances using smart contract logic|
|**4**|**Smar**<br>Boost spending fr<br>**t Tourist**<br>om tourists (and increasing the attractiveness of the UAE as travel location) by means of non-resident wallets that offer gifted<br>programmable money and instant VAT refundsas well as easy exchange to obtain and transact in Digital Dirham|

**In the coming years, the CBUAE will advance preparations for the full launch of both the retail, wholesale and cross-border versions of the Digital Dirham.** As part of the second phase, the CBUAE is exploring developing other cross-border CBDC arrangements. The launch will be carried out in stages. A phased and controlled rollout aligns with CBDC initiatives in other countries, fostering confidence in the secure and widespread introduction of the Digital Dirham. This approach also allows for ongoing monitoring of global CBDC developments, enabling the identification of emerging insights and lessons learned.

**Domestically, the CBUAE will be launching the Digital Dirham for retail and wholesale use, including fully implementing the four digital economy use cases** . The retail Digital Dirham will also support peer-to-peer (P2P), online and in-store payments, business-to-consumer (B2C), business-to-business (B2B), and government-to-consumer (G2C) transactions, and other use cases enabled by programmability and CBDC. Stakeholder feedback regarding business value, consumer benefits, and potential for innovation has guided the selection of these use cases, with ongoing collaboration with government departments to integrate the Digital Dirham into the UAE’s payment ecosystem.

<!-- page 14 -->

**Figure 5.** Digital Dirham Prototype Application and Wallet

**The Digital Dirham will be gradually introduced with a detailed implementation plan and policy guidance, developed by the CBUAE in collaboration with relevant government bodies.** This phased rollout aligns with other countries launching CBDCs, ensuring secure adoption and building trust. Continuous monitoring of CBDC advancements allows for knowledge exchange among early adopters. To realise the full benefits of cross-border CBDC, the CBUAE will collaborate with other central banks, commercial banks (foreign and domestic), industry partners (such as exchange houses) and international bodies to ensure interoperability and connectivity.

<!-- page 15 -->

## **5. Conclusion**

**The introduction of the Digital Dirham will improve resilience, efficiency, innovation, and access to financial services.** Effective design and policies are crucial for successful adoption and risk mitigation. The CBUAE has carefully designed the Digital Dirham to support the UAE’s digital transformation strategy, through adoption of emerging technology and enabling features such as programmability. The CBUAE will work with the financial ecosystem and stakeholders to ensure adoption through the implementation of high-priority use cases in a gradual roll-out. At the same time, the CBUAE will put in place controls and measures to ensure monetary and financial stability, protect against financial crime, reduce cybersecurity risks and promote financial inclusion and digital financial literacy.

**By taking a precautionary and collaborative approach to implementation, the CBUAE is increasing the likelihood of the Digital Dirham achieving its full potential.** The Digital Dirham was developed with a focus on ensuring that benefits outweigh potential risks, with ongoing reviews to further mitigate risks and ensure successful implementation. The CBUAE will continue to assess the impact of implementing the Digital Dirham and will adjust its design as needed.
