# Green status LED

The checked design version is `13b8742-dirty-tree-c78947a17336`. R13 and LED1 are on the same row at (254.00, 170.18) and (273.05, 170.18) mm using the Rev B offsets from U4.

The [capture comparison](../../../tools/check_captured_nets.py) compared all 60 captured nets to the reference. R13 pin 1 connects to +3.3V, R13 pin 2 joins LED1 pin 2, and LED1 pin 1 joins U4 pin 31 and EXT2 pin 10. The 59 previous nets passed the restricted before-and-after comparison. S-21 remains open for whole-design signoff. Staged ERC reported 2 power pin not driven (error).

- [Manifest](../runs/2026-12-09-13b8742-dirty-tree-c78947a17336-manifest-esp32-s3-devkit-lipo-study.json)
- [Netlist](../runs/2026-12-09-13b8742-dirty-tree-c78947a17336-netlist-esp32-s3-devkit-lipo-study.xml)
- [ERC](../runs/2026-12-09-13b8742-dirty-tree-c78947a17336-erc-esp32-s3-devkit-lipo-study.json)
