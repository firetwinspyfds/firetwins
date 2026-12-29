"""Rebuild one generated case in the FireTwins window, through the real Edit dialogs, and save it.
usage: python replay.py <case folder name> [fds file name]"""
import os, sys, json, copy, time, glob, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MAXDLG = int(os.environ.get("MAXDLG", "100000"))   # objects per collection that go through a dialog; the rest through the API
case = sys.argv[1]
OUT = os.path.join(tempfile.gettempdir(), "gui_batch", case); SHD = OUT + r"\shots"; os.makedirs(SHD, exist_ok=True)
import gui_replay_helpers as H
H.SH = SHD
from gui_replay_helpers import *
src_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), case, "fds")
name = sys.argv[2] if len(sys.argv) > 2 else sorted(os.path.basename(f) for f in glob.glob(src_dir + r"\*.fds"))[0]
srcpath = os.path.join(src_dir, name)
from pyfds.api.controller import FdsApi
src = FdsApi(); src.load(srcpath)
api = win.api
from PySide6.QtWidgets import QMessageBox
for _n in ('warning','critical','information'):
    setattr(QMessageBox,_n,staticmethod(lambda *a,**k:(log['errors'].append('MSG '+str(a[2])[:160]) if len(a)>2 else None)))
ORDER = [("meshes", "Edit Meshes"), ("species", "Edit Species"), ("reactions", "Edit Reactions"), ("materials", "Edit Materials"),
         ("ramps", "Edit Ramps"), ("surfaces", "Edit Surfaces"), ("particles", "Edit Particles"), ("controls", "Edit Controls"),
         ("obstructions", "Edit Obstructions"), ("holes", "Edit Holes"), ("vents", "Edit Vents"), ("inits", "Edit Inits"), ("devices", "Edit Devices")]
SEEN = {}
log = dict(case=case, file=name, replayed={}, via_api={}, shots=[], errors=[])
def shotd(d, tag):
    d.grab().save(os.path.join(SHD, tag + ".png")); log["shots"].append(tag)
def watch():
    """Every 30 s, say which dialog is open (a stalled replay is otherwise silent)."""
    w = app.activeModalWidget()
    if w is not None:
        print("WATCH", type(w).__name__, w.windowTitle(), str(w.text())[:300] if isinstance(w, QMessageBox) else "", flush=True)
watcher = QTimer(); watcher.timeout.connect(watch); watcher.start(30000)
def replay_one(attr, title, ent, tag):
    def go():
        try:
            d = app.activeModalWidget()
            specs = d.model.fields(d._current)
            vals = d.model.current(ent, specs)
            seen = SEEN.setdefault(attr, {}); n = seen.get(ent.name, 0); seen[ent.name] = n + 1
            tmp = None
            if n:
                tmp = f"{ent.name}__dup{n}"
                for kk in list(vals):
                    if vals[kk] == ent.name and kk.lower() in ("id", "name"): vals[kk] = tmp
            for k, v in vals.items():
                if v is None or v == "" or v == [] or k in ("uid",): continue
                try: d.field_widget(k).set_value(v)
                except Exception as e: log["errors"].append(f"{attr}.{ent.name}.{k}: {str(e)[:60]}")
            if d._byproducts is not None and (vals.get("spec_ids") or vals.get("residue_id")):   # one widget for the four by-product fields
                d._byproducts.load(vals.get("spec_ids"), vals.get("nu_gases"), vals.get("nu_residue"), vals.get("residue_id"))
            typed = {n.lower() for n in type(ent).model_fields}
            for k, v in (getattr(ent, "fds_extra", None) or {}).items():
                try:
                    if k.lower() in typed:                      # the program refuses a typed keyword as an extra: enter it in its field
                        text = str(v).strip().strip("'")
                        if str(getattr(ent, k.lower(), None)).upper() == text.upper(): continue
                        kind = next(s.kind for s in specs if s.name == k.lower())
                        d.field_widget(k.lower()).set_value(float(text) if kind == "float" else int(float(text)) if kind == "int" else text == ".TRUE." if kind == "bool" else text)
                    else:
                        d._add_extra_row(k, str(v))
                except Exception as e: log["errors"].append(f"{attr}.{ent.name} extra {k}: {str(e)[:60]}")
            pump(100)
            if tag: shotd(d, tag)
            d._on_ok()
            if d.isVisible(): log['errors'].append(f'{attr}.{ent.name}: dialog stayed open'); d.reject()
            else:
                made = [e for e in getattr(api, attr).all() if e.name == (tmp or ent.name)]
                if made:
                    if tmp: made[-1].name = ent.name; log["via_api"].setdefault("renamed_duplicates", 0); log["via_api"]["renamed_duplicates"] += 1
                    if attr == "materials" and getattr(ent, "n_o2", None) and not made[-1].n_o2:
                        made[-1].n_o2 = copy.deepcopy(ent.n_o2); log["via_api"]["n_o2"] = log["via_api"].get("n_o2", 0) + 1
        except Exception as e:
            log["errors"].append(f"{attr}.{getattr(ent,'name','?')}: {str(e)[:80]}"); import traceback; traceback.print_exc()
            try: app.activeModalWidget().reject()
            except Exception: pass
    QTimer.singleShot(120, go); win._on_edit_collection(attr, title, new=True); pump(60)
pump(1200)
api.project.chid = src.project.chid; api.project.title = src.project.title
shot("G01_new_project")
for e in src.project.props:                       # property sets first: devices pick them from a list
    api.add_entity(e)
if src.project.props: log["via_api"]["props"] = len(src.project.props)
for attr, title in ORDER:
    ents = list(getattr(src, attr).all())
    if attr == "materials":                      # a residue has to exist before the material that names it
        by = {e.name: e for e in ents}; ordered = []
        def visit(m, seen=()):
            text = " ".join([getattr(m, "residue_id", None) or ""] + [str(v) for k, v in (m.fds_extra or {}).items() if k.startswith("MATL_ID")]
                            + [str(getattr(r, "residue_id", None) or "") for r in (getattr(m, "reactions", None) or [])])
            for n, o in by.items():
                if o is not m and n not in seen and o not in ordered and (f"'{n}'" in text or n in text.split()): visit(o, seen + (m.name,))
            if m not in ordered: ordered.append(m)
        for e in ents: visit(e)
        ents = ordered
    for i, e in enumerate(ents[:MAXDLG]):
        print("replay", attr, e.name, flush=True); replay_one(attr, title, e, f"G_{attr}" if i == 0 else None)
    for e in ents[MAXDLG:]:
        api.add_entity(e)
    if ents:
        log["replayed"][attr] = min(len(ents), MAXDLG)
        if len(ents) > MAXDLG: log["via_api"][f"{attr} beyond the first {MAXDLG}"] = len(ents) - MAXDLG
        if attr in ("meshes", "surfaces", "obstructions", "devices"): shot(f"G_view_after_{attr}")
# everything that has no editor, and the project settings, are copied through the api
done = {a for a, _ in ORDER} | {"props"}
for k, v in vars(src.project).items():
    if k.startswith("_") or k in done: continue
    if isinstance(v, list) and v:
        for e in v: api.add_entity(e)
        log["via_api"][k] = len(v)
    elif k in ("params", "misc", "pres", "radi", "dump", "number_format", "fds_version"):
        setattr(api.project, k, copy.deepcopy(v)); log["via_api"][k] = "settings"
shot("G_complete_model")
out = OUT + r"\\" + name
api.save(out)
log["saved"] = out
def norm(p): return sorted(l.strip() for l in open(p, encoding="utf-8", errors="replace").read().replace("\r", "").split("\n") if l.strip())
a, b = norm(out), norm(srcpath)
only_gui = [l for l in a if l not in b]; only_src = [l for l in b if l not in a]
log["lines_gui"] = len(a); log["lines_src"] = len(b); log["only_gui"] = only_gui[:10]; log["only_src"] = only_src[:10]
log["n_diff"] = len(only_gui) + len(only_src)
json.dump(log, open(OUT + r"\replay.json", "w"), indent=1)
print(case, name, "diff lines:", log["n_diff"], "errors:", len(log["errors"]), flush=True)
os._exit(0)
