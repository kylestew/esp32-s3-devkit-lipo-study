# Evidence

Check reports and supporting material, each tied to a design version.

## Naming
`<YYYY-MM-DD>-<kind>-<short>.<ext>` e.g. `2026-10-12-erc-touchpads.json`,
`2026-10-12-check-S-08-decoupling.md`, `2026-10-14-session.md`.

## What goes here
- ERC / DRC reports (`tools/kicad.sh erc|drc` writes here by default).
- Netlist exports used for connectivity checks.
- Filled-in `../../templates/check-record.md` for manual checks and calculations.
- Session summaries from `../../templates/session-summary.md`.
- Bring-up measurements and photos.

## Rules
- Every file states the design version it was produced from (git hash or sha256).
- Raw tool output is kept as-is; interpretation goes in a check record that links to it.
- Nothing here is ever edited after the fact; add a new file instead.
