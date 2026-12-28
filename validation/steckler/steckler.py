"""Steckler compartment fire tests (FDS Validation Guide 3.88) built with the FireTwins API from the guide text, its test table and the room drawing (read as an image).

Tags: [G] given in the guide text or table, [F] read from the drawing, [D] derived, [A] an assumption.
INDEPENDENCE: nothing of the reference inputs was seen except the 55 file names (Steckler_010 ... Steckler_810) in a directory listing.

Guide: compartment 2.8 m x 2.8 m x 2.13 m high [G]; one door of the table's width and height [G]; 30 cm diameter methane burner of 31.6, 62.9, 105.3 or 158 kW [G]; floor 19 mm
calcium silicate on 12.7 mm plywood on joists; walls and ceiling 12.7 mm ceramic fibre board over 0.66 mm aluminium [G]; burner positions A-H of the drawing [F]
(Center=A, Back Corner=B, Back Wall=C, Left Wall=D, Right Wall=E, Front Center=F, Doorway=G, Front Corner=H); '*' = raised burner [G].
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Hole, Device, Reaction

# [G] test, door width, door height, HRR kW, burner location
ROWS = [(10, 0.24, 1.83, 62.9, 'Center'), (224, 0.74, 0.92, 62.9, 'Back Corner'), (11, 0.36, 1.83, 62.9, 'Center'), (324, 0.74, 0.92, 62.9, 'Back Corner'), (12, 0.49, 1.83, 62.9, 'Center'), (220, 0.74, 1.83, 31.6, 'Back Corner'), (612, 0.49, 1.83, 62.9, 'Center'), (221, 0.74, 1.83, 105.3, 'Back Corner'), (13, 0.62, 1.83, 62.9, 'Center'), (514, 0.24, 1.83, 62.9, 'Back Wall'), (14, 0.74, 1.83, 62.9, 'Center'), (544, 0.36, 1.83, 62.9, 'Back Wall'), (18, 0.74, 1.83, 62.9, 'Center'), (512, 0.49, 1.83, 62.9, 'Back Wall'), (710, 0.74, 1.83, 62.9, 'Center'), (542, 0.62, 1.83, 62.9, 'Back Wall'), (810, 0.74, 1.83, 62.9, 'Center'), (610, 0.74, 1.83, 62.9, 'Back Wall'), (16, 0.86, 1.83, 62.9, 'Center'), (510, 0.74, 1.83, 62.9, 'Back Wall'), (17, 0.99, 1.83, 62.9, 'Center'), (540, 0.86, 1.83, 62.9, 'Back Wall'), (22, 0.74, 1.38, 62.9, 'Center'), (517, 0.99, 1.83, 62.9, 'Back Wall'), (23, 0.74, 0.92, 62.9, 'Center'), (622, 0.74, 1.38, 62.9, 'Back Wall'), (30, 0.74, 0.92, 62.9, 'Center'), (522, 0.74, 1.38, 62.9, 'Back Wall'), (41, 0.74, 0.46, 62.9, 'Center'), (524, 0.74, 0.92, 62.9, 'Back Wall'), (19, 0.74, 1.83, 31.6, 'Center'), (541, 0.74, 0.46, 62.9, 'Back Wall'), (20, 0.74, 1.83, 105.3, 'Center'), (520, 0.74, 1.83, 31.6, 'Back Wall'), (21, 0.74, 1.83, 158.0, 'Center'), (521, 0.74, 1.83, 105.3, 'Back Wall'), (114, 0.24, 1.83, 62.9, 'Back Corner'), (513, 0.74, 1.83, 158.0, 'Back Wall'), (144, 0.36, 1.83, 62.9, 'Back Corner'), (160, 0.74, 1.83, 62.9, 'Center*'), (212, 0.49, 1.83, 62.9, 'Back Corner'), (163, 0.74, 1.83, 62.9, 'Back Corner*'), (242, 0.62, 1.83, 62.9, 'Back Corner'), (164, 0.74, 1.83, 62.9, 'Back Wall*'), (410, 0.74, 1.83, 62.9, 'Back Corner'), (165, 0.74, 1.83, 62.9, 'Left Wall*'), (210, 0.74, 1.83, 62.9, 'Back Corner'), (162, 0.74, 1.83, 62.9, 'Right Wall*'), (310, 0.74, 1.83, 62.9, 'Back Corner'), (167, 0.74, 1.83, 62.9, 'Front Center*'), (240, 0.86, 1.83, 62.9, 'Back Corner'), (161, 0.74, 1.83, 62.9, 'Doorway*'), (116, 0.99, 1.83, 62.9, 'Back Corner'), (166, 0.74, 1.83, 62.9, 'Front Corner*'),
        (122, 0.74, 1.38, 62.9, 'Back Corner')]       # test 122 sits in the last row of the table, beside a footnote
POS = {"Center": (1.41, 1.41), "Back Corner": (0.21, 2.57), "Back Wall": (1.41, 2.57), "Left Wall": (0.21, 1.41), "Right Wall": (2.60, 1.41),
       "Front Center": (1.41, 0.81), "Doorway": (1.41, 0.22), "Front Corner": (0.47, 0.46)}      # [F] drawing: burner centres from the lower-left corner, y = 0 is the front
L, H = 2.8, 2.13          # [G]
DX = 0.1                  # [A]
RAISED = 0.30             # [A] height of a raised burner
T_END = 600.0             # [A]
R_BURNER = 0.15           # [G] 30 cm diameter
DOOR_X = L / 2            # [A] door centred in the front wall


def build(row, out_dir):
    num, dw, dh, q, loc = row
    raised = loc.endswith("*")
    loc = loc.rstrip("*")
    chid = f"Steckler_{num:03d}"
    api = FdsApi(); api.new(chid=chid, title=f"Steckler test {num}: door {dw} x {dh} m, {q} kW, burner {loc.lower()}{' raised' if raised else ''}")
    x0, x1, y0, y1, z1 = -0.6, L + 0.6, -1.2, L + 0.6, 3.0         # [A] compartment plus the space around it
    api.meshes.add_mesh(ijk=(round((x1 - x0) / DX), round((y1 - y0) / DX), round(z1 / DX)), xb=(x0, x1, y0, y1, 0, z1), id="mesh")
    api.set_timing(t_end=T_END)
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    # materials [G thicknesses; properties are [A]]
    api.add_entity(Material(name="CERAMIC BOARD", density=250.0, conductivity=0.06, specific_heat=1.0, emissivity=0.9))
    api.add_entity(Material(name="ALUMINUM", density=2700.0, conductivity=200.0, specific_heat=0.9, emissivity=0.3))
    api.add_entity(Material(name="CALCIUM SILICATE", density=720.0, conductivity=0.13, specific_heat=1.0, emissivity=0.9))
    api.add_entity(Material(name="PLYWOOD", density=540.0, conductivity=0.12, specific_heat=1.2, emissivity=0.9))
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="CERAMIC BOARD", thickness=0.0127), Layer(material_id="ALUMINUM", thickness=0.00066)], backing="EXPOSED", color="WHITE"))
    api.add_entity(Surface(name="FLOOR", layers=[Layer(material_id="CALCIUM SILICATE", thickness=0.019), Layer(material_id="PLYWOOD", thickness=0.0127)], backing="EXPOSED", color="BEIGE"))
    api.add_entity(Reaction(name="METHANE", fuel="METHANE"))
    hrrpua = q / (math.pi * R_BURNER ** 2)
    api.add_entity(Surface(name="BURNER", heat_release_rate=hrrpua, color="RED"))
    for nm, xb, s in (("FLOOR", (0, L, 0, L, 0, 0), "FLOOR"), ("CEILING", (0, L, 0, L, H, H), "WALL"), ("FRONT", (0, L, 0, 0, 0, H), "WALL"), ("BACK", (0, L, L, L, 0, H), "WALL"),
                      ("LEFT", (0, 0, 0, L, 0, H), "WALL"), ("RIGHT", (L, L, 0, L, 0, H), "WALL")):
        api.add_entity(Obstruction(name=nm, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=[s] * 3))
    e = 0.01
    api.add_entity(Hole(name="DOOR", x_min=DOOR_X - dw / 2, x_max=DOOR_X + dw / 2, y_min=-e, y_max=e, z_min=0.0, z_max=dh))              # [A] sill at the floor
    bx, by = POS[loc]
    zb = RAISED if raised else 0.0
    if raised:                                                                                                                     # raised burner stands on a block [A]
        api.add_entity(Obstruction(name="STAND", x_min=bx - 0.15, x_max=bx + 0.15, y_min=by - 0.15, y_max=by + 0.15, z_min=0.0, z_max=zb, surface_ids=["WALL"] * 3))
    api.add_entity(Vent(name="BURNER", surface_id="BURNER", xyz=(bx, by, zb), radius=R_BURNER, x_min=bx - R_BURNER, x_max=bx + R_BURNER, y_min=by - R_BURNER, y_max=by + R_BURNER, z_min=zb, z_max=zb))
    # profiles [A positions: the guide only says doorway and one in-room profile]
    for i in range(10):
        z = 0.1 + 0.2 * i
        if z < H:
            api.add_entity(Device(name=f"DOOR_TC_{i + 1}", quantity="THERMOCOUPLE", xyz=(DOOR_X, 0.0, z)))
            api.add_entity(Device(name=f"DOOR_U_{i + 1}", quantity="V-VELOCITY", xyz=(DOOR_X, 0.0, z)))
            api.add_entity(Device(name=f"ROOM_TC_{i + 1}", quantity="THERMOCOUPLE", xyz=(L - 0.3, L - 0.3, z)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    print(len(ROWS), "tests")
    for r in ROWS:
        build(r, out)
