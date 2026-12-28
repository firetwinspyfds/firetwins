# 3.7 BGC/GRI LNG Fire Experiments: guide-only generation (13 tests)

- Generator: `bgc_gri_lng.py` -> `fds/` (Croce_01..13). Reference: `fds_smv/fds-master/Validation/BGC_GRI_LNG_Fires` (never modified).
- Status: GENERATION COMPLETED. Input comparison: MISMATCH FOUND (about 70 real differences per file). NOT simulated. NOT verified.
- Independence: a search for RADI support printed three lines of Croce_01 (RADI, REAC, one DEVC); see the script docstring. Only the 600 radiation angles depend on it.
- Agrees with the reference: REAC (methane, soot 0.005, radiative fraction 0.25), RADI path length 50 m, wind z0 = 0.1 m and L = 1e6 m, the mass flux of the fuel.
- Differs because the guide is silent [A]: mesh and domain (reference uses 50x50x50 blocks in a MULT grid, ground 'trench' obstructions), T_END, ambient temperature/humidity/pressure ('in the report'), wind direction (reference uses a per-test angle such as 176.4, 183, 185.6 degrees; the guide gives none), 8 devices of the reference vs my 6, control logic for flame tilt/height (CTRL records), dump intervals.
- Worth noting: the reference wind speed for test 1 is 3.6 m/s, the guide table says 3.8 m/s.
- App gap found and fixed: &RADI PATH_LENGTH had no typed field (it survived an import only as an untyped extra, so it could not be authored in the editor).
