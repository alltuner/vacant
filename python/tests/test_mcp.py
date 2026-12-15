import builtins
from typing import Any

import pytest

from vacant.cli import _run_mcp
from vacant.mcp import check_domains


def test_check_domains_returns_status_per_input():
    out = check_domains(["google.com", "this-is-clearly-not-a-domain.example"])
    assert [r.domain for r in out] == ["google.com", "this-is-clearly-not-a-domain.example"]
    assert out[0].status in {"registered", "reserved"}
    assert out[1].status == "invalid"


def test_check_domains_skips_blank_and_comment_lines():
    out = check_domains(["", "  ", "# a comment", "google.com"])
    assert [r.domain for r in out] == ["google.com"]


def _fail_mcp_import(monkeypatch: pytest.MonkeyPatch, missing: str) -> None:
    real_import = builtins.__import__

    def fake_import(name: str, *args: Any, **kwargs: Any) -> Any:
        if name == "vacant.mcp":
            raise ModuleNotFoundError(f"No module named {missing!r}", name=missing)
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)


def test_missing_extra_says_how_to_install_it(monkeypatch: pytest.MonkeyPatch) -> None:
    _fail_mcp_import(monkeypatch, "mcp")
    with pytest.raises(SystemExit, match="needs the 'mcp' extra"):
        _run_mcp()


def test_other_import_errors_are_not_hidden(monkeypatch: pytest.MonkeyPatch) -> None:
    _fail_mcp_import(monkeypatch, "mcp.server.fastmcp")
    with pytest.raises(ModuleNotFoundError, match="mcp.server.fastmcp"):
        _run_mcp()
