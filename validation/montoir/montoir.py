"""Montoir LNG pool fires (FDS Validation Guide 3.51) built with the FireTwins API from the guide text.

Tags: [G] given in the guide, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 3 file names (Montoir01..03) were seen, in a directory listing; contents opened after generation.

Guide [G]: 35 m diameter pool surrounded by a bund about 1 m tall; fuel methane; burning rate prescribed for each of the time intervals of the table; wind direction and 9 m speed per interval; ambient temperature, humidity and pressure per test (table);
unstable atmosphere with Obukhov length -350 m; z0 = 0.1 m; radiative fraction 0.14; radiative path length 300 m; 600 radiation angles; soot yield 0.01.
Not in the guide [A]: domain size and cell size (2.5 m), bund wall thickness, how the burning rate and wind change between intervals (linear ramps between interval mid-times), the start (first interval starts burning at its start), radiometer positions.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Vent, Device, Reaction, WindProfile, Obstruction
from pyfds.domain.model.physics import Ramp

TESTS = {   # test: (T C, RH %, P mbar, [(t0, t1, burn kg/m2/s, wind dir deg, wind m/s)])
    1: (25.0, 53.0, 1022.0, [(60, 100, 0.12, 59, 2.5), (130, 170, 0.13, 70, 4.8)]),
    2: (21.0, 54.0, 1015.0, [(35, 50, 0.14, 268, 6.8), (65, 85, 0.15, 263, 9.8), (100, 130, 0.16, 260, 10.3), (165, 185, 0.15, 257, 9.1)]),
    3: (14.0, 85.0, 1009.0, [(57, 70, 0.11, 87, 1.9), (90, 120, 0.13, 79, 3.5), (130, 160, 0.13, 82, 4.2)]),
}
DIAM = 35.0
DX = 2.5


def build(n, out_dir):
    tc, rh, pmb, iv = TESTS[n]
    chid = f"Montoir{n:02d}"
    api = FdsApi(); api.new(chid=chid, title=f"Montoir LNG pool fire test {n}")
    P = api.project
    nx, ny, nz = 100, 80, 40
    api.meshes.add_mesh(ijk=(nx, ny, nz), xb=(-100.0, -100.0 + nx * DX, -ny * DX / 2, ny * DX / 2, 0.0, nz * DX), id="domain")   # [A]
    t_end = iv[-1][1] + 20.0
    api.set_timing(t_end=t_end)
    P.misc.tmpa = tc; P.misc.humidity = rh; P.misc.p_inf = pmb * 100.0                                                  # [G]
    api.add_entity(Reaction(name="R1", fuel="METHANE", soot_yield=0.01, radiative_fraction=0.14))                       # [G]
    P.radi.path_length = 300.0; P.radi.number_radiation_angles = 600                                                    # [G]
    mid = [(a + b) / 2 for a, b, *_ in iv]
    api.add_entity(Ramp(name="BURN", times=[0.0, iv[0][0]] + mid, values=[0.0, 0.0] + [r / iv[0][2] for *_, r, d, w in iv]))   # [A] interpolation
    api.add_entity(Ramp(name="WSPD", times=[0.0] + mid, values=[iv[0][4]] + [w for *_, w in iv]))                             # [A]
    api.add_entity(Ramp(name="WDIR", times=[0.0] + mid, values=[iv[0][3]] + [d for *_, d, w in [(0, 0, 0, i[3], i[4]) for i in iv]]))   # [A]
    api.add_entity(WindProfile(name="WIND", speed=iv[0][4], direction=iv[0][3], z_ref=9.0, z0=0.1, l=-350.0, ramp_id="WSPD", ramp_direction="WDIR"))   # [G]
    api.add_entity(Surface(name="LNG", mass_fluxes=[iv[0][2]], spec_id_surf=["METHANE"], ramp_mf="BURN", color="ORANGE"))          # [G] burning rates
    api.add_entity(Surface(name="BUND", color="GRAY"))
    api.add_entity(Vent(name="POOL", surface_id="LNG", xyz=(0.0, 0.0, 0.0), radius=DIAM / 2, x_min=-DIAM / 2, x_max=DIAM / 2, y_min=-DIAM / 2, y_max=DIAM / 2, z_min=0.0, z_max=0.0))                                  # [G]
    for k in range(24):                                                                                                       # [G] 1 m tall bund around the pool, as blocks of a ring
        a = 2 * math.pi * k / 24; b = 2 * math.pi * (k + 1) / 24; r0, r1 = DIAM / 2, DIAM / 2 + 2.5
        xs = [r * math.cos(t) for r in (r0, r1) for t in (a, b)]; ys = [r * math.sin(t) for r in (r0, r1) for t in (a, b)]
        api.add_entity(Obstruction(name=f"BUND_{k + 1}", x_min=min(xs), x_max=max(xs), y_min=min(ys), y_max=max(ys), z_min=0.0, z_max=1.0, surface_ids=["BUND"] * 3))
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    for k, (x, y) in enumerate(((60.0, 0.0), (-40.0, 0.0), (0.0, 60.0), (0.0, -60.0))):                                         # [A]
        api.add_entity(Device(name=f"HF{k + 1}", quantity="RADIATIVE HEAT FLUX GAS", xyz=(x, y, 1.5), orientation=(-x / 60.0 if x else 0.0, -y / 60.0 if y else 0.0, 0.0)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in TESTS: print(build(t, out))
