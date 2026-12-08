# U4 signal labels

The schematic saved at 11:12:53 on 8 December 2026 has design version 5a027ac-dirty-tree-aea3b39efa35. KiCad 10.0.3 exported U4.28 on /GPIO35, U4.29 on /GPIO36 and U4.30 on /GPIO37, matching the numbered nodes in the pinned Rev B netlist. Comparing the three pins against the blank baseline with tools/netcmp.py shows all three added.

S-21 remains not checked for signoff. Staged ERC reported 36 unconnected pins, two undriven power inputs, one undriven input, three isolated labels and one dangling wire end. The GPIO37 label is 0.0825 mm inside its wire end. Its net assignment is correct. EXT2 and the remainder of the board are pending.

- [ERC](../runs/2026-12-08-5a027ac-dirty-tree-aea3b39efa35-erc-esp32-s3-devkit-lipo-study.json)
- [Exported netlist](../runs/2026-12-08-5a027ac-dirty-tree-aea3b39efa35-netlist-esp32-s3-devkit-lipo-study.xml)
- [Manifest](../runs/2026-12-08-5a027ac-dirty-tree-aea3b39efa35-manifest-esp32-s3-devkit-lipo-study.json)
