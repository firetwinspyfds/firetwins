import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import case_record as cr
cr.record("3.110", "WTC Spray Burner Experiments", "wtc", "wtc.py", "2 of 6 files (one per fuel; the guide does not say how the six tests differ)", 2, "about 455 real per file, compared with WTC_01", "wtc-spray-burner.html",
    "Compartment fire experiments of the NIST World Trade Center investigation: a liquid spray burner of heptane or a heptane/toluene mixture in a marinite compartment with steel columns and trusses with different amounts of fire protection.",
    ["Compartment materials: 2.54 cm marinite with density, conductivity and the temperature-dependent specific heat", "Steel flange thickness, density and specific heat", "Two fuels with their formula, soot yield and radiative fraction",
     "Compartment size, openings pattern, burner pan, barrier wall, column and truss positions (drawing)"],
    ["Which test uses which fuel and fire size (six tests, no table)", "Heat release curve (measured but not given)", "Spray nozzle and droplet properties", "Fire protection (SFRM) properties", "Heights of column, truss and barrier, positions of openings along the wall", "Domain around the compartment, cell size, run time"],
    [("Fire", "NIST models the spray with a nozzle property and droplets and a measured HRR; ours is a gas-like burner on the pan with an assumed 1000 kW/m2 curve, because the guide gives neither nozzle nor curve"),
     ("Domain", "NIST models the compartment inside an open domain from -1 m to 8 m with boards, a bidirectional probe property and insulation and nickel materials; ours uses the compartment as the domain, with solid walls as obstructions"),
     ("Materials", "NIST uses temperature-ramped conductivity and specific heat for steel and marinite, with emissivity 0.8 and steel density 7850; ours uses the guide's marinite specific heat ramp, constant steel conductivity (assumed) and 7860 kg/m3 as the guide says"),
     ("Reaction", "NIST gives its own heptane reaction record; ours uses the guide's formula, soot yield and radiative fraction"),
     ("Run control", "NIST runs 3600 s with 30 s outputs; ours 1800 s")],
    ["None new."],
    "Only the 6 file names were seen in a directory listing.")
