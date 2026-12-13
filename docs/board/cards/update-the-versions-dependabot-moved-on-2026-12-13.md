# Update the versions Dependabot moved on 2026-12-13

- **Created:** 2026-12-13
- **Status:** Closed
- **Closed:** 2026-12-13

## Why

Dependabot opened four pull requests on 2026-12-13. Three of them pass
the pipeline: jiff from 1.1.0 to 1.1.1 (#53), unicode-segmentation from
1.13.3 to 1.14.0 (#54) and Lighthouse from 13.7.0 to 13.8.0 (#55). Left
open, they pile up with the next ones, and the project stays on older
versions with no reason. Once merged, `Cargo.toml` and the section
"Stack" of `CLAUDE.md` have to say the versions the build uses, as
agreed in
[update-the-versions-dependabot-moved](update-the-versions-dependabot-moved.md).

## What is known

Checked by the agent on 2026-12-13:

- **No security alert of Dependabot is open**; the four pull requests
  are updates of versions only.
- **jiff** (#53) and **unicode-segmentation** (#54) change only
  `Cargo.lock`, since the requirements in `Cargo.toml` already allow the
  new versions. `Cargo.toml` still says 1.1.0 and 1.13.3, and
  `CLAUDE.md` says unicode-segmentation 1.13.
- **Lighthouse** (#55) changes `end2end/package.json` and its lock file;
  `CLAUDE.md` still says 13.7.0.
- **The fourth pull request**, serde-saphyr from 2.2.0 to 3.0.0 (#56),
  fails the build, as foreseen in
  [move-to-serde-saphyr-3](move-to-serde-saphyr-3.md). It is not part of
  this card.

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether the three pull requests are merged on GitHub or brought in
  locally.** The earlier updates were merged on GitHub, and the local
  `main` holds nine commits not yet pushed.

  **Answered by the user on 2026-12-13.** Merged on GitHub, then brought
  into the local `main` with a rebase.

## Recap

Done on 2026-12-13:

- Pull requests #55 (`167750c`), #53 (`df90acd`) and #54 (`7e584ff`)
  merged on GitHub and brought into the local `main` with a rebase.
- In the commit that writes this recap: **`Cargo.toml`** raises jiff's
  minimum to 1.1.1 and unicode-segmentation's to 1.14.0; **`CLAUDE.md`**,
  section "Stack", says unicode-segmentation 1.14 and Lighthouse
  13.8.0. jiff stays "1.1" there, which 1.1.1 still matches.
- Checked locally, as the pipeline does: formatting and clippy find
  nothing, 442 unit tests pass with the lock file unchanged, the
  dependency audit passes (with the known finding on `paste`), the
  build writes the site, the type check passes, and 331 browser tests
  pass; the one skipped runs only on the live site.

## What it leaves

- serde-saphyr 3 (#56): stays in
  [move-to-serde-saphyr-3](move-to-serde-saphyr-3.md).

## References

- [update-the-versions-dependabot-moved](update-the-versions-dependabot-moved.md):
  the earlier update, which agreed to raise `Cargo.toml`'s requirements
  to the versions in the lock file.
- [move-to-serde-saphyr-3](move-to-serde-saphyr-3.md): the pull request
  left out of this card.
- [check-seo-with-lighthouse](check-seo-with-lighthouse.md): why
  Lighthouse is used.
