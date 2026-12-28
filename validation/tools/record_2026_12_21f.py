import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import case_record as cr
cr.record("3.66", "NIST Soot Deposition Gauge", "nist_sdg", "nist_sdg.py", "22 of 22 files (the 22 tests of the table)", 22, "335 real per file", "nist-soot-deposition-gauge.html",
    "Thermophoretic deposition of soot from a propene diffusion flame in a vertical channel between a hot plate and a water-cooled plate, with gravimetric foils on the cold plate, at flows of 2.5, 5 and 10 SLPM and temperature differences of about 100 and 200 K.",
    ["Plate size 8 cm by 41 cm and spacing 1 cm", "Flow, temperature difference and inlet soot concentration for each of the 22 tests (table)", "Laminar, vertical channel, thermophoretic deposition only", "Four 47 mm foil locations on the cold plate"],
    ["The plate temperatures (only the difference is given)", "Inlet gas temperature and the soot particle size and properties", "Foil positions along the plate", "Channel length before and after the plates, cell size, run time"],
    [("Domain", "NIST models an inlet piece upstream of the plates in six meshes with gravity along x and DNS; ours is the plate section alone in one mesh with gravity along z"),
     ("Soot", "NIST declares the soot as an aerosol of 0.39 micron mean diameter, with a lumped air species; the guide gives no particle size, ours is an assumed 0.1 micron with only thermophoretic deposition switched on"),
     ("Temperatures", "NIST uses 112.4 C and 18.2 C for the plates and 44.7 C ambient for test 1; ours assumes a 20 C cold plate and a 20 C inlet and adds the difference"),
     ("Inlet", "NIST gives an inlet velocity of 0.44 m/s with a soot mass fraction as a species initial value; ours gives the flow as a volume flow of 2.5 SLPM and the concentration of the table as a mass fraction"),
     ("Sensors", "NIST has an adiabatic sensor surface and obstructions in the channel; ours has only 4 surface deposition devices")],
    ["Species aerosol and deposition options (AEROSOL, THERMOPHORETIC_DEPOSITION, MEAN_DIAMETER and more) are written only as extra keywords: not typed in the Species model", "Table row to file name mapping is mine"],
    "Only the 22 file names were seen in a directory listing; the file contents were opened after generation.")
cr.sparse("3.78", "Sandia Methane Burner", ["A 3 m methane burner in an 18.3 m cylindrical test cell", "10 cm cells in an open domain, radiative fraction 0.35, 600 angles"],
          ["No fuel flow or heat release rate in the guide", "No burner height or table of tests", "Measurement positions only in the results chapter"])
cr.sparse("3.100", "USFS/Catchpole Experiments", ["Four fuels and their bulk properties (table)", "1 m by 8 m fuel tray in a 3 m by 3 m wind tunnel with an ethanol ignition tray"],
          ["The 354 test conditions are in an external CSV test matrix, not in the guide", "No wind speeds, depths or moistures per test", "No ignition, vegetation model or domain description"])
cr.sparse("3.101", "USFS/Corsica Experiments", ["Six fuel beds: loading, slope, packing ratio, depth (table)", "A 1 m by 2 m pine needle bed in a furniture calorimeter"],
          ["No particle properties, drying or pyrolysis parameters", "No ignition line, domain or flow conditions", "Slope geometry not drawn"])
cr.sparse("3.80", "Scaling Pyrolysis", ["Cone calorimeter data of 166 materials from six datasets (summary table)"],
          ["No per-material reference heat release curve or parameters in the guide", "No cone exposure levels", "The materials are listed only by count"])
cr.sparse("3.81", "SETCOM Wall Condensation Experiments", ["Five tests: air speed, temperature and humidity (table)", "A 4 m condensing plate with 4 m upstream and 1 m downstream duct"],
          ["No duct cross section", "The plate surface temperature along its length is derived from data and not given", "RMS velocity from scoping runs not given"])
