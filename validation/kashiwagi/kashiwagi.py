"""Kashiwagi pine gasification (FDS Validation Guide 3.40) built with the FireTwins API from the guide text only.

Tags: [G] given in the guide, [D] derived, [A] an assumption the guide does not cover.
INDEPENDENCE: nothing of the reference inputs was seen except the file names (pine_N2_25_1C ... pine_21O2_40_1C, MATL.fds, a folder Build_Input_Files) in a
directory listing. Their names confirm the 3 oxygen levels x 2 fluxes; "1C" was not interpreted.

Guide: 3.8 cm pine cube irradiated at 25 or 40 kW/m2 in N2, 10.5 vol% O2 or air [G]; 5 % moisture by mass [G]; domain twice the block width (0.076 m), 16 cells
per side (0.00475 m) [G]; EXTERNAL_FLUX on the -x face [G]; lateral boundaries free slip, transparent, no convection [G]; bottom vent 0.005 m/s coflow at 30 C with the case's O2 [G];
top OPEN [G]; 16 radiation angles [G]; WALL_INCREMENT 1 [G]; run 900 s [G]; exposed face with convective length scale 0.038 m with blowing [G], backing EXPOSED [G],
STRETCH_FACTOR 1 [G]; properties of table 'thermo-physical' with k = k0 (T/300)^nk + gamma sigma T^3 and constant cp [G], reactions R1-R4 of the kinetics table [G].
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Species
from pyfds.domain.model.physics import Ramp, MaterialReaction

SIGMA = 5.67e-8
CASES = [(o2, name, q) for (o2, name) in ((0.0, "N2"), (0.105, "10p5O2"), (0.21, "21O2")) for q in (25, 40)]
BOX, BLOCK, N = 0.076, 0.038, 16          # [G]


def k_ramp(api, name, k0, nk, gamma):
    ts = [20, 100, 200, 300, 400, 500, 600, 800, 1000]                  # deg C, sampled points of the power law [D]
    vals = [k0 * ((t + 273.15) / 300.0) ** nk + gamma * SIGMA * (t + 273.15) ** 3 for t in ts]
    api.add_entity(Ramp(name=name, times=[float(t) for t in ts], values=vals))


def build(case, out_dir):
    x_o2, tag, flux = case
    chid = f"pine_{tag}_{flux}"
    api = FdsApi(); api.new(chid=chid, title=f"Kashiwagi pine gasification, {tag}, {flux} kW/m2")
    api.meshes.add_mesh(ijk=(N, N, N), xb=(0, BOX, 0, BOX, 0, BOX), id="mesh")
    api.set_timing(t_end=900.0)
    api.environment.set_ambient(temperature=30.0)                     # [G] ambient 30 C (the guide gives it for the coflow)
    api.sim.update("radiation", number_radiation_angles=16)           # [G]
    api.sim.update("time", wall_increment=1)                    # [G]
    # materials: moisture (R1), pine (R2, R3), char (R4), ash [G]
    k_ramp(api, "K_PINE", 0.176, 0.594, 0.0); k_ramp(api, "K_CHAR", 0.065, 0.435, 0.0033); k_ramp(api, "K_ASH", 0.058, 0.353, 0.0064)
    api.add_entity(Material(name="MOISTURE", density=1000.0, conductivity=0.062, specific_heat=4.18, emissivity=1.0,
                            reactions=[MaterialReaction(a=4.29e3, e=4.38e4, n_s=1.0, heat_of_reaction=2410.0)]))
    api.materials.set_extra("MOISTURE", "SPEC_ID(1,1)", "'WATER VAPOR'"); api.materials.set_extra("MOISTURE", "NU_SPEC(1,1)", 1.0)
    api.add_entity(Material(name="PINE", density=360.0, conductivity=0.5, conductivity_ramp="K_PINE", specific_heat=2.5, emissivity=1.0,
                            reactions=[MaterialReaction(a=1.0e6, e=1.05e5, n_s=1.0, heat_of_reaction=200.0),
                                       MaterialReaction(a=1.1e5, e=8.8e4, n_s=1.0, heat_of_reaction=-5700.0)]))
    pine_x = {}
    for key, val in (("N_O2(2)", 0.7), ("SPEC_ID(1,1)", "'FUEL VAPOR'"), ("NU_SPEC(1,1)", 0.70), ("MATL_ID(1,1)", "'CHAR'"), ("NU_MATL(1,1)", 0.30),
                     ("SPEC_ID(1,2)", "'FUEL VAPOR'"), ("SPEC_ID(2,2)", "'OXYGEN'"), ("NU_SPEC(1,2)", 1.20), ("NU_SPEC(2,2)", -0.5),
                     ("MATL_ID(1,2)", "'CHAR'"), ("NU_MATL(1,2)", 0.30)):     # indices are (species, reaction)
        pine_x[key] = str(val)
    api.materials.get("PINE").fds_extra = pine_x             # indexed keywords: N_O2 is a scalar typed field, so these go in as raw text
    api.add_entity(Material(name="CHAR", density=108.0, conductivity=0.5, conductivity_ramp="K_CHAR", specific_heat=1.5, emissivity=1.0,
                            reactions=[MaterialReaction(a=5.0e8, e=1.4e5, n_s=1.0, heat_of_reaction=-20000.0)]))
    char_x = {}
    for key, val in (("N_O2(1)", 0.8), ("SPEC_ID(1,1)", "'CARBON DIOXIDE'"), ("SPEC_ID(2,1)", "'OXYGEN'"), ("NU_SPEC(1,1)", 3.66), ("NU_SPEC(2,1)", -2.67),
                     ("MATL_ID(1,1)", "'ASH'"), ("NU_MATL(1,1)", 0.01)):
        char_x[key] = str(val)
    api.materials.get("CHAR").fds_extra = char_x
    api.add_entity(Material(name="ASH", density=5.0, conductivity=0.5, conductivity_ramp="K_ASH", specific_heat=1.5, emissivity=1.0))
    from pyfds.domain.model import Reaction
    api.add_entity(Reaction(name="FV", fuel="FUEL VAPOR", c=3.4, h=6.2, o=2.5, heat_of_combustion=17700.0))     # [A] fuel vapour: formula and hc not in the guide
    # exposed face: pine with 5 % moisture, convective length scale 0.038 m, blowing, EXPOSED backing [G]
    api.add_entity(Surface(name="BLOCK", layers=[Layer(material_id="PINE", thickness=BLOCK / 2, mixture_ids=["PINE", "MOISTURE"], mixture_fractions=[0.95, 0.05], stretch_factor=1.0)],
                           external_flux=float(flux), length=0.038, backing="EXPOSED", color="BROWN"))
    api.surfaces.set_extra("BLOCK", "BLOWING", ".TRUE.")
    c = (BOX - BLOCK) / 2
    api.add_entity(Obstruction(name="BLOCK", x_min=c, x_max=c + BLOCK, y_min=c, y_max=c + BLOCK, z_min=c, z_max=c + BLOCK, surface_ids=["BLOCK"] * 6))
    # boundaries [G]: lateral free slip + transparent, bottom coflow, top open
    api.add_entity(Surface(name="LATERAL", free_slip=True, emissivity=0.0, adiabatic=True, color="WHITE"))
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX"):
        api.add_entity(Vent(name=f"LAT_{mb}", surface_id="LATERAL", mb=mb))
    y = x_o2 * 32.0 / (x_o2 * 32.0 + (1.0 - x_o2) * 28.01)
    for sp in ("OXYGEN", "CARBON DIOXIDE", "WATER VAPOR"): api.add_entity(Species(name=sp))                          # [A] species named by the reactions and the co-flow
    api.add_entity(Surface(name="COFLOW", vel=-0.005, tmp_front=30.0, spec_id_surf=["OXYGEN"], color="BLUE"))
    api.surfaces.set_extra("COFLOW", "MASS_FRACTION(1)", round(y, 5))
    api.add_entity(Vent(name="COFLOW", surface_id="COFLOW", mb="ZMIN"))
    api.add_entity(Vent(name="TOP", surface_id="OPEN", mb="ZMAX"))
    api.add_entity(Device(name="MASS", quantity="SURFACE DENSITY", xyz=(c, BOX / 2, BOX / 2), ior=-1))
    for i, d in enumerate((0.0, 0.003, 0.006, 0.01, 0.015, 0.02)):        # [A] in-depth thermocouple positions (the paper's are not in the guide)
        api.add_entity(Device(name=f"TC_{i + 1}", quantity="INSIDE WALL TEMPERATURE", xyz=(c, BOX / 2, BOX / 2), ior=-1, depth=d))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for c in CASES:
        print(build(c, out))

# NOTE: with CONDUCTIVITY_RAMP the FDS User Guide says no CONDUCTIVITY must be given. FireTwins writes it unless it is the model default 0.5, so the
# ramped materials above carry conductivity=0.5 as 'not set'.
