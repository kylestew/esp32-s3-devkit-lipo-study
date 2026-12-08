"""Compare expansion header pin names and U4 peers against the legacy reference."""
import argparse
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("reference", type=Path)
parser.add_argument("export", type=Path)
parser.add_argument("headers", nargs="+")
args = parser.parse_args()
blocks = args.reference.read_text().split("(net (code ")[1:]
exported = ET.parse(args.export).findall(".//nets/net")
for header in args.headers:
    expected = {}
    actual = {}
    for block in blocks:
        nodes = re.findall(r'\(node \(ref (\w+)\) \(pin (\d+)\)', block)
        token = re.search(r'\(name ("(?:\\.|[^"])*"|[^)]+)\)', block)[1]
        name = json.loads(token) if token.startswith('"') else token
        for ref, pin in nodes:
            if ref == header:
                expected[int(pin)] = (name, {p for r, p in nodes if r == "U4"})
    for net in exported:
        peers = {u.get("pin") for u in net.findall("node[@ref='U4']")}
        for pin in net.findall(f"node[@ref='{header}']"):
            actual[int(pin.get("pin"))] = (net.get("name"), peers)
    assert set(expected) == set(range(1, 23))
    assert actual == expected, {i: (n, actual.get(i)) for i, n in expected.items() if actual.get(i) != n}
    print(f"{header}: all 22 pin names and U4 peer sets match Rev B.")
