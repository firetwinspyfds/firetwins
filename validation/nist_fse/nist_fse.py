"""NIST full-scale enclosure experiments, 2008 (FDS Validation Guide 3.56) built with the FireTwins API from the guide text, its table and its drawing (read as an image).

Tags: [G] given in the guide, [F] read from the drawing, [D] derived, [A] assumed.
INDEPENDENCE: the 25 test names are printed in the guide's table; the reference folder was not opened before this generator was written.

Guide: ISO 9705 compartment, interior 2.4 m wide, 3.6 m long, 2.4 m high; door 2 m tall at one end, width 10, 20, 40 or 80 cm (table) [G]; walls of 0.89 mm steel sheet backed by two 2.5 cm insulation layers [F];
burner 10 cm deep, square, 0.25 to 1.0 m2, one or two burners (table) [G]/[F]; fuels and formulas (table) [G]; two-step reaction, 2/3 of the carbon to CO and 1/3 to soot [G]; suppression off [G];
the model includes a comparable volume outside the compartment [G]; HRR measured by oxygen consumption, mass loss rate = HRR / heat of combustion [G].
Not in the guide [A]: the measured HRR curves (only the 100 kW to 2.5 MW range and fuel masses), heats of combustion (Tewarson's are cited, not given), burner position in each test (centred or at the back wall),
insulation and steel properties, outside domain size, cell size, run time, gauge positions, spray burners.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction
from pyfds.domain.model.physics import Ramp

# name: (fuel key, formula, mass kg or None for spray/gas, burners, burner area m2 each x number, door cm)   [G]
TESTS = [
    ("ISONG3", "METHANE", None, 1, 1.0, 80), ("ISOHept8", "HEPTANE", 10, 1, 0.5, 20), ("ISOHept9", "HEPTANE", 20, 1, 0.5, 20), ("ISONylon10", "NYLON", 10, 1, 0.5, 20),
    ("ISOPP11", "PROPYLENE", 10, 1, 0.5, 20), ("ISOHeptD12", "HEPTANE", 20, 2, 0.25, 20), ("ISOHeptD13", "HEPTANE", 20, 2, 0.25, 20), ("ISOPropD14", "PROPANOL", 24, 2, 0.25, 20),
    ("ISOProp15", "PROPANOL", 24, 1, 0.5, 20), ("ISOStyrene16", "STYRENE", 10, 1, 0.5, 20), ("ISOStyrene17", "STYRENE", 30, 1, 1.0, 20), ("ISOPP18", "PROPYLENE", 20, 2, 0.5, 20),
    ("ISOHept19", "HEPTANE", 20, 1, 0.5, 20), ("ISOToluene20", "TOLUENE", 17, 1, 0.5, 20), ("ISOStyrene21", "STYRENE", 15, 1, 0.5, 20), ("ISOHept22", "HEPTANE", None, 1, 0.5, 20),
    ("ISOHept23", "HEPTANE", None, 1, 0.5, 10), ("ISOHept24", "HEPTANE", None, 1, 0.5, 10), ("ISOHept25", "HEPTANE", None, 1, 0.5, 40), ("ISOHept26", "HEPTANE", None, 1, 0.5, 40),
    ("ISOHept27", "HEPTANE", None, 1, 0.5, 10), ("ISOHept28", "HEPTANE", None, 1, 0.5, 20), ("ISOToluene29", "TOLUENE", None, 1, 0.5, 20), ("ISOPropanol30", "PROPANOL", None, 1, 0.5, 20),
    ("ISONG32", "METHANE", None, 1, 0.28, 20),
]
FORMULA = {"METHANE": (1, 4, 0, 0), "HEPTANE": (7, 16, 0, 0), "NYLON": (6, 11, 1, 1), "PROPYLENE": (3, 6, 0, 0), "PROPANOL": (3, 8, 1, 0), "STYRENE": (8, 8, 0, 0), "TOLUENE": (7, 8, 0, 0)}   # [G] C, H, O, N
HOC = {"METHANE": 50.0, "HEPTANE": 44.6, "NYLON": 29.6, "PROPYLENE": 43.9, "PROPANOL": 30.9, "STYRENE": 39.7, "TOLUENE": 25.2}   # [A] kJ/g
BURN_TIME = 600.0                                      # [A] s, to turn a fuel mass into a heat release curve
Q_SPRAY = {"METHANE": 300.0, "HEPTANE": 800.0, "TOLUENE": 800.0, "PROPANOL": 600.0}   # [A] kW for spray and gas tests (no mass in the guide)
L, W, H = 3.6, 2.4, 2.4


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


def build(test, out_dir):
    name, fuel, mass, nb, area, door = test
    C, Hh, O, N = FORMULA[fuel]
    q = (mass * HOC[fuel] * 1000.0 / BURN_TIME) if mass else Q_SPRAY[fuel]      # [A] kW
    api = FdsApi(); api.new(chid=name, title=f"NIST full-scale enclosure {name}")
    t = 0.1                                                                       # [A] wall thickness modelled
    X0, X1, Y0, Y1, ZT = -2.4, L + t + 1.2, -1.2, W + 1.2, H + 1.2               # [A] outside volume comparable to the room
    dx = 0.1
    api.meshes.add_mesh(ijk=(round((X1 - X0) / dx), round((Y1 - Y0) / dx), round(ZT / dx)), xb=(X0, X1, Y0, Y1, 0.0, ZT), id="mesh")   # [A]
    api.set_timing(t_end=1200.0)                                                  # [A]
    api.project.misc.suppression = False                                        # [G]
    api.add_entity(Reaction(name=fuel, c=float(C), h=float(Hh), o=float(O), n=float(N), n_simple_chemistry_reactions=2))   # [G] two-step, 2/3 C to CO, 1/3 to soot
    api.add_entity(Material(name="INSULATION", density=128.0, conductivity=0.05, specific_heat=0.9, emissivity=0.9))        # [A]
    api.add_entity(Material(name="STEEL", density=7850.0, conductivity=45.8, specific_heat=0.46, emissivity=0.8))          # [A]
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="INSULATION", thickness=0.05), Layer(material_id="STEEL", thickness=0.00089)], backing="EXPOSED", color="GRAY"))   # [G]/[F]
    for nm, xb in (("FLOOR", (0, L, 0, W, -0.0, 0.0)), ("CEILING", (0, L, 0, W, H, H + t)), ("BACK", (L, L + t, 0, W, 0, H + t)), ("SIDE_Y0", (0, L, -t, 0, 0, H + t)), ("SIDE_Y1", (0, L, W, W + t, 0, H + t))):
        if xb[5] > xb[4]:
            api.add_entity(Obstruction(name=nm, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["WALL"] * 3))
    dw = door / 100.0                                                             # [G] door at the front end wall (x = 0), centred, 2 m tall
    y0, y1 = (W - dw) / 2, (W + dw) / 2
    api.add_entity(Obstruction(name="FRONT_LEFT", x_min=-t, x_max=0, y_min=0, y_max=y0, z_min=0, z_max=H + t, surface_ids=["WALL"] * 3))
    api.add_entity(Obstruction(name="FRONT_RIGHT", x_min=-t, x_max=0, y_min=y1, y_max=W, z_min=0, z_max=H + t, surface_ids=["WALL"] * 3))
    api.add_entity(Obstruction(name="FRONT_HEAD", x_min=-t, x_max=0, y_min=y0, y_max=y1, z_min=2.0, z_max=H + t, surface_ids=["WALL"] * 3))
    api.add_entity(Ramp(name="HRR", times=[0.0, 60.0, 60.0 + BURN_TIME, 120.0 + BURN_TIME], values=[0.0, 1.0, 1.0, 0.0]))     # [A]
    tot = nb * area
    api.add_entity(Surface(name="BURNER", heat_release_rate=q / tot, ramp_q="HRR", color="ORANGE"))
    side = math.sqrt(area)                                                        # [G] square burners
    for k in range(nb):
        yc = W / 2 if nb == 1 else W * (0.3 if k == 0 else 0.7)                   # [A] centred; two burners side by side
        xc = L / 2
        xb = (xc - side / 2, xc + side / 2, yc - side / 2, yc + side / 2)
        api.add_entity(Obstruction(name=f"BURNER_{k + 1}", x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=0.0, z_max=0.1, surface_ids=["INERT"] * 3))   # [G] 10 cm deep
        api.add_entity(VentXB(name=f"FIRE_{k + 1}", surface_id="BURNER", xb=xb + (0.1, 0.1)))
    for pos, x in (("FRONT", 0.4), ("BACK", L - 0.4)):                            # [G] species and temperature at the front and rear; [A] positions
        for q_, spec in (("O2", "OXYGEN"), ("CO2", "CARBON DIOXIDE"), ("CO", "CARBON MONOXIDE")):
            api.add_entity(Device(name=f"{q_}_{pos}", quantity="VOLUME FRACTION", spec_id=spec, xyz=(x, W / 2, H - 0.2)))
        api.add_entity(Device(name=f"TC_{pos}", quantity="THERMOCOUPLE", xyz=(x, W / 2, H - 0.2)))
    p = os.path.join(out_dir, name + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in TESTS: build(t, out)
    print(len(TESTS), "files")
