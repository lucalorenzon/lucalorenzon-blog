# Move the robots list's pin to its commit of 2026-12-10

- **Created:** 2026-12-13
- **Status:** In work

## Why

The daily check for newer versions of the pinned tools opened
[issue #52](https://github.com/lucalorenzon/lucalorenzon-blog/issues/52):
the community list of AI robots, which the site's `robots.txt` is built
from, has a commit (`c38190b`, 2026-12-10) that would change the robots
the site blocks, 125 instead of 124. Left as it is, the site keeps an
older list and a new robot that collects text for training is not
blocked; closing the issue without updating would skip this change for
good.

## What is known

Checked by the agent on 2026-12-13:

- The file of the new commit has the checksum written in the issue
  (`e90642d0…`), and the list's licence did not change.
- From the pinned commit (`3843f69`, 2026-12-04) to the new one, robots
  are only added: none is removed, and none of the existing ones
  changes.
- Two robots are new:
  - `SunriseTranscriptionReach`, whose function is a description of its
    own, "AI data scraper for medical transcription", and whose
    description is "Scrapes data for AI training". The filter blocks
    it, since its function is not one it allows.
  - `FreeSerpAIBot`, whose function is "AI Search Crawlers", one the
    filter allows, so it passes. Its operator, how often it reads and
    whether it respects `robots.txt` are "Unclear at this time" in the
    list.

### What Sunrise Transcription is

Read on 2026-12-13 on `sunrisetranscription.com` (home, about, the page
of its scribe, privacy policy and terms, the last two dated
2026-07-14):

- A company of St. Petersburg, Florida, that sells medical transcription
  and an "AI Medical Scribe", which turns a doctor's dictation into
  clinical notes; it says the scribe is "trained on a vast amount of
  medical data".
- Its site names no robot, says nothing of collecting pages from the web
  and nothing of `robots.txt`.

### What FreeSerp is

Read on 2026-12-13 on `freeserp.ai` and `freeserp.ai/docs.php`; the
addresses `/bot`, `/privacy` and `/terms` do not exist:

- A free search engine for AI agents, with no key and no signup, with
  an index of its own crawl ("3.1B+ pages") and one of site profiles
  with summaries written by a language model. Anyone may use it.
- It names no operator, company or country, and publishes no terms of
  service and no privacy policy.
- It does not name its robot, publish its network addresses, or say
  whether it respects the `robots.txt` of the sites it reads.
- It says nothing on whether the pages it collects are used to train
  models, and sets no limit on what its users do with the results.
- A result carries its source address; the index of site profiles,
  on request, gives the full extracted text of a site's home page.

## Questions to answer

The ones known when the card was written; there may be more.

- **Does `FreeSerpAIBot` pass, as the filter lets it by its function?**
  On 2026-12-05 the user set a rule for search services sold to the
  agents of others: they pass only if they declare they do not train and
  give the text together with its source
  ([card](move-the-robots-list-pin-to-december.md)). FreeSerp is free,
  not sold, but it serves the agents of others in the same way; it
  declares nothing on training, can give full text, and names no
  operator. Blocking it would need a list of robots blocked by choice,
  which the filter does not have.

  **Answered by the user on 2026-12-13.** Blocked, by the rule of
  2026-12-05. The rule holds for search services offered to the agents
  of others, sold or free: what counts is that the text goes to other
  parties with no declaration against training. The filter gets a list
  of robots blocked by choice, beside its exceptions.

## Acceptance tests

Agreed with the user on 2026-12-13:

- `scripts/robots-list/ai-robots-txt/robots.json` is the file of commit
  `c38190b10c2f25ccdd6a2fff1002fdd420e0798d`, and `PINNED_COMMIT` and
  `PINNED_SHA256` in `scripts/robots-list/robots_list.py` name it.
- The filter has a list of robots blocked by choice, holding only
  `FreeSerpAIBot`; a robot in it is blocked whatever its function, and
  a unit test checks it.
- No robot is both an exception and blocked by choice, and a unit test
  checks it.
- The check for updates reports a robot blocked by choice that leaves
  the list, as it reports an exception that leaves it, and a unit test
  checks it.
- The Rust test that keeps `src/robots_txt.rs` from repeating the
  filter's rules also covers the new list.
- The built `robots.txt` blocks `SunriseTranscriptionReach` and
  `FreeSerpAIBot`, and the blocked list has 126 names.
- The unit tests of the robots list, of the version check and of Rust
  pass, and the build writes the site; `README.md` describes the robots
  blocked by choice beside the exceptions.

## References

- [move-the-robots-list-pin-to-december](move-the-robots-list-pin-to-december.md):
  the previous move of the pin, where the rule for search services sold
  to the agents of others was agreed.
- [add-robots-txt](add-robots-txt.md): the choice of which robots the
  site blocks, and how the list is filtered.
- [check-for-newer-versions-of-pinned-tools](check-for-newer-versions-of-pinned-tools.md):
  the daily check that opened the issue.
