"""UMD SBI experiment (FDS Validation Guide 3.98) built with the FireTwins API from the guide text and its figure (read as an image).

Tags: [G] given in the guide, [F] read from the figure, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 3 file names (UMD_SBI_1_cm, _2_cm, _4_cm) were seen, in a directory listing; they give the cell sizes.

Guide: two perpendicular black PMMA panels 50 cm wide, 5.8 mm thick, 146 cm tall on 1.27 cm Marinite I board, 60 cm wide [G]; triangular propane sandbox burner, side 25 cm, 3.5 cm tall, 4 cm from both panels,
30 kW sustained [G]; burner turned off when the HRR exceeds 300 kW [G]; U-channel separation 4 cm, burner stand 15 cm above floor, hood 200 cm square at 160 cm [F].
Not in the guide [A]: PMMA and Marinite properties (the guide cites a paper), the pyrolysis model, the reaction, run time, domain.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction, Slice, Control

PW, PT, PH, MT = 0.50, 0.0058, 1.46, 0.0127       # [G]
Z0 = 0.15                                          # [F] panels start 15 cm above the floor stand
SIDE, BH, GAP = 0.25, 0.035, 0.04                  # [G]


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


def build(dx_cm, out_dir):
    dx = dx_cm / 100.0
    chid = f"UMD_SBI_{dx_cm}_cm"
    X, Y, Z = 1.2, 1.2, 2.0                        # [A] domain around the corner
    n = lambda a, b: max(2, int(round((b - a) / dx)))
    api = FdsApi(); api.new(chid=chid, title=f"UMD SBI corner flame spread, {dx_cm} cm cells")
    api.meshes.add_mesh(ijk=(n(0, X), n(0, Y), n(0, Z)), xb=(0, X, 0, Y, 0, Z), id="mesh")
    api.set_timing(t_end=900.0)                    # [A]
    api.add_entity(Reaction(name="PROPANE", fuel="PROPANE", soot_yield=0.01, radiative_fraction=0.3))     # [A] propane burner and PMMA smoke handled as propane
    api.add_entity(Material(name="MARINITE", density=737.0, conductivity=0.12, specific_heat=1.2, emissivity=0.9))   # [A]
    api.add_entity(Material(name="PMMA", density=1190.0, conductivity=0.2, specific_heat=2.1, emissivity=0.9, n_reactions=1, a=8.5e12, e=1.88e5, heat_of_reaction=900.0))   # [A]
    api.add_entity(Surface(name="PANEL", layers=[Layer(material_id="PMMA", thickness=PT), Layer(material_id="MARINITE", thickness=MT)], backing="INSULATED", color="BLACK"))   # [G]
    api.add_entity(Surface(name="STAND", layers=[Layer(material_id="MARINITE", thickness=MT)], backing="INSULATED", color="GRAY"))
    api.add_entity(Surface(name="BURNER", heat_release_rate=30.0 / (SIDE * SIDE / 2), color="RED"))      # [G]/[D] 30 kW over the triangular top
    api.add_entity(Obstruction(name="STAND", x_min=0, x_max=PW + 0.1, y_min=0, y_max=PW + 0.1, z_min=0.0, z_max=Z0, surface_ids=["STAND"] * 3))     # [F]
    api.add_entity(Obstruction(name="PANEL_X", x_min=0.0, x_max=PW, y_min=0.0, y_max=PT + MT, z_min=Z0, z_max=Z0 + PH, surface_ids=["INERT", "INERT", "INERT", "INERT", "PANEL", "INERT"]))   # [A]
    api.add_entity(Obstruction(name="PANEL_Y", x_min=0.0, x_max=PT + MT, y_min=0.0, y_max=PW, z_min=Z0, z_max=Z0 + PH, surface_ids=["INERT", "PANEL", "INERT", "INERT", "INERT", "INERT"]))   # [A]
    api.add_entity(Control(name="BURNER_ON", function_type="ANY", input_ids=["HRR_OFF"], initial_state=True, latch=True))   # [G] burner on until the HRR device trips
    for i in range(int(SIDE / dx) + 1):             # triangular burner, 4 cm from both panels, stepped on the grid [A]
        w = SIDE - i * dx
        if w <= 0: break
        xb = (PT + MT + GAP, PT + MT + GAP + w, PT + MT + GAP + i * dx, PT + MT + GAP + (i + 1) * dx)
        api.add_entity(Obstruction(name=f"BURNER_{i}", x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=Z0, z_max=Z0 + BH, surface_ids=["INERT"] * 3))    # [A]
        api.add_entity(VentXB(name=f"BURNER_TOP_{i}", surface_id="BURNER", xb=xb + (Z0 + BH, Z0 + BH)).model_copy(update={"ctrl_id": "BURNER_ON"}))   # [G] fire surface on top, off when the 300 kW device trips
    api.add_entity(Device(name="HRR_OFF", quantity="HRR", xb=(0, X, 0, Y, 0, Z), setpoint=300.0))            # [G] burner off at 300 kW
    for nm, xb in (("XMAX", (X, X, 0, Y, 0, Z)), ("YMAX", (0, X, Y, Y, 0, Z)), ("TOP", (0, X, 0, Y, Z, Z))):
        api.add_entity(VentXB(name="OPEN_" + nm, surface_id="OPEN", xb=xb))                               # [A]
    for j, y in enumerate((0.10, 0.30, 0.50, 0.70, 0.90, 1.10)):                                            # [F] heat flux gauges along the height
        api.add_entity(Device(name=f"HF_Y{int(y * 100):03d}", quantity="GAUGE HEAT FLUX", xyz=(0.05, PT + MT, Z0 + y), ior=2, surf_id="PANEL"))
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for c in (1, 2, 4):
        print(build(c, out))
