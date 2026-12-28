"""VTT large hall tests (FDS Validation Guide 3.106) built with the FireTwins API from the guide text and its drawing (read as an image).

Tags: [G] given in the guide, [F] read from the drawing, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 3 file names (VTT_01, VTT_02, VTT_03) were seen, in a directory listing.

Guide: hall 19 m high by 27 m long by 14 m wide with a sloped ceiling [G]; walls and ceiling 1 mm sheet metal on 5 cm mineral wool, concrete floor [G];
cases 1 and 2 closed with 2 m2 leakage spread over the envelope, case 3 doors open (0.8 m x 4 m, centres 9.3 m from the south wall) and exhaust 11 m3/s through a 1 m diameter duct
12 m above the floor, 10.5 m from the west wall [G]; heptane pool centre 16 m from the west wall and 7.4 m from the south wall, fuel surface 1 m above floor, pan 1.17 m (case 1) or 1.6 m (cases 2, 3) [G];
heat of combustion 44 600 kJ/kg, combustion efficiency 0.85, radiative fraction 0.35 [G]; fire size 2 to 4 MW [G].
Not in the guide [A]: the HRR curve of each case (only the 2 to 4 MW range is given), material properties, the roof profile (read from the drawing), run time, cell size, thermocouple positions.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction
from pyfds.domain.model.physics import Ramp

L, W, H = 27.0, 14.0, 19.0
EAVE, RIDGE_SIDE, RIDGE_W = 12.0, 17.1, 4.0       # [F/A] wall height, roof height where the ridge box starts, width of the ridge box
DX = 0.5                                          # [A]
HOC, CHI_COMB, QR = 44600.0, 0.85, 0.35           # [G]
CASES = {1: dict(d=1.17, q=2000.0), 2: dict(d=1.6, q=3000.0), 3: dict(d=1.6, q=4000.0)}   # [G] pan, [A] HRR within the 2 to 4 MW range


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


def build(case, out_dir):
    c = CASES[case]
    chid = f"VTT_{case:02d}"
    api = FdsApi(); api.new(chid=chid, title=f"VTT large hall test, case {case}")
    api.meshes.add_mesh(ijk=(int(L / DX), int(W / DX), int(H / DX)), xb=(0, L, 0, W, 0, H), id="mesh")
    api.set_timing(t_end=600.0)                                                                       # [A]
    api.add_entity(Material(name="SHEET_METAL", density=7850.0, conductivity=45.0, specific_heat=0.46, emissivity=0.8))      # [A]
    api.add_entity(Material(name="MINERAL_WOOL", density=100.0, conductivity=0.04, specific_heat=0.84, emissivity=0.9))     # [A]
    api.add_entity(Material(name="CONCRETE", density=2300.0, conductivity=1.8, specific_heat=1.0, emissivity=0.9))          # [A]
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="SHEET_METAL", thickness=0.001), Layer(material_id="MINERAL_WOOL", thickness=0.05)], backing="EXPOSED", color="GRAY"))   # [G]
    api.add_entity(Surface(name="FLOOR", layers=[Layer(material_id="CONCRETE", thickness=0.2)], backing="EXPOSED", color="GRAY"))      # [G]/[A] thickness
    api.add_entity(Reaction(name="HEPTANE", fuel="N-HEPTANE", heat_of_combustion=HOC * CHI_COMB, soot_yield=0.037, radiative_fraction=QR))   # [G]
    # roof: solid above the sloping roof on each side of the ridge box [F/A]
    step = 0.5
    for side in (0, 1):
        for i in range(int((W - RIDGE_W) / 2 / step)):
            y0 = i * step if side == 0 else W - (i + 1) * step
            yc = (i + 0.5) * step
            zr = EAVE + (RIDGE_SIDE - EAVE) * yc / ((W - RIDGE_W) / 2)
            api.add_entity(Obstruction(name=f"ROOF_{side}_{i}", x_min=0, x_max=L, y_min=y0, y_max=y0 + step, z_min=zr, z_max=H, surface_ids=["WALL"] * 3))
    q_ramp = [0.0, 60.0, 600.0]
    api.add_entity(Ramp(name="HRR", times=q_ramp, values=[0.0, 1.0, 1.0]))
    area = math.pi * (c["d"] / 2) ** 2
    api.add_entity(Surface(name="POOL", heat_release_rate=c["q"] / area, ramp_q="HRR", color="ORANGE"))
    api.add_entity(Vent(name="POOL", surface_id="POOL", xyz=(16.0, 7.4, 1.0), radius=c["d"] / 2, x_min=16.0 - c["d"] / 2, x_max=16.0 + c["d"] / 2, y_min=7.4 - c["d"] / 2, y_max=7.4 + c["d"] / 2, z_min=1.0, z_max=1.0))          # [G] position and height
    api.add_entity(Obstruction(name="PAN", x_min=15.0, x_max=17.0, y_min=6.4, y_max=8.4, z_min=0.0, z_max=1.0, surface_ids=["WALL"] * 3))   # [A] stand under the pan
    api.add_entity(Obstruction(name="BLOCK_10M", x_min=1.2, x_max=6.2, y_min=9.7, y_max=12.5, z_min=0.0, z_max=10.0, surface_ids=["WALL"] * 3))   # [F]
    api.add_entity(Obstruction(name="BLOCK_4M", x_min=18.0, x_max=25.0, y_min=9.7, y_max=12.5, z_min=0.0, z_max=4.0, surface_ids=["WALL"] * 3))   # [F]
    if case == 3:
        api.add_entity(VentXB(name="DOOR_1", surface_id="OPEN", xb=(0.0, 0.0, 9.3 - 0.4, 9.3 + 0.4, 0.0, 4.0)))   # [G]
        api.add_entity(VentXB(name="DOOR_2", surface_id="OPEN", xb=(L, L, 9.3 - 0.4, 9.3 + 0.4, 0.0, 4.0)))
        api.add_entity(Surface(name="EXHAUST", volume_flow=11.0 / (math.pi * 0.25), color="BLUE"))          # [G] 11 m3/s through the 1 m duct
        api.add_entity(Obstruction(name="DUCT_STUB", x_min=10.5, x_max=11.5, y_min=6.5, y_max=7.5, z_min=11.5, z_max=12.5, surface_ids=["WALL"] * 3))   # [A]
        api.add_entity(Vent(name="DUCT", surface_id="EXHAUST", xyz=(10.5, 7.0, 12.0), radius=0.5, x_min=10.0, x_max=11.0, y_min=6.5, y_max=7.5, z_min=12.0, z_max=12.0, ior=-1))   # [G]/[A]
    for j, y in enumerate((3.0, 7.0, 11.0)):                                                              # [A] three vertical thermocouple arrays
        for k in range(10):
            api.add_entity(Device(name=f"TC_{j + 1}_{k + 1}", quantity="THERMOCOUPLE", xyz=(16.0 if j == 1 else 8.0, y, 1.0 + k * 1.8)))
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for k in CASES:
        print(build(k, out))
