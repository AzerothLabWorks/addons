# CoA Resource Monitor 1.0.1

See Health, Mana, Rage and Energy in one movable panel. The addon reads the client’s resource
values and requires no server module or GM permissions.

## Rage above 100

The old display divided both numbers by ten whenever the Rage cap exceeded 100. A talent that
raises the cap to 110 now shows **104 / 110** at 104 Rage. The previous display read **10.4 / 11.0**.
The fix affects the text. Your resource gains, equipment and talents work as before.

A player confirmed **0 / 110** Rage and **110 / 110** Energy together on a Venomancer in CoA.
The Lua 5.1 tests also cover a 100-point cap, changing the cap while playing and a client reporting
1,000 raw units for a standard full Rage bar. While the client reports a zero maximum, the bar
stays visible with a temporary cap of 100.

## Install or update

1. [Download COAResourceMonitor-1.0.1.zip](https://github.com/AzerothLabWorks/addons/releases/download/resource-monitor-1.0.1/COAResourceMonitor-1.0.1.zip) and close the game.
2. Copy the extracted `COAResourceMonitor` folder into `Interface/AddOns`, replacing the previous
   copy. Check that the path ends in `COAResourceMonitor/COAResourceMonitor.toc`.
3. Restart the game and enable the addon at character selection. If you already installed 1.0.1
   locally, you have the same fix.

Drag the unlocked panel with the left mouse button. Use `/crm lock` to keep it in place,
`/crm unlock` to move it or `/crm reset` to restore the default position. Settings are saved in
`COAResourceMonitorDB`. Updating the addon folder preserves your settings.

## Build from source

From the repository root, use Python 3.10+ and an unused output directory.

```bash
python tools/coa-release/package.py --manifest coa-resource-monitor.json --output dist/resource-monitor-1.0.1
```

The ZIP contains `COAResourceMonitor.lua`, `COAResourceMonitor.toc`, this guide and `COPYING`.
The release includes `release.json` and `SHA256SUMS` alongside the ZIP.

## License

Copyright (C) 2026 AzerothLabWorks. This authored addon code is GPL-2.0-or-later, without warranty;
see `COPYING`. No game texture assets are bundled.
