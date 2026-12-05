# Fix the editor checks' findings in the screen reader scripts

- **Created:** 2026-12-05
- **Status:** Closed
- **Closed:** 2026-12-05

## Why

While the robots list's pin was moved
([card](move-the-robots-list-pin-to-december.md)), the agent ran
`basedpyright` on the project's Python scripts. With the mode Zed uses
by default, `standard`, the editor in which the project's Python is
checked, it reports three errors in `scripts/screen-reader/`; the user
saw them in Zed too. One of them is a real failure, the other two hide
nothing at run time but leave the editor showing errors, so a new error
in the same file would go unnoticed among them.

## What is known

Checked by the agent on 2026-12-05:

- `scripts/screen-reader/record.py`, line 142: the description of the
  command line is taken from the module's docstring, `__doc__`. Python
  run with `-OO` removes docstrings, `__doc__` is then `None`, and the
  program stops with `AttributeError: 'NoneType' object has no attribute
  'split'`; reproduced with `python3 -OO scripts/screen-reader/record.py
  --help`. The other scripts write their description as a plain string,
  the fix taken for the same error in the sitemap's card
  ([card](add-sitemap.md)).
- `scripts/screen-reader/check.py`, lines 217 and 219: `find_docker`
  calls `fail` when there is no usable Docker command, and `fail` ends
  the program; but `fail` is declared as returning `None`, so the
  checker believes the code goes on with a command that may be `None`.
  At run time nothing is wrong.
- The command line `basedpyright`, with no configuration, uses its
  strictest mode, `recommended`, and reports many more errors and
  warnings in every script. The project's checks have always used the
  editor's mode, so those are not this card's subject.

## Questions to answer

The ones known when the card was written; there may be more.

- **Does the project check its Python with `basedpyright`'s strictest
  mode?** The agent first reported 14 errors in `scripts/robots-list/`,
  found by that mode, as errors of the project.

  **Answered by the user on 2026-12-05.** No: the user checked in Zed
  that `scripts/robots-list/robots_list.py` shows none of them, while
  `scripts/screen-reader/check.py` shows its errors. The editor's mode
  stays the reference.

- **Do `ruff`'s findings in the same folder go into a card of their
  own?** While this card was in work, `ruff` 0.17.6, the version Zed
  installs, reported findings in `scripts/screen-reader/` that were
  there before it, while the project's other scripts pass: a first line
  `#!` in `check.py` and `record.py`, which are not executable
  (`EXE001`); `wave.open` in `record.py` used without `with`
  (`SIM115`); and three files its formatter would change. The third
  acceptance test, which expected no finding, did not hold.

  **Answered by the user on 2026-12-05.** No, they are fixed here.
  Small problems like these come out from time to time, and they are
  fixed in coarse batches: when one is found, as many as possible are
  taken on together and fixed, instead of filling the backlog with a
  card for each.

## Acceptance tests

Asked by the user on 2026-12-05, "fix them now":

- A unit test runs `record.py --help` with `python3 -OO` and expects it
  to end without error; it fails before the fix and passes after.
- `basedpyright` in `standard` mode reports no error in `check.py` and
  `record.py`.
- The unit tests of `scripts/screen-reader/` pass, and `ruff` finds
  nothing there, neither in its check nor in its formatter's.

## Recap

Done in the commit that closes this card, on 2026-12-05:

- `record.py` writes its command line's description as a plain string,
  the first sentence of its docstring, instead of reading `__doc__`.
  The new unit test `test_help_works_when_docstrings_are_stripped`, in
  `test_record.py`, runs `record.py --help` with `python3 -OO`: it
  failed before the change, with the `AttributeError`, and passes after.
- `fail` in `check.py` is declared as `NoReturn`, so the checker knows
  the program ends there; nothing changes at run time.
- The first line `#!` is gone from `check.py` and `record.py`: both are
  always run as `python3 <file>`, in the README and in the container,
  like the project's other scripts, which have none.
- `record.py` opens the WAV file with `with`, as `SIM115` asks. The
  behaviour does not change: the file was already closed in the
  `finally` block, also when the program is stopped; the `with` makes
  its closing safer. It is now closed after the recording process is
  stopped, not before. The recording loop only moved one level in,
  which an editor's diff shows as new lines; `git diff -w` shows the
  real change.
- `ruff format` rewrote the folder's files. Their syntax trees, compared
  before and after, are identical in `test_check.py` and differ in the
  other files only by the changes above.
- The fix skill's separate fix record was not written: in this project
  the card is the record.

### What was checked

The 38 unit tests of `scripts/screen-reader/` pass; `ruff check` and
`ruff format --check` find nothing; `basedpyright` in `standard` mode
reports no error in `check.py` or `record.py`. The only errors it still
reports in the project's scripts are imports of a test's own module,
which the command line run used here does not resolve and the editor
does.

The screen reader check with Orca, the only run of `record.py`'s
recording, was not run: the change to it leaves its behaviour as it
was.

## References

- [move-the-robots-list-pin-to-december](move-the-robots-list-pin-to-december.md):
  the card during which the errors were found.
- [add-sitemap](add-sitemap.md): the same error with a docstring, fixed
  in the sitemap's Python step.
- [run-screen-reader-check-on-demand](run-screen-reader-check-on-demand.md):
  the card that wrote the screen reader check.
