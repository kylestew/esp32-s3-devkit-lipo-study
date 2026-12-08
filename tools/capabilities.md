# Capability inventory

Inspected 2026-10-10 on macOS (Darwin 27.0.0), by running commands against an existing
unrelated KiCad 10 project on this machine (read-only; outputs went to a scratch dir).
Re-verify any row marked *untested* or *unknown* before relying on it. Update this file
when something changes.

Status values: **verified available** · **detected but untested** · **unavailable** · **unknown**.

| Capability | Status | Access method | Limitations | Manual fallback |
|---|---|---|---|---|
| Locate KiCad and version | **verified available** | `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli version` → `10.0.3`. Also `/Applications/KiCad 9` present (older). | Two installs; always use the KiCad 10 path above. User's zsh alias `kicad-cli` is not visible to non-interactive shells. | KiCad → About. |
| Read schematic connectivity | **verified available** | `kicad-cli sch export netlist --format kicadxml` (also `kicadsexpr`, `spice`). Wrapper: `tools/kicad.sh netlist`. The `.kicad_sch` s-expression text is also readable directly (symbols, wires, labels). | Reads **saved** files only. No parser library installed (`kiutils`, `sexpdata`, `kicad-skip` absent); text inspection is grep-level. | Schematic Editor → File → Export → Netlist; or Inspect → Highlight Net. |
| Read PCB geometry | **verified available** | (a) `kicad-cli pcb export stats` (board size, counts). (b) Bundled Python with `pcbnew`: `/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 -I -c 'import pcbnew; b=pcbnew.LoadBoard(path)'` — footprints, positions, pads, nets, tracks, bounding box confirmed. | Saved files only. pcbnew import prints a harmless `wxApp` assert on stderr. System `python3` (3.12) has no `pcbnew`. | PCB Editor → Inspect → Measure / Board statistics. |
| Edit schematics | **verified available** (limited) | Direct text edit of `.kicad_sch` s-expressions by a Python script: append `symbol`, `wire`, `junction`, `label`, `text` blocks (new UUIDs, root-sheet instance path, coordinates snapped to the 1.27 mm grid) before `(sheet_instances`. ERC and netlist read-back confirm the result; `kicad-cli` re-reads the file. | Only for symbols whose library definition is already embedded in the file's `lib_symbols`. Field text on rotated symbols needs its own angle. Never with the editor open. Commit/backup first and render a check image after. | **Default: Guide mode** — user edits in Schematic Editor. |
| Edit boards | **verified available** | Bundled-Python `pcbnew`: build a candidate on a scratch copy (`SaveBoard`, `ZONE` copy + `SetNet`, `ZONE_FILLER.Fill`), DRC it, then swap it in with a hash-guarded apply script (see `kicad-tips.md`, "Scripted board edits"). Verified on RP2350 routing, 2026-10-18…26. | Same editor-open constraint. Must backup/commit first; validate with DRC after. Zone fill cache always changes on refill. | User edits in PCB Editor. |
| Export schematic views | **verified available** | `kicad-cli sch export svg|pdf`. Wrapper: `tools/kicad.sh snapshot x.kicad_sch` → one SVG per sheet. | Saved files only. | Schematic Editor → File → Plot. |
| Export board views | **verified available** | `kicad-cli pcb export svg -l <layers>`; `kicad-cli pcb render` (3D PNG). Wrapper: `tools/kicad.sh snapshot x.kicad_pcb [layers]`. | Saved files only. Render uses default camera. | PCB Editor → File → Plot; View → 3D Viewer. |
| Electrical rule check (ERC) | **verified available** | `kicad-cli sch erc --format json --severity-all`. Wrapper: `tools/kicad.sh erc`. Exit 0 even with violations; read JSON. | Saved files only. ERC pass ≠ functional circuit. | Schematic Editor → Inspect → ERC. |
| Layout rule check (DRC) | **verified available** | `kicad-cli pcb drc --format json --severity-all`. Wrapper: `tools/kicad.sh drc`. | Saved files only; uses board's own rules. DRC pass ≠ working board. | PCB Editor → Inspect → DRC. |
| Circuit simulation | **verified available** | `ngspice` at `/opt/homebrew/bin/ngspice`, batch mode (`ngspice -b file.cir`), driven from a Python script; waveforms via `wrdata`. `kicad-cli sch export netlist --format spice` exists but is **untested** until symbols have sim models assigned. | Hand-written netlists check the design, not the drawn schematic. Vendor models not tried. KiCad's GUI simulator not drivable from CLI. A browser simulator (Falstad) is useful for explanatory models only. | Schematic Editor → Inspect → Simulator. |
| Access datasheets | **verified available** (partial) | WebSearch / WebFetch for part pages; `curl` to save PDFs into `references/datasheets/`; the Read tool renders PDF pages. | Some vendor sites return an HTML page instead of the PDF — use a mirror or the distributor's direct PDF link. Graph axes may not render. Must record source URL and applicability in `references/README.md`. | User downloads PDF to `references/datasheets/`. |
| Detect unsaved editor changes | **unavailable** (partial) | `tools/kicad.sh locks [dir]` lists `~*.lck` / `_autosave-*` → tells whether an editor **is open**, not whether changes are unsaved. Verified: found a real `.lck` in another project. | Unsaved state is invisible from outside KiCad. IPC API server is enabled in KiCad prefs (`api.enable_server: true`) but no client (`kicad-python`/`kipy`) is installed and none was tested. | Ask the user to save (or close) before checks/edits. |
| Safely synchronize edits | **unavailable** | — | No live link. File edits while editor open will be overwritten or conflict. | Guide mode; or close file → AI edits → reopen. |
| Saved-input dependency versioning | **verified available** | `tools/kicad.sh version <file>` and `manifest <file>`; Python 3 standard library helper | Includes recursive schematic sheets and matching root project settings. Does not detect unsaved buffers or hash external libraries. Six regression tests and a real hierarchical schematic read-back passed 2026-10-17. | Record all saved input hashes manually. |
| 3D models / STEP | **verified available** | `kicad-cli pcb export step`, `kicad-cli pcb render` (CPU). `cadquery-ocp` (8.0.1.1.0, via `uv run --with cadquery-ocp`) reads, transforms, writes and measures STEP solids. Verified 2026-10-18. | Through-hole models hidden in renders unless `render.show_footprints_normal` is on in `3d_viewer.json`. | PCB Editor → 3D Viewer; footprint properties → 3D models. |
| Version control | **verified available** | `git` 2.x at `/usr/bin/git`; workspace is a git repo. | — | Manual copies to `design/backups/`. |

## Not installed / not configured (do not claim)
- `kicad-python` (IPC API client) — not installed; not tested.
- Any KiCad MCP server — none configured in this Claude Code setup.
- `kiutils`, `sexpdata`, `kicad-skip` — absent in both Python interpreters.

## Implemented utility
- `tools/kicad.sh` — tested 2026-10-22 on KiCad 10.0.3 project files: `version manifest erc
  drc netlist stats snapshot explain locks` all produced expected outputs (ERC/DRC counts
  cross-checked against the JSON). `tools/netcmp.py` and `tools/lint.py` have unit tests.
  See `README.md` in this folder.
