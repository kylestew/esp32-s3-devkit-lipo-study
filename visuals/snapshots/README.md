# visuals/snapshots/

Exports of the **actual saved design**. Not conceptual drawings (those go in
`../explanations/`).

Naming: `<YYYY-MM-DD>-<version>-<what>.<svg|png|pdf>`, e.g.
`2026-10-12-a1b2c3d-sch-power.svg`, `2026-10-12-a1b2c3d-pcb-F.Cu.svg`.
`<version>` is the git short hash (append `-dirty` if uncommitted) or first 8 chars of sha256.

`tools/kicad.sh snapshot` writes here with this naming automatically.

Snapshots support visual review only. Connectivity comes from the netlist/files.
