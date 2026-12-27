# Follow clippy's rule on FromStr

- **Created:** 2026-12-27
- **Status:** Open

## Why

Rust 1.101.0, released on 2026-12-22, brings a clippy rule,
`try_from_instead_of_from_str`, that asks for `FromStr` where a type
implements `TryFrom<&str>`. The pipeline runs
`cargo clippy --all-targets -- -D warnings`, so every warning is an
error, and with Rust 1.101.0 the code no longer passes. The pipeline is
still green only because it uses the Rust already installed on GitHub's
machine, which is older. When GitHub updates its machines, every push
fails, whatever it changes.

## What is known

Checked by the agent on 2026-12-27, with Rust 1.101.0 on the machine of
the user:

- **Four types fail the rule:** `Title`, `Description` and
  `ArticleText` in `src/article_page.rs`, `Heading` in
  `src/page_frame.rs`. Each is built from text with `TryFrom<&str>`, so
  that building it proves the text is valid.
- **Clippy's own advice** is to implement `FromStr`, or to implement it
  beside `TryFrom` to avoid breaking the code that uses `TryFrom`; or
  to allow the rule with `#[allow(clippy::try_from_instead_of_from_str)]`.
- **The pipeline does not choose the version of Rust.**
  `rust-toolchain.toml` says `channel = "stable"`, and the step that
  installs it reports `using existing install for stable`, the one of
  GitHub's machine. So a new version of Rust reaches the machine of the
  user and the pipeline on different days, and neither Dependabot nor
  the daily check for newer versions watches it.
- Found while checking locally the versions of
  [update-the-versions-dependabot-moved-on-2026-12-27](update-the-versions-dependabot-moved-on-2026-12-27.md):
  the formatting, the unit tests, the audit, the build and the browser
  tests pass; only clippy fails.

## Questions to answer

The ones known when the card was written; there may be more.

- **How the four types follow the rule.** `FromStr` in place of
  `TryFrom<&str>`, `FromStr` beside it, or the rule allowed with a
  reason. The choice changes how the code builds these types, and the
  places that build them.
- **Whether `rust-toolchain.toml` should name a version of Rust**
  instead of `stable`, so the machine of the user and the pipeline
  compile with the same one, and a new version arrives as a change of
  its own. It is a decision of its own, and may be cut out into a card
  of its own; it also matters for the automation of Dependabot's
  updates the user wants.

## References

- [update-the-versions-dependabot-moved-on-2026-12-27](update-the-versions-dependabot-moved-on-2026-12-27.md):
  the update during which the failure was found.
- [check-for-newer-versions-of-pinned-tools](check-for-newer-versions-of-pinned-tools.md):
  the daily check for newer versions, which does not watch Rust.
