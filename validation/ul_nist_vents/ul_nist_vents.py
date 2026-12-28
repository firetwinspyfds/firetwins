"""UL/NIST ceiling vent experiments (FDS Validation Guide 3.92) built with the FireTwins API from the guide text, its summary table and its drawing (read as an image).

Tags: [G] given in the guide, [F] read from the drawing, [D] derived, [A] an assumption.
INDEPENDENCE: nothing of the reference inputs was seen except the 4 file names (UL_NIST_Vents_Test_1 ... 4) in a directory listing.

Guide: compartment 6.1 m x 4.3 m x 2.4 m with a single door [G]; two 1.2 m square ceiling vents (drawing: 1.3 m, with a 0.55 m high curb) [F]; natural gas burner of 500 kW to 2 MW [G];
four fires, 31 intervals with end time, HRR and number of open vents in the table [G]; door 0.9 m wide, 2.1 m high, 0.9 m from the corner [F]; burner 0.76 m square, 0.39 m high [F].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Hole, Device, Control, Reaction
from pyfds.domain.model.physics import Ramp

# [G] fire -> list of (end time s, HRR kW, number of open vents)
FIRES = {
    1: [(1215, 430, 0), (1840, 430, 1), (2168, 430, 2), (2474, 430, 0), (2955, 1011, 0), (3170, 1011, 1), (3604, 1011, 2), (3840, 1011, 0), (4153, 2188, 0), (4284, 2188, 1)],
    2: [(565, 2144, 0), (833, 2144, 1), (931, 2144, 2)],
    3: [(453, 476, 0), (816, 476, 1), (1153, 476, 2), (1640, 1002, 0), (1936, 1002, 1), (2233, 1002, 2)],
    4: [(519, 1011, 0), (967, 1011, 1), (1325, 1011, 2), (1559, 470, 2), (1653, 470, 1), (2013, 470, 0), (2411, 470, 1), (2910, 470, 2), (3399, 2188, 2), (3586, 2188, 0),
        (3803, 2188, 1), (4035, 2188, 2)],
}
L, W, H = 6.1, 4.3, 2.4                         # [G]
DX = 0.1                                        # [A]
VENT = 1.3                                      # [F] drawing (the text says 1.2 m)
CURB = 0.55                                     # [F]
VENT_X0, VENT_Y0 = 1.7, 1.5                     # [F] 1.7 m from the left end, 1.5 m from the long wall; vents side by side along x [A]
DOOR_W, DOOR_H, DOOR_Y0 = 0.9, 2.1, 0.9        # [F]
BURNER = 0.76                                   # [F]
BURNER_H = 0.39                                 # [F]
RAMP_S = 10.0                                   # [A] seconds to change the fire size between intervals


def windows(sched, k):
    """[start, end] times in which at least k vents are open."""
    out, t0, start = [], 0.0, None
    for end, _, n in sched:
        if n >= k and start is None:
            start = t0
        if n < k and start is not None:
            out.append((start, t0)); start = None
        t0 = float(end)
    if start is not None:
        out.append((start, t0 + 60.0))
    return out


def build(fire, out_dir):
    sched = FIRES[fire]
    chid = f"UL_NIST_Vents_Test_{fire}"
    api = FdsApi(); api.new(chid=chid, title=f"UL/NIST vent experiment, fire {fire}")
    api.meshes.add_mesh(ijk=(round(7.8 / DX), round(5.3 / DX), 36), xb=(-0.3, 7.5, -0.5, 4.8, 0, 3.6), id="mesh")
    t_end = float(sched[-1][0])
    api.set_timing(t_end=t_end)
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    api.add_entity(Material(name="WALL MATERIAL", density=1500.0, conductivity=0.6, specific_heat=1.0, emissivity=0.9))        # [A] not in the guide
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="WALL MATERIAL", thickness=0.1)], backing="EXPOSED", color="GRAY"))
    api.add_entity(Reaction(name="METHANE", fuel="METHANE"))                                                                   # natural gas [G] as methane [A]
    # fire size history: constant in each interval, changed over RAMP_S seconds [A]
    times, vals, t0 = [0.0], [sched[0][1] / (BURNER * BURNER) / 1.0], 0.0
    ref = 1000.0                                                                                                              # kW/m2 reference of the ramp
    area = BURNER * BURNER
    times, vals = [0.0], [sched[0][1] / area / ref]
    for (end, q, _), nxt in zip(sched, sched[1:] + [None]):
        if nxt is not None and nxt[1] != q:
            times += [float(end) - RAMP_S / 2, float(end) + RAMP_S / 2]; vals += [q / area / ref, nxt[1] / area / ref]
    times.append(t_end); vals.append(vals[-1])
    api.add_entity(Ramp(name="HRR", times=times, values=vals))
    api.add_entity(Surface(name="BURNER", heat_release_rate=ref, ramp_q="HRR", color="RED"))
    for nm, xb in (("FLOOR", (0, L, 0, W, 0, 0)), ("FRONT", (0, L, 0, 0, 0, H)), ("BACK", (0, L, W, W, 0, H)), ("LEFT", (0, 0, 0, W, 0, H)), ("RIGHT", (L, L, 0, W, 0, H)),
                   ("CEILING", (0, L, 0, W, H, H))):
        api.add_entity(Obstruction(name=nm, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["WALL"] * 3))
    e = 0.01
    api.add_entity(Hole(name="DOOR", x_min=L - e, x_max=L + e, y_min=DOOR_Y0, y_max=DOOR_Y0 + DOOR_W, z_min=0.0, z_max=DOOR_H))                      # [F]
    # burner on the floor at the left end [A position]
    api.add_entity(Obstruction(name="BURNER_BLOCK", x_min=0.0, x_max=BURNER, y_min=0.76, y_max=0.76 + BURNER, z_min=0.0, z_max=BURNER_H, surface_ids=["BURNER", "WALL", "WALL"]))
    # ceiling vents with curbs; the openings are timed [G table]
    for k in (1, 2):
        x0 = VENT_X0 + (k - 1) * VENT
        for side, xb in (("S", (x0, x0 + VENT, VENT_Y0, VENT_Y0, H, H + CURB)), ("N", (x0, x0 + VENT, VENT_Y0 + VENT, VENT_Y0 + VENT, H, H + CURB))):
            api.add_entity(Obstruction(name=f"CURB{k}{side}", x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["WALL"] * 3))
        for side, xb in (("W", (x0, x0, VENT_Y0, VENT_Y0 + VENT, H, H + CURB)), ("E", (x0 + VENT, x0 + VENT, VENT_Y0, VENT_Y0 + VENT, H, H + CURB))):
            if not (k == 1 and side == "E") and not (k == 2 and side == "W"):           # the two curbs share one dividing wall, built once with vent 1
                api.add_entity(Obstruction(name=f"CURB{k}{side}", x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["WALL"] * 3))
        api.add_entity(Obstruction(name=f"CURB_DIV", x_min=VENT_X0 + VENT, x_max=VENT_X0 + VENT, y_min=VENT_Y0, y_max=VENT_Y0 + VENT, z_min=H, z_max=H + CURB, surface_ids=["WALL"] * 3)) if k == 1 else None
        for j, (a, b) in enumerate(windows(sched, k)):
            api.add_entity(Device(name=f"AFTER_{k}_{j}", quantity="TIME", xyz=(x0 + VENT / 2, VENT_Y0 + VENT / 2, H), setpoint=a, latch=False))
            api.add_entity(Device(name=f"BEFORE_{k}_{j}", quantity="TIME", xyz=(x0 + VENT / 2, VENT_Y0 + VENT / 2, H), setpoint=b, latch=False, trip_direction=-1))
            api.add_entity(Control(name=f"OPEN_{k}_{j}", function_type="ALL", input_ids=[f"AFTER_{k}_{j}", f"BEFORE_{k}_{j}"], latch=False))
        wins = windows(sched, k)
        if wins:                                                                                    # one hole per vent: FDS does not allow overlapping holes with controls
            api.add_entity(Control(name=f"OPEN_{k}", function_type="ANY", input_ids=[f"OPEN_{k}_{j}" for j in range(len(wins))], latch=False))
            api.add_entity(Hole(name=f"VENT_{k}", x_min=x0, x_max=x0 + VENT, y_min=VENT_Y0, y_max=VENT_Y0 + VENT, z_min=H - e, z_max=H + e, ctrl_id=f"OPEN_{k}"))
    for a, (tx, ty) in enumerate(((1.5, W / 2), (4.5, W / 2))):                          # [A] two vertical thermocouple arrays
        for i in range(8):
            api.add_entity(Device(name=f"TC_{a + 1}_{i + 1}", quantity="THERMOCOUPLE", xyz=(tx, ty, 0.3 * (i + 1))))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for f in FIRES:
        build(f, out)
