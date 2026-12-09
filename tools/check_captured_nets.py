"""Compare the saved capture with the Rev B legacy netlist, including named controls."""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
ref, xml = map(Path, sys.argv[1:])
tree = ET.parse(xml)
parts = {c.get("ref") for c in tree.findall(".//components/comp")}
expected, actual = {}, {}
aliases = {'Net-(R12-Pad2)': '/DTR#', 'Net-(R23-Pad1)': '/RTS#'}
for block in ref.read_text().split('(net (code ')[1:]:
    nodes = frozenset((r, "SH" if r in {"USB-UART1", "USB-OTG1"} and p == "0" else "MP" if r == "pUEXT1" and p == "0" else p) for r,p in re.findall(r'\(node \(ref ([\w-]+)\) \(pin ([\w-]+)\)',block) if r in parts)
    if not nodes: continue
    name = re.search(r'\(name ("(?:\\.|[^"])*"|[^)]+)\)',block)[1].strip('"').replace('\\\\','\\')
    expected[nodes] = aliases.get(name,name)
for net in tree.findall('.//nets/net'):
    actual[frozenset((n.get('ref'), n.get('pin')) for n in net.findall('node'))] = net.get('name')
assert expected.keys() == actual.keys(), (expected.keys()-actual.keys(), actual.keys()-expected.keys())
for nodes, name in expected.items():
    if not name.startswith('Net-'):
        assert actual[nodes] == name, (nodes,name,actual[nodes])
print(f'{len(actual)} captured nets match the Rev B numbered endpoints.')
