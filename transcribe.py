"""Rebuild PMC11081260-enterprise-management-scores.csv from the paper's S1 File.

Needs sources/pone.0302931.s001.xlsx (the paper's "S1 File", downloaded from the PLOS ONE article
page or the PMC Open Access bucket; the sources/ folder is not committed). Reads the workbook's XML
directly, so each value is the exact text stored in the file. Prints the number of numeric cells
below the header row on each sheet next to the number the 48 column blocks account for.
"""

import csv
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources" / "pone.0302931.s001.xlsx"
SHEETS = {"图8": 1, "图9": 2, "图10": 3, "图11": 4}          # sheet name -> worksheets/sheetN.xml
# first column of each block of three, and its label (row 1 and row 2 headers of the sheet)
PANELS = {
    "图8": [("B", "图8a Application"), ("G", "图8a audit"), ("L", "图8b Application"), ("Q", "图8b audit")],
    "图9": [("B", "9a"), ("G", "9b")],
    "图10": [("B", "10a Q1"), ("G", "10a Q2"), ("L", "10a Q3"), ("R", "10B Q1"), ("W", "10B Q2"), ("AB", "10B Q3")],
    "图11": [("B", "11a Income"), ("G", "11a Expenditure"), ("M", "11b Income"), ("R", "11b Expenditure")],
}


def col_index(c):
    n = 0
    for ch in c:
        n = n * 26 + ord(ch) - 64
    return n


def col_name(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


zf = zipfile.ZipFile(SRC)
names = {s: i for s, i in SHEETS.items()}
out, ok = [], True
for sheet, i in names.items():
    xml = zf.read(f"xl/worksheets/sheet{i}.xml").decode()
    cells = {}
    for m in re.finditer(r'<c r="([A-Z]+)(\d+)"([^>]*?)(?:/>|>(.*?)</c>)', xml, re.S):
        c, r, attr, inner = m.groups()
        v = re.search(r"<v>(.*?)</v>", inner or "")
        if v and 't="s"' not in attr:
            cells[(c, int(r))] = v.group(1)
    n_numeric = sum(1 for (c, r) in cells if r > 1)
    n_block = 0
    for first, label in PANELS[sheet]:
        for j in range(3):
            c = col_name(col_index(first) + j)
            for r in range(2, 102):
                out.append([sheet, f"{c}{r}", label, j + 1, r - 1, cells[(c, r)]])
                n_block += 1
    print(f"{sheet:5} numeric cells below row 1: {n_numeric}; in the {len(PANELS[sheet]) * 3} blocks: {n_block}")
    ok &= n_numeric == n_block
with open(HERE / "PMC11081260-enterprise-management-scores.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sheet", "cell", "panel", "column", "row", "value"])
    w.writerows(out)
print(f"{len(out)} cells written")
sys.exit(0 if ok else 1)
