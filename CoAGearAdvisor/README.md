# CoA Gear Advisor 1.0.1

A small, standalone gear guidance addon for the reviewed Ascension/Conquest of Azeroth client.
It uses the character's native CoA specialization ID and a table derived from the maintained G1
server data. Its 21 custom classes and 70 specializations include alternate specializations
with IDs 95 through 101.

## Install

Download [Gear Advisor 1.0.1](https://github.com/AzerothLabWorks/addons/releases/tag/gear-advisor-1.0.1)
and its `SHA256SUMS`. Verify the downloaded ZIP with
`Get-FileHash -Algorithm SHA256 'path\to\CoAGearAdvisor-1.0.1.zip'` against the listed checksum.
With the game closed, back up any existing `CoAGearAdvisor` folder, then extract the new folder
under your compatible client's `Interface/AddOns`. The four runtime files
(`CoAGearAdvisor.toc`, `Profiles.lua`, `Scoring.lua` and `Core.lua`) belong immediately
inside that folder. Keep the existing `WTF` directory and saved variable files in place.

Restart the game so the addon is discovered and enable it on the character selection screen if
necessary. The original four-addon `Install-CoAAddons.ps1` is tied to its October 29 release;
Gear Advisor uses this separate manual installation procedure. To roll back, close the game
and restore the previous addon folder, or remove only this addon folder if it was a new installation.

## Use in game

- Click the movable **Gear Advisor** button (initially below the default CoA GM button), or open
  the summary with **/coagear** or **/gearadvisor**. It displays class, specialization, native
  primary stats, recommended priority tiers, armor category and weapon guidance.
  Left-drag the button to move it, and right-click it to restore its default position.
  The button position is saved for each character.
- Before choosing a specialization, or to plan another build, use the left/right arrows. **Auto**
  restores detection of the character's active specialization. A planned specialization is marked
  in both the summary and item tooltips.
- Hover gear in bags, loot windows, shops, the character sheet or item links. The advisor appends
  item fit, priority-stat gains/losses or trade-offs, and signed changes against the equipped slot.
  Rings and trinkets show alternatives for both slots. Two-handed weapons account for the normal
  main/off-hand replacement; talent-dependent two-handed dual wield displays the item stats with
  a pairing note when a reliable replacement cannot be established.
- Toggle tooltip guidance in the panel, or with `/coagear tooltips`.

The reference Runemaster profiles are:

| Specialization | Primary attributes | Weapon guidance |
| --- | --- | --- |
| Engravement (61) | Agility | Two compatible one-handed melee weapons. |
| Glyphic (62) | Intellect and Spirit | Caster-stat staff or usable one-handed weapon and off-hand. |
| Riftblade (63) | Agility | A compatible two-handed weapon. |

Gear comparisons show the item statistics returned by the client. When weapon DPS is available
from the item API (or the compatible bundled tooltip library), the advisor reports the direct
comparable weapon DPS difference. The three Runemaster coefficient examples calculate only the
direct AP and SP terms for Fist of the Ancients, Frigid Blast and Runeblade. These are examples
of base damage scaling before talent interactions, stat conversions, target mitigation, critical
hits or procs. For other builds, damage and healing suitability is expressed through the
relevant role's priority statistics, including direct attack, spell and healing power where present.

Item prices, sockets, set bonuses, active procs and conditional effects are outside the comparison
when the client does not expose their contribution as a listed stat. Hit, expertise and other
secondary rating values depend on the character's level, target and caps. The tool does not
simulate a full damage or healing rotation; mixed gains and losses are shown as trade-offs.
Equipment proficiency and spell requirements still follow the game. The addon never equips,
sells or modifies gear. No background item polling, server protocol or new dependencies are required.

## Data and attribution

The source profile is the [December 20, 2026 G1 realm](https://github.com/AzerothLabWorks/coa-local-server/tree/main/snapshots/g1-20261220) based on
`e49fef4279e96d0de5ea087411461df7e432da7b`, retained core revision
`6eeac317cf1d9d304c77ad3624eae99cbd9b0f43`.

- Native specialization names, primary attributes and IDs are adapted from the mounted
  `ChrSpecs.dbc` (SHA-256 `1a602c618ba0aa24406fe482561d5b98133772d651e069ffc14d7ddd01988894`).
  The core consumes these records in AscensionCoATalentData and AscensionSpecLoot.
- Armor and weapon proficiency guidance is based on the retained Playerbots integration and
  reviewed class/weapon conformance records. The per-spec ordinal PvE advice builds on the
  authored `CoaSpecStatWeights.h` profiles, which credit Ascension Sidekick for stat ordering.
  Their weight magnitudes were calibrated assumptions. This addon uses readable priority tiers,
  starting with verified native attributes and core role output, and does not claim measured weights.
  Mixed source evidence is marked in the individual profiles.
- Runemaster examples use the server's verified coefficient rows for Runeblade (707141;
  0.30 AP and 0.30 SP), Fist of the Ancients (712326; 0.55 AP and 0.20 SP) and Frigid
  Blast (500118; 0.65 SP). Review the SQL and spell behavior before porting to another build.

## Verification

Run from this addon's directory using Lua 5.1:

```sh
luac5.1 -p Profiles.lua Scoring.lua Core.lua
lua5.1 tests/scoring.lua Scoring.lua
lua5.1 tests/integration.lua .
```

Offline tests exercise the real comparison and UI/event code with simulated game APIs. The
reference player reported that the original advisor worked well and requested the movable
launcher on December 23, 2026. Rendered launcher interaction and continued item behavior
remain in-game acceptance checks. Review primary stats and priority order when the deployed class data changes.

## Rebuild the release

From the addon repository root with Python 3.10+:

```sh
python tools/coa-release/package.py --manifest coa-gear-advisor.json --output dist/gear-advisor-1.0.1
```

The output is a standalone ZIP, the release file inventory in `release.json` and
`SHA256SUMS`. The original four-addon release manifest remains separate. See `manifest.json`
in this directory for verified runtime and test fixture hashes.

The authored addon code is provided under GPL-2.0-or-later. See [COPYING](COPYING) and
[the repository's scoped license notice](../NOTICE-CoA.md). The addon uses client resources and
derived guidance only; no original game data files, client binaries or personal settings are packaged.
