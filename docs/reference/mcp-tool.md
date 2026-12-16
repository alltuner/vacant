---
title: MCP tool
description: The arguments, output and limits of the check_domains tool.
sidebar:
  order: 5
---

`vacant mcp` serves one tool, `check_domains`, over stdio. The Rust, Python and npm servers behave the same. See [Use vacant with coding agents](/docs/guides/mcp-server/) to set one up.

## Arguments

| Argument | Type | Description |
|---|---|---|
| `domains` | array of strings | Full domain names with their TLD, such as `example.com`. URLs and subdomains are reduced to the name you would register. Blank entries and entries that start with `#` are skipped. Required. |
| `verify` | boolean | Confirm undelegated names against the registry (RDAP), so they resolve to `available` or `registered` instead of `unconfirmed`. The default is `false`. |

The tool takes at most 500 names per call, not counting the skipped entries. With more, it checks nothing and returns an error that states the limit.

## Output

The tool returns an object with one field, `result`: a list with one entry per checked name, in the order of the input.

```json
{
  "result": [
    { "domain": "anthropic.com", "status": "registered" },
    { "domain": "zzqx-vacant-docs-test-91827.com", "status": "available" }
  ]
}
```

The `domain` field holds the name that was checked, such as `example.com` for `www.example.com`. When vacant cannot normalize an input, it holds the input as given. The `status` field has one of the values in [Statuses](/docs/reference/statuses/).

The server skips the entries that you pass blank or with a `#`, so they do not appear in `result`.

## Behavior

- The tool is read-only. It sends DNS queries and, with `verify`, RDAP requests. It changes nothing. Its annotations say so: `readOnlyHint` and `openWorldHint` are `true`, so a client can decide when to ask for confirmation.
- The server does not use the on-disk cache. Every call asks again.
- The server checks 64 names at a time and waits 4 seconds for each query.
