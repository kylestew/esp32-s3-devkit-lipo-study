#!/usr/bin/env python3
"""Compare two KiCad XML netlists (kicad-cli sch export netlist --format kicadxml).

Nets are compared as sets of pin endpoints (REF.PIN), not by net name, so renamed nets
still match. Use it for the "netlist read-back" after a capture step (before vs. after,
or design vs. reference schematic).

  tools/netcmp.py A.xml B.xml                 # all refs
  tools/netcmp.py A.xml B.xml --refs R1,R2,U1  # only these refs (pins on other refs ignored)
  tools/netcmp.py A.xml B.xml --pins U1=1,2,3  # only these pins of U1 (others ignored)
  tools/netcmp.py A.xml B.xml --nonpolar R,C,FB,L  # swap-insensitive 2-pin parts (default)
  tools/netcmp.py A.xml B.xml --values         # also diff value/footprint per ref

Exit 0 when every restricted net matches, 1 otherwise. Every normalization used is printed
first; record it in the check record. A match under a restriction is NOT circuit equivalence.
"""

import argparse
import re
import sys
import xml.etree.ElementTree as ET


def parse(path):
    root = ET.parse(path).getroot()
    comps = root.find("components")
    parts = {c.get("ref"): (c.findtext("value") or "", c.findtext("footprint") or "")
             for c in (comps if comps is not None else [])}
    nets = {}
    netlist = root.find("nets")
    for n in (netlist if netlist is not None else []):
        nets[n.get("name")] = [(node.get("ref"), node.get("pin")) for node in n]
    return parts, nets


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("a"); ap.add_argument("b")
    ap.add_argument("--refs", default="", help="comma list; restrict to these refs")
    ap.add_argument("--pins", action="append", default=[], help="REF=p1,p2 ; restrict REF to these pins")
    ap.add_argument("--nonpolar", default="R,C,FB,L", help="prefixes whose 2 pins are interchangeable")
    ap.add_argument("--values", action="store_true", help="also compare value/footprint per ref")
    args = ap.parse_args()

    refs = set(filter(None, args.refs.split(",")))
    pins = {k: set(v.split(",")) for k, v in (p.split("=", 1) for p in args.pins)}
    nonpolar = set(filter(None, args.nonpolar.split(",")))

    print("normalizations:",
          f"refs={'all' if not refs else sorted(refs)}",
          f"pins={pins or 'all'}",
          f"nonpolar={sorted(nonpolar)}")

    def keep(ref, pin):
        if ref in pins and pin not in pins[ref]:
            return False
        return not refs or ref in refs

    def norm(ref, pin):
        prefix = re.match(r"[A-Za-z]+", ref or "").group(0) if ref else ""
        return f"{ref}.x" if prefix in nonpolar else f"{ref}.{pin}"

    def endpoint_sets(nets):
        out = {}
        for name, nodes in nets.items():
            key = frozenset(norm(r, p) for r, p in nodes if keep(r, p))
            if key:
                out.setdefault(key, []).append(name)
        return out

    pa, na = parse(args.a)
    pb, nb = parse(args.b)
    sa, sb = endpoint_sets(na), endpoint_sets(nb)
    bad = 0
    for key in sorted(set(sa) | set(sb), key=lambda s: sorted(s)):
        in_a, in_b = key in sa, key in sb
        tag = "OK  " if in_a and in_b else ("A-ONLY" if in_a else "B-ONLY")
        bad += not (in_a and in_b)
        print(f"{tag:6} {','.join(sa.get(key, ['-']))} | {','.join(sb.get(key, ['-']))} | {' '.join(sorted(key))}")
    print(f"nets: {len(sa)} in A, {len(sb)} in B, {bad} mismatching")

    if args.values:
        for ref in sorted(set(pa) | set(pb)):
            if refs and ref not in refs:
                continue
            if pa.get(ref) != pb.get(ref):
                bad += 1
                print(f"DIFF   {ref}: {pa.get(ref)} | {pb.get(ref)}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
