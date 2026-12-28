"""Wasson impinging plumes (FDS Validation Guide 3.108) built with the FireTwins API from the guide text, its table and its photo.

Tags: [G] given in the guide, [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only the 8 file names were seen (wasson_test1_12mm ... test6_12mm, test3 also at 25 and 50 mm), in a directory listing. That is where the cell sizes
and the test-3 refinement come from; everything else is from the guide.

Guide: ceiling 1.2 m square at an adjustable height H above the burner top [G]; 30 cm square, 15 cm tall propane burner [G]; HRR 50 or 90 kW and H per test (table) [G];
propane soot yield 0.024 and CO yield 0.005 [G]; front surface temperature of the burner 400 C [G]; heat flux gauge and aspirated thermocouple at the stagnation point [G].
Silent [A]: domain, ceiling construction, run time, radiation settings, gauge and thermocouple positions.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction

TESTS = {1: (50, 0.97), 2: (50, 0.64), 3: (50, 0.49), 4: (90, 1.28), 5: (90, 0.85), 6: (90, 0.64)}   # [G] table: HRR kW, H m
BURNER, BURNER_H, CEIL = 0.30, 0.15, 1.2                                                              # [G]


def VentXB(name, surface_id, xb):
    return Vent(name=name, surface_id=surface_id, x_min=xb[0], x_max=xb[1], y_min=xb[2], y_max=xb[3], z_min=xb[4], z_max=xb[5])


def build(test, dx_mm, out_dir):
    hrr, H = TESTS[test]
    dx = dx_mm / 1000.0
    chid = f"wasson_test{test}_{dx_mm}mm"
    D = 1.8                                           # [A] domain width, 0.3 m beyond the ceiling edge on each side
    zc = BURNER_H + H                                 # [D] underside of the ceiling
    Z = zc + 0.3                                      # [A] domain extends 0.3 m above the ceiling
    n = lambda L: max(4, int(round(L / dx)))
    api = FdsApi(); api.new(chid=chid, title=f"Wasson fire impinging on a ceiling, test {test}, {dx_mm} mm cells")
    api.meshes.add_mesh(ijk=(n(D), n(D), n(Z)), xb=(-D / 2, D / 2, -D / 2, D / 2, 0.0, Z), id="mesh")
    api.set_timing(t_end=60.0)                       # [A]
    api.add_entity(VentXB(name="OPEN_XMIN", surface_id="OPEN", xb=(-D / 2, -D / 2, -D / 2, D / 2, 0.0, Z)))
    api.add_entity(VentXB(name="OPEN_XMAX", surface_id="OPEN", xb=(D / 2, D / 2, -D / 2, D / 2, 0.0, Z)))
    api.add_entity(VentXB(name="OPEN_YMIN", surface_id="OPEN", xb=(-D / 2, D / 2, -D / 2, -D / 2, 0.0, Z)))
    api.add_entity(VentXB(name="OPEN_YMAX", surface_id="OPEN", xb=(-D / 2, D / 2, D / 2, D / 2, 0.0, Z)))
    api.add_entity(VentXB(name="OPEN_TOP", surface_id="OPEN", xb=(-D / 2, D / 2, -D / 2, D / 2, Z, Z)))
    api.add_entity(Reaction(name="PROPANE", fuel="PROPANE", soot_yield=0.024, co_yield=0.005))                       # [G]
    api.add_entity(Material(name="CEILING_BOARD", density=800.0, conductivity=0.2, specific_heat=1.0, emissivity=0.9))  # [A]
    api.add_entity(Surface(name="CEILING", layers=[Layer(material_id="CEILING_BOARD", thickness=0.025)], backing="EXPOSED", color="GRAY"))   # [A]
    api.add_entity(Surface(name="BURNER", heat_release_rate=hrr / BURNER ** 2, tmp_front=400.0, color="RED"))        # [D] HRRPUA over the 0.3 m x 0.3 m top; [G] 400 C
    api.add_entity(Obstruction(name="BURNER", x_min=-BURNER / 2, x_max=BURNER / 2, y_min=-BURNER / 2, y_max=BURNER / 2, z_min=0.0, z_max=BURNER_H,
                               surface_ids=["BURNER", "INERT", "INERT"]))
    api.add_entity(Obstruction(name="CEILING", x_min=-CEIL / 2, x_max=CEIL / 2, y_min=-CEIL / 2, y_max=CEIL / 2, z_min=zc, z_max=zc + 0.025,
                               surface_ids=["INERT", "INERT", "CEILING"]))
    api.add_entity(Device(name="HEAT_FLUX", quantity="GAUGE HEAT FLUX", xyz=(0.0, 0.0, zc), ior=-3, surf_id="CEILING"))   # [G] stagnation point
    api.add_entity(Device(name="GAS_TEMP", quantity="THERMOCOUPLE", xyz=(0.0, 0.0, zc - 0.02)))                          # [G] near the gauge, [A] 2 cm
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in TESTS:
        build(t, 12, out)
    build(3, 25, out); build(3, 50, out)
