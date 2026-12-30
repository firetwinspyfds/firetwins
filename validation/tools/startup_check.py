"""Asks FDS to read and set up every validation input (T_END=0, on a copy) and records which ones it rejects.
Usage: python -I startup_check.py <work folder> ; results.csv there, finished files are skipped on a restart.
"""
import csv, ctypes, os, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from itertools import zip_longest
from pathlib import Path

VAL = Path(__file__).resolve().parents[1]
BIN = VAL.parent / "fds_smv/FDS6/bin"
WORK = Path(sys.argv[1]).resolve()
ENV = dict(os.environ, PATH=f"{BIN};{BIN / 'mpi'};{os.environ['PATH']}", OMP_NUM_THREADS="1")
TIMEOUT = 900
MIN_FREE_GB = 3.0                                         # an input that needs more memory than this leaves free is skipped, not crashed


class _Mem(ctypes.Structure):
    _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in
                ("total", "free", "total_page", "free_page", "total_virtual", "free_virtual", "extended")]


def free_gb():
    m = _Mem(length=ctypes.sizeof(_Mem))
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.free / 2 ** 30


def check(job):
    n, f = job
    d = WORK / f"job{n}"
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    for other in f.parent.iterdir():                      # files an input may read (ramps, geometry), not the other inputs
        if other.is_file() and other.suffix != ".fds":
            shutil.copy(other, d)
    text = f.read_text(encoding="utf-8", errors="replace")
    text, k = re.subn(r"(\bT_END\s*=\s*)[-+0-9.eEdD]+", r"\g<1>0.0", text)
    if not k:
        text = text.replace("&TAIL", "&TIME T_END=0.0 /\n&TAIL")
    (d / f.name).write_text(text, encoding="utf-8")
    start, status, message = time.time(), "", ""
    with (d / "run.log").open("w") as log:
        p = subprocess.Popen([str(BIN / "fds.exe"), f.name], cwd=d, env=ENV, stdout=log, stderr=subprocess.STDOUT)
        while p.poll() is None:
            if free_gb() < MIN_FREE_GB:
                status, message = "TOO LARGE", "needs more memory than this PC has free"
            elif time.time() - start > TIMEOUT:
                status, message = "TIMEOUT", f"not set up within {TIMEOUT} s"
            if status:
                p.kill()
                p.wait()
                break
            time.sleep(0.5)
    if not status:
        out = (d / "run.log").read_text(errors="replace")
        errors = [x.strip() for x in out.splitlines() if "ERROR" in x]
        status = "REJECTED" if errors else ("OK" if "STOP:" in out else f"CRASH {p.returncode}")
        message = " | ".join(errors[:2])
    shutil.rmtree(d, ignore_errors=True)
    return f.relative_to(VAL).as_posix(), status, round(time.time() - start), message


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    res = WORK / "results.csv"
    done = {r[0] for r in csv.reader(res.open(encoding="utf-8"))} if res.exists() else set()
    groups = {}
    for f in sorted(VAL.rglob("*.fds")):
        if "gui" not in f.relative_to(VAL).parts:
            groups.setdefault(f.relative_to(VAL).parts[0], []).append(f)
    ordered = [f for row in zip_longest(*groups.values()) for f in row if f]        # one of each case first
    todo = [f for f in ordered if f.relative_to(VAL).as_posix() not in done]
    print(len(ordered), "inputs,", len(groups), "cases,", len(todo), "to do", flush=True)
    with res.open("a", newline="", encoding="utf-8") as out, ThreadPoolExecutor(1) as pool:
        w = csv.writer(out)
        for row in pool.map(check, enumerate(todo)):
            w.writerow(row)
            out.flush()
    print("finished")


main()
