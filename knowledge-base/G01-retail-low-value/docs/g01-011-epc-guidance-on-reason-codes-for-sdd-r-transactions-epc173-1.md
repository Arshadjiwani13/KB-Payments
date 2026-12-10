---
document_id: g01-011
title: EPC — Guidance on Reason Codes for SDD R-transactions (EPC173-14 v8.1, 2026)
group: G01
group_title: Retail Low-Value Payments
also_in:
- G14
source: European Payments Council
regulator: EPC
jurisdiction: EU
doc_type: guideline
tier: 1A
status: in-force
effective_date: '2026-09-30'
licence: public
source_url: https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC173-14%20v8.1%20Guidance%20on%20Reason%20Codes%20for%20SDD%20R-transactions.pdf
format: pdf
page_count: 13
retrieved: '2026-12-10'
retrieval_status: OK
sha256: d9a316461b5123d1d1e9b7725eafa446e8b8c295cc4f03679c18ae8bd9c4a0fc
converter: pymupdf4llm/2.0
tags:
- epc
- eu
- g01
- guideline
---

# EPC — Guidance on Reason Codes for SDD R-transactions (EPC173-14 v8.1, 2026)

> **Publisher:** European Payments Council · **Jurisdiction:** EU · **Type:** guideline · **Tier:** 1A · **Status:** in-force · **Date:** 2026-09-30  
> **Source:** <https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC173-14%20v8.1%20Guidance%20on%20Reason%20Codes%20for%20SDD%20R-transactions.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 13 · **Original:** [g01-011-epc-guidance-on-reason-codes-for-sdd-r-transactions-epc173-1.pdf](../originals/g01-011-epc-guidance-on-reason-codes-for-sdd-r-transactions-epc173-1.pdf)  
> Reason codes for SDD rejects, refusals, returns, refunds (MD01, MD06, AM04 ...) and reversals

---

<!-- page 1 -->

## **Guidance On Reason Codes**

**For SCT R-transactions EPC135-18 Version 2.0 Date issued: 27 May 2019**

**European Payments Council AISBL** Cours Saint-Michel, 30 - B - 1040 Brussels T +32 2 733 35 33 Entreprise N°0873.268.927 secretariat@epc-cep.eu

# **Guidance On Reason Codes for SDD R-transactions**

**EPC173-14 / Version 8.1 / Date of Publication: 30 September 2026 Public**

<!-- page 2 -->

### **1. SDD R-transaction definition**

The content of this document applies to the SEPA Direct Debit (SDD) Core scheme rulebook and to the SDD Business-to-Business (B2B) scheme rulebook.

Some direct debit transactions require exception handling, because one of the parties involved does not or cannot process the collection in the normal way. This exception handling involves the sending of messages called R-transactions because their names all start with an R: Refusals, Rejects, Returns, Refunds, Reversals. The definitions of the various SDD R-transactions are outlined in section 4.4 of both SDD rulebooks.

The type of SDD R-transaction used depends on the point in time in the processing chain at which the R-transaction is initiated or sent as well as on the party initiating or sending the R-transaction. The process of exception handling starts at the point in the process where the problem is detected. It is important to note that an SDD scheme participant must channel Rejects, Returns and Refunds of SDD collections through the same CSM used for the clearing and settlement of the initial SDD collection, unless otherwise agreed between the SDD scheme participants (see last paragraph under section 4.4 of both SDD rulebooks).

The R-transactions presented within the SDD schemes must be processed within the timeline described below (R-transaction scenarios under SDD Core and SDD B2B):

<!-- page 3 -->



<!-- page 4 -->

### **2. Issues reported in the use of SDD R-transaction reason codes**

Some SDD scheme participants, when acting as a Debtor PSP, are not applying the correct R-transaction reason codes.

Therefore, all scheme participants are reminded to use the correct SDD R-transaction reason codes described in the SDD rulebooks. Section 3 of this document provides guidance to the SDD scheme participants about the reason codes to be used to report specific SDD collection issues.

SDD scheme participants should avoid the use of general codes when a more precise reason can be given which is not legally forbidden in the Debtor PSP country.

However, there are some restrictions in the use of SDD R-transaction reason codes due to national legislation (e.g., data protection laws).

Furthermore, the Debtor PSP or communities of Debtor PSPs could use different SDD R-transaction reason codes in specific situations:

- An R-transaction having different reasons (e.g., insufficient funds and Creditor blacklisted). This depends on the IT processing and the banking applications of the Debtor PSP.

- The level of control related to the risk policies and the Know-Your-Customer (KYC) principles of the Debtor PSP. The Debtor PSP decides whether it makes a check on the sequence type or Creditor Identifier (CI) and whether an SDD collection should be rejected accordingly.

- An R-transaction could be the result of a specific service provided by the Debtor PSP. An example is to limit an SDD collection to a certain amount and periodicity which could be part of a specific service (e.g., an “authorisation/stop payment” feature) implemented as a consumer protection mechanism.

<!-- page 5 -->

### **3. Guidance in using SDD R-transaction reason codes**

|**Code**|**ISO**<br>**definition**|**Reason specified**<br>**in the Rulebook**|**Type of**<br>**R-trans.**|**Exhaustive list of use-cases**|**Possible root cause**|**Suggested Creditor**<br>**action**<sup>**1**</sup>|
|---|---|---|---|---|---|---|
|AC01|Incorrect<br>Account<br>Number|Account Identifier<br>incorrect (i.e.<br>invalid IBAN of the<br>Debtor).|Reject,<br>Return.|Reject:<br>• Invalid format of the IBAN;<br>• IBAN not existing at the<br>Debtor PSP.<br>Return: IBAN not existing at the<br>Debtor PSP.|• Debtor gave wrong<br>data;<br>• Creditor used wrong<br>IBAN data from its<br>customers’ database;<br>• Creditor had technical<br>problem during the<br>processing of collection<br>issuance.|• Contact the<br>Debtor in order<br>to get the<br>correct IBAN of<br>the Debtor;<br>• In case of<br>mandate<br>amendment:<br>check the data<br>provided by the<br>Debtor.|
|AC04|Closed<br>Account<br>Number|Account closed.|Reject,<br>Return.|The account of the Debtor is<br>closed at the Debtor PSP.<br>**Note: This code cannot be used in**<br>**certain SEPA countries for**<br>**reasons of data protection. MS03**<br>**could be used as an alternative.**|Debtor closed his account<br>since the last time the<br>Creditor presented a<br>collection for this account.|Contact the Debtor<br>for the new account.|
|AC06|Blocked<br>Account|Account blocked.|Reject,<br>Return.|Account blocked for any financial<br>transaction.|• Debtor PSP blocked the<br>account or the SDD<br>collection due to a Court<br>Order;<br>• Debtor PSP has blocked<br>the account (e.g.,<br>suspicion of misuse,|Contact the Debtor<br>for alternative<br>account/ solution to<br>pay.|

> 1 The Creditor PSP can take such actions on behalf of the Creditor when agreed.

<!-- page 6 -->

|**Code**|**ISO**<br>**definition**|**Reason specified**<br>**in the Rulebook**|**Type of**<br>**R-trans.**|**Exhaustive list of use-cases**|**Possible root cause**|**Suggested Creditor**<br>**action**<sup>**1**</sup>|
|---|---|---|---|---|---|---|
||||||request from the<br>Debtor).||
|AC13|Invalid<br>Debtor<br>Account Type|Debtor account is a<br>consumer account.<br>**_(For SDD B2B_**<br>**_collections only)_**|Reject,<br>Return.|SDD B2B collection presented to a<br>payment account whereby the<br>Debtor account holder is a<br>consumer or the payment account<br>type is designed to consumers<br>only.|• Debtor (consumer) was<br>not aware that the<br>signing of a B2B<br>mandate is restricted to<br>non-consumers;<br>• Payment account type<br>does not allow/ support<br>the debiting of SDD B2B<br>collections;<br>• Debtor gave<br>information of a wrong<br>payment account.|• Contact the<br>Debtor for<br>clarification and<br>to agree on<br>another means<br>of payment;<br>• Conclude SDD<br>Core mandate<br>with Debtor.|
|AG01|Transaction<br>Forbidden|Direct Debit<br>forbidden on this<br>account for<br>regulatory reasons.|<br>Reject,<br>Return.|A SDD collection cannot be<br>booked from this type of account<br>(account not allowed for direct<br>debit for regulatory reasons e.g.,<br>savings account).<br>**Important note: AG01cannot be**<br>**used in the situation of an SDD**<br>**B2B collection presented to a**<br>**Debtor account that is a**<br>**consumer account. The code**<br>**AC13 needs to be used.**|Debtor gave information of<br>an account which SDD<br>collections cannot be<br>booked from.|Contact the Debtor<br>in order to agree on<br>another payment<br>account to be used<br>or another payment<br>instrument.|
|AG02|Invalid Bank<br>Operation<br>Code|Operation code/<br>transaction code/<br>sequence type|Reject,<br>Return.|• Recurrent after a one-off;<br>• One-off after a recurrent;|Creditor: Technical error or<br>error due to the process of|Correct the wrong<br>information.|

<!-- page 7 -->

|**Code**|**ISO**<br>**definition**|**Reason specified**<br>**in the Rulebook**|**Type of**<br>**R-trans.**|**Exhaustive list of use-cases**|**Possible root cause**|**Suggested Creditor**<br>**action**<sup>**1**</sup>|
|---|---|---|---|---|---|---|
|||incorrect, invalid<br>file format.||• Identification code of the<br>scheme (i.e. service level or<br>local instrument) specified in<br>the message is incorrect.|the collection or file<br>(sequence type).||
|AM04|Insufficient<br>Funds|Insufficient funds.|Reject,<br>Return.|There are not enough funds on<br>the Debtor account to debit the<br>full amount of the collection.<br>**Note: This code cannot be used in**<br>**certain SEPA countries for**<br>**reasons of data protection. MS03**<br>**could be used as an alternative.**|• Debtor: Insufficient<br>funds on his account;<br>• Creditor: Lack of or late<br>pre-notification<br>announcing the<br>upcoming SDD<br>collection (date and<br>amount).|Contact the Debtor<br>to ensure that the<br>Debtor provides<br>funds on his<br>account.|
|AM05|Duplication|Duplicate<br>collection.|Reject,<br>Return,<br>Reversal.|CSM or Debtor PSP considers that<br>an identical SDD collection had<br>been sent or processed very<br>recently.|Creditor/ Creditor PSP:<br>Technical or human error.|Check if the<br>collection is really<br>duplicated.|
|BE05|Unrecognised<br>Initiating<br>Party|Identifier of the<br>Creditor Incorrect.|Reject,<br>Return.|Creditor Identifier (CI) is not<br>correct or has been changed<br>without an amendment been<br>reported.|Creditor: Technical error or<br>omission to report a CI<br>amendment.|Correct the CI.|
|CNOR|Creditor Bank<br>Is Not<br>Registered|Creditor PSP is not<br>registered under<br>this BIC in the<br>CSM.|Reject.|Creditor PSP is not/ no longer<br>registered as a SDD scheme<br>participant under this BIC at the<br>CSM.|Creditor PSP is not/ no<br>longer declared as (indirect)<br>participant to this CSM.|Contact the Creditor<br>PSP.|
|DNOR|Debtor Bank<br>Is Not<br>Registered|Debtor PSP is not<br>registered under<br>this BIC in the<br>CSM.|Reject.|Debtor PSP is not/ no longer<br>registered as a SDD scheme<br>participant under this BIC at the<br>CSM.|Creditor PSP/ Creditor:<br>Reachability of the Debtor<br>PSP was not checked.|• Ask the Creditor<br>PSP for checking<br>the reachability|

<!-- page 8 -->

|**Code**|**ISO**<br>**definition**|**Reason specified**<br>**in the Rulebook**|**Type of**<br>**R-trans.**|**Exhaustive list of use-cases**|**Possible root cause**|**Suggested Creditor**<br>**action**<sup>**1**</sup>|
|---|---|---|---|---|---|---|
|||||||of the Debtor<br>PSP;<br>• Contact Debtor<br>to agree on<br>another means<br>ofpayment.|
|ED05|Settlement<br>Failed|Settlement of the<br>collection failed|Reject.|The Debtor PSP or the CSM must<br>report a settlement failure.|The inter-PSP SDD funding<br>facilities of the Debtor PSP<br>are insufficient to settle this<br>transaction.|Action depends on<br>the SLA between the<br>Debtor PSP and the<br>CSM.|
|FF01|Invalid File<br>Format|Invalid file format.|Reject.|Issues with XML-file specific<br>settings:<br>• XML file was not duly filled out<br>or is not correct;<br>• There is a syntax error in the<br>file;<br>• Creditor PSP, its intermediary<br>PSP or the CSM did not<br>complete a XSD check before<br>submitting the file into the<br>scheme.|• Creditor;<br>• Creditor PSP;<br>• CSM.|Repair the XML file.|
|MD01|<br>No Mandate|No valid mandate;<br>**_(For SDD Core_**<br>**_collections only)_**<br>No mandate or<br>unable to obtain|Reject,<br>Return,<br>Refund.|• No mandate is existing;<br>• B2B mandate not yet<br>confirmed by the Debtor;<br>• Refund for an unauthorised<br>transaction (until 13 months<br>after debit date)**_(For SDD_**|• Debtor PSP has<br>cancelled the mandate<br>under the rule of the 36<br>months inactivity<br>period;<br>• Debtor PSP was unable|• Analyse the<br>characteristics of<br>the SDD<br>collection;<br>• Contact the<br>Debtor in case of|
|||mandate||**_Core collections only)_**;|to obtain B2B mandate|Refund.|

<!-- page 9 -->

|**Code**|**ISO**<br>**definition**|**Reason specified**<br>**in the Rulebook**|**Type of**<br>**R-trans.**|**Exhaustive list of use-cases**|**Possible root cause**|**Suggested Creditor**<br>**action**<sup>**1**</sup>|
|---|---|---|---|---|---|---|
|||confirmation from<br>the Debtor;<br>**_(For SDD B2B_**<br>**_collections only)_**<br>Unauthorised<br>transaction.<br>**_(For Refunds of_**<br>**_SDD Core_**<br>**_collections only)_**||• Mandate cancellation.|confirmation from the<br>Debtor;<br>• Debtor has cancelled his<br>mandate;<br>• Debtor had not<br>confirmed yet the B2B<br>mandate to the Debtor<br>PSP;<br>• Creditor:<br>• Did not use a Unique<br>Mandate Reference<br>(UMR);<br>• Provided an SDD<br>collection with a<br>UMR which was not<br>consistent with the<br>mandate<br>information.||
|MD02|<br>Missing<br>Mandatory<br>Mandate<br>Information<br>in Mandate|Mandate data<br>missing or<br>incorrect.|Reject.|• Mandate data in the mandate<br>related information is not<br>identical to those in the<br>mandate (amendments had<br>not been communicated);<br>• Mandate data not consistent<br>with version already received<br>for the UMR;<br>• In case of mandate<br>amendment: the original IBAN|• The way to amend the<br>mandate is not in<br>compliance with the<br>SDD rulebook;<br>• The amended<br>information is not<br>correct.|Repair the way to<br>amend the mandate<br>information or the<br>amended<br>information.|

<!-- page 10 -->

|**Code**|**ISO**<br>**definition**|**Reason specified**<br>**in the Rulebook**|**Type of**<br>**R-trans.**|**Exhaustive list of use-cases**|**Possible root cause**|**Suggested Creditor**<br>**action**<sup>**1**</sup>|
|---|---|---|---|---|---|---|
|||||and the IBAN in the collection<br>are the same.|||
|MD06|Refund<br>Request By<br>End<br>Customer|Disputed<br>authorized<br>transaction.<br>**_(For SDD Core_**<br>**_collections only)_**|Refund.|Unconditional Refund of a<br>collection (SDD Core – until 8<br>weeks after debit date).|• Discrepancy between<br>the amount announced<br>in the pre-notification<br>and the amount of the<br>SDD Core collection;<br>• Unconditional Refund<br>right under the Payment<br>Services Directive(PSD).|Contact the Debtor.|
|MD07|End<br>Customer<br>Deceased|Debtor Deceased.|Reject,<br>Return.|Debtor deceased.<br>**Note: This code cannot be used in**<br>**certain SEPA countries for**<br>**reasons of data protection. In this**<br>**case MS03 can be used as**<br>**alternative.**||Close the agreement<br>with deceased<br>Debtor.|
|MS02|Not Specified<br>Reason<br>Customer<br>Generated|Refusal by the<br>Debtor.|Reject,<br>Return,<br>Reversal,<br>Refusal.|Refusal by Debtor at presentation.|Debtor receiving the pre-<br>notification decided to<br>refuse the collection.|Contact the Debtor.|
|MS03|Not Specified<br>Reason Agent<br>Generated|Reason not<br>specified.|Reject,<br>Return,<br>Reversal.|Only to be used in case national<br>legislation (e.g., data protection<br>laws) does not allow the use of<br>AC04, AM04, MD07, RR01, RR02,<br>RR03 and RR04.<br>**Note: limit the use of the reason**<br>**code MS03 and select the**||Contact the Debtor.|

<!-- page 11 -->

|**Code**|**ISO**<br>**definition**|**Reason specified**<br>**in the Rulebook**|**Type of**<br>**R-trans.**|**Exhaustive list of use-cases**|**Possible root cause**|**Suggested Creditor**<br>**action**<sup>**1**</sup>|
|---|---|---|---|---|---|---|
|||||**appropriate reason code in the**<br>**list.**|||
|RC01|Bank<br>Identifier<br>Incorrect|PSP identifier<br>incorrect (i.e.<br>invalid BIC).|Reject,<br>Return.|BIC of the scheme participant is<br>not correct.|• Creditor: the provided<br>BIC for a non-EEA SEPA<br>SDD collection is not<br>complete (BIC8 instead<br>of BIC11);<br>• Creditor PSP, CSM or<br>Debtor PSP: the<br>provided BIC in the<br>inter-PSP message does<br>not exist in the BIC<br>database.|• Contact the<br>Debtor for the<br>correct BIC for a<br>non-EEA SDD<br>collection;<br>• Ask Creditor PSP<br>to allocate the<br>correct and<br>complete BIC of<br>the Debtor PSP<br>in the inter-PSP<br>message.|
|RR01|Missing<br>Debtor<br>Account Or<br>Identification|Regulatory Reason.|Reject,<br>Return.|Missing details about the Debtor<br>account or identification.<br>**Note: This code cannot be used in**<br>**certain SEPA countries for**<br>**reasons of data protection. MS03**<br>**could be used as an alternative.**|Specification of the<br>Debtor’s IBAN or unique<br>identification needed for<br>reasons of regulatory<br>requirements is insufficient<br>or missing.|• Repair the SDD<br>collection in<br>order to<br>complete the<br>Debtor account<br>information;<br>• Contact the<br>Creditor PSP.|
|RR02|Missing<br>Debtor Name<br>Or Address|Regulatory Reason.|Reject,<br>Return.|• Missing Debtor name (address<br>is optional field for EEA SDD<br>collections);<br>• Missing address of the Debtor<br>for non-EEA SDD collections;|Specification of the<br>Debtor’s name and/or<br>address needed for<br>regulatory requirements is<br>insufficient or missing.|• Repair the SDD<br>collection in<br>order to<br>complete the<br>Debtor name|

<!-- page 12 -->

|**Code**|**ISO**<br>**definition**|**Reason specified**<br>**in the Rulebook**|**Type of**<br>**R-trans.**|**Exhaustive list of use-cases**|**Possible root cause**|**Suggested Creditor**<br>**action**<sup>**1**</sup>|
|---|---|---|---|---|---|---|
|||||• Provided address format of<br>the Debtor is invalid or no<br>longer allowed.<br>**Note: This code cannot be used in**<br>**certain SEPA countries for**<br>**reasons of data protection. MS03**<br>**could be used as an alternative. **||and/or address<br>information;<br>• Contact the<br>Creditor PSP.|
|RR03|Missing<br>Creditor<br>Name Or<br>Address|Regulatory Reason.|Reject,<br>Return.|• Missing Creditor name<br>(address is an optional field).<br>• Provided address format of<br>the Creditor is invalid or no<br>longer allowed.<br>**Note: This code cannot be used in**<br>**certain SEPA countries for**<br>**reasons of data protection. MS03**<br>**could be used as an alternative.**|Specification of the<br>Creditor’s name needed for<br>regulatory requirements is<br>insufficient or missing.|• Repair the SDD<br>collection in<br>order to<br>complete the<br>Creditor name;<br>• Contact the<br>Creditor PSP.|
|RR04|Regulatory<br>Reason|Regulatory Reason.|Reject,<br>Return.|Only to be used for regulatory<br>reasons other than RR01, RR02 or<br>RR03.<br>**Note: This code cannot be used in**<br>**certain SEPA countries for**<br>**reasons of data protection. MS03**<br>**could be used as an alternative.**||Contact the Creditor<br>PSP.|
|SL01|Specific<br>Service|Due to specific<br>service offered by<br>the Debtor PSP.|Reject,<br>Return.|All Debtor-invoked consumer-<br>right rejects:<br>• Creditor blocking;||Contact the Debtor.|

<!-- page 13 -->

|**Code**|<br>**ISO**<br>**definition**|**Reason specified**<br>**in the Rulebook**|**Type of**<br>**R-trans.**|**Exhaustive list of use-cases**|**Possible root cause**|**Suggested Creditor**<br>**action**<sup>**1**</sup>|
|---|---|---|---|---|---|---|
||Offered By<br>Debtor Agent|||• Collection amount limitations;<br>• Collection frequency<br>limitations.<br>Other services offered by the<br>Debtor PSP.|||
