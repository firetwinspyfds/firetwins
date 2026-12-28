"""Vettori flat ceiling experiments (FDS Validation Guide 3.104) built with the FireTwins API from the guide text, its HRR table and its drawing (read as an image).

Tags: [G] given in the guide, [F] read from the drawing, [D] derived, [A] assumed.
INDEPENDENCE: nothing of the reference inputs was seen except the 18 file names (Vettori_{OBSTRUCTED,SMOOTH}_{CORNER,WALL,OPEN}_{SLOW,MED,FAST}) in a directory listing.

Guide: obstructed ceiling = parallel beams 0.038 m x 0.24 m, 0.41 m on centre; smooth ceiling = beams covered by gypsum board [G]; three growth rates (HRR table) [G];
three burner places (corner, wall, away from a wall) [G]; room 9.2 x 5.6 x 2.6 m, joists run along the short side [F]; burner footprints from the plan [F/A].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction
from pyfds.domain.model.physics import Ramp


def VentXB(name, surface_id, xb):
    """A vent from an XB tuple (Vent has x_min..z_max fields, not xb)."""
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])

T = list(range(0, 380, 10))
SLOW = [0, 9, 16, 23, 30, 35, 42, 52, 62, 68, 78, 85, 94, 100, 109, 115, 125, 137, 148, 163, 179, 195, 213, 231, 250, 269, 290, 311, 333, 354, 378, 402, 427, 453, 479, 506, 534, 562]  # [G]
MED = [0, 20, 34, 51, 67, 83, 104, 125, 143, 162, 174, 192, 239, 279, 325, 373, 424, 479, 537, 599, 663]                                                                         # [G] to 200 s
FAST = [0, 75, 127, 173, 196, 271, 379, 515, 673, 852, 1053]                                                                                                                      # [G] to 100 s
GROWTH = {"SLOW": SLOW, "MED": MED, "FAST": FAST}
L, W, H = 9.2, 5.6, 2.6      # [F]
DX = 0.1                     # [A]
BEAM_W, BEAM_D, PITCH = 0.038, 0.24, 0.41     # [G]
B = 0.7                      # [A] burner is 0.7 m square (the drawing shows 0.7 m across)
BURNER = {"CORNER": (0.0, 0.0), "WALL": (4.6, 0.0), "OPEN": (4.6, 1.3)}   # [F/A] lower-left corners; the 'open' burner ends at y = 2.0


def build(ceiling, place, growth, out_dir):
    chid = f"Vettori_{ceiling}_{place}_{growth}"
    q = GROWTH[growth]
    t_end = float((len(q) - 1) * 10) + 30.0                       # [A] 30 s past the last table row
    api = FdsApi(); api.new(chid=chid, title=f"Vettori flat ceiling: {ceiling.lower()}, {place.lower()} burner, {growth.lower()} fire")
    api.meshes.add_mesh(ijk=(round(L / DX), round(W / DX), round(H / DX)), xb=(0, L, 0, W, 0, H), id="mesh")
    api.set_timing(t_end=t_end)
    api.add_entity(VentXB(name="DOOR", surface_id="OPEN", xb=(L, L, 0.0, 1.0, 0.0, 2.0)))       # [A] opening in the end wall so the room is not sealed
    api.add_entity(Material(name="GYPSUM", density=800.0, conductivity=0.16, specific_heat=1.1, emissivity=0.9))     # [A]
    api.add_entity(Material(name="WOOD", density=500.0, conductivity=0.13, specific_heat=2.5, emissivity=0.9))       # [A] joists
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="GYPSUM", thickness=0.0127)], backing="EXPOSED", color="WHITE"))   # [A]
    api.add_entity(Surface(name="JOIST", layers=[Layer(material_id="WOOD", thickness=0.019)], backing="EXPOSED", color="BEIGE"))
    api.add_entity(Reaction(name="METHANE", fuel="METHANE"))       # [G] methane burner
    area = B * B
    api.add_entity(Ramp(name="HRR", times=[float(t) for t in T[:len(q)]] + [t_end], values=[v / area / 1000.0 for v in q] + [q[-1] / area / 1000.0]))
    api.add_entity(Surface(name="BURNER", heat_release_rate=1000.0, ramp_q="HRR", color="RED"))
    x0, y0 = BURNER[place]
    api.add_entity(Obstruction(name="BURNER", x_min=x0, x_max=x0 + B, y_min=y0, y_max=y0 + B, z_min=0.0, z_max=0.1, surface_ids=["BURNER", "WALL", "WALL"]))   # [A] 0.1 m tall
    zc = H - BEAM_D
    if ceiling == "SMOOTH":                                        # beams covered by gypsum board [G]
        api.add_entity(Obstruction(name="CEILING", x_min=0, x_max=L, y_min=0, y_max=W, z_min=zc, z_max=H, surface_ids=["WALL"] * 3))
    else:                                                          # [G] beams 0.038 x 0.24 at 0.41 on centre, along the short side [F]
        n = int(L / PITCH)
        api.add_entity(Obstruction(name="CEILING", x_min=0, x_max=L, y_min=0, y_max=W, z_min=H - 0.0127, z_max=H, surface_ids=["WALL"] * 3))
        for i in range(n):
            xc = PITCH / 2 + i * PITCH
            api.add_entity(Obstruction(name=f"JOIST_{i + 1}", x_min=xc - BEAM_W / 2, x_max=xc + BEAM_W / 2, y_min=0, y_max=W, z_min=zc, z_max=H - 0.0127, surface_ids=["JOIST"] * 3))
    xs = x0 + B / 2
    for i, d in enumerate((0.5, 1.5, 2.5)):                        # [A] ceiling-jet thermocouples at radial distances along x from the burner centre
        api.add_entity(Device(name=f"TC_CEILING_{i + 1}", quantity="THERMOCOUPLE", xyz=(min(xs + d, L - 0.1), y0 + B / 2, zc - 0.075)))
    for i in range(6):
        api.add_entity(Device(name=f"TC_PLUME_{i + 1}", quantity="THERMOCOUPLE", xyz=(xs, y0 + B / 2, 0.4 + 0.3 * i)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for c in ("OBSTRUCTED", "SMOOTH"):
        for p in ("CORNER", "WALL", "OPEN"):
            for g in ("SLOW", "MED", "FAST"):
                build(c, p, g, out)
