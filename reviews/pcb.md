# PCB review checklist

Statuses: `not checked` · `pass` · `issue` · `not applicable`.
`pass` must link evidence in `evidence/`. `issue` must link a finding `F-###`.
`not applicable` needs a short reason. Reset affected rows after any layout change.

Design version reviewed: _none yet_

| # | Check | Status | Evidence / finding / reason |
|---|---|---|---|
| **Footprints and pin mapping** | | | |
| P-01 | Every footprint matches the physical part (package, pitch, pad numbering) | not checked | [Schematic library parts match the Rev B board](evidence/checks/rev-b-footprints.md). Verify the selected physical parts during layout review. |
| P-02 | Schematic ↔ PCB sync is clean (no missing/extra footprints or nets) | not checked | |
| P-03 | Pin 1 orientation consistent between footprint, symbol, and datasheet | not checked | |
| **Mechanical** | | | |
| P-04 | Board outline dimensions match `../project/brief.md` | not checked | |
| P-05 | Mounting holes positioned, sized, and keep-out areas respected | not checked | |
| P-06 | Connectors reachable; mating cables/plugs physically clear | not checked | |
| P-07 | Tall parts and enclosure clearances checked | not checked | |
| **Placement, return paths, decoupling** | | | |
| P-08 | Decoupling caps adjacent to the IC pin they serve, short return path | not checked | |
| P-09 | Ground return paths continuous under signals; no slot splits under fast signals | not checked | |
| P-10 | Logical placement by block; thermal parts spaced | not checked | |
| **Routing** | | | |
| P-11 | Track widths adequate for current (record calc) | not checked | |
| P-12 | Clearances meet fab capability and voltage requirements | not checked | |
| P-13 | Via size/count appropriate; no unnecessary vias on sensitive nets | not checked | |
| P-14 | No acid traps, no unterminated stubs, no unrouted nets | not checked | |
| **Sensitive and noisy circuits** | | | |
| P-15 | Analog/sensitive signals kept away from switching/noisy nets | not checked | |
| P-16 | High-current / switching loops minimized | not checked | |
| **Silkscreen, polarity, test access** | | | |
| P-17 | Reference designators legible, not under parts, not on pads | not checked | |
| P-18 | Polarity markings for diodes, electrolytics, connectors, ICs | not checked | |
| P-19 | Test points / probe access for key nets | not checked | |
| **Rule checks** | | | |
| P-20 | DRC run on current version; errors resolved; warnings justified | not checked | |
| **Manufacturing output inspection** | | | |
| P-21 | Gerbers/drill reviewed in a Gerber viewer; layers, outline, drills correct | not checked | |
| P-22 | Fab notes / stackup / finish specified | not checked | |
