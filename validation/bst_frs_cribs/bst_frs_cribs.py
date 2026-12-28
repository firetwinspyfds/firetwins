"""BST/FRS wood crib fire experiments (FDS Validation Guide 3.12) built with the FireTwins API from the guide text only.

Tags: [G] given in the guide, [D] derived, [A] an assumption: the guide does not give it.
INDEPENDENCE: while checking SPECIFIC_HEAT handling earlier in this session, about 30 lines of the reference BST_FRS_1 input were printed
(MATL WOOD / MOISTURE / PINE / CHAR lines and the names of their temperature ramps). Pyrolysis values below are written from general knowledge,
but the idea of moisture + wood + char materials comes from that sight. The six reference file names (BST_FRS_1 ... 6) were seen in a listing.

Guide: compartment 22.9 m x 5.6 m x 2.8 m inside, one full-width opening of variable height at one end; roof 20 cm aerated concrete (450 kg/m3), walls 21.5 cm
lightweight concrete block (1375), floor 12.5 cm sand (1750), roof and walls lined with 2 x 25 mm ceramic fibre blanket (128); 33 wood cribs of 1 m x 1 m in
11 rows (3 per row), sticks 1 m long, 5 cm square, 5 cm apart, Western Hemlock 400 kg/m3 at 10 % moisture; table 3.12: combustible load 40/20/20/40/20/20 kg/m2
and relative ventilation 1/1, 1/1, 1/2, 1/2, 1/4, 1/8; the three rear cribs ignited together; thermocouples 300 mm below the ceiling along crib lines 2, 6 and
10; the unresolved crib surface is compensated by an area multiplier.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction, Species
from pyfds.domain.model.physics import Ramp

L, W, H = 22.9, 5.6, 2.8       # [G]
DX = 0.2                       # [A]
T_END = 3600.0                 # [A] s
STICK, GAP, LENGTH = 0.05, 0.05, 1.0                  # [G]
N_ROWS, N_COLS = 11, 3                                # [G] 33 cribs
ROW_X0, ROW_PITCH = 1.0, 2.09                         # [A] row centres 1.0 ... 21.9 m (back wall at x = 0)
COL_Y = tuple((i + 0.5) * W / N_COLS for i in range(N_COLS))   # [A] evenly across the width
# [G] test, combustible load kg/m2, relative ventilation area
TESTS = [(1, 40, 1 / 1), (2, 20, 1 / 1), (3, 20, 1 / 2), (4, 40, 1 / 2), (5, 20, 1 / 4), (6, 20, 1 / 8)]
OPEN_FULL_H = H                # [A] height of the "full" opening = the whole end wall


def build(test, out_dir, t_end=T_END):
    num, load, vent = test
    chid = f"BST_FRS_{num}"
    api = FdsApi(); api.new(chid=chid, title=f"BST/FRS wood crib test {num}: {load} kg/m2, ventilation {vent:g}")
    P = api.project
    api.meshes.add_mesh(ijk=(round(L / DX), round(W / DX), round(H / DX)), xb=(0, L, 0, W, 0, H), id="compartment")
    api.set_timing(t_end=t_end)
    # envelope [G thicknesses and densities; conductivity and specific heat are [A]]
    api.add_entity(Material(name="CERAMIC FIBRE", density=128.0, conductivity=0.1, specific_heat=1.0, emissivity=0.9))
    api.add_entity(Material(name="AERATED CONCRETE", density=450.0, conductivity=0.15, specific_heat=1.0, emissivity=0.9))
    api.add_entity(Material(name="BLOCK", density=1375.0, conductivity=0.6, specific_heat=0.9, emissivity=0.9))
    api.add_entity(Material(name="SAND", density=1750.0, conductivity=0.3, specific_heat=0.8, emissivity=0.9))
    api.add_entity(Surface(name="ROOF", layers=[Layer(material_id="CERAMIC FIBRE", thickness=0.05), Layer(material_id="AERATED CONCRETE", thickness=0.20)], color="GRAY"))
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="CERAMIC FIBRE", thickness=0.05), Layer(material_id="BLOCK", thickness=0.215)], color="GRAY"))
    api.add_entity(Surface(name="FLOOR", layers=[Layer(material_id="SAND", thickness=0.125)], color="BEIGE"))
    for mb, s in (("XMIN", "WALL"), ("YMIN", "WALL"), ("YMAX", "WALL"), ("ZMAX", "ROOF"), ("ZMIN", "FLOOR")):
        api.add_entity(Vent(name=f"{s}_{mb}", surface_id=s, mb=mb))
    # end wall with the variable-height opening at x = L [G full width; height = fraction of the area]
    h_open = OPEN_FULL_H * vent
    api.add_entity(Vent(name="OPENING", surface_id="OPEN", x_min=L, x_max=L, y_min=0, y_max=W, z_min=0, z_max=h_open))
    if h_open < H:
        api.add_entity(Vent(name="END_WALL", surface_id="WALL", x_min=L, x_max=L, y_min=0, y_max=W, z_min=h_open, z_max=H))
    # wood [G density 400, 10 % moisture]; pyrolysis constants [A]
    api.add_entity(Species(name="WATER VAPOR"))                                                                   # [A] predefined species released by the drying water
    api.add_entity(Material(name="WATER", density=1000.0, conductivity=0.6, specific_heat=4.18, emissivity=0.9, a=1.0e10, e=6.0e4, n_s=1.0,
                            heat_of_reaction=2260.0, spec_ids=["WATER VAPOR"], nu_gases=[1.0]))
    api.add_entity(Material(name="CHAR", density=100.0, conductivity=0.1, specific_heat=1.5, emissivity=0.9))
    api.add_entity(Material(name="WOOD", density=400.0, conductivity=0.15, specific_heat=1.5, emissivity=0.9, a=1.0e10, e=1.5e5, n_s=1.0, heat_of_reaction=400.0,
                            nu_residue=0.2, residue_id="CHAR", spec_ids=["WOOD GAS"], nu_gases=[0.8]))
    # crib geometry [D]: layers from the load; every layer has 10 sticks (1 m at 0.1 m pitch)
    area_floor = L * W
    crib_mass = load * area_floor / (N_ROWS * N_COLS)                     # kg per crib
    layers = max(1, round(crib_mass / (10 * STICK * STICK * LENGTH * 400.0)))   # sticks of 1.0 kg
    crib_h = layers * STICK
    stick_area = layers * 10 * 4 * STICK * LENGTH                          # m2 of stick surface
    block_area = LENGTH * LENGTH + 4 * LENGTH * crib_h                     # m2 of the solid block that stands for the crib
    mult = stick_area / block_area                                         # [D] area multiplier
    # moisture 10 % [G]: one layer made of wood and water; half the stick thickness, burning from all sides [A]
    api.add_entity(Surface(name="CRIB", layers=[Layer(material_id="WOOD", thickness=STICK / 2, mixture_ids=["WOOD", "WATER"], mixture_fractions=[0.9, 0.1])],
                           area_multiplier=round(mult, 3), color="BROWN"))
    api.add_entity(Reaction(name="WOODGAS", fuel="WOOD GAS", c=3.4, h=6.2, o=2.5, soot_yield=0.015, co_yield=0.004))    # [A]
    # cribs: 11 rows x 3 [G]; ignition of the three rear cribs together [G], by a short hot patch [A]
    api.add_entity(Surface(name="IGNITER", heat_release_rate=300.0, ramp_q="IGN_RAMP", color="RED"))
    api.add_entity(Ramp(name="IGN_RAMP", times=[0.0, 1.0, 60.0, 61.0], values=[0.0, 1.0, 1.0, 0.0]))
    for i in range(N_ROWS):
        xc = ROW_X0 + i * ROW_PITCH
        for j, yc in enumerate(COL_Y):
            api.add_entity(Obstruction(name=f"CRIB_{i + 1}_{j + 1}", x_min=xc - LENGTH / 2, x_max=xc + LENGTH / 2, y_min=yc - LENGTH / 2, y_max=yc + LENGTH / 2,
                                       z_min=0.0, z_max=crib_h, surface_ids=["CRIB"] * 3))
            if i == 0:
                api.add_entity(Vent(name=f"IGN_{j + 1}", x_min=xc - LENGTH / 2, x_max=xc + LENGTH / 2, y_min=yc - LENGTH / 2, y_max=yc + LENGTH / 2,
                                    z_min=crib_h, z_max=crib_h, surface_id="IGNITER"))
    # thermocouples [G]: 300 mm below the ceiling, along crib lines 2, 6 and 10, three per line (averaged in the validation)
    for line in (2, 6, 10):
        xc = ROW_X0 + (line - 1) * ROW_PITCH
        for j, yc in enumerate(COL_Y):
            api.add_entity(Device(name=f"TC_L{line}_{j + 1}", quantity="THERMOCOUPLE", xyz=(xc, yc, H - 0.3)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in TESTS:
        print(build(t, out))
