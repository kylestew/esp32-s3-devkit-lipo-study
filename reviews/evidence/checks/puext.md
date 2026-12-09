# pUEXT expansion connector

The checked design version is `5579a71-dirty-tree-54f5651158ca`. The connector centre is at (191.77, 154.94) mm; R19 and R20 are at (157.48, 170.18) and (157.48, 172.72) mm. These are the Rev B symbol positions relative to U4. The connector uses the JST BM10B-SRSS-TB stock footprint.

The [capture comparison](../../../tools/check_captured_nets.py) checked every numbered schematic endpoint in the XML netlist against the published reference. The stock mounting contact MP maps to reference pad 0 on ground. The ten signal and supply pins, mounting contact, and both pins of each resistor match. All 59 captured nets match. The previous components also passed netlist comparison. S-21 remains open. Staged ERC reported 2 power pin not driven (error).

- [Manifest](../runs/2026-12-09-5579a71-dirty-tree-54f5651158ca-manifest-esp32-s3-devkit-lipo-study.json)
- [Netlist](../runs/2026-12-09-5579a71-dirty-tree-54f5651158ca-netlist-esp32-s3-devkit-lipo-study.xml)
- [ERC](../runs/2026-12-09-5579a71-dirty-tree-54f5651158ca-erc-esp32-s3-devkit-lipo-study.json)
