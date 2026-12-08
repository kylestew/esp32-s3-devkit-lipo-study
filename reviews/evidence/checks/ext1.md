# EXT1 and EXT2 connectivity

KiCad checked design version `84763dd-dirty-tree-29e63a6e6274`. EXT1 uses the reference pin-1 offset from U4 and faces left. EXT2 faces right. The two stock header symbols have the same value and footprint.

Run the [header check](../../../tools/check_study_headers.py) with the Olimex Rev B .net file, the saved XML export below, and EXT1 EXT2. All 44 net names and U4 peer sets match. EXT1.21 is the +5V rail and has no direct U4 peer. This check covers the headers and module only.

S-21 remains not checked for whole-design signoff. ERC reported 3 power pin not driven (error).

- [ERC](../runs/2026-12-08-84763dd-dirty-tree-29e63a6e6274-erc-esp32-s3-devkit-lipo-study.json)
- [Manifest](../runs/2026-12-08-84763dd-dirty-tree-29e63a6e6274-manifest-esp32-s3-devkit-lipo-study.json)
- [Netlist](../runs/2026-12-08-84763dd-dirty-tree-29e63a6e6274-netlist-esp32-s3-devkit-lipo-study.xml)
