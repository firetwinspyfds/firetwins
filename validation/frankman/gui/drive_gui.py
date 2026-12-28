from h import *
import math
SIGMA = 5.670374e-8
TP = (37000.0 / SIGMA) ** 0.25 - 273.15
BW, BH, ZC = 0.23, 0.15, 0.6
FUELS = {"SMALL_EXCELSIOR": 0.44e-3, "LARGE_EXCELSIOR": 1.29e-3, "PINE": 0.70e-3}
DIST = (0.15, 0.25, 0.35, 0.45)
n = [3]
def edit(attr, title, vals, tag=None, tab=None):
    """Open the Edit dialog for a collection with a fresh object, fill the fields, picture it, press OK."""
    def go():
        d = app.activeModalWidget()
        for k, v in vals.items(): d.field_widget(k).set_value(v)
        if tab is not None:
            for i in range(d.tabs.count()):
                if d.tabs.tabText(i).lower().startswith(tab): d.tabs.setCurrentIndex(i)
        pump(250)
        if tag: d.grab().save(os.path.join(SH, tag + ".png")); print("dialog", tag, flush=True)
        d._on_ok()
    QTimer.singleShot(500, go); win._on_edit_collection(attr, title, new=True); pump(250)
pump(1500)
win.api.project.chid = "frankman"; win.api.project.title = "Frankman vegetation: heated excelsior and pine needles"
shot("F01_new_project")
add("add_mesh", dict(ijk="20,12,16", xb="0,1,-0.3,0.3,0,0.8", name="mesh"), "F02_mesh")
shot("F03_domain_in_view")
QTimer.singleShot(500, lambda: (app.activeModalWidget().grab().save(os.path.join(SH, "F04_sim_params.png")), app.activeModalWidget().reject()))
win._on_simulation_parameters(); win.api.set_timing(t_end=300.0)
edit("materials", "Edit Materials", dict(name="VEGETATION", density=450.0, conductivity=0.1, specific_heat=1.0, emissivity=1.0), "F05_material")
edit("surfaces", "Edit Surfaces", dict(name="PLATE", tmp_front=TP, emissivity=1.0, color="ORANGE"), "F06_surface_plate")
for nm, d in FUELS.items():
    edit("surfaces", "Edit Surfaces", dict(name=nm, geometry="CYLINDRICAL", color="BROWN", length=0.1,
         layers=[dict(material_id="VEGETATION", thickness=d / 2)]), "F07_surface_" + nm if nm == "PINE" else None, tab="layer")
    win.api.surfaces.set_extra(nm, "HORIZONTAL", ".TRUE.")
    edit("particles", "Edit Particles", dict(name=nm, surf_id=nm, color="BROWN", drag_law="CYLINDER", sampling_factor=1, static=True), "F08_particle_" + nm if nm == "PINE" else None)
for mb in ("XMAX", "YMIN", "YMAX", "ZMAX"):
    edit("vents", "Edit Vents", dict(name=f"OPEN_{mb}", surface_id="OPEN", mb=mb), "F09_vent_open" if mb == "XMAX" else None)
edit("obstructions", "Edit Obstructions", dict(name="BURNER", x_min=0, x_max=0.02, y_min=-BW / 2, y_max=BW / 2, z_min=ZC - BH / 2, z_max=ZC + BH / 2, surface_ids=["PLATE", "PLATE", "PLATE"]), "F10_burner")
shot("F11_model_with_burner")
first = True
for i, (nm, d) in enumerate(FUELS.items()):
    y = (i - 1) * 0.1
    for x in DIST:
        edit("inits", "Edit Inits", dict(name=f"{nm}_{int(x*100)}", part_id=nm, no_xb=True, xyz_center=(x, y, ZC), n_particles=1), "F12_init" if first else None)
        edit("devices", "Edit Devices", dict(name=f"TMP_{nm}_{int(x*100)}", quantity="WALL TEMPERATURE", x=x, y=y, z=ZC, init_id=f"{nm}_{int(x*100)}"), "F13_device" if first else None)
        first = False
shot("F14_complete_model")
CASE_DIR = os.path.join(tempfile.gettempdir(), "gui_case", "frankman6")
os.makedirs(CASE_DIR, exist_ok=True)
win.api.save(os.path.join(CASE_DIR, "frankman.fds"))
win.api.validation.validate()
print("saved", repr(win.api.project.title), flush=True)
