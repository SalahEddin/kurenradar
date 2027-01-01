# Kurenradar

**Which API changes are about to break your integration?** This is a dated list of announced changes to the APIs of Dutch companies and services, and to others that Dutch webshops use. Every change has a source. There is also a request you can give your coding agent to check your own code.

**[Open the website](https://salaheddin.github.io/kurenradar/)** to search and filter the list.

An experiment, started in January 2027. Corrections are welcome: open an issue with a link to the source.

<!-- numbers -->
**127 changes at 29 of the 83 official APIs we follow.** Last checked on 1 January 2027.
<!-- /numbers -->

## Coming up

The next three months:

<!-- coming-up -->
| Date | API | What stops | What to do |
|---|---|---|---|
| 1 January 2027 | Loket: fiscal properties | The older versions of the calls for fiscal properties become obsolete. In the new one, thirtyPercentFacility and deviatingPercentageThirtyPercentFacility have endpoints of their own. ([source](https://developer.loket.nl/Changelog)) | Ask for version 2027-01-01 in the Accept header, and get the two fields for the 30% facility from their new endpoints. |
| 1 January 2027 | Mollie: payments, refunds, chargebacks, captures | The field settlementAmount is removed from the answers of the Payments, Refunds, Chargebacks and Captures APIs. ([source](https://docs.mollie.com/changelog/deprecate-settlementamount-on-payments-api-refunds-api-chargebacks-api-and-captu.md)) | Get settlement data from the Settlements API or the list of balance transactions. |
| 1 January 2027 | Shopify: Admin API, custom apps | The recovery link of an abandoned checkout needs approval for all four protected customer fields: name, email, phone and address. Without it, a GraphQL query with this field fails and also loses the other checkout data in it. REST and webhooks leave the field out without an error. ([source](https://shopify.dev/changelog/abandonedcheckouturl-now-requires-level-2-protected-customer-data-access)) | Take the field out of GraphQL queries, or request access to all four fields. That review can take weeks. |
| 1 January 2027 | Shopify: apps that run on the online store | Public apps, and custom apps on stores outside your organisation, must declare which servers they contact. Without it Shopify has refused deploys since 8 December 2026. From 1 January 2027 it blocks new installs, and one custom app without it blocks installs of all your apps outside your organisation. This covers theme app extension blocks, app embeds, script tags, app proxies, the write_themes scope and pixels with write_open_pixels. ([source](https://shopify.dev/changelog/network-access-declarations-are-now-required-for-apps-that-run-on-the-online-store)) | Add allowed_sources under network_access in shopify.app.toml, also if the list is empty, and deploy the app. |
| 1 January 2027 | Shopify: custom apps on other organisations' stores | Custom apps on stores outside your own organisation need an IP allowlist: new installs since 20 November 2026, existing ones from 1 January 2027. One app without it affects your ability to install any app on such stores. Not for apps used only within your own organisation or created by the merchant. ([source](https://shopify.dev/changelog/ip-allowlists-are-now-required-for-custom-apps-installed-outside-your-organization)) | Set the allowed IP addresses for each app in Shopify's Dev Dashboard. If they change, allow your hosting provider's networks (ASNs) and the countries it runs in. |
| 11 January 2027 | KVK: all connections | Connections that use TLS 1.2 without Extended Master Secret are refused. ([source](https://status.kvk.nl/info_notices/258012)) | Move to TLS 1.3, or turn on Extended Master Secret. |
| 13 January 2027 | PostNL: labelling, shipment, confirming | Parcels to the US and Puerto Rico are refused without a valid Customs.ExternalAccountReference. ([source](https://developer.postnl.nl/operational-status/changelog/)) | First register your products with Zonos (https://zonos.com/postnl): the IDs come from that account, which has to be verified. V2: send Customs.ExternalAccountReference (organisation ID), Customs.content.ExternalProductReference per item (catalog item ID), a 10-digit HSTariffNr, the sender's CompanyName and the receiver's Name. V4: the same under internationalShipmentData.customs (externalAccountReference, content.externalProductReference, content.hsTariffNumber), with the receiver's lastName. Items outside the new customs rules need no product reference. If your plugin can't send these, use MijnPostNL Zakelijk. |
| 15 January 2027 | Amazon: login for the Selling Partner API | Requests for a token over TLS 1.0 or 1.1 fail, so the whole Selling Partner API stops working for that app. ([source](https://developer-docs.amazon/sp-api/changelog/login-with-amazon-token-endpoint-requires-tls-12-or-later-starting-january-15-2027.md)) | Make sure your server uses TLS 1.2 or newer. |
| 15 January 2027 | Digipoort: Machtigen & Mededelen | Authorisations, service messages, pre-filled returns (VIA), processing reports, vehicle tax invoice data and dividend tax messages from the Belastingdienst, and several messages from UWV, move to the new Digipoort. From 15 to 17 January, calls for them give an error. After that, they work only for connections that have moved to the new Digipoort and its routing service. ([source](https://www.logius.nl/actueel/onderhoud-machtigen-mededelen-van-15-tot-en-met-17-januari-2027-door-migratie-naar-nieuwe)) | Finish the move before 15 January. Messages from that weekend arrive later; none are lost. |
| 15 January 2027 | Shopify: public apps | Public apps that don't enforce an IP allowlist have been out of the App Store since 20 November 2026. On 15 January 2027 they lose API access and are uninstalled from every store. ([source](https://shopify.dev/changelog/public-apps-without-an-ip-allowlist-will-be-uninstalled)) | In the Dev Dashboard, first add the addresses your app calls from, then turn on enforcement before 15 January. |
| 16 January 2027 | Shopify: all versioned APIs | Version 2026-01 is no longer served. Calls don't fail: Shopify answers with the oldest supported version, so fields may change. ([source](https://shopify.dev/docs/api/usage/versioning)) | Move to a supported version and test it. |
| 17 January 2027 | Moneybird: contacts, documents, invoices, estimates, time entries and tasks | The field events disappears from the answers for contacts, documents, estimates, sales invoices, external and recurring sales invoices, time entries and task lists. ([source](https://github.com/moneybird/openapi/blob/main/changelog/2026-11-17.md)) | Don't rely on events in these answers. Check whether the new call GET /{administration_id}/events gives you what you need. |
| 18 January 2027 | Shopify: all APIs, all versions | A higher ID no longer means a newer record. 18 January 2027 is the earliest date; some resources switch later. since_id and sorting by ID still work but are deprecated. In version 2027-04, IDs in REST answers and JSON webhooks become strings, and GraphQL lists are sorted by creation date unless you ask for something else. ([source](https://shopify.dev/changelog/shopify-ids-are-opaque-strings-and-will-no-longer-imply-order)) | Compare creation times, not IDs. Don't use the highest ID as a sync checkpoint. Store IDs as strings, and pass the sortKey you rely on. |
| 19 January 2027 | Shopify: REST Admin API fulfilment, all versions | Names, addresses, email and phone numbers disappear from fulfilment answers if the app isn't approved for that customer data. Fulfilment events lose the address and location. Rolls out over several weeks, without an error. ([source](https://shopify.dev/changelog/rest-admin-api-fulfillment-responses-will-require-protected-customer-data-access-for-customer-fields)) | Request protected customer data access if you need these fields. |
| 29 January 2027 | PDOK map services | Version 1 of the flood risk areas and all services with observed floods are removed. ([source](https://www.pdok.nl/-/pdok-vernieuwt-de-gebieden-met-natuurrisico-s)) | Use version 2 of overstromingen-risicogebied, and overstromingen-gevarengebied. |
| 31 January 2027 | Loket: reports, January deadline | The old addresses of six reports have to be replaced by 31 January, including attachments of earnings and company cars. Four of them had no new address yet on 1 January. ([source](https://developer.loket.nl/ReportEndpointReplacements)) | Use the new addresses in the table, and check it again for the missing ones. Only the address changes. |
| January 2027 | Exact Online: XML API | Eleven XML topics are deprecated from January 2027: stock positions, purchase orders, deliveries, accounts receivable, VAT codes, GL accounts, accounts payable, bill of materials, sales orders, invoices, payment conditions. ([source](https://support.exactonline.com/community/s/article/All-All-DNO-Content-breaking-changes-2707-bc-xmlswitchrestapi?language=en_GB)) | Move to the matching REST APIs. Exact names no day. See also exact-xml-phase-out. |
| 1 February 2027 | KNMI Data Platform: WMS | Fourteen old WMS datasets are removed. ([source](https://developer.dataplatform.knmi.nl/news)) | Use the new dataset names in KNMI's table. Datasets that aren't in the table don't change. If you use one that is, with WMS 1.3.0 and CRS:84, EPSG:3035 or EPSG:32661, also swap the order of the axes in BBOX. |
| 1 February 2027 | Shopify: REST Admin API gift cards, all versions | Creating a gift card with customer_id or recipient_id, or changing one with customer_id, returns 403 without the write_customers scope. ([source](https://shopify.dev/changelog/rest-admin-api-gift-card-customer-assignments-will-require-write_customers-starting-february-1-2027)) | Request write_customers and have merchants approve it, or leave those fields out, also in full updates. |
| 1 February 2027 | Shopify: orderCreate and POST /orders, all versions | Without the write_customers scope, orderCreate is refused if customer.toUpsert matches an existing customer, and POST /orders.json returns 403 if it sets any customer field other than id or email. No order is created. An existing customer's default address is also no longer replaced, without an error. ([source](https://shopify.dev/changelog/ordercreate-requires-write_customers-to-update-an-existing-customer-with-customer-toupsert)) | Request write_customers and have merchants approve it. Without it: in GraphQL, use customer.toAssociate for existing customers and toUpsert only for new ones. In REST, send only the customer's id or email. |
| 1 February 2027 | Trengo: API keys | API keys that don't start with trpat_ or trsa_ stop working after 31 January 2027. Calls then get 401. ([source](https://developers.trengo.com/docs/rate-limiting)) | Create a new personal or service account key under Settings > Integrations > Rest API. |
| 1 February 2027 | bol Retailer API: offers | Offer API v10 is removed: every /retailer/offers call sent with v10 headers. ([source](https://developers.bol.com/en/news/reminder-offers-api-v10-will-be-discontinued-on-february-1-2027/)) | Use v11 headers (application/vnd.retailer.v11+json) for offers only. PATCH /retailer/offers/{offer-id} replaces the PUT calls for offer, price and stock. GET /retailer/offers (paged) replaces the CSV export. GET /retailer/offers/{offer-id}/not-for-sale-reasons is the closest match for the unpublished report. Writes answer 201 or 204 directly, without a process status. |
| 3 February 2027 | PDOK map services | Version 1 of the groundwater use map service is removed. ([source](https://www.pdok.nl/-/nieuwe-url-voor-inspire-geharmoniseerde-bro-dataset-grondwatergebruiksysteem-)) | Use v2_0. The layer PF.ProductionSite is now called PF.WaterCollectionTreatmentAndSupply. The geometry is now MultiPoint instead of Point, and the identifiers changed. |
| 9 February 2027 | NDW: live traffic data | Four live traffic files in DATEX II version 2.3 and the shapefile with measuring points stop. ([source](https://opendata.ndw.nu/)) | Use the new DATEX II version 3 files. Both versions are available until then. |
| 10 February 2027 | Recruitee: Careers Site API | Calls without a token get 401, both for listing jobs and for sending applications. ([source](https://docs.recruitee.com/reference/authentication-1)) | Create a Careers API token for each company account, and send it with every call in the header X-Careers-Sites-Token. |
| 15 February 2027 | Moneybird: reports | Four reports end: debtors, creditors and the ageing report of each. ([source](https://github.com/moneybird/openapi/blob/main/changelog/2026-12-21.md)) | Find another way to get these figures before 15 February. |
| 1 March 2027 | Moneybird: contacts | The field bank_account ends when you create or change a contact. ([source](https://github.com/moneybird/openapi/blob/main/changelog/2026-12-04.md)) | Stop sending contact[bank_account]. |
| 1 March 2027 | Moneybird: ledger accounts | The field rgs_code ends when you create or change a ledger account. ([source](https://github.com/moneybird/openapi/blob/main/changelog/2026-12-16.md)) | Use the new field taxonomy_code. |
| 1 March 2027 | Shopify: script tags, all versions | Existing script tags stop loading on storefronts. ([source](https://shopify.dev/changelog/online-store-script-tags-deprecation)) | Replace them with an app embed block, which users of your app must switch on themselves. For analytics, use a web pixel, which needs no action from them. |
| 27 March 2027 | Amazon: orders | Six calls of Orders API v0 are removed: getOrders, getOrder, getOrderBuyerInfo, getOrderAddress, getOrderItems and getOrderItemsBuyerInfo. ([source](https://developer-docs.amazon/sp-api/docs/sp-api-deprecations.md)) | Move to the newer Orders API. |
| 31 March 2027 | Loket: payslips and year-end statements | The old addresses of payslips, wage sheets, run overviews and year-end statements have to be replaced by 31 March. ([source](https://developer.loket.nl/ReportEndpointReplacements)) | Use the new addresses in the table. Only the address changes. The payslip for one payroll run had no new address yet on 1 January. |
| March 2027 | Digipoort: FTP | The FTP connection moves in March 2027. After that, messages can't be sent through the current one. The new one has another account, password and address, and accepts only registered IP addresses. ([source](https://www.logius.nl/actueel/gebruikt-u-de-ftp-verbinding-van-digipoort-deel-uw-contactgegevens-met-logius)) | If Logius doesn't have your contact details yet, send them with your IP address and the public part of your certificate, never the private key. |
| March 2027 | Exact Online: login | Controls based on Internet Explorer are no longer supported. ([source](https://support.exactonline.com/community/s/article/All-All-DNO-Content-breaking-changes-breakingchanges)) | Use a modern browser control such as WebView2 for the login window. |
| 1 April 2027 | Shopify: public apps | Admin API calls from public apps with an offline token that doesn't expire return 403. From 1 January 2027 such apps are removed from the App Store and can't be newly installed. Custom apps made before 1 December 2026 may keep their tokens. ([source](https://shopify.dev/changelog/migrate-to-expiring-offline-access-tokens-before-january-2027)) | Request tokens with expiring=1, store and use the refresh token, and replace the tokens of existing installations. |
| 2027 | Exact Online: XML API | Since 1 November 2026, new app registrations can only use REST APIs. Existing ones keep XML access until it is gradually phased out in 2027. ([source](https://support.exactonline.com/community/s/article/All-All-DNO-Simulation-breaking-changes-2612-bc-restapis?language=en_GB)) | Start moving to the REST APIs. |
<!-- /coming-up -->

Changes that already happened, that come later or that have no date yet are in [feed/changes.json](feed/changes.json).

## What we follow

<!-- covered -->
- **Marketplaces:** Amazon, bol, Channable, ChannelEngine, Marktplaats
- **Webshops:** Adobe, CCV Shop, Lightspeed, Shopify, WooCommerce
- **Parcels:** Budbee (Instabee), DHL eCommerce NL, DPD Nederland, GLS Netherlands, MyParcel, nShift, PostNL, Sendcloud, Trunkrs
- **Stock and orders:** GoedGepickt, Monta, Picqer
- **Reviews:** WebwinkelKeur
- **Payments:** Adyen, Buckaroo, EPI and the Dutch Payments Association, Mollie, MultiSafepay, Pay.
- **Banks:** ABN AMRO, bunq, ING, Rabobank
- **Accounting:** AFAS, Basecone (Wolters Kluwer), e-Boekhouden.nl, Exact, Informer, Jortt, Moneybird, OpenPeppol, SnelStart, Visma, Visma Reeleezee, WeFact, Wolters Kluwer, Yuki
- **Payroll:** Loket.nl, Tellent, Visma Nmbrs
- **Customers and projects:** Gripp, Simplicate, Teamleader, Trengo
- **Government:** CBS, data.overheid.nl, developer.overheid.nl, DUO, KVK, Logius, Tweede Kamer
- **Addresses and maps:** Kadaster, PDOK (Kadaster), Postcode.nl, PostcodeAPI.nu
- **Transport:** NDW, Nederlandse Spoorwegen, OVapi, RDW, TomTom
- **Energy:** ENTSO-E, RVO, TenneT, Tibber
- **Weather:** Buienradar, KNMI
- **Messages and calls:** Bird (MessageBird), CM.com, KPN, Spryng
- **Hosting:** TransIP
- **Smart home:** Athom, HomeWizard
<!-- /covered -->

For Shopify, the list has the dated changes that affect every version; for the rest, read [its changelog](https://shopify.dev/changelog). Some companies publish no changelog, so we can miss their changes. Being on this list doesn't mean that a company takes part.

## Check your own code

Give this to your coding agent, from inside your project:

```text
Routine maintenance check for this repository. Today is {date}.

Work out which external web APIs the current default branch calls. List only what will stop working in the next 90 days, or has already stopped, in the current code. If the current version already handles a change, leave it out. For each item give the date, file and function, replacement, and an official source. Put anything without an official source under "Unconfirmed". Start with "Action needed" or "No action needed". Under 200 words.
```

It goes faster if you also give your agent `feed/changes.json`. Each entry there links to the vendor's own page; open that link before you act on a warning. Check the answer yourself: in [our tests](test-results.md) an earlier version raised a false alarm.

## What's here

- [feed/changes.json](feed/changes.json): every change, with its dates, source and what to do
- [feed/apis.json](feed/apis.json): the APIs we follow, with their documentation
- [sunset-scan/dutch-webshops.yaml](sunset-scan/dutch-webshops.yaml): 11 changes in the format of [Sunset Scan](https://github.com/larcx-idea/sunset-scan), an open-source scanner that isn't ours. Not yet checked with its validator
- [bol/offers-v10-to-v11.md](bol/offers-v10-to-v11.md): every difference between the two versions of bol's Offer API
- [bol/specdiff.py](bol/specdiff.py): the script that made that comparison
- [site/template.html](site/template.html): the design of the website. `python tools/build_site.py` fills it from the lists
- [test-results.md](test-results.md): how well coding agents handled these changes

Not affiliated with any company on this list. Always check the linked source before you change anything.
