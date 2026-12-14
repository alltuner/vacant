---
title: JavaScript API
description: The checkMany and check functions, the result types and the disk cache of @alltuner/vacant.
sidebar:
  order: 3
---

Install the package with `npm install @alltuner/vacant`. It needs Node 18 or newer. The Rust engine is compiled in. The package ships prebuilt binaries for macOS and Linux, on arm64 and x86_64. It has types, and works with `import` and `require`.

```ts
import { checkMany } from '@alltuner/vacant'

const results = checkMany(['example.com', 'ab.eu'], { verify: true })
for (const r of results) {
  console.log(r.domain, r.status, r.detail)
}
```

The package exports `check`, `checkMany`, `Status`, `DiskCache` and `defaultPath`, and the types `Result`, `CheckOptions`, `CheckManyOptions`, `CachedEntry` and `DiskCacheOptions`.

## checkMany

```ts
checkMany(domains: string[], options?: CheckManyOptions): Result[]
```

Checks a batch of names and returns one `Result` per name, in the order of the input. The call is synchronous.

| Option | Default | Description |
|---|---|---|
| `timeout` | 4.0 | The timeout of each query, in seconds. |
| `concurrency` | 64 | The number of queries in flight at once. |
| `cache` | none | A `DiskCache`, or the path to a cache file. Without it, the call does not use a cache. |
| `cacheTtl` | 86400 | The age in seconds up to which a cached result counts. |
| `verify` | `false` | Confirm undelegated names with the registry's RDAP endpoint. |

## check

```ts
check(domain: string, options?: CheckOptions): Result
```

Checks one name. `CheckOptions` is `CheckManyOptions` without `concurrency`.

## Result

| Field | Type | Description |
|---|---|---|
| `input` | `string` | The name as you passed it. |
| `domain` | `string` | The normalized name. It is empty when the input has no usable host. |
| `zone` | `string` | The zone of the name, for example `com`. It is empty when vacant could not find one. |
| `status` | `Status` | The verdict. |
| `detail` | `string` | How vacant decided. |
| `fromCache` | `boolean` | `true` when the result came from the cache. |

## Status

`Status` is an object with the keys `AVAILABLE`, `REGISTERED`, `RESERVED`, `INVALID`, `UNCONFIRMED` and `UNKNOWN`. Its values are the lowercase strings, such as `'available'`. The type `Status` is the union of these strings. [Statuses](/docs/reference/statuses/) explains each one.

## DiskCache

`new DiskCache(options)` opens the SQLite cache that the native command uses. `options` is a path, or `{ path }`. With no path, it opens `defaultPath()`: `$XDG_CACHE_HOME/vacant/results.db`, or `~/.cache/vacant/results.db` without `XDG_CACHE_HOME`. The command and the packages can share the file.

```ts
import { DiskCache, checkMany } from '@alltuner/vacant'

const cache = new DiskCache()
checkMany(['example.com'], { cache })
```

A call with a `cache` reads fresh results from it and writes new ones to it. The property `cache.path` holds the file path.

| Member | Description |
|---|---|
| `cache.get(domain, ttl)` | Returns a `CachedEntry` that is not older than `ttl` seconds, or `null`. |
| `cache.put(result)` | Stores a `Result`. It ignores results with the status `unknown` or `invalid`, and results with no domain. |

A `CachedEntry` has the fields `domain`, `zone`, `status`, `detail` and `checkedAt` (a Unix time in seconds).

## MCP server

`npx -y @alltuner/vacant mcp` runs the server. See [MCP tool](/docs/reference/mcp-tool/).
