# ABOUTME: Starts an MCP server command over stdio and checks that it offers the check_domains tool.
# ABOUTME: CI runs it on the built wheel with the dependencies that a new install gets.

import json
import subprocess
import sys

PROTOCOL_VERSION = "2025-06-18"


def main(command: list[str]) -> None:
    messages = [
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "check_mcp_server", "version": "0"},
            },
        },
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    ]
    server = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    assert server.stdin and server.stdout
    try:
        server.stdin.writelines(json.dumps(message) + "\n" for message in messages)
        server.stdin.flush()
        for line in server.stdout:
            reply = json.loads(line)
            if reply.get("id") == 2:
                tools = [tool["name"] for tool in reply["result"]["tools"]]
                if tools != ["check_domains"]:
                    sys.exit(f"unexpected tools: {tools}")
                print(f"ok: {tools}")
                return
        sys.exit(f"the server stopped before it listed its tools (exit {server.wait()})")
    finally:
        server.kill()


if __name__ == "__main__":
    main(sys.argv[1:])
