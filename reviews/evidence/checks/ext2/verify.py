"""Compare every EXT2 pin and its U4 peers with the Olimex Rev B netlist."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

reference, exported = map(Path, sys.argv[1:])
expected = {}
for block in reference.read_text().split('(net (code ')[1:]:
    name = re.search(r'\(name ([^)]*)\)', block)[1]
    nodes = re.findall(r'\(node \(ref (\w+)\) \(pin (\d+)\)', block)
    for ref, pin in nodes:
        if ref == 'EXT2':
            expected[int(pin)] = (name, {p for r, p in nodes if r == 'U4'})
actual = {}
for net in ET.parse(exported).findall('.//nets/net'):
    for pin in net.findall("node[@ref='EXT2']"):
        actual[int(pin.get('pin'))] = (net.get('name'), {u.get('pin') for u in net.findall("node[@ref='U4']")})
assert set(expected) == set(range(1,23))
assert actual == expected, [(pin, expected[pin], actual.get(pin)) for pin in expected if expected[pin] != actual.get(pin)]
print('All 22 EXT2 pin names and U4 peer sets match Olimex Rev B.')
