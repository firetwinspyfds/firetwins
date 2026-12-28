"""Compare MLRPUA for the smolder / N2 Aalto cases: experiment, NIST (merged reference) input, FireTwins input.

    python -I compare_mlr.py spruce_smolder_25 [more cases]

Reads runs/<case>/{NIST_Run,Firetwins_Run}/<case>_devc.csv and reference/Aalto_Woods/exp/<case-with-kW>.csv
Writes compare/<case>_comparison.png and compare/<case>_metrics.txt.
"""
import csv
import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
AALTO = HERE.parent


def load(path, col):
    rows = list(csv.reader(open(path)))
    names = [c.strip().strip('"') for c in rows[1]]
    i = names.index(col)
    a = np.array([[float(r[0]), float(r[i])] for r in rows[2:] if r and r[0].strip()])
    return a[:, 0], a[:, 1]


def metrics(ref, test, label):
    m = ref[0] <= min(test[0].max(), ref[0].max())
    d = np.interp(ref[0][m], test[0], test[1]) - ref[1][m]
    pk = ref[1].max()
    return (f"{label:36s} MAE {np.mean(abs(d))*1e3:8.4f}  RMSE {np.sqrt(np.mean(d**2))*1e3:8.4f}  "
            f"NRMSE {100*np.sqrt(np.mean(d**2))/pk:6.2f} % of ref peak  "
            f"peak {test[1].max()*1e3:.4f} vs {pk*1e3:.4f} g/m2/s ({100*abs(test[1].max()-pk)/pk:.2f} % diff)")


for case in sys.argv[1:]:
    flux = re.search(r"_(\d+)$", case).group(1)
    exp = load(AALTO.parent / "reference/Aalto_Woods/exp" / re.sub(r"_(\d+)$", r"_\1kW", case) + ".csv"
               if False else AALTO.parent / "reference/Aalto_Woods/exp" / (re.sub(r"_(\d+)$", r"_\1kW", case) + ".csv"), "MLRPUA")
    nist = load(AALTO / f"runs/{case}/NIST_Run/{case}_devc.csv", "MLRPUA")
    ft = load(AALTO / f"runs/{case}/Firetwins_Run/{case}_devc.csv", "MLRPUA")
    lines = [f"{case}  (MLRPUA, kg/m2/s; errors in g/m2/s)",
             f"peak: experiment {exp[1].max()*1e3:.4f} at {exp[0][exp[1].argmax()]:.0f} s | NIST input {nist[1].max()*1e3:.4f} at {nist[0][nist[1].argmax()]:.0f} s | FireTwins input {ft[1].max()*1e3:.4f} at {ft[0][ft[1].argmax()]:.0f} s",
             metrics(nist, ft, "FireTwins vs NIST run"),
             metrics(exp, nist, "NIST run vs experiment"),
             metrics(exp, ft, "FireTwins run vs experiment")]
    (HERE / f"{case}_metrics.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.6))
    ax[0].plot(exp[0] / 60, exp[1] * 1e3, "k-", lw=1, label="Experiment")
    ax[0].plot(nist[0] / 60, nist[1] * 1e3, "b-", lw=1.6, label="FDS 6.10.1, NIST input")
    ax[0].plot(ft[0] / 60, ft[1] * 1e3, "r--", lw=1.6, label="FDS 6.10.1, FireTwins input")
    ax[0].set(xlabel="Time (min)", ylabel="MLRPUA (g/m$^2$/s)", title=f"{case.replace('_', ' ')} kW/m$^2$: mass loss rate per unit area")
    ax[0].legend(); ax[0].grid(alpha=.3)
    ax[1].plot(nist[0] / 60, (np.interp(nist[0], ft[0], ft[1]) - nist[1]) * 1e3, "g-", lw=1.2)
    ax[1].set(xlabel="Time (min)", ylabel="FireTwins - NIST (g/m$^2$/s)", title="Difference between the two runs"); ax[1].grid(alpha=.3)
    plt.tight_layout()
    plt.savefig(HERE / f"{case}_comparison.png", dpi=130)
    plt.close(fig)
