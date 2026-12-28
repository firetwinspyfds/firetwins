"""Bouchair solar chimney (FDS Validation Guide 3.9) built with the FireTwins API from the guide text and its figure only.

Tags: [G] given in the guide (text or figure), [D] derived, [A] an assumption: the guide does not give it.
INDEPENDENCE: no reference input was opened. The 40 reference FILE NAMES (SC_p4_p2_50 ...) were seen in a directory listing; the reading
p1/p4 = 0.1/0.4 m slot, 1p/p1/p2/p3/p5 = 1.0/0.1/0.2/0.3/0.5 m cavity and 30-60 = panel temperature in C is an inference [A] used only to name files.

Guide/figure: compartment 1.6 m x 1.8 m x 2.0 m inside; window 0.5 m x 0.6 m in one side wall; inlet slot 1.4 m wide, 0.1 or 0.4 m high, bottom 0.1 m above the
floor; roof cavity 1.5 m long, 0.1/0.2/0.3/0.5/1.0 m wide (the hot panels are its two long sides) ; panels 10, 20, 30 or 40 K above ambient; the mass flow of
air through the cavity was measured.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Obstruction, Vent, Device

LX, LY, LZ = 1.6, 1.8, 2.0     # [G] interior
WALL = 0.1                     # [A] wall and roof thickness
SLOT_W, SLOT_Z0 = 1.4, 0.1     # [G]
WIN_W, WIN_H, WIN_Z0 = 0.5, 0.6, 0.7    # [G] size; sill height [A] from the figure
CAV_L = 1.5                    # [G]
CAV_H = 1.0                    # [A] height of the thermal cavity above the roof: not given
PANEL_T = 0.05                 # [A] panel thickness
T_AMB = 20.0                   # [A]
DX = 0.05                      # [A]
T_END = 600.0                  # [A]
SLOTS = {"p1": 0.1, "p4": 0.4}
WIDTHS = {"p1": 0.1, "p2": 0.2, "p3": 0.3, "p5": 0.5, "1p": 1.0}
TEMPS = (30, 40, 50, 60)       # panel temperature C = ambient + 10..40 K [G]


def build(slot_key, width_key, t_panel, out_dir, t_end=T_END):
    slot_h, w = SLOTS[slot_key], WIDTHS[width_key]
    chid = f"SC_{slot_key}_{width_key}_{t_panel}"
    api = FdsApi(); api.new(chid=chid, title=f"Bouchair solar chimney: slot {slot_h} m, cavity {w} m, panels {t_panel} C")
    P = api.project
    m = 0.4                                                           # [A] free space around the building
    x0, x1 = -WALL - m, LX + WALL + m
    y0, y1 = -WALL - m, LY + WALL + m
    z1 = LZ + WALL + CAV_H + 0.3
    nx, ny, nz = round((x1 - x0) / DX), round((y1 - y0) / DX), round(z1 / DX)
    api.meshes.add_mesh(ijk=(nx, ny, nz), xb=(x0, x0 + nx * DX, y0, y0 + ny * DX, 0.0, nz * DX), id="domain")
    api.set_timing(t_end=t_end)
    P.misc.tmpa = T_AMB
    api.add_entity(Surface(name="WALL", adiabatic=True, color="GRAY"))                       # [A] insulated test box
    api.add_entity(Surface(name="PANEL", tmp_front=float(t_panel), color="RED"))             # [G] hot panels, fixed temperature
    for mb in ("XMIN", "XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    api.add_entity(Vent(name="FLOOR_OUT", surface_id="INERT", mb="ZMIN"))
    S = ["WALL"] * 3
    # box: west wall (with the window), east wall, south wall (with the slot), north wall, floor, roof (with the cavity opening)  [G geometry]
    xc = LX / 2
    cy = LY / 2                                                         # cavity centred over the room [A]
    ox0, ox1 = xc - CAV_L / 2, xc + CAV_L / 2
    oy0, oy1 = cy - w / 2, cy + w / 2
    def box(n, a, b, c, d, e, f):
        api.add_entity(Obstruction(name=n, x_min=a, x_max=b, y_min=c, y_max=d, z_min=e, z_max=f, surface_ids=S))
    wy0, wy1 = (LY - WIN_W) / 2, (LY + WIN_W) / 2
    box("W_LOW", -WALL, 0, -WALL, LY + WALL, 0, WIN_Z0); box("W_HIGH", -WALL, 0, -WALL, LY + WALL, WIN_Z0 + WIN_H, LZ)
    box("W_S", -WALL, 0, -WALL, wy0, WIN_Z0, WIN_Z0 + WIN_H); box("W_N", -WALL, 0, wy1, LY + WALL, WIN_Z0, WIN_Z0 + WIN_H)   # window in the west wall [A: side, centre]
    box("E_WALL", LX, LX + WALL, -WALL, LY + WALL, 0, LZ)
    sx0, sx1 = (LX - SLOT_W) / 2, (LX + SLOT_W) / 2
    box("S_LOW", -WALL, LX + WALL, -WALL, 0, 0, SLOT_Z0); box("S_HIGH", -WALL, LX + WALL, -WALL, 0, SLOT_Z0 + slot_h, LZ)
    box("S_W", -WALL, sx0, -WALL, 0, SLOT_Z0, SLOT_Z0 + slot_h); box("S_E", sx1, LX + WALL, -WALL, 0, SLOT_Z0, SLOT_Z0 + slot_h)   # slot in the south wall [A]
    box("N_WALL", -WALL, LX + WALL, LY, LY + WALL, 0, LZ)
    # roof with the cavity opening
    box("R_S", -WALL, LX + WALL, -WALL, oy0, LZ, LZ + WALL); box("R_N", -WALL, LX + WALL, oy1, LY + WALL, LZ, LZ + WALL)
    box("R_W", -WALL, ox0, oy0, oy1, LZ, LZ + WALL); box("R_E", ox1, LX + WALL, oy0, oy1, LZ, LZ + WALL)
    # cavity: two hot panels on its long sides [G], end walls [A]
    zc0, zc1 = LZ + WALL, LZ + WALL + CAV_H
    api.add_entity(Obstruction(name="PANEL_S", x_min=ox0, x_max=ox1, y_min=oy0 - PANEL_T, y_max=oy0, z_min=zc0, z_max=zc1, surface_ids=["PANEL"] * 3))
    api.add_entity(Obstruction(name="PANEL_N", x_min=ox0, x_max=ox1, y_min=oy1, y_max=oy1 + PANEL_T, z_min=zc0, z_max=zc1, surface_ids=["PANEL"] * 3))
    api.add_entity(Obstruction(name="CAV_W", x_min=ox0 - PANEL_T, x_max=ox0, y_min=oy0 - PANEL_T, y_max=oy1 + PANEL_T, z_min=zc0, z_max=zc1, surface_ids=S))
    api.add_entity(Obstruction(name="CAV_E", x_min=ox1, x_max=ox1 + PANEL_T, y_min=oy0 - PANEL_T, y_max=oy1 + PANEL_T, z_min=zc0, z_max=zc1, surface_ids=S))
    # measurement [G: mass flow of air through the cavity]: mass flux through the cavity outlet plane, integrated over its area [A]
    api.add_entity(Device(name="MASS_FLOW_CAVITY", quantity="MASS FLUX Z", xb=(ox0, ox1, oy0, oy1, zc1, zc1), spatial_statistic="AREA INTEGRAL"))
    api.add_entity(Device(name="MASS_FLOW_SLOT", quantity="MASS FLUX Y", xb=(sx0, sx1, 0.0, 0.0, SLOT_Z0, SLOT_Z0 + slot_h), spatial_statistic="AREA INTEGRAL"))
    path = os.path.join(out_dir, chid + ".fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    for s in SLOTS:
        for wk in WIDTHS:
            for t in TEMPS:
                print(build(s, wk, t, out))
