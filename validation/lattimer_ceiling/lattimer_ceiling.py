"""Lattimer corridor ceiling experiments (FDS Validation Guide 3.41) built with the FireTwins API from the guide text, its table and its apparatus drawing (read as an image).

Tags: [G] given in the guide, [F] read from the drawing, [D] derived, [A] assumed.
INDEPENDENCE: nothing of the reference inputs was seen except the 24 file names (lattimer_test{1..8}_{012,025,050}mm) in a directory listing.
The three cell sizes (12, 25, 50 mm) come from those file names; a Build_Input_Files folder was listed but not opened.

Guide: corridor 2.4 m long, 1.2 m wide, ceiling 2.1 m above the floor; back wall and back 1.2 m of the side walls reach 1.2 m below the ceiling; the remaining 1.2 m of the side walls
reach 0.6 m below the ceiling; the apparatus stands 0.9 m above the floor; propane sand burner 0.46 m deep and 1.15 m wide, centred on the back wall, top H below the ceiling;
heat release rate and H per test from the table; heat flux gauges and thermocouples at 0.3, 0.9, 1.5, 2.1 m from the back wall, 0.025 m below the ceiling [G, F].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction

TESTS = {1: (150, 1.1), 2: (200, 1.1), 3: (300, 1.1), 4: (400, 1.1), 5: (100, 0.6), 6: (200, 0.6), 7: (300, 0.6), 8: (400, 0.6)}   # [G] HRR kW, H m
CELL = {"012": 0.0125, "025": 0.025, "050": 0.05}    # [D] from the file names (12.5, 25, 50 mm)
LEN, WID = 2.4, 1.2          # [G]
ZC = 2.1                     # [G] ceiling height above the floor
Z0 = 0.9                     # [G] apparatus elevated 0.9 m
BD, BW = 0.46, 1.15          # [G] burner depth, width
T_END = 600.0                # [A]
RAMP = 30.0                  # [A] seconds to reach full output


def build(test, key, out_dir):
    q, h = TESTS[test]
    dx = CELL[key]
    chid = f"lattimer_test{test}_{key}mm"
    api = FdsApi(); api.new(chid=chid, title=f"Lattimer corridor ceiling test {test}: {q} kW, burner top {h} m below the ceiling, {dx * 1000:g} mm cells")
    # domain around the apparatus: back wall at x = 0, corridor opens toward +x [A]
    x0, x1, y0, y1, z0, z1 = -0.6, 3.0, -0.8, 2.0, 0.0, 2.3
    nx, ny, nz = (round((x1 - x0) / dx), round((y1 - y0) / dx), round((z1 - z0) / dx))
    api.meshes.add_mesh(ijk=(nx, ny, nz), xb=(x0, x1, y0, y1, z0, z1), id="mesh")
    api.set_timing(t_end=T_END)
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    api.add_entity(Material(name="CEILING BOARD", density=700.0, conductivity=0.2, specific_heat=1.0, emissivity=0.9))        # [A] not in the guide
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="CEILING BOARD", thickness=0.025)], backing="EXPOSED", color="GRAY"))
    api.add_entity(Reaction(name="PROPANE", fuel="PROPANE"))                                                                    # [G]
    api.add_entity(Surface(name="BURNER", heat_release_rate=q / (BD * BW), color="RED"))
    t = 0.02
    # ceiling, back wall (1.2 m deep), side walls: 1.2 m deep over the back 1.2 m, 0.6 m deep over the rest [G]
    api.add_entity(Obstruction(name="CEILING", x_min=0, x_max=LEN, y_min=0, y_max=WID, z_min=ZC, z_max=ZC + t, surface_ids=["WALL"] * 3))
    api.add_entity(Obstruction(name="BACK", x_min=-t, x_max=0, y_min=0, y_max=WID, z_min=ZC - 1.2, z_max=ZC + t, surface_ids=["WALL"] * 3))
    for nm, ya, yb in (("SIDE_A", -t, 0), ("SIDE_B", WID, WID + t)):
        api.add_entity(Obstruction(name=nm + "_BACK", x_min=0, x_max=1.2, y_min=ya, y_max=yb, z_min=ZC - 1.2, z_max=ZC, surface_ids=["WALL"] * 3))
        api.add_entity(Obstruction(name=nm + "_FRONT", x_min=1.2, x_max=LEN, y_min=ya, y_max=yb, z_min=ZC - 0.6, z_max=ZC, surface_ids=["WALL"] * 3))
    # burner: centred on the back wall, top h below the ceiling [G]; stands on a block [F]
    ztop = ZC - h
    yb0 = (WID - BW) / 2
    api.add_entity(Obstruction(name="BURNER", x_min=0, x_max=BD, y_min=yb0, y_max=yb0 + BW, z_min=ztop - 0.01, z_max=ztop, surface_ids=["WALL", "WALL", "BURNER"]))
    api.add_entity(Obstruction(name="BLOCK", x_min=0.05, x_max=0.35, y_min=0.45, y_max=0.75, z_min=0.0, z_max=ztop - 0.01, surface_ids=["WALL"] * 3))   # [F/A]
    for i, xg in enumerate((0.3, 0.9, 1.5, 2.1)):                 # [G]
        api.add_entity(Device(name=f"HF_{xg}", quantity="GAUGE HEAT FLUX", xyz=(xg, WID / 2, ZC), ior=-3))
        api.add_entity(Device(name=f"TC_{xg}", quantity="THERMOCOUPLE", xyz=(xg, WID / 2, ZC - 0.025)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in TESTS:
        for k in CELL:
            build(t, k, out)
