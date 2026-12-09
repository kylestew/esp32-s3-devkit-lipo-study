# Questions and assumptions

Q-001. The Olimex board embeds its YTS-A016-X switch footprint. The working libraries still need an equivalent pad-checked footprint or a project-local copy for RST1 and BUT1. Schematic capture can proceed with that field empty.

Q-002. USB-UART1 uses shell pad 0 on the Olimex board and pin SH on the stock KiCad symbol. The stock GCT USB4105 footprint also has different pad geometry, including 0.65 mm locating holes versus 0.60 mm in Rev B. Resolve the footprint and shield numbering together before layout.

Q-003. Verify the DW02S connector footprint against the embedded Rev B BAT1 pads before assigning it. The reference connects BAT1 pin 1 to VBAT and pin 2 to ground.

Q-003 is resolved. BAT1 uses a project copy of the footprint from the pinned Rev B board. See the [placement check](../reviews/evidence/checks/charger-placement.md).

Q-001 and Q-002 are resolved. The project uses the original switch and USB-C pad geometry from the reference board, with USB shell pads numbered SH to match the symbol. See the [final footprint comparison](../reviews/evidence/checks/complete-capture.md).
