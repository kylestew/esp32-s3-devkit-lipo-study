"""Run with KiCad Python from the study root: verify.py NETLIST_XML DESIGN_DIR."""
import sys
import re
import tempfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
import pcbnew as k

xml = ET.parse(sys.argv[1])
design = Path(sys.argv[2]).resolve()
ref_dir = next(Path("references/olimex/HARDWARE").glob("*Rev_B"))
source = k.LoadBoard(str(next(ref_dir.glob("*.kicad_pcb")).resolve()))
target = k.BOARD()
parts = {p.get("ref"): p.findtext("footprint") for p in xml.findall(".//components/comp")}
expected_refs = set(re.findall(r'\(comp \(ref ([^)]+)\)', next(ref_dir.glob("*.net")).read_text()))
assert set(parts) == expected_refs
expected_groups = defaultdict(set)
actual_groups = {frozenset((n.get("ref"), n.get("pin")) for n in net) for net in xml.findall(".//nets/net")}

def alias(ref, number):
    if number == "0":
        if ref.startswith("USB-"):
            return "SH"
        if ref == "pUEXT1":
            return "MP"
    return number

def pad_specs(fp, ref):
    specs = []
    for p in fp.Pads():
        specs.append((
            alias(ref, p.GetNumber()), tuple(p.GetPosition()), tuple(p.GetSize()), p.GetShape(),
            p.GetAttribute(), tuple(p.GetOffset()), tuple(p.GetDrillSize()), p.GetDrillShape(),
            p.GetOrientationDegrees() % 180, tuple(p.GetLayerSet().Seq()),
            p.GetRoundRectRadiusRatio(), p.GetChamferRectRatio(),
            p.GetLocalClearance(), p.GetLocalZoneConnection(),
            tuple(p.GetSolderMaskExpansion(layer) for layer in (k.F_Mask,k.B_Mask) if p.IsOnLayer(layer)),
            tuple(tuple(p.GetSolderPasteMargin(layer)) for layer in (k.F_Paste,k.B_Paste) if p.IsOnLayer(layer)),
        ))
    return sorted(specs, key=repr)

# KiCad writes a front-side, zero-rotation library representation even for flipped headers.
sys.path.insert(0, str(Path("tools").resolve()))
from sch_crop import parse_items, item_kind

def artwork(text):
    children = parse_items("(kicad_sch " + text[text.index("\n"):])
    result = []
    for child in children:
        kind = item_kind(child)
        if not (kind.startswith("fp_") or kind in ("model", "zone")):
            continue
        child = re.sub(r'\(uuid "[^"]+"\)', "", child)
        child = child.replace("${KIPRJMOD}/../" + str(ref_dir) + "/3d/", "${KIPRJMOD}/3d/")
        # Round numerical coordinates only; legacy flip/rotate round trips differ by nanometres.
        child = re.sub(r'(?<=[ (])[-+]?\d+\.\d+(?=[ )])',
                       lambda m: format(round(float(m[0]), 4) or 0, "g"), child)
        result.append(" ".join(child.split()))
    return sorted(result)

temporary = tempfile.TemporaryDirectory()
temp_library = Path(temporary.name) / "reference.pretty"
temp_library.mkdir()
io = k.PCB_IO_KICAD_SEXPR()

model_count = 0
pad_count = 0
for ref, library_id in sorted(parts.items()):
    lib, name = library_id.split(":")
    directory = design / (lib + ".pretty")
    ref_fp = next(f for f in source.GetFootprints() if f.GetReference() == ref)
    fp = k.FootprintLoad(str(directory), name)
    assert fp, (ref, library_id)
    target.Add(fp)
    if ref_fp.IsFlipped():
        fp.Flip(fp.GetPosition(), k.FLIP_DIRECTION_TOP_BOTTOM)
    fp.SetOrientation(ref_fp.GetOrientation())
    fp.SetPosition(ref_fp.GetPosition())
    expected, actual = pad_specs(ref_fp, ref), pad_specs(fp, ref)
    assert expected == actual, (ref, [p for p in expected if p not in actual][:1], [p for p in actual if p not in expected][:1])
    assert fp.GetLocalClearance()==ref_fp.GetLocalClearance(), ref
    for pad in ref_fp.Pads():
        if pad.GetNumber() and pad.GetNetCode():
            expected_groups[pad.GetNetCode()].add((ref, alias(ref, pad.GetNumber())))
    pad_count += len(actual)
    models = list(fp.Models())
    assert len(models) == len(list(ref_fp.Models())), ref
    for model in models:
        filename = str(model.m_Filename)
        project_path = Path(filename.replace("${KIPRJMOD}", str(Path("design").resolve())))
        assert project_path.is_file(), (ref, filename)
        model_count += 1
    ref_fp.SetFPID(k.LIB_ID("", ref))
    io.FootprintSave(str(temp_library), ref_fp)
    expected_art = artwork((temp_library / (ref+".kicad_mod")).read_text())
    actual_art = artwork((directory / (name+".kicad_mod")).read_text())
    assert expected_art == actual_art, (ref, "artwork or model transform")
    print(f"{ref:12} {len(actual):2} pads  {library_id}")

expected = {frozenset(nodes) for nodes in expected_groups.values()}
# The board may leave schematic single-pin no-connect nets without a net code.
assert {n for n in expected if len(n)>1} == {n for n in actual_groups if len(n)>1}, (expected-actual_groups,actual_groups-expected)
print(f"{len(parts)} references, {len(set(parts.values()))} footprints, {pad_count} pads, {model_count} resolved model instances.")
