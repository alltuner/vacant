"""Model Context Protocol server exposing vacant's domain checks over stdio.

Run it with `vacant mcp` (needs the `mcp` extra: `uvx --from 'vacant[mcp]' vacant mcp`).
"""

from importlib.metadata import version
from typing import Annotated

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from vacant import check_many

_MAX_DOMAINS = 500

server = MCPServer("vacant", version=version("vacant"))


class DomainStatus(BaseModel):
    domain: str
    status: str


@server.tool(annotations=ToolAnnotations(read_only_hint=True, open_world_hint=True))
def check_domains(
    domains: Annotated[
        list[str],
        Field(
            description=(
                "Full domain names with their TLD, such as example.com. At most 500 per call. "
                "URLs and subdomains are reduced to the name you would register: www.example.com "
                "is checked as example.com. Blank entries and entries that start with '#' are "
                "skipped."
            )
        ),
    ],
    verify: Annotated[
        bool,
        Field(
            description=(
                "Confirm undelegated names against the registry (RDAP), so they resolve to "
                "'available' or 'registered' instead of 'unconfirmed'."
            )
        ),
    ] = False,
) -> list[DomainStatus]:
    """Check domain availability across any TLD via authoritative DNS.

    Pass one name or many; returns one {domain, status} per name, in order.
    status is one of: registered, available, unconfirmed, reserved, invalid, unknown.

    'available' only ever appears when verify=true, which confirms undelegated
    names against the registry (RDAP). Without it, a name with no DNS delegation
    reports 'unconfirmed' (probably free, but a held or expired domain looks the
    same to DNS). Set verify=true when the user asks whether a specific name is
    free; leave it false to cheaply screen a large list down to candidates.
    """
    cleaned = [d.strip() for d in domains if d.strip() and not d.strip().startswith("#")]
    if len(cleaned) > _MAX_DOMAINS:
        raise ToolError(
            f"got {len(cleaned)} names, but a call takes at most {_MAX_DOMAINS}. "
            "Split the list into several calls."
        )
    results = check_many(cleaned, verify=verify)
    return [DomainStatus(domain=r.domain or r.input, status=r.status.value) for r in results]


def serve() -> None:
    server.run()
