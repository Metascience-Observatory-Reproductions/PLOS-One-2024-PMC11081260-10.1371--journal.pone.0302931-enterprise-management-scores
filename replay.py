"""Regenerate the numbers in S1 File of Xiao, "Investigation on the strategy of business
administration level of enterprises in the new economic environment", PLOS ONE 19(5): e0302931
(2024), https://doi.org/10.1371/journal.pone.0302931, and compare every cell with the published one.

Recipe (MATLAB, default generator, i.e. a fresh session or rng(0)):

    z = randn(7000,1);                 % one stream, seed 0 (Mersenne Twister seed 5489)
    x = a + 0.1*z(s+1 : s+100);        % one block of 100 cells; a and s are listed in blocks.py

There are 48 blocks (4 sheets), each 100 cells long, with a such as 0.72, 64 or 11.2 and s from 600
to 6400. The workbook stores each value with 15 significant digits, so a cell counts as
reproduced when it equals the generated value rounded to 15 significant digits (half up, on the
shortest decimal form of the double, the way a spreadsheet stores it).

MATLAB's randn (a ziggurat transform of the Mersenne Twister) has no NumPy equivalent, so z is read
from matlab_randn_seed0.csv: the first 7,000 values of `rng(0); randn(7000,1)`, exported from
MATLAB R2026b. Run replay.m in MATLAB to regenerate them directly.

Writes compare.csv (published, exact generated value, diff = published - generated) and exits
non-zero unless every cell reproduces.

Run:  python replay.py      (needs only numpy)
"""

import csv
import sys
from decimal import ROUND_HALF_UP, Context, Decimal
from pathlib import Path

import numpy as np

from blocks import BLOCKS, N, SD

HERE = Path(__file__).resolve().parent
NAME = "PLoSOne-2024-PMC11081260-10.1371--journal.pone.0302931-enterprise-management-scores"
sci = lambda d: "0" if d == 0 else f"{d:.2e}"      # published minus generated


def round15(x):
    """x rounded to 15 significant digits, half up, from its shortest decimal form."""
    return Context(prec=15, rounding=ROUND_HALF_UP).create_decimal(Decimal(repr(float(x))))


z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv"))])
table = list(csv.DictReader(open(HERE / f"{NAME}.csv", encoding="utf-8")))

out, n_ok, n = [], 0, 0
per_sheet = {}
for sheet, panel, col, start, a in BLOCKS:
    gen = a + SD * z[start:start + N]
    rows = [r for r in table if r["sheet"] == sheet and r["panel"] == panel and int(r["column"]) == col]
    assert len(rows) == N
    for r, g in zip(rows, gen):
        ok = round15(g) == Decimal(r["value"])
        n_ok += ok
        n += 1
        s = per_sheet.setdefault(sheet, [0, 0])
        s[0] += ok
        s[1] += 1
        out.append({"sheet": sheet, "cell": r["cell"], "panel": panel, "column": col,
                    "stream_index": start + int(r["row"]) - 1,
                    "published": r["value"], "generated": repr(float(g)),
                    "diff": sci(float(r["value"]) - float(g))})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for sheet, (ok, tot) in per_sheet.items():
    print(f"{sheet:5} {ok:5d} of {tot:5d} cells reproduced")
print(f"\n{n_ok} of {n} published cells (48 column blocks, 4 sheets) reproduced at 15 significant digits.")
sys.exit(0 if n_ok == n else 1)
