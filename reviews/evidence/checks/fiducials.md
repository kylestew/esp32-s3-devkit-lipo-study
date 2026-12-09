# Rev B fiducial capture

Design version `1e42ed0-dirty-tree-19dcb71b9902`. This check covers the fiducial portion of S-21.

Compared FID1 through FID4 with the pinned Rev B schematic and extracted the project footprint from its board. All four symbols share x = 307.34 mm and have y positions of 177.80, 198.12, 218.44 and 238.76 mm. Each uses an isolated Fid1 pin and the Fiducial1x3 footprint with a 1 mm copper pad and 0.127 mm mask expansion per side.

KiCad exported the saved sheet. The captured-net comparison against the Rev B netlist matched all 65 nets. ERC reported the two existing undriven power pins and the single-pin VBAT label. Board placement is pending.

[Manifest](../runs/2026-12-09-1e42ed0-dirty-tree-19dcb71b9902-manifest-esp32-s3-devkit-lipo-study.json) [ERC](../runs/2026-12-09-1e42ed0-dirty-tree-19dcb71b9902-erc-esp32-s3-devkit-lipo-study.json) [Netlist](../runs/2026-12-09-1e42ed0-dirty-tree-19dcb71b9902-netlist-esp32-s3-devkit-lipo-study.xml)
