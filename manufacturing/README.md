# manufacturing/

Reviewed fabrication outputs: Gerbers, drill files, BOM, position (CPL) files, assembly
drawings, fab notes.

Generate only when the user requests it (phase transition recorded in
`../project/decisions.md`). Place outputs in `<YYYY-MM-DD>-<version>/` and inspect them in
a Gerber viewer before use (`../reviews/pcb.md` P-21). Record the inspection in
`../reviews/evidence/`.

Command reference (saved board required):
```
kicad-cli pcb export gerbers -o manufacturing/<dir>/ design/<name>.kicad_pcb
kicad-cli pcb export drill   -o manufacturing/<dir>/ design/<name>.kicad_pcb
kicad-cli pcb export pos     -o manufacturing/<dir>/<name>-pos.csv --format csv design/<name>.kicad_pcb
kicad-cli sch export bom     -o manufacturing/<dir>/<name>-bom.csv design/<name>.kicad_sch
```
(`kicad-cli` = `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli`; see `../tools/`.)
