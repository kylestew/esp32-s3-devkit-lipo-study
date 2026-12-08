# KiCad tips and lessons (Guide mode)

Things that went wrong in real builds with this workflow, and the habit that avoids each.
Add a row when a new slip costs time; keep rules in `AGENTS.md`, lessons here.

## Schematic editor

| Symptom | Cause | Habit |
|---|---|---|
| Wires come apart after tidying; dozens of "unconnected wire endpoint" warnings | Symbols moved with **M** (move) leave their wires behind | Use **G** (drag) to move anything that is wired. If it goes wrong: **Cmd+Z** until wires snap back; or ask the AI to restore the last good save from `design/.history` (editor closed). |
| Multi-unit IC (quad op-amp, quad comparator) loses its value/footprint when another unit is placed | Placing a new unit of a quad re-applies the library defaults to every unit | Don't fight it mid-block. **Set value + footprint once, after the last unit is placed**, via **Tools → Edit Symbol Fields** (one row per IC, applies to all units). Re-check in the netlist. |
| Power unit of an IC shows up as a separate chip (`U2` next to `U1`) | New unit got a new reference | After placing a unit, press **E** and set its Reference to the existing chip's (`U1`), unit letter stays. |
| ERC error "Input Power pin not driven" on a ground or supply rail | Power comes from a connector (passive pins), ERC wants a power-output source | One **`power:PWR_FLAG`** on each supply net that enters via a connector. Nothing physical. |
| AI check says "no change" after you edited | Check reads the **saved** file only; editor state is invisible | **Cmd+S before saying "check"**. The AI reports the save time it read. |
| A net label on one pin only (`isolated_pin_label` warning) | Label spelled differently (e.g. `CV` vs `CV_IN`), or wire doesn't reach the pin | Hover the pin: the wire end must sit exactly on the pin end. Net names are case-sensitive. |
| `endpoint_off_grid` after placing a flag/symbol | Item dropped off the 1.27 mm grid | Delete and re-place with grid snapping on; don't nudge with fine grid. |
| Resistor/cap values typed with units | KiCad is fine with `6.98k`, `10M`, `220p`, `10n`; the AI's checks parse these | Use `k`, `M`, `p`, `n`, `u`; no Ω/F needed. |
| Copying a resistor + test point pair 12 times | — | Select both, **Cmd+C / Cmd+V**, then edit values; references auto-increment. Or ask the AI to append repetitive parts (a one-off Edit-mode step; see `capabilities.md`). |
| Field text on a rotated part looks garbled (AI-added parts) | Text angle must match symbol rotation | Select the part, **R** twice, or edit the field angle. (AI fixed its generator.) |

## Connectors and reference comparison

| Symptom | Cause | Habit |
|---|---|---|
| ERC passes but connector wiring is wrong | Generic symbols and physical connectors use different contact conventions | Compare physical pin numbers and net membership against the intended interface/reference after each block, not symbol appearance. |
| Rails crossed on Eurorack power entry; diodes backwards | Generic `Conn_02x05_Odd_Even` puts pin 1 (−12 V) at the top, opposite to many reference symbols; diode direction differs per rail | Put each rail symbol at the end of the row its pins come from. +12: diode bar toward rail. −12: bar toward connector. Mirror (not rotate) to flip. |
| Reference comparison "matches" but a part is missing or a contact swapped | A normalization for equivalent symbols hid a real difference | Document every normalization. Report real differences before any conditional comparison. After a fix, rerun the whole comparison without the temporary exception. |

## Footprints and libraries

| Symptom | Cause | Habit |
|---|---|---|
| Custom footprint drawn for a part the standard library already has | Library not searched first | Search the installed standard libraries for the exact part before proposing a custom footprint. |
| New footprint silently inherits mounting-hole settings | KiCad retains defaults from the previously edited item | Check type, BOM/position exclusions, pad numbers, layers and local mask/paste overrides explicitly whenever creating or copying a footprint. |
| Completed library footprint appears unchanged | Editor still displays an older in-memory copy | Reload from the library before editing/saving; do not save an obsolete buffer over external edits. |
| Board still shows the old footprint after a library edit | A schematic stores the footprint identifier, not its geometry; board instances need an explicit update | **Tools → Update Footprints from Library**. Confirm the library copy and the board instance separately. |

## Evidence

| Symptom | Cause | Habit |
|---|---|---|
| Repeated checks overwrite evidence after a child sheet changes | Version label only hashed the root sheet | Use `tools/kicad.sh version` (recursive) and keep the `manifest` output with the check. |

## Workflow habits
- One block at a time; **save, then say "check"**; AI runs `tools/kicad.sh erc` + `netlist` and
  `tools/netcmp.py` against the previous export, and reports.
- A clean ERC is not a working circuit. The read-back of nets against the calc note is the real check.
- Commit after each block passes (`git commit`), so there is a restore point before the next one.

## pyenv Python prints blake2b tracebacks (2026-10-22)
`tools/kicad.sh version` and `manifest` call `python3`, which under the user's pyenv 3.12.10 prints
`ValueError: unsupported hash type blake2b/blake2s` tracebacks at import of `hashlib`. These are
harmless (OpenSSL build mismatch; sha256 still works and the identifier is computed). Ignore them
or run the script with `/usr/bin/python3`.

## Compare custom footprints with stock before keeping them (2026-10-23)
Upstream libraries often carry "RoundRect" copies of stock footprints made under KiCad 5, when
the stock library still used sharp rectangles. Compare pad number, type, position, size and drill
(ignore shape) with a small parser before deciding; a plain text diff fails because KiCad 10 writes
pads over several lines. Tigard: crystal 3225, R_Array 4×0402 and all pin headers were identical in
geometry; the SOT-23 family was not (upstream 1.06 × 0.65 mm pads, stock 1.325 × 0.6 mm). Convert a
legacy `.lib` with `kicad-cli sym upgrade --output x.kicad_sym x.lib`; `kicad-cli fp upgrade` rewrites
`.kicad_mod` files in place with `--force`.

## Aliased nets outside a cropped block (2026-10-23)
A block crop can omit a separate wire carrying two labels that intentionally joins their names. U6 uses a UART_RX/ICE_CDONE tie below the chip; omitting it split one input into two nets despite clean parsing. Include these ties in extraction and compare numbered connectivity against the full reference before committing.

## Scripted board edits and pcbnew API (RP2350, 2026-10-18…26)
- **Pattern:** `prepare.py` copies the saved board to a scratch dir, edits it with bundled-Python
  `pcbnew`, saves, runs DRC, and records the before/candidate SHA-256 in `prepare.json`. `apply.py`
  checks there is no `.lck`, that the live file still has the before-hash, and that every existing
  object (by UUID) is unchanged except zone fill. It then backs up to `design/backups/` and writes the candidate.
- **Footprint libraries:** `FootprintSave` with a guessed plugin returns None for a new `.pretty` folder. Use
  `pcbnew.PCB_IO_MGR.FindPlugin(pcbnew.PCB_IO_MGR.KICAD_SEXP)` explicitly to save/load.
- **Zones:** copy a `pcbnew.ZONE`, `SetNet()` to remap, then `ZONE_FILLER(board).Fill(board.Zones())`
  before `SaveBoard`. A refill always changes the `filled_polygon` cache, so ignore it in diffs.
- **Embedded STEP models:** a board's `(file (name "x.step") (data |…|))` blocks are base64 of zstd.
  Decode, then `zstd -d`; output starts `ISO-10303-21;`.
- **Mounting holes:** rule areas for round holes inside footprints give library-mismatch DRC warnings. A
  board-level copper keepout plus the footprint courtyard passes cleanly.
- **3D render:** if through-hole parts are missing, set `render.show_footprints_normal: true` in
  KiCad's `3d_viewer.json` (back the file up first).

## Read component designators before proposing a block (2026-10-29)
R201 was incorrectly described in conversation as the BOOT0 pull-down; the source
uses R703 and R201 belongs to the indicator LED. Inspect the pinned source crop
and trace the whole net before naming parts, especially when boot selection
lives in a separate debug block. Preserve source aliases such as BOOT0/SEL1.

## Gerber aperture precision and footprint flipping (2026-10-30)
Gerbonara's aperture string representation rounds dimensions: read the actual
Gerber ADD statement or numeric aperture fields for exact pad dimensions.
In KiCad 10 pcbnew, add a newly loaded footprint to its board before calling
Flip; flipping the detached socket footprint caused a process crash before save.
