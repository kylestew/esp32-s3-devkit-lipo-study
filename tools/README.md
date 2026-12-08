# tools/

Utilities that are actually available or implemented here. See `capabilities.md` for the
verified inventory. Do not add entries for tools that have not been run.

## kicad.sh

Thin wrapper over `kicad-cli` that writes outputs with a design-version label into the
right folders. Tested 2026-10-22 against KiCad 10.0.3 project files.

```
tools/kicad.sh version [file]           # kicad-cli version + design version of <file>
tools/kicad.sh manifest <file>          # → reviews/evidence/runs/<date>-<ver>-manifest-<name>.json
tools/kicad.sh erc  <file.kicad_sch>    # → reviews/evidence/runs/<date>-<ver>-erc-<name>.json  + counts
tools/kicad.sh drc  <file.kicad_pcb>    # → reviews/evidence/runs/<date>-<ver>-drc-<name>.json  + counts
tools/kicad.sh netlist <file.kicad_sch> # → reviews/evidence/runs/<date>-<ver>-netlist-<name>.xml
tools/kicad.sh stats <file.kicad_pcb>   # → reviews/evidence/runs/<date>-<ver>-stats-<name>.txt
tools/kicad.sh snapshot <file.kicad_sch|file.kicad_pcb> [layers]
                                        # → visuals/snapshots/<date>-<ver>-...svg/png
tools/kicad.sh explain <scratch.kicad_sch> <topic>
                                        # → visuals/explanations/<date>-explain-<topic>.svg/.png
tools/kicad.sh locks [dir]              # lists *.lck / _autosave-* (editor open?)
```

Environment overrides: `KICAD_CLI` (path), `EVIDENCE_DIR`, `SNAPSHOT_DIR`, `EXPLAIN_DIR`.
Exit code is non-zero if kicad-cli fails. ERC/DRC exit 0 even with violations; the wrapper
prints `errors=N warnings=M excluded=K` after writing the JSON, so quote that line in the
check record and read the `violations` arrays only when N or M is non-zero.

`explain` refuses files under `design/`: copy the sheet to the scratchpad, add the step's
parts there, then render. It adds the "EXPLANATORY — not the design" banner to the SVG and
converts to PNG with `rsvg-convert` (Homebrew `librsvg`; SVG only if absent).

### Design version identifier (the one definition)

`<git short rev>[-dirty]-tree-<12 hex>`, or `tree-<12 hex>` outside git. `-dirty` means at
least one saved input is untracked or modified. The 12 hex digits hash every saved input:
the root file, all recursively referenced child sheets (relative to their parent), and the
root's matching `.kicad_pro` when present. `${KIPRJMOD}` and defined environment variables in
sheet paths are expanded. Missing sheets, unresolved variables and malformed schematic
expressions fail explicitly. Python 3 (standard library only) is required.

The hash covers saved inputs only: it cannot detect unsaved buffers or external library
changes. Record relevant library versions separately. Repeating a check against unchanged
inputs overwrites the same output name on the same day; set `EVIDENCE_DIR` when you need to
keep several runs.

## netcmp.py

Compare two XML netlists as sets of pin endpoints, independent of net names. This is the
"netlist read-back" after a capture step (previous export vs. new) and the reference
comparison (design vs. reference schematic).

```
tools/netcmp.py A.xml B.xml                         # all refs; exit 1 on any mismatch
tools/netcmp.py A.xml B.xml --refs R1,R2,U1         # only these refs
tools/netcmp.py A.xml B.xml --pins U1=1,2,3         # only these pins of U1
tools/netcmp.py A.xml B.xml --nonpolar R,C,FB,L     # swap-insensitive 2-pin prefixes (default)
tools/netcmp.py A.xml B.xml --values                # also diff value/footprint per ref
```

It prints the normalizations first; copy that line into the check record. A match under
`--refs`/`--pins` is not circuit equivalence; rerun without restrictions after a fix.

## lint.py

Checks the project records for the rules in `AGENTS.md` §4 and §6: `state.md` ≤ 40 lines,
relative links resolve, checklist `pass` rows link evidence, `issue` rows name an `F-###`,
`not applicable` rows give a reason, verified findings link fix evidence, "Up next" task IDs
exist, and squashed text such as `Updated2026-10-19`. Run `tools/lint.py` (or
`tools/lint.py <other-workspace>`) before committing records. Errors exit 1; warnings do not.

## Tests

`python3 -m unittest discover -s tools -p 'test_*.py'` — no KiCad installation needed.
Covers the version hash (nested/cyclic sheets, child-only changes, project settings,
missing/malformed/unresolved inputs) and `netcmp.py` (renamed nets, swapped passive pins,
restrictions).

## Direct kicad-cli
`/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli` — full command list in
`capabilities.md`. The `Fontconfig warning` lines it prints are harmless.

## pcbnew (Python)
KiCad's bundled interpreter can load boards:
```
/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 -I -c '
import pcbnew; b=pcbnew.LoadBoard("design/x.kicad_pcb"); print(len(list(b.GetFootprints())))'
```
Read is verified. Writing (`pcbnew.SaveBoard`) is possible but untested here; use only in
Edit mode, after backup, with the board closed in the editor.

## sch_crop.py

Crop a saved KiCad 10 schematic for a step picture. The output uses a custom paper size and shifted coordinates.
Write the output to a scratch directory. Then use `kicad.sh explain` to add the explanatory banner and export SVG/PNG.

```
tools/sch_crop.py IN.kicad_sch OUT.kicad_sch --box X0 Y0 X1 Y1 [--refs R1,R2] [--drop-refs R3]
                  [--drop-labels NAME] [--drop-box X0 Y0 X1 Y1]... [--margin 8] [--note "a; b; c"]
```

`--note` adds text below the drawing. Within this text, `; ` starts a new line.
`explain` exports with `--exclude-drawing-sheet`, so the picture has no title block.

The crop selects items by coordinates. It does not trace electrical connections.
`--refs` filters symbols but retains other items in the selected region, including power symbols.
A crop can omit wires or alias connections outside its bounds. It can also retain fragments from omitted parts.
The fixed-size note text does not wrap automatically.

Inspect the exported picture for clipped text, unrelated fragments, and missing connections.
Compare numbered connectivity with the saved reference before you use a crop to prepare a design edit.
The picture alone does not prove connectivity.
