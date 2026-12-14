"""Round-trip fidelity scan: FireTwins reads each official FDS Validation input, writes it back out, and the semantic diff (fdsdiff) compares the two.

This is NOT independent generation from the guide (that is done case by case); it finds what FireTwins cannot read or write, over all inputs at once.
Each file runs in a worker process with a time limit, so one slow file cannot block the scan.

    python -I roundtrip_scan.py <Validation folder> <work dir> [--limit N] [--case Name] [--timeout SECONDS]

Writes <work dir>/roundtrip.csv (one row per file) and <work dir>/gaps.csv (one row per (namelist, kind, parameter) with a count and an example).
"""
import csv
import multiprocessing as mp
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "src"))


def work_one(args):
    """Parse, write and diff one file. Returns (row, [(tag, kind, param, example)])."""
    f, val, tmp = (Path(a) for a in args)
    import fdsdiff
    from pyfds.io.fds_parser import FdsParser
    from pyfds.io.fds_writer import FdsWriter
    case = f.relative_to(val).parts[0]
    out = tmp / case / f.name; out.parent.mkdir(parents=True, exist_ok=True)
    status, real, ben, err, gaps = "ok", 0, 0, "", []
    try:
        proj = FdsParser().parse(str(f))
        out.write_text(FdsWriter().to_string(proj), encoding="utf-8")
        for sev, kind, key, txt in fdsdiff.diff(str(f), str(out)):
            if sev == "REAL":
                real += 1
                param = txt.split("=")[0].split(":")[0] if txt else ""
                gaps.append((key.split()[0].split("#")[0], kind, param, f"{case}/{f.name}: {key} {txt}"[:200]))
            else:
                ben += 1
        if real: status = "differences"
    except Exception as e:                       # a file FireTwins cannot read or write
        status, err = "FAILED", f"{type(e).__name__}: {e}"[:200]
        gaps.append(("(file)", "exception", type(e).__name__, f"{case}/{f.name}: {err}"))
    return (case, f.name, status, real, ben, err), gaps


def main():
    val, work = Path(sys.argv[1]), Path(sys.argv[2])
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    only = sys.argv[sys.argv.index("--case") + 1] if "--case" in sys.argv else None
    tmo = float(sys.argv[sys.argv.index("--timeout") + 1]) if "--timeout" in sys.argv else 90.0
    tmp = work / "out"; tmp.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in val.rglob("*.fds") if "FDS_Input_Files" in p.parts and (only is None or p.relative_to(val).parts[0] in only.split(",")))
    if limit: files = files[:limit]
    rows, gaps, ex, t0 = [], Counter(), {}, time.time()
    pool = mp.Pool(1)
    for i, f in enumerate(files):
        case = f.relative_to(val).parts[0]
        r = pool.apply_async(work_one, ((str(f), str(val), str(tmp)),))
        try:
            row, gl = r.get(timeout=tmo)
        except mp.TimeoutError:
            pool.terminate(); pool = mp.Pool(1)
            row, gl = (case, f.name, "TIMEOUT", 0, 0, f"no result after {tmo:.0f} s ({f.stat().st_size} bytes)"), [("(file)", "timeout", "", f"{case}/{f.name}")]
        rows.append(row)
        for tag, kind, param, example in gl:
            gaps[(tag, kind, param)] += 1; ex.setdefault((tag, kind, param), example)
        if i % 100 == 0: print(i, len(files), f"{time.time() - t0:.0f}s", flush=True)
    pool.terminate()
    with open(work / "roundtrip.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["case", "file", "status", "real_diffs", "benign_diffs", "error"]); w.writerows(rows)
    with open(work / "gaps.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["namelist", "kind", "parameter", "count", "example"])
        for (tag, kind, param), n in gaps.most_common(): w.writerow([tag, kind, param, n, ex[(tag, kind, param)]])
    print("files", len(rows), dict(Counter(r[2] for r in rows)), f"{time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    mp.freeze_support()
    main()
