#!/usr/bin/env python3
"""
Auto-Discovery Module — Payments KB Builder (Option C: Hybrid)
==============================================================
Given a group ID (e.g. "G03"), this module:
  1. Generates targeted search queries from the group's metadata
  2. Searches the web using DuckDuckGo (free, no API key needed)
  3. Scores results by authority (trusted domain) + relevance (keywords)
  4. Presents a numbered review table for the user to approve/reject
  5. Saves approved URLs as a YAML manifest (same format as group01.yaml)

Standalone usage:
    python discover.py --group G03
    python discover.py --group G03 --max-results 30 --output url-lists/

Called from main.py via --auto-discover flag.

Requirements:
    pip install duckduckgo-search
"""

import argparse
import re
import sys
import time
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse

import yaml

try:
    from duckduckgo_search import DDGS
    HAS_DDG = True
except ImportError:
    HAS_DDG = False

# ---------------------------------------------------------------------------
# Group metadata — v5 taxonomy (6 layers · 16 groups)
# ---------------------------------------------------------------------------
#
# Layer 1 — Payment rails & instruments  (G01–G06)
# Layer 2 — Standards, digital & open banking (G07–G09)
# Layer 3 — Governance, risk & economics (G10–G12)
# Layer 4 — Technology & operations (G13–G14)
# Layer 5 — User experience & channels (G15)
# Layer 6 — Data, analytics & reporting (G16)

GROUPS = [
    # ── Layer 1: Payment rails & instruments ─────────────────────────────
    {
        "id": "G01", "layer": 1,
        "folder": "G01-retail-low-value",
        "title": "Retail Low-Value Payments",
        "schemes": "ACH, BACS, SEPA SCT/SDD, NACHA, BECS, NACH, GIRO, direct debit",
        "subtopics": (
            "individual/bulk/batch booking · mandate lifecycle · PAIN.003 · "
            "return codes · EPC scheme rules · future-dated scheduling · "
            "SEPA SCT/SDD · NACHA ACH · BACS direct credit/debit · "
            "NACH India · BECS Australia · GIRO Singapore"
        ),
    },
    {
        "id": "G02", "layer": 1,
        "folder": "G02-faster-rtp",
        "title": "Faster & Real-Time Payments",
        "schemes": "UPI, FedNow, Pix, FPS, SEPA Instant, PayNow, FAWRAN, QPAY",
        "subtopics": (
            "R2P · pain.013/014 · EPC R2P · proxy/alias · beneficiary lookup · "
            "scheme membership check · throttling · scheme config · "
            "UPI India · FedNow US · Pix Brazil · FPS UK · "
            "SEPA SCT Inst · PayNow Singapore · FAWRAN Qatar · "
            "NPP Australia · PromptPay Thailand"
        ),
    },
    {
        "id": "G03", "layer": 1,
        "folder": "G03-wholesale-lvps",
        "title": "Wholesale & Large-Value Payment Systems (LVPS)",
        "schemes": "RTGS, Fedwire, CHAPS, TARGET2/T2, CHIPS, MEPS+, SARIE",
        "subtopics": (
            "intraday liquidity · LSM · gridlock resolution · VAM · GLCM · "
            "ear marking · NSF / pay-no-pay check · "
            "scheme/clearing/settlement cutoffs · SWIFT MT/MX · "
            "TARGET2 ECB · Fedwire Federal Reserve · CHAPS Bank of England · "
            "CHIPS clearing house · MEPS+ Singapore · SARIE Saudi Arabia"
        ),
    },
    {
        "id": "G04", "layer": 1,
        "folder": "G04-card-payments",
        "title": "Card Payments",
        "schemes": "Visa, Mastercard, Amex, RuPay, EMV, PCI DSS, 3DS, ISO 8583",
        "subtopics": (
            "EMV chip · contactless · CNP · interchange · PCI DSS · "
            "3D Secure · chargebacks · network tokenization · "
            "auth/clearing/settlement cycle · ISO 8583 · "
            "acquiring · issuing · scheme fees · dispute management"
        ),
    },
    {
        "id": "G05", "layer": 1,
        "folder": "G05-cross-border",
        "title": "Cross-Border Payments",
        "schemes": "SWIFT gpi, CLS, Nexus, mBridge, G20 roadmap, correspondent banking",
        "subtopics": (
            "correspondent banking · FX mechanics · CLS · G20 roadmap · "
            "Nexus · mBridge · remittances · nostro/vostro · PvP · de-risking · "
            "gateway selection · copy service · currency cutoff · time zone cutoff · "
            "SWIFT gpi · CBPR+ · cross-border interoperability"
        ),
    },
    {
        "id": "G06", "layer": 1,
        "folder": "G06-trade-finance",
        "title": "Trade Finance Payments",
        "schemes": "LC, UCP 600, URDG 758, MT700/760/767/798, SCF, collections",
        "subtopics": (
            "letters of credit · collections · bank guarantees · standby LC · "
            "supply chain finance · SCF · MT700/760/767/798 series · "
            "UCP 600 · URDG 758 · open account · receivables finance · "
            "documentary credit · forfaiting · factoring · trade credit insurance"
        ),
    },

    # ── Layer 2: Standards, digital & open banking ────────────────────────
    {
        "id": "G07", "layer": 2,
        "folder": "G07-messaging-standards",
        "title": "Payment Messaging Standards",
        "schemes": "ISO 20022 pain/pacs/camt, SWIFT MT Cat 1–9, ISO 8583, CBPR+, HVPS+",
        "subtopics": (
            "ISO 20022 pain · pacs · camt · SWIFT MT Cat 1–9 all families · "
            "ISO 8583 card messages · CBPR+ · HVPS+ · CGI-MP · "
            "UETR · MT↔MX mapping · statements · advices · PAIN.003 · "
            "local/domestic scheme formats · message translation framework"
        ),
    },
    {
        "id": "G08", "layer": 2,
        "folder": "G08-digital-emerging",
        "title": "Digital & Emerging Payments",
        "schemes": "CBDC, stablecoins, mobile wallets, BNPL, QR, A2A, embedded finance",
        "subtopics": (
            "mobile wallets · NFC · CBDC retail & wholesale · stablecoins · "
            "crypto payment rails · BNPL · QR code payments · "
            "embedded finance · A2A payments · super app ecosystems · "
            "global digital wallet management · tokenised deposits · "
            "Project mBridge · digital euro · e-CNY"
        ),
    },
    {
        "id": "G09", "layer": 2,
        "folder": "G09-open-banking-apis",
        "title": "Open Banking & APIs",
        "schemes": "PSD2/PSD3, UK Open Banking, OBIE, VRP, Berlin Group, Account Aggregator",
        "subtopics": (
            "PSD2/PSD3 EU directive · UK Open Banking · OBIE · "
            "AIS · PISP · ASPSP roles · variable recurring payments VRP · "
            "Berlin Group NextGenPSD2 · Account Aggregator India · "
            "CDR Australia · open finance · API interoperability standards · "
            "consent management · screen scraping ban · SCA"
        ),
    },

    # ── Layer 3: Governance, risk & economics ────────────────────────────
    {
        "id": "G10", "layer": 3,
        "folder": "G10-risk-fraud-compliance",
        "title": "Payment Risk, Fraud, Screening & Compliance",
        "schemes": "FATF R16, OFAC, Wolfsberg, PCI DSS, AML/CFT, sanctions screening",
        "subtopics": (
            "credit/liquidity/operational/legal/systemic risk taxonomy · "
            "sanctions screening · OFAC · Wolfsberg · FATF R16 · "
            "SWIFT Sanctions Screening · AML/CFT monitoring · "
            "APP fraud · CNP fraud · FinCrime integration · "
            "PCI DSS · block & freeze · RFI screening · "
            "sanctions case lifecycle · ID rules"
        ),
    },
    {
        "id": "G11", "layer": 3,
        "folder": "G11-fmi-governance",
        "title": "FMI Governance & Regulation",
        "schemes": "PFMI 24 principles, BIS CPMI, IOSCO, central bank oversight",
        "subtopics": (
            "PFMI 24 principles · BIS CPMI · IOSCO · "
            "payment system law · central bank oversight · "
            "systemic importance · access policy · "
            "non-bank PSP access · competition rules · "
            "oversight framework · recovery & resolution · "
            "designation criteria · tiered access"
        ),
    },
    {
        "id": "G12", "layer": 3,
        "folder": "G12-payment-economics",
        "title": "Payment Economics & Business Models",
        "schemes": "interchange, acquiring P&L, scheme fees, network effects, billing",
        "subtopics": (
            "interchange · acquiring P&L · processor revenue · "
            "scheme fees · network effects · open/closed loop · "
            "billing framework · fees lookup · billing tariff · "
            "scheme commercial models · issuer economics · "
            "four-party model · payment value chain economics"
        ),
    },

    # ── Layer 4: Technology & operations ─────────────────────────────────
    {
        "id": "G13", "layer": 4,
        "folder": "G13-technology-stack",
        "title": "Payment Technology Stack",
        "schemes": "payment hubs, HSM, tokenization, cloud, microservices, STP engines",
        "subtopics": (
            "payment processing engines & hubs · switching · routing · "
            "settlement engines · HSM · key management · EMV chip · "
            "tokenization · gateway architecture · cloud · microservices · "
            "STP engines · translation engine · enrichment · "
            "bank routing · maker-checker · event streaming · certification frameworks"
        ),
    },
    {
        "id": "G14", "layer": 4,
        "folder": "G14-payment-operations",
        "title": "Payment Operations",
        "schemes": "STP, SWIFT gpi, UETR, investigations, nostro recon, mandate ops",
        "subtopics": (
            "STP · enrichment · repair · prioritisation · "
            "SWIFT gpi · UETR lifecycle · recalls/returns · "
            "investigations · camt.110/111 · "
            "nostro/VAM recon · statement recon · "
            "mandate ops · future-dated queue · "
            "payment activity tracking · inquiry service · "
            "copy archive service · account posting · "
            "bank internal/interim/final cutoffs"
        ),
    },

    # ── Layer 5: User experience & channels ──────────────────────────────
    {
        "id": "G15", "layer": 5,
        "folder": "G15-ux-channels",
        "title": "Payment User Experience & Channels",
        "schemes": "internet banking, corporate portals, ERP H2H, POS, PSP gateway",
        "subtopics": (
            "internet & mobile banking UX · corporate banking portals · "
            "ERP system H2H integration · branch · IVR · ATM channels · "
            "standing orders · payment method selection · "
            "POS terminal · merchant checkout · "
            "PSP gateway & checkout UX · in-app & messaging app payments · "
            "market infrastructure connectivity · "
            "customer cutoff · same-day deadlines"
        ),
    },

    # ── Layer 6: Data, analytics & reporting ─────────────────────────────
    {
        "id": "G16", "layer": 6,
        "folder": "G16-data-analytics",
        "title": "Payments Data Platform, Analytics & Reporting",
        "schemes": "PDP, MI reports, regulatory data, data warehouse, reconciliation",
        "subtopics": (
            "Payments Data Platform (PDP) · MI reports · regulatory data (RFD) · "
            "regulatory reporting frameworks · payment data warehouse & governance · "
            "payment activity tracking · reconciliation engine · "
            "Payments inquiry API · analytics · KPIs · BI dashboards · "
            "transaction monitoring data · CCAR/DFAST · Basel III reporting"
        ),
    },
]

GROUP_BY_ID = {g["id"]: g for g in GROUPS}

# ---------------------------------------------------------------------------
# Trusted authoritative domains per group (v5 taxonomy)
# ---------------------------------------------------------------------------

TRUSTED_DOMAINS = {
    "G01": [
        "nacha.org", "europeanpaymentscouncil.eu", "bundesbank.de",
        "bis.org", "worldbank.org", "auspaynet.com.au", "npci.org.in",
        "bacs.co.uk", "paymentscanada.ca", "mas.gov.sg", "sama.gov.sa",
        "centralbank.ae", "federalreserve.gov", "frbservices.org",
        "eba.europa.eu", "ecb.europa.eu", "rbi.org.in",
    ],
    "G02": [
        "fasterpaymentscouncil.org", "bankofengland.co.uk", "federalreserve.gov",
        "mas.gov.sg", "rbi.org.in", "npci.org.in", "theclearinghouse.org",
        "bis.org", "qcb.gov.qa", "sama.gov.sa", "centralbank.ae",
        "frbservices.org", "auspaynet.com.au", "bcb.gov.br",
        "europeanpaymentscouncil.eu",
    ],
    "G03": [
        "swift.com", "bankofengland.co.uk", "federalreserve.gov",
        "newyorkfed.org", "bis.org", "ecb.europa.eu", "theclearinghouse.org",
        "mas.gov.sg", "sama.gov.sa", "centralbank.ae", "rba.gov.au",
        "frbservices.org", "chips.org",
    ],
    "G04": [
        "pcisecuritystandards.org", "visa.com", "mastercard.com",
        "emvco.com", "iso.org", "bis.org", "americanexpress.com",
        "npci.org.in",
    ],
    "G05": [
        "swift.com", "bis.org", "worldbank.org", "imf.org",
        "cls-group.com", "federalreserve.gov", "ecb.europa.eu",
        "theclearinghouse.org", "remittanceprices.worldbank.org",
        "nexus.org",
    ],
    "G06": [
        "swift.com", "bis.org", "icc.org", "ictf.com",
        "icc.org", "worldbank.org", "adb.org",
    ],
    "G07": [
        "swift.com", "iso.org", "nacha.org", "bis.org",
        "europeanpaymentscouncil.eu", "federalreserve.gov", "iso20022.org",
        "ecb.europa.eu",
    ],
    "G08": [
        "bis.org", "imf.org", "worldbank.org", "ecb.europa.eu",
        "federalreserve.gov", "mas.gov.sg", "rba.gov.au",
        "bankofengland.co.uk", "eba.europa.eu",
    ],
    "G09": [
        "eba.europa.eu", "fca.org.uk", "openbanking.org.uk",
        "mas.gov.sg", "rbi.org.in", "cfpb.gov", "centralbank.ae",
        "sama.gov.sa", "bcb.gov.br", "eur-lex.europa.eu",
        "berlin-group.org",
    ],
    "G10": [
        "fatf-gafi.org", "treasury.gov", "ofac.treas.gov",
        "fincen.gov", "bis.org", "wolfsberg-principles.com",
        "eba.europa.eu", "swift.com", "pcisecuritystandards.org",
        "psr.org.uk",
    ],
    "G11": [
        "bis.org", "ecb.europa.eu", "bankofengland.co.uk",
        "federalreserve.gov", "mas.gov.sg", "iosco.org",
        "centralbank.ae", "sama.gov.sa", "imf.org",
    ],
    "G12": [
        "bis.org", "ecb.europa.eu", "federalreserve.gov",
        "mastercard.com", "visa.com", "pcisecuritystandards.org",
        "eba.europa.eu", "fca.org.uk",
    ],
    "G13": [
        "swift.com", "bis.org", "ecb.europa.eu", "mas.gov.sg",
        "federalreserve.gov", "iso.org", "iso20022.org",
        "pcisecuritystandards.org", "emvco.com",
    ],
    "G14": [
        "swift.com", "europeanpaymentscouncil.eu", "frbservices.org",
        "bankofengland.co.uk", "mas.gov.sg", "bis.org",
        "npci.org.in", "ecb.europa.eu",
    ],
    "G15": [
        "bis.org", "fca.org.uk", "federalreserve.gov",
        "mas.gov.sg", "eba.europa.eu", "ecb.europa.eu",
        "bankofengland.co.uk",
    ],
    "G16": [
        "bis.org", "ecb.europa.eu", "federalreserve.gov",
        "mas.gov.sg", "worldbank.org", "imf.org",
        "bankofengland.co.uk", "eba.europa.eu",
    ],
}

# ---------------------------------------------------------------------------
# Search queries per group — enriched for v5 taxonomy
# ---------------------------------------------------------------------------

SEARCH_QUERIES = {
    # G01 — Retail Low-Value Payments
    "G01": [
        "NACHA ACH operating rules guide bulk batch booking PDF",
        "SEPA Credit Transfer SCT rulebook EPC mandate lifecycle PDF",
        "SEPA Direct Debit SDD Core rulebook return codes EPC PDF",
        "BACS direct credit direct debit operating procedures UK PDF",
        "NACH operating procedures NPCI India mandate lifecycle PDF",
        "BECS direct entry Australia AusPayNet bulk payment specifications",
        "GIRO IBG eGIRO Singapore MAS batch payment specifications",
        "PAIN.003 payment initiation ISO 20022 ACH batch format guide",
        "ACH return codes R-transactions NACHA reference guide",
        "future-dated payment scheduling ACH SEPA operating rules",
        "automated clearing house global BIS CPMI World Bank report",
    ],
    # G02 — Faster & Real-Time Payments
    "G02": [
        "FedNow service operating procedures Federal Reserve PDF",
        "RTP real-time payments clearing house operating rules PDF",
        "Faster Payments Service FPS Bank of England operating framework PDF",
        "FAST PayNow MAS Singapore specifications instant payment PDF",
        "UPI unified payments interface NPCI R2P operating guidelines PDF",
        "Pix instant payment Brazil Banco Central specifications PDF",
        "SEPA Instant SCT Inst EPC scheme rulebook PDF",
        "FAWRAN instant payment Qatar central bank specifications",
        "request to pay R2P pain.013 pain.014 EPC scheme guide",
        "proxy alias beneficiary lookup instant payment scheme PDF",
        "throttling scheme membership check real-time payment system BIS",
        "NPP New Payments Platform Australia Osko specifications PDF",
        "PromptPay Thailand instant payment system Bank of Thailand",
    ],
    # G03 — Wholesale & LVPS
    "G03": [
        "Fedwire funds service operating circular Federal Reserve PDF",
        "CHIPS operating rules clearing house LVPS PDF",
        "CHAPS operating procedures rules Bank of England RTGS PDF",
        "TARGET2 T2 RTGS ECB technical specifications user guide PDF",
        "MEPS+ Singapore RTGS MAS specifications PDF",
        "SARIE RTGS SAMA Saudi Arabia large value payment system PDF",
        "intraday liquidity management RTGS LSM gridlock resolution BIS PDF",
        "SWIFT MT103 MT202 high value wire transfer specifications PDF",
        "SWIFT MX ISO 20022 CBPR+ correspondent banking HVPS guide PDF",
        "VAM virtual account management GLCM ear marking LVPS guide",
        "NSF pay-no-pay check wholesale payment system operations PDF",
        "settlement cutoff scheme cutoff high value payment system guide",
        "BIS CPMI large value payment systems report PDF",
    ],
    # G04 — Card Payments
    "G04": [
        "PCI DSS payment card industry data security standard PDF",
        "Visa core rules operating regulations interchange PDF",
        "Mastercard rules bylaws chargeback dispute PDF",
        "EMV chip card contactless specifications EMVco PDF",
        "3D Secure 3DS2 EMVco CNP authentication specifications PDF",
        "ISO 8583 card transaction message standard specifications",
        "card auth clearing settlement cycle acquiring issuing guide",
        "network tokenization scheme token specifications PDF",
        "interchange fees card payment acquiring merchant PDF",
        "RuPay card network NPCI India specifications PDF",
        "card fraud chargeback dispute management Visa Mastercard PDF",
    ],
    # G05 — Cross-Border Payments
    "G05": [
        "SWIFT gpi global payments innovation tracker rulebook PDF",
        "CBPR+ cross-border payments reporting ISO 20022 SWIFT PDF",
        "G20 cross-border payments roadmap BIS IMF PDF",
        "correspondent banking nostro vostro de-risking BIS CPMI report PDF",
        "CLS settlement FX payment versus payment PvP system PDF",
        "Project Nexus cross-border interoperability BIS MAS PDF",
        "Project mBridge wholesale CBDC cross-border BIS report PDF",
        "World Bank remittance prices worldwide report PDF",
        "FX mechanics currency cutoff time zone payment gateway selection",
        "copy service gateway selection cross-border payment operations",
        "SWIFT gpi UETR tracking correspondent banking chain PDF",
    ],
    # G06 — Trade Finance Payments
    "G06": [
        "UCP 600 letters of credit documentary credit rules ICC PDF",
        "URDG 758 demand guarantees bank guarantee rules ICC PDF",
        "SWIFT MT700 letter of credit message specifications PDF",
        "SWIFT MT760 MT767 MT798 bank guarantee trade finance messages PDF",
        "supply chain finance SCF receivables finance guide PDF",
        "standby letter of credit SBLC ISP98 rules PDF",
        "documentary collections URC 522 ICC rules PDF",
        "open account trade receivables finance factoring forfaiting PDF",
        "trade credit insurance export credit agency guide PDF",
        "ICC trade finance survey global report PDF",
        "BIS trade finance payment flows cross-border report PDF",
    ],
    # G07 — Messaging Standards
    "G07": [
        "ISO 20022 pacs payment clearing settlement message specifications PDF",
        "ISO 20022 pain payment initiation message specifications PDF",
        "ISO 20022 camt cash management message specifications PDF",
        "SWIFT MT Category 1 customer payments MT103 specifications PDF",
        "SWIFT MT Category 2 financial institution transfers MT202 PDF",
        "SWIFT MT Category 9 cash management statements MT940 MT942 PDF",
        "ISO 8583 card transaction message standard all fields PDF",
        "CBPR+ HVPS+ CGI-MP ISO 20022 usage guidelines SWIFT PDF",
        "UETR unique end-to-end transaction reference SWIFT guide PDF",
        "MT to MX migration mapping guide SWIFT ISO 20022 PDF",
        "NACHA ACH file format PPD CCD batch header addenda PDF",
        "local domestic payment message format translation framework",
    ],
    # G08 — Digital & Emerging Payments
    "G08": [
        "BIS CBDC central bank digital currency retail wholesale report PDF",
        "IMF central bank digital currency design fintech note PDF",
        "ECB digital euro project investigation report PDF",
        "Project mBridge multi-CBDC platform BIS report PDF",
        "stablecoin regulation oversight BIS FSB IMF report PDF",
        "mobile wallet NFC payment tokenised deposit regulation PDF",
        "BNPL buy now pay later regulation oversight report PDF",
        "QR code payment standard interoperability EMVco PDF",
        "A2A account to account payment open banking overlay PDF",
        "embedded finance super app payment ecosystem report PDF",
        "crypto payment rails digital asset settlement report PDF",
        "e-CNY digital yuan China PBOC retail CBDC report PDF",
    ],
    # G09 — Open Banking & APIs
    "G09": [
        "PSD2 regulatory technical standards SCA EBA PDF",
        "PSD3 open banking EU draft directive proposal PDF",
        "UK open banking OBIE PISP AISP standards API specifications PDF",
        "variable recurring payments VRP open banking UK guide PDF",
        "Berlin Group NextGenPSD2 API specifications PDF",
        "RBI account aggregator AA framework India consent PDF",
        "CDR consumer data right open finance Australia PDF",
        "ASPSP AIS PISP roles PSD2 open banking guide PDF",
        "API interoperability open banking cross-border standards PDF",
        "screen scraping ban SCA strong customer authentication PSD2",
        "consent management open finance API standards report PDF",
    ],
    # G10 — Risk, Fraud, Screening & Compliance
    "G10": [
        "FATF recommendation 16 wire transfer payment screening PDF",
        "OFAC sanctions screening compliance guidance payments PDF",
        "Wolfsberg AML principles correspondent banking payment PDF",
        "SWIFT sanctions screening service guidelines PDF",
        "APP authorised push payment fraud PSR UK report PDF",
        "CNP card not present fraud prevention typologies PDF",
        "AML CFT payment system monitoring FinCrime integration PDF",
        "PCI DSS payment card security block freeze compliance PDF",
        "credit liquidity operational systemic risk taxonomy BIS PDF",
        "RFI request for information sanctions case lifecycle guide",
        "payment fraud risk intraday liquidity operational risk BIS PDF",
        "FinCEN AML compliance customer due diligence rule PDF",
    ],
    # G11 — FMI Governance & Regulation
    "G11": [
        "PFMI principles financial market infrastructure BIS CPMI IOSCO PDF",
        "BIS CPMI payment system oversight annual report PDF",
        "IOSCO principles financial market infrastructure PDF",
        "payment system law central bank oversight designation criteria PDF",
        "systemically important payment system SIPS access policy PDF",
        "non-bank PSP access payment infrastructure competition rules PDF",
        "payment system recovery resolution FMI oversight PDF",
        "tiered access payment system membership criteria PDF",
        "ECB payment system oversight report PDF",
        "Federal Reserve payment system policy oversight PDF",
        "Bank of England FMI supervision annual report PDF",
        "MAS CBUAE SAMA payment system oversight frameworks PDF",
    ],
    # G12 — Payment Economics & Business Models
    "G12": [
        "interchange fee regulation card payment economics PDF",
        "acquiring P&L processor revenue payment economics model PDF",
        "card scheme fees network effects open closed loop economics PDF",
        "four-party payment model issuer acquirer interchange economics PDF",
        "billing framework fees tariff payment scheme commercial model PDF",
        "payment value chain economics BIS report PDF",
        "issuer economics card payment revenue model PDF",
        "merchant service charge MDR acquiring economics guide PDF",
        "payment network competition economics regulation report PDF",
        "scheme commercial models licensing fees pricing guide PDF",
    ],
    # G13 — Payment Technology Stack
    "G13": [
        "payment processing hub engine architecture specifications PDF",
        "payment switching routing settlement engine technical guide PDF",
        "HSM hardware security module key management payment EMV PDF",
        "tokenization gateway architecture payment cloud microservices PDF",
        "STP straight-through processing payment enrichment engine guide",
        "ISO 20022 translation enrichment engine payment hub PDF",
        "bank routing maker-checker payment workflow architecture PDF",
        "event streaming Kafka payment processing architecture PDF",
        "payment certification framework PCI EMVco compliance guide PDF",
        "cloud payment infrastructure microservices resilience guide PDF",
        "payment gateway architecture integration API design guide PDF",
    ],
    # G14 — Payment Operations
    "G14": [
        "SWIFT gpi UETR payment lifecycle tracking guide PDF",
        "payment recall return gCCT gFIT SWIFT gpi operations PDF",
        "camt.110 camt.111 payment investigation inquiry SWIFT PDF",
        "nostro VAM virtual account reconciliation operations guide PDF",
        "statement reconciliation payment operations STP repair PDF",
        "mandate operations direct debit future-dated queue management",
        "payment activity tracking inquiry service operations PDF",
        "copy archive service account posting payment operations guide",
        "bank internal interim final cutoff payment operations PDF",
        "payment repair enrichment prioritisation operations guide PDF",
        "UETR end-to-end payment lifecycle correspondent chain PDF",
    ],
    # G15 — UX & Channels
    "G15": [
        "corporate banking payment portal UX internet banking guide PDF",
        "ERP H2H system integration payment file host-to-host guide PDF",
        "POS terminal merchant checkout payment UX guide PDF",
        "PSP payment gateway checkout integration UX guide PDF",
        "mobile banking payment UX in-app payment standards PDF",
        "standing order payment method selection customer UX guide PDF",
        "ATM IVR branch payment channel integration guide PDF",
        "same-day payment customer cutoff deadline management PDF",
        "market infrastructure connectivity SWIFT messaging integration PDF",
        "payment method selection UX best practice report PDF",
    ],
    # G16 — Data, Analytics & Reporting
    "G16": [
        "payment data platform PDP regulatory reporting framework PDF",
        "payment MI management information reporting KPI dashboard PDF",
        "regulatory data reporting RFD payment system framework PDF",
        "payment data warehouse governance transaction monitoring PDF",
        "reconciliation engine payment data analytics architecture PDF",
        "payment inquiry API analytics BI dashboard specifications PDF",
        "CCAR DFAST Basel III payment regulatory reporting guide PDF",
        "BIS CPMI payment statistics data collection methodology PDF",
        "ECB payment system statistics reporting framework PDF",
        "payment transaction monitoring data analytics report PDF",
        "real-time payment data platform settlement reporting guide PDF",
    ],
}

# Relevance keywords per group for scoring — v5 taxonomy
RELEVANCE_KEYWORDS = {
    "G01": [
        "ACH", "NACHA", "SEPA", "BACS", "BECS", "NACH", "GIRO", "IBG",
        "direct debit", "direct credit", "batch", "bulk booking",
        "mandate lifecycle", "PAIN.003", "return codes", "EPC scheme",
        "future-dated", "automated clearing", "SCT", "SDD",
    ],
    "G02": [
        "RTP", "FedNow", "FPS", "FAST", "PayNow", "UPI", "Pix", "NPP",
        "SEPA Instant", "SCT Inst", "FAWRAN", "QPAY", "PromptPay",
        "instant payment", "real-time payment", "R2P", "request to pay",
        "pain.013", "pain.014", "proxy", "alias", "beneficiary lookup",
        "throttling", "faster payments",
    ],
    "G03": [
        "RTGS", "LVPS", "CHAPS", "Fedwire", "CHIPS", "TARGET2", "T2",
        "MEPS+", "SARIE", "SWIFT", "MT103", "MT202", "CBPR+", "HVPS",
        "intraday liquidity", "LSM", "gridlock", "VAM", "GLCM", "ear marking",
        "NSF", "pay-no-pay", "settlement cutoff", "wholesale payment",
        "large-value", "correspondent banking",
    ],
    "G04": [
        "PCI DSS", "EMV", "ISO 8583", "Visa", "Mastercard", "Amex", "RuPay",
        "3D Secure", "3DS", "CNP", "contactless", "tokenization", "NFC",
        "interchange", "acquiring", "issuing", "chargeback", "dispute",
        "auth", "clearing", "settlement cycle", "network token",
    ],
    "G05": [
        "cross-border", "FX", "remittance", "CLS", "PvP", "CBPR+",
        "SWIFT gpi", "UETR", "correspondent banking", "nostro", "vostro",
        "de-risking", "G20 roadmap", "Nexus", "mBridge", "gateway",
        "currency cutoff", "time zone cutoff", "copy service",
    ],
    "G06": [
        "letter of credit", "LC", "UCP 600", "URDG 758", "bank guarantee",
        "standby LC", "SBLC", "MT700", "MT760", "MT767", "MT798",
        "supply chain finance", "SCF", "receivables finance", "collections",
        "URC 522", "open account", "forfaiting", "factoring",
        "trade finance", "documentary credit",
    ],
    "G07": [
        "ISO 20022", "pacs", "pain", "camt", "MT103", "MT202", "MT940",
        "MT942", "CBPR+", "HVPS+", "CGI-MP", "UETR", "ISO 8583",
        "message translation", "MT to MX", "NACHA", "ACH file format",
        "PAIN.003", "message mapping", "domestic format",
    ],
    "G08": [
        "CBDC", "digital euro", "e-CNY", "mBridge", "stablecoin", "crypto",
        "mobile wallet", "NFC", "BNPL", "QR code", "A2A", "tokenised deposit",
        "embedded finance", "super app", "digital wallet", "wholesale CBDC",
        "retail CBDC", "crypto payment", "digital currency",
    ],
    "G09": [
        "PSD2", "PSD3", "open banking", "OBIE", "AISP", "PISP", "ASPSP",
        "VRP", "variable recurring payments", "Berlin Group", "NextGenPSD2",
        "account aggregator", "CDR", "SCA", "consent management",
        "screen scraping", "open finance", "API interoperability",
    ],
    "G10": [
        "FATF", "OFAC", "sanctions screening", "Wolfsberg", "AML", "CFT",
        "APP fraud", "CNP fraud", "FinCrime", "PCI DSS", "block freeze",
        "RFI screening", "sanctions case", "travel rule", "FATF R16",
        "KYC", "CDD", "beneficial ownership", "credit risk", "liquidity risk",
        "operational risk", "systemic risk", "FinCEN",
    ],
    "G11": [
        "PFMI", "BIS CPMI", "IOSCO", "financial market infrastructure",
        "FMI oversight", "payment system law", "central bank oversight",
        "systemic importance", "access policy", "non-bank PSP",
        "competition rules", "recovery resolution", "designation",
        "tiered access", "oversight framework",
    ],
    "G12": [
        "interchange", "acquiring P&L", "processor revenue", "scheme fees",
        "network effects", "open loop", "closed loop", "billing framework",
        "billing tariff", "issuer economics", "four-party model",
        "MDR", "merchant service charge", "payment value chain",
        "commercial model", "network economics",
    ],
    "G13": [
        "payment hub", "payment engine", "switching", "routing engine",
        "settlement engine", "HSM", "key management", "tokenization",
        "gateway architecture", "cloud", "microservices", "STP",
        "translation engine", "enrichment", "maker-checker",
        "event streaming", "Kafka", "certification", "ISO 20022 migration",
    ],
    "G14": [
        "SWIFT gpi", "UETR", "payment recall", "return", "investigation",
        "camt.110", "camt.111", "nostro recon", "VAM recon",
        "statement reconciliation", "mandate ops", "future-dated queue",
        "payment activity tracking", "inquiry service", "copy archive",
        "account posting", "cutoff", "STP", "repair", "enrichment",
    ],
    "G15": [
        "corporate banking portal", "internet banking", "mobile banking",
        "ERP H2H", "host-to-host", "POS terminal", "merchant checkout",
        "PSP gateway", "in-app payment", "standing order", "ATM", "IVR",
        "same-day cutoff", "customer cutoff", "market infrastructure",
        "payment method selection", "checkout UX",
    ],
    "G16": [
        "payments data platform", "PDP", "MI report", "regulatory reporting",
        "RFD", "data warehouse", "payment governance", "reconciliation engine",
        "inquiry API", "KPI", "BI dashboard", "CCAR", "DFAST", "Basel III",
        "transaction monitoring", "payment analytics", "payment statistics",
    ],
}

# Domains to always downgrade (low-authority for payment docs)
LOW_QUALITY_DOMAINS = [
    "reddit.com", "twitter.com", "linkedin.com", "facebook.com",
    "medium.com", "quora.com", "stackoverflow.com", "github.com",
    "youtube.com", "wikipedia.org", "investopedia.com",
]


# ---------------------------------------------------------------------------
# Search helpers
# ---------------------------------------------------------------------------

def search_ddg(query: str, max_results: int = 10) -> list:
    """
    Search DuckDuckGo and return a list of result dicts.
    Each dict has: title, href, body.
    """
    if not HAS_DDG:
        print("[ERROR] duckduckgo-search is not installed.")
        print("        Run: pip install duckduckgo-search")
        return []
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return results
    except Exception as e:
        print(f"  [WARN] Search failed for query '{query[:60]}': {e}")
        return []


def _get_domain(url: str) -> str:
    """Extract base domain from URL."""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()
        if domain.startswith("www."):
            domain = domain[4:]
        return domain
    except Exception:
        return ""


def _is_pdf_url(url: str, title: str = "", snippet: str = "") -> bool:
    """Heuristically detect if this result is likely a PDF."""
    if url.lower().endswith(".pdf"):
        return True
    if "/pdf/" in url.lower() or "filetype=pdf" in url.lower():
        return True
    combined = (title + " " + snippet).lower()
    if "[pdf]" in combined or "(pdf)" in combined:
        return True
    return False


def score_result(result: dict, group_id: str) -> int:
    """
    Score a search result for relevance and authority.

    Scoring:
      +5  URL domain is in TRUSTED_DOMAINS for this group
      +2  URL ends in .pdf or looks like a PDF
      +1  per relevance keyword found in title or snippet (max 5)
      -3  domain is in LOW_QUALITY_DOMAINS
    """
    url = result.get("href", "")
    title = result.get("title", "")
    snippet = result.get("body", "")
    domain = _get_domain(url)

    score = 0

    # Trusted domain bonus
    trusted = TRUSTED_DOMAINS.get(group_id, [])
    for td in trusted:
        if domain == td or domain.endswith("." + td):
            score += 5
            break

    # PDF bonus
    if _is_pdf_url(url, title, snippet):
        score += 2

    # Relevance keywords
    keywords = RELEVANCE_KEYWORDS.get(group_id, [])
    combined_text = (title + " " + snippet).lower()
    kw_hits = 0
    for kw in keywords:
        if kw.lower() in combined_text:
            kw_hits += 1
    score += min(kw_hits, 5)

    # Low quality penalty
    for lq in LOW_QUALITY_DOMAINS:
        if domain == lq or domain.endswith("." + lq):
            score -= 3
            break

    return score


def deduplicate(candidates: list) -> list:
    """Remove duplicate URLs, keeping the highest-scored entry."""
    seen_urls = {}
    for c in candidates:
        url = c["url"]
        # Normalise: strip trailing slash and fragment
        norm = url.rstrip("/").split("#")[0]
        if norm not in seen_urls or c["score"] > seen_urls[norm]["score"]:
            seen_urls[norm] = c
    return list(seen_urls.values())


# ---------------------------------------------------------------------------
# Discovery orchestration
# ---------------------------------------------------------------------------

def discover_documents(group_id: str, max_results_per_query: int = 8,
                       min_score: int = 1, delay_seconds: float = 1.5) -> list:
    """
    Run all search queries for a group and return a scored, deduplicated
    candidate list sorted by score descending.

    Each candidate dict:
        url, title, snippet, domain, score, is_pdf, query_source
    """
    group_meta = GROUP_BY_ID.get(group_id.upper())
    if not group_meta:
        print(f"[ERROR] Unknown group: {group_id}")
        sys.exit(1)

    queries = SEARCH_QUERIES.get(group_id.upper(), [])
    if not queries:
        print(f"[WARN] No search queries defined for {group_id}.")
        return []

    print(f"\n[discover] Searching for documents — {group_id}: {group_meta['title']}")
    print(f"           Running {len(queries)} queries via DuckDuckGo...\n")

    all_raw = []
    for i, query in enumerate(queries, 1):
        print(f"  [{i:02d}/{len(queries):02d}] {query[:70]}")
        results = search_ddg(query, max_results=max_results_per_query)
        for r in results:
            r["_query_source"] = query
        all_raw.extend(results)
        if i < len(queries):
            time.sleep(delay_seconds)  # polite rate limiting

    print(f"\n  Raw results collected: {len(all_raw)}")

    # Score and build candidates
    candidates = []
    for r in all_raw:
        url = r.get("href", "")
        if not url or not url.startswith("http"):
            continue
        score = score_result(r, group_id.upper())
        if score < min_score:
            continue
        candidates.append({
            "url": url,
            "title": r.get("title", "").strip(),
            "snippet": r.get("body", "").strip()[:200],
            "domain": _get_domain(url),
            "score": score,
            "is_pdf": _is_pdf_url(url, r.get("title", ""), r.get("body", "")),
            "query_source": r.get("_query_source", ""),
        })

    # Deduplicate and sort
    candidates = deduplicate(candidates)
    candidates.sort(key=lambda x: x["score"], reverse=True)

    print(f"  After deduplication and scoring: {len(candidates)} candidates")
    return candidates


# ---------------------------------------------------------------------------
# Review / approval UI
# ---------------------------------------------------------------------------

def print_review_table(candidates: list, group_meta: dict) -> None:
    """Print a numbered review table to the console."""
    gid = group_meta["id"]
    gtitle = group_meta["title"]

    width = 80
    print("\n" + "=" * width)
    print(f"  Auto-discovered candidates for {gid} — {gtitle}")
    print("=" * width)
    print(f"  {'#':<4} {'Score':<7} {'Type':<6} {'Domain':<30} {'Title'}")
    print("  " + "-" * (width - 2))

    for i, c in enumerate(candidates, 1):
        score_stars = "★" * min(c["score"], 5) + "☆" * max(0, 5 - min(c["score"], 5))
        doc_type = "PDF  " if c["is_pdf"] else "HTML "
        domain = c["domain"][:28]
        title = c["title"][:45] + ("…" if len(c["title"]) > 45 else "")
        print(f"  {i:<4} {score_stars:<7} {doc_type:<6} {domain:<30} {title}")

    print("=" * width)
    print(f"\n  Total: {len(candidates)} candidates")
    print(f"\n  To see URL + snippet for a specific entry, type its number first.")
    print(f"\n  Select which to include:")
    print(f"    all        — include all {len(candidates)} candidates")
    print(f"    1,3,5      — include specific numbers")
    print(f"    1-10       — include a range")
    print(f"    1-5,8,10   — mix of range and individual")
    print(f"    none       — skip (no manifest saved)\n")


def print_candidate_detail(candidates: list, selection: str) -> None:
    """Print full URL and snippet for a comma-separated list of numbers."""
    try:
        nums = [int(x.strip()) for x in selection.split(",") if x.strip().isdigit()]
        for n in nums:
            if 1 <= n <= len(candidates):
                c = candidates[n - 1]
                print(f"\n  [{n}] {c['title']}")
                print(f"      URL     : {c['url']}")
                print(f"      Domain  : {c['domain']}")
                print(f"      Score   : {c['score']}")
                print(f"      Type    : {'PDF' if c['is_pdf'] else 'HTML'}")
                print(f"      Snippet : {c['snippet'][:300]}")
    except Exception:
        pass


def get_user_selection(candidates: list) -> list:
    """
    Interactive review loop.
    Returns the list of approved candidates.
    """
    while True:
        raw = input("  Your selection: ").strip()

        if not raw:
            continue

        # Detail view request (just numbers, no range/all/none)
        if re.match(r"^\d[\d,\s]*$", raw) and "-" not in raw and "all" not in raw.lower():
            # Check if it looks like they want details (single number or small list
            # with no obvious "select all" intent)
            detail_nums = [x.strip() for x in raw.split(",") if x.strip().isdigit()]
            if len(detail_nums) <= 3:
                print_candidate_detail(candidates, raw)
                print("\n  (Enter your selection again, or use 'all', range, or list)")
                continue

        if raw.lower() == "none":
            return []

        if raw.lower() == "all":
            return candidates

        # Parse ranges and individual numbers
        selected_indices = set()
        parts = [p.strip() for p in raw.split(",")]
        valid = True
        for part in parts:
            if not part:
                continue
            if "-" in part:
                bounds = part.split("-")
                if len(bounds) == 2:
                    try:
                        lo, hi = int(bounds[0]), int(bounds[1])
                        selected_indices.update(range(lo, hi + 1))
                    except ValueError:
                        print(f"  [!] Invalid range: '{part}' — try again.")
                        valid = False
                        break
            else:
                try:
                    selected_indices.add(int(part))
                except ValueError:
                    print(f"  [!] Not a number: '{part}' — try again.")
                    valid = False
                    break

        if not valid:
            continue

        # Validate bounds
        out_of_range = [n for n in selected_indices if n < 1 or n > len(candidates)]
        if out_of_range:
            print(f"  [!] Numbers out of range: {out_of_range}. Valid: 1–{len(candidates)}")
            continue

        approved = [candidates[n - 1] for n in sorted(selected_indices)]
        print(f"\n  {len(approved)} document(s) approved.")
        return approved


# ---------------------------------------------------------------------------
# YAML manifest generation
# ---------------------------------------------------------------------------

def _infer_doc_type(candidate: dict) -> str:
    """Return 'pdf' or 'html' based on URL and is_pdf flag."""
    if candidate["is_pdf"]:
        return "pdf"
    url = candidate["url"].lower()
    if url.endswith(".htm") or url.endswith(".html"):
        return "html"
    return "html"


def _infer_source(candidate: dict) -> str:
    """Return a human-readable source name from domain."""
    domain = candidate["domain"]
    # Map known domains to readable names
    source_map = {
        "swift.com": "SWIFT",
        "bankofengland.co.uk": "Bank of England",
        "federalreserve.gov": "Federal Reserve",
        "newyorkfed.org": "New York Fed",
        "frbservices.org": "Federal Reserve Banks",
        "bis.org": "BIS",
        "ecb.europa.eu": "ECB",
        "theclearinghouse.org": "The Clearing House",
        "chips.org": "CHIPS",
        "mas.gov.sg": "MAS",
        "sama.gov.sa": "SAMA",
        "centralbank.ae": "CBUAE",
        "rba.gov.au": "RBA",
        "nacha.org": "NACHA",
        "europeanpaymentscouncil.eu": "EPC",
        "bundesbank.de": "Bundesbank",
        "worldbank.org": "World Bank",
        "imf.org": "IMF",
        "npci.org.in": "NPCI",
        "rbi.org.in": "RBI",
        "pcisecuritystandards.org": "PCI SSC",
        "visa.com": "Visa",
        "mastercard.com": "Mastercard",
        "emvco.com": "EMVco",
        "fatf-gafi.org": "FATF",
        "ofac.treas.gov": "OFAC",
        "fincen.gov": "FinCEN",
        "eba.europa.eu": "EBA",
        "fca.org.uk": "FCA",
        "openbanking.org.uk": "OBIE",
        "cfpb.gov": "CFPB",
        "bcb.gov.br": "BCB",
        "auspaynet.com.au": "AusPayNet",
        "paymentscanada.ca": "Payments Canada",
        "cls-group.com": "CLS Group",
        "gsma.com": "GSMA",
        "iso.org": "ISO",
        "iso20022.org": "ISO 20022",
        # Trade finance
        "icc.org": "ICC",
        "ictf.com": "ICTF",
        "adb.org": "ADB",
        # Open banking
        "berlin-group.org": "Berlin Group",
        "openbanking.org.uk": "OBIE",
        # Risk & compliance
        "fatf-gafi.org": "FATF",
        "ofac.treas.gov": "OFAC",
        "fincen.gov": "FinCEN",
        "wolfsberg-principles.com": "Wolfsberg Group",
        "pcisecuritystandards.org": "PCI SSC",
        "psr.org.uk": "PSR",
        # FMI governance
        "iosco.org": "IOSCO",
        # Cross-border
        "nexus.org": "Nexus",
        "theclearinghouse.org": "The Clearing House",
        "chips.org": "CHIPS",
        "remittanceprices.worldbank.org": "World Bank Remittances",
        # Cards
        "emvco.com": "EMVco",
        "americanexpress.com": "Amex",
        "npci.org.in": "NPCI",
    }
    for key, name in source_map.items():
        if domain == key or domain.endswith("." + key):
            return name
    # Fallback: capitalise domain root
    parts = domain.split(".")
    return parts[-2].upper() if len(parts) >= 2 else domain


def build_manifest(approved: list, group_id: str) -> dict:
    """Build a YAML-ready manifest dict from approved candidates."""
    group_meta = GROUP_BY_ID[group_id.upper()]
    gnum = group_id.lstrip("Gg").lstrip("0") or "1"

    documents = []
    for i, c in enumerate(approved, 1):
        doc_id = f"g{gnum.zfill(2)}-auto-{i:03d}"
        source = _infer_source(c)
        doc_type = _infer_doc_type(c)

        documents.append({
            "id": doc_id,
            "label": c["title"] or f"{source} — {group_meta['title']}",
            "source": source,
            "tier": "auto",
            "url": c["url"],
            "type": doc_type,
            "notes": f"Auto-discovered. Score: {c['score']}. Query: {c['query_source'][:80]}",
        })

    return {
        "group": group_id.upper(),
        "group_title": group_meta["title"],
        "folder": group_meta["folder"],
        "documents": documents,
    }


def save_manifest(manifest: dict, output_dir: Path) -> Path:
    """Write manifest to a YAML file. Returns the file path."""
    group_id = manifest["group"]
    gnum = group_id.lstrip("G").zfill(2)
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / f"group{gnum}.yaml"

    # If file already exists, back it up
    if out_path.exists():
        backup = out_path.with_suffix(".yaml.bak")
        out_path.rename(backup)
        print(f"  [backup] Existing manifest backed up → {backup.name}")

    with open(out_path, "w", encoding="utf-8") as fh:
        yaml.dump(manifest, fh, default_flow_style=False,
                  allow_unicode=True, sort_keys=False, width=120)

    print(f"  [saved] Manifest written → {out_path}")
    return out_path


# ---------------------------------------------------------------------------
# Main entry point (standalone + called from main.py)
# ---------------------------------------------------------------------------

def run_discovery(group_id: str, output_dir: Path,
                  max_results_per_query: int = 8,
                  min_score: int = 1) -> Optional[Path]:
    """
    Full discovery flow: search → score → review → save.
    Returns the saved manifest path, or None if user chose 'none'.
    """
    if not HAS_DDG:
        print("\n[ERROR] duckduckgo-search is required for auto-discovery.")
        print("        Install it with:  pip install duckduckgo-search\n")
        return None

    group_id = group_id.upper()
    group_meta = GROUP_BY_ID.get(group_id)
    if not group_meta:
        print(f"[ERROR] Unknown group ID: {group_id}")
        print(f"        Valid groups: {', '.join(g['id'] for g in GROUPS)}")
        return None

    # Step 1: Search + score
    candidates = discover_documents(
        group_id,
        max_results_per_query=max_results_per_query,
        min_score=min_score,
    )

    if not candidates:
        print(f"\n[WARN] No candidates found for {group_id}. Try lowering --min-score.")
        return None

    # Step 2: Review
    print_review_table(candidates, group_meta)
    approved = get_user_selection(candidates)

    if not approved:
        print(f"\n  [skip] No documents selected. No manifest saved.")
        return None

    # Step 3: Build + save manifest
    manifest = build_manifest(approved, group_id)
    out_path = save_manifest(manifest, output_dir)

    print(f"\n  {len(approved)} document(s) saved to manifest.")
    print(f"  You can now run:  python main.py --group {group_id}\n")
    return out_path


def main():
    parser = argparse.ArgumentParser(
        description="Auto-discover payment documents for a KB group.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python discover.py --group G03
  python discover.py --group G03 --max-results 12
  python discover.py --group ALL
  python discover.py --group G03 --output url-lists/
        """,
    )
    parser.add_argument("--group", "-g", required=True,
                        help="Group to discover: G01–G16 or ALL")
    parser.add_argument("--output", "-o", default="url-lists",
                        help="Directory to save YAML manifests (default: url-lists/)")
    parser.add_argument("--max-results", type=int, default=8,
                        help="Max DuckDuckGo results per query (default: 8)")
    parser.add_argument("--min-score", type=int, default=1,
                        help="Minimum relevance score to include (default: 1)")
    args = parser.parse_args()

    output_dir = Path(args.output).expanduser().resolve()

    group_arg = args.group.upper()
    if group_arg == "ALL":
        groups = [g["id"] for g in GROUPS]
    else:
        groups = [group_arg]

    for gid in groups:
        run_discovery(
            group_id=gid,
            output_dir=output_dir,
            max_results_per_query=args.max_results,
            min_score=args.min_score,
        )
        if len(groups) > 1:
            print("\n" + "-" * 40 + "\n")


if __name__ == "__main__":
    main()
