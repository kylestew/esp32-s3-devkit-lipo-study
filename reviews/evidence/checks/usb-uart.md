# USB-UART bridge and receptacle

KiCad checked version `09386a3-dirty-tree-3cad19852fff`. U3, C2 and the user's supply and signal wiring were retained. R12 selects push-pull DTR. R24 feeds GPIO44 from U3 TX. USB-UART1, R5, R3 and D1 complete the port. Small placement and wire offsets accommodate the stock symbols and existing wiring.

The [capture check](../../../tools/check_captured_nets.py) compares the pinned Rev B netlist to the saved working export. All 54 captured nets match their numbered endpoints. The comparison maps Olimex shell pad 0 to the stock schematic pin SH. This verifies schematic connectivity only. Q-002 tracks the unmapped connector footprint.

S-21 remains open for the complete board. The staged ERC counts are 2 power pin not driven (error).

- [Manifest](../runs/2026-12-09-09386a3-dirty-tree-3cad19852fff-manifest-esp32-s3-devkit-lipo-study.json)
- [Netlist](../runs/2026-12-09-09386a3-dirty-tree-3cad19852fff-netlist-esp32-s3-devkit-lipo-study.xml)
- [ERC](../runs/2026-12-09-09386a3-dirty-tree-3cad19852fff-erc-esp32-s3-devkit-lipo-study.json)
