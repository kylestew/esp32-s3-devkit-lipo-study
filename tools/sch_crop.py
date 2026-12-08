#!/usr/bin/env python3
"""Crop a KiCad 10 schematic to a region and/or a set of references, for step pictures.

Usage:
  tools/sch_crop.py IN.kicad_sch OUT.kicad_sch --box X0 Y0 X1 Y1 [--refs R1,R2,...]
                    [--drop-refs R3,...] [--drop-labels A,B] [--drop-box X0 Y0 X1 Y1]...
                    [--margin 5] [--note "text"]

Keeps every top-level item whose coordinates all fall inside the box. Symbols are
additionally filtered by reference: with --refs, only those references (plus power symbols,
whose references start with '#') survive; --drop-refs removes named references. Labels named in
--drop-labels are removed. Kept items are shifted so the box's top-left lands at (margin,
margin) and the paper is set to a custom size that just fits. --note adds a text block at the
bottom of the page. The library symbol table is copied unchanged.

Standard library only. Intended for scratch copies rendered by `tools/kicad.sh explain`; never
write the output under design/.
"""
import argparse
import re
import sys


def parse_items(text):
    """Split the body of (kicad_sch ...) into top-level items (raw strings)."""
    start = text.index("(kicad_sch")
    i = start + len("(kicad_sch")
    depth = 1
    items = []
    n = len(text)
    while i < n and depth > 0:
        c = text[i]
        if c == '"':
            j = i + 1
            while j < n:
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == '"':
                    break
                j += 1
            i = j + 1
            continue
        if c == "(":
            if depth == 1:
                item_start = i
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 1:
                items.append(text[item_start:i + 1])
        i += 1
    return items


COORD_RE = re.compile(r"\((at|xy)\s+(-?[\d.]+)\s+(-?[\d.]+)")


def coords(item):
    return [(float(x), float(y)) for _, x, y in COORD_RE.findall(item)]


def item_kind(item):
    return item[1:].split(None, 1)[0].split("(")[0]


def ref_of(item):
    m = re.search(r'\(property "Reference" "([^"]*)"', item)
    return m.group(1) if m else None


def label_name(item):
    m = re.match(r'\((?:global_label|label|hierarchical_label) "([^"]*)"', item)
    return m.group(1) if m else None


def shift(item, dx, dy):
    def rep(m):
        return f"({m.group(1)} {float(m.group(2)) + dx:.2f} {float(m.group(3)) + dy:.2f}"
    return COORD_RE.sub(rep, item)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--box", nargs=4, type=float, required=True, metavar=("X0", "Y0", "X1", "Y1"))
    ap.add_argument("--refs", default="")
    ap.add_argument("--drop-refs", default="")
    ap.add_argument("--drop-labels", default="")
    ap.add_argument("--margin", type=float, default=8.0)
    ap.add_argument("--note", default="")
    ap.add_argument("--drop-box", nargs=4, type=float, action="append", default=[],
                    metavar=("X0", "Y0", "X1", "Y1"),
                    help="drop any non-library item with a coordinate inside this region (repeatable)")
    a = ap.parse_args()

    x0, y0, x1, y1 = a.box
    keep_refs = {r for r in a.refs.split(",") if r}
    drop_refs = {r for r in a.drop_refs.split(",") if r}
    drop_labels = {r for r in a.drop_labels.split(",") if r}

    text = open(a.src, encoding="utf-8").read()
    items = parse_items(text)
    out = []
    kept_refs = []
    for it in items:
        k = item_kind(it)
        if k in ("version", "generator", "generator_version", "uuid", "lib_symbols",
                 "title_block", "sheet_instances", "embedded_fonts"):
            if k == "title_block":
                continue
            out.append(it)
            continue
        if k == "paper":
            continue
        cs = coords(it) if k != "symbol" else coords(it)[:1]
        if not cs or not all(x0 <= x <= x1 and y0 <= y <= y1 for x, y in cs):
            continue
        if any(bx0 <= x <= bx1 and by0 <= y <= by1 for bx0, by0, bx1, by1 in a.drop_box for x, y in cs):
            continue
        if k == "symbol":
            r = ref_of(it)
            if r in drop_refs:
                continue
            if keep_refs and not (r in keep_refs or (r or "").startswith("#")):
                continue
            kept_refs.append(r)
        if k in ("label", "global_label", "hierarchical_label") and label_name(it) in drop_labels:
            continue
        out.append(it)

    dx, dy = a.margin - x0, a.margin - y0
    w = (x1 - x0) + 2 * a.margin
    h = (y1 - y0) + 2 * a.margin + (6 + 3 * (a.note.count('; ') + 1) if a.note else 0)
    body = []
    for it in out:
        k = item_kind(it)
        if k in ("version", "generator", "generator_version", "uuid"):
            body.append(it)
    body.append(f'(paper "User" {w:.2f} {h:.2f})')
    for it in out:
        k = item_kind(it)
        if k in ("version", "generator", "generator_version", "uuid"):
            continue
        if k in ("lib_symbols", "sheet_instances", "embedded_fonts"):
            body.append(it)
        else:
            body.append(shift(it, dx, dy))
    if a.note:
        note = a.note.replace("\\", "\\\\").replace('"', '\\"').replace("; ", "\\n")
        body.append(f'(text "{note}" (exclude_from_sim no) (at {a.margin:.2f} {(y1 - y0) + 2 * a.margin + 2:.2f} 0) '
                    f'(effects (font (size 1.6 1.6)) (justify left top)) (uuid "crop-note-0001"))')
    open(a.dst, "w", encoding="utf-8").write("(kicad_sch\n" + "\n".join(body) + "\n)\n")
    print(f"kept {len(out)} items, symbols: {', '.join(r for r in kept_refs if r and not r.startswith('#'))}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
