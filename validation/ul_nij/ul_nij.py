"""UL/NIJ house experiments (FDS Validation Guide 3.94): the one-story ranch house, tests 1, 2 and 5, built with the FireTwins API from the guide text and its floor plan (read as an image).

Tags: [G] given in the guide, [F] read from the drawing (pixel positions scaled by the 11.92 m overall width), [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only file names were seen, in a directory listing: Single_Story_Gas_1/2/5 and Two_Story_Gas_1/4/6; contents opened only after generation.

Guide [G]: ceiling 2.4 m; burner 0.6 m by 0.6 m, surface 0.6 m above the floor, 250 kW; leakage area 0.08 m2 at 10 Pa; all exterior doors and windows closed at the start and opened at the times of the events table; burner off at the table time.
Drawing [F]: outer walls 11.92 m by 7.55 m; the exterior openings (front and back doors, windows A to G with their widths and positions); interior walls and the two gray instrumentation blocks; thermocouple trees at 8 positions.
Not given [A]: wall thickness (0.1 m), window sill and head heights, door height, the burner position (the drawing shows only instrumentation), cell size, wall materials, run time, leakage (no typed input).
The two-story colonial house (Two_Story_Gas_1/4/6) is not built: its two-story plan is too complex to read reliably from the drawing.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Reaction
from pyfds.domain.model.physics import Ramp

W, D, HC, T = 11.92, 7.55, 2.4, 0.1
EVENTS = {   # opening times, s (None = stays closed); burner off
    1: dict(FRONT=300, BACK=1275, A=1260, B=1245, C=1230, D=1215, E=600, F=1200, G=1300, OFF=900),
    2: dict(FRONT=1200, BACK=1860, A=1845, B=1830, C=900, D=None, E=600, F=1815, G=1875, OFF=1500),
    5: dict(FRONT=1290, BACK=300, A=None, B=None, C=None, D=600, E=None, F=1200, G=None, OFF=900),
}
# exterior openings [F]: name, wall ('S' front y=0, 'N' back y=D, 'E' right x=W), (a, b) along the wall, kind
OPEN = [("FRONT", "S", 2.72, 3.61, "door"), ("G", "S", 0.47, 2.25, "win"), ("F", "S", 4.62, 7.29, "win"), ("E", "S", 9.62, 10.47, "win"),
        ("BACK", "N", 0.38, 2.16, "door"), ("A", "N", 3.97, 4.56, "win"), ("B", "N", 6.24, 6.94, "win"), ("C", "N", 10.40, 11.26, "win"),
        ("D", "E", 1.40, 2.26, "win")]
SILL, HEAD, DOOR = 0.9, 2.0, 2.0   # [A]


def build(test, out_dir):
    ev = EVENTS[test]
    chid = f"Single_Story_Gas_{test}"
    api = FdsApi(); api.new(chid=chid, title=f"UL/NIJ ranch house, test {test}")
    api.meshes.add_mesh(ijk=(139, 95, 32), xb=(-1.0, 12.9, -1.0, 8.5, 0, 3.2), id="mesh")                                   # [A] 0.1 m cells around the house
    api.set_timing(t_end=1800.0)                                                                                             # [A]
    api.add_entity(Reaction(name="NATURAL_GAS", c=1, h=4, soot_yield=0.0, radiative_fraction=0.2))                           # [A] burner fuel not stated
    api.add_entity(Material(name="WALL", density=800.0, conductivity=0.2, specific_heat=1.0, emissivity=0.9))                # [A]
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="WALL", thickness=T)], backing="EXPOSED", color="BEIGE"))   # [A]
    api.add_entity(Surface(name="BURNER", heat_release_rate=250.0 / 0.36, ramp_q="BRAMP", color="ORANGE"))                    # [G] 250 kW over 0.36 m2
    api.add_entity(Ramp(name="BRAMP", times=[0.0, 10.0, ev["OFF"], ev["OFF"] + 10.0], values=[0.0, 1.0, 1.0, 0.0]))          # [G] off time, [A] 10 s ramps
    # exterior walls with openings; openings are covered by obstructions removed at the event times [G]
    def wall(name, x0, x1, y0, y1, z0=0.0, z1=HC):
        api.add_entity(Obstruction(name=name, x_min=x0, x_max=x1, y_min=y0, y_max=y1, z_min=z0, z_max=z1, surface_ids=["WALL"] * 3))
    def seg(prefix, fixed, lo, hi, openings, along):
        a = lo
        for k, (nm, p, q, kind) in enumerate(sorted(openings, key=lambda o: o[1])):
            if p > a: put(f"{prefix}_{k}", fixed, a, p, 0.0, HC, along)
            z0, z1 = (0.0, DOOR) if kind == "door" else (SILL, HEAD)
            if z0 > 0: put(f"{prefix}_{nm}_SILL", fixed, p, q, 0.0, z0, along)
            put(f"{prefix}_{nm}_HEAD", fixed, p, q, z1, HC, along)
            cover = (f"{prefix}_{nm}_COVER", fixed, p, q, z0, z1, along)
            t = ev.get(nm)
            if t is not None:
                api.add_entity(Device(name=f"OPEN_{nm}", quantity="TIME", xyz=(0.0, 0.0, 0.0), setpoint=float(t)))           # [G]
            put(cover[0], fixed, p, q, z0, z1, along, devc=f"OPEN_{nm}" if t is not None else None)
            a = q
        if a < hi: put(f"{prefix}_END", fixed, a, hi, 0.0, HC, along)
    def put(name, fixed, a, b, z0, z1, along, devc=None):
        if along == "x": o = Obstruction(name=name, x_min=a, x_max=b, y_min=fixed, y_max=fixed + T, z_min=z0, z_max=z1, surface_ids=["WALL"] * 3)
        else: o = Obstruction(name=name, x_min=fixed, x_max=fixed + T, y_min=a, y_max=b, z_min=z0, z_max=z1, surface_ids=["WALL"] * 3)
        if devc: o.devc_id = devc
        api.add_entity(o)
    seg("S", 0.0, 0.0, W, [(n, a, b, k) for n, w, a, b, k in OPEN if w == "S"], "x")
    seg("N", D - T, 0.0, W, [(n, a, b, k) for n, w, a, b, k in OPEN if w == "N"], "x")
    seg("E", W - T, 0.0, D, [(n, a, b, k) for n, w, a, b, k in OPEN if w == "E"], "y")
    wall("W_WEST", 0.0, T, 0.0, D)
    wall("CEILING", 0.0, W, 0.0, D, HC, HC + 0.1)
    # interior walls [F] (pixel positions of the plan, scale 85.3 px/m, origin lower left)
    for nm, xb in (("BED3_WALL", (5.53, 5.63, 3.5, D)), ("BED1_NORTH", (8.58, W, 3.22, 3.32)), ("BED2_WEST", (9.46, 9.56, 3.22, D)), ("HALL_NORTH", (6.65, 9.46, 4.20, 4.30)),
                   ("DINING_STUB", (0.0, 1.3, 3.46, 3.56)), ("KITCHEN_STUB", (2.37, 4.40, 3.46, 3.56)), ("LIVING_STUB", (5.12, 6.70, 3.46, 3.56)),
                   ("INSTR_A", (7.97, 9.46, 4.24, 6.54)), ("INSTR_B", (7.88, 8.58, 0.10, 3.22)), ("INSTR_C", (2.37, 3.13, 0.10, 2.50))):
        wall(nm, xb[0], xb[1], xb[2], xb[3])
    bx, by = 4.5, 1.5                                                                                                        # [A] burner in the living room
    api.add_entity(Obstruction(name="BURNER_BASE", x_min=bx - 0.3, x_max=bx + 0.3, y_min=by - 0.3, y_max=by + 0.3, z_min=0.0, z_max=0.6, surface_ids=["INERT"] * 3))   # [G]
    api.add_entity(Vent(name="BURNER", surface_id="BURNER", x_min=bx - 0.3, x_max=bx + 0.3, y_min=by - 0.3, y_max=by + 0.3, z_min=0.6, z_max=0.6))
    tcs = [("BEDROOM1", 10.0, 1.5), ("BEDROOM2", 10.5, 6.0), ("BEDROOM3", 6.5, 5.5), ("HALLWAY", 8.3, 3.7), ("LIVING", 5.0, 1.5), ("DINING", 1.5, 1.8), ("KITCHEN_E", 5.0, 5.7), ("KITCHEN_W", 2.5, 5.7)]   # [F] approximate
    for i, (nm, x, y) in enumerate(tcs):
        for j, z in enumerate((0.3, 0.9, 1.5, 2.1)):
            api.add_entity(Device(name=f"{i + 1}TC_{nm}_{j + 1}", quantity="THERMOCOUPLE", xyz=(x, y, z)))                   # [A] heights
    p = os.path.join(out_dir, chid + ".fds"); api.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in EVENTS: print(build(t, out))
