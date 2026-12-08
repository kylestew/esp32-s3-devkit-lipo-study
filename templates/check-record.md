# Check record — <checklist id, e.g. S-08> <short title>

Copy to `reviews/evidence/checks/<YYYY-MM-DD>-<version>-check-<id>-<short>.md`. Link it from
the checklist row. Scripts or data only this check needs go in `checks/<id>/`.

| Field | Value |
|---|---|
| Checklist item | `reviews/schematic.md` S-## / `reviews/pcb.md` P-## / `reviews/bring-up.md` B-## |
| Date | YYYY-MM-DD |
| Design file(s) | `design/<name>.kicad_sch` |
| Design version | git revision + recursive dependency hash; link saved `tools/kicad.sh manifest` output |
| Saved inputs | Root and child sheet hashes/save times, project settings, relevant library identities |
| Performed by | AI (tool-assisted) / user / both |
| Working mode | Guide / Edit / Mixed |

## Requirement or expectation being checked
What should be true, and where that requirement comes from (`project/brief.md` section,
`D-###`, datasheet in `references/`).

## Method
Exact procedure. Commands run, files read, datasheet pages used, calculation shown.
Enough that someone else could repeat it.

```
tools/kicad.sh erc design/<name>.kicad_sch   # → reviews/evidence/runs/...
```

## Result
**Status:** pass | issue | not applicable

Observed values / output. For `issue`, link the finding `F-###`. For `not applicable`,
give the reason.

For reference comparisons, list every pin-number normalization, ignored mechanical object, and
accepted assumption. Report real differences before any conditional comparison. After a fix,
rerun without the exception for that error; a conditional match is not circuit equivalence.

## Limitations
What this check does **not** establish (e.g. "ERC pass does not confirm the circuit
functions"; "simulated with ideal model, no layout parasitics"; "single unit measured").

## Invalidated by
Which kinds of design change require this check to be rerun.
