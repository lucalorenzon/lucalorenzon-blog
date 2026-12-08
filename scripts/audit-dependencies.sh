#!/usr/bin/env bash
# Audits the Rust dependencies: known vulnerabilities with `cargo audit`, and
# licences, banned crates and sources with `cargo deny`.
#
# It is a script of its own, used both locally and by the pipeline's build job,
# so that the two can never run different checks. It owns the pinned versions
# and checksums of the two tools. Why it exists:
# docs/board/cards/audit-rust-dependencies-in-the-pipeline.md
#
# The tools are the prebuilt programs of each project's GitHub releases, pinned
# by version and checksum as Tailwind is (scripts/get-tailwind.sh): the project
# does not run third-party code at a moving version, and compiling them with
# `cargo install` would cost minutes on every run without a cache. A release
# archive already in target/tools is used, without touching the network, only
# if its checksum matches: a broken or tampered file (for example one restored
# from a cache) is removed and downloaded again. The program is unpacked only
# after that check, so an unverified program is never run.
#
# The two tools split the work so that nothing is checked twice:
#   cargo audit   compares Cargo.lock with the RustSec advisory database (it
#                 downloads it on each run). It fails on a vulnerability and,
#                 by default, only warns about crates no longer maintained or
#                 withdrawn.
#   cargo deny    checks only bans, licences and sources (deny.toml). Crates
#                 present in two versions are a warning; an unknown licence or
#                 an unknown registry or git source fails.
# Both always run, even if the first fails, so one run shows every problem.
#
# Usage:
#   scripts/audit-dependencies.sh                  run both checks
#   scripts/audit-dependencies.sh --print-audit    only get the pinned cargo
#                                                  audit (checksum checked) and
#                                                  print its path, the only
#                                                  line on stdout; runs no check
#
# --print-audit exists so that the version and checksum of cargo audit have a
# single source: the daily check of the advisories
# (scripts/rust-audit/rust_audit.py, why:
# docs/board/cards/audit-rust-dependencies-every-day.md) runs the same program
# as the build. Both read the advisories to accept from `.cargo/audit.toml`.
set -euo pipefail

# cargo audit publishes no checksum: this one was computed from the download
# on 2026-12-08, the first time the archive was fetched.
AUDIT_VERSION="0.23.0"
AUDIT_SHA256="4f01c74ed84b2dffd0b1d37012a62cdf2a92c96e25bdf8eec7fcc0d4d3eb7811"
AUDIT_URL="https://github.com/rustsec/rustsec/releases/download/cargo-audit%2Fv${AUDIT_VERSION}/cargo-audit-x86_64-unknown-linux-musl-v${AUDIT_VERSION}.tgz"

# cargo deny publishes a .sha256 file next to the archive: this value was
# checked against it on 2026-12-08.
DENY_VERSION="0.22.3"
DENY_SHA256="f035cdae94653ba549241b4ef9e442b35649e9f7f5c1ee462381571763a9ff8c"
DENY_URL="https://github.com/EmbarkStudios/cargo-deny/releases/download/${DENY_VERSION}/cargo-deny-${DENY_VERSION}-x86_64-unknown-linux-musl.tar.gz"

print_audit_only=0
case "${1-}" in
    "") ;;
    --print-audit) print_audit_only=1 ;;
    *)
        echo "usage: $0 [--print-audit]" >&2
        exit 2
        ;;
esac
if [[ $# -gt 1 ]]; then
    echo "usage: $0 [--print-audit]" >&2
    exit 2
fi

cd "$(dirname "${BASH_SOURCE[0]}")/.."

# Both projects publish one archive per platform; only this one is pinned.
if [[ "$(uname -s)" != "Linux" || "$(uname -m)" != "x86_64" ]]; then
    echo "error: this script supports only linux-x64 (found $(uname -s) $(uname -m))" >&2
    exit 1
fi

# Gets one tool: makes sure its archive in target/tools has the pinned
# checksum (downloading it if needed), unpacks it afresh and prints the path of
# its program. Arguments: name, version, checksum, url.
get_tool() {
    local name="$1" version="$2" sha256="$3" url="$4"
    local archive="target/tools/${name}-${version}.tar.gz"
    local actual

    mkdir -p target/tools
    if [[ -e "$archive" ]]; then
        actual="$(sha256sum "$archive" | cut -d' ' -f1)"
        if [[ "$actual" != "$sha256" ]]; then
            echo "${name} ${version} archive ${archive} has the wrong checksum (expected ${sha256}, got ${actual}): removing it and downloading again." >&2
            rm -f "$archive"
        fi
    fi

    if [[ ! -e "$archive" ]]; then
        echo "Downloading ${name} ${version}..." >&2
        if ! curl -fsSL --retry 6 --retry-delay 15 --retry-connrefused \
            --connect-timeout 30 --max-time 300 "$url" -o "${archive}.tmp" >&2; then
            rm -f "${archive}.tmp"
            echo "error: could not download ${name} ${version} from ${url} after several attempts. This is a network problem on the server's side, not a problem in the code: run the audit again later." >&2
            exit 1
        fi
        actual="$(sha256sum "${archive}.tmp" | cut -d' ' -f1)"
        if [[ "$actual" != "$sha256" ]]; then
            rm -f "${archive}.tmp"
            echo "error: ${name} ${version} checksum mismatch (expected ${sha256}, got ${actual})" >&2
            exit 1
        fi
        mv "${archive}.tmp" "$archive"
    fi

    # Unpacked afresh on every run, only from an archive checked above.
    rm -rf "target/tools/${name}-${version}"
    mkdir "target/tools/${name}-${version}"
    # Each archive holds one folder, named differently by the two projects.
    tar -xzf "$archive" -C "target/tools/${name}-${version}" --strip-components=1 --wildcards "*/${name}"
    echo "target/tools/${name}-${version}/${name}"
}

AUDIT="$(get_tool cargo-audit "$AUDIT_VERSION" "$AUDIT_SHA256" "$AUDIT_URL")"
if [[ "$print_audit_only" -eq 1 ]]; then
    echo "$AUDIT"
    exit 0
fi
DENY="$(get_tool cargo-deny "$DENY_VERSION" "$DENY_SHA256" "$DENY_URL")"

# set -e is off around the two checks, so both run and the exit status says
# whether either failed.
status=0

echo "== cargo audit ${AUDIT_VERSION}: known vulnerabilities ==" >&2
# The program is the one cargo runs as `cargo audit`; run by hand, it takes the
# subcommand's name as its first argument.
"$AUDIT" audit || status=1

echo "== cargo deny ${DENY_VERSION}: bans, licences and sources ==" >&2
# --locked: the check must not change Cargo.lock, it judges the one committed.
"$DENY" --locked check bans licenses sources || status=1

if [[ "$status" -ne 0 ]]; then
    echo "error: the audit of the Rust dependencies failed, see above" >&2
fi
exit "$status"
