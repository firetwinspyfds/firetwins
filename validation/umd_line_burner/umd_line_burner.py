"""UMD Line Burner (FDS Validation Guide 3.97) built with the FireTwins API from the guide text and its drawing (read as an image).

Tags: [G] given in the guide, [F] read from the drawing, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 6 file names (methane/propane x 1.25 cm, 0.625 cm, 0.3125 cm) were seen, in a directory listing.

Guide: fuel port 5 cm x 50 cm, methane 1.00 g/s or propane 1.08 g/s (about 50 kW) [G]; oxidizer port 50 cm x 75 cm, co-flow 75 g/s [G]; 5 mm tall, 5 cm wide ceramic board around the fuel port, top 10 mm below the fuel port lip [G];
80 s run, nitrogen added to the co-flow from 10 s, linearly lowering O2 to 10 % at 80 s [G]; two-step reaction with 2/3 of the carbon to CO and 1/3 to soot [G];
critical flame temperature 1507 C (methane), 1447 C (propane); auto-ignition 540 C and 450 C [G]; cell sizes 12.5, 6.25, 3.125 mm [G];
radiometer 100 cm from the burner centre, 18 cm above the fuel port; thermocouple array on the flame centreline, 50 um beads [G]; profiles at 12.5 cm and 25 cm above the burner [G].
Drawing: burner block 70 cm x 95 cm x 100 cm, oxidizer port 50 x 75 cm, ceramic board 15 x 60 cm, honeycomb 15 mm below the burner lip [F].
Not in the guide [A]: domain size and the mesh division, how the N2 is injected, the pilot volume, thermocouple heights, outputs.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction, Species
from pyfds.domain.model.physics import Ramp

FUELS = {
    "methane": dict(fuel="METHANE", mdot=1.00e-3, cft=1507.0, ait=540.0),
    "propane": dict(fuel="PROPANE", mdot=1.08e-3, cft=1447.0, ait=450.0),
}
CELL = {"1p25cm": 0.0125, "p625cm": 0.00625, "p3125cm": 0.003125}
FW, FL = 0.05, 0.50                   # [G] fuel port
OW, OL = 0.50, 0.75                   # [G] oxidizer port
BX, BY, BZ = 0.70, 0.95, 1.00         # [F] burner block


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


def build(fuel, tag, out_dir):
    f = FUELS[fuel]; dx = CELL[tag]
    chid = f"{fuel}_dx_{tag}"
    X, Y, Zt = 2.2, 1.0, 0.6          # [A] domain (m) above the burner top: centred on the burner, 0.6 m high
    # burner block 0.7 x 0.95 x 1.0: only its top is modelled; the top is at z = 0
    zb = 0.0
    n = lambda L: max(2, int(round(L / dx)))
    api = FdsApi(); api.new(chid=chid, title=f"UMD line burner, {fuel}, {dx * 1000:g} mm cells")
    api.meshes.add_mesh(ijk=(n(X), n(Y), n(Zt)), xb=(-X / 2, X / 2, -Y / 2, Y / 2, -0.1, Zt - 0.1), id="mesh")
    api.set_timing(t_end=80.0)                                                       # [G]
    api.add_entity(Reaction(name=fuel.upper(), fuel=f["fuel"], n_simple_chemistry_reactions=2, soot_yield=0.0, critical_flame_temperature=f["cft"],
                            auto_ignition_temperature=f["ait"], radiative_fraction=0.3))                       # [G] two-step, CFT, AIT; [A] radiative fraction left near default
    api.add_entity(Material(name="BLOCK", density=1000.0, conductivity=0.1, specific_heat=1.0, emissivity=0.9))   # [A]
    api.add_entity(Surface(name="BLOCK", layers=[Layer(material_id="BLOCK", thickness=0.05)], backing="INSULATED", color="GRAY"))   # [A]
    api.add_entity(Surface(name="FUEL", mass_flux_total=f["mdot"] / (FW * FL), spec_id_surf=[f["fuel"]], tmp_front=25.0, color="RED"))     # [G]/[D] mass flux over the 5 x 50 cm port
    area_ox = OW * OL - FW * FL
    # [G] nitrogen is added from 10 s, lowering the oxidizer O2 mole fraction from air (0.21) to 0.10 at 80 s; [D] as mass fractions of the O2 + N2 mixture
    api.add_entity(Species(name="NITROGEN")); api.add_entity(Species(name="OXYGEN"))
    api.add_entity(Ramp(name="O2_RAMP", times=[0.0, 10.0, 80.0], values=[1.0, 1.0, round(0.1127 / 0.233, 5)]))
    api.add_entity(Ramp(name="N2_RAMP", times=[0.0, 10.0, 80.0], values=[1.0, 1.0, round(0.8873 / 0.767, 5)]))
    api.add_entity(Surface(name="OXIDIZER", mass_fluxes=[75.0e-3 / area_ox * 0.233, 75.0e-3 / area_ox * 0.767], spec_id_surf=["OXYGEN", "NITROGEN"], ramp_mf="O2_RAMP,N2_RAMP", color="BLUE"))   # [G]/[D] 75 g/s over the oxidizer port less the fuel port
    api.add_entity(Obstruction(name="BURNER", x_min=-BX / 2, x_max=BX / 2, y_min=-BY / 2, y_max=BY / 2, z_min=-0.1, z_max=zb, surface_ids=["BLOCK"] * 3))   # [F] top 10 cm modelled
    api.add_entity(Obstruction(name="BOARD", x_min=-0.075, x_max=0.075, y_min=-0.30, y_max=0.30, z_min=zb, z_max=zb + 0.005, surface_ids=["BLOCK"] * 3))     # [G]/[F] 5 mm tall board
    api.add_entity(VentXB(name="OXIDIZER", surface_id="OXIDIZER", xb=(-OW / 2, OW / 2, -OL / 2, OL / 2, zb, zb)))     # [G]
    api.add_entity(VentXB(name="FUEL", surface_id="FUEL", xb=(-FW / 2, FW / 2, -FL / 2, FL / 2, zb + 0.005, zb + 0.005)))   # [G] port lip above the board
    for nm, xb in (("XMIN", (-X / 2, -X / 2, -Y / 2, Y / 2, zb, Zt - 0.1)), ("XMAX", (X / 2, X / 2, -Y / 2, Y / 2, zb, Zt - 0.1)),
                   ("YMIN", (-X / 2, X / 2, -Y / 2, -Y / 2, zb, Zt - 0.1)), ("YMAX", (-X / 2, X / 2, Y / 2, Y / 2, zb, Zt - 0.1)), ("TOP", (-X / 2, X / 2, -Y / 2, Y / 2, Zt - 0.1, Zt - 0.1))):
        api.add_entity(VentXB(name="OPEN_" + nm, surface_id="OPEN", xb=xb))                                    # [A]
    api.add_entity(Device(name="RADIOMETER", quantity="RADIATIVE HEAT FLUX GAS", xyz=(1.0, 0.0, zb + 0.18), orientation=(-1.0, 0.0, 0.0)))   # [G]
    for i, z in enumerate((0.0125, 0.025, 0.05, 0.10, 0.15, 0.20, 0.25)):                                       # [G] profiles at 12.5 and 25 cm; [A] other heights
        api.add_entity(Device(name=f"TC_{i + 1}", quantity="THERMOCOUPLE", xyz=(0.0, 0.0, zb + z), diameter=50e-6))
    for z in (0.125, 0.25):                                                                                      # [G]
        api.add_entity(Device(name=f"O2_{int(z * 1000)}MM", quantity="VOLUME FRACTION", spec_id="OXYGEN", xyz=(0.0, 0.0, zb + z)))
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for fu in FUELS:
        for t in CELL:
            print(build(fu, t, out))
