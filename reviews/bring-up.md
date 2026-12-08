# Bring-up checklist

Statuses: `not checked` · `pass` · `issue` · `not applicable`.
Each `pass` links evidence (measurements, photos) in `evidence/`. Record the board
revision and serial/unit under test.

Board revision / unit: _none yet_

| # | Check | Status | Evidence / finding / reason |
|---|---|---|---|
| **Visual and unpowered inspection** | | | |
| B-01 | Visual: solder bridges, missing parts, tombstones, orientation of polarized parts | not checked | |
| B-02 | Unpowered: resistance between each rail and GND (record expected vs. measured) | not checked | |
| B-03 | Unpowered: no shorts between adjacent rails | not checked | |
| **Initial power-up** | | | |
| B-04 | Power-up with current-limited supply; expected current recorded beforehand | not checked | |
| B-05 | Current draw within expected range; no heating | not checked | |
| **Supply measurements** | | | |
| B-06 | Each regulated rail within tolerance (table of expected/measured) | not checked | |
| B-07 | Supply ripple/noise acceptable where relevant | not checked | |
| **Block-level tests** | | | |
| B-08 | Each block tested individually (list blocks; one row each as needed) | not checked | |
| **End-to-end** | | | |
| B-09 | Functional check against success criteria in `../project/brief.md` | not checked | |
| B-10 | Operating-condition edge cases (min/max supply, load, temperature if relevant) | not checked | |
| **Observations and revision tasks** | | | |
| B-11 | Observations logged; defects filed as findings; rev-next tasks created | not checked | |
