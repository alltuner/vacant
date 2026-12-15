# @alltuner/vacant

@alltuner/vacant is an npm package that checks whether a domain name is free. It asks the authoritative nameservers of the TLD directly, so it does not use WHOIS. It bundles the same Rust engine as the `vacant` command-line tool, and adds a `vacant` command, a TypeScript API and an MCP server. It ships prebuilt binaries for macOS (arm64, x64) and Linux (arm64, x64, glibc).

## Install

```sh
npm install @alltuner/vacant
```

To run it once without installing, use `npx -y @alltuner/vacant example.com`.

## Example

```ts
import { checkMany } from '@alltuner/vacant'

for (const r of checkMany(['example.com', 'ab.eu'], { verify: true })) {
  console.log(r.domain, r.status, r.detail)
}
```

```text
example.com registered delegation via a.gtld-servers.net
ab.eu reserved min-length: label must be at least 3 characters
```

Without `verify: true`, a name with no delegation reports `unconfirmed`. `verify: true` confirms it against the registry's RDAP endpoint and reports `available` or `registered`. To share results with the `vacant` command, pass `{ cache: new DiskCache() }`.

To start the MCP server, run `npx -y @alltuner/vacant mcp`.

## Learn more

- [Getting started](https://vacant-cli.alltuner.com/docs/getting-started/)
- [JavaScript API](https://vacant-cli.alltuner.com/docs/reference/js-api/)
- [Statuses](https://vacant-cli.alltuner.com/docs/reference/statuses/): what each status means.
- [MCP server](https://vacant-cli.alltuner.com/docs/guides/mcp-server/)
- [CLI reference](https://vacant-cli.alltuner.com/docs/reference/cli/)
- [Changelog](https://vacant-cli.alltuner.com/docs/changelog/)
- [Vacant](https://vacant.alltuner.com/): check names in the browser, with nothing to install.
- [Project site](https://vacant-cli.alltuner.com/) and [source](https://github.com/alltuner/vacant)

MIT license. vacant is an open source project by [All Tuner Labs](https://www.alltuner.com/).
