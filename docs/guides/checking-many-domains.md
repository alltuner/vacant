---
title: Check many domains
description: Screen a list of names, filter the results and use the cache.
sidebar:
  order: 1
---

This page uses the native `vacant` command. The Python and npm commands have fewer options: see [CLI reference](/docs/reference/cli/#the-python-and-npm-commands).

## Give vacant a list

Pass names as arguments, or give one name per line on stdin. vacant reads stdin when you pass no names, or when one of them is `-`. It skips empty lines and lines that start with `#`.

```sh
vacant a.com b.net c.org
cat candidates.txt | vacant
```

vacant also accepts pasted URLs. It strips the scheme, user, port, path, query and trailing dot, and it lowercases the name. A name with non-ASCII letters is converted to its `xn--` form.

For a subdomain, vacant checks the name you would register: `www.anthropic.com` gives the result for `anthropic.com`. With `--detail`, the `input` field holds the name you gave.

## Screen first, then confirm

Without `--verify`, vacant makes DNS queries only, so it is fast and cheap. A name that is taken shows as `registered`. A name with no delegation shows as `unconfirmed`, which means "probably free". Use this to screen a long list.

Then run `--verify` on the names you care about. It asks the registry's RDAP endpoint about each `unconfirmed` name, and it turns the name into `available` or `registered`.

```sh
vacant --unconfirmed -o text < candidates.txt > shortlist.txt
vacant --verify --available < shortlist.txt
```

The first command keeps only the names that might be free. The second one confirms them. A zone with no RDAP endpoint leaves the name `unconfirmed`.

## Filter by status

The filters `--available`, `--registered`, `--reserved`, `--invalid`, `--unconfirmed` and `--unknown` add up. With none of them, vacant prints every result. With several, it prints results that match any of them.

```sh
vacant --verify --available a.com b.com c.com
```

`--available` only prints names when you also pass `--verify`, because without it no name is ever `available`.

## Choose the output

| Option | Output |
|---|---|
| `-o jsonl` | One JSON object per line with `domain` and `status`. This is the default. |
| `-o text` | One domain name per line. Pair it with a status filter to get a plain list. |
| `-o table` | A table with a `domain` column and a `status` column. |

Add `--detail` to see how vacant decided. JSON lines then carry `input`, `domain`, `zone`, `status`, `detail` and `from_cache`. The table adds the zone, a cache column and the detail text.

```sh
vacant --detail -o table --verify example.com ab.eu
```

## Tune speed and timeouts

vacant runs 64 queries at the same time, and it waits 4 seconds for each. Change both for a large batch or a slow network:

```sh
vacant --timeout 2 --concurrency 256 < big-list.txt
```

A query that fails, because of a transport error or an ambiguous registry answer, gives the status `unknown`. The command then exits with code 2.

## Use the cache

The native command caches results in a SQLite file at `$XDG_CACHE_HOME/vacant/results.db`. Without `XDG_CACHE_HOME`, the file is `~/.cache/vacant/results.db`. A cached result lives for 1 day. The Python and JavaScript packages can read and write the same file: see [Python API](/docs/reference/python-api/#diskcache).

| Option | Effect |
|---|---|
| `--no-cache` | Do not read or write the cache. |
| `--cache-ttl SECONDS` | Use cached results up to this age. The default is 86400. |
| `--cache-path PATH` | Use another cache file. |

A result that comes from the cache has `"from_cache": true` in the detail output.

## Be polite to the registries

vacant queries the nameservers of the TLD operators, such as Verisign for `.com`. A few queries by hand are invisible to them. A sustained scan at a high rate is not polite. The cache and a short pause after a failing host keep normal use well-behaved. Raise `--concurrency` only for the batches that need it.
