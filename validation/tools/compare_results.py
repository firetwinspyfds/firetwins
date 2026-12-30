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


def sippola():
    exp = {}
    for r in rows(EXP / "Sippola_Aerosol_Deposition/Sippola_deposition_velocity.csv")[1:]:
        for i in range(0, len(r) - 6, 10):
            if r[i].strip():
                exp.setdefault(int(float(r[i])), np.array([num(x) for x in r[i + 4:i + 7]]))
    conc = 1.0e-6 * 1.204                                     # inlet aerosol concentration of our input, kg/m3
    ours = {}
    for n in sorted(exp):
        a = np.array([[num(v) for v in r] for r in rows(RUNS / f"sippola/Sippola_Test_{n:02d}_devc.csv")[2:]])
        late = a[:, 0] >= 10
        ours[n] = np.array([np.polyfit(a[late, 0], a[late, k], 1)[0] / conc for k in (1, 2, 3)])   # deposition velocity, m/s
    names = ("Ceiling", "Wall", "Floor")
    fig, ax = plt.subplots(1, 3, figsize=(12, 4.4))
    for k, (a, name) in enumerate(zip(ax, names)):
        x, y = np.array([exp[n][k] for n in ours]), np.array([ours[n][k] for n in ours])
        lim = [min(x.min(), y.min()) / 2, max(x.max(), y.max()) * 2]
        a.loglog(lim, lim, "k-", lw=0.8)
        for f in (0.5, 2):
            a.loglog(lim, [f * v for v in lim], "k:", lw=0.8)
        smooth = np.array([n <= 16 for n in ours])
        a.loglog(x[smooth], y[smooth], "o", ms=5, color="#d55e00", label="smooth duct")
        a.loglog(x[~smooth], y[~smooth], "s", ms=5, color="#0072b2", label="rough duct")
        a.set_xlim(lim); a.set_ylim(lim); a.set_title(name); a.set_xlabel("experiment (m/s)"); a.set_ylabel("our run (m/s)")
    ax[0].legend(fontsize=8); plt.tight_layout(); plt.savefig(IMG / "sippola-results.png", dpi=100); plt.close()
    table = []
    for label, group in (("Smooth, tests 1-16", range(1, 17)), ("Rough, tests 17-31", range(17, 32))):
        for k, name in enumerate(names):
            rat = np.array([ours[n][k] / exp[n][k] for n in group])
            table.append([label, name, f"{np.median(rat):.2g}", f"{int(np.sum((rat > 1 / 3) & (rat < 3)))} of {len(rat)}"])
    save("sippola", "does not agree, rough ducts about 100 times low on wall and ceiling", dict(
        verdict="Our results do not agree with the measurements. The floor is closest. In the rough ducts the wall and ceiling deposition velocities are typically "
                "about 100 times too low. A likely reason, which we have not tested, is that our input is a 2 m duct with a simple inlet, while the NIST input "
                "models a 14 m periodic duct with forced flow. Our velocity is derived from the slope of the deposited mass and the inlet concentration.",
        img="sippola-results.png", alt="Deposition velocity on ceiling, wall and floor, our run against experiment, 31 tests, logarithmic axes.",
        head=["Duct", "Surface", "Median ratio, our run / experiment", "Within a factor of 3"], rows=table))


frankman()
restivo()
sippola()
