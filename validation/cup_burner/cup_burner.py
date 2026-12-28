"""Cup burner extinguishing experiments (FDS Validation Guide 3.17) built with the FireTwins API from the guide text only.

Tags: [G] given in the guide, [D] derived, [A] an assumption the guide does not cover.
INDEPENDENCE: nothing of the reference inputs was seen for this case, except the 46 file names (Cup_<fuel>_<agent>.fds) listed in a directory listing; the
guide's 46 fuel/agent combinations were matched to them. (The guide calls the 'Propanol' rows 'isopropanol' in file names: that is taken from the listing.)

Guide: 2D cylindrical geometry, burner radius 1 cm, tube radius 4 cm [G]; 1 mm grid [G]; gaseous fuel inlet 1 cm/s [G]; liquid fuels use a burning rate [G]
from the SFPE Handbook (values [A]); fuel temperature ambient for gases, half the boiling point for liquids [G]; co-flow 12 cm/s [G]; agent mass fraction
ramped from about 10 % below to 10 % above the table value (mol/mol) [G]; CRITICAL_FLAME_TEMPERATURE = CFT of the table [G].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Vent, Reaction
from pyfds.domain.model.physics import Ramp

# fuel: (file name, C, H, O, boiling point C or None for gases, burning rate kg/m2/s or None)   [A] formulas, boiling points and burning rates
FUELS = {
    "acetone": (3, 6, 1, 56, 0.041), "acetylene": (2, 2, 0, None, None), "benzene": (6, 6, 0, 80, 0.048), "butane": (4, 10, 0, None, None),
    "dodecane": (12, 26, 0, 216, 0.036), "ethanol": (2, 6, 1, 78, 0.015), "ethylene": (2, 4, 0, None, None), "heptane": (7, 16, 0, 98, 0.101),
    "hexane": (6, 14, 0, 69, 0.077), "hydrogen": (0, 2, 0, None, None), "isopropanol": (3, 8, 1, 82, 0.021), "methane": (1, 4, 0, None, None),
    "methanol": (1, 4, 1, 65, 0.017), "octane": (8, 18, 0, 126, 0.074), "propane": (3, 8, 0, None, None), "toluene": (7, 8, 0, 111, 0.112),
}
# agent: (file key, FDS species, molecular weight g/mol)
AGENTS = {"ar": ("ARGON", 39.948), "co2": ("CARBON DIOXIDE", 44.01), "n2": ("NITROGEN", 28.013), "he": ("HELIUM", 4.0026), "sf6": ("SULFUR HEXAFLUORIDE", 146.06)}
# [G] guide table: fuel, agent, MEC (mol/mol, %), CFT (C)
TABLE = """acetone ar 34.0 1729|acetone co2 19.0 1678|acetone n2 28.0 1670|acetylene co2 45.0 1338|acetylene n2 58.0 1312|benzene co2 20.1 1691|benzene n2 30.3 1683
butane n2 31.0 1594|butane co2 19.0 1639|dodecane n2 33.0 1577|ethanol ar 36.5 1654|ethanol co2 23.7 1542|ethanol n2 34.6 1529|ethylene co2 32.0 1471|ethylene n2 45.0 1441
heptane ar 39.5 1643|heptane n2 31.2 1617|heptane co2 21.4 1617|heptane he 31.5 1763|heptane sf6 11.0 1531|hexane ar 33.0 1740|hexane co2 20.0 1647|hexane n2 29.0 1646
hydrogen co2 60.0 913|hydrogen n2 72.0 870|methane ar 33.8 1659|methane n2 24.2 1663|methane co2 14.4 1694|methane he 26.7 1746
methanol ar 45.0 1494|methanol co2 29.2 1410|methanol n2 40.8 1395|octane ar 27.0 1790|octane co2 24.0 1542|octane n2 33.0 1564|
propane ar 37.5 1652|propane co2 21.0 1600|propane n2 32.3 1573|isopropanol ar 28.0 1781|isopropanol co2 22.0 1584|isopropanol he 30.0 1755|isopropanol n2 30.0 1608|isopropanol sf6 11.0 1515
toluene ar 27.0 1854|toluene co2 17.0 1744|toluene n2 24.4 1755"""
ROWS = [(r.split()[0], r.split()[1], float(r.split()[2]), float(r.split()[3])) for r in TABLE.replace("\n", "|").split("|") if r.strip()]
R_BURNER, R_TUBE, DX = 0.01, 0.04, 0.001     # [G]
H = 0.12                                      # [A] domain height
T_END = 60.0                                  # [A] s, the ramp runs through the whole simulation
U_COFLOW, U_FUEL = 0.12, 0.01                 # [G] m/s
AIR_MW = 28.85


def build(row, out_dir):
    fuel, agent, mec, cft = row
    c, h, o, tb, mlr = FUELS[fuel]
    spec, mw = AGENTS[agent]
    chid = f"Cup_{fuel}_{agent}"
    api = FdsApi(); api.new(chid=chid, title=f"Cup burner: {fuel} flame, {spec.lower()} agent")
    api.meshes.add_mesh(ijk=(round(R_TUBE / DX), 1, round(H / DX)), xb=(0, R_TUBE, 0, 1, 0, H), id="mesh", cylindrical=True)
    api.set_timing(t_end=T_END)
    api.add_entity(Reaction(name="FUEL", fuel=fuel.upper(), c=float(c), h=float(h), o=float(o), critical_flame_temperature=cft))
    api.species.add_species(spec, mw=None)
    # agent mass fraction in the co-flow from the mol fraction [D]: Y = x W / (x W + (1 - x) W_air), ramped 0.9 to 1.1 times the table value [G]
    x = mec / 100.0
    y = x * mw / (x * mw + (1 - x) * AIR_MW)
    api.add_entity(Ramp(name="AGENT", times=[0.0, T_END], values=[0.9, 1.1]))
    api.add_entity(Surface(name="COFLOW", vel=-U_COFLOW, spec_id_surf=[spec], ramp_mf=f"AGENT", color="BLUE"))
    api.surfaces.set_extra("COFLOW", "MASS_FRACTION(1)", round(y, 5))
    api.add_entity(Surface(name="BURNER", color="RED", tmp_front=(0.5 * tb if tb is not None else 20.0), spec_id_surf=[fuel.upper()]))     # [G] half the boiling point
    if tb is None:
        api.surfaces.update("BURNER", vel=-U_FUEL); api.surfaces.set_extra("BURNER", "MASS_FRACTION(1)", 1.0)
    else:
        api.surfaces.update("BURNER", mass_fluxes=[mlr])
    api.add_entity(Vent(name="FUEL_INLET", surface_id="BURNER", x_min=0, x_max=R_BURNER, y_min=0, y_max=1, z_min=0, z_max=0))
    api.add_entity(Vent(name="COFLOW_INLET", surface_id="COFLOW", x_min=R_BURNER, x_max=R_TUBE, y_min=0, y_max=1, z_min=0, z_max=0))
    api.add_entity(Vent(name="TOP", surface_id="OPEN", mb="ZMAX"))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    print(len(ROWS), "cases")
    for r in ROWS:
        build(r, out)
