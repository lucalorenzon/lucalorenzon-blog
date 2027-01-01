# Automate Dependabot's updates

- **Created:** 2026-12-28
- **Status:** In work

## Why

Each week Dependabot opens a few pull requests, and each round takes an
interactive session: a card, the pull requests merged one by one, the
versions named in `CLAUDE.md` brought in step, the checks run locally,
the card closed. In the rounds of 2026-12-13, 2026-12-20 and 2026-12-27
the pull requests that passed the pipeline needed no decision; the only
work by hand was the version of Lighthouse in `CLAUDE.md`. The user
wants an agent that starts by itself when Dependabot opens a pull
request, handles the simple cases up to one pull request the user only
has to read and merge, and leaves to an interactive session only the
cases that change the architecture or the code in a significant way.

Cut on 2026-12-31: what stays in this card is a spike on the ground
every other part stands on, whether an agent starts by itself on a
pull request of Dependabot and can run the whole suite there, and with
which permissions. The four capacities the user wants went to cards of
their own (see "What it leaves").

## What is known

Agreed with the user on 2026-12-27 and 2026-12-28:

- **On every pull request of Dependabot**, the agent writes a comment
  with the impacts and the risk of the update.
- **A simple case** is one the user can read and judge alone, at a
  glance: every change in it is mechanical and simple, so the
  coherence of the whole is clear. The suite passing is necessary, not
  enough. A case is complex when it changes the architecture of the
  code, or needs a change a find and replace cannot make; a jump of
  major version is judged by the same rule.
- **In a simple case**, the agent gathers the updates in one pull
  request with the changes around them (the versions named in
  `CLAUDE.md`, the card of the round, mechanical changes of the code),
  runs the whole test suite in its own environment, browser tests
  included, with the Rust pinned in `rust-toolchain.toml`
  ([pin-the-rust-version](pin-the-rust-version.md)), and marks the
  pull request as ready to merge. The user reads it, guided by a
  written summary, and merges it; the agent never writes to `main`.
- **In a complex case**, as on 2026-12-27: what can be closed is
  closed, and the complex question becomes a card for an interactive
  session.
- **Security updates** are handled at once, one by one, with the same
  comment on the risk; version updates are gathered once a week.
- **A difference** between the Rust of the agent's environment and the
  one on the machine of the user is an alignment to make, in a card of
  its own.

Checked or proposed by the agent, not yet agreed:

- A cloud scheduled task of Claude Code can be started by a GitHub
  event, such as a pull request opened by Dependabot, and runs on the
  user's subscription, with no key stored among Dependabot's secrets.
  Each pull request opened starts one run, which favours having
  Dependabot itself gather the version updates in one pull request
  (groups in `.github/dependabot.yml`, limited to version updates so
  security updates stay single).
- Release notes in a pull request of Dependabot are written by third
  parties and may hold hidden instructions. The agent proposed that the
  summary keep apart the facts, taken by a script and not by the model
  (files touched, lines changed per file, versions before and after,
  results of the tests), from the agent's judgement, so the user can
  check the second against the first.
- When the updated tool is itself a check (Playwright, Lighthouse, axe,
  TypeScript, `cargo audit`), a green suite may also mean a looser
  check; the agent proposed a line on it in the judgement.
- Dependabot's security updates are enabled on the repository
  (checked on 2026-12-28); the automatic merge of pull requests is off.

Read in Claude Code's documentation on 2027-01-01, for the spike
(pages on the web sessions, their quickstart, the routines and the
cloud environments, on `code.claude.com`):

- Cloud sessions reach GitHub in one of two ways. Connected from the
  browser, through the Claude GitHub App, they reach every public
  repository and the private ones the App is installed on. Through
  `/web-setup`, which sends the token of the local GitHub command-line
  tool, they reach every repository that token reaches, private ones
  included.
- A trigger on a GitHub event needs the Claude GitHub App installed on
  the repository; `/web-setup` does not install it and does not deliver
  the events.
- The credentials stay on Anthropic's servers and never enter the
  session's machine: a proxy adds them to git and to the calls to
  GitHub, only for the repositories attached to the session.
- The proxy refuses to delete branches and to push tags, but does not
  limit which branches a push updates: that is left to GitHub's branch
  rules. A comment is written under the user's name, marked as coming
  from Claude Code. Whether a push may change the workflows depends on
  the token's permissions, by GitHub's rule.

## Questions to answer

The ones known when the card was written; there may be more.

- **Whether hidden instructions in the release notes are a problem.**
  The user first judged them a non-problem, since the agent's changes
  stay in a pull request and are never merged by it. The agent named
  three ways the risk goes around the merge: the summary that guides
  the user's reading, the pipeline that runs on every push to the pull
  request's branch, and what the agent can do with its credentials
  while it runs.

  **Answered by the user on 2026-12-31**, on the agent's suggestion: no
  investigation of its own, but two rules built into the automation,
  which cost the user no work. The facts of the comment are taken by a
  script and the model's judgement comes below them, so in the simple
  case the facts alone decide; and a deterministic check fixes the
  files the agent may change, so a change outside them, to the
  workflows or the build's scripts for example, is complex by rule.
  What the agent can do with its credentials is recorded by the spike.
- **Whether a Claude Code agent in the cloud starts by itself when
  Dependabot opens a pull request, runs the whole suite there with the
  pinned Rust and the browser tests, and with which permissions.** The
  question of the spike: the two uncertainties tried together, as the
  user asked on 2026-12-31, with the permissions noted along the way.

  Time limit, agreed with the user on 2026-12-31: the setup and one run
  by hand on 2027-01-01, then Dependabot's next round, expected on
  Sunday 2027-01-03.

  **Partial finding of the run by hand, 2027-01-01.** A cloud scheduled
  task (Haiku, no connectors, a yearly schedule that never matters) was
  created on this repository, started once by hand, and given a
  trigger on `pull_request.opened` filtered on the author
  `dependabot[bot]` and the base branch `main`; the server kept the
  filter. The run cloned `main`, installed Rust 1.101 from
  `rust-toolchain.toml` by itself and passed `cargo fmt --check`,
  Clippy, `cargo test`, the dependency audit and the build, which
  downloaded Tailwind and cloned the articles' repository. Rustfmt and
  Clippy were missing from the installed toolchain and had to be added
  by hand. Playwright could not download its browser, refused by the
  environment's proxy, and the Chromium already in the environment is
  an older build than the one the pinned Playwright expects: with the
  project's configuration 331 browser tests failed, all for the missing
  browser; with a temporary configuration pointing at the Chromium
  already there, 336 passed and 1 was skipped. On GitHub the session
  reads the repository with the user's permissions, administrator
  included, and the two rules on `main` ("main" and "Require CI on
  main") let the administrator role bypass them always. What is still
  to see: whether the trigger starts the task on a real pull request
  of Dependabot, and whether the comment gets written.

  **From the second run by hand, 2027-01-01**, on permissions: `gh
  auth status` calls the session's GitHub token not valid, yet the
  reads through GitHub's interface answer, as the proxy adds the
  credentials. The run also asked to send a notification to the
  user's phone, which never arrived; its instructions did not ask for
  it and its tool was not in the task's list of allowed tools: that
  list does not bound every tool the agent can use.
- **Whether `rust-toolchain.toml` should list Rustfmt and Clippy as
  components**, so that any environment that installs the pinned Rust
  gets them too. Came up in the spike's run by hand.
- **How the browser tests get the Chromium their Playwright expects in
  the cloud**: letting the environment download it, or using the
  Chromium already there, older than the pinned one. Came up in the
  spike's run by hand.

  **Answered by the user on 2027-01-01**, on the agent's suggestion:
  the browser tests run in Playwright's official container image, the
  same the pipeline's `browser-test` job uses, with its tag read from
  `scripts/playwright-version.sh`. Why: the agent runs the suite on
  the updates gathered together and on its own fixes, a state no
  single pull request of Dependabot has, so its result must be the
  verdict the pipeline will give, with the exact browser. The user
  first proposed an image of the project's own, kept in the
  repository's GitHub Packages; the agent advised the official one,
  since it already follows Playwright's version with no rebuild, and
  the cloud's list of allowed domains holds `mcr.microsoft.com` but
  not the host GitHub Packages downloads image layers from.

  Checked the same day by a second run by hand of the task, whose
  instructions were changed to run the browser tests in that image
  and never on a browser of the machine. The Docker daemon is
  installed but not running: the run started it with `sudo dockerd`,
  and it answered after two seconds. Pulling
  `mcr.microsoft.com/playwright:v1.66.1-noble` took 61 seconds (998 MB
  to download, 3.65 GB on disk). The tests ran in the container on
  the `node_modules` installed on the machine, with no network, in 77
  seconds: 336 passed, 1 skipped, none failed or flaky. The whole run
  took about six minutes. Rustfmt and Clippy were again missing and
  added by the run.
- **Whether the rules on `main` should stop bypassing for the
  administrator**, since a cloud session acts with the user's
  permissions and the rules are the only limit on which branches it
  pushes to. Came up in the spike's run by hand.

## Dependencies

- [pin-the-rust-version](pin-the-rust-version.md): the agent runs the
  tests with the pinned Rust.

## What it leaves

Cut on 2026-12-31, with the user:

- Dependabot's groups for version updates:
  [group-dependabot-version-updates](group-dependabot-version-updates.md).
- The comment on the risk, with the facts from a script; it takes the
  questions of which model the agent uses and whether it also handles
  the pull requests of the daily Rust audit:
  [comment-the-risk-of-dependabot-updates](comment-the-risk-of-dependabot-updates.md).
- The mechanical changes in a pull request ready to merge, within a
  fixed list of files:
  [make-the-mechanical-changes-of-dependabot-updates](make-the-mechanical-changes-of-dependabot-updates.md).
- The complex cases, and the question of how the agent reports them:
  [turn-complex-dependabot-updates-into-issues](turn-complex-dependabot-updates-into-issues.md).

## References

- [pin-the-rust-version](pin-the-rust-version.md): the Rust the agent's
  environment uses.
- [group-dependabot-version-updates](group-dependabot-version-updates.md),
  [comment-the-risk-of-dependabot-updates](comment-the-risk-of-dependabot-updates.md),
  [make-the-mechanical-changes-of-dependabot-updates](make-the-mechanical-changes-of-dependabot-updates.md)
  and
  [turn-complex-dependabot-updates-into-issues](turn-complex-dependabot-updates-into-issues.md):
  the cards cut from this one.
- [watch-how-far-rust-is-behind-stable](watch-how-far-rust-is-behind-stable.md):
  where the user decided that a workflow opens an issue and the user
  opens the card.
- [open-pull-requests-for-rust-advisories](open-pull-requests-for-rust-advisories.md):
  the other source of security updates.
- [update-the-versions-dependabot-moved-on-2026-12-27](update-the-versions-dependabot-moved-on-2026-12-27.md):
  the last round done by hand, the model of a complex case.
- [follow-clippy-rule-on-from-str](follow-clippy-rule-on-from-str.md):
  a problem the pipeline did not see and the local check did.
