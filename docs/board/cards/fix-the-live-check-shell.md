# Fix the shell of the live check's sitemap step

- **Created:** 2026-11-22
- **Status:** Closed
- **Closed:** 2026-11-22

## Why

Version 0.12.0 was published on 2026-11-22, and the browser test on
the published site never ran. In the deploy workflow,
`.github/workflows/deploy.yml`, the job `verify-live` stopped at its
step "Keep only the sitemap of the built site", before the tests:

```
set: Illegal option -o pipefail
```

The job runs inside Playwright's container, where a `run` step uses
`sh` by default, not `bash`; `sh` does not know `pipefail`. Left as it
is, every publication ends with the live check failed and the
published site untested, and a real failure on the live site would
look the same as this one.

## What is known

- **Where the step came from.** It was added on 2026-11-09 by commit
  `5cc93a7`, when the tests started taking the pages to check from the
  build's sitemap. The previous version, 0.11.0, was published on
  2026-11-07, before it, so 0.12.0 is the first publication that ran
  the step. Checked by the agent with `git log` and `git blame`.
- **It is the only such step.** Among the jobs that run in a container
  (`browser-test` in `build.yml`, `verify-live` in `deploy.yml`), this
  is the only step that sets `pipefail`. Checked by the agent on
  2026-11-22 by searching both workflows.
- **The step has no pipe.** It makes a folder and copies one file, so
  `pipefail` protects nothing there; `set -eu` would be enough. Giving
  the step `shell: bash` is the other way out, since the container
  has `bash`.
- **Version 0.12.0 was checked by hand.** The same browser tests were
  run from the agent's machine against the public address, on
  2026-11-22, with the sitemap of the published site's zip, by a
  sub-agent (Claude Haiku 5.5): 319 passed, none failed, 13 skipped.
  Every skip is one the tests declare for a live run, such as the
  checks that walk the build's folder of pages.
- **A local shell does not reproduce the error.** On the agent's
  machine, `/bin/sh` is dash 0.5.12-12ubuntu3, which accepts
  `set -o pipefail`; the container's dash refused it. Only the
  container's image reproduces it faithfully. ShellCheck 0.11.0, run
  on the step's script as `sh`, warns about it (SC3040, "In POSIX sh,
  set option pipefail is undefined"). Checked by the agent on
  2026-11-22.
- **The fix can be proved only by a publication**, since the job runs
  only when a version tag is pushed. Re-running the failed job would
  run the workflow of the tagged commit, which still holds the error.
  Corrected on 2026-11-22: the step alone can be proved earlier, run in
  the job's image with Docker, as was done (see "Recap"); the whole job
  is proved only by a publication.

## Questions to answer

The ones known when the card was written; there may be more.

- **Which of the two ways out**: drop `pipefail` from the step, or
  give the step `shell: bash`, or the whole job a default shell, so a
  later step does not fall into the same trap.

  **Answered by the user on 2026-11-22.** Give `shell: bash` to that
  step only. The step keeps its `set -euo pipefail`, written as in the
  other steps, and the job keeps the default shell of its container,
  with no rule of its own for a reader to know.
- **How to prove the fix before the next version**: wait for the next
  publication, or find a way to run the job without publishing.

  **Answered by the user on 2026-11-22.** Run the step by hand in the
  image the job uses, with Docker, before and after the fix. The result
  is in "Recap".
- **Whether a check could have caught it**: whether actionlint, in its
  card, knows that a container changes the default shell.

  **Answered in part by the agent on 2026-11-22.** ShellCheck, which
  actionlint runs on the `run:` steps, warns about the step when it
  reads it as `sh` (see "What is known"). Whether actionlint gives
  ShellCheck `sh` for a step in a container was not checked: it goes
  to the actionlint card (see "What it leaves").

## Recap

The step "Keep only the sitemap of the built site" of the job
`verify-live`, in `.github/workflows/deploy.yml`, runs with
`shell: bash`, and a comment above it says why and points to this
card. Its script is unchanged, and so is the rest of the job.

### How the fix was proved

The step was run by hand, by the user, in the image the job uses,
`mcr.microsoft.com/playwright:v1.65.1-noble` (Ubuntu 24.04.5, dash
0.5.12-6ubuntu5), on 2026-11-22. A script of the agent read the step
from the workflow twice, from the last commit before the fix and from
the fixed file, and ran each version the way GitHub Actions runs a step
in a container: `sh -e` when the step names no shell,
`bash --noprofile --norc -eo pipefail` for `shell: bash`. Each ran in an
empty folder holding only a built site's sitemap.

- Before the fix: `set: Illegal option -o pipefail`, exit code 2, the
  sitemap not copied; the same error as the publication of 0.12.0.
- After the fix: exit code 0, the sitemap copied.

The script was a temporary file of the session and was not kept.

## Cautions

- **The fix is proved on the image, not yet on GitHub.** The first
  publication after this card is the first to run the fixed step: its
  job `verify-live` has to be read, to see that the browser tests ran.
- **A test on a local shell can pass for the wrong reason.** A newer
  dash, such as the one on the agent's machine, accepts `pipefail`, so
  a step that fails in the container may pass locally. A step of a job
  that runs in a container is tried in that container's image.

## What it leaves

- Whether actionlint knows that a step in a container runs with `sh`,
  and so would have caught this error: a question added to the
  actionlint card
  ([card](lint-workflows-with-actionlint.md)).

## References

- [Check the workflows with actionlint](lint-workflows-with-actionlint.md):
  the check that might catch this kind of error in the pipeline.
- [Separate the build from the deploy](separate-build-from-deploy.md):
  the card that set up the deploy workflow and its live check.
