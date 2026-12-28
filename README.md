<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://brand.alltuner.com/logos/vacant-cli/carved/horizontal-on-dark-plate.svg">
    <img src="https://brand.alltuner.com/logos/vacant-cli/carved/horizontal.svg" alt="vacant-cli">
  </picture>
</p>

vacant checks whether a domain name is free. It asks the authoritative nameservers of the TLD directly, so it does not use WHOIS and has no rate limit of its own. DNS alone can't prove that a name is free, so a name without delegation is `unconfirmed`. With `--verify` (`verify` in the Python and JavaScript packages), vacant also asks the registry (RDAP), and reports `available` when the registry has no record of the name. A rules engine answers the cases that no registry would tell you about: malformed names, unknown TLDs and zone limits such as the 3-character minimum of `.eu`. It is for developers, scripts and agents that need to screen one name or thousands. It ships as a Rust command, a Python package, an npm package and an MCP server, all on the same engine.

## Install

```sh
brew install alltuner/tap/vacant
```

Or use `cargo install vacant`, `uv tool install vacant` or `npm install --global @alltuner/vacant`. To run it once without installing, use `uvx vacant example.com` or `npx -y @alltuner/vacant example.com`.

## Example

```sh
vacant --verify example.com ab.eu
```

## Learn more

- [vacant-cli.alltuner.com](https://vacant-cli.alltuner.com/): the project site.
- [Vacant](https://vacant.alltuner.com/): check names in the browser, with nothing to install. When a check leaves 25 or fewer names unconfirmed, it asks the registry for them on its own.
- [Getting started](https://vacant-cli.alltuner.com/docs/getting-started/): install it and check your first names.
- [Check many domains](https://vacant-cli.alltuner.com/docs/guides/checking-many-domains/): lists, filters, output formats and the cache.
- [Use vacant with coding agents](https://vacant-cli.alltuner.com/docs/guides/mcp-server/): the MCP server.
- [vacant on Glama](https://glama.ai/mcp/servers/alltuner/vacant): browse the MCP server's tools.
- [CLI reference](https://vacant-cli.alltuner.com/docs/reference/cli/): every option and exit code.
- [Python API](https://vacant-cli.alltuner.com/docs/reference/python-api/) and [JavaScript API](https://vacant-cli.alltuner.com/docs/reference/js-api/).
- [Changelog](https://vacant-cli.alltuner.com/docs/changelog/)
- [Contributing](CONTRIBUTING.md)
- [License](LICENSE): MIT.
- [Sponsor the project](https://alltuner.com/sponsor/)

vacant is an open source project by [All Tuner Labs](https://www.alltuner.com/).
