"""NBS multi-room fire experiments (FDS Validation Guide 3.52) built with the FireTwins API from the guide text and its drawing (read as an image).

Tags: [G] given in the guide, [F] read from the drawing, [D] derived, [A] assumed.
INDEPENDENCE: nothing of the reference inputs was seen except the 3 file names (NBS_100A, NBS_100O, NBS_100Z) in a directory listing.

Guide: three-room suite, two small rooms joined by a long corridor [G]; 100 kW gas burner against the rear wall of one small room [G]; heat release rate 110 kW in all three [G];
radiative fraction 0.20 for natural gas (100A) and 0.30 for the natural gas/acetylene tests (100O, 100Z) [G]; door open in 100A and 100Z, closed in 100O [G];
dimensions of corridor, rooms, doorways and burner from the drawing [F].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Hole, Device, Reaction

TESTS = {"A": (0.20, True), "O": (0.30, False), "Z": (0.30, True)}         # [G] radiative fraction, door open
DX = 0.1                  # [A]
T_END = 1200.0            # [A]
HRR = 110.0               # [G]
CORR = (0.0, 12.2, 0.0, 2.4, 2.4)            # [F] x0, x1, y0, y1, height
LEFT = (2.6, 4.8, -3.1, -0.9, 2.4)           # [F] interior; 0.9 m thick wall to the corridor
RIGHT = (9.9, 12.2, -3.3, -1.0, 2.2)         # [F]
T = 0.1                   # [A] wall thickness


def slab(api, name, x0, x1, y0, y1, z0, z1):
    api.add_entity(Obstruction(name=name, x_min=x0, x_max=x1, y_min=y0, y_max=y1, z_min=z0, z_max=z1, surface_ids=["WALL"] * 3))


def build(test, out_dir):
    chi, door_open = TESTS[test]
    chid = f"NBS_100{test}"
    api = FdsApi(); api.new(chid=chid, title=f"NBS multi-room test 100{test}")
    x0, x1, y0, y1, z1 = -1.0, 12.6, -3.6, 2.7, 2.7
    api.meshes.add_mesh(ijk=(round((x1 - x0) / DX), round((y1 - y0) / DX), round(z1 / DX)), xb=(x0, x1, y0, y1, 0, z1), id="mesh")
    api.set_timing(t_end=T_END)
    api.add_entity(Vent(name="OPEN_XMIN", surface_id="OPEN", mb="XMIN"))
    api.add_entity(Material(name="GYPSUM", density=800.0, conductivity=0.16, specific_heat=1.1, emissivity=0.9))    # [A] not in the guide
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="GYPSUM", thickness=0.025)], backing="EXPOSED", color="GRAY"))
    api.add_entity(Reaction(name="METHANE", fuel="METHANE", radiative_fraction=chi))                                 # [G] natural gas as methane [A]
    api.add_entity(Surface(name="BURNER", heat_release_rate=HRR / 0.09, color="RED"))                                  # 0.3 x 0.3 m [F]
    cx0, cx1, cy0, cy1, ch = CORR
    slab(api, "CORR_FLOOR", cx0, cx1, cy0, cy1, -0.1, 0.0)
    slab(api, "CORR_CEIL", cx0 - T, cx1 + T, cy0 - T, cy1 + T, ch, ch + T)
    slab(api, "CORR_BACK", cx0 - T, cx1 + T, cy1, cy1 + T, 0, ch + T)
    slab(api, "CORR_END_W", cx0 - T, cx0, cy0 - T, cy1 + T, 0, ch + T)
    slab(api, "CORR_END_E", cx1, cx1 + T, cy0 - T, cy1 + T, 0, ch + T)
    slab(api, "CORR_FRONT", cx0, cx1, cy0 - T, cy0, 0, ch + T)
    for nm, (rx0, rx1, ry0, ry1, rh), wall_y in (("LEFT", LEFT, (-0.9, 0.0)), ("RIGHT", RIGHT, (-1.0, 0.0))):
        slab(api, f"{nm}_CEIL", rx0 - T, rx1 + T, ry0 - T, wall_y[0], rh, rh + T)
        slab(api, f"{nm}_W", rx0 - T, rx0, ry0 - T, wall_y[0], 0, rh + T)
        slab(api, f"{nm}_E", rx1, rx1 + T, ry0 - T, wall_y[0], 0, rh + T)
        slab(api, f"{nm}_FAR", rx0 - T, rx1 + T, ry0 - T, ry0, 0, rh + T)
        slab(api, f"{nm}_PASS", rx0, rx1, wall_y[0], wall_y[1], 0, rh + T)          # the wall between room and corridor is 0.9 m / 1.0 m thick [F]
    api.add_entity(Hole(name="LEFT_DOOR", x_min=2.6, x_max=3.4, y_min=-0.95, y_max=0.05, z_min=0.0, z_max=2.0))        # [F] 0.8 x 2.0 m
    api.add_entity(Hole(name="RIGHT_DOOR", x_min=11.2, x_max=12.2, y_min=-1.05, y_max=0.05, z_min=0.0, z_max=2.0))     # [F] 1.0 m wide, 2.0 m high assumed
    if door_open:
        api.add_entity(Hole(name="END_DOOR", x_min=-T - 0.05, x_max=0.05, y_min=0.8, y_max=1.6, z_min=0.0, z_max=2.0))  # [F] 0.8 x 2.0 m, position along the end wall [A]
    bx = (RIGHT[0] + RIGHT[1]) / 2
    api.add_entity(Obstruction(name="BURNER", x_min=bx - 0.15, x_max=bx + 0.15, y_min=RIGHT[2], y_max=RIGHT[2] + 0.3, z_min=0.45, z_max=0.5, surface_ids=["WALL", "WALL", "BURNER"]))   # [F] 0.5 m above the floor, against the rear wall
    for name, (rx0, rx1, ry0, ry1, rh) in (("RIGHT", RIGHT), ("LEFT", LEFT)):
        for k in range(8):
            api.add_entity(Device(name=f"TC_{name}_{k + 1}", quantity="THERMOCOUPLE", xyz=((rx0 + rx1) / 2, (ry0 + ry1) / 2 + 0.3, 0.3 * (k + 1))))
    for k in range(8):
        api.add_entity(Device(name=f"TC_CORR_{k + 1}", quantity="THERMOCOUPLE", xyz=(6.0, 1.2, 0.3 * (k + 1))))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in TESTS:
        build(t, out)
