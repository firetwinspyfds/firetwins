import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import case_record as cr
cr.record("3.56", "NIST Enclosure Experiments", "nist_fse", "nist_fse.py", "25 of 25 files (full-scale enclosure 2008; the 1994 and 2007 reduced-scale series are not built)", 25, "132 to 139 real per file", "nist-enclosure-fse.html",
    "Under-ventilated fires in an ISO 9705 compartment (2.4 m by 3.6 m by 2.4 m) with a 2 m tall door of 10 to 80 cm width, burning seven fuels from one or two square burners. Oxygen, CO2, CO, soot and temperature are measured at the front and the rear.",
    ["Compartment size, door height and the four door widths", "The table of 25 tests: fuel and formula, fuel mass, number and size of burners, door width", "Wall build-up (0.89 mm steel sheet, two 2.5 cm insulation layers) and burner depth 10 cm (drawing)",
     "Two-step reaction (2/3 of the carbon to CO, 1/3 to soot), suppression off, an outside volume comparable to the room", "Mass loss rate specified from the measured HRR"],
    ["The measured heat release curves (only the 100 kW to 2.5 MW range and the fuel masses are given)", "Heats of combustion (cited, not given)", "Burner position in each test (centred or against the back wall)", "Insulation and steel properties",
     "Outside domain size, cell size, run time, measurement positions", "The spray burner tests: no flow data at all"],
    [("Fire", "NIST specifies each test's measured HRR as a ramp named FIRE; ours is an assumed trapezoid that burns the fuel mass in 600 s, and an assumed constant 300 to 800 kW for the spray and gas tests"),
     ("Domain", "NIST splits the room and a small outside volume over three meshes (24 by 36 by 24 cells in the room mesh); ours is one 0.1 m mesh over the room and 1.2 to 2.4 m outside it"),
     ("Walls", "NIST uses separate inner, outer and door wall surfaces with concrete, gypsum, air and a K-LITE HTZ insulation, a hole in the wall and open vents on the outside; ours has one wall surface of insulation and steel and solid walls as obstructions"),
     ("Materials", "NIST steel is 7800 kg/m3, 45 W/m/K, 0.77 kJ/kg/K; ours is assumed (7850, 45.8, 0.46)"),
     ("Run control", "NIST runs 450 s with a time shrink factor of 2; ours 1200 s"),
     ("Orientation", "NIST's room is 2.4 m in x and 3.6 m in y; ours is 3.6 m in x and 2.4 m in y")],
    ["None new."],
    "The reference folder was opened only after the generator was written; the 25 test names are printed in the guide's table.")
