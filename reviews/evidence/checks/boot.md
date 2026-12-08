# Manual boot switch

KiCad checked version `3e2d49f-dirty-tree-d5ba84e3ade1`. R15 and BUT1 were placed at (280.67, 232.41) and (280.67, 254.00) mm, preserving the Rev B offsets from RST1.

Compare the four numbered R15 and BUT1 nodes in the pinned Rev B .net file with the exported XML. R15.1 shares GPIO0 with U4.27 and EXT2.14. R15.2 joins BUT1.1 and BUT1.2 joins ground. All four names match. The netcmp check restricted to all previously placed physical components found no connectivity or value differences. Both header checks passed. Q-001 covers the pending switch footprints.

S-21 remains open. Staged ERC reported 3 power pin not driven (error).

- [Manifest](../runs/2026-12-08-3e2d49f-dirty-tree-d5ba84e3ade1-manifest-esp32-s3-devkit-lipo-study.json)
- [ERC](../runs/2026-12-08-3e2d49f-dirty-tree-d5ba84e3ade1-erc-esp32-s3-devkit-lipo-study.json)
- [Netlist](../runs/2026-12-08-3e2d49f-dirty-tree-d5ba84e3ade1-netlist-esp32-s3-devkit-lipo-study.xml)
