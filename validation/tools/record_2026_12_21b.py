import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import case_record as cr

cr.record("3.106", "VTT Large Hall Tests", "vtt", "vtt.py", "3 of 3 files (cases 1, 2, 3)", 3, "174 real per file", "vtt-large-hall.html",
    "Heptane pool fires of 2 to 4 MW in a 27 m by 14 m by 19 m test hall with a sloped ceiling. Case 3 has two open end doors and a mechanical exhaust; cases 1 and 2 are closed. Thermocouple arrays give hot-gas layer temperature and depth and the plume temperature.",
    ["Hall size, wall, ceiling and floor construction (sheet metal on mineral wool, concrete floor)", "Leakage area 2 m2 (cases 1, 2); doors and 11 m3/s exhaust duct (case 3)", "Pan position, pan size per case, fuel surface 1 m above the floor",
     "Heat of combustion 44 600 kJ/kg, combustion efficiency 0.85, radiative fraction 0.35", "Roof profile and the two obstructions (drawing)"],
    ["Heat release curve of each case (the guide gives only the 2 to 4 MW range)", "Thermal properties of the materials", "Soot yield", "Cell size, run time and thermocouple positions", "How the leakage is distributed (the 2 m2 is not written in the input)"],
    [("Domain", "NIST models a 4 m by 4 m column around the fire in five meshes (32 by 32 by 144 cells in the fire mesh); ours is the whole hall in one 0.5 m mesh (54 by 28 by 38)"),
     ("Materials", "NIST uses a steel wall and concrete of 2000 kg/m3, 1.0 W/m/K and 0.1 m; the guide gives no properties, ours are assumed (concrete 2300, 1.8, 0.2 m)"),
     ("Fire", "NIST has a ramp named FIRE and a fire surface; the HRR is not in the guide, ours is an assumed 2, 3 and 4 MW with a 60 s ramp"),
     ("Soot yield", "NIST 0.015; ours 0.037, an assumed value"),
     ("Openings", "NIST has leakage vents on the end walls at two heights; the guide gives only the 2 m2 total, ours has none for cases 1 and 2"),
     ("Run control", "NIST gives its own heat release output interval and a simulation mode; ours uses defaults")],
    ["No typed leakage-area input: the 2 m2 of cases 1 and 2 could not be written", "None else new."],
    "Only the 3 file names were seen in a directory listing.")

cr.record("3.98", "UMD SBI Experiment", "umd_sbi", "umd_sbi.py", "3 of 3 files (4, 2 and 1 cm cells)", 3, "287 to 431 real per file", "umd-sbi.html",
    "Flame spread over two perpendicular black PMMA panels, based on the Single Burning Item test, ignited by a 30 kW triangular propane burner that is switched off when the HRR passes 300 kW.",
    ["Panel width 50 cm, PMMA thickness 5.8 mm, panel height 146 cm, Marinite I backing 1.27 cm", "Triangular burner, side 25 cm, height 3.5 cm, 4 cm from both panels, 30 kW", "Burner off above 300 kW",
     "Stand height 15 cm, hood 200 cm square at 160 cm, gauge positions (figure)"],
    ["PMMA and Marinite properties (cited paper only)", "Pyrolysis model and the fuel species", "Domain, run time, hood and curtain model", "Heat flux gauge positions on the panels"],
    [("Fuel", "NIST has a MMA species and reaction for the PMMA and a separate propane reaction; ours uses one propane reaction for everything, because the guide gives no PMMA gas"),
     ("PMMA", "NIST has three PMMA materials with ramped Marinite properties; ours has one PMMA with assumed constants"),
     ("Domain", "NIST models the hood, a curtain, the floor, the U-channels and the burner with holes through a multiplied mesh; ours is a 1.2 m by 1.2 m by 2 m box with open sides"),
     ("Run time", "NIST runs 200 s; the guide gives no time, ours 900 s"),
     ("Burner", "NIST has a steel burner; ours is a stepped triangle of fire vents on inert blocks, switched off by a control when the 300 kW device trips"),
     ("Radiation", "NIST uses 400 angles; ours the default 104")],
    ["None new in the app: the 300 kW switch-off is a CTRL (ANY, starting on) fed by an HRR device and set on the burner vents; the first version removed obstructions, which was a wrong workaround"],
    "Only the 3 file names were seen in a directory listing.")

cr.record("3.97", "UMD Line Burner", "umd_line_burner", "umd_line_burner.py", "6 of 6 files (methane and propane at 12.5, 6.25 and 3.125 mm)", 6, "91 to 105 real per file", "umd-line-burner.html",
    "A 50 kW methane or propane slot flame in a co-flow of air that is diluted with nitrogen until the flame extinguishes. The test follows flame height, radiative loss, centreline temperature and oxygen.",
    ["Fuel port 5 cm by 50 cm, fuel flow rates, oxidizer port 50 cm by 75 cm, co-flow 75 g/s", "Ceramic board 5 mm tall around the fuel port, 10 mm below the lip", "Two-step reaction, critical flame temperatures and auto-ignition temperatures",
     "80 s run, nitrogen from 10 s lowering O2 to 10 % at 80 s", "Three cell sizes; radiometer 1 m away, thermocouples on the centreline"],
    ["Domain size and the mesh division", "How the nitrogen is injected and the pilot volume", "Radiative fraction", "Orientation of the 50 by 75 cm oxidizer port (ours is turned 90 degrees from NIST's)", "Heat flux wall conditions"],
    [("Domain", "NIST models a half burner with a mesh multiplier and a 0.34 m by 0.3 m domain; ours is a 2.2 m by 1.0 m domain in one mesh"),
     ("Nitrogen ramp", "NIST has a NITROGEN species with N2 and O2 ramps and a control; ours dilutes the oxidizer with two mass-fraction ramps (O2 0.233 to 0.113, N2 0.767 to 0.887, 10 s to 80 s) and has no control that pauses the ramp at 18 % O2"),
     ("Reaction", "NIST gives auto-ignition 600 C with an exclusion zone above the burner and a radiative fraction of 0; the guide gives 540 C for methane and says nothing of the exclusion zone's size, ours has none"),
     ("Burner and co-flow", "NIST uses a heated KAOWOOL ceramic board and a coflow surface with an oxidizer port with the 75 cm side along x; ours has the 75 cm side along y"),
     ("Radiation", "NIST uses 400 angles; ours the default 104")],
    ["Surface MASS_FRACTION (composition of an injected gas) was not typed: added, with writer, reader and tests; the co-flow dilution is now built"],
    "Only the 6 file names were seen in a directory listing.")
