"""Builds validation/V_AND_V_CASE_INDEX.md from the guide's case list, the local NIST reference tree and the round-trip scan.

    python -I make_vv_index.py

Inputs: validation/V_AND_V_INVENTORY_DRAFT.md (guide section, case name, guide page), fds_smv/fds-master/Validation (reference), validation/roundtrip/roundtrip.csv (optional).
Status words: NOT STARTED, REFERENCE FOUND, GENERATION COMPLETED, COMPARISON COMPLETED, MISMATCH FOUND, VERIFIED, SIMULATION RUNNING, SIMULATION COMPLETED, VALIDATION COMPLETED, FAILED.
A case is never VERIFIED just because a file was generated.
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
VAL = HERE.parent
REF = VAL.parent / "fds_smv" / "fds-master" / "Validation"

# guide section -> folder under firemodels/fds Validation. Automatic name matching proposed most; the rest were set by hand. None = folder not identified yet.
OVERRIDE = {
    "3.2": "Arup_Tunnel", "3.8": "Bittern_Sprinkler_Experiments", "3.10": "BRE_Spray", "3.11": "Bryant_Doorway", "3.13": "CAROLFIRE",
    "3.25": "Fleury_Heat_Flux", "3.31": None, "3.33": None, "3.38": "JH_FRA", "3.39": "JH_NIJ", "3.43": "LEMTA_Spray", "3.44": "LEMTA_Spray",
    "3.57": "NIST_He_2009", "3.59": "NIST_NRC_Corner_Effects", "3.69": "NRCC_Facade", "3.71": "NRL_HAI", "3.74": "PRISME", "3.77": "Restivo_Experiment",
    "3.81": "Juelich_SETCOM", "3.85": None, "3.86": "SP_AST", "3.93": "UL_NFPRF", "3.95": "Ulster_SBI", "3.99": "USCG_HAI", "3.102": "USN_Hangars",
    "3.106": "VTT", "3.107": "VTT_Sprays", "3.110": "WTC", "3.58": "NIST_NRC", "3.56": "NIST_FSE_2008",
}
# work done so far: section -> (generated?, level-1 diff state, runs, note)
DONE = {
    "3.1": ("GENERATION COMPLETED", "COMPARISON COMPLETED: 16 of 16 files, 0 real differences", "14 cone cases run; 2 room-corner not completed", "validation/aalto"),
    "3.2": ("GENERATION COMPLETED", "COMPARISON COMPLETED: 1 of 1, 0 real differences", "not run (~30 h)", "validation/arup"),
    "3.3": ("GENERATION COMPLETED", "COMPARISON COMPLETED: 6 of 6, 0 real differences", "cannot run in FDS 6.10.1 (BI-DIRECTIONAL PROBE)", "validation/atf_corridors"),
    "3.4": ("GENERATION COMPLETED", "COMPARISON COMPLETED: 3 of 3, 0 real differences", "3 of 3 run, published", "validation/atmospheric_dispersion"),
    "3.6": ("GENERATION COMPLETED", "MISMATCH FOUND: built from the guide only, about 1,630 real differences per file (hood geometry and unlisted values)", "not run", "validation/beyler_hood"),
    "3.7": ("GENERATION COMPLETED", "MISMATCH FOUND: built from the guide only, 13 files, about 70 real differences each (mesh, domain, ambient, wind direction, trench/ground geometry, devices); REAC, RADI and WIND z0/L agree", "not run", "validation/bgc_gri_lng"),
    "3.8": ("GENERATION COMPLETED", "MISMATCH FOUND: built from the guide and its plan figure, 21 files, 56-58 real differences each (mesh, HRR curve, IDs, activation logic, devices, slices)", "not run", "validation/bittern"),
    "3.9": ("GENERATION COMPLETED", "MISMATCH FOUND: built from the guide and its figure, 40 files, 265-457 real differences each (the layout of the hot cavity is read differently: roof chimney vs vertical channel beside the room)", "not run", "validation/bouchair"),
    "3.10": ("GENERATION COMPLETED", "MISMATCH FOUND: built from the guide only, 24 files, 45 real differences each (domain, spray set-up, radiation angles, measuring devices)", "not run", "validation/bre_spray"),
    "3.5": ("GENERATION COMPLETED", "MISMATCH FOUND: built from the guide only, 294 real differences vs backward_facing_step_10", "guide-only test run only", "validation/backward_facing_step"),
}


import json as _json
_st = VAL / "case_status.json"
if _st.exists():                                   # rows written by tools/case_record.py
    DONE.update({k: tuple(v) for k, v in _json.loads(_st.read_text(encoding="utf-8")).items()})


def cases():
    out = []
    for l in (VAL / "V_AND_V_INVENTORY_DRAFT.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| (3\.\d+) \| (.+?) \| (\d+) \|", l)
        if m: out.append((m[1], m[2], int(m[3])))
    return out


def auto_folder(name, folders):
    import difflib
    norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
    nf = {norm(f): f for f in folders}
    key = norm(re.sub(r"Experiments?|Tests?", "", name))
    best = difflib.get_close_matches(key, list(nf), n=1, cutoff=0.0)
    return nf[best[0]]


def main():
    folders = sorted(p.name for p in REF.iterdir() if p.is_dir())
    scan = defaultdict(lambda: [0, 0, 0, 0])               # folder -> files, ok, differences, failed
    rt = VAL / "roundtrip" / "roundtrip.csv"
    if rt.exists():
        for r in csv.DictReader(open(rt, encoding="utf-8")):
            s = scan[r["case"]]; s[0] += 1; s[{"ok": 1, "differences": 2, "FAILED": 3, "TIMEOUT": 3}[r["status"]]] += 1
    lines = ["# FireTwins V&V case index", "",
             "Scope: the 111 case sets of FDS Validation Guide chapter 3. Reference = firemodels/fds `Validation/` (local copy `fds_smv/fds-master/Validation`, never modified).",
             "'Round-trip' = FireTwins reads the official input and writes it back; the semantic diff counts real differences. It finds read/write gaps, it is NOT independent generation.", "",
             "| Section | Case | Reference folder | Ref files | Round-trip files: no difference / differences (first pass, includes diff-tool noise) / crashed or timed out | FireTwins generated | Input comparison | Simulation |", "|---|---|---|---|---|---|---|---|"]
    mapped, unresolved, started = 0, [], 0
    used = defaultdict(list)
    for n, name, page in cases():
        f = OVERRIDE[n] if n in OVERRIDE else auto_folder(name, folders)
        nfiles = len(list((REF / f / "FDS_Input_Files").rglob("*.fds"))) if f and (REF / f / "FDS_Input_Files").exists() else 0
        if f: mapped += 1; used[f].append(n)
        else: unresolved.append(n)
        s = scan.get(f)
        rtxt = f"{s[1]} / {s[2]} / {s[3]}" if s else "not scanned"
        d = DONE.get(n)
        if d: started += 1
        lines.append(f"| {n} | {name} | {(f + ('' if n in OVERRIDE else ' (name match, unchecked)')) if f else 'TO CONFIRM'} | {nfiles} | {rtxt} | {d[0] if d else ('REFERENCE FOUND' if f else 'NOT STARTED')} | {d[1] if d else 'NOT STARTED'} | {d[2] if d else 'NOT STARTED'} |")
    lines += ["", f"Cases: {len(cases())}; reference folder identified: {mapped}; to confirm: {', '.join(unresolved) or 'none'}; generated so far: {started}.",
              "Folders shared by several guide sections: " + "; ".join(f"{k} ({', '.join(v)})" for k, v in used.items() if len(v) > 1) + ".",
              "Reference folders not mapped to any guide section: " + ", ".join(sorted(set(folders) - set(used))) + "."]
    (VAL / "V_AND_V_CASE_INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(len(cases()), mapped, unresolved)


if __name__ == "__main__":
    main()
