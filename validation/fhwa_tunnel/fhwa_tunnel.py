"""FHWA/IFAB tunnel sprinkler experiments (FDS Validation Guide 3.24) built with the FireTwins API from the guide text, its test table and its two sketches (read as images).

Tags: [G] given in the guide, [F] read from the sketches, [D] derived, [A] assumed.
INDEPENDENCE: nothing of the reference inputs was seen except the 11 test names and the names mesh.txt, nozzle_a.txt, nozzle_b.txt and output.txt in a directory listing.

Guide: tunnel 12 m long, 2.5 m wide, 1.25 m high, cement-board lining [G]; cubic 5 cm grid [G]; longitudinal air flow set by fans [G]; pan of 0.3 or 0.5 m2 [G, not stated per test];
steel box 1.1 m wide, 0.68 m tall, 1.1 m long, closed front, back and top [G]; nozzle A: one pendent sprinkler above the fire, 5.75 m from the inlet, median drop 1.1 mm, 49.9 L/min [G, F];
nozzle B: eight nozzles in two staggered rows of four, first at 2.28 m, 1.56 m apart, median drop 0.28 mm, 4.9 L/min each [G, F]; test table with fuel, HRR, velocity, nozzle and activation [G].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction, Particle, Prop, Control, Species


def VentXB(name, surface_id, xb):
    """A vent from an XB tuple (Vent has x_min..z_max fields, not xb)."""
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])

# [G] test: (fuel, HRR MW, velocity m/s, nozzle, activation s)
TESTS = {"IFAB-07": ("N-HEPTANE", 3.0, 1.2, None, None), "IFAB-08": ("N-HEPTANE", 1.3, 1.0, "B", 400), "IFAB-09": ("N-HEPTANE", 1.2, 1.0, "B", 400),
         "IFAB-10": ("N-HEPTANE", 0.9, 1.1, "A", 340), "IFAB-11": ("DIESEL", 0.6, 1.1, "A", 340), "IFAB-13": ("DIESEL", 1.0, 1.0, "B", 320),
         "IFAB-14": ("DIESEL", 1.4, 1.3, "B", 390), "IFAB-15": ("DIESEL", 1.9, 1.3, "B", 420), "IFAB-19": ("DIESEL", 2.0, 1.2, "B", 360),
         "IFAB-22": ("DIESEL", 1.0, 1.2, None, None), "IFAB-24": ("DIESEL", 1.8, 1.3, None, None)}
L, W, H = 12.0, 2.5, 1.25
DX = 0.05                                    # [G]
XF = 5.75                                    # [F] fire under nozzle A
T_END = 600.0                                # [A]
RAMP_S = 60.0                                # [A] time to reach the nominal fire size


def build(tid, out_dir):
    fuel, q, u, noz, t_act = TESTS[tid]
    api = FdsApi(); api.new(chid=tid, title=f"FHWA/IFAB tunnel test {tid}: {fuel.lower()} {q} MW, {u} m/s, nozzle {noz or 'none'}")
    api.meshes.add_mesh(ijk=(round(L / DX), round(W / DX), round(H / DX)), xb=(0, L, 0, W, 0, H), id="mesh")
    api.set_timing(t_end=T_END)
    api.add_entity(Material(name="CEMENT BOARD", density=1150.0, conductivity=0.25, specific_heat=1.0, emissivity=0.9))        # [A] not in the guide
    api.add_entity(Surface(name="LINING", layers=[Layer(material_id="CEMENT BOARD", thickness=0.0125)], color="GRAY"))
    api.add_entity(Surface(name="INLET", velocity=-u, color="BLUE"))                                                          # [G] bulk velocity; the measured profile is not reproduced
    api.add_entity(VentXB(name="INLET", surface_id="INLET", xb=(0, 0, 0, W, 0, H)))
    api.add_entity(VentXB(name="OUTLET", surface_id="OPEN", xb=(L, L, 0, W, 0, H)))
    for nm, xb in (("FLOOR", (0, L, 0, W, 0, 0)), ("CEILING", (0, L, 0, W, H, H)), ("WALL_S", (0, L, 0, 0, 0, H)), ("WALL_N", (0, L, W, W, 0, H))):
        api.add_entity(Obstruction(name=nm, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["LINING"] * 3))
    api.add_entity(Reaction(name=fuel, fuel=fuel) if fuel != "DIESEL" else Reaction(name=fuel, c=12, h=26))                  # diesel as dodecane C12H26 [A] (FDS 6.10.1 has no predefined N-DODECANE)
    area = 0.5 if q >= 1.0 else 0.3                                                                                            # [A] pan size per test is not stated
    side = area ** 0.5
    api.add_entity(Surface(name="PAN", heat_release_rate=q * 1000.0 / area, tau_q=RAMP_S, color="ORANGE"))
    yc = W / 2
    api.add_entity(Obstruction(name="PAN", x_min=XF - side / 2, x_max=XF + side / 2, y_min=yc - side / 2, y_max=yc + side / 2, z_min=0.0, z_max=0.1, surface_ids=["PAN", "LINING", "LINING"]))
    # steel box closed on the front, back and top, open on the sides [G]
    for nm, xb in (("BOX_TOP", (XF - 0.55, XF + 0.55, yc - 0.55, yc + 0.55, 0.68, 0.70)), ("BOX_FRONT", (XF - 0.55, XF - 0.53, yc - 0.55, yc + 0.55, 0.1, 0.68)),
                   ("BOX_BACK", (XF + 0.53, XF + 0.55, yc - 0.55, yc + 0.55, 0.1, 0.68))):
        api.add_entity(Obstruction(name=nm, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5], surface_ids=["LINING"] * 3))
    if noz:
        if noz == "A":
            d_mm, flow, pos = 1.1, 49.9, [(XF, yc)]
        else:
            d_mm, flow = 0.28, 4.9
            pos = [(2.28 + 1.56 * k, 0.83) for k in range(4)] + [(3.06 + 1.56 * k, 1.67) for k in range(4)]      # [F/A] two staggered rows
        api.add_entity(Species(name="WATER VAPOR"))                                                                         # evaporating droplets need the vapour species [D]
        api.add_entity(Particle(name="WATER DROPLETS", spec_id="WATER VAPOR", diameter=d_mm * 1000.0, color="BLUE", sampling_factor=1))      # [G] median volumetric diameter
        api.add_entity(Prop(name=f"NOZZLE_{noz}", part_id="WATER DROPLETS", flow_rate=flow, spray_angle=(0.0, 75.0), particle_velocity=10.0, offset=0.0))   # spray angle and speed [A]
        api.add_entity(Device(name="ACTIVATE", quantity="TIME", xyz=(0, 0, 0), setpoint=float(t_act)))
        api.add_entity(Control(name="NOZZLES ON", function_type="ANY", input_ids=["ACTIVATE"]))
        for i, (nx, ny) in enumerate(pos):
            api.add_entity(Device(name=f"NOZZLE_{i + 1}", prop_id=f"NOZZLE_{noz}", xyz=(nx, ny, H - 0.05), ior=-3, ctrl_id="NOZZLES ON"))
    for i, xt in enumerate((2.0, 4.0, 6.0, 7.5, 9.0, 11.0)):                                 # [A] thermocouples near the ceiling
        api.add_entity(Device(name=f"TC_{i + 1}", quantity="THERMOCOUPLE", xyz=(xt, yc, H - 0.1)))
    path = os.path.join(out_dir, tid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in TESTS:
        build(t, out)
