# Current handoff

The active sheet is design/esp32-s3-devkit-lipo-study.kicad_sch. The checked version is `6e16d59-dirty-tree-beb98cba3e2d`.
The [placement check](../reviews/evidence/checks/u3-placement.md) confirms U3 is placed at the Rev B offset. All ten pins await wiring. The user will place C2, R12 and R24 and wire the [bridge circuit](../visuals/explanations/2026-12-09-explain-ch340x.png).
S-07, S-08 and S-21 await checking on the completed bridge. Q-001 tracks the two switch footprints.

The bridge has subsequent user edits and awaits a saved, closed editor for completion. The [USB-UART receptacle guide](../visuals/explanations/2026-12-09-explain-usb-uart-receptacle.png) is ready from a scratch schematic. All 23 receptacle, resistor and diode pins match the Rev B groups after mapping the shell pin.

The [native USB port guide](../visuals/explanations/2026-12-09-explain-native-usb-otg.png) is ready. Its scratch netlist confirms the receptacle, CC resistors, diode and U4 peers against Rev B. Placement of USB-UART1 and completion of U3 await the closed editor.
