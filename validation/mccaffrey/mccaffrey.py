"""McCaffrey plume experiments (FDS Validation Guide 3.49) built with the FireTwins API from the guide text and its table.

Tags: [G] given in the guide, [D] derived, [A] assumed.
INDEPENDENCE: nothing of the reference inputs was seen except the 20 file names (McCaffrey_{14,22,33,45,57}_kW_{5,11,21,45}) in a directory listing.
The last number in a name is read as the number of cells across the characteristic fire diameter D* [A]; the guide does not say what it means.

Guide: porous square burner 0.3 m on a side [G]; natural gas, 35 kJ/L, 45 MJ/kg, molecular weight 19 [G]; table of HRR, Q*, D*, HRRPUA, radiative fraction and burner surface temperature
for five fires 14.4, 21.7, 33.0, 44.9 and 57.5 kW [G]; centreline velocity and temperature measured [G].
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Obstruction, Vent, Device, Reaction


def VentXB(name, surface_id, xb):
    """A vent from an XB tuple (Vent has x_min..z_max fields, not xb)."""
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])

# [G] name, HRR kW, D* m, HRRPUA kW/m2, radiative fraction, surface temperature C
FIRES = {14: (14.4, 0.178, 160.0, 0.17, 750.0), 22: (21.7, 0.209, 241.0, 0.21, 716.0), 33: (33.0, 0.248, 367.0, 0.25, 630.0), 45: (44.9, 0.280, 499.0, 0.27, 608.0), 57: (57.5, 0.309, 639.0, 0.27, 534.0)}
RES = (5, 11, 21, 45)          # [A] cells across D*, from the file names
SIDE = 0.3                     # [G]
BOX = 1.2                      # [A] domain width
HEIGHT = 2.4                   # [A]
T_END = 30.0                   # [A]


def build(key, n, out_dir):
    q, dstar, hrrpua, chi, tsurf = FIRES[key]
    dx = dstar / n                                                     # [D]
    chid = f"McCaffrey_{key}_kW_{n}"
    api = FdsApi(); api.new(chid=chid, title=f"McCaffrey plume: {q} kW, D*/dx = {n}")
    cells = lambda length: max(2, 2 * round(length / dx / 2))        # [D] even counts
    nx, nz = cells(BOX), cells(HEIGHT)
    api.meshes.add_mesh(ijk=(nx, nx, nz), xb=(-BOX / 2, BOX / 2, -BOX / 2, BOX / 2, 0, HEIGHT), id="mesh")
    api.set_timing(t_end=T_END)
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    api.add_entity(Reaction(name="METHANE", fuel="METHANE", heat_of_combustion=45000.0, radiative_fraction=chi, soot_yield=0.0))     # [G] natural gas at 45 MJ/kg and the table's radiative fraction
    api.add_entity(Surface(name="BURNER", heat_release_rate=hrrpua, tmp_front=tsurf, color="ORANGE"))                                  # [G]
    api.add_entity(VentXB(name="BURNER", surface_id="BURNER", xb=(-SIDE / 2, SIDE / 2, -SIDE / 2, SIDE / 2, 0, 0)))
    for i in range(12):                                                                                                                 # [A] centreline devices
        z = 0.05 + 0.1 * i
        api.add_entity(Device(name=f"TC_{i + 1}", quantity="THERMOCOUPLE", xyz=(0, 0, z)))
        api.add_entity(Device(name=f"W_{i + 1}", quantity="W-VELOCITY", xyz=(0, 0, z)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for k in FIRES:
        for n in RES:
            build(k, n, out)
