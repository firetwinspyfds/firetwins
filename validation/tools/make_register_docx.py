"""Build the V&V case register Word document from webpage/tools/cases.json (written by export_site_cases.py)."""
import json, os, sys, collections
import docx
from docx.shared import Pt
HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "..", "..", "webpage", "tools", "cases.json"), encoding="utf-8"))
cases, go, sp = data["cases"], data["guide_only"], data["sparse"]
def key(c): return [int(x) for x in c["sec"].split(".")]
cases.sort(key=key)
def status(c):
    if c.get("flag") == "sparse": return "Not built: guide too sparse"
    if c["stage"] == 4: return "Inputs and results compared"
    if c["sec"] in go: return "Inputs compared only: built from the guide alone"
    return "Inputs compared only: built with NIST input at hand"
n = collections.Counter(status(c) for c in cases)
d = docx.Document()
d.add_heading("FireTwins V&V Case Register", 0)
d.add_paragraph("Status as of 2026-12-29. Source: validation/ in the FireTwins repository and the case pages on the FireTwins website. 111 cases of the FDS Validation Guide, chapter 3.")
d.add_heading("1. Summary", 1)
t = d.add_table(rows=1, cols=2); t.style = "Light Grid Accent 1"
t.rows[0].cells[0].text, t.rows[0].cells[1].text = "Status", "Cases"
for k, v in sorted(n.items(), key=lambda kv: -kv[1]):
    r = t.add_row().cells; r[0].text, r[1].text = k, str(v)
r = t.add_row().cells; r[0].text, r[1].text = "Total", str(len(cases))
d.add_paragraph("'Inputs compared' means our input file was compared with NIST's input file. 'Results compared' means our simulation results were compared with "
                "the experiment or a correlation. A case with compared inputs only has not been validated.")
d.add_heading("2. Method and independence", 1)
for s in ("Four cases (3.1 Aalto Woods, 3.2 ArupFire Tunnel, 3.3 ATF Corridors, 3.4 Atmospheric Dispersion) were built with the official NIST input at hand, so they are not independent guide-only builds.",
          "Each guide-only case is built from the text and figures of the Validation Guide with the FireTwins Python API, without reading NIST's input files first. Every value in a generator is tagged [G] given in the guide, [F] read from a figure, [D] derived, or [A] assumed.",
          "The generated inputs are then compared with NIST's with fdsdiff. Every difference is recorded and the cases that were not fully independent say so on their pages (3.77 Restivo: reference input printed by mistake).",
          "Generated inputs were then run with FDS 6.10.1 on a 2-core machine, the first file of each case, capped at 30 minutes: the 'FDS run' column gives the outcome (completed, partial with the simulated time reached, or failed). Results are compared for 3.1 Aalto Woods (14 cone files, with experiment), 3.4 Atmospheric Dispersion (3 files, with the plume-rise correlation), and 3.32 Frankman Vegetation and 3.77 Restivo (guide-only inputs, with experiment; neither agrees well enough to count as validated). The other runs are not compared.",
          "Each built case has a user manual (FireTwins_User_Manual_<case>.docx) linked from its page on the website.",
          "A case is marked 'guide too sparse' when the guide lacks the values to build an input; nothing is invented to fill the gap."):
    d.add_paragraph(s, style="List Bullet")
d.add_heading("3. Case-by-case register", 1)
t = d.add_table(rows=1, cols=5); t.style = "Light Grid Accent 1"
for c, h in zip(t.rows[0].cells, ("Sec.", "Case", "Status", "Result / what was built", "FDS run")): c.text = h
def simtxt(c):
    s = c.get("sim")
    if not s: return "not run"
    if s["status"] == "COMPLETED": return "FDS run completed (%g s)" % float(s["sim_time"])
    if s["status"] == "TIMEOUT": return "FDS run partial: %g s reached (30 min cap)" % float(s["sim_time"])
    return "FDS run failed: " + s["note"][:80]
for c in cases:
    r = t.add_row().cells
    r[0].text, r[1].text, r[2].text = c["sec"], c["name"], status(c)
    r[3].text = go[c["sec"]]["built"] + "; " + c["result"] if c["sec"] in go else c["result"]
    r[4].text = simtxt(c)
for row in t.rows:
    for cell in row.cells:
        for p in cell.paragraphs:
            for run in p.runs: run.font.size = Pt(8)
d.add_heading("4. Files not yet built in partly built cases", 1)
for sec, g in sorted(go.items(), key=lambda kv: key({"sec": kv[0]})):
    w = g["built"].split()
    if len(w) > 2 and w[0] != w[2]:
        d.add_paragraph(sec + " " + next(c["name"] for c in cases if c["sec"] == sec) + ": " + g["built"], style="List Bullet")
d.add_heading("5. Application gaps found", 1)
for s in ("No typed leakage area or localized leakage (VTT, OLIVE-Fire, UL/NIJ).", "No periodic flow-only vent or grid stretching (TRNZ) (Sippola, LNG Dispersion).",
          "No Nusselt number override for surface heat transfer (Loughborough).", "Species aerosol and deposition options are written only as extra keywords (NIST soot gauge, Sippola).",
          "The ramp pause at a set oxygen level is not built (UMD Line Burner). Surface HORIZONTAL, per-reaction MATL products and N_O2 remain.",
          "A material with two reactions cannot take N_O2 per reaction; a loaded cylindrical surface shows GEOMETRY as CARTESIAN in its dialog (it saves correctly); a new liquid material gets N_REACTIONS=1.",
          "Fixed since the survey began: unset PROP values (RTI, C_FACTOR, OFFSET) are no longer written, DEVC TIME_AVERAGED=.FALSE. is kept (0.3.3), Surface MASS_FRACTION (commit e7b718b) and WIND U_STAR and TMP_REF (commit 34c599c)."):
    d.add_paragraph(s, style="List Bullet")
out = os.path.join(HERE, "..", "FireTwins_VV_Case_Register_2026-12-29.docx")
d.save(out); print(out, dict(n))
