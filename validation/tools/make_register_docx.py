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
    if c["stage"] == 4: return "Built, compared and simulated"
    if c["sec"] in go: return "Built from the guide only, compared with NIST input"
    return "Input compared with NIST input"
n = collections.Counter(status(c) for c in cases)
d = docx.Document()
d.add_heading("FireTwins V&V Case Register", 0)
d.add_paragraph("Status as of 2026-12-21. Source: validation/ in the FireTwins repository and the case pages on the FireTwins website. 111 cases of the FDS Validation Guide, chapter 3.")
d.add_heading("1. Summary", 1)
t = d.add_table(rows=1, cols=2); t.style = "Light Grid Accent 1"
t.rows[0].cells[0].text, t.rows[0].cells[1].text = "Status", "Cases"
for k, v in sorted(n.items(), key=lambda kv: -kv[1]):
    r = t.add_row().cells; r[0].text, r[1].text = k, str(v)
r = t.add_row().cells; r[0].text, r[1].text = "Total", str(len(cases))
d.add_heading("2. Method and independence", 1)
for s in ("Each guide-only case is built from the text and figures of the Validation Guide with the FireTwins Python API, without reading NIST's input files first. Every value in a generator is tagged [G] given in the guide, [F] read from a figure, [D] derived, or [A] assumed.",
          "The generated inputs are then compared with NIST's with fdsdiff. Every difference is recorded and the cases that were not fully independent say so on their pages (3.77 Restivo: reference input printed by mistake).",
          "Generated inputs were then run with FDS 6.10.1 on a 2-core machine, the first file of each case, capped at 30 minutes: the 'FDS run' column gives the outcome (completed, partial with the simulated time reached, or failed). No run is compared with experiment yet. Only 2 cases (Aalto, the cone and room-corner series) have simulations compared with experiment.",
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
d.add_heading("4. Application gaps found", 1)
for s in ("No typed leakage area or localized leakage (VTT, OLIVE-Fire, UL/NIJ).", "No periodic flow-only vent or grid stretching (TRNZ) (Sippola, LNG Dispersion).",
          "No Nusselt number override for surface heat transfer (Loughborough).", "Species aerosol and deposition options are written only as extra keywords (NIST soot gauge, Sippola).",
          "The ramp pause at a set oxygen level is not built (UMD Line Burner). Surface HORIZONTAL, per-reaction MATL products and N_O2 remain.",
          "Fixed since the survey began: Surface MASS_FRACTION (commit e7b718b) and WIND U_STAR and TMP_REF (commit 34c599c)."):
    d.add_paragraph(s, style="List Bullet")
out = os.path.join(HERE, "..", "FireTwins_VV_Case_Register_2026-12-21.docx")
d.save(out); print(out, dict(n))
