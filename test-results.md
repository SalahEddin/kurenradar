# How well do coding agents handle API changes?

A small test from 31 December 2026, with Claude Sonnet agents. Nothing was run against a live API; the answers were compared with the official documentation. Projects aren't named.

## Writing new code

Each agent got six jobs for bol, PostNL and KNMI, with no hint that anything had changed.

| The agent could use | Matches what the docs say will work on 2 February 2027 | Time |
|---|---|---|
| Only its memory | 3 of 6 | 38 s |
| Context7, a documentation service | 3 of 6, and a 4th in doubt | 154 s |
| Web search (two runs) | 6 of 6, both times | 414 s and 389 s |
| A short list of the changes | 6 of 6 | 55 s |

## Checking existing code

| Project | Result |
|---|---|
| Four clients with a deadline coming up | Found all four |
| A client that had already been updated | False alarm with our first request, correct with the current one |
| A client that was half updated | Found the one call that was still wrong |
| A client for an API whose documentation needs a login | Reported as unconfirmed |

With the list of changes instead of web search, three checks took 4 minutes instead of 10. The answers were the same.

## How much notice you get

Of nine changes at bol and PostNL that could break working code, seven were announced between four weeks and a year ahead. Two came without notice.

## Limits

One model, one or two runs per setup, and a handful of projects. We picked APIs that had changed recently, and wrote the list knowing the answers.
