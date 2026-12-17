# ABOUTME: Tests for the PSL ingest: root-zone filtering, removals and wildcard expansion.
# ABOUTME: Pure functions only; no network.
from __future__ import annotations

import pytest

import psl

ROOT = """# Version 2026121700, Last Updated Thu Dec 17 07:07:01 2026 UTC
COM
JM
UK
XN--P1AI
"""

PSL = """// VERSION: 2026-12-16_07-47-58_UTC
// COMMIT: 19e7f321a5e762802c0604e4f0051acbebd04cbe
// ===BEGIN ICANN DOMAINS===
com
uk
co.uk
*.jm
*.nom.br
!www.jm
hotel
рф
// ===END ICANN DOMAINS===
// ===BEGIN PRIVATE DOMAINS===
*.private.example
// ===END PRIVATE DOMAINS===
"""


def test_parse_root_reads_version_and_lowercases_tlds():
    version, tlds = psl.parse_root(ROOT)
    assert version == "2026121700"
    assert tlds == {"com", "jm", "uk", "xn--p1ai"}


def test_parse_root_rejects_a_list_without_its_version_header():
    with pytest.raises(ValueError):
        psl.parse_root("COM\nNET\n")


def test_parse_root_rejects_an_empty_list():
    with pytest.raises(ValueError):
        psl.parse_root("# Version 2026121700, Last Updated Thu Dec 17 07:07:01 2026 UTC\n")


def test_wildcard_expands_to_the_registry_second_levels(monkeypatch):
    monkeypatch.setattr(psl, "SECOND_LEVELS", {"jm": ["com", "org"]})
    assert psl.parse_icann(PSL) == ["com", "uk", "co.uk", "com.jm", "org.jm", "hotel", "xn--p1ai"]


def test_wildcards_without_second_levels_are_reported(monkeypatch):
    monkeypatch.setattr(psl, "SECOND_LEVELS", {"jm": ["com"]})
    assert psl.unmapped_wildcards(PSL) == ["nom.br"]


def test_psl_suffix_outside_the_root_is_not_added():
    _, root = psl.parse_root(ROOT)
    added = psl.new_suffixes({"com": {}}, {}, ["com", "co.uk", "hotel", "uk"], root)
    assert added == ["co.uk", "uk"]


def test_zones_outside_the_root_are_removed_with_their_children():
    _, root = psl.parse_root(ROOT)
    zones = {"com": {}, "hotel": {}, "onion": {}, "co.onion": {}, "uk": {}, "co.uk": {}}
    assert psl.removed_zones(zones, root) == ["hotel", "onion", "co.onion"]


def test_unicode_zone_is_kept_when_its_a_label_is_in_the_root():
    _, root = psl.parse_root(ROOT)
    assert psl.removed_zones({"рф": {}, "москва": {}}, root) == ["москва"]


def test_already_current_needs_both_the_psl_and_the_root_unchanged():
    data = {"meta": {"psl_version": "v", "psl_commit": "c", "root_version": "1"}}
    assert psl.already_current(data, "v", "c", "1")
    assert not psl.already_current(data, "v", "c", "2")
    assert not psl.already_current(data, "w", "c", "1")
