# 3.10 BRE Spray Test for Radiation Attenuation: guide-only generation (24 cases)

- Generator: `bre_spray.py` -> `fds/` (BRE_Spray_{A,B,D}_{1..8}). Reference: `fds_smv/fds-master/Validation/BRE_Spray` (never modified).
- Status: GENERATION COMPLETED. Input comparison: MISMATCH FOUND (45 real differences per file). NOT simulated. NOT verified.
- Independence: no reference input, template or generator was opened. The folder listing (file names, plus a generator and template file name) was seen. The reading of the names (nozzle A/B/D, pressure step 1-8) is an inference.
- From the guide [G]: 1 m square panel at 900 C, nozzle 2 m from the panel, gauge 4 m, nozzle 0.24 m above the panel's upper edge, gauge on the panel's centre line, full-cone nozzles A, B, D with 90-108 degree angles, eight pressures, droplet speed v = 0.9 sqrt(2P/rho), median diameter proportional to p^(-1/3).
- Silent [A]: the eight pressures, the diameter constants, nozzle flow rates and angles per nozzle, droplet size distribution, domain, mesh, run time, radiation angles.
- Found in the NIST input: domain 4 m long (panel at one end, gauge side as a cold wall), 1000 radiation angles, spray-measurement devices (PDPA diameter and velocity), integrated intensity slices.
- App gaps found and fixed: a PROP wrote RTI=50, C_FACTOR=0.7, OFFSET=0.1 whenever the value was not set, but FDS defaults are 100, 0 and 0.05 m, so an imported nozzle or sprinkler changed its behaviour (the diff tool had been treating the app's numbers as defaults, hiding it). Spray pattern shape/mu/beta, particles per second and mass flow rate had no typed fields. Fixed, with a test.
