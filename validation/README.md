# FireTwins V&V database

Reference: firemodels/fds `Validation/` (local copy `fds_smv/fds-master/Validation`, never modified).
Scope: FDS Validation Guide chapter 3 (111 case sets). Index: `V_AND_V_CASE_INDEX.md`. Draft inventory: `V_AND_V_INVENTORY_DRAFT.md`.

Layout (unchanged): one folder per case set (`aalto/`, `arup/`, `atf_corridors/`, `atmospheric_dispersion/`, `backward_facing_step/`) with the generator script, `fds/` (FireTwins-generated inputs), `diff_report.md` and `diff_html/` (comparison with the reference), `runs/` and `compare/` (simulation results). `reference/` holds copies of the reference folders in use (gitignored). `tools/` holds the diff, comparison and scan tools. `roundtrip/` holds the round-trip scan output.

Two different checks:
1. **Independent generation** (per case): the input is built with the FireTwins API from the guide text only, then diffed against the reference. Values the guide does not give are tagged in the generator as assumptions.
2. **Round-trip scan** (`tools/roundtrip_scan.py`): FireTwins reads each reference input and writes it back; the diff finds read/write gaps. It is not generation from the guide.

A case is never VERIFIED because a file was generated.
