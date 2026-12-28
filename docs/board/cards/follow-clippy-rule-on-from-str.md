# Follow clippy's rule on FromStr

- **Created:** 2026-12-27
- **Status:** Closed
- **Closed:** 2026-12-28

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
  places that build them: `Heading` is built in about 27 places, six of
  them the fixed pages, and the unit tests build the four types in
  about twenty more. `Title` and `Description` also have a
  `TryFrom<String>`, which serde uses to read an article's front matter
  and which hands the text to the `&str` one.

  **Answered by the user on 2026-12-28.** `FromStr` in place of
  `TryFrom<&str>`, so the code says in the way most natural to Rust
  that these types are obtained by reading a text, even though more
  places change than with the other two ways.

## Acceptance tests

Agreed with the user on 2026-12-28.

1. **Clippy of Rust 1.101.0 finds nothing**, run as the pipeline runs
   it: `cargo clippy --all-targets -- -D warnings`.
2. **The four types use `FromStr`.** `Title`, `Description`,
   `ArticleText` and `Heading` implement `FromStr` and no longer
   `TryFrom<&str>`; every place that built them with `try_from` uses
   `parse` or `from_str`. The `TryFrom<String>` of `Title` and
   `Description` stays, since serde needs it, and hands the text to
   `FromStr`.
3. **The behaviour does not change.** The same text gives the same
   value or the same error: the 442 unit tests pass, changed only in
   how they build the types.
4. **The site is the same.** `target/site`, built before and after the
   change, is identical byte for byte.
5. **The browser tests pass**, 336 passed and 1 skipped, and the
   pipeline on GitHub is green.

Tests 3 and 4 guard a change of structure that keeps the behaviour:
they are run before the code is touched, as the reference, and again
after.

## Recap

Done on 2026-12-28:

- `f3a966a`: the card taken into work, with the user's answer and the
  acceptance tests; the pin of Rust cut out.
- `0c6e8ba`: `Title`, `Description` and `ArticleText` in
  `src/article_page.rs`, and `Heading` in `src/page_frame.rs`,
  implement `FromStr` in place of `TryFrom<&str>`, with the same body;
  the `TryFrom<String>` of `Title` and `Description`, which serde
  uses, stays and calls `from_str`. Every place that built the four
  types, in 14 files of `src/`, calls `X::from_str`. The code was
  written by a sub-agent on Sonnet and checked by the agent.
- The acceptance tests, all passed:
  1. clippy of Rust 1.101.0, on the machine of the user, finds nothing;
  2. no `TryFrom<&str>` is left, and no `try_from` on the four types;
  3. the 442 unit tests pass, the same before and after;
  4. `target/site`, built before the change and kept aside, and built
     after it, are identical byte for byte (`diff -r`);
  5. 336 browser tests pass and 1 is skipped, locally, and the pipeline
     on GitHub passed on `0c6e8ba` (run 52300654692), browser tests
     included.

## Cautions

- Leptos's `view!` macro does not accept a type written after `::<>`
  in an attribute, so `"Licence".parse::<Heading>()` fails the build
  there; the code uses `Heading::from_str("Licence")` everywhere, for
  one form only.
- The pipeline still compiles with the older stable Rust of GitHub's
  machine: acceptance test 1 was checked on the machine of the user
  only, until [pin-the-rust-version](pin-the-rust-version.md) brings
  Rust 1.101 into the pipeline.

## What it leaves

- Whether `rust-toolchain.toml` should name a version of Rust instead
  of `stable`: goes to [pin-the-rust-version](pin-the-rust-version.md),
  to be done right after this card, since pinned first it would turn
  the pipeline red.

## References

- [update-the-versions-dependabot-moved-on-2026-12-27](update-the-versions-dependabot-moved-on-2026-12-27.md):
  the update during which the failure was found.
- [check-for-newer-versions-of-pinned-tools](check-for-newer-versions-of-pinned-tools.md):
  the daily check for newer versions, which does not watch Rust.
- [pin-the-rust-version](pin-the-rust-version.md): the question cut
  out of this card.
