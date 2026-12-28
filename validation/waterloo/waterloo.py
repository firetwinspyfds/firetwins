"""Waterloo methanol pool fire (FDS Validation Guide 3.109) built with the FireTwins API from the guide text.

Tags: [G] given in the guide, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 6 file names were seen (Predicted/Prescribed x 2, 1, 0.5 cm), in a directory listing.

Guide: 30.5 cm diameter methanol pool, flow 1.35 cm3/s keeping the rim 1 cm high, about 24.6 kW [G]; two-step reaction, no soot [G];
methanol: boiling 64.6 C, heat of vaporisation 1098.3 kJ/kg, conductivity 0.2 W/m/K, specific heat 2.53 kJ/kg/K, density 792 kg/m3, liquid absorption 1140 1/m [G];
radiative fraction predicted (not specified), RadCal path length default 10 cm [G]; thermocouple bead 100 um [G]; three cell sizes 2, 1, 0.5 cm [G];
"prescribed" cases specify the burning rate, "predicted" cases use the liquid evaporation model [G]; profiles at r = 0 to 16 cm and z = 2 to 20 and 30 cm above the fuel surface [G].
Silent [A]: domain size, run time, wire-mesh enclosure, burner geometry details, vent conditions.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction

D_POOL = 0.305                                                  # [G]
AREA = math.pi * (D_POOL / 2) ** 2
MLR = 1.35e-6 * 792.0                                           # [D] 1.35 cm3/s x 792 kg/m3, kg/s
MLRPUA = MLR / AREA                                             # [D] ~0.0146 kg/m2/s


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


def build(mode, dx_cm, out_dir):
    dx = dx_cm / 100.0
    tag = {2.0: "2cm", 1.0: "1cm", 0.5: "0p5cm"}[dx_cm]
    chid = f"Waterloo_Methanol_{mode}_{tag}"
    W, Hh = 0.8, 0.8                                             # [A] domain 0.8 m square, 0.8 m high
    n = lambda L: int(round(L / dx))
    api = FdsApi(); api.new(chid=chid, title=f"Waterloo methanol pool fire, {mode.lower()} burning rate, {dx_cm} cm cells")
    api.meshes.add_mesh(ijk=(n(W), n(W), n(Hh)), xb=(-W / 2, W / 2, -W / 2, W / 2, 0.0, Hh), id="mesh")
    api.set_timing(t_end=20.0)                                   # [A]
    api.add_entity(Reaction(name="METHANOL", fuel="METHANOL", soot_yield=0.0, co_yield=0.0, n_simple_chemistry_reactions=2))   # [G] two-step, no soot
    for nm, xb in (("XMIN", (-W / 2, -W / 2, -W / 2, W / 2, 0.0, Hh)), ("XMAX", (W / 2, W / 2, -W / 2, W / 2, 0.0, Hh)),
                   ("YMIN", (-W / 2, W / 2, -W / 2, -W / 2, 0.0, Hh)), ("YMAX", (-W / 2, W / 2, W / 2, W / 2, 0.0, Hh)), ("TOP", (-W / 2, W / 2, -W / 2, W / 2, Hh, Hh))):
        api.add_entity(VentXB(name="OPEN_" + nm, surface_id="OPEN", xb=xb))                                             # [A]
    if mode == "Prescribed":
        api.add_entity(Surface(name="POOL", mlrpua=MLRPUA, color="BLUE"))                                              # [G]/[D] burning rate specified
    else:
        api.add_entity(Material(name="METHANOL", density=792.0, conductivity=0.2, specific_heat=2.53, emissivity=1.0,
                                absorption_coefficient=1140.0, boiling_temperature=64.6, heat_of_reaction=1098.3, n_reactions=0))   # [G]
        api.add_entity(Surface(name="POOL", layers=[Layer(material_id="METHANOL", thickness=0.01)], backing="INSULATED", color="BLUE"))     # [A] 1 cm layer
    api.add_entity(Obstruction(name="BURNER", x_min=-0.2, x_max=0.2, y_min=-0.2, y_max=0.2, z_min=0.0, z_max=0.2, surface_ids=["INERT"] * 3))       # [A] stand
    api.add_entity(Vent(name="POOL", surface_id="POOL", xyz=(0.0, 0.0, 0.2), radius=D_POOL / 2, x_min=-D_POOL / 2, x_max=D_POOL / 2, y_min=-D_POOL / 2, y_max=D_POOL / 2, z_min=0.2, z_max=0.2))   # [G] circular pool, top of the stand [A]
    for i, z in enumerate((2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 30)):
        api.add_entity(Device(name=f"TC_Z{z:02d}CM", quantity="THERMOCOUPLE", xb=(0.0, 0.16, 0.0, 0.0, 0.2 + z / 100.0, 0.2 + z / 100.0), points=9, diameter=100e-6))
        api.add_entity(Device(name=f"W_Z{z:02d}CM", quantity="W-VELOCITY", xb=(0.0, 0.16, 0.0, 0.0, 0.2 + z / 100.0, 0.2 + z / 100.0), points=9))
        api.add_entity(Device(name=f"U_Z{z:02d}CM", quantity="U-VELOCITY", xb=(0.0, 0.16, 0.0, 0.0, 0.2 + z / 100.0, 0.2 + z / 100.0), points=9))
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for m in ("Prescribed", "Predicted"):
        for c in (2.0, 1.0, 0.5):
            build(m, c, out)
