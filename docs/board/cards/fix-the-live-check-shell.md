# Fix the shell of the live check's sitemap step

- **Created:** 2026-11-22
- **Status:** Open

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
- **The fix can be proved only by a publication**, since the job runs
  only when a version tag is pushed. Re-running the failed job would
  run the workflow of the tagged commit, which still holds the error.

## Questions to answer

The ones known when the card was written; there may be more.

- **Which of the two ways out**: drop `pipefail` from the step, or
  give the step `shell: bash`, or the whole job a default shell, so a
  later step does not fall into the same trap.
- **How to prove the fix before the next version**: wait for the next
  publication, or find a way to run the job without publishing.
- **Whether a check could have caught it**: whether actionlint, in its
  card, knows that a container changes the default shell.

## References

- [Check the workflows with actionlint](lint-workflows-with-actionlint.md):
  the check that might catch this kind of error in the pipeline.
- [Separate the build from the deploy](separate-build-from-deploy.md):
  the card that set up the deploy workflow and its live check.
