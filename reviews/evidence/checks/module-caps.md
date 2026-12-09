# Module supply capacitors

The checked design version is `b4880e7-dirty-tree-f938b45e6782`. C6 and C7 sit at (245.11, 53.34) and (265.43, 53.34) mm, matching the Rev B schematic offsets from U4. C6 is 22 µF in 0603 and C7 is 100 nF in 0402. Their specification fields record the reference voltage, dielectric and tolerance.

The [capture comparison](../../../tools/check_captured_nets.py) checked the saved netlist against the reference. C6.1 and C7.2 share +3.3V with U4.2. C6.2 and C7.1 share ground. All 61 captured nets match. This is schematic evidence for S-08 at U4. Bypass performance and PCB placement await later review. Whole-design S-21 remains open. ERC reported 2 power pin not driven (error), 1 isolated pin label (warning).

- [Manifest](../runs/2026-12-09-b4880e7-dirty-tree-f938b45e6782-manifest-esp32-s3-devkit-lipo-study.json)
- [Netlist](../runs/2026-12-09-b4880e7-dirty-tree-f938b45e6782-netlist-esp32-s3-devkit-lipo-study.xml)
- [ERC](../runs/2026-12-09-b4880e7-dirty-tree-f938b45e6782-erc-esp32-s3-devkit-lipo-study.json)
