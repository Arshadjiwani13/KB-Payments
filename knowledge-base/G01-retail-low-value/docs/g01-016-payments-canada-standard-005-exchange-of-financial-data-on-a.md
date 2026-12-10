---
document_id: g01-016
title: 'Payments Canada — Standard 005: Exchange of Financial Data on AFT Files (2026)'
group: G01
group_title: Retail Low-Value Payments
also_in:
- G07
source: Payments Canada (Canadian Payments Association)
regulator: PAYCA
jurisdiction: CA
doc_type: standard
tier: 1A
status: in-force
effective_date: '2026'
licence: public
source_url: https://www.payments.ca/sites/default/files/standard005eng.pdf
format: pdf
page_count: 50
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 30a2cbc874e4aeec6dbe05c168a40f941e2967b39b43ae93496e533e4b199194
converter: pymupdf4llm/2.0
tags:
- ca
- g01
- payca
- standard
---

# Payments Canada — Standard 005: Exchange of Financial Data on AFT Files (2026)

> **Publisher:** Payments Canada (Canadian Payments Association) · **Jurisdiction:** CA · **Type:** standard · **Tier:** 1A · **Status:** in-force · **Date:** 2026  
> **Source:** <https://www.payments.ca/sites/default/files/standard005eng.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 50 · **Original:** [g01-016-payments-canada-standard-005-exchange-of-financial-data-on-a.pdf](../originals/g01-016-payments-canada-standard-005-exchange-of-financial-data-on-a.pdf)  
> CPA-005 fixed-length AFT file format (header, logical records, transaction codes, returns)

---

<!-- page 1 -->

# **CANADIAN PAYMENTS ASSOCIATION ASSOCIATION CANADIENNE DES PAIEMENTS**

# **STANDARD 005**

**STANDARDS FOR THE EXCHANGE OF FINANCIAL DATA ON AFT FILES**

© 2026 CANADIAN PAYMENTS ASSOCIATION 2026 ASSOCIATION CANADIENNE DES PAIEMENTS This Rule is copyrighted by the Canadian Payments Association. All rights reserved, including the right of reproduction in whole or in part, without express written permission by the Canadian Payments Association. By publication of this standard, no position is taken with respect to the intellectual property rights of any person or entity.  The CPA does not assume any liability to any person or entity for compliance with this standard, including liability (which is denied) if compliance with the standard infringes or is alleged to infringe the intellectual property rights of any person or entity. Payments Canada is the operating brand name of the Canadian Payments Association (CPA).  For legal purposes we continue to use “Canadian Payments Association” (or the Association) in these rules and in information related to rules,  by-laws, and standards.

<!-- page 2 -->

## **Standard 005 - Standards for the Exchange of Financial Data on AFT Files**

## **Implementation and Revisions**

## **Implemented**

February 7, 1983

### **Amendments Pre-November 2003**

October 14, 1987, September 1988, September 20, 1989, March 21, 1990, March 27, 1991, June 14, 1991, November 20, 1991, March 25, 1992, May 13, 1992, September 23, 1992, November 18, 1992, May 20, 1993, March 31, 1994, November 19, 1994, March 23, 1995, January 22, 1996, March 1, 1996, March 25, 1996, July 15, 1996, November 25, 1996, April 7, 1997, July 14, 1997, December 1, 1997, April 9, 1998, May 11, 1998, July 18, 1998, September 14, 1998, December 7, 1998, February 1, 1999, March 4, 1999, March 15, 1999, April 3, 1999, April 5, 1999, April 8, 1999, October 7, 1999, January 17, 2000, April 8, 2000, May 25, 2000, July 24, 2000, October 5, 2000, December 4, 2000, March 22, 2001, June 4, 2001, November 29, 2001, January 28, 2002, April 15, 2002, July 15, 2002, November 25, 2002, November 28, 2002, January 27, 2003, May 5, 2003, June 1, 2003

## **Amendments Post-November 2003**

1. November 27, 2003 and January 27, 2004

2. Section E, Logical Record Type “A”, approved by the Board May 27, 2004, effective September 20, 2004.

3. Section E, Appendix I, revised definition of “Originator Identification”, approved by the General Manager, effective June 15, 2005.

4. Section E, Appendix 2, addition of new transaction code approved by the Board June 15, 2005, effective August 15, 2005.

5. Section E, Appendix 2, addition of two new AFT transaction codes; Section F, Appendix 1, change in file transmission times for CIBC; approved by the President, effective February 23, 2006.

6. Section E, Appendix 2, reservation of range 600-620 for Provincial, Local and Municipal Government use only, approved by the President, effective June 15, 2006.

7. Section E, Appendix 3, removal of Bank of Canada as a participant in the AFT Exchange Points. Approved by the President, effective April 21, 2008.

8. Amendments to Section E, Appendix 2, Page 4 changing referenced Rule H1 section numbers as a result of revisions to Rule H1 approved by the Board on February 21, 2008, effective June 20, 2008.

9. Amendments to accommodate the Data Transmission Network Migration project and to Section D, Appendix 1 to clarify that the Payor/Payee field of an AFT credit or debit transaction are for information purposes only, approved by the Board June 12, 2008, effective August 18, 2008.

10. Amendments to accommodate the elimination of Returned Item Vouchers, approved by the Board October 11, 2007, effective October 20, 2008.

<!-- page 3 -->

## **Standard 005 - Standards for the Exchange of Financial Data on AFT Files**

## **Implementation and Revisions (continued)**

11. RIV clarification amendments, approved by the Board November 27, 2008, effective January 26, 2009.

12. Amendments to Section D, Appendix 2 to add two new transaction codes (273 and 274), approved by the Board March 26, 2009, effective April 6, 2009.

13. Amendment to Section D, Appendix 2 to add a new transaction code (613), approved by the Board June 11, 2009, effective August 10, 2009.

14. Amendment to replace references to “General Manager” with “President”, consequential to amendments to the _Canadian Payments Act_ (Bill C-37) that came into effect on March 1, 2010.

15. Amendments to Section D, Appendix 2 to add a new transaction code (614) and editorial changes approved by the Board March 25, 2010, effective May 25, 2010.

16. Amendments to Section D, Appendix 2 to add new transactions codes (615 & 616), approved by the Board March 24, 2011, effective June 6, 2011.

17. Amendments to Section E to remove specific data transmission requirements and reference external documentation, approved by the Board May 26, 2011, effective July 25, 2011.

18. Amendments to Section D, Appendix 2 to change 3 existing transaction codes (302, 320 and 715), approved by the Board October 5, 2011, effective December 5, 2011.

19. Amendment to Section D, Appendix 2 to add a new transaction code (617), approved by the Board October 11, 2012, effective December 10, 2012.

20. Amendment to Section D, Appendix 2 to add a new transaction code (731), approved by the Board June 25, 2014, effective July 25, 2014.

21. Amendments to move Appendix 2, Section D to a new Standard 007, approved by the Board February 18, 2016, effective April 18, 2016.

22. Amendments to Section E to clarify Value 61, approved by the Board September 28, 2017, effective November 27, 2017.

23. Amendments to update the names and definitions of various terms in the Data Element Dictionary and applicable Logical Record layouts and to add illustration tables containing sample inputs to relevant logical records. Approved by the Board May 23, 2024, effective July 22, 2024.

24. Amendments to Section D, Appendix I to remove reference to post dated transactions as a result of revisions to Rule F1. Approved by the Board September 24, 2026, effective November 23, 2026.

<!-- page 4 -->

**Page 1**

## **<u>STANDARDS FOR THE EXCHANGE OF FINANCIAL DATA ON AFT FILES</u>**

|**TABLE OF CONTENTS**<br> **Page**|
|---|
|**A**<br>**INTRODUCTION**<br>|
|Scope  …  1<br>|
|Notice of Revision   … 1|
|Use of Standard   … 1<br>|
|Organization   … 1|
|**B**<br>**FILE STRUCTURE**|
|Character Code   … 1|
|Record Length   … 1|
|Block Length   … 1|
|File Structure  … 1|
|**C**<br>**SUPPORT DOCUMENTATION STANDARDS**|
|Summary of Data Delivered   … 1|
|Appendix 1 - Example of Summary of Data Delivered|
|**D**<br>**LOGICAL RECORD STANDARDS**|
|Logical Record Types   … 1|
|Composition of Logical Record   … 2|
|Combinations   … 2|
|Data Element Characteristics   … 2|
|File Rejection   … 2|
|Dating of Transactions   … 3|
|Logical Record Type A   … 4|
|Logical Record Type C   … 5|
|Logical Record Type D   … 7|
|Logical Record Type E   … 9|
|Logical Record Type F   … 11|
|Logical Record Type I   … 13|
|Logical Record Type J   … 16|
|Logical Record Type S   … 19|
|Logical Record Type U   … 20|
|Logical Record Type V   … 21|
|Logical Record Type Z   … 22|
|Appendix 1 - Data Element Dictionary|
|Appendix 2 - Summary of Rules for Data Elements of Logical Record Types C, D, E, F, I and J|

## **E DATA TRANSMISSION STANDARDS**

Adherence to Service Level Description and Certificate Policy and Practices for the CPA Public Key Infrastructure   … 1

<!-- page 5 -->

## **<u>INTRODUCTION</u>**

## **SCOPE**

1. This standard addresses the exchange of financial data by data transmission.

## **NOTICE OF REVISION**

2. Each revision to this Standard shall only become effective subsequent to a notice providing an interval of time subject to mutual agreement.

## **USE OF STANDARD**

3. This Standard shall be read in conjunction with the F Rules of the CPA Rules Manual.  In developing this Standard, the requirements of the Originating Direct Clearer of payment transactions have been emphasized; however, editing remains the prerogative of the Receiving Direct Clearer of these transactions.

## **ORGANIZATION**

4. This standard has been organized into six Sections as follows:

   - **A Introduction**

   - **B File Structure**

This Section defines the file structure of AFT files.

- **C Support Documentation Standards**

This Section specifies the support documentation to be used and gives examples of document layout.

## **D Logical Record Standards**

This Section, intended to define a complete and comprehensive set of rules for the contents of logical records, is further subdivided as follows:

- Overall logical record composition;

- Logical record layout by type of record; and

- Data Element Dictionary

## **E Data Transmission Standards**

<!-- page 6 -->

## **<u>FILE STRUCTURE</u>**

## **CHARACTER CODE**

1. The Extended Binary Coded Decimal Interchange Code (EBCDIC) shall be used.

## **RECORD LENGTH**

2. For Logical Record Type A, C, D, E, F, I, J, and Z the record length shall consist of 1464 characters.  For Logical Record Types S, U, and V the record length shall consist of 208 characters.

## **BLOCK LENGTH**

3. For Logical Record Types A, C, D, E, F, I, J, and Z the blocks length shall consist of 1464 characters.  For Logical Record Types S, U, and V the blocks length shall consist of 208 characters.

## **FILE STRUCTURE**

4. The first and last logical record of any file shall be Logical Record Types "A" and "Z" respectively, for Logical Record Types "C", "D", "E", "F", "I" and "J". The first and last logical record of any file shall be Logical Record Types "U" and "V" respectively for Logical Record Type "S".  All other logical records shall be formatted and segmented as specified in Section D, "Logical Record Standards".  Logical Record Types "S", "U" and "V" shall be presented on a separate file.

<!-- page 7 -->

## **<u>SUPPORT DOCUMENTATION STANDARDS</u>**

## **SUMMARY OF DATA DELIVERED**

1. For each intermember file it delivers, the Originating Direct Clearer will provide the Processing Direct Clearer with a Summary of Data Delivered (see Section C, Appendix 1) which will accompany the file when sent to the Processing Direct Clearer.  The Summary indicates the total number and dollar amount of the transactions for each transaction date. When debits, credits and error corrections are contained in the same file, separate totals are shown for each.

<!-- page 8 -->

## **<u>EXAMPLE OF SUMMARY OF DATA DELIVERED</u>**

**TO - DIRECT CLEARER B (PROCESSING DIRECT CLEARER)**

**FROM - DIRECT CLEARER A (ORIGINATING DIRECT CLEARER)**

### **SUMMARY OF DATA DELIVERED**

File Creation No. 9999 File Creation Date YYDDD

|**PAYMENT DETAILS**|**DEBIT**|**S**|**CRE**|**DITS**|
|---|---|---|---|---|
|**Transaction**|**Number**|**(Due to)**<br>**Am**|**ount Number**|**(Due from)**<br>**Amount**|
|**Date:**<br>June. 23|99,999,999|$999,999,999.99|||
|June. 24|99,999,999|$999,999,999.99|99,999,999|$999,999,999.99|
|June. 25|99,999,999|$999,999,999.99|||
|**SUB TOTAL**|99,999,999|$999,999,999.99|99,999,999|$999,999,999.99|
|**ERROR CORR**|**ECTION DETAIL**|**S**|||
|June. 21|99,999,999|$999,999,999.99|||
|June. 22|99,999,999|$999,999,999.99|||
|**SUB TOTAL**|99,999,999|$999,999,999.99|99,999,999|$999,999,999.99|
|**TOTALS**|99,999,999|$999,999,999.99|99,999,999|$999,999,999.99|
|**TOTAL REJEC**|**TS**99,999,999||||

**------,------,------,------**

<!-- page 9 -->

## **<u>LOGICAL RECORD TYPES</u>**

Record types currently authorized for use in intermember exchange are: A, C, D, E, F, I, J, S, U, V, Z for credit, PAD, error correction and returned items, and notice of change, within the meaning of the “F Rules” and Rule H1.

<!-- page 10 -->

## **<u>LOGICAL RECORD STANDARDS</u>**

## **COMPOSITION OF LOGICAL RECORDS**

1. (a) All logical records shall contain a Logical Record Type ID and a Logical Record Count.

   - (b) With the exception of control records (Logical Record Types “A”, “U”, “V” and “Z”), each logical record shall contain the information necessary to describe one or more transactions.  The space required to record the pertinent data for any one transaction shall be contained in a single "segment" of a logical record. While a logical record may contain more than one segment, all segments in that record shall have the same length and format.

   - (c) In a logical record, where one or more of the segments is not needed, the unused segments shall be initialized entirely to spaces.  Where a blank segment is encountered in a logical record, all subsequent segments in that record must be blank.

   - (d) Where a logical record contains one or more unused segments this does not preclude the occurrence of the same Logical Record Type later in the file.

## **COMBINATIONS**

2. The following logical record types may be intermixed on any one file:

## CDEFIJ

## **DATA ELEMENT CHARACTERISTICS**

3. All unused data elements in a used segment have an initial value of zeros (if numeric) or spaces (if alphanumeric).  Numeric data elements will be right justified and zero filled. Alphanumeric data elements need not be justified, but must be space filled. Alphanumeric data elements may include hyphens and dashes.

## **FILE REJECTION**

4. (a) A file will be rejected if it is unreadable.

   - (b) The following reasons constitute cause for rejection of a readable file.

      - i) Missing “A” or “U” record; ii) Missing “Z” or “V” record; iii) The file is out of balance; and/or, iv) Presence of an invalid data element as specified in Section D, Appendix 1, Data Element Dictionary;

      - v) Invalid intermixing of logical record types subject to Section D, paragraph 2 of this document; and/or

      - vi) File originates from a defaulting Direct Clearer.

   - (c) It is the option of the Processing Direct Clearer to stop processing a file upon identifying any reason for rejecting the file.

<!-- page 11 -->

## **<u>LOGICAL RECORD STANDARDS (Cont'd)</u>**

(d) The File Creation Number of a rejected file must be accounted for by the originator to enable the Processing Direct Clearer to ensure that all files have been accepted.

## **DATING OF TRANSACTIONS**

5. (a) Transactions with differing transaction dates may be on the same file subject to intermember lead time requirements and settlement procedures.

   - (b) Dating of transactions shall be subject to the specific rules pertaining to the logical record type being exchanged.

   - (c) For conformity in processing, any transaction bearing a date which falls on a nonbusiness day shall be presumed to be dated the next business day.

<!-- page 12 -->

## **<u>LOGICAL RECORD TYPE "A"</u>**

**Purpose:** To provide file identification and control information; must be the first logical record in each file and must occur only once within the file.

All data elements are mandatory and must be valid or the file will be rejected.

|Data<br>Element|Character|Data<br>Element||Data<br>Element|
|---|---|---|---|---|
|Number|Position|Size|Contents|Name|
|01|1|1|"A"|Logical Record Type ID|
|02|2-10|9|"000000001"|Logical Record Count|
|03|11-20|10|Alphanumeric|Originator's ID|
|04|21-24|4|Numeric|File Creation No.|
|05|25-30|6|Numeric|Creation Date|
|06|31-35|5|Numeric|Destination Data Centre|
|07|36-55|20|Alphanumeric|Reserved Customer-<br>Direct Clearer|
|||||Communication area|
|08|56-58|3|Alphanumeric|Currency Code<br>Identifier|
|09|59-1464|1406|Alphanumeric|Filler|

Refer to Section D, Appendix 1, Data Element Dictionary, for further definition and checking criteria of each data element.

<!-- page 13 -->

## **<u>LOGICAL RECORD TYPE "C"</u>**

|**Purpose:**|To record "d|eposit" data.|||
|---|---|---|---|---|
|Data||Data||Data|
|Element<br>Number|Character<br>Position|Element<br>Size|Contents|Element<br>Name|
|01|1|1|"C"|Logical Record Type ID|
|02|2-10|9|Numeric|Logical Record Count|
|03|11-24|14|Alphanumeric|Origination Control Data|
|Segment One|||||
|04|25-27|3|Numeric|Transaction Type|
|05|28-37|10|Numeric|Amount|
|06|38-43|6|Numeric|Date Funds to be<br>Available|
|07|44-52|9|Numeric|Institutional<br>Identification No.|
|08|53-64|12|Alphanumeric|Payee Account No.|
|09|65-86|22|Numeric|Item Trace No.|
|10|87-89|3|Numeric|Stored|
|||||Transaction Type|
|11|90-104|15|Alphanumeric|<br>Originator's Short Name|
|12|105-134|30|Alphanumeric|Payee Name|
|13|135-164|30|<br>Alphanumeric|<br>Originator's Long Name|
|14|165-174|10|Alphanumeric|Originating Direct<br>Clearer's User's ID|
|15|175-193|19|Alphanumeric|Originator's<br>Cross Reference No.|
|16|194-202|9|Numeric|Institutional ID Number<br>for Returns|
|17|203-214|12|Alphanumeric|Account No. for Returns|
|18|215-229|15|<br>Alphanumeric|Originator's Sundry<br>Information|
|19|230-251|22|Alphanumeric|Filler|
|20|252-253|2|<br>Alphanumeric|Originator-Direct<br>Clearer Settlement<br>code|
|21|254-264|11|Numeric|Invalid Data Element<br>I.D.|

Data Element <u>Name</u> Logical Record Type ID Logical Record Count Origination Control Data

## <u>Segments Two through Six (same format as Segment One)</u>

## 265-1464

Refer to Section D, Appendix 1, Data Element Dictionary, for further definition and checking criteria for each data element.

<!-- page 14 -->

The following table illustrates sample input for a segment of a Logical Record Type C.

|**Data Element Name**|**Contents**|**Examples**|
|---|---|---|
|Transaction Type|Numeric|200|
|Amount|Numeric|0000030000|
|Date Funds to be Available|Numeric|023274|
|Institutional Identification<br>No.|Numeric|061400152|
|Payee Account No.|Alphanumeric|__4004777777|
|Item Trace No.|Numeric|0032004201545211176012|
|Stored Transaction Type|Numeric|000|
|Originator's Short Name|Alphanumeric|_____CANADIANCO|
|Payee Name|Alphanumeric|_____________________Tim_Jones|
|Originator's Long Name|Alphanumeric|_____CANADIAN_COMPUTER_COMPANY|
|Originating Direct Clearer's<br>User's ID|Alphanumeric|TWCMS10201|
|Originator's Cross<br>Reference No.|Alphanumeric|_____________AR0545|
|Institutional ID Number for<br>Returns|Numeric|000410202|
|Account No. for Returns|Alphanumeric|_01111122222|
|Originator's Sundry<br>Information|Alphanumeric|07734567ACJ234H|
|Filler|Alphanumeric|________________|
|Originator-Direct Clearer<br>Settlement code|Alphanumeric|__|
|Invalid Data Element ID|Numeric|00000000000|

<!-- page 15 -->

## **<u>LOGICAL RECORD TYPE "D"</u>**

|**Purpose:**|To record "pr|e-authorized debit"|payment item data.||
|---|---|---|---|---|
|Data||Data||Data|
|Element|Character|Element||Element|
|Number|Position|Size|Contents|Name|
|01|1|1|"D"|Logical Record Type ID|
|02|2-10|9|Numeric|Logical Record Count|
|03|11-24|14|Alphanumeric|Origination Control Data|
|Segment One|||||
|04|25-27|3|Numeric|Transaction Type|
|05|28-37|10|Numeric|<br>Amount|
|06|38-43|6|Numeric|Due Date|
|07|44-52|9|Numeric|Institutional|
|||||Identification No.|
|08|53-64|12|Alphanumeric|Payor Account No.|
|09|65-86|22|Numeric|Item Trace No.|
|10|87-89|3|Numeric|Stored Transaction<br>Type|
|11|90-104|15|Alphanumeric|Originator's Short Name|
|12|105-134|30|Alphanumeric|Payor Name|
|13|135-164|30|<br>Alphanumeric|<br>Originator's Long Name|
|14|165-174|10|Alphanumeric|Originating Direct<br>Clearer's User's ID|
|15|175-193|19|Alphanumeric|Originator's Cross<br>Reference No.|
|16|194-202|9|Numeric|Institutional ID Number<br>for Returns|
|17|203-214|12|Alphanumeric|Account No. for Returns|
|18|215-229|15|Alphanumeric|Originator's Sundry<br>Information|
|19|230-251|22|Alphanumeric|Filler|
|20|252-253|2|<br>Alphanumeric|Originator-Direct<br>Clearer Settlement<br>Code|
|21|254-264|11|Numeric|Invalid Data Element<br>I.D.|
|Segments Two|through Six (s<br>265-1464|ame format as Se|gment One)||

Refer to Section D, Appendix 1, Data Element Dictionary, for further definition and checking criteria of each element.

<!-- page 16 -->

The following table illustrates sample inputs for a segment of a Logical Record Type D.

|**Data Element Name**|**Contents**|**Examples**|
|---|---|---|
|Transaction Type|Numeric|370|
|Amount|Numeric|0000030000|
|Due Date|Numeric|023274|
|Institutional Identification<br>No|Numeric|061400152|
|Payor Account No|Alphanumeric|__4004777777|
|Item Trace No|Numeric|0032004201545211176012|
|Stored Transaction Type|Numeric|000|
|Originator's Short Name|Alphanumeric|_____CANADIANCO|
|Payor Name|Alphanumeric|_____________________Tim_Jones|
|Originator's Long Name|Alphanumeric|_____CANADIAN_COMPUTER_COMPANY|
|Originating Direct Clearer's<br>User's ID|Alphanumeric|TWCMS10201|
|Originator's Cross<br>Reference No.|Alphanumeric|AR0545_____________|
|Institutional ID Number for<br>Returns|Numeric|000410202|
|Account No. for Returns|Alphanumeric|_01111122222|
|Originator's Sundry<br>Information|Alphanumeric|0773456GHY7234K|
|Filler|Alphanumeric|______________________|
|Originator-Direct Clearer<br>Settlement Code|Alphanumeric|__|
|Invalid Data Element ID|Numeric|00000000000|

<!-- page 17 -->

## **<u>LOGICAL RECORD TYPE "E"</u>**

**Purpose:** To allow the originator to reverse "deposit" data, Logical Record Type "C".  These items are debit transactions.

|Data||Data||Data|
|---|---|---|---|---|
|Element|Character|Element||Element|
|Number|Position|Size|Contents|Name|
|01|1|1|"E"|Logical Record Type ID|
|02|2-10|9|Numeric|Logical Record Count|
|03|11-24|14|Alphanumeric|Origination Control Data|
|Segment One|||||
|* 04|25-27|3|Numeric|Transaction Type|
|* 05|28-37|10|Numeric|Amount|
|* 06|38-43|6|Numeric|Date Funds to be<br>Available|
|* 07|44-52|9|Numeric|Institutional<br>Identification No.|
|* 08|53-64|12|Alphanumeric|Payee Account No.|
|09|65-86|22|Numeric|Item Trace No.|
|* 10|87-89|3|Numeric|Stored Transaction<br>Type|
|* 11|90-104|15|Alphanumeric|Originator's Short Name|
|* 12|105-134|30|Alphanumeric|Payee Name|
|* 13|135-164|30|Alphanumeric|Originator's Long Name|
|* 14|165-174|10|Alphanumeric|Originating Direct<br>Clearer User's ID|
|* 15|175-193|19|Alphanumeric|Originator's Cross<br>Reference No.|
|* 16|194-202|9|Numeric|Institutional ID Number<br>for Returns|
|* 17|203-214|12|Alphanumeric|Account No. for Returns|
|* 18|215-229|15|Alphanumeric|Originator's Sundry<br>Information|
|**19|230-251|22|Numeric|Stored Item<br>Trace No.|
|* 20|252-253|2|Alphanumeric|Originator-Direct<br>Clearer Settlement<br>Code|
|* 21|254-264|11|Numeric|Invalid Data Element<br>No.|

## <u>Segments Two through Six (same format as Segment One)</u>

265-1464

Refer to Section D, Appendix 1, Data Element Dictionary, for further definition and checking criteria for each data element.

* Must be same as original transaction ("C" record)

** 19 contains Stored Item Trace No. found in 09 of "C" record.

<!-- page 18 -->

The following table illustrates sample inputs for a segment of a Logical Record Type E.

|**Data Element Name**|**Contents**|**Examples**|
|---|---|---|
|Transaction Type|Numeric|200|
|Amount|Numeric|0000030000|
|Due Date|Numeric|023274|
|Institutional Identification No|Numeric|061400152|
|Payee Account No|Alphanumeric|_04004777777|
|Item Trace No|Numeric|0032002209382917217398|
|Stored Transaction Type|Numeric|000|
|Originator's Short Name|Alphanumeric|_____CANADIANCO|
|Payee Name|Alphanumeric|_____________________Tim_Jones|
|Originator's Long Name|Alphanumeric|______CANADIAN_COMPUTER_COMPANY|
|Originating Direct Clearer's User's<br>ID|Alphanumeric|TWCMS10201|
|Originator's Cross Reference No.|Alphanumeric|_____________AR0545|
|Institutional ID Number for<br>Returns|Numeric|000410202|
|Account No. for Returns|Alphanumeric|_01111122222|
|Originator's Sundry Information|Alphanumeric|07734567ACJ234H|
|Stored Item Trace Number|Numeric|0032002201545211176012|
|Originator-Direct Clearer<br>Settlement Code|Alphanumeric|__|
|Numeric Invalid Data Element ID|Numeric|00000000000|

<!-- page 19 -->

## **<u>LOGICAL RECORD TYPE "F"</u>**

|**Purpose:**|To allow the<br>"D".  These it|originator to rev<br>ems are credit t|erse "pre-authorized de<br>ransactions.|bit" data, Logical Record Type|
|---|---|---|---|---|
|Data||Data||Data|
|Element|Character|Element||Element|
|Number|Position|Size|Contents|Name|
|01|1|1|"F"|Logical Record Type ID|
|02|2-10|9|Numeric|<br>Logical Record Count|
|03|11-24|14|Alphanumeric|Origination Control Data|
|Segment One|||||
|* 04|25-27|3|Numeric|Transaction Type|
|* 05|28-37|10|Numeric|Amount|
|* 06|38-43|6|Numeric|Due Date|
|* 07|44-52|9|Numeric|Institutional|
|||||Identification No.|
|* 08|53-64|12|Alphanumeric|Payor Account No.|
|09|65-86|22|<br>Numeric|<br>Item Trace No.|
|* 10|87-89|3|Numeric|Stored Transaction<br>Type|
|* 11|90-104|15|Alphanumeric|Originator's Short Name|
|* 12|105-134|30|Alphanumeric|Payor Name|
|* 13|135-164|30|Alphanumeric|Originator's Long Name|
|* 14|165-174|10|Alphanumeric|Originating Direct|
|||||Clearer User's ID|
|* 15|175-193|19|Alphanumeric|Originator's Cross<br>Reference No.|
|* 16|194-202|9|Numeric|Institutional ID Number<br>for Returns|
|* 17|203-214|12|Alphanumeric|Account No. for Returns|
|* 18|215-229|15|Alphanumeric|Originator's Sundry<br>Information|
|**19|230-251|22|Numeric|Stored Item<br>Trace No.|
|* 20|252-253|2|Alphanumeric|Originator-Direct<br>Clearer Settlement<br>Code|
|* 21|254-264|11|Numeric|Invalid Data Element|
|||||No.|
|Segments Two|through Six (s<br>265-1464|ame format as|Segment One)||

Refer to Section D, Appendix 1, Data Element Dictionary, for further definition and checking criteria of each data element.

* Must be same as original transaction ("D" record)

** 19 contains Stored Item Trace No. found in 09 of "D" record.

<!-- page 20 -->

The following table illustrates sample input for a segment of a Logical Record Type F.

|**Data Element Name**|**Contents**|**Examples**|
|---|---|---|
|Transaction Type|Numeric|370|
|Amount|Numeric|000003000|
|Due Date|Numeric|023274|
|Institutional Identification No|Numeric|061400152|
|Payor Account No.|Alphanumeric|_04004777777|
|Item Trace No.|Numeric|600560022008002510813|
|Stored Transaction Type|Numeric|000|
|Originator's Short Name|Alphanumeric|_____CANADIANCO|
|Payor Name|Alphanumeric|_____________________Tim_Jones|
|Originator's Long Name|Alphanumeric|_____CANADIAN_COMPUTER_COMPANY|
|Originating Direct Clearer User's<br>ID|Alphanumeric|TWCMS10201|
|Originator's Cross Reference No|Alphanumeric|AR0545_____________|
|Institutional ID Number for<br>Returns|Numeric|000295042|
|Account No. for Returns|Alphanumeric|_01111122222|
|Originator's Sundry Information|Alphanumeric|0773456GHY7234|
|Stored Item Trace No|Numeric|0032004201545211176012|
|Originator-Direct Clearer<br>Settlement Code|Alphanumeric|__|
|Invalid Data Element No.|Numeric|00000000000|

<!-- page 21 -->

## **<u>LOGICAL RECORD TYPE "I"</u>**

**Purpose:** To allow the Returning Institution to return "deposit" data, Logical Record Types "C" or "F".  "I" records are credit transactions.

|Data<br>Element|Character|Data<br>Element||Data<br>Element|
|---|---|---|---|---|
|Number|Position|Size|Contents|Name|
|01|1|1|"I"|Logical Record Type ID|
|02|2-10|9|Numeric|Logical Record Count|
|03|11-24|14|Alphanumeric|Origination Control Data|
|Segment One|||||
|04|25-27|3|Numeric|Transaction Type|
|* 05|28-37|10|Numeric|Amount|
|* 06|38-43|6|Numeric|Date Funds to be<br>Available|
|**07|44-52|9|Numeric|Institutional<br>Identification No.|
|**08|53-64|12|Alphanumeric|Payee Account No.|
|09|65-86|22|Numeric|Item Trace No.|
|**10|87-89|3|Numeric|Stored Transaction<br>Type|
|11|90-104|15|Alphanumeric|Originator's Short Name|
|12|105-134|30|Alphanumeric|Payee Name|
|13|135-164|30|Alphanumeric|Originator's Long Name|
|* 14|165-174|10|Alphanumeric|Originating Direct<br>Clearer's User ID|
|* 15|175-193|19|Alphanumeric|Originator's Cross<br>Reference No.|
|**16|194-202|9|Numeric|Stored<br>Institutional|
|||||Identification Number|
|**17|203-214|12|Alphanumeric|Original Account<br>Number|
|18|215-229|15|Alphanumeric|Originator's Sundry<br>Information|
|**19|230-251|22|Numeric|Stored Item<br>Trace No.|
|20|252-253|2|Alphanumeric|Originator-Direct<br>Clearer Settlement<br>Code|
|21|254-264|11|Numeric|Invalid Data Element<br>No.|

<u>Segments Two through Six (same format as Segment One)</u>

265-1464

Refer to Section D, Appendix 1, Data Element Dictionary, for further definition and checking criteria for each data element.

> * Must be same as original "C" or "F" record.

- ** The following fields must be identical to the original fields of the original item:

<!-- page 22 -->

|**Field #**|**Data Element Name**|**Original**<br>**Field #**|**Original Data Element Name**|
|---|---|---|---|
|07|Institutional<br>Identification No|16|Institutional ID Number for<br>Returns|
|08|Payee Account No.|17|Original Account Number|
|10|Stored Transaction Type|04|Transaction Type|
|16|Institutional ID Number<br>for Returns|07|Institutional Identification No.|
|17|Account No. for Returns|08|Payee Account No.|
|19|Stored Item Trace No.|09|Item Trace No.|

<!-- page 23 -->

The following table illustrates sample input for a segment of a Logical Record Type I.

|**Data Element Name**|**Contents**|**Examples**|
|---|---|---|
|Transaction Type|Numeric|922|
|Amount|Numeric|0000030000|
|Date Funds to be Available|Numeric|023286|
|Institutional Identification No.|Numeric|000410202|
|Payee Account No.|Alphanumeric|011111122222|
|Item Trace No.|Numeric|0032004201545211199051|
|Stored Transaction Type|Numeric|200|
|Originator's Short Name|Alphanumeric|_____CANADIANCO|
|Payee Name|Alphanumeric|_____________________Tim_Jones|
|Originator's Long Name|Alphanumeric|_____CANADIAN_COMPUTER_COMPANY|
|Originating Direct Clearer's<br>User's ID|Alphanumeric|TWCMS10201|
|Originator's Cross Reference<br>No.|Alphanumeric|00852224|
|Stored Institutional<br>Identification Number|Numeric|061400152|
|Original Account Number|Alphanumeric|004004777777|
|Originator's Sundry Information|Alphanumeric|_______________|
|Stored Item Trace No.|Numeric|003200420154521117601|
|Originator-Direct Clearer<br>Settlement code|Alphanumeric|__|
|Invalid Data Element ID|Numeric|00000000000|

<!-- page 24 -->

## **<u>LOGICAL RECORD TYPE "J"</u>**

**Purpose:** To allow the Returning Institution to return "debit" data, Logical Record Types "D" or "E".  "J" records are debit transactions.

|Data||Data||Data|
|---|---|---|---|---|
|Element|Character|Element||Element|
|Number|Position|Size|Contents|Name|
|01|1|1|"J"|Logical Record Type ID|
|02|2-10|9|Numeric|Logical Record Count|
|03|11-24|14|Alphanumeric|Origination Control Data|
|Segment One|||||
|04|25-27|3|Numeric|Transaction Type|
|* 05|28-37|10|Numeric|Amount|
|* 06|38-43|6|Numeric|Due Date|
|**07|44-52|9|Numeric|Institutional<br>Identification No.|
|**08|53-64|12|Alphanumeric|Payor Account No.|
|09|65-86|22|Numeric|Item Trace No.|
|**10|87-89|3|Numeric|Stored Transaction<br>Type|
|11|90-104|15|Alphanumeric|Originator's Short Name|
|12|105-134|30|Alphanumeric|Payor Name|
|13|135-164|30|Alphanumeric|Originator's Long Name|
|* 14|165-174|10|Alphanumeric|Originating Direct<br>Clearer's User ID|
|* 15|175-193|19|Alphanumeric|Originator's Cross<br>Reference No.|
|**16|194-202|9|Numeric|Stored Institutional<br>Identification Number|
|**17|203-214|12|Alphanumeric|Original Account<br>Number|
|18|215-229|15|Alphanumeric|Originator's Sundry<br>Information|
|**19|230-251|22|Numeric|Item Trace No.<br>for D or E record|
|20|252-253|2|Alphanumeric|Originator-Direct<br>Clearer Settlement<br>Code|
|21|254-264|11|Numeric|Invalid Data Element<br>No.|

<u>Segments Two through Six (same format as Segment One)</u> 265-1464

Refer to Section D, Appendix 1, Data Element Dictionary, for further definition and checking criteria for each data element.

- Must be same as original "D" or "E" record.

- ** The following fields must be identical to the original fields of the original item:

<!-- page 25 -->

|**Field #**|**Data Element Name**|**Original**<br>**Field #**|**Original Data Element Name**|
|---|---|---|---|
|07|Institutional<br>Identification No|16|Institutional ID Number for<br>Returns|
|08|Payor Account No.|17|Original Account Number|
|10|Stored Transaction Type|04|Transaction Type|
|16|Institutional ID Number<br>for Returns|07|Institutional Identification No.|
|17|Account No. for Returns|08|Payee Account No.|
|19|Stored Item Trace No.|09|Item Trace No.|

<!-- page 26 -->

The following table illustrates sample input for a segment of a Logical Record Type J.

|**Data Element Name**|**Contents**|**Examples**|
|---|---|---|
|Transaction Type|Numeric|915|
|Amount|Numeric|0000030000|
|Date Funds to be Available|Numeric|023243|
|Institutional Identification No.|Numeric|000410202|
|Payor Account No.|Alphanumeric|01111122222|
|Item Trace No.|Numeric|0032004201545211207541|
|Stored Transaction Type|Numeric|370|
|Originator's Short Name|Alphanumeric|_____CANADIANCO|
|Payor Name|Alphanumeric|_____________________Tim_Jones|
|Originator's Long Name|Alphanumeric|_____CANADIAN_COMPUTER_COMPANY|
|Originating Direct Clearer's<br>User's ID|Alphanumeric|TWCMS10201|
|Originator's Cross Reference<br>No.|Alphanumeric|AR0545_____________|
|Stored Institutional<br>Identification Number|Numeric|061400152|
|Original Account Number|Alphanumeric|004004777777|
|Originator's Sundry Information|Alphanumeric|_______________|
|Stored Item Trace No.|Numeric|0032004201545211176012|
|Originator-Direct Clearer<br>Settlement code|Alphanumeric|__|
|Invalid Data Element ID|Numeric|00000000000|

<!-- page 27 -->

## **<u>LOGICAL RECORD TYPE "S"</u>**

|**Purpose:**|To allow the<br>change to th<br>fashion.|Processing Direct<br>e Originating Dire|Clearer of the origi<br>ct Clearer of the ori|nal record to provide notice of<br>ginal record in an automated|
|---|---|---|---|---|
|Data||Data||Data|
|Element|Character|Element||Element|
|Number|Position|Size|Contents|Name|
|01|1|1|"S"|Logical Record Type ID|
|02**|2-4|3|Numeric|Stored Transaction<br>Type|
|03|5-13|9|Numeric|New Institutional<br>Identification No.|
|04|14-25|12|Alphanumeric|New Payor/ Payee<br>Account No.|
|05|26-47|22|Numeric|Item Trace No.|
|06*|48-77|30|Alphanumeric|Payor/Payee Name|
|07*|78-87|10|Alphanumeric|Originating Direct<br>Clearer's User's ID|
|08*|88-106|19|Alphanumeric|Originator's Cross<br>Reference No.|
|09*|107-115|9|Numeric|Stored Institutional<br>Identification Number|
|10*|116-127|12|Alphanumeric|Original Account<br>Number|
|11*|128-142|15|Alphanumeric|Originator's Sundry<br>Information|
|12*|143-151|9|Numeric|Institutional<br>Identification Number<br>for Returns|
|13*|152-163|12|Alphanumeric|Account Number for<br>Returns|
|14*|164-193|30|Alphanumeric|Originator's Long Name|
|15*|194-208|15|Alphanumeric|Originator's Short Name|

Refer to Section D, Appendix 1, Data Element Dictionary, for the definition and edit criteria for each data element.

- Must be same as original record.

- ** Field 02 must be identical to original field 04 of the original AFT record.

<!-- page 28 -->

## **STANDARD 005 Section D Page 20**

## **<u>LOGICAL RECORD TYPE "U"</u>**

**Purpose:** To provide file identification for notice of change; must be the first logical record in each file and must occur only once within the file.  All data elements are mandatory and must be valid or the file shall be rejected.

|Data<br>Element<br>Number|Character<br>Position|Data<br>Element<br>Size|Contents|Data<br>Element<br>Name|
|---|---|---|---|---|
|01|1|1|"U"|Logical Record Type ID|
|02|2-11|10|Alphanumeric|Originator's ID|
|03|12-15|4|Numeric|File Creation No.|
|04|16-21|6|Numeric|Creation Date|
|05|22-26|5|Numeric|Destination Data Centre|
|06|27-29|3|Alphanumeric|Currency Code<br>Identifier|
|07|30-208|179|Alphanumeric|Filler|

Refer to Section D, Appendix 1, Data Element Dictionary, for the definition and edit criteria of each data element.

<!-- page 29 -->

## **STANDARD 005 Section D Page 21**

## **<u>LOGICAL RECORD TYPE "V"</u>**

**Purpose:** To provide control totals for notice of change independent of those contained in external labels; must be the last logical record in each data file.

|Data<br>Element<br>Number|Character<br>Position|Data<br>Element<br>Size|Contents|Data<br>Element<br>Name|
|---|---|---|---|---|
|01|1|1|"V"|Logical Record Type ID|
|02|2-9|8|Numeric|Total Number of "S"|
|||||Transactions|
|03|10-208|199|Alphanumeric|Filler|

Refer to Section D, Appendix 1, Data Element Dictionary, for the definition and edit criteria of each data element.

<!-- page 30 -->

## **<u>LOGICAL RECORD TYPE "Z"</u>**

**Purpose:** To provide control totals independent of those contained in external labels; must be the last logical record in each data file.

|Data||Data||Data|
|---|---|---|---|---|
|Element|Character|Element||Element|
|Number|Position|Size|Contents|Name|
|01|1|1|"Z"|Logical Record Type ID|
|02|2-10|9|Numeric|Logical Record Count|
|03|11-24|14|Alphanumeric|Origination Control Data|
|04|25-38|14|Numeric|Total Value of Debit<br>Transactions “D" and<br>"J"|
|05|39-46|8|Numeric|Total Number of Debit<br>Transactions "D" and<br>"J"|
|06|47-60|14|Numeric|Total Value of Credit<br>Transactions "C" and<br>"I"|
|07|61-68|8|Numeric|Total Number of Credit<br>Transactions "C" and<br>"I"|
|08|69-82|14|Numeric|Total Value of Error<br>Corrections "E"|
|09|83-90|8|Numeric|Total Number of Error<br>Corrections "E"|
|10|91-104|14|Numeric|Total Value of Error<br>Corrections "F"|
|11|105-112|8|Numeric|Total Number of Error<br>Corrections "F"|
|12|113-1464|1352|Alphanumeric|Filler|

Refer to Section D, Appendix 1, Data Element Dictionary, for further definition and checking criteria of each data element.

<!-- page 31 -->

## **<u>DATA ELEMENT DICTIONARY</u>**

## **<u>ACCOUNT NUMBER FOR RETURNS</u>**

12 positions - Alphanumeric - Logical Record Type C, D, E, F, S.

The Originating Direct Clearer's user's account number, if any, maintained at the branch/office identified by the Institutional ID Number for Returns.  The Account Number for Returns (when present on the original AFT transaction) shall appear on all subsequent copies of that data record including paper output, and is not to be amended by any other processing institution. The Account Number for Returns may have embedded blanks and/or dashes and need not be justified.

Absence of this data element does not constitute reason for file or transaction rejection.

## <u>Exception:</u>

Absence of this data element in Logical Record Types C, D, E, and F may be cause for transaction rejection if the institution number contained in the Institutional ID Number for Returns field is not identical to the institution number contained in the originator's ID field (Logical Record Type A).

Where the Processing Direct Clearer can determine that the account number for the institution for return is invalid, the transaction may be rejected.

## **<u>AMOUNT</u>**

10 positions - Numeric - Logical Record Type C, D, E, F, I, J.

The dollar amount of the transaction.

This data element must be greater than zero or the transaction will be rejected. (Note that an invalid amount may in turn cause the file to become out of balance which may cause the entire file to be <u>rejected).</u>

For Logical Record Types E, F, I and J, must be the same as the original transaction. If not, the <u>transaction may be rejected.</u>

## **<u>CREATION DATE</u>**

6 positions - Numeric - Logical Record Type A, U.

The creation date of the file.

The format of this element must be Oyyddd where:

0 = numeric zero yy = last two digits of the year ddd = day number within the year.

If the "Creation Date" is invalid according to the above format, the file will be rejected.

<!-- page 32 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>CREATION DATE (Cont'd)</u>**

For Logical Record Type A, if the "Creation Date" is more than seven (7) calendar days prior to the date processed through the initial edit, the Processing Direct Clearer has the option of rejecting the file.

For Logical Record Type U, if the "Creation Date" is fourteen (14) calendar days prior to the date processed through the initial edit, the Processing Direct Clearer has the option of rejecting the file.

## **<u>CURRENCY CODE IDENTIFIER</u>**

3 positions - Alphanumeric - Logical Record Type A, U.

For Logical Record Type A, the currency code identifier shall be “CAD” for Canadian dollar AFT transactions or “USD” for U.S. dollar AFT transactions, otherwise the file will be rejected.

For Logical Record Type U, the currency code identifier must be “CAD” for Canadian Dollar NOC transactions or “USD” for U.S. dollar NOC transactions, otherwise the file will be rejected.

## **<u>DATE FUNDS TO BE AVAILABLE</u>**

6 positions - Numeric - Logical Record Type C, E, I.

The date on which funds are to be available to the Payee.

The format of this data element is 0yyddd where:

0 = numeric zero yy = last two digits of the year ddd = day number within the year.

If the data element is invalid according to the above format, the file will be rejected.

If the “Date Funds to be Available” is more than 30 calendar days prior to the file Creation Date the <u>transaction will be rejected.</u>

Where the Serviceability Code of the destination branch office on the FIF is 1 or 2 and if the "Date Funds to be Available" is post-dated more than the required lead time (as indicated by the Serviceability Code) from the date the file is exchanged, the transaction will be rejected.

<!-- page 33 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

For Logical Record Types C and E, if the "Date Funds to be Available" is more than thirty (30) calendar days prior to Creation Date, the transaction will be rejected.

For Logical Record Types E and I, must be the same as the original transaction. If not, <u>the transaction may be rejected.</u>

## **<u>DESTINATION DATA CENTRE</u>**

5 positions - Numeric - Logical Record Type A, U.

The unique number identifying the Data Centre to which the file is being delivered.

If invalid, the file will be rejected.

## **<u>DUE DATE</u>**

6 positions - Numeric - Logical Record Type D, F, J.

The date the item should be charged to the customer's account.

The format of this data element must be 0yyddd where:

0 = numeric zero yy = last two digits of the year ddd = day number within the year.

If the Due Date is invalid according to the above format, the file will be rejected.

For Logical Record types D and F, if the Due Date is more than one hundred seventy-three (173) calendar days prior to Creation Date the transaction will be rejected.

For Logical Record Types F and J, must be the same as the original transaction. If not, <u>the transaction may be rejected.</u>

## **<u>FILE CREATION NUMBER</u>**

4 positions - Numeric - Logical Record Type A, U.

For Logical Record Types A and U, a data element used to ensure that all files created by the Originating Direct Clearer's data processing centre are received by the Processing Direct Clearer data centre and that none are missed or processed twice.  Accordingly, this data element must be incremented by one each time a file is created. Numbers will roll over from 9999 to 0001.

If a File Creation Number is found to be duplicated, excepting roll-over, the file will be rejected.

<!-- page 34 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>FILLER</u>**

Various sizes depending on the particular Logical Record Type.

An area reserved for future use.

## **<u>INSTITUTIONAL ID NUMBER FOR RETURNS</u>**

9 positions - Numeric - Logical Record Type C, D, E, F.

This element indicates the routing information of the institution branch or office to which items will be returned.  It may also be described as the Direct Payment Routing Number (DPRN) for returns. The Institutional Identification Number for Returns must be either the same number as the Originating Direct Clearer indicated in the Item Trace Number or the Institution Identification Number for an Indirect Clearer for which the Originating Direct Clearer acts as a clearing agent as per the current Financial Institution File.

The data element is formatted as follows:

||(a)<br>9|(b)<br>999|(c)<br>99999|
|---|---|---|---|
|Where|(a)|=|constant zero|
||(b)|=|institution number|
||(c)|=|branch routing number.|

If invalid, the transaction may be rejected.

## **<u>INSTITUTIONAL IDENTIFICATION NUMBER</u>**

9 positions - Numeric - Logical Record Type C, D, E, F, I, J.

This number is used to identify the financial institution in which the recipient maintains an account. It may also be described as the Direct Payment Routing Number (DPRN).

The Institutional Identification Number is formatted as follows:

||(a)<br>9|(b)<br>999|(c)<br>99999|
|---|---|---|---|
|Where|(a)|=|constant zero|
||(b)|=|institution number|
||(c)|=|branch routing number|

For all Logical Record Types, this number must be present on the CPA Financial Institutions File.

If invalid, the transaction will be rejected.

<!-- page 35 -->

## **STANDARD 005 Section D Appendix 1 Page 5**

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>INSTITUTIONAL IDENTIFICATION NUMBER (Cont'd)</u>**

If valid, but not intended for the Processing Direct Clearer, the transaction will be rejected.

For Logical Record Types E and F, must be the same as the original transaction. If not, <u>the transaction will be rejected.</u>

For Logical Record Types I and J, must be the same as Field 16 of the original transaction.  If not, <u>the transaction may be rejected.</u>

## **<u>INVALID DATA ELEMENT IDENTIFICATION</u>**

11 positions - Numeric - Logical Record Type C, D, E, F, I, J.

When a rejected transaction is being returned with a 900 series code this data element is used to identify those data elements which are invalid or to identify the values to describe the reason for the rejected transaction, as specified in Section D, Appendix 2.

The data element is divided into five sections of two characters each, plus an additional character for an overflow indicator.  A section is used to record the number or value of a data element in error (up to 5 errors).  As each data element is found to be in error, its number or value is recorded in the next available section.  The overflow indicator is in the 11th position and will have a value of "0" where there are 1 to 5 errors, or "1" where there are more than 5 errors.  The numbers or values assigned to data elements in segment one will apply to identical data elements in subsequent segments.

This data element must contain zeros on initial presentation.  Presence of data other than zeros in this data element on initial presentation is cause for transaction rejection.

The following examples illustrate the use of the Invalid Data Element ID.

<u>Example 1</u> Five data elements in error in a Logical Record Type C.

||Inva<br>-|lid data elements are:<br>Transaction Type|
|---|---|---|
|0 4 0 7 0 9 1 2 1 3 0|-<br>-|Institutional Identification Number<br>Item Trace Number|
||-|Payee Name|
||-|Originator's Long Name|

<u>Example 2</u> More than five data elements in error in a Logical Record Type C.

0 4 0 7 0 9 1 2 1 3 1 The same five data elements are in error as in Example 2; however, the overflow indicator shows that there are more than five data elements in error.

<!-- page 36 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>ITEM TRACE NUMBER</u>**

22 positions - Numeric - Logical Record Type C, D, E, F, I, J, S.

A unique Identification Number assigned by the Originating Direct Clearer to each transaction to facilitate tracing.  This number must appear on all subsequent copies of that data record, including paper output, and is not to be amended by any other processing institution.  When an item is being rejected, the original Item Trace Number must not be altered.

For E, F, I and J records, a new Item Trace Number must be assigned and the Stored Item Trace Number must be supplied in Field 19.

For S records, the Item Trace Number must be created by the NOC originating Direct Clearer.

The ITEM TRACE NUMBER is formatted as follows:

||(a)<br>9999|(b)<br>99999|(c)<br>(d)<br>9999<br>999999999|
|---|---|---|---|
|Where|(a)|=|4-digit Destination Data Centre number with the<br>trailing digit dropped as per Logical Record Type<br>A or U.|
||(b)|=|5-digit Originating Direct Clearer's allocated<br>Data Centre number.|
||(c)|=|4-digit Originating Direct Clearer File Creation<br>Number, as per Logical Record Type A or Logical<br>Record Type U.|
||(d)|=|9-digit item sequence number (may include an<br>application number).|

If data element (a) does not agree with the Destination Data Centre (with the trailing digit dropped), the TRANSACTION WILL BE REJECTED, with the exception of Logical Record Type S, where the transaction may not be forwarded to the Payment Originator.

In data elements (b), (c) and (d) each must be greater than zero or the TRANSACTION WILL BE <u>REJECTED.</u>

## **<u>LOGICAL RECORD COUNT</u>**

9 positions - Numeric - All Logical Record Types.

A control used to ensure that no records are missing on the file.

<!-- page 37 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>LOGICAL RECORD COUNT (Cont'd)</u>**

Logical Record Type A must have a value of "000000001" or the file will be rejected.

All subsequent records must be numeric and have a value exactly one greater than the Logical Record Count of the previous Logical Record or the file will be rejected.

## **<u>LOGICAL RECORD TYPE IDENTIFICATION</u>**

1 position - Alphanumeric - All Logical Record Types.

A control used to identify the logical record type.

This data element is mandatory for all Logical Records, and contains "A" for Logical Record Type A, "C" for Logical Record Type C, etc.  If invalid, <u>the file may be rejected</u> at the option of the processing Direct Clearer.

## **<u>NEW INSTITUTIONAL IDENTIFICATION NO.</u>**

9 positions - Numeric - Logical Record Type S.

This number is used to identify the new branch in which the recipient maintains an account.

The New Institutional Identification Number is formatted as follows:

||(a)<br>9|(b)<br>999|(c)<br>99999|
|---|---|---|---|
|Where|(a)|=|constant zero|
||(b)|=|institution number|
||(c)|=|new branch routing number|

This number must be present on the CPA Financial Institutions File.

If invalid, the notice of change transaction may not be forwarded to the Payment Originator.

If valid, but not intended for the Processing Direct Clearer, the notice of change transaction may <u>not be forwarded to the Payment Originator.</u>

<!-- page 38 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>NEW PAYOR/PAYEE ACCOUNT NUMBER</u>**

12 positions - Alphanumeric - Logical Record Type S

Used to identify the new account of the Payor/Payee with the financial institution.

The account number may have embedded blanks and/or dashes and need not be justified.

Where the Processing Direct Clearer of the notice of change can determine that the account number is invalid, it may not be forwarded to the Payment Originator.

## **<u>ORIGINAL ACCOUNT NUMBER</u>**

12 positions - Alphanumeric - Logical Record Type I, J, S.

Used to identify the Payee's account number of the original C or F transaction, or the Payor's account number of the original D or E transaction.

The account number may have embedded blanks and/or dashes and need not be justified.  Where the Processing Direct Clearer can determine that the account number is invalid, <u>the transaction may be rejected.</u>

For Logical Record Type I and J, this number must be the same as Field 08 of the original transaction.  If not, the transaction may be rejected.  For Logical Record Type S, this number must be the same as Field 08 of the original transaction.  If not, the transaction may not be forwarded to <u>the Payment Originator.</u>

## **<u>ORIGINATING DIRECT CLEARER'S USER'S IDENTIFICATION</u>**

10 positions - Alphanumeric - Logical Record Type C, D, E, F, I, J, S.

The identification code assigned to the user by his Direct Clearer.

The absence of this data element is not cause for transaction or file rejection.

For Logical Record Types E, F, I and J must be the same as the original transaction. If not, <u>the transaction may be rejected.   For Logical Record Type S, this field must be the same as the original</u> transaction, otherwise it may not be forwarded to the Payment Originator.

## **<u>ORIGINATION CONTROL DATA</u>**

14 positions - Alphanumeric - Logical Record Type C, D, E, F, I, J, Z.

The Originator's ID and File Creation Number as contained in data elements 03 and 04 of Logical Record Type A.

If invalid, the file will be rejected.

<!-- page 39 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>ORIGINATOR - DIRECT CLEARER SETTLEMENT CODE</u>**

2 positions - Alphanumeric - Logical Record Types C, D, E, F, I, J.

The field may be used by the originating Direct Clearer to uniquely identify the originator's settlement requirements.

The absence of this data element is not cause for transaction or file rejection.

For Logical Record Types E and F, must be the same as the original transaction. If not, <u>the transaction may be rejected.</u>

## **<u>ORIGINATOR'S CROSS-REFERENCE NUMBER</u>**

19 positions - Alphanumeric - Logical Record Types C, D, E, F, I, J, S.

This field is used by the originator to identify the transaction to its own record. e.g. employee number, policy #, etc.

The absence of this data element is not cause for transaction or file rejection.

For Logical Record Types E, F, I and J must be the same as the original transaction. If not, <u>the transaction may be rejected.   For Logical Record Type S, this field must be the same as the original</u> transaction, otherwise it may not be forwarded to the Payment Originator.

## **<u>ORIGINATOR'S IDENTIFICATION</u>**

10 positions - Alphanumeric - Logical Record Type A, U.

Used to identify the originator of the file.

1. For files created by a financial institution for intermember exchange, this data element must contain five leading zeros followed by a valid Data Centre.

<u>If invalid, the file will be rejected. For Logical Record Type U, if invalid, the file may not be forwarded to Payment Originators.</u>

2. Where this standard is used for other than intermember exchange, this data element must not contain more than four leading zeros.

<!-- page 40 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>ORIGINATOR'S LONG NAME</u>**

30 positions - Alphanumeric - Logical Record Type C, D, E, F, I, J, S.

The name of the originator of the transaction abbreviated to field size where necessary.  The Processing Direct Clearer has the option of printing this field in place of the Originator's Short Name when identifying the originator of the transaction to the Payee/Payor.

For Logical Record Types C, D, E and F, the absence of data in this field will cause transaction <u>rejection.</u>

For Logical Record Types E and F, must be the same as the original transaction. If not, <u>the transaction may be rejected.</u>

For Logical Record Types I and J, should be the same as the original transaction, however an exact match is not required.  Absence of data in this field and in the Originator's Short Name Field may <u>cause transaction rejection.</u>

For Logical Record Type S, should be the same as the original transaction, however an exact match is not required.  Absence of data in this field may cause this transaction not to be forwarded <u>to the Payment Originator.</u>

## **<u>ORIGINATOR'S SHORT NAME</u>**

15 positions - Alphanumeric - Logical Record Types C, D, E, F, I, J, S.

The name of the originator of the transaction abbreviated to field size where necessary.  The Processing Direct Clearer has the option of printing this field in place of the Originator's Long Name when identifying the originator of the transaction to the Payee/Payor.

For Logical Record Types C, D, E and F, the absence of data in this field will cause transaction <u>rejection.</u>

For Logical Record Types E and F, must be the same as the original transaction. If not, the <u>transaction may be rejected.</u>

For Logical Record Types I and J, should be the same as the original transaction however, an exact match is not required.  Absence of data in this field and in the Originator's Long Name Field may <u>cause transaction rejection.</u>

For Logical Record Type S, should be the same as the original transaction, however an exact match is not required.  Absence of data in this field may cause this transaction not to be forwarded <u>to the Payment Originator.</u>

<!-- page 41 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>ORIGINATOR'S SUNDRY INFORMATION</u>**

15 positions - Alphanumeric - Logical Record Types C, D, E, F, I, J, S.

This field is used by the originator to further identify the transaction to the Payee/Payor, e.g. pay period, dividend issue, billing period, insurance policy #, etc.

The absence of this data element is not cause for transaction or file rejection.

For Logical Record Types E and F, must be the same as the original transaction. If not, <u>the transaction may be rejected.  For Logical Record Type S, this field must be the same as the original</u> transaction, otherwise it may not be forwarded to the Payment Originator.

## **<u>PAYEE ACCOUNT NUMBER</u>**

12 positions - Alphanumeric - Logical Record Type C, E, I.

Used to identify the Payee's account with the Financial Institution.

For Logical Record Type C or E, the account number may have embedded blanks and/or dashes and need not be justified.

If blank, the transaction may be rejected.

Where the Processing Direct Clearer can determine that the account number is invalid, <u>the transaction may be rejected.</u>

For Logical Record Type E, must be the same as the original transaction. If not, the transaction <u>may be rejected.</u>

For Logical Record Type I, must be the same as Field 17 of the original transaction. If not, <u>the transaction may be rejected.</u>

A Processing Direct Clearer will rely solely on the account number for purposes of crediting the Payee’s account.

## **<u>PAYEE NAME</u>**

30 positions - Alphanumeric - Logical Record Type C, E, I, S.

The name of the account to be credited.

If blank, the transaction will be rejected.

For Logical Record Type E, must be the same as the original transaction. If not, the transaction <u>may be rejected.</u>

For Logical Record Type I, should be the same as the original transaction, however, an exact match is not required.

<!-- page 42 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

For Logical Record Type S, this field must be the same as the original transaction, otherwise it may <u>not be forwarded to the Payment Originator.</u>

The Payee name is provided for reference purposes.

## **<u>PAYOR ACCOUNT NUMBER</u>**

12 positions - Alphanumeric - Logical Record Type D, F, J.

The account number of the account which the Payor maintains with the Financial Institution.

The account number may have embedded blanks and/or dashes and need not be justified.

For Logical Records D or F, the account number may have embedded blanks and/or dashes and need not be justified. If the account number is blank, the transaction may be rejected.

Where the Processing Direct Clearer can determine that the account number is invalid, <u>the transaction may be rejected.</u>

For Logical Record Type F, must be the same as the original transaction.  If not, the transaction <u>may be rejected.</u>

For Logical Record Type J, must be the same as Field 17 of the original transaction.  If not, the <u>transaction may be rejected.</u>

A Processing Direct Clearer will rely solely on the account number for purposes of debiting the Payor’s account.

## **<u>PAYOR NAME</u>**

30 positions - Alphanumeric - Logical Record Type D, F, J, S.

The name of the account to be debited.

If blank, the transaction will be rejected.

For Logical Record Type F, must be the same as the original transaction.  If not, the transaction <u>may be rejected.</u> For Logical Record Type J, should be the same as the original transaction, however, an exact match is not required.

For Logical Record Type S, this field must be the same as the original transaction, otherwise it may not be forwarded to the Payment Originator.

The Payor name is provided for reference purposes.

## **<u>RESERVED CUSTOMER-DIRECT CLEARER COMMUNICATION AREA</u>**

20 positions - Alphanumeric - Logical Record Type A.

<!-- page 43 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

On Intermember Exchange, this data element will be blank.  Presence of data in this data element <u>does not constitute cause for transaction or file rejection.</u>

## **<u>STORED INSTITUTIONAL IDENTIFICATION NUMBER</u> (formerly referred as ORIGINAL INSTITUTIONAL IDENTIFICATION NUMBER)**

9 positions - Numeric - Logical Record Type I, J, S.

This number is used to identify the financial institution to which the original C, D, E, or F transaction was destined.

The data element is formatted as follows:

||(a)|(b)|(c)|
|---|---|---|---|
||9|999|99999|
|Where|(a)|=|constant zero|
||(b)|=|institution number|
||(c)|=|branch routing number|

This number must be present on the CPA Financial Institutions File.

If invalid, the transaction may be rejected.

For Logical Record Type I and J, this number must be the same as Field 07 of the original C, D, E or F Logical Record.  If not, the transaction may be rejected.

For Logical Record Type S, this number must be the same as Field 07 of the original transaction. If not, the transaction may not be forwarded to the Payment Originator.

## **<u>STORED ITEM TRACE NUMBER (formerly referred as ORIGINAL ITEM TRACE NUMBER]</u>**

22 positions - Numeric - Logical Record Type E, F, I, J.

The unique identification number assigned by the Originating Direct Clearer to the original transaction in the Item Trace Number field.

If not the same as the original transaction, the transaction may be rejected.

<!-- page 44 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>STORED TRANSACTION TYPE</u>**

3 positions - Numeric - Logical Record Type C, D, E, F, I, J, S.

If the Transaction Type, data element 04 of the record, indicates a rejected or returned item, this data element will contain the original Transaction Type code.  If not, <u>the transaction may be rejected.</u>

This data element must contain zeros on initial presentation.  Presence of data other than zeros in this data element except on rejected items or returned items will cause transaction rejection.

For Logical Record Type S, this data element will contain the original transaction type code of the original transaction, otherwise, it may not be forwarded to the Payment Originator.

## **<u>TOTAL NUMBER OF CREDIT TRANSACTIONS "C" AND "I"</u>**

8 positions - Numeric - Logical Record Type Z.

The total number of credit transactions contained on the file (e.g. contained in Logical Record Type C and I) whether or not the transactions are valid.

This data element must be zero if the file contains no Logical Records of credit transactions.

If the contents of this data element do not equal the number of credit transactions on the file, the <u>file will be rejected.</u>

## **<u>TOTAL NUMBER OF DEBIT TRANSACTIONS "D" AND "J"</u>**

8 positions - Numeric - Logical Record Type Z.

The total number of debit transactions contained on the file (e.g. contained in Logical Record Type D and J) whether or not the transactions are valid.

This data element must be zero if the file contains no Logical Records of debit transactions. If the contents of this data element do not equal the number of debit transactions on the file, the <u>file will be rejected.</u>

<!-- page 45 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>TOTAL NUMBER OF ERROR CORRECTIONS "E"</u>**

8 positions - Numeric - Logical Record Type Z.

The total number of debit error correction transactions contained on the file (e.g. contained in Logical Record Type E) whether or not the transactions are valid.

This data element must be zero if the file contains no Logical Records of debit error correction transactions.

If the contents of this data element do not equal the number of debit error correction transactions on the file, the file will be rejected.

## **<u>TOTAL NUMBER OF ERROR CORRECTIONS "F"</u>**

8 positions - Numeric - Logical Record Type Z.

The total number of credit error correction transactions contained on the file (e.g. contained in Logical Record Type F) whether or not the transactions are valid.

This data element must be zero if the file contains no Logical Records of credit error correction transactions.

If the contents of this data element do not equal the number of credit error correction transactions on the file, the file will be rejected.

## **<u>TOTAL VALUE OF CREDIT TRANSACTIONS "C" AND "I"</u>**

14 positions - Numeric - Logical Record Type Z.

The total of the amount data elements in credit transactions contained on the file (e.g. contained in Logical Record Type C and I) whether or not the transactions are valid, unless the reason for transaction rejection is an amount error.

This data element must be zero if the file contains no Logical Records of credit transactions.

If the contents of this data element do not equal the value of the total amount data elements in credit transactions on the file, the file will be rejected.

<!-- page 46 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>TOTAL VALUE OF DEBIT TRANSACTIONS "D" AND "J"</u>**

14 positions - Numeric - Logical Record Type Z.

The total of the amount data elements in debit transactions contained on the file (e.g. contained in Logical Record Type D and J) whether or not the transactions are valid, unless the reason for transaction rejection is an amount error.

This data element must be zero if the file contains no Logical Records of debit transactions.  If the contents of this data element do not equal the value of the total amount data elements in debit transactions on the file, the file will be rejected.

## **<u>TOTAL VALUE OF ERROR CORRECTIONS "E"</u>**

14 positions - Numeric - Logical Record Type Z.

The total of the amount data elements in debit error correction transactions contained on the file (e.g. contained in Logical Record Type E) whether or not the transactions are valid, unless the reason for transaction rejection is an amount error.

This data element must be zero if the file contains no logical records of debit error correction transactions.

If the contents of this data element do not equal the value of the total amount data elements in debit error correction transactions on the file, the file will be rejected.

## **<u>TOTAL VALUE OF ERROR CORRECTIONS "F"</u>**

14 positions - Numeric - Logical Record Type Z.

The total of the amount data elements in credit error correction transactions contained on the file (e.g. contained in Logical Record Type F) whether or not the transactions are valid, unless the reason for transaction rejection is an amount error.

This element must be zero if the file contains no Logical Records of credit error correction transactions.

If the contents of this data element do not equal the value of the total amount data elements in credit error transactions on the file, the file will be rejected.

<!-- page 47 -->

## **<u>DATA ELEMENT DICTIONARY (Cont'd)</u>**

## **<u>TOTAL NUMBER OF NOC TRANSACTIONS "S"</u>**

8 positions - Numeric - Logical Record Type "V".

The total number of "S" transactions contained on the file (i.e., contained in Logical Record Type "S") whether or not the transactions are valid.

This data element must be zero if the file contains no Logical Records of "S" Transactions.  If the contents of this data element do not equal the number of "S" transactions on the file, the file will be <u>rejected.</u>

## **<u>TRANSACTION TYPE</u>**

3 positions - Numeric - Logical Record Type C, D, E, F, I, J.

Used by the originator to identify the type of payment, and it enables the Processing Direct Clearer to further identify the payment to the customer.  The originating Direct Clearer must pass the transaction type as received from the originator.  In order to promote AFT, this code should be defined to the lowest level of qualification possible.  Where a Direct Clearer conveys this information to a Payee/Payor as a part of the descriptive message or as a result of an inquiry, the minimum information communicated shall be the generic type.

Standard 007 defines currently approved transaction codes.

Rule F1 of the CPA Rules Manual further describes the standards applying to transaction types. If the Transaction Type is invalid, the transaction will be rejected.

For Logical Record Types E and F, must be the same as the original transaction. If not, <u>the transaction may be rejected.</u>

For Logical Record Types I and J, shall use a 900 series code (higher than 900) to indicate the reason for return.  Code 900 shall be used for edit rejects only.

<!-- page 48 -->

## **SUMMARY OF RULES**

## **FOR DATA ELEMENTS OF LOGICAL RECORD TYPES C, D, E, F, I AND J**

|**DATA ELEMENTS OF**<br>**LOGICAL RECORD**<br>|**COMPULSORY**<br>**DATA**<br>**ELEMENTS**<br>**FOR AFT**|**DATA**<br>**ELEMENTS**<br>**REQUIRED**<br>**FOR**|**DATA ELE**<br>**CUSTOME**|**MENTS REQUIRE**<br>**R INTERFACE**|**D FOR**|
|---|---|---|---|---|---|
|**(C, D, E, F, I AND J)**|<br>**FILES**<br>**EXCHANGE**|<br>**TRACING /**<br>**AUDIT**|**INQUIRY**|**VERIFICATION**<br>**OF PAYMENT**|**ACCOUNT**<br>**UPDATE**|
|01 Logical Record Type ID|X|X||||
|02 Logical Record Count|X|||||
|03 Originator Control Data|X|||||
|04  Transaction Type|X|X|X|X|X|
|05  Amount|X|X|X|X|X|
|06  Date Funds Available|X|X|X|X|X|
|07  Institutional ID Number*|X|X||||
|08  Payee/ Payor Account Number|X|<br>X|X|X|X|
|09  Item Trace Number|X|X|X|X|X|
|10  Stored Transaction Type|X|||||
|11  Originator’s Short Name|X<sup>3</sup>|X<sup>3</sup>|X<sup>3</sup>|X<sup>3</sup>|X<sup>3</sup>|
|12  Payee/Payor Name|X|X|X|X||
|13  Originator’s Long Name|X<sup>3</sup>|X<sup>3</sup>|X<sup>3</sup>|X<sup>3</sup>|X<sup>3</sup>|
|14  Originating Direct Clearer’s User ID||X||||
|15  Originator’s Cross Reference Number||X|X<sup>1</sup>|X<sup>1</sup>||
|16  Institution ID Number for Returns/<br>Stored Institutional ID Number*****|X|X|X<sup>2</sup>|||
|17  Account Number for Returns /<br>Original Account Number|X<sup>4</sup>|X|X<sup>2</sup>|||
|18  Originator’s Sundry Information|||X|X||
|19  Stored Item Trace Number|X<sup>1</sup>|X<sup>1</sup>||||
|20  Originator-Direct Clearer Settlement<br>Code||||||
|21  Invalid Data Element ID|X|X||||

X1 = Logical Record Types E, F, I and J only.

X2 = Logical Record Types I and J only.

X3 = Compulsory Except for Logical Record Types I and J which must contain data in either Field 11 or Field 13 X4 = Compulsory for Logical Record types C, D, E and F where the originating and institution for returns are different. Compulsory for Logical Record Types I and J in all cases.

***** Also described as the Direct payment Routing Number (DPRN).

<!-- page 49 -->

## **Values for Data Element 21**

In addition to using the Invalid Data Element Field to identify a data element(s) in error, the following values will be reserved for use in the Invalid Data Element Field in order to provide more precise details as to the reason for the reject (transaction code 900) of an AFT transaction.

|**Values**|**Reason for Use**|
|---|---|
|60|To reject an error correction or a returned transaction<br>(Logical Record Type E, F, I or J) when the original<br>transaction could not be found and the error correction<br>or returned transaction are deemed to be within recourse<br>time frames|
|61|a) To reject an error correction transaction (Logical<br>Record Type E or F) when an identical error<br>correction transaction has already been received by<br>a Processing Direct Clearer; and<br>b) To reject a returned transaction (Logical Record<br>Type I or J) when an identical returned transaction<br>has already been received by an Originating Direct<br>Clearer.|
|62|Originating Direct Clearer in Default|

<!-- page 50 -->

## **<u>DATA TRANSMISSION STANDARDS</u>**

## **ADHERENCE TO SERVICE LEVEL DESCRIPTION AND CERTIFICATE POLICY AND PRACTICES FOR THE CPA PUBLIC KEY INFRASTRUCTURE**

1. This section establishes minimum requirements and obligations for Direct Clearers that have been developed to ensure the continued security, integrity and control of AFT payment systems and information. All Direct Clearers shall adhere to the requirements set out in the CPA Services Network (CSN) Service Level Description and the Certificate Policy and Practices for the CPA Public Key Infrastructure, as these may be amended by the CPA from time to time.
