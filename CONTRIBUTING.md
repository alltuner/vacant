# Contributing to vacant

This repository holds one Rust engine and three ways to use it: the `vacant` command and crate (`crates/vacant`), the Python package (`python`) and the npm package (`js`). The packages release together.

## Set up

You need Rust, [just](https://just.systems), [uv](https://docs.astral.sh/uv/) and Node. Run `just` to see every task.

On macOS, build the Rust part without the Python extension. Plain `cargo build` fails to link it. Build the extension with `just py-develop` instead:

```sh
cargo build --workspace --exclude vacant-pyext
```

## Check your change

These tasks run the same checks as CI. Run the ones for the part you changed before you open a pull request.

```sh
just check
just test
just py-check
just js-check
just ingest-check
```

| Task | What it does |
|---|---|
| `just build` | Build the release binary. |
| `just run ARGS` | Build, then run the binary. |
| `just check` | Check the rules copies, `cargo fmt` and clippy. |
| `just test` | Run the Rust tests. |
| `just py-develop` | Build the Python extension into the local virtual environment. |
| `just py-check` | Run ruff and pytest on the Python package. |
| `just js-develop` | Build the napi-rs binding into `js/`. |
| `just js-check` | Type-check, build and test the npm package. |

## The rules data

`rules/rules.toml` is the source of truth for the rules: the Public Suffix List zones, the RDAP endpoints and the per-zone limits. Each package embeds a copy, because a published package can only contain files inside its own folder:

- `crates/vacant/data/rules.toml`
- `python/vacant/rules.toml`
- `js/vacant/rules.toml`

Do not edit the copies. Run `just sync-rules` to copy the source file over them. CI runs `just check-rules-sync` and fails when a copy differs.

A weekly workflow refreshes the rules with the ingest scripts in `ingest/`. To refresh them by hand:

```sh
just ingest-psl
just ingest-rdap
just sync-rules
```

## The documentation site

The site is at <https://vacant-cli.alltuner.com/>. It is built from the `docs/` folder with the All Tuner docs kit. You need [bun](https://bun.sh).

```sh
just site
just serve
```

`just site` builds the site into `site/`. `just serve` serves it with live reload. The site's name, tagline and description come from the All Tuner registry, not from this repo. The changelog page shows `crates/vacant/CHANGELOG.md`. Do not edit the changelogs by hand, except the links to the other two changelogs at the top of `crates/vacant/CHANGELOG.md`: release-please writes the rest.

## Pull requests

Give the pull request a conventional commit title, such as `fix: reject names below the registrable level`. release-please builds the changelogs and the versions from these titles, and a check enforces them.
