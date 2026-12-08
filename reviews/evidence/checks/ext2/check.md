# EXT2 capture

Design version `3acd922-dirty-tree-bdeeb29b82f0`. The stock connector uses the pin-1 endpoint offset from U4 in the Rev B schematic, with the contacts facing right. The stock symbol has a different body outline. U4 retains its previous position.

The [comparison script](verify.py) takes the Olimex legacy netlist and the new XML netlist as arguments. It compares every EXT2 pin number, net name and set of U4 peers. All 22 matched, including the three ground contacts. The GPIO37 label now sits on its wire endpoint. This check covers schematic connectivity. Footprint pad geometry and PCB placement await layout review.

S-21 remains open for the unfinished design. Staged ERC reported {('error', 'pin_not_connected'): 19, ('error', 'pin_not_driven'): 1, ('error', 'power_pin_not_driven'): 2}.

- [ERC](../../runs/2026-12-08-3acd922-dirty-tree-bdeeb29b82f0-erc-esp32-s3-devkit-lipo-study.json)
- [Netlist](../../runs/2026-12-08-3acd922-dirty-tree-bdeeb29b82f0-netlist-esp32-s3-devkit-lipo-study.xml)
- [Manifest](../../runs/2026-12-08-3acd922-dirty-tree-bdeeb29b82f0-manifest-esp32-s3-devkit-lipo-study.json)
