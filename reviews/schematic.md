# Schematic review checklist

Statuses: `not checked` · `pass` · `issue` · `not applicable`.
`pass` must link evidence in `evidence/`. `issue` must link a finding `F-###` in
`findings.md`. `not applicable` needs a short reason.
After any schematic change, reset affected rows to `not checked`.

The latest partial review covers design version `db26abb-dirty-tree-2ac175b41821`.

| # | Check | Status | Evidence / finding / reason |
|---|---|---|---|
| **Requirements and interfaces** | | | |
| S-01 | Every required function in `../project/brief.md` maps to a block in the schematic | not checked | [Cleanup review](evidence/checks/cleanup-review.md). |
| S-02 | Block-to-block interfaces (signal names, levels, directions) are consistent across sheets | not checked | |
| S-03 | External connections match the brief (connector types, pinouts) | not checked | |
| **Component identity and pins** | | | |
| S-04 | Each symbol's part number / value matches the intended component | not checked | |
| S-05 | Pin assignments checked against datasheet (record in `../references/`) | not checked | |
| S-06 | Symbol pin numbers match the chosen footprint's pad numbers | not checked | [Cleanup review](evidence/checks/cleanup-review.md). |
| **Power and decoupling** | | | |
| S-07 | All power pins connected to the correct rail; no floating VCC/GND | not checked | |
| S-08 | Decoupling per datasheet recommendation on every IC | not checked | [U4 capacitor check](evidence/checks/module-caps.md). |
| S-09 | Power flags / net classes correct; ERC has no power-pin-not-driven errors | not checked | |
| **Ratings** | | | |
| S-10 | Supply voltages within each part's absolute max and recommended range | not checked | |
| S-11 | Signal levels compatible between connected pins (logic levels, analog ranges) | not checked | |
| S-12 | Passive ratings (voltage, power, current) adequate with margin | not checked | |
| **Biasing, loading, impedance** | | | |
| S-13 | Bias points / reference voltages calculated and recorded | not checked | |
| S-14 | Output loading within drive capability; input impedance acceptable | not checked | |
| **Unused pins and gates** | | | |
| S-15 | Unused inputs tied per datasheet; unused outputs handled; spare gates terminated | not checked | |
| S-16 | No-connect flags only on pins that are truly NC | not checked | |
| **Connectors, polarity, protection** | | | |
| S-17 | Connector pin 1 / polarity defined and consistent with mating part | not checked | |
| S-18 | Reverse-polarity, ESD, overcurrent protection appropriate to the project | not checked | |
| **Values and placeholders** | | | |
| S-19 | No placeholder values (`?`, `TBD`, `R`, `C`) remain | not checked | |
| S-20 | Every value traceable to a calculation, datasheet, or decision `D-###` | not checked | |
| **Electrical rule check** | | | |
| S-21 | ERC run on current version; all errors resolved; warnings reviewed and justified | not checked | [Charger placement](evidence/checks/charger-placement.md). |
| **Simulation and calculations** | | | |
| S-22 | Hand calculations recorded for key values (see `../simulations/` or evidence) | not checked | |
| S-23 | SPICE simulation of critical blocks, with limitations stated | not checked | |
