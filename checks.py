"""Consistency checks on S1 File of PMC11081260 that need no random number generator
(except check 2, which only lists the stream positions from blocks.py).

Run:  python checks.py      (needs only the Python standard library)
"""

import csv
import statistics as st
from collections import defaultdict
from pathlib import Path

from blocks import BLOCKS, N, PANELS

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "PMC11081260-enterprise-management-scores.csv", encoding="utf-8")))
col = defaultdict(list)                         # (sheet, panel, column 1-3) -> 100 values
for r in rows:
    col[(r["sheet"], r["panel"], int(r["column"]))].append(float(r["value"]))
design = {(sh, pn, c): a for sh, pn, c, _, a in BLOCKS}     # the whole-number-ish centres a
mean = {k: st.fmean(v) for k, v in col.items()}


def show(title):
    print(f"\n== {title}")


show("1. Cells transcribed")
per_sheet = defaultdict(int)
for r in rows:
    per_sheet[r["sheet"]] += 1
print(f"{len(rows)} numeric cells below the header row: " + ", ".join(f"{s} {n}" for s, n in per_sheet.items()))
print(f"{len(col)} column blocks of {N} cells; {len({r['value'] for r in rows})} distinct values; "
      f"{sum(float(r['value']).is_integer() for r in rows)} whole numbers")
digits = defaultdict(int)
for r in rows:
    digits[len(r["value"].replace(".", "").lstrip("0"))] += 1
print("significant digits stored per cell: " + ", ".join(f"{k} digits: {v}" for k, v in sorted(digits.items(), reverse=True)))

show("2. Stream layout (0-based positions of the draws that fill each sheet)")
spans = sorted((st_, st_ + N - 1, sh) for sh, _, _, st_, _ in BLOCKS)
runs = []
for a, b, sh in spans:
    if runs and a == runs[-1][1] + 1 and runs[-1][2] == sh:
        runs[-1][1] = b
    else:
        runs.append([a, b, sh])
for a, b, sh in runs:
    print(f"  {sh:5} positions {a}-{b}  ({b - a + 1} draws, {(b - a + 1) // N} blocks)")
print(f"  positions 0-{runs[0][0] - 1} ({runs[0][0]} draws) and {runs[1][1] + 1}-{runs[2][0] - 1} "
      f"({runs[2][0] - runs[1][1] - 1} draws) lie between the sheets and match no cell.")
print(f"  every block starts on a multiple of {N}: {all(s % N == 0 for _, _, _, s, _ in BLOCKS)}")

show("3. Spread of each column")
sds = {k: st.stdev(v) for k, v in col.items()}
print(f"sample SD of the 48 columns: {min(sds.values()):.4f} to {max(sds.values()):.4f} "
      f"(median {st.median(sds.values()):.4f}); the recipe uses SD 0.1 throughout")
for sh in ("图8", "图9", "图10", "图11"):
    v = [x for k, vals in col.items() if k[0] == sh for x in vals]
    ms = [mean[k] for k in col if k[0] == sh]
    print(f"  {sh:5} values {min(v):.3f} to {max(v):.3f}; column means {min(ms):.3f} to {max(ms):.3f}; "
          f"SD of a column / its mean: {min(sds[k] / mean[k] for k in col if k[0] == sh):.4f} to "
          f"{max(sds[k] / mean[k] for k in col if k[0] == sh):.4f}")
print(f"  columns with values above 1: " + ", ".join(
    f"{k[1]} col {k[2]}" for k, v in col.items() if k[0] in ("图8", "图9") and max(v) > 1))
print(f"  largest |column mean - a|: {max(abs(mean[k] - design[k]) for k in col):.4f} "
      f"(a is the centre of the recipe, the printed means are the sample means)")

show("4. Numbers in the text, recomputed (a = centre of the recipe; mean = sample mean of the 100 cells)")


def avg(keys, f):
    return st.fmean(f(k) for k in keys)


A = lambda k: design[k]
M = lambda k: mean[k]
for label, panel_sets in (("Fig 8A traditional", ("图8a Application", "图8a audit")),
                          ("Fig 8B new", ("图8b Application", "图8b audit"))):
    for p in panel_sets:
        ks = [("图8", p, c) for c in (1, 2, 3)]
        print(f"  {label}, {p.split(' ')[1]}: mean of a = {avg(ks, A):.3f}, of sample means = {avg(ks, M):.3f}")
trad = [("图8", p, c) for p in ("图8a Application", "图8a audit") for c in (1, 2, 3)]
new = [("图8", p, c) for p in ("图8b Application", "图8b audit") for c in (1, 2, 3)]
print(f"  Fig 8 decrease: {avg(trad, A) - avg(new, A):.3f} (from a), {avg(trad, M) - avg(new, M):.3f} (from sample means); text: 0.17")
for p, lab in (("9a", "Fig 9A"), ("9b", "Fig 9B")):
    ks = [("图9", p, c) for c in (1, 2, 3)]
    print(f"  {lab}: a = {[round(design[k], 2) for k in ks]}, sample means = {[round(mean[k], 3) for k in ks]}, "
          f"average of a = {avg(ks, A):.3f}, of sample means = {avg(ks, M):.3f}")
print("  text: 9A 0.57, 0.61, 0.62 (average 0.6); 9B 0.74, 0.76, 0.75 (average 0.75); gain 0.15")
for tag, name in (("10a", "Fig 10A"), ("10B", "Fig 10B")):
    byc = [avg([("图10", f"{tag} Q{q}", c) for q in (1, 2, 3)], A) for c in (1, 2, 3)]
    byq = [avg([("图10", f"{tag} Q{q}", c) for c in (1, 2, 3)], A) for q in (1, 2, 3)]
    print(f"  {name}: mean of a over the three quarter blocks, per column 1,2,3 = {[round(x, 2) for x in byc]}; "
          f"per quarter block Q1,Q2,Q3 = {[round(x, 2) for x in byq]}; overall {st.fmean(byc):.2f}")
print("  text: 10A 64, 60, 65 (overall 63); 10B 78, 77, 76 (overall 77); gain 14")
for tag, lab in (("11a", "Fig 11A"), ("11b", "Fig 11B")):
    inc = [design[("图11", f"{tag} Income", c)] for c in (1, 2, 3)]
    exp = [design[("图11", f"{tag} Expenditure", c)] for c in (1, 2, 3)]
    prof = [i - e for i, e in zip(inc, exp)]
    print(f"  {lab}: income a = {inc}, expenditure a = {exp}, income - expenditure = {[round(x, 2) for x in prof]}, "
          f"average {st.fmean(prof):.2f}")
exp46 = design[("图11", "11a Expenditure", 2)]
print(f"  with expenditure {exp46 / 10} instead of {exp46} the 11A column 2 profit would be "
      f"{design[('图11', '11a Income', 2)] - exp46 / 10:.1f}")
print("  text: 11A 70,000, 78,000, 74,000 (average 74,000); 11B 100,000, 104,000, 108,000 (average 104,000); gain 30,000")

show("5. Sheet 图11, 11a Expenditure, column 2")
v = col[("图11", "11a Expenditure", 2)]
print(f"  mean {st.fmean(v):.3f}, range {min(v):.3f} to {max(v):.3f}; the other five expenditure columns have means "
      f"{', '.join(f'{mean[k]:.2f}' for k in col if k[0] == '图11' and 'Expenditure' in k[1] and k != ('图11', '11a Expenditure', 2))}")
show("6. Sheet 图9, 9b, column 1")
print(f"  mean {mean[('图9', '9b', 1)]:.3f} (a = {design[('图9', '9b', 1)]}); the text and the Fig 9B bar give 0.74")
