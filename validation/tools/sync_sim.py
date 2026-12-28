"""Merge FDS run results (fullrun/results.json in the temp folder) into validation/sim_results.json keyed by guide section."""
import json, pathlib, tempfile
VAL = pathlib.Path(__file__).resolve().parents[1]
res = json.load(open(pathlib.Path(tempfile.gettempdir()) / "fullrun" / "results.json"))
out = {}
for f in sorted(VAL.glob("*/site_case.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    r = res.get(d.get("folder"))
    if not r: continue
    st, chid, wall, note, t = r
    out[d["sec"]] = dict(status=st, file=chid, wall_min=round(wall / 60), sim_time=t, note=note)
(VAL / "sim_results.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(len(out), "cases with a run result")
