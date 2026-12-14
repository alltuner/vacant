---
title: Python API
description: The check functions, the result types and the disk cache of the vacant package.
sidebar:
  order: 2
---

Install the package with `uv add vacant` or `pip install vacant`. It needs Python 3.11 or newer. The Rust engine is compiled in, and the package ships wheels for macOS and Linux.

```python
from vacant import check_many

results = check_many(["example.com", "ab.eu"], verify=True)
for r in results:
    print(r.domain, r.status.value, r.detail)
```

The package exports `check`, `check_many`, `Result`, `Status`, `DiskCache`, `CachedEntry` and `default_path`.

## check_many

```python
check_many(
    domains: list[str],
    *,
    timeout: float = 4.0,
    concurrency: int = 64,
    cache: DiskCache | str | None = None,
    cache_ttl: float = 86_400.0,
    verify: bool = False,
) -> list[Result]
```

Checks a batch of names and returns one `Result` per name, in the order of the input. The function blocks until all checks finish.

| Argument | Description |
|---|---|
| `domains` | The names to check. |
| `timeout` | The timeout of each query, in seconds. |
| `concurrency` | The number of queries in flight at once. |
| `cache` | A `DiskCache`, or the path to a cache file. With `None`, the call does not use a cache. |
| `cache_ttl` | The age in seconds up to which a cached result counts. |
| `verify` | Confirm undelegated names with the registry's RDAP endpoint. |

## check

```python
check(domain: str, *, timeout=4.0, cache=None, cache_ttl=86_400.0, verify=False) -> Result
```

Checks one name. It takes the same arguments as `check_many`, except `concurrency`.

## Result

`Result` is a frozen dataclass.

| Field | Type | Description |
|---|---|---|
| `input` | `str` | The name as you passed it. |
| `domain` | `str` | The normalized name. It is empty when the input has no usable host. |
| `zone` | `str` | The zone of the name, for example `com`. It is empty when vacant could not find one. |
| `status` | `Status` | The verdict. |
| `detail` | `str` | How vacant decided. |
| `from_cache` | `bool` | `True` when the result came from the cache. |

## Status

`Status` is an enum with the members `AVAILABLE`, `REGISTERED`, `RESERVED`, `INVALID`, `UNCONFIRMED` and `UNKNOWN`. Its values are the lowercase names, such as `"available"`. [Statuses](/docs/reference/statuses/) explains each one.

## DiskCache

`DiskCache(path=None)` opens the SQLite cache that the native command uses. With no path, it opens `default_path()`: `$XDG_CACHE_HOME/vacant/results.db`, or `~/.cache/vacant/results.db` without `XDG_CACHE_HOME`. The command and the packages can share the file.

```python
from vacant import DiskCache, check_many

cache = DiskCache()
check_many(["example.com"], cache=cache)
```

A call with a `cache` reads fresh results from it and writes new ones to it. The attribute `cache.path` holds the file path.

| Member | Description |
|---|---|
| `cache.get(domain, *, ttl)` | Returns a `CachedEntry` that is not older than `ttl` seconds, or `None`. |
| `cache.put(result)` | Stores a `Result`. It ignores results with the status `unknown` or `invalid`, and results with no domain. |

`CachedEntry` is a frozen dataclass with the fields `domain`, `zone`, `status`, `detail` and `checked_at` (a Unix time in seconds).

## MCP server

`uvx --from 'vacant[mcp]' vacant mcp` runs the server. See [MCP tool](/docs/reference/mcp-tool/).
