# Changelog

This is the changelog of the command and the Rust crate. The packages release together with it: see the [Python package changelog](https://github.com/alltuner/vacant/blob/main/python/CHANGELOG.md) and the [npm package changelog](https://github.com/alltuner/vacant/blob/main/js/CHANGELOG.md).

## [0.4.30](https://github.com/alltuner/vacant/compare/vacant-v0.4.29...vacant-v0.4.30) (2026-12-29)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#291](https://github.com/alltuner/vacant/issues/291)) ([d2cbbd4](https://github.com/alltuner/vacant/commit/d2cbbd4a1f9cf41eafd9ee65458608695318877f))
* **deps:** refresh rules.toml from PSL + RDAP ([#302](https://github.com/alltuner/vacant/issues/302)) ([6208916](https://github.com/alltuner/vacant/commit/6208916dae073ee3195dd6996e352eab0276a0e4))

## [0.4.29](https://github.com/alltuner/vacant/compare/vacant-v0.4.28...vacant-v0.4.29) (2026-12-17)


### Bug Fixes

* ask the parent zone's nameservers when a zone has no NS records ([#280](https://github.com/alltuner/vacant/issues/280)) ([f16b8b3](https://github.com/alltuner/vacant/commit/f16b8b3a2a10c5fe20f7874573333f003d4831dd))
* keep rules zones to the IANA root and cover the wildcard ccTLDs ([#277](https://github.com/alltuner/vacant/issues/277)) ([87a7e0b](https://github.com/alltuner/vacant/commit/87a7e0b2d03ce4e507cf8a59ba350c7ddaf95300))

## [0.4.28](https://github.com/alltuner/vacant/compare/vacant-v0.4.27...vacant-v0.4.28) (2026-12-16)


### Features

* **mcp:** mark check_domains as read-only for MCP clients ([#274](https://github.com/alltuner/vacant/issues/274)) ([5969d6c](https://github.com/alltuner/vacant/commit/5969d6cf616ddec3797186875bf874c638478c26))

## [0.4.27](https://github.com/alltuner/vacant/compare/vacant-v0.4.25...vacant-v0.4.27) (2026-12-16)


### Build System

* **deps:** require rmcp 3.15 in the Rust crate ([#272](https://github.com/alltuner/vacant/issues/272)) ([a435c3d](https://github.com/alltuner/vacant/commit/a435c3d5b5808c421cc919e8c8aa6b27822b8488))

## [0.4.25](https://github.com/alltuner/vacant/compare/vacant-v0.4.24...vacant-v0.4.25) (2026-12-15)


### Features

* check the registrable name when the input is a subdomain ([#267](https://github.com/alltuner/vacant/issues/267)) ([0312c38](https://github.com/alltuner/vacant/commit/0312c382ce859688c7c3692494099688e53cbbb0))


### Bug Fixes

* **mcp:** return an error above 500 names instead of dropping the rest ([#266](https://github.com/alltuner/vacant/issues/266)) ([a77d145](https://github.com/alltuner/vacant/commit/a77d145e2554263f996c85807c951190e75e69b8))

## [0.4.24](https://github.com/alltuner/vacant/compare/vacant-v0.4.23...vacant-v0.4.24) (2026-12-15)


### Documentation Updates

* link the hosted web app and point the package metadata at the site ([#255](https://github.com/alltuner/vacant/issues/255)) ([bc2c249](https://github.com/alltuner/vacant/commit/bc2c249aa3dd4cd9e52a8bc33962c291c2ef9154))

## [0.4.23](https://github.com/alltuner/vacant/compare/vacant-v0.4.22...vacant-v0.4.23) (2026-12-15)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#250](https://github.com/alltuner/vacant/issues/250)) ([78b97c0](https://github.com/alltuner/vacant/commit/78b97c0c5874456f0315d57346bd3b08c6635776))

## [0.4.22](https://github.com/alltuner/vacant/compare/vacant-v0.4.21...vacant-v0.4.22) (2026-12-14)


### Documentation Updates

* shorten the crate, Python and npm READMEs and link to the site ([#248](https://github.com/alltuner/vacant/issues/248)) ([5b04012](https://github.com/alltuner/vacant/commit/5b04012d806eba1b9722c3ad70f81bf567479d43))

## [0.4.21](https://github.com/alltuner/vacant/compare/vacant-v0.4.20...vacant-v0.4.21) (2026-12-14)


### Documentation Updates

* add the vacant-cli docs and landing site on the All Tuner docs kit ([#246](https://github.com/alltuner/vacant/issues/246)) ([f63370c](https://github.com/alltuner/vacant/commit/f63370c793c165b28208a64c2639c0ce00691b19))

## [0.4.20](https://github.com/alltuner/vacant/compare/vacant-v0.4.19...vacant-v0.4.20) (2026-12-14)


### Bug Fixes

* **deps:** keep the ring rustls provider with a scoped deprecation allow ([#230](https://github.com/alltuner/vacant/issues/230)) ([87a9a99](https://github.com/alltuner/vacant/commit/87a9a99781409d9af81d09cd5947a0b51c9b6514))
* **deps:** update rust crate rusqlite to 0.44 ([#242](https://github.com/alltuner/vacant/issues/242)) ([a49f29e](https://github.com/alltuner/vacant/commit/a49f29edd8a41c54699faf01b3ae738ace40d5f0))


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#216](https://github.com/alltuner/vacant/issues/216)) ([cad548f](https://github.com/alltuner/vacant/commit/cad548f5eb26ce4f0f8ffbfb9c8ab0135fe87d87))

## [0.4.19](https://github.com/alltuner/vacant/compare/vacant-v0.4.18...vacant-v0.4.19) (2026-10-13)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#208](https://github.com/alltuner/vacant/issues/208)) ([19a5ed7](https://github.com/alltuner/vacant/commit/19a5ed74a46c2580f7ac524621943a3ef993d1b7))

## [0.4.18](https://github.com/alltuner/vacant/compare/vacant-v0.4.17...vacant-v0.4.18) (2026-10-07)


### Miscellaneous Chores

* **vacant:** Synchronize vacant versions

## [0.4.17](https://github.com/alltuner/vacant/compare/vacant-v0.4.16...vacant-v0.4.17) (2026-10-06)


### Miscellaneous Chores

* **vacant:** Synchronize vacant versions

## [0.4.16](https://github.com/alltuner/vacant/compare/vacant-v0.4.15...vacant-v0.4.16) (2026-10-06)


### Bug Fixes

* **deps:** update rmcp to 3.5.1 and use ServerConfig ([#191](https://github.com/alltuner/vacant/issues/191)) ([6c74332](https://github.com/alltuner/vacant/commit/6c74332784287eb75155c2737675c7c5c66d4d47))


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#182](https://github.com/alltuner/vacant/issues/182)) ([0fe2a1e](https://github.com/alltuner/vacant/commit/0fe2a1eb7878038defc64c17cf50bead82d495a1))
* use hello@alltuner.com as author email ([#186](https://github.com/alltuner/vacant/issues/186)) ([8b99d32](https://github.com/alltuner/vacant/commit/8b99d32487004e62906a0342819ad7f0f9adfd46))

## [0.4.15](https://github.com/alltuner/vacant/compare/vacant-v0.4.14...vacant-v0.4.15) (2026-07-29)


### Bug Fixes

* reach the TLDs vacant could never confirm ([#174](https://github.com/alltuner/vacant/issues/174)) ([b8949d0](https://github.com/alltuner/vacant/commit/b8949d03ea1f3dc9c06805287412893a3d788394))

## [0.4.14](https://github.com/alltuner/vacant/compare/vacant-v0.4.13...vacant-v0.4.14) (2026-07-29)


### Bug Fixes

* reach registries whose RDAP endpoints only speak legacy TLS ([#168](https://github.com/alltuner/vacant/issues/168)) ([c9cb519](https://github.com/alltuner/vacant/commit/c9cb51952f0c0325ade8301643b6ae658c7b59ef))

## [0.4.13](https://github.com/alltuner/vacant/compare/vacant-v0.4.12...vacant-v0.4.13) (2026-07-29)


### Bug Fixes

* **deps:** update rust crate rmcp to v3 ([#167](https://github.com/alltuner/vacant/issues/167)) ([4ba0d91](https://github.com/alltuner/vacant/commit/4ba0d9199adb169f02ba0c6a8d6a87f37765fb98))

## [0.4.12](https://github.com/alltuner/vacant/compare/vacant-v0.4.11...vacant-v0.4.12) (2026-07-28)


### Bug Fixes

* **deps:** update rust crate rmcp to v2 ([#147](https://github.com/alltuner/vacant/issues/147)) ([005c895](https://github.com/alltuner/vacant/commit/005c8951a7ff86b437fe8ed8922e6f2aa5feb451))


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#139](https://github.com/alltuner/vacant/issues/139)) ([47f0ac2](https://github.com/alltuner/vacant/commit/47f0ac24a39a95dd67e2ca29567bd9e1ee7fcc26))

## [0.4.11](https://github.com/alltuner/vacant/compare/vacant-v0.4.9...vacant-v0.4.11) (2026-06-15)


### Features

* per-zone forbidden-labels policy blocklist ([#135](https://github.com/alltuner/vacant/issues/135)) ([150173c](https://github.com/alltuner/vacant/commit/150173cf64e6495fa7a18d593182cfeff355ad3b))


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#137](https://github.com/alltuner/vacant/issues/137)) ([703271b](https://github.com/alltuner/vacant/commit/703271b77ecc2d69c81b83fb0a1a8a12f8699211))

## [0.4.9](https://github.com/alltuner/vacant/compare/vacant-v0.4.8...vacant-v0.4.9) (2026-06-09)


### Features

* **rust,js:** add mcp stdio server subcommand ([#124](https://github.com/alltuner/vacant/issues/124)) ([a1df176](https://github.com/alltuner/vacant/commit/a1df1769f91c244cb9e5cd8fae8472e3c3e13f00))

## [0.4.8](https://github.com/alltuner/vacant/compare/vacant-v0.4.7...vacant-v0.4.8) (2026-06-09)


### Documentation Updates

* link the hosted web UI (vacant.alltuner.com) from the READMEs ([#121](https://github.com/alltuner/vacant/issues/121)) ([250d375](https://github.com/alltuner/vacant/commit/250d3750d9b2396ef738eb7ad7e646afa81b5ad4))

## [0.4.7](https://github.com/alltuner/vacant/compare/vacant-v0.4.6...vacant-v0.4.7) (2026-06-09)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#112](https://github.com/alltuner/vacant/issues/112)) ([6db88e9](https://github.com/alltuner/vacant/commit/6db88e97d38aae6dc60e83a6023f47004d64d724))


### Documentation Updates

* caveat that available isn't a registrability guarantee ([#117](https://github.com/alltuner/vacant/issues/117)) ([ca6d1e6](https://github.com/alltuner/vacant/commit/ca6d1e62cf218aedc97e6528786f2a57f2e0368f)), closes [#84](https://github.com/alltuner/vacant/issues/84)

## [0.4.6](https://github.com/alltuner/vacant/compare/vacant-v0.4.5...vacant-v0.4.6) (2026-05-29)


### Bug Fixes

* **rdap:** retry 429s with Retry-After + backoff, surface status in detail ([#110](https://github.com/alltuner/vacant/issues/110)) ([c413f56](https://github.com/alltuner/vacant/commit/c413f568777e4bc1e5dc51d507f2e2f3629a27cf))

## [0.4.5](https://github.com/alltuner/vacant/compare/vacant-v0.4.4...vacant-v0.4.5) (2026-05-29)


### Bug Fixes

* stop reporting held domains as available; add --verify ([#104](https://github.com/alltuner/vacant/issues/104)) ([426666f](https://github.com/alltuner/vacant/commit/426666f956cd12a116037556215a77a06cb1302b))


### Miscellaneous Chores

* **deps:** harvest RDAP endpoints omitted by the IANA bootstrap ([#108](https://github.com/alltuner/vacant/issues/108)) ([06cb546](https://github.com/alltuner/vacant/commit/06cb5465d379bcfa25e69432c81a5455150e99d1))

## [0.4.4](https://github.com/alltuner/vacant/compare/vacant-v0.4.3...vacant-v0.4.4) (2026-05-28)


### Bug Fixes

* **deps:** update rust crate rusqlite to 0.40 ([#101](https://github.com/alltuner/vacant/issues/101)) ([071308a](https://github.com/alltuner/vacant/commit/071308adfc7f21cf046b218c4f11333157e1a2e4))


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#98](https://github.com/alltuner/vacant/issues/98)) ([457d62b](https://github.com/alltuner/vacant/commit/457d62bea83d00c770905ef11514f6ce03c75ee5))

## [0.4.3](https://github.com/alltuner/vacant/compare/vacant-v0.4.1...vacant-v0.4.3) (2026-05-13)


### Bug Fixes

* **vacant:** bump to 0.4.3 to skip past crates.io collisions ([#95](https://github.com/alltuner/vacant/issues/95)) ([130c79d](https://github.com/alltuner/vacant/commit/130c79da0be8284576555ffba87b888b6276ec84))

## [0.4.1](https://github.com/alltuner/vacant/compare/vacant-v0.4.0...vacant-v0.4.1) (2026-05-13)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#87](https://github.com/alltuner/vacant/issues/87)) ([aaabec7](https://github.com/alltuner/vacant/commit/aaabec718c9195a909fefe4bdd5b0bed2f533377))

## [0.4.0](https://github.com/alltuner/vacant/compare/vacant-v0.4.2...vacant-v0.4.0) (2026-05-04)


### Bug Fixes

* normalize URL-shaped, IDN, and dirty inputs before zone analysis ([#79](https://github.com/alltuner/vacant/issues/79)) ([12e2f5c](https://github.com/alltuner/vacant/commit/12e2f5ca5b3d0782008e1433699c5696af7e1815))
* stop caching INVALID results to prevent input-shape poisoning ([#77](https://github.com/alltuner/vacant/issues/77)) ([f3bcd39](https://github.com/alltuner/vacant/commit/f3bcd395170f94b8bde53182bf9bf4e95bcbe43c))


### Miscellaneous Chores

* convert repo to a Cargo workspace under crates/vacant ([#31](https://github.com/alltuner/vacant/issues/31)) ([ed1df6a](https://github.com/alltuner/vacant/commit/ed1df6ace80b002cff2b77381afc9404a6fc45d2))
* cut unified 0.4.0 baseline (engine + python) ([#47](https://github.com/alltuner/vacant/issues/47)) ([2db06b9](https://github.com/alltuner/vacant/commit/2db06b973b0e755e9674dafc1c74ca0833c97a8f))
* **deps:** refresh rules.toml from PSL + RDAP ([#71](https://github.com/alltuner/vacant/issues/71)) ([2c32f89](https://github.com/alltuner/vacant/commit/2c32f89407c335a81a26cbfd49d9da2376940dc4))
* **engine:** cut 0.4.0 baseline ([a6c9257](https://github.com/alltuner/vacant/commit/a6c9257c89e220262793d68ccd8c0fdc5ed30739))
* release main ([#38](https://github.com/alltuner/vacant/issues/38)) ([92cc2d8](https://github.com/alltuner/vacant/commit/92cc2d853d3bc4727f0dd85dd898e3c4945f0721))
* release main ([#49](https://github.com/alltuner/vacant/issues/49)) ([9f75f3d](https://github.com/alltuner/vacant/commit/9f75f3daf361192be2e2a4aa6ac5336f3f1a0f84))
* release main ([#72](https://github.com/alltuner/vacant/issues/72)) ([f88739d](https://github.com/alltuner/vacant/commit/f88739d424325a6f076da0c4094dc9673336a27a))
* release main ([#78](https://github.com/alltuner/vacant/issues/78)) ([69203ee](https://github.com/alltuner/vacant/commit/69203ee86bc802ab1d704d62cba85aa5daeb415c))

## [0.4.2](https://github.com/alltuner/vacant/compare/v0.4.1...v0.4.2) (2026-05-04)


### Bug Fixes

* normalize URL-shaped, IDN, and dirty inputs before zone analysis ([#79](https://github.com/alltuner/vacant/issues/79)) ([12e2f5c](https://github.com/alltuner/vacant/commit/12e2f5ca5b3d0782008e1433699c5696af7e1815))
* stop caching INVALID results to prevent input-shape poisoning ([#77](https://github.com/alltuner/vacant/issues/77)) ([f3bcd39](https://github.com/alltuner/vacant/commit/f3bcd395170f94b8bde53182bf9bf4e95bcbe43c))

## [0.4.1](https://github.com/alltuner/vacant/compare/v0.4.0...v0.4.1) (2026-05-04)


### Miscellaneous Chores

* **deps:** refresh rules.toml from PSL + RDAP ([#71](https://github.com/alltuner/vacant/issues/71)) ([2c32f89](https://github.com/alltuner/vacant/commit/2c32f89407c335a81a26cbfd49d9da2376940dc4))

## [0.4.0](https://github.com/alltuner/vacant/compare/v0.3.4...v0.4.0) (2026-05-03)


### Miscellaneous Chores

* cut unified 0.4.0 baseline (engine + python) ([#47](https://github.com/alltuner/vacant/issues/47)) ([2db06b9](https://github.com/alltuner/vacant/commit/2db06b973b0e755e9674dafc1c74ca0833c97a8f))
* **engine:** cut 0.4.0 baseline ([a6c9257](https://github.com/alltuner/vacant/commit/a6c9257c89e220262793d68ccd8c0fdc5ed30739))
* **py:** cut 0.4.0 baseline ([b1db11a](https://github.com/alltuner/vacant/commit/b1db11a90308aa071e21a64cb682889956de1e17))

## [0.3.4](https://github.com/alltuner/vacant/compare/v0.3.3...v0.3.4) (2026-05-03)


### Miscellaneous Chores

* convert repo to a Cargo workspace under crates/vacant ([#31](https://github.com/alltuner/vacant/issues/31)) ([ed1df6a](https://github.com/alltuner/vacant/commit/ed1df6ace80b002cff2b77381afc9404a6fc45d2))

## [0.3.3](https://github.com/alltuner/vacant/compare/v0.3.2...v0.3.3) (2026-05-03)


### Bug Fixes

* switch rustls crypto provider from aws-lc-rs to ring ([#30](https://github.com/alltuner/vacant/issues/30)) ([949ab9b](https://github.com/alltuner/vacant/commit/949ab9b1f3bff8f587c0f54f42e667ea829aeff4))


### Miscellaneous Chores

* **deps:** update amannn/action-semantic-pull-request action to v6 ([#28](https://github.com/alltuner/vacant/issues/28)) ([b662989](https://github.com/alltuner/vacant/commit/b662989ed6cf0162f894db65f2da9f5d46e0062b))
* drop pypi-placeholder; vacant is published from alltuner/vacant-py ([#27](https://github.com/alltuner/vacant/issues/27)) ([9e4b45d](https://github.com/alltuner/vacant/commit/9e4b45d5919210fbd0ed89a2cc5ee0d492117f48))

## [0.3.2](https://github.com/alltuner/vacant/compare/v0.3.1...v0.3.2) (2026-05-03)


### Features

* add --version flag and tighten brew formula test ([#24](https://github.com/alltuner/vacant/issues/24)) ([9e7d1f5](https://github.com/alltuner/vacant/commit/9e7d1f52dd5be7cf90c69c9c577e97c1247d25f8))


### Miscellaneous Chores

* **deps:** update astral-sh/setup-uv action to v8 ([#22](https://github.com/alltuner/vacant/issues/22)) ([a687b41](https://github.com/alltuner/vacant/commit/a687b41ae2e07937ec6d864c8a8de5f282a5e335))
* **deps:** update peter-evans/create-pull-request action to v8 ([#23](https://github.com/alltuner/vacant/issues/23)) ([fb2fa60](https://github.com/alltuner/vacant/commit/fb2fa60b3367bd8275ab2638c93ef449b3678e8d))


### CI/CD Changes

* validate PR titles as conventional commits ([#25](https://github.com/alltuner/vacant/issues/25)) ([6af0e5b](https://github.com/alltuner/vacant/commit/6af0e5b7dd8f40a3f57d7a53b74c7addb4d5a832)), closes [#20](https://github.com/alltuner/vacant/issues/20)
* weekly workflow to refresh rules.toml from PSL + RDAP ([#19](https://github.com/alltuner/vacant/issues/19)) ([d352e98](https://github.com/alltuner/vacant/commit/d352e9893cda4aec1a4d83a1ccf2d5c2feb4bf39))

## [0.3.1](https://github.com/alltuner/vacant/compare/v0.3.0...v0.3.1) (2026-05-03)


### Bug Fixes

* **deps:** bump reqwest to 0.13 ([7a038fe](https://github.com/alltuner/vacant/commit/7a038fe7fa0aa4e487d65d94cc79bb8374fbdad4))
* **deps:** bump rusqlite to 0.39 ([595cf6c](https://github.com/alltuner/vacant/commit/595cf6c3821dc8e2c433cf07f96fe31a70ae8f09))
* **deps:** update rust crate thiserror to v2 ([#16](https://github.com/alltuner/vacant/issues/16)) ([df641ce](https://github.com/alltuner/vacant/commit/df641ce1814d0efb973fa405069e993173125837))
* **deps:** update rust crate toml to v1 ([#17](https://github.com/alltuner/vacant/issues/17)) ([fdb248b](https://github.com/alltuner/vacant/commit/fdb248b7d8f3f97e36b1f54e534be40a4ef2a7e4))

## [0.3.0](https://github.com/alltuner/vacant/compare/v0.2.2...v0.3.0) (2026-05-02)


### ⚠ BREAKING CHANGES

* collapse to single crate; rewrite release pipeline

### Features

* collapse to single crate; rewrite release pipeline ([9e42709](https://github.com/alltuner/vacant/commit/9e42709f7da13951ed4b8d389d3f13df780a2f12))
* migrate to hickory 0.26 ([#7](https://github.com/alltuner/vacant/issues/7)) ([f76a633](https://github.com/alltuner/vacant/commit/f76a6338c2a1aded197532a90d665ef2b5d5f899))


### Bug Fixes

* bump vacant-core path-dep version constraint to 0.2.0 ([578f1dd](https://github.com/alltuner/vacant/commit/578f1ddbb6bbf505205981ef56092cfaec682dbe))
* bundle rules.toml inside vacant-cli crate so cargo publish includes it ([f4379a2](https://github.com/alltuner/vacant/commit/f4379a2f645b2f4b8a28fa16b02e7f355da3817b))
* **ci:** drop extra-files; release-please rust type already bumps workspace members ([77d066f](https://github.com/alltuner/vacant/commit/77d066fe22912122f2b38088467c2d92ae9f5151))
* **ci:** drop workspace.dependencies; declare path-dep directly in vacant-cli ([4f3a7e1](https://github.com/alltuner/vacant/commit/4f3a7e1f43800169a144b2423638f5b9909e8496))
* **ci:** give each crate a literal version so release-please can bump it ([fde9597](https://github.com/alltuner/vacant/commit/fde959719b4b12dae826e46cfe91052613627a1b))
* **ci:** per-crate CHANGELOG.md (release-please rejects '..' in path) ([888f94a](https://github.com/alltuner/vacant/commit/888f94a9655d043928a4b0c3b8dc287befc33da7))
* **deps:** update rust crate rand to 0.10 ([#4](https://github.com/alltuner/vacant/issues/4)) ([a1e5de5](https://github.com/alltuner/vacant/commit/a1e5de51f3c5554cb06f76f8cd3670b1ecdf9ccd))
* pack README in vacant-core tarball ([57db13b](https://github.com/alltuner/vacant/commit/57db13b878cfa238d1813a4952b06f4a364b97a7))


### Miscellaneous Chores

* add repository/homepage/keywords/categories to vacant-core ([5b468f0](https://github.com/alltuner/vacant/commit/5b468f0085e5bf73054462264f8d2fbdbb9632b6))
* release main ([#2](https://github.com/alltuner/vacant/issues/2)) ([794f4d1](https://github.com/alltuner/vacant/commit/794f4d1401550940a3af0d60556dba3894787403))
* release main ([#6](https://github.com/alltuner/vacant/issues/6)) ([ecb5ffe](https://github.com/alltuner/vacant/commit/ecb5ffeba10f2af99f8c1d1a414ff1c7e9cb264f))
* release main ([#8](https://github.com/alltuner/vacant/issues/8)) ([c24c7ba](https://github.com/alltuner/vacant/commit/c24c7ba6925602785f4838e3888797b6e656e956))
* release main ([#9](https://github.com/alltuner/vacant/issues/9)) ([b2d0299](https://github.com/alltuner/vacant/commit/b2d0299ac4481249dba9781a2a0c3e76accb2335))


### CI/CD Changes

* add cargo-dist for cross-platform binary distribution ([af86ba8](https://github.com/alltuner/vacant/commit/af86ba8a483a1116aa4920547d03de05fac9fc54))
* add PR-CI (fmt, clippy, build, test) and clear pre-existing lints ([05aff1d](https://github.com/alltuner/vacant/commit/05aff1d7fd09d90fa78fd5b7c3cfbceb92c97d68))
* add release-please workflow for automated versioning ([8e56384](https://github.com/alltuner/vacant/commit/8e56384355bfa63a83adf73ead86388951fb7806))
* align release-please config to alltuner conventions ([baedfcf](https://github.com/alltuner/vacant/commit/baedfcf00e8701adf995a9ec5b4ae94bf53b4478))
* chain dist into release-please via workflow_call (fixes 0.2.2 trigger gap) ([d65a828](https://github.com/alltuner/vacant/commit/d65a82871d33eafd98951a22cd2b613190860ee2))
* filter dist trigger to vacant-v* tags only ([56dad22](https://github.com/alltuner/vacant/commit/56dad2202b0bca91596fd9589ae42bb307e27be2))
* **release:** auto-bump vacant-core path-dep version constraint ([e878273](https://github.com/alltuner/vacant/commit/e878273e8c3db43d70dc0dd875f6c2937566bf97))
* track both crates with linked-versions; publish to crates.io on release ([bc1fe50](https://github.com/alltuner/vacant/commit/bc1fe50a940c7c82f0fcfe9dd41f5b003858485c))
