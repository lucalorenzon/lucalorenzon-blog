# Plan

Last updated: 2027-01-01

The project's board: what is being worked on now, what comes next, what
is known or wished for later. How it is used: `CLAUDE.md`, "The plan".

## Goal

A personal blog that showcases the author's professional experience
through articles. It grows by small increments from a working skeleton,
live since 2026-10-26
([card](cards/put-working-skeleton-live.md)).

## Now

- [Take the site's content from several repositories](cards/take-content-from-several-repositories.md),
  for the articles, written in the private repository
  `lucalorenzon-blog-content` and published by its workflow only in
  the public repository `blog-published-content`, live with one
  article. Cut on 2026-12-04: what is left in the card is articles of
  their own for the unit tests, done on 2026-12-05. The card waits for
  one check on a real event in the private repository: a changed or
  removed file in `published/`; a push that does not touch it was
  checked on 2026-12-05.
- [Publish new articles by themselves](cards/publish-new-articles-by-themselves.md),
  from a scheduled workflow, on the last released version of the site,
  never from `main`; after three failures it waits for a run by hand.
  In work since 2026-12-09: this repository becomes the generator's,
  packaged with each version, and a workflow of its own runs the
  package on the articles to make the GitHub Pages. It waits for the
  two cards on the stylesheet in "Next".
- [Automate Dependabot's updates](cards/automate-dependabot-updates.md),
  so that the user does not have to open a session for updates that
  need only a find and replace. In work since 2026-12-31, cut to a
  spike: whether an agent in the cloud starts by itself on a pull
  request of Dependabot, runs the whole suite there, and with which
  permissions. The run by hand of 2027-01-01 answered for the
  environment and the permissions; the spike waits for Dependabot's
  round of Sunday 2027-01-03, to see the trigger on a real pull
  request, then its finding and three questions that came up.

Since 2026-12-13 the code blocks no longer tie the stylesheet to the
articles: the wrap toggle shows always, on every block, with no
threshold for each block
([card](cards/separate-the-stylesheet-from-the-articles.md)). The
tables and the indents still do, and the publication waits for them.

Since 2026-12-28 Rust is pinned to 1.101 in `rust-toolchain.toml`, so
the machine of the user, the pipeline and any agent compile with the
same version ([card](cards/pin-the-rust-version.md)), and since
2026-12-31 the daily check opens an issue when the first newer minor
version comes out, with a deadline six weeks later
([card](cards/watch-how-far-rust-is-behind-stable.md)).

Since 2026-12-08 every build audits the Rust dependencies with
`cargo audit` and `cargo deny`
([card](cards/audit-rust-dependencies-in-the-pipeline.md)), and since
2026-12-09 `cargo audit` also runs every day, with an issue for each
finding ([card](cards/audit-rust-dependencies-every-day.md)). Its
first run found `serde`, `serde_core` and `serde_derive` 1.0.229
withdrawn from crates.io: updated on 2026-12-09, and their issues
closed by the audit itself
([card](cards/update-serde-past-the-withdrawn-version.md)). The issue
on `paste`, no longer maintained and reached through Leptos, stays
open with a comment.

Since 2026-12-05 the build fetches the articles from
`blog-published-content`, with their dates from its history, and
`content/articles/` has left this repository
([card](cards/fetch-the-articles-in-the-build.md)); their text is
checked by the build
([card](cards/check-page-bodies-in-the-build.md)).

The article on the style guide is rewritten in the private repository;
its card here was closed as cut
([card](cards/write-an-article-on-the-style-guide.md)).

The last round closed with version 0.12.0, published on 2026-11-22:
the style guide
([card](cards/build-a-design-system.md)), the logo reviewed
([card](cards/review-the-logo.md)) and the site folder emptied before
the build
([card](cards/empty-the-site-folder-before-the-build.md)). What each
brought is in its card and in `CHANGELOG.md`.

## Next

- What was cut from the automation of Dependabot's updates, after its
  spike: [the groups of version updates](cards/group-dependabot-version-updates.md),
  which can come at any moment;
  [the comment on the risk](cards/comment-the-risk-of-dependabot-updates.md);
  [the mechanical changes](cards/make-the-mechanical-changes-of-dependabot-updates.md);
  [the complex cases as issues](cards/turn-complex-dependabot-updates-into-issues.md).
- [Take the code indents and the viewer's sizes out of the stylesheet](cards/take-the-code-indents-and-viewer-sizes-out-of-the-stylesheet.md),
  cut from the stylesheet's card: the publication waits for it.
- [Take the tables' threshold out of the stylesheet](cards/take-the-tables-threshold-out-of-the-stylesheet.md),
  cut from the stylesheet's card: the publication waits for it too.
- [Watch the audit tools' versions](cards/watch-the-audit-tools-versions.md),
  which Dependabot does not follow, after the daily audit.
- [Open pull requests for Rust advisories](cards/open-pull-requests-for-rust-advisories.md)
  when an allowed update corrects them, as Dependabot would, after the
  daily audit's issues.
- [Make an article a folder with its own files](cards/make-an-article-a-folder-with-its-own-files.md),
  such as its images: an article without even one image is hard to
  read.
- The site in English and Italian, gradually, for the author's clients
  in Italy
  ([ADR-007](../adr/ADR-007-the-site-in-two-languages-behind-a-switch.md)):
  the structure is built now, behind a switch, and published only when
  complete; until then the published site stays in English.
  - [Choose how to keep the Italian site switched off](cards/choose-how-to-keep-the-italian-site-switched-off.md),
    a spike: a feature of the Rust build or a setting in `config/`.
  - [Set up the site in two languages, switched off](cards/set-up-the-site-in-two-languages.md),
    first with one Italian page reachable from its English version.
  - Then the Italian pages:
    [about, licence and not found](cards/give-the-information-pages-an-italian-version.md),
    [the curriculum](cards/publish-curriculum-in-more-languages.md),
    translated by the author only, since its licence forbids others to
    share translations,
    [After Save Event](cards/give-after-save-event-an-italian-version.md)
    and
    [the hybris PK article](cards/give-the-hybris-pk-article-an-italian-version.md).
- [Update the screen reader check for an English site](cards/update-screen-reader-check-for-english-site.md),
  since its reference still describes the Italian home page, and let
  it read the pages that make sense, probably the style guide's
  rather than the home page: it carries the wrap toggle card's
  acceptance test on the screen reader.
- [Find cases at the limit for the growing column](cards/find-cases-at-the-limit-for-the-growing-column.md),
  in place of the tables' cases at the limit, taken out when the
  column's text stopped jumping at 768 pixels.
- [Check the table widths against Chromium's rounding](cards/check-table-widths-against-chromium-rounding.md),
  which drew the code font a whole number of pixels wide on Linux and
  does the same with the column's text: the column steps there, and
  the six-column table changes form more than once as the page
  widens.
- [Follow a known device list in the browser tests](cards/follow-a-known-device-list-in-the-tests.md),
  perhaps Firefox's, and give the tests' 320 a name that is not the
  iPhone SE the user looks at.
- [Take the measures from the configured fonts](cards/take-the-measures-from-the-configured-fonts.md),
  in the build, in the browser, instead of Literata's widths generated
  by hand and Hack's advance written in the code.
- [Read the column text's range from the configuration](cards/read-the-column-text-range-from-the-configuration.md),
  the second increment of the column's text, after the range is
  written in the stylesheet.
- [Use a structured configuration file](cards/use-a-structured-configuration-file.md),
  now that `config/` holds a second setting, the fonts, read by the
  build only; the heading limit is read by the tests too.
- [Move the style guide's texts beside their code](cards/move-the-style-guide-texts-beside-their-code.md),
  as the frame's page will have it, after the style guide is
  published.
- [Separate the domain from the adapters](cards/separate-the-domain-from-the-adapters.md),
  after the errors: a core of pure business that returns its errors,
  and one adapter per concept the file system implements today
  (content source, publication folder, configuration).
- [Let Tailwind read only the presentation](cards/let-tailwind-read-only-the-presentation.md),
  not every word of the Rust code, which can become a rule of the
  stylesheet; some answers do not wait for the separation above.
- [Unify the model of the information pages](cards/unify-the-information-pages-model.md),
  licence, about and curriculum, today three nearly identical modules;
  probably before reading their fields from the Markdown.
- [Let a page state its own licence terms](cards/let-a-page-state-its-own-licence-terms.md),
  departing from the licence page, as the SAP articles' closing note
  does today in the text; after the information pages' model.
- [Read the other pages' title and description from the Markdown](cards/read-page-fields-from-markdown.md),
  the curriculum, about and licence pages, and where the home page's
  description goes, after the articles.
- [Check the other pages' text in the build](cards/check-the-other-pages-text-in-the-build.md),
  the curriculum, about, licence, style guide and frame pages, whose
  HTML only unit tests check today; cut from the articles' card.
- [Take the pages' addresses from a slug, with redirects](cards/take-page-addresses-from-slug.md),
  so an address can follow the marketing campaigns without breaking
  the old one.
- [Give the home page a date in the sitemap](cards/date-the-home-page-in-the-sitemap.md):
  the date of the last addition or removal of an article.
- [Use the publication date in the sitemap](cards/use-publication-date-in-the-sitemap.md),
  instead of the day a change was written, without publishing something
  other than what was tested.
- [Check empty table headers in the build](cards/check-empty-table-headers-in-the-build.md),
  in the articles, so a screen reader never hears a value without its
  label; cut from the articles' card.
- [Cover the WCAG criteria axe cannot check](cards/cover-wcag-criteria-axe-cannot-check.md),
  criterion by criterion, levels A, AA and AAA, now that readability
  is done ([card](cards/improve-site-readability.md)): for
  each one, whether it is done now, next or later.
- [Add icons for the home screen](cards/add-icons-for-the-home-screen.md)
  of phones, cut from the favicon's card, with the
  [decision whether to keep the logo images' script](cards/decide-whether-to-keep-the-logo-images-script.md),
  which would make them.
- [Add preview images](cards/add-preview-images.md) for links shared
  on LinkedIn or elsewhere, one per page, in a session of their own,
  probably after the logo is reviewed.
- [Add a menu for the site](cards/add-site-menu.md), in the room the
  header keeps on the right: search, categories, subscribing,
  settings, after the list of articles is published.
- [Add breadcrumbs and a way back to the top to the articles](cards/add-breadcrumbs-and-back-to-top-to-articles.md),
  reusing the ones the style guide gets first.
- [Use the space beside the text on wide screens](cards/use-space-beside-text-on-wide-screens.md),
  left empty by the narrower column of version 0.5.0.
- [Check performance in the build](cards/check-performance-in-the-build.md),
  so a choice that makes the site slower or heavier does not go
  unnoticed; Lighthouse is already in the build, with the SEO check.
- [Observe the visitors in production](cards/observe-visitors-in-production.md):
  who reads the site, what they look for, where they interact; with
  the consent and the cookie policy it brings.
- [Collect feedback from readers](cards/collect-feedback-from-readers.md),
  probably through forms, which bring readers' data onto the site for
  the first time, as the observation of visitors does.
- [Check the declared languages in the build](cards/check-declared-languages-in-the-build.md),
  the part of the screen reader check that depends on the site and the
  accessibility tree does not cover.
- [Run a full round of `residuality`](cards/run-full-residuality-round.md).
- [Revise the security policy](cards/revise-the-security-policy.md)
  when the site gets forms, scripts or the observation of visitors,
  since the policy written on 2026-11-30 describes a site with none.

## Later

- [Decide whether the logo is a component of its own](cards/decide-whether-the-logo-is-a-component.md),
  when the header's behaviours are built: transparent, parallax, the
  title and the logo's name moving into it.
- [Give the screen reader container an Italian voice](cards/give-the-screen-reader-container-an-italian-voice.md),
  whose premise holds again with the Italian site: with the check of
  an Italian page.
- [Run the browser tests in more browsers](cards/run-browser-tests-in-more-browsers.md),
  Firefox and WebKit besides Chromium.
- [Adapt the footer and the articles to screen width](cards/adapt-footer-and-articles-to-screen-width.md),
  with the rules for long titles already agreed.
- [Place the 1985 photo](cards/place-1985-photo.md), not on the home
  page.
- [Take the other pages' text from their sources](cards/take-the-other-pages-text-from-their-sources.md),
  the curriculum first, once copying it by hand stops scaling.
- [Check periodically that the published text matches its Markdown](cards/check-published-text-against-markdown.md),
  so a section lost while a page is composed does not go unnoticed,
  now that the tests no longer write the section titles.
- [Break long words in the text](cards/break-long-words-in-the-text.md),
  so no text can scroll the page sideways and that check can leave the
  net for a component test.
- [Refresh the stylesheet after a new version](cards/refresh-stylesheet-after-a-new-version.md),
  so a returning visitor does not keep the old look.
- [Check the workflows with actionlint](cards/lint-workflows-with-actionlint.md),
  in the pipeline rather than on one machine.
- [Show the check results as badges in the README](cards/show-check-results-as-readme-badges.md),
  from shields.io, after the performance check.
- [Add a second way to download Tailwind](cards/add-a-second-way-to-download-tailwind.md),
  through GitHub's programming interface, if the build stops again on
  its download despite the cache and the retries.
- [Watch the rules Lighthouse finds not applicable](cards/watch-lighthouse-rules-not-applicable.md),
  which the SEO check counts as passed, so a rule that stops or starts
  applying does not go unnoticed.
- [Check the structured data](cards/check-structured-data.md), which
  Lighthouse leaves to a person: whether the site needs any, and how to
  check it.
- [Port the Python scripts to Rust, run with Docker](cards/port-python-scripts-to-rust-with-docker.md):
  the screen reader check and the sitemap's dates step.
- [Measure the CO2 of a page view](cards/measure-co2-of-a-page-view.md),
  an estimate from the bytes transferred.
- [Let readers adjust font and spacing](cards/let-readers-adjust-font-and-spacing.md),
  as on a Kindle, and choose the background on the site itself.
- [Break wrapped code lines by grammar](cards/break-wrapped-code-by-grammar.md),
  rather than wherever the width runs out.
- [Add syntax colours to code](cards/add-syntax-colours-to-code.md),
  within the contrast the site checks; it may share a tool with the
  grammar breaks.
- [Handle long tables](cards/handle-long-tables.md): a header that
  stays in view, and the record viewer's copies, which grow with the
  square of the records; with the first article that has a long table.
- [Measure what a Leptos island weighs](cards/measure-weight-of-a-leptos-island.md),
  the shared part and the component's, with the first island the site
  needs.
- [Add a copy button to code blocks](cards/add-a-copy-button-to-code-blocks.md),
  the site's first script: an island with leptos-use's `use_clipboard`,
  or plain JavaScript; probably the island above.
- [Run a browser test from its row in the README](cards/run-a-test-from-its-readme-row.md),
  on the last build, without writing the command by hand.
- [Launch the site on LinkedIn](cards/launch-the-site-on-linkedin.md),
  the real launch, once the visitors are observed and a few more
  articles are online.
- [Plan marketing campaigns](cards/plan-marketing-campaigns.md),
  perhaps with banners, after the user has learned about them.
- Further articles and everything around them, beyond the first two,
  now on the site. Not planned yet, on purpose; the launch's card
  names the ones the user has in mind.
