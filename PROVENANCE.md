# CoA package provenance

This import was prepared on 2026-10-29 from the user's tested G1 project, on top of public addon
commit `9ba27c4fa742be7af3a0ff7196db314fbd8e7ccb`. Existing WotLK/Legion directories remain unchanged.

| Component | Source and changes |
|---|---|
| GMCommandCenter_CoA 0.2.0-coa | Authored AzerothLabWorks CoA 0.1.0 source and its Lua 5.1 tests; original files matched deployed G1. Community change replaces hardcoded G1 realm exclusivity with explicit per-character/current-realm confirmation. |
| CoAGatheringAlerts 1.0.0 | Qualified gathering server-module client source; all three runtime files matched deployed G1. Protocol 1. No runtime edits in this import. |
| CoALfgTracker 1.0.0 | Local `coa-local-server/client-patches/coa-lfg-tracker` source and tests. The README records the accepted encounter table provenance and its limitations. No runtime edits in this import. |
| COAResourceMonitor 1.0.0 | Installed two-file G1 source, TOC credit AzerothLabWorks. Initial authoring receipt not found in targeted inventory; runtime files preserved unchanged. |
| Community packaging | New release manifest, deterministic ZIP builder, portable installer, documentation and offline tests. |

The reviewed public addon snapshot did not contain a repository license. The newly authored CoA code
and tooling are offered under GPL-2.0-or-later as scoped in [NOTICE-CoA.md](NOTICE-CoA.md). This import
does not infer redistribution permissions for pre-existing WotLK/Legion code, underlying client data
or third-party assets, and does not add a blanket license over them. Their licensing is a separate
review before any combined release that includes them.
No client executables, MPQs, screenshots, DBC files, saved variables or third-party addon binaries
are included. The package hashes provide integrity checks, not an independent publisher signature.

## Separate WeakAuras compatibility package

The later `weakauras-coa-5.21.2-alw.1` release is built from the public Ascension WeakAuras source pinned
in [`third-party/weakauras-coa.json`](third-party/weakauras-coa.json). It is not part of the four-addon
`g1-20261029` manifest and does not change that release's files or hashes.

The six addon directories originate from the WeakAuras team and Ascension contributors, preserved in
the pinned public fork. The package adds the reviewed missing-expiration-time guard in `RegionTypes/Icon.lua`;
it does not copy a personal client, SavedVariables or aura definitions. The standard `Prototypes.lua` range
wrapper remains intact. CoA spell discovery is supplied by the separate server-repository client repair.

The build reads the pinned Git tree, including license files omitted by upstream archive-export rules.
The WeakAuras code, bundled libraries, fonts and sounds retain their respective notices and terms. In
particular, a GPL notice for the addon code does not relicense all included media. See the
[WeakAuras guide](docs/weakauras-coa.md) and generated package provenance for details.

## Separate Gear Advisor package

The `gear-advisor-1.0.1` release preserves the four exact addon runtime files from the
December 23, 2026 local G1 reference test. The source is maintained in
[`CoAGearAdvisor/`](CoAGearAdvisor/) with its Lua fixtures and the checked
[manifest](CoAGearAdvisor/manifest.json). All 21 CoA custom classes and 70 supported
specializations use native identifiers and derived guidance from the retained December 20
server profile. The per-specialization README identifies the source and limits of stat priority
guidance, including the credit to Ascension Sidekick in the retained Playerbots source.

The 760 mock-runtime assertions cover scoring, tooltip integration and the movable launcher.
The reference player confirmed the original advisor and Riftblade planning tooltip. Live
acceptance of the movable launcher remains pending. Only Lua, TOC, original text
documentation, tests and licensing files are included; no DBC or game assets are distributed.

The independent `coa-gear-advisor.json` release manifest preserves the existing
`g1-20261029` four-addon package and the separate WeakAuras release.

## CoA Resource Monitor 1.0.1

The January 1, 2027 update corrects talent-boosted Rage on the CoA client. The Lua and TOC
match the two files tested in game. The player confirmed a 110 Rage cap alongside 110 Energy.
The Lua 5.1 fixture reproduces the former decimal display and covers the raw tenths scale.

Use `coa-resource-monitor.json` for the standalone package. The four-addon source build now
uses `g1-20261029-r2` with the same server profile and the updated Resource Monitor. The
original `g1-20261029` tag preserves the 1.0.0 files, installer and hashes.
