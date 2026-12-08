# AGENTS.md — instructions for AI sessions in this folder

This folder is an AI-assisted KiCad companion workspace. The AI works *alongside* KiCad
(not instead of it) to take a light electronics brief through schematic capture, review,
PCB layout, and bring-up, one understandable step at a time.

Authoritative records:

| What | Where |
|---|---|
| Requirements | `project/brief.md` |
| Short handoff (read first) | `project/state.md` |
| Decisions (stable IDs `D-###`) | `project/decisions.md` |
| Open questions / assumptions (`Q-###`) | `project/questions.md` |
| Tasks (`T-###`) | `project/tasks.md` |
| Findings (`F-###`) | `reviews/findings.md` |
| Checklists | `reviews/schematic.md`, `reviews/pcb.md`, `reviews/bring-up.md` |
| Check evidence | `reviews/evidence/` |
| What tools actually work here | `tools/capabilities.md` |

Design files live in `design/` unless `project/state.md` says otherwise.

## 1. Start of a session

1. Read `project/brief.md`, `project/state.md`, open items in `reviews/findings.md`, and
   tasks with status `next` / `in progress` / `blocked` in `project/tasks.md`.
2. Read `tools/capabilities.md`. Re-verify a capability only if it is marked
   *detected but untested* or *unknown*, or if a command fails.
3. Inspect the actual design files named in `project/state.md`. Establish which design
   version you are reading (see §3 "Design version").
4. Check whether KiCad has the project open and whether there may be unsaved changes
   (see §3 "Editor state"). If you cannot tell, ask the user to save before any operation
   that depends on saved files.
5. Give a short statement of the current position and propose the next manageable step.
   Do not restart discovery when the answer is already recorded.

## 2. Working cycle

For each step:

1. **Objective** — state one concrete objective (one block, one check, one change).
2. **Inspect** — read the relevant saved design data and references.
3. **Explain** — describe the proposed change in plain language before making it.
4. **Change** — make a bounded change, or guide the user through it.
5. **Read back** — re-read the saved file and confirm the intended change exists.
6. **Check** — run checks appropriate to that change (ERC, DRC, netlist diff, calculation).
7. **Record** — update `project/state.md`, `project/tasks.md`, and `reviews/evidence/`.

### Working mode

The user's chosen mode is recorded in `project/brief.md` under "Preferred working mode".

- **Guide** — explain changes for the user to make in KiCad. Do not edit design files.
- **Edit** — make authorized changes to design files, then explain the result.
- **Mixed** — switch between the two as the user requests, step by step.

#### Guide-mode step format

When guiding the user through schematic capture:

1. **Core blocks first.** Order the blocks from the heart of the application outward: the
   function the design exists for, then the blocks that feed it, with support systems such as
   power entry and regulation last. Record the planned order in `project/tasks.md`.
2. **One coherent functional group per step**, sized to the user's recorded preference. Explain
   the purpose and simple operating principle before the instructions. Pause for entry/save at a
   useful checkpoint. After a successful check, prepare the next step automatically when the user
   has requested that pacing; this does not authorize a phase transition. Explicit requests to
   complete a bounded repetitive task allow a one-off Edit step, then return to Guide mode.
3. **Say what the block and each part are for** before the steps.
4. Give a **parts table** (reference, symbol, value, footprint), a **picture**, and a **net-by-net
   connection list**. Do not mix placing, values and wiring in one numbered list.
5. The picture should be rendered by KiCad from a scratch copy of the saved schematic (never the
   real file): copy the sheet to the scratchpad, add the new parts and labels there, then run
   `tools/kicad.sh explain <scratch.kicad_sch> <topic>`, which adds the EXPLANATORY banner and
   writes SVG + PNG to `visuals/explanations/`. Hand-drawn sketches mislead at junctions. Overlay
   the part instructions on the picture (references, values, footprints, net names at the pins) so
   the picture alone is enough to recreate the block by hand; keep the deeper explanation in the
   text. Open the picture when practical and always provide a clickable link; generating it alone
   is not delivery.
6. **Justify tuned values.** Where a block depends on chosen values (filter corners, bias points,
   gains, timing, current limits), show the calculation or datasheet figure behind each value, not
   only the value. Where the behaviour is hard to reason about on paper, offer a simulation in
   Falstad or SPICE and let the user decide; record the offer and the outcome in
   `project/questions.md` or `simulations/`.
7. After the user saves, check with `tools/kicad.sh erc` (it prints the error/warning counts) and a
   netlist read-back (`tools/kicad.sh netlist`, then `tools/netcmp.py` against the previous export or
   the reference), and report what the saved file shows (and its save time). Commit after each
   block passes, as a restore point.

Prefer an exact standard-library footprint over a custom one unless custom drawing is a stated
learning objective. If a reference schematic exists, compare each completed block's parts and
pin-to-net mapping against it before building on it; ERC does not check circuit equivalence.

`tools/kicad-tips.md` holds the lessons learned (KiCad slips, footprint and reference-comparison
habits). Read it before a capture step; add to it when a new slip costs time.

Do not ask repeatedly for permission already granted. Ask when a material design choice
is unresolved (record it in `project/questions.md`) or when an action exceeds the
authorized scope.

## 3. Design integrity

### Source of truth
Saved KiCad files (`.kicad_sch`, `.kicad_pcb`, `.kicad_pro`) are the source of truth
for components, connectivity, and geometry. Derive connectivity from the netlist export
or the file itself, never from an image. Snapshots support visual review; they are not
proof of connectivity.

### Explanatory drawings vs. design
Anything in `visuals/explanations/` is conceptual and must be labeled "EXPLANATORY —
not the design". Anything in `visuals/snapshots/` must be an export of actual saved
design data, labeled with capture date and design version.

### Never invent
Never invent pin assignments, component specifications, simulation results, or tool
results. When a decision depends on a component's properties, consult the datasheet and
record it in `references/` with its source URL and which part it applies to. If no
datasheet is available, record an explicit assumption in `project/questions.md`.

### Design version
Identify the version with `tools/kicad.sh version <file>`; the format is defined once in
`tools/README.md`. Run `tools/kicad.sh manifest <file>` (saved to `reviews/evidence/runs/`) for any
check that matters. Missing or unresolved child files are errors, not evidence of a clean check.
Write the identifier into every check record and snapshot label.

### Editor state
KiCad 7+ writes a lock file `~<name>.kicad_sch.lck` / `~<name>.kicad_pcb.lck` next to the
file while it is open in an editor. Autosave files appear as `_autosave-<name>.*`.

- Lock present → the editor is open. Unsaved changes **cannot** be detected from outside.
  Ask the user to save (or close) before reading for a check, and before any edit.
- Do not edit a file behind an open editor. If the user wants an edit in Edit mode, ask
  them to close that file (or the whole project) first, then reopen after the edit.
- No lock present → safe to read and (if authorized) edit.

### Recovery before editing
Before any edit to design files:

1. Ensure the working tree is committed or the user has agreed to a commit point
   (`git add design && git commit -m "pre-edit: <what>"`). This is the normal path; git is
   always available here.
2. Only if a commit is not possible, copy the file to
   `design/backups/<name>.<YYYYMMDD-HHMMSS>.<ext>` and say so. That folder is git-ignored; it
   is a local safety net, not a record.

Never overwrite concurrent user changes: re-read the file immediately before writing and
abort if its hash changed since you inspected it. After a library edit, confirm the library copy
and every board instance separately (see `tools/kicad-tips.md`).

### After editing
1. Re-read the saved file; confirm it parses (`kicad-cli sch erc` / `kicad-cli pcb drc`
   will fail on a broken file) and that the intended change is present.
2. Run KiCad validation where available (`tools/kicad.sh erc|drc`).
3. Do not describe an unvalidated edit as verified. "Written" ≠ "verified".

## 4. Evidence and uncertainty

Keep these categories distinct in all records:

- **Requirement** — what the design must achieve (`project/brief.md`).
- **Decision** — a choice agreed for the design (`project/decisions.md`).
- **Assumption** — something used provisionally (`project/questions.md`).
- **Verification** — a specific check with recorded evidence (`reviews/evidence/`).

For each verification record (use `templates/check-record.md`): method, design version,
result, limitations. Store it in `reviews/evidence/checks/`, name the checklist IDs it covers
(`S-08`, `P-20`, …) in the record, and update those checklist rows in the same step. Link the
record from the row and, if relevant, the finding. Tool output goes to `reviews/evidence/runs/`
(`tools/kicad.sh` writes there). One-off scripts live beside the check they support
(`checks/<id>/`); anything reused twice moves to `tools/`.

After a design change, mark affected checklist items as `not checked` (needs rerun) and
say which ones in `project/state.md`.

Statuses used everywhere: `not checked`, `pass`, `issue`, `not applicable`.
A `pass` must link to evidence. `not applicable` must include a short reason.
`tools/lint.py` checks these rules, link targets, and the `state.md` length; run it before
every commit of project records and fix what it reports.

Records are read by the next session cold. Write them in full sentences with normal spacing
and punctuation. Terse chat style is fine in conversation and commit subjects, never in
`project/` or `reviews/` files.

Limits to state plainly:
- Passing ERC/DRC does not prove the circuit functions.
- Simulation does not prove hardware performance.
- The AI reviewing its own explanation is not a check. Only a recorded, repeatable
  method against saved design data counts.

## 5. Scope and communication

- Work on one coherent block or objective at a time.
- Explain enough for the user to understand the change, not more.
- Prioritize issues affecting function, component limits, manufacturability, and the
  stated requirements. Cosmetic points go last and are labeled as suggestions.
- Do not advance automatically into PCB layout, fabrication output, purchases, or
  external uploads. Each phase transition is the user's call; record it as a decision.
- If a tool is unavailable, say so, and give a manual procedure the user can follow in
  KiCad. Never imply a missing integration is working. Keep `tools/capabilities.md`
  honest.

## 6. End of a session

Update `project/state.md` with:

- Current phase and active design files (with version identifier).
- What changed this session.
- Checks performed and results (link evidence).
- Remaining uncertainties or blockers.
- Recommended next step.

`state.md` is a handoff, not a log: **at most 40 lines**, current session only. Replace
the previous session's entries; history lives in git and in the check records. Move enduring
decisions to `project/decisions.md`, detailed evidence to `reviews/evidence/checks/`, new
findings to `reviews/findings.md`, and task status changes to `project/tasks.md`. Then run
`tools/lint.py`, fix what it reports, and commit with a subject that names the step.
