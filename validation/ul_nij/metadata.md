# 3.94 UL/NIJ House Experiments: guide-only generation (6 files)

- Generator: `ul_nij.py` -> `fds/`. Reference: `fds_smv/fds-master/Validation` (never modified).
- Status: GENERATION COMPLETED. Input comparison: MISMATCH FOUND (201 to 740 real per file). NOT simulated. NOT verified.
- Independence: Ranch: only file names were seen before its first generation. Colonial: built from the guide text and drawing; its reference files were opened only after generation.
- Given in the guide [G]:
  - Burner 0.6 m by 0.6 m, surface 0.6 m above the floor: 250 kW (ranch), 500 kW (colonial)
  - Ceiling heights: 2.4 m (ranch); 2.5 m and 2.8 m with a 5.6 m atrium (colonial)
  - Floor plans with the exterior openings and instrument positions
  - Door and window opening times and burner-off time for ranch tests 1, 2, 5 and colonial tests 1, 4, 6 (tables)
- Silent in the guide [A]:
  - Burner position (none is visible in either plan)
  - Wall, floor and stair construction; sill, head, door and railing heights
  - State of the interior doors (built open)
  - Leakage area, 0.08 and 0.18 m2 at 10 Pa (no typed input)
  - Cell size, run time, burner fuel and radiative fraction, instrument heights
- Main causes of the differences:
  - Burner: Assumed position; NIST places it elsewhere.
  - Mesh and mode: NIST uses a multiplied mesh; ours is one fine mesh.
  - Geometry: Our coordinates and wall thickness come from the drawing; NIST's footprint and walls differ.
  - Leakage: NIST models it with an HVAC leak; ours has none.
  - Openings and devices: NIST's door, window and device definitions differ; ours removes a cover obstruction by a timer device.
- App gaps found and fixed:
  - No typed leakage-area input (LEAK area at a pressure difference)

Correction 2026-12-29: the first ranch build omitted INITIAL_STATE=.TRUE. on the opening timers (openings were open at the start and closed at the event times) and had no OPEN boundaries. Both are fixed.
