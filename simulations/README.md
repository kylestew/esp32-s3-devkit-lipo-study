# simulations/

SPICE (or other) simulation files and their results.

One subfolder per simulation: `<topic>/` containing
- the circuit (`.cir` / `.kicad_sch` sim sheet / netlist)
- `models/` with source URL for every model file
- `params.md` — what was varied, stimulus, analysis type, design version simulated
- `results/` — raw output plus plots
- `limitations.md` — what the model does **not** capture (parasitics, temperature,
  tolerances, layout effects). Simulation does not prove hardware performance.

Available engine: ngspice 46 (`/opt/homebrew/bin/ngspice`). KiCad's built-in simulator
also uses ngspice and can be run from the schematic editor (GUI only).
