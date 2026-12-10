---
document_id: g03-029
title: MAS — MEPS+ Non-Participant STP Fund Transfer pacs.009 Format (Sept 2026)
group: G03
group_title: Wholesale & Large-Value Payment Systems (LVPS)
also_in:
- G07
source: Monetary Authority of Singapore
regulator: MAS
jurisdiction: SG
doc_type: specification
tier: 1C
status: in-force
effective_date: 2026-09
licence: public
source_url: https://www.mas.gov.sg/-/media/mas/singapore-financial-centre/why-singapore/meps/references/meps-nonparticipant-stp-fund-transfer-pacs009-formatseptember-2026.pdf
format: pdf
page_count: 8
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 3bf343ae643380a2db38368da0834c44eec031604cd94b47dd26614e2deb8381
converter: pymupdf4llm/2.0
tags:
- g03
- iso20022
- mas
- sg
- specification
---

# MAS — MEPS+ Non-Participant STP Fund Transfer pacs.009 Format (Sept 2026)

> **Publisher:** Monetary Authority of Singapore · **Jurisdiction:** SG · **Type:** specification · **Tier:** 1C · **Status:** in-force · **Date:** 2026-09  
> **Source:** <https://www.mas.gov.sg/-/media/mas/singapore-financial-centre/why-singapore/meps/references/meps-nonparticipant-stp-fund-transfer-pacs009-formatseptember-2026.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 8 · **Original:** [g03-029-mas-meps-non-participant-stp-fund-transfer-pacs009-format-se.pdf](../originals/g03-029-mas-meps-non-participant-stp-fund-transfer-pacs009-format-se.pdf)  
> ISO 20022 pacs.009 usage for MEPS+ funds transfers (HVPS-style message spec)

---

<!-- page 1 -->

**<u>MEPS+ Non-Participant STP Fund Transfer pacs.009 Format_September 2026</u>** _(Replaces Annex 2A from the Terms and Conditions governing the operations of the Current Account)_

1. The format of the Swift pacs.009 Fund Transfer Instruction(s) that the MEPS+ Non-Participant may issue to MAS is as follows:

|**Section in Swift**|**S/N**|**Mandatory Fields in**<br>**Swift pacs.009**<br>**Required by MAS**|**Usage Description**|**Usage Requirements**|**Example**|
|---|---|---|---|---|---|
|**Header**|1|Requestor DN|MEPS+ Non-Participant’s valid Swift BIC|Must be the MEPS+ Non-Participant’s valid Swift<br>BIC.|ou=xxx,o=nonpsgsg,o=swift<br>(Where NONPSGSG is the<br>MEPS+ Non-Participant with Bank<br>Code 8888)|
||2|Responder DN|MAS’ Swift BIC|Must be MAS’ Swift BIC.|ou=xxx,o=masgsgsg,o=swift|
|**Business**<br>**Application**<br>**Header (BAH)**|1|Financial Institution<br>Identification<br>**(From)**|MEPS+ Non-Participant’s valid Swift BIC|a. Must be the MEPS+ Non-Participant’s valid<br>Swift BIC.<br>b. BAH "**From**" Swift BIC must match Swift BIC<br>in "Instructing Agent" field under<br>Payload/Message. Mismatch will result in<br>Swift pacs.009 failing technical validation<br>with no Swift pacs.002 sent.|NONPSGSGXXX|
||2|Financial Institution<br>Identification<br>**(To)**|MAS’ Swift BIC|BAH "**To**" Swift BIC must match Swift BIC in<br>"Instructed Agent" field under Payload/Message.|MASGSGSGXXX|
||3|Priority|Indicates transaction type, which<br>determines the priority level of the<br>transaction, as well as whether the<br>transaction should be held for settlement.|This field is optional. MAS will automatically tag<br>a priority to these messages.|•<br>Urgent<br>•<br>High<br>•<br>Normal|
|**Payload/Message**|1|Settlement Method|Settlement Information|To be populated with “INDA”.|INDA|

<!-- page 2 -->

|**Section in Swift**|**S/N**|**Mandatory Fields in**<br>**Swift pacs.009**<br>**Required by MAS**|**Usage Description**|**Usage Requirements**|**Example**|
|---|---|---|---|---|---|
|**Payload/Message**|2|Instruction Identification|Sender’s own unique Reference|a. Suggested format: XXXXYYZ where “XXXX”<br>is the 4-digit bank code, “YY” is the calendar<br>date which the instruction is sent to MAS and<br>“Z” is sequence number.<br>b. MEPS+ will only take into account the first 7<br>characters entered in this field.<br>c. Where more than 1 instruction for the same<br>value date is sent on the same day, the first 7<br>characters of the Instruction Identification of<br>those instructions cannot be the same.|8888161<br>(For the first instruction sent by<br>NONPSGSG (bank code 8888) on<br>16 November 2026)|
||3|End to End Identification|A reference to the related transaction|a.**Maximum of 16 Characters**(alpha numeric<br>only) allowed.<br>b. Reference exceeding 16 characters will<br>result in the Swift pacs.009 failing technical<br>validation with no Swift pacs.002 sent.<br>c. For information only.|01FUNDTRF161126|
||4|Interbank Settlement<br>Date|Intended settlement date of the<br>transaction|a. The value date must be the current value<br>date or future value date up to seven<br>calendar dates. Backdated transactions will<br>not be accepted.<br>b. Must be in format YYYY-MM-DD.|2026-11-16|
||5|Instructing Agent|Sender’s Swift BIC|Must be the MEPS+ Non-Participant’s valid Swift<br>BIC.|NONPSGSGXXX|
||6|Instructed Agent|Receiver’s Swift BIC|Must be MAS’ Swift BIC.|MASGSGSGXXX|

<!-- page 3 -->

|**Section in Swift**|**S/N**|**Mandatory Fields in**<br>**Swift pacs.009**<br>**Required by MAS**|**Usage Description**|**Usage Requirements**|**Example**|
|---|---|---|---|---|---|
|**Payload/Message**|7|Debtor|The ordering institution when other than<br>the Sender/Instructing Agent of the<br>message.|a.**Always**use the “Name” and “Address Line”<br>fields.<br>b.**Do NOT use BICFI**field as this will cause the<br>Swift pacs.009 to be rejected by MAS.|THE NONP BANK LTD,<br>SINGAPORE<br>or<br>NONPSGSGXXX|
||i|_Name +_||a. Value to be populated in the “Name” field can<br>be the Name or the Swift BIC of the Non-<br>participant.<br>b.**Maximum of 35 Characters**(including space)<br>if “Name” is used. Name exceeding 35<br>characters will result in the Swift pacs.009<br>failing technical validation with no Swift<br>pacs.002 sent.<br>c. Unstructured, Hybrid and Structured address<br>formats are accepted.||
||ii|_Postal Address_||**Unstructured address format:**<br>Populate the following mandatory field:<br>**a. Address Line 1** <br>**Maximum of 35 Characters**. Each Address<br>line exceeding 35 characters will result in the<br>Swift pacs.009 failing technical validation with<br>no Swift pacs.002 sent.|**Unstructured address**<br>**format:**<br>**a. Address Line 1**=<br>NOTPROVIDED|
|||||**Hybrid address format:**<br>Populate the following mandatory fields:<br>**a. Town Name**<br>**b. Country Code**<br>**c. Address Line 1 and/or 2**.<br>**Maximum of 35 Characters**. Each Address<br>line exceeding 35 characters will result in the<br>Swift pacs.009 failing technical validation with<br>no Swift pacs.002 sent.|**Hybrid address format:**<br>**a. Town Name**= SINGAPORE<br>**b. Country Code**= SG<br>**c. Address Line 1**= 10 MARINA<br>VIEW LEVEL 31-02<br>**d. Address Line 2**= ASIA<br>SQUARE TOWER 1<br>S(018960)|

<!-- page 4 -->

|**Section in Swift**|**S/N**|**Mandatory Fields in**<br>**Swift pacs.009**<br>**Required by MAS**|**Usage Description**|**Usage Requirements**|**Example**|
|---|---|---|---|---|---|
|**Payload/Message**||||**Structured address format:**<br>Populate the following mandatory fields:<br>**a. Town Name**<br>**b. Country Code**<br>**_Note:_**_The Postal Address details in your_<br>_pacs.009 will_**_not_** _be mapped and passed on_<br>_to the agent bank of the payee._|**Structured address format:**<br>a.**Town Name**= SINGAPORE<br>b.**Country Code**= SG|
||8|Debtor Account|MEPS+ Current Account of the<br>Sender/Instructing Agent which the funds<br>will be debited from.|Must be the MEPS+ Non-Participant’s 8-digit<br>CAS Current Account number.|88880100|
||9|Creditor Agent|The financial institution, when other than<br>the Receiver, which will pay or credit the<br>beneficiary institution.|a. Use BICFI and not Name field.<br>b. Must be the Swift BIC of a valid MEPS+<br>participant.|ZYBWSGSGXXX<br>(MEPS+ participant)|
||10<br>i|Creditor<br>_BIC_**_(Preferred)_**|The financial institution which has been<br>designated as the ultimate recipient of the<br>funds being transferred.|a. As this MAS on-behalf funds transfer is not a<br>third-party payment, always use BICFI unless<br>the financial institution is NOT a Swift<br>member.<br>b. Note if both Swift BIC and Name fields are<br>populated, Swift BIC will take precedence for|NONPSGSGXXX|
||ii|_OR   Name    +_||processing.<br>c.**Maximum of 35 Characters**(including<br>space) if “Name” is used. Name exceeding<br>35 characters will result in the Swift pacs.009<br>failing technical validation with no Swift<br>pacs.002 sent.<br>d. Unstructured, Hybrid and Structured address<br>formats are accepted if NAME field is used.|THE NONP BANK LTD,<br>SINGAPORE|

<!-- page 5 -->

|**Section in Swift**|**S/N**|**Mandatory Fields in**<br>**Swift pacs.009**<br>**Required by MAS**|**Usage Description**|**Usage Requirements**|**Example**|
|---|---|---|---|---|---|
||iii|_Postal Address_||**Unstructured address format:**<br>Populate the following mandatory field:<br>**a. Address Line 1** <br>**Maximum of 35 Characters**. Each Address<br>line exceeding 35 characters will result in the<br>Swift pacs.009 failing technical validation with<br>no Swift pacs.002 sent.<br>**Hybrid address format:**<br>Populate the following mandatory fields:<br>**a. Town Name**<br>**b. Country Code**<br>**c. Address Line 1 and/or 2**.<br>**Maximum of 35 Characters**. Each Address<br>line exceeding 35 characters will result in the<br>Swift pacs.009 failing technical validation with<br>no Swift pacs.002 sent.<br>**Structured address format:**<br>Populate the following mandatory fields:<br>**a. Town Name**<br>**b. Country Code**<br>**_Note:_**_The Postal Address details in your_<br>_pacs.009 will_**_not_** _be mapped and passed on to_<br>_the agent bank of the payee._|**Unstructured address**<br>**format:**<br>**a. Address Line 1**=<br>NOTPROVIDED<br>**Hybrid address format:**<br>**a. Town Name**= SINGAPORE<br>**b. Country Code**= SG<br>**c. Address Line 1**= 10 MARINA<br>VIEW LEVEL 31-02<br>**d. Address Line 2**= ASIA<br>SQUARE TOWER 1<br>S(018960)<br>**Structured address format:**<br>**a. Town Name**= SINGAPORE<br>**b. Country Code**= SG|
||11|Creditor Account|Account Number of the Creditor /ultimate<br>recipient of the funds held with the<br>Creditor Agent.|This is an optional field for the Creditor Agent/<br>the agent bank’s usage.|123-456-7890|
||12|Instruction For Next<br>Agent|Specified value required by MAS for<br>processing of the MEPS+ Non-<br>Participant’s Fund Transfer.|a. Failure to populate this field will result in the<br>Swift pacs.009 being rejected by MAS.<br>Line 1 must be populated with EXACT value<br>“/REC/NONP TRF” or the Swift pacs.009 will be<br>rejected by MAS.|/REC/NONP TRF|

<!-- page 6 -->

2. The MEPS+ Non-Participant shall be responsible for monitoring the Swift pacs.002 Acknowledgment message sent by MAS in response to the Swift pacs.009 Fund Transfer Instruction(s).

3. Upon successful processing of the Swift pacs.009 Fund Transfer Instruction(s), the MEPS+ Non-Participant will receive a Swift pacs.002 as follows:

|**S/N**|**Swift pacs.002**<br>**Field Tag/Name**|**Usage Description**|**Usage Requirements**|**Example**|
|---|---|---|---|---|
|**Trans**|**action and Status <T**|**xInfAndSts>**|||
|1|OrgnlMsgId|Original Message<br>Identification|Contains value from the “Message Identification”<br>field of the Swift pacs.009 sent by the MEPS+ Non-<br>Participant.|FUNDTRF-REF-1|
|2|OrgnlInstrId|Original Instruction<br>Identification|Contains value from the “Instruction Identification”<br>field of the Swift pacs.009 sent by the MEPS+ Non-<br>Participant.|8888161|
|3|OrgnlEndToEndId|Original End-To-End<br>Identification|Contains value from the “End To End Identification”<br>field of the Swift pacs.009 sent by the MEPS+ Non-<br>Participant.|01FUNDTRF161126|
|4|OrgnlUETR|Original UETR|Contains value from the UETR of the Swift pacs.009<br>sent bythe MEPS+ Non-Participant.|a85f1801-130b-4f7d-ac7b-4de982c16674|
|5|TxSts|Transaction Status|Specifies the status of the transaction, in code form.|**ACSP**<br>(Accepted Settlement In Progress)|
|6|InstgAgt|InstructingAgent|Sender of the Swiftpacs.002|MASGSGSGXXX|
|7|InstdAgt|Instructed Agent|Receiver of the Swift pacs.002|NONPSGSGXXX|

<!-- page 7 -->

4. For unsuccessful processing of the Swift pacs.009 Fund Transfer Instruction(s), the MEPS+ Non-Participant will receive a Swift pacs.002 as follows:

|**S/N**|**Swift pacs.002**<br>**Field Tag/Name**|**Usage Description**|**Usage Requirements**|**Example**|
|---|---|---|---|---|
|**Trans**<br>|<br>**action and Status <TxI**<br>|**nfAndSts>**<br>|“ ”||
|1|OrgnlMsgId|Original Message Identification|Contains value from the Message Identification<br>field of the Swift pacs.009 sent by the MEPS+ Non-<br>Participant.|FUNDTRF-REF-1|
|2|OrgnlInstrId|Original Instruction<br>Identification|Contains value from the “Instruction Identification”<br>field of the Swift pacs.009 sent by the MEPS+ Non-<br>Participant.|8888161|
|3|OrgnlEndToEndId|Original End-To-End<br>Identification|Contains value from the “End To End Identification”<br>field of the Swift pacs.009 sent by the MEPS+ Non-<br>Participant.|01FUNDTRF161126|
|4|OrgnlUETR|Original UETR|Contains value from the UETR of the Swift pacs.009<br>sent bythe MEPS+ Non-Participant.|a85f1801-130b-4f7d-ac7b-4de982c16674|
|5|TxSts|Transaction Status|Specifies the status of the transaction, in code form.|**RJCT**<br>(Rejected)|
|6|Rsn|Reason (Code)|Contains details of the Error code for the rejection|ERR004|
|7|InstgAgt|InstructingAgent|Sender of the Swiftpacs.002|MASGSGSGXXX|
|8|InstdAgt|Instructed Agent|Receiver of the Swift pacs.002|NONPSGSGXXX|

<!-- page 8 -->

5. The list of Error Codes (i.e. Reason Code in pacs.002) found in Swift pacs.002 sent by MAS for MEPS+ Non-Participant’s Swift pacs.009 Fund Transfer Instruction(s) with unsuccessful processing is as follows:

|**S/N**|**Data Validation**|**Error Codes**|
|---|---|---|
|1.|Duplicate Swift message (based on the first 7 characters in Swift pacs.009**Instruction Identification**<br>**field**and**Interbank** **Settlement Date**field).|ERR004|
|2.|BAH(**From**)field in Swiftpacs.009 must not be aparticipant in MEPS+.|ERR006|
|3.|BAH(**From**)in Swiftpacs.009 status must be active.|ERR007|
|4.|8-digit account number in Swift pacs.009**Debtor Account Identification**field must belong to the<br>Sender.|ERR008|
|5.|8-digit account number in Swift pacs.009**Debtor Account Identification**field must be an active<br>Current Account number.|ERR009|
|6.|8-digit account number in Swift pacs.009**Debtor Account Identification**field must be a default<br>Current Account number.|ERR010|
|7.|Swiftpacs.009**Creditor Agent**BICFI field must be aparticipant in MEPS+.|ERR011|
|8.|Swiftpacs.009**Creditor Agent**BICFI field status must be an activeparticipant in MEPS+.|ERR012|
|9.|Swiftpacs.009**Instruction for Next Agent**field must be “/REC/NONP TRF”.|ERR013|
|10.|Swift pacs.009**Interbank Settlement Date**field must be current value date (T) or up to future value<br>date(T+7).|ERR014|
|11.|Swiftpacs.009**Interbank Settlement Date**field must be a Business Day.|ERR015|
|12.|Swiftpacs.009**Debtor**field must be usingName and Address Line and not BICFI.|ERR016|
|13.|Swift pacs.009**Creditor Agent**field must be using BICFI and not Name and Address Line.|ERR017|
