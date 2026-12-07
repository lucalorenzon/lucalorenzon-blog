# Move to serde-saphyr 3

- **Created:** 2026-12-07
- **Status:** Open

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

## Questions to answer

The ones known when the card was written; there may be more.

- **What line serde-saphyr 3 points at for a missing field, and why.**
  Line 2 is where the mapping starts, line 3 where it ends; the change
  may be deliberate, documented in its changelog, or a defect.
- **Which line helps the author more**, when a field is missing: the
  start of the front matter, or where the reader stopped. The answer
  decides whether the test changes or the project corrects the
  position itself.
- **What else changed in 3.0.0** that the project's tests do not cover.

## References

- [update-every-dependency-in-the-rust-lock-file](update-every-dependency-in-the-rust-lock-file.md):
  the update this one was taken out of.
- [read-article-fields-from-front-matter](read-article-fields-from-front-matter.md):
  why serde-saphyr is used.
