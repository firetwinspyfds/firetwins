"""Bittern sprinkler experiments (FDS Validation Guide 3.8) built with the FireTwins API from the guide text and its plan-view figure only.

Tags: [G] given in the guide (text, table or figure), [D] derived, [A] an assumption: the guide does not give it.
INDEPENDENCE: no reference input was opened for this case.

Guide: 8 m x 4 m compartment (figure), gypsum-lined (1 cm, 731 kg/m3, 0.90 kJ/kg/K, 0.17 W/m/K, e 0.88), 10 cm concrete floor (2300, 0.88, 1.2, e 0.5);
door 0.8 m wide x 2.1 m high at the east end of the north wall (figure), open in tests 1-10, closed in 11-22 with 0.053 m2 of leakage spread across the door;
two sprinklers 2 m from the end walls and 2 m from the north wall; fire in the centre or the corner (figure); fire area 0.4 x 0.5 m at 0.65 m above the floor;
sprinkler types (table 3.8: RTI 36/95, C 0.4, 68/93 C, offset 2 cm); heat of combustion 21.9 MJ/kg (tests 1-10), 20.4 (12-22); radiative fraction 0.46;
simple chemistry CH1.8 O0.35 N0.06, soot yield 0.227; initial temperature T0 per test.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Vent, Obstruction, Device, Reaction
from pyfds.domain.model.physics import Ramp

L, W = 8.0, 4.0
H = 2.4                        # [A] ceiling height: not given
DX = 0.1                       # [A] cell size
T_END = 400.0                  # [A] s; the latest sprinkler actuation in the table is 330 s
SPRINKLERS = {"Res A": (36.0, 68.0), "Res B": (36.0, 68.0), "SS68": (95.0, 68.0), "SS93": (95.0, 93.0)}   # [G] RTI, activation temperature
C_FACTOR, OFFSET = 0.4, 0.02   # [G]
# [G] table 3.8: (exp, sprinkler 1, sprinkler 2, T0 C, door open, fire position)
TESTS = [
    (1, "Res A", "Res A", 23.7, True, "Center"), (2, "Res A", "Res A", 25.5, True, "Center"), (3, "Res B", "Res B", 25.5, True, "Center"),
    (4, "SS68", "SS68", 25.7, True, "Center"), (5, "SS68", "SS68", 27.5, True, "Center"), (6, "SS68", "SS68", 27.7, True, "Center"),
    (7, "Res A", "Res A", 28.2, True, "Center"), (8, "Res B", "Res B", 27.9, True, "Center"), (9, "Res B", "Res B", 28.9, True, "Center"),
    (10, "Res A", "Res B", 29.4, True, "Center"), (12, "SS68", "Res B", 24.0, False, "Center"), (13, "SS68", "Res B", 24.5, False, "Center"),
    (14, "SS68", "Res B", 24.2, False, "Center"), (15, "SS68", "Res B", 23.7, False, "Center"), (16, "Res B", "Res A", 20.6, False, "Corner"),
    (17, "Res B", "Res A", 23.8, False, "Corner"), (18, "SS68", "Res A", 25.0, False, "Corner"), (19, "SS68", "Res A", 26.4, False, "Corner"),
    (20, "SS68", "Res A", 25.3, False, "Corner"), (21, "SS93", "SS93", 25.2, False, "Corner"), (22, "SS93", "SS93", 25.2, False, "Corner"),
]
# fire (0.4 x 0.5 m) centre position from the plan figure [A]: centre chair about mid-room, corner chair near the north-west corner
FIRE_XY = {"Center": (4.0, 2.3), "Corner": (0.5, 3.5)}
HRR_PEAK = 300.0               # [A] kW: the HRR (from mass loss) is not given; t-squared growth to this peak
ALPHA_T = 150.0                # [A] s, time to 1 MW of a medium-ish t2 fire written as TAU_Q (negative = t2 ramp)


def build(test, out_dir, t_end=T_END):
    num, spr1, spr2, t0, door_open, pos = test
    chid = f"BITTERN_{num}"
    api = FdsApi(); api.new(chid=chid, title=f"Bittern sprinkler experiment {num}")
    P = api.project
    api.meshes.add_mesh(ijk=(round(L / DX), round(W / DX), round(H / DX)), xb=(0, L, 0, W, 0, H), id="room")
    api.set_timing(t_end=t_end)
    P.misc.tmpa = t0                                                                   # [G]
    # materials and surfaces [G]
    api.add_entity(Material(name="GYPSUM", density=731.0, specific_heat=0.90, conductivity=0.17, emissivity=0.88))
    api.add_entity(Material(name="CONCRETE", density=2300.0, specific_heat=0.88, conductivity=1.2, emissivity=0.5))
    api.add_entity(Surface(name="LINING", layers=[Layer(material_id="GYPSUM", thickness=0.01)], color="WHITE"))
    api.add_entity(Surface(name="FLOOR", layers=[Layer(material_id="CONCRETE", thickness=0.10)], color="GRAY"))
    # combustion [G]: simple chemistry from the effective formula, soot yield 0.227, radiative fraction 0.46, heat of combustion per test series
    api.add_entity(Reaction(name="FOAM", c=1.0, h=1.8, o=0.35, n=0.06, soot_yield=0.227, radiative_fraction=0.46,
                            heat_of_combustion=21900.0 if num <= 10 else 20400.0))
    # fire: 0.4 x 0.5 m at 0.65 m above the floor [G]; position from the figure [A]
    fx, fy = FIRE_XY[pos]
    api.add_entity(Surface(name="CHAIR", heat_release_rate=HRR_PEAK / (0.4 * 0.5), tau_q=-ALPHA_T, color="ORANGE"))
    api.add_entity(Obstruction(name="CHAIR_SEAT", x_min=fx - 0.2, x_max=fx + 0.2, y_min=fy - 0.25, y_max=fy + 0.25, z_min=0.55, z_max=0.65, surface_ids=["CHAIR", "INERT", "INERT"]))
    # boundaries: gypsum on walls and ceiling, concrete floor [G]
    for mb, s in (("XMIN", "LINING"), ("XMAX", "LINING"), ("YMIN", "LINING"), ("YMAX", "LINING"), ("ZMAX", "LINING"), ("ZMIN", "FLOOR")):
        api.add_entity(Vent(name=f"WALL_{mb}", surface_id=s, mb=mb))
    # door: 0.8 m wide, 2.1 m high, at the east end of the north wall [G, figure]; y position [A] from the figure
    y1, y2 = W - 0.9, W - 0.1
    if door_open:
        api.add_entity(Vent(name="DOOR", surface_id="OPEN", x_min=L, x_max=L, y_min=y1, y_max=y2, z_min=0.0, z_max=2.1))
    else:      # [G] 0.053 m2 leakage, evenly spread over the door [A: one slot at the floor, 0.53 m x 0.1 m, since the cell is 0.1 m]
        api.add_entity(Vent(name="LEAK", surface_id="OPEN", x_min=L, x_max=L, y_min=y1 + 0.135, y_max=y1 + 0.665, z_min=0.0, z_max=0.1))
    # sprinklers [G]: 2 m from the end walls and from the north wall (figure), under the ceiling
    for k, (kind, x) in enumerate(((spr1, 2.0), (spr2, L - 2.0)), start=1):
        rti, act = SPRINKLERS[kind]
        dev = api.devices.add_sprinkler_link([x, W - 2.0, H - 0.0], rti=rti, activation_temperature=act, c_factor=C_FACTOR, name=f"SPRINKLER {k}")
        next(q for q in api.project.props if q.name == dev.prop_id).offset = OFFSET    # [G] 2 cm glass bulb
    # gas temperatures (a thermocouple column) [A]: the guide says a profile was measured but not where
    for i, z in enumerate((0.3, 0.9, 1.5, 2.0, 2.3)):
        api.add_entity(Device(name=f"TC{i + 1}", quantity="TEMPERATURE", xyz=(4.0, 1.0, z)))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for t in TESTS:
        print(build(t, out))
