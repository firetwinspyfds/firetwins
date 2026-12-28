"""Sippola aerosol deposition experiments (FDS Validation Guide 3.83) built with the FireTwins API from the guide text.

Tags: [G] given in the guide, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 31 file names (Sippola_Test_01..31) were seen, in a directory listing; the table row n is taken to be file n; contents opened only after generation.

Guide [G]: square duct 15 cm by 15 cm; air speed, particle diameter and density for each of the 31 tests (table); tests 1 to 16 in smooth steel duct, tests 17 to 31 in a duct lined with insulation of 1.5 mm roughness;
FDS treats the aerosol as a tracer species with surface deposition; deposition flux measured on 20 cm by 10 cm panels on the ceiling, wall and floor.
Not in the guide [A]: duct length (2 m), cell size (1.5 cm), run time, the aerosol inlet concentration, the deposition mechanisms (gravitational, turbulent and thermophoretic assumed on), the exact test-to-file mapping, panel positions.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Vent, Device, Species

TABLE = [(2.2, 1.0, 1350), (2.2, 2.8, 1170), (2.1, 5.2, 1210), (2.2, 9.1, 1030), (2.2, 16, 950), (5.3, 1.0, 1350), (5.2, 1.0, 1350), (5.2, 3.1, 1170), (5.4, 5.2, 1210), (5.3, 9.8, 1030),
         (5.3, 16, 950), (9.0, 1.0, 1350), (9.0, 3.1, 1170), (8.8, 5.4, 1210), (9.2, 8.7, 1030), (9.1, 15, 950), (2.2, 1.0, 1350), (2.2, 3.0, 1170), (2.2, 5.3, 1190), (2.2, 8.4, 1090),
         (2.2, 13, 960), (5.3, 1.0, 1350), (5.2, 2.9, 1170), (5.2, 4.9, 1190), (5.3, 8.2, 1090), (5.3, 13, 960), (8.9, 1.0, 1350), (8.7, 2.8, 1170), (8.8, 5.0, 1190), (8.9, 8.4, 1090), (8.9, 13, 960)]
B, LEN, DX = 0.15, 2.0, 0.015


def build(n, out_dir):
    v, d, rho = TABLE[n - 1]
    chid = f"Sippola_Test_{n:02d}"
    api = FdsApi(); api.new(chid=chid, title=f"Sippola aerosol deposition test {n}: {v} m/s, {d} micron")
    api.meshes.add_mesh(ijk=(int(round(LEN / DX)), 10, 10), xb=(0, LEN, 0, B, 0, B), id="mesh")                     # [A] cell size, duct length
    api.set_timing(t_end=20.0)                                                                                     # [A]
    sp = api.add_entity(Species(name="AEROSOL"))
    api.species.set_extra(sp, "AEROSOL", ".TRUE.")                                                                  # [A] needed for the species to be a particle
    api.species.set_extra(sp, "MEAN_DIAMETER", f"{d}E-6")                                                          # [G]
    api.species.set_extra(sp, "DENSITY_SOLID", f"{rho}.")                                                          # [G]
    api.species.set_extra(sp, "GRAVITATIONAL_DEPOSITION", ".TRUE.")                                                # [A]
    api.species.set_extra(sp, "TURBULENT_DEPOSITION", ".TRUE.")
    api.species.set_extra(sp, "THERMOPHORETIC_DEPOSITION", ".FALSE.")
    api.add_entity(Surface(name="INLET", vel=-v, spec_id_surf=["AEROSOL"], mass_fractions=[1.0e-6], color="BLUE"))     # [G] speed, [A] concentration
    api.add_entity(Surface(name="DUCT", roughness=0.0 if n <= 16 else 0.0015, color="GRAY"))                          # [G] smooth steel, or 1.5 mm insulation
    api.add_entity(Vent(name="INLET", surface_id="INLET", x_min=0, x_max=0, y_min=0, y_max=B, z_min=0, z_max=B))
    api.add_entity(Vent(name="OUTLET", surface_id="OPEN", x_min=LEN, x_max=LEN, y_min=0, y_max=B, z_min=0, z_max=B))
    for nm, xb in (("CEILING", (0, LEN, 0, B, B, B)), ("FLOOR", (0, LEN, 0, B, 0, 0)), ("WALL_S", (0, LEN, 0, 0, 0, B)), ("WALL_N", (0, LEN, B, B, 0, B))):
        api.add_entity(Vent(name=nm, surface_id="DUCT", x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5]))
    for k, (nm, xyz, ior) in enumerate((("CEILING", (1.5, B / 2, B), -3), ("WALL", (1.5, 0.0, B / 2), 2), ("FLOOR", (1.5, B / 2, 0.0), 3))):
        api.add_entity(Device(name=f"DEP_{nm}", quantity="SURFACE DEPOSITION", spec_id="AEROSOL", xyz=xyz, ior=ior))   # [G] deposition on ceiling, wall, floor
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for n in range(1, 32): build(n, out)
    print(31, "files")
