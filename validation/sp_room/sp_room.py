"""SP plate thermometer compartment experiments, 2015 series (FDS Validation Guide 3.86, part) built with the FireTwins API from the guide text.

Tags: [G] given in the guide, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only file names were seen, in a directory listing: the 12 names SP_Room_A1-A5, B1-B2, C1-C3, D1-D2 (the guide says only 12 tests in 4 series; how many are in each series comes from the listing).
The file contents were opened only after generation, for the diff.

Guide: compartment 2.7 m long, 1.8 m wide, 1.8 m tall, single door 0.6 m x 1.5 m centred on one short wall [G]; plate thermometers on the walls [G]; four wall linings: A = 10 cm light concrete block,
B = 5 cm insulation backed by 3 mm steel, C = uninsulated 3 mm steel, D = 3 mm steel backed by 5 cm insulation [G]; propane burner 0.3 m x 0.3 m in the room centre (A3: centred on the back wall) [G];
HRR 1000 kW, except A2 and C1 at 500 kW and A4 and C3 ramped linearly to 1250 kW [G].
Not in the guide [A]: material properties, burner height, ramp time, domain around the room, cell size, run time, plate thermometer positions.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction
from pyfds.domain.model.physics import Ramp

TESTS = ["A1", "A2", "A3", "A4", "A5", "B1", "B2", "C1", "C2", "C3", "D1", "D2"]
HRR = {"A2": 500.0, "C1": 500.0}
RAMPED = {"A4": 1250.0, "C3": 1250.0}
L, W, H = 2.7, 1.8, 1.8
LINING = {"A": [("CONCRETE", 0.10)], "B": [("INSULATION", 0.05), ("STEEL", 0.003)], "C": [("STEEL", 0.003)], "D": [("STEEL", 0.003), ("INSULATION", 0.05)]}   # [G] inside to outside


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


def build(test, out_dir):
    series = test[0]
    api = FdsApi(); api.new(chid=f"SP_Room_{test}", title=f"SP plate thermometer compartment, test {test}")
    dx = 0.1; t = 0.1                                                           # [A]
    X0, X1, Y0, Y1, ZT = -1.5, L + t + 1.0, -1.0, W + 1.0, H + 1.0
    api.meshes.add_mesh(ijk=(round((X1 - X0) / dx), round((Y1 - Y0) / dx), round(ZT / dx)), xb=(X0, X1, Y0, Y1, 0.0, ZT), id="mesh")
    api.set_timing(t_end=1200.0)                                                # [A]
    api.add_entity(Reaction(name="PROPANE", fuel="PROPANE"))                    # [G] propane
    api.add_entity(Material(name="CONCRETE", density=600.0, conductivity=0.2, specific_heat=1.0, emissivity=0.9))       # [A] light block (density from the 2008 series)
    api.add_entity(Material(name="INSULATION", density=128.0, conductivity=0.05, specific_heat=0.9, emissivity=0.9))     # [A]
    api.add_entity(Material(name="STEEL", density=7850.0, conductivity=45.8, specific_heat=0.46, emissivity=0.8))        # [A]
    api.add_entity(Surface(name="LINING", layers=[Layer(material_id=m, thickness=th) for m, th in LINING[series]], backing="EXPOSED", color="GRAY"))   # [G]
    for nm, xb in (("CEILING", (0, L, 0, W, H, H + t)), ("BACK", (L, L + t, 0, W, 0, H + t)), ("SIDE_Y0", (0, L, -t, 0, 0, H + t)), ("SIDE_Y1", (0, L, W, W + t, 0, H + t))):
        api.add_entity(Obstruction(name=nm, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["LINING"] * 3))
    y0, y1 = (W - 0.6) / 2, (W + 0.6) / 2                                       # [G] door centred on the front short wall
    api.add_entity(Obstruction(name="FRONT_LEFT", x_min=-t, x_max=0, y_min=0, y_max=y0, z_min=0, z_max=H + t, surface_ids=["LINING"] * 3))
    api.add_entity(Obstruction(name="FRONT_RIGHT", x_min=-t, x_max=0, y_min=y1, y_max=W, z_min=0, z_max=H + t, surface_ids=["LINING"] * 3))
    api.add_entity(Obstruction(name="FRONT_HEAD", x_min=-t, x_max=0, y_min=y0, y_max=y1, z_min=1.5, z_max=H + t, surface_ids=["LINING"] * 3))
    if test in RAMPED:
        api.add_entity(Ramp(name="HRR", times=[0.0, 600.0], values=[0.0, 1.0]))       # [G] linear ramp, [A] over 600 s
        q = RAMPED[test]
    else:
        api.add_entity(Ramp(name="HRR", times=[0.0, 1.0], values=[1.0, 1.0]))
        q = HRR.get(test, 1000.0)
    side = 0.3
    api.add_entity(Surface(name="BURNER", heat_release_rate=q / side ** 2, ramp_q="HRR", color="ORANGE"))
    xc = L - side / 2 - 0.0 if test == "A3" else L / 2                           # [G] A3 against the back wall, others at the centre
    xb = (xc - side / 2, xc + side / 2, W / 2 - side / 2, W / 2 + side / 2)
    api.add_entity(Obstruction(name="BURNER", x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=0.0, z_max=0.3, surface_ids=["INERT"] * 3))   # [A] 0.3 m high
    api.add_entity(VentXB(name="FIRE", surface_id="BURNER", xb=xb + (0.3, 0.3)))
    for nm, (x, y, z, ior) in {"PT_BACK": (L - 0.01, W / 2, 1.5, -1), "PT_SIDE": (1.35, 0.01, 1.5, 2), "PT_CEILING": (1.35, W / 2, H - 0.01, -3)}.items():   # [A]
        api.add_entity(Device(name=nm, quantity="ADIABATIC SURFACE TEMPERATURE", xyz=(x, y, z), ior=ior))
    p = os.path.join(out_dir, f"SP_Room_{test}.fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t_ in TESTS: build(t_, out)
    print(len(TESTS), "files")
