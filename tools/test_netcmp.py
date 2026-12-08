"""Regression checks for netcmp.py; no KiCad installation required."""

import subprocess
import sys
import tempfile
from pathlib import Path
import unittest

TOOL = Path(__file__).with_name("netcmp.py")


def netlist(nets, parts=None):
    comps = "".join(f'<comp ref="{r}"><value>{v}</value><footprint>{f}</footprint></comp>'
                    for r, (v, f) in (parts or {}).items())
    body = "".join(f'<net code="{i}" name="{name}">' +
                   "".join(f'<node ref="{r}" pin="{p}"/>' for r, p in nodes) + "</net>"
                   for i, (name, nodes) in enumerate(nets.items(), 1))
    return f'<export version="E"><components>{comps}</components><nets>{body}</nets></export>'


class NetcmpTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

    def run_cmp(self, a, b, *args):
        pa, pb = Path(self.temp.name, "a.xml"), Path(self.temp.name, "b.xml")
        pa.write_text(a); pb.write_text(b)
        return subprocess.run([sys.executable, str(TOOL), str(pa), str(pb), *args],
                              capture_output=True, text=True)

    def test_renamed_net_and_swapped_resistor_still_match(self):
        a = netlist({"IN": [("R1", "1"), ("U1", "3")], "GND": [("R1", "2"), ("U1", "4")]})
        b = netlist({"Net-1": [("R1", "2"), ("U1", "3")], "Net-2": [("R1", "1"), ("U1", "4")]})
        r = self.run_cmp(a, b)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("0 mismatching", r.stdout)

    def test_swapped_ic_pins_mismatch(self):
        a = netlist({"IN": [("R1", "1"), ("U1", "3")]})
        b = netlist({"IN": [("R1", "1"), ("U1", "4")]})
        r = self.run_cmp(a, b)
        self.assertEqual(r.returncode, 1)
        self.assertIn("A-ONLY", r.stdout)
        self.assertIn("B-ONLY", r.stdout)

    def test_refs_restriction_ignores_other_parts(self):
        a = netlist({"IN": [("R1", "1"), ("U1", "3"), ("C9", "1")]})
        b = netlist({"IN": [("R1", "1"), ("U1", "3")]})
        self.assertEqual(self.run_cmp(a, b).returncode, 1)
        self.assertEqual(self.run_cmp(a, b, "--refs", "R1,U1").returncode, 0)

    def test_values_diff(self):
        a = netlist({"IN": [("R1", "1")]}, {"R1": ("10k", "R_0603")})
        b = netlist({"IN": [("R1", "1")]}, {"R1": ("4k7", "R_0603")})
        self.assertEqual(self.run_cmp(a, b).returncode, 0)
        r = self.run_cmp(a, b, "--values")
        self.assertEqual(r.returncode, 1)
        self.assertIn("DIFF   R1", r.stdout)


if __name__ == "__main__":
    unittest.main()
