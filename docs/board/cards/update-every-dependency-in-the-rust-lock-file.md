# Update every dependency in the Rust lock file

- **Created:** 2026-12-07
- **Status:** Closed
- **Closed:** 2026-12-07

## Why

Dependabot opens pull requests only for the direct dependencies in
`Cargo.toml`, so the dependencies those pull in stay at the version the
lock file first recorded. On 2026-12-07, while aligning the
requirements of `Cargo.toml`
([align-cargo-requirements-with-the-lock-file](align-cargo-requirements-with-the-lock-file.md)),
`cargo update --dry-run` showed 41 of them with newer compatible
versions, and serde-saphyr, a direct dependency, with a new major
version, 3.0.0. The user asked to try with everything updated: if
nothing broke, keep it; if something broke, take the largest updates
out to cards of their own and try again.

## What is known

Checked by the agent on 2026-12-07.

- **Nothing else in the project has a newer version.** The dependencies
  of `end2end/` are at their latest versions, and
  `scripts/version-check/version_check.py` found nothing newer for
  Tailwind or the robots list.
- **serde-saphyr 3.0.0 breaks one unit test.** With it,
  `a_missing_field_has_its_position_in_the_files_lines` in
  `src/article_page.rs` gets line 2 where it expects line 3: the
  position of a missing field in an article's front matter is no
  longer the line of the file the test expects. Formatting and clippy
  passed.
- **Without serde-saphyr 3, everything passes.** `cargo update` moves
  41 dependencies to newer compatible versions, removes `once_cell`
  and adds `utf_types` (pulled in by `utf8_iter` 1.1.0, under the
  internationalised domain names support of `url`).

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether serde-saphyr 3.0.0 stays in this update.**

  **Answered by the user on 2026-12-07, before the attempt.** If it
  breaks something, it goes to a card of its own; it broke a unit test,
  so it went to
  [move-to-serde-saphyr-3](move-to-serde-saphyr-3.md).

## Acceptance tests

- `cargo fmt --check`, `cargo clippy --locked --all-targets -- -D
  warnings` and `cargo test --locked` pass, as in the pipeline.
- The site builds, and the type check and the browser tests of
  `end2end/` pass on it.
- `cargo audit` finds no vulnerability.

## Recap

Done on 2026-12-07, in the commit that closes this card.

- **`Cargo.lock`**: 41 dependencies updated within their requirements,
  among them `syn` 3.0.10, `toml` 1.2.3, `serde_json` 1.0.157,
  `regex` 1.13.2, `url` 2.5.9 and `wasm-bindgen` 0.2.130; `once_cell`
  removed, `utf_types` added. `Cargo.toml` does not change.
- 442 unit tests passed, with formatting and clippy; the site built;
  the type check passed, and the browser tests passed (331 passed, 1
  skipped), the Lighthouse search-engine test included.
- **The update removes three known vulnerabilities.** `cargo audit` on
  the lock file before this card found three: two in `serde_json`
  1.0.154 (RUSTSEC-2026-0650, a stack overflow parsing untrusted input,
  and RUSTSEC-2026-0649, a skipped validation of raw values) and one
  in `url` 2.5.8 (RUSTSEC-2026-0592, a stack overflow on nested `blob:`
  addresses), and `pin-project-lite` 0.2.17 withdrawn from crates.io.
  After it, none is left. The build runs only at build time on the
  project's own content, so none was reachable from a reader, but the
  versions were still the ones published in the site's source.
- One warning stays, as before this card: `paste` is no longer
  maintained (RUSTSEC-2024-0436), and no update solves it.

## Cautions

- **Nothing reported these vulnerabilities.** On 2026-12-07 GitHub had
  no open Dependabot alert for them (why was not checked), and the
  pipeline does not run `cargo audit`: only running it by hand found
  them.

## What it leaves

- serde-saphyr 3.0.0, in
  [move-to-serde-saphyr-3](move-to-serde-saphyr-3.md).

## References

- [align-cargo-requirements-with-the-lock-file](align-cargo-requirements-with-the-lock-file.md):
  the card whose check found these updates.
- [move-to-serde-saphyr-3](move-to-serde-saphyr-3.md): the update taken
  out of this card.
