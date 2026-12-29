"""UL/NIJ house experiments (FDS Validation Guide 3.94): the one-story ranch house (tests 1, 2, 5) and the two-story colonial house (tests 1, 4, 6), built with the FireTwins API from the guide text and its floor plan (read as an image).

Tags: [G] given in the guide, [F] read from the drawing (pixel positions scaled by the 11.92 m overall width), [D] derived, [A] assumed.
INDEPENDENCE: of the reference folder only file names were seen, in a directory listing: Single_Story_Gas_1/2/5 and Two_Story_Gas_1/4/6; contents opened only after generation.

Guide [G]: ceiling 2.4 m; burner 0.6 m by 0.6 m, surface 0.6 m above the floor, 250 kW; leakage area 0.08 m2 at 10 Pa; all exterior doors and windows closed at the start and opened at the times of the events table; burner off at the table time.
Drawing [F]: outer walls 11.92 m by 7.55 m; the exterior openings (front and back doors, windows A to G with their widths and positions); interior walls and the two gray instrumentation blocks; thermocouple trees at 8 positions.
Not given [A]: wall thickness (0.1 m), window sill and head heights, door height, the burner position (the drawing shows only instrumentation), cell size, wall materials, run time, leakage (no typed input).
Both houses: doors and windows are obstructions that a TIME device removes (INITIAL_STATE=.TRUE.), and the domain sides and top are OPEN.

Colonial house. Guide [G]: first floor ceiling 2.5 m, second 2.8 m, atrium 5.6 m; burner 0.6 m by 0.6 m, surface 0.6 m, 500 kW; events table.
Drawing [F]: walls, openings, atrium voids, stair, 15 thermocouple trees, 9 pressure taps, 6 velocity probes (coordinates taken from the vector drawing).
Not given [A]: the burner position (the guide says the plans show it; none is visible), floor slab and stair construction, sill, head, door and
railing heights, state of interior doors (open), device heights, cell size, materials, run time, leakage (no typed input).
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


def open_boundaries(api):
    for side in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):                                                                   # [A] ambient around the house
        api.add_entity(Vent(name=f"OPEN_{side}", surface_id="OPEN", mb=side))


# ---- two-story colonial house: coordinates are pixels of the plan rendered at 220 dpi (70.25 px/m) [F]
PX, X0, Y01, Y02 = 70.25, 111.0, 779.0, 1667.0          # scale; west inner face; south inner face of floor 1 and floor 2
CW, CD = 15.02, 10.12                                   # inner width and depth
Z1, Z2, ZT = 2.5, 2.8, 5.6                              # [G] first ceiling, second floor level, atrium / second ceiling
CEVENTS = {   # [G] opening times, s (absent = stays closed); burner off
    1: dict(FRONT=600, K=900, L=1200, OFF=1500),
    4: dict(FRONT=600, B=900, K=1260, L=1320, OFF=1200),
    6: dict(FRONT=1200, A=900, K=600, OFF=1500),
}
# exterior openings [F]: name, level, wall, (a, b) in pixels along the wall, kind
COPEN = [("G", 1, "S", 181, 241, "win"), ("F", 1, "S", 364, 488, "win"), ("FRONT", 1, "S", 616, 679, "door"), ("E", 1, "S", 955, 1080, "win"),
         ("A", 1, "N", 126, 185, "win"), ("BACK", 1, "N", 403, 528, "door"), ("B", 1, "N", 589, 713, "win"), ("C", 1, "N", 776, 901, "win"),
         ("D", 1, "N", 1030, 1090, "win"), ("H", 1, "W", 82, 141, "win"),
         ("M", 2, "S", 181, 241, "win"), ("L", 2, "S", 368, 492, "win"), ("K", 2, "S", 955, 1080, "win"), ("I", 2, "N", 334, 458, "win"),
         ("J", 2, "N", 1030, 1090, "win")]


def build_colonial(test, out_dir):
    ev = CEVENTS[test]
    chid = f"Two_Story_Gas_{test}"
    api = FdsApi(); api.new(chid=chid, title=f"UL/NIJ colonial house, test {test}")
    api.meshes.add_mesh(ijk=(172, 122, 60), xb=(-1.1, 16.1, -1.1, 11.1, 0.0, 6.0), id="mesh")                               # [A] 0.1 m cells
    api.set_timing(t_end=1800.0)                                                                                             # [A]
    api.add_entity(Reaction(name="NATURAL_GAS", c=1, h=4, soot_yield=0.0, radiative_fraction=0.2))                           # [A]
    api.add_entity(Material(name="WALL", density=800.0, conductivity=0.2, specific_heat=1.0, emissivity=0.9))                # [A]
    api.add_entity(Surface(name="WALL", layers=[Layer(material_id="WALL", thickness=T)], backing="EXPOSED", color="BEIGE"))   # [A]
    api.add_entity(Surface(name="BURNER", heat_release_rate=500.0 / 0.36, ramp_q="BRAMP", color="ORANGE"))                   # [G]
    api.add_entity(Ramp(name="BRAMP", times=[0.0, 10.0, ev["OFF"], ev["OFF"] + 10.0], values=[0.0, 1.0, 1.0, 0.0]))          # [G] off, [A] ramps
    open_boundaries(api)
    count = [0]

    def box(x0, x1, y0, y1, z0, z1, name=None, devc=None):
        count[0] += 1
        o = Obstruction(name=name or f"C{count[0]}", x_min=round(x0, 2), x_max=round(x1, 2), y_min=round(y0, 2), y_max=round(y1, 2),
                        z_min=round(z0, 2), z_max=round(z1, 2), surface_ids=["WALL"] * 3)
        if devc: o.devc_id = devc
        api.add_entity(o)

    def xm(px): return (px - X0) / PX
    def ym(py, level): return ((Y01 if level == 1 else Y02) - py) / PX
    floor = {1: (0.0, Z1), 2: (Z2, ZT)}

    def wall(level, px0, px1, py0, py1, h=None):       # a plan rectangle in pixels; h = height above the floor (default full storey)
        z0, z1 = floor[level]
        box(xm(px0), xm(px1), ym(py1, level), ym(py0, level), z0, z1 if h is None else z0 + h)

    def slant(level, a, b, door=None, h=None):         # a sloping wall as 0.14 m squares; door = (s0, s1) fraction left open below 2.0 m
        (ax, ay), (bx, by) = a, b
        z0, z1 = floor[level]
        n = int(max(abs(bx - ax), abs(by - ay)) / (0.1 * PX)) + 1
        for i in range(n + 1):
            f = i / n
            x, y = xm(ax + f * (bx - ax)), ym(ay + f * (by - ay), level)
            lo = z0 + 2.0 if door and door[0] <= f <= door[1] else z0
            box(x - 0.07, x + 0.07, y - 0.07, y + 0.07, lo, z1 if h is None else z0 + h)

    # ---- exterior walls, one storey at a time; openings are filled by covers that the TIME devices remove [G]
    for name, t in ev.items():
        if name != "OFF":
            api.add_entity(Device(name=f"OPEN_{name}", quantity="TIME", xyz=(0.0, 0.0, 0.0), setpoint=float(t), initial_state=True))
    spans = {"S": (-T, CW + T), "N": (-T, CW + T), "W": (0.0, CD), "E": (0.0, CD)}
    for level, (za, zb) in ((1, (0.0, Z2)), (2, (Z2, ZT))):
        for side, (lo, hi) in spans.items():
            def piece(a, b, z0, z1, name=None, devc=None):
                if side == "S": box(a, b, -T, 0.0, z0, z1, name, devc)
                elif side == "N": box(a, b, CD, CD + T, z0, z1, name, devc)
                elif side == "W": box(-T, 0.0, a, b, z0, z1, name, devc)
                else: box(CW, CW + T, a, b, z0, z1, name, devc)
            ops = []
            for nm, lv, w, p, q, kind in COPEN:
                if lv == level and w == side:
                    a, b = (xm(p), xm(q)) if side in "SN" else (ym(q, level), ym(p, level))
                    ops.append((a, b, nm, kind))
            at = lo
            for a, b, nm, kind in sorted(ops):
                piece(at, a, za, zb)
                sill, head = (za, za + DOOR) if kind == "door" else (za + SILL, za + HEAD)
                if sill > za: piece(a, b, za, sill)
                piece(a, b, head, zb)
                piece(a, b, sill, head, f"{nm}_COVER", f"OPEN_{nm}" if nm in ev else None)
                at = b
            piece(at, hi, za, zb)
    box(-T, CW + T, -T, CD + T, ZT, ZT + 0.1, "ROOF_CEILING")

    # ---- floor 1 interior [F]; black door segments are left open below 2.0 m [A]
    for r in ((111, 181, 411, 418), (175, 181, 418, 604), (261, 268, 411, 604), (268, 458, 461, 469), (451, 458, 411, 461),
              (111, 193, 604, 611), (248, 318, 604, 611), (311, 318, 461, 779), (531, 593, 411, 469), (531, 593, 534, 551),
              (531, 593, 684, 691), (531, 538, 691, 779), (587, 593, 691, 707), (587, 593, 762, 779),
              (722, 732, 534, 779), (805, 815, 544, 688), (805, 899, 534, 544), (889, 899, 544, 779), (944, 954, 68, 289), (1073, 1166, 408, 418)):
        wall(1, *r)
    for a, b, c, d in ((193, 248, 604, 611), (587, 593, 707, 762)):                        # laundry and front closet doors: wall above 2.0 m
        box(xm(a), xm(b), ym(d, 1), ym(c, 1), 2.0, Z1)
    wall(1, 111, 175, 418, 604); wall(1, 268, 311, 469, 604)   # solid gray blocks; the gray area by the back door holds tree 7, so it is not solid [A]
    slant(1, (949, 289), (1073, 411), door=(0.13, 0.46))                                  # den

    # ---- floor 2 interior [F]
    for r in ((248, 258, 956, 1372), (312, 322, 1424, 1667), (317, 816, 1418, 1428), (535, 545, 956, 1306), (462, 545, 1306, 1316),
              (462, 473, 1316, 1337), (462, 473, 1390, 1424), (944, 954, 956, 1181), (1019, 1029, 1222, 1272), (968, 1166, 1272, 1281),
              (967, 977, 1281, 1448), (967, 1166, 1445, 1455), (890, 899, 1418, 1667), (890, 904, 1418, 1428), (963, 967, 1418, 1428),
              (535, 545, 1428, 1667), (595, 604, 1428, 1667), (806, 816, 1424, 1575)):
        wall(2, *r)
    wall(2, 977, 1166, 1281, 1445)                                                        # instrumentation block
    box(xm(462), xm(473), ym(1390, 2), ym(1337, 2), Z2 + 2.0, ZT)                         # above the two hallway doors
    box(xm(904), xm(963), ym(1428, 2), ym(1418, 2), Z2 + 2.0, ZT)
    wall(2, 545, 829, 1305, 1317, h=1.0)                                                  # [A] balcony railing over the atrium
    slant(2, (949, 1181), (912, 1222)); slant(2, (912, 1222), (839, 1300), h=1.0); slant(2, (839, 1300), (829, 1313))
    slant(2, (253, 1372), (317, 1424), door=(0.11, 0.81))                                 # master bedroom door
    slant(2, (915, 1206), (966, 1255), door=(0.0, 1.0))                                   # bedroom 2 door
    slant(2, (966, 1270), (1022, 1222))

    # ---- first ceiling / second floor slab, open over the atrium and the stair [F]
    def in_void(x, y):
        px, py = X0 + x * PX, Y02 - y * PX
        atrium = 545 <= px <= 944 and 956 <= py <= 1306 and (px <= 829 or py <= 1181 + (944 - px) * 132 / 115)
        return atrium or (604 <= px <= 889 and 1424 <= py <= 1667)
    nx, ny = int(round(CW / 0.1)), int(round(CD / 0.1))
    strips = {}
    for j in range(ny):
        i = 0
        while i < nx:
            if in_void((i + 0.5) * 0.1, (j + 0.5) * 0.1):
                i += 1; continue
            k = i
            while k < nx and not in_void((k + 0.5) * 0.1, (j + 0.5) * 0.1): k += 1
            rows = strips.setdefault((i, k), [])
            if rows and rows[-1][1] == j: rows[-1][1] = j + 1
            else: rows.append([j, j + 1])
            i = k
    for (i, k), rows in strips.items():
        for j0, j1 in rows:
            box(i * 0.1, CW if k == nx else k * 0.1, j0 * 0.1, CD if j1 == ny else j1 * 0.1, Z1, Z2)

    # ---- stair: lower flight runs south to a landing at 1.4 m, upper flight runs back north [F], 7 steps each [A]
    south, north = ym(1576, 2), ym(1431, 2)
    step = (north - south) / 7
    for i in range(7):
        box(xm(732), xm(806), north - (i + 1) * step, north - i * step, 0.2 * i, 0.2 * (i + 1))
        box(xm(816), xm(889), south + i * step, south + (i + 1) * step, 1.4 + 0.2 * i, 1.6 + 0.2 * i)
    box(xm(732), xm(889), 0.0, south, 1.2, 1.4)

    # ---- burner [G] size and height; position [A] (family room)
    bx, by = 7.6, 7.0
    api.add_entity(Obstruction(name="BURNER_BASE", x_min=bx - 0.3, x_max=bx + 0.3, y_min=by - 0.3, y_max=by + 0.3, z_min=0.0, z_max=0.6, surface_ids=["INERT"] * 3))
    api.add_entity(Vent(name="BURNER", surface_id="BURNER", x_min=bx - 0.3, x_max=bx + 0.3, y_min=by - 0.3, y_max=by + 0.3, z_min=0.6, z_max=0.6))

    # ---- instruments [G] labels, [F] positions, [A] heights
    tcs = [(1, "MASTER_BEDROOM", 2, 392, 1237), (2, "BEDROOM2", 2, 1044, 1167), (3, "BEDROOM3", 2, 988, 1569), (4, "BEDROOM4", 2, 438, 1491),
           (5, "HALL2_EAST", 2, 935, 1346), (6, "HALL2_MIDDLE", 2, 733, 1363), (7, "FAMILY_WEST", 1, 575, 102), (8, "FAMILY_CENTER", 1, 730, 208),
           (9, "DEN", 1, 1060, 234), (10, "LIVING", 1, 1029, 655), (11, "UNDER_HALL", 1, 732, 478), (12, "FOYER", 1, 689, 648),
           (13, "DINING", 1, 431, 621), (14, "LAUNDRY", 1, 211, 691), (15, "KITCHEN", 1, 282, 233)]
    for n, nm, level, px, py in tcs:
        for j, z in enumerate((0.3, 0.9, 1.5, 2.1)):
            api.add_entity(Device(name=f"{n}TC_{nm}_{j + 1}", quantity="THERMOCOUPLE",
                                  xyz=(round(xm(px), 2), round(ym(py, level), 2), round(floor[level][0] + z, 2))))
    taps = [(1, "MASTER_BEDROOM", 2, 265, 1340), (2, "BEDROOM2", 2, 1050, 1264), (3, "BEDROOM3", 2, 988, 1462), (4, "BEDROOM4", 2, 329, 1455),
            (5, "FRONT_CORRIDOR", 1, 701, 771), (6, "LIVING", 1, 921, 771), (8, "DEN", 1, 976, 75), (9, "FAMILY", 1, 923, 75), (10, "KITCHEN", 1, 161, 405)]
    for n, nm, level, px, py in taps:
        api.add_entity(Device(name=f"{n}PT_{nm}", quantity="PRESSURE", xyz=(round(xm(px), 2), round(ym(py, level), 2), floor[level][0] + 1.2)))
    for n, nm, level, side in ((1, "FRONT", 1, "S"), (2, "J", 2, "N"), (3, "K", 2, "S"), (4, "L", 2, "S"), (5, "E", 1, "S"), (6, "A", 1, "N")):
        p, q, kind = next((o[3], o[4], o[5]) for o in COPEN if o[0] == nm)
        zc = floor[level][0] + (DOOR / 2 if kind == "door" else (SILL + HEAD) / 2)
        api.add_entity(Device(name=f"{n}BDP_{nm}", quantity="V-VELOCITY", xyz=(round((xm(p) + xm(q)) / 2, 2), -T / 2 if side == "S" else CD + T / 2, round(zc, 2))))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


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
                api.add_entity(Device(name=f"OPEN_{nm}", quantity="TIME", xyz=(0.0, 0.0, 0.0), setpoint=float(t), initial_state=True))           # [G] removed at time t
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
    open_boundaries(api)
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
    for t in CEVENTS: print(build_colonial(t, out))
