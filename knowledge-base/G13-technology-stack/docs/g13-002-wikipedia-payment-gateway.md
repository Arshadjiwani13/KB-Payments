---
document_id: g13-002
title: Wikipedia — Payment gateway
group: G13
group_title: Payment Technology Stack
also_in:
- G04
- G15
source: Wikipedia
regulator: WIKI
jurisdiction: GLOBAL
doc_type: overview
tier: '0'
status: reference
licence: public
source_url: https://en.wikipedia.org/wiki/Payment_gateway
format: html
retrieved: '2026-12-10'
retrieval_status: OK
sha256: d5d23a7dd59d5548a776776cface4c2bd20ac23fd351f6bf11f3649451bbd2ba
converter: trafilatura/2.0
tags:
- g13
- global
- overview
- wiki
---

# Wikipedia — Payment gateway

> **Publisher:** Wikipedia · **Jurisdiction:** GLOBAL · **Type:** overview · **Tier:** 0 · **Status:** reference  
> **Source:** <https://en.wikipedia.org/wiki/Payment_gateway>  
> **Retrieved:** 2026-12-10  
> Gateway/PSP architecture overview — routing, acquirer connectivity, tokenisation touchpoints

---

# Payment gateway

A **payment gateway** is a [merchant service](https://en.wikipedia.org/wiki/Merchant_services) provided by an [e-commerce](https://en.wikipedia.org/wiki/E-commerce) [application service provider](https://en.wikipedia.org/wiki/Application_service_provider) that authorizes [credit card](https://en.wikipedia.org/wiki/Credit_card) or direct payment processing for [e-businesses](https://en.wikipedia.org/wiki/Ebusiness), [online retailers](https://en.wikipedia.org/wiki/E-tailer), [bricks and clicks](https://en.wikipedia.org/wiki/Bricks_and_clicks_business_model), or traditional [brick and mortar](https://en.wikipedia.org/wiki/Brick_and_mortar).<sup>[\[1\]](https://en.wikipedia.org/wiki/Payment_gateway#cite_note-1)</sup> The payment gateway may be provided by a bank to its customers, but can be provided by a specialised financial service provider as a separate service, such as a [payment service provider](https://en.wikipedia.org/wiki/Payment_service_provider).

A payment gateway facilitates a payment transaction by the transfer of information between a payment portal (such as a website, [mobile phone](https://en.wikipedia.org/wiki/Mobile_phone) or [interactive voice response](https://en.wikipedia.org/wiki/Interactive_voice_response) service) and the front end processor or [acquiring bank](https://en.wikipedia.org/wiki/Acquiring_bank).

Payment gateways are a service that helps merchants initiate e-commerce, in-app, and point of sale payments for a broad variety of payment methods. The gateway is not directly involved in the money flow; typically it is a web server to which a merchant's website or POS system is connected. A payment gateway often connects several acquiring banks and payment methods under one system.

## Typical transaction processes

\[
[edit](https://en.wikipedia.org/w/index.php?title=Payment_gateway&action=edit&section=1)\]

When a customer orders a product from a payment gateway-enabled merchant, the payment gateway performs a variety of tasks to process the transaction.[\[2\]](https://en.wikipedia.org/wiki/Payment_gateway#cite_note-2)<sup>\[*[failed verification](https://en.wikipedia.org/wiki/Wikipedia:Verifiability)*\]</sup>

1. The order is placed.
2. The payment gateway may allow transaction data to be sent directly from the customer's browser to the gateway, bypassing the merchant's systems, using redirect or iframe. This reduces the merchant's [PCI DSS](https://en.wikipedia.org/wiki/Payment_Card_Industry_Data_Security_Standard) compliance obligations without redirecting the customer away from the website.<sup>\[*[original research?](https://en.wikipedia.org/wiki/Wikipedia:No_original_research)*\]</sup>
3. The merchant forwards the transaction details to their payment gateway.
4. The payment gateway converts the message from XML to [ISO 8583](https://en.wikipedia.org/wiki/ISO_8583) or a variant message format (format understood by EFT Switches) and then forwards the transaction information to the [payment processor](https://en.wikipedia.org/wiki/Payment_processor) used by the merchant's [acquiring bank](https://en.wikipedia.org/wiki/Acquiring_bank).
5. The payment processor forwards the transaction information to the [card association](https://en.wikipedia.org/wiki/Card_association) (e.g. [Visa](https://en.wikipedia.org/wiki/Visa_Inc.), [Mastercard](https://en.wikipedia.org/wiki/Mastercard)), which may act as the [issuing bank](https://en.wikipedia.org/wiki/Issuing_bank) or route the transaction to the correct card issuing bank.
6. The issuing bank validates the request and sends a response back to the [payment processor](https://en.wikipedia.org/wiki/Payment_processor) with a response code to indicate whether the request was approved or denied, along with the reason why the transaction failed if applicable. Meanwhile, the credit card issuer holds an authorization associated with that merchant and consumer for the approved amount.
7. The payment processor forwards the response to the [payment](https://en.wikipedia.org/wiki/Payment) gateway, who forwards it to the website.
8. The entire process typically takes 2–3 seconds.<sup>[\[3\]](https://en.wikipedia.org/wiki/Payment_gateway#cite_note-3)</sup>
9. The merchant then fulfills the order and the above process can be repeated but this time to "clear" the authorization by consummating (e.g. fulfilling) the transaction. This results in the issuing bank "clearing" the "auth" (i.e. moves auth-hold to a debit) and prepares them to settle with the merchant acquiring bank.
10. The merchant submits all their approved authorizations, in a "batch" at the end of the day, to their [acquiring bank](https://en.wikipedia.org/wiki/Acquiring_bank) for settlement via its processor. This typically reduces or "clears" the corresponding "auth" if it has not been explicitly "cleared".
11. The acquiring bank makes the batch settlement request of the credit card issuer.
12. The credit card issuer makes a settlement payment to the acquiring bank (the next day in most cases).
13. The [acquiring bank](https://en.wikipedia.org/wiki/Acquiring_bank) subsequently deposits the total of the approved funds into the merchant's nominated account (the same day or next day). This could be an account with the acquiring bank if the merchant does their banking with the same bank, or an account with another bank.
14. The entire process from authorization to settlement to funding typically takes 2-3 days.

Many payment gateways also provide tools to automatically screen orders for fraud and calculate tax in real time prior to the authorization request being sent to the processor. Tools to detect fraud include [geolocation](https://en.wikipedia.org/wiki/Geolocation), velocity pattern analysis, [OFAC list](https://en.wikipedia.org/wiki/OFAC_list) lookups, 'deny-list' lookups, delivery address verification, computer finger printing technology, identity morphing detection, and basic [AVS](https://en.wikipedia.org/wiki/Address_Verification_System) checks.

## White label payment gateway

\[
[edit](https://en.wikipedia.org/w/index.php?title=Payment_gateway&action=edit&section=2)\]

Some payment gateways offer white label services, which allow [payment service providers](https://en.wikipedia.org/wiki/Payment_service_provider), e-commerce platforms, ISOs, resellers, or acquiring banks to fully brand the payment gateway’s technology as their own.<sup>[\[4\]](https://en.wikipedia.org/wiki/Payment_gateway#cite_note-4)</sup> This means [PSPs](https://en.wikipedia.org/wiki/Payment_service_provider) or other third parties can own the end-to-end user experience without bringing payments operations—and additional risk management and compliance responsibility—in house, although the party offering the white labelled solution to its customers might still be responsible for some regulatory requirements such as [Know your customer](https://en.wikipedia.org/wiki/Know_your_customer).[\[5\]](https://en.wikipedia.org/wiki/Payment_gateway#cite_note-5)

## See also

\[
[edit](https://en.wikipedia.org/w/index.php?title=Payment_gateway&action=edit&section=3)\]

## References

\[
[edit](https://en.wikipedia.org/w/index.php?title=Payment_gateway&action=edit&section=4)\]

1. [↑](https://en.wikipedia.org/wiki/Payment_gateway#cite_ref-1) ["eCommerce: Payment Gateways"](https://web.archive.org/web/20121118194457/http://www.digitalbusiness.gov.au/online-payments-and-donations-benefits-of-e-commerce/e-commerce-payment-gateways/). digitalbusiness.gov.au. Archived from [the original](http://www.digitalbusiness.gov.au/online-payments-and-donations-benefits-of-e-commerce/e-commerce-payment-gateways/) on 18 November 2012. Retrieved 20 November 2012.
2. [↑](https://en.wikipedia.org/wiki/Payment_gateway#cite_ref-2) Gulati, Ved Prakash. ["The Empowered Internet Payment Gateway"](https://web.archive.org/web/20130810155518/http://www.iceg.net/2007/books/2/10_342_2.pdf) (PDF). Computer Society of India. Archived from [the original](http://www.iceg.net/2007/books/2/10_342_2.pdf) (PDF) on 10 August 2013. Retrieved 22 May 2013.
3. [↑](https://en.wikipedia.org/wiki/Payment_gateway#cite_ref-3) ["eCommerce: Choosing your payment methods"](https://web.archive.org/web/20130123035833/http://www.digitalbusiness.gov.au/e-commerce/setting-up-an-online-store/online-payment-gateways/). digitalbusiness.gov.au. Archived from [the original](http://www.digitalbusiness.gov.au/e-commerce/setting-up-an-online-store/online-payment-gateways/) on 23 January 2013. Retrieved 19 November 2012.
4. [↑](https://en.wikipedia.org/wiki/Payment_gateway#cite_ref-4) Investopedia Staff (2008-05-21). ["White Label Product"](http://www.investopedia.com/terms/w/white-label-product.asp). *Investopedia*. Retrieved 2017-07-20.
5. [↑](https://en.wikipedia.org/wiki/Payment_gateway#cite_ref-5) ["Acquirer Services - White Label Payment Processing - MasterCard Payment Gateway Services"](http://www.mastercard.com/gateway/white_label/mpgs-acquirer-services.html). *www.mastercard.com*. Retrieved 2017-07-20.
