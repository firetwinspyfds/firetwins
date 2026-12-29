"""UL/NFPRF heptane spray burner experiments (FDS Validation Guide 3.93, series I and II) built with the FireTwins API from the guide text and its plan drawings (read from the LaTeX picture code).

Tags: [G] given in the guide, [F] read from the plan drawing, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only file names were seen, in a directory listing (UL_NFPRF_1_01..22, 2_01..12, P-1..P-5); the contents were opened after generation.

Guide [G]: 37 m (120 ft) square test cell under an adjustable ceiling 30.5 m (100 ft) square at 7.6 m; ceiling tiles 1.6 cm thick: specific heat 753, conductivity 0.0611, density 313; draft curtains of 1.2 mm sheet metal, 1.8 m deep;
central ELO-231 sprinklers, 74 C (or 100 C), RTI 148, C factor 0.7, thermal element 11 cm below the ceiling, 10 ft grid; fire vents 4 ft by 8 ft; 1 m by 1 m heptane burner 0.6 m above the floor;
t-squared fire growth to the heat release rate and time in the tables, then held; convective fraction 0.65; thermocouples 7, 22, 36, 50, 64, 78, 92, 106, 120 in below the ceiling above each burner position.
Plan [F]: burner centres (feet from the corner of the cell) A (80.1, 59.8), B (80.1, 69.8), C (90.1, 59.8), D (60.1, 39.8) in series I and D (70, 51), A (50, 71), B (50, 81), C (60, 61), E (40, 56), F (40, 86) in series II;
vent at (78.1, 55.8) in series I and 5 vents in series II; curtain rectangles; sprinklers 7 by 7 at x = 35.1 to 95.1 and y = 14.8 to 74.8 ft.
Not in the guide [A]: cell size, run time, sprinkler spray (no flow data for particles), the vent links and the opening delays, curtain depth positions, wall materials, heptane soot yield, series II sprinkler positions (taken as in series I).
Plastic commodity tests P-1 to P-5 are not built: the guide gives no pyrolysis data for the commodity.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction
from pyfds.domain.model.devices import Prop
from pyfds.domain.model.physics import Ramp

FT = 0.3048
IN = 0.0254
# series I: burner, vent operation (None closed, ('M', s) manual, ('L', C) link), curtains, HRR MW @ s
S1 = {1: ("B", None, 1, 4.4, 50), 2: ("B", ("M", 40), 1, 4.4, 50), 3: ("B", ("M", 90), 1, 4.4, 50), 4: ("C", None, 1, 4.4, 50), 5: ("C", ("M", 40), 1, 4.4, 50),
      6: ("C", ("M", 90), 1, 4.4, 50), 7: ("C", ("L", 74), 1, 4.4, 50), 8: ("B", ("L", 74), 1, 4.4, 50), 9: ("D", ("L", 74), 1, 4.4, 50), 10: ("D", ("M", 40), 1, 4.4, 50),
      11: ("D", ("L", 74), 1, 4.4, 50), 12: ("A", None, 1, 4.4, 50), 13: ("A", ("L", 74), 1, 6.0, 60), 14: ("A", ("M", 40), 1, 5.8, 60), 15: ("A", ("M", 90), 1, 5.8, 60),
      16: ("A", ("L", 74), 1, 5.0, 110), 17: ("B", ("L", 100), 0, 4.6, 50), 18: ("C", ("L", 100), 0, 3.7, 50), 19: ("A", ("L", 100), 0, 4.6, 50), 20: ("A", ("L", 74), 0, 4.2, 50),
      21: ("C", ("L", 74), 0, 4.6, 50), 22: ("D", ("L", 100), 0, 4.6, 50)}
POS1 = {"A": (80.08, 59.83), "B": (80.08, 69.83), "C": (90.08, 59.83), "D": (60.08, 39.83)}
VENTS1 = [(78.08, 55.83)]
CURT1 = (30.9, 12.83, 98.0, 84.0)
S2 = {1: ("D", ("L", 74)), 2: ("D", ("O", 0)), 3: ("A", ("L", 74)), 4: ("B", ("L", 74)), 5: ("D", ("L", 74)), 6: ("D", ("O", 0)), 7: ("A", None), 8: ("B", ("L", 74)), 9: ("E", ("L", 74)),
      10: ("F", ("L", 74)), 11: ("C", ("L", 74)), 12: ("C", ("O", 0))}
POS2 = {"D": (70.0, 51.0), "A": (50.0, 71.0), "B": (50.0, 81.0), "C": (60.0, 61.0), "E": (40.0, 56.0), "F": (40.0, 86.0)}
VENTS2 = [(48.0, 16.0), (48.0, 67.0), (28.0, 67.0), (98.0, 67.0), (98.0, 16.0)]
CURT2 = (40.0, 10.5, 109.5, 86.0)
CELL = 120 * FT
H = 25 * FT      # 7.62 m, the ceiling height of 7.6 m rounded to whole cells [D]
CEIL = 0.016
LEVELS = [7, 22, 36, 50, 64, 78, 92, 106, 120]


def build(series, n, out_dir):
    if series == 1:
        pos, vop, curt, q, tq = S1[n]; P = POS1[pos]; vents = VENTS1; cx = CURT1
        curtains = bool(curt)
    else:
        pos, vop = S2[n]; q, tq = 10.0, 75; P = POS2[pos]; vents = VENTS2; cx = CURT2; curtains = True
    chid = f"UL_NFPRF_{series}_{n:02d}"
    api = FdsApi(); api.new(chid=chid, title=f"UL/NFPRF heptane spray burner, series {'I' * series}, test {n}")
    N = 120
    api.meshes.add_mesh(ijk=(N, N, 25), xb=(0, CELL, 0, CELL, 0, H), id="mesh")                                  # [A] 1 ft cells
    api.set_timing(t_end=600.0)                                                                                  # [A]
    api.add_entity(Reaction(name="HEPTANE", c=7, h=16, radiative_fraction=0.35))                                  # [G] convective fraction 0.65
    api.add_entity(Material(name="TILE", density=313.0, conductivity=0.0611, specific_heat=0.753, emissivity=0.9))   # [G]
    api.add_entity(Material(name="SHEET", density=7850.0, conductivity=45.8, specific_heat=0.46, emissivity=0.8))    # [A]
    api.add_entity(Surface(name="TILE", layers=[Layer(material_id="TILE", thickness=CEIL)], backing="EXPOSED", color="WHITE"))    # [G]
    api.add_entity(Surface(name="CURTAIN", layers=[Layer(material_id="SHEET", thickness=0.0012)], backing="EXPOSED", color="GRAY"))  # [G]
    tp = float(tq)
    api.add_entity(Ramp(name="T2", times=[round(tp * i / 10, 3) for i in range(11)] + [tp + 1000.0], values=[round((i / 10) ** 2, 4) for i in range(11)] + [1.0]))   # [G] t-squared, then held
    api.add_entity(Surface(name="BURNER", heat_release_rate=q * 1000.0, ramp_q="T2", color="ORANGE"))            # [G] 1 m2 burner
    # closed cell: inert walls and floor; the ceiling above the tiles
    for nm, (a, b, c, d, e, f) in (("W_XMIN", (0, 0, 0, CELL, 0, H)), ("W_XMAX", (CELL, CELL, 0, CELL, 0, H)), ("W_YMIN", (0, CELL, 0, 0, 0, H)), ("W_YMAX", (0, CELL, CELL, CELL, 0, H)), ("W_FLOOR", (0, CELL, 0, CELL, 0, 0)), ("W_TOP", (0, CELL, 0, CELL, H, H))):
        api.add_entity(Vent(name=nm, surface_id="INERT", x_min=a, x_max=b, y_min=c, y_max=d, z_min=e, z_max=f))
    # ceiling tiles 10 ft in from the walls [F], with a hole at each vent [F]; the vent cover is an obstruction released by a device
    ct = H - CEIL
    c0, c1 = 10 * FT, 110 * FT
    api.add_entity(Obstruction(name="CEILING", x_min=c0, x_max=c1, y_min=c0, y_max=c1, z_min=ct, z_max=H, surface_ids=["TILE"] * 3))
    for k, (vx, vy) in enumerate(vents):
        x0, x1, y0, y1 = vx * FT, (vx + 4) * FT, vy * FT, (vy + 8) * FT
        cov = Obstruction(name=f"VENT_{k + 1}", x_min=x0, x_max=x1, y_min=y0, y_max=y1, z_min=ct, z_max=H, surface_ids=["TILE"] * 3)    # [A] cover; the vent is opened by removing it
        if vop is not None and vop[0] == "M":
            api.add_entity(Device(name=f"VENT_OPEN_{k + 1}", quantity="TIME", xyz=(0.0, 0.0, 0.0), setpoint=float(vop[1]), initial_state=True))   # [G] manual opening time; cover removed
            cov.devc_id = f"VENT_OPEN_{k + 1}"
        elif vop is not None and vop[0] == "L":
            api.add_entity(Prop(name=f"LINK_{k + 1}", quantity="LINK TEMPERATURE", rti=148.0, c_factor=0.7, activation_temperature=float(vop[1])))   # [G] link; RTI and C factor of the sprinkler assumed for the vent [A]
            api.add_entity(Device(name=f"VENT_LINK_{k + 1}", prop_id=f"LINK_{k + 1}", quantity="", xyz=(x0 + 0.6, y0 + 1.2, ct - 0.11), initial_state=True))
            cov.devc_id = f"VENT_LINK_{k + 1}"
        elif vop is not None and vop[0] == "O":
            continue                                                                                                                     # all open at start: no cover
        api.add_entity(cov)
    if curtains:
        a, b, c, d = (v * FT for v in cx)
        depth = 1.8
        for nm, xb in (("CURT_S", (a, c, b, b + 0.05, ct - depth, ct)), ("CURT_N", (a, c, d, d + 0.05, ct - depth, ct)), ("CURT_W", (a, a + 0.05, b, d, ct - depth, ct)), ("CURT_E", (c, c + 0.05, b, d, ct - depth, ct))):
            api.add_entity(Obstruction(name=nm, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["CURTAIN"] * 3))    # [G] depth, [F] plan
    api.add_entity(Prop(name="SPRINKLER", quantity="SPRINKLER LINK TEMPERATURE", rti=148.0, c_factor=0.7, activation_temperature=74.0))  # [G] the 74 or 100 C links of the tables are the vent links
    for i in range(7):
        for j in range(7):
            api.add_entity(Device(name=f"SPK_{i + 1}_{j + 1}", prop_id="SPRINKLER", quantity="", xyz=((35.08 + 10 * i) * FT, (14.83 + 10 * j) * FT, ct - 0.11)))             # [G] 11 cm below ceiling, [F] grid
    # burner 1 m x 1 m, 0.6 m off the floor [G]
    bx, by = P[0] * FT, P[1] * FT
    api.add_entity(Obstruction(name="BURNER_BASE", x_min=bx - 0.5, x_max=bx + 0.5, y_min=by - 0.5, y_max=by + 0.5, z_min=0.0, z_max=0.6, surface_ids=["INERT"] * 3))
    api.add_entity(Vent(name="BURNER", surface_id="BURNER", x_min=bx - 0.5, x_max=bx + 0.5, y_min=by - 0.5, y_max=by + 0.5, z_min=0.6, z_max=0.6))
    for k, lv in enumerate(LEVELS):
        api.add_entity(Device(name=f"TC_{pos}_{k + 1}", quantity="THERMOCOUPLE", xyz=(bx, by, ct - lv * IN)))                                           # [G]
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for n in S1: print(build(1, n, out))
    for n in S2: print(build(2, n, out))
