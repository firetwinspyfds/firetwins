"""Records a finished guide-only case in one call: the site data (<folder>/site_case.json), the case note (<folder>/metadata.md) and the status row of
V_AND_V_CASE_INDEX.md (case_status.json, read by make_vv_index.py).  Import and call record(...) from a small script, then run make_vv_index.py and
export_site_cases.py.
"""
import json
from pathlib import Path

VAL = Path(__file__).resolve().parents[1]


def record(sec, name, folder, script, built, n_files, diff_text, page, what, given, open_, causes, gaps, independence, extra_notes=""):
    d = dict(sec=sec, stage=2, result=f"Differences found: {diff_text} ({n_files} files)", page=page, folder=folder, script=script, built=built, gen="fds",
             what=what, given=given, open=open_, causes=[list(c) for c in causes], gaps=gaps)
    (VAL / folder / "site_case.json").write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
    (VAL / folder / "metadata.md").write_text(
        f"# {sec} {name}: guide-only generation ({n_files} files)\n\n"
        f"- Generator: `{script}` -> `fds/`. Reference: `fds_smv/fds-master/Validation` (never modified).\n"
        f"- Status: GENERATION COMPLETED. Input comparison: MISMATCH FOUND ({diff_text}). NOT simulated. NOT verified.\n"
        f"- Independence: {independence}\n"
        f"- Given in the guide [G]:\n" + "".join(f"  - {x}\n" for x in given) +
        "- Silent in the guide [A]:\n" + "".join(f"  - {x}\n" for x in open_) +
        "- Main causes of the differences:\n" + "".join(f"  - {a}: {b}\n" for a, b in causes) +
        "- App gaps found and fixed:\n" + "".join(f"  - {x}\n" for x in gaps) + (("\n" + extra_notes + "\n") if extra_notes else ""),
        encoding="utf-8")
    st = VAL / "case_status.json"
    data = json.loads(st.read_text(encoding="utf-8")) if st.exists() else {}
    data[sec] = ["GENERATION COMPLETED", f"MISMATCH FOUND: built from the guide only, {n_files} files, {diff_text}", "not run", f"validation/{folder}"]
    st.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")


def sparse(sec, name, guide_gives, guide_lacks):
    """A case whose guide section describes the experiment but gives too little to build an input: nothing is generated, nothing is invented."""
    f = VAL / "sparse_cases.json"
    data = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    data[sec] = dict(name=name, gives=guide_gives, lacks=guide_lacks)
    f.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    st = VAL / "case_status.json"
    d = json.loads(st.read_text(encoding="utf-8")) if st.exists() else {}
    d[sec] = ["NOT STARTED", "NOT BUILT: the guide section is too sparse to build an input (" + "; ".join(guide_lacks[:3]) + ")", "not run", ""]
    st.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
