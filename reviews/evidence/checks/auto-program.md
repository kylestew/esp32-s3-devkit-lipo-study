# Automatic reset and boot switches

Checked design version `79486ba-dirty-tree-4198e04f78aa`. T1 and T2 are at (110.49, 142.24) and (110.49, 160.02) mm. R22 and R23 are at x = 96.52 mm on the corresponding rows. These are the Rev B offsets from the working U4 origin.

The [comparison script](../../../tools/check_captured_nets.py) compares the reference legacy netlist with the saved XML export. All 45 captured nets have the expected numbered endpoints, including the ten new transistor and resistor pins. DTR# and RTS# are named aliases of the reference bridge outputs. A separate comparison with the last export found no changes to the existing components' connectivity. The scratch CH340X guide passed the same reference comparison across 49 nets. U3 awaits entry on the working sheet.

S-21 remains open for whole-design signoff. Staged ERC reported 3 power pin not driven (error).

- [Manifest](../runs/2026-12-09-79486ba-dirty-tree-4198e04f78aa-manifest-esp32-s3-devkit-lipo-study.json)
- [ERC](../runs/2026-12-09-79486ba-dirty-tree-4198e04f78aa-erc-esp32-s3-devkit-lipo-study.json)
- [Netlist](../runs/2026-12-09-79486ba-dirty-tree-4198e04f78aa-netlist-esp32-s3-devkit-lipo-study.xml)
