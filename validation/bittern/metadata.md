# 3.8 Bittern Sprinkler Experiments: guide-only generation (21 tests)

- Generator: `bittern.py` -> `fds/` (BITTERN_1..22, no 11). Reference: `fds_smv/fds-master/Validation/Bittern_Sprinkler_Experiments` (never modified).
- Status: GENERATION COMPLETED. Input comparison: MISMATCH FOUND (56-58 real differences per file, mostly different IDs and records, see below). NOT simulated. NOT verified.
- Independence: no reference input was opened before the build. The guide's plan figure (PDF) was read for the room size, sprinkler and chair positions.
- From the guide [G]: 8 x 4 m room, gypsum and concrete properties, sprinkler RTI/C/activation/offset, per-test sprinkler types, T0, door open/closed, fire position, 0.4 x 0.5 m fire at 0.65 m, heat of combustion (21.9 / 20.4 MJ/kg), radiative fraction 0.46, soot yield 0.227, formula CH1.8O0.35N0.06.
- Silent in the guide [A]: ceiling height (2.4 m agrees with the reference), mesh (reference 0.0667 m cells, mine 0.1 m), run time (reference 360 s, mine 400 s), HRR curve (reference uses a measured ramp, mine is t-squared to 300 kW), sprinkler activation logic (reference uses DEVC + CTRL), thermocouple locations and quantity, slices, SIMULATION_MODE=SVLES, door position (the reference mirrors the plan, door at the west end; equivalent geometry), leakage representation.
- No app gap found by this case; every feature used was already typed.
