"""Which parameters of the official Validation inputs have no typed field in FireTwins (they survive an import only as untyped 'fds_extra' text and
cannot be authored in the editor)?   python -I extras_scan.py <Validation folder> <out.csv>
"""
import csv
import multiprocessing as mp
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))


def one(path):
    from pyfds.io.fds_parser import FdsParser
    out = Counter()
    try:
        p = FdsParser().parse(str(path))
    except Exception:
        return out, 1
    def walk(o, tag):
        ex = getattr(o, "fds_extra", None)
        if ex:
            for k in ex:
                out[(tag, k.split("(")[0])] += 1
    for name, val in vars(p).items():
        if name.startswith("_"):
            continue
        items = val if isinstance(val, list) else [val]
        for o in items:
            if hasattr(o, "model_fields"):
                walk(o, name)
                for sub in vars(o).values():
                    if hasattr(sub, "fds_extra"):
                        walk(sub, name)
    return out, 0


if __name__ == "__main__":
    root, outcsv = Path(sys.argv[1]), sys.argv[2]
    files = sorted(root.rglob("*.fds"))
    total, bad = Counter(), 0
    with mp.Pool(2) as pool:
        for c, b in pool.imap_unordered(one, files, chunksize=20):
            total.update(c); bad += b
    with open(outcsv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["collection", "parameter", "occurrences"])
        for (t, k), n in total.most_common():
            w.writerow([t, k, n])
    print(len(files), "files,", bad, "unreadable,", len(total), "distinct untyped parameters")
