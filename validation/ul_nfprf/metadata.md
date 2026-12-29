# 3.93 UL/NFPRF Sprinkler, Vent, and Draft Curtain Study: guide-only generation (34 files)

- Generator: `ul_nfprf.py` -> `fds/`. Reference: `fds_smv/fds-master/Validation` (never modified).
- Status: GENERATION COMPLETED. Input comparison: MISMATCH FOUND (235 to 362 real per file). NOT simulated. NOT verified.
- Independence: Only the file names were seen in a directory listing; the file contents were opened after generation.
- Given in the guide [G]:
  - Ceiling tile, curtain, sprinkler (RTI 148, C 0.7, 74 C) and vent data
  - Burner 1 m by 1 m at 0.6 m, t-squared growth to the table heat release rate and time, convective fraction 0.65
  - Burner positions, vent positions, curtain rectangles and sprinkler grid read from the plan drawing
  - Vent operation, burner position and curtains for each of the 22 + 12 tests (tables)
  - Thermocouple trees at 7 to 120 in below the ceiling
- Silent in the guide [A]:
  - Cell size, run time and the walls
  - Sprinkler spray (no flow or nozzle data), so no water droplets
  - Vent links, vent opening delays and the vent cover model
  - Series II sprinkler positions (assumed as series I)
  - Material properties of the curtain; heptane soot yield
- Main causes of the differences:
  - Domain: NIST models a 21 m by 22 m by 9 m volume with 102 by 108 by 45 cells inside the test cell; ours models the whole 37 m cell in 1 ft cells (a much larger problem)
  - Fuel: NIST has the heptane spray as droplets from a nozzle; ours is a gas burner vent with the table heat release rate
  - Sprinklers: NIST has water spray particles and a K-11 nozzle; ours has only the link devices
  - Vents: NIST has the vents as openings; ours covers them with a tile obstruction removed by a device
  - Materials: NIST declares concrete, steel and a tile material surface for the floor and walls; ours has an inert wall
- App gaps found and fixed:
  - Sprinkler spray needs a flow rate; none in the guide
  - No typed fusible-link vent: vent covers are obstructions removed by a device

Correction 2026-12-29: the earlier inputs wrote QUANTITY=TEMPERATURE on the sprinkler and vent-link devices (overriding their PROP) and lacked INITIAL_STATE=.TRUE. on the vent devices (vents appeared instead of opening). Both fixed.
