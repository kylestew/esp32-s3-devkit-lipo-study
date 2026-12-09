# Finished Rev B schematic capture

Design version `2d901f9-dirty-tree-a2be53144308`. This review covers S-01, S-06 and S-21.

The component inventory matches all 58 references in the pinned Rev B netlist. Running tools/check_captured_nets.py with the published netlist and the saved XML matched all 71 groups of numbered endpoints, including the existing shell pin aliases. ERC returned zero errors, zero warnings and zero exclusions. The existing project rule settings were used.

Run the [footprint assignment check](complete-capture/verify.py) from the project root with the XML path as its argument. Every assigned footprint resolves and every numbered pad set matches the schematic pins. The [copied footprint comparison](complete-capture/checkpads.py), run with KiCad Python and design/Olimex_Rev_B.pretty, confirms numbered pad positions, shapes, sizes, angles and drills against both Rev B receptacles, both switches and L1. USB shell pad 0 maps to SH. The board was used as read-only reference.

The power block includes source selection, battery charging and indication, voltage sensing and the SY8089AAAC step-down regulator. The original R1 pin order was restored, the sense dividers were brought onto the page, and the battery connector and divider now share the VBAT label. The +5 V and GND flags identify the external supply to ERC. The standard CH340X symbol already declares a power output on the 3.3 V rail. The saved [schematic plot](../../../visuals/snapshots/2026-12-09-2d901f9-dirty-tree-a2be53144308-sch-esp32-s3-devkit-lipo-study.svg) shows the completed capture.

These checks establish reference connectivity and schematic completeness. Hardware operation, physical fit of other footprints and PCB layout are outside this check.

[manifest](../runs/2026-12-09-2d901f9-dirty-tree-a2be53144308-manifest-esp32-s3-devkit-lipo-study.json) [erc](../runs/2026-12-09-2d901f9-dirty-tree-a2be53144308-erc-esp32-s3-devkit-lipo-study.json) [netlist](../runs/2026-12-09-2d901f9-dirty-tree-a2be53144308-netlist-esp32-s3-devkit-lipo-study.xml)
