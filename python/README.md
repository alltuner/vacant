<!-- mcp-name: io.github.alltuner/vacant -->

# vacant

vacant is a Python package that checks whether a domain name is free. It asks the authoritative nameservers of the TLD directly, so it does not use WHOIS. It bundles the same Rust engine as the `vacant` command-line tool, and adds a `vacant` command, a Python API and an MCP server.

## Install

```sh
pip install vacant
```

Or run `uv add vacant`. To run it once without installing, use `uvx vacant example.com`.

## Example

```python
from vacant import check_many

for r in check_many(["example.com", "ab.eu"], verify=True):
    print(r.domain, r.status.value, r.detail)
```

```text
example.com registered delegation via a.gtld-servers.net
ab.eu reserved min-length: label must be at least 3 characters
```

Without `verify=True`, a name with no delegation reports `unconfirmed`. `verify=True` confirms it against the registry's RDAP endpoint and reports `available` or `registered`. To share results with the `vacant` command, pass `cache=DiskCache()`.

To start the MCP server, run `uvx --from 'vacant[mcp]' vacant mcp`.

## Learn more

- [Getting started](https://vacant-cli.alltuner.com/docs/getting-started/)
- [Python API](https://vacant-cli.alltuner.com/docs/reference/python-api/)
- [Statuses](https://vacant-cli.alltuner.com/docs/reference/statuses/): what each status means.
- [MCP server](https://vacant-cli.alltuner.com/docs/guides/mcp-server/)
- [CLI reference](https://vacant-cli.alltuner.com/docs/reference/cli/)
- [Changelog](https://vacant-cli.alltuner.com/docs/changelog/)
- [Vacant](https://vacant.alltuner.com/): check names in the browser, with nothing to install.
- [Project site](https://vacant-cli.alltuner.com/) and [source](https://github.com/alltuner/vacant)

MIT license. vacant is an open source project by [All Tuner Labs](https://www.alltuner.com/).
