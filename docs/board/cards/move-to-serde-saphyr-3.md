# Move to serde-saphyr 3

- **Created:** 2026-12-07
- **Status:** Closed
- **Closed:** 2026-12-13

## Why

serde-saphyr, which reads the front matter at the top of each article,
has a new major version, 3.0.0. Trying it on 2026-12-07, in
[update-every-dependency-in-the-rust-lock-file](update-every-dependency-in-the-rust-lock-file.md),
broke one unit test, so it was taken out of that update. Staying on
2.2 is safe for now, but the gap grows with every later version, and
Dependabot is likely to open a pull request for it that fails the same
way.

## What is known

Checked by the agent on 2026-12-07, with the requirement raised to
3.0.0 and the lock file updated.

- **The build compiles**, and formatting and clippy pass: the part of
  the interface the project uses did not change in a way the compiler
  sees.
- **One unit test fails**:
  `a_missing_field_has_its_position_in_the_files_lines` in
  `src/article_page.rs`. For the front matter
  `---\ntitle: T\ndate: 2023-04-30\n---`, missing `description`, the
  test expects the error at line 3, column 1, the last line of the
  front matter in the file's lines; serde-saphyr 3 gives line 2,
  column 1. The message, `missing field `description``, is unchanged.
- Whether the browser tests pass with it was not checked, since a unit
  test already failed.
- **A later version exists**: on 2026-12-13 crates.io offers 3.1.0,
  the version the project moved to.

## Questions to answer

The ones known when the card was written; there may be more.

- **What line serde-saphyr 3 points at for a missing field, and why.**
  Line 2 is where the mapping starts, line 3 where it ends; the change
  may be deliberate, documented in its changelog, or a defect.

  **Answered by the agent on 2026-12-13.** It is deliberate. The
  changelog of 3.0.0, section 3.0.0-rc.2, "Fixed", says: missing-field
  errors point to the first key in a block mapping, or to the opening
  `{` in a flow mapping (issues #296 and #299). In the test the first
  key is `title:`, on line 2 of the file; before, the error pointed at
  the line where the reader stopped, line 3.
- **Which line helps the author more**, when a field is missing: the
  start of the front matter, or where the reader stopped. The answer
  decides whether the test changes or the project corrects the
  position itself.

  **Answered by the user on 2026-12-13.** The message is enough: it
  already says that the front matter lacks the field, for example
  `front matter: missing field `description``. The position stays the
  one the library gives, now line 2, column 1, and the test changes.
  The project does not compute a line of its own: a missing field is
  written nowhere, so any line is only a place to land in the front
  matter, and computing one would tie the project to the library's
  error format, the very thing this version changed.
- **What else changed in 3.0.0 and later** that the project's tests do
  not cover.

  **Answered by the agent on 2026-12-13**, from the changelogs of
  3.0.0 and 3.1.0, then checked by the tests. In 3.0.0 The breaking changes are about tags (local tags no
  longer force a standard type), numbers (a quoted or block scalar is a
  string, and a numeric field rejects it), unit structs, `!!null` and
  options the project does not set. The front matter has three fields,
  `title`, `description` and `date`, all read from a string (the date
  through `jiff`), with `deny_unknown_fields`: none of these changes
  should reach them. In 3.1.0 one entry touches dates and strings: a
  scalar tagged `!!timestamp` can now be read as a string. The agent
  judged that it does not reach the project: no article writes that
  tag, and it only widens what is accepted. The rest of 3.1.0 is about
  error recovery across several documents, new methods on the error,
  floats, comments on the writer's side, angles and speed. With 3.1.0
  every unit test but the one on the missing field's position passed
  unchanged, and so did the build with the real articles and the
  browser tests.

## Acceptance tests

Agreed with the user on 2026-12-13.

1. **Version.** `Cargo.toml` requires the latest 3.x version of
   serde-saphyr, and the lock file holds it. If the changelog of a
   version after 3.0.0 brings something that reaches the front matter,
   the work stops and the version is discussed before going past
   3.0.0.
2. **A missing field.** For the front matter
   `---\ntitle: T\ndate: 2023-04-30\n---`, without `description`,
   the message stays `missing field `description``, and the position
   is the one the library gives: line 2, column 1. The test
   `a_missing_field_has_its_position_in_the_files_lines` is corrected,
   its comment included.
3. **The other front matter errors do not change.** Every other unit
   test passes unchanged: an unknown field, an empty field, a title
   too long, a date that is not valid, messages without a prefix.
4. **The pipeline passes**: formatting, clippy, unit tests, type
   check, `scripts/audit-dependencies.sh` (`cargo audit` and
   `cargo deny`), the build of the site with the real articles fetched
   from `blog-published-content`, and the Playwright browser tests,
   Lighthouse included.
5. **Documentation.** In `CLAUDE.md`, section "Stack", the line on
   serde-saphyr names the new version.

## Recap

The project moved to serde-saphyr 3.1.0, in commit `ce84f24`, and
granit-parser, the parser it reads with, moved with it from 2.2.0 to
3.1.0. The only change the project sees is the position of a missing
field, which now points at the first key of the front matter instead
of where the reader stopped: the user chose to keep the library's
position, since the message already names the field, and the test was
corrected to line 2, column 1, with its comment. The line on
serde-saphyr in `CLAUDE.md`, section "Stack", names 3.1.

The card was taken into work in commit `29d25d0`, and its acceptance
tests were agreed in commit `b044bee`. All five pass, checked on
2026-12-13: 442 unit tests, formatting, clippy, the type check, the
dependency audit, the build with the real articles, and 331 browser
tests with one skipped, Lighthouse included.

## Cautions

- The position of a missing field is the library's, and the test
  holds it. If a later version moves it again, the test fails: the
  answer to the second question says the test follows the library,
  and the project computes no line of its own.

## References

- [update-every-dependency-in-the-rust-lock-file](update-every-dependency-in-the-rust-lock-file.md):
  the update this one was taken out of.
- [read-article-fields-from-front-matter](read-article-fields-from-front-matter.md):
  why serde-saphyr is used.
