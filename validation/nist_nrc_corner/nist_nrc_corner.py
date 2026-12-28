"""NIST/NRC corner, wall and cabinet experiments (FDS Validation Guide 3.59) built with the FireTwins API from the guide text, its cabinet test matrix and its cabinet drawings (read as images).

Tags: [G] given in the guide, [F] read from a drawing, [D] derived, [A] assumed.
INDEPENDENCE: nothing of the reference inputs was seen except the 18 file names (cabinet_01..12, corner_{200,300,400}_kW, wall_{200,300,400}_kW) in a directory listing.
The kW numbers in the corner and wall file names are taken as the fire size of that file [A]; the guide does not list them.

Guide: compartment 11 x 7 x 3.8 m, 1.8 x 2.4 m door centred on the east wall [G]; burners 0.305 m square, 15 cm deep [G]; quad burner 0.6 m square with its surface 0.54 m above the floor,
in the south-west corner or centred on the south wall [G]; two sets of cabinet tests with the matrix of cabinet, doors, vents and fire-size sequence, positions of cabinets and burners [G];
cabinet drawings: 12 gauge (2.8 mm) steel, outer sizes, slots, door opening and top holes [F]; thermocouple trees 2.75 m from each short wall and 3.5 m from the south wall, first 2 cm below the ceiling,
then every 30 cm [G].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Hole, Device, Reaction
from pyfds.domain.model.physics import Ramp


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


LX, LY, LZ = 11.0, 7.0, 3.8
DX = 0.1
T = 0.1                       # [A] wall thickness
BURNER_SIDE = 0.305           # [G]
MIN = 60.0
# [G] cabinet matrix: test -> (cabinet, door open, top vents open, side vents: set of faces open or 'grill', HRR steps kW, minutes each)
STEP = {"large_closed": [(50, 30), (100, 15), (200, 15), (400, 15)], "large_open": [(200, 15), (400, 15), (700, 15), (1000, 5)],
        "med_closed": [(25, 15), (50, 15), (100, 15), (200, 15)], "med_open": [(40, 15), (80, 15), (200, 15), (325, 15)]}
CAB = {1: ("L", False, False, "grill", "large_closed"), 2: ("L", False, True, "grill", "large_closed"), 3: ("L", False, False, {"front"}, "large_closed"),
       4: ("L", False, False, {"front", "back"}, "large_closed"), 5: ("L", True, False, {"front", "back"}, "large_open"), 6: ("L", True, True, {"front", "back", "left", "right"}, "large_open"),
       7: ("M", False, False, "grill", "med_closed"), 8: ("M", False, False, {"front", "back", "left", "right"}, "med_closed"), 9: ("M", True, False, {"front", "back", "left", "right"}, "med_open"),
       10: ("M", True, False, set(), "med_open"), 11: (None, None, None, None, "large_open"), 12: (None, None, None, None, "large_closed")}


def pieces(u0, u1, z0, z1, holes):
    """Rectangles that cover the face (u0..u1, z0..z1) except for the holes (list of (ua, ub, za, zb))."""
    zs = sorted({z0, z1} | {h[2] for h in holes} | {h[3] for h in holes})
    out = []
    for za, zb in zip(zs, zs[1:]):
        us = sorted({u0, u1} | {x for h in holes if h[2] < zb and h[3] > za for x in (h[0], h[1])})
        for ua, ub in zip(us, us[1:]):
            if not any(h[0] <= ua and h[1] >= ub and h[2] <= za and h[3] >= zb for h in holes):
                out.append((ua, ub, za, zb))
    return out


def base(api, chid, title, t_end):
    api.new(chid=chid, title=title)
    x0, x1, y0, y1, z1 = -T, LX + 1.0 + T, -T, LY + T, LZ + 0.1
    api.meshes.add_mesh(ijk=(round((x1 - x0) / DX), round((y1 - y0) / DX), round(z1 / DX)), xb=(x0, x1, y0, y1, 0, z1), id="mesh")
    api.set_timing(t_end=t_end)
    api.add_entity(VentXB("OPEN_E", "OPEN", (x1, x1, y0, y1, 0, z1)))
    api.add_entity(VentXB("OPEN_TOP", "OPEN", (x0, x1, y0, y1, z1, z1)))
    api.add_entity(Material(name="WALL MATERIAL", density=900.0, conductivity=0.2, specific_heat=1.0, emissivity=0.9))   # [A] not in the guide
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="WALL MATERIAL", thickness=T)], backing="EXPOSED", color="GRAY"))
    api.add_entity(Material(name="STEEL", density=7850.0, conductivity=45.8, specific_heat=0.46, emissivity=0.8))         # [A]
    api.add_entity(Surface(name="STEEL PLATE", layers=[Layer(material_id="STEEL", thickness=0.0028)], backing="EXPOSED", color="SILVER"))   # [G] 12 gauge
    api.add_entity(Reaction(name="METHANE", fuel="METHANE"))                                                                  # natural gas [G]
    # compartment shell, door centred on the east wall [G]
    for nm, xb in (("FLOOR", (0, LX, 0, LY, -T, 0)), ("CEIL", (-T, LX + T, -T, LY + T, LZ, LZ + T)), ("S", (-T, LX + T, -T, 0, 0, LZ)), ("N", (-T, LX + T, LY, LY + T, 0, LZ)),
                   ("W", (-T, 0, 0, LY, 0, LZ)), ("E", (LX, LX + T, 0, LY, 0, LZ))):
        api.add_entity(Obstruction(name=nm, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["WALL"] * 3))
    api.add_entity(Hole(name="DOOR", x_min=LX - 0.05, x_max=LX + T + 0.05, y_min=LY / 2 - 0.9, y_max=LY / 2 + 0.9, z_min=0.0, z_max=2.4))     # [G]
    for tag, tx in (("W", 2.75), ("E", LX - 2.75)):                                                                          # [G] trees
        for k in range(13):
            z = LZ - 0.02 - 0.30 * k
            api.add_entity(Device(name=f"TC-{tag}T-{k + 1:02d}", quantity="THERMOCOUPLE", xyz=(tx, 3.5, z)))


def fire_ramp(api, steps, name="HRR"):
    """HRR ramp (relative to the final step) from the list of (kW, minutes)."""
    t, times, vals = 0.0, [0.0], [steps[0][0]]
    for i, (kw, mins) in enumerate(steps):
        t += mins * MIN
        times += [t - 1.0 if i < len(steps) - 1 else t]; vals += [kw]
        if i < len(steps) - 1:
            times += [t]; vals += [steps[i + 1][0]]
    api.add_entity(Ramp(name=name, times=times, values=[v / 1000.0 for v in vals]))
    return t


def build_cabinet(n, out_dir):
    cab, door_open, top_open, side, seq = CAB[n]
    steps = STEP[seq]
    chid = f"cabinet_{n:02d}"
    t_end = sum(m for _, m in steps) * MIN
    api = FdsApi(); base(api, chid, f"NIST/NRC cabinet test {n}", t_end)
    fire_ramp(api, steps)
    api.add_entity(Surface(name="BURNER", heat_release_rate=1000.0, ramp_q="HRR", color="RED"))     # kW/m2 base value scaled below
    fx = LX - 5.8                                                                                     # [G] front 5.8 m from the east wall
    if cab:
        size, dw, nburn, y_left = (0.92, 0.72, 2, 1.8) if cab == "L" else (0.62, 0.41, 1, 2.0)         # [F] outer width, door width [G] left side from the south wall
        x0, x1, y0, y1 = fx - size, fx, y_left, y_left + size
        slot = lambda w: (w, 0.10, 0.20, 1.93, 2.03)
        yc, xc = (y0 + y1) / 2, (x0 + x1) / 2
        # faces: (name, fixed axis, fixed value, u-range, centre)
        faces = {"front": ("x", x1, y0, y1, yc), "back": ("x", x0, y0, y1, yc), "left": ("y", y0, x0, x1, xc), "right": ("y", y1, x0, x1, xc)}
        for fname, (axis, val, u0, u1, uc) in faces.items():
            holes = []
            if fname == "front":
                holes.append((uc - dw / 2, uc + dw / 2, 0.10, 0.20))                    # [F] lower slot
                if door_open:
                    holes.append((uc - dw / 2, uc + dw / 2, 0.30, 1.83))                # [F] door
            if side == "grill" or (isinstance(side, set) and fname in side):
                holes.append((uc - dw / 2, uc + dw / 2, 1.93, 2.03))                    # [F] upper slot (a grill is treated as an open slot [A])
            for ua, ub, za, zb in pieces(u0, u1, 0.0, 2.14, holes):
                xb = (val, val, ua, ub, za, zb) if axis == "x" else (ua, ub, val, val, za, zb)
                api.add_entity(Obstruction(name=f"CAB_{fname}", x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["STEEL PLATE"] * 3))
        th = []
        if cab == "L" and top_open:
            th = [(xc - 0.25 + 0.2 * i - 0.05 + 0.05, xc - 0.25 + 0.2 * i + 0.05 + 0.05, yc - 0.25 + 0.2 * j - 0.05 + 0.05, yc - 0.25 + 0.2 * j + 0.05 + 0.05) for i in range(3) for j in range(3)]   # [F] 9 holes 10 cm, 10 cm apart
        top = [(a, b, c, d) for (a, b, c, d) in th]
        zt = 2.14
        for (ua, ub, va, vb) in pieces(x0, x1, y0, y1, [(a, b, c, d) for (a, b, c, d) in top]):
            api.add_entity(Obstruction(name="CAB_top", x_min=ua, x_max=ub, y_min=va, y_max=vb, z_min=zt, z_max=zt, surface_ids=["STEEL PLATE"] * 3))
        # burners 0.305 m, top at 0.5 m above the cabinet floor, side by side facing the front [G]
        offs = [-0.2, 0.2] if nburn == 2 else [0.0]
        for i, o in enumerate(offs):
            api.add_entity(Obstruction(name=f"BURNER_{i + 1}", x_min=xc - BURNER_SIDE / 2, x_max=xc + BURNER_SIDE / 2, y_min=yc + o - BURNER_SIDE / 2, y_max=yc + o + BURNER_SIDE / 2, z_min=0.35, z_max=0.5, surface_ids=["WALL", "WALL", "BURNER"]))
        area = nburn * BURNER_SIDE ** 2
        for i in range(6):                                                                                             # [G] sheathed thermocouples inside, 15 cm from the left side
            api.add_entity(Device(name=f"STC-{i + 1}", quantity="THERMOCOUPLE", xyz=(xc, y0 + 0.15, 2.14 - (0.06 if i == 0 else 0.30 * i))))
    else:                                                                                                              # tests 11, 12: two burners 0.9 m apart, 2.0 m from the south wall
        area = 2 * BURNER_SIDE ** 2
        for i, o in enumerate((-0.45, 0.45)):
            api.add_entity(Obstruction(name=f"BURNER_{i + 1}", x_min=fx - BURNER_SIDE, x_max=fx, y_min=2.0 + 0.45 + o - BURNER_SIDE / 2, y_max=2.0 + 0.45 + o + BURNER_SIDE / 2, z_min=0.35, z_max=0.5, surface_ids=["WALL", "WALL", "BURNER"]))
    # the BURNER surface is HRRPUA in kW/m2 for a 1 kW ramp value: scale so that ramp value (kW/1000) x 1000 = total kW per burner area
    _scale(api, area)
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


def _scale(api, area):
    s = api.surfaces.get("BURNER")
    s.heat_release_rate = 1000.0 / area            # RAMP_Q is the total kW divided by 1000: HRRPUA x ramp = kW / m2 of the burner


def build_wall_corner(kind, kw, out_dir):
    chid = f"{kind}_{kw}_kW"
    api = FdsApi(); base(api, chid, f"NIST/NRC {kind} fire, {kw} kW", 1800.0)                 # [A] first 30 min, burner in the corner / against the wall [G]
    api.add_entity(Surface(name="BURNER", heat_release_rate=kw / 0.36, color="RED"))                                                    # quad burner 0.6 x 0.6 m [G]
    x0 = 0.0 if kind == "corner" else LX / 2 - 0.3
    api.add_entity(Obstruction(name="BURNER", x_min=x0, x_max=x0 + 0.6, y_min=0.0, y_max=0.6, z_min=0.0, z_max=0.54, surface_ids=["WALL", "WALL", "BURNER"]))   # [G] surface 0.54 m above the floor
    cx, cy = (0.02, 0.02) if kind == "corner" else (x0 + 0.3, 0.02)
    for k in range(11):                                                                                                               # [G] corner / wall thermocouples
        api.add_entity(Device(name=f"TC-{'C' if kind == 'corner' else 'W'}-{k + 1:02d}", quantity="THERMOCOUPLE", xyz=(cx, cy, LZ - 0.02 - 0.30 * k)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for n in CAB:
        build_cabinet(n, out)
    for kind in ("corner", "wall"):
        for kw in (200, 300, 400):
            build_wall_corner(kind, kw, out)
