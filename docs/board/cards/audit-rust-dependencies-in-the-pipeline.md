# Audit Rust dependencies in the pipeline

- **Created:** 2026-12-07
- **Status:** Closed
- **Closed:** 2026-12-08

## Why

On 2026-12-07, `cargo audit` run by hand on the lock file found three
known vulnerabilities, two in `serde_json` 1.0.154 and one in `url`
2.5.8, and a version withdrawn from crates.io, `pin-project-lite`
0.2.17. Nothing had reported them: GitHub had no open Dependabot alert
for them, and the pipeline does not run `cargo audit`. They were
removed by updating the lock file
([update-every-dependency-in-the-rust-lock-file](update-every-dependency-in-the-rust-lock-file.md)),
but only because the agent happened to look. Without a check, the next
vulnerability is found only by chance, or not at all.

## What is known

Checked by the agent on 2026-12-07.

- **`cargo audit`** compares `Cargo.lock` with the RustSec advisory
  database, a public git repository it downloads on each run. Version
  0.23.0 is installed locally. By default it fails on a vulnerability
  and only warns about crates no longer maintained or withdrawn.
- **One warning is there today and has no fix**: `paste` is no longer
  maintained (RUSTSEC-2024-0436); it comes in through Leptos.
- **The pipeline has two places a check can live.**
  `.github/workflows/build.yml` runs on every push and pull request
  that touches code; `.github/workflows/daily.yml` runs once a day on a
  schedule, and its job `check-pinned-versions` already turns findings
  into issues with the label `version-check` instead of failing.
- **Every action in the workflows is pinned by commit**, and the
  Tailwind tool by version and checksum: the project does not run
  third-party code at a moving version.
- **Neither `cargo audit` nor `cargo deny` runs in the pipeline today**,
  and neither did since the restart of 2026-10-26. The previous site,
  on the branch `old_main`, had a `deny.toml` (an allowlist of
  licences and two ignored advisories, for `paste` and
  `proc-macro-error2`), and its pipeline left `cargo audit` out on
  purpose, because it already failed on a vulnerability in `h2`.
- **Why Dependabot did not report the three vulnerabilities**: GitHub's
  advisory database, which Dependabot's alerts read, had no advisory
  for `serde_json` or `url` in the Rust ecosystem on 2026-12-07, while
  RustSec had them. GitHub's dependency graph does see both crates, so
  the gap is in the database, not in what Dependabot looks at.
  Vulnerability alerts and Dependabot's security updates are both
  enabled.
- **`cargo deny check` with the old `deny.toml`**, tried on today's
  lock file on 2026-12-07 (version 0.22.3 is installed locally):
  advisories, bans and sources pass; licences fail on one crate,
  `encoding_rs` 0.8.44, whose licence includes BSD-3-Clause, not in the
  old allowlist; it comes in through `encoding_rs_io`, which
  serde-saphyr, a direct dependency, pulls in. Both ignored advisories are no longer reported, so
  their entries are unused.
- **`cargo deny check` with its defaults and only the allowlist of
  licences plus BSD-3-Clause** passes on today's lock file (tried on
  2026-12-07). It reports four crates present in two versions each
  (`syn`, `thiserror`, `thiserror-impl`, `convert_case`) as warnings,
  which do not fail it, and does not report `paste`, which
  `cargo audit` reports as no longer maintained.
- **The dependencies of `end2end/`** (Playwright, Lighthouse, axe,
  TypeScript) are not covered by `cargo audit`; `npm audit` would cover
  them. The user asked for `cargo audit`.

## Questions to answer

The ones known when the card was written; there may be more.

- **When the check runs.** A vulnerability can enter in two ways: a
  change to the lock file, or a new advisory published for a version
  the lock file already holds, with no change in the repository. A
  check on push sees only the first; a scheduled check sees the
  second, but only after the change has landed.

  **Answered by the user on 2026-12-07.** Both. The user expected
  Dependabot to cover this, and remembered `cargo audit` and
  `cargo deny check` as already part of the pipeline: whichever is
  missing has to be put back. The agent found neither in the current
  workflows (see "What is known").
- **Whether both tools run, or `cargo deny` alone.** `cargo deny check
  advisories` reads the same RustSec database as `cargo audit`;
  `cargo deny` also checks licences, banned crates and sources.

  **Answered by the user on 2026-12-07.** `cargo deny` alone: running
  both would check the vulnerabilities twice, with two configurations
  to keep in line.

  **Changed by the user on 2026-12-07.** Both tools, each on its own
  part: `cargo audit` checks the vulnerabilities, and `cargo deny`
  checks licences, banned crates and sources only
  (`cargo deny check bans licenses sources`), so nothing is checked
  twice.
- **What `cargo deny` does with a crate from an unknown source.** The
  agent first told the user that it fails by default; reading the
  source of `cargo deny` 0.22 on 2026-12-08 showed that an unknown
  registry or git repository only gives a warning.

  **Answered by the agent on 2026-12-08, correcting its own mistake.**
  `deny.toml` sets `unknown-registry` and `unknown-git` to `deny`, so
  the check does what the user was told when choosing.
- **Which licences the dependencies may have**, if `cargo deny` checks
  them: the old allowlist, or the old one with BSD-3-Clause, which
  today's tree needs.

  **Answered by the user on 2026-12-07.** The old allowlist with
  BSD-3-Clause, for every crate. It is a permissive licence approved
  by the Open Source Initiative like the others; the agent had noted
  that an exception for `encoding_rs` alone would instead stop the
  build at the next crate under it.
- **What makes the check fail**: `cargo deny`'s defaults, or stricter
  or looser rules.

  **Answered by the user on 2026-12-07.** A vulnerability fails it;
  crates in two versions and crates no longer maintained give a
  warning. These are the defaults of both tools: `cargo audit` fails
  on a vulnerability and warns about a crate no longer maintained or
  withdrawn, and `cargo deny` warns about crates in two versions.
- **How a warning reaches the user.** A warning that stays in the log
  of a green run is read by nobody.

  **Answered by the user on 2026-12-07.** By email. Of the two ways
  GitHub sends one, the user chose an issue for each new finding of
  the daily check, as `check-pinned-versions` does, over a failed run:
  a mail when a finding appears, not every day for the same one, such
  as `paste`. The same holds for a vulnerability the daily check finds;
  in `build.yml` a vulnerability fails the build, and warnings stay in
  the log, since the daily check collects them within a day. The run
  fails, and so mails, only when the check itself cannot run.
- **How the pipeline gets `cargo audit` and `cargo deny`**, at a fixed
  version, like everything else it runs.

  **Answered by the user on 2026-12-07.** As for Tailwind: the
  prebuilt programs from each project's GitHub releases, version and
  checksum pinned in the repository. The agent had also offered
  `cargo install --locked` of a fixed version (no checksum to keep, but
  minutes of compiling without a cache) and each project's ready-made
  action pinned by commit (simplest to write, but another third party
  deciding how the tool is fetched). Dependabot does not watch these
  pins, as it does not watch Tailwind's.
- **Whether `npm audit` for `end2end/` belongs here** or in a card of
  its own.

  **Answered by the user on 2026-12-08.** In a card of its own, in the
  backlog: [audit-the-browser-tests-dependencies](audit-the-browser-tests-dependencies.md).
- **How much of this goes in one card.** Together, the answers touch a
  new script, `build.yml`, `daily.yml`, the check of the pinned
  versions with its issues, and a new `deny.toml`.

  **Answered by the user on 2026-12-08.** Cut it: this card keeps the
  check on every push, which is usable on its own; the rest goes to
  new cards (see "What it leaves").

## Acceptance tests

Agreed with the user on 2026-12-08.

1. On today's lock file the check passes; the warnings on `paste` and
   on the four crates in two versions show in the log and do not fail
   it.
2. With the lock file from before
   [update-every-dependency-in-the-rust-lock-file](update-every-dependency-in-the-rust-lock-file.md)
   (`serde_json` 1.0.154, `url` 2.5.8), `cargo audit` fails naming the
   three advisories, and the build in `build.yml` fails.
3. With BSD-3-Clause taken out of the allowlist in `deny.toml`,
   `cargo deny` fails naming `encoding_rs`.
4. A dependency taken from a git repository instead of crates.io makes
   `cargo deny` fail.
5. The script that fetches the two tools refuses a file with a wrong
   checksum, fetches it again, and uses only the pinned versions:
   `cargo audit` 0.23.0 and `cargo deny` 0.22.3.
6. The same check runs locally, with the command written in
   `README.md`.
7. The pipeline on `main` passes with the check in place, and the
   snapshot of the site is made only if the check passed too.

## Recap

The Rust dependencies are audited on every build, locally and in the
pipeline, since 2026-12-08.

- **The check** (`4b7635a`): `scripts/audit-dependencies.sh` fetches
  `cargo audit` 0.23.0 and `cargo deny` 0.22.3 as prebuilt programs
  pinned by checksum, keeps them in `target/tools/`, runs both even if
  the first fails, and fails if either does. `cargo audit` checks the
  known vulnerabilities; `cargo deny` checks bans, licences and
  sources only, with the settings in `deny.toml`: the old allowlist of
  licences plus BSD-3-Clause, unknown registries and git sources
  denied. The check is a step of the `build` job in `build.yml`, so
  the snapshot of the site, which needs that job, is made only when
  the check passes. `README.md` gives the command to run it locally,
  and `CLAUDE.md` lists the tools and the script.
- **Acceptance tests 1 to 6** were checked by hand on 2026-12-08, as
  the commit says: the check passes on the lock file of that day with
  the warnings on `paste` and on the four crates in two versions; it
  fails on the lock file from before `8c38ee3` naming the three
  advisories, without BSD-3-Clause naming `encoding_rs`, and with a
  dependency taken from a git repository; an archive with a wrong
  checksum is downloaded again.
- **Acceptance test 7** passed on 2026-12-08 with the first run on
  `main` that held the check (the build of `f6ed465`): every job
  passed, the log of the `build` job shows the warning on `paste`
  (RUSTSEC-2024-0436) and ends `cargo deny` with "bans ok, licenses
  ok, sources ok", and the snapshot of that commit was kept in the
  `snapshot` Release.

## Cautions

- **Dependabot is not enough for Rust.** On 2026-12-07 GitHub's
  advisory database, which Dependabot's alerts read, lacked advisories
  that RustSec had. The check in the build reads RustSec, but only
  when the code changes: a new advisory for a version already in the
  lock file waits for the daily check, still to be built.
- **A warning in the log of a green run is read by nobody.** Until the
  daily check opens an issue for each new finding, the warning on
  `paste`, and any new one, stays in the log only.
- **Nobody watches the two tools' versions yet.** Dependabot does not
  follow pins written in a script, as with Tailwind; a new version is
  noticed only by hand until its card is done.
- **`cargo audit` downloads the RustSec database on every run.** The
  build needs to reach GitHub for it, as it already does for the
  articles.

## What it leaves

- The daily check, with an issue for each new finding, and the
  question whether issues reach the user by email:
  [audit-rust-dependencies-every-day](audit-rust-dependencies-every-day.md).
- Watching the versions of the two tools, which Dependabot does not:
  [watch-the-audit-tools-versions](watch-the-audit-tools-versions.md).
- `npm audit` for `end2end/`:
  [audit-the-browser-tests-dependencies](audit-the-browser-tests-dependencies.md).

## References

- [update-every-dependency-in-the-rust-lock-file](update-every-dependency-in-the-rust-lock-file.md):
  the update that found the vulnerabilities by hand.
- [audit-rust-dependencies-every-day](audit-rust-dependencies-every-day.md),
  [watch-the-audit-tools-versions](watch-the-audit-tools-versions.md),
  [audit-the-browser-tests-dependencies](audit-the-browser-tests-dependencies.md):
  the cards cut from this one.
