# U3 placement

Design version `6e16d59-dirty-tree-beb98cba3e2d`. The CH340X symbol is at (168.91, 114.30) mm, matching the Rev B displacement from U4. Its assigned footprint is Package_SO:MSOP-10_3x3mm_P0.5mm.

Compare the [new netlist](../runs/2026-12-09-6e16d59-dirty-tree-beb98cba3e2d-netlist-esp32-s3-devkit-lipo-study.xml) to the [previous export](../runs/2026-12-09-79486ba-dirty-tree-4198e04f78aa-netlist-esp32-s3-devkit-lipo-study.xml). U3 is the sole new component and its ten pins have individual unconnected nets. Prior component values, footprint assignments and numbered net endpoints match. Full bridge verification awaits wiring. S-21 remains open. The [ERC report](../runs/2026-12-09-6e16d59-dirty-tree-beb98cba3e2d-erc-esp32-s3-devkit-lipo-study.json) contains 5 power pin not driven (error), 10 pin not connected (error), 2 pin not driven (error).
