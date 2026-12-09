# Battery and external power sensing

The checked design version is `6069f7c-dirty-tree-9237bc4d70fc`. R6, R7, R8 and R9 use the published positions relative to U4. The [reference comparison](../../../tools/check_captured_nets.py) confirmed all 61 captured nets including each numbered resistor pin and both GPIO connections. The previous components passed the restricted netlist comparison.

The nominal unloaded midpoint voltages are VBAT × 150/620 on GPIO6 and +5V × 470/690 on GPIO5. These are calculations, not hardware measurements. Whole-design S-21 remains open. Staged ERC reported 2 power pin not driven (error), 1 isolated pin label (warning).

- [Manifest](../runs/2026-12-09-6069f7c-dirty-tree-9237bc4d70fc-manifest-esp32-s3-devkit-lipo-study.json)
- [Netlist](../runs/2026-12-09-6069f7c-dirty-tree-9237bc4d70fc-netlist-esp32-s3-devkit-lipo-study.xml)
- [ERC](../runs/2026-12-09-6069f7c-dirty-tree-9237bc4d70fc-erc-esp32-s3-devkit-lipo-study.json)
