# Native USB receptacle

The checked design version is `c294743-dirty-tree-40c40f4ec93f`. USB-OTG1 faces left in the Rev B right-hand section. The symbol centre is shifted 15.24 mm left of the translated reference origin for sheet clearance. R16, R17 and D3 use the published offsets from U4.

The [capture comparison](../../../tools/check_captured_nets.py) checked the saved XML against the pinned Olimex netlist. All 59 nets match the numbered endpoints after mapping the connector shield pin to pad 0. Both USB data lines reach the corresponding U4 pins. The two CC resistors, diode polarity, grounds and unused SBU contacts match. Q-002 tracks the unresolved footprint. S-21 remains open for whole-board signoff. Staged ERC reported 2 power pin not driven (error).

- [Manifest](../runs/2026-12-09-c294743-dirty-tree-40c40f4ec93f-manifest-esp32-s3-devkit-lipo-study.json)
- [Netlist](../runs/2026-12-09-c294743-dirty-tree-40c40f4ec93f-netlist-esp32-s3-devkit-lipo-study.xml)
- [ERC](../runs/2026-12-09-c294743-dirty-tree-40c40f4ec93f-erc-esp32-s3-devkit-lipo-study.json)
