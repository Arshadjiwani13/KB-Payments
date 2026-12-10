---
document_id: g20-024
title: 'MAS — Information Paper: Cyber Risks Associated with Generative Artificial Intelligence (July 2024)'
group: G20
group_title: AI in Payments & Agentic Commerce
also_in:
- G18
- G10
source: Monetary Authority of Singapore
regulator: MAS
jurisdiction: SG
doc_type: report
tier: 1B
status: reference
effective_date: 2024-07
licence: public
source_url: https://www.mas.gov.sg/-/media/mas-media-library/regulation/circulars/trpd/cyber-risks-associated-with-generative-artificial-intelligence.pdf
format: pdf
page_count: 17
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 81c8630c2bd1ca68f760f3ad601d151b4056c19117a6b81e7a1f394e4a277198
converter: pymupdf4llm/2.0
tags:
- cyber
- g20
- mas
- report
- sg
---

# MAS — Information Paper: Cyber Risks Associated with Generative Artificial Intelligence (July 2024)

> **Publisher:** Monetary Authority of Singapore · **Jurisdiction:** SG · **Type:** report · **Tier:** 1B · **Status:** reference · **Date:** 2024-07  
> **Source:** <https://www.mas.gov.sg/-/media/mas-media-library/regulation/circulars/trpd/cyber-risks-associated-with-generative-artificial-intelligence.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 17 · **Original:** [g20-024-mas-information-paper-cyber-risks-associated-with-generative.pdf](../originals/g20-024-mas-information-paper-cyber-risks-associated-with-generative.pdf)  
> Deepfakes, AI-enabled phishing/social engineering, prompt injection and data leakage risks; mitigations for FIs incl. payment authentication

---

<!-- page 1 -->

Cyber Risks Associated with Generative Artificial Intelligence

<!-- page 2 -->

||**Contents**||
|---|---|---|
|**1.**|**Introduction**|**3**|
|**2.**|**GenAI-Enabled Threats**|**4**|
|2.1|Deepfakes and GenAI-Enabled Phishing|4|
|2.2|Malware Generation and Enhancement|6|
|**3.**|**Threats Targeting GenAI Deployment**|**9**|
|3.1|Data Leakage from GenAI Deployment|9|
|3.2|GenAI Model and Output Manipulation|12|
|**4.**|**Conclusion**|**15**|
|**Ap**|**pendix: Summary of Threats, Impact and Countermeasures**|**16**|

<!-- page 3 -->

# 1. Introduction

Since early 2023, Generative Artificial Intelligence (“GenAI”) technology (e.g. ChatGPT) has gained significant interest and attention globally. While traditional AI focuses on analysing data and recognising patterns to make predictions or classifications, GenAI goes a step further to create new data or media content that can come in various formats, including text, image, video or audio. This allows GenAI to perform tasks, such as answering questions, summarising reports, or generating codes based on user-provided data or questions.

GenAI technology brings about potential opportunities for financial institutions (“FIs”) to make their business processes more productive, efficient and convenient. Some of the possible use cases could be to automate data extraction, accelerate research, streamline operations, and enhance customer experiences. While there are many benefits to be reaped from the adoption of GenAI, FIs should also be mindful of the multifaceted risks and pitfalls that are associated with this development.

This paper aims to raise FIs’ awareness by providing an overview of key cyber and technology related threats arising from GenAI, the associated risk implications, and some of the mitigation measures that FIs could take to address the risks. Specifically, section 2 details how GenAI can be used by threat actors, in the form of deepfakes and GenAI-enabled phishing, as well as malware generation and enhancement. Section 3 covers the threats and risks on GenAI deployments, namely, unauthorised information disclosure and data leakage, as well as GenAI model and output manipulation. A summary of the identified threats and their countermeasures can be found in the Appendix.

<!-- page 4 -->

# 2. GenAI-Enabled Threats

## 2.1 Deepfakes and GenAI-Enabled Phishing

Deepfakes, which are AI-generated replicas of human video, image, or audio, can be used by threat actors to enhance the effectiveness of their social engineering when carrying out cyber attacks and financial scams. Security firms and agencies have identified numerous instances of deepfakes in the profile photos of fake personas.  Threat actors can also create fake replicas of people within the victim’s trusted circle, making the deception more believable by manipulating the inherent trust and familiarity.

Threat actors have also been observed to leverage GenAI models to facilitate more targeted phishing campaigns. Recently, ChatGPT introduced a feature, called GPTs<sup>1</sup> , that allows users to add custom instructions or upload additional documents for a more tailored experience. This feature can potentially be misused<sup>2</sup> by threat actors to commit malicious acts, such as crafting professional looking phishing emails that may appeal to the victim’s style of communication based on his/her public profile information.

### **Recent Incidents:**

- In February 2024, fraudsters reportedly used a combination of malware and deepfake technology to target banking customers in Vietnam and Thailand. The malware extracted videos and images of the victims, along with their banking credentials and identity related documents, from their mobile phones. The fraudsters then used these extracted videos and images to create deepfakes of the victims’ faces in their attempts to circumvent the facial biometric authentication of banks in Vietnam and Thailand.<sup>3</sup>

> 1 https://openai.com/blog/introducing-gpts

> 2 https://bbc.com/news/technology-67614065?at_medium=RSS&at_campaign=KARANGA

> 3 https://www.group-ib.com/blog/goldfactory-ios-trojan/

<!-- page 5 -->

- In January 2024, fraudsters used deepfake technology to target an employee, who worked in the finance department of a multi-national company in Hong Kong. Using publicly available video footages of the chief financial officer (“CFO”) and his colleagues, the fraudsters were able to create deepfake videos of them for use in a video conference to social engineer the employee. The employee was successfully tricked into paying out US$25 million to the fraudsters.<sup>4</sup>

- In August 2023, GenAI tools were used to create doctored images of victims for loan scams targeting FIs and moneylenders in Hong Kong. These FIs required applicants to scan and upload identification documents, including real-time selfies, for loan applications. This resulted in a total of US$25,000 in fraudulent loans being approved.<sup>5</sup>

### **Possible Mitigating Measures:**

- **Implement liveness detection techniques in facial recognition authentication solutions to counter deepfakes.** FIs using facial recognition for authentication can use a few techniques to make their solutions effective against deepfakes. For example, some FIs have used virtual liveness injection techniques<sup>6</sup> , which detect subtle differences between live and synthetic faces through motion analysis, texture analysis, thermal imaging, 3D Depth analysis and behavioural analysis.

- **Conduct campaigns to raise user awareness on deepfakes and GenAI-enabled phishing.**<sup>**7**</sup> On top of phishing exercises, FIs could also consider running regular video and voice deepfake simulation exercises on employees. As part of the user awareness campaigns, staff can be taught to watch out for signs, such as unnatural face movements, inconsistent skin texture and

> 4 https://www.straitstimes.com/asia/east-asia/hk-firm-scammed-of-34-million-after-employee-is-duped-by-video-call-withdeepfake-of-cfo

> 5 https://www.scmp.com/news/hong-kong/law-and-crime/article/3232273/hong-kong-police-arrest-6-crackdown-fraudsyndicate-using-ai-deepfake-technology-apply-loans

> 6 https://media.defense.gov/2023/Sep/12/2003298925/-1/-1/0/CSI-DEEPFAKE-THREATS.PDF

> 7 https://academic.oup.com/cybersecurity/article/9/1/tyad011/7205694

<!-- page 6 -->

edges around the face and distorted audio recordings. FIs can also advise their customers and staff to install applications like ScamShield<sup>8</sup> , which could help protect users from deepfakeenabled scams by detecting and warning users of suspicious calls and phishing messages, and blocking blacklisted phone numbers.

- **Enable additional verification for high-risk transactions and for staff in high privileged roles.** FIs should implement multi-factor authentication for high privileged user accounts, such as those used by system administrators and financial officers, and especially for high-risk transactions, such as wire transfers, accessing sensitive customer information, or phone requests by customers or employees to reset account passwords.

- **Include deepfake attack scenarios in incident response.** FIs are encouraged to outline the steps to be taken in the event of a deepfake attack. This includes processes for reporting incidents, conducting investigations, communicating with stakeholders, and taking down deepfake content.

## 2.2 Malware Generation and Enhancement

GenAI tools, such as WormGPT<sup>9</sup> and DarkBard<sup>10</sup> , are trained on malicious datasets, including malware-related data and phishing emails, and can be used to generate malicious scripts and develop malware codes. Such tools can enable threat actors, even those without much technical expertise, to create and circulate malware more cheaply and quickly.

Additionally, some malware were observed to use GenAI to help them implement polymorphism<sup>11</sup> to bypass traditional signature-based filtering and evade detection. These trends suggest that the

> 8 Scamshield was developed by Open Government Products in collaboration with SPF with the aim to safeguard users against suspicious messages and calls.

> 9 https://flowgpt.com/p/wormgpt-6

> 10 https://outpost24.com/blog/dark-ai-tools/

> 11 Polymorphism, which has been observed in various malware, is a process which enables a malware to make frequent changes to its binary code to avoid detection

<!-- page 7 -->

availability of malicious GenAI tools could make malware capabilities more advanced and sophisticated to bypass existing defences.

### **Examples of Malware Leveraging GenAI/AI:**

- **BlackMamba**<sup>**12,13**</sup> **:** BlackMamba is known to target FIs in European countries, such as Germany and Czech Republic. This is an example of malware that uses GenAI to implement polymorphism, making it hard for traditional security systems to detect. Once installed, the malware uses keylogging to steal sensitive information such as passwords and user credentials, leading to financial theft.

- **DeepLocker**<sup>**14**</sup> **:** This malware uses AI to conceal its malicious intent and avoid detection until a specific target or trigger conditions have been recognized. Once the target or trigger conditions are recognised, the AI model de-obfuscates the hidden malware and executes it. To demonstrate DeepLocker's potential, security researchers created a proof-of-concept (“PoC”) in which WannaCry ransomware was hidden in a video conferencing application. The malware was not detected by anti-virus engines or sandboxing.<sup>15</sup>

### **Possible Mitigating Measures:**

- **Adopt a multi-layered cyber defence strategy.** Given the increasing sophistication of cyber attacks, it has become all the more important for FIs to implement a multi-layered cyber defence strategy, so that even when one or more of the security measures get circumvented, the other measures can help to mitigate the risks. It is fundamental for FIs to maintain basic cyber hygiene which continues to be relevant to counter AI-enabled cyber attack modus operandi.

> 12 https://hitachi-systems-security.com/black-mamba/

> 13 https://www.hyas.com/blog/blackmamba-using-ai-to-generate-polymorphic-malware

> 14 https://www.bitdefender.com/blog/hotforsecurity/deeplocker-new-breed-of-malware-that-uses-ai-to-fly-under-theradar/

> 15 https://www.zdnet.com/article/deeplocker-when-malware-turns-artificial-intelligence-into-a-weapon/

<!-- page 8 -->

- **Monitor and consider incorporating AI tools to detect polymorphic malware on corporate endpoints.** FIs are encouraged to monitor developments in AI-enabled malware detection and endpoint security solutions, and adopt them where appropriate. Such solutions leverage machine learning and heuristics-based behavioural detection to stop both legacy and new malware threats, which can evolve quickly to circumvent conventional security measures. These solutions complement existing signature-based anti-virus to protect against both known and unknown threats, file-less and signature-less attacks.

- **Incorporate AI and integrate threat intelligence into log monitoring to better identify anomalies and suspicious activities.** FIs are encouraged to incorporate AI solutions with log management systems, which work by ingesting data points from devices throughout the network. These logs are then analysed with machine learning models in real-time to help with faster anomaly detection, event correlation, making predictions and auto-remediation. FIs are also encouraged to integrate such tools with threat intelligence platforms and services to keep up with the evolving tactics, techniques and procedures of attackers, and use the information to enhance their log analysis to better identify suspicious activities or a potential breach.

<!-- page 9 -->

# 3. Threats Targeting GenAI Deployment

## 3.1 Data Leakage from GenAI Deployment

FIs that allow employees to use publicly accessible GenAI tools (e.g. ChatGPT and Gemini) could be subject to potential data leaks if their employees submit or upload sensitive data while using those tools. FIs could also be exposed to data leakage risks through unauthorised insider actions and improper data handling when using the GenAI solutions. Where such data leaks involve confidential information and intellectual property, the FI could end up facing legal, regulatory and reputational consequences.

Data leaks could also arise from prompt injection attacks against the GenAI solution. In a prompt injection attack, the threat actor provides a malicious input to lead the GenAI model into revealing sensitive information in the generated response. There have also been instances of jailbreak attacks, where the threat actor uses specially crafted prompts to bypass the security controls and safeguards implemented to make the GenAI solution disclose sensitive information.

While using third-party or open-source GenAI models, FIs will need to manage the attendant supply chain and third-party risks. For example, malicious open-source models or open-source models with poor security controls may introduce vulnerabilities or backdoors, which could also result in data leaks.

### **Recent Incidents:**

- In March 2024, security vulnerabilities were discovered in GenAI browser plugins (e.g. AskTheCode, Charts) which could enable attackers to access information browsed by the victim or access victim’s data stored in other services such as Google drive and Github.<sup>16</sup>

<!-- page 10 -->

- In March 2023, a bug in redis-py, a Redis<sup>17</sup> client open-source library used by ChatGPT to cache user information, exposed users to another user’s personal information, partial payment card details and historical chat queries.<sup>18</sup>

- In March 2023, a major electronics company reportedly experienced three separate cases of employees leaking sensitive data while using ChatGPT. This occurred when employees entered corporate information, such as confidential source code and meeting minutes, in the ChatGPT prompt.<sup>19</sup>

### **Possible Mitigating Measures:**

- **Establish user policies and conduct employee awareness campaigns on security best practices in relation to GenAI usage.** FIs should have clear data classification and GenAI usage policies to guide employees on how to use GenAI safely, and the type of data that can be used on public GenAI solutions. It is important for FIs to raise the awareness of their employees on how to use public GenAI models safely, for example to desensitise data inputs provided, and not input any confidential information.

- **Adopt security best practices when developing in-house GenAI models:**

   - **Implement security-by-design approach and secure coding.** FIs are encouraged to adopt a security-by-design approach and secure coding practices while developing inhouse GenAI models to minimize the vulnerabilities introduced. This would include performing threat modelling and incorporating security considerations during the requirements gathering and design stages, as well as implementing secure coding and code reviews during the development stage.

> 17 Redis, short for Remote Dictionary Server, is an open-source, in-memory data structure store which can serve multiple purposes such as database and cache.

> 18 https://openai.com/blog/march-20-chatgpt-outage

> 19 https://news.cgtn.com/news/2023-04-03/Samsung-finds-data-leak-due-to-use-of-ChatGPT-Korean-media-

> 1iHSzPcMDEk/index.html

<!-- page 11 -->

- **Perform vulnerability assessments and security testing.** Similar to the testing done for other applications, FIs are encouraged to perform vulnerability assessments, penetration testing and red teaming on their GenAI solutions. FIs are encouraged to test their GenAI models against common types of model attacks, such as those listed by the Open Web Application Security Project (“OWASP”)<sup>20</sup> . These tests serve to evaluate and validate the security posture of the GenAI model, and to identify potential security vulnerabilities for remediation.

- **Perform proper due diligence when using third-party or open-source GenAI solutions.** FIs should conduct risk assessments, robust testing and model validation on third-party or opensource GenAI solutions before using them. Steps should be taken to check and ensure that the data used to train these models are not tainted. To facilitate this, FIs could use model cards<sup>21</sup> to document model technical details, such as model capabilities, security vulnerabilities, information on the training data, and training methodology used to train the model.

- **Implement data loss prevention (“DLP”) and firewalls for GenAI models.** FIs are encouraged to implement appropriate DLP controls to check for any sensitive data provided in the prompts, as well as the responses generated by their GenAI solutions. GenAI firewalls that are purposebuilt for GenAI models could also be implemented to analyse user inputs to detect any attempts to extract data or exploit the GenAI solutions.

> 20 https://owasp.org/www-project-top-10-for-large-language-model-applications/

> 21 Model cards provide details on a model's capabilities, limitations, biases, security vulnerabilities, and performance metrics, enhancing transparency, compliance, and risk management for FIs using these models.

<!-- page 12 -->

## 3.2 GenAI Model and Output Manipulation

Threat actors can introduce malicious or inaccurate data, for example through data poisoning attacks, to manipulate the GenAI models and their outputs. This can take place during the training stage, or while using the models:

- During training of the GenAI models, a threat actor who has unauthorised access to the Foundation Model (“FM”) can introduce incorrect or fabricated data into the training data. The GenAI model would then be trained to generate outputs and responses that benefit and favour the threat actor, at the expense of the users. For example, threat actors with access to the FM can potentially manipulate the model to make investment recommendations based on false information, or inject false information into models for algorithmic trading, leading to inaccurate predictions and financial losses to the users.

- While using GenAI solutions, risks can be introduced in the form of (i) data poisoning attacks in which the users of the GenAI solution feed malicious data to the GenAI model, or (ii) jailbreak attacks. Such attacks may lead to undesirable or unpredictable behaviour, including inaccurate, offensive, or harmful outputs. For example, if a user of a GenAI-enabled chatbot feeds a piece of dangerous or offensive information to the chatbot, the chatbot could in turn use that data in its response to other users.<sup>22</sup> Such methods can be used by malicious actors to spread disinformation through the chatbot.

### **Recent Incidents:**

Although there are no publicly known incidents of data manipulation in the financial sector, there have been such incidents reported in other sectors:

<!-- page 13 -->

- In June 2023, researchers in the US reported<sup>23</sup> about how an AI-powered medical diagnosis system could be misled by manipulated data to influence and affect the accuracy of medical diagnosis. This shows the potential implications that poisoning attacks can have on AI models used in crucial decision-making systems.

- In July 2023, a cybersecurity firm demonstrated<sup>24</sup> how GenAI model manipulation could be performed by training the GenAI models on fabricated data, or making unauthorised modifications to inject falsified information into the model, to influence their responses. Such model poisoning could become vectors for spreading misinformation or inserting harmful backdoors, especially in applications such as AI coding assistants.

### **Possible Mitigating Measures:**

- **Put in place proper GenAI model and data governance.** FIs should establish proper model governance to ensure the end-to-end integrity, accountability, and auditability of GenAI models. FIs should also implement robust data governance processes and perform data quality checks to ensure the accuracy, consistency, and completeness of the data used with the GenAI model. This includes incorporating measures for data cleaning, data validation and anomaly detection.

- **Ensure robust access controls to the GenAI training data and foundation model.** FIs should implement strict access controls to limit who can access and modify the AI resources and training data. FIs could have a maker-checker process, such as human-in-the-loop approach, to ensure that changes to the training data or foundation models are vetted by two or more individuals. FIs should also implement the principle of least privilege to limit the personnel who have access to training data and implement logging to monitor changes to the training data set.

> 23 https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10235827/

> 24 https://blog.mithrilsecurity.io/poisongpt-how-we-hid-a-lobotomized-llm-on-hugging-face-to-spread-fake-news/

<!-- page 14 -->

- **Implement continuous monitoring and validation of GenAI models.** FIs are encouraged to implement comprehensive logging and continuously monitor GenAI models for performance degradation, model drift, or unexpected behaviour that could indicate a possibility of data poisoning. FIs that implement retrieval-augmented generation (“RAG”)<sup>25</sup> with their GenAI models should also update their knowledge bases with fresh and clean data that have been checked and validated.

- **Incorporate contingency measures for GenAI solutions into business continuity plans (“BCP”).** FIs are encouraged to incorporate contingency measures for GenAI solutions in their business continuity plans. This could include keeping a backup of the training data which can be reused should there be signs of degradation or manipulation of the GenAI model. For critical processes using GenAI models, FIs are encouraged to ensure that contingency measures are in place in case of disruptions or security incidents related to the GenAI model.

- **Participate in information sharing to identify issues related to GenAI model deployment.** FIs are encouraged to share information, such as useful learning points and challenges encountered while deploying GenAI models, to the wider FI community via information sharing platforms, such as Information Sharing and Analysis Centers (“ISACs”) and industry associations’ Standing Committee on Cyber Security (“SCCS”).

> 25 Retrieval-augmented generation (“RAG”) is the process of optimising the output of a GenAI model by referencing knowledge bases outside of its training data sources before generating a response.

<!-- page 15 -->

# 4. Conclusion

In conclusion, the rapid advancement and widening application of GenAI technology, along with the potential of existing tools and controls being rendered ineffective by GenAI-enabled threats, have brought about new cyber risks to FIs. This paper has highlighted four key areas of risks that FIs should pay attention to, namely (1) deepfakes and GenAI-enabled phishing, (2) malware generation and enhancement, (3) data leakage from GenAI deployment, and (4) GenAI model and output manipulation. FIs should be cognizant of the evolving GenAI developments and their risk implications, as well as keep abreast of the relevant industry best practices and risk mitigation strategies to safely harness the benefits of GenAI.

<!-- page 16 -->

# Appendix: Summary of Threats, Impact and Countermeasures

|**Aspect**<br>_2.1 Deepfak_|**Threats**<br>_es and GenAI-Enabled Phishing_|**Impact**|**Countermeasures**|
|---|---|---|---|
|**_People_**|•<br>Deepfakes can make<br>impersonation more<br>convincing, posing a<br>significant risk for<br>organizations|•<br>Business e-mail<br>compromise (BEC)<br>•<br>Loss of personally<br>identifiable information<br>(PII) or FI confidential data<br>•<br>Financial Loss|•<br>Conduct deepfake awareness<br>campaigns<br>•<br>Reconfirm identity with another<br>factor<br>•<br>Leverage new technologies to<br>detect deepfakes and AI-<br>generated content|
|**_Process_**|•<br>Threat actors can leverage<br>GenAI to create realistic<br>images, videos, speech, and<br>personas for fraud and<br>deception|•<br>Financial loss<br>•<br>Identity theft<br>•<br>Data exposure|•<br>Implement additional user<br>verification for high-risk<br>transactions and high-risk roles<br>by different means such as<br>challenge question, email etc.|
|**_Technology_**<br>_2.2. Malwar_|•<br>New account creation fraud,<br>and bypassing existing<br>authentication mechanisms<br>with fake identities<br>•<br>Spread of fake news with<br>botnets (with possibility of<br>market manipulation)<br>_e Generation and Enhancement_|•<br>Fraud risk<br>•<br>Security compromised<br>•<br>Money laundering schemes<br>•<br>Evading security protocol<br>•<br>Market Manipulation|•<br>Implement deepfake detection<br>tools<br>•<br>Implement additional<br>verification for high-risk<br>transactions|
|**_People_**|•<br>Malware sent through<br>phishing links|•<br>Monetary loss<br>•<br>Loss of PII|•<br>Conduct user awareness<br>campaigns<br>•<br>Maintain basic cyber hygiene|
|**_Process_**|•<br>Inability to detect new<br>malware|•<br>Delayed detection of<br>threats<br>•<br>Delayed containment of<br>malware|•<br>Adopt a multi-layered cyber<br>defence strategy<br>•<br>Incorporate solutions that<br>leverage machine learning and<br>heuristics-based behavioural<br>detection to stop both legacy<br>and new malware threats|
|**_Technology_**|•<br>Polymorphic AI malware<br>which evades detection<br>•<br>Outdated enterprise systems<br>which are unable to detect<br>malware|•<br>Bypass of security<br>measures leading to loss of<br>sensitive information,<br>financial loss and<br>reputation damage|•<br>Implement AI-powered tools to<br>detect polymorphic malware<br>•<br>Incorporate AI and integrate<br>threat intelligence into log<br>monitoring to better identify<br>anomalies and suspicious<br>activities|

<!-- page 17 -->

|**Aspect**|**Threats**|**Impact**|**Countermeasures**|
|---|---|---|---|
|_3.1. Data Le_|_akage from GenAI Deployment_|||
|**_People_**|•<br>Intentional or unintentional<br>data leaks by employees to<br>public GenAI models|•<br>Loss of customer data/ PII<br>and FI secrets<br>•<br>Regulatory consequences<br>and reputational damage|•<br>Conduct awareness campaigns<br>•<br>Implement data classification for<br>data which can be entered into<br>GenAI models|
|**_Process_**|•<br>Vulnerabilities or security<br>weaknesses in in-house<br>developed GenAI models<br>•<br>Risks of supply chain attack<br>arising from the use of third<br>party or open-source GenAI<br>models|•<br>Data Leakage leading to<br>loss of sensitive<br>information<br>•<br>Backdoors and in-built<br>vulnerabilities|•<br>Adopt security best practices<br>while developing GenAI models<br>•<br>Conduct third-party provided or<br>open-source GenAI model risk<br>assessment|
|**_Technology_**<br>_3.2. GenAI_|•<br>Inability to detect unusual<br>user inputs<br>•<br>Bypass of GenAI model<br>guardrails<br>_Model and Output Manipulation_|•<br>Loss of sensitive<br>information<br>•<br>Data Leak of PII<br>•<br>Reputational damage|•<br>Implement DLP tools and<br>firewalls for GenAI models to<br>mitigate loss of confidential data<br>to GenAI models<br>•<br>Introduce controls while<br>developing and using the GenAI<br>models<br>•<br>Conduct vulnerability<br>assessments and security testing<br>on GenAI models|
|**_People_**|•<br>Insider threats<br>•<br>Access to foundation model<br>and training data is not<br>limited|•<br>Unauthorized data access<br>and loss of data integrity|•<br>Implement maker-checker<br>function to edit data in<br>foundation models<br>•<br>Implement human-in-the-loop<br>to verify that the output is as<br>expected.|
|**_Process_**|•<br>Lack of proper access control<br>to GenAI model data<br>•<br>Improper data governance<br>for data used to train GenAI<br>models if the data is not<br>sanitised and verified<br>•<br>Lack of contingency<br>measures for GenAI<br>solutions|•<br>Unauthorized data access<br>•<br>Poisoning of foundation<br>model data<br>•<br>Impact to business<br>operations due to<br>disruptions to GenAI<br>solutions|•<br>Ensure robust access controls to<br>the GenAI training data and<br>foundation model<br>•<br>Establish proper GenAI model<br>and data governance<br>•<br>Include contingency measures<br>for GenAI solutions into BCP<br>•<br>Conduct information sharing on<br>issues and challenges faced<br>during GenAI model deployment|
|**_Technology_**|•<br>Inability to monitor model<br>performance, model drift, or<br>unexpected behaviours<br>•<br>Inability to detect unusual<br>model outputs|•<br>Incorrect information<br>provided to users<br>•<br>Reputational damage<br>•<br>Regulatory consequences|•<br>Implement tools to log and<br>monitor output of GenAI models|
