import builtins
import json
import subprocess
import sys
import textwrap
from importlib.metadata import version
from typing import Any

import anyio
import pytest
from mcp.server.mcpserver.exceptions import ToolError

from vacant.cli import _run_mcp
from vacant.mcp import check_domains, server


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
    _fail_mcp_import(monkeypatch, "mcp.server.mcpserver")
    with pytest.raises(ModuleNotFoundError, match="mcp.server.mcpserver"):
        _run_mcp()


def test_server_reports_the_vacant_version():
    assert server.version == version("vacant")


def test_check_domains_tool_schema():
    (tool,) = anyio.run(server.list_tools)
    assert tool.name == "check_domains"
    assert tool.description is not None
    assert tool.description.startswith("Check domain availability across any TLD")
    properties = tool.input_schema["properties"]
    assert properties["domains"]["type"] == "array"
    assert properties["domains"]["items"] == {"type": "string"}
    assert properties["verify"]["type"] == "boolean"
    assert properties["verify"]["default"] is False
    assert tool.input_schema["required"] == ["domains"]
    assert tool.output_schema is not None
    assert tool.output_schema["required"] == ["result"]
    assert tool.output_schema["properties"]["result"]["type"] == "array"
    assert set(tool.output_schema["$defs"]["DomainStatus"]["required"]) == {"domain", "status"}


def test_check_domains_tool_result_shape():
    result = anyio.run(
        server.call_tool, "check_domains", {"domains": ["this-is-clearly-not-a-domain.example"]}
    )
    expected = {"domain": "this-is-clearly-not-a-domain.example", "status": "invalid"}
    assert not result.is_error
    assert result.structured_content == {"result": [expected]}
    assert [json.loads(block.text) for block in result.content] == [expected]


def test_check_domains_tool_rejects_missing_domains():
    with pytest.raises(ToolError, match="Field required"):
        anyio.run(server.call_tool, "check_domains", {})


def test_concurrent_first_calls_do_not_deadlock():
    # The server runs tools on worker threads. Two first calls at once must not hang.
    script = textwrap.dedent(
        """
        import threading
        from vacant import check_many

        barrier = threading.Barrier(2)

        def run(domain):
            barrier.wait()
            check_many([domain])

        threads = [threading.Thread(target=run, args=(d,)) for d in ("google.com", "github.com")]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        """
    )
    subprocess.run([sys.executable, "-c", script], check=True, timeout=60)


def test_check_domains_rejects_more_than_500_names():
    at_limit = ["not a domain"] * 500 + ["# a comment"]
    assert len(check_domains(at_limit)) == 500
    with pytest.raises(ToolError, match="got 501 names.*at most 500"):
        anyio.run(server.call_tool, "check_domains", {"domains": [*at_limit, "not a domain"]})


def test_check_domains_describes_its_parameters():
    (tool,) = anyio.run(server.list_tools)
    properties = tool.input_schema["properties"]
    assert "500" in properties["domains"]["description"]
    assert "registry" in properties["verify"]["description"]


def test_check_domains_is_marked_read_only():
    (tool,) = anyio.run(server.list_tools)
    assert tool.annotations is not None
    assert tool.annotations.model_dump(by_alias=True, exclude_none=True) == {
        "readOnlyHint": True,
        "openWorldHint": True,
    }
