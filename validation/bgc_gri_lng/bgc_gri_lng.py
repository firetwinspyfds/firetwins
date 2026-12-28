"""BGC/GRI LNG trench fires (FDS Validation Guide 3.7) built with the FireTwins API from the guide text only.

Tags: [G] given in the guide, [D] derived from guide data, [A] an assumption: the guide does not give it.
NOTE ON INDEPENDENCE: while looking for the app's RADI support the author's search printed three lines of the reference input Croce_01 (RADI with
NUMBER_RADIATION_ANGLES=600 and PATH_LENGTH=50, the REAC line, one heat-flux DEVC). PATH_LENGTH=50 and the REAC values are in the guide anyway [G];
the 600 angles are NOT in the guide and are used below because of that sight. No other reference content was consulted.

Guide: 13 LNG trench fires, trench length x width, aspect ratio, wind speed at 9 m and burning rate per test (table 3.7) [G]; fuel methane, burning rate
prescribed [G]; neutral atmosphere, Obukhov length 1e6 m, flat ground, roughness z0 = 0.1 m [G]; radiative fraction 0.25, radiative path length 50 m,
radiation source term taken directly as 25 % of the heat release rate [G]; soot yield 0.005 [G]. Ambient temperature, humidity and pressure are 'in the report'
(not in the guide), so FDS defaults are used [A].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Vent, Device, Reaction, WindProfile

# [G] test no., trench length m, trench width m, wind speed m/s at 9 m, burning rate kg/m2/s
TESTS = [
    (1, 23.53, 1.81, 3.8, 0.064), (2, 15.52, 1.81, 1.5, 0.069), (3, 9.23, 1.83, 1.0, 0.098), (4, 23.50, 1.83, 8.36, 0.054),
    (5, 9.05, 1.82, 9.31, 0.060), (6, 23.45, 3.94, 4.98, 0.082), (7, 23.45, 0.82, 3.80, 0.049), (8, 11.82, 0.82, 2.05, 0.058),
    (9, 9.10, 0.82, 5.40, 0.051), (10, 52.05, 3.89, 7.05, 0.060), (11, 4.37, 0.81, 5.90, 0.052), (12, 52.15, 1.82, 8.60, 0.046),
    (13, 23.10, 0.77, 3.69, 0.043),
]
Z_REF = 9.0                    # [G] height of the wind speed
T_END = 120.0                  # [A] s; steady burning was reached in all tests [G] but its duration is not given
DX_OVER_W = 4                  # [A] cells across the trench (the guide gives no resolution)
UPWIND, DOWNWIND, SIDE, HEIGHT = 10.0, 25.0, 10.0, 25.0    # [A] domain margins (m): flame length up to 20 m, dragged and tilted downwind


def build(test, out_dir, t_end=T_END):
    num, length, width, wind, burn = test
    chid = f"Croce_{num:02d}"
    api = FdsApi(); api.new(chid=chid, title=f"BGC/GRI LNG trench fire test {num}: {length} m x {width} m, wind {wind} m/s")
    P = api.project
    dx = width / DX_OVER_W
    nx, ny, nz = round((UPWIND + DOWNWIND) / dx), round((length + 2 * SIDE) / dx), round(HEIGHT / dx)
    api.meshes.add_mesh(ijk=(nx, ny, nz), xb=(-UPWIND, -UPWIND + nx * dx, -length / 2 - SIDE, -length / 2 - SIDE + ny * dx, 0.0, nz * dx), id="domain")
    api.set_timing(t_end=t_end)
    P.dump.dt_slcf = 1.0                                                              # [A]
    api.add_entity(Reaction(name="R1", fuel="METHANE", soot_yield=0.005, radiative_fraction=0.25))   # [G]
    P.radi.path_length = 50.0                                                         # [G]
    P.radi.number_radiation_angles = 600                                              # [A] (see the note on independence)
    api.add_entity(WindProfile(name="WIND", speed=wind, z_ref=Z_REF, direction=270.0, z0=0.1, l=1.0e6))   # [G] speed, z0, L; [A] blowing across the trench, +x
    api.add_entity(Surface(name="LNG", mass_fluxes=[burn], spec_id_surf=["METHANE"], color="ORANGE"))        # [G] prescribed burning rate, methane
    api.add_entity(Vent(name="TRENCH", x_min=-width / 2, x_max=width / 2, y_min=-length / 2, y_max=length / 2, z_min=0.0, z_max=0.0, surface_id="LNG"))   # [A] trench depth ignored: fuel at ground level
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    # results in the guide: flame height, flame tilt, radiative heat flux [G]; their locations are not given [A]
    api.slices.add_slice("HRRPUV", "Y", 0.0, cell_centered=True)
    api.slices.add_slice("HRRPUV", "X", 0.0, cell_centered=True)
    for k, (x, y) in enumerate(((-6.0, 0.0), (-6.0, length / 2), (8.0, 0.0), (8.0, length / 2), (0.0, length / 2 + 8.0), (0.0, -length / 2 - 8.0))):
        api.add_entity(Device(name=f"HF{k + 1}", quantity="RADIATIVE HEAT FLUX GAS", xyz=(x, y, 1.5), orientation=(-1.0 if x > 0 else 1.0 if x < 0 else 0.0,
                              0.0 if x != 0 else (-1.0 if y > 0 else 1.0), 0.0)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in TESTS:
        print(build(t, out))
