"""Beyler Hood experiments (FDS Validation Guide 3.6) built with the FireTwins API from the guide text only.

Tags: [G] given in the guide, [D] derived from guide data, [A] an assumption: the guide does not give it.
NOTE ON INDEPENDENCE: before writing this the author looked at the structure of ONE reference input (acetone_117) to see which FDS features exist
(two-step simple chemistry, AIT exclusion zone, a staircase hood, an exhaust surface). No coordinates or numbers were copied from it.
The [A] values below were written from general knowledge (Tewarson / SFPE tables, from memory, not checked against the sources).

Guide: closed cylindrical hood 100 cm diameter, 48 cm high, two concentric cylinders, the inner one shorter, gas leaves uniformly around the perimeter [G];
circular burner centred under the hood, top at 'Sep. Dist.' from the lower rim of the hood (negative = below it) [G]; HRR, burner diameter and separation per case
from table 3.6 [G]; 3 cm cells [G]; adiabatic boundaries [G]; two-step simple chemistry, post-flame soot/CO yields from Tewarson [G, values not given];
minimum auto-ignition temperature per fuel, relaxed just above the burner [G]; critical flame temperature 500 C [G].
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Obstruction, Vent, Device, Reaction

DX = 0.03                      # [G] 3 cm cells
R_HOOD, H_HOOD = 0.50, 0.48    # [G]
NXY, Z0, NZ = 36, -0.24, 24    # [A] mesh 1.08 m square (36 cells), 0.24 m below the hood rim up to the lid (24 cells)
T_END = 200.0                  # [A] s, long enough for the adiabatic hood to reach steady state

# fuel: (name in FDS, heat of combustion kJ/kg [A], soot yield [A], CO yield [A], auto-ignition T C [A, SFPE/Beyler chapter])
FUELS = {
    "Acetone":     ("ACETONE",     25800., 0.014, 0.003, 465.),
    "Ethanol":     ("ETHANOL",     26800., 0.008, 0.001, 363.),
    "Isopropanol": ("ISOPROPANOL", 30500., 0.015, 0.003, 399.),
    "Methanol":    ("METHANOL",    19900., 0.001, 0.001, 385.),
    "Toluene":     ("TOLUENE",     25400., 0.178, 0.014, 480.),
    "Propane":     ("PROPANE",     46400., 0.024, 0.005, 450.),
    "Propylene":   ("PROPYLENE",   45800., 0.095, 0.016, 458.),
}
# [G] table 'Summary of simulated Beyler Hood experiments': (experiment, fuel, HRR kW, burner cm, separation cm)
CASES = [
    (117, "Acetone", 18.0, 22.6, -12), (119, "Acetone", 16.4, 22.6, -1), (122, "Acetone", 16.4, 22.6, 4), (142, "Acetone", 12.1, 22.6, 4), (145, "Acetone", 12.7, 22.6, 4),
    (106, "Ethanol", 17.3, 22.6, -9), (107, "Ethanol", 21.3, 22.6, -4), (108, "Ethanol", 17.3, 22.6, 4), (110, "Ethanol", 13.5, 22.6, 4), (115, "Ethanol", 13.5, 22.6, 4),
    (130, "Isopropanol", 12.4, 22.6, 4), (132, "Isopropanol", 12.4, 22.6, 4), (133, "Isopropanol", 12.4, 22.6, 4), (136, "Isopropanol", 12.4, 22.6, -1), (141, "Isopropanol", 12.4, 22.6, 4),
    (942, "Methanol", 11.0, 22.6, 0), (943, "Methanol", 11.0, 22.6, 0), (945, "Methanol", 11.0, 22.6, -5), (947, "Methanol", 11.0, 22.6, 0), (951, "Methanol", 9.8, 22.6, 0),
    (160, "Toluene", 11.5, 22.6, -6), (162, "Toluene", 11.5, 22.6, -1), (165, "Toluene", 11.5, 22.6, 4), (166, "Toluene", 11.5, 22.6, 5), (170, "Toluene", 11.5, 22.6, 4),
    (232, "Propane", 13.5, 19.5, -5), (257, "Propane", 8.2, 19.5, -15), (287, "Propane", 7.9, 19.5, 5), (303, "Propane", 18.3, 19.5, 5), (307, "Propane", 21.4, 19.5, 5),
    (318, "Propane", 18.3, 19.5, -20), (322, "Propane", 21.4, 19.5, -20), (334, "Propane", 21.4, 19.5, -15), (355, "Propane", 18.3, 19.5, 0), (359, "Propane", 21.4, 19.5, 0),
    (371, "Propane", 21.4, 19.5, -5), (389, "Propane", 18.3, 19.5, 0), (429, "Propane", 28.1, 19.5, -10), (433, "Propane", 31.5, 19.5, -10), (445, "Propane", 31.5, 19.5, -15),
    (780, "Propylene", 7.5, 19.5, -10), (805, "Propylene", 7.5, 19.5, -10), (859, "Propylene", 31.4, 19.5, -10), (870, "Propylene", 19.0, 19.5, -2), (882, "Propylene", 19.1, 19.5, -10),
    (886, "Propylene", 19.1, 19.5, -5), (910, "Propylene", 31.4, 19.5, -11),
]
EXHAUST_KG_S = 0.18            # [A] total gas removal (the guide gives no flow; equivalence ratio per case is not tabulated either)


def _cells(r_in, r_out):
    """Grid cells (i, j) whose centre lies in r_in <= r < r_out: the staircase approximation of a ring [A]."""
    out = []
    for i in range(NXY):
        for j in range(NXY):
            x, y = (i + 0.5 - NXY / 2) * DX, (j + 0.5 - NXY / 2) * DX
            if r_in <= math.hypot(x, y) < r_out:
                out.append((-NXY / 2 * DX + i * DX, -NXY / 2 * DX + j * DX))
    return out


def build(case, out_dir, t_end=T_END):
    num, fuel_name, hrr, burner_cm, sep_cm = case
    fds_fuel, hoc, soot, co, ait = FUELS[fuel_name]
    chid = f"Beyler_Hood_{fuel_name.lower()}_{num}_lr"
    api = FdsApi(); api.new(chid=chid, title=f"Beyler Hood Test {num} {hrr} kW {fuel_name.lower()}, {burner_cm} cm burner, {sep_cm} cm separation")
    P = api.project
    h = NXY * DX / 2
    api.meshes.add_mesh(ijk=(NXY, NXY, NZ), xb=(-h, h, -h, h, Z0, Z0 + NZ * DX), id="hood")
    api.set_timing(t_end=t_end)
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMIN"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))                 # [A] open below and around the hood
    # surfaces: all adiabatic [G]
    area = math.pi * (burner_cm / 200.0) ** 2                                           # [D] circular burner
    api.add_entity(Surface(name="FIRE", color="ORANGE", spec_id_surf=[fds_fuel], mass_fluxes=[hrr / hoc / area]))   # [D] fuel flux = HRR / (heat of combustion x area)
    api.add_entity(Surface(name="EXHAUST", mass_flux_total=EXHAUST_KG_S / (len(_cells(0.44, 0.47)) * DX * DX), adiabatic=True, color="GREEN", tau_v=0.0))
    api.add_entity(Surface(name="INS", adiabatic=True, default=True))
    # two-step simple chemistry [G]; CFT 500 C [G]; AIT per fuel, not applied just above the burner [G]
    sep = sep_cm / 100.0
    r_b = burner_cm / 200.0
    api.add_entity(Reaction(name="R1", fuel=fds_fuel, radiative_fraction=0.0, soot_yield=soot, co_yield=co, heat_of_combustion=hoc,
                            n_simple_chemistry_reactions=2, critical_flame_temperature=500.0, auto_ignition_temperature=ait,
                            ait_exclusion_zone=[-r_b, r_b, -r_b, r_b, sep - 0.02, sep + 0.06]))
    # hood [G]: outer cylinder (full height, closed top) and a shorter inner cylinder; gas leaves over the top of the inner one
    for x, y in _cells(R_HOOD, R_HOOD + DX):
        api.add_entity(Obstruction(name="WALL", x_min=x, x_max=x + DX, y_min=y, y_max=y + DX, z_min=0.0, z_max=H_HOOD, surface_ids=["INS"] * 3))
    for x, y in _cells(0.0, R_HOOD + DX):
        api.add_entity(Obstruction(name="LID", x_min=x, x_max=x + DX, y_min=y, y_max=y + DX, z_min=H_HOOD - DX, z_max=H_HOOD, surface_ids=["INS"] * 3))
    for x, y in _cells(0.44, 0.47):
        api.add_entity(Obstruction(name="INNER", x_min=x, x_max=x + DX, y_min=y, y_max=y + DX, z_min=0.0, z_max=0.33, surface_ids=["EXHAUST", "INS", "INS"]))
    # burner: circular fuel vent with a pedestal under it [A]
    for x, y in _cells(0.0, r_b):
        api.add_entity(Vent(name="BURNER", x_min=x, x_max=x + DX, y_min=y, y_max=y + DX, z_min=sep, z_max=sep, surface_id="FIRE", ior=3))
    for x, y in _cells(0.0, 0.06):
        api.add_entity(Obstruction(name="PEDESTAL", x_min=x, x_max=x + DX, y_min=y, y_max=y + DX, z_min=Z0, z_max=sep - 0.03, surface_ids=["INERT"] * 3))
    # species at the exhaust [G: exhaust gases were analysed]: 12 points around the perimeter just above the inner cylinder [A]
    specs = (fds_fuel, "OXYGEN", "CARBON DIOXIDE", "CARBON MONOXIDE", "SOOT")
    for sname in specs:
        for k in range(12):
            a = 2 * math.pi * k / 12
            api.add_entity(Device(name=f"{sname[:4]}-{k * 30}", quantity="MASS FRACTION", spec_id=sname, xyz=(round(0.455 * math.cos(a), 4), round(0.455 * math.sin(a), 4), 0.345)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for c in CASES:
        print(build(c, out))
