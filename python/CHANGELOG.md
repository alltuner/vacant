# Changelog

## [0.4.30](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.29...vacant-py-v0.4.30) (2026-12-29)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#291](https://github.com/alltuner/vacant/issues/291)) ([d2cbbd4](https://github.com/alltuner/vacant/commit/d2cbbd4a1f9cf41eafd9ee65458608695318877f))
* **deps:** refresh rules.toml from PSL + RDAP ([#302](https://github.com/alltuner/vacant/issues/302)) ([6208916](https://github.com/alltuner/vacant/commit/6208916dae073ee3195dd6996e352eab0276a0e4))
* **deps:** update dependency anyio to v4.14.2 [security] ([#304](https://github.com/alltuner/vacant/issues/304)) ([7e5fb31](https://github.com/alltuner/vacant/commit/7e5fb3179d5f9c7e9a2d59b43d54188d574d39a3))
* **deps:** update dependency cryptography to v50 [security] ([#308](https://github.com/alltuner/vacant/issues/308)) ([75c0514](https://github.com/alltuner/vacant/commit/75c0514736e92d6830adb5f8135af4f3e6ac5a63))
* **deps:** update dependency pyjwt to v2.15.0 [security] ([#305](https://github.com/alltuner/vacant/issues/305)) ([3a2b54d](https://github.com/alltuner/vacant/commit/3a2b54dc40c7a511137fa056cf859e653f24a3fd))
* **deps:** update dependency starlette to v1.3.1 [security] ([#306](https://github.com/alltuner/vacant/issues/306)) ([d84b7b0](https://github.com/alltuner/vacant/commit/d84b7b07da4ff94ffee3fa2be86ff3fc211fdf70))

## [0.4.29](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.28...vacant-py-v0.4.29) (2026-12-17)


### Bug Fixes

* keep rules zones to the IANA root and cover the wildcard ccTLDs ([#277](https://github.com/alltuner/vacant/issues/277)) ([87a7e0b](https://github.com/alltuner/vacant/commit/87a7e0b2d03ce4e507cf8a59ba350c7ddaf95300))

## [0.4.28](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.27...vacant-py-v0.4.28) (2026-12-16)


### Features

* **mcp:** mark check_domains as read-only for MCP clients ([#274](https://github.com/alltuner/vacant/issues/274)) ([5969d6c](https://github.com/alltuner/vacant/commit/5969d6cf616ddec3797186875bf874c638478c26))

## [0.4.27](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.25...vacant-py-v0.4.27) (2026-12-16)


### Miscellaneous Chores

* **vacant-py:** Synchronize vacant versions

## [0.4.25](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.24...vacant-py-v0.4.25) (2026-12-15)


### Features

* check the registrable name when the input is a subdomain ([#267](https://github.com/alltuner/vacant/issues/267)) ([0312c38](https://github.com/alltuner/vacant/commit/0312c382ce859688c7c3692494099688e53cbbb0))
* **mcp:** move the Python MCP server to the mcp 2 SDK ([#263](https://github.com/alltuner/vacant/issues/263)) ([53f29f9](https://github.com/alltuner/vacant/commit/53f29f92631adda7c71171a88a6d3e0e28a497a7))


### Bug Fixes

* **mcp:** return an error above 500 names instead of dropping the rest ([#266](https://github.com/alltuner/vacant/issues/266)) ([a77d145](https://github.com/alltuner/vacant/commit/a77d145e2554263f996c85807c951190e75e69b8))
* **python:** two first check_many calls at the same time no longer hang the process ([53f29f9](https://github.com/alltuner/vacant/commit/53f29f92631adda7c71171a88a6d3e0e28a497a7))

## [0.4.24](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.23...vacant-py-v0.4.24) (2026-12-15)


### Bug Fixes

* **mcp:** keep the mcp dependency below 2, so the Python MCP server starts ([#260](https://github.com/alltuner/vacant/issues/260)) ([83cbbf7](https://github.com/alltuner/vacant/commit/83cbbf72da73ba7164d9745834fbf931975d3069))


### Documentation Updates

* link the hosted web app and point the package metadata at the site ([#255](https://github.com/alltuner/vacant/issues/255)) ([bc2c249](https://github.com/alltuner/vacant/commit/bc2c249aa3dd4cd9e52a8bc33962c291c2ef9154))

## [0.4.23](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.22...vacant-py-v0.4.23) (2026-12-15)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#250](https://github.com/alltuner/vacant/issues/250)) ([78b97c0](https://github.com/alltuner/vacant/commit/78b97c0c5874456f0315d57346bd3b08c6635776))

## [0.4.22](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.21...vacant-py-v0.4.22) (2026-12-14)


### Documentation Updates

* shorten the crate, Python and npm READMEs and link to the site ([#248](https://github.com/alltuner/vacant/issues/248)) ([5b04012](https://github.com/alltuner/vacant/commit/5b04012d806eba1b9722c3ad70f81bf567479d43))

## [0.4.21](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.20...vacant-py-v0.4.21) (2026-12-14)


### Documentation Updates

* add the vacant-cli docs and landing site on the All Tuner docs kit ([#246](https://github.com/alltuner/vacant/issues/246)) ([f63370c](https://github.com/alltuner/vacant/commit/f63370c793c165b28208a64c2639c0ce00691b19))

## [0.4.20](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.19...vacant-py-v0.4.20) (2026-12-14)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#216](https://github.com/alltuner/vacant/issues/216)) ([cad548f](https://github.com/alltuner/vacant/commit/cad548f5eb26ce4f0f8ffbfb9c8ab0135fe87d87))

## [0.4.19](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.18...vacant-py-v0.4.19) (2026-10-13)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#208](https://github.com/alltuner/vacant/issues/208)) ([19a5ed7](https://github.com/alltuner/vacant/commit/19a5ed74a46c2580f7ac524621943a3ef993d1b7))

## [0.4.18](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.17...vacant-py-v0.4.18) (2026-10-07)


### Miscellaneous Chores

* **vacant-py:** Synchronize vacant versions

## [0.4.17](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.16...vacant-py-v0.4.17) (2026-10-06)


### Miscellaneous Chores

* **vacant-py:** Synchronize vacant versions

## [0.4.16](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.15...vacant-py-v0.4.16) (2026-10-06)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#182](https://github.com/alltuner/vacant/issues/182)) ([0fe2a1e](https://github.com/alltuner/vacant/commit/0fe2a1eb7878038defc64c17cf50bead82d495a1))
* use hello@alltuner.com as author email ([#186](https://github.com/alltuner/vacant/issues/186)) ([8b99d32](https://github.com/alltuner/vacant/commit/8b99d32487004e62906a0342819ad7f0f9adfd46))

## [0.4.15](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.14...vacant-py-v0.4.15) (2026-07-29)


### Bug Fixes

* reach the TLDs vacant could never confirm ([#174](https://github.com/alltuner/vacant/issues/174)) ([b8949d0](https://github.com/alltuner/vacant/commit/b8949d03ea1f3dc9c06805287412893a3d788394))

## [0.4.14](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.13...vacant-py-v0.4.14) (2026-07-29)


### Miscellaneous Chores

* **vacant-py:** Synchronize vacant versions

## [0.4.13](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.12...vacant-py-v0.4.13) (2026-07-29)


### Miscellaneous Chores

* **vacant-py:** Synchronize vacant versions

## [0.4.12](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.11...vacant-py-v0.4.12) (2026-07-28)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#139](https://github.com/alltuner/vacant/issues/139)) ([47f0ac2](https://github.com/alltuner/vacant/commit/47f0ac24a39a95dd67e2ca29567bd9e1ee7fcc26))

## [0.4.11](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.8...vacant-py-v0.4.11) (2026-06-15)


### Features

* per-zone forbidden-labels policy blocklist ([#135](https://github.com/alltuner/vacant/issues/135)) ([150173c](https://github.com/alltuner/vacant/commit/150173cf64e6495fa7a18d593182cfeff355ad3b))


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#137](https://github.com/alltuner/vacant/issues/137)) ([703271b](https://github.com/alltuner/vacant/commit/703271b77ecc2d69c81b83fb0a1a8a12f8699211))

## [0.4.8](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.7...vacant-py-v0.4.8) (2026-06-09)


### Features

* add MCP registry metadata (server.json + mcp-name) ([#123](https://github.com/alltuner/vacant/issues/123)) ([480c3bd](https://github.com/alltuner/vacant/commit/480c3bd81cc3b5577599210e02d35280b2c49ae6))


### Documentation Updates

* link the hosted web UI (vacant.alltuner.com) from the READMEs ([#121](https://github.com/alltuner/vacant/issues/121)) ([250d375](https://github.com/alltuner/vacant/commit/250d3750d9b2396ef738eb7ad7e646afa81b5ad4))

## [0.4.7](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.6...vacant-py-v0.4.7) (2026-06-09)


### Features

* **python:** add mcp stdio server subcommand ([#118](https://github.com/alltuner/vacant/issues/118)) ([b673e54](https://github.com/alltuner/vacant/commit/b673e54b770cec41775ff0cd3780cb67910e0ec2))

## [0.4.6](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.5...vacant-py-v0.4.6) (2026-06-09)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#112](https://github.com/alltuner/vacant/issues/112)) ([6db88e9](https://github.com/alltuner/vacant/commit/6db88e97d38aae6dc60e83a6023f47004d64d724))


### Documentation Updates

* caveat that available isn't a registrability guarantee ([#117](https://github.com/alltuner/vacant/issues/117)) ([ca6d1e6](https://github.com/alltuner/vacant/commit/ca6d1e62cf218aedc97e6528786f2a57f2e0368f)), closes [#84](https://github.com/alltuner/vacant/issues/84)

## [0.4.5](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.4...vacant-py-v0.4.5) (2026-05-29)


### Bug Fixes

* stop reporting held domains as available; add --verify ([#104](https://github.com/alltuner/vacant/issues/104)) ([426666f](https://github.com/alltuner/vacant/commit/426666f956cd12a116037556215a77a06cb1302b))


### Miscellaneous Chores

* **deps:** harvest RDAP endpoints omitted by the IANA bootstrap ([#108](https://github.com/alltuner/vacant/issues/108)) ([06cb546](https://github.com/alltuner/vacant/commit/06cb5465d379bcfa25e69432c81a5455150e99d1))

## [0.4.4](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.3...vacant-py-v0.4.4) (2026-05-28)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#98](https://github.com/alltuner/vacant/issues/98)) ([457d62b](https://github.com/alltuner/vacant/commit/457d62bea83d00c770905ef11514f6ce03c75ee5))

## [0.4.3](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.2...vacant-py-v0.4.3) (2026-05-13)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#87](https://github.com/alltuner/vacant/issues/87)) ([aaabec7](https://github.com/alltuner/vacant/commit/aaabec718c9195a909fefe4bdd5b0bed2f533377))

## [0.4.2](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.1...vacant-py-v0.4.2) (2026-05-04)


### Bug Fixes

* normalize URL-shaped, IDN, and dirty inputs before zone analysis ([#79](https://github.com/alltuner/vacant/issues/79)) ([12e2f5c](https://github.com/alltuner/vacant/commit/12e2f5ca5b3d0782008e1433699c5696af7e1815))
* stop caching INVALID results to prevent input-shape poisoning ([#77](https://github.com/alltuner/vacant/issues/77)) ([f3bcd39](https://github.com/alltuner/vacant/commit/f3bcd395170f94b8bde53182bf9bf4e95bcbe43c))


### Miscellaneous Chores

* **python:** ship _core.pyi stub and py.typed marker ([#80](https://github.com/alltuner/vacant/issues/80)) ([9f16855](https://github.com/alltuner/vacant/commit/9f16855f0d65eff56ff8145ace87e0313d467f1c))

## [0.4.1](https://github.com/alltuner/vacant/compare/vacant-py-v0.4.0...vacant-py-v0.4.1) (2026-05-04)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#71](https://github.com/alltuner/vacant/issues/71)) ([2c32f89](https://github.com/alltuner/vacant/commit/2c32f89407c335a81a26cbfd49d9da2376940dc4))

## [0.4.0](https://github.com/alltuner/vacant/compare/vacant-py-v0.3.6...vacant-py-v0.4.0) (2026-05-03)


### Features

* **deps:** upgrade pyo3 0.22 to 0.28 ([#43](https://github.com/alltuner/vacant/issues/43)) ([50f8085](https://github.com/alltuner/vacant/commit/50f8085c1812ab4a17fbffd90706fbdbdacd7978))


### Miscellaneous Chores

* cut unified 0.4.0 baseline (engine + python) ([#47](https://github.com/alltuner/vacant/issues/47)) ([2db06b9](https://github.com/alltuner/vacant/commit/2db06b973b0e755e9674dafc1c74ca0833c97a8f))
* **py:** cut 0.4.0 baseline ([b1db11a](https://github.com/alltuner/vacant/commit/b1db11a90308aa071e21a64cb682889956de1e17))
* rename binding crate vacant-py -&gt; vacant-pyext ([#48](https://github.com/alltuner/vacant/issues/48)) ([ccae6cc](https://github.com/alltuner/vacant/commit/ccae6cc79e01022f57b70722cf9c3bae71f109b7))

## [0.3.6](https://github.com/alltuner/vacant/compare/vacant-py-v0.3.5...vacant-py-v0.3.6) (2026-05-03)


### Miscellaneous Chores

* import vacant-py into the workspace; promote rules to top-level rules/ ([#33](https://github.com/alltuner/vacant/issues/33)) ([60b4bc3](https://github.com/alltuner/vacant/commit/60b4bc3e56d29229c995ab462412d0a7dfe7791b))

## [0.3.5](https://github.com/alltuner/vacant-py/compare/v0.3.4...v0.3.5) (2026-05-03)


### Bug Fixes

* gate downstream jobs on resolved tag, not transitive success() ([0077ba0](https://github.com/alltuner/vacant-py/commit/0077ba066ab240ef595d07cefa78e2c334be9e33))

## [0.3.4](https://github.com/alltuner/vacant-py/compare/v0.3.3...v0.3.4) (2026-05-03)


### Bug Fixes

* bump manylinux to 2_28 + allow rebuilding existing tags ([#4](https://github.com/alltuner/vacant-py/issues/4)) ([218af67](https://github.com/alltuner/vacant-py/commit/218af67328d133f99e700ff0bf945eca1cfecb50))

## [0.3.3](https://github.com/alltuner/vacant-py/compare/v0.3.2...v0.3.3) (2026-05-03)


### Miscellaneous Chores

* match vaultuner renovate config shape ([#2](https://github.com/alltuner/vacant-py/issues/2)) ([a28bf3d](https://github.com/alltuner/vacant-py/commit/a28bf3d02e2b535e5c423110530d81bf1e50875e))

## [0.3.2](https://github.com/alltuner/vacant-py/compare/v0.3.1...v0.3.2) (2026-05-03)


### Features

* initial vacant-py scaffold ([3c45d69](https://github.com/alltuner/vacant-py/commit/3c45d69a01698adb70ca3f35874c4a526973d5aa))


### CI/CD Changes

* drop pypi environment from publish job ([6d560a6](https://github.com/alltuner/vacant-py/commit/6d560a680ffa2896bc3088d014e9a08fd3c47c23))
