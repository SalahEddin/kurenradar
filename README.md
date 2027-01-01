# Kurenradar

[![Check the list](https://github.com/SalahEddin/kurenradar/actions/workflows/check.yml/badge.svg)](https://github.com/SalahEddin/kurenradar/actions/workflows/check.yml)
[![Website](https://github.com/SalahEddin/kurenradar/actions/workflows/website.yml/badge.svg)](https://salaheddin.github.io/kurenradar/)

**Upcoming and recent API changes at Dutch companies, with dates and sources.**

Webshops, bookkeeping links and apps stop working when a company such as bol, PostNL or KVK changes its API. Each company announces that in its own place. Kurenradar puts those announcements in one list: the date, what stops working, what to change and a link to the source. It also covers international platforms that Dutch webshops use, such as Shopify and Amazon.

**[Open the website](https://salaheddin.github.io/kurenradar/)** · [Use the data](#use-the-list) · [Report a change](https://github.com/SalahEddin/kurenradar/issues/new/choose) · [Contribute](CONTRIBUTING.md)

<!-- numbers -->
**35 changes in the next three months**, and 127 in all, at 29 of the 83 official APIs we follow. Last checked on 1 January 2027.
<!-- /numbers -->

## Next deadlines

<!-- coming-up -->
| Date | API | What stops |
|---|---|---|
| 1&nbsp;January&nbsp;2027 | [Loket: fiscal properties](https://salaheddin.github.io/kurenradar/#loket-fiscal-properties) | The older versions of the calls for fiscal properties become obsolete. |
| 1&nbsp;January&nbsp;2027 | [Mollie: payments, refunds, chargebacks, captures](https://salaheddin.github.io/kurenradar/#mollie-settlement-amount) | The field settlementAmount is removed from the answers of the Payments, Refunds, Chargebacks and Captures APIs. |
| 1&nbsp;January&nbsp;2027 | [Shopify: Admin API, custom apps](https://salaheddin.github.io/kurenradar/#shopify-abandoned-checkout-url) | The recovery link of an abandoned checkout needs approval for all four protected customer fields: name, email, phone and address. |
| 1&nbsp;January&nbsp;2027 | [Shopify: apps that run on the online store](https://salaheddin.github.io/kurenradar/#shopify-network-access) | Public apps, and custom apps on stores outside your organisation, must declare which servers they contact. |
| 1&nbsp;January&nbsp;2027 | [Shopify: custom apps on other organisations' stores](https://salaheddin.github.io/kurenradar/#shopify-custom-app-ip-allowlist) | Custom apps on stores outside your own organisation need an IP allowlist: new installs since 20 November 2026, existing ones from 1 January 2027. |
| 11&nbsp;January&nbsp;2027 | [KVK: all connections](https://salaheddin.github.io/kurenradar/#kvk-tls-ems) | Connections that use TLS 1.2 without Extended Master Secret are refused. |
| 13&nbsp;January&nbsp;2027 | [PostNL: labelling, shipment, confirming](https://salaheddin.github.io/kurenradar/#postnl-us-zonos) | Parcels to the US and Puerto Rico are refused without a valid Customs.ExternalAccountReference. |
| 15&nbsp;January&nbsp;2027 | [Amazon: login for the Selling Partner API](https://salaheddin.github.io/kurenradar/#amazon-token-tls) | Requests for a token over TLS 1.0 or 1.1 fail, so the whole Selling Partner API stops working for that app. |
| 15&nbsp;January&nbsp;2027 | [Digipoort: Machtigen & Mededelen](https://salaheddin.github.io/kurenradar/#digipoort-machtigen) | Authorisations, service messages, pre-filled returns (VIA), processing reports, vehicle tax invoice data and dividend tax messages from the Belastingdienst, and several messages from UWV, move to the new Digipoort. |
| 15&nbsp;January&nbsp;2027 | [Shopify: public apps](https://salaheddin.github.io/kurenradar/#shopify-public-app-ip-allowlist) | Public apps that don't enforce an IP allowlist lose API access on 15 January 2027 and are uninstalled from every store. |

**[See all 35 changes of the next three months](https://salaheddin.github.io/kurenradar/#changes)**
<!-- /coming-up -->

## Use the list

### Look something up

Search [the website](https://salaheddin.github.io/kurenradar/) by company, API or a piece of your own code, such as `/retailer/offers`.

### Read the data

Two JSON files, without a key or an account:

- [`changes.json`](https://salaheddin.github.io/kurenradar/feed/changes.json): every change
- [`apis.json`](https://salaheddin.github.io/kurenradar/feed/apis.json): the APIs we follow, with their documentation

For example, everything that changes in February 2027:

```bash
curl -s https://salaheddin.github.io/kurenradar/feed/changes.json |
  jq -r '.changes[] | select(.effective >= "2027-02" and .effective < "2027-03") | [.effective, .api] | @tsv'
```

### Check your own code

Give this request to your coding agent, from inside your project:

```text
Routine maintenance check for this repository. Use today's date.

Work out which external web APIs the current default branch calls. List only what will stop working in the next 90 days, or has already stopped, in the current code. If the current version already handles a change, leave it out. For each item give the date, file and function, replacement, and an official source. Put anything without an official source under "Unconfirmed". Start with "Action needed" or "No action needed". Under 200 words.
```

It goes faster if the agent also gets `changes.json`. Check the answer against the sources: in [our tests](test-results.md), an earlier version of this request raised a false alarm.

## Data format

One entry in `changes.json`:

| Field | Meaning |
|---|---|
| `id` | A fixed name. `https://salaheddin.github.io/kurenradar/#<id>` links to the entry |
| `api_id` | The API in `apis.json` |
| `api` | The name people know it by, and the part that changes |
| `announced` | The day the company first published the change, or `null` if it gives no date |
| `effective` | The first day that code can fail: a day, a month (`2027-01`), a year (`2027`), or `null` if there is no date |
| `look_for` | Text to search for in your code. Empty if code can't show whether you're affected |
| `stops` | What no longer works |
| `do` | What to change |
| `source` | The official page with the announcement |
| `more` | Optional: a second page |
| `source_note` | Optional: what in the entry comes from somewhere other than the source |

The project is new, so the format can still change.

## How reliable it is

- **Sources.** Every entry links to an official page. Anything that comes from elsewhere is in `source_note`.
- **How entries are made.** Software reads the sources and AI agents draft the entries. Each draft is compared with its source, and a person decides what gets published.
- **Mistakes happen.** Open the source before you change your code, and [tell us](https://github.com/SalahEddin/kurenradar/issues/new/choose) if something is wrong.
- **Gaps.** Some companies publish no changelog, so we can miss their changes. For Shopify, the list has only dated changes that affect every version; for the rest, read [its changelog](https://shopify.dev/changelog).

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

None of these companies takes part in this project. [SalahEddin](https://github.com/SalahEddin) maintains it.

## In this repository

| Path | Contents |
|---|---|
| [`feed/`](feed) | The lists. `breaks.json` is for a Home Assistant integration that isn't available yet, and is still empty |
| [`site/`](site), [`tools/`](tools), [`tests/`](tests) | The website, the programs that check and build everything, and their tests |
| [`bol/`](bol) | Every difference between versions 10 and 11 of bol's Offer API, and the script that found them |
| [`sunset-scan/`](sunset-scan) | Eleven changes in the format of [Sunset Scan](https://github.com/larcx-idea/sunset-scan), an open-source scanner made by others. Not yet checked with its validator |
| [`test-results.md`](test-results.md) | How well coding agents handled these changes |

## Contributing

Corrections and missing changes are welcome. A link to the company's announcement is enough; you don't need to write code. See [CONTRIBUTING.md](CONTRIBUTING.md). For a security problem, see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE). The fonts of the website have [their own license](site/fonts/LICENSE.txt). Kurenradar is not affiliated with any company on the list.
