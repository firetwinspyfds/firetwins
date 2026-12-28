"""Pool fires (FDS Validation Guide 3.73) built with the FireTwins API from the guide text only: six liquid fuels in a 1 m square pan and two VTT heptane pools.

Tags: [G] given in the guide, [D] derived, [A] an assumption the guide does not cover.
NOT BUILT: the ASTM E2058 water evaporation test (the guide gives the 50 kW/m2 flux but nothing about the apparatus or sample).
INDEPENDENCE: nothing of the reference inputs was seen except the 9 file names (acetone_1_m ... VTT_heptane_2_m2) in a directory listing. From the VTT names the
pool areas of 1 and 2 m2 were taken; the guide itself gives no pool size.

Guide: pans 1 m square, 10 cm of fuel [G]; table of liquid properties (rho, cp, k, hv, hc, radiative fraction, CO and soot yield, Tb, absorption kappa) [G];
VTT pools in a 4 m x 4 m x 6 m open domain, circular pool, steel lip one cell high and thick, pool surface 1 m above the floor [G].
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction
from pyfds.domain.model.physics import Ramp

# fuel: (file, rho, cp, k, hv, hc, chi_r, y_co, y_s, Tb, kappa, (C,H,O))  [G] table, formula [A]
FUELS = {
    "acetone": ("ACETONE", 791, 2.13, 0.20, 501, 28555, 0.27, 0.003, 0.014, 56.15, 100, (3, 6, 1)),
    "benzene": ("BENZENE", 874, 1.74, 0.14, 393, 33823, 0.60, 0.067, 0.181, 80.15, 123, (6, 6, 0)),
    "butane": ("BUTANE", 573, 2.28, 0.12, 385, 44680, 0.31, 0.007, 0.029, 0.0, 100, (4, 10, 0)),
    "ethanol": ("ETHANOL", 794, 2.44, 0.17, 837, 27474, 0.25, 0.001, 0.008, 78.35, 1534.3, (2, 6, 1)),
    "heptane": ("N-HEPTANE", 675, 2.24, 0.14, 317, 43580, 0.33, 0.010, 0.037, 98.35, 187.5, (7, 16, 0)),
    "methanol": ("METHANOL", 796, 2.48, 0.20, 1099, 20934, 0.16, 0.001, 0.001, 64.65, 1500, (1, 4, 1)),
}
SIDE, DEPTH = 1.0, 0.10                       # [G]
DX = 0.1                                      # [A]
T_END = 120.0                                 # [A]
T_IGN = 5.0                                   # [A]
FLUX = 50.0                                   # [A] kW/m2 ignition flux
DOMAIN = (4.0, 4.0, 6.0)                      # [G] for the VTT cases, [A] for the pans
VTT_AREAS = {"VTT_heptane_1_m2": 1.0, "VTT_heptane_2_m2": 2.0}      # [D] from the file names


def _liquid(api, key, name_extra=""):
    name, rho, cp, k, hv, hc, chir, yco, ys, tb, kappa, (c, h, o) = FUELS[key]
    api.add_entity(Material(name=name, density=float(rho), conductivity=k, specific_heat=cp, absorption_coefficient=float(kappa), boiling_temperature=tb,
                            heat_of_reaction=float(hv), spec_ids=[name], nu_gases=[1.0], emissivity=1.0))
    api.add_entity(Reaction(name="FUEL", fuel=name, c=float(c), h=float(h), o=float(o), heat_of_combustion=float(hc), soot_yield=ys, co_yield=yco, radiative_fraction=chir))
    api.add_entity(Material(name="STEEL", density=7850.0, conductivity=45.8, specific_heat=0.46, emissivity=0.8))
    api.add_entity(Ramp(name="IGN", times=[0.0, T_IGN - 1, T_IGN], values=[1.0, 1.0, 0.0]))
    api.add_entity(Surface(name="POOL", layers=[Layer(material_id=name, thickness=DEPTH)], external_flux=FLUX, ramp_ef="IGN", color="YELLOW"))
    api.add_entity(Surface(name="STEEL SHEET", layers=[Layer(material_id="STEEL", thickness=DX)], color="GRAY"))
    return name


def _domain(api, floor_z):
    lx, ly, lz = DOMAIN
    api.meshes.add_mesh(ijk=(round(lx / DX), round(ly / DX), round(lz / DX)), xb=(-lx / 2, lx / 2, -ly / 2, ly / 2, 0, lz), id="mesh")
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))


def build_pan(key, out_dir):
    chid = f"{key}_1_m"
    api = FdsApi(); api.new(chid=chid, title=f"Pool fire: {key} in a 1 m square pan")
    api.set_timing(t_end=T_END)
    _domain(api, 0.0)
    name = _liquid(api, key)
    h = SIDE / 2
    api.add_entity(Obstruction(name="POOL", x_min=-h, x_max=h, y_min=-h, y_max=h, z_min=0.0, z_max=DEPTH, surface_ids=["POOL", "STEEL SHEET", "STEEL SHEET"]))
    api.add_entity(Device(name="MLR", quantity="BURNING RATE", xyz=(0, 0, DEPTH), ior=3))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


def build_vtt(chid, area, out_dir):
    r = math.sqrt(area / math.pi)                                           # [D] circular pool
    api = FdsApi(); api.new(chid=chid, title=f"VTT heptane pool fire, {area:g} m2")
    api.set_timing(t_end=T_END)
    _domain(api, 1.0)
    _liquid(api, "heptane")
    z0 = 1.0                                                                 # [G] pool surface 1 m above the floor
    # circular pool and lip approximated by blocks of one cell: the pool is a disc of cells, the lip one cell around it [G]
    cells = int(math.ceil(r / DX)) + 1
    for i in range(-cells, cells):
        for j in range(-cells, cells):
            xc, yc = (i + 0.5) * DX, (j + 0.5) * DX
            d = math.hypot(xc, yc)
            if d <= r:
                api.add_entity(Obstruction(name=f"P_{i}_{j}", x_min=i * DX, x_max=(i + 1) * DX, y_min=j * DX, y_max=(j + 1) * DX, z_min=z0 - DEPTH, z_max=z0,
                                           surface_ids=["POOL", "STEEL SHEET", "STEEL SHEET"]))
            elif d <= r + DX * 1.0:
                api.add_entity(Obstruction(name=f"L_{i}_{j}", x_min=i * DX, x_max=(i + 1) * DX, y_min=j * DX, y_max=(j + 1) * DX, z_min=z0 - DEPTH, z_max=z0 + DX,
                                           surface_ids=["STEEL SHEET"] * 3))
    api.add_entity(Device(name="MLR", quantity="BURNING RATE", xyz=(0.0, 0.0, z0), ior=3))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for k in FUELS:
        build_pan(k, out)
    for chid, a in VTT_AREAS.items():
        build_vtt(chid, a, out)
