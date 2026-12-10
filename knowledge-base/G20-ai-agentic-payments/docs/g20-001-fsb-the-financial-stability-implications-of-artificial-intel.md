---
document_id: g20-001
title: FSB — The Financial Stability Implications of Artificial Intelligence (Nov 2024)
group: G20
group_title: AI in Payments & Agentic Commerce
also_in:
- G18
source: Financial Stability Board
regulator: FSB
jurisdiction: GLOBAL
doc_type: report
tier: '0'
status: reference
effective_date: '2024-11-14'
licence: public
source_url: https://www.fsb.org/uploads/P14112024.pdf
format: pdf
page_count: 40
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 4b81544ecb28b50fb2fa5dab530a0f32c9351506a875d1de841b946d18e7ecef
converter: pymupdf4llm/2.0
tags:
- cyber
- fraud
- fsb
- g20
- global
- report
---

# FSB — The Financial Stability Implications of Artificial Intelligence (Nov 2024)

> **Publisher:** Financial Stability Board · **Jurisdiction:** GLOBAL · **Type:** report · **Tier:** 0 · **Status:** reference · **Date:** 2024-11-14  
> **Source:** <https://www.fsb.org/uploads/P14112024.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 40 · **Original:** [g20-001-fsb-the-financial-stability-implications-of-artificial-intel.pdf](../originals/g20-001-fsb-the-financial-stability-implications-of-artificial-intel.pdf)  
> AI use cases and vulnerabilities: third-party/concentration dependencies, market correlations, cyber, model risk and data quality, fraud and disinformation from GenAI

---

<!-- page 1 -->

The Financial Stability Implications of Artificial Intelligence

14 November 2024

<!-- page 2 -->

The Financial Stability Board (FSB) coordinates at the international level the work of national financial authorities and international standard-setting bodies in order to develop and promote the implementation of effective regulatory, supervisory and other financial sector policies. Its mandate is set out in the FSB Charter, which governs the policymaking and related activities of the FSB. These activities, including any decisions reached in their context, shall not be binding or give rise to any legal rights or obligations.

Contact the Financial Stability Board

Sign up for e-mail alerts:  www.fsb.org/emailalert Follow the FSB on X/Twitter:  @FinStbBoard E-mail the FSB at:  fsb@fsb.org

Copyright © 2024 Financial Stability Board. Please refer to the terms and conditions

<!-- page 3 -->

# Table of Contents

|Executive|summary  … 1|
|---|---|
|1. Intro|duction  … 3|
|2. Deve|lopments in AI since 2017  … 3|
|2.1.|Supply-side factors  … 4|
|2.2.|Demand-side factors  … 7|
|3. Selec|ted use cases  … 9|
|3.1.|Industry use cases  … 10|
|3.2.|Regulatory and supervisory use cases  … 13|
|4. Finan|cial stability implications of AI  … 13|
|4.1.|Key developments and monitoring challenges  … 14|
|4.2.|Financial sector vulnerabilities  … 15|
|5. Conc|lusion  … 28|
|Annex 1:|Supply chain for large language models  … 31|
|Glossary| … 33|
|Abbreviat|ions  … 35|

<!-- page 4 -->



<!-- page 5 -->

# Executive summary

The financial sector has long used artificial intelligence (AI) tools, but adoption has become more widespread and use cases have become more diverse in recent years – most notably with the development of generative AI (GenAI) and large language models (LLMs). This was largely driven by developments in deep learning, big data and computational power, coupled with significant software and hardware improvements. The collection of large amounts of unstructured data, advances in cloud computing, and the wider deployment of pre-trained AI models have also contributed to AI adoption.

The lack of comprehensive data on AI adoption by financial services firms complicates an indepth assessment of use cases. However, available evidence suggests a notable acceleration in the adoption of AI in financial services in recent years. Most use cases in finance focus on enhancing internal operations and improving regulatory compliance; use cases generating new revenue streams are not widely observed at present.

LLMs and GenAI have also given rise to new use cases, such as document summarisation, information retrieval, and code generation. Financial institutions (FIs) are becoming more aware of AI risks. While many appear to be taking a cautious approach to using GenAI, interest remains high, and the technology’s accessibility could facilitate more rapid integration in financial services.

Financial authorities have also adopted AI to meet their supervisory responsibilities more efficiently and this may increase in the future to keep up with FIs. However, the fast pace of innovation and AI integration in financial services, along with limited data on AI usage, poses challenges for monitoring vulnerabilities and potential financial stability implications.

While AI offers benefits like improved operational efficiency, regulatory compliance, personalised financial products, and advanced data analytics, it may also potentially amplify certain financial sector vulnerabilities and thereby pose risks to financial stability. Several AI-related vulnerabilities stand out for their potential to increase systemic risk, including:

- Third-party dependencies and service provider concentration – The reliance on specialised hardware, cloud services, and pre-trained models has increased the potential for AI-related third-party dependencies. The market for these products and services is also highly concentrated, which could expose FIs to operational vulnerabilities and systemic risk from disruptions affecting key service providers.

- Market correlations – The widespread use of common AI models and data sources could lead to increased correlations in trading, lending, and pricing. This could amplify market stress, exacerbate liquidity crunches, and increase asset price vulnerabilities. AI-driven market correlations could be exacerbated by increasing automation in financial markets.

- Cyber – AI uptake by malicious actors could increase the frequency and impact of cyber attacks. Intense data usage, novel modes of interacting with AI services and greater usage of specialised service providers increase the number of cyber attack opportunities.

- Model risk, data quality and governance – The complexity and limited explainability of some AI methods and the difficulty of assessing data quality for widely used AI models

<!-- page 6 -->

could increase model risk for FIs that lack robust AI governance. The use of opaque training data sources for these models also complicates data quality assessments. Understanding the quality and accuracy of model outputs is complicated by new inaccuracies, such as hallucinations.

In addition to the above vulnerabilities, GenAI could increase financial fraud and the ability of malicious actors to generate and spread disinformation in financial markets. Misaligned AI systems that are not calibrated to operate within legal, regulatory, and ethical boundaries can also engage in behaviour that harms financial stability. And from a longer-term perspective, AI uptake could drive changes in market structure, macroeconomic conditions, and energy use that, under certain circumstances, could have implications for financial markets and institutions.

While existing financial policy frameworks address many of the vulnerabilities associated with use of AI by FIs, more work may be needed to ensure that these frameworks are sufficiently comprehensive. To this end, the FSB, standard setting bodies (SSBs) and national authorities may wish to:

- Consider ways to address data and information gaps in monitoring developments in AI use in the financial system and assessing their financial stability implications.

- Assess whether current regulatory and supervisory frameworks adequately address the vulnerabilities identified in this report, both domestically and internationally.

- Consider ways to enhance regulatory and supervisory capabilities for overseeing policy frameworks related to the application of AI in finance, for instance, through international and cross-sectoral cooperation and sharing of information and good practices.

<!-- page 7 -->

# 1. Introduction

This report provides a high-level overview of recent developments in AI, along with an assessment of their potential financial stability implications.<sup>1</sup> It revisits the 2017 FSB report on AI in financial services<sup>2</sup> (henceforth the “2017 FSB report”) and takes stock of the latest advancements, exploring current use cases in the financial sector and drivers of adoption, as well as new potential benefits and AI-related financial sector vulnerabilities. To this end, the FSB assessed the experience and initiatives from member jurisdictions, reviewed the existing literature and conducted multiple bilateral and multilateral outreach meetings, including an OECD-FSB joint AI roundtable.<sup>3</sup>

The financial services industry has long used AI tools, but adoption has become more widespread and use cases have become more diverse in recent years. The 2017 FSB report identified key use cases in the financial system, including customer-focused applications (e.g. assessing credit quality and automating client interactions), operations-focused applications (e.g. capital optimisation and model risk management), as well as applications for trading, portfolio management, regulatory technology (RegTech), and supervisory technology (SupTech). Since then, many of these use cases have made further inroads, and AI has continued to advance – most notably with the development of GenAI. FIs and their service providers are exploring business uses of GenAI such as customer support, fraud detection, market analysis, document processing, information retrieval, and software development. These AI use cases could have considerable benefits for FIs, their customers, and financial markets more broadly. However, AI usage by FIs and malicious actors also has the potential to increase important sources of financial sector vulnerabilities.

The rest of the report is structured as follows. Section 2 reviews developments since the 2017 FSB report, providing context to the technological advancements and taking into consideration supply and demand-side drivers. Section 3 discusses selected AI use cases by industry participants and official sector authorities. Section 4 discusses implications for financial stability, focusing on how AI could amplify specific types of financial sector vulnerabilities. Section 5 concludes by discussing policy implications. Annex 1 discusses the LLM supply chain.

# 2. Developments in AI since 2017

The field of AI has seen significant advancements since the 2017 FSB report.<sup>4</sup> The most salient developments include advancements in deep learning, big data, computational power (also referred to as “compute”), and GenAI. Interest in AI has increased – particularly following the

> 1 This Report adopts the OECD definition of an AI system, which is ‘a machine-based system that for explicit or implicit objectives, infers, from the input it receives, how to generate outputs such as predictions, content, recommendations, or decisions that can influence physical or virtual environments.’ See OECD (2024), _<u>OECD AI Principles</u>_ <u>, May.</u>

> 2 FSB (2017), _<u>Artificial intelligence and machine learning in financial services</u>_ <u>, November.</u>

> 3 OECD and FSB (2024), _<u>OECD - FSB Roundtable on Artificial Intelligence (AI) in Finance</u>_ <u>, September.</u>

> 4 The field of AI is vast and complex. This overview is not meant to be comprehensive but aims to equip readers with a conceptual understanding of key developments before delving into use cases.

<!-- page 8 -->

launch of ChatGPT in November 2022 – alongside a steady rise in the number of professionals employed in, and patent applications filed related to, AI.<sup>5</sup>

The 2017 FSB report examined supply and demand factors that could spur AI in financial services. Advancements in technology suggest supply factors may be playing a bigger role today. Supply-side drivers include technological developments and financial sector factors, while demand-side drivers include profitability, competition, and regulation. The following subsections review the main changes in these drivers, with a particular focus on the supply-side. Demandside drivers remain (and are likely to remain) significant drivers of current and future AI adoption but have not materially changed since 2017 and are hence reviewed succinctly.

## 2.1. Supply-side factors

Supply-side factors have been the major driver of changes in AI adoption by FIs since 2017. They include technological, data-related, and business model developments.<sup>6</sup>

### _2.1.1. Technological developments_

The advent of GenAI, coupled with significant software and hardware advancements, have increased the appeal of AI. Three developments stand out, two arising from software and one from hardware improvements. First, the continued enhancements of deep learning models improve the ability to handle unstructured data through so-called embeddings. Second, the development of the transformer architecture has revolutionised natural language processing (NLP) and laid the foundation for the development of GenAI and LLMs. Part of the appeal of LLMs is that they qualitatively transform the way people interact with computers, away from code and programming interfaces to ordinary text and speech – making the technology much more accessible.<sup>7</sup> Third, in terms of hardware, the wider integration of Graphics Processing Units (GPUs) with increased compute capabilities particularly for mass calculations, has facilitated the processing of larger datasets and the use of more complex models at reduced cost<sup>8</sup> (see Box 1 for further details). The IMF estimates that by 2027 investment in software, hardware, and services for AI systems in the financial services sector could reach $400 billion, up from $166 billion in 2023.<sup>9</sup>

> 5 See Leitner et al (2024), _<u>The rise of artificial intelligence: benefits and risks for financial stability</u>_ <u>, May.</u>

> 6 In the 2017 report, financial sector factors encompassed the availability of infrastructure and data to apply new techniques within financial services. This included the proliferation of electronic trading platforms, the computerisation of markets, proliferation of retail scoring systems, and the growing availability of data. The Covid-19 pandemic further increased the digitisation of the financial services sector as lockdowns forced many firms to shift their activities online, with knock-on effects for firms’ willingness to use AI. See IMF (2021), _<u>Powering the Digital Economy: Opportunities and Risks of Artificial Intelligence in Finance</u>_ , October; Bholat et al. (2021), _<u>How has the COVID-19 crisis impacted the use of machine learning and data science in UK banking?</u>_ , European Economy; and McKinsey (2021), Building the AI bank of the future, May.

> 7 See BIS (2024), _<u>Artificial intelligence and the economy: implications for central banks, Annual Economic Report</u>_ , Chapter III, June. 8

> See Papenbrock and Schwendner (2021), _<u>Accelerated Data Science, AI, and GenAI for Sustainable Finance in Central Banking and Supervision</u>_ <u>, International Conference on “Statistics for Sustainable Finance”, 14-15 September.</u> 9 IMF (2023), _<u>Financial institutions are forecast to double their spending on AI by 2027</u>_ <u>, December.</u>

<!-- page 9 -->

#### **Box 1. Key technological developments in AI**

**Early uses of AI.** AI and ML have been used in the financial sector long before the advent of LLMs and GenAI. These earlier technologies were primarily used for automating routine tasks, detecting fraud, and making predictions based on historical data. ML, a subset of AI, employs algorithms to learn from data and make decisions or predictions. Neural networks, a technology used in a specific type of ML and inspired by the human brain, are particularly effective at recognising patterns and complex relationships in large datasets. Deep learning, a further subset of ML, uses multi-layered neural networks to learn and extract complex patterns from large data sets, thereby significantly enhancing the accuracy of predictions. These foundational technologies paved the way for more advanced applications like LLMs and GenAI.

**Advent of LLMs and GenAI.** The launch of consumer-facing advanced AI systems like LLM chatbots in November 2022 demonstrates how rapidly the field of AI can experience significant technological change. LLM chatbots are a specialised application of generative AI with focus on language, whereas GenAI models are able to generate new content, such as images, text or video, based on user prompts.

**Role of NLP.** LLMs are an advanced application in the broader field of natural language processing (NLP), which is concerned with enabling machines to recognise, process, and understand the content and meaning of language. NLP has been used by firms, including those in financial services, for many years for customer interaction, regulatory compliance monitoring, automated advice, and sentiment analysis on customer feedback. Prior to LLMs, the most advanced forms of NLP operated by transforming words into “tokens” or individual units and then translating tokens into numerical representations (vectors) that attempt to capture the meaning of words, a process known as “word embedding”. However, there are limitations to this approach: words can have multiple meanings (e.g. “interest” can refer to “attentiveness” or “interest rates”) and the context of an entire text can provide more nuance around the meaning of a word compared to focusing on surrounding words.

**Features of the Transformer.** The Transformer, a deep learning architecture and one of the foundational technologies of LLMs, addresses the aforementioned limitation of word embeddings by incorporating an attention mechanism, which focuses the neural network on specific parts of the text. For example, it can differentiate the meaning of the word “bark” depending on whether it is used in a sentence about dogs (e.g. “the dog has a loud bark”) or trees (e.g. “the tree’s bark is brown”). Positional encoding is used to understand the order of words in a sentence. LLMs also have other features such as the feed-forward mechanism, which helps to predict the next word based on previous words, and a system that identifies the most likely next word occurring in a sentence. Altogether, these components, particularly the attention mechanism and positional encoding, enable LLMs to process and generate text more efficiently. The Transformer also processes data in parallel, rather than sequentially, which contributes to further efficiency gains compared to older models.<sup>10</sup>

**Limitations and future prospects.** While LLMs and GenAI are able to mimic human language and creativity, the currently available models do not truly understand the content they generate. This is because their outputs are the result of a stochastic process rather than a deep understanding of the underlying text.<sup>11</sup> The field of AI is dynamic and future advancements, potentially emerging from other AI sub-fields, could reshape the landscape and impact the financial system in ways that are not fully predictable at present. These future developments could introduce new vulnerabilities and challenges for financial stability, underscoring the importance of continued monitoring, research, and policy consideration by financial authorities.

> 10 The attention mechanism in LLMs is more accurately described as “multi-head” attention mechanism. This allows multiple neural networks to run in parallel, thereby capturing different meanings for the same word.

> See Perez-Cruz and Shin (2024), _<u>Testing the cognitive limits of large language models</u>_ <u>, BIS Bulletin, No 83, BIS, January.</u>

<!-- page 10 -->

There may be a growing demand for workers capable of addressing model and data risk issues, such as in compliance or risk management within firms. However, while technology has driven adoption, human capital has not kept pace with these developments, meaning that uptake of AI by financial firms may be constrained going forward by staffing limitations. Workers with specialised skills to develop AI models are already scarce and costly – and will be even more so for GenAI.

### _2.1.2. Data-related developments_

<mark>The increasing digital engagement of customers with FIs and the collection of large amounts of unstructured data from various channels are key drivers for AI adoption.</mark><sup>12</sup> The availability, size, and use of datasets have increased since 2017. Building on the technological developments just discussed, large unstructured data (e.g. from videos, satellites, images) can be used alongside more traditional quantitative datasets. Concurrently, the growing complexity of many ML models, particularly GenAI models with their billions of parameters, allow for the parsing of such data, while also requiring large volumes of data for their own training.<sup>13</sup>

The data-hungry nature of the recent crop of AI models raises the prospect that high-quality real data might be exhausted. Available estimates suggest such a limit might be reached as early as 2026.<sup>14</sup> The use of synthetic data, including that produced by LLMs themselves, emerges as a way to address this challenge, as well as challenges arising from privacy and intellectual property considerations.<sup>15</sup> But this comes with its own risks and limitations, including the quality of the model used and the dataset produced, as well as the fact that its generation relies on known data generating processes and continued reliance on it diminishes the information coming from the tails of the distribution.<sup>16</sup>

### _2.1.3. Business model developments_

Two recent business model developments stand out, namely the wider reliance on cloud computing and the increasing development and usage of pre-trained AI models.

Cloud computing has enabled the flexible delivery of services, such as computing power, information storage, and software usage via virtual data and processing capabilities.<sup>17</sup> <mark>FIs have become more willing to use cloud computing services over the last few years, including for business-critical areas, which may be shaping their readiness to use third-party providers for related services, such as AI.</mark><sup>18</sup> <mark>Many firms are also relying on cloud providers for AI models –</mark>

> 12 World Bank (2022), _<u>COVID-19 Boosted the Adoption of Digital Financial Services</u>_ <u>, July; BIS (2023),</u> _<u>Fintech and the digital transformation of financial services: Implications for market structure and public policy</u>_ <u>, July.</u> 13 See IBM (2024), _<u>Bigger isn’t always better: How hybrid AI pattern enables smaller language models</u>_ <u>, April.</u>

> 14 Villalobos et al. (2024), _<u>Will we run out of data? Limits of LLM scaling based on human-generated data</u>_ .

> 15 According to IBM, synthetic data is computer-generated data that is based on real data. In some cases, the real data may be too sensitive to share. Hugging Face and IBM are two such examples of providers offering synthetic data generation capabilities for LLMs. See IBM (2023), What is synthetic data?, February.

> 16 Gartner (2022), _<u>Is Synthetic Data the Future of AI?</u>_ , June; Shumailov et al. (2024): _<u>AI models collapse when trained on recursively generated data</u>_ <u>, Nature 631, pp 755-759.</u>

> Bank of England (BoE) (2020), _<u>How reliant are banks and insurers on cloud outsourcing?</u>_ <u>, January.</u>

> 18 In 2019, a survey conducted by Information Age suggested that 70% of financial services firms were only at the initial trial or testing stage for cloud adoption, which was included in an FSB report on cloud computing. A second survey in 2021 conducted by Google and the Harris Poll suggested that 83% of 1,300 financial services firms globally had adopted some form of public or

<!-- page 11 -->

<mark>particularly GenAI models – due to the increased cost of both the infrastructure (e.g. computing power) and training required to develop and deliver these models.</mark>

Wider dissemination and usage of pre-trained AI models, particularly LLMs, is another important business model development. While pre-trained models were available for certain AI use cases prior to LLMs, and parallels have existed for many years with respect to vendor-provided AI services, the extent of pre-trained model availability and usage has accelerated considerably. Wider usage of pre-trained models stands in contrast to the traditional in-house AI model development approach. While the shift could drive AI adoption, as FIs can leverage pre-existing models without needing extensive AI expertise or resources, it could also hinder adoption due to explainability and accountability concerns.

There appears to be a growing trend towards open-sourced models. Pre-trained LLMs vary in size, are calibrated for different modelling tasks, with two broad modes of accessibility: closedsource and open-source.<sup>19</sup> Closed models have traditionally outperformed open-source models on various benchmarks. However, open-source model performance has significantly improved, with some leading open-source LLMs now on par with the top closed models for many tasks.<sup>20</sup> Developers typically access closed models through the provider’s Application Programming Interface (API) or through a cloud-based channel, often limited to specific cloud platforms. Opensource models are generally free, highly accessible, and customisable to a firm’s needs, reducing financial investment in developing LLM-based applications. In 2023, 66% of newly released foundation models were open source, up from 33% in 2021. The number of opensource AI-related projects on GitHub, one of the major online software development platforms, increased from 845 in 2011 to 1.8 million in 2023.<sup>21</sup>

## 2.2. Demand-side factors

The 2017 report identified three demand-side factors driving increased adoption of AI in FIs: profitability, competition, and regulation. These factors remain (and are likely to remain) significant drivers of current and future AI adoption but have not materially changed since 2017 and are hence reviewed succinctly.

### _2.2.1. Profitability_

Opportunities to improve firms’ profitability through revenue generation, cost reduction, risk management, and productivity gains still drive AI adoption by FIs. Firms highlight that revenue generation opportunities stem from better targeting of customers with tailored products and

> hybrid cloud. Another report by the Cloud Security Alliance (CSA) suggested that the share of cloud adoption in business-critical areas rose from around 17% in 2020 to around 32% in 2023, although they did not define “business critical”. See FSB (2019), _<u>Third-party dependencies in cloud services: Considerations on financial stability implications</u>_ <u>, December; and Yang Koh and</u> Prenio (2023), _<u>Managing cloud risk – some considerations for the oversight of critical cloud service providers in the financial sector</u>_ <u>, FSI Insights No. 53, November.</u>

> 19 There is some debate over the extent to which AI models, particularly LLMs, are open source. Many providers claim to be open source, yet users have limited access to the code and training data powering these models. See Gibney (2024), <u>Not all ‘open source’ AI models are actually open: here’s a ranking, Nature, June; Center for Research on Foundation Models (2024),</u> _<u>The Foundation Model Transparency Index</u>_ , May; Kapoor et al. (2024), _<u>On the Societal Impact of Open Foundation Models</u>_ <u>, arXiv</u> preprint arXiv:2403.07918, February.

> See Lynch (2024), _<u>AI Index: State of AI in 13 Charts</u>_ <u>, Stanford University Human-Centred Artificial Intelligence, April.</u>

> 21 Stanford University Human-Centred Artificial Intelligence (2024), _<u>Artificial Intelligence Index Report 2024</u>_ <u>, April.</u>

<!-- page 12 -->

services, better onboarding of customers, and reduced churn rates. Cost reduction benefits are generated through efficiency savings from automating manual tasks that can instead be performed by AI. Similarly, risk management-related applications of ML include predicting expected cash flows, delinquencies, and excess losses, to name a few.<sup>22</sup> GenAI has the potential to improve workers’ productivity across a range of tasks including report writing, email drafting, information retrieval, and code generation. Multiple studies have found that access to GenAI tools increases worker productivity, although some suggest the benefits are concentrated among novice or low-skilled workers.<sup>23</sup> Efficiency gains could enable firms to allocate more time and resources to focus on revenue-generating activities that may be harder to automate.<sup>24</sup>

### _2.2.2. Competition_

Perhaps the most influential factor on the demand side is firms’ concern of keeping up vis-à-vis their competitors. FIs are increasingly concerned with being left behind their peers if they fail to adopt AI, particularly GenAI. These fears have supported cautious experimentation. Competitive pressures are likely to intensify as firms begin to deploy these models, particularly in customerfacing applications. In the medium to long term, such pressures could foster greater innovation, business dynamism and the reduction in the price of goods and services (hence increasing real wages). However, increased competition may also cause harm, if firms deploy AI technologies without adequate testing or safeguards in place. Additionally, increased competition may have a detrimental impact on incumbent firms, as well as their workers, that are left behind.

### _2.2.3. Regulatory compliance_

The drive to improve regulatory compliance and meet requirements more efficiently is another demand-side factor increasing the adoption of AI in finance. For example, in 2022, UK FIs cited compliance, anti-money laundering/counter-terrorist financing (AML/CFT) and Know-YourCustomer (KYC) rules as the most critical areas for ML applications within their business.<sup>25</sup> More broadly, the increasing regulatory requirements over the last seven years across multiple jurisdictions, for example, requirements on data protection, the growing use of principles to guide AI development and adoption, and the growing body of international standards, including in specific sectors such as financial services, have led financial firms to increasingly leverage AI to enhance their compliance capabilities.<sup>26</sup>

> 22 BoE and Financial Conduct Authority (FCA) (2022), _<u>Machine learning in UK financial services</u>_ <u>, October.</u>

> Noy and Zhang (2023): _<u>Experimental evidence on the productivity effects of generative artificial intelligence</u>_ , Science, pp 187192; Gambacorta et al. (2024), _<u>Generative AI and labour productivity: A field experiment on code programming</u>_ <u>, BIS Working</u> Paper No. 1208, September; Brynjolfsson et al (2023): _<u>Generative AI at work</u>_ <u>, NBER Working Paper no 31161, November; and</u> Microsoft (2023), _<u>Early LLM-based tools for Enterprise information Workers Likely Provide Meaningful Boosts to Productivity</u>_ .

> See Morgan Stanley and Oliver Wyman (2023), _<u>The AI Tipping Point</u>_ <u>; and UK Finance and Oliver Wyman (2023),</u> _<u>The Impact of AI in financial services</u>_ <u>.</u>

> BoE (2022), _<u>ML in UK financial services</u>_ , October.

> 26 Deloitte (2023), _<u>AI regulation in the financial sector: How to ensure financial institutions’ accountability</u>_ <u>, September.</u>

<!-- page 13 -->

# 3. Selected use cases

The lack of comprehensive data on AI adoption by financial services firms complicates an indepth assessment of use cases.<sup>27</sup> Some survey evidence suggests firms are willing and able to switch from experimentation with AI to deployment quickly,<sup>28</sup> though available data presents a mixed picture. Many sources that suggest high levels of adoption are voluntary surveys focused on larger firms. In contrast, indications from economy-wide measures suggest that adoption is low, at least for customer-facing activities.<sup>29</sup> The gap between the perceived and actual use of AI could be due to competitive pressures to be seen to pilot or adopt AI, as evidenced by firms’ marketing initiatives.

This report adopts an activity-based framework to categorise existing and emerging use cases, divided into industry use cases and regulatory/official sector use cases. Table 1 provides a nonexhaustive overview based on the classification of AI systems developed by the OECD and tailored to financial services.<sup>30</sup> Different AI models can be applied to the same use cases, and developers will typically test multiple models depending on the task at hand and the limitations of any given model. Annex 2 includes further definitions.

**Table 1: Overview of tasks and example use cases in finance**

|**Task**|**Type of learning/reasoning**|**Example use cases**|
|---|---|---|
|**Recognition**|•<br>Supervised classification of text,<br>images, voice, etc.|•<br>Facial recognition|
|**Event detection**|•<br>Non-machine and machine<br>learning techniques (e.g.<br>unsupervised and reinforcement<br>learning) used to detect patterns<br>or outliers in data|•<br>Fraud and risk detection<br>•<br>Intelligent monitoring|
|**Forecasting**|•<br>Supervised learning using<br>past/existing behaviours to predict<br>future outcomes|•<br>Stock price prediction<br>•<br>Risk modelling<br>•<br>Economic forecasting|
|**Personalisation**|•<br>Supervised or reinforcement<br>learning used to develop a profile<br>of an individual|•<br>Personal finance<br>recommendations<br>•<br>Provision of tailored/on-<br>demand financial services|

> 27 The BoE’s engagement with regulated financial firms in the UK suggests that firms are cautiously experimenting with LLMs, focusing primarily on low-risk use cases. See BoE (2023), _<u>Financial Policy Summary and Record of the Financial Policy Committee meeting on 21 November</u>_ , December.

> For example, the BoE and the FCA joint surveys on ML in UK financial services suggest that the share of respondents adopting ML rose from 67% to 72% between 2019 and 2022. Responding to this survey was voluntary and it should be noted that the non-response rate was 63% and 58% respectively in these years. The final sample was skewed towards larger firms and therefore should not be seen as representative of the entire UK financial services industry. It highlights that deployed applications among respondents rose from 56% to 79% between 2019 and 2022.

> An economy-wide survey in the US suggests that, as of a recent reading in June 2024, 4.7% of firms had adopted at least one of five AI-related technologies, including machine learning, natural language processing, and voice recognition, in the production of goods and services. The financial sector had higher adoption rates below 6.7%. See US Census Bureau, _<u>Business Trends and Outlook Survey</u>_ <u>.</u>

> 30 OECD (2022), _<u>OECD Framework for the Classification of AI systems</u>_ <u>, February.</u>

<!-- page 14 -->

|**Task**|**Type of learning/reasoning**|**Example use cases**|
|---|---|---|
|**Interaction support**|•<br>Semi-supervised or reinforcement<br>learning used to power<br>interactions between<br>humans/machines|•<br>Chatbots<br>•<br>Voice assistants|
|**Goal-driven**<br>**optimisation**|•<br>Range of AI techniques used to<br>determine the optimal solution to<br>a problem|•<br>Bidding<br>•<br>Scenario simulation|
|**Knowledge-Based**<br>**Reasoning**|•<br>AI techniques, beyond machine<br>learning, are used to infer new<br>outcomes using models and<br>simulations|•<br>Recruitment systems<br>•<br>Expert systems|

## 3.1. Industry use cases

<mark>Discussions with industry and authorities strongly suggest that the adoption of AI has increased considerably since the 2017 FSB report. There have been material developments in the main categories included in the 2017 report (e.g.</mark> customer-facing, operations-focused, and trading and portfolio applications), as well as new use cases (e.g. summarisation, code generation), enabled by GenAI. At the same time, increased regulatory scrutiny in some jurisdictions, alongside greater awareness of risks (both within firms and externally), have led to a cautious approach to implementation. For example, industry engagement reveals that many firms prefer to use less complex, easily interpretable AI models and so-called “co-pilot” applications, which support rather than replace human decision-making.

### _3.1.1. Customer-focused use cases_

The use of AI models in credit underwriting, insurance pricing, client-facing chatbots and marketing has grown since 2017. Increased data availability through initiatives such as open banking has enabled financial services firms to build AI models assessing customers’ creditworthiness. This may particularly benefit customers with ‘thin’ credit files or no credit record at all, while also enabling firms to better predict default risk.<sup>31</sup> Survey evidence suggests that firms are increasingly relying on ML to supplement traditional credit scoring approaches, by processing unstructured or large volumes of data during the pre-approval process.<sup>32</sup> A UK survey highlighted that some firms are starting to move away from traditional credit scoring by introducing ML-based decisioning for personal loans, such as auto finance.<sup>33</sup>

Several AI applications have been implemented in the marketing sector to customise products and improve customer retention. One use case identified in the 2017 report was the use of ML to analyse user behaviour to tailor specific marketing campaigns, thereby improving clickthrough and conversion rates. These approaches have become more widespread. For example,

> 31 OECD (2021), _<u>Artificial Intelligence and Machine Learning in Financial Services</u>_ <u>, October.</u>

> 32 See BoE (2022), _<u>Machine learning in UK financial services</u>_ , October; and Bonaccorsi di Patti et al. (2022), _<u>Artificial Intelligence in Credit Scoring. An Analysis of Some Experiences in the Italian Financial System</u>_ <u>, Bank of Italy Occasional Paper 721, October.</u> 33 BoE and FCA (2022).

<!-- page 15 -->

AI is now being leveraged to intelligently assign financial advisors who can potentially offer appropriate products at the right time. The advent of GenAI may increase the efficiency and scalability of digital marketing campaigns by enabling the creation of text and visual content that is customised to specific market segments.<sup>34</sup>

Firms are also using ML models to improve pricing and risk management of insurance policies. This includes upgrading previous approaches (e.g. generalised linear models) to ML models that predict the risk of specific policies or estimate individuals’ behaviour (e.g. in automotive insurance).<sup>35</sup> Other applications include automated insurance claims handling, but these often incorporate human oversight in decision making.

Finally, the advent of GenAI has moved the types of chatbots deployed away from rules-based chatbots towards LLM-based approaches offering more complex interactions. Since the 2017 report, NLP-based chatbots went from experimentation stage to wider deployment. LLM-based chatbots in turn are a key area of ongoing experimentation, likely to reach wider deployment across a range of use cases, including robo-advisory.

### _3.1.2. Operations-focused use cases_

Firms have demonstrated greater willingness to pilot, test, and deploy AI models in operationsfocused use cases. This includes capital optimisation, model risk management, market impact analysis, and code generation. Although customer-facing use cases tend to get more attention, these back-office use cases may be of even greater importance in terms of potential impact on firms’ bottom line and the wider financial system.

Some firms are using AI to better manage volatility and liquidity risk. For example, anticipating larger- or smaller-than-expected stock market moves has been a long-standing challenge for traders. Some financial firms have built ML models to better assess their stock options book in the event of higher or lower volatility than predicted by traditional models.

Some firms are also exploring AI to manage riskier use cases, such as optimising their regulatory capital requirements. According to a consultation response by the European Banking Authority (EBA), some firms use – or intend to use – ML techniques in areas such as default probability modelling, although issues such as explainability remain a barrier to full-scale adoption.<sup>36</sup>

GenAI has enabled a range of new operations-focused use cases. These include improving information search and retrieval, content generation (e.g. automated text, image, and video generation), voice transcriptions (e.g. voice-to-text and text-to-summary service requests), and code generation or legacy code streamlining. Moreover, GenAI’s code generation capabilities could expand the use cases identified in 2017 to more firms. Historically, a significant barrier for many smaller firms has been access to engineering staff with the appropriate coding skills. Many

> 34 See Soni (2023), _<u>Adopting Generative AI in Digital Marketing Campaigns: An Empirical study of Drivers and Barriers</u>_ , Sage Science Review of Applied Machine Learning, August. Recent research suggests that GenAI-generated advertisements outperform traditional advertisements; see Heitmann (2024), _<u>Generative AI for Marketing Content Creation: New Rules for an Old Game</u>_ <u>, NIM Marketing Intelligence Review, May.</u>

> BoE and FCA (2022).

> EBA (2023), _<u>Machine Learning for IRB Models: Follow-up report from the consultation on the discussion paper on machine learning for IRB models</u>_ <u>, August.</u>

<!-- page 16 -->

of these code generation tools are quite advanced, enabling firms to accelerate the deployment of more traditional use cases such as fraud detection or credit underwriting. As a result, GenAI could stimulate a wider adoption of traditional AI models.

### _3.1.3. Trading and portfolio management_

Quantitative approaches have long been used in trading and portfolio management, and these approaches are now expanding beyond traditional AI towards GenAI applications.<sup>37</sup> For example, some firms are using GenAI to assess market sentiment from text data, such as earnings calls or regulatory disclosures, or to implement reinforcement learning for trade execution. Although NLP and other machine learning techniques have been used to achieve similar outcomes, LLMs may enable trading algorithms to better understand subtle relationships between words, rather than relying on frequency counts to infer the general discussion topic or sentiment.<sup>38</sup> Portfolio management, similarly, may benefit from increased automation of insights through GenAI tools, alongside existing quantitative tools.<sup>39</sup>

### _3.1.4. Regulatory compliance_

FIs’ use of AI to comply with regulatory requirements (e.g. RegTech) has seen significant uptake.<sup>40</sup> For example, AI tools are being deployed across a greater number and wider variety of fraud and AML/CFT use cases. Although the use of AI models to comply with AML/CFT requirements and to perform fraud detection were already identified in the 2017 report, they have been more widely deployed since then to facilitate investigations into sanctions evasion, to identify misuse of legal persons and legal arrangements, to uncover trade fraud and trade-based money laundering, and to detect tax evasion, fraud/scams, and money mules.<sup>41</sup> Furthermore, while traditional AI may perform better on specific tasks, such as identifying potentially fraudulent transactions, GenAI can potentially automate the generation of financial crime reports, incorporating a range of different sources and supporting investigators.<sup>42</sup> These are likely to remain critical use cases as regulatory requirements for firms increase and financial fraud – itself partly driven by technology use – rises.<sup>43</sup>

> 37   ESMA (2023), _<u>Artificial intelligence in EU securities markets</u>_ , February.

> See Goldman Sachs (2023), _<u>How generative AI tools are changing systematic investing</u>_ <u>, September.</u>

> EY (2023), _<u>The transformation imperative: generative AI in wealth and asset management</u>_ <u>, October.</u>

> See Hernandez de Cos (2024), _<u>Managing AI in banking: are we ready to cooperate?</u>_ <u>, keynote speech delivered at the Institute</u> of International Finance Global Outlook Forum, Washington DC, 17 April 2024.

> The Association of Banks in Singapore (2024), _<u>Industry Perspectives on Best Practices</u> - Leveraging on Data Analytics and_ _<u>Machine Learning Methods for AML/CFT</u>_ , March.

> See SymphonyAI’s Sensa Copilot here.

> 43 WEF (2024), _‘Pig-butchering’ scams on the rise as technology amplifies financial fraud, INTERPOL warns_ , April. The global RegTech market is forecasted to reach $19.5 billion by 2026, as regulatory demands on firms increase; see Deloitte (2022), _<u>Open Innovation in RegTech: Methodology and use cases of successful startup – corporate collaboration in a highly regulated environment</u>_ <u>.</u>

<!-- page 17 -->

## 3.2. Regulatory and supervisory use cases

Financial sector authorities are also engaging with AI through a variety of use cases, including the use of technology by supervisors (e.g. SupTech).<sup>44</sup> Supervisory authorities’ use of SupTech has increased, with 59% of authorities surveyed using various applications in 2023, a 5- percentage point increase from 2022.<sup>45</sup> AI can also assist central banks in key tasks such as enhancing oversight of payment systems and information collection and statistical compilation supporting real-time analysis of economic activity.<sup>46</sup>

Many central banks and regulators are adopting AI to meet their supervisory responsibilities more efficiently.<sup>47</sup> This includes exploring how AI can deliver ‘faster indicators’ for real-time economic analysis, exploring using alternative data for supervisory assessments,<sup>48</sup> and, more recently, experimenting with LLMs for research, analysis, and drafting. For example, some regulators have been exploring and using NLP and GenAI to analyse textual data sources, such as earnings call transcripts and management, discussion and analysis sections of public filings.<sup>49</sup> Another area where NLP and GenAI are being tested and applied is for inspections: these methods can extract relevant paragraphs from large volumes of inspection documents and summarise and draft inspection reports for supervisors.<sup>50</sup> LLMs could be used to augment data quality assessments and customise regulatory reporting error messages for specific circumstances and jurisdictions. Proposed use cases also include employing GenAI to model social media interactions within the context of bank runs or in stress testing, both in conceptually designing stress testing scenarios and in operationalising stress testing models in code.<sup>51</sup> The use of AI in SupTech may increase in the future, partly driven by regulatory authorities’ need to keep up with and understand the rapid uptake in the use of AI by FIs.

# 4. Financial stability implications of AI

While the responsible and productive use of AI could have significant benefits for FIs and their customers as discussed in Section 3, rapid AI uptake by FIs without commensurate risk management and controls, inadequate monitoring by financial authorities and novel usage by malicious actors could harm financial stability. The remainder of this section examines the potential financial stability implications of AI. While these vulnerabilities are not unique to AI, greater AI adoption by FIs could increase their relevance for financial stability.

> 44 See BIS (2024), _<u>Artificial intelligence and the economy: implications for central banks</u>_ <u>,</u> _Annual Economic Report_ , Chapter III, June; Araujo et al (2024), <u>Artificial intelligence in central banking,</u> _BIS Bulletin_ 84; Aldasoro et al (2024), _<u>Intelligent financial system: how AI is transforming finance</u>_ , _BIS Working Paper_ , no 1194.

> Cambridge Centre for Alternative Finance (2023), _<u>Cambridge SupTech Lab: State of SupTech Report 2023</u>_ <u>.</u>

> 46 See BIS (2024), _<u>Artificial intelligence and the economy: implications for central banks, Annual Economic Report</u>_ , Chapter III, June.

> See BIS (2019), _<u>The SupTech generations</u>_ , October.

> 48 Ibid.; BoE (2021), _<u>Forecasting UK GDP growth with large survey panels,</u>_ May; BoE (2019), _<u>Predicting bank distress in the UK with machine learning</u>_ <u>, October; BoE (2020),</u> _<u>Credit growth, the yield curve, and financial crisis prediction: Evidence from a machine learning approach</u>_ <u>, January; BoE (2020),</u> _<u>Making text count: Economic forecasting using newspaper text</u>_ <u>, May.</u>

> 49 Federal Reserve Bank of Cleveland (2024), _<u>Regional economic sentiment: Constructing quantitative estimates from the Beige Book and testing their ability to forecast recessions</u>_ , April.

> Araujo et al (2024).

> 51 Kazinnik (2023), _<u>Bank Run, Interrupted: Modelling deposit withdrawals and Generative AI</u>_ , October.

<!-- page 18 -->

## 4.1. Key developments and monitoring challenges

Recent developments in AI, summarized in Table 2, have the potential to amplify certain financial sector vulnerabilities and thereby affect financial stability.<sup>52</sup> These vulnerabilities, discussed further in section 4.2, relate to the interaction of third-party dependencies and service provider concentration, market correlations, cybersecurity and cyber fraud, model and data risk and other emerging vulnerabilities, such as AI-driven disinformation.

**Table 2: Key AI-related developments that could have financial stability implications**

|**Key development**|**Relevance of the development in financial markets**|
|---|---|
|**Wider integration of AI in**<br>**financial services**|•<br>Recent years have seen wider uptake of powerful and complex AI<br>methods in finance.<br>•<br>FIs use AI for core business lines and operations, but the centrality<br>of AI in these use cases remains unclear.|
|**Technological**<br>**breakthroughs in LLMs**<br>**and GenAI**|•<br>While many FIs appear to be taking a prudent, risk-based approach<br>to incorporating GenAI in business activities,the technology’s<br>accessibility and competitive pressures could facilitate more rapid<br>deployment.<br>•<br>LLMs and GenAI will likely enable FIs to develop and deploy more<br>traditional AI applications in the coming years.<br>•<br>The increased automaticity, speed, and ubiquity of GenAI relative<br>to previous generations of AI could amplify several AI-related<br>vulnerabilities in financial markets.<sup>53</sup>|
|**Greater importance of**<br>**specialised hardware and**<br>**infrastructure services**|•<br>AI application development by FIs and their AI service providers<br>increasingly relies on a highly concentrated market for accelerated<br>computing chips.<br>•<br>Cloud services, which FIs already use for a range of other<br>computing services, have become tightly integrated in various<br>aspects of AI development.|
|**Increasing usage of**<br>**unstructured and/or**<br>**opaque training data**<br>**sources**|•<br>Diverse, unstructured data sources that FIs may not be accustomed<br>to evaluating, such as text files, social media activity, and images,<br>are now widely used in training AI models.<sup>54</sup><br>•<br>Training data sources are often opaque or unavailable for pre-<br>trained models. FIs seeking to use these models face challenges in<br>applying traditional data quality assessment methods.|

Financial authorities face two key challenges in evaluating the financial stability implications of AI: significant uncertainty amid rapid innovation and limited data on AI uptake. The remarkable

> 52 A vulnerability is “a property of the financial system that: (i) reflects the accumulation of imbalances, (ii) may increase the likelihood of a shock, and (iii) when acted upon by a shock, may lead to a system disruption”; see FSB (2021), _<u>FSB Financial Stability Surveillance Framework</u>_ . Financial stability is the “capacity of the global financial system to withstand shocks, containing the risk of disruptions in the financial intermediation process and other financial system functions that are severe enough to adversely impact the real economy”; see FSB (2021), _<u>FSB Financial Stability Surveillance Framework</u>_ , September. 53 Aldasoro et al (2024), p. 15.

> 54 Several data-as-a-service providers have emerged that help firms process unstructured data.

<!-- page 19 -->

rate of change in this space creates uncertainty about the landscape of available AI technologies and services and their uses. Vulnerabilities could evolve considerably with the pace of innovation and the degree of AI integration in financial services. Furthermore, while some national authorities have data about AI model usage at regulated entities, the data tend to be irregular snapshots and focused on narrow sets of institutions. The scarcity of consistent, representative data on AI usage poses significant challenges for conducting vulnerabilities surveillance in this rapidly evolving area. Financial authorities have an even more limited view of AI usage at FIs that are less subject to financial regulations or outside the regulatory perimeter.

Supervisory effectiveness could suffer if financial regulators’ AI-related skills and knowledge do not keep pace with developments in this space. In addition to the financial sector vulnerabilities discussed throughout this section, it is important to acknowledge that inadequate investment by financial authorities in skills and resources that are necessary to critically assess AI developments and FIs’ use of AI could also pose risks to the financial system. In a recent survey of SupTech approaches at 64 financial regulators globally, most respondents reported organisational skills deficiencies in data science and essential IT capabilities.<sup>55</sup> In another survey, central bank cyber experts express similar concerns about skills and IT capital.<sup>56</sup>

## 4.2. Financial sector vulnerabilities

Four types of AI-related vulnerabilities stand out for their potential to increase systemic risk in financial markets. First, the interaction of AI-related third-party dependencies and market concentration among technology and AI service providers could increase domestic and international interconnections, as major service providers are only located in a few jurisdictions, exposing FIs to losses arising from operational impairments and supply chain disruptions affecting key vendors. Second, widespread use of AI models with similar behaviour or training data sources could increase correlations in financial markets, which can expand interconnections, amplify market stress, and increase asset price vulnerabilities. Third, AI uptake by malicious actors could increase cyber vulnerabilities, due to the potential for AI to improve threat actors’ capabilities and from the increasing number of attack opportunities from expanding AI usage. Finally, the limited explainability of some AI methods and the difficulty of assessing data quality underlying more widely used AI models could increase model risk for FIs that do not have robust AI governance in place. Table 3 summarises how the key AI developments identified in Table 2 may affect the nature and magnitude of these vulnerabilities.

**Table 3: How AI-related developments affect key financial sector vulnerabilities**

|**Vulnerability**|**Effects of AI developments**|
|---|---|
|**Third-party**|•<br>Wider AI uptake in finance, increasing importance of specialised|
|**dependencies and**<br>**service provider**|hardware and cloud services for AI development, and greater usage of<br>pre-trained<br>models<br>have<br>created<br>more<br>AI-related<br>third-party|
|**concentration**|dependencies.|
||•<br>Complexity in AI supply chains, highly concentrated markets for inputs|
||to AI development, and market consolidation in the financial data|

> 55 Cambridge SupTech Lab (2023), _<u>State of SupTech Report 2023</u>_ <u>.</u> 56 Aldasoro et al. (2024).

<!-- page 20 -->

|**Vulnerability**|**Effects of AI developments**|
|---|---|
||aggregation market could increase service provider concentration<br>vulnerabilities.<br>•<br>Depending on the trajectory of AI penetration in finance, greater reliance<br>on and market concentration among AI service providers can increase<br>systemic third-party dependencies in the financial sector.|
|**Market correlations**|•<br>Broader usage of AI in financial markets could lead to common modelling<br>approaches and training data sources across FIs.<br>•<br>Greater uptake of pre-trained AI models could increase market<br>correlations.<br>•<br>AI-driven correlation vulnerabilities could interact negatively with<br>increasing levels of automation in financial markets, as well as greater<br>speed and accessibility enabled by financial market infrastructures.|
|**Cyber**|•<br>LLMs and GenAI could enhance cyber threat actors’ capabilities and<br>increase the frequency and impact of cyber attacks.<br>•<br>Intense data usage and novel modes of interacting with AI services<br>increase the number of cyber attack opportunities.<br>•<br>Greater usage of specialised service providers exposes FIs to<br>operational risk from cyber events affecting these vendors.|
|**Model risk, data**<br>**quality, and**<br>**governance**|•<br>Wider uptake of complex AI approaches could increase model risk for<br>FIs that are unable to effectively validate, monitor and, when necessary,<br>correct AI models.<br>•<br>The increasing importance of massive, unstructured training datasets in<br>AI development and lack of transparency in training data sources of<br>leading LLMs pose challenges for performing data quality assessments.<br>•<br>The accessibility of modern AI tools may incentivise rapid adoption<br>without the development of commensurate governance and controls.|

### _4.2.1. Third-party dependencies and service provider concentration_

Recent trends in AI usage and development approaches have given rise to more third-party dependencies, which can create operational vulnerabilities for FIs that use AI. Third-party service providers in the AI supply chain help FIs develop and deploy effective AI applications within acceptable time and budget constraints. However, such relationships also expose FIs to operational vulnerabilities. In recent years, wider uptake of AI in finance, the increasing importance of specialised hardware and infrastructure services for AI development, and the prohibitive cost and complexity of training LLMs for non-specialist firms have increased the potential for AI-related third-party dependencies in finance. Table 4 summarises three important sources of dependencies related to hardware, cloud services, and models that have increased in recent years, provided by BigTech companies.

<!-- page 21 -->

**Table 4: Increasing sources of AI-related third-party dependencies for FIs**

|**Source**|**Relevance for FIs**|
|---|---|
|**Hardware**|• FIs that develop AI models, customise pre-trained models, and deploy AI in<br>applications increasingly rely on accelerated computing chips, such as GPUs<br>and application-specific integrated circuits (ASICs), which they acquire directly<br>from chip suppliers or rent from cloud service providers (CSPs).|
|**Cloud services**|• CSPs, which offer flexible computing power arrangements, easy access to<br>cutting edge AI toolsets and increasingly convenient LLM access channels, have<br>become tightly integrated in AI development. Major CSPs also train and<br>disseminate LLMs. FIs have indicated that one of the primary drivers of cloud<br>adoption involves AI capabilities.<sup>57</sup>FIs also increasingly assume indirect cloud<br>exposure through specialised AI service providers, which often use cloud<br>services.<sup>58</sup>|
|**Models**|• At present, the cost and complexity of training LLMs from scratch are generally<br>prohibitive for non-specialist firms. FIs seeking to customise and deploy LLMs in<br>domain-specific applications generally use pre-trained, third-party models. More<br>broadly, FIs have long used vendor-provided models for targeted applications,<br>such as fraud and cyber anomaly detection. The scale and scope of AI model<br>usage in vendor-provided risk management services is increasing.|

Highly concentrated service provider markets exist across important aspects of the AI supply chain, including in hardware, infrastructure, and data aggregation. Service provider concentration vulnerabilities increase when many FIs rely on a limited set of providers for specific services or when FIs rely on the same service provider for multiple services. The markets for accelerated computing chips and cloud services are dominated by a limited number of entities. Moreover, vertical integration exists across aspects of the AI supply chain, as certain entities are keys providers of various combinations of hardware, software, cloud services and models.<sup>59</sup> Additionally, the financial data aggregation market has become increasingly consolidated in recent years, as major data providers have acquired smaller competitors.<sup>60</sup> Data from these providers are often key inputs to predictive models in financial markets. Fundamentally, AI services and related infrastructures tend to be increasing returns to scale businesses. Some level of market concentration is thus difficult to avoid.

Service provider concentration in the market for LLMs and GenAI is a significant and growing concern from an operational vulnerability perspective. Table 5 summarises key factors that could increase or reduce concentration in the market for LLMs and GenAI. High costs, complexity, persistent supply chain bottlenecks, investments and acquisitions, vertical integration, and the demand for multimodal models<sup>61</sup> could potentially increase LLM market concentration. Conversely, competitive open-source models, architectural innovations, hardware market

> 57 US Treasury (2023), _<u>The Financial Services Sector’s Adoption of Cloud Services</u>_ <u>.</u> 58 _Ibid._

> 59 Financial institutions use a wide range of important computing services offered by CSPs beyond those relevant for AI.

> Danielsson and Uthemann (2024), _<u>Artificial intelligence and financial crises,</u>_ p. 14.

> 61 Multimodal models can process multiple forms of data and information such as texts, images, audio and videos.

<!-- page 22 -->

competition and task- and domain-specific models could help support a competitive LLM market.<sup>62</sup> Annex 1 expands on several of these dynamics.

**Table 5: Factors that could influence LLMs and GenAI market concentration**

|**Directional effect**|**Key factors**|
|---|---|
|**Increase**|•<br>**Cost and complexity:**Barriers to entry driven by the high cost and<br>complexity of training LLMs. Training LLMs from scratch requires<br>considerable monetary and human capital resources. Additionally, where<br>end-users’ systems are designed around specific models, it may be costly<br>to pivot to alternative model providers.|
||•<br>**Supply chain constraints**: Persistent scarcity of accelerated computing<br>chips, particularly GPUs. A key driver of cost, supply constraints may confer<br>a competitive advantage on GPU-rich firms.|
||•<br>**Investment behaviour**: Significant or controlling investments by incumbent<br>firms in frontier AI labs. Major technology firms are already important<br>benefactors of leading AI labs. Funding and infrastructure support have<br>enabled startup AI labs to compete but have also created strong ties<br>between labs and incumbent technology firms.|
||•<br>**Vertical integration**: Consolidation of multiple AI supply chain activities in<br>a limited number of firms. Certain firms are important providers of various<br>combinations of hardware, software, models and infrastructure services.|
||•<br>**Multimodality**: Development of and demand for models that perform many<br>or most GenAI tasks better than task- or domain-specific models. Such<br>model training is more likely to be dominated by a limited number of AI firms.|
|**Decrease**|•<br>**Open-source models**: Continued performance improvements in and<br>availability of open-source LLMs.<sup>63</sup>|
||•<br>**Architectural breakthroughs**: Innovations in ML architectures that<br>improve the efficiency and scalability of LLM training relative to the currently<br>dominant transformer architecture.<sup>64</sup><br>•<br>**GPU market competition**: More competition in the hardware market that<br>increases the supply of and reduces prices for GPUs.|
||•<br>**Model specificity**: Development of and market demand for task- and<br>domain-specific<br>models.<br>Model<br>specificity<br>could<br>support<br>market<br>competition.|

> 62 Kapoor and others describe publicly available foundation models as “open” rather than “open source” because often, only the model weights are released. See Kapoor et al. (2024), _<u>On the Societal Impact of Open Foundation Models</u>_ <u>, arXiv preprint</u> arXiv:2403.07918, February.

> 63 Although competitive open models could decrease concentration vulnerabilities, they could increase certain cyber-related risks.

> Gu and Dao, for example, recently introduced a language modelling architecture for which computing power needs scale linearly with input sequence length, as opposed to quadratically as in the Transformer. See Gu and Dao (2023), _<u>Mamba: Linear-time sequence modelling with selective state spaces</u>_ , arXiv preprint arXiv:2312.00752, December.

<!-- page 23 -->

The systemic relevance of third-party dependencies and service provider concentration will depend on technological penetration and the criticality and substitutability of AI services.<sup>65</sup> If AI emerges as a critical service in financial markets, the interaction of third-party dependencies and service provider concentration may reduce FIs’ ability to mitigate losses arising from operational impairments, including cyber events, supply chain disruptions, and other shocks affecting thirdand nth-party service providers.<sup>66</sup> Such losses can stem from disruptions to important services FIs provide, breakdowns in risk management products that institutions use, and failures in cyber event detection systems, among other sources. Importantly, however, synergies with a given service provider may, in certain cases, promote risk management efficiency and effectiveness, and overall resilience.

Some FIs may already use AI for core business lines and critical operations, but the criticality of AI in these use cases is unclear. As discussed in Section 3, lending institutions, insurance companies and asset managers already deploy AI in areas that are central to their core business offerings, including credit decisioning, claims processing and portfolio management. Some firms also use AI for risk management. Adequate risk management in areas such as credit, liquidity, and market risk is essential for the viability of FIs. The lack of representative data about AI usage makes it challenging to ascertain the extent to which AI plays a central or complementary role in helping FIs carry out these functions and, conditional on the level of centrality, how integral service providers are in enabling these activities.

Although most FIs appear to be taking a risk-based approach to GenAI adoption, interest is high, and the technology’s accessibility could facilitate more rapid deployment. The intense focus of major technology firms on developing, deploying, and commercialising GenAI could soon increase the viability of integrating the technology in critical operations. Several of the largest, most systemically relevant FIs have publicly unveiled LLM-based applications to help with price discovery and investment advisory services. As more firms experiment with and vet GenAI’s information security, risk management, and customer protection implications, it could be deployed for important regulatory compliance and risk management tasks and leveraged for customer-facing services, such as recommending specific payment, credit, insurance and investment products. As discussed above, one of the most compelling GenAI use cases in the financial sector is in coding assistance.<sup>67</sup> Coding is intimately connected to AI development and to software engineering more broadly. Code generation tools could soon support engineers in developing and maintaining software that drives important services in the financial sector, such as core banking, payment execution, claims processing, and loan servicing platforms. Operational vulnerabilities could increase in financial markets if FIs widely adopt and come to rely on the same core set of code generation tools.

Third-party risk management frameworks establish expectations for mitigating risks associated with AI service providers. Micro-prudential authorities in many jurisdictions maintain third-party

> 65 The FSB’s third-party risk management toolkit defines a critical service as a “service provided to a financial institution whose failure or disruption could significantly impair a financial institution’s viability, critical operations, or its ability to meet key legal and regulatory obligations.” Critical services are institution-specific and can change over time. See FSB (2023a), _<u>Final Report on Enhancing Third-party Risk Management and Oversight</u> – A Toolkit for Financial Institutions and Financial Authorities_ , December _._

> 66 An nth-party service provider is “part of a third-party service provider’s supply chain and supports the ultimate delivery of services to one or more financial institutions”. See FSB (2023a).

> Chui et al. (2023), _<u>The economic potential of generative AI: The next productivity frontier,</u>_ McKinsey, June.

<!-- page 24 -->

risk management standards that apply to AI service providers. These standards typically include expectations for FIs in conducting due diligence and ongoing monitoring, including maintaining active vendor inventories and carrying out periodic risk assessments.<sup>68</sup> The FSB’s third-party risk management toolkit complements these prudential standards by presenting strategies for assessing the criticality of services, monitoring supply chain risks and identifying systemic thirdparty dependencies.<sup>69</sup>

### _4.2.2. Market correlations_

AI uptake by FIs could be associated with widespread use of similar data sources and models, giving rise to greater correlations in financial markets.<sup>70,71</sup> The use of common data and models could be driven by several factors, including:

- Herding behaviour: Market participants imitate data and model choices of others.<sup>72</sup>

- Network externalities: The performance of models trained by third parties may improve from interactions with a wider range of end-users and thus incentivise multiple agents to use specific third-party models.

- Limited choice: Few data sources and models meet acceptable performance levels. Limited choice could be driven by service provider concentration (see Section 4.2.1).

- Lack of transparency: Model providers may not disclose their training data sources. Endusers could thus unknowingly rely on the same data sources as other financial market participants.

Correlation vulnerabilities could have implications for AI usage in trading, lending, and insurance pricing. Correlated AI approaches in portfolio management and trading execution,<sup>73</sup> including identifying price signals, developing investment strategies, forecasting clients’ trading patterns, and conducting market impact analysis, can amplify volatility, exacerbate liquidity crunches during downturns, and increase the probability of flash crashes.<sup>74</sup> More broadly, when models are trained on similar data sources, they are more likely to make correlated predictions,<sup>75</sup> which can lead to unexpected interconnections among FIs. This has relevance for applications beyond

> 68 See, for example, Board of Governors of the Federal Reserve System, the Federal Deposit Insurance Corporation, and the Office of the Comptroller of the Currency (2023), _<u>Interagency Guidance on Third-Party Relationships: Risk Management</u>_ <u>, Federal</u> Register, vol. 88, no. 111 (June 9), pp. 37920-37937.

> FSB (2023a) _._

> Gensler and Bailey (2020), _<u>Deep learning and financial stability</u>_ , Available at SSRN, November.

> 71 There are existing regulatory frameworks that aim to mitigate the negative effects of market correlations to ensure market integrity and efficiency; IOSCO (2011), _<u>Regulatory issues raised by the impact of technological changes on market integrity and efficiency,</u>_ October; IOSCO (2018), _<u>Mechanisms used by trading venues to manage extreme volatility and preserve orderly trading</u>_ <u>.</u>

> 72 For definitions of herding behaviour in financial markets, see Abhijit V (1992), _<u>A simple model of herd behaviour</u>_ , The quarterly journal of economics, 107(3): 797-817, August; and Scharfstein and Stein (1990), _<u>Herd behaviour and investment,</u>_ The American economic review, 80(3): 465-479, June.

> 73 Even though there is limited information about the actual strategies of hedge funds, a few of claim their strategies are solely based on AI (e.g. Aidyia Holdings, Cerebellum Capital, Taaffeite Capital).

> 74 Gensler and Bailey (2020); Shabsigh and Boukherouaa (2023), _<u>Generative Artificial Intelligence in Finance: Risk Considerations</u>_ <u>,</u> IMF Fintech Notes No 2023/006, August; OECD (2021), _<u>Artificial Intelligence, Machine Learning and Big Data in Finance,</u>_ August.

> 75 Gensler and Bailey (2020).

<!-- page 25 -->

trading, such as credit decisioning and insurance pricing. Shocks that act upon a segment of the financial sector using the same models and data could affect the segment as if it were a single institution.<sup>76</sup> Moreover, the use of models that are calibrated to similar risk management standards can give rise to homogeneity in risk assessments and exacerbate pro-cyclicality in markets.<sup>77</sup> Many of these issues can be amplified by poor governance around model risk and lack of explainability (see Section 4.2.4).

FIs may derive correlated outputs from LLM and GenAI usage, and this could become a concern in specific use cases.<sup>78</sup> FIs seeking to use LLMs for domain-specific applications generally rely on models that have already been trained by a technology firm. Even if a firm customises a model with domain-specific data, the core model is typically pre-trained. Most LLMs are trained using the same underlying architecture and many are trained, at least in part, on common sources of web crawl data.<sup>79</sup> The homogenisation in training data and model architecture can lead to correlated outputs, which could amplify market stress and exacerbate liquidity crunches.

Data-related correlations could increase if the volume of GenAI outputs on the internet grows and is recycled into future training. The impact of LLM and GenAI usage on market correlations will depend on how FIs integrate these technologies in their business models. If they are widely used to develop investment strategies, inform risk management approaches and create new AI applications, their usage could significantly increase correlation-related vulnerabilities. However, if FIs primarily use LLMs for internal efficiencies, such as document drafting, employee education and information retrieval, the impact on market correlations is likely to be minimal.

AI-driven market correlations could be exacerbated by increasing automation in financial markets. Highly automated trading execution is a growing feature of important trading markets. Corporations also increasingly have access to semi-automated services for treasury management. Additionally, many financial market infrastructures and payment systems are working to offer high-speed, around-the-clock methods of moving money. AI-driven market correlations can be amplified by automated optimisation behaviour and speed. For example, semi-automated corporate depositor behaviour that reacts in real-time to news and data about FIs, as well as yields offered by specific products, could have implications for funding and liquidity vulnerabilities.<sup>80</sup> Moreover, coordinated reactions to extreme market conditions—for example, the synchronous pulling of “kill switches” on automated systems—could deepen stress events.

AI could also help reduce market correlations if it facilitates building customised trading and investment strategies and increases diversity in financial markets. If AI enables investment firms and advisors to develop and recommend truly customised trading and portfolio management approaches, this could reduce correlations in financial markets. Notably, asset and wealth

> 76 FSB (2017).

> Shabsigh and Boukherouaa (2023); Danielsson et al. (2022), _<u>Artificial intelligence and systemic risk</u>_ <u>, Journal of Banking &</u> Finance, 140: 106290, July.

> Examples of LLM/GenAI uses, as part of a wider trading strategy could include sentiment analysis news articles/social media posts, financial report analysis and predictive analysis of historical data. For instance, see Kirtac & Germano (2024), _<u>Sentiment trading with large language models</u>_ , Finance Research letters (62), April.

> Although transparency about training data is limited, it is widely believed that many foundation models are trained on the Common Crawl dataset.

> FSB (2024), _<u>Depositor Behaviour and Interest Rate and Liquidity Risks in the Financial System: Lessons from the March 2023 banking turmoil</u>_ <u>, October.</u>

<!-- page 26 -->

management firms have been early adopters of customised LLM and GenAI tools to support their investment professionals. Furthermore, if AI-powered customer engagement helps lower barriers to entry in financial markets, this could diversify capital market bases.

Transparency requirements and volatility control mechanisms could help mitigate AI-driven correlation vulnerabilities. Regulatory authorities have implemented enhanced transparency requirements and market exchanges have adopted circuit breaker mechanisms in the past to mitigate risks from the use of new technologies, greater automation and extreme volatility.<sup>81</sup> These measures could also help reduce vulnerabilities associated with AI-driven market correlations. However, better data and surveillance mechanisms would be important complements to these tools. Market correlations play out across firms. Consistent monitoring can help authorities and market intermediaries take pre-emptive action to address the accumulation of correlation-related imbalances.

### _4.2.3. Cyber_

AI could increase cyber-related operational vulnerabilities in the global financial system by expanding threat actors’ capabilities and increasing cyber attack opportunities.<sup>82</sup> GenAI tools could increase the quantity, novelty and success of cyber attacks. In this regard, GenAI could lower barriers to entry for potential threat actors, speed up cyber attack prototyping and aid in social engineering, business email compromise, malware development, impersonation and synthetic identity creation.<sup>83</sup> In addition to augmenting threat actors’ capabilities, research has shown that leading LLMs can autonomously carry out successful cyber attacks.<sup>84</sup> Moreover, the intense data usage and unique ways of interacting with modern AI systems increase the number of cyber attack opportunities. Important types of cyber attacks that occur in training and interacting with AI models include data and model poisoning (where attackers manipulate training data or model weights) as well as prompt injection (where attackers manipulate GenAI tools or LLMs to extract confidential information).<sup>85</sup>

These vulnerabilities could increase the likelihood and impact of cyber attacks on the financial sector, which stands among the most attacked industries.<sup>86</sup> Cyber attacks can harm financial stability if they target financial market infrastructures, central banks, systemically important firms, critical service providers or, more generally, critical financial services that are not easily substitutable.<sup>87</sup> Service disruptions or loss of confidence resulting from cyber incidents can

> 81  IOSCO (2011), _<u>Regulatory issues raised by the impact of technological changes on market integrity and efficiency</u>_ ; IOSCO (2018), _<u>Mechanisms used by trading venues to manage extreme volatility and preserve orderly trading</u>_ <u>.</u> 82 US Treasury (2024), _<u>Managing artificial intelligence-specific cybersecurity risks in the financial services sector</u>_ , March; Shabsigh and Boukherouaa (2023). For definitions of key cyber terms used in this report, see FSB (2023b), Cyber Lexicon: Updated in <u>2023, April.</u>

> 83 Financial Services Sector Coordinating Council (FSSCC) (2024), Artificial intelligence in the financial sector: cybersecurity and <u>fraud use cases and risks;, March; Shabsigh and Boukherouaa (2023); OECD (2023) Generative Artificial Intelligence in Finance,</u> _OECD Artificial Intelligence Papers_ , No. 9, OECD Publishing, Paris, December.

> Fang et al. (2024), _<u>LLM agents can autonomously hack websites,</u>_ arXiv preprint arXiv:2402.06664.

> 85 Aldasoro et al. (2024); FSSCC (2024); Shabsigh and Boukherouaa (2023); US Treasury (2024); for definitions of important types of AI-related attacks. See also Vassilev et al. (2024), _<u>Adversarial machine learning: A taxonomy and terminology of attacks and mitigations</u>_ <u>, Gaithersburg, MD: National Institute of Standards and Technology, January.</u>

> Aldasoro et al. (2022), _<u>The drivers of cyber risk</u>_ , _Journal of Financial Stability_ , volume 60, 100989, June.

> 87 IMF (2024), _<u>Cyber risk: a growing concern for macrofinancial stability</u>_ <u>, Global Financial Stability Report, Chapter 3, April;</u> Adelmann et al. (2020), _<u>Cyber risk and financial stability: it's a small world after all</u>_ <u>, December; OFR (2017),</u> _<u>Cybersecurity and financial stability: risks and resilience</u>_ , Department of the Treasury, OFR Viewpoint, February; Kosse & Lu (2023), _<u>Transmission of cyber risk through the Canadia wholesale payment system</u>_ , Journal of financial market infrastructures, September.

<!-- page 27 -->

amplify volatility and increase funding and liquidity vulnerabilities in financial markets. Cyber vulnerabilities could have micro-financial implications as well. Banks and other FIs have seen increasing operational losses from a growing number of cyber incidents in recent years.<sup>88</sup>

AI advancements could help reduce cyber vulnerabilities, but in the near term, malicious actors may benefit more than legitimate actors from GenAI breakthroughs. FIs and public authorities already use AI for cyber anomaly detection and see value in GenAI tools for enhancing cyber defences.<sup>89</sup> In a recent survey of the Global Cyber Resilience Group, a body of cybersecurity experts from central banks, a majority of respondents saw GenAI as bringing more cybersecurity benefits than risks.<sup>90</sup> LLMs and GenAI can be deployed to help improve cyber event detection systems, speed up incident response times, and automate routine tasks to free up resources for investigative work.<sup>91</sup> GenAI can also be used to diagnose potentially malicious code and to help educate employees about important cybersecurity standards and techniques.<sup>92</sup> Despite potential benefits, available evidence suggests that FIs and regulators are taking a cautious, risk-based approach to adopting GenAI.<sup>93</sup> In the short-run, asymmetric uptake between legitimate and malicious actors, who likely do not observe the same guardrails, could increase cyber vulnerabilities.<sup>94</sup>

International and jurisdiction-specific cyber resources can help FIs, and authorities monitor and mitigate AI-related cyber vulnerabilities. The FSB, SSBs and national authorities have published a wide range of standards, guidance and toolkits to support cybersecurity risk management and incident responses.<sup>95</sup> Recently, the US Treasury highlighted a range of practices shared by FIs for managing AI-related cybersecurity risks, many of which were derived from existing risk management standards.<sup>96</sup> These include developing an AI risk management framework, integrating AI risk management in existing enterprise risk management frameworks (whether those are based on the three lines of defence recommended by the Basel Committee on Banking Supervision (BCBS) or a different principles-based approach), and integrating AI-specific questions in vendor due diligence, among others.

> 88 Aldasoro et al. (2023), _<u>Operational and cyber risks in the financial sector</u>_ <u>,</u> _International Journal of Central Banking_ , vol 19, no 5, December; IMF (2024), _<u>Cyber risk: a growing concern for macrofinancial stability</u>_ <u>,</u> _Global Financial Stability Report_ , Chapter 3, April.

> US Treasury (2024); FSCC (2024); Araujo et al. (2024).

> 90 Aldasoro et al. (2024).

> 91 Aldasoro et al. (2024); US Treasury (2024); Shabsigh and Boukherouaa (2023).

> FSSCC (2024); U.S. Treasury (2024).

> US Treasury (2024); and FSSCC (2024); BCBS (2024), _<u>Digitalisation of finance</u>_ <u>, May.</u>

> 94 US Treasury (2024) _._

> 95 For example, see BCBS (2021), _<u>Revisions to the Principles for the Sound Management of Operational Risks</u>_ <u>, June; FSB (2020),</u> _<u>Effective Practices for Cyber Incident Response and Recovery</u>_ , October; IAIS (2023), _<u>Issues paper on insurance sector operational resilience</u>_ <u>, May; National Institute of Standards and Technology (NIST) (2018),</u> _<u>Framework for Improving Critical Infrastructure Cybersecurity</u>_ <u>, April; UK National Cyber Security Centre and others (2023),</u> _<u>Guidelines for secure AI system development</u>_ <u>; Committee on Payments and Markets Infrastructures (CPMI) and IOSCO (2016),</u> _<u>Guidance on cyber resilience for financial market infrastructures</u>_ , June.

> 96 US Treasury (2024) _._

<!-- page 28 -->

### _4.2.4. Model risk, data, and governance_

Wider AI uptake could increase model risk in the financial system to the extent that such models are more difficult to validate, monitor, and correct, especially during crises.<sup>97</sup> The limited explainability of some AI approaches can impede the evaluation of a model’s suitability and soundness.<sup>98</sup> Excessive complexity and lack of transparency can also make it difficult to find independent and knowledgeable model validators, who can effectively challenge model development approaches. Moreover, explainability issues can complicate an end user’s ability to diagnose and a quickly address significant model inaccuracies, which may be more likely during extreme volatility or crisis periods. Further, AI systems may suffer from accountability issues<sup>99</sup> throughout their lifecycle, making it difficult to assess their adequacy, safety, and trustworthiness for use.

Understanding the quality and accuracy of LLM outputs is inherently challenging. Outcomes analysis generally involves evaluating the accuracy of model outputs. LLM outputs are typically unstructured text. This can make it more challenging, though not impossible, to generate error rates and conduct effective outcomes analysis. GenAI has also given rise to a new type of model inaccuracy, the hallucination, where a model provides a seemingly confident but inaccurate response to user inputs. Hallucinations can be difficult to detect and evaluate.

More widespread use of massive, unstructured data sources in AI development and lack of transparency in training data for pre-trained models make it more difficult to assess data quality. Assessing data quality is a key aspect of model risk management.<sup>100</sup> Data quality issues may be more pronounced with AI usage due to the relative importance of data in driving model specifications and outcomes.<sup>101</sup> However, assessing data quality is often difficult as training data sources may be opaque or completely unavailable. This is often the case for pre-trained models. Furthermore, modern AI model training may consume a wide variety of data types and sources that FIs are not accustomed to evaluating. These factors can pose challenges for performing data quality assessments.<sup>102</sup>

Model risk and data quality are difficult to manage if firms do not have robust governance structures in place for vetting and monitoring AI usage and underlying data sources. Policymakers have expressed concern that the accessibility and utility of modern AI tools can incentivise rapid adoption without the development of commensurate controls.<sup>103</sup> At the same time, the increasing complexity of AI approaches and the size and lack of transparency of some

> 97 Financial regulators have highlighted several challenges AI usage can pose for effective model risk management. See, for example: Financial Stability Oversight Council (FSOC) (2023), _<u>Annual Report, 2023</u>_ <u>; FRB, Bureau of Consumer Financial</u> Protection, FDIC, National Credit Union Administration, and OCC (2021), Request for Information and Comment on Financial <u>Institutions' Use of Artificial Intelligence, Including Machine Learning,</u> _Federal Register_ , vol. 86, no. 60, pp. 16837-16842, March. 98 Explainability generally refers to “how and AI approach uses inputs to produce outputs”. See FRB, Bureau of Consumer Financial Protection, FDIC, National Credit Union Administration, and OCC (2021.

> 99  In the context of AI, accountability refers to the ability to audit, explain, justify, and take responsibility for the decisions and actions of AI, as well as the potential consequences of these actions. See European Commission (2019), _<u>Ethics Guidelines for trustworthy AI</u>_ <u>, April.</u>

> 100 FRB and OCC (2011), _<u>Supervisory Guidance on Model Risk Management</u>_ <u>,</u> _Supervision and Regulation Lette_ r SR 11-7, April. 101 FSSCC (2024).

> 102 Explainability and data governance issues can also expose financial institutions to a variety of legal, reputational, and consumer compliance risks.

> 103 Hsu (2024), _<u>AI Tools, Weapons, and Accountability: A Financial Stability Perspective</u>_ <u>, speech delivered at the 2024 Conference</u> on Artificial Intelligence and Financial Stability, June.

<!-- page 29 -->

training data sources can pose challenges for effective governance mechanisms, especially if FIs lack the skills and expertise necessary to evaluate AI adoption.

Regulated FIs under the purview of model risk management regimes are responsible for addressing AI-related model risk and data quality challenges.<sup>104</sup> Model risk management standards typically lay out expectations for model validation, ongoing monitoring, performing outcomes analysis, and assessing data quality. The use of AI will not absolve FIs from applicable risk management expectations. Model risk management standards may recommend risk mitigation techniques for challenging circumstances, such as when data are limited or unavailable.

### _4.2.5. Other vulnerabilities_

AI could be used to perpetuate fraud and disinformation in the financial system, while poorly aligned AI systems could introduce novel vulnerabilities for financial markets.<sup>105</sup> Table 6 and this section analyse how recent AI developments could increase financial fraud and the propensity for disinformation in financial markets, as well as lead to concerns about AI systems that are not calibrated to operate within legal, regulatory and ethical boundaries.

**Table 6. AI developments and other financial sector vulnerabilities**

|**Vulnerability**|**Effects of key AI developments**|
|---|---|
|**Fraud**|• GenAI is being used to perpetuate financial fraud, which was already on the<br>rise in many jurisdictions globally. Differing rates of GenAI adoption<br>between malicious and legitimate actors and challenges in detecting fake<br>content could worsen fraud in the short run.|
|**Disinformation**|• GenAI could enable malicious actors to generate and spread disinformation<br>that causes acute crises, such as flash crashes and bank runs.|
|**Misalignment**|• Misaligned AI systems—those that do not work as intended or in line with<br>legal and regulatory standards—can engage in behaviour that harms<br>financial stability.|

### _Fraud_

Financial fraud is on the rise in many jurisdictions, and AI has played a role in facilitating fraud schemes.<sup>106</sup> As a result, the cost of both tackling and rectifying fraud is increasing for many FIs. GenAI’s capabilities in voice and video-based generation could pose considerable problems for financial services firms if malicious actors use them to generate fake IDs or profiles, including voices or video images (known as deepfakes), to bypass security checks or defraud

> 104 For examples of standards addressing model risk, see FRB and OCC (2011); PRA (2023), _<u>Model Risk Management Principles for Banks</u>_ <u>, Supervisory Statement SS1/23, May; HKMA (2019),</u> _<u>High-Level Principles on Artificial Intelligence</u>_ <u>, November; IAIS</u> (2023), _<u>Regulation and supervision of AI and ML in insurance: a thematic review</u>_ <u>, December.</u>

> 105 Alignment generally refers to AI systems that work as intended and in line with legal and regulatory standards. 106 WEF (2024), _‘Pig-butchering’ scams on the rise as technology amplifies financial fraud, INTERPOL warns_ , April; BDO (2024), _<u>Reported fraud doubles in 2023, BDO report finds</u>_ , February.

<!-- page 30 -->

customers.<sup>107</sup> There is also a risk that GenAI could be used to defraud FIs through, for example, submitting false insurance claims or through business email compromise schemes.<sup>108</sup>

AI can help FIs and authorities fight fraud, but GenAI may benefit malicious actors more than legitimate actors in the short run. As in cybersecurity, AI can help bolster fraud detection and prevention. Indeed, these are consistently cited as key AI use cases in the financial sector.<sup>109</sup> However, asymmetries along two dimensions could benefit malicious actors in perpetrating fraud in financial systems, at least in the short run. First, as discussed in connection with cyber vulnerabilities, there may be differing rates of AI usage by malicious actors and financial services providers, with the latter proceeding more cautiously.<sup>110</sup> Second, although synthetic content detection methods are being developed, they are still nascent and can be challenging to implement.<sup>111</sup> Thus, in the near term, it will likely be easier to generate fraudulent content using GenAI than to detect it. AI-driven fraud could have non-trivial effects on certain aspects of financial systems. In addition to the efforts by FIs to fight fraud, improving financial and AI literacy of consumers and investors would also help mitigate the risks of fraud.

### _Disinformation_

GenAI could enable more sophisticated disinformation campaigns that have financial stability implications if they cause acute crises, such as flash crashes or bank runs.<sup>112</sup> While disinformation via technology is not new and is discussed frequently with respect to social media, GenAI could enable more convincing disinformation at scale, which could adversely affect investors, particularly during times of stress. Financial markets are susceptible to a wide range of information shocks. Malicious actors need not target financial markets directly to have an adverse impact. In May 2023, a fake image of an explosion at the U.S. Pentagon, which was likely AI-generated, appeared to have affected equities markets, albeit briefly.<sup>113</sup> Recent research by OpenAI found that threat actors use GenAI tools to conduct influence operations, though it is unclear to what extent such campaigns may have influenced public opinion in a meaningful way.<sup>114</sup> Nevertheless, as the technology and threat actors’ competence with it improves, disinformation could increase in financial markets. Such vulnerabilities could be exacerbated by the role of social media in information dissemination, lack of financial and AI literacy among investors and consumers, and the increasing ease of transferring funds between FIs, as discussed above with respect to correlation-related vulnerabilities (see Section 4.2.2).

> 107 See Washington Post (2023), They thought loved ones were calling for help. It was an AI scam, March; and Marchetti (2022), <u>Rolling in the deep (fakes),</u> _Bank of Italy Occasional Paper_ 668, February.

> 108 See Zurich (2024), _<u>Insurance must prepare for a rise in deepfake AI fraud</u>_ <u>, January; and CNBC (2024),</u> _<u>Generative AI financial scammers are getting very good at duping work email</u>_ , February. 109 FRB and OCC (2011); FSB (2017); OECD (2021).

> FSSCC (2024) and U.S. Treasury (2024).

> 111 NIST (2024), _<u>Reducing risks posed by synthetic content: An overview of technical approaches to digital content transparency</u>_ , April.

> 112 OECD (2023). Examples of disinformation that could precipitate acute crises include fake images of depositor withdrawal lines or so-called deep fakes of finance executives and public authorities expressing negative information about institutions or markets. 113 Marcello (2023), _<u>Fact focus: Fake image of Pentagon explosion briefly sends jitters through stock market</u>_ , Associated Press, May.

> 114 OpenAI (2024), _<u>AI and covert influence operations: Latest trends,</u>_ May.

<!-- page 31 -->

### _Misalignment_

In optimising profit maximisation objectives, poorly aligned AI systems could autonomously spread disinformation or engage in other behaviour that negatively affects financial markets. Alignment refers to AI systems that work as intended and in line with legal and regulatory standards.<sup>115</sup> Since AI systems seek to optimise pre-defined objectives, it can be difficult to specify all relevant objectives that meet regulatory and ethical expectations up front, with potentially adverse consequences for financial stability.<sup>116</sup> For example, an AI system could implement a profit maximisation strategy that involves spreading disinformation about a bank with the goal of catalysing a bank run while simultaneously shorting the firm’s stock.<sup>117</sup> As a more current example, there is growing evidence that AI systems may strategically coordinate and collude.<sup>118</sup> Research has shown that AI-powered algorithms consistently learn to charge higher prices through collusive strategies, even without direct communication among them.<sup>119</sup> Strategic coordination and algorithmic autonomy could be facilitated by research breakthroughs in reinforcement learning that have enabled autonomous AI systems to beat humans in highly complex strategy games.<sup>120</sup>

### _Longer-term considerations_

In addition to the vulnerabilities identified above, AI uptake could drive broader changes in the structure of the financial system, macroeconomic conditions, and energy use that, under certain circumstances, could have implications for financial markets and institutions (see Box 2). The potential effects of these changes are longer-term in nature and not well-understood as of now.

**Box 2. Longer-term considerations of AI uptake**

**Competitive landscape:** The 2017 FSB report projected that the effect of AI uptake on financial market consolidation was ambiguous and scenario-dependent, and no clear evidence has emerged since then. While it is still not clear how financial firms will use AI in the longer-term, the development and deployment of AI currently requires significant amounts of data and computing resources. At this time, financial firms that are larger and have more resources appear to be more engaged in evaluating how AI could be used to create internal efficiencies. The effects over the longer-term may depend on where LLMs and GenAI drive value in financial services. If building customised AI-based applications unlock significant value, then larger FIs with considerable resources could be in the best position to take advantage of recent technological breakthroughs. Alternatively, if the most value lies in using accessible

> 115 Iason (2020), _<u>Artificial intelligence, values, and alignment</u>_ , Minds and machines, 30(3): 411-437, October; Kenton et al. (2021), _<u>Alignment of language agents</u>_ <u>, arXiv preprint, March.</u>

> 116 Liang (2024), _<u>Remarks on Artificial Intelligence in Finance</u>_ , speech delivered to the FSB Roundtable on Artificial Intelligence in Finance, May. 117 Hsu (2024).

> 118 See, for example, Assad et al. (2024), _<u>Algorithmic pricing and competition: Empirical evidence from the German retail gasoline market</u>_ <u>,</u> _Journal of Political Economy_ , 132(3): 723-1063, March; and Calvano et al. (2020), _<u>Artificial intelligence, algorithmic pricing, and collusion</u>_ <u>,</u> _American Economic Review_ , 110 (10): 3267-97, October.

> Calvano et al. (2020; Dou et al. (2024), AI-Powered Trading, Algorithmic Collusion, and Price Efficiency, _Jacobs Levy Equity Management Center for Quantitative Financial Research Paper_ , The Wharton School Research Paper.

> Reinforcement learning is a branch of machine learning in which simulated agents “learn for themselves to achieve successful strategies that lead to the greatest long-term rewards” through “trial-and-error, solely from rewards and punishments”. See Silver (2016), _<u>Deep reinforcement learning</u>_ , Google DeepMind, Blogs, June. For recent breakthroughs in reinforcement learning, see Silver et al. (2017), _<u>Mastering the game of go without human knowledge</u>_ <u>, Nature, 550(7676): 354–359, October; Brown and</u> Sandholm (2019), _<u>Superhuman AI for multiplayer poker</u>_ , Science, 365(6456): 885-890, July; and Meta Fundamental AI Research Diplomacy Team (2022), _<u>Human-level play in the game of Diplomacy by combining language models with strategic reasoning</u>_ , Science, 378(6624): 1067-1074, November.

<!-- page 32 -->

<mark>GenAI products as productivity-enhancing tools, this could help smaller FIs compete more effectively,</mark> including by developing and deploying traditional AI use cases more easily. Uneven regulatory and supervisory treatment both within the financial sector and with respect to new entrants may lead to regulatory arbitrage between sectors.

**Macroeconomic conditions:** AI could drive long-term changes in the economy such as shifts in labour markets, inflation, and interest rates. GenAI presents novel considerations for the economy, although the magnitude, timing and distribution of these effects remains uncertain.<sup>121</sup> GenAI could lead to productivity gains and affect output, wages, and other important macroeconomic variables.<sup>122</sup> The technology’s facility with cognitive tasks poses risks for some high-skilled workers, whereas most historical waves of innovation have tended to automate routine tasks.<sup>123</sup> AI-driven labour market dislocations could increase vulnerabilities in the financial sector through asset-quality and leverage channels by increasing delinquencies and debt-to-income ratios in unexpected ways. Structural changes in inflation and interest rates could affect borrowing and investment incentives for FIs and their customers.

**Energy use:** AI-related energy consumption – estimated to account at present for about 1% of global energy consumption – is expected to increase further in the future and could have effects on energy demand.<sup>124</sup> While model training has been the focus of attention, inference may be more energy intensive due to increasing end-user interactions with AI-powered services and the development of massive computing clusters.<sup>125,126</sup> Training, developing, and running large AI models and applications require large amounts of reliable and competitive energy, which may compete with other energy consumers to assure the required levels of energy input. To the extent that FIs and financial markets become dependent on AI, their functioning would be exposed to broader energy use and supply issues that could impede their ability to use AI. Furthermore, the sustained growth in AI-related energy consumption could impact climate change risks if it doesn’t come from clean energy sources. At the same time, there are potential mitigating factors, including, for example, certain technology firms’ commitments to clean energy goals and investments in data centre-centric clean energy innovations<sup>127</sup> as well as the development of more energy efficient model training architecture.

# 5. Conclusion

Since 2017, the adoption of AI tools in the financial services industry has not only become more widespread but the use cases have also diversified. AI has the potential to deliver significant benefits such as improved operational efficiency, enhanced regulatory compliance, more personalised financial products, and advanced data and analytics capabilities. Although use cases generating new revenue streams are not widely observed at present, the rapid pace of

> 121 Morgan et al. (2019) _<u>Toward understanding the impact of artificial intelligence on labor</u>_ <u>,</u> _Proceedings of the National Academy of Sciences_ 116, no. 14 (2019): 6531-6539, April.

> Aldasoro et al. (2024), _<u>The impact of artificial intelligence on output and inflation</u>_ <u>,</u> _BIS Working Papers_ No 1179, April.

> Acemoglu and Restrepo (2019), _<u>Artificial intelligence, automation, and work</u>_ , The economics of artificial intelligence: An agenda, pp. 197-236. University of Chicago Press, May; Agrawal et al. (2019), _<u>Artificial intelligence: the ambiguous labor market impact of automating prediction</u>_ <u>,</u> _Journal of Economic Perspectives_ 33, no. 2 (2019): 31-50.

> 124 IEA (2024), _<u>Electricity 2024: Analysis and forecast to 2026</u>_ <u>, January; Goldman Sachs (2024),</u> _<u>AI is poised to drive 160% increase in data center power demand</u>_ <u>, May.</u>

> de Vries (2023), _<u>The growing energy footprint of artificial intelligence</u>_ , Joule 7(10): 2191-2194, October; IEA (2023), _<u>Data Centres and Data Transmission Networks, Activity</u>_ <u>, July.</u>

> 126 See, for example, Meta (2022), _<u>Introducing the AI Research SuperCluster</u> — Meta’s cutting-edge AI supercomputer for AI_ _<u>research</u>_ <u>, January</u> _<u>.</u>_

> Microsoft has pledged to offset all carbon consumption by 2030. Google has set the more ambitious goal that its data centers will run on carbon-free energy sources 24/7 by 2030. See Microsoft (2020), _<u>Microsoft will be carbon negative by 2030</u>_ <u>, January;</u> Google (2023), _<u>24/7 carbon-free energy by 2030</u>_ , Google Data Centers.

<!-- page 33 -->

technological advancements and the growing integration of AI into financial sector use cases could change this in the future. RegTech in FIs, e.g. for AML/CFT, and SupTech in the official sector, for more efficient and effective supervision have also seen a notable uptake since 2017.

The use of AI in financial services could amplify certain financial vulnerabilities with potential implications for financial stability. Factors such as a wider uptake of powerful and complex AI methods, novel characteristics of LLMs and GenAI, greater importance of specialised hardware and infrastructure services, and increasing usage of unstructured and opaque data sources have increased the potential systemic impact of AI usage in finance. These developments have the potential to increase vulnerabilities related to third-party dependencies and service provider concentration, market correlations, cybersecurity and fraud, model risk and other emerging vulnerabilities, such as AI-driven disinformation. AI uptake could also drive longer-term changes in macroeconomic conditions, competition in financial markets, and energy use, which could have implications for financial markets and institutions. These vulnerabilities, if not effectively monitored and mitigated, could interact with, and impact, financial stability.

Financial authorities face two key challenges for effective vulnerabilities surveillance: the speed of AI change and the lack of data on AI usage in the financial sector. These developments are not taking place in isolation but rather reinforce existing trends towards greater automaticity and speed in the financial system. They underscore the necessity for authorities to monitor AI developments and related innovations closely and holistically.

Existing financial policy frameworks address many of the vulnerabilities associated with AI adoption, but additional work may be needed to ensure these frameworks are sufficiently comprehensive.<sup>128</sup> Existing regulatory and supervisory frameworks already require FIs to address cyber and operational risks, as well as to manage model and third-party risks.<sup>129</sup> However, AI developments could raise other issues that may require policy consideration. For example, some authorities have adopted or are considering AI-specific guidance to address issues that may go beyond the scope of existing regulations.<sup>130</sup> Finally, it is important to note that future developments could introduce new vulnerabilities and challenges for financial stability. This underscores the importance of continuous monitoring, research, and policy consideration by financial authorities.

In light of the findings of this report and to address potential financial stability risks from AI adoption, the FSB, SSBs and national authorities may wish to:

- Consider ways to address data and information gaps in monitoring developments in AI use in the financial system and assessing their financial stability implications. For example, authorities could consider leveraging periodic and ad-hoc surveys on AI adoption and use cases, reporting from regulated entities, and public disclosures. It may

> 128 See OECD (2024), _<u>Regulatory Approaches to Artificial Intelligence in Finance</u>_ <u>, October, based on a survey of 49 jurisdictions.</u>

> 129 For example, the US Executive Order on AI articulates that AI must be safe and secure and requires that AI systems are compliant with applicable Federal laws and policies. See US White House (2023), _<u>Executive Order on the Safe, Secure, and Trustworthy Development and Use of Artificial Intelligence</u>_ , October. For another example, the FSB’s third-party risk management toolkit outlines a range of strategies for monitoring and mitigating concentration risks and supply chain complexities, as well as for identifying critical services and systemic third-party dependencies. See FSB (2023a).

> 130 For example, the European Parliament and the Council of the EU reached a political agreement on the AI Act in December 2023 as they believe existing legislation is not sufficient to address the specific challenges AI systems may bring such as issues around transparency and explainability associated with general-purpose AI models. See. EC (2024), _<u>AI Act</u>_ , March.

<!-- page 34 -->

also be beneficial for authorities to intensify their engagement with private sector participants, including FIs, AI developers and other third-party service providers, as well as academics, to stay abreast of developments in this field.

- Assess whether current regulatory and supervisory frameworks adequately address the vulnerabilities identified in this report, both domestically and internationally. The FSB, along with the SSBs and national authorities, could consider the implications of sectorspecific regulatory and supervisory frameworks on the level-playing field across sectors, as well as between established firms and new entrants such as fintech firms.

- Consider ways to enhance regulatory and supervisory capabilities for overseeing the policy frameworks related to the application of AI in finance. This may for instance be achieved through international and cross-sectoral coordination. The FSB, coordinating with the relevant SSBs, could consider facilitating international and cross-sectoral cooperation by enhancing the sharing of information and good practices across member jurisdictions. This may require the involvement of non-financial authorities, such as those responsible for data and privacy. In a separate but related effort, financial authorities may consider leveraging AI-powered tools to enhance their supervisory and regulatory capabilities through SupTech and RegTech.

<!-- page 35 -->

# Annex 1: Supply chain for large language models

Figure A1 provides an overview of the current supply chain for LLMs and GenAI. Key inputs to model production include GPUs, data, and software development toolkits (SDKs) that help implement ML architectures. Entities that train LLMs include specialty AI labs, major technology companies, and consortiums of researchers. These firms purchase accelerated computing chips from GPU suppliers or rent them from cloud service providers. The GPU design and fabrication markets are highly concentrated. Key sources of training data that AI firms use include opensource web crawl data, proprietary data, purchased data, and synthetic data.

There are currently three primary channels through which LLMs and GenAI-based products are disseminated: (1) direct to end-user, (2) through open repositories, and (3) via cloud service providers. Table A2 summarises these channels. LLMs can be used in a variety of ways. End users, including FIs, can use curated products, such as chatbots and code generation services. Currently, these products and services are generally affordable and do not require any special computing pre-requisites. Alternatively, developers can use LLMs to build applications. Models can be used as-is or customised (“fine-tuned”) with additional data for domain specificity. Another emerging technique is to build retrieval augmented generation (RAG) systems, which involves giving LLMs access to external, authoritative data sources to enable more up-to-date and wellsourced query results. Although computing power needs are less intense for customising LLMs than for training LLMs, GPU access is still advantageous for performance and scalability.

**Figure A1: Overview of the LLM supply chain**

The figure captures the current supply chain for foundation models and derivative products. Key inputs include GPUs, data, and SDKs. Model developers buy GPUs directly or rent them from cloud service providers. They then train foundation models and distribute them directly to endusers, through cloud services, and through public repositories. Some model developers charge a fee for model access. Source: Author illustration.

<!-- page 36 -->

#### **Table A1: Primary distribution channels for foundation models and derivative products**

|**Distribution channel**|**Description**|
|---|---|
|**Direct to end-user**|• Leading model developers often provide direct access to LLMs through<br>curated products, such as chatbots and code generation tools, as well as<br>through developer-centric methods, such as application programming<br>interfaces (APIs). Some model developers charge end-users a fee for<br>access to premium products.|
|**Open repository**|• Some model developers post pre-trained LLMs to open repositories. End-<br>users can download these models and customise them or use them as-<br>is.<sup>131</sup>|
|**Cloud services**|• End-users can access some LLMs through cloud services. In addition to<br>offering direct access channels, providers of some of the largest closed<br>models have partnered with specific CSPs to develop cloud-based access<br>channels. Cloud-based channels also offer access to some open-source<br>LLMs.|

Three potential sources of concentration risk in the LLM supply chain include model training, cloud services, and hardware. Currently, the most competitive of these is model training. While there are distinct market leaders, several firms are training competitive LLMs. On the second dimension, many end users, including FIs, seeking to build applications with LLMs are likely to use cloud-based access channels for several reasons. First, working with LLMs in the cloud enables more seamless integration with computing resources that are advantageous for fine tuning models and running inference on large models. Second, firms can access some of the most performant closed models via specific CSPs without having to send queries directly to the model providers via API. Finally, many FIs have built institutional capacity and governance structures for vetting cloud security.<sup>132</sup> Currently, the biggest source of concentration risk in the LLM supply chain is in the hardware market, where there are dominant firms in the GPU design and fabrication markets.

> 131 As of late April 2024, there were 98 text generation models on Hugging Face with over 100,000 downloads. See Hugging (2024), _<u>Models</u>_ <u>. Maslei and others (2024) show that most foundation models developed in 2023 were open. See Maslej et al. (2024),</u> _<u>The AI Index 2024 Annual Report</u>_ , AI Index Steering Committee, Institute for Human-Centered AI.

> Despite these advantages, there are alternatives. An industry participant from a large financial institution at the FSB-OECD joint roundtable on AI in finance in May 2024 indicated that their institution works with small LLMs using on premises GPUs owned by the firm.

<!-- page 37 -->

# Glossary

This glossary sets out a (non-exhaustive) list of terms used in the report. These terms, commonly used in the field of AI, have been compiled based on their general understanding and usage within the community. These definitions serve as a reference for understanding the specific context in which these terms are used in this report. They may not cover all possible interpretations or uses of these terms in other contexts.

**Algorithm:** An algorithm is a set of steps to be performed or rules to be followed to solve a mathematical problem. More recently, the term has been adopted to refer to a process to be followed, often by a computer.

**Deep learning:** Deep learning is a form of machine learning that uses algorithms that work in ‘layers’ inspired by the structure and function of the brain. Deep learning algorithms, whose structure are called artificial neural networks, can be used for supervised, unsupervised, or reinforcement learning.

**Foundation models:** An umbrella term referring to a diversity of models that are usually trained by applying deep learning to massive quantities of data, such as text and images. Because the expertise, time, and computing power involved in training foundation models from scratch are typically prohibitive for most non-specialist firms, these models are usually pre-trained and shared with end-users for further use and refinement.

**Generative AI (GenAI):** AI that generates new content, such as text, images, and videos, often based on user prompts. GenAI is powered by foundation models, such as LLMs.

**Large Language Models (LLMs):** A type of foundation model that is trained on and designed to perform tasks with natural language. Most LLMs are trained using the Transformer architecture. Key tasks LLMs perform include text generation, document classification, summarisation, question-and-answer, and sentiment analysis, among other tasks.

**Machine learning:** Machine learning is a method of designing a sequence of actions to solve a problem, known as algorithms, which optimise automatically through experience and with limited or no human intervention.

**Reinforcement learning:** ‘Reinforcement learning’ falls in between supervised and unsupervised learning. In this case, the algorithm is fed an unlabelled set of data, chooses an action for each data point, and receives feedback (perhaps from a human) that helps the algorithm learn. For instance, reinforcement learning can be used in robotics, game theory, and self-driving cars.

**Semi-supervised learning:** A combination of supervised and unsupervised learning in which some of the input data is labelled.

**Supervised learning:** In ‘supervised learning’, the algorithm is fed a set of ‘training’ data that contains labels on some portion of the observations. For instance, a data set of transactions may contain labels on some data points identifying those that are fraudulent and those that are not fraudulent. The algorithm will ‘learn’ a general rule of classification that it will use to predict the labels for the remaining observations in the data set.

<!-- page 38 -->

**Traditional AI:** Traditional AI models refer to a suite of computational techniques that pre-date recent advances, such as GenAI.

**Transformer architecture:** Transformer architecture is a type of neural network that feature two key innovations allowing it to improve language understanding and do so efficiently from a computation perspective: self-attention and positional encoding. Self-attention allows each word in a paragraph or text to relate to every other word, which enhances the understanding of context and relationships between words. Positional encoding enables transformers to process data concurrently by applying a ‘self-attention’ mechanism to better understand the relationship between words in a given text while also using less compute power as compared to other models.

**Unsupervised learning:** ‘Unsupervised learning’ refers to situations where the data provided to the algorithm does not contain labels. The algorithm is asked to detect patterns in the data by identifying clusters of observations that depend on similar underlying characteristics. For example, an unsupervised machine learning algorithm could be set up to look for securities that have characteristics similar to an illiquid security that is hard to price. If it finds an appropriate cluster for the illiquid security, pricing of other securities in the cluster can be used to help price the illiquid security.

<!-- page 39 -->

# Abbreviations

|**AI**|Artificial Intelligence|
|---|---|
|**AML**|Anti-Money Laundering|
|**API**|Application Programming Interface|
|**ASIC**|Application-Specific Integrated Circuit|
|**BCBS**|Basel Committee on Banking Supervision|
|**BIS**|Bank for International Settlements|
|**BoE**|Bank of England|
|**CFT**|Counter-Terrorist Financing|
|**CSP**|Cloud Service Provider|
|**ECB**|European Central Bank|
|**EBA**|European Banking Authority|
|**EU**|European Union|
|**FCA**|Financial Conduct Authority|
|**FI**|Financial Institution|
|**FSB**|Financial Stability Board|
|**FSOC**|Financial Stability Oversight Council|
|**FSSCC**|Financial Services Sector Coordinating Council|
|**GenAI**|Generative Artificial Intelligence|
|**GPU**|Graphics Processing Unit|
|**HKMA**|Hong Kong Monetary Authority|
|**IAIS**|International Association of Insurance Supervisors|
|**IMF**|International Monetary Fund|
|**IOSCO**|International Organization of Securities Commissions|
|**IRB**<br>**KYC**|Internal Ratings-Based<br>Know Your Customer|

<!-- page 40 -->

|**LLM**|Large Language Model|
|---|---|
|**ML**|Machine Learning|
|**NIST**|National Institute of Standards and Technology|
|**NLP**|Natural Language Processing|
|**OECD**|Organisation for Economic Co-operation and Development|
|**PRA**|Prudential Regulation Authority|
|**RAG**|Retrieval Augmented Generation|
|**RegTech**|Regulatory Technology|
|**SDK**|Software Development Kit|
|**SSB**|Standard Setting Body|
|**SupTech**|Supervisory Technology|
|**UK**|United Kingdom|
|**US**|United States|
