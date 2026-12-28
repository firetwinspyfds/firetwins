"""BRE spray test for radiation attenuation (FDS Validation Guide 3.10) built with the FireTwins API from the guide text only.

Tags: [G] given in the guide, [D] derived from guide data, [A] an assumption: the guide does not give it.
INDEPENDENCE: no reference input, template or generator was opened. The 24 reference FILE NAMES (BRE_Spray_A_1 ... D_8) were seen in a directory
listing; the reading nozzle A/B/D x pressure step 1-8 is an inference [A] used for naming only.

Guide: radiant panel 1 m x 1 m at 900 C; panel to nozzle 2 m horizontally, to the gauge 4 m; nozzle 0.24 m above the panel's upper edge; the heat flux gauge on
the line through the panel centre; three full-cone hydraulic nozzles A, B, D with opening angles between 90 and 108 degrees, at eight pressures; droplet
speed v = 0.9 sqrt(2P/rho) [G]; median diameter d_m proportional to p^(-1/3), the constant fitted to PDPA measurements 1 m below the nozzle (the constant and
the pressures are not in the guide).
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Obstruction, Vent, Device, Particle, Species

PANEL, T_PANEL = 1.0, 900.0               # [G] m, C
X_PANEL, X_NOZ, X_GAUGE = 0.0, 2.0, 4.0   # [G] panel, nozzle and gauge positions along x
Z_PANEL0 = 0.5                            # [A] height of the panel's lower edge
Z_NOZ = Z_PANEL0 + PANEL + 0.24           # [G] 0.24 m above the upper edge
Z_GAUGE = Z_PANEL0 + PANEL / 2            # [G] on the line through the panel centre
DX = 0.1                                  # [A]
T_END = 60.0                              # [A]
RHO = 1000.0
PRESSURES_BAR = (1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0)   # [A] eight pressures: the values are not in the guide
# [G] full-cone, opening angle 90-108 degrees; the value per nozzle is [A]. K: flow = K sqrt(P) [A]; D43_AT_1BAR: diameter constant [A]
NOZZLES = {"A": dict(angle=90.0, k=5.0, d1=600.0), "B": dict(angle=99.0, k=8.0, d1=800.0), "D": dict(angle=108.0, k=12.0, d1=1000.0)}


def build(nozzle, step, out_dir, t_end=T_END):
    nz = NOZZLES[nozzle]
    p_bar = PRESSURES_BAR[step - 1]
    p_pa = p_bar * 1.0e5
    v = 0.9 * math.sqrt(2.0 * p_pa / RHO)                        # [G] initial droplet speed
    dm = nz["d1"] * p_bar ** (-1.0 / 3.0)                        # [G] scaling d_m ~ p^(-1/3); constant [A], micrometres
    flow = nz["k"] * math.sqrt(p_bar)                            # [A] L/min
    chid = f"BRE_Spray_{nozzle}_{step}"
    api = FdsApi(); api.new(chid=chid, title=f"BRE spray radiation attenuation, nozzle {nozzle}, {p_bar:g} bar")
    P = api.project
    api.meshes.add_mesh(ijk=(round(5.0 / DX), round(3.0 / DX), round(2.8 / DX)), xb=(-0.5, 4.5, -1.5, 1.5, 0.0, 2.8), id="domain")
    api.set_timing(t_end=t_end)
    api.add_entity(Surface(name="PANEL", tmp_front=T_PANEL, emissivity=1.0, color="RED"))      # [G] 900 C radiant panel
    api.add_entity(Obstruction(name="PANEL", x_min=X_PANEL - DX, x_max=X_PANEL, y_min=-PANEL / 2, y_max=PANEL / 2, z_min=Z_PANEL0, z_max=Z_PANEL0 + PANEL,
                               surface_ids=["INERT", "INERT", "INERT"]))
    api.add_entity(Vent(name="PANEL_FACE", x_min=X_PANEL, x_max=X_PANEL, y_min=-PANEL / 2, y_max=PANEL / 2, z_min=Z_PANEL0, z_max=Z_PANEL0 + PANEL, surface_id="PANEL"))
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX", "ZMIN"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    api.add_entity(Species(name="WATER VAPOR"))                                                                  # [A] the droplets evaporate to the predefined water vapour species
    api.add_entity(Particle(name="WATER DROPLETS", spec_id="WATER VAPOR", diameter=dm, color="BLUE"))
    api.props.add_prop(name=f"NOZZLE_{nozzle}", part_id="WATER DROPLETS", flow_rate=flow, particle_velocity=v, spray_angle=(0.0, nz["angle"] / 2.0),
                       operating_pressure=p_bar, quantity=None)
    api.devices.add_sprinkler([X_NOZ, 0.0, Z_NOZ], prop_id=f"NOZZLE_{nozzle}", id="NOZZLE", initial_state=True)
    # [G] the radiative heat flux is measured by a gauge on the line through the panel centre, 4 m from the panel
    api.add_entity(Device(name="GAUGE", quantity="RADIATIVE HEAT FLUX GAS", xyz=(X_GAUGE, 0.0, Z_GAUGE), orientation=(-1.0, 0.0, 0.0)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for n in NOZZLES:
        for s in range(1, 9):
            print(build(n, s, out))
