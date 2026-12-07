# Watch the audit tools' versions

- **Created:** 2026-12-08
- **Status:** Open

## Why

The pipeline gets `cargo audit` and `cargo deny` as prebuilt programs,
with version and checksum pinned in the repository
([audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md)).
Dependabot does not watch such pins, so a newer version, perhaps one
that reads a newer format of the advisory database, would go unnoticed.

## What is known

- **Tailwind is pinned the same way**, and the daily job
  `check-pinned-versions` (`scripts/version-check/version_check.py`)
  asks GitHub for its latest release and opens an issue with the label
  `version-check` when there is a newer one.
- **Both tools publish their releases on GitHub**: `cargo deny` in
  `EmbarkStudios/cargo-deny`, `cargo audit` in `rustsec/rustsec`, whose
  release tags carry the tool's name (`cargo-audit/v0.23.0`), since the
  repository also releases other crates.

## Questions to answer

The ones known when the card was written; there may be more.

- **How the check reads the pinned versions**, without a second copy
  of them, as `scripts/get-tailwind.sh --version` gives Tailwind's.

## Dependencies

- [audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md):
  the pins this card watches.

## References

- [audit-rust-dependencies-in-the-pipeline](audit-rust-dependencies-in-the-pipeline.md):
  the card this one was cut from.
