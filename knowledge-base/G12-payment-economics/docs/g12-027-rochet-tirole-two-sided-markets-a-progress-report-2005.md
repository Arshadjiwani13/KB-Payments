---
document_id: g12-027
title: 'Rochet & Tirole — Two-Sided Markets: A Progress Report (2005)'
group: G12
group_title: Payment Economics & Business Models
source: Toulouse School of Economics
regulator: TSE
jurisdiction: GLOBAL
doc_type: report
tier: '2'
status: reference
effective_date: 2005-11
licence: public
source_url: https://www.tse-fr.eu/sites/default/files/medias/doc/by/rochet/rochet_tirole.pdf
format: pdf
page_count: 42
retrieved: '2026-12-10'
retrieval_status: OK
sha256: 37b4147e2f75cd105b54228bf97ac48786ce90fa1f0c1f4cb7ff942e98e8b507
converter: pymupdf4llm/2.0
tags:
- cards
- g12
- global
- report
- tse
---

# Rochet & Tirole — Two-Sided Markets: A Progress Report (2005)

> **Publisher:** Toulouse School of Economics · **Jurisdiction:** GLOBAL · **Type:** report · **Tier:** 2 · **Status:** reference · **Date:** 2005-11  
> **Source:** <https://www.tse-fr.eu/sites/default/files/medias/doc/by/rochet/rochet_tirole.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 42 · **Original:** [g12-027-rochet-tirole-two-sided-markets-a-progress-report-2005.pdf](../originals/g12-027-rochet-tirole-two-sided-markets-a-progress-report-2005.pdf)  
> Foundational theory of price structure in platforms/card networks; replaces wrong work43 (network effects)

---

<!-- page 1 -->

Jean-Charles Rochet<sup>†</sup>

Jean Tirole<sup>‡</sup>

November 29, 2005

#### Abstract

The paper provides a road map to the burgeoning literature on two-sided markets and presents new results. It identifies two-sided markets with markets in which the structure, and not only the level of prices charged by platforms matters. The failure of the Coase theorem is necessary but not sufficient for two-sidedness.

The paper builds a model integrating usage and membership externalities, that unifies two hitherto disparate strands of the literature emphasizing either form of externality, and obtains new results on the mix of membership and usage charges when price setting or bargaining determine payments between end-users.

Keywords: Two-sided markets, membership and usage externalities, Coase theorem. JEL numbers: L13, L4, L5.

> ∗The previous version of this article was entitled “Two-Sided Markets: An Overview”. We thank Mark Armstrong, Jacques Cr´emer, Chaim Fershtman, Andrei Hagiu, Jennifer Reinganum, and the participants at the IDEI-CEPR conference on Two-Sided Markets (Toulouse, January 23-24, 2004) for useful comments and discussions.

> †IDEI and GREMAQ (UMR 5604 CNRS), Toulouse.

> Institut D’Economie Industrielle - MF 528, Aile JJLaffont, 21 Allees de Brienne, F-31000 Toulouse; tel: +33-561128641; Fax: +33-5-61128637; E-mail: rochet@cict.fr

> ‡IDEI and GREMAQ (UMR 5604 CNRS), Toulouse, and MIT.

> Institut D’Economie Industrielle - MF 529, Aile JJLaffont, 21 Allees de Brienne, F-31000 Toulouse; tel: +33-561128642; Fax: +33-5-61128637; E-mail: tirole@cict.fr

<!-- page 2 -->

# 1 Introduction

Two-sided (or more generally multi-sided<sup>1</sup> ) markets are roughly defined as markets in which one or several platforms enable interactions between end-users, and try to get the two (or multiple) sides “on board” by appropriately charging each side. That is, platforms court each side while attempting to make, or at least not lose, money overall.

Examples of two-sided markets readily come to mind. Videogame platforms, such as Atari, Nintendo, Sega, Sony Play Station, and Microsoft X-Box, need to attract gamers in order to convince game developers to design or port games to their platform, and need games in order to induce gamers to buy and use their videogame console. Software producers court both users and application developers, client and server sides, or readers and writers. Portals, TV networks and newspapers compete for advertisers as well as “eyeballs”. And payment card systems need to attract both merchants and cardholders. There are many other two-sided markets of interest,<sup>2</sup> only a few of which will be mentioned in this overview.

But what is a two-sided market and why does two-sidedness matter? On the former question, the recent literature has been mostly industry specific and has had much of a “You know a two-sided market when you see it” flavor. “Getting the two sides on board” is a useful characterization, but it is not restrictive enough. Indeed, if the analysis just stopped there, pretty much any market would be two-sided, since buyers and sellers need to be brought together for markets to exist and gains from trade to be realized. We define a two-sided market as one in which the volume of transactions between end-users depends on the structure and not only on the overall level of the fees charged by the platform. A platform’s usage or variable charges

impact the two sides’ willingness to trade once on the platform, and thereby their net surpluses

> 1We focus on two-sided markets for expositional simplicity. Many markets or platforms are multi-sided, though. Consider a standard-setting organization attempting to convince a group of patent owners to join forces in order to establish a standard. It must obtain enough commitments from these owners (reasonable royalties, exact implementation of the technology, treatment of future innovation, etc.) in order to convince various potential users (e.g., consumer electronics and software companies) to invest in the technology, while also making it attractive for each and every intellectual property owner to get on board. The insights obtained for two-sided platforms apply more generally to multi-sided ones.

> 2See, e.g., Armstrong (2004), Evans (2003), Evans et al. (2005), and Rochet-Tirole (2003).

<!-- page 3 -->

from potential interactions; the platforms’ membership or fixed charges in turn condition the end-users’ presence on the platform. The platforms’ fine design of the structure of variable and fixed charges is relevant only if the two sides do not negotiate away the corresponding usage and membership externalities.

Conceptually, the theory of two-sided markets is related to the theories of network externalities and of (market or regulated) multi-product pricing. From the former, initiated by Katz-Shapiro (1985, 1986) and Farrell-Saloner (1985, 1986),<sup>3</sup> it borrows the notion that there are non-internalized externalities among end-users.<sup>4</sup> From the latter, it borrows the focus on price structure and the idea that price structures are less likely to be distorted by market power than price levels. The multi-product pricing literature, however, does not allow for externalities in the consumption of different products: To use a celebrated example, the buyer of a razor internalizes in his purchase decision the net surplus that he will derive from buying razor blades. The starting point for the theory of two-sided markets by contrast is that an end-user does not internalize the welfare impact of his use of the platform on other end-users.

This paper is organized as follows: Section 2 introduces platforms and end-users as well as the general setting. Section 3 focuses on pure usage charges and provides conditions for the allocation of the total usage charge (e.g., the price of a call or of a payment card transaction) between the two sides not to be neutral; the failure of the Coase theorem is necessary but not sufficient for two-sidedness. Section 4 analyzes pure membership externalities.

Section 5 builds a canonical model of two-sided markets and applies it to pure-usage and pure-membership externalities. This model allows us to unify and compare the results obtained in the two hitherto disparate strands of the literature emphasizing either form of externality. Section 5 then shows that in the presence of (price-setting or bargaining based) payments among end-users, the pure-membership-externalities model applies under some conditions, and it derives 3Conceptually, this older litterature is most closely related to the case of membership externality studied below, although it puts less emphasis on price structure issues.

> 4The theory of network externalities has largely ignored price structure issues, as well as many of the themes of the two sided-market literature such as multi-homing (focusing on the design of converters by platforms rather), or the control of interactions among end-users.

<!-- page 4 -->

general results for the setting of usage charges. Finally, the section discusses several relevant extensions of the canonical model.

Section 6 summarizes our main conclusions. Needless to say, our overview is somewhat selective in its choice of topics and papers. We highly recommend the excellent and complementary coverages in Armstrong (2004) and Jullien (2005).

# 2 Membership and usage externalities

Suppose that there are potential gains from trade in an “interaction” between two end-users, whom for convenience we will call the buyer (B) and the seller (S). A platform enables or facilitates the interaction between the two sides provided that they indeed want to interact.<sup>5</sup> The interaction can be pretty much anything, but must be identified clearly. In the case of videogames, an interaction occurs when a buyer (gamer) buys a game developed by a seller (game publisher), and plays it using the console designed by the platform. Similarly, for an operating system (OS), an interaction occurs when the buyer (user) buys an application built by the seller (developer) on the platform. In the case of payment cards, an interaction occurs when a buyer (cardholder) uses his card to settle a transaction with a seller (merchant). The interaction between a “viewer” and an advertiser mediated by a newspaper or a TV channel occurs when the viewer reads the ad. The interaction between a caller and a receiver in a telecom network is a phone conversation and that between a website and a web user on the Internet is a data transfer.

### INSERT FIGURE 1 ABOUT HERE

We distinguish between membership charges and usage charges, and between membership

externalities and usage externalities. Gains from trade between end-users almost always arise

> 5The “interaction” in question is thus an interaction through the platform. This does not mean that the two sides cannot interact through an alternative platform (through mail instead of telephone, cash or check instead of credit card, city activities instead of dating club, etc.).

<!-- page 5 -->

from usage:<sup>6</sup> The cardholder and the merchant derive convenience benefits when the former uses a card rather than cash; a caller and a callee benefit from their communication, not per se from having a phone; and so forth. Usage decisions depend on how much the platform charges for usage. As depicted in Figure 1, the platform charges a price or access charge a<sup>S</sup> to the seller and a<sup>B</sup> to the buyer for enabling the interaction. For example, American Express charges a merchant discount to the merchant, and so a<sup>S</sup> > 0, while the buyer pays nothing for using the American Express card: a<sup>B</sup> = 0.<sup>7</sup> Similarly, a caller is charged a per-minute calling charge and the receiver a per-minute reception charge. Usage externalities arise from usage decisions: If I strictly benefit from using my card rather than cash, then the merchant exerts a (positive) usage externality on me by accepting the card. Similarly, if I benefit from being able to call a friend on his mobile phone, then this friend’s willingness to give me his number and receive the call exerts a positive usage externality on me.

Ex ante, the platform may charge interaction-independent fixed fees A<sup>S</sup> and A<sup>B</sup> . For example, American Express charges yearly fees to cardholders (A<sup>B</sup> > 0). In the case of videogames, platforms may charge game developers fees for development kits (A<sup>S</sup> > 0) on top of royalties per copy sold (a<sup>S</sup> > 0); they charge gamers for the videogame console (A<sup>B</sup> > 0). For Windows, Microsoft charges a usage-independent fee to consumers (A<sup>B</sup> > 0) but no variable fees (a<sup>S</sup> = a<sup>B</sup> = 0). To the extent that an end-user on side i derives a strictly positive net surplus from interacting with additional end-users on side j̸ = i, membership decisions generate membership externalities.

# 3 Pure usage externalities

Let us first focus on the elementary situation in which membership is given. While restrictive, this situation already encompasses a number of industries of interest, for example a mature

> 6An exception is the image benefit that some people draw from being associated in membership with selected others within a club.

> 7aB < 0 if the customer receives frequent flyer miles or cash-back bonuses.

<!-- page 6 -->

telecommunications market in which everyone has a phone or a mature payment system in which no substantial fixed cost or charge stands in the way of membership. Furthermore, and as Section 5.1 will show, the pure-usage-externalities paradigm is relevant even for some industries with endogenous memberships.

The interesting question is then whether end-users intensively use the platform rather than whether they join it. We therefore introduce a distinction between the price level, defined as the total price charged by the platform to the two sides, and the price structure, referring to the decomposition or allocation of the total price between the buyer and the seller.

## 3.1 Defining two-sidedness

Definition 1. Consider a platform charging per-interaction charges a<sup>B</sup> and a<sup>S</sup> to the buyer and seller sides. The market for interactions between the two sides is one-sided if the volume V of transactions realized on the platform depends only on the aggregate price level

<!-- Start of picture text -->
a = a B + a S ,<br><!-- End of picture text -->

i.e., is insensitive to reallocations of this total price a between the buyer and the seller. If by contrast V varies with a<sup>B</sup> while a is kept constant, the market is said to be two-sided.

Underlying the recent surge of academic interest in two-sided markets is the widespread belief among economists and public and private decision makers that the price structure affects profits and economic efficiency. Managers devote considerable time and resources to figure out which side should bear the pricing burden, and commonly end up making little money on one side (or even using this side as a loss-leader) and recouping their costs on the other side (see Section 5.2). Policymakers also seem to strongly believe in the importance of the price structure. The monitoring of termination charges in telecommunications (and soon the Internet) and antitrust involvement in the computation of interchange fees in payment systems reflect this belief: That the locus of intervention is the price structure proceeds from the premise that economic efficiency can be improved by charging more to one side and less to the other relative to what the market

<!-- page 7 -->

delivers.

Private and public decision makers on the other hand would be wasting their time if the price structure were neutral, that is, if a price reallocation between the two sides had no impact on economic outcomes. Non-neutrality, though, is not a foregone conclusion. Econ 101 students learn that for a given level of VAT, it does not matter who, of the merchant and the consumer, is charged for it:<sup>8</sup> The transaction price between the two parties adjusts accordingly.

Other illustrations of one-sided markets include:

• Bilateral Electricity Trading. A related example is that of bilateral electricity trading with injection and withdrawal charges. Consider an electricity market run by bilateral contracts between generators and customers (large industrial customers and load-serving entities), and in which generators pay a variable (per MWh) fee for injecting their power in the transmission system and customers pay a variable (per MWh) fee for withdrawing electricity from the system. As in the case of the VAT, a buyer and a seller, when bargaining for a bilateral energy trade, should take into account only the total fee paid to the transmission system.

• Neutrality in payment systems. The choice of an interchange fee paid by the merchant’s bank, the acquirer, to the cardholder’s bank, the issuer, is irrelevant if the following conditions are jointly satisfied: First, issuers and acquirers pass through the corresponding charge (or benefit) to the cardholder and the merchant.<sup>9</sup> Second, the merchant can charge two different prices for goods or services depending on whether the consumer pays by cash or by card; in other words, the payment system does not impose a no-surcharge-rule as a condition for the merchant to be affiliated with the system. Third, the merchant and the consumer incur no transaction cost

associated with a dual price system for each item.<sup>10</sup>

> 8A government levying a value-added or excise tax on a transaction between a merchant and a consumer can be viewed as a platform (with the specificity that the use by end-users of the platform is not motivated by the platform’s enabling or facilitating their trade, but results from the State’s coercive power).

> 9This is also true if the issuer and the acquirer charge two-part tariffs to their customers, as long as the variable price reflects their per-interaction cost one-for-one.

> 10An early result along these lines is in Rochet-Tirole (2002). The broad generality of the proposition has been demonstrated by Gans and King (2003).

<!-- page 8 -->

Remark: Are firms two-sided platforms? Firms can be viewed as bringing together input suppliers and output consumers. Consider a competitive widget industry, in which one unit of labor is required to produce one widget. A firm then chooses a<sup>S</sup> , the “workers’ access fee” to the platform, that is minus the wage of the workers, and a<sup>B</sup> , the per-unit price of its widgets. According to our definition 1, the firm is indeed a two-sided platform: If it lowers its wage and reduces its widget price by the same amount, its customers will not be able to redeem their cost saving and compensate the workers (the end-users do not meet, let alone bargain!). We would argue, though, that, at least in competitive environments, firms are often de facto one-sided platforms, in that there is little “wriggle room” for them to manipulate the price structure: If they lower the wage, workers will leave, and if they raise their price, consumers will go to other suppliers. If w and p are the market wage and price, then the constraints |a<sup>S</sup> | ≥ w and a<sup>B</sup> ≤ p = w, together with the non-negative-profit condition a<sup>S</sup> + a<sup>B</sup> ≥ 0 do not allow the firm to manipulate the price structure.

## 3.2 Usage externalities, the Coase theorem and conditions for two-sidedness

The Coase theorem states that if property rights are clearly established and tradeable, and if there are no transaction costs nor asymmetric information, the outcome of the negotiation between two (or several) parties will be Pareto efficient, even in the presence of externalities. Coase (1960)’s view is that if outcomes are inefficient and nothing hinders bargaining, people will negotiate their way to efficiency. Because in the context of a buyer-seller interaction mediated by a platform, the gains from trade between the two end-users depend on the price level, but not its allocation, the latter has no impact on the volume of transactions, the platform’s profit, and on social welfare in a Coasian world: Markets are one-sided. The business and public policy attention to price structure issues is then misguided.

The Coase theorem is a useful benchmark. In practice, though, various factors make it unlikely that the two parties will reach an efficient agreement from their perspective (where “efficiency” refers to their joint surplus, and not to social surplus: In the applications at hand,

<!-- page 9 -->

it does not include platform profit or externalities on other end-users, say). As Section 3.2.1 shows, the following two statements are not equivalent:

- (1) The end-users cannot reach an efficient outcome through bargaining.

- (2) The platform’s price structure is non-neutral.

That is, (1) is necessary, but not sufficient for (2): The failure of the Coase theorem to apply does not imply that the market is two-sided.

### 3.2.1 Asymmetric information bargaining/price setting: the Coase theorem fails to apply, yet the price structure is neutral

One standard reason for why the negotiation between two parties may break down despite the existence of gains from trade is that parties have different views as to the size of these gains from trade. Parties to a negotiation try to get the best for themselves, and under imperfect information about what the other side can bear, may prove too greedy.<sup>11</sup>

Asymmetric information often implies a suboptimal volume of trade.<sup>12</sup> Yet it per se does not imply that the market is two-sided. Actually, unless at least one of the other assumptions underlying the Coase theorem is relaxed, the platform’s price structure is still neutral. When the seller’s access charge is increased by ∆a and the buyer’s access charge is reduced by the same amount, the bargaining strategies of the two parties remain the same, except that they are “shifted by the constant ∆a”. When making offers the seller demands an amount equal to what he was demanding earlier in similar circumstances (an amount that depends on the seller’s actual cost of selling to the buyer and on the history of the bargaining process), augmented by ∆a. Similarly, the buyer shades his price offers systematically by ∆a.

Technically, consider a general sequential bargaining game between the buyer and the seller, in which the two parties make offers to each other and respond to these offers in a specified order, and in which the transaction occurs only when one party has accepted the other

> 11This is the same reason why monopoly pricing in general imposes a deadweight loss. Under imperfect information about consumers’ individual preferences, the monopoly trades off efficiency (a high volume of trade) and rent appropriation (through a high mark-up).

> 12See the literature on bargaining under asymmetric information as well as Myerson-Satterthwaite (1983). Farrell (1987) discusses institutional implications of a failure of the Coase theorem due to informational asymmetries.

<!-- page 10 -->

party’s offer. Then, the set of perfect Bayesian equilibria in the game indexed by access charges �a<sup>S</sup> + ∆a , a<sup>B</sup> − ∆a� is isomorphic to the set of perfect Bayesian equilibria of the game with access charges �a<sup>S</sup> , a<sup>B�</sup> in that an equilibrium in the former game and the associated equilibrium in the latter game yield the same economic allocation, including expected payoffs and expected discounted volume of trade: (history- and type-contingent) offers are translated upward by ∆a for the seller and downward by ∆a for the buyer and the (history- and type-contingent) acceptance / rejection decisions are unchanged provided that new types are defined (so a seller of cost c in the latter game has fictitious type c + ∆a in the former game, and similarly for the buyer).<sup>13</sup> Bargaining is inefficient, but the market is one-sided nonetheless.

### 3.2.2 Factors of non-neutrality under usage pricing

• Transaction costs: For an increase in the share allocated to the seller, say, to matter, it must be the case that the seller cannot pass the increase in his cost of interacting with the buyer through to the buyer (this is obviously the case for standard telecom interactions, where there is no monetary transaction between the caller and the receiver). Or monetary transactions are technically possible but transaction costs may hinder this pass-through. Consider for example an arrangement in which websites pay for their (mainly) outgoing traffic.<sup>14</sup> As the variable charge for outgoing traffic increases, websites would like to pass this cost increase through to the users who request content downloads. A problem with this is that downloads are requested by thousands or millions of users, and the corresponding payment by the end-user would be very small. This payment may be insufficient to rationalize the costs of the website to set up a payment system, and for the user to provide payment-enabling information, especially if the consumer experiences anxiety about potentially fraudulent use of this information by unknown

> 13A more limited result along similar lines can for example be found in Tirole (1986), in which a seller bargains with a buyer under the constraint that the seller will have to pay a cancellation fee to the buyer in case of non-delivery.

> 14They currently do, but the charge is for the moment limited by the fact that the backbones have for the most part not charged each other for terminating traffic. Such “bill-and-keep” agreements (in the notation of Figure 2, a<sup>B</sup> = a<sup>S</sup> = 0) reallocate the cost of Internet traffic somewhat from those who request downloads to those whose content is downloaded.

<!-- page 11 -->

people. Such concerns of course do not arise if most of the download is already part of commercial transactions, as in the case of the licensing of a music file. By contrast, an increase in their cost of Internet traffic could induce websites that post content for the convenience of other users or that are cash-strapped, to not produce or else reduce the amount of content posted on the web, as they are unable to pass the cost increase onto the other side.

• Prohibition or constraint put by the platform on the pricing of transactions between end-users: Another situation in which end-users fail to haggle or set a price for their transaction arises when the platform prohibits them from doing so. A prominent case in point is a no-surcharge rule imposed by a payment system (the merchant’s price must be the same whether the customer uses cash or a card). Another case in point is a price cap imposed by the platform (eg. the 99 cents pricing rule for iPod song downloads).

# 4 Membership externalities

## 4.1 Transaction-insensitive end-user costs and non-neutrality

While the recent literatures on the telecommunications, Internet and credit card industries as well as the regulatory attention to termination charges and interchange fees have focused on pure usage externalities, both the early literature on indirect network externalities and a number of recent papers, including Armstrong (2004), have analyzed the polar case of pure membership externalities.

The focus on membership is associated with the existence of transaction-insensitive end-user costs. These include fixed fees levied by the platform as well as technological fixed costs on the user side. For example, a software developer may incur both a fixed payment for the development kit and attendance at trade shows and a fixed cost of developing the software.<sup>15</sup> The dividing line between the two transaction-insensitive costs is sometimes a bit unclear: A software platform

> 15In their empirical study of network externalities in the automated clearinghouse (ACH) electronic payments system, Ackerberg and Gowrisankaran (2004) find that consumer (large) fixed costs of adoption are the main impediment to the development of this technology. As a consequence, they suggest that a policy of subsidizing ACH adoption for consumers (and banks) would increase welfare significantly.

<!-- page 12 -->

may try to attract software developers by charging a low price for the development kit (a fixed fee) and/or by giving away software development support or designing developer-friendly APIs. On the other hand, only the total transaction-insensitive cost matters to the end-user, and so we need not be concerned by our making this artificial distinction between fixed fees and fixed technological costs.

Thus under transaction-insensitive costs, the allocation of fixed fees between buyers and sellers matters unless small changes in fixed fees leave memberships (the set of end-users who decide to incur the transaction-insentive costs) invariant on both sides, a rather unlikely situation. An increase in the buyers’ fixed fee A<sup>B</sup> , say, is usually not passed through to the sellers. To be certain, one can find examples in which the membership decisions are coordinated. For example, divisions of a firm buying client and server software, or a family joining a tennis club to play with each other will take a concerted membership decision; the package offered to the firm or the family as a whole is the only relevant aspect of pricing, not the way in which the total price decomposes among divisions or members of the family. But such instances of “ex ante Coasian bargaining” are rather rare.

When the two sides transact ex post, fixed costs are sunk and therefore irrelevant. This implies that the structure of fixed fees matters. The platform’s profit, the volume of trade and social welfare all in general depend on both fixed fees A<sup>B</sup> and A<sup>S</sup> . The non-neutrality of fixed fees is most dramatically illustrated by the following extreme but telling example, due to Wright (2003): Suppose that consumers all derive the same per transaction surplus b<sup>B</sup> from the convenience of paying merchants by card rather than by cash; and that merchants are discouraged neither by transaction costs nor by a card system’s no-surcharge rule from charging different prices for card and cash payments. Consider a merchant (a monopolist, to simplify the exposition) selling a merchandise with value v (when purchased by cash) to consumers. It is optimal for this merchant to charge v for cash payments and v + b<sup>B</sup> − a<sup>B</sup> for card payments. Thus a cardholder obtains no transaction-specific surplus from holding a card. She therefore

<!-- page 13 -->

does not want to hold a card in the first place if she must pay a yearly fee or incurs a transaction cost from applying for a card; the corresponding “investment” is then “held up” ex post by the merchants’ surcharge (to use Williamson (1975)’s terminology).<sup>16</sup>

## 4.2 Platforms’ motivations for charging membership fees

In practice, platforms have several motivations to recoup their costs (and perhaps make a profit) by levying membership fees.

- a) The platform is unable to tax the interaction properly

The interaction between the end-users may not be perfectly observed, as illustrated by the case of a dating club. More generally, even if a transaction is observed, it may not be the entire transaction. Buyers and suppliers may find each other and trade once on a B2B exchange, and then bypass the exchange altogether for future trade. Or they may underreport the trading price and operate side transfers. The platform’s ability to tax transactions depends on how much anonymity it can impose on trades. Another case in point is advertising. The actual “transaction”-namely whether the reader carefully reads the ad, thereby generating potential sales- is not observed.<sup>17</sup> The media’s purchase price and the advertising fees can be viewed as fixed costs relative to such individual transactions.

- b) Fixed fees may be an efficient way of capturing end-user surplus

As is well-known from the price discrimination and Ramsey pricing literatures, it is often efficient (both privately and socially) to recoup the platform’s fixed cost (say, the cost of writing the platform’s software) and/or to extract consumer surplus through charges on both the variable use of the platform and on general access to the platform.

> 16By contrast, the allocation of the variable fees aB and aS keeping the total variable fee a = aB + aS constant is still neutral, provided that there are no transaction costs that install grains of sand in the pass-through mechanism. First, the volume of ex post transactions is insensitive to the variable-fees allocation for given membership levels. Second, the split of total end-user surplus between the two sides can be shown to be unaffected by the allocation of the total variable fee; membership on either side is therefore unchanged.

> 17To be sure, there are attempts at measuring these. For example, the seller may ask the buyer to refer to the newspaper or magazine where the buyer learnt about the product. On the web, the ability to measure the “eyeball”’s path of clicks makes referral payments now common.

<!-- page 14 -->

Relatedly, suppose that a software platform is concerned with independent developers’ exercising market power over platform users (Hagiu 2004). The platform can reduce the price of applications through a proportional subsidy on applications. This policy, while encouraging efficient trade, is costly to the platform and may leave large surpluses to both application developers and consumers. Fixed fees levied on both sides are ways of capturing the end-user surpluses and of enabling subsidization. We return to this idea in Section 5.3.

- 5 Integrating usage and membership externalities in a simple model

- 5.1 No payment between end-users

- 5.1.1 Model and optimal pricing

This section develops a formal model that integrates usage and membership externalities for a platform. Most existing models of two-sided markets, as well as earlier models of indirect network externalities, are subcases of this model. In particular, we obtain a pricing formula that encompasses the formulas obtained in the pure-usage-externality model of Rochet-Tirole (2003) and the pure-membership-externality model of Armstrong (2004); we also extend these two papers by rewriting the pricing formulas in ways that are amenable to a straightforward interpretation and comparison (see (10) and (15) below).

There are two sides of the market: i ∈{B, S}, and a monopoly platform.<sup>18</sup> The platform incurs fixed cost C<sup>i</sup> per member on side i and marginal cost c per interaction between two members of opposite sides. On each side i, members may be heterogenous over both their average benefit b<sup>i</sup> per transaction and their fixed benefit B<sup>i</sup> (often a fixed cost, and therefore negative) of joining the platform.<sup>19</sup> End-users on side i pay to the platform A<sup>i</sup> for membership,

> 18The model can be extended to platform competition. Several of the papers analyzing platform competition follow the literature on two-way interconnection in telecommunications (Laffont-Tirole 1998a,b, Armstrong 1998, and subsequent papers) by adding an Hotelling model in which platforms are differentiated along the fixed component only. See Armstrong (2004) for a discussion of the implicit commitment assumptions involved in the choice of pricing rules in a platform oligopoly situation.

> 19Benefits and costs can be negative. For example in the case of a newspaper mediating interactions between readers (the buyers) and advertisers (the sellers), B<sup>B</sup> is the utility of reading the newspaper and b<sup>B</sup> is the utility of reading an advertisement (which can be positive or negative). Papers with negative benefits from interaction

<!-- page 15 -->

and usage fee a<sup>i</sup> per transaction.

In a first step, we assume that the transaction involves no payment between end-users. This is a fine assumption for advertising or payment systems (to the extent that the merchant does not surcharge the cardholder for the use of the card).<sup>20</sup> Again, and as Section 5.3 will show, under some conditions the model considered here is still valid when the buyer pays a price to the seller for the transaction.

An important question is the determination of the volume of transactions for a given membership. Much of the literature assumes that the number of transactions is the product N<sup>B</sup> N<sup>S</sup> of the numbers of members on both sides. More generally N<sup>B</sup> N<sup>S</sup> represents the number of potential transactions and the number of actual transactions is only a fraction of N<sup>B</sup> N<sup>S</sup> .<sup>21</sup> The number of actual transactions may also depend on the usage fees charged by the platform as is the case for payment cards, for example, where the level of cash back bonuses influences usage by cardholders.

Finally, the “non-rivalry” condition (i.e. the condition that transactions volume is proportional to membership on each side) is not crucial, but will be made here for convenience as well.<sup>22</sup> The analysis carries through even if one side’s return to new membership on the other side is not constant (see footnote 24 below); for example, sellers may be substitutes or complements for a buyer.

The net utility of an agent on side i with usage benefit b<sup>i</sup> and membership benefit B<sup>i</sup> is thus

<!-- Start of picture text -->
U i = �b i − a i� N j + B i − A i , (1)<br><!-- End of picture text -->

include Anderson-Coate (2005), Gabszewicz et al (2003), Kind et al (2004), and Reisinger (2004).

> 20Recall that in our terminology, a “transaction” refers here to the use of a card for payment of a purchase, and not to the purchase itself. Similarly in the context of advertising, a “transaction” refers to the reader/viewer viewing an ad.

> 21For example in the context of payment systems, a cardholder typically patronizes a subset of all available stores. Similarly in the context of advertising in media, a reader/viewer typically reads/views only a subset of the advertisements displayed in the newspaper or TV program.

> 22Among examples that do not fit our multiplicative volume assumption, take a firm (see footnote Section 3.1), considered as a platform between workers and consumers, where the volume of transactions is min(N<sup>B</sup> , N<sup>S</sup> ). Another example is a telephone network: someone may decide to have a telephone only to use in case of emergency, but may get no utility from any other call, in which case the volume of his transactions is independent of N<sup>S</sup> (we thank Jennifer Reinganum for suggesting this example).

<!-- page 16 -->

where N<sup>j</sup> denotes the number of members on the other side connected with the platform. The number of side-i end-users who decide to join the platform is thus

<!-- Start of picture text -->
N i = Pr(U i ≥ 0). (2)<br><!-- End of picture text -->

Note that N<sup>i</sup> depends only on the number of members N<sup>j</sup> on the other side and on the “per-interaction price”,<sup>23</sup> defined as:

<!-- Start of picture text -->
p i ≡ a i + Ai − Ci . (3)<br>N j<br><!-- End of picture text -->

Indeed, adding and substracting C<sup>i</sup> in (1) and dividing U<sup>i</sup> by N<sup>j</sup> defines demand functions:

<!-- Start of picture text -->
N i = Pr b i + Bi − Ci ≥ p i ≡ D i � p i , N j� , i ∈{B, S} . (4)<br>� N j �<br><!-- End of picture text -->

Under regularity conditions, the system (4) has a unique solution characterizing memberships N<sup>B</sup> and N<sup>S</sup> as functions of (p<sup>B</sup> , p<sup>S</sup> ):

<!-- Start of picture text -->
N B = n B (p B , p S )<br>�N S = n S (p B , p S ).<br><!-- End of picture text -->

The derivatives of n<sup>B</sup> and n<sup>S</sup> with respect to p<sup>B</sup> and p<sup>S</sup> can be easily deduced from those of D<sup>B</sup> and D<sup>S</sup> by total differentiation of equation (4):

<!-- Start of picture text -->
∂D B ∂D B<br>∂n B ∂ p B ∂ p B · ∂N ∂D BS<br>, ∂nS , (5)<br>∂p B = 1 − ∂D ∂N BS ∂N ∂D BS ∂p B = 1 − ∂D ∂N BS · ∂N ∂D BS<br><!-- End of picture text -->

with symmetric formulas for<sup><mark>∂n</mark></sup> ∂p<sup>SSand</sup><sup><mark>∂n</mark></sup> ∂p<sup>BS</sup><sup><mark>.</mark></sup>

The platform’s profit is equal to:

<!-- Start of picture text -->
π = (A B − C B )N B + (A S − C S )N S + (a B + a S − c)N B N S ,<br><!-- End of picture text -->

> 23This is not the standard definition of a per-interaction price, since C i is substracted from Ai. The rationale for this convention will become clear shortly.

<!-- page 17 -->

and can be transformed into:<sup>24</sup>

<!-- Start of picture text -->
π = (p B + p S − c)n B (p B , p S )n S (p B , p S ).<br><!-- End of picture text -->

For a given total price (p<sup>B</sup> + p<sup>S</sup> = p) the optimal price structure is obtained by maximizing the volume of usage:

<!-- Start of picture text -->
V (p) = max �n B (p B , p S )n S (p B , p S ) under the constraint p B + p S = p� .<br><!-- End of picture text -->

The price level is determined by a standard Lerner formula:

<!-- Start of picture text -->
p  − c = 1 (6)<br>p η ,<br><!-- End of picture text -->

where η is the elasticity of volume with respect to total price: η ≡−pV<sup>′</sup> (p)/V (p). The optimal price structure is obtained when the derivatives of volume with respect to both prices are equal:

<!-- Start of picture text -->
∂n B ∂n S ∂n S ∂n B<br>− 1 ∂ p B ∂ p B ∂ p S ∂ p S<br>p − c = n B + n S = n S + n B . (7)<br><!-- End of picture text -->

Using formulas (5), and multiplying by �1 −<sup><mark>∂D</mark></sup> ∂N<sup>BS·</sup> ∂N<sup><mark>∂D</mark>BS</sup> <mark>�</mark> , we obtain an equivalent condition for an optimal price structure, this time based directly on the derivatives of D<sup>B</sup> and D<sup>S</sup> :

<!-- Start of picture text -->
− � 1 − ∂D ∂Np − BS c · ∂N ∂D BS � = ∂D D∂ p BBB + ∂D ∂ p B D B ∂N S ∂D BS = ∂D D∂ p SSS + ∂D ∂ p S D S ∂D ∂N B BS . (8)<br><!-- End of picture text -->

Note that there may be some redundancy in the pricing policy, since only per-transaction prices p<sup>B</sup> and p<sup>S</sup> matter, whereas the platform has a priori four degrees of freedom: (a<sup>B</sup> , A<sup>B</sup> ) on the buyers’ side and (a<sup>S</sup> , A<sup>S</sup> ) on the sellers’ side (some of these instruments may not be available, though).

> 24This analysis can be generalized to benefits that are not constant with the other side’s membership level. Suppose for instance that the number of transactions is N<sup>B</sup> f (N<sup>S</sup> ). The per-transaction prices are then:

<!-- Start of picture text -->
p B ≡ a B + AB − C B and p S = a S + ( AS − C S ) N S<br>f (N S ) N B f (N S )<br><!-- End of picture text -->

(since N<sup>B</sup> f (N<sup>S</sup> )/N<sup>S</sup> is the number of transactions per seller); and so

π = (p<sup>B</sup> + p<sup>S</sup> − c)n<sup>B</sup> (p<sup>B</sup> , p<sup>S</sup> )n<sup>S</sup> (p<sup>B</sup> , p<sup>S</sup> ).

<!-- page 18 -->

- 5.1.2

- No fixed costs and benefits

<!-- Start of picture text -->
Consider a situation in which there are no fixed costs and benefits (B i = C i = 0) and so<br>end-users on side i differ only in their per-transaction benefit b i . Formula (4) then shows that<br>∂D j /∂N i = 0, and condition (8) specializes to:<br>∂D B ∂D S<br>−1 ∂ p B ∂ p S<br>p − c = D B = D S ,<br>or letting σ i ≡− �∂D i /∂p i� /D i denote the semi-elasticities,<br>p − c = 1 1 (9)<br>σ B = σ S ,<br>a formula obtained in Rochet-Tirole (2003). This formula can be rewritten as a standard Lerner<br>formula:<br>p i − � c − p j � = 1 (10)<br>p i η i<br>where η i ≡ p i σ i is the elasticity of demand on side i.<br><!-- End of picture text -->

- When there are no fixed costs and benefits, the loss of a transaction on side i due to an

<!-- Start of picture text -->
increase in the per-transaction price p i has an opportunity cost c − p j , since the platform cost c<br>of the transaction has to be defrayed by the payment p j levied on the other side. Except for the<br>replacement of the per-transaction cost by the opportunity cost, formula (10) is the standard<br>Lerner formula. 25<br><!-- End of picture text -->

- 5.1.3

- Homogenous per transaction benefits

<!-- Start of picture text -->
Consider now Section 3 of Armstrong (2004), where on each side end-users differ only with<br>respect to their membership benefit B i , but obtain identical benefit per interaction b i , assumed<br>for simplicity to be non negative. Let us assume in a first step that the platform does not<br>observe transactions (and thus a S = a B = 0); it then makes sense to also assume that c = 0<br><!-- End of picture text -->

- 25Another way of obtaining formula (10) is to equalize the costs and benefits for the platform of raising pi:

   - (p − c)

### �� ∂p<sup>i</sup> ��<sup>Djj= DiDj. DiDj.iDj.Dj.j..</sup> 18

<!-- page 19 -->

(most often, platforms are able to identify end-users when they incur a per-transaction cost). We subsume these two assumptions under the “pure membership pricing” label. The outcome is the same if the platform can monitor transactions; intuitively, monitoring transactions does not help the platform to capture end-users’ rents, which are determined by their private knowledge of the fixed benefits B<sup>i</sup> . As we will later show, though, the monitoring of transactions allows the implementation of the platform’s optimum through different and instructive price structures. We have:

<!-- Start of picture text -->
N i = D i (p i , N j ) ≡ φ i (U i ),<br><!-- End of picture text -->

where U<sup>i</sup> = (b<sup>i</sup> − p<sup>i</sup> )N<sup>j</sup> + B<sup>i</sup> − C<sup>i</sup> .

Thus the derivatives of the demand functions with respect to price and membership are given by:

<!-- Start of picture text -->
∂D i and ∂Di �b i − p i� d φ i<br>∂p i = −Dj dU d φ ii ∂N j = dU i  .<br><!-- End of picture text -->

Moreover semi-elasticities are given by:

<!-- Start of picture text -->
σ B = DS d φ B d φ S<br>D B dU B  , σS = D D BS dU S  .<br><!-- End of picture text -->

Using formula (8), we obtain the condition characterizing the optimal price structure in Armstrong’s model:

<!-- Start of picture text -->
− D D S dU dB φ BB − DS dU d φ BB  ( b D S S− pS ) dU d φ SS = − DB D dU dS φ SS − DB dU d φ SS  ( b D B B− pB ) dU d φ BB ,<br><!-- End of picture text -->

which gives, after simplification:

<!-- Start of picture text -->
σ B + σ B σ S (b S − p S ) = σ S + σ B σ S (b B − p B ). (11)<br><!-- End of picture text -->

Finally, the total price p is given by formula (8). Using the fact that c = 0, it can be written:

<!-- Start of picture text -->
1 λ<br>(12)<br>p B + p S = 1 − (b B − p B )(b S − p S )σ B σ S  ,<br><!-- End of picture text -->

<!-- Start of picture text -->
19<br><!-- End of picture text -->

<!-- page 20 -->

where λ is the common value of both sides of formula (11). Now p<sup>B</sup> and p<sup>S</sup> can also be drawn from formula (11):

<!-- Start of picture text -->
p B = b B + 1 1 − λ , (13)<br>σ B � σ S �<br>p S = b S + 1 1 − λ . (14)<br>σ S � σ B �<br><!-- End of picture text -->

Thus

<!-- Start of picture text -->
1 − ( b B − p B )( b S − p S ) σ B σ S = 1 − � 1 − σλ B �� 1 − σλ S �<br>λ λ<br>1 λ<br>=<br>σ B + σ 1S − σ B σ S  .<br><!-- End of picture text -->

By formula (12) this is equal to p<sup>B</sup> + p<sup>S</sup> , giving:

<!-- Start of picture text -->
b B + b S + σ 1B + σ 1S − σ B 2λσ S = σ 1B + σ 1S − σ B λσ S<br><!-- End of picture text -->

or finally:

<!-- Start of picture text -->
λ = σ B σ S (b B + b S ).<br><!-- End of picture text -->

Now if we plug this value of λ into formulas (13) and (14), we obtain the standard Lerner formula:

<!-- Start of picture text -->
p i − � −b j � = 1 (15)<br>p i η i .<br><!-- End of picture text -->

Under pure membership pricing �a<sup>i</sup> = 0 and therefore p<sup>i</sup> = (A<sup>i</sup> − C<sup>i</sup> )/N<sup>j�</sup> , the elasticity of demand, ηˆi, with respect to the membership charge A<sup>i</sup> equals the elasticity of demand, η<sup>i</sup> , with respect to the per-transaction charge, multiplied by<sup><mark>A</mark>i</sup> A<sup>−i</sup><sup><mark>C</mark>i</sup> <mark>.</mark> Furthermore, a lost member on side i involves no per-transaction loss or benefit for the platform, since the latter incurs no pertransaction cost: c = 0, nor does it charge for transactions; but the platform loses membership fee A<sup>i</sup> as well as the reduction b<sup>j</sup> in the membership fee required to keep membership constant

<!-- page 21 -->

- on the other side. Thus (15) can also be written as:<sup>26</sup>

<!-- Start of picture text -->
A i − [ C i − b j N j ] = 1<br>A i − C i ηˆ i<br><!-- End of picture text -->

<!-- Start of picture text -->
The next proposition summarizes our first results:<br>Proposition 1. Consider the canonical model with utilities and profit:<br>U i = �b i − a i� N j + B i − A i ,<br>π = � �A i − C i� N i + �a B + a S − c� N B N S ,<br>i=B,S<br><!-- End of picture text -->

<!-- Start of picture text -->
and let<br><!-- End of picture text -->

<!-- Start of picture text -->
p i ≡ a i + A i N −j C i<br><!-- End of picture text -->

   - N<sup>j</sup> <mark>.</mark>

- (i) The monopoly price per interaction, p = p<sup>B</sup> +p<sup>S</sup> , is given by the Lerner formula (p − c) /p =

- 1/η, and the price structure is given by condition (7). (ii) When there are no fixed costs and benefits, the price structure is given by:

<!-- Start of picture text -->
p i − � c − p j � = 1<br>p i η i .<br><!-- End of picture text -->

- (iii) Pure membership pricing arises when end-users on each side differ only in their fixed mem-

<!-- Start of picture text -->
bership benefit B i (i.e., on each side end-users have the same b i ). The price structure is then<br><!-- End of picture text -->

<!-- Start of picture text -->
given by<br><!-- End of picture text -->

   -

- p<sup>i</sup> − <mark></mark> −b<sup>j</sup><sup><mark>�</mark></sup> =

      - <sup>1</sup>

   - p<sup>i</sup> η<sup>i</sup><sup><mark>.</mark></sup>

<!-- Start of picture text -->
5.1.4 Defining two-sided markets: another angle<br><!-- End of picture text -->

- We defined two-sided markets as ones in which the price structure (the choice of p<sup>B</sup> and p<sup>S</sup> for

<!-- Start of picture text -->
a given price level p = p B + p S ) affects the economic outcome (volume, profits and/or welfare).<br><!-- End of picture text -->

<!-- Start of picture text -->
An alternative and common definition refers to the existence of cross-group externalities: The<br><!-- End of picture text -->

<!-- Start of picture text -->
26Another way of obtaining formula<br><!-- End of picture text -->

- (15) is to equalize the cost and benefit for the platform of raising Ai,

<!-- Start of picture text -->
keeping membership on side j constant:<br><!-- End of picture text -->

<!-- page 22 -->

net utility on side i increases with the number of members N<sup>j</sup> on side j.<sup>27</sup> While this alternative definition has much intuitive appeal and we ourselves often use it for expository purposes, it is not without difficulties, as we now point out.

(a) Interpretation of cross-group externalities: When we say that “U<sup>i</sup> increases with N<sup>j</sup> ” we mean, everything else being given, including prices charged to both sides. Consider for instance a not-for-profit platform, say a payment card platform. The utility of cardholders increases with the number of merchants who accept the card (so ∂U<sup>i</sup> /∂N<sup>j</sup> > 0). Suppose however that getting more merchants on board requires lowering the merchant discount and therefore the interchange fee. Cardholders then pay more for their card or their card transactions, which creates a countervailing effect (the total derivative dU<sup>i</sup> /dN<sup>j</sup> can be positive or negative). So the net impact on utility of an increase in membership on the other side depends on how this increase is brought about. Even for a for-profit platform, for which the prices on the two sides are more easily disconnected, an increase in N<sup>j</sup> will in general induce the platform to change the terms it applies to side i.

In the rest of this discussion, we will focus on an increase in membership keeping prices charged by the platform to end-users constant, that is we will adopt the “partial-derivative definition”.<sup>28</sup>

(b) Inclusiveness: One can think of cases in which the cross-group externalities definition is underinclusive. Let us return to the special case of unknown fixed benefits considered in section 5.1.3. But assume now that the platform can observe the transactions (and allow c ≥ 0). Because end-users’ per transaction benefits are known, the platform’s ability to observe transactions is irrelevant, because it could include the known transaction benefits b<sup>i</sup> N<sup>j</sup> into the membership fee A<sup>i</sup> . Transaction observability however suggests an alternative form for condition (15). Suppose

> 27Or, more generally, depends on the set of members on side j, to the extent that members on side i care about the identity of members on side j.

> 28With the total derivative definition, the cross-group externalities definition would be too inclusive. Taken literally, pretty much any market would then be a two-sided market: An increase in the number of sellers (respectively, buyers) lowers (raises) the market price, i.e. the price of transactions between end-users, and so benefits buyers (sellers).

<!-- page 23 -->

that the platform charges a<sup>i</sup> = b<sup>i</sup> . Then, there are no longer cross-group externalities: U<sup>i</sup> = B<sup>i</sup> − A<sup>i</sup> does not depend on N<sup>j</sup> . In this formulation, demands are independent and profit can be written as:

<!-- Start of picture text -->
π = (b − c)N B (A B )N S (A S ) + �(A i − C i )N i (A i ),<br>i<br><!-- End of picture text -->

where

<!-- Start of picture text -->
N i (A i ) ≡ Pr(B i ≥ A i ) and b ≡ b B + b S .<br><!-- End of picture text -->

Condition (15) can be expressed in the following form:

<!-- Start of picture text -->
A i − [ C i − ( b − c ) N j ] 1<br>=<br>(15 ′ )<br>A i − dN i N i<br>�� dA i �� A i � .<br><!-- End of picture text -->

In this Lerner formula,<sup>29</sup> the platform’s transaction profit (b − c)N<sup>j</sup> per new member on side i must be defrayed from the cost, C<sup>i</sup> , associated with a new member on that side. This example shows that cross-group externalities are endogenous; they depend on the platform’s pricing policy. Here, the platform neutralizes such externalities by taxing fully marginal benefits.<sup>30</sup>

With fixed fees or fixed costs, our own definition –that the structure of per transaction prices matters– is not without difficulty either. As for the cross-group externalities definition, there is an endogeneity question to be resolved in order for the definition to be operational: p<sup>i</sup> = a<sup>i</sup> + (A<sup>i</sup> − C<sup>i</sup> )/N<sup>j</sup> depends on N<sup>j</sup> and therefore on the overall price structure. A market is two-sided if and only if the solution to the maximization of volume n<sup>B</sup> (p<sup>B</sup> , p<sup>S</sup> )n<sup>S</sup> (p<sup>B</sup> , p<sup>S</sup> ) subject to the total price constraint (p<sup>S</sup> + p<sup>B</sup> ≥ p) is unique.<sup>31</sup> With two part-tariffs, a similar definition applies. A market is two-sided in two cases:

> 29One can check easily that both formulas (15) and (15′) are equivalent, after adapting notation, to formula (4) in Armstrong (2004).

> 30One may object that this example is not robust as it depends on the platform’s knowing the marginal benefits b<sup>i</sup> perfectly. With imperfectly known private benefits and voluntary trades, one would expect strictly positive expected surplus from marginal transactions and so strictly positive cross-group externalities. But zero or negative cross-group externalities can then be reintroduced by adding congestion externalities (the platform is more crowded, the prestige of belonging to the platform decreases, the quality of partners goes down, the operating system’s code is less optimized in order to accommodate more applications, etc.); say:

U<sup>i</sup> = (b<sup>i</sup> − a<sup>i</sup> )N<sup>j</sup> + B<sup>i</sup> − A<sup>i</sup> − dN<sup>j</sup> .

> 31A finite number of solutions is also indicative of two-sidedness. By contrast, one-sidedness obtains if there exists a continuum of (p<sup>B</sup> , p<sup>S</sup> ) that maximize volume subject to the constraint p<sup>B</sup> + p<sup>S</sup> = p.

<!-- page 24 -->

- Either the split of marginal prices satisfying a<sup>B</sup> + a<sup>S</sup> = a is non-neutral (something we have studied in Section 3.2);

- or the split of marginal prices is neutral, but the structure of fixed fees matters. In this case membership on each side depends only on fixed charges and total marginal price a:

<!-- Start of picture text -->
N S = N S (A S , β S (a)N B ), and<br>N B = N B (A B , β B (a)N S ). 32<br><!-- End of picture text -->

Fixing a, this yields two functions:

<!-- Start of picture text -->
N i = nˆ i (A i , A j ), i, j = B, S.<br><!-- End of picture text -->

Then the market is two-sided if the program

<!-- Start of picture text -->
max �(A i − C i )ˆn i (A i , A j ) + (a − c)ˆn B (A B , A S )ˆn S (A B , A S )<br>{A i ,A j }<br>i<br><!-- End of picture text -->

admits a unique (or, more generally, a finite number of) solutions.

## 5.2 Some implications for two-sided platform pricing

The Rochet-Tirole and Armstrong formulas of Proposition 1 show that with a proper reinterpretation, pricing in two-sided markets obeys the standard Lerner principles. The price charged to side i depends on what that side can bear: In both cases, the price to side i is inversely related to that side’s elasticity of demand η<sup>i</sup> . The key insight is therefore the reinterpretation of marginal cost as an opportunity cost: Under usage pricing, an additional transaction yields p<sup>j</sup> on the other side and therefore its net cost is c − p<sup>j</sup> ; under membership pricing, the presence of an extra consumer on side i raises surplus on side j by b<sup>j</sup> and therefore allows the platform to raise its price on that side by as much without losing customers.

A number of papers, including Anderson-Coate (2005), Armstrong (2004) and Rochet-Tirole (2003) for example obtain comparative statics results that fit with standard intuition. For

> 32The precise definition of functions βS(q) and βB(a) is given below in Section 5.3.

<!-- page 25 -->

example, in Rochet-Tirole, a factor affecting elasticities on a given side is the size of the installed base of end-users on that side. When, say, the number of captive buyers increases, the buyer price naturally increases, and the seller price decreases as attracting sellers yields a higher collateral profit on the buyer’s side. Similarly, attracting one side by lowering price is particularly profitable for the platform if this side creates substantial externalities on the other side. For example, “marquee buyers” are courted as they allow platforms to charge high prices to sellers.<sup>33</sup> Others implications of the literature include linkage and skewness. The linkage between the two sides comes from the reinterpretation of costs as opportunity costs. The linkage also shows up in the form of a simple “topsy-turvy principle”: A factor that is conducive to a high price on one side, to the extent that it raises the platform’s margin on that side, tends also to call for a low price on the other side as attracting members on that other side becomes more profitable. Accordingly, it is quite common for a platform to charge below-cost (perhaps zero) price to one side and high prices to the other. For example, media platforms usually give away newspapers or free TV programs not to prey on rival platforms, but to be able to charge higher markups to advertisers.<sup>34</sup> Other examples of platforms making no or little money or one side include software platforms (Adobe Acrobat or text processing vendors charge nothing for the reader and make their money on the writer; operating system platforms make no money on application developers and charge users) and videogame platforms (which sell consoles at or below product costs).

The elasticities of demand are also affected by platform competition and the extent of multihoming (we refer to Armstrong’s paper in this issue for more detail). Multi-homing stems from the users’ desire to reap the benefits of network externalities in an environment of noninterconnected platforms. For example, in the absence of common listing, the seller of a house may want to enter non-exclusive arrangements with multiple real-estate agencies in order to reach a wide range of potential buyers; alternatively the buyers may deal with multiple real estate

> 33See Rochet-Tirole (2003) for details.

> 34Several papers (Ambrus-Argenziano 2004, Bakos-Katsamakos 2004, Caillaud-Jullien 2003) have shown that asymmetries on pricing and other dimensions (design, quality,...) may arise even when the two sides are symmetric.

<!-- page 26 -->

agencies. Videogame developers may port their game to several game platforms. More generally, software developers may multi-home to competing but incompatible software platforms. Or, because different payment card systems are not interconnected (a Visa cardholder cannot use her card at a merchant who accepts American Express or MasterCard, but not Visa), merchants often accept and consumers often hold multiple cards. More generally, multi-homing by at least one side of the market is necessary for gains from trade to be reaped when platforms are incompatible or not interconnected.

### INSERT FIGURE 2 ABOUT HERE

To illustrate the impact of multi-homing, consider two platforms, 1 and 2, that are perfect substitutes from the point of view of both sides. There is one buyer B and two (non-competing) sellers S1 and S2. A seller incurs fixed technological cost I<sup>S</sup> > 0 of making his technology compatible with a given platform; the buyer incurs no such cost and therefore multi-homes. The sellers and the buyer have known benefits b<sup>S</sup> and b<sup>B</sup> of interaction, and there is no payment between them. Assume that v ≡ b<sup>B</sup> + b<sup>S</sup> > c, where c is the platform’s marginal cost. The platforms can then charge

<!-- Start of picture text -->
a B = b B<br><!-- End of picture text -->

to the buyer for access to a seller. Put differently, each platform has a monopoly on access to its sellers. The latter, the “competitive bottlenecks”, are charged the platform’s opportunity cost

<!-- Start of picture text -->
a S = c − b B ,<br><!-- End of picture text -->

and receive net surplus equal to the entire social surplus:

<!-- Start of picture text -->
b S − a S = v.<br><!-- End of picture text -->

This is an equilibrium as long as v > I<sup>S</sup> > 0.

This simple example illustrates the more general insight that the multi-homing side receives a large share of the joint surplus while the single-homing one receives a small share.

<!-- page 27 -->

A more general theme of the literature is that flexibility may backfire. Here, the buyers’ ability to multi-home is actually a handicap as it leaves them with no surplus. Relatedly, Hermalin and Katz (2004) consider a situation in which both sides can costlessly multi-home if they want to. An issue arises when both the buyer and the seller multi-home, as to which platform the transaction occurs on. Hermalin and Katz show that the side who gets to choose the platform may actually be made worse off by this priviledge: To avoid letting this side use its priviledge, the other side may single-home on the network it prefers on average.<sup>35</sup>

While the basic insight about the mixed blessing attached to being able to multi-home generalizes to situations in which the demand functions are smoother on both sides of the market (e.g. Rochet-Tirole (2003, Proposition 5(3)), Armstrong (2004, Section 5)), one must be careful as to what generates, say, an increase in buyer multi-homing. Factors that induce more buyer multi-homing may also intensify the degree of network competition for buyers: If more buyers are attracted by both platforms, then platforms may compete harder for their business (in contrast, the increase in multi-homing keeping the network own demand elasticities constant, as considered in Proposition 5(3) in our 2003 paper, has no such effect). An example is provided in Proposition 6 of our 2003 paper, in which the impact of platform competition on price structure depends on fine characteristics of the demand functions of final users. Suppose for example that a broader group of buyers find both platforms appealing and so a larger fraction of buyers multi-home. On the one hand, the elasticity of buyers’ demand for a given platform increases, due to their ability to switch usage to a competing platform. On the other hand, the elasticity of sellers’ demand is corrected by what Rochet-Tirole (2003) calls the “single-homing index”. Roughly speaking, buyers’ multi-homing allows platforms to “steer” sellers, i.e., to induce them to opt out of the competing platforms.<sup>36</sup> The smaller the single-homing index of buyers, the higher the incentive for platforms to steer sellers. Platform competition thus creates downward 35In Hermalin and Katz, the benefits from interacting on alternative platforms are realized after the network membership decisions.

> 36What matters here is membership multi-homing rather than usage multi-homing (Rysman (2004) presents some evidence that cardholders multi-home much more in membership than in actual usage).

<!-- page 28 -->

pressure on prices on both sides of the market, and the impact on relative prices is ambiguous. For linear demands, though, platform competition does not alter the price structure; so, for example, competition among not-for-profit associations (for which the break-even-constraint fixes the price level) does not alter prices under linear demands.<sup>37</sup>

Multi-homing becomes less frequent when platforms can demand exclusivity. A number of new and interesting issues then arise: See for example Caillaud-Jullien (2003) and HermalinKatz (2004). Another rich set of issues arises when platforms can charge tariffs to side i that are contingent on the number of members on side j: We here refer to Armstrong (2004) who shows that when platforms compete in “two-part tariffs” (a fixed fee plus a fee proportional to the realized number of members on the other side), a continuum of equilibria exists.

Finally, the price structure may be affected by the possibility of bundling. Platforms offering several types of interaction services may benefit from bundling them. For example, payment card associations Visa and MasterCard offer both debit and credit cards and, until recently, engaged in a tie-in on the merchant side through the so-called honor-all-cards rule. The motivations for tying in two-sided markets may be different from the usual ones in classical markets (e.g., price discrimination or entry deterrence). In a two-sided market, tying may allow platforms to perform better the balancing act between buyers and sellers; such rebalancing may increase social welfare.<sup>38</sup>

## 5.3 Payment between end-users

Many models of membership or indirect network externalities are motivated by industries in which payments between end-users are fundamental. For example, in the software and videogames industries, the application or game developers sell their platform-compatible products to consumers. However, the canonical formulation above:

<!-- Start of picture text -->
U i = �b i − a i� N j + B i − A i ,<br><!-- End of picture text -->

> 37See Anderson-Coate (2005), Armstrong (2004), Guthrie-Wright (2003), Hagiu (2004), and Rochet-Tirole (2004) for further analyses of multi-homing.

> 38Rochet-Tirole (2004).

<!-- page 29 -->

which is meant to encompass many such models, as it stands, is inconsistent with the existence of payments between end-users: The number of actual transactions for a member of side i is then endogenous and need not be equal to the total number N<sup>j</sup> of potential trading partners; relatedly, side i’s per-transaction net surplus b<sup>i</sup> − a<sup>i</sup> in general depends on the per-transaction charge a<sup>j</sup> levied on the other side.

Let us assume that the per-transaction benefit b<sup>i</sup> of a given member of side i is drawn from cumulative distribution F<sup>i �</sup> b<sup>i�</sup> after the end-user has decided to become a member. The benefit can be the same across the N<sup>j</sup> potential transactions or drawn for each of these; the key assumption is that the distribution F<sup>i</sup> is the same for all B<sup>i</sup> . Thus, end-users differ ex ante only in their fixed benefit B<sup>i</sup> .<sup>39</sup> The hazard rates of the distributions, f<sup>i</sup> / �1 − F<sup>i�</sup> are, for expositional simplicity only, assumed to be increasing. There are still N<sup>B</sup> N<sup>S</sup> potential transactions, but only an (endogenous) fraction X ≤ 1 of these transactions will take place (thus, the total number of transactions is XN<sup>B</sup> N<sup>S</sup> ).

When a buyer with ex post type b<sup>B</sup> and a seller with ex post type b<sup>S</sup> “meet”, they bargain over the transaction price. A polar case of bargaining is price setting, in which the seller, say, makes a take-it-or-leave-it offer to the buyer. But haggling and more equal bargaining power are possible too. Let us therefore adopt a broad mechanism design approach.<sup>40</sup>

We know from Section 3 that whether bargaining occurs under symmetric or asymmetric information, the usage price structure is neutral. And so only a = a<sup>B</sup> + a<sup>S</sup> matters. Let b ≡ �b<sup>B</sup> , b<sup>S�</sup> . Bargaining yields a (present discounted) probability of trade x (b, a) ∈ [0, 1] and balanced (present discounted) transfers t<sup>i �</sup> b, a<sup>B</sup> , a<sup>S�</sup> that “neutralize” the allocation of a between a<sup>B</sup> and a<sup>S</sup> . So the per-interaction expected net surplus of a member on side i only depends on a<sup>B</sup> + a<sup>S</sup> = a:

<!-- Start of picture text -->
β i (a) ≡ E �� b i − a i� x (b, a) + t i � b, a B , a S�� , (16)<br><!-- End of picture text -->

> 39A similar assumption is used in a number of papers on two-sided markets, notably Anderson-Coate (2005), Bakos-Katsamakos (2004), Caillaud-Jullien (2003), Hagiu (2004), and Guthrie-Wright (2004).

> 40As, for example, in Fudenberg-Tirole (1991, chapters 7 and 10).

<!-- page 30 -->

where expectations are taken with respect to the product distribution F<sup>B</sup> × F<sup>S</sup> .

The platform’s profit is then

<!-- Start of picture text -->
π = � �A i − C i� N i + (a − c) XN B N S , (17)<br>i=B,S<br><!-- End of picture text -->

with

<!-- Start of picture text -->
X ≡ E [x(b, a)] .<br><!-- End of picture text -->

Substituting and simplifying yields:

<!-- Start of picture text -->
π ≡ �p B + p S + v(a)� n B n S , (18)<br><!-- End of picture text -->

where<sup>41</sup> the per-transaction price p<sup>i</sup> is the same for all users on side i = B, S:

<!-- Start of picture text -->
p i = Ai − Ci + a i X − E �b i x(b, a) + t i (b, a B , a S )� , (19)<br>N j<br><!-- End of picture text -->

n<sup>i</sup> is defined as in Section 5.1, and

<!-- Start of picture text -->
v(a) ≡ E ��b B + b S − c� x(b, a)� (20)<br><!-- End of picture text -->

is the average social surplus from potential interactions.

Formula (18) indicates that use can be made of the canonical model, setting platform per customer “cost” (−v). The platform’s optimization problem thus decomposes into (i) the choice of prices �p<sup>B</sup> , p<sup>S�</sup> (as in Section 5.1), and (ii) an ancillary problem of finding the per-transaction total access charge a that maximizes the average social surplus from potential transactions v(a). We now obtain some general results on the latter:

a) Coasian bargaining : Suppose that the seller and the buyer know each other’s valuations when bargaining (under price setting: that the seller knows the buyer’s willingness to pay and therefore can perfectly price discriminate). In this full information setting, trade occurs if and only if:

<!-- Start of picture text -->
b B + b S ≥ a.<br>41Note that the participation equation becomes<br>N i = Pr E � b i x(b, a) + t i (b, a B , a S ) � − a i X + Bi − Ai ≥ 0 .<br>� N j �<br><!-- End of picture text -->

<!-- page 31 -->

Thus, v is maximized if the end-users are confronted with the social cost of their transaction:

<!-- Start of picture text -->
a = c.<br><!-- End of picture text -->

b) Asymmetric information bargaining and monopoly price setting: Under asymmetric information, trade between end-users is quite generally sub-optimal if a = c.

Price setting. Consider the polar case of price-setting first. The seller chooses to charge the buyer an all-inclusive price t (= t<sup>S</sup> = −t<sup>B</sup> in our earlier notation) so as to maximize �t − �a − b<sup>S���</sup> 1 − F<sup>B</sup> (t)� (b<sup>S</sup> is generally to be interpreted as minus the seller’s cost of production), yielding a cut-off type for the buyer<sup>�</sup> b<sup>B</sup> = t given by

<!-- Start of picture text -->
1 − F<br>� �b B �<br>�b B + b S − a = f �bB ,<br>� �<br><!-- End of picture text -->

defining a function<sup>�</sup> b<sup>B �</sup> a − b<sup>S�</sup> increasing in a and decreasing in b<sup>S</sup> . Total surplus from usage is then

<!-- Start of picture text -->
 <br>v(a) = EbS �b B + b S − c� dF B � b B�<br>� ∞<br> �b B � a − b S� <br><!-- End of picture text -->

and so, at the optimal per-transaction charge,

<!-- Start of picture text -->
dv   1 − F B � �b B � a − b S �� <br>�b B �<br>da = EbS � a − b S�� ∂ ∂a �bB<br>−f a − c + f B � �bB (a − bS) �  = 0.<br><!-- End of picture text -->

We thus obtain two results:

(i) Subsidization: a<sup>∗</sup> < c.

(i) When the buyers’ demand for usage is exponential (constant hazard rate), the monopoly distortion can be perfectly corrected, and the first-best level of transactions obtains.

Bargaining. Consider for example Chatterjee and Samuelson’s 1983 double auction generalization of the Nash demand game: The seller and the buyer choose bids, and trade occurs at the

<!-- page 32 -->

average bid if the seller’s demand is smaller than the buyer’s stated willingness to pay. With uniform distributions on [0, 1], Chatterjee and Samuelson show that trade occurs if and only if

<!-- Start of picture text -->
b B + b S − a ≥ 1<br>4 .<br><!-- End of picture text -->

Thus, setting a<sup>∗</sup> = c −<sup><mark>1</mark></sup> 4<sup>deliversthefirst-bestvolumeoftrade.</sup>

Pursuing the analysis of familiar bargaining games with (generically) unique outcome,<sup>42</sup> we have checked that the subsidization result also holds for the random proposer game, in which each party makes a take-it-or-leave-it offer with some probability;<sup>43</sup> and for the standard finiteor infinite-horizon price discrimination game where a seller with known cost sequentially makes offers to a buyer with a discrete number of types or with a continuum of types strictly above the seller’s cost.<sup>44</sup>

Finally, we can consider efficient bargaining processes. We know from Myerson-Satterthwaite (1983) that constrained efficient outcomes of arbitrary bargaining processes yield trade if and only if

<!-- Start of picture text -->
b i − α 1 − F i � b i � ≥ a<br>�<br>f i (b i )<br>i=B,S � �<br><!-- End of picture text -->

for some weight α ∈ [0, 1). The Appendix shows that under the (weak) regularity condition that the volume of trade decreases with the usage fee a:

<!-- Start of picture text -->
a ∗ < c.<br><!-- End of picture text -->

Proposition 2. Suppose that trade between end-users is the outcome of bargaining (where bargaining includes, as a polar case, price setting); and that on each side i, the ex post transaction benefits (or costs) b<sup>i</sup> are drawn from distribution F<sup>i �</sup> b<sup>i�</sup> independently of the end-user’s fixed membership benefit B<sup>i</sup> .

> 42Bargaining games often have many perfect Bayesian equilibria. The analysis of the impact of a change in a requires an equilibrium selection, and is therefore left for future research.

> 43This result follows trivially from our analysis of the monopoly and monopsony cases.

> 44See Fudenberg et al. (1985) (the outcome is only generically unique). A reduction in the usage fee a “speeds up” the acceptance of offers by the buyer.

<!-- page 33 -->

Then, the platform’s optimization problem decomposes:

(i) The transaction charge a is set so as to maximize the average social surplus from potential interactions:

<!-- Start of picture text -->
v(a) = E ��b B + b S − c� x(b, a)� .<br><!-- End of picture text -->

Under symmetric information bargaining between end-users, the platform passes through the per-transaction cost:

<!-- Start of picture text -->
a ∗ = c.<br><!-- End of picture text -->

Under asymmetric information bargaining, in a wide range of cases (including price setting and efficient bargaining processes), the platform optimally subsidizes transactions:

<!-- Start of picture text -->
a ∗ < c ;<br><!-- End of picture text -->

(ii) The platform sets the price level and structure as in the pure membership version of the

canonical model of Proposition 1, so as to maximize

<!-- Start of picture text -->
π = �p B + p S + v (a ∗ )� n B n S ,<br><!-- End of picture text -->

and utilities from membership are

<!-- Start of picture text -->
U i (B i ) = max �β i (a ∗ ) N j + B i − A i , 0� .<br><!-- End of picture text -->

## 5.4 Beyond the canonical model

The canonical model is a useful workhorse for analyzing two-sided markets. But one must be aware of its limits and know how to enrich it when needed, as a few recent contributions do. To see what extensions might be relevant, let us return to the previous modeling of utility:

<!-- Start of picture text -->
U i = B i � b i , N j , a B , a S� + B i − A i ,<br><!-- End of picture text -->

where B<sup>i</sup> = �b<sup>i</sup> − a<sup>i�</sup> N<sup>j</sup> in the absence of payments between end-users and ex ante known b<sup>i</sup> and B<sup>i</sup> = β<sup>i</sup> (a)N<sup>j</sup> in the presence of payments and random marginal benefits.

<!-- page 34 -->

The first implicit assumption<sup>45</sup> is that side i cares, on the other side, only about the number of users N<sup>j</sup> . This assumption is violated if the average quality of matches on the other side depends on platform pricing, as in Damiano-Li (2003). Consider for example clubs whose members are snobs or dating agencies whose clientele prefers to meet wealthy counterparts; an increase in N<sup>j</sup> brought about by a reduction in p<sup>j</sup> attracts less wealthy individuals and reduces the “quality” perceived by side i. It then makes sense to assume that �∂B<sup>i</sup> /∂N<sup>j�</sup> / �B<sup>i</sup> /N<sup>j�</sup> is lower than one and perhaps even negative.

Second, the independence of B<sup>i</sup> relative to N<sup>i</sup> excludes same-side externalities. Consider for example a software platform with N<sup>S</sup> application developers and N<sup>B</sup> consumers. Then, assuming a = 0,<sup>46</sup>

<!-- Start of picture text -->
B S = b S � N S� N B<br><!-- End of picture text -->

with b<sup>˙S</sup> < 0 if the applications are substitutes (rivalry effects) and b<sup>˙S</sup> > 0 if the applications are complements<sup>47</sup>

Third, the possibility that end-users ex ante have private information about their future pertransaction benefit b<sup>i</sup> creates some complications once one departs from the assumptions made in Section 5.1. In particular, consider the case of payments between end-users. The per-potentialinteraction benefit β<sup>i</sup> then depends not only on a and on the end-user’s ex ante signal about b<sup>i</sup> , but also on the distribution of b<sup>j</sup> s on the other side. This introduces quality effects similar to those discussed above: A smaller membership on side j improves the distribution of the b<sup>j</sup> s, and thereby raises β<sup>i</sup> .<sup>48</sup>

Fourth, the canonical model involves simultaneous courting of buyers and sellers. For some industries such as software, one side may be courted before the other, which raises interesting commitment issues (Hagiu 2004). In Hagiu’s model, one side (the application developers) must

> 45In the tradition of the two-way interconnection literature in telecommunications (Laffont et al 1998a,b, Armstrong 1998).

> 46A reasonable assumption for operating systems, but not for game platforms, which demand per-game royalties. 47Ambrus-Argenziano (2004), Belleflamme-Toulemonde (2004), and Ellison et al (2004) develop different models exhibiting rivalry effects.

> 48Another point worth making is that the choice of the total per-transaction charge a no longer serves only an efficiency purpose as in Proposition 2. This charge is also used to extract end-user rents.

<!-- page 35 -->

decide whether to join and invest in the platform (the videogame platform) before the other side (the gamers) joins it. The former side faces a potential hold up by the platform: Once it has invested, the platform may charge a monopoly price to the other side, generating few transactions between end-users. Hagiu shows how the platform can solve its commitment problem by not charging the side who invests first and by claiming royalties on interactions between end-users; this pricing structure commits the platform to charge low prices to the late-coming side as it won’t make profits until it generates lots of transactions between the two sides. Indeed, videogame platforms demand $ 7 or 8 on the sale of each game written for the platform and sell the console at or often below marginal cost.

# 6 Summary

Let us summarize the paper’s main points:

a) Because all markets involve transactions between two (or more) parties and therefore are potential two-sided markets, it is useful to circumscribe the scope of two-sided-markets theory. The first objective of the paper has been to propose such a definition: A market is two-sided if the platform can affect the volume of transactions by charging more to one side of the market and reducing the price paid by the other side by an equal amount; in other words, the price structure matters, and platforms must design it so as to bring both sides on board. The market is onesided if the end-users negotiate away the actual allocation of the burden (i.e., the Coase theorem applies); it is also one-sided in the presence of asymmetric information between buyer and seller, if the transaction between buyer and seller involves a price determined through bargaining or monopoly price-setting, provided that there are no membership externalities.

b) Factors making a market two-sided include (i) transaction costs among end-users or more generally absence of, or limits on the bilateral setting of prices between buyer and seller, (ii) platform-imposed constraints on pricing between end-users, and (iii) membership fixed costs

<!-- page 36 -->

or fixed fees.

c) We built a model of two-sided markets encompassing usage and membership externalities, and derived and interpreted the optimal pricing formulas. We extended this model to allow for payments between end-users. In this extension, Coasian bargaining between end-users calls for a pass-through of platform variable costs to end-users. Price setting or bargaining under asymmetric information by contrast calls for a subsidization by the platform of transactions between end-users.

d) Finally, we reviewed some key pricing principles. Because pricing to one side is designed with an eye on externalities on the other side, the standard Lerner pricing formula must be reinterpreted by replacing “cost” by “opportunity cost”.

<!-- page 37 -->

# Appendix

Proof of Proposition 2: An efficient bargaining process solves over the trade function x(b, a) ∈ [0, 1]:

<!-- Start of picture text -->
L(a) = {maxx(·,·)} E b i − a x(b, a)<br>�� �i � �<br>subject to<br>b i �<br>E �i b i − 1 − f iF (  i b i � ) − a x(b, a) ≥ 0<br>�� � � � �<br><!-- End of picture text -->

(the latter condition coming from the budget balance after adding up the individual rationality constraints for the lowest types.) Note that

<!-- Start of picture text -->
L ′ (a) < −X(a) where X(a) ≡ E [x(b, a)]<br><!-- End of picture text -->

since when the usage fee a decreases by a unit amount, the same policy x(·, ·) satisfies the constraint with slack while the objective function increases by X(a).

The platform maximizes over a:

<!-- Start of picture text -->
v(a) = E b i − c x(b, a) ,<br>���i � �<br><!-- End of picture text -->

where x is determined by the optimization above. Because

<!-- Start of picture text -->
v(a) = L(a) + (a − c)X(a),<br><!-- End of picture text -->

the first-order condition is:

<!-- Start of picture text -->
v ′ (a ∗ ) = L ′ (a ∗ ) + X(a ∗ ) + (a ∗ − c)X ′ (a ∗ ) = 0 < (a ∗ − c)X ′ (a ∗ ).<br><!-- End of picture text -->

Make the (weak) regularity assumption that X<sup>′</sup> < 0 (the volume of trade decreases with the usage fee, a property that is satisfied for example for uniform or exponential distributions); then a<sup>∗</sup> < c.

<!-- page 38 -->

# References

- [1] Ackerberg, D.A. and Gowrisankaran G. “Quantifying Equilibrium Network Externalities in the ACH Banking Industry.” forthcoming, Rand Journal of Economics, 2004.

- [2] Ambrus, A. and Argenziano, R. “Network Markets and Consumers Coordination.” Mimeo, Harvard University, Yale University, 2004.

- [3] Anderson S. and Coate, S. “Market Provision of Broadcasting: A Welfare Analysis.” Review of Economic Studies, Vol. 72 (2005), pp. 947–972.

- [4] Armstrong, M. “Network Interconnection in Telecommunications.” Economic Journal, Vol. 108 (1998), pp. 545-564.

- [5] —–. “Competition in Two-Sided Markets.” Forthcoming, Rand Journal of Economics, 2005.

- [6] Bakos, Y. and Katsamakos, E. “Design and Ownership of Two-Sided Networks.” Mimeo , 2004.

- [7] Belleflamme P. and Toulemonde, E. “Competing B2B Marketplaces.” mimeo, 2004.

- [8] Bulow J. and Levin, J. “Matching and Price Competition.” Forthcoming, American Economic Review, 2005.

- [9] Caillaud, B. and Jullien, B. “Chicken & Egg: Competition Among Intermediation Service Providers.” Rand Journal of Economics, Vol. 34 (2003), pp. 309–328.

- [10] Chatterjee, K. and Samuelson, W. “Bargaining under Incomplete Information.” Operations Research, Vol. 31 (1983), pp. 835–851.

- [11] Coase, R. “The Problem of Social Cost.” Journal of Law and Economics, Vol. 3 (1960), pp. 1–44.

- [12] Damiano E. and Li, H. “Price Discrimination in Matching Markets.” Working Paper, University of Toronto, 2003.

- [13] Ellison G., D. Fudenberg, and M¨obius, M. “Competing Auctions.” Journal of the European Economic Association, Vol. 2 (2004), pp. 30–66.

- [14] Evans, D. “The Antitrust Economics of Multi-Sided Platform Markets.” Yale Journal on Regulation, Vol. 20 (2003), pp. 325–82.

- [15] Evans, D., Hagiu, A., and Schmalensee, R. Apple to Zoomer: How Software Platforms Drive Innovation and Transform Industry. book manuscript, 2005.

- [16] Farrell, J. “Information and the Coase Theorem.” Journal of Economic Perspectives, Vol. 1 (1987), pp. 113–129.

- [17] Farrell, J. and Saloner, G. “Standardization, Compatibility, and Innovation.” Rand Journal of Economics, Vol. 16 (1985), pp. 70–83.

- [18] —– “Installed Base and Compatibility: Innovation, Product Preannouncements, and Predation.” American Economic Review, Vol. 76 (1986), pp. 940–955.

- [19] Fudenberg, D. and Tirole, J. Game Theory. Cambridge: MIT Press, 1991.

<!-- page 39 -->

- [20] Fudenberg, D., Levine, D., and Tirole, J. “Infinite Horizon Models of Bargaining with One Sided Incomplete Information.” In A. Roth, ed., Game Theoretic Models of Bargaining.Cambridge: Cambridge University Press, 1985.

- [21] Gabszewicz, J.J., Ferrando, J., Laussel, D., and Sonnac, N. “Two-Sided Network Effects and Competition : An Application to Media Industries.” Mimeo, CREST-LEI and EUREQUA CORE, Universit´e Catholique de Louvain, GREQAM, Universit´e de la M´editerran´ee, CREST-LEI and Universit´e de Paris II, 2004.

- [22] Gans, J. and King, S. “The Neutrality of Interchange Fees in Payment Systems.” Topics in Economic Analysis and Policy, vol. 3, Article 1, 2003.

- [23] Hagiu A. “Optimal Platform Pricing in Two-Sided Markets.” Forthcoming, Rand Journal of Economics, 2004.

- [24] Hermalin, B.E. and Katz, M. “Your Network or Mine? The Economics of Routing Rules.” Forthcoming, Rand Journal of Economics, 2004.

- [25] Jeon, D.S., Laffont, J.J., and Tirole, J. “On the Receiver Pays Principle.” Rand Journal of Economics, Vol. 35 (2004), pp. 85-110.

- [26] Jullien, B. “Competing with Network Externalities and Price Discrimination.” IDEI working paper, 2000.

- [27] Jullien, B. “Two-Sided Markets and Electronic Intermediaries.” CESifo Economic Studies, Vol. 51 (2005), pp. 235–262.

- [28] Katz, M. and Shapiro, C. “Network Externalities, Competition, and Compatibility.” American Economic Review, Vol. 75 (1985), pp. 424–440.

- [29] —– and ——. “Technology Adoption in the Presence of Network Externalities.” Journal of Political Economy, Vol. 94 (1986), pp. 822–841.

- [30] Kind, H., Nilssen, T., and Sorgard, L. “Advertising on TV: Under- or Overprovision?.” Mimeo, Norwegian School of Economics, 2004.

- [31] Laffont, J.J., Rey, P., and Tirole, J. “Network Competition: I. Overview and Nondiscriminatory Pricing.” Rand Journal of Economics, Vol. 29 (1998a), pp. 1–37.

- [32] —–, —–, and —–. “Network Competition: II. Price Discrimination.” Rand Journal of Economics, Vol. 29 (1998b), pp. 38–56.

- [33] Laffont, J.J., Marcus, S., Rey, P., and Tirole, J. “Internet Interconnection and the Off-NetCost Pricing Principle.” Rand Journal of Economics, Vol. 34 (2003), pp. 370–390.

- [34] Myerson, R. and Satterthwaite, M. “Efficient Mechanisms for Bilateral Trading.” Journal of Economic Theory, Vol. 28 (1983), pp. 265–281.

- [35] Parker, G. and Van Alstyne, M. “Two-Sided Network Effects: A Theory of Information Product Design.” Management Science, Vol. 51 (2005), pp. 1494–1504.

- [36] —– and —–. “Mechanism Design to Promote Free Market and Open Source Software Innovation.” mimeo, Tulane University and University of Michigan Preliminary, 2004.

- [37] Reisinger, M. “Two-Sided Markets with Negative Externalities.” mimeo, 2004.

<!-- page 40 -->

- [38] Rochet, J.C. and Tirole, J. “Cooperation Among Competitors: Some Economics of Payment Card Associations.” Rand Journal of Economics, Vol. 33 (2002), pp. 1–22.

- [39] —– and —–. “Platform Competition in Two-Sided Markets.” Journal of the European Economic Association, Vol. 1 (2003), pp. 990–1029.

- [40] —– and —-. “Tying in Two-Sided Markets and the Honor-all-Cards Rule.” Mimeo, Toulouse University, 2004.

- [41] Rysman, Marc “An Empirical Analysis of Payment Card Usage.” mimeo, Boston University, 2004.

- [42] Schwartz, M. and Werden, G. “A Quality-Signaling Rationale for Aftermarket Tying.” Antitrust Law Journal, Vol. 64 (1996), ppp. 387–404.

- [43] Tirole, J. “Procurement and Renegotiation.” Journal of Political Economy, Vol. 94 (1986), pp. 235–259.

- [44] Williamson O. Markets and Hierarchies: Analysis of Antitrust Implications. New York: Free Press, 1975.

- [45] Wright, J. “Optimal Card Payment Systems.” European Economic Review, Vol. 47 (2003), pp. 587–612.

<!-- page 41 -->

<!-- Start of picture text -->
ROCHET / TIROLE<br>RJE<br>Figure 1 of 2<br>Platform Platform<br>fixed membership fixed membership usage usage<br>charge A B charge A S charge a B charge a S<br>B S B S<br>interaction<br>(with or without payment between<br>end-users)<br>Ex ante: Ex post:<br>membership externalities usage externalities<br>Figure 1<br><!-- End of picture text -->

<!-- page 42 -->

<!-- Start of picture text -->
S1 Platform 1<br>B<br>S2 Platform 2<br><!-- End of picture text -->

Figure 2: multi-homing
