"""LNG dispersion experiments (FDS Validation Guide 3.47) built with the FireTwins API from the guide text.

Tags: [G] given in the guide, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 13 file names (Burro3/7/8/9, Coyote3/5/6, Falcon1/3/4, MaplinSands27/34/35) were seen, in a directory listing; contents opened after generation.

Guide [G]: table of ambient pressure, temperature, humidity, Obukhov length L, friction velocity u*, roughness z0 (0.00002 m for Maplin Sands), theta*, ground heat flux and pool diameter D for 13 tests;
natural gas released from a circular pool at a fixed mass flux 0.167 kg/m2/s and -162 C; D from the spilled mass and duration (D = sqrt(4 m / (pi * 0.167 * dt))); Falcon: 4 separated spills (D in the table is per spill).
Not in the guide [A]: domain size and cell size, the position of the 4 Falcon spills, run time (the spill duration plus 100 s), gauge positions, the fuel as methane, the wind direction (+x) and the reference height Z_REF (10 m kept as the default).
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Vent, Device, WindProfile, Reaction, Species

# name: (m kg, dt s, p mbar, T C, RH %, L m, u* m/s, z0 m, theta* K, D m, spills)
T = {
    "Burro3": (14712, 167, 948, 34.5, 5.2, -9.49, 0.255, 0.0002, -0.532, 25.9, 1), "Burro7": (17289, 174, 940, 33.8, 7.4, -111, 0.372, 0.0002, -0.097, 27.5, 1),
    "Burro8": (12453, 107, 941, 32.9, 4.5, 16.2, 0.074, 0.0002, 0.026, 29.9, 1), "Burro9": (10730, 79, 940, 35.4, 14.4, -142, 0.252, 0.0002, -0.035, 32.2, 1),
    "Coyote3": (6532, 65, 936, 39.6, 11.3, -8.56, 0.310, 0.0002, -0.890, 27.7, 1), "Coyote5": (12676, 98, 939, 29.3, 22.1, -33.2, 0.480, 0.0002, -0.520, 31.4, 1),
    "Coyote6": (10139, 82, 942, 24.1, 22.8, 82.5, 0.210, 0.0002, 0.039, 30.6, 1), "Falcon1": (28074, 131, 908.9, 32.2, None, 4.96, 0.061, 0.008, 0.058, 19.5, 4),
    "Falcon3": (21435, 154, 900.8, 35.0, 4.0, -422, 0.305, 0.008, -0.018, 16.0, 4), "Falcon4": (18984, 301, 906.3, 30.8, 12.0, 69.4, 0.369, 0.008, 0.152, 10.8, 4),
    "MaplinSands27": (3714, 160, None, 14.9, 53, -14.4, 0.190, 0.00002, -0.180, 13.3, 1), "MaplinSands34": (2094, 95, None, 15.2, 90, -75.5, 0.280, 0.00002, -0.075, 12.8, 1),
    "MaplinSands35": (3658, 135, None, 16.1, 77, -81.2, 0.315, 0.00002, -0.088, 14.4, 1),
}
KAPPA, ZREF = 0.41, 10.0   # [G] von Karman constant; [A] 10 m reference height


def wind_speed_unused(ust, z0, L, z=ZREF):
    """[D] speed from u*, z0 and L with the Dyer similarity function named in the guide: U = u*/k (ln(z/z0) - psi_m)."""
    zl = z / L
    if zl < 0:
        x = (1.0 - 16.0 * zl) ** 0.25
        psi = 2 * math.log((1 + x) / 2) + math.log((1 + x * x) / 2) - 2 * math.atan(x) + math.pi / 2
    else:
        psi = -5.0 * zl
    return ust / KAPPA * (math.log(z / z0) - psi)


FLUX, TGAS = 0.167, -162.0
DX = 4.0


def build(name, out_dir):
    m, dt, p, tc, rh, L, ust, z0, ths, D, ns = T[name]
    chid = name
    api = FdsApi(); api.new(chid=chid, title=f"LNG dispersion {name}")
    P = api.project
    nx, ny, nz = 100, 60, 20
    api.meshes.add_mesh(ijk=(nx, ny, nz), xb=(-100.0, -100.0 + nx * DX, -ny * DX / 2, ny * DX / 2, 0.0, nz * DX / 2), id="domain")   # [A]
    api.set_timing(t_end=dt + 100.0)                                                                                              # [A]
    P.misc.tmpa = tc
    if rh is not None: P.misc.humidity = rh
    if p is not None: P.misc.p_inf = p * 100.0
    api.add_entity(Reaction(name="R1", fuel="METHANE"))                                                                           # [A] natural gas as methane
    api.add_entity(WindProfile(name="WIND", direction=270.0, z_ref=ZREF, z0=z0, l=L, ustar=ust, tmp_ref=tc, theta_star=ths))   # [G] z0, L, u*, theta*; [D] reference temperature = ambient
    api.add_entity(Surface(name="LNG", mass_fluxes=[FLUX], spec_id_surf=["METHANE"], tmp_gas_front=TGAS, color="BLUE"))          # [G]
    if ns == 1: centres = [(0.0, 0.0)]
    else: centres = [(0.0, -2 * D), (0.0, -D * 0.7), (0.0, D * 0.7), (0.0, 2 * D)]                                                # [A] spill positions
    for k, (x, y) in enumerate(centres):
        api.add_entity(Vent(name=f"POOL_{k + 1}", surface_id="LNG", xyz=(x, y, 0.0), radius=D / 2, x_min=x - D / 2, x_max=x + D / 2, y_min=y - D / 2, y_max=y + D / 2, z_min=0.0, z_max=0.0))                               # [G] diameter
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    for k, x in enumerate((57.0, 140.0, 140.0, 250.0)):                                                                           # [A] gas concentration gauges downwind
        api.add_entity(Device(name=f"CH4_{k + 1}", quantity="VOLUME FRACTION", spec_id="METHANE", xyz=(x, (0.0 if k != 2 else 20.0), 1.0 if k < 3 else 3.0)))
    p_out = os.path.join(out_dir, chid + ".fds"); api.save(p_out); return p_out


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for k in T: print(build(k, out))
