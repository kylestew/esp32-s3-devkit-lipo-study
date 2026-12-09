# GPIO pull-ups

The checked design version is `eaaaf8f-dirty-tree-81e7a46c1eaf`. R18, R21 and R27 use their Rev B sheet offsets from U4. Check the XML component values and dnp properties. R18 and R21 are fitted 10 kΩ resistors, and R27 has value NA with the dnp property set. The [capture comparison](../../../tools/check_captured_nets.py) confirms their connections from +3.3V to GPIO3, GPIO10 and GPIO0 respectively. All 61 captured nets match Rev B. The previous endpoints and component fields passed the restricted comparison.

Whole-design S-21 remains open. Staged ERC reported 2 power pin not driven (error), 1 isolated pin label (warning).

- [Manifest](../runs/2026-12-09-eaaaf8f-dirty-tree-81e7a46c1eaf-manifest-esp32-s3-devkit-lipo-study.json)
- [Netlist](../runs/2026-12-09-eaaaf8f-dirty-tree-81e7a46c1eaf-netlist-esp32-s3-devkit-lipo-study.xml)
- [ERC](../runs/2026-12-09-eaaaf8f-dirty-tree-81e7a46c1eaf-erc-esp32-s3-devkit-lipo-study.json)
