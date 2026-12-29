"""Writes webpage/tools/cases.json (the data behind the website's validation register) and the download zips of the guide-only cases.

    python -I export_site_cases.py

Sources: V_AND_V_INVENTORY_DRAFT.md (section, case name), V_AND_V_CASE_INDEX.md (reference file counts), the per-case folders under validation/.
Stage (the ladder on the site): 0 Not started, 1 Generated, 2 Compared, 3 Run, 4 Results compared.  A case is never called validated.
"""
import json
import re
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
VAL = HERE.parent
WEB = VAL.parent / "webpage"

TOPICS = {
    "Compartments and enclosures": "3.3 3.11 3.12 3.18 3.22 3.27 3.29 3.38 3.46 3.52 3.54 3.56 3.58 3.59 3.60 3.62 3.74 3.87 3.88 3.92 3.94",
    "Flames, plumes and burners": "3.6 3.17 3.26 3.34 3.35 3.36 3.48 3.49 3.75 3.78 3.79 3.84 3.97 3.104 3.105 3.108 3.110",
    "Pool and LNG fires": "3.7 3.19 3.45 3.47 3.51 3.64 3.72 3.73 3.82 3.109",
    "Sprinklers, sprays and suppression": "3.8 3.10 3.20 3.43 3.44 3.76 3.90 3.93 3.99 3.107",
    "Tunnels": "3.2 3.16 3.24 3.50 3.89 3.111",
    "Heat flux and surface heating": "3.25 3.28 3.30 3.41 3.42 3.61 3.69 3.71 3.86 3.95",
    "Materials and pyrolysis": "3.1 3.13 3.23 3.31 3.33 3.39 3.40 3.63 3.80 3.85 3.96 3.98",
    "Wildland and vegetation": "3.14 3.15 3.21 3.32 3.55 3.100 3.101",
    "Airflow, ventilation and dispersion": "3.4 3.5 3.9 3.57 3.65 3.66 3.68 3.70 3.77 3.81 3.83 3.103",
    "Structures, facades and large spaces": "3.37 3.53 3.67 3.91 3.102 3.106",
}
TOPIC_OF = {s: t for t, v in TOPICS.items() for s in v.split()}

# stage, short result text, page slug, folder under webpage/site/validation/files (existing cases) -- the four first cases were built with the official input at hand
STATE = {
    "3.1": (4, "No real difference in 16 of 16 input files; 14 of 16 simulated and compared with the experiment", "aalto.html"),
    "3.2": (2, "No real difference in 1 of 1 input file; not simulated", "arup.html"),
    "3.3": (2, "No real difference in 6 of 6 input files; cannot be run with FDS 6.10.1", "atf-corridors.html"),
    "3.4": (4, "No real difference in 3 of 3 input files; all 3 simulated and compared with the correlation", "atmospheric-dispersion.html"),
    "3.5": (2, "Differences found: 188 to 487 per file (3 files)", "backward-facing-step.html"),
    "3.6": (2, "Differences found: about 1,630 per file (47 files)", "beyler-hood.html"),
    "3.7": (2, "Differences found: about 70 per file (13 files)", "bgc-gri-lng.html"),
    "3.8": (2, "Differences found: 56 to 58 per file (21 files)", "bittern-sprinkler.html"),
    "3.9": (2, "Differences found: 265 to 457 per file (40 files)", "bouchair-solar-chimney.html"),
}

# content of the five guide-only case pages (written from validation/<case>/metadata.md and the diff reports)
GUIDE_ONLY = {
    "3.5": dict(folder="backward_facing_step", script="backward_facing_step.py", built="3 of 3 files", gen="fds",
        what="Air flows over a backward-facing step in a channel (Jovic and Driver experiment, Reynolds number 5100). The test measures how well FDS predicts the separated flow behind the step.",
        given=["Step height 0.0098 m, channel length and width in step heights", "Inlet and channel heights (expansion ratio 1.2)", "Synthetic Eddy Method inflow, 100 eddies, RMS velocity 0.5 and 1.0 m/s",
               "Mirror top, periodic sides, open outlet; line devices at four stations"],
        open=["Heights of the three sub-inlets", "The inlet velocity profile (7.2 or 7.72 m/s, ramp)", "Maximum eddy length (guide 0.03 m, NIST input 0.003 m)", "Wall surface, air viscosity, radiation switch, statistics devices"],
        causes=[("Mesh and blocks", "The NIST inputs split the channel into blocks with a multiplier; ours use one block, at the three resolutions of the guide (h/5, h/10, h/20)."), ("Inlet", "Sub-inlet heights, profile and turbulence settings differ."), ("Devices", "Statistics devices and their placement differ.")],
        gaps=["Synthetic Eddy Method inputs (N_EDDY, L_EDDY, VEL_RMS) were not authorable; now they are."]),
    "3.6": dict(folder="beyler_hood", script="beyler_hood.py", built="47 of 47 files", gen="fds",
        what="Small gas and liquid burners under a closed cylindrical hood. The exhaust gas composition is measured at different burner heights and fuel rates.",
        given=["The 47 cases: fuel, heat release rate, burner diameter, burner height", "Hood 100 cm diameter, 48 cm high, two concentric cylinders", "3 cm cells, adiabatic boundaries", "Two-step simple chemistry, 500 C critical flame temperature, a minimum ignition temperature per fuel"],
        open=["The staircase shape of the cylinders and the exhaust location", "Exhaust flow rate", "Soot and CO yields (given only as 'from Tewarson')", "Ignition temperatures, heats of combustion, device positions, run time"],
        causes=[("Hood geometry", "Cell-by-cell shape of the hood, thousands of lines."), ("Exhaust", "Flow rate and location."), ("Fuel data", "Yields, heat of combustion, ignition temperatures."), ("Devices and dump", "Positions and output intervals.")],
        gaps=["Two-step simple chemistry and the ignition-temperature exclusion zone had no editor fields; they do now.", "Surface ramp time (TAU_V) and the default-surface flag had no editor fields; they do now."]),
    "3.7": dict(folder="bgc_gri_lng", script="bgc_gri_lng.py", built="13 of 13 files", gen="fds",
        what="Thirteen liquefied natural gas fires in trenches, with wind. Flame length, tilt, drag and radiated heat were measured.",
        given=["Trench length and width, wind speed and burning rate for every test", "Methane as the fuel, soot yield 0.005, radiative fraction 0.25", "Radiation path length 50 m", "Neutral atmosphere (Obukhov length 1e6 m), roughness 0.1 m, wind speed at 9 m"],
        open=["Computational domain and mesh", "Ambient temperature, humidity and pressure ('in the report')", "Wind direction for each test", "Locations of the heat flux gauges and the flame-tilt logic"],
        causes=[("Domain and mesh", "The NIST input uses a multi-block grid with a ground layer."), ("Ambient and wind", "Temperature, humidity and wind direction differ; test 1 uses 3.6 m/s where the guide's table says 3.8 m/s."), ("Devices and control logic", "Heat flux devices and flame-tilt calculations differ.")],
        gaps=["The radiation path length had no editor field; it does now."]),
    "3.8": dict(folder="bittern", script="bittern.py", built="21 of 21 files", gen="fds",
        what="Chairs burned in an 8 m by 4 m room with two sprinklers. Sprinkler activation times and gas temperatures were measured.",
        given=["Room size, gypsum and concrete properties, door and fire positions", "Sprinkler types: RTI, C-factor, activation temperature, 2 cm offset", "Per-test starting temperature, door open or closed", "Fire area 0.4 by 0.5 m at 0.65 m; heat of combustion, radiative fraction 0.46, soot yield 0.227, foam formula"],
        open=["Heat release curve (the NIST input uses a measured ramp)", "Cell size and run time", "Thermocouple layout and sprinkler activation wiring", "How the 0.053 m2 door leakage is modelled"],
        causes=[("Heat release curve", "Measured ramp vs our growth curve."), ("Mesh and run time", "Cell size and end time."), ("Devices and controls", "Sprinkler activation logic and thermocouple layout."), ("Naming", "Different object IDs make matching objects appear as 'only in one input'.")],
        gaps=["None found: every feature used was already available."]),
    "3.9": dict(folder="bouchair", script="bouchair.py", built="40 of 40 files", gen="fds",
        what="A room with a window and an inlet slot, drawing air through a cavity heated by two hot panels. The air flow rate through the cavity was measured.",
        given=["Room 1.6 by 1.8 by 2.0 m, window 0.5 by 0.6 m, inlet slot 1.4 m wide and 0.1 or 0.4 m high", "Cavity 1.5 m long and 0.1 to 1.0 m wide", "Panels 10 to 40 K above ambient", "Mass flow through the cavity was measured"],
        open=["Where the cavity sits and how tall it is (we read it as a roof chimney; the NIST input uses a vertical channel beside the room)", "Wall materials", "Ambient temperature, mesh, run time", "How the flow is measured"],
        causes=[("Geometry", "A different reading of the figure changes nearly every obstruction and vent."), ("Mesh", "The NIST input uses 12 meshes."), ("Walls", "Layered solid walls vs adiabatic walls."), ("Devices", "Flow and heat-flux devices differ.")],
        gaps=["The editor rejected 144 output quantities that the FDS User Guide documents, including mass flux through a plane, which this test needs. They are now available (155 added in total)."]),
}


def load_case_files():
    """validation/<case>/site_case.json: {"sec", "stage", "result", "page", plus the GUIDE_ONLY fields}; one file per finished case."""
    for f in sorted(VAL.glob("*/site_case.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        sec = d.pop("sec")
        STATE[sec] = (d.pop("stage"), d.pop("result"), d.pop("page"))
        d["causes"] = [tuple(x) for x in d["causes"]]
        GUIDE_ONLY[sec] = d


def main():
    load_case_files()
    idx = {}
    for l in (VAL / "V_AND_V_CASE_INDEX.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| (3\.\d+) \| (.+?) \| (.+?) \| (\d+) \|", l)
        if m:
            idx[m[1]] = int(m[4])
    cases = []
    for l in (VAL / "V_AND_V_INVENTORY_DRAFT.md").read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\| (3\.\d+) \| (.+?) \| (\d+) \|", l)
        if not m:
            continue
        s, name = m[1], m[2].replace("�", "-").replace("Experiments", "Experiments")
        st = STATE.get(s)
        cases.append(dict(sec=s, name=name, topic=TOPIC_OF[s], ref_files=idx.get(s, 0), stage=st[0] if st else 0,
                          result=st[1] if st else "", page=st[2] if st else "", guide_only=s in GUIDE_ONLY))
    simf = VAL / "sim_results.json"
    sim = json.loads(simf.read_text(encoding="utf-8")) if simf.exists() else {}
    for c in cases:
        if c["sec"] in sim:
            c["sim"] = sim[c["sec"]]
    sp = VAL / "sparse_cases.json"
    sparse = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {}
    for c in cases:
        if c["sec"] in sparse:
            c["flag"] = "sparse"; c["result"] = "Not built: the guide gives too little"; c["page"] = "sparse.html#" + c["sec"].replace(".", "-")
    assert len(cases) == 111 and not [c for c in cases if c["sec"] not in TOPIC_OF]
    out = WEB / "tools" / "cases.json"
    out.write_text(json.dumps(dict(cases=cases, guide_only=GUIDE_ONLY, sparse=sparse), indent=1, ensure_ascii=False), encoding="utf-8")
    # downloads: generator script (every value tagged given/derived/assumed), generated inputs, comparison report
    for s, g in GUIDE_ONLY.items():
        src = VAL / g["folder"]
        dst = WEB / "site" / "validation" / "files" / g["folder"]
        dst.mkdir(parents=True, exist_ok=True)
        z = dst / f"{g['folder']}_guide_only.zip"
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
            zf.write(src / g["script"], g["script"])
            zf.write(src / "diff_report.md", "diff_report.md")
            for f in sorted((src / g["gen"]).glob("*.fds")):
                zf.write(f, f"generated_inputs/{f.name}")
        g["zip"] = f"validation/files/{g['folder']}/{z.name}"
        g["zip_kb"] = round(z.stat().st_size / 1024)
    out.write_text(json.dumps(dict(cases=cases, guide_only=GUIDE_ONLY, sparse=sparse), indent=1, ensure_ascii=False), encoding="utf-8")
    print(len(cases), "cases;", {s: GUIDE_ONLY[s]["zip_kb"] for s in GUIDE_ONLY}, "KB")


if __name__ == "__main__":
    main()
