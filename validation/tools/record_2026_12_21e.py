import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import case_record as cr
cr.record("3.86", "SP Adiabatic Surface Temperature Experiments", "sp_room", "sp_room.py", "12 of 20 files (the 2015 compartment series only; the 2008 beam tests, the 2011 column pool fires and the plate thermometer files are not built)", 12, "135 to 139 real per file", "sp-ast-compartment.html",
    "Plate thermometers on the walls of a small compartment with a propane burner, run with four wall linings (light concrete; insulation on steel; steel only; steel on insulation). The compartment series of 2015 has 12 tests.",
    ["Compartment 2.7 m by 1.8 m by 1.8 m, door 0.6 m by 1.5 m centred on one short wall", "The four wall linings and their thicknesses", "Propane burner 0.3 m by 0.3 m at the centre, against the back wall in A3",
     "Heat release rates: 1000 kW, 500 kW (A2, C1), ramps to 1250 kW (A4, C3)"],
    ["Material properties, burner height, ramp duration", "Plate thermometer positions and size", "Domain, cell size, run time", "Soot yield and radiative fraction", "The beam tests of 2008 (the drawing is not dimensioned for the beam) and the 2011 column in pool fires (pool heat release curves not given)"],
    [("Geometry", "NIST puts the door in the far end wall at x = 2.7 m; ours is in the wall at x = 0, and NIST adds a 20 cm light concrete ceiling and 12 steel plate thermometer plates as obstructions on the walls; ours uses solid walls and plate thermometer devices"),
     ("Burner", "NIST has a 0.2 m high burner with a 300 C front temperature and a ramp named FIRE; ours is 0.3 m high with no surface temperature"),
     ("Soot", "NIST uses a soot yield of 0.015; the guide gives none, ours is 0"),
     ("Domain", "NIST models a half room with symmetry; ours the whole room with an outside volume"),
     ("Run control", "NIST runs 4200 s with a time shrink factor of 10; ours 1200 s")],
    ["None new."],
    "Only the 20 file names were seen in a directory listing; the file contents were opened after generation.")
