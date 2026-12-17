#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["httpx>=0.28", "idna>=3.10"]
# ///
# ABOUTME: Refresh rules/rules.toml from the Public Suffix List ICANN section, kept to the IANA root zone.
# ABOUTME: Run via `uv run ingest/psl.py [--dry-run] [--force]`. Bumps [meta] psl_* and root_version.
from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import httpx
import idna
import rules_io

URL = "https://publicsuffix.org/list/public_suffix_list.dat"
ROOT_URL = "https://data.iana.org/TLD/tlds-alpha-by-domain.txt"
RULES = Path(__file__).resolve().parent.parent / "rules" / "rules.toml"

_VERSION_RE = re.compile(r"^//\s*VERSION:\s*(?P<v>\S+)")
_COMMIT_RE = re.compile(r"^//\s*COMMIT:\s*(?P<c>[0-9a-f]+)", re.IGNORECASE)
_ROOT_VERSION_RE = re.compile(r"^#\s*Version\s+(?P<v>\d+)")

# The PSL lists these ccTLDs only as `*.<tld>`: every second-level name is a
# suffix and registrations happen one level down. The PSL does not say which
# second-level labels exist, so they are listed here, each one checked to
# exist in the TLD's own nameservers. For np the list is the registry's own
# (register.com.np); np also delegates a few other second-level names.
SECOND_LEVELS: dict[str, list[str]] = {
    "ck": ["biz", "co", "edu", "gen", "gov", "net", "org"],
    "er": ["com", "edu", "gov", "ind", "mil", "net", "org"],
    "fk": ["ac", "co", "gov", "net", "org"],
    "jm": ["com", "edu", "gov", "mil", "net", "org"],
    "mm": ["biz", "com", "edu", "gov", "mil", "net", "org", "per"],
    "np": ["com", "coop", "edu", "gov", "info", "mil", "name", "net", "org"],
    "pg": ["ac", "com", "edu", "gov", "mil", "net", "org"],
}


def fetch(url: str) -> str:
    response = httpx.get(url, timeout=30.0, follow_redirects=True)
    response.raise_for_status()
    return response.text


def parse_header(text: str) -> tuple[str, str]:
    version = ""
    commit = ""
    for line in text.splitlines():
        if not version and (m := _VERSION_RE.match(line)):
            version = m.group("v")
        if not commit and (m := _COMMIT_RE.match(line)):
            commit = m.group("c")
        if version and commit:
            break
    return version, commit


def to_ascii(suffix: str) -> str:
    """The suffix in A-label form.

    The PSL writes IDN suffixes as Unicode, but every lookup arrives already
    IDNA-encoded, so zones are stored as A-labels or they can never match.
    """
    if suffix.isascii():
        return suffix
    return ".".join(
        idna.encode(label, uts46=True, transitional=False).decode("ascii")
        for label in suffix.split(".")
    )


def parse_root(text: str) -> tuple[str, set[str]]:
    """The IANA root zone list's version and its TLDs, lowercased.

    Raises ValueError on a list without its version header or without TLDs, so
    a bad download can never empty the zone list.
    """
    lines = text.splitlines()
    match = _ROOT_VERSION_RE.match(lines[0]) if lines else None
    if match is None:
        raise ValueError("IANA root zone list has no version header")
    tlds = {line.strip().lower() for line in lines[1:] if line.strip()}
    if not tlds:
        raise ValueError("IANA root zone list has no TLDs")
    return match.group("v"), tlds


def _icann_rules(text: str) -> list[str]:
    """The rule lines of the PSL ICANN section, lowercased, comments dropped."""
    in_section = False
    out: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if "===BEGIN ICANN DOMAINS===" in stripped:
            in_section = True
            continue
        if "===END ICANN DOMAINS===" in stripped:
            break
        if not in_section or not stripped or stripped.startswith("//"):
            continue
        out.append(stripped.lower())
    return out


def parse_icann(text: str) -> list[str]:
    """Every ICANN suffix, in PSL order, with known wildcards expanded to their second levels."""
    out: list[str] = []
    for rule in _icann_rules(text):
        if rule.startswith("!"):
            continue
        if rule.startswith("*."):
            parent = rule[2:]
            out.extend(f"{label}.{parent}" for label in SECOND_LEVELS.get(parent, []))
            continue
        out.append(to_ascii(rule))
    return out


def unmapped_wildcards(text: str) -> list[str]:
    """Parents of `*.` rules with no entry in SECOND_LEVELS: no zone covers names under them."""
    return [
        rule[2:]
        for rule in _icann_rules(text)
        if rule.startswith("*.") and rule[2:] not in SECOND_LEVELS
    ]


def tld(suffix: str) -> str:
    """The suffix's top-level label in A-label form."""
    return to_ascii(suffix.rsplit(".", 1)[-1])


def removed_zones(zones: dict, root: set[str]) -> list[str]:
    """Zones whose TLD is no longer in the IANA root, in file order."""
    return [name for name in zones if tld(name) not in root]


def renames(zones: dict) -> dict[str, str]:
    """Existing zones stored under a Unicode name, mapped to their A-label form."""
    out: dict[str, str] = {}
    for name in zones:
        if name.isascii():
            continue
        encoded = to_ascii(name)
        if encoded not in zones:
            out[name] = encoded
    return out


def new_suffixes(
    zones: dict, renamed: dict[str, str], suffixes: list[str], root: set[str]
) -> list[str]:
    """Suffixes from the PSL under a root TLD and not already present as zones, in PSL order."""
    known = set(zones) | set(renamed.values())
    return [suffix for suffix in suffixes if suffix not in known and tld(suffix) in root]


def already_current(data: dict, version: str, commit: str, root_version: str) -> bool:
    meta = data.get("meta")
    if meta is None:
        return False
    return (
        str(meta.get("psl_version", "")) == version
        and str(meta.get("psl_commit", "")) == commit
        and str(meta.get("root_version", "")) == root_version
    )


def _report(sign: str, items: list[str]) -> None:
    for item in items[:20]:
        sys.stdout.write(f"{sign} {item}\n")
    if len(items) > 20:
        sys.stdout.write(f"  ... and {len(items) - 20} more\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Show changes without writing")
    parser.add_argument("--force", action="store_true", help="Re-apply even if version unchanged")
    args = parser.parse_args()

    text = fetch(URL)
    version, commit = parse_header(text)
    root_version, root = parse_root(fetch(ROOT_URL))

    raw = RULES.read_text(encoding="utf-8")
    data = rules_io.load(raw)
    if not args.force and already_current(data, version, commit, root_version):
        sys.stdout.write(
            f"already at PSL version {version} ({commit[:8]}), root zone {root_version}\n"
        )
        return 0

    zones = data.get("zone", {})
    suffixes = parse_icann(text)
    removed = removed_zones(zones, root)
    renamed = {old: new for old, new in renames(zones).items() if old not in removed}
    added = new_suffixes(zones, renamed, suffixes, root)
    _report("~", [f"{old} -> {new}" for old, new in sorted(renamed.items())])
    _report("+", added)
    _report("-", removed)
    if unmapped := unmapped_wildcards(text):
        sys.stdout.write(f"no zones for wildcard suffixes: {', '.join(unmapped)}\n")
    sys.stdout.write(
        f"{len(added)} zone(s) added, {len(removed)} removed (not in the IANA root),"
        f" {len(renamed)} encoded to A-labels"
        f" (PSL {version}, commit {commit[:8]}; root zone {root_version})"
        f"{'; dry-run, not writing' if args.dry_run else ''}\n"
    )
    if not args.dry_run:
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        meta = {
            "psl_version": version,
            "psl_commit": commit,
            "psl_imported_at": now,
            "root_version": root_version,
        }
        text_out = rules_io.apply_edits(
            raw, meta=meta, zone_renames=renamed, new_zones=added, remove_zones=removed
        )
        RULES.write_text(text_out, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
