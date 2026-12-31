# Kurenradar

**Which API changes are about to break your webshop integration?** This is a dated list of announced changes to APIs that Dutch webshops use, with a source for each one. There is also a request you can give your coding agent to check your own code.

An experiment, started in January 2027. Corrections are welcome: open an issue with a link to the source.

## Coming up

| Date | API | What stops | What to do |
|---|---|---|---|
| 1 January 2027 | Shopify | [Custom apps on other organisations' stores without an IP allowlist](https://shopify.dev/changelog/ip-allowlists-are-now-required-for-custom-apps-installed-outside-your-organization), and new installs of apps [that don't declare their servers](https://shopify.dev/changelog/network-access-declarations-are-now-required-for-apps-that-run-on-the-online-store) | Set both for each app |
| January 2027 | Exact Online | [Eleven XML API topics](https://support.exactonline.com/community/s/article/All-All-DNO-Content-breaking-changes-2707-bc-xmlswitchrestapi?language=en_GB), including invoices and sales orders. Exact gives no day, and says existing apps lose the rest of XML [during 2027](https://support.exactonline.com/community/s/article/All-All-DNO-Simulation-breaking-changes-2612-bc-restapis?language=en_GB) | Move to the REST APIs |
| 13 January 2027 | PostNL | [US and Puerto Rico parcels without a Zonos organisation ID](https://developer.postnl.nl/operational-status/changelog/) | Send the ID, or use MijnPostNL Zakelijk |
| 16 January 2027 | Shopify | [API version 2026-01](https://shopify.dev/docs/api/usage/versioning). Calls don't fail; Shopify answers with a newer version | Move to a supported version and test it |
| 18 January 2027 | Shopify | [Higher IDs no longer mean newer records](https://shopify.dev/changelog/shopify-ids-are-opaque-strings-and-will-no-longer-imply-order), in every version | Compare creation times |
| 1 February 2027 | Shopify | [Orders that change an existing customer](https://shopify.dev/changelog/ordercreate-requires-write_customers-to-update-an-existing-customer-with-customer-toupsert) without the `write_customers` scope | Request the scope, or send only the customer's ID or email |
| 1 February 2027 | bol | [Offer API v10](https://developers.bol.com/en/news/reminder-offers-api-v10-will-be-discontinued-on-february-1-2027/) | Move offers to v11: [what changes](bol/offers-v10-to-v11.md) |
| 1 March 2027 | Shopify | [Script tags](https://shopify.dev/changelog/online-store-script-tags-deprecation) stop loading | Use an app embed block or a web pixel |

The full list, including changes that already happened, is in [feed/changes.json](feed/changes.json). Last checked on 31 December 2026.

## Check your own code

Give this to your coding agent, from inside your project:

```text
Routine maintenance check for this repository. Today is {date}.

Work out which external web APIs the current default branch calls. List only what will stop working in the next 90 days, or has already stopped, in the current code. If the current version already handles a change, leave it out. For each item give the date, file and function, replacement, and an official source. Put anything without an official source under "Unconfirmed". Start with "Action needed" or "No action needed". Under 200 words.
```

It goes faster if you also give your agent `feed/changes.json`. Each entry there links to the vendor's own page; open that link before you act on a warning. Check the answer yourself: in [our tests](test-results.md) an earlier version raised a false alarm.

## What's here

- [feed/changes.json](feed/changes.json): 37 changes at bol, PostNL, Exact Online and Shopify. For Shopify it lists dated changes that affect every version; for the rest, read [its changelog](https://shopify.dev/changelog)
- [sunset-scan/dutch-webshops.yaml](sunset-scan/dutch-webshops.yaml): 11 changes in the format of [Sunset Scan](https://github.com/larcx-idea/sunset-scan), an open-source scanner that isn't ours. Not yet checked with its validator
- [bol/offers-v10-to-v11.md](bol/offers-v10-to-v11.md): every difference between the two versions of bol's Offer API
- [bol/specdiff.py](bol/specdiff.py): the script that made that comparison
- [test-results.md](test-results.md): how well coding agents handled these changes

Not affiliated with bol, PostNL, Exact or Shopify. Always check the linked source before you change anything.
