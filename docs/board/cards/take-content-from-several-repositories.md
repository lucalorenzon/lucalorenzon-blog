# Take the site's content from several repositories

- **Created:** 2026-10-31
- **Status:** In work

## Why

The site's content is written elsewhere: the curriculum in its own
repository, the articles in other repositories. For the first increment
the curriculum's site version is copied into this repository by hand,
because fetching it during the build would bring in permissions and
credentials (the curriculum's repository is private), too much for that
card.

As more sources arrive, copying by hand will not scale: each copy can
drift from its source, and nothing tells when it has.

Taken into work by the user on 2026-12-03, for the articles: while
they were written here, drafts sat uncommitted in the working copy
(the build turns every Markdown file of `content/` into a page, so a
draft cannot be committed there), and the working sessions mixed the
writing of the articles with the site's technical work. The user wants
the articles out of this repository, and its sessions back to the
site and its publication only.

## What is known

- **How the card changed.** Opened on 2026-10-31 by the user, while
  the card [put the curriculum on the home page](put-curriculum-on-home-page.md)
  was being worked on; in the plan's Later. Taken into work on
  2026-12-03, in place of the card
  [write an article on the style guide](write-an-article-on-the-style-guide.md),
  closed that day as cut. Translated into the current format of cards
  that day: its old list of questions is now "Questions to answer".
  Put back in the backlog by the user on 2026-12-04, to wait for the
  card [find the articles in the content folder](find-articles-in-content-folder.md)
  (see "Dependencies"); its acceptance tests and answers stay, to be
  reviewed when it is taken up again. Taken into work again by the
  user on 2026-12-04, once that card was done. Cut by the user on
  2026-12-04: the card keeps the way to the public repository, already
  done, and articles of their own for the unit tests, done first, so
  that the tests stop depending on the real articles before these leave
  this repository. The build that fetches the articles and their
  automatic publication went to two new cards (see "What it leaves");
  the answers given here stay here, and those cards refer to them.
- **The scope: the articles only** (agreed by the user on 2026-12-03).
  The curriculum, the information pages and the style guide's texts
  stay in this repository for now (see "What it leaves").
- **The build reads the articles from another repository** (chosen by
  the user on 2026-12-03, over keeping a copy of each published article
  here, copied by hand as the curriculum is).
- **Two repositories, one private and one public** (decided by the
  user on 2026-12-03). Only the drafts need to stay private; the
  published articles are public anyway, under CC BY 4.0. So:
  - `lucalorenzon-blog-content`, private, created on 2026-08-23 by the
    attempt dropped on 2026-10-26, is the workshop of the articles:
    drafts, research notes, the cards of the articles being written;
  - a new public repository, not created yet, holds the published
    articles only, and the build reads it without credentials.
- **Nobody commits to the public repository by hand, the owner
  included** (decided by the user on 2026-12-03): only a workflow of
  the private repository does. So the public repository's first
  content, its README and its licences too, comes through that
  workflow, and everything public has its source in the private
  repository: a folder there, for example `published/`, copied as it
  is by the workflow, apart from the drafts' folder, which it never
  touches.
- **The one secret this brings:** the private workflow needs a
  credential that can write to the public repository. First proposed by
  the agent: a deploy key with write access, kept as a secret of the
  private repository, with a ruleset on the public repository's main
  branch that lets only that key through. The project already uses
  rulesets for its version tags
  ([card](separate-build-from-deploy.md)). Replaced on 2026-12-03 by a
  GitHub App of the user's own (see "Questions to answer").
- **Publishing an article takes two steps:** the private workflow
  brings it to the public repository; then, here, the version of the
  articles the build reads is moved, and a version tag publishes it. So
  the site still never publishes what was not tested. Linking the two
  steps automatically may come later.

  **Changed by the user on 2026-12-03:** the build takes the latest
  state of the public repository, not a version fixed here (see
  "Questions to answer"). How a new article then reaches the site is
  a question again, and acceptance tests 6 and 9 are to be revised.
- **What the build assumes today, which the move breaks** (checked by the agent
  on 2026-12-03):
  - `ARTICLE_FILES` in `src/article_page.rs` lists the articles and
    compiles them into the program with `include_str!` from
    `content/articles/`; this still works with another repository if
    its files sit at a fixed path when the program is compiled. Reading
    them when the build runs is a card of its own
    ([card](find-articles-in-content-folder.md)).
  - `scripts/content-dates/content_dates.py` dates each page from the
    last commit of its Markdown file in this repository's history; the
    articles' dates must come from the other repository's history, and
    an article moved there restarts its history on the day of the move,
    which would change its date in the sitemap with no change of text.
  - The sitemap's unit test (`src/sitemap.rs`) requires every Markdown
    file under `content/` and `src/` to be the source of exactly one
    page, except `content/README.md` and `content/LICENSE-MIT-0`, a
    list written twice, there and in the dates step.
  - Several unit tests run on the real articles (`real_articles()`
    in `src/article_page.rs`, used by the home page's and the
    `robots.txt`'s tests too); once the articles leave this
    repository they need test articles of their own. Noted by the
    agent on 2026-12-04, while the card
    [find the articles in the content folder](find-articles-in-content-folder.md)
    was cut, which keeps reading the real ones from `content/articles/`.
  - The workflows check out this repository seven times, four in
    `build.yml` and three in `deploy.yml`; each one that builds or
    tests the site would need the articles too.
- **The first step, done on 2026-12-03:** the drafts and the research
  note moved to the private repository, whose README was rewritten
  (its commit `47e98d8`); here, nothing is left outside git.
- **The second step, done on 2026-12-03: the way to the public
  repository, with one article.**
  - The public repository `lucalorenzon/blog-published-content` was
    created empty by the agent, with no commit by hand.
  - The GitHub App `lucalorenzon-blog-publisher` was created by the
    user, with permission to write contents only, installed on the
    public repository only, without webhook; its private key is the
    secret `PUBLISHER_APP_PRIVATE_KEY` of the private repository, its
    client identifier the variable `PUBLISHER_APP_CLIENT_ID`.
  - Two rulesets on the public repository, one for every branch and
    one for every tag, refuse every creation, update, deletion and
    forced push except the App's. The agent chose every branch and
    every tag rather than the main branch only, so that nobody can
    open another branch by hand either.
  - In the private repository (its commit `9550d41`): the folder
    `published/` with the public README, the MIT-0 licence and the
    article After Save Event; `scripts/publish.sh`, which makes a clone
    of the public repository identical to `published/` and commits;
    its offline test `scripts/test_publish.sh`, run by the workflow
    before every publication; the workflow
    `.github/workflows/publish.yml`. Written by a sub-agent on Sonnet,
    reviewed by the agent.
  - The first run published `9f5ff8d` in the public repository: the
    user as author, the App's bot as committer, the message
    "Publish from lucalorenzon-blog-content@9550d41", the content
    identical to `published/`.
- **Where the acceptance tests stand after the second step**
  (checked by the agent on 2026-12-03):
  - test 1 holds for an added file, on the real repositories; a
    changed and a removed file are checked by the script's offline
    test only, and wait for the first real change of `published/`;
  - test 2 holds;
  - test 3 is not checked yet: it waits for the first push to the
    private repository that does not touch `published/`;
  - test 4 holds: a push by the user to the empty repository was
    refused (creations restricted), and after the first publication a
    push to `main` (updates restricted) and the creation of another
    branch were refused too;
  - test 5 holds: both rulesets, read back from GitHub, name the App
    as their only bypass.
- **The third step, done on 2026-12-05: the unit tests' own
  articles.** A test module, `src/test_articles.rs`, composes
  fictitious articles in memory from the predefined components and
  reads them through the same loading path as a real one. The two
  groups of tests on the real articles became one, on a test article
  with every component; the ten tests of the second group repeated
  those of the first. Written by a sub-agent on Sonnet, reviewed by the
  agent, who had the check of the code block made to look for the
  component, not only its text. Tests 13 to 18 hold, checked by the
  agent: the site built is identical, byte for byte, to the one built
  before, and every check of the pipeline passes. Accepted by the user:
  the sitemap's test `every_source_is_a_file_that_exists` no longer
  looks at the articles' sources, which test articles do not have; a
  real article's file exists by construction, since the build finds it
  by reading the folder.
- **Test 3 holds** (checked by the agent on 2026-12-05, on the user's
  remark that such a push had already happened). The user's push of
  2026-12-04 to the private repository's main branch, from `9550d41`
  to `cf11b4c`, touched only `research/` and the private board, not
  `published/`. It started no run of the workflow `publish`, whose
  only run is still the one of 2026-12-03 for `9550d41`, and the
  public repository's last commit is still `9f5ff8d`. Test 1 still
  waits for a changed and a removed file in `published/`.

## Questions to answer

The ones known when the card was written, with those that came up
when it was taken into work; there may be more.

- **How the build gets each source:** download, git submodule, a
  package, a release file? Which of them work with a private
  repository, and with which credentials?

  **Answered in part by the user on 2026-12-03.** For the articles,
  the source is a public repository, so no credentials. A git
  submodule or a reference written in a file, read by the build,
  is still to be chosen.

  **Answered by the user on 2026-12-03.** Neither: a step of the
  build fetches the articles, locally and in the pipeline, and builds
  their pages and the sitemap from them; the articles are not seen in
  this repository's working copy. The site should not depend on which
  articles it shows.
- **Whether the build takes a version fixed here or the latest state
  of the public repository.** Came up on 2026-12-03: "fetch the changes
  from the remote" could mean either. A fixed version is what
  acceptance tests 6 and 9 say, and keeps two builds of the same
  commit identical; the latest state makes the site independent of
  its articles, but a rebuild at deploy time could publish an article
  no test saw.

  **Answered by the user on 2026-12-03.** The latest state: the public
  repository is the source of the published articles, and keeping a
  second control here makes no sense.
- **Where the technical checks of an article run.** Came up on
  2026-12-04: the user said every check on the content happens before
  an article reaches the public repository. The agent checked the
  private workflow: it tests its own publication script only and copies
  `published/` as it is. The editorial review is the author's, in the
  private repository; the rules that make an article fit the site
  (front matter fields, no HTML in the Markdown, the heading's length,
  the browser, axe and Lighthouse checks of its page) live only here.

  **Answered by the user on 2026-12-04.** In both places. Here,
  because to the site an article is an external source, which must
  meet the site's domain rules to be accepted. And in the private
  repository, when an article passes from draft to published, for the
  earliest feedback. The rules stay written once, here: the private
  side uses this site's checks, not a copy of them, since a copy would
  drift.
- **How complete the early check in the private repository is.** The
  article's rules are checked in seconds without building anything;
  the checks of its page need the whole site built (Rust, Tailwind, the
  browser), in minutes.

  **Answered by the user on 2026-12-04.** The fast check of the
  article's rules only. The checks of the page run here.
- **How a new article reaches the published site**, now that the build
  takes the latest state and no version is moved here. Came up on
  2026-12-04.

  **Answered by the user on 2026-12-04.** By itself, right after its
  publication in the public repository, with no act in this
  repository. Then, as read by the agent and confirmed by the user:
  the automatic publication builds the last released version of the
  site (its last tag `vX.Y.Z`) with the latest state of the articles,
  runs every test, and publishes exactly what it tested; it never
  builds from `main`, which may hold changes not released. The site
  online is described by its version together with the state of the
  articles, and a new version of the site takes the latest articles
  too. Versions keep describing the site's changes; the articles
  travel on their own.
- **What starts the automatic publication here** when the public
  repository changes, and with which credential, if any. Came up on
  2026-12-04.

  **Answered by the user on 2026-12-04.** A scheduled workflow of this
  repository looks at intervals whether the public repository changed,
  and publishes when it did: a delay of a few minutes is fine, and no
  credential is wanted. The other way known to the agent, a notice
  sent by the private workflow right after writing, needs a
  credential able to start workflows here, either the user's App
  installed on this repository too, with the same permission to write
  contents it has everywhere, or a second App with a narrower one;
  the exact permissions were not checked in GitHub's documentation.

  The risk this brings, accepted by the user on 2026-12-04 as for the
  daily workflow (`.github/workflows/daily.yml`): GitHub disables
  scheduled workflows in a public repository after 60 days without
  activity in it, and with the articles written elsewhere this
  repository may stay untouched that long; the articles would then
  stop going online until the workflow is enabled again by hand, in
  the Actions tab. GitHub also delays or skips scheduled runs when it
  is busy, which the few minutes accepted cover.
- **Whether the list of articles written in the code** (`ARTICLE_FILES`
  in `src/article_page.rs`) leaves within this card, since while it
  stays, every new article needs a change of code here: the card
  [find the articles in the content folder](find-articles-in-content-folder.md)
  holds that work today. Came up on 2026-12-03.

  **Answered by the user on 2026-12-04.** Not within this card: in
  that card, done first (see "Dependencies") and closed on 2026-12-04.
- **What the unit tests' own articles replace.** Came up on 2026-12-04,
  when the agent read the tests on the real articles: some use them as
  material for the tests of the pages (the article page's tags and
  canonical link, the home page's order, the sitemap, `robots.txt`);
  three check that the real articles follow the site's rules
  (`every_real_article_builds`,
  `the_body_of_every_real_article_has_no_raw_html_and_no_front_matter`,
  `the_real_articles_folder_has_articles`), which test articles would
  make useless. A wrong front matter already stops the build, while
  HTML in the Markdown is checked only by those unit tests.

  **Answered by the user on 2026-12-04.** The test articles replace the
  real ones in the first kind of tests only. The checks on the content
  go into the build, with the card
  [check the pages' text in the build](check-page-bodies-in-the-build.md),
  which comes before the articles leave this repository; until then
  they keep running on the real articles. The test on the folder leaves
  with the articles, since a missing or empty folder already stops the
  build ([card](find-articles-in-content-folder.md)).
- **Where the unit tests' own articles live.** Came up on 2026-12-04:
  as Markdown files under `content/` or `src/` they would break the
  sitemap's unit test, which wants every such file to be the source of
  one page, and the dates step, which reads them all.

  **Answered by the user on 2026-12-04.** In memory, in the tests'
  code. They are fictitious articles composed from predefined
  components mixed together (headings, a table, a code block, a link to
  another article, the closing licence note), and the tests check that
  each behaves as expected. The real articles cover today some of this
  composition by chance, through what their text happens to hold; the
  test articles make it explicit, and the two nearly identical groups
  of tests, one for each real article, become one.
- **Who cleans a source of personal data before it is published:** the
  source repository, or this build?
- **How the site tells which version of each source it shows.**

  **Answered by the user on 2026-12-04.** In the notes of the current
  version's GitHub Release, readable by the user too: the scheduled
  workflow needs to know which commit of `blog-published-content` is
  online, to tell whether there is something new. Only the current
  state is kept: each automatic publication updates the current
  version's Release, its notes naming the articles' commit and its zip
  replaced by the site now online; the earlier zip is lost. Chosen
  over a Release for each publication, which would keep the history
  but needs a tag of a form other than `vX.Y.Z`, since those start the
  deploy and are protected.
- **What the scheduled workflow does after a failed publication**, for
  example an article that fails the checks of its page: without a
  record that the state was tried, it would try and fail again at
  every run, every few minutes, until the article is corrected. Came
  up on 2026-12-04.

  **Answered by the user on 2026-12-04.** What matters is that nothing
  is published after a failure, so the version online survives; the
  user learns of the failure from GitHub's email, as today. Since, as
  far as the agent knows, GitHub sends one email for each failed run,
  the workflow stops trying after the third failure on the same state
  of `blog-published-content`. A new commit there, the corrected
  article, starts the count again, as does a new version of the site,
  which takes the latest articles anyway. After three failures with a
  passing cause, such as the network or Tailwind's download, the user
  starts the workflow again by hand from the Actions tab; so a run
  started by hand tries even after three failures.
- **Where the count of failed attempts is kept.** Came up on
  2026-12-04, from the answer above: the current version's Release
  records only what is online, while the count needs what was tried.

  **Answered by the user on 2026-12-04.** Only the workflow needs to
  know it. Of the two ways proposed by the agent, the user chose the
  first: each attempt uploads an artifact named after the site's
  version and the commit of `blog-published-content` it tries, and the
  workflow counts the artifacts with that name through GitHub's
  programming interface. The Release keeps meaning only what is online
  and is not rewritten by a failure, and a new version starts the count
  again because the name changes. The other way was a hidden counter
  in the Release's notes, like the markers of the version check's
  issues.

  Checked by the agent on 2026-12-04: the interface's `name` filter
  matches the whole name only (tried on this repository's artifacts:
  `site` finds one, `sit` none), with the read access the workflow has.
  An artifact is kept from 1 to 90 days, 90 by default; the attempts'
  artifacts keep 90, since a shorter time would start the count again
  by itself when they expire, while the user restarts by hand.
- **How the home page's date of last change is found, for the
  sitemap.** Noted here by the user on 2026-11-06.

  **Moved by the user on 2026-11-07** to a card of its own,
  [give the home page a date in the sitemap](date-the-home-page-in-the-sitemap.md).
- **What the public repository is called.**

  **Answered by the user on 2026-12-03.**
  `lucalorenzon/blog-published-content`, created empty that day.
- **When the private workflow runs:** at every push to its main branch
  that touches the published folder, or only when the author starts it.

  **Answered by the user on 2026-12-03.** At every push to the main
  branch that touches `published/`: the commit is the act of
  publishing to the public repository; the site still shows it only
  after a version of its own.
- **Whether a deploy key can be the only bypass** of the public
  repository's ruleset, so that the owner is blocked too.

  **Checked by the agent on 2026-12-03,** in GitHub's documentation of
  the rulesets' programming interface: a ruleset accepts deploy keys
  as a bypass, but all the repository's deploy keys together, not one
  named key; and the owner, blocked by the rule, can still change or
  switch off the rule itself, which no setting prevents.
- **Whether the credential can rotate by itself.** Came up on
  2026-12-03, asked by the user. GitHub gives a workflow no token for
  another repository. Two ways were known to the agent: a GitHub App
  of the user's own, whose workflow asks at each run for a token that
  lasts one hour, with the App's private key as the only stored secret;
  or Octo STS, a service by Chainguard that exchanges the workflow's
  identity signed by GitHub for a token of one hour, with no stored
  secret, but with a third party's App allowed to write, and a first
  commit by hand for its policy file.

  **Answered by the user on 2026-12-03.** A GitHub App of the user's
  own, installed on the public repository only, with permission to
  write its contents; the ruleset names that App as its only bypass.
- **Who is the author of the commits in the public repository.** Came
  up on 2026-12-03: the workflow commits as the App, while the user is
  the only author of every commit, and the private commits' messages
  may speak of drafts.

  **Answered by the user on 2026-12-03.** The user is the author, the
  App the committer. The message, chosen by the agent, names only the
  private commit it comes from, by its short hash.
- **What dates the two articles already published keep** in the
  sitemap once they move.

  **Answered by the user on 2026-12-03.** The date of their first
  commit in `blog-published-content`, with no special case: the
  sitemap announces, once, a change their text did not have (on
  2026-12-03 both still have 2026-11-08, from this repository's
  history). Articles written from now on are born in the public
  repository and do not have the jump.
- **Whether the sitemap's date of an article comes from git or from
  its front matter.** Came up on 2026-12-03, asked by the user. The
  front matter's `date` is the day the article first came out, which
  the reader sees; the sitemap wants the day of the last significant
  change, which the [sitemap's card](add-sitemap.md) chose to compute
  from git, so that nobody has to remember to update it. A front
  matter would need a second date, kept by hand at each significant
  correction.

  **Answered by the user on 2026-12-03.** From git, the history of
  `blog-published-content`, as acceptance test 8 says: the tool, not
  the author, tells when a change is significant.

## Dependencies

- The private repository `lucalorenzon-blog-content`, where the
  workflow that writes to the public repository lives.
- The card [find the articles in the content folder](find-articles-in-content-folder.md),
  done first (decided by the user on 2026-12-04): with the build taking
  the latest state of the public repository, the list of articles
  written in the code would keep a new article off the site until the
  code here changed.

## Acceptance tests

Agreed with the user on 2026-12-03, for the whole card. Revised with
the user on 2026-12-04, for the latest state of the articles and their
automatic publication: tests 6, 7 and 9 rewritten, tests 11 and 12
added. With the cut, the same day, tests 6 to 12 moved to the cards
that hold their work (see "What it leaves"), keeping their numbers.
Tests 13 to 18, on the unit tests' own articles, agreed with the user
on 2026-12-04.

The way to the public repository:

1. A push to the private repository's main branch that touches
   `published/` makes the main branch of `blog-published-content`
   identical to `published/`: files added, changed and removed.
2. In that public commit the user is the author, the App the
   committer, and the message names only the short hash of the private
   commit.
3. A push that does not touch `published/` starts no publication.
4. A push by hand of the user to the public repository's main branch
   is refused by GitHub.
5. The public repository's ruleset has the App as its only bypass.

The unit tests' own articles:

13. No unit test reads `content/articles/`, except the three that
    check the real articles' content (`every_real_article_builds`,
    `the_body_of_every_real_article_has_no_raw_html_and_no_front_matter`,
    `the_real_articles_folder_has_articles`), which leave with their
    own cards, and the sitemap's test that checks this repository's
    Markdown files
    (`every_markdown_file_in_content_and_src_is_the_source_of_exactly_one_entry`),
    which needs the real articles while they are in `content/articles/`
    and stops needing them when they leave, with the card
    [fetch the articles in the build](fetch-the-articles-in-the-build.md).
    Corrected by the agent on 2026-12-05, before development: the
    sitemap's test was missed when the test was agreed.
14. The test articles exist only in memory, in the tests' code: no
    file of theirs under `content/`, `src/` or elsewhere.
15. A test article is composed from predefined components (front
    matter, headings, a table, a code block, a link to another article,
    the closing licence note), and each test composes the one it needs.
16. What the tests checked on the real articles is still checked, on
    the test articles: the page's tags and canonical link, the text in
    `main` with its components, the closing note as a footer, the
    relative links, the home page's order, the sitemap's entries,
    `robots.txt`.
17. The site built is identical, byte for byte, to the one built
    before: no code of the site changes.
18. Every check of `build.yml` passes: formatting, clippy, unit tests,
    type check, browser tests.

## What it leaves

- **The curriculum, the information pages and the style guide's
  texts:** the card
  [take the other pages' text from their sources](take-the-other-pages-text-from-their-sources.md).
- **The build that fetches the articles** from `blog-published-content`,
  with acceptance tests 6, 7, 8 and 10: the card
  [fetch the articles in the build](fetch-the-articles-in-the-build.md).
- **The automatic publication of a new article,** with acceptance tests
  9, 11 and 12: the card
  [publish new articles by themselves](publish-new-articles-by-themselves.md).

## References

- [Put the curriculum on the home page](put-curriculum-on-home-page.md):
  where this card was opened.
- [Write an article on the style guide](write-an-article-on-the-style-guide.md):
  the card this one took the place of, closed as cut.
- [Find the articles in the content folder](find-articles-in-content-folder.md):
  reading the articles when the build runs, instead of a list in the
  code.
- [Give the home page a date in the sitemap](date-the-home-page-in-the-sitemap.md):
  the question moved out of this card.
- [Separate the build from the deploy, publish from a tag](separate-build-from-deploy.md): the
  rulesets on the version tags, and the rule that real articles would
  live in a separate repository.
- [Take the other pages' text from their sources](take-the-other-pages-text-from-their-sources.md):
  what the cut took out of this card.
- [Add a sitemap](add-sitemap.md): why the sitemap's dates come from
  git, and the step that gathers them.
- [Fetch the articles in the build](fetch-the-articles-in-the-build.md):
  what the cut of 2026-12-04 took out of this card, first.
- [Publish new articles by themselves](publish-new-articles-by-themselves.md):
  what the cut of 2026-12-04 took out of this card, after the build
  that fetches the articles.
- [Check the pages' text in the build](check-page-bodies-in-the-build.md):
  where the checks of the real articles' content go, before the
  articles leave this repository.
