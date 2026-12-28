"""NIST Vent Study (FDS Validation Guide 3.68) built with the FireTwins API from the guide text and its two drawings (read as images).

Tags: [G] given in the guide text or table, [F] read from the drawings, [D] derived, [A] an assumption.
INDEPENDENCE: nothing of the reference inputs was seen except the 12 file names (Test_01 ... Test_15, without 10, 11 and 12) in a directory listing. The
listing shows no reference file for tests 10-12 (circular right vent), so those three are generated here from the guide table and have no NIST file to compare with.

Guide: two compartments, 119 cm by 121 cm inside, heights 59 and 61 cm [G]; lab space 3 m x 3 m x 2.8 m, vented [G]; 1.6 cm gypsum board, cp 1.089, k 0.15,
rho 673 [G]; lower floor of gypsum sheet [G]; front door open in all tests [G]; 10 cm square propane burner, 1.65 L/min, 2.5 kW [G]; 8 thermocouples per level at 84 cm
from the left wall and 17 cm from the front wall at the heights of the table [G]; each test 100 min [G]; vent opening times and areas from the vent table [G].
Drawings [F]: burner centre 30 cm from the left and front walls; door 20 cm wide centred 59 cm, from 2 cm to 30 cm above the floor; upper front window 10 cm
wide x 20 cm high, centred at 59 cm, centre 30 cm above the upper floor; identical side windows centred 79 cm from the front; ceiling vents: left 10 cm square at
(30, 87) cm, right at (84, 87) cm; the burner position also marks the opening between the two floors (read as a 10 cm square hole in the slab).
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Hole, Device, Control, Reaction

W, D = 1.19, 1.21                 # [G] interior width (x) and depth (y)
H1, H2 = 0.59, 0.61               # [G]
T = 0.016                         # [G] gypsum
Z0 = 0.016                        # lower floor sheet
ZS = Z0 + H1                      # slab (floor of the upper compartment)
ZU = ZS + T                       # [D] top of slab = upper floor
ZR = ZU + H2                      # roof
DX = 0.05                         # [A]
T_END = 6000.0                    # [A] 100 min
# test: front window, left window, right window (min or None=closed), left vent min, right vent min, left vent cm2, right vent cm2, right shape, roof vent min
TESTS = {
    1: (0, 0, 0, None, 0, 0, 100, "S", None), 2: (0, 0, 0, None, 20, 0, 100, "S", None), 3: (60, 40, None, None, 20, 0, 100, "S", None),
    4: (0, 0, 0, None, 0, 0, 400, "S", None), 5: (0, 0, 0, None, 20, 0, 400, "S", None), 6: (60, 40, None, None, 20, 0, 400, "S", None),
    7: (0, 0, 0, 0, 0, 100, 400, "S", None), 8: (0, 0, 0, 20, 40, 100, 400, "S", None), 9: (80, 60, None, 20, 40, 100, 400, "S", None),
    10: (0, 0, 0, None, 0, 0, 100, "C", None), 11: (0, 0, 0, None, 20, 0, 100, "C", None), 12: (60, 40, None, None, 20, 0, 100, "C", None),
    13: (0, 0, 0, 0, 0, 100, 400, "S", 0), 14: (0, 0, 0, 20, 40, 100, 400, "S", 60), 15: (None, None, None, 20, 40, 100, 400, "S", 60),
}
TC2 = (56.5, 50.8, 45.5, 41.0, 36.0, 29.8, 19.8, 10.5)       # [G] cm above the upper floor
TC1 = (51.8, 47.0, 40.64, 35.6, 30.48, 25.7, 16.5, 7.0)      # [G] cm above the lower floor
LAB = 3.0                                                    # [G] lab 3 x 3 x 2.8 m
X0, Y0 = (LAB - W) / 2, (LAB - D) / 2                        # [A] enclosure centred in the lab


def build(num, out_dir):
    fw, lw, rw, lv, rv, la, ra, shape, roofv = TESTS[num]
    chid = f"Test_{num:02d}"
    api = FdsApi(); api.new(chid=chid, title=f"NIST vent study, test {num}")
    api.meshes.add_mesh(ijk=(round(LAB / DX), round(LAB / DX), 56), xb=(0, LAB, 0, LAB, 0, 2.8), id="lab")
    api.set_timing(t_end=T_END)
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"LAB_{mb}", surface_id="OPEN", mb=mb))                 # [A] vented lab space
    api.add_entity(Material(name="GYPSUM", density=673.0, conductivity=0.15, specific_heat=1.089, emissivity=0.9))           # [G]
    api.add_entity(Surface(name="GYPSUM BOARD", layers=[Layer(material_id="GYPSUM", thickness=T)], backing="EXPOSED", color="WHITE"))   # [G] thickness; backing [A]
    api.add_entity(Reaction(name="PROPANE", fuel="PROPANE", c=3.0, h=8.0))
    flow = 1.65 / 60 / 1000 * 1.967                                                       # [G] kg/s
    api.add_entity(Surface(name="BURNER", mass_fluxes=[flow / 0.01], spec_id_surf=["PROPANE"], color="RED"))
    X = lambda x: X0 + x
    Y = lambda y: Y0 + y
    S = ["GYPSUM BOARD"] * 3
    # envelope as thin sheets with a gypsum layer [A]
    def sheet(name, xb): api.add_entity(Obstruction(name=name, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=S))
    sheet("FLOOR", (X(0), X(W), Y(0), Y(D), Z0, Z0))
    sheet("SLAB", (X(0), X(W), Y(0), Y(D), ZS, ZS))
    sheet("ROOF", (X(0), X(W), Y(0), Y(D), ZR, ZR))
    sheet("FRONT", (X(0), X(W), Y(0), Y(0), Z0, ZR))
    sheet("BACK", (X(0), X(W), Y(D), Y(D), Z0, ZR))
    sheet("LEFT", (X(0), X(0), Y(0), Y(D), Z0, ZR))
    sheet("RIGHT", (X(W), X(W), Y(0), Y(D), Z0, ZR))
    # timed openings: a time device trips a control which creates the hole [A mechanism]
    def timed(name, xb, minutes):
        if minutes is None:
            return
        h = dict(x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])
        if minutes == 0:
            api.add_entity(Hole(name=name, **h)); return
        api.add_entity(Device(name=f"T_{name}", quantity="TIME", xyz=(X(0.1), Y(0.1), Z0 + 0.1), setpoint=minutes * 60.0))
        api.add_entity(Control(name=f"C_{name}", function_type="ANY", input_id=f"T_{name}"))
        api.add_entity(Hole(name=name, ctrl_id=f"C_{name}", **h))
    e = 0.005                                                                              # hole depth across a sheet [A]
    api.add_entity(Hole(name="DOOR", x_min=X(0.49), x_max=X(0.69), y_min=Y(0) - e, y_max=Y(0) + e, z_min=Z0 + 0.02, z_max=Z0 + 0.30))                 # [F]
    api.add_entity(Hole(name="FLOOR_OPENING", x_min=X(0.25), x_max=X(0.35), y_min=Y(0.25), y_max=Y(0.35), z_min=ZS - e, z_max=ZS + e))             # [F] above the burner
    timed("WIN_FRONT", (X(0.54), X(0.64), Y(0) - e, Y(0) + e, ZU + 0.20, ZU + 0.40), fw)                                                           # [F]
    timed("WIN_LEFT", (X(0) - e, X(0) + e, Y(0.74), Y(0.84), ZU + 0.20, ZU + 0.40), lw)
    timed("WIN_RIGHT", (X(W) - e, X(W) + e, Y(0.74), Y(0.84), ZU + 0.20, ZU + 0.40), rw)
    timed("VENT_LEFT", (X(0.25), X(0.35), Y(0.82), Y(0.92), ZR - e, ZR + e), lv)                                                                   # [F] 10 cm square, centre (30, 87)
    side = math.sqrt(ra / 1e4) if shape == "S" else math.sqrt(ra / 1e4 / math.pi) * 2                                                              # [D] square side or circle diameter
    timed("VENT_RIGHT", (X(0.84 - side / 2), X(0.84 + side / 2), Y(0.87 - side / 2), Y(0.87 + side / 2), ZR - e, ZR + e), rv)                      # circle approximated by its square [A]
    timed("VENT_ROOF", (X(0.25), X(0.35), Y(0.25), Y(0.35), ZR - e, ZR + e), roofv)                                                                 # [A] over the burner
    api.add_entity(Vent(name="BURNER", surface_id="BURNER", x_min=X(0.25), x_max=X(0.35), y_min=Y(0.25), y_max=Y(0.35), z_min=Z0, z_max=Z0))      # [F]
    for i, h in enumerate(TC2):                                                           # [G]
        api.add_entity(Device(name=f"TC-{i + 1}", quantity="THERMOCOUPLE", xyz=(X(0.84), Y(0.17), ZU + h / 100)))
    for i, h in enumerate(TC1):
        api.add_entity(Device(name=f"TC-{i + 9}", quantity="THERMOCOUPLE", xyz=(X(0.84), Y(0.17), Z0 + h / 100)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for n in TESTS:
        build(n, out)
