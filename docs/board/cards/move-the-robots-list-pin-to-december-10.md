# Move the robots list's pin to its commit of 2026-12-10

- **Created:** 2026-12-13
- **Status:** Closed
- **Closed:** 2026-12-13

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

## Recap

Done in the commit that closes this card, on 2026-12-13:

- `scripts/robots-list/ai-robots-txt/robots.json` is the list's file at
  commit `c38190b`, with the checksum written in the issue; its
  `LICENSE` did not change, so it stays as it was. `PINNED_COMMIT`,
  `PINNED_SHA256` and the date in the comment above them name the new
  commit.
- `scripts/robots-list/robots_list.py` has a new tuple,
  `BLOCKED_BY_CHOICE`, holding `FreeSerpAIBot`, with the rule in its
  comment and this card as the reason. `is_blocked` blocks a name in it
  whatever its function. The check for updates reports, under "Blocked
  by choice, no longer in the list", a robot of the tuple that left the
  list.
- Three unit tests in `test_robots_list.py`: a robot blocked by choice
  is blocked with an allowed function, the exceptions and the robots
  blocked by choice share no name, and a robot blocked by choice that
  left the list is reported.
- The Rust test that keeps `src/robots_txt.rs` from repeating the
  filter's rules, renamed `does_not_repeat_the_lists_rules`, covers the
  new tuple too, and now reads a tuple written on one line as well as
  one written on many, since the formatter writes a tuple of one name
  on one line.
- `README.md` says what the filter lets through and blocks, and that
  the check for updates reports a robot blocked by choice that left the
  list.
- Checked: the unit tests of the robots list (36) and of the version
  check (45) pass, as do the 442 Rust tests, formatting and clippy;
  `ruff` finds nothing; the build writes the site, the blocked list has
  126 names, and the built `robots.txt` blocks `FreeSerpAIBot` and
  `SunriseTranscriptionReach`. The browser tests were not run locally:
  the pipeline runs them on the next push.
- The commit message closes issue #52 when it reaches GitHub.

## Cautions

- `FreeSerpAIBot` is blocked by its name in the list. If its operator
  later publishes who it is, what its robot does and what its users may
  do with the text, the choice can be reviewed; nothing in the daily
  check will raise it.
- The version check counts the robots blocked by the filter, so a new
  robot that the list files under an allowed function, like
  `FreeSerpAIBot`, still shows up only as "New and allowed": the rule
  for search services offered to the agents of others has to be applied
  when reading the issue.

## References

- [move-the-robots-list-pin-to-december](move-the-robots-list-pin-to-december.md):
  the previous move of the pin, where the rule for search services sold
  to the agents of others was agreed.
- [add-robots-txt](add-robots-txt.md): the choice of which robots the
  site blocks, and how the list is filtered.
- [check-for-newer-versions-of-pinned-tools](check-for-newer-versions-of-pinned-tools.md):
  the daily check that opened the issue.
