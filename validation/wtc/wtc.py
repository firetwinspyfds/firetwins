"""WTC spray burner experiments (FDS Validation Guide 3.110) built with the FireTwins API from the guide text and its drawing (read as an image).

Tags: [G] given in the guide, [F] read from the drawing, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 6 file names (WTC_01 ... WTC_06) were seen, in a directory listing.

Guide: compartment 7.02 m x 3.60 m x 3.82 m [F]; walls and ceiling of 2.54 cm marinite, density 737, conductivity 0.12, specific heat 1.17 kJ/kg/K at 93 C rising to 1.42 at 425 C and constant above [G];
steel flanges 0.64 cm thick, 7860 kg/m3, 0.45 kJ/kg/K [G]; two fuels: heptane blend C7H16 with soot yield 0.015 and radiative fraction 0.44, and a 40/60 toluene/heptane mixture taken as C7H12 with soot yield 0.114
and radiative fraction 0.39 [G]; heat release set to the measured value (not in the guide); spray burner from nozzle and droplet properties (not in the guide).
Drawing [F]: openings on both long walls (0.5 m wide windows 0.2 m apart, 0.7 m high, sill 0.28 m; a door 2.12 m high), burner pan 3.45-4.40 m, barrier wall at 1.80 m, steel column 2.62-3.02 m by 2.22-2.51 m,
two truss lines 1.21-5.81 m long at y = 1.10-1.28 and 1.58-1.76 m.
Not stated by the guide [A]: which of the 6 tests use which fuel and fire size (we build one input per fuel), the HRR curve, the opening x positions, heights of column, truss and barrier, nozzle, droplets, run time, cell size, SFRM.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction
from pyfds.domain.model.physics import Ramp

L, W, H = 7.02, 3.60, 3.82
FUELS = {"HEPTANE": dict(c=7, h=16, soot=0.015, qr=0.44), "TOLUENE_HEPTANE": dict(c=7, h=12, soot=0.114, qr=0.39)}


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


def build(fuel, out_dir):
    f = FUELS[fuel]
    chid = f"WTC_{fuel}"
    api = FdsApi(); api.new(chid=chid, title=f"WTC spray burner compartment, {fuel.lower().replace('_', '/')}")
    api.meshes.add_mesh(ijk=(70, 36, 38), xb=(0, L, 0, W, 0, H), id="mesh")                                # [A] 0.1 m cells
    api.set_timing(t_end=1800.0)                                                                           # [A]
    api.add_entity(Reaction(name=fuel, c=f["c"], h=f["h"], soot_yield=f["soot"], radiative_fraction=f["qr"]))      # [G]
    api.add_entity(Ramp(name="MC_RAMP", times=[93.0, 425.0], values=[1.17, 1.42]))                          # [G] specific heat against temperature
    api.add_entity(Material(name="MARINITE", density=737.0, conductivity=0.12, specific_heat_ramp="MC_RAMP", emissivity=0.9))   # [G]
    api.add_entity(Material(name="STEEL", density=7860.0, conductivity=45.8, specific_heat=0.45, emissivity=0.8))                # [G] density and specific heat; [A] conductivity
    api.add_entity(Surface(name="MARINITE", layers=[Layer(material_id="MARINITE", thickness=0.0254)], backing="EXPOSED", color="BEIGE"))   # [G]
    api.add_entity(Surface(name="STEEL", layers=[Layer(material_id="STEEL", thickness=0.0064)], backing="EXPOSED", color="GRAY"))          # [G]
    api.add_entity(Surface(name="FIRE", heat_release_rate=1000.0, ramp_q="FIRE_RAMP", color="ORANGE"))        # [A] a gas-like burner replaces the spray
    api.add_entity(Ramp(name="FIRE_RAMP", times=[0.0, 60.0, 900.0, 1200.0], values=[0.0, 1.0, 1.0, 0.0]))     # [A]
    # compartment walls, ceiling and floor of marinite: one slab per face, outside the mesh interior [G]
    t = 0.0254
    for nm, xb in (("FLOOR", (0, L, 0, W, 0, 0.0)), ("CEILING", (0, L, 0, W, H - t, H)), ("WALL_X0", (0, t, 0, W, 0, H)), ("WALL_X1", (L - t, L, 0, W, 0, H))):
        if xb[5] > xb[4]:
            api.add_entity(Obstruction(name=nm, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["MARINITE"] * 3))
    # long walls with openings: strips between and above the openings [F]; four 0.5 m windows with 0.2 m gaps from x = 0.9 m [A], and a door 0.9 m wide at x = 6.0 m [A]
    wins = [(0.9 + i * 0.7, 0.9 + i * 0.7 + 0.5) for i in range(4)]
    door = (6.0, 6.9)
    for side, (y0, y1) in (("FRONT", (0.0, t)), ("BACK", (W - t, W))):
        edges = sorted(wins + [door])
        x = 0.0
        for k, (a, b) in enumerate(edges):
            if a > x: api.add_entity(Obstruction(name=f"{side}_PIER_{k}", x_min=x, x_max=a, y_min=y0, y_max=y1, z_min=0, z_max=H, surface_ids=["MARINITE"] * 3))
            lo, hi = (0.0, 2.12) if (a, b) == door else (0.28, 0.98)
            if lo > 0: api.add_entity(Obstruction(name=f"{side}_SILL_{k}", x_min=a, x_max=b, y_min=y0, y_max=y1, z_min=0, z_max=lo, surface_ids=["MARINITE"] * 3))
            api.add_entity(Obstruction(name=f"{side}_HEAD_{k}", x_min=a, x_max=b, y_min=y0, y_max=y1, z_min=hi, z_max=H, surface_ids=["MARINITE"] * 3))
            x = b
        if x < L: api.add_entity(Obstruction(name=f"{side}_PIER_END", x_min=x, x_max=L, y_min=y0, y_max=y1, z_min=0, z_max=H, surface_ids=["MARINITE"] * 3))
    api.add_entity(Obstruction(name="BARRIER", x_min=1.70, x_max=1.80, y_min=0.77, y_max=2.82, z_min=0, z_max=1.5, surface_ids=["MARINITE"] * 3))          # [F] position, [A] 1.5 m high
    api.add_entity(Obstruction(name="COLUMN", x_min=2.62, x_max=3.02, y_min=2.22, y_max=2.51, z_min=0, z_max=3.0, surface_ids=["STEEL"] * 3))              # [F], [A] 3 m high
    for nm, (ya, yb) in (("TRUSS_1", (1.10, 1.28)), ("TRUSS_2", (1.58, 1.76))):
        api.add_entity(Obstruction(name=nm, x_min=1.21, x_max=5.81, y_min=ya, y_max=yb, z_min=2.4, z_max=2.5, surface_ids=["STEEL"] * 3))               # [F], [A] 2.4 m up
    api.add_entity(Obstruction(name="PAN", x_min=3.45, x_max=4.40, y_min=0.77, y_max=2.82, z_min=0, z_max=0.15, surface_ids=["INERT", "INERT", "INERT"]))  # [F], [A] 0.15 m high
    api.add_entity(VentXB(name="FIRE", surface_id="FIRE", xb=(3.45, 4.40, 0.77, 2.82, 0.15, 0.15)))                                                       # [F]
    for i, (x, y) in enumerate(((2.8, 2.0), (4.5, 1.8), (6.5, 1.8))):                                                                                   # [A] gas temperatures
        for j in range(5):
            api.add_entity(Device(name=f"TC_{i + 1}_{j + 1}", quantity="THERMOCOUPLE", xyz=(x, y, 0.8 + j * 0.7)))
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for k in FUELS: print(build(k, out))
