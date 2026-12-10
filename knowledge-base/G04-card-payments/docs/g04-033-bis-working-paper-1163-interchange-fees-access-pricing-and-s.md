---
document_id: g04-033
title: 'BIS — Working Paper 1163: Interchange fees, access pricing and sub-acquirers in payment markets (2024)'
group: G04
group_title: Card Payments
also_in:
- G12
source: Bank for International Settlements
regulator: BIS
jurisdiction: GLOBAL
doc_type: report
tier: '2'
status: reference
effective_date: 2024-01
licence: public
source_url: https://www.bis.org/publications/working-paper-1163-interchange-fees-access-pricing-and-sub-acquirers-payment-markets.pdf
format: pdf
page_count: 24
retrieved: '2026-12-10'
retrieval_status: OK
sha256: aa019fad9079f156d5341ab4b9685fd7a110a2471f99031d30811100b0a0ea22
converter: pymupdf4llm/2.0
tags:
- bis
- g04
- global
- interchange
- report
---

# BIS — Working Paper 1163: Interchange fees, access pricing and sub-acquirers in payment markets (2024)

> **Publisher:** Bank for International Settlements · **Jurisdiction:** GLOBAL · **Type:** report · **Tier:** 2 · **Status:** reference · **Date:** 2024-01  
> **Source:** <https://www.bis.org/publications/working-paper-1163-interchange-fees-access-pricing-and-sub-acquirers-payment-markets.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 24 · **Original:** [g04-033-bis-working-paper-1163-interchange-fees-access-pricing-and-s.pdf](../originals/g04-033-bis-working-paper-1163-interchange-fees-access-pricing-and-s.pdf)  
> Acquiring market structure, payment facilitators and interchange; replaces wrong work367 link

---

<!-- page 1 -->

BIS Working Papers No 1163

Interchange fees, access pricing and sub-acquirers in payment markets

by Jose Aurazo

Monetary and Economic Department

January 2024

JEL classification: G21, L11, L4, L5.

Keywords: Access pricing, interchange fees, payment cards, payment facilitators, two-sided markets

<!-- page 2 -->

BIS Working Papers are written by members of the Monetary and Economic Department of the Bank for International Settlements, and from time to time by other economists, and are published by the Bank. The papers are on subjects of topical interest and are technical in character. The views expressed in them are those of their authors and not necessarily the views of the BIS.

This publication is available on the BIS website (www.bis.org).

- _© Bank for International Settlements 2024. All rights reserved. Brief excerpts may be reproduced or translated provided the source is stated._

ISSN 1020-0959 (print) ISSN 1682-7678 (online)

<!-- page 3 -->

# **Interchange fees, access pricing and sub-acquirers in payment markets**<sup>∗</sup>

Jose Aurazo<sup>†</sup>

January 2024

### **Abstract**

Sub-acquirers, also known as payment facilitators, have played a vital role in fostering merchant digital payments acceptance, particularly in developing countries. To provide access to digital payments (ie card acceptance) to merchants, sub-acquirers do not have a direct connection with the card network but through the acquirer. This paper aims to study the optimal pricing in the payments industry when: i) the sub-acquirers and acquirers compete in the same downstream market, and ii) the sub-acquirers enter niche markets that are not covered yet (eg micro and small-sized merchants). In the first scenario, a conflict arises as the acquirer might have incentives to deter entry by charging prohibitive access fees. In the second scenario, the acquirer obtains an extra profit from granting access to the card network for the sub-acquirers, and welfare increases. That said, the regulator can play a relevant role in the first scenario by setting an access fee to allow socially but not privately desirable entry.

**Keywords** : Access pricing, Interchange fees, Payment cards, Payment facilitators, Twosided markets

**JEL Classification** : G21, L11, L4, L5

> ∗I acknowledge financial support from the FIT IN Initiative led by the Toulouse School of Economics in partnership with the Bill & Melinda Gates Foundation. Most parts of this paper were done during my master’s studies at TSE (2021-2022). I am grateful to Carola Müller, Raul Morales, and Anahi Rodriguez for our very insightful discussions as research team. I thank Matthieu Bouvard, Carola Müller, Jon Frost, Yang Ji (discussant) and the participants at the FIT IN Initiative: Workshop on Mobile Money Interoperability (Toulouse, 2022) and II Regional Conference on Payments and FMIs (Bogota, 2023) for constructive comments. The opinions shared in this paper are solely my own and do not necessarily reflect those of the Bank for International Settlements or the Central Reserve Bank of Peru. All errors and omissions are my own.

> †Bank for International Settlements and Central Reserve Bank of Peru. Visiting Economist at the BIS Representative Office for the Americas. Email: jose.aurazo@bis.org

<!-- page 4 -->

## **1 Introduction**

Over the last decades, credit, debit and prepaid cards have become more important in retail payments as a substitute for cash. Moreover, the coronavirus pandemic highlighted the relevance of digital payments; in particular, card payments as an alternative when fearing viral transmission through cash (banknotes and coins) (Alfonso et al., 2020; Auer et al., 2020). Despite these positive facts, low-income and unbanked people still use cash as their only payment instrument (Aurazo and Vega, 2021b; Shy, 2020) and many micro and smallsized businesses do not accept means of payment other than cash in developing countries. A few reasons behind the low merchant card acceptance are related to demand-side factors such as tax evasion (Aurazo, 2020; Aurazo and Vasquez, 2020; Aurazo and Vega, 2021a) or supply-side factors such as cost inefficiencies and operational risk management (Müller, 2023).

In this context, new players so-called payment facilitators/aggregators or more generally subacquirers<sup>1</sup> , are playing a relevant role in fostering card acceptance, specially for micro and small-sized businesses and in developing countries. They offer a new value-added product by providing an easier and cheaper way of accepting cards for merchants. Indeed, subacquirers could bring an efficient remedy to the higher costs that merchants usually face (due to vertical and horizontal integration and exclusivity arrangements between acquirers and card networks) or the null perception of a real benefit from accepting payment cards<sup>2</sup> . Unlike acquirers, sub-acquirers do not have a direct connection with the card network but through the acquirer to provide merchant card acceptance, and thus an anti-competitive behaviour could arise.

The paper aims to analyse the optimal pricing (interchange fees, access charges, cardholder price and merchant discount rates) when the sub-acquirer competes with the acquirer in the same downstream market and in niche markets (which are not covered yet). In the first scenario, the acquirer might have incentives to deter entry by setting prohibitive access fees to sub-acquirers, while in the second scenario the acquirer is less likely to deter entry as it obtains an extra profit from granting access in this new market.

The model is built upon Rochet and Tirole (2011) but includes a sixth player (sub-acquirer) that can compete with the acquirer in the downstream market, and splits the acquiring market into upstream and downstream activities. On the one side, there is an upstream market in which the acquirer grants connection with the card network and allows transactions from sub-acquirers to be validated and processed; on the other side, there is a downstream market in which acquirers provide card acceptance to merchants and they can compete with sub-

> 1In the card industry, there is a large discussion about payment aggregators and payment facilitators. For simplicity, this paper treats both terms as sub-acquirers (third-party providers) that have a contractual relationship with acquirers to provide merchant card acceptance instead of a direct connection with the card network. For instance, Square, Stripe, and PayPal are all examples of sub-acquirers.

> 2For instance, in Peru both sub-acquirers Izipay and Vendemas allowed merchants to accept all the card networks at the point of sale when the main acquirers were exclusive with only one card network (Visa or Mastercard); ie instead of contracting with Niubiz and PMP separately and incurring double costs, small merchants opted to affiliate with the sub-acquirer to accept both card networks. Another example is MercadoPago which is an e-commerce platform that allows merchants to accept all cards in Latin America and the Caribbean.

<!-- page 5 -->

acquirers. In the upstream market, the acquirers provide an essential input (bottleneck) to sub-acquirers and charge an access fee whenever sub-acquirers process a transaction in the downstream market.

From a regulatory perspective, the regulator can play an essential role in increasing welfare when the acquirer deters socially desirable entry by setting alternative access charges. That said, it is interesting to analyse the impacts of some alternative access regimes applied in other network industries such as the first-best rule (access fee equals to costs), the efficient cost pricing rule (ECPR) or another one<sup>3</sup> . In particular, a first-best rule (margin cost rule) or the ECPR leads to a welfare-increasing situation in which the sub-acquirer serves the whole downstream market. Lessons learned from the old debate on the utilities’ bottlenecks show that marginal pricing (first-best rule) is not the best solution and the ECPR makes the owner of the infrastructure neutral between providing access to the upstream activity and operating in the downstream market (Tirole, 2022).

On the other side, when entry to niche markets occurs, ie markets that are not covered yet, the acquirers are less likely to deter entry as they obtain an extra profit from granting access, so welfare is increased as end users make transactions with cards instead of cash which is a less efficient means of payment. Therefore, in this context, the role that a regulator can play is less focused on access pricing (eg on quality and safety standards). However, although this scenario has been the most applicable in developing countries in recent years, sub-acquirers are entering markets traditionally served by acquirers, and vice versa, and thus the access charge is becoming a relevant variable in the market for payment cards.

In sum, the new market structure in the card industry could lead to some competition issues between acquirers and sub-acquirers which in turn hinders the promotion of card payments, particularly in activities where cash is still the king and for micro and small-sized businesses. That said, in markets that are already covered by the acquirers, they might have incentives to set an access fee such that they prevent efficient entry from new entrants such as sub-acquirers to maintain their incumbency in the downstream market. The markets for payment cards with sub-acquirers are thus a novel case of opening of competition in network industries. Therefore, it raises the questions whether payment card markets should be regulated since the owners of an essential infrastructure have little incentive to let others compete (Tirole, 2022)<sup>4</sup> . Although this paper describes the card industry, this new market structure could be easily extended to other payment markets.

**Literature review** . This paper contributes to the literature on both payment cards and access pricing. On the one hand, the paper does something novel by modeling the card industry with sub-acquirers. On the other hand, the paper extends the application of access pricing theory to payment cards which are also a network industry but this matter has not been analysed before.

Payment cards are usually defined as a two-sided market in which consumers and merchants

> 3The most applied access rule is the Baumol-Willig rule, also called the Efficient Price Cost Rule (ECPR) which states that price setting should be guided by efficiency considerations, which means that the access charge should not be as low as to allow an inefficient competitor to enter profitably nor as high as to render entry unprofitable to a more efficient rival.

> 4Similar settings can be found in telecoms, rails, electricity grids, water pipelines, among others.

<!-- page 6 -->

interact through a card network to purchase goods and services without cash. There exist indirect network externalities, ie the utility of cardholders (merchants) increases when more merchants accept (cardholders use) cards as a means of payment. Rochet and Tirole (2003) formally define a two-sided market as one market in which the price structure (how much each side pays) matters rather than the price level (the sum of price for each side).

In this regard, some papers analyse the card industry through a monopoly card platform that serves directly to consumers and merchants (a closed or third-party scheme) as it can be easily extrapolated to platform monopolies in other business models (AirBnb, Google, Facebook, Uber, etc.) (Rochet and Tirole, 2003). However, most card schemes in practice are four-party in which the card network delegates the issuing and acquiring functions to third entities. For instance, Visa and Mastercard are the most typical examples within the fourparty schemes, in which the interchange fee plays a crucial role in the price structure (Rochet and Tirole, 2003, 2006). This fee is an income from the acquirer to the issuer which allows the latter to give rewards to cardholders but also is a price floor for merchants which sometimes can hinder the merchant card acceptance. Therefore, in general, a higher interchange fee incentivizes cardholders to use their cards (it is more attractive for cardholders) while a lower interchange fee promotes merchant card acceptance (it is less costly for merchants). Carbo-Valverde et al. (2016) find that reductions of interchange fees have a considerable impact in increasing merchant acceptance and card transactions.

The optimal determination of the interchange fee has been the center of academic and policy discussions in the past years. On the research side, Baxter (1983) is the first to study this situation. Rochet and Tirole (2002, 2006, 2011) formalize the card industry and the determination of the interchange fee and its role in the price structure. Bedre-Defolie and Calvano (2013) analyse optimal interchange fees when consumers decide to adopt and use cards while merchants only make one decision (adoption). Ding and Wright (2017) analyse the price setting under different scenarios depending on the possibility of discriminating the cardholder price or not. Reisinger and Zenger (2019) study the interchange fee regulation and service investments, in which the card network invests to improve quality on both sides. Aurazo and Vasquez (2020) study how tax evasion through cash payments affects social and private interchange fees. Shy (2022) analyses the interchange fee set in the presence of cashless stores, cashless consumers, and cash-only consumers. From the policy side, some jurisdictions have established caps on interchange fees such as the EU, Brazil, Chile, U.S., South Africa, and Australia. In developing countries, some papers also argue that interchange fees should reflect tax evasion issues as it reduces the cost of cash from the merchant perspective (Aurazo and Vega, 2021a; Arango-Arango et al., 2022).

On the other side, the literature on access pricing has been widely analysed in utility industries such as telecommunications (Armstrong, 2002; Vogelsang, 2003). The issue arises when the monopoly owner of the essential facility also operates in the downstream market (a vertically integrated incumbent), and the entrant has to gain access to the incumbent to compete in the market for the final product. Therefore, the price the incumbent may charge for access is excessive and non-competitive. More recently, Tirole (2022) discusses the importance of preserving fair access by third parties to an essential facility in the digital era.

<!-- page 7 -->

There are two different solutions discussed in the literature. One is to separate the vertically integrated monopoly, and the other is to regulate the access charge. In the latter case, which is of interest in this paper, it is important to distinguish between one-way and two-way access. In the first situation, the access moves in one direction, from the entrant to the incumbent, while in the second one, the access is bilateral as the entrant and the incumbent have to interconnect each other to compete in the downstream market. In contrast to the telecommunications industry where the access pricing is mainly two-way, the interconnection between an acquirer and a sub-acquirer in the market for payment cards is one-way.<sup>5</sup> As Vogelsang (2003) points out, the nature of one-way access regulation is exclusively driven by the containment of market power. In this regard, Bianchi et al. (2021) study interoperability (also understood as compatibility) in mobile payments distinguishing among mobile network interoperability, platform-level interoperability, and agent-level interoperability. In all these scenarios, the access charges play an important role in expanding the benefits of interoperable platforms.

The paper is structured as follows. Section 2 describes the institutional background on subacquirers. Section 3 describes the model setup when sub-acquirers and acquirers compete in the same downstream market. Section 4 shows the socially and privately optimal fees (interchange fee and cardholder price). Section 5 discusses the implications of several access regimes applied traditionally in other network industries. Section 6 analyses the situation in which sub-acquirers enter niche markets that are not covered by the acquirers (eg micro and small-sized merchants). Finally, Section 7 gives the key insights of the paper.

## **2 Institutional background**

Sub-acquirers play similar roles as acquirers: i) provide POS devices or payment solutions for e-commerce platforms to merchants, ii) deposit funds in the merchants’ bank accounts, iii) have contractual responsibilities with merchants, among others. They invest in innovative products such as new point-of-sale (POS) devices (e.g, mobile apps that enable mobile phones to be used as POS devices) or provide value-added services such as account balances, access to loans in the financial sector or a shorter time to deposit funds in merchants’ bank accounts. These players usually facilitate card payments in segments where the acquirer has to incur high costs or has no incentives to provide better services or even enter, either through e-commerce (on-line channels) or at the point-of-sale (on-site channels).

Unlike acquirers (and issuers), sub-acquirers are not members of the card networks. Moreover, sub-acquirers do not have a direct connection with the card network but through the acquirer to provide payment services to merchants, and so the acquirer is responsible for the sub-acquirer’s compliance against the card network. In addition, the latter also means that sub-acquirers do not receive funds from card purchases directly from the card network, but is done indirectly by the acquirer (ie the card networks send settlement funds to the acquirer, and then it deposits them in the sub-acquirer’s account). It is important to highlight that, from the acquirer perspective, sub-acquirers are not just large merchants but also they exert

> 5The interconnection problem can become two-way when two exclusive acquirers (ie one acquirer belonging to one card network) should interconnect each other.

<!-- page 8 -->

Source: Mastercard

Figure 1: Number of sub-acquirers (payment facilitators) around the world

competition pressure in the acquiring market.

To have a better idea of what a sub-acquirer (payment facilitator) exactly is, Mastercard defines it as _“a service provider that is registered by an acquirer to facilitate transactions on behalf of sub-merchants"_ . Visa, instead, defines it as a third-party agent that may sign a merchant acceptance agreement on behalf of an acquirer and receive settlement of transaction proceeds from an acquirer, on behalf of a sponsored merchant.<sup>6</sup>

According to data from Mastercard<sup>7</sup> , there were 1,448 sub-acquirers around the world with an agreement within the Mastercard network as of April 2022, from which there were 382 sub-acquirers in Latin America while the Middle East and Africa had only 151 sub-acquirers registered. Figure 1 shows the distribution of sub-acquirers across countries. The United States is the largest country with sub-acquirers accounting for 252, followed by Brazil with 236. Much more far from them, the United Kingdom has registered 76 sub-acquirers, and India with only 60. Also, the reader can distinguish that most African countries have no registered sub-acquirers, as it can be presumably due to the expansion of mobile money which operates out of the card network infrastructures<sup>8</sup> .

> 6For more detail, visit https://usa.visa.com/content/dam/VCOM/global/support-legal/documents/visapayment-facilitator-model.pdf (last access on 15/04/2022).

> 7Data taken from https://www.mastercard.us/en-us/business/overview/start-accepting/paymentfacilitators.html (last access on 15/04/2022).

> 8One of a few examples was the partnership between Safaricom and Visa in 2020 to enlarge access to digital payments for M-Pesa consumers and merchants in Kenya.

<!-- page 9 -->

<!-- Start of picture text -->
Card network<br>(Sets interchange fee a )<br>a<br>Issuer Acquirer<br>(Sets cardholder price pb ) (Upstream: sets access fee f )<br>(Downstream: sets merchant discount rate p A s )<br>f<br>Sub-acquirer<br>pb (Sets merchant discount rate p SA s )<br>p A s p SA s<br>Cardholder Merchant<br>retail price p<br><!-- End of picture text -->

Figure 2: Four-party payment scheme with sub-acquirer

## **3 The model**

Figure 2 describes the traditional four-party card scheme but considering the presence of a sub-acquirer. There are six agents, namely, consumers, merchants, issuers, acquirers, sub-acquirers, and card networks. The main modification is that the acquiring market is split into upstream and downstream activities, being the latter where the sub-acquirer can compete with the acquirer. However, the acquirer should grant access for the sub-acquirer to the card network as the latter does not have a direct relationship with the card network.<sup>9</sup> In Section 6, I analyse the case in which the sub-acquirer enters niche markets that are not covered by the acquirer.

**Consumers and the issuing market.** Consumers face an inelastic demand for a good and must decide on one store and once there, decide how to pay (by cash or by card). Whenever a card transaction is done, buyers pay issuers a transaction fee _pb_ , (negative if they receive air miles, interest-free period or any reward provided by the issuer). There are no annual fees (membership fees) and it is assumed all consumers have a card.

The consumer’s convenience cost of paying by cash (equivalent to the convenience benefit of using a card since its cost is zero) differs across consumers and is a random variable _b_<sup>�</sup> _b_ drawn from cumulative distribution function _H_ ( _bb_ ) = _Pr_ ( _b_<sup>�</sup> _b ≤ bb_ ) with density _h_ ( _bb_ ) = _H_<sup>_′_</sup> ( _bb_ ). The _h_ <u>(</u> _bb_ <u>)</u> distribution has a monotone hazard rate

1 _−H_ ( _bb_ )<sup>.</sup>

> 9This model setup assumes that the acquirer has a market power in the upstream activity as the entrant (sub-acquirer) is a small firm. The situation is different whether the new entrant is a BigTech which might have buyer power over the acquirer. However, I can guess that in this scenario the BigTech will try to become a member of the card network (ie to become an acquirer) rather than being registered as a thirdparty provider.

<!-- page 10 -->

Suppose, consumers pay the same retail price _p_ regardless of the payment instrument (price coherence, uniform pricing, or the No Surcharge Rule). Therefore, a card payment is optimal if and only if _b_<sup>�</sup> _b ≥ pb_ . The proportion of card payments at the store is _D_ ( _pb_ ) = _Pr_ ( _b_<sup>�</sup> _b ≥ pb_ ) = 1 _−H_ ( _pb_ ). The average net cardholder benefit per card payment is defined by _vb_ ( _pb_ ) = _E_ [ _bb − pb|bb ≥ pb_ ] and is decreasing in _pb_ .

On the other hand, issuers incur a per-transaction cost _cb_ and receive an interchange payment of _a_ from the acquirer in a card transaction known as interchange fee, and charge a constant markup ( _mI >_ 0) above the total issuing costs, so the cardholder price is:

<!-- Start of picture text -->
pb =  cb − a  +  mI<br><!-- End of picture text -->

**Merchants and the acquiring market.** Merchants belong to the same retail market and they can contract with the acquirer (A) or the sub-acquirer (SA) to accept card payments and obtain a net convenience benefit of a card payment denoted by _b_<sup>_i_</sup> _s_<sup>where</sup><sup>_i_=</sup><sup>_{A, SA}_</sup> whenever a consumer pays by card instead of cash. This merchant net benefit of card payments (or equivalently, net convenience cost of cash payments) is homogeneous across merchants and refers to the net convenience savings that merchants obtain from not having to handle and manage cash relative to cards.

Let us assume that, _b_<sup>_SA_</sup> _s ≥ b_<sup>_A_</sup> _s_<sup>;iethesub-acquirerprovidesthemerchantahighernet</sup> convenience benefit than the acquirer does. For example, the reader can think about the time that merchants have to wait until funds derived from a purchase with a card are deposited in their bank account. Suppose, the acquirer guarantees merchants their funds will be in their accounts after 48 hours while the sub-acquirer enters the market with a disruptive strategy and ensures merchants that their funds will be deposited within 24 hours after the purchase. This shorter deposit time is positively valued by the merchant and then it increases his/her net convenience benefit from accepting cards. Similarly, this assumption can be realistic when sub-acquirers provide merchants a disruptive technology (contactless payments, QR codes, or links for non-present sales), so it reduces their sales time or improves their sales systems.

Since there is price coherence, the retail price _p_ is the same regardless of the payment instrument. In addition, merchants pay a transaction fee known as merchant discount rate _p_<sup>_i_</sup> _s_<sup>tothefirmwithwhichisaffiliatedwhere</sup><sup>_i_=</sup><sup>_{A, SA}_.Therefore,merchantswillaccept</sup> card payments with firm _i_ if _p_<sup>_i_</sup> _s_<sup>_≤bi_</sup> _s_<sup>where</sup><sup>_i_=</sup><sup>_{A, SA}_.</sup>

Given this setup, the merchant internalization condition can be expressed as:

<!-- Start of picture text -->
vb ( pb )  ≥ � p A s − bA s � χ A + � p SA s − b SA s � χ SA (1)<br><!-- End of picture text -->

where _χ_<sup>_A_</sup> and _χ_<sup>_SA_</sup> are the market shares for the acquirer and sub-acquirer, respectively. Let us assume that the average net cardholder benefit ( _vb_ ( _pb_ )) is sufficiently high, so Equation 1 is always satisfied.

Acquirers operate in the downstream and upstream activities. In the downstream market, they incur a per-transaction cost _c_<sup>_A_</sup> _s_<sup>,havetopaytheinterchangefee</sup><sup>_a_toissuersandhave</sup> an ex-post market power _m_<sup>_D_</sup> _A_<sup>if they are the sole provider,so the merchant discount rate</sup><sup>_p_</sup> _s_<sup>_A_</sup>

<!-- page 11 -->

is equal to total acquiring costs plus the markup.

<!-- Start of picture text -->
p A s =  c s A +  a  +  m A D<br><!-- End of picture text -->

In the upstream market, acquirers incur a cost of providing access for sub-acquirers to the card network denoted by _ce_ . They charge an access fee denoted by _f_ to sub-acquirers whenever the latter enter the downstream market and capture a card transaction with their own POS device or payment solution in e-commerce platforms. Let us assume that there are no network fees (fees paid to card networks), so the total cost in the upstream activity is the cost of providing access plus the interchange fee that they have to pay to the issuer whenever a card payment is done.

On the other hand, the sub-acquirers cannot connect directly with card networks (ie there is no bypass). Therefore, if sub-acquirers enter the market, they have to contract with the acquirer (which owns an essential input like processing, connecting to the card network, and depositing funds from card purchases) to operate in the downstream market. In each card transaction, they have to pay an access fee _f_ to the acquirer, and they incur a pertransaction cost _c_<sup>_SA_</sup> _s_ to deliver merchants, which is assumed to be lower than the acquirer’s cost; ie _c_<sup>_A_</sup> _s_<sup>_≥cSA_</sup> _s_<sup>,ieweassumethatsub-acquirersaremoreefficientthanacquirers.Insum,</sup> we assume that sub-acquirers are doubly efficient as they provide a higher net convenience benefit to merchants while they incur lower costs than acquirers do.

**Card network.** The card platform is a non-profit organisation and maximises the joint profits of its members (issuers and acquirers) by setting an interchange fee that the issuer will receive in each card transaction from acquirers.<sup>10</sup> This interchange fee plays a crucial role in the card industry as it balances the development of each side by altering the price structure between cardholders and merchants.

The timing of the model is as follows:

_Stage 1:_ The card network sets the interchange fee _a_ .

_Stage 2:_ Acquirer banks set the access fee _f_ to be paid by sub-acquirers.

_Stage 3:_ Given the access fee, the sub-acquirers decide whether to enter the downstream market or not. If they accept the access fee, the acquirer banks and sub-acquirers set simultaneously and non-cooperatively their merchant discount rates _p_<sup>_A_</sup> _s_<sup>and</sup><sup>_pSA_</sup> _s_<sup>, respectively.</sup> Without entry of sub-acquirer, the acquirer is the sole provider in the downstream market and sets _p_<sup>_A_</sup> _s_<sup>.Issuerbankssetthecardholderprice</sup><sup>_pb_.</sup>

_Stage 4:_ Retailers decide whether or not to accept cards, decide which firm (acquirer or sub-acquirer) to contract with, and set their retail prices _p_ .

_Stage 5:_ Consumers decide which retailers to patronize, and, after the realization of the benefit of paying by card, they decide which payment instrument to use.

#### <u>The downstream market</u>

> 10Notice that card networks are not concerned by the sub-acquirers since they are not members of the card scheme.

<!-- page 12 -->

The merchant will contract with the firm that gives him/her the maximum net utility: _b_<sup>_i_</sup> _s_<sup>_−pi_</sup> _s_<sup>.</sup> Let us assume that if the merchant is indifferent, he/she will choose the sub-acquirer which provides a higher net convenience benefit from accepting cards ( _b_<sup>_SA_</sup> _s ≥ b_<sup>_A_</sup> _s_<sup>).</sup>

The total volume of card payments might be divided into those captured by the acquirer and by the sub-acquirer; ie _Db_ ( _Pb_ ) = _Db_<sup>_A_(</sup><sup>_Pb_)+</sup><sup>_D_</sup> _b_<sup>_SA_</sup> ( _Pb_ ), so the market share of each competitor depends on the merchant discount rate charged by each one of them, as follows.

<!-- Start of picture text -->
Db A ( pb ) =  χADb ( pb ) , where χ A = if p SA s ≤ b SA s − b A s +  pA s<br>� 01 if p SA s > b SA s − b A s +  pA s<br>Db SA ( pb ) =  χ SA Db ( pb ) , where χ SA = � 10 ifif pp SA s SA s ≤> bb SA s SA s −− bb A s A s ++  p pA s A s<br><!-- End of picture text -->

Conditional on the entry of the sub-acquirer, the equilibrium prices are set as follows: the acquirer will set a merchant discount rate equal to their total costs in the downstream market _p_<sup>_A_</sup> _s_<sup>=</sup><sup>_cA_</sup> _s_<sup>+</sup><sup>_a_.Thesub-acquirerwillsetamerchantdiscountratesuchthatthemerchant</sup> is indifferent between contracting with the acquirer and sub-acquirer; so the maximum merchant discount rate the sub-acquirer will set is:

<!-- Start of picture text -->
p SA s =  b SA s − b A s +  cA s +  a (2)<br><!-- End of picture text -->

#### The upstream market

The sub-acquirer will enter the market if and only if the profit is non-negative; ie Π<sup>_SA_</sup> _≥_ 0. Assuming there are no fixed costs nor an entry cost, the sub-acquirer enters the market only if the merchant discount rate is higher than the total cost of delivering merchants per transaction:

<!-- Start of picture text -->
p SA s ≥ c SA s +  f (3)<br><!-- End of picture text -->

Using Equations 2 and 3, we can determine the maximum access fee that the sub-acquirer is willing to pay:

<!-- Start of picture text -->
f ¯ =  a  + ∆ bs  + ∆ cs (4)<br><!-- End of picture text -->

where ∆ _bs_ = _b_<sup>_SA_</sup> _s −b_<sup>_A_</sup> _s_<sup>is the difference between the net convenience benefit of card payments</sup> that merchants obtain, and ∆ _cs_ = _c_<sup>_A_</sup> _s_<sup>_−cSA_</sup> _s_ is the difference between acquirer’s and subacquirer’s costs.

When there is no entry, the acquirer’s profit per transaction is Π<sup>_A_</sup> = _m_<sup>_D_</sup> _A_<sup>whileifthesub-</sup> acquirer enters the market, the acquirer can steal the sub-acquirer’s profit through the access charge. Therefore, the acquirer’s profit is Π<sup>_A_</sup> = _f − ce − a_ = ∆ _bs_ + ∆ _cs − ce_ and will allow entry to occur when ∆ _− ce ≥ m_<sup>_D_</sup> _A_ (5)

where ∆= ∆ _bs_ + ∆ _cs_ is the total efficiency gains.

Equation 5 states that the acquirer will allow (deter) entry by setting the access charge slightly below (above) the access fee that makes merchants indifferent between contracting with sub-acquirers and acquirers when the upstream profits are higher (lower) than downstream profits.

<!-- page 13 -->

Therefore, the entry is privately desirable when Equation 5 holds, and then the acquirer only operates in the upstream market. In other words, the acquirer has incentives to allow entry if and only if it creates efficiency gains which can be stolen through the access fee. This is the Chicago critique which states that a vertically related monopoly has no incentives to deter entry into the downstream market unless there exist efficiency gains (better quality product and/or lower production costs).

## **4 Socially and privately optimal interchange fees**

This section shows the cardholder price and the interchange fees derived from three different maximisation problems, namely, social welfare, total user surplus, and monopoly platform.

### **4.1 Social welfare**

With an inelastic final demand, the different components of the social welfare are:

#### **Consumer surplus**

<!-- Start of picture text -->
CS =  u − p − pbDb ( pb )  − bb · dH ( bb )<br>� −∞pb<br><!-- End of picture text -->

Where _u_ is the utility of a good for consumers, _p_ is the retail price, _pb_ is the cardholder price (reward program) and � _−∞pb_<sup>_bb ·dH_(</sup><sup>_bb_) represents the expected convenience cost of cash</sup> payment.

#### **Retailer’s profit**

<!-- Start of picture text -->
RP =  p − γ − � p A s χA  +  pSA s χSA � Db ( pb )  − � b A s χA  +  bSA s χSA � (1  − Db ( pb ))<br><!-- End of picture text -->

Where _γ_ is unit cost, _p_<sup>_i_</sup> _s_<sup>isthemerchantdiscountratechargedbytheacquirer(</sup><sup>_i_=</sup><sup>_A_)or</sup> the sub-acquirer ( _i_ = _SA_ ), _bs_ is the net convenience cost of cash, and _χ_<sup>_i_</sup> is the market share in the downstream market with _i ∈{A, SA}_ .

#### **Issuer’s profit**

<!-- Start of picture text -->
Π b = ( pb − cb  +  a ) Db ( pb ) =  mI Db ( pb )<br><!-- End of picture text -->

Where _cb_ is the issuer’s cost, _a_ in the interchange fee they receive from the acquirer/subacquirer, _mI_ is the ex-post markup they obtain.

#### **Acquirer’s profit**

<!-- Start of picture text -->
Π A = [ f − ce − a ]  χ SA Db ( pb ) + � p A s − cA s − a � χ A Db ( pb ) = �( f − ce − a )  χ SA +  m D A χA � Db ( pb )<br>� �� � � �� �<br>Upstream profit Π U A Downstream profit Π D A<br><!-- End of picture text -->

Where _f_ is the access charge they receive from the sub-acquirer, _ce_ is cost incurred in the upstream market to ensure access, _c_<sup>_A_</sup> _s_<sup>istheacquirer’scostinthedownstreammarket,and</sup> _m_<sup>_D_</sup> _A_<sup>isthemarkupinthedownstreammarketiftheyarethesoleprovider.</sup>

#### **Sub-acquirer’s profit**

<!-- Start of picture text -->
Π SA = � p SA s − c SA s − f � χ SA Db ( pb )<br><!-- End of picture text -->

<!-- page 14 -->

Where _c_<sup>_SA_</sup> _s_ is the sub-acquirer’s cost to provide merchant card acceptance in the downstream market.

Adding these components, social welfare is equal (up to a constant) to:

<!-- Start of picture text -->
W = ( bb  +  b A s χA  +  b s SAχSA − cb − c s AχA − ( c s SA +  ce ) χ SA )  · dH ( bb ) (6)<br>� pb∞<br><!-- End of picture text -->

Notice that the entry is socially desirable if and only if:

<!-- Start of picture text -->
∆ ≥ ce (7)<br><!-- End of picture text -->

which means that entry increases social welfare if the efficiency gains due to the entry of the sub-acquirer are higher than the cost of providing access for the sub-acquirer.

Therefore, the welfare is a single-peaked function of _pb_ reaching a maximum at:

<!-- Start of picture text -->
p W b =  cb  + ( c A s − bA s ) χA  + ( cSA s +  ce − b SA s ) χSA (8)<br><!-- End of picture text -->

And the corresponding interchange fee is:

<!-- Start of picture text -->
a W =  cb − p W b +  mI = ( b s A − cA s ) χA  + ( bSA s − c SA s − ce ) χ SA +  mI (9)<br><!-- End of picture text -->

Therefore, the interchange that maximises social welfare is _a_<sup>_W_</sup> = _b_<sup>_A_</sup> _s_<sup>_−cA_</sup> _s_<sup>+</sup><sup>_mI_when the entry</sup> is not privately desirable (ie the acquirer operates in the downstream market, so _χ_<sup>_A_</sup> = 1 and _χ_<sup>_SA_</sup> = 0). Conversely, when the acquirer allows the sub-acquirer to enter ( _χ_<sup>_A_</sup> = 0 and _χ_<sup>_SA_</sup> = 1), the interchange fee is _a_<sup>_W_</sup> = _b_<sup>_SA_</sup> _s − c_<sup>_SA_</sup> _s − ce_ + _mI_ .

### **4.2 Total user surplus**

The total user surplus (TUS) only focuses on the end users rather than all economic agents (Rochet and Tirole, 2011), thus it is just the sum of the consumer surplus and the retailer’s profit:

<!-- Start of picture text -->
TUS ≡ ( bb − pb )  · dH ( bb ) + �( b A s − pA s ) χA  + ( bSA s − p SA s ) χSA � Db ( pb )<br>� pb∞<br>TUS = � bb − pb  + ( b A s − pA s ) χA  + ( bSA s − p SA s ) χSA � · dH ( bb ) (10)<br>� pb∞<br><!-- End of picture text -->

Therefore, the cardholder price that maximises TUS is:

<!-- Start of picture text -->
p TUS b =  cb  +  mI + ( c A s +  m A D − bA s ) χA  + ( cA s + ∆ bs − bSA s ) χSA (11)<br><!-- End of picture text -->

The interchange fee that corresponds to this maximisation is:

<!-- Start of picture text -->
a TUS =  b A s − cA s − m A DχA (12)<br><!-- End of picture text -->

Therefore, the interchange that maximises total user surplus is _a_<sup>_TUS_</sup> = _b_<sup>_A_</sup> _s_<sup>_−cA_</sup> _s_<sup>_−mD_</sup> _A_<sup>when</sup> the acquirer deters entry in the downstream market. In contrast, when the entry is privately desirable, the interchange fee is _a_<sup>_TUS_</sup> = _b_<sup>_A_</sup> _s_<sup>_−cA_</sup> _s_<sup>.</sup>

<!-- page 15 -->

When the entry is socially desirable, the entry of the sub-acquirer increases both social welfare and total user surplus. In the first function, the sub-acquirer leads to higher merchant benefits and lower costs of providing merchants. In the second function, end-users benefit from entry by eliminating the acquirer’s markup in the detriment of not benefiting from total efficiency gains. These higher levels of social welfare and total user surplus are translated into lower cardholder prices and higher interchange fees. Figure 3 shows the levels of the interchange fees.

<!-- Start of picture text -->
a TUS |χA =1 a W |χA =1<br>a TUS |χA =0 a W |χA =0<br><!-- End of picture text -->

Figure 3: Interchange fee levels when entry occurs or not

### **4.3 Monopoly platform**

As the card platform is a non-profit organisation, it seeks to set an interchange fee that maximises the net income of issuers and acquirers. Notice that the sub-acquirer’s profits are not directly taken into consideration by the card network, but indirectly as it affects the acquirer’s profits through the profits in the upstream activity. The interchange fee set by the card network is restricted to the maximum interchange fee that merchants are willing to accept which is derived from the merchant internalization condition in Equation 1.

Using Equation 2 which determines the merchant discount rate set by the sub-acquirer, given that it enters the market, the maximum interchange fee derived from the merchant internalization condition is:

<!-- Start of picture text -->
a ≤ vb ( pb ) +  b A s − cA s − m A DχA (13)<br><!-- End of picture text -->

The optimization problem of the monopoly card platform is as follows:

<!-- Start of picture text -->
 <br>max a [Π b  + Π A ] = ���� mI + �( f − a − �� ce )  χ SA � + m � D A �� χA �<br>Issuer’s markup Acquirer’s upstream profit Acquirer’s downstream markup Db ( pb )<br>(14)<br><!-- End of picture text -->

s.t. i) Equation 13 and ii) _f ≤ f_<sup>¯</sup>

This optimization problem can be re-expressed as:

<!-- Start of picture text -->
max a [Π b  + Π A ] = � mI + (∆ − ce )  χ SA +  m D A χA � Db ( pb ) (15)<br><!-- End of picture text -->

s.t. i) Equation 13

The first-order condition is

<!-- Start of picture text -->
∂ Π<br>∂a =  h ( cb − a  +  mI )  >  0<br><!-- End of picture text -->

<!-- page 16 -->

which implies that the interchange fee is set at the maximum level to ensure merchant acceptance as well as the cardholder price:

<!-- Start of picture text -->
a M =  vb ( p M b )+ b s A − c s A − m A DχA ⇐⇒ pM b =  c − b A s + mI ( pM b )+ m A D ( pM b ) χA − vb ( pM b ) (16)<br><!-- End of picture text -->

## **5 Public intervention and alternative access regimes**

The entry of sub-acquirers or new competitors is not necessarily privately and socially desirable at the same time. Issues arise when entry is socially desirable but not privately, so the acquirer has incentives to deter entry. In particular, by using Equations 5 and 7:

<!-- Start of picture text -->
∆ − ce ≥ m D A ≥ 0 (17)<br><!-- End of picture text -->

Therefore, notice that when the entry is privately desirable, it is also socially desirable but the opposite is not necessarily true. Therefore, the regulator can increase both social welfare and total user surplus by setting an access charge. Conversely, when the acquirer has incentives to allow entry, ie when entry is privately desirable, the public intervention by setting the access fee only has distributive effects.

In this section, we compare the level of the interchange fee resulting from three different alternative access regimes set by the card platform or a regulator instead of the acquirer.

### **5.1 First-best rule (cost margin rule)**

Whenever the acquirer processes a transaction either from the merchant directly or from the sub-acquirer, the acquirer has to pay the interchange fee to the issuer, which allows the latter to incentivize cardholders to use their cards, but it also has to incur a per-transaction cost of providing access for the sub-acquirer (if necessary). Therefore, in the absence of other network fees, the interchange fee and the cost of providing access (lower than the cost of serving merchants directly) are the only directly attributable costs when the sub-acquirer contracts with the acquirer. Therefore, this access regime states the access charge set by the regulator should be _f_<sup>_g_</sup> = _a_ + _ce_ .

The sub-acquirer will decide to enter the market if and only if this access charge leads to non-negative profits, in other words, if the access charge according to the margin rule is not higher than the maximum access fee the sub-acquirer is willing to pay, ie _f_<sup>_g_</sup> _≤ f_<sup>¯</sup> .

Using Equation 4, we have:

<!-- Start of picture text -->
f g ≤ a  + ∆ cs  + ∆ bs ⇐⇒ ∆ ≥ ce (18)<br><!-- End of picture text -->

Notice that Equation 18 holds if and only if the entry is socially desirable.

As a result of this access policy, the sub-acquirer fully covers the downstream market while the acquirer only provides access in the upstream market, ie _χ_<sup>_A_</sup> = 0 and _χ_<sup>_SA_</sup> = 1. The sub-acquirer’s profits are Π<sup>_SA_</sup> = ∆ _− ce ≥_ 0 while the acquirer’s profits are zero Π<sup>_A_</sup> = _f_<sup>_g_</sup> _− a − ce_ = 0.

Under this access rule, the interchange fee resulting that maximises the social welfare is _a_<sup>_W_</sup> = _b_<sup>_SA_</sup> _s − c_<sup>_SA_</sup> _s − ce_ + _mI_ while the interchange fee that maximises total user surplus is _a_<sup>_TUS_</sup> = _b_<sup>_A_</sup> _s_<sup>_−cA_</sup> _s_<sup>.</sup>

<!-- page 17 -->

### **5.2 Efficient cost price rule (ECPR)**

A usual access regime applied in other network industries is the ECPR which internalizes the opportunity cost of the incumbent. Therefore the access fee should be equal to the interchange fee plus the opportunity cost of the acquirer; ie the acquirer markup in the downstream market, thus we have: _f_<sup>_g_</sup> = _a_ + _ce_ + _m_<sup>_D_</sup> _A_<sup>.Underthisscenario,thesub-acquirer</sup> will enter the market and gain all the downstream market if and only if _f_<sup>_g_</sup> _≤ f_<sup>¯</sup> .

Using Equation 4, we have:

<!-- Start of picture text -->
f g ≤ a  + ∆ cs  + ∆ bs ⇐⇒ ∆ − ce ≥ m D A (19)<br><!-- End of picture text -->

That is, if the entry is privately desirable. Notice that now this condition should be held by the sub-acquirer rather than by the acquirer.

As a result of this access policy, the sub-acquirer fully covers the full downstream market as they provide a higher quality product. Then, the sub-acquirer’s profits are Π<sup>_SA_</sup> = ∆ _− ce − m_<sup>_D_</sup> _A_<sup>_≥_0whiletheacquirer’sprofitsareΠ</sup><sup>_A_=</sup><sup>_m_</sup> _A_<sup>_D_.Underthisaccessrule,theinterchange</sup> fees resulting that maximise the social welfare and TUS are the same as under the first-best rule.

### **5.3 Cost plus markup rule**

This access regime allows the acquirer to have an alternative ex-post markup ( _m_<sup>_U_</sup> _A_<sup>)above</sup> their costs, ie the regulator sets the access charge as _f_<sup>_g_</sup> = _a_ + _ce_ + _m_<sup>_U_</sup> _A_<sup>.</sup> However, the implications of the interchange fees depend on the magnitude of the recognized markup. There are three scenarios to be discussed:

#### Case 1: ∆ _− ce > m_<sup>_A_</sup> _<u>D</u>_<sup>_> mU_</sup> _<u>A</u>_

This scenario allows the sub-acquirer to enter the market and the acquirer gains a profit less than its markup in the downstream market.

As a result of this access policy, the sub-acquirer fully covers the downstream market while the acquirer only provides access in the upstream market-, ie _χ_<sup>_A_</sup> = 0 and _χ_<sup>_SA_</sup> = 1. Then, the sub-acquirer’s profits are Π<sup>_SA_</sup> = ∆ _− ce − m_<sup>_U_</sup> _A_<sup>_≥_0whiletheacquirer’sprofitsare</sup> Π<sup>_A_</sup> = _m_<sup>_U_</sup> _A_<sup>_≥_0.</sup> Under this access rule, the interchange fee resulting that maximises the social welfare is _a_<sup>_W_</sup> = _b_<sup>_SA_</sup> _s −c_<sup>_SA_</sup> _s −ce_ . In addition, the interchange fee that maximises TUS is _a_<sup>_TUS_</sup> = _b_<sup>_A_</sup> _s_<sup>_−cA_</sup> _s_

#### Case 2: ∆ _− ce > m_<sup>_A_</sup> _<u>U</u>_<sup>_> m_</sup> _<u>D</u>_<sup>_A_</sup>

In this case, the regulator ensures a higher profit to the acquirer relative to the downstream margin. The sub-acquirer will still enter the market as it can make positive profits. Thus, the resulting interchange fees are the same as in Case 1.

#### Case 3: _m_<sup>_A_</sup> _<u>U</u>_<sup>_>_∆</sup><sup>_−ce> m_</sup> _<u>D</u>_<sup>_A_</sup>

This access regime considers a higher markup for acquirers even higher than the net gains of efficiency. Consequently, the sub-acquirer does not enter the market and the downstream

<!-- page 18 -->

is covered by the acquirer, ie _χ_<sup>_A_</sup> = 1 and _χ_<sup>_SA_</sup> = 0. Under this access rule, the social welfare maximizing interchange fee is _a_<sup>_W_</sup> = _b_<sup>_A_</sup> _s_<sup>_−cA_</sup> _s_<sup>.And,theinterchangefeethatmaximisestotal</sup> user surplus is _a_<sup>_TUS_</sup> = _b_<sup>_A_</sup> _s_<sup>_−cA_</sup> _s_<sup>_−mD_</sup> _A_<sup>.</sup>

In sum, Table 1 shows the results of these three access regimes discussed.

||First-best rule<br>_f_ =_a_+_ce_|ECPR<br>_f_ =_a_+_ce_ +_m_<sup>_D_</sup><br>_A_|Cost plus markup<br>_f_ =_a_+_ce_ +_m_<sup>_U_</sup><br>_A_<sup>_, mU_</sup><br>_A _<sup>_>_ ∆</sup><sup>_−ce_</sup>|
|---|---|---|---|
|_a_<sup>_W_</sup>|_b_<sup>_SA_</sup><br>_s_<br>_−c_<sup>_SA_</sup><br>_s_<br>_−ce_ +_mI_|_b_<sup>_SA_</sup><br>_s_<br>_−c_<sup>_SA_</sup><br>_s_<br>_−ce_ +_mI_|_b_<sup>_A_</sup><br>_s _<sup>_−cA_</sup><br>_s_ <sup>+</sup><sup>_mI_</sup>|
|_a_<sup>_T US_</sup><br>|_b_<sup>_A_</sup><br>_s _<sup>_−cA_</sup><br>_s_<br><br>|_b_<sup>_A_</sup><br>_s _<sup>_−cA_</sup><br>_s_<br><br>|_b_<sup>_A_</sup><br>_s _<sup>_−cA_</sup><br>_s _<sup>_−mD_</sup><br>_A_<br><br><br>|
|_a_<sup>_M_</sup>|_b_<sup>_A_</sup><br>_s_ <sup>+</sup><sup>_vb_(</sup><sup>_pb_)</sup><sup>_−cA_</sup><br>_s_|_b_<sup>_A_</sup><br>_s_ <sup>+</sup><sup>_vb_(</sup><sup>_pb_)</sup><sup>_−cA_</sup><br>_s_|_b_<sup>_A_</sup><br>_s_ <sup>+</sup><sup>_vb_(</sup><sup>_pb_)</sup><sup>_−cA_</sup><br>_s _<sup>_−mD_</sup><br>_A_|
|Π<sup>_U_</sup><br>_A_<br>|0|_m_<sup>_D_</sup><br>_A_<sup>_Db_(</sup><sup>_pb_)</sup>|-<br>|
|Π<sup>_D_</sup><br>_A_|-|-<br>|_m_<sup>_D_</sup><br>_A_<sup>_Db_(</sup><sup>_pb_)</sup>|
|Π_SA_|(∆_−ce_)_Db_(_pb_)|(∆_−ce −m_<sup>_D_</sup><br>_A_<sup>)</sup><sup>_Db_(</sup><sup>_pb_)</sup>|-|

Table 1: Key results under different access regimes

## **6 Entry to niche markets**

The sections above consider the scenario in which acquirers and sub-acquirers compete in the same downstream market that is currently covered by the acquirer. In this section, I analyse the situation in which sub-acquirers enter niche markets that are not covered yet (eg micro and small-sized merchants).

The no coverage can be motivated by diverse factors. For instance, the niche markets can be characterized by some idiosyncratic aspects that the acquirer misunderstands, eg there is tax evasion, informality, or high dependence on cash which is difficult to overcome (Aurazo, 2020), the costs to incur are higher than the maximum willingness-to-pay of merchants (costdriven exclusion), higher operational risks management (Müller, 2023), and thus entering this segment is not profitable for the acquirer. The reader can think about the following example. There is a small merchant dedicated to selling street food, who lives day-to-day, and her ecosystem is entirely based on cash. This segment is not covered by the acquirer as it might be difficult to change the merchant’s mind at the expense of higher costs. This small merchant is more likely to evade taxes, operate small-ticket transactions, and be more sensitive to high merchant discount rates. Therefore, if the acquirer enters this market, it is quite likely that her current service does not match well with the small merchant’s needs and then there would be no merchant card acceptance. Thus, sub-acquirers often provide card acceptance to small merchants with an innovative product that meets their needs. For instance, sub-acquirers in Peru were initially focused on small merchants who were not able to multi-home (they were not able to contract with Visa and Mastercard’s acquirers at the same time) and then offered an interoperable POS that allowed them to accept payments with all card networks.

Let us assume that there are two separate markets (the traditional and the niche market) in which there is a mass of 1 of consumers and merchants in each one. Also, assume for simplicity that the card network and issuers perfectly observe in which market the transac-

<!-- page 19 -->

tion is done and then can discriminate prices (interchange fees and cardholder prices) across markets. Finally, assume that the acquirer has a constant ex-post markup in the traditional market denoted by _m_<sup>_D_</sup> _A_<sup>andanex-postmarkupintheupstreammarketdenotedby</sup><sup>_mU_</sup> _A_<sup>in</sup> the niche market. The sub-acquirers have an ex-post markup in the downstream market denoted by _m_<sup>_D_</sup> _SA_<sup>.</sup>

Therefore, the cardholder price in the market _i_ is _p_<sup>_i_</sup> _b_<sup>=</sup><sup>_cb −ai_+</sup><sup>_m_</sup> _I_<sup>_i_where</sup><sup>_i_=</sup><sup>_{A, SA}_refers</sup> to the traditional (A) and the niche market (SA). In the traditional market, the merchant discount rate set by the acquirer is _p_<sup>_A_</sup> _s_<sup>=</sup><sup>_cA_</sup> _s_<sup>+</sup><sup>_aA_+</sup><sup>_mD_</sup> _A_<sup>.Inthenichemarket,theaccess</sup> fee set by the acquirer in the upstream market is _f_ = _ce_ + _a_<sup>_SA_</sup> + _m_<sup>_U_</sup> _A_<sup>whilethemerchant</sup> discount rate set by the sub-acquirer is _p_<sup>_SA_</sup> _s_ = _c_<sup>_SA_</sup> _s_ + _f_ + _m_<sup>_D_</sup> _SA_<sup>.</sup>

The cardholder will use his/her card in market _i_ if the net benefit is at least equal to the cardholder price set by the issuer _p_<sup>_i_</sup> _b_<sup>_≤bi_</sup> _b_<sup>.Meanwhile,themerchantinmarket</sup><sup>_i_willaccept</sup> card payments if the merchant discount rate is not higher than the sum of net convenience benefit plus the net consumer benefit from using cards _p_<sup>_i_</sup> _s_<sup>_≤bi_</sup> _s_<sup>+</sup><sup>_v_</sup> _b_<sup>_i_(</sup><sup>_pi_</sup> _b_<sup>).For convenience, let</sup> us assume that _c_<sup>_A_</sup> _s_<sup>_>bSA_</sup> _s > c_<sup>_SA_</sup> _s_ which ensures that the acquirer has no incentives to enter the niche market.

Therefore, the social welfare is denoted by

<!-- Start of picture text -->
W = ( b A b +  b s A − cb − cA s )  · dH ( bA b ) + ( b SA b +  b SA s − cb − ( c SA s +  ce ))  · dH ( b SA b )<br>� p A b∞ � p SA b∞<br>� �� � � �� �<br>Social welfare in traditional market Social welfare in niche market<br><!-- End of picture text -->

Notice that the entry of the sub-acquirer to the niche market increases the total social welfare as there are now merchants accepting cards and then consumers are replacing cash with cards. Before the entry, the acquirer was not covering the niche market and then the merchant ecosystem in that market was entirely based on cash.

Therefore, the interchange fees that maximise the social welfare in each market are:

<!-- Start of picture text -->
a W,A =  b A s − cA s +  m I A and a W,SA =  b SA s − ( c SA s +  ce ) +  mI SA (20)<br><!-- End of picture text -->

Regarding the total user surplus, it is now denoted by:

<!-- Start of picture text -->
TUS = � b A b − pA b +  b s A − pA s � · dH ( b A b ) + � b SA b − p SA b +  b SA s − p SA s � · dH ( b SA b )<br>� p A b∞ � p SA b∞<br>� �� � � �� �<br>TUS in the traditional market TUS in the niche market<br><!-- End of picture text -->

Therefore, the interchange fees that maximises the total user surplus in each market are:

<!-- Start of picture text -->
a TUS,A =  b A s − cA s − m A D and a TUS,SA =  b SA s − ( c SA s +  ce )  − ( m D SA +  m A U ) (21)<br><!-- End of picture text -->

Finally, the monopoly platform will maximise:

<!-- Start of picture text -->
Π = Π I + Π A = � m A I +  mD A � Db ( p A b ) + � m SA I +  m U A � Db ( p SA b )<br>� �� � � �� �<br>Banks’ profit in the traditional market Banks’ profit in the niche market<br><!-- End of picture text -->

<!-- page 20 -->

s.a. _p_<sup>_i_</sup> _s_<sup>_≤bi_</sup> _s_<sup>+</sup><sup>_v_</sup> _b_<sup>_i_(</sup><sup>_pi_</sup> _b_<sup>)where</sup><sup>_i_=</sup><sup>_{A, SA}_</sup>

Therefore, the interchange fees that maximises banks’ profit in each market are:

<!-- Start of picture text -->
a M,A =  b A s − cA s +  v b A and a M,SA =  b SA s − ( c SA s +  ce ) +  vb SA (22)<br><!-- End of picture text -->

Notice that the monopoly platform does not consider the sub-acquirer’s profit in the niche market. This is not an issue when the ex-post markup is constant as it implies that the sub-acquirer will perfectly pass through. However, when the markup is not constant, then the interchange fee that the monopoly platform sets in the niche market could be far from optimal.

Consider now an alternative joint banks’ profit the banks’ including the sub-acquirer in the niche market as follows:

<!-- Start of picture text -->
Π = Π� I + Π A  + Π SA = � m A I +  m A D � Db ( p A b ) + � m SA I +  m U A +  mD SA ( p s SA ) � Db ( p SA b )<br><!-- End of picture text -->

s.a. _p_<sup>_i_</sup> _s_<sup>_≤bi_</sup> _s_<sup>+</sup><sup>_v_</sup> _b_<sup>_i_(</sup><sup>_p_</sup> _b_<sup>_i_)where</sup><sup>_i_=</sup><sup>_{A, SA}_</sup> Let’s focus on the niche market, and letting _c_<sup>_SA_</sup> = _c_<sup>_SA_</sup> _s_ + _f_ ( _a_<sup>_SA_</sup> ), the markup can be expressed as _m_<sup>_D_</sup> _SA_<sup>(</sup><sup>_p_</sup> _s_<sup>_SA_(</sup><sup>_cSA_)) =</sup><sup>_pSA_</sup> _s_<sup>(</sup><sup>_cSA_)</sup><sup>_−cSA_and</sup><sup>_pSA_</sup> _b_ = _cb_ + _a_<sup>_SA_</sup> + _m_<sup>_SA_</sup> _I_ . As there is pass-through in the upstream market (ie _f ′_ ( _a_ ) = 1), the first-order condition is

<!-- Start of picture text -->
∂ Π � ′<br>∂a SA = 0  → � m SA I +  m U A +  mD SA � D′ +  mDSA D = 0<br><!-- End of picture text -->

_′_ where _m_<sup>_D_</sup> _SA_ is the partial derivative w.r.t the interchange fee and takes the value of 0 when there is perfect pass-through, above 0 when there is cost amplification, and below 0 when there is cost absorption.

Therefore, as the reader can notice the internalization of the sub-acquirers’ profits by the monopoly platform becomes relevant when the sub-acquirer has a variable margin.

Unlike the case in which sub-acquirers enter markets covered by the acquirer, in niche markets the interconnection problem as well as the foreclosure issue are less important as the acquirer does not have any incentive to deter entry. On the contrary, the acquirer obtains an extra benefit from granting access for the sub-acquirers to the card network in the niche market. Likewise, both society and end users are now better off in comparison to the situation in which the niche market is not covered. In this scenario, the necessity of setting access charges in the upstream market is less important. However, although this scenario has been the most applicable in developing countries in recent years, subacquirers are entering markets traditionally served by acquirers, and vice versa, which leads to the scenario discussed previously. Therefore, the access charge between acquirers and sub-acquirers becomes a relevant variable in the market for payment cards.

## **7 Conclusion**

This paper presents a model of the card industry that takes into account the presence of sub-acquirers, also known as payment facilitators. The novelty lies in the division of the

<!-- page 21 -->

acquiring market into two distinct activities. On the one hand, there is an upstream market in which the acquirer provides a connection to the card network and allows the transactions of sub-acquirers to be validated and processed; on the other hand, there is a downstream market in which acquirers provide card acceptance to merchants and can compete with sub-acquirers. In the upstream market, acquirers provide an essential input (bottleneck) to sub-acquirers and charge an access fee whenever sub-acquirers process a transaction in the downstream market. This new market structure is not limited to payment cards but could be extended to any payment platform.

The paper aims to analyse the optimal prices set within the card industry in this new environment, ie how the interchange fee, the merchant discount rate, and the access fee are set when the sub-acquirer enters the acquiring market. For that purpose, we study two opposite situations. The first one is when the acquirer and the sub-acquirer are competing in the same downstream market, and the former grants access for the latter to the card network, which means that the acquirer provides an "essential facility". In this scenario, some competition issues can arise as the acquirer may have incentives to deter (socially desirable) entry. That said, the regulator can play a relevant role in increasing social welfare by setting an access fee to allow socially but not privately desirable entry. In particular, a first-best rule (margin cost rule) or the commonly applied efficient cost price rule (ECPR) leads to a social welfare-increasing situation in which the sub-acquirer serves the whole downstream market.

On the other side, when the entry to niche markets occurs, ie the sub-acquirer enters markets that are not covered yet, the acquirer is less likely to deter entry as it obtains an extra profit from granting access in this new market. Likewise, both society and end users are better off as they can make transactions with cards instead of cash which is a less efficient means of payment. Therefore, in this context, the role that a regulator can play is less focused on access pricing. However, although this scenario has been the most applicable in developing countries in recent years, sub-acquirers are entering markets traditionally served by acquirers, and vice versa, and thus the access charge is becoming a relevant variable in the market for payment cards.

## **References**

- Alfonso, V., Tombini, A., and Zampolli, F. (2020). Retail payments in latin america and the caribbean: present and future. BIS Quarterly Review. December, 71-87.

- Arango-Arango, C. A., Betancourt-García, Y. R., and Restrepo-Bernal, M. (2022). An application of the tourist test to colombian merchants. _Latin American Journal of Central Banking_ , 3(4):100076.

- Armstrong, M. (2002). The theory of access pricing and interconnection.

- Auer, R., Cornelli, G., and Frost, J. (2020). Covid-19, cash, and the future of payments. BIS Bulletin N 3.

- Aurazo, J. (2020). Merchant internalization and tax evasion. _Research in Economics_ , 74(4):273–276.

<!-- page 22 -->

- Aurazo, J. and Vasquez, J. (2020). Merchant Card Acceptance: An Extension of the Tourist Test for Developing Countries. _Review of Network Economics_ , 18(2):109–139.

- Aurazo, J. and Vega, M. (2021a). Card acceptance by small merchants: An application of the tourist test to Peru. _Review of Network Economics_ , 20(2):107–137.

- Aurazo, J. and Vega, M. (2021b). Why people use digital payments: Evidence from micro data in peru. _Latin American Journal of Central Banking_ , 2(4):100044.

- Baxter, W. (1983). Bank Interchange of Transactional Paper: Legal Perspectives. _Journal of Law and Economics_ , 26:541–588.

- Bedre-Defolie, O. and Calvano, E. (2013). Pricing Payment Cards. _American Economic Journal: Microeconomics_ , 5(3):206–231.

- Bianchi, M., Bouvard, M., Gomes, R., Rhodes, A., and Shreeti, V. (2021). Mobile Payments and Interoperability: Insights from the Academic Literature. Toulouse School of Economics Working Paper 1279. December 2021.

- Carbo-Valverde, S., Chakravorti, S., and Rodriguez-Fernandez, F. (2016). The role of interchange fees in two-sided markets: An empirical investigation on payment cards. _Review of Economics and Statistics_ , 98:367–381.

- Ding, R. and Wright, J. (2017). Payment Card Interchange Fees and Price Discrimination. _Journal of Industrial Economics_ , 65(13):39–72.

- Müller, C. (2023). Fintech and financial inclusion in payment markets with operational risk. FIT IN Working Paper, _forthcoming_ .

- Reisinger, M. and Zenger, H. (2019). Interchange fees and service investments. _International Journal of Industrial Organization_ , 66(3):40–77.

- Rochet, J.-C. and Tirole, J. (2002). Cooperation among Competitors: Some Economics of Payment Card Associations. _RAND Journal of Economics_ , 33(4):549–570.

- Rochet, J.-C. and Tirole, J. (2003). Platform Competition in Two-Sided Markets. _Journal of the European Economic Association_ , 1(4):990–1029.

- Rochet, J.-C. and Tirole, J. (2006). Two-sided Markets: A Progress Report. _RAND Journal of Economics_ , 37:645–667.

- Rochet, J.-C. and Tirole, J. (2011). Must-Take Cards: Merchant Discounts and Avoided Costs. _Journal of the European Economic Association_ , 9(3):462–495.

- Shy, O. (2020). Low-income consumers and payment choice. _Research in Economics_ , 74(4):292–300.

- Shy, O. (2022). Interchange fees with cashless stores, cashless consumers, and cash-only consumers. _Economics Letters_ , 212:110284.

- Tirole, J. (2022). Competition and the industrial challenge for the digital age. Mimeo.

<!-- page 23 -->

Vogelsang, I. (2003). Price Regulation of Access to Telecommunications Networks. _Journal of Economic Literature_ , 41(3):830–862.

<!-- page 24 -->

## Previous volumes in this series

|1162|Regulation, information asymmetries and the|Matteo Aquilina, Giulio Cornelli and|
|---|---|---|
|January|funding of new ventures|Marina Sanchez del Villar|
|1161<br>January|Global bank lending and exchange rates|Jonas Becker, Maik Schmeling and<br>Andreas Schrimpf|
|1160<br>January|Inequality and the Zero Lower Bound|Jesús Fernández-Villaverde, Joël<br>Marbet, Galo Nuño, Omar Rachedi|
|1159<br>January|The ‘plucking’ model of the unemployment<br>rate floor: Cross-country estimates and<br>empirics|Jing Lian Suah|
|1158<br>January|Financial development and the effectiveness<br>of macroprudential and capital flow<br>management measures|Yusuf Soner Başkaya, Ilhyock Shim,<br>Philip Turner|
|1157|Fintech vs bank credit: How do they react to|Giulio Cornelli, Fiorella De Fiore,|
|December|monetary policy?|Leonardo Gambacorta and Cristina<br>Manea|
|1156<br>December|Monetary policy frameworks away from the<br>ELB|Fiorella De Fiore, Benoit Mojon,<br>Daniel Rees, Damiano Sandri|
|1155|Monetary Tightening, Inflation Drivers and|Frederic Boissay, Fabrice Collard,|
|December|Financial Stress|Cristina Manea, Adam Shapiro|
|1154|Foreign investor feedback trading in an|Ingomar Krohn, Vladyslav Sushko,|
|December|emerging financial market|Witit Synsatayakul|
|1153<br>December|Foreign institutional investors, monetary<br>policy, and reaching for yield|Ahmed Ahmed, Boris Hofmann,<br>Martin Schmitz|
|1152|The Heterogeneous Impact of Inflation on|Clodomiro Ferreira, José Miguel|
|December|Households’ Balance Sheets|Leiva, Galo Nuño, Álvaro Ortiz,<br>Tomasa Rodrigo, and Sirenia<br>Vazquez|
|1151<br>November|The financial origins of regional inequality|Anne Beck and Sebastian Doerr|
|1150|Markups and the asymmetric pass-through of|Enisse Kharroubi, Renée Spigt,|
|November|<br>cost push shocks|<br>Deniz Igan, Koji Takahashi, Egon<br>Zakrajšek|
|1149|Housing affordability: a new data set|Nina Biljanovska, Chenxu Fu, Deniz|
|November||Igan|

All volumes are available on our website www.bis.org.
