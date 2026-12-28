"""Restivo compartment air flow experiment (FDS Validation Guide 3.77) built with the FireTwins API from the guide text and its drawing.

Tags: [G] given in the guide text, [F] read from the drawing, [D] derived, [A] assumed.
INDEPENDENCE: NOT independent. The reference input file was printed to the screen by mistake before this generator was written (the whole file was seen).
The generator was still written from the guide only and uses none of the reference's grid transformation, output devices or run time, but the comparison cannot count as a blind test.

Guide: room 9 m x 3 m x 3 m [G]; 16.8 cm vertical slot along the ceiling across the width, inflow 0.455 m/s [G]; passive exhaust near the floor on the opposite wall [G];
velocity measured in two vertical arrays 3 m and 6 m from the inlet on the centreline, and two horizontal arrays 8.4 cm above the floor and below the ceiling [G] (length of the horizontal arrays: the room).
Drawing: exhaust opening is 0.48 m high, full width, at the floor of the far end wall [F].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Vent, Device, Slice


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


def build(out_dir):
    L, W, H = 9.0, 3.0, 3.0          # [G]
    SLOT, EXH = 0.168, 0.48          # [G] slot height, [F] exhaust height
    api = FdsApi(); api.new(chid="Restivo", title="Restivo compartment air flow experiment")
    api.meshes.add_mesh(ijk=(90, 30, 30), xb=(0, L, 0, W, 0, H), id="mesh")     # [A] 0.1 m cells
    api.set_timing(t_end=300.0)                                                  # [A] long enough to reach steady flow
    api.add_entity(Surface(name="INLET", vel=-0.455, color="BROWN"))             # [G] 0.455 m/s
    api.add_entity(VentXB(name="INLET", surface_id="INLET", xb=(0.0, 0.0, 0.0, W, H - SLOT, H)))   # [G] slot along the ceiling, across the width, in the end wall [F]
    api.add_entity(VentXB(name="EXHAUST", surface_id="OPEN", xb=(L, L, 0.0, W, 0.0, EXH)))         # [G] passive exhaust, [F] size
    api.add_entity(Slice(name="VEL", quantity="VELOCITY", plane="Y", position=W / 2, vector=True))
    for x in (3.0, 6.0):                                                         # [G] vertical arrays on the centreline
        api.add_entity(Device(name=f"U_VERT_{int(x)}M", quantity="U-VELOCITY", xb=(x, x, W / 2, W / 2, 0.0, H), points=60))
    for nm, z in (("U_BOTTOM", 0.084), ("U_TOP", H - 0.084)):                    # [G] horizontal arrays 8.4 cm from floor and ceiling
        api.add_entity(Device(name=nm, quantity="U-VELOCITY", xb=(0.0, L, W / 2, W / 2, z, z), points=90))
    p = os.path.join(out_dir, "Restivo.fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True); print(build(out))
