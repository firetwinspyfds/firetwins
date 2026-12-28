"""Writes one user manual (docx) per case that was rebuilt in the FireTwins editor, and copies it to the website.

    python -I make_manuals.py [replay folder]

Sources: webpage/tools/cases.json (case notes), validation/sim_results.json (FDS runs), the replay folder (screenshots, saved
input) and, for the two hand-built cases, their FireTwins_GUI_Case document. The saved inputs are kept in validation/<case>/gui/.
"""
import io
import json
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

import docx
from docx.shared import Cm, Pt
from PIL import Image

VAL = Path(__file__).resolve().parent.parent
SITE = VAL.parent / "webpage" / "site" / "validation" / "files"
REPLAY = Path(sys.argv[1] if len(sys.argv) > 1 else Path(tempfile.gettempdir()) / "gui_batch")
HAND = {"frankman": "Frankman", "restivo": "Restivo"}
DATA = json.loads((VAL.parent / "webpage" / "tools" / "cases.json").read_text(encoding="utf-8"))
SIM = json.loads((VAL / "sim_results.json").read_text(encoding="utf-8"))
NAMES = {c["sec"]: c["name"] for c in DATA["cases"]}

EDIT = "Model > Edit {0}... (button New for each object)"
ADD = "Model > Add {0}... ; to change it later, select it in the Project Explorer and open its properties"
# (FDS groups, step title, where in FireTwins, replay screenshot tag, view screenshot tag, figures of the hand-built cases)
STEPS = [
    (("MESH", "MULT"), "The computational mesh", EDIT.format("Meshes"), "meshes", "meshes", {"frankman": "F02 F03", "restivo": "R02 R03"}),
    (("SPEC",), "Species", EDIT.format("Species"), "species", None, {}),
    (("REAC",), "Combustion reaction", EDIT.format("Reactions"), "reactions", None, {}),
    (("MATL",), "Materials", EDIT.format("Materials"), "materials", None, {"frankman": "F05"}),
    (("RAMP",), "Ramps (value tables)", EDIT.format("Ramps"), "ramps", None, {}),
    (("SURF",), "Surfaces", EDIT.format("Surfaces"), "surfaces", "surfaces", {"frankman": "F06 F07", "restivo": "R04"}),
    (("PART",), "Particles", EDIT.format("Particles"), "particles", None, {"frankman": "F08"}),
    (("PROP",), "Device properties", "Model > Add Property / Prop...", None, None, {}),
    (("CTRL",), "Controls", EDIT.format("Controls"), "controls", None, {}),
    (("OBST",), "Obstructions (solid geometry)", ADD.format("Obstruction"), "obstructions", "obstructions", {"frankman": "F10 F11"}),
    (("HOLE",), "Holes", ADD.format("Hole"), "holes", None, {}),
    (("VENT",), "Vents and openings", ADD.format("Vent"), "vents", None, {"frankman": "F09", "restivo": "R05 R06 R07"}),
    (("INIT",), "Initial regions", ADD.format("Init Region / Particle Cloud").replace("Model > Add", "Model > Add"), "inits", None, {"frankman": "F12"}),
    (("DEVC",), "Output devices", "Devices > Add ... ; to change one later, select it in the Project Explorer and open its properties", "devices", "devices", {"frankman": "F13", "restivo": "R09 R10"}),
    (("SLCF", "BNDF", "ISOF", "PROF"), "Output slices and boundary files", "Output > Add ...", None, None, {"restivo": "R08"}),
]
SETTINGS = ("TIME", "DUMP", "MISC", "PRES", "RADI", "COMB", "WIND", "CLIP", "VERS")
# one of the four first cases: built with the official input at hand, so it has no guide-only notes
EXTRA = {"atmospheric_dispersion": ("3.4", dict(
    folder="atmospheric_dispersion", built="3 of 3 files", guide_only=False,
    what="A 75 m stack emits sulfur dioxide with hot air into a 5 m/s wind in a stably stratified atmosphere. The plume height far downwind is compared with an empirical correlation.",
    given=["Stack height 75 m, wind speed 5 m/s", "Three temperature gradients, one per case", "Sulfur dioxide released with hot air"],
    open=["This case was built with the official NIST input at hand, so it is not a guide-only build."],
    causes=[("None of substance", "No real difference in 3 of 3 input files.")])),
    "arup": ("3.2", dict(
    folder="arup", built="1 of 1 file", guide_only=False,
    what="A fire in a road tunnel: a heptane pool fire with temperatures measured along the tunnel.",
    given=["The case description of the FDS Validation Guide, section 3.2"],
    open=["This case was built with the official NIST input at hand, so it is not a guide-only build. The choices taken from it are listed in validation/arup/reference_choices.json."],
    causes=[("Thermocouple property", "Our input also writes RTI=50, C_FACTOR=0.7 and OFFSET=0.1 on the property BIG TC; there is no other real difference.")])),
    "atf_corridors": ("3.3", dict(
    folder="atf_corridors", built="6 of 6 files", guide_only=False,
    what="Corridor fire experiments at 50, 100, 240, 250 and 500 kW and a mixed-power case.",
    given=["The case description of the FDS Validation Guide, section 3.3"],
    open=["This case was built with the official NIST input at hand, so it is not a guide-only build.",
          "The inputs use a bi-directional probe velocity quantity that FDS 6.10.1 does not know, so they stop before the first time step (the official NIST input does the same)."],
    causes=[("None of substance", "No real difference in 6 of 6 input files.")]))}
RECORD = re.compile(r"""^[ \t]*&([A-Z0-9_]+)((?:'[^']*'|"[^"]*"|[^/'"])*)/""", re.M)


def clean(text):
    """No local folder names in a document that goes on the website."""
    text = text.replace("see section 2", "see the notes in section 5")
    return re.sub(r"\b[A-Z]:\\[^\s,;)]*", "a local folder", text)


def records(fds):
    out = []
    for group, body in RECORD.findall(fds):
        if group == "TAIL":
            continue
        body = " ".join(body.split()).strip(" ,")
        m = re.search(r"\bID\s*=\s*('[^']*'|\"[^\"]*\")\s*,?", body)
        ident = m[1][1:-1] if m else ""
        if m:
            body = (body[:m.start()] + body[m.end():]).strip(" ,")
        out.append((group, ident, body))
    return out


DEFAULTS = {("INITIAL_STATE", ".FALSE."), ("TRIP_DIRECTION", "1"), ("DRY", ".FALSE.")}
KEY = re.compile(r"""('[^']*'|"[^"]*")|([A-Z_][A-Z0-9_]*(?:\([^)]*\))?)\s*=""")


def number(m):
    return format(float(m[0]), ".7g")


def meaning(group, body):
    """A record without the things that do not change the model: keyword order, two FDS defaults, digits beyond the 7th."""
    keys = [m for m in KEY.finditer(body) if m[2]]
    pairs = []
    for m, nxt in zip(keys, keys[1:] + [None]):
        v = body[m.end():nxt.start() if nxt else len(body)].strip(" ,")
        if v[:1] not in "'\"":
            v = re.sub(r"-?\d+(\.\d*)?([eE][-+]?\d+)?", number, v)
        if (m[2], v) not in DEFAULTS:
            pairs.append(f"{m[2]}={v}")
    for key in ("MASS_FRACTION", "N_O2"):          # KEY(1) and KEY are the same thing when there is no second entry
        if not any(p.startswith(key + "(2") for p in pairs):
            pairs = [key + p[len(key) + 3:] if p.startswith(key + "(1)=") else p for p in pairs]
    return group, tuple(sorted(pairs))


def compare(original, saved):
    """(records only in the original, records only in the saved file), by meaning."""
    def keyed(text):
        return [(meaning(g, b), f"&{g} {b} /") for g, b in ((g, " ".join(b.split()).strip(" ,")) for g, b in RECORD.findall(text))]
    a, b = keyed(original), keyed(saved)
    out = []
    for mine, other in ((a, b), (b, a)):
        left = Counter(k for k, _ in other)
        only = []
        for k, line in mine:
            if left[k]:
                left[k] -= 1
            else:
                only.append(line)
        out.append(only)
    return out


class Manual:
    def __init__(self):
        self.d = docx.Document()
        self.d.styles["Normal"].font.size = Pt(10)
        self.nfig = 0

    def h(self, text, level=1):
        self.d.add_heading(text, level)

    def p(self, text, style=None):
        return self.d.add_paragraph(clean(text), style=style)

    def bullets(self, items):
        for i in items:
            self.p(i, "List Bullet")

    def table(self, head, rows):
        t = self.d.add_table(rows=1, cols=len(head))
        t.style = "Light Grid Accent 1"
        for c, v in zip(t.rows[0].cells, head):
            c.text = v
        for r in rows:
            for c, v in zip(t.add_row().cells, r):
                c.text = clean(str(v))
                c.paragraphs[0].runs[0].font.size = Pt(8.5) if c.paragraphs[0].runs else None
        self.d.add_paragraph("")

    def figure(self, blob, caption):
        w, h = Image.open(io.BytesIO(blob)).size
        s = min(15.5 / (w / 96 * 2.54), 10.0 / (h / 96 * 2.54), 1.0)
        self.d.add_picture(io.BytesIO(blob), width=Cm(w / 96 * 2.54 * s))
        self.nfig += 1
        self.p(f"Figure {self.nfig}. {caption}").runs[0].italic = True


def hand_figures(case):
    """{'F02': (caption, png bytes)}, further sections, of a hand-built case's document."""
    src = docx.Document(VAL / case / f"FireTwins_GUI_Case_{HAND[case]}_2026-12-22.docx")
    figs, extra, key, cap, on = {}, [], None, "", False
    for p in src.paragraphs:
        blip = p._p.xpath(".//a:blip/@r:embed")
        if p.style.name == "Heading 1":
            on = not p.text.startswith("1.") and "Files" not in p.text and "does not show" not in p.text
            key = None
            if on:
                extra.append(("h", re.sub(r"^\d+\.\s*", "", p.text)))
        elif p.style.name == "Heading 2":
            key, cap = p.text.strip(), ""
        elif blip:
            blob = src.part.related_parts[blip[0]].blob
            if key:
                figs[key] = (cap, blob)
            elif on:
                extra.append(("img", blob))
        elif p.text:
            if key and key not in figs:
                cap = p.text
            elif on:
                extra.append(("b" if p.style.name.startswith("List") else "p", p.text))
    return figs, extra


def build(case, sec, g):
    hand = case in HAND
    extra = []
    if hand:
        figs, extra = hand_figures(case)
        src = sorted((VAL / case / "gui").glob("*gui_built.fds"))[0]
        saved = src
    else:
        log = json.loads((REPLAY / case / "replay.json").read_text(encoding="utf-8"))
        src = VAL / case / "fds" / log["file"]
        saved = VAL / case / "gui" / log["file"]
        made = Path(log["saved"])
        if made.exists():
            saved.parent.mkdir(exist_ok=True)
            shutil.copy(made, saved)
    fds = src.read_text(encoding="utf-8", errors="replace")
    recs = records(fds)
    lost, added = compare(fds, saved.read_text(encoding="utf-8", errors="replace"))
    head = next((x for x in recs if x[0] == "HEAD"), ("HEAD", "", ""))
    chid = re.search(r"CHID\s*=\s*'([^']*)'", fds)
    title = re.search(r"TITLE\s*=\s*'([^']*)'", fds)
    chid, title = chid[1] if chid else src.stem, title[1] if title else ""
    name = NAMES[sec]

    def shot(tag):
        f = REPLAY / case / "shots" / f"{tag}.png"
        return f.read_bytes() if not hand and f.exists() else None

    m = Manual()
    m.d.add_heading("FireTwins User Manual", 0)
    m.p(f"{name} (FDS Validation Guide, section {sec})")
    m.p("From an empty project to a saved FDS input and a run, step by step. The screenshots are from the FireTwins window. "
        "The dialogs were filled by a script, not by hand with the mouse, and the pictures are the windows' own images.")
    m.h("Contents")
    m.bullets(["1. The case", "2. What you need", "3. Build the case", "4. Check, save and compare",
               "5. Run the simulation and view results", "6. Assumptions and limits", "Appendix: the complete input"])

    m.h("1. The case")
    m.p(g["what"])
    m.p(f"This manual builds the file {src.name} (CHID {chid}). Built for this case set: {g['built']}.")
    m.h("What the guide gives", 2)
    m.bullets(g["given"])

    m.h("2. What you need")
    m.bullets(["FireTwins (the model editor) and FireTwins Results (the viewer, started from the Results menu).",
               "FDS 6.10.1 from NIST, to run the model.",
               "The download zip on the case page of the website: build script, generated inputs and comparison report."])

    m.h("3. Build the case")
    m.p("The tables list the values to enter, written as the FDS keywords; each keyword corresponds to a field of the dialog "
        "(the dialog shows the resulting FDS line). Keywords without a field go in the dialog's extra-parameter rows.")
    if not hand and any("beyond the first" in k for k in log["via_api"]):
        m.p("This case has very many objects. Only the first " + str(max(log["replayed"].values())) + " of each type were entered through the dialogs; "
            "the rest were added by the script through the program's interface. To build it by hand, use the build script in the download zip.")
    n = 1
    m.h(f"Step {n}. New project and title", 2)
    m.p("File > New, then File > Project Settings: enter the CHID (the name of every output file) and the title.")
    m.table(["Field", "Value"], [("CHID", chid), ("Title", title)])
    hf = lambda keys: [figs[k] for k in keys.split() if k in figs] if hand else []
    if hand:
        for cap, blob in hf("F01" if case == "frankman" else "R01"):
            m.figure(blob, cap)
    elif shot("G01_new_project"):
        m.figure(shot("G01_new_project"), "A new, empty project.")

    settings = [r for r in recs if r[0] in SETTINGS]
    if settings:
        n += 1
        m.h(f"Step {n}. Simulation settings", 2)
        m.p("Model > Simulation Parameters." + ("" if hand else " (In the scripted build these records were copied in directly, so there is no picture of this dialog.)"))
        m.table(["Record", "Values"], [(f"&{g_}", body or "(defaults)") for g_, _i, body in settings])
        for cap, blob in hf("F04"):
            m.figure(blob, cap)

    used = {"HEAD", *SETTINGS}
    for groups, what, where, tag, view, hands in STEPS:
        used.update(groups)
        mine = [r for r in recs if r[0] in groups]
        if not mine:
            continue
        n += 1
        m.h(f"Step {n}. {what}", 2)
        m.p(where + f"  ({len(mine)} record{'s' if len(mine) > 1 else ''})")
        if "MATL" in groups and any("MATL_ID" in r[2] for r in mine):
            m.p("Create a residue material (for example the char) before the material that names it in MATL_ID; the editor checks that it exists.")
        shown = mine[:30]
        m.table(["Name", "Values"], [(i or f"&{gr} {k + 1}", body) for k, (gr, i, body) in enumerate(shown)])
        if len(mine) > len(shown):
            m.p(f"The other {len(mine) - len(shown)} records follow the same pattern; they are all listed in the appendix.")
        if hand:
            for cap, blob in hf(hands.get(case, "")):
                m.figure(blob, cap)
        else:
            if tag and shot(f"G_{tag}"):
                m.figure(shot(f"G_{tag}"), f"The {tag} editor with the first object filled in.")
            if view and shot(f"G_view_after_{view}"):
                m.figure(shot(f"G_view_after_{view}"), f"The 3D view after adding the {view}.")
    rest = [r for r in recs if r[0] not in used]
    if rest:
        n += 1
        m.h(f"Step {n}. Other records", 2)
        m.p("Records without a step above. Enter them with the matching editor, or as raw records.")
        m.table(["Record", "Name", "Values"], [(f"&{gr}", i, body) for gr, i, body in rest[:40]])
    n += 1
    m.h(f"Step {n}. The complete model", 2)
    if hand:
        for cap, blob in hf("F14" if case == "frankman" else "R11"):
            m.figure(blob, cap)
    elif shot("G_complete_model"):
        m.figure(shot("G_complete_model"), "The complete model.")

    m.h("4. Check, save and compare")
    m.bullets(["Model > Validate Project: read the findings and fix any error.",
               "File > Save keeps the project; File > Export > Export as FDS writes the input."])
    if not lost and not added:
        m.p("The input saved from the editor has the same records as the file listed in the appendix. Keyword order, FDS default values "
            "written out, and digits beyond the seventh are not counted as differences.")
    else:
        m.p(f"The input saved from the editor is not identical: {len(lost)} record(s) of the original are changed or missing "
            f"and {len(added)} record(s) are written differently. Compare your export with the lists below and correct it in a text editor where needed.")
        for label, lines in (("In the original, not in the saved file", lost), ("In the saved file, not in the original", added)):
            if lines:
                m.h(label, 3)
                m.table(["FDS record"], [(l,) for l in lines[:15]])
                if len(lines) > 15:
                    m.p(f"... and {len(lines) - 15} more.")

    m.h("5. Run the simulation and view results")
    m.p("Analysis > Run Simulation (use Locate FDS... if FDS is not found). When the run has written output, open it from the Results menu in FireTwins Results.")
    run = SIM.get(sec)
    if hand:
        m.p("The run made for this manual is described below.")
    elif run and not lost and not added:
        done = {"COMPLETED": f"completed: {float(run['sim_time']):g} s simulated in {run['wall_min']} min on 2 cores",
                "TIMEOUT": f"started without errors and was stopped at the 30 minute limit after {float(run['sim_time']):g} s of simulated time (a partial run)",
                "FAILED": f"failed: {run['note']}"}[run["status"]]
        m.p(f"Our batch run of {run['file']} with FDS 6.10.1 {done}. If FDS rejects a keyword, remove it for the run.")
    else:
        m.p("We have no FDS run result for the input exactly as saved from the editor.")
    for kind, v in extra:
        if kind == "h":
            m.h(v, 2)
        elif kind == "img":
            m.figure(v, "Result from the run.")
        else:
            m.p(v, "List Bullet" if kind == "b" else None)

    m.h("6. Assumptions and limits")
    m.h("What the guide leaves open (our assumptions)", 2)
    m.bullets(g["open"])
    m.h("How this input differs from the official NIST input", 2)
    m.table(["Cause", "What differs"], g["causes"])
    m.p("This manual shows how to build the model in FireTwins. It does not validate the case: unless stated above, no result was compared with the experiment.")

    m.d.add_page_break()
    m.h("Appendix: the complete input")
    text = m.d.add_paragraph().add_run(clean(fds.strip()))
    text.font.name, text.font.size = "Consolas", Pt(7.5)

    out = VAL / case / f"FireTwins_User_Manual_{case}.docx"
    m.d.save(out)
    (SITE / case).mkdir(parents=True, exist_ok=True)
    shutil.copy(out, SITE / case / out.name)
    return m.nfig, len(lost), len(added)


def main():
    by_folder = {g["folder"]: (sec, g) for sec, g in DATA["guide_only"].items()} | EXTRA
    cases = sorted({p.parent.name for p in VAL.glob("*/FireTwins_GUI_Case_*.docx")} | {p.parent.name for p in REPLAY.glob("*/replay.json")})
    for case in cases:
        print(case, "figures %d, lost %d, added %d" % build(case, *by_folder[case]))
    print(len(cases), "manuals")


if __name__ == "__main__":
    main()
