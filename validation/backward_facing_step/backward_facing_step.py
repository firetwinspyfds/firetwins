"""Backward facing step (FDS Validation Guide 3.5 and Sec. 8.2, Jovic and Driver experiment) built with the FireTwins API from the guide text only.

Tags: [G] given in the guide, [D] derived from guide data, [A] an assumption: the guide does not give it and the reference input was NOT consulted.

Guide: step height h = 0.0098 m; channel length 24h, width 4h; inlet height 5h, height after the step 6h (expansion ratio 1.2); the inlet is split into
three sub-inlets; Re = 5100 from the free-stream velocity 7.2 m/s and h. Inlet u(z) comes from the experiment (data not in the guide); the transverse
components are zero; turbulence is injected with the Synthetic Eddy Method in the bottom two inlets (max. eddy length 0.03 m, 100 eddies, RMS velocity
0.5 m/s for the middle and 1.0 m/s for the bottom inlet); top boundary MIRROR, spanwise PERIODIC, outlet OPEN. Virtual line devices at x = -3h, 4h, 6h and
10h (vertical, one per grid cell) and a horizontal line next to the bottom wall from 0h to 20h.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Obstruction, Vent, Device

H = 0.0098                    # [G] step height, m
U0 = 7.2                      # [G] free-stream velocity, m/s
X_UP, X_DOWN = 4 * H, 20 * H  # [A] step at x = 0; 4h of channel before it (probe at -3h needs >= 3h), 20h after it: 24h in total [G]
WIDTH = 4 * H                 # [G]
Z_TOP = 6 * H                 # [G] channel height after the step; the inlet (5h high) sits on the step: z = h .. 6h
RESOLUTIONS = (5, 10, 20)     # [G] h/dz of the guide's grid study (Velocity chapter)
SUB = (H, 2 * H, 3 * H, 6 * H)  # [A] sub-inlet boundaries in z: bottom h..2h, middle 2h..3h, top 3h..6h ("split into three": the guide gives no heights)
T_END = 0.5                   # [A] s, about 15 flow-through times (24h / 7.2 m/s = 0.033 s)
DT_DEVC = 0.001               # [A]


def build(chid, out_dir, t_end=T_END, res=10):
    NX, NY, NZ = 24 * res, 4 * res, 6 * res      # [D] cubic cells of h/res (one block: periodic boundaries need a single mesh)
    DX = H / res
    api = FdsApi(); api.new(chid=chid, title="Backward facing step, Jovic and Driver, Re=5100")
    P = api.project
    api.meshes.add_mesh(ijk=(NX, NY, NZ), xb=(-X_UP, X_DOWN, -WIDTH / 2, WIDTH / 2, 0.0, Z_TOP), id="channel")
    api.set_timing(t_end=t_end)
    P.dump.dt_devc = DT_DEVC; P.dump.smoke3d = False
    # ---- step: solid block under the inlet section [G geometry]
    api.add_entity(Obstruction(name="STEP", x_min=-X_UP, x_max=0.0, y_min=-WIDTH / 2, y_max=WIDTH / 2, z_min=0.0, z_max=H, surface_ids=["INERT"] * 3))
    # ---- inlet: the profile u(z) is from the experiment [G] but its data is not in the guide, so a uniform 7.2 m/s is used [A]; v = w = 0 [G]
    api.add_entity(Surface(name="INLET", vel=-U0, color="BLUE"))
    # sub-inlet 1 (bottom) 1.0 m/s and 2 (middle) 0.5 m/s RMS [G]; the top one has no eddies [G]; 100 eddies, max length 0.03 m [G]
    inlets = (("INLET_BOTTOM", SUB[0], SUB[1], 1.0), ("INLET_MIDDLE", SUB[1], SUB[2], 0.5), ("INLET_TOP", SUB[2], SUB[3], None))
    for name, z0, z1, rms in inlets:
        kw = dict(n_eddy=100, l_eddy=0.03, vel_rms=rms) if rms else {}
        api.add_entity(Vent(name=name, x_min=-X_UP, x_max=-X_UP, y_min=-WIDTH / 2, y_max=WIDTH / 2, z_min=z0, z_max=z1, surface_id="INLET", **kw))
    api.add_entity(Vent(name="OUTLET", surface_id="OPEN", mb="XMAX"))                      # [G]
    api.add_entity(Vent(name="FLOOR", surface_id="INERT", mb="ZMIN"))                       # [A] solid floor (an unlisted mesh face would be OPEN in FDS)
    api.add_entity(Vent(name="TOP", surface_id="MIRROR", mb="ZMAX"))                       # [G]
    api.add_entity(Vent(name="SPAN_LO", surface_id="PERIODIC", mb="YMIN"))                 # [G] spanwise periodic
    api.add_entity(Vent(name="SPAN_HI", surface_id="PERIODIC", mb="YMAX"))
    # ---- virtual line devices [G]: one point per grid cell. Quantities [A]: the three velocity components (means and RMS come from post-processing)
    for q in ("U-VELOCITY", "V-VELOCITY", "W-VELOCITY"):
        for tag, x in (("m3", -3 * H), ("p4", 4 * H), ("p6", 6 * H), ("p10", 10 * H)):
            z0 = H if tag == "m3" else 0.0                     # upstream of the step the floor is at z = h
            n = round((Z_TOP - z0) / DX)
            api.add_entity(Device(name=f"{q[0]}_{tag}", quantity=q, xb=(x, x, 0.0, 0.0, z0, Z_TOP), points=n))
        api.add_entity(Device(name=f"{q[0]}_wall", quantity=q, xb=(0.0, 20 * H, 0.0, 0.0, DX / 2, DX / 2), points=round(20 * H / DX)))
    for i in range(round(20 * H / DX)):                    # [A] friction velocity on the bottom wall at every cell of 0h..20h (wall quantities need point devices on the wall)
        api.add_entity(Device(name=f"U_TAU_{i + 1:03d}", quantity="FRICTION VELOCITY", ior=3, xyz=((i + 0.5) * DX, 0.0, 0.0)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for n in RESOLUTIONS:
        print(build(f"backward_facing_step_{n}", out, res=n))
