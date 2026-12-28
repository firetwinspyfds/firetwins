"""Frankman vegetation experiments (FDS Validation Guide 3.32) built with the FireTwins API from the guide text only (no figure, no table).

Tags: [G] given in the guide, [D] derived, [A] assumed.
INDEPENDENCE: nothing of the reference input was seen except the file name frankman.fds in a directory listing.

Guide: fuel elements (small excelsior, large excelsior, Ponderosa pine) hung horizontally 15, 25, 35 and 45 cm from a 23 x 15 cm ceramic burner of about 37 kW/m2 radiative flux [G];
hydraulic diameters 0.44, 1.29 and 0.70 mm [G]; cylindrical Lagrangian particles of those diameters [G]; burner modelled as a hot plate of 37 kW/m2 [G];
conductivity 0.1 W/m/K, specific heat 1 kJ/kg/K, density 450 kg/m3, emissivity 1 [G]; crude grid [G].
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from pyfds.api.controller import FdsApi
from pyfds.domain.model import Surface, Material, Layer, Obstruction, Vent, Device, Particle, Init

SIGMA = 5.670374e-8
FUELS = {"SMALL_EXCELSIOR": 0.44e-3, "LARGE_EXCELSIOR": 1.29e-3, "PINE": 0.70e-3}      # [G] hydraulic diameters
DIST = (0.15, 0.25, 0.35, 0.45)                                                       # [G]
BW, BH = 0.23, 0.15                                                                   # [G] burner
T_PLATE = (37000.0 / SIGMA) ** 0.25 - 273.15                                          # [D] black-body temperature giving 37 kW/m2 (emissivity 1)
DX = 0.05                                                                             # [A] 'relatively crude grid'
T_END = 300.0                                                                         # [A]


def build(out_dir):
    api = FdsApi(); api.new(chid="frankman", title="Frankman vegetation: heated excelsior and pine needles")
    api.meshes.add_mesh(ijk=(round(1.0 / DX), round(0.6 / DX), round(0.8 / DX)), xb=(0, 1.0, -0.3, 0.3, 0, 0.8), id="mesh")      # [A]
    api.set_timing(t_end=T_END)
    for mb in ("XMAX", "YMIN", "YMAX", "ZMAX"):
        api.add_entity(Vent(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb))
    api.add_entity(Material(name="VEGETATION", density=450.0, conductivity=0.1, specific_heat=1.0, emissivity=1.0))              # [G]
    api.add_entity(Surface(name="PLATE", tmp_front=T_PLATE, emissivity=1.0, color="ORANGE"))                                  # [G] hot plate
    zc = 0.6                                                                                                                   # [A] element height: burner face centre
    api.add_entity(Obstruction(name="BURNER", x_min=0.0, x_max=0.02, y_min=-BW / 2, y_max=BW / 2, z_min=zc - BH / 2, z_max=zc + BH / 2, surface_ids=["PLATE", "PLATE", "PLATE"]))   # [A] 2 cm thick: a zero-thickness plate on the mesh boundary radiates nothing in FDS 6.10.1 (found by running it); centred on the element line
    for i, (nm, d) in enumerate(FUELS.items()):
        api.add_entity(Surface(name=nm, geometry="CYLINDRICAL", layers=[Layer(material_id="VEGETATION", thickness=d / 2)], color="BROWN"))   # [G] diameter
        api.surfaces.update(nm, length=0.1)                                                                                 # [A] element length (needed by FDS for a cylinder; not in the guide)
        api.surfaces.set_extra(nm, "HORIZONTAL", ".TRUE.")                                                                      # [G] horizontal cylinders: free convection correlation
        api.add_entity(Particle(name=nm, surf_id=nm, color="BROWN", drag_law="CYLINDER", sampling_factor=1, static=True))   # [A] static particles (the element does not move)
        y = (i - 1) * 0.1                                                                                                      # [A] elements side by side across the plume
        for j, x in enumerate(DIST):
            api.add_entity(Init(name=f"{nm}_{int(x * 100)}", part_id=nm, no_xb=True, xyz_center=(x, y, zc), n_particles=1))
            api.add_entity(Device(name=f"TMP_{nm}_{int(x * 100)}", quantity="WALL TEMPERATURE", xyz=(x, y, zc), init_id=f"{nm}_{int(x * 100)}"))   # bound to its particle, as NIST does
    path = os.path.join(out_dir, "frankman.fds"); api.save(path); return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fds")
    os.makedirs(out, exist_ok=True)
    build(out)
