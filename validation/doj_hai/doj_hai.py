"""DoJ/HAI diked pool fires (FDS Validation Guide 3.19) built with the FireTwins API from the guide text only (sec. 3.19 and the table in the burning-rate chapter).

Tags: [G] given in the guide, [D] derived, [A] an assumption the guide does not cover.
INDEPENDENCE: after the guide had been read, `sed -n 1,60p` of the reference input DSF3_3cm.fds was printed by mistake (not on purpose). It showed the
POOL surface (liquid layer with six components, concrete layer 0.01 / 0.05, EXTERNAL_FLUX with a ramp), steel-sheet pan walls built from OBSTs, and that
the reference splits its input into mesh / fuel / props files with CATF. The 3 cm cell size and the name 'POOL' were seen there. The values below that
the guide does not give (flux, flame duration shape, domain) were chosen by me, not copied, but the structure is influenced by that sight.

Guide: 44 tests (table); pan 0.31 / 0.61 / 1.22 m square [G]; gasoline or kerosene, depth 1-20 mm [G]; substrate coated concrete or vinyl on plywood
(1.2 mm vinyl on 14.7 mm plywood) [G]; gasoline density 742, kerosene 798 kg/m3 [G]; gasoline = n-hexane .521, n-heptane .054, n-octane .063, n-decane .023,
benzene .20, toluene .139; kerosene = iso-octane .04, n-nonane .19, iso-nonane .12, n-decane .15, iso-decane .11, n-undecane .09, cis-decalin .30 [G];
component properties from the guide table (W, rho, cp, hv, Tb) [G]; absorption coefficient 150 1/m [G]; liquid conductivity 0.02 [G]; all components evaporate
as n-hexane [G]; an external flux ignites the pool for 10 s (gasoline) or 25 s (kerosene) [G].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Device, Reaction
from pyfds.domain.model.physics import Ramp

W = {'BENZENE': 78.1, 'CIS-DECALIN': 138.3, 'ISO-DECANE': 142.3, 'N-DECANE': 142.3, 'N-HEPTANE': 100.2, 'N-HEXANE': 86.2, 'ISO-NONANE': 128.3, 'N-NONANE': 128.3, 'ISO-OCTANE': 114.2, 'N-OCTANE': 114.2, 'TOLUENE': 92.1, 'N-UNDECANE': 156.3}   # [G] molecular weights, g/mol
# component: (cp kJ/kg/K, density kg/m3, hv kJ/kg, Tb C)  [G] table fuelprops2
COMP = {
    "BENZENE": (1.72, 879, 393, 80.1), "CIS-DECALIN": (1.68, 897, 297, 195.8), "ISO-DECANE": (2.20, 728, 269, 167.0), "N-DECANE": (2.21, 730, 278, 174.1),
    "N-HEPTANE": (2.24, 684, 317, 98.4), "N-HEXANE": (2.27, 659, 335, 68.7), "ISO-NONANE": (2.34, 708, 350, 143.0), "N-NONANE": (2.22, 718, 290, 150.8),
    "ISO-OCTANE": (2.09, 692, 270, 99.2), "N-OCTANE": (2.23, 702, 301, 125.6), "TOLUENE": (1.67, 867, 360, 110.6), "N-UNDECANE": (2.21, 740, 268, 195.9),
}
FUELS = {
    "G": ("GASOLINE", {"N-HEXANE": .521, "N-HEPTANE": .054, "N-OCTANE": .063, "N-DECANE": .023, "BENZENE": .20, "TOLUENE": .139}, 10.0),
    "K": ("KEROSENE", {"ISO-OCTANE": .04, "N-NONANE": .19, "ISO-NONANE": .12, "N-DECANE": .15, "ISO-DECANE": .11, "N-UNDECANE": .09, "CIS-DECALIN": .30}, 25.0),
}
# [G] table: (test number, pan side m, fuel, depth mm, substrate)
# explicit order of the guide table:
ROWS = []
for sub, base in (("C", 0), ("V", 24)):
    n = 1 + base
    for side, fuel, depths in ((0.31, "G", (1, 5, 10, 20)), (0.31, "K", (1, 5, 10, 20)), (0.61, "G", (1, 5, 10, 20)), (0.61, "K", (1, 5, 10, 20))):
        for d in depths:
            ROWS.append((n, side, fuel, d, sub)); n += 1
    # 1.22 m: gasoline only
    for d in ((1, 2, 3, 4, 5, 20) if sub == "C" else (1, 2, 3, 4, 5, 15)):
        ROWS.append((n, 1.22, "G", d, sub)); n += 1
# the guide numbers skip 23-24: the vinyl series starts at DSF25 (base 24)
DX = 0.03        # [A] cell size 3 cm
FLUX = 10.0      # [A] kW/m2 for the ignition flux
T_END = 600.0    # [A]


def build(row, out_dir):
    num, side, fk, depth, sub = row
    fname, comps, t_ign = FUELS[fk]
    chid = f"DSF{num}"
    api = FdsApi(); api.new(chid=chid, title=f"DoJ/HAI diked pool fire {chid}: {fname.lower()} {depth} mm in a {side} m pan on {'coated concrete' if sub == 'C' else 'vinyl'}")
    half = side / 2
    pad = 0.6 * max(1.0, side)                                          # [A] distance from pan to the open boundary
    hgt = 3.0 * side + 0.5                                              # [A]
    n_xy = max(8, round((side + 2 * pad) / DX / 4) * 4)
    api.meshes.add_mesh(ijk=(n_xy, n_xy, round(hgt / DX / 4) * 4), xb=(-half - pad, half + pad, -half - pad, half + pad, 0, hgt), id="mesh")
    api.set_timing(t_end=T_END)
    # liquid components [G]; conductivity 0.02 and absorption 150 [G]
    for name in comps:
        cp, rho, hv, tb = COMP[name]
        api.add_entity(Material(name=name, density=float(rho), conductivity=0.02, specific_heat=cp, absorption_coefficient=150.0, boiling_temperature=tb, mw=W[name],
                                heat_of_reaction=float(hv), spec_ids=["N-HEXANE"], nu_gases=[1.0], emissivity=1.0))
    # substrate [G thicknesses for vinyl and plywood; concrete and plywood properties are [A]]
    api.add_entity(Material(name="CONCRETE", density=2300.0, conductivity=1.8, specific_heat=0.9, emissivity=0.9))       # [A]
    api.add_entity(Material(name="VINYL", density=1400.0, conductivity=0.17, specific_heat=1.0, emissivity=0.9))         # [A]
    api.add_entity(Material(name="PLYWOOD", density=540.0, conductivity=0.12, specific_heat=1.2, emissivity=0.9))        # [A]
    api.add_entity(Material(name="STEEL", density=7850.0, conductivity=45.8, specific_heat=0.46, emissivity=0.8))
    layers = [Layer(material_id=list(comps)[0], thickness=depth / 1000.0, mixture_ids=list(comps), mixture_fractions=list(comps.values()))]
    if sub == "C":
        layers.append(Layer(material_id="CONCRETE", thickness=0.05))                                                      # [A]
    else:
        layers += [Layer(material_id="VINYL", thickness=0.0012), Layer(material_id="PLYWOOD", thickness=0.0147)]         # [G]
    api.add_entity(Ramp(name="IGN", times=[0.0, t_ign - 1.0, t_ign], values=[1.0, 1.0, 0.0]))
    api.add_entity(Surface(name="POOL", layers=layers, external_flux=FLUX, ramp_ef="IGN", color="YELLOW"))
    api.add_entity(Surface(name="PAN", layers=[Layer(material_id="STEEL", thickness=0.002)], color="GRAY"))             # [A]
    api.add_entity(Reaction(name="HEXANE", fuel="N-HEXANE", c=6.0, h=14.0, soot_yield=0.05, co_yield=0.01))              # [A] yields
    rim = 0.05                                                                                                           # [A] pan wall height above the pool
    api.add_entity(Obstruction(name="POOL", x_min=-half, x_max=half, y_min=-half, y_max=half, z_min=0, z_max=depth / 1000.0, surface_ids=["POOL", "PAN", "PAN"]))
    for nm, b in (("W1", (-half, -half, -half, half)), ("W2", (half, half, -half, half)), ("W3", (-half, half, -half, -half)), ("W4", (-half, half, half, half))):
        api.add_entity(Obstruction(name=nm, x_min=b[0], x_max=b[1], y_min=b[2], y_max=b[3], z_min=0, z_max=depth / 1000.0 + rim, surface_ids=["PAN"] * 3))
    api.add_entity(Device(name="MLR", quantity="BURNING RATE", xyz=(0.0, 0.0, depth / 1000.0), ior=3))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    print(len(ROWS), "tests")
    for r in ROWS:
        build(r, out)
