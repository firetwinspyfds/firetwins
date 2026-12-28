import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import case_record as cr

cr.record("3.77", "Restivo Compartment Air Flow Experiment", "restivo", "restivo.py", "1 of 1 file", 1, "19 real, 10 benign", "restivo-air-flow.html",
    "Forced airflow of 0.455 m/s through a 16.8 cm slot along the ceiling of a 9 m by 3 m by 3 m compartment, with a passive exhaust near the floor of the opposite wall; the axial velocity is measured along two vertical and two horizontal lines.",
    ["Room size 9 m by 3 m by 3 m", "Slot height 0.168 m along the ceiling, inflow velocity 0.455 m/s", "Passive exhaust near the floor on the opposite wall, opening 0.48 m high (drawing)",
     "Measurement lines: vertical at 3 m and 6 m from the inlet, horizontal 8.4 cm above the floor and below the ceiling"],
    ["Cell size and run time", "Radiation switch (the reference turns it off)", "Wall condition of the inlet (reference sets no-slip)", "Number of points along each line"],
    [("Mesh", "NIST splits the 9 m length into three meshes with a stretched grid (144 by 48 by 48 cells each); ours is one uniform 0.1 m mesh (90 by 30 by 30)"),
     ("Run time", "NIST runs 900 s; the guide gives no time, ours runs 300 s"),
     ("Radiation and wall", "NIST switches radiation off and sets no-slip at the inlet; the guide says neither"),
     ("Devices", "NIST has 144-point horizontal lines starting 3 cm from the end walls and two named vertical lines; ours has 90 points over the full length and the vertical lines at 3 m and 6 m")],
    ["Bounded (XB) devices wrote an XYZ as well, which FDS rejects: fixed by leaving XYZ out for line devices (already done in the writer)"],
    "NOT independent. The reference input was printed to the screen by mistake before the generator was written; the generator uses none of the reference's values but the comparison does not count as a blind test.")

cr.record("3.108", "Wasson Impinging Plumes", "wasson", "wasson.py", "8 of 8 files (6 tests, test 3 at 3 cell sizes)", 8, "35 real, 13 benign per file", "wasson-impinging-plumes.html",
    "A propane burner under a 1.2 m square ceiling; the height of the ceiling above the burner and the heat release rate change per test. A gauge at the stagnation point measures heat flux, an aspirated thermocouple the gas temperature.",
    ["Ceiling 1.2 m square; burner 0.3 m square and 0.15 m tall", "Table of 6 tests: heat release rate 50 or 90 kW and ceiling distance H", "Propane soot yield 0.024 and CO yield 0.005", "Burner front surface temperature 400 C",
     "Heat flux gauge and gas temperature at the stagnation point"],
    ["Cell sizes (12, 25, 50 mm: from the file names)", "Domain, ceiling construction and thickness, run time", "Radiative fraction", "Gauge and thermocouple positions and output intervals"],
    [("Domain", "NIST models one quarter of the apparatus with a mesh multiplier (30 by 30 by 32 cells); ours is the whole apparatus in one mesh (150 by 150 by 118 cells at 12 mm)"),
     ("Run time", "NIST runs 500 s with a time shrink factor of 10; the guide gives no time, ours runs 60 s"),
     ("Ceiling", "NIST uses gypsum 4 cm thick; the guide does not name the ceiling material, ours is an assumed 2.5 cm board"),
     ("Radiative fraction", "NIST uses 0.29 for propane; the guide gives none, ours is the FDS default of 0.35"),
     ("Outputs", "NIST has boundary files and temperature profile devices through the ceiling; ours has one gauge heat flux and one thermocouple device")],
    ["None new."],
    "Only the 8 file names were seen in a directory listing (they give the cell sizes and the test-3 refinement).")

cr.record("3.109", "Waterloo Methanol Pool Fire Experiment", "waterloo", "waterloo.py", "6 of 6 files (prescribed and predicted burning rate at 2, 1 and 0.5 cm)", 6, "241 to 330 real per file", "waterloo-methanol-pool.html",
    "A 30.5 cm diameter methanol pool fire of about 24.6 kW. Temperature and velocity are profiled radially (0 to 16 cm) and at heights of 2 to 30 cm above the fuel.",
    ["Pool diameter 30.5 cm, methanol flow 1.35 cm3/s (about 24.6 kW)", "Two-step reaction (fuel to CO, then CO to CO2) and no soot",
     "Methanol properties: boiling 64.6 C, heat of vaporization 1098.3 kJ/kg, conductivity 0.2, specific heat 2.53, density 792, absorption 1140 1/m",
     "Cell sizes 2, 1 and 0.5 cm; prescribed and predicted burning rate", "Thermocouple bead 100 um; radiative fraction predicted"],
    ["Domain size and the pan and stand geometry", "Run time", "Mesh splitting", "Vent conditions around the fire"],
    [("Reaction", "NIST gives a CO yield of 0.002, a soot yield of 0.001, a radiative fraction of 0.22 and a carbon-to-CO fraction; the guide says no soot and a predicted radiative fraction, ours uses the FDS defaults"),
     ("Burning rate", "NIST gives a mass flux of 0.0151 kg/m2/s with a surface temperature of 64.6 C; ours is the 1.35 cm3/s flow over the pool area (0.0146 kg/m2/s)"),
     ("Domain", "NIST models a quarter of the plume in four meshes with a steel pan geometry and a thermocouple property; ours is one 0.8 m mesh with a simple stand"),
     ("Run time", "NIST runs 60 s; ours 20 s"),
     ("Outputs", "NIST has slices of species and mixing quantities and its own device lines; ours has radial thermocouple and velocity lines at 11 heights")],
    ["Thermocouple bead diameter is the typed Device field `diameter`; no new gap."],
    "Only the 6 file names were seen in a directory listing.")
