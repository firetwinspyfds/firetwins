# 3.49 McCaffrey Plume Experiments: guide-only generation (20 files)

- Generator: `mccaffrey.py` -> `fds/`. Reference: `fds_smv/fds-master/Validation` (never modified).
- Status: GENERATION COMPLETED. Input comparison: MISMATCH FOUND (43 to 69 per file). NOT simulated. NOT verified.
- Independence: none for the inputs. Only the 20 file names were seen in a directory listing.
- Given in the guide [G]:
  - Burner size, natural gas heat of combustion and molecular weight
  - Table of five fires: fire size, characteristic diameter, heat release per area, radiative fraction, burner surface temperature
  - Centreline measurements
- Silent in the guide [A]:
  - Domain, grid for each of the four resolutions, run time
  - Device heights, soot yield, whether the burner stands above the floor
  - What the last number in each file name means (I read it as cells across D*)
- Main causes of the differences:
  - Grid: NIST uses a 45 by 45 by 49 block with a mesh multiplier and a domain from -0.3 to 0.37 m in z with the burner sunk below the floor; ours is a 1.2 m wide box 2.4 m tall with a cell size of D*/N, so my reading of the file number is probably wrong. NIST's 0.0136 m cell for the 22 kW case is the burner side divided by 22, not D* divided by 21.
  - Reaction: NIST defines a species and reaction named LNG; ours uses methane with the 45 MJ/kg heat of combustion.
  - Burner: NIST has a burner obstruction below the floor line and a surface in red; ours is a plain vent in orange.
  - Output: NIST has thermocouple, bi-directional probe and velocity properties and a slice; ours has plain thermocouples and w-velocity devices at assumed heights.
- App gaps found and fixed:
  - Found while building: Vent(xb=...) does not exist; the field names are x_min to z_max. The wrong keyword is silently accepted and the vent is written as a 1 m cube. Four earlier scripts (3.24, 3.29, 3.49, 3.104) were affected and have been corrected and re-diffed. The API should reject unknown keywords on this model.
