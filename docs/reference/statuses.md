---
title: Statuses
description: The six statuses vacant reports and what each one means.
sidebar:
  order: 4
---

Every result has one of six statuses. The values are the same in the command, the Python package, the npm package and the MCP tool.

| Status | Meaning |
|---|---|
| `registered` | The registry delegates the name to nameservers. This is a hard fact. |
| `available` | The name has no delegation, and the registry's RDAP endpoint answered 404. It appears only with `--verify`. |
| `unconfirmed` | The name has no delegation (NXDOMAIN or NODATA), but vacant did not confirm it with the registry. It is probably free. |
| `reserved` | The registry's rules do not allow the name, for example `ab.eu`, because `.eu` needs 3 characters or more. |
| `invalid` | The input is not a registrable name: it is empty, has no TLD, uses a TLD that is not in the Public Suffix List or the IANA root zone, or is itself a registry suffix, as `co.uk` is. |
| `unknown` | The check failed, because of a transport error or an ambiguous registry answer. |

With `--verify`, an `unconfirmed` name changes in this way: an RDAP 404 makes it `available`, an RDAP 200 makes it `registered` (for example, a domain on hold), and an inconclusive answer leaves it `unconfirmed`. A zone with no RDAP endpoint stays `unconfirmed`.

## How vacant decides

For each input, vacant works in this order:

1. It normalizes the input and checks the rules. A rule can end the check with `invalid` or `reserved`, and it needs no network.
2. It looks for a fresh result in the cache, when a cache is on.
3. It asks the authoritative nameservers of the parent zone, without recursion. A delegation means `registered`. Some zones, such as `com.jm` and `qc.ca`, have no nameservers of their own. For them vacant asks the nameservers of the nearest zone above that has them (`jm`, `ca`), and the `detail` field names that zone.
4. With `--verify`, it asks the registry's RDAP endpoint about the names without delegation.

The `detail` field of a result says how vacant decided, for example `delegation via a.gtld-servers.net` or `NXDOMAIN via a.gtld-servers.net; RDAP 404 via https://rdap.verisign.com/com/v1`.

## Limits of available

`available` means that the registry has no record of the name. It does not promise that you can register it. New gTLD registries, especially community and city zones such as `.barcelona`, `.cat`, `.amsterdam` and `.berlin`, keep reservation and premium lists that DNS, WHOIS and RDAP do not show. A name can read `available` and still be refused at checkout, as `radio.barcelona` is. This is [issue 26](https://github.com/alltuner/vacant/issues/26).

## Rules data

The rules come from the ICANN section of the [Public Suffix List](https://publicsuffix.org/), limited to the TLDs in the [IANA root zone](https://data.iana.org/TLD/tlds-alpha-by-domain.txt), the IANA RDAP bootstrap and a few hand-made per-zone limits. The data ships inside each package. A weekly job refreshes it, so a new release carries newer rules.

The native command can load another rules file with `--rules PATH` or the `VACANT_RULES` environment variable.
