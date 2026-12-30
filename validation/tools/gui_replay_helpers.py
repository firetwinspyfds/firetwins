import os, sys, time, tempfile
sys.path.insert(0, os.path.join(os.path.abspath(__file__).rsplit(os.sep, 3)[0], "src"))
from PySide6.QtWidgets import QApplication, QDialog, QCheckBox, QComboBox, QLineEdit
from PySide6.QtCore import QTimer
SH = os.path.join(tempfile.gettempdir(), "gui_case", "shots")
app = QApplication.instance() or QApplication([])
from pyfds.gui.theme import apply_theme, saved_theme
apply_theme(saved_theme(), app, remember=False)
from pyfds.plugins import addon as _addon
_addon.discover_addons = lambda *a, **k: 0      # installed add-ons stay out of the manual screenshots
from pyfds.gui.main_window import MainWindow
win = MainWindow(); win.resize(1500, 900); win.show()
def pump(ms=300):
    end = time.time() + ms / 1000
    while time.time() < end: app.processEvents(); time.sleep(0.01)
def shot(name, w=None):
    pump(400); (w or win).grab().save(os.path.join(SH, name + ".png")); print("shot", name, flush=True)
def fill(vals, name):
    """Called while a modal dialog is open: set the fields, save its picture, accept."""
    d = app.activeModalWidget()
    for k, v in vals.items():
        w = d._fields[k]
        if isinstance(w, QCheckBox): w.setChecked(bool(v))
        elif isinstance(w, QComboBox): w.setCurrentText(str(v))
        else: w.setText(str(v))
    pump(200); d.grab().save(os.path.join(SH, name + ".png")); print("dialog", name, flush=True); d.accept()
def add(tool, vals, name):
    QTimer.singleShot(400, lambda: fill(vals, name)); win._on_add_entity(tool); pump(300)
