"""NIST Douglas fir tree burns (FDS Validation Guide 3.55) built with the FireTwins API from the guide text only.

Tags: [G] given in the guide, [D] derived, [A] an assumption the guide does not cover.
INDEPENDENCE: nothing of the reference inputs was seen except the 4 file names in a directory listing (tree_2_m_14_pc.fds, tree_2_m_49_pc.fds,
tree_5_m_26_pc.fds and vegetation_model.txt); the file vegetation_model.txt was NOT opened.

Guide: tree = Lagrangian particles of four classes (foliage, roundwood < 3 mm, 3-6 mm, 6-10 mm) with mass fractions 64/11/10/15 % (2 m trees) and
60/17/12/11 % (5 m tree) [G]; Table of measured properties (crown height, base height, base width, foliage SVR 3940, mass, moisture, bulk density) [G];
assumed properties: C3.4 H6.2 O2.5, hc 17700, soot 0.02, char 0.26, cp 1.1 + 0.0037 T, k 0.2, rho 514, heat of pyrolysis 416 [G]; moisture modelled as
water [G]; 2 m trees ignited by an 80 cm ring burner of 30 kW (10 s for 14 %, 30 s for 49 %); the 5 m tree by a hexagonal burner of span 1.22 m and 130 kW for 30 s [G].
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Species, Surface, Material, Layer, Vent, Device, Reaction, Particle, Init
from pyfds.domain.model.physics import Ramp

# case: file, crown height, base height, base width, bulk density, moisture %, mass fractions, burner (area m2), burner power kW, burner time s
CASES = [
    ("tree_2_m_14_pc", 1.9, 0.15, 1.7, 3.2, 14, (0.64, 0.11, 0.10, 0.15), math.pi * 0.4 ** 2, 30.0, 10.0),
    ("tree_2_m_49_pc", 1.9, 0.15, 1.7, 4.6, 49, (0.64, 0.11, 0.10, 0.15), math.pi * 0.4 ** 2, 30.0, 30.0),
    ("tree_5_m_26_pc", 4.2, 0.3, 2.9, 2.7, 26, (0.60, 0.17, 0.12, 0.11), 2.598 * 0.61 ** 2, 130.0, 30.0),       # hexagon: side = span / 2 [D]
]
SVR = (3940.0, 4 / 0.0015, 4 / 0.0045, 4 / 0.008)         # [G] foliage; roundwood diameters 1.5, 4.5 and 8 mm are [A] mid-points of the classes (SVR = 4/d)
CLASSES = ("FOLIAGE", "ROUND_0_3", "ROUND_3_6", "ROUND_6_10")
T_END = 120.0                                               # [A]


def build(case, out_dir):
    chid, hc_crown, hb, wb, bulk, moist, fr, area, kw, t_burn = case
    big = chid.startswith("tree_5")
    dx = 0.2 if big else 0.1                                # [A]
    lx, lz = (8.0, 10.0) if big else (5.0, 6.0)             # [A]
    api = FdsApi(); api.new(chid=chid, title=f"NIST Douglas fir: {chid.replace('tree_', '').replace('_', ' ')}")
    api.meshes.add_mesh(ijk=(round(lx / dx), round(lx / dx), round(lz / dx)), xb=(-lx / 2, lx / 2, -lx / 2, lx / 2, 0, lz), id="mesh")
    api.set_timing(t_end=T_END)
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    # materials [G values]
    api.add_entity(Ramp(name="CP_VEG", times=[20.0, 800.0], values=[1.1 + 0.0037 * 20, 1.1 + 0.0037 * 800]))               # cp(T) = 1.1 + 0.0037 T [G]
    api.add_entity(Material(name="CELLULOSE", density=514.0, conductivity=0.2, specific_heat=1.0, specific_heat_ramp="CP_VEG", emissivity=0.9,
                            a=1.0e10, e=1.2e5, n_s=1.0, heat_of_reaction=416.0, nu_residue=0.26, residue_id="CHAR", spec_ids=["VEGETATION GAS"], nu_gases=[0.74]))   # A, E are [A]
    api.add_entity(Material(name="CHAR", density=100.0, conductivity=0.1, specific_heat=1.0, emissivity=0.9))                  # [A]
    api.add_entity(Material(name="WATER", density=1000.0, conductivity=0.6, specific_heat=4.18, emissivity=0.9, a=1.0e10, e=6.0e4, n_s=1.0,
                            heat_of_reaction=2260.0, spec_ids=["WATER VAPOR"], nu_gases=[1.0]))                                  # [A] constants, moisture as water [G]
    api.add_entity(Reaction(name="VEG", fuel="VEGETATION GAS", c=3.4, h=6.2, o=2.5, heat_of_combustion=17700.0, soot_yield=0.02))   # [G]
    m = moist / 100.0
    api.add_entity(Species(name="WATER VAPOR"))                                      # [A] released by the drying moisture
    for k, (cls, svr, f) in enumerate(zip(CLASSES, SVR, fr)):
        r = 2.0 / svr                                      # cylinder: SVR = 2/r [D]
        api.add_entity(Surface(name=f"S_{cls}", geometry="CYLINDRICAL", layers=[Layer(material_id="CELLULOSE", thickness=r)], moisture_fraction=m,
                               color="GREEN", length=0.1))                    # length [A]: FDS needs it for a cylinder; not in the guide
        api.add_entity(Particle(name=f"P_{cls}", surf_id=f"S_{cls}", static=True, sampling_factor=1, color="GREEN"))          # drag: the sphere drag law (FDS 6.10.1 rejects a DRAG_COEFFICIENT with it) [A]
        xyz = (0.0, 0.0, hb)                              # cone: base at the base height, apex at the crown top [D]
        api.add_entity(Init(name=f"I_{cls}", shape="CONE", xyz_center=xyz, radius=wb / 2, height=hc_crown, part_id=f"P_{cls}",
                            n_particles_per_cell=1, mass_per_volume=bulk * f, dry=False))
    # ignition burner [G power and duration]
    api.add_entity(Ramp(name="BURNER", times=[0.0, t_burn - 1.0, t_burn], values=[1.0, 1.0, 0.0]))
    api.add_entity(Surface(name="BURNER", heat_release_rate=kw / area, ramp_q="BURNER", color="RED"))
    rad = math.sqrt(area / math.pi)
    api.add_entity(Vent(name="BURNER", surface_id="BURNER", xyz=(0.0, 0.0, 0.0), radius=rad, x_min=-rad, x_max=rad, y_min=-rad, y_max=rad, z_min=0, z_max=0))
    api.add_entity(Device(name="HRR_DEVC", quantity="TEMPERATURE", xyz=(0.0, 0.0, hb + hc_crown / 2)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for c in CASES:
        print(build(c, out))
