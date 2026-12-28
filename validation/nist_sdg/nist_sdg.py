"""NIST soot deposition gauge experiments (FDS Validation Guide 3.66) built with the FireTwins API from the guide text and its table of 22 tests.

Tags: [G] given in the guide, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 22 file names were seen, in a directory listing (NIST_SDG-<flow>-<temperature difference>-p39<letter>); the names are used here for the output files.
The mapping of the 22 table rows to the file names (a, b, c, d replicates in table order) is mine. The file contents were opened only after generation, for the diff.

Guide: hot plate and cold plate 8 cm wide by 41 cm long, 1 cm apart [G]; hot plate heated, cold plate water cooled [G]; vertical channel, laminar flow, soot from a propene laminar diffusion flame [G];
flows 2.5, 5.0, 10.0 SLPM, temperature differences about 100 and 200 K, inlet soot concentrations from the table (22 rows) [G]; four 47 mm gravimetric foil locations on the cold plate [G];
deposition is thermophoretic only [G].
Not in the guide [A]: the plate temperatures themselves (only the difference), inlet gas temperature, soot particle properties, the foil positions along the plate, the length of channel before and after the plates, cell size, run time.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Vent, Device, Species

# table: test no. -> (SLPM, dT K, soot mg/m3)   [G]
TABLE = {1: (2.5, 94, 67.6), 2: (2.5, 94, 69.2), 3: (2.5, 96, 64.2), 4: (2.5, 96, 64.2), 5: (5.0, 96, 65.5), 6: (5.0, 95, 62.7), 7: (5.0, 92, 61.9), 8: (5.0, 94, 68.4),
         9: (10.0, 97, 25.9), 10: (10.0, 98, 27.4), 11: (10.0, 99, 25.5), 12: (2.5, 187, 60.2), 13: (2.5, 190, 61.5), 14: (2.5, 189, 64.2), 15: (2.5, 187, 59.1),
         16: (5.0, 188, 59.7), 17: (5.0, 186, 58.5), 18: (5.0, 187, 60.7), 19: (5.0, 187, 55.5), 20: (10.0, 191, 23.5), 22: (10.0, 188, 24.4), 21: (10.0, 189, 22.6)}
ORDER = [(1, "2p5-100-p39a"), (2, "2p5-100-p39b"), (3, "2p5-100-p39c"), (4, "2p5-100-p39d"), (5, "5p0-100-p39a"), (6, "5p0-100-p39b"), (7, "5p0-100-p39c"), (8, "5p0-100-p39d"),
         (9, "10p0-100-p39a"), (10, "10p0-100-p39b"), (11, "10p0-100-p39c"), (12, "2p5-200-p39a"), (13, "2p5-200-p39b"), (14, "2p5-200-p39c"), (15, "2p5-200-p39d"),
         (16, "5p0-200-p39a"), (17, "5p0-200-p39b"), (18, "5p0-200-p39c"), (19, "5p0-200-p39d"), (20, "10p0-200-p39a"), (22, "10p0-200-p39b"), (21, "10p0-200-p39c")]
GAP, WIDTH, LEN = 0.01, 0.08, 0.41
T_COLD, T_IN = 20.0, 20.0                       # [A]
RHO_AIR = 1.2


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


def build(no, tag, out_dir):
    slpm, dT, conc = TABLE[no]
    chid = f"NIST_SDG-{tag}"
    api = FdsApi(); api.new(chid=chid, title=f"NIST soot deposition gauge, test {no}: {slpm} SLPM, dT {dT} K")
    api.meshes.add_mesh(ijk=(10, 40, 205), xb=(0, GAP, 0, WIDTH, 0, LEN), id="mesh")                       # [A] 1 mm by 2 mm by 2 mm cells
    api.set_timing(t_end=60.0)                                                                             # [A]
    soot = api.add_entity(Species(name="SOOT"))
    api.species.set_extra(soot, "AEROSOL", ".TRUE.")                                                           # [A]
    api.species.set_extra(soot, "THERMOPHORETIC_DEPOSITION", ".TRUE.")                                         # [G] thermophoretic deposition only
    api.species.set_extra(soot, "TURBULENT_DEPOSITION", ".FALSE.")
    api.species.set_extra(soot, "GRAVITATIONAL_DEPOSITION", ".FALSE.")
    api.species.set_extra(soot, "MEAN_DIAMETER", "1.E-7")                                                       # [A]
    q = slpm / 1000.0 / 60.0                                                                               # [D] m3/s
    api.add_entity(Surface(name="INLET", volume_flow=-q, tmp_gas_front=T_IN, spec_id_surf=["SOOT"], mass_fractions=[conc * 1e-6 / RHO_AIR], color="BLUE"))   # [G]/[D] soot mg/m3 to kg/kg
    api.add_entity(Surface(name="HOT", tmp_front=T_COLD + dT, color="RED"))                                # [G] difference only
    api.add_entity(Surface(name="COLD", tmp_front=T_COLD, color="BLUE"))
    api.add_entity(VentXB(name="INLET", surface_id="INLET", xb=(0, GAP, 0, WIDTH, 0, 0)))
    api.add_entity(VentXB(name="OUTLET", surface_id="OPEN", xb=(0, GAP, 0, WIDTH, LEN, LEN)))
    api.add_entity(VentXB(name="HOT_PLATE", surface_id="HOT", xb=(0, 0, 0, WIDTH, 0, LEN)))
    api.add_entity(VentXB(name="COLD_PLATE", surface_id="COLD", xb=(GAP, GAP, 0, WIDTH, 0, LEN)))
    for i, z in enumerate((0.05, 0.14, 0.23, 0.32)):                                                      # [G] four foil locations, [A] positions
        api.add_entity(Device(name=f"FOIL_{i + 1}", quantity="SURFACE DEPOSITION", spec_id="SOOT", xyz=(GAP, WIDTH / 2, z), ior=-1))
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for no, tag in ORDER: build(no, tag, out)
    print(len(ORDER), "files")
