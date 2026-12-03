# Write an article on the style guide

- **Created:** 2026-11-10
- **Status:** Closed
- **Closed:** 2026-12-03

## Why

The style guide says what: the colours, the fonts, how each component
behaves, with a short reason for each. It has no room for why and how
it came to be, which is what an article can tell: a personal site with
two articles that ends up with a style guide; the browser tests that
depended on the articles; Holt measured and rejected for its maturity;
the colours defined once in the build, which writes the stylesheet from
them; the contrasts computed and checked by the build. Told from its
reason, the article also keeps the style guide in proportion to the
size of the site.

## What is known

- **How the card changed.** Opened on 2026-11-10 by the user, while
  choosing where the colour values of the style guide are defined, in
  the card on the design system
  ([card](build-a-design-system.md)); in Next, after the style guide's
  colour page is live. Changed on 2026-11-12 by the user: written once
  the whole style guide is complete, and published with it as the
  site's third article, the way the readers reach the style guide.
  Taken into work by the user on 2026-11-22, in place of the menu
  ([card](add-site-menu.md)).
- **Not while the style guide is built:** in the session that opened
  this card, the catalogue went from Holt to a style guide of our own;
  an article written alongside would be rewritten at every turn. It is
  written once the style guide is complete (colours, code block, table,
  typography, breakpoints), and published in the same version.
  Corrected on 2026-11-22: the breakpoints' page was superseded by the
  page frame's
  ([card](try-a-breakpoint-declaration-on-the-text-column.md)), and the
  style guide was published in version 0.12.0 on 2026-11-22, by the
  user's choice to publish at once, before this article. So the
  article comes in a later version than the style guide.
- **The way in:** the style guide has no link from the rest of the site
  until the menu exists ([card](add-site-menu.md)); the article, listed
  on the home page, leads the readers into it. Its pages are in the
  build's sitemap since 2026-11-10, but the published site carries
  them only since version 0.12.0, on 2026-11-22, since the version
  before, 0.11.0, came out on 2026-11-07; so until that day no search
  engine could reach them. Corrected by the user on 2026-11-22: the
  agent had written that search engines already reached them.
- **The material is already recorded:** the card on the design system
  and the session minutes keep the decisions and their reasons, and are
  the article's outline.
- **The tone:** it starts from the problem, the tests tied to the
  content, not from the style guide itself.
- **What the style guide holds today** (checked by the agent on
  2026-11-22): an index and six pages, the colours, the code block, the
  tables, the elements of the text, the fonts and the page frame, which
  shows the text column too.
- **How an article enters the site** (checked by the agent on
  2026-11-22): a Markdown file in `content/articles/` with its title,
  description and date in a YAML front matter, and its name added to
  the list of article files in the code; finding the articles in the
  folder instead is a card of its own
  ([card](find-articles-in-content-folder.md)).

- **The outline**, drafted by the agent from this card's references,
  ADR-004 and the session minutes of 2026-11-10 to 2026-11-22, and
  agreed by the user on 2026-11-22 as the base the author writes from.
  The working title is a proposal only.
  - *Working title:* a style guide for a site with two articles.
  - *1. The problem: tests tied to the content.* The site is tested in
    a real browser; the tests grew page by page, 913 on 2026-11-08,
    about 200 per article. Two articles became test pages, so an
    editorial change could stop the build. ADR-004 split the tests
    into classes and a net written once (913 became 227), but the
    components were still checked on the articles.
  - *2. The idea: components apart from pages.* Each component tested
    once, on cases written for it; the pages left to the net. "Design
    system" for the work behind it, "style guide" for the readers, a
    name in proportion to the site.
  - *3. The tool: one of our own.* Holt rejected for its maturity,
    Storybook because it does not know Leptos; a style guide built
    with Leptos in the site's build, rendered by the same code and
    stylesheet as the real pages.
  - *4. Published, not hidden.* For the readers, in the sitemap,
    checked like every page, published only when complete; the extreme
    cases say what they put to the test.
  - *5. The pages and their stories*, two or three told rather than
    all listed: the colours, defined once, their contrast computed and
    checked by the build; the code block, its wrap toggle and the
    code font Chromium on Linux drew narrower than assumed, guarded by
    cases at the limit; the table turning into a record viewer; the
    fonts in three roles read from a configuration file; the
    breakpoints' page that does not exist, after the spike, with the
    text growing from 18 to 20 pixels between 320 and 1366, intrinsic
    web design (Jen Simmons) and fluid typography; the page frame,
    whose text lives beside its code (ADR-005).
  - *6. What changed.* Since 2026-11-16 no browser test uses an
    article as a test page; a change of style is made in one place.
  - *7. Closing.* An invitation into the style guide, with its link,
    and what comes next without dates (the menu, the measures from the
    configured fonts).
  - *Left out on purpose, the author's call:* whether to tell that the
    site is built with an AI agent.

- **The Italian text is kept** (decided by the user on 2026-11-22):
  the site is to be offered in Italian too
  ([ADR-007](../../adr/ADR-007-the-site-in-two-languages-behind-a-switch.md)),
  so the author's Italian file stays in the repository for the Italian
  version, published only when the structure for two languages is
  switched on ([card](set-up-the-site-in-two-languages.md)). This
  article still comes out in English first, as planned.
- **A second article takes part of the material** (said by the user
  on 2026-11-23): the author is writing another article as well, to
  keep this one leaner.

- **The angle** (chosen by the user on 2026-11-28): the core of the
  article is how the author keeps control of the agent, and the story
  of the browser tests is the proof. So the article does tell that the
  site is built with an AI agent, the point the outline left to the
  author. The outline of 2026-11-22 stays the base: it plans the
  material and an order, it is not the article's thesis (said by the
  user, when the agent proposed to record a change of thesis).
  Revised by the user on 2026-12-02: see "The article rethought for
  the site's readers" below.
- **A structure in the parts of classical rhetoric**, worked out with
  the agent on 2026-11-28 at the user's request, as a guide for the
  author's rewriting; left with the angle on 2026-12-02:
  - *opening:* a style guide for a blog looks excessive; the prompt
    that would have given a blog in minutes, and nothing learned;
  - *thesis:* an agent writes code in your name, a lot of it, so
    deterministic constraints are needed to keep the result within
    acceptable limits; the style guide is one of them, necessary but
    not sufficient;
  - *narration:* the growth of the tests, date by date, with the
    author's comments; the author saw it and chose to act at the last
    responsible moment, while some approvals were given without seeing
    every implication, or to understand by seeing. Corrected by the
    user on 2026-11-29: not the last responsible moment, see "Why the
    tests waited" below;
  - *proof:* the style guide as a constraint: each component in one
    place with all its cases, the colours whose contrast the build
    checks, the tests from 913 to 227, no article used as a test page;
  - *answers to objections:* why not let the agent do everything, why
    not Storybook or Holt, "I am not a designer";
  - *closing:* knowing the limits of what is there now, and the link.
- **Time and effort were the limit** (said by the user on
  2026-11-28): without the agent the tests would not have multiplied,
  because the author, who writes them by hand, pays for each one in
  time and attention. The agent removes that cost, so explicit
  constraints have to take its place. The author is writing this
  part.
- **The meanings of "procedi"** ("go ahead"), the word the author uses
  to approve an agent's step: the author classifies them in four levels
  of agreement, from full agreement to "go ahead so that I see and
  understand". The agent offered to classify the approvals of the
  period from the transcripts; the user declined on 2026-11-29,
  because the degree of agreement is not in the records. In the draft
  of 2026-11-29 they are five levels; the second, as the user made
  clear the same day, is going ahead while aware that something is
  going wrong, to give priority to the work in progress: on 3 and 4
  November the author knew the tests were going off the rails, while
  the missing rule for them was something not yet thought of. What can be
  counted: 85 of the user's messages between 2026-10-29 and 2026-11-08
  contain the word, from 3 on 2026-10-29 to 17 on 2026-11-05 (the
  transcripts of 2026-10-26 to 2026-10-28 are not on disk).
- **Facts of the tests' story, checked by the agent on 2026-11-28 and
  2026-11-29:**
  - On 2026-10-29 the header's test ran at twelve widths: ten real
    screens (320 to 1920 pixels) plus 767 and 1279, just below the
    two breakpoints, 768 and 1280, which are already among the
    screens; with the home page's test, 13 tests
    ([card](adapt-header-to-screen-width.md)). The breakpoints came
    out of trials on those screens in a playground page, before the
    tests; they took the names `md` and `xl` with ADR-001, and moved
    to `config/breakpoints.txt` only on 2026-11-18.
  - ADR-004 kept the header's twelve widths: the layout depends on
    the width. What it removed is the repetition at every width of
    checks that do not depend on it, such as line height or the
    keyboard
    ([ADR-004](../../adr/ADR-004-test-components-once-and-pages-with-a-net.md),
    [card](check-at-every-width-only-what-depends-on-it.md)).
  - In the pipeline (Italian time): 149 tests on 2026-11-03, 18.6 s of
    Playwright in a 54 s job; 220 first at the push of 2026-11-05
    02:18, 40.7 s in 70 s; 502 on the evening of 2026-11-05 and 722
    just after midnight, 1.3 min in 107 to 108 s; 913 first on 2026-11-07 22:28, 2.1 to 2.6 min in
    163 to 189 s; 315 on 2026-11-08 after ADR-004; 227 on 2026-11-09,
    59.4 s in 92 s. The 440 of the agent's chronology never ran in
    the pipeline. The build job took 23 to 45 s throughout, so the
    browser tests were the longest job.
  - **The first mistake**, as the author tells it in the draft of
    2026-11-29: from 2026-11-02, the tests of line height and
    paragraph gap were repeated at every screen width, on tests
    already redundant, and the author did not notice.
- **Why the tests waited** (said by the user on 2026-11-29 and
  2026-11-30): the author first spoke of the last responsible moment,
  then rejected it, agreeing with James Coplien's criticism of it.
  The facts, as the author puts them: there were mistakes of
  judgement, so part of the growth of the tests is the author's; the
  author saw the tests going off the rails and did not raise it at
  once, on purpose, because opening the subject of tests and code
  structure while working on layout and readability would have
  spoiled the context, the agent's and the author's own; the
  decision came right after, perhaps a little late, by a mistake of
  judgement and not by a deferral for strategic reasons. What the
  author did not see is that a guideline for the browser tests was
  missing: the skills on tests seemed enough, and that they were not
  could be found out only afterwards.
- **Coplien's source.** The user brought a page by Ian Vellosa
  (vellosa.com, 2025-05-22), read by the agent on 2026-11-29. It
  quotes none of Coplien's words on the last responsible moment; it
  says the term came from the Toyota Production System through Mary
  and Tom Poppendieck into Lean, Extreme Programming and Agile,
  losing its meaning on the way, and that Coplien reads the
  thirteenth Toyota principle ("Make decisions slowly by consensus,
  thoroughly considering all options; implement decisions rapidly")
  in his talk at GOTO 2017, "The Dehumanisation of Agile and Objects"
  (https://www.youtube.com/watch?v=ZrBQmIDdls4&t=1814s, from 30:14).
  The talk is the source to cite, not the page; the agent could not
  watch it. Neither the page nor the principle separates a deferral
  to keep options open from a delay to protect the work in progress:
  that distinction is the author's own.
- **Who tests the code** (asked by the user on 2026-11-30 and
  2026-12-01): old sources on testing done by a team other than the
  developers, how the practice moved to test-driven development, and
  what James Coplien said on tests, gathered by the agent with their
  sources and how far each was checked, in a research note, for the
  part of the article on the debate. Written in this repository as
  `docs/research/who-tests-the-code.md`, it moved on 2026-12-03 to the
  private repository of the articles, `lucalorenzon-blog-content`, as
  `research/who-tests-the-code.md` (see "Recap").
- **Facts of the draft checked by the agent on 2026-11-30**, from the
  history of the repository and of the author's rules:
  - The page heading's limit is 50 graphemes
    (`config/heading-max-graphemes.txt`).
  - The card on the design system was opened on 2026-11-08 at 18:38,
    seven minutes before ADR-004 ([card](build-a-design-system.md)).
  - The skill on tests in use then (its version of 2026-08-28, in the
    repository of the author's rules) said what tests are for, living
    documentation and a guard against regressions, to check the state
    rather than internal calls, and to go from unit tests to
    integration and then to the browser. It said nothing about browser
    tests multiplying by widths, themes and pages, nor where a
    component is checked: the gap was specific to the browser tests.
  - "Right after" the SEO check: its card closed on 2026-11-07 at
    11:34; the card on making the browser tests check behaviour was
    taken into work on 2026-11-08 at 16:50, about 29 hours later,
    after eight other cards, none of them a deferral of the tests:
    the numbered lists, a fault the user had reported, with the
    colour of list markers, and the home page's boxes, with a variant
    tried and not adopted, both the author's priorities of look and
    readability, before version 0.11.0 was published; the articles'
    title, description and date in the front matter, the tail of the
    work for search engines, opened on 2026-11-06 with the sitemap so
    that a page's date moves when those fields change; the build's
    downloads made reliable, first in Now after the pipeline stopped
    on Tailwind's download, with the two cards it raised, the check
    for newer versions and the expected error in the robots list's
    tests; and Tailwind's update to 4.3.5, reported by that check.
    The first run with 913 tests is that of version 0.11.0,
    2026-11-07 at 22:28.
  - **The problem was named on 2026-11-05**, in part: reviewing a
    browser test of the record viewer, the user found it tied to the
    values of a table of the hybris article and proposed a card to
    make the browser tests check behaviour, not articles, opened that
    day at 18:51 and put in Next on purpose. It said the same weakness
    was in all the tests already there, and proposed pages built only
    for the tests, the seed of the style guide; it was later split
    into the cards of ADR-004
    ([minute](../sessions/2026-11-05-wide-tables-record-viewer.md)).
    What it did not name is the multiplication of the
    tests. So the draft's "I did not name it at once" holds only for
    the multiplication; the idea of the style guide, placed in the
    draft on 3 and 4 November, is on record on 5 November; and the
    agent's "nobody looked at the series of tests as a whole" is
    contradicted, for one aspect, by the user's card of that day.
  - An older note, about the look and not the tests: on 2026-11-01,
    closing the curriculum card, it was written that at the third
    article the look is tied to a design system
    ([card](put-curriculum-on-home-page.md)).
- **The draft reviewed on 2026-12-01**, after the author cut it
  against the outline: Holt's measures and the stories of the single
  pages are out, and the debate on tests and agents comes before the
  proof. Checked by the agent that day:
  - The two sources the draft cites exist and say what it says, read
    by a sub-agent: Alberto Brandolini, "Code is still a side effect"
    (blog.avanscoperta.it, 2026-08-27), which opens with "Software
    development is a learning process, working code is a side
    effect"; Matteo Vaccari, "Tests as data" (martinfowler.com,
    2026-11-11), which proposes tables and a bespoke DSL read by a
    test runner, and names Ward Cunningham's Fit.
  - The browser tests' README is not what Vaccari proposes: its table
    describes the tests, one row per test, and does not run them;
    `readme.spec.ts` sees only its first column, so it shows a test
    added or removed, not a test whose behaviour changed. The author
    agreed that Vaccari's approach is the more correct one, and the
    draft now says so.
  - The proof names three constraints the build enforces: the colours
    defined once in `src/style_guide/colours.rs`, the contrast of every
    allowed pair computed in both schemes (five rules, eight pairs per
    scheme; 7:1 for normal text, 4.5:1 for large text, 3:1 for lines
    and frames), and no stylesheet written when a pair falls below its
    threshold; the components' tests on the style guide's pages, not
    on the articles, since 2026-11-16; `readme.spec.ts`, which fails
    the build when a test has no row in the README.
  - Holt: on 2026-11-10 the user asked the agent for its licence and
    maturity only; the judgement of its value for this site was the
    author's own, made reading Holt's code, and led to the style guide
    of our own ([card](build-a-design-system.md)). The draft names
    both, which holds.
  - The scene of Star Trek, corrected from the agent's memory and not
    checked at a source: Star Trek IV, Scotty talks into the mouse, is
    told to use the keyboard and answers "How quaint".
- **The author's choices on 2026-12-01:** the third "procedi" stays
  without its days (6 and 7 November), since saying them would lengthen
  the text for a detail; the quotation of ADR-004 stays in English in
  the Italian text too; "style guide" is written so everywhere; the
  optional suggestions (the day 16 November, half a sentence on the
  advantage of a style guide of our own, a new title for the section
  on the author's past) are left out.
- **The Italian text corrected by the agent on 2026-12-01**, at the
  user's request: spelling, accents, punctuation, quotation marks as
  « », and the few sentences whose sense needed it, keeping the
  author's voice and leaving the quotations of the agent and of
  ADR-004 as they are. The user looked at the changes and found them
  about right. The translation into English comes next.
- **Translated into English by the agent on 2026-12-02**, at the
  user's request, keeping the author's voice and sections. The English
  text takes the name `content/articles/a-style-guide-guardrail.md`;
  the Italian one becomes `content/articles/a-style-guide-guardrail.it.md`
  (the user's choice that day, of two the agent proposed), a name that
  ties the two versions and leaves the Italian pages' final place to
  the card on the two languages
  ([card](set-up-the-site-in-two-languages.md)). Neither is in the
  repository yet: a unit test (`src/sitemap.rs`) requires every
  Markdown file in `content/` and `src/` to be the source of exactly
  one page of the sitemap, so a text not yet published stops the
  build. The agent had proposed the two names without checking it.
  The English text enters the repository with its publication; where
  the Italian one waits is a question below. The author's first
  change in review, the same day and in both texts: the sentence on
  having seen the web being born is out, as too haughty. In the
  translation: the quotation of ADR-004 stays as it is; the lines of
  Interstellar and Star Trek are given in their original English, the
  second still from the agent's memory; Guzzanti's line and the Roman
  *lodiciatu'sorella* stay in Italian, in italics, with a short English
  gloss; "procedi" becomes "go ahead", with the Italian word given
  once. In review the author also chose "make decisions" over "take
  decisions", and kept "kind" for the kinds of "go ahead". The
  translation was superseded the same day by the rewriting below.
- **The article rethought for the site's readers** (decided by the user
  on 2026-12-02). Read in turn as a senior UX designer and as a
  developer of AI agents, at the user's request, the draft fell short
  of both: the designer found a title that promised design and an
  article about tests and pipelines; the agent developer found an
  honest account with no experiments, no measures and no rules to
  reuse. The user judged the result poor, beyond its title: the
  agentic process is not presentable without experiments that were
  not made, nor with the code as it is today, and the article spoke
  to a trade that is not the site's audience. What was decided:
  - *the reader* is the one the card was opened for, who enters the
    style guide through the article; as
    [ADR-007](../../adr/ADR-007-the-site-in-two-languages-behind-a-switch.md)
    says, a person deciding whether to engage the author, not a
    designer by trade;
  - *the aim:* that reader finds the article not trivial, and sees the
    value the author adds: the arguments and reasoning, the points of
    attention, the care for detail;
  - *the structure:* the origin in one paragraph only (the tests tied
    to the articles, the need for a place where each component is
    tried on its own, and that the site is built with an AI agent,
    which is said for fairness even if evident), then two or three
    stories of the style guide's pages, each from the problem to the
    detail, with its link; the user expects one paragraph to be tight;
  - *the stance:* not a design expert but a Product Engineer, who
    makes product decisions without a designer at hand, with a method,
    a reason for each and a build that enforces them; the text says
    what a designer brings that the author does not, as the author put
    it that day: a UX colleague builds a whole talk on one colour, on
    its meaning across cultures and on stories of accessibility;
  - *the title:* "Il design fin dove arriva un ingegnere", in English
    "Design as far as an engineer can take it" (40 graphemes), chosen
    among fourteen proposals so that designers do not read it as a
    claim to do without them;
  - *the description:* "Non sono un designer, ma questo sito aveva
    bisogno di decisioni di design. Il metodo che ho seguito, la
    ragione di ogni scelta e la build che le mantiene.", in English "I
    am not a designer, yet this site needed design decisions. The
    method I used, the reason behind each choice, and the build that
    keeps them." (140 characters);
  - *the material on the agent* (the five meanings of "go ahead", time
    and effort as the limit, the debate with Vaccari and the
    colleague) leaves this article, and stays in this card for the
    later articles on tests and on the development cycle with agents.

  The author rewrites the article in Italian; the draft stays on disk
  as material, not in the repository.
- **A related debate** (raised by the user on 2026-11-28): an article
  by Matteo Vaccari,
  [Tests as data](https://martinfowler.com/articles/tests-as-data.html)
  (martinfowler.com, 2026-11-11), argues that when an agent writes the
  code, the developers become its customers, customer tests become
  the contract, and keeping that contract as data makes it easier to
  see when the agent changes it. A former colleague of the author
  answered on LinkedIn that this has nothing to do with AI, since
  behaviour tests were always the answer. The agent's reading: the
  two speak of different things, what kind of test and who may
  change it, and the site has a piece of each: the tests of behaviour
  on cases written for the components, and the browser tests' README,
  which stops the build when a test has no row. The loss of the
  natural limit of time and effort is where the author parts from the
  colleague's "nothing to do with AI". The post could not be read
  without logging in.

## Questions to answer

The ones known when the card was written, with those that came up
when it was taken into work; there may be more.

- **What the article covers.**

  **Answered by the user on 2026-11-12.** The style guide as a whole,
  since it is written once the style guide is complete.
- **Who writes the article.** The card does not say. The other two
  articles and the style guide's texts were written by the author.

  **Answered by the user on 2026-11-22.** The author writes it, in
  Italian, as a file in `content/articles/`; the agent corrects it and
  translates it into English, and then it is published.

- **Whether the article mentions the debate on tests and agents.**
  Came up on 2026-11-28. The user asked whether it is a real link or
  an association of ideas; the agent judged it a real link, best
  placed as one paragraph between the proof and the answers to
  objections, or in the closing as an honest limit.

  **Answered by the user on 2026-11-29.** It is included, in a
  section of its own between "time and effort were the limit" and
  "what the style guide is": it brings the argument back from the
  agents to the style guide. The section has its heading in the
  draft and is still to be written.
  Revised by the user on 2026-12-02: the debate leaves this article,
  with the rest of the material on the agent (see "The article
  rethought for the site's readers").
- **Whether the author's labels of the chronology match the records.**
  Came up on 2026-11-29. In the draft the meanings of "procedi" have
  become five levels (the fifth: tired, only a sample checked, "go
  ahead" to close), and the author has labelled the moments of the
  chronology with them, from memory. The author asked the agent to
  check them against the minutes, the cards and the transcripts in
  the next session, so that they are not a false memory.

  **Answered by the user on 2026-11-30, on the agent's advice.** The
  labels are not checked: they are the author's reading, which the
  draft presents as such, and the records hold no degree of
  agreement, so a search of the transcripts would only build another
  story after the fact. The facts the article states were checked
  instead; the results are in "What is known", facts of the draft
  checked on 2026-11-30.
- **Whether "spec driven development does not work" contradicts the
  site's own method.** Came up on 2026-11-30: the author holds that
  an initial presumption of knowing enough is why spec driven
  development fails; the agent noted that this project writes its
  specifications too, as acceptance tests agreed card by card.

  **Answered by the user on 2026-11-30.** No contradiction: by spec
  driven development the author means writing all the specifications
  first and then letting the agent work. The specifications for the
  tests existed, and that they were not enough was found out only
  afterwards; in another project they might have been. The subject
  is left to a future article on how the author sees the development
  cycle with agents, to keep this one on topic. The agent suggested
  that, if the article uses the phrase, half a sentence say what it
  means.
- **Where the Italian text waits until the site has two languages.**
  Came up on 2026-12-02: it cannot sit in `content/` unpublished, since
  the sitemap's unit test requires every Markdown file there to be
  the source of a page. Two ways are known: a folder outside
  `content/` and `src/`, or teaching the test that a `.it.md` file
  waits for its Italian page, which weakens its guard. To be decided
  before the article is published.

  **Answered by the user on 2026-12-03.** In neither: the articles'
  writing leaves this repository. The drafts, Italian and English,
  wait in the private repository `lucalorenzon-blog-content`, and the
  site's build will read the published articles from a public
  repository of their own
  ([card](take-content-from-several-repositories.md)).
- **Who the article is for, and what it should leave them with.** Came
  up on 2026-12-02, when the user judged the draft poor beyond its
  title.

  **Answered by the user on 2026-12-02.** The readers who enter the
  style guide through it: people deciding whether to engage the
  author. They should find it not trivial, and see the value the
  author adds (see "The article rethought for the site's readers").
- **Whether the article says that the site is built with an AI
  agent.** Left to the author by the outline of 2026-11-22, said yes
  with the angle of 2026-11-28, asked again on 2026-12-02 when that
  angle fell.

  **Answered by the user on 2026-12-02.** Yes, for fairness, even if
  it is evident: in the paragraph on the origin.
## Recap

The article was not finished: the card was closed on 2026-12-03, cut
by the user's decision to take the writing of the articles out of this
repository, so that the drafts no longer sit uncommitted in its working
copy and its sessions deal with the site only
([card](take-content-from-several-repositories.md)).

What was done while the card was in work, from 2026-11-22 to
2026-12-02:

- the outline agreed, `75a59f2`;
- the angle chosen and the facts of the tests' story checked,
  `0cc15af`, `ffba8cd`;
- the research note on who tests the code, `96e1c4e`;
- the author's Italian draft reviewed and corrected, `20a65c2`;
- the draft translated into English, `e8f012b`;
- the article rethought for the site's readers, with a new title and
  description, `533ff11`.

The drafts were never committed here. On 2026-12-03 they moved, with
the research note, to the private repository `lucalorenzon-blog-content`
(its commit `47e98d8`): `drafts/a-style-guide-guardrail.it.md`,
`drafts/a-style-guide-guardrail.md` and the research note in
`research/`. The research note left this repository in the same
commit that closed this card.

## Cautions

- The private repository cannot be read by whoever reads this one: the
  drafts and the research note are named here, but not reachable from
  here. The decisions on the article stay in this card.
- The material on the agent that left the article on 2026-12-02 (the
  meanings of "go ahead", time and effort as the limit, the debate on
  tests as data) is recorded in this card only; the card that goes on
  in the private repository points back here for it.

## What it leaves

- **The rewriting of the article** in Italian, its correction and its
  translation: the card `docs/board/cards/rewrite-the-style-guide-article.md`
  of the private repository `lucalorenzon-blog-content`, with the
  question still open here, which two or three stories of the style
  guide's pages the article tells (candidates: the colours defined
  once, with their contrast checked by the build; the code font
  Chromium on Linux drew narrower than assumed, guarded by cases at the
  limit; the table turning into a record viewer; the text growing from
  18 to 20 pixels between 320 and 1366 instead of a breakpoint).
- **Its publication:** through the path built by the card
  [take the site's content from several repositories](take-content-from-several-repositories.md).
- **Whether the claim on the interface between people and machines
  holds** (came up on 2026-11-29, out of this article since
  2026-12-02): a question for the article of its own the draft
  promised; no card yet.

## References

- [Build a design system](build-a-design-system.md): the card whose
  decisions and reasons are the article's outline.
- [Add a menu for the site](add-site-menu.md): the other way into the
  style guide, not built yet.
- [Try a breakpoint declaration on the text column](try-a-breakpoint-declaration-on-the-text-column.md):
  the spike that replaced the breakpoints' page.
- [Take the site's content from several repositories](take-content-from-several-repositories.md):
  where the writing of the articles went, and how this article will be
  published.
- [Find the articles in the content folder](find-articles-in-content-folder.md):
  how adding an article could need no change of the code.
- [Set up the site in two languages, switched off](set-up-the-site-in-two-languages.md):
  where the Italian version of the article will be published.
- [Adapt the header to screen width](adapt-header-to-screen-width.md):
  where the twelve widths of the first browser tests were born.
- [Check at every width only what depends on it](check-at-every-width-only-what-depends-on-it.md):
  the repetition of the tests that ADR-004 removed.
- [Put the curriculum on the home page](put-curriculum-on-home-page.md):
  where the design system was first named, on 2026-11-01, for the
  look.
