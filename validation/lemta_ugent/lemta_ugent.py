"""LEMTA/UGent methanol and heptane pool fires (FDS Validation Guide 3.45) built with the FireTwins API from the guide text only.

Tags: [G] given in the guide, [D] derived, [A] an assumption the guide does not cover.
INDEPENDENCE: nothing of the reference inputs was seen except the 8 file names (H5_1cm ... M15_1cm) in a directory listing; from them the 1 cm cell size
and the pan-size codes (5, 8, 10, 15) were taken. The fuel property table in the guide gives everything else for the liquid.

Guide: square pans 5.5, 8.0, 10.5 and 15.0 cm [G]; liquid depth 4.6 cm [G]; thermocouples at 9 heights from 5 to 45 mm above the pan floor, 5 mm apart [G];
table of liquid properties (density, effective conductivity, specific heat, heat of vaporization, heat of combustion, boiling point, soot, CO, radiative
fraction) [G]; mass transfer coefficient fixed at 1.5 mm/s for heptane, 10 mm/s for methanol [G].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Device, Reaction
from pyfds.domain.model.physics import Ramp

# fuel: (rho, k_eff, cp, hv, hc, Tb, soot, CO, rad frac, h transfer m/s, formula C,H,O)  [G table and mass transfer], formula [A]
FUELS = {"H": ("N-HEPTANE", 675.0, 1.68, 2.24, 317.0, 43610.0, 98.5, 0.037, 0.01, 0.29, 1.5e-3, (7, 16, 0)),
         "M": ("METHANOL", 796.0, 0.90, 2.48, 1099.0, 21060.0, 64.8, 0.001, 0.001, 0.16, 10.0e-3, (1, 4, 1))}
PANS = {5: 0.055, 8: 0.080, 10: 0.105, 15: 0.150}          # [G] code -> side (m)
DEPTH = 0.046                                              # [G]
DX = 0.01                                                  # [A] 1 cm
T_END = 300.0                                              # [A]
T_IGN = 5.0                                                # [A] s of external heating


def build(code, size, out_dir):
    name, rho, k, cp, hv, hc, tb, soot, co, rf, hm, (c, h, o) = FUELS[code]
    side = PANS[size]; half = side / 2
    chid = f"{code}{size}_1cm"
    api = FdsApi(); api.new(chid=chid, title=f"LEMTA/UGent {name.lower()} pool fire, {side * 100:g} cm pan")
    pad = 4 * side; hgt = 6 * side                          # [A] domain around the pan
    n = lambda L: max(4, round(L / DX / 2) * 2)
    api.meshes.add_mesh(ijk=(n(side + 2 * pad), n(side + 2 * pad), n(hgt)), xb=(-half - pad, half + pad, -half - pad, half + pad, 0, hgt), id="mesh")
    api.set_timing(t_end=T_END)
    api.add_entity(Material(name=name, density=rho, conductivity=k, specific_heat=cp, absorption_coefficient=150.0, boiling_temperature=tb,
                            heat_of_reaction=hv, spec_ids=[name], nu_gases=[1.0], emissivity=1.0))
    api.add_entity(Material(name="STEEL", density=7850.0, conductivity=45.8, specific_heat=0.46, emissivity=0.8))          # [A] pan
    api.add_entity(Reaction(name="FUEL", fuel=name, c=float(c), h=float(h), o=float(o), heat_of_combustion=hc, soot_yield=soot, co_yield=co,
                            radiative_fraction=rf))
    api.add_entity(Ramp(name="IGN", times=[0.0, T_IGN - 1, T_IGN], values=[1.0, 1.0, 0.0]))
    api.add_entity(Surface(name="POOL", layers=[Layer(material_id=name, thickness=DEPTH)], external_flux=25.0, ramp_ef="IGN", color="YELLOW"))   # [A] flux
    api.surfaces.set_extra("POOL", "MASS_TRANSFER_COEFFICIENT", hm)                                                         # [G]
    api.add_entity(Surface(name="PAN", layers=[Layer(material_id="STEEL", thickness=0.002)], color="GRAY"))                   # [A]
    api.add_entity(Obstruction(name="POOL", x_min=-half, x_max=half, y_min=-half, y_max=half, z_min=0.0, z_max=DEPTH, surface_ids=["POOL", "PAN", "PAN"]))
    for nm, b in (("W1", (-half - 0.002, -half, -half, half)), ("W2", (half, half + 0.002, -half, half)),
                  ("W3", (-half, half, -half - 0.002, -half)), ("W4", (-half, half, half, half + 0.002))):
        api.add_entity(Obstruction(name=nm, x_min=b[0], x_max=b[1], y_min=b[2], y_max=b[3], z_min=0, z_max=DEPTH + 0.01, surface_ids=["PAN"] * 3))
    for i in range(9):                                      # [G] 9 thermocouples, 5 to 45 mm above the pan floor, in the liquid
        z = 0.005 * (i + 1)
        api.add_entity(Device(name=f"TC_{i + 1}", quantity="INSIDE WALL TEMPERATURE", xyz=(0.0, 0.0, DEPTH), ior=3, depth=DEPTH - z))
    api.add_entity(Device(name="MLR", quantity="BURNING RATE", xyz=(0.0, 0.0, DEPTH), ior=3))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for code in FUELS:
        for size in PANS:
            build(code, size, out)
