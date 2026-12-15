# vacant

vacant is a command-line tool and Rust crate that checks whether a domain name is free. It asks the authoritative nameservers of the TLD directly, so it does not use WHOIS. A rules engine answers the cases that no registry would tell you about: malformed names, unknown TLDs and zone limits such as the 3-character minimum of `.eu`.

## Install

```sh
brew install alltuner/tap/vacant
```

Or run `cargo install vacant`.

## Example

```sh
vacant --verify example.com ab.eu
```

```json
{"domain":"example.com","status":"registered"}
{"domain":"ab.eu","status":"reserved"}
```

Without `--verify`, a name with no delegation reports `unconfirmed`. `--verify` confirms it against the registry's RDAP endpoint and reports `available` or `registered`. The exit code is `2` when any result has the status `unknown`.

## Learn more

- [Getting started](https://vacant-cli.alltuner.com/docs/getting-started/)
- [CLI reference](https://vacant-cli.alltuner.com/docs/reference/cli/): every option and exit code.
- [Statuses](https://vacant-cli.alltuner.com/docs/reference/statuses/): what each status means.
- [MCP server](https://vacant-cli.alltuner.com/docs/guides/mcp-server/): run `vacant mcp` for coding agents.
- [Changelog](https://vacant-cli.alltuner.com/docs/changelog/)
- [Vacant](https://vacant.alltuner.com/): check names in the browser, with nothing to install.
- [Project site](https://vacant-cli.alltuner.com/) and [source](https://github.com/alltuner/vacant)

MIT license. vacant is an open source project by [All Tuner Labs](https://www.alltuner.com/).
