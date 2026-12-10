# Harada map → knowledge-library coverage

Maps every action in the two Harada maps to the library group(s) whose documents support it.
Groups G17–G21 were added in taxonomy v6 specifically to close the gaps found here.
Actions marked **— (practice)** are habits or leadership/personal actions with no regulatory or
industry source documents; they are listed for completeness, not covered by the library.

Group key: G01 retail low-value · G02 faster/RTP · G03 wholesale/LVPS · G04 cards · G05 cross-border ·
G06 trade finance · G07 messaging standards · G08 digital & emerging · G09 open banking & APIs ·
G10 risk, fraud & compliance · G11 FMI governance · G12 economics · G13 technology stack · G14 operations ·
G15 UX & channels · G16 data & analytics · **G17 licensing, safeguarding & conduct** ·
**G18 operational resilience** · **G19 merchant acquiring & checkout performance** ·
**G20 AI & agentic payments** · **G21 strategy, market intelligence & product craft**

## Map 1 — Global Payments Product Leadership (2026 edition)

### 1. Customer discovery
| # | Action | Groups |
|---|---|---|
| 1 | Interview payers and merchants | G21 (discovery references) |
| 2 | Segment customers by payment need | G21, G15 |
| 3 | Observe checkout and cash-out | G15, G19 |
| 4 | Quantify failed-payment pain | G19, G14 |
| 5 | Rank underserved segments | G21, G12 (financial inclusion) |
| 6 | Test willingness to switch | G21 |
| 7 | Prototype a clearer payment journey | G15 |
| 8 | Choose a problem and success metric | G21, G16 |

### 2. Rails & acceptance
| # | Action | Groups |
|---|---|---|
| 9 | Trace card issuing through acquiring | G04 |
| 10 | Compare UPI, Pix, FedNow and SEPA Instant | G02 |
| 11 | Choose batch credit or high-value wire | G01, G03 |
| 12 | Design recurring debit consent | G01 (mandates), G09 (VRP) |
| 13 | Select wallet, QR and contactless options | G08, G04 |
| 14 | Pilot open-banking payments | G09 |
| 15 | Define safe retries after timeouts | **G19**, G13 |
| 16 | Choose a rail by reach, cost and finality | G01, G02, G03, G11, G12 |

### 3. Cross-border & FX
| # | Action | Groups |
|---|---|---|
| 17 | Select a remittance corridor | G05, G21 (statistics) |
| 18 | Map correspondents and local payout partners | G05 |
| 19 | Quote fees, FX and net receipt | G05, G12 |
| 20 | Set rate-lock and expiry terms | G05, **G17** (disclosure rules) |
| 21 | Set ISO 20022 data requirements | G07, G05 |
| 22 | Design end-to-end transfer tracking | G14, G05 |
| 23 | Resolve short or delayed payouts | G14 |
| 24 | Assess instant links and digital settlement assets | G05, G08 |

### 4. Pricing & economics
| # | Action | Groups |
|---|---|---|
| 25 | Break down merchant fees | G12, G04 |
| 26 | Calculate contribution per payment | G12 |
| 27 | Estimate fraud and dispute costs | G10, **G19**, G04 |
| 28 | Model funding and FX exposure | G12, G03 |
| 29 | Price faster merchant payouts | **G19**, G12 |
| 30 | Stress-test volume and partner fees | G12 |
| 31 | Negotiate partner pricing tiers | G12 |
| 32 | Approve a break-even business case | G12, **G21** |

### 5. Risk, regulation & trust
| # | Action | Groups |
|---|---|---|
| 33 | Map licences by market and activity | **G17**, G11 |
| 34 | Define customer and merchant onboarding checks | G10, **G19** |
| 35 | Agree AML and sanctions controls | G10 |
| 36 | Design payee verification and scam warnings | G02, G10 |
| 37 | Balance fraud loss against false declines | **G19**, G10 |
| 38 | Scope PCI DSS and privacy obligations | G04, **G17** |
| 39 | Verify customer funds are safeguarded | **G17** |
| 40 | Define dispute and reimbursement journeys | **G17**, G04, G10 |

### 6. Settlement & operations
| # | Action | Groups |
|---|---|---|
| 41 | Map authorization through funds availability | G04, **G19**, G14 |
| 42 | Set settlement cutoffs and payout promises | G14, **G19** |
| 43 | Size weekend liquidity buffers | G03, G02 |
| 44 | Explain reserves and payout deductions | **G19** |
| 45 | Reconcile ledger, processor and bank records | G14, G16 |
| 46 | Resolve breaks and verify month-end balances | G14, G16 |
| 47 | Set refund and reversal timelines | **G19**, **G17** |
| 48 | Rehearse outages and customer updates | **G18** |

### 7. Analytics & delivery
| # | Action | Groups |
|---|---|---|
| 49 | Separate checkout conversion from authorization | **G19** |
| 50 | Segment declines by issuer and method | **G19**, G16 |
| 51 | Set payment status and API acceptance criteria | G09, G13, **G19** |
| 52 | Test routing with loss and margin guardrails | **G19** |
| 53 | Select a processor against service targets | **G19**, **G18** |
| 54 | Pilot with merchants and train support | **G21**, G15 |
| 55 | Set launch and rollback thresholds | **G21**, **G18** |
| 56 | Review cohort adoption and retention | G16, **G21** |

### 8. Strategy & leadership
| # | Action | Groups |
|---|---|---|
| 57 | Set a three-year payments vision | **G21** |
| 58 | Rank markets by demand and right to win | **G21** |
| 59 | Allocate a budget across competing bets | **G21** |
| 60 | Decide what to build, buy or partner on | **G21**, G13 |
| 61 | Choose a use case for delegated AI payments | **G20** |
| 62 | Agree outcomes across product, risk and sales | **G21** |
| 63 | Coach PMs through evidence reviews | — (practice); G21 references |
| 64 | Defend a scale, revise or stop decision | **G21** |

## Map 2 — World-Class Payments PM (Jan–Dec 2027)

### P1. Payments domain mastery
| Action | Cadence | Groups |
|---|---|---|
| 20-min rail/scheme micro-lesson | Daily | G01–G09 (any rail) |
| Read one ISO 20022 message end-to-end (pacs/pain/camt) | Weekly | G07 |
| Teardown one product: Wise, Stripe, Adyen, Airwallex, PayPal | Monthly | **G21** (annual reports), **G19** |
| Map lifecycle of 6 rails: RTP, ACH, SWIFT, cards, QR/A2A, wallets | Q1 | G01, G02, G03, G04, G05, G08 |
| Rails matrix: speed, cost, finality, liquidity, fraud liability | Q1 | G01–G04, G11, G12 |
| Settlement & liquidity: RTGS, DNS, prefunding, FX, nostro/vostro | Q2 | G03, G05, G14 |
| Cross-border models: correspondent, Nexus-style links, PvP, stablecoins | Q2 | G05, G08 |
| Track G20 cross-border 2027 targets | Quarterly | G05 |

### P2. Regulation, risk & compliance
| Action | Cadence | Groups |
|---|---|---|
| Regulatory scan: MAS, CBUAE, EU, RBI, Fed, BIS CPMI | Weekly | G11, **G17**, G10, **G18** |
| Sanctions, AML & FATF R16 payment-transparency deep-dive | Q1 | G10 |
| Verification / Confirmation of Payee patterns across markets | Q1 | G02, G10 |
| One-pager per regime: SG PSA, UAE RPSCS, EU PSD3/PSR & IPR, India PSS Act | Q1–Q2 | **G17**, G11, G09, G02 |
| Fraud economics: APP scams, reimbursement models, liability shift | Q2 | G10, **G17**, G04 |
| Ship one compliance-as-a-feature design in live work | Q2 | — (practice); G10, **G17** |
| Reusable multi-market regulatory impact template | Q3 | **G17**, G11 |
| Earn one external payments / compliance credential | Q4 | — (practice) |

### P3. Product craft
| Action | Cadence | Groups |
|---|---|---|
| Write outcome + metric before any solution | Daily | — (practice); **G21** |
| 2 user conversations: treasurers, ops, merchants, payers | Weekly | — (practice) |
| Decision log + weekly reflection | Weekly | — (practice) |
| Product strategy for one payments product: diagnosis → policy → actions | Q1 | **G21** |
| Run one full discovery cycle with an opportunity-solution tree | Q2 | **G21** |
| Own and ship one measurable outcome end-to-end | Q3 | — (practice) |
| Prioritise backlog by cost-of-delay; publish the rationale | Quarterly | **G21** |
| One product book: Cagan, Torres, Rumelt, Perri | Quarterly | **G21** (link-only, copyrighted) |

### P4. Commercial acumen
| Action | Cadence | Groups |
|---|---|---|
| Product KPI pack: volume, STP rate, cost/txn, fraud bps, NPS | Monthly | G16, G14, **G21** |
| Revenue models: interchange, scheme fees, FX margin, float, SaaS | Q1 | G12 |
| Unit-economics model for one flow: cost/txn, margin, break-even | Q1 | G12 |
| Business case with NPV / payback for one initiative | Q2 | G12, **G21** |
| Pricing teardown: corporate cross-border & FX transparency | Q2 | G05, G12 |
| Transaction-banking P&L: fees vs NII vs deposit value | Q3 | G12, **G21** |
| GTM: sales enablement + partner pitch | Q3 | — (practice); **G21** |
| Read one annual report / letter: Adyen, Visa, Wise, Stripe | Quarterly | **G21** |

### P5. Tech, data & AI fluency
| Action | Cadence | Groups |
|---|---|---|
| SQL drill on payments / reconciliation data | Weekly | G16 |
| Pair with an engineer on a design review | Monthly | — (practice); G13 |
| Read & design an OpenAPI spec for payment initiation + status | Q1 | G09, **G19** |
| Architecture: hubs, orchestration, idempotency, events, retries | Q2 | G13, **G19** |
| Reconciliation & analytics with camt.053 / camt.054 data | Q2 | G07, G14, G16 |
| Ship one AI use case, e.g. exception triage on your payments knowledge base | Q2 | **G20**; the library itself (`_export/chunks`) |
| Tokenised money: stablecoins, tokenised deposits, wholesale CBDC | Q3 | G08 |
| Write NFRs (latency, availability, scale) with architect sign-off | Q3 | G13, **G18** |

### P6. Leadership & influence
| Action | Cadence | Groups |
|---|---|---|
| One structured memo (Pyramid Principle) | Weekly | **G21** (link-only reference) |
| Commitment review: decline low-leverage asks | Weekly | — (practice) |
| Mentor 2 BAs / POs | Monthly | — (practice) |
| Stakeholder map + 1:1 cadence | Q1 → Monthly | — (practice) |
| Present a product strategy to senior leadership | Q2 | **G21** |
| 360° feedback twice; act on the top theme | Q2 · Q4 | — (practice) |
| Lead a cross-team working group to a decision | Q3 | — (practice) |
| Resolve one hard trade-off with data; document it | Q4 | G16, **G21** |

### P7. Market presence & network
| Action | Cadence | Groups |
|---|---|---|
| Coffee chat with a payments PM / leader | Weekly | — (practice) |
| Two LinkedIn posts with original payments insight | Monthly | any group (source material) |
| One long-form deep-dive (12 for the year) | Monthly | any group (source material) |
| Join one community: Money20/20, ISO 20022 / payments forums | Q1 | — (practice) |
| Portfolio: 3 case studies (problem, bets, results) | Q2 | — (practice) |
| Speak at a meetup or webinar | Q3 | — (practice) |
| Deliver a conference talk | Q4 | — (practice) |
| 10 deep relationships with product leaders at top payments firms | Q4 | — (practice) |

### P8. Energy, family & character
All eight actions (sleep anchor, phone-free time with daughter, Harada diary, strength training,
badminton, family planning hour, Seva, energy audit) are personal practices — out of scope for the library.
