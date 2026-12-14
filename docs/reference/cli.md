---
title: CLI reference
description: Every vacant command, option and exit code.
sidebar:
  order: 1
---

| Command | What it does |
|---|---|
| `vacant [DOMAIN]...` | Check domains. This is the default command. |
| `vacant mcp` | Run the [MCP server](/docs/guides/mcp-server/). |
| `vacant --version` | Print the version. The native command only. |
| `vacant --help` | Print the help. |

The options below belong to the native command (Homebrew and Cargo). The Python and npm commands accept a smaller set: see [the Python and npm commands](#the-python-and-npm-commands).

## Check domains

```text
vacant [OPTIONS] [DOMAIN]...
```

| Argument | Description |
|---|---|
| `DOMAIN` | A domain name to check. With no `DOMAIN`, or with `-` among them, vacant reads names from stdin, one per line. It skips empty lines and lines that start with `#`. |

vacant normalizes each input: it lowercases it, strips a scheme, a user, a port, a path and a trailing dot, and converts non-ASCII names to `xn--` form.

### Options

| Option | Default | Description |
|---|---|---|
| `-o`, `--output FORMAT` | `jsonl` | The output format: `jsonl`, `table` or `text`. |
| `--detail` | off | Add the zone, the raw input, the detail text and the cache flag to the output. |
| `--verify` | off | Confirm undelegated names with the registry's RDAP endpoint. |
| `--concurrency N` | 64 | The number of queries in flight at once. |
| `--timeout SECONDS` | 4 | The timeout of each query. |
| `--no-cache` | off | Do not read or write the on-disk cache. |
| `--cache-ttl SECONDS` | 86400 | The age up to which a cached result counts. |
| `--cache-path PATH` | `$XDG_CACHE_HOME/vacant/results.db` | Use another cache file. Without `XDG_CACHE_HOME`, the file is `~/.cache/vacant/results.db`. |
| `--rules PATH` | the bundled rules | Load another `rules.toml`. The environment variable `VACANT_RULES` does the same. |
| `--available`, `--registered`, `--reserved`, `--invalid`, `--unconfirmed`, `--unknown` | all | Print only results with these statuses. The filters add up. |

### Output formats

`jsonl` prints one JSON object per result:

```text
{"domain":"ab.eu","status":"reserved"}
```

With `--detail`, the object has the fields `detail`, `domain`, `from_cache`, `input`, `status` and `zone`.

`text` prints the domain name of each result, and the raw input when the name could not be normalized.

`table` prints aligned columns. With `--detail` it adds `zone`, `cache` and `detail` columns.

### Exit codes

| Code | Meaning |
|---|---|
| 0 | The run finished. |
| 2 | A printed result has the status `unknown`, or vacant failed to start (a bad option, an unreadable rules file). |

The statuses `unconfirmed` and `invalid` do not change the exit code. [Statuses](/docs/reference/statuses/) explains each status.

## mcp

`vacant mcp` serves the `check_domains` tool over stdio. It takes no options. See [MCP tool](/docs/reference/mcp-tool/).

## The Python and npm commands

`uv tool install vacant` and `npm install --global @alltuner/vacant` install a `vacant` command that runs the same engine with fewer options.

| Option | Python | npm |
|---|---|---|
| `-o`, `--output` | `jsonl` or `text` | `jsonl` or `text` |
| `--concurrency N` | yes | yes |
| `--timeout SECONDS` | yes | yes |
| `--verify` | yes | yes |
| `mcp` | needs the `mcp` extra | yes |

These commands have no `table` format, no `--detail`, no status filters, no cache and no `--rules`. They read stdin when you pass no names, and print the help with exit code 2 when there is nothing to check. They exit with code 2 when any result is `unknown`.

The Python command prints JSON with a space after each colon and comma. The native and npm commands print compact JSON.
