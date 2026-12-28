"""Loughborough jet fire experiments (FDS Validation Guide 3.48) built with the FireTwins API from the guide text.

Tags: [G] given in the guide, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 3 file names (jet1, jet2, jet3) were seen, in a directory listing.

Guide [G]: natural gas released horizontally (towards the east) through 20, 35, 50 mm holes; mass flow 2.9, 9.6, 19.5 kg/s; radiative fraction 13.7, 17.9, 20.2 %;
pipe 0.9 m in diameter and 16 m long across the flow, at 9.45, 15.45, 21.61 m from the hole; wind 6.3, 6.2, 3.6 m/s from 271, 297, 267 degrees measured 10.85 m up;
cold (-160 C) droplets of 1000 micron at 1000 m/s with a 10 degree spray angle evaporate to methane; 20 cm cells; the pipe is 20 cm square rods of 0.8 m by 0.8 m with the corners removed, free slip;
600 radiation angles; absorption path length 100 m; roughness 0.03 m; Obukhov length 100000 m; synthetic turbulence with a 1 m eddy and 0.1 m/s fluctuation.
Not in the guide [A]: domain size, the jet height, droplet count, heat transfer coefficient (Nusselt correlation not typed), run time, radiometer positions, soot yield.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Obstruction, Vent, Device, Reaction, Species
from pyfds.domain.model.devices import Prop
from pyfds.domain.model.physics import Particle
from pyfds.domain.model.environment import WindProfile

TESTS = {  # id: (hole mm, dist to pipe m, wind dir deg, wind m/s, mass flow kg/s, radiative fraction)
    1: (20, 9.45, 271.0, 6.3, 2.9, 0.137),
    2: (35, 15.45, 297.0, 6.2, 9.6, 0.179),
    3: (50, 21.61, 267.0, 3.6, 19.5, 0.202),
}
DX = 0.2
HJET = 3.0     # [A] jet height above ground


def build(n, out_dir):
    hole, dist, wdir, wspd, mdot, qr = TESTS[n]
    chid = f"jet{n}"
    api = FdsApi(); api.new(chid=chid, title=f"Loughborough jet fire test {n}")
    x0 = 3.0                                          # [A] hole position along x
    xmax = x0 + dist + 40.0 + 10 * (n - 1)            # [A]
    nx = int(round(xmax / DX)); ny = int(round(40.0 / DX)); nz = int(round(30.0 / DX))
    api.meshes.add_mesh(ijk=(nx, ny, nz), xb=(0, nx * DX, -20.0, 20.0, 0, nz * DX), id="mesh")           # [A] extents, [G] 20 cm cells
    api.set_timing(t_end=30.0)                                                                            # [A]
    api.add_entity(Reaction(name="METHANE", c=1, h=4, radiative_fraction=qr))                              # [G] natural gas as methane, [G] radiative fraction
    api.project.radi.number_radiation_angles = 600                                                         # [G]
    api.project.radi.path_length = 100.0                                                                   # [G]
    api.add_entity(WindProfile(name="WIND", speed=wspd, direction=wdir, z_ref=10.85, z0=0.03, l=100000.0))  # [G]
    api.add_entity(Surface(name="PIPE", free_slip=True, color="GRAY"))                                     # [G] free slip; the Nusselt heat transfer is [A] not typed
    api.add_entity(Particle(name="GAS_DROPS", spec_id="METHANE", diameter=1000.0, initial_temperature=-160.0, color="RED"))   # [G]
    api.add_entity(Prop(name="JET", part_id="GAS_DROPS", mass_flow_rate=mdot, spray_angle=(0.0, 10.0), particle_velocity=1000.0))   # [G] mass flow, angle, velocity
    api.add_entity(Device(name="JET_NOZZLE", prop_id="JET", xyz=(x0, 0.0, HJET), orientation=(1.0, 0.0, 0.0)))   # [A] position
    vin = Vent(name="UPWIND", surface_id="OPEN", x_min=0.0, x_max=0.0, y_min=-20.0, y_max=20.0, z_min=0.0, z_max=nz * DX, l_eddy=1.0, vel_rms=0.1)   # [G] synthetic turbulence on the upstream boundary
    api.add_entity(vin)
    # 0.8 m by 0.8 m pipe section with the corners removed [G], 16 m long across the flow [G], at the distance in the table [G]
    xc = x0 + dist
    for nm, (xa, xb, za, zb) in (("PIPE_MID", (-0.4, 0.4, HJET - 0.2, HJET + 0.2)), ("PIPE_LOW", (-0.2, 0.2, HJET - 0.4, HJET - 0.2)), ("PIPE_TOP", (-0.2, 0.2, HJET + 0.2, HJET + 0.4))):
        api.add_entity(Obstruction(name=nm, x_min=xc + xa, x_max=xc + xb, y_min=-8.0, y_max=8.0, z_min=za, z_max=zb, surface_ids=["PIPE"] * 3))
    for i, y in enumerate((-6.0, -3.0, 0.0, 3.0, 6.0)):                                                    # [A] heat flux gauges on the pipe face
        api.add_entity(Device(name=f"HF_PIPE_{i + 1}", quantity="GAUGE HEAT FLUX", xyz=(xc - 0.4, y, HJET), ior=-1))
    for i, d in enumerate((10.0, 20.0, 30.0)):                                                              # [A] far-field radiometers
        api.add_entity(Device(name=f"RAD_{i + 1}", quantity="RADIATIVE HEAT FLUX GAS", xyz=(x0 + dist, d + 8.0, HJET), orientation=(0.0, -1.0, 0.0)))
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for k in TESTS: print(build(k, out))
