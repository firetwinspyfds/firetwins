"""Bryant doorway velocity measurements (FDS Validation Guide 3.11) built with the FireTwins API from the guide text and its figure only.

Tags: [G] given in the guide (text or figure), [D] derived, [A] an assumption: the guide does not give it.
INDEPENDENCE: no reference input was opened. The seven reference FILE NAMES (Bryant_034_kW ... Bryant_511_kW) were seen in a listing and give the seven
heat release rates [A: the guide says only 'from 34 kW to 511 kW'].

Guide/figure: ISO 9705 compartment, inner size 3.6 m x 2.4 m x 2.4 m; doorway 0.79 m wide x 1.96 m high with a 0.37 m jamb outward; the whole compartment
0.30 m above the laboratory floor; natural gas burner 31 cm x 31 cm centred in the compartment; velocities measured in the doorway (PIV, lower two-thirds).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Obstruction, Vent, Device, Reaction

LX, LY, LZ = 3.6, 2.4, 2.4     # [G] inner size
DOOR_W, DOOR_H = 0.79, 1.96    # [G]
JAMB = 0.37                    # [G] jamb length outside the door
RAISE = 0.30                   # [G] compartment floor above the laboratory floor
BURNER = 0.31                  # [G] 31 cm square, centred
WALL = 0.10                    # [A] wall thickness
DX = 0.05                      # [A] cell size
T_END = 120.0                  # [A] s
HRR = (34.0, 65.0, 96.0, 128.0, 160.0, 320.0, 511.0)   # [A] kW; names of the reference files, the guide gives only the range 34-511
OUT_X, OUT_Y, OUT_Z = 2.0, 1.0, 1.2    # [A] free space outside the door, beside the box, above the roof


def build(q_kw, out_dir, t_end=T_END):
    chid = f"Bryant_{int(q_kw):03d}_kW"
    api = FdsApi(); api.new(chid=chid, title=f"Bryant doorway velocity measurements, {q_kw:g} kW")
    P = api.project
    x0, x1 = -WALL - 0.2, LX + WALL + JAMB + OUT_X
    y0, y1 = -LY / 2 - WALL - OUT_Y, LY / 2 + WALL + OUT_Y
    z1 = RAISE + LZ + WALL + OUT_Z
    nx, ny, nz = round((x1 - x0) / DX), round((y1 - y0) / DX), round(z1 / DX)
    api.meshes.add_mesh(ijk=(nx, ny, nz), xb=(x0, x0 + nx * DX, y0, y0 + ny * DX, 0.0, nz * DX), id="domain")
    api.set_timing(t_end=t_end)
    api.add_entity(Surface(name="WALL", adiabatic=True, color="GRAY"))                      # [A] lining not given
    api.add_entity(Reaction(name="GAS", fuel="METHANE"))                                    # [A] natural gas taken as methane
    api.add_entity(Surface(name="BURNER", heat_release_rate=q_kw / (BURNER * BURNER), color="ORANGE"))   # [D] HRRPUA from the total and the 31 cm square
    S = ["WALL"] * 3
    z0, z2 = RAISE, RAISE + LZ
    hy = LY / 2
    def box(n, a, b, c, d, e, f):
        api.add_entity(Obstruction(name=n, x_min=a, x_max=b, y_min=c, y_max=d, z_min=e, z_max=f, surface_ids=S))
    box("BASE", -WALL, LX + WALL, -hy - WALL, hy + WALL, 0.0, z0)                            # [A] solid support below the raised compartment
    box("ROOF", -WALL, LX + WALL, -hy - WALL, hy + WALL, z2, z2 + WALL)
    box("WEST", -WALL, 0.0, -hy - WALL, hy + WALL, z0, z2)
    box("NORTH", 0.0, LX, hy, hy + WALL, z0, z2); box("SOUTH", 0.0, LX, -hy - WALL, -hy, z0, z2)
    dy = DOOR_W / 2
    box("EAST_N", LX, LX + WALL, dy, hy + WALL, z0, z2); box("EAST_S", LX, LX + WALL, -hy - WALL, -dy, z0, z2)
    box("EAST_TOP", LX, LX + WALL, -dy, dy, z0 + DOOR_H, z2)                                 # [G] door 0.79 x 1.96 m in the east wall (position [A])
    # jamb [G]: 0.37 m outward from the door
    box("JAMB_N", LX + WALL, LX + WALL + JAMB, dy, dy + WALL, z0, z0 + DOOR_H + WALL)
    box("JAMB_S", LX + WALL, LX + WALL + JAMB, -dy - WALL, -dy, z0, z0 + DOOR_H + WALL)
    box("JAMB_TOP", LX + WALL, LX + WALL + JAMB, -dy - WALL, dy + WALL, z0 + DOOR_H, z0 + DOOR_H + WALL)
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    api.add_entity(Vent(name="FLOOR_OUT", surface_id="INERT", mb="ZMIN"))
    cx = LX / 2
    api.add_entity(Vent(name="BURNER", x_min=cx - BURNER / 2, x_max=cx + BURNER / 2, y_min=-BURNER / 2, y_max=BURNER / 2, z_min=z0, z_max=z0, surface_id="BURNER"))   # [G] centred
    # velocity in the doorway plane [G]: vertical profiles over the door height at three lateral positions [A]; gas temperature alongside
    xd = LX + WALL / 2
    n = round(DOOR_H / DX)
    for tag, y in (("L", -0.3), ("C", 0.0), ("R", 0.3)):
        api.add_entity(Device(name=f"U_{tag}", quantity="U-VELOCITY", xb=(xd, xd, y, y, z0, z0 + DOOR_H), points=n))
        api.add_entity(Device(name=f"T_{tag}", quantity="TEMPERATURE", xb=(xd, xd, y, y, z0, z0 + DOOR_H), points=n))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for q in HRR:
        print(build(q, out))
