---
install:
  - label: Homebrew
    command: brew install alltuner/tap/vacant
  - label: Cargo
    command: cargo install vacant
  - label: uv
    command: uv tool install vacant
  - label: npm
    command: npm install --global @alltuner/vacant
install_note: Or run it once without installing, with `uvx vacant example.com` or `npx -y @alltuner/vacant example.com`.
usage:
  lang: sh
  code: |
    vacant --verify example.com
  caption: Check one name. Drop `--verify` to skip the registry lookup.
demo:
  - label: Check
    terminal: |
      # Names can be taken, reserved or malformed
      $ vacant anthropic.com testdomain.com3d ab.eu
      {"domain":"anthropic.com","status":"registered"}
      {"domain":"testdomain.com3d","status":"invalid"}
      {"domain":"ab.eu","status":"reserved"}
    caption: One JSON object per name, in the order you gave them.
  - label: Verify
    terminal: |
      # No delegation is not proof that a name is free
      $ vacant -o table zzqx-vacant-docs-test-91827.com
      domain                                   status
      ------------------------------------------------------------
      zzqx-vacant-docs-test-91827.com          unconfirmed
      # --verify asks the registry (RDAP)
      $ vacant -o table --verify zzqx-vacant-docs-test-91827.com
      domain                                   status
      ------------------------------------------------------------
      zzqx-vacant-docs-test-91827.com          available
    caption: "`available` only appears for names that the registry confirmed."
facts:
  - MIT license
  - macOS and Linux
  - Written in Rust
  - No API keys
features:
  - title: It asks the source
    body: vacant queries the authoritative nameservers of the TLD directly. It does not use WHOIS.
  - title: Honest verdicts
    body: A name with no delegation is `unconfirmed`, not `available`. `--verify` checks it against the registry's RDAP endpoint.
  - title: Rules before the network
    body: Malformed names, unknown TLDs and zone limits, such as the 3-character minimum of `.eu`, get an answer without a query.
  - title: Many names at once
    body: Pass names as arguments or one per line on stdin. Filter by status and choose JSON lines, a table or plain text.
  - title: One engine, three packages
    body: The Rust command, the Python package and the npm package all run the same Rust engine.
  - title: An MCP server for agents
    body: "`vacant mcp` gives an agent one read-only tool, `check_domains`, over stdio."
steps:
  - title: Install it
    body: Install the native command with Homebrew or Cargo. The Python and npm packages install a command too.
    code: |
      brew install alltuner/tap/vacant
    lang: sh
  - title: Check some names
    body: Give names as arguments. Without arguments, vacant reads names from stdin.
    code: |
      vacant example.com example.net
    lang: sh
  - title: Confirm the free ones
    body: Add `--verify` to check undelegated names with the registry. Add `--available` to print only those that pass.
    code: |
      vacant --verify --available a.com b.com
    lang: sh
agent:
  title: Your agent can check names for you.
  body: Add the MCP server to your agent, or let it run the command. The `check_domains` tool takes up to 500 names and returns one status per name.
  prompt: |
    When I ask whether a domain is free, run `vacant --verify <name>`.
    Treat only the status `available` as free. A status of `unconfirmed`
    or `unknown` means that you could not confirm it.
faq:
  - q: Does available mean I can register the name?
    a: Not always. A few registries, such as `.barcelona` and `.cat`, keep reservation and premium lists that DNS, WHOIS and RDAP do not show. A name can read `available` and still fail at checkout.
  - q: Why does a free name say unconfirmed?
    a: DNS gives the same answer for a free name and for one that is on hold or in deletion. Run with `--verify` to ask the registry.
  - q: Which TLDs does it know?
    a: The ICANN section of the Public Suffix List, limited to the TLDs in the IANA root zone, with the registry endpoints from the IANA RDAP bootstrap. A TLD that is not in that data is `invalid`. A weekly job refreshes the data.
  - q: Is there a hosted version?
    a: Yes. Vacant at vacant.alltuner.com is a web app for checking one name or many, built on these packages.
---
