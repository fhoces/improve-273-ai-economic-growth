"""Tests added by the second check. They read the output files. Usage: python3 code/test_second_check.py [output folder]"""
import csv
import os
import re
import sys

out = sys.argv[1] if len(sys.argv) > 1 else "out"


def rows(name):
    with open(os.path.join(out, name)) as f:
        return list(csv.DictReader(f))


failed = []


def test(name, ok):
    print("PASS " if ok else "FAIL ", name)
    if not ok:
        failed.append(name)


# The chapter has C growing 2 percent a year. The first annual run must keep that. The first version had 2.03 percent, not stated.
annual = [r for r in rows("sensitivity.csv") if r["change"].startswith("annual")]
m = re.search(r"C grows ([\d.]+) percent", annual[0]["change"])
test("the annual run keeps C growing 2 percent a year", bool(m) and m.group(1) == "2.00" and annual[0]["printed_formula"] == "0.3600")

# The column of the grid that says the share stays below one must come from the simulated share. The first version filled
# it from our bound on the growth of C, before any look at the run.
grid = rows("grid_runs.csv")
test("the grid's verdict is read from the simulated share",
     len(grid) == 80 and all("gap_to_formula_year_5000" in r and (r["simulated_share_settles_below_one"] == "yes")
                             == (float(r["gap_to_formula_year_5000"]) < 1e-6 and float(r["capital_share_year_5000"]) < 1) for r in grid))
if failed:
    sys.exit("second-check tests failed")
