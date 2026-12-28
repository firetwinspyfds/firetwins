"""FM/SNL compartment fire experiments (FDS Validation Guide 3.29) built with the FireTwins API from the guide text, its test table and its drawing (read as an image).

Tags: [G] given in the guide, [F] read from the drawing, [D] derived, [A] assumed.
INDEPENDENCE: nothing of the reference inputs was seen except the 19 file names (FM_SNL_01 ... 17, 21, 22) in a directory listing.

Guide: enclosure 18.3 x 12.2 x 6.1 m [G/F]; 19 tests (1-17, 21, 22) with fuel, peak HRR, burner position, ventilation in air changes per hour, empty or furnished room [G];
a 4 minute t-squared growth to the peak, held 6 min (tests 4, 5) or 16 min (test 21) [G]; radiative fraction 0.35 [G]; burner 0.91 m across, 0.3 m above the floor [F];
6 supply vents 0.6 m square extending 1.2 m below the ceiling at x = 2.75, 8.84, 14.93 and y = 2.75, 8.84 [F]; exhaust vent 0.8 m x 1.8 m in the ceiling near the x = 0 end [F].
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction


def VentXB(name, surface_id, xb):
    """A vent from an XB tuple (Vent has x_min..z_max fields, not xb)."""
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])

# [G] test: (fuel, peak HRR kW, position, ACH, furnished)
TESTS = {1: ("PROPYLENE", 516, "Center", 10, 0), 2: ("PROPYLENE", 516, "Center", 10, 0), 3: ("PROPYLENE", 2000, "Center", 10, 0), 4: ("PROPYLENE", 516, "Center", 1, 0),
         5: ("PROPYLENE", 516, "Center", 10, 0), 6: ("N-HEPTANE", 500, "Wall", 1, 0), 7: ("PROPYLENE", 516, "Center", 1, 0), 8: ("PROPYLENE", 1000, "Center", 1, 0),
         9: ("PROPYLENE", 1000, "Center", 8, 0), 10: ("N-HEPTANE", 1000, "Wall", 4.4, 0), 11: ("METHANOL", 500, "Wall", 4.4, 0), 12: ("N-HEPTANE", 2000, "Wall", 4.4, 0),
         13: ("N-HEPTANE", 2000, "Wall", 8, 0), 14: ("METHANOL", 500, "Wall", 1, 0), 15: ("N-HEPTANE", 1000, "Wall", 1, 0), 16: ("N-HEPTANE", 500, "Corner", 1, 0),
         17: ("N-HEPTANE", 500, "Corner", 10, 0), 21: ("PROPYLENE", 500, "Cabinet", 1, 1), 22: ("PROPYLENE", 1000, "Cabinet", 1, 1)}
POS = {"Center": (12.19, 6.10), "Wall": (9.13, 11.75), "Corner": (17.78, 11.75), "Cabinet": (12.19, 6.10)}     # [F] ('Cabinet' position is not given: placed at the centre [A])
L, W, H = 18.3, 12.2, 6.1
DX = 0.2                         # [A]
R = 0.455                        # [F] 0.91 m diameter
ZB = 0.3                         # [F]
TAU = 240.0                      # [G] 4 minute t-squared growth
HOLD = {21: 960.0, 22: 960.0}    # [G] test 21 held 16 min; test 22 assumed the same [A]
EXH = (0.2, 1.0, 5.2, 7.0)       # [F]
SUP = [(x, y) for y in (2.75, 8.84) for x in (2.75, 8.84, 14.93)]


def build(test, out_dir):
    fuel, q, loc, ach, furn = TESTS[test]
    chid = f"FM_SNL_{test:02d}"
    api = FdsApi(); api.new(chid=chid, title=f"FM/SNL test {test}: {fuel.lower()} {q} kW, {loc.lower()}, {ach} ACH")
    api.meshes.add_mesh(ijk=(round(L / DX), round(W / DX), round(H / DX)), xb=(0, L, 0, W, 0, H), id="mesh")
    t_end = TAU + HOLD.get(test, 360.0) + 60.0                      # [A] 6 min hold after the ramp (tests 4, 5) assumed for all other tests
    api.set_timing(t_end=t_end)
    api.add_entity(Material(name="CONCRETE", density=2400.0, conductivity=1.6, specific_heat=0.75, emissivity=0.9))     # [A] not in the guide
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="CONCRETE", thickness=0.2)], color="GRAY"))
    api.set_default_surface("WALL") if hasattr(api, "set_default_surface") else None
    api.add_entity(Reaction(name=fuel, fuel=fuel, radiative_fraction=0.35))                                                  # [G]
    area = math.pi * R * R
    api.add_entity(Surface(name="BURNER", heat_release_rate=q / area, tau_q=-TAU, color="RED"))                              # [G] t-squared growth over TAU
    bx, by = POS[loc]
    api.add_entity(Obstruction(name="STAND", x_min=bx - R, x_max=bx + R, y_min=by - R, y_max=by + R, z_min=0.0, z_max=ZB, surface_ids=["WALL"] * 3))   # [A] block under the burner
    api.add_entity(Vent(name="BURNER", surface_id="BURNER", xyz=(bx, by, ZB), radius=R, x_min=bx - R, x_max=bx + R, y_min=by - R, y_max=by + R, z_min=ZB, z_max=ZB))
    vol = L * W * H
    flow = ach * vol / 3600.0                                      # [D] m3/s through the enclosure
    api.add_entity(Surface(name="SUPPLY", volume_flow=-flow / 6.0, color="BLUE"))
    api.add_entity(Surface(name="EXHAUST", volume_flow=flow, color="ORANGE"))
    for i, (sx, sy) in enumerate(SUP):
        api.add_entity(Obstruction(name=f"DIFFUSER_{i + 1}", x_min=sx - 0.3, x_max=sx + 0.3, y_min=sy - 0.3, y_max=sy + 0.3, z_min=H - 1.2, z_max=H, surface_ids=["WALL"] * 3))   # [F]
        api.add_entity(VentXB(name=f"SUPPLY_{i + 1}", surface_id="SUPPLY", xb=(sx - 0.3, sx + 0.3, sy - 0.3, sy + 0.3, H - 1.2, H - 1.2)))
    api.add_entity(VentXB(name="EXHAUST", surface_id="EXHAUST", xb=(EXH[0], EXH[1], EXH[2], EXH[3], H, H)))
    for i, (tx, ty) in enumerate(((4.6, 3.0), (9.1, 6.1), (13.7, 9.2))):                              # [A] three vertical thermocouple trees (sectors)
        for k in range(12):
            api.add_entity(Device(name=f"TC_{i + 1}_{k + 1}", quantity="THERMOCOUPLE", xyz=(tx, ty, 0.5 * (k + 1))))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in TESTS:
        build(t, out)
