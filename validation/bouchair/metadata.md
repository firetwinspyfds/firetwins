# 3.9 Bouchair Solar Chimney: guide-only generation (40 cases)

- Generator: `bouchair.py` -> `fds/` (SC_<slot>_<cavity>_<panel temp>.fds). Reference: `fds_smv/fds-master/Validation/Bouchair_Solar_Chimney` (never modified).
- Status: GENERATION COMPLETED. Input comparison: MISMATCH FOUND (265-457 real differences per file). NOT simulated. NOT verified.
- Independence: no reference input opened before the build. The 40 reference file names were seen in a listing; the meaning of the name parts (slot 0.1/0.4 m, cavity 0.1-1.0 m, panels 30-60 C, so ambient 20 C) is an inference.
- The guide and its figure are ambiguous about the layout. I read the thermal cavity as a short chimney on the roof of the box. The reference puts a vertical hot channel (2 m high) beside the compartment, with 12 meshes, and models walls as layered solids (wood, insulation, aluminium). The two geometries differ completely, so most differences are geometry.
- From the guide [G]: interior 1.6 x 1.8 x 2.0 m, window 0.5 x 0.6 m, slot 1.4 m wide and 0.1 or 0.4 m high, cavity 1.5 m long and 0.1-1.0 m wide, panels 10-40 K above ambient, mass flow measured.
- Silent [A]: where the cavity is and how tall, wall materials, ambient temperature, mesh, run time, how the flow is measured.
- App gap found and fixed: the quantity registry rejected 144 quantities documented in the FDS User Guide, among them MASS FLUX X/Y/Z (mass flow through a plane, which this experiment needs), ADVECTIVE/DIFFUSIVE MASS FLUX, ENTHALPY FLUX, FRICTION VELOCITY, ACTUATED SPRINKLERS. They are now in the registry (generated table `src/pyfds/domain/quantities_user_guide.py`, tool `validation/tools/gen_quantities_user_guide.py`) plus 11 more used by the official Validation inputs.
