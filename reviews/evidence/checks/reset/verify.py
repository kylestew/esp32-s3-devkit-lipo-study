"""Check all six manual-reset pins against Olimex Rev B and their captured peers."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

source, export = map(Path, sys.argv[1:])
parts = {'R14', 'C8', 'RST1'}
captured = parts | {'U4', 'EXT1', 'EXT2'}
expected, actual = {}, {}
for block in source.read_text().split('(net (code ')[1:]:
    nodes = {(r, p) for r, p in re.findall(r'\(node \(ref (\w+)\) \(pin (\d+)\)', block) if r in captured}
    if any(r in parts for r, _ in nodes):
        expected[re.search(r'\(name ([^)]*)\)', block)[1]] = nodes
for net in ET.parse(export).findall('.//nets/net'):
    nodes = {(n.get('ref'), n.get('pin')) for n in net.findall('node') if n.get('ref') in captured}
    if any(r in parts for r, _ in nodes):
        actual[net.get('name')] = nodes
assert set(expected) == {'+3.3V', 'GND', '/ESP_EN'}
assert actual == expected, (actual, expected)
print('All six reset pins and all captured peers match the three Rev B nets.')
