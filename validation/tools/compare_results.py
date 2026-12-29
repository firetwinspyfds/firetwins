"""Compares our FDS runs of the guide-only cases with the measured data of the NIST exp repository, draws the website plot and records the outcome
in the case's site_case.json.  Usage: python -I compare_results.py <folder with one sub-folder of FDS output per case>
"""
import csv, json, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
EXP, IMG, RUNS = ROOT / "fds_smv/exp-master", ROOT / "webpage/site/validation/img", Path(sys.argv[1])


def rows(p):
    return list(csv.reader(open(p, encoding="utf-8-sig")))


def num(x):
    try:
        return float(x)
    except ValueError:
        return np.nan


def save(folder, result, measured):
    p = ROOT / "validation" / folder / "site_case.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    d["stage"], d["result"] = 4, d["result"].split("; results:")[0] + "; results: " + result
    d["measured"] = measured
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")


def frankman():
    e = rows(EXP / "Frankman_Vegetation/frankman.csv")
    names, exp = e[0][1:], np.array([num(v) for v in e[2][1:]])
    a = np.array([[num(v) for v in r] for r in rows(RUNS / "frankman/frankman_devc.csv")[2:]])
    fds = a[:, 1:].max(0) - a[0, 1:]
    rel = (fds - exp) / exp
    med = 100 * np.median(abs(rel))
    i = np.arange(len(names))
    plt.figure(figsize=(10, 4.5))
    plt.bar(i - 0.2, exp, 0.4, label="experiment", color="#222222")
    plt.bar(i + 0.2, fds, 0.4, label="FDS, input built in FireTwins", color="#d55e00")
    plt.xticks(i, names, rotation=45, ha="right"); plt.ylabel("peak temperature rise (°C)"); plt.legend(); plt.tight_layout()
    plt.savefig(IMG / "frankman-results.png", dpi=110); plt.close()
    save("frankman", f"does not agree, median difference {med:.0f} %", dict(
        verdict=f"FDS with our input gives a lower peak temperature rise than measured: the median difference is {med:.0f} %. This does not agree with the experiment. "
                "Our input contains values the guide does not give (plate temperature, particle length and layout, cell size), so the gap does not show a fault in FDS.",
        img="frankman-results.png", alt="Peak temperature rise of the 12 fuel elements, experiment and FDS. FDS is lower for 11 of 12.",
        head=["Element", "Experiment (°C)", "Our run (°C)", "Difference"],
        rows=[[n, f"{x:.0f}", f"{y:.1f}", f"{100 * (y - x) / x:+.0f} %"] for n, x, y in zip(names, exp, fds)]))


def restivo():
    E = np.array([[num(v) for v in r] for r in rows(EXP / "Restivo_Experiment/Restivo.csv")[1:]])
    f = rows(RUNS / "restivo/Restivo_line.csv")
    h, F = [c.strip('"') for c in f[1]], np.array([[num(v) for v in r] for r in f[2:]])
    fig, ax = plt.subplots(2, 2, figsize=(10, 6.5))
    table = []
    lines = (("Floor line (z = 0.084 m)", 0, "U_BOTTOM", "-x", "x (m)"), ("Ceiling line (z = 2.916 m)", 2, "U_TOP", "-x", "x (m)"),
             ("Vertical line, x = 3 m", 4, "U_VERT_3M", "-z", "height (m)"), ("Vertical line, x = 6 m", 6, "U_VERT_6M", "-z", "height (m)"))
    for a, (title, col, name, suffix, xlabel) in zip(ax.ravel(), lines):
        ok = ~np.isnan(E[:, col])
        ex, eu = E[ok, col], E[ok, col + 1]
        ok = ~np.isnan(F[:, h.index(name)])
        fx, fu = F[ok, h.index(name + suffix)], F[ok, h.index(name)]
        rms = np.sqrt(np.mean((np.interp(ex, fx, fu) - eu) ** 2))
        table.append([title, f"{eu.max():.3f}", f"{fu.max():.3f}", f"{rms:.3f}"])
        a.plot(ex, eu, "o", ms=4, color="#222222", label="experiment"); a.plot(fx, fu, color="#d55e00", label="FDS, input built in FireTwins")
        a.set_title(title); a.set_xlabel(xlabel); a.set_ylabel("u (m/s)")
    ax[0, 0].legend(fontsize=8); plt.tight_layout(); plt.savefig(IMG / "restivo-results.png", dpi=110); plt.close()
    lo, hi = min(float(r[3]) for r in table), max(float(r[3]) for r in table)
    save("restivo", f"partial agreement, RMS {lo:.2f} to {hi:.2f} m/s", dict(
        verdict=f"The flow pattern is reproduced, but the velocities differ: RMS differences are {lo:.2f} to {hi:.2f} m/s, against an inlet velocity of 0.455 m/s. "
                "We do not count this as agreement. Our input uses a single 0.1 m mesh and runs 300 s; the guide gives neither. This case is not a blind test: "
                "the NIST input was printed to the screen by mistake before ours was written.",
        img="restivo-results.png", alt="Axial velocity along four lines, experiment and FDS. The shapes agree; FDS differs most along the ceiling.",
        head=["Line", "Peak, experiment (m/s)", "Peak, our run (m/s)", "RMS difference (m/s)"], rows=table))


frankman()
restivo()
