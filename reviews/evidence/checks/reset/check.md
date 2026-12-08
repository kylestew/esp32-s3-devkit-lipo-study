# Manual reset placement

The checked design version is `916b827-dirty-tree-7e0ba0f9ff5a`. The Rev B legacy schematic locates R14, C8 and RST1 at (9150, 3700), (9600, 4400) and (8400, 9700) mils. Subtracting U4 at (11300, 3700) mils and adding the working U4 origin at (311.15, 88.9) mm places the three symbol centres at (256.54, 88.9), (267.97, 106.68) and (237.49, 241.3) mm. The stock symbols and wire paths accommodate the KiCad module pin arrangement.

Run the [verification script](verify.py) with the Rev B legacy netlist and the saved XML export. The six reset pins and their captured U4 and header peers match across +3.3V, ESP_EN and GND. The header comparison also passes all 44 pins. RST1 still needs its footprint under Q-001.

S-21 remains open for full-design signoff. ERC reported 3 power pin not driven (error).

- [ERC](../../runs/2026-12-08-916b827-dirty-tree-7e0ba0f9ff5a-erc-esp32-s3-devkit-lipo-study.json)
- [Netlist](../../runs/2026-12-08-916b827-dirty-tree-7e0ba0f9ff5a-netlist-esp32-s3-devkit-lipo-study.xml)
- [Manifest](../../runs/2026-12-08-916b827-dirty-tree-7e0ba0f9ff5a-manifest-esp32-s3-devkit-lipo-study.json)
