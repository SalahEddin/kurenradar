# Contributing to Kurenradar

You can help without writing code. The most useful contribution is a link to an announcement that we missed.

| You want to | Do this |
|---|---|
| Report a change that isn't on the list | [Report a missing change](https://github.com/SalahEddin/kurenradar/issues/new?template=missing-change.yml) |
| Correct an entry | [Report a wrong entry](https://github.com/SalahEddin/kurenradar/issues/new?template=wrong-entry.yml), or open a pull request |
| Have another API followed | [Suggest an API](https://github.com/SalahEddin/kurenradar/issues/new?template=suggest-api.yml) |
| Fix the website or the tools | Open a pull request. For anything bigger than a fix, open an issue first, so that you don't do work we can't use |

Do you work for a company on the list? Corrections are very welcome. Please say that you work there.

## What belongs on the list

A change belongs here if it can break code that works today, and an official page says so.

| Yes | No |
|---|---|
| A call, field or version stops | A new feature |
| An address or a certificate changes | An outage that is over |
| Something becomes required, or gets a limit | A price change |
| The company calls something deprecated, even without a date | A rumour, or a forum post without an official source |
| The API belongs to a Dutch company or service, or Dutch webshops use it | An API that hardly anyone in the Netherlands uses |

We never accept changes that someone worked out from an app's traffic, and we don't publish how an unofficial API works: no addresses, keys or ways around a block.

## Add or change an entry

1. **Open the source yourself.** Read all of it, including the exceptions, and look for a later post that moves the date. A search result or a summary isn't a source.
2. **Edit `feed/changes.json`.** The README explains [every field](README.md#data-format). The order of the entries doesn't matter. This example is already on the list, so give yours its own `id`:

   ```json
   {
     "id": "trengo-old-api-keys",
     "api_id": "trengo",
     "api": "Trengo: API keys",
     "announced": null,
     "effective": "2027-02-01",
     "look_for": ["app.trengo.com/api/v2"],
     "stops": "API keys that don't start with trpat_ or trsa_ stop working after 31 January 2027. Calls then get 401.",
     "do": "Create a new personal or service account key under Settings > Integrations > Rest API.",
     "source": "https://developers.trengo.com/docs/rate-limiting",
     "source_note": "look_for is the address of the API, so it also finds code that already uses a new key."
   }
   ```

3. **Run the checks** below and open a pull request.

Leave these alone:

- `feed/apis.json` is made by the program that reads the sources. To add an API, [suggest it](https://github.com/SalahEddin/kurenradar/issues/new?template=suggest-api.yml).
- `feed/breaks.json` is for unofficial APIs, and needs the agreement of each project it names.
- `checked`, at the top of `changes.json`, is the day of our last check. We set it.

### Getting an entry right

These are the mistakes we correct most often:

- **The wrong date.** `effective` is the first day that code can fail. If something works "until 31 January", that is 1 February. If two parts of a change start on different days, make two entries.
- **Too much or too little.** Name every call that is affected, and no more than the source does. Mention exceptions, because they save other people work.
- **Advice that skips a step.** If someone also has to request access or create an account, say so.
- **Search text that finds everything.** `look_for` holds what is in the code, such as `/retailer/offers`. Words like `price` or `webhook` send people to code that has nothing to do with the change. When a field becomes required, use the address of the call: the code that needs the change doesn't have the field yet.

Write for a developer in a hurry: short sentences, no product names they don't need, and no opinion about the company.

## Run the checks

You need [uv](https://docs.astral.sh/uv/), which also installs the right Python for you. Run these from the root of the repository:

```bash
uv run python tools/check_changes.py
```

```bash
uv run python tools/update_readme.py
```

```bash
uv run --with awesomeversion --with pytest pytest -q tests
```

The second command fills the tables in the README, so include `README.md` in your pull request. GitHub runs the same checks.

To see the website with your change:

```bash
uv run python tools/build_site.py
```

```bash
uv run python -m http.server -d _site
```

Then open <http://localhost:8000>. The design is in `site/template.html`, one file without a framework.

## Pull requests

- One subject for each pull request. Several entries from the same announcement are one subject.
- Put the link to the source in the description, and quote the sentence that gives the date.
- Add a test if you change what a tool does.

[SalahEddin](https://github.com/SalahEddin) maintains the project and decides what gets merged. Every entry is compared with its source first, so a clear quote speeds things up. There is no fixed response time.

## Using AI

Most of this list is drafted with AI agents, and you may use them too. You are responsible for what you send in: open the source yourself and check every date, name and piece of advice against it. We close pull requests that nobody has checked.

## Conduct

Be polite and stick to the facts, also about the companies. The maintainer removes insults and personal data, and blocks people who keep going.

## License

By contributing, you agree that your work is published under the [MIT License](LICENSE).
