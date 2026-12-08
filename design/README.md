# design/

KiCad project files for this project: `<name>.kicad_pro`, `<name>.kicad_sch` (+ sub-sheets),
`<name>.kicad_pcb`, project-local symbol/footprint libraries, and `sym-lib-table` /
`fp-lib-table`.

If the KiCad project already exists elsewhere, do not move it. Record its path in
`../project/state.md` and point `tools/kicad.sh` at it with `DESIGN_DIR=<path>`.

`backups/` — manual pre-edit copies made by the AI when not using git for recovery
(`<name>.<YYYYMMDD-HHMMSS>.<ext>`). These are kept in version control. KiCad's own
`*-backups/` zips are ignored by `.gitignore`.

Saved files here are the source of truth. Lock files `~*.lck` mean an editor is open.
