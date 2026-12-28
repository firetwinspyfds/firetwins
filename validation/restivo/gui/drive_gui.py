import h as H
H.SH = H.os.path.join(H.tempfile.gettempdir(), "gui_case", "shots_r")
from h import *
import h as H
SH = H.SH
L, W, HT = 9.0, 3.0, 3.0; SLOT, EXH = 0.168, 0.48
def edit(attr, title, vals, tag=None):
    def go():
        d = app.activeModalWidget()
        for k, v in vals.items(): d.field_widget(k).set_value(v)
        pump(250)
        if tag: d.grab().save(os.path.join(SH, tag + ".png")); print("dialog", tag, flush=True)
        d._on_ok()
    QTimer.singleShot(500, go); win._on_edit_collection(attr, title, new=True); pump(250)
pump(1500)
win.api.project.chid = "Restivo"; win.api.project.title = "Restivo compartment air flow experiment"
shot("R01_new_project")
add("add_mesh", dict(ijk="90,30,30", xb="0,9,0,3,0,3", name="mesh"), "R02_mesh")
shot("R03_domain_in_view")
win.api.set_timing(t_end=300.0)
edit("surfaces", "Edit Surfaces", dict(name="INLET", vel=-0.455, color="BROWN"), "R04_surface_inlet")
edit("vents", "Edit Vents", dict(name="INLET", surface_id="INLET", x_min=0, x_max=0, y_min=0, y_max=W, z_min=HT - SLOT, z_max=HT), "R05_vent_inlet_slot")
edit("vents", "Edit Vents", dict(name="EXHAUST", surface_id="OPEN", x_min=L, x_max=L, y_min=0, y_max=W, z_min=0, z_max=EXH), "R06_vent_exhaust")
shot("R07_room_with_openings")
add("add_slice", dict(quantity="VELOCITY", plane="Y", position=W / 2, name="VEL"), "R08_slice")
win.api.slices.update("VEL", vector=True)
for x in (3.0, 6.0):
    edit("devices", "Edit Devices", dict(name=f"U_VERT_{int(x)}M", quantity="U-VELOCITY", xb=(x, x, W / 2, W / 2, 0.0, HT), points=60), "R09_device_vertical_array" if x == 3.0 else None)
for nm, z in (("U_BOTTOM", 0.084), ("U_TOP", HT - 0.084)):
    edit("devices", "Edit Devices", dict(name=nm, quantity="U-VELOCITY", xb=(0.0, L, W / 2, W / 2, z, z), points=90), "R10_device_horizontal_array" if nm == "U_BOTTOM" else None)
shot("R11_complete_model")
CASE_DIR = os.path.join(tempfile.gettempdir(), "gui_case", "restivo")
os.makedirs(CASE_DIR, exist_ok=True)
win.api.save(os.path.join(CASE_DIR, "Restivo.fds"))
print("saved", flush=True)
