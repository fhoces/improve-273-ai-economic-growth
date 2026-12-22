"""Does the finding depend on our choices? Changes one choice at a time, then runs all 80 sets of the grid.
Nothing here is compared with the printed curves. Writes sensitivity.csv and grid_runs.csv."""
import csv
import math
import os
import sys

from logform import solve
from model import BASE, beta, capital_share, growth_C, limit_share, output

out = sys.argv[1] if len(sys.argv) > 1 else "out"


def annual(p, years):
    """Annual version: a fraction theta of the remaining tasks is automated each year, K moves once a year."""
    K, left = p["K0"], 1.0
    q = dict(p, theta=-math.log(1 - p["theta"]))         # same formulas, with 1 - beta = (1 - theta)^t
    for t in range(years):
        K = K + p["s"] * output(K, t, q) - p["delta"] * K
        left *= 1 - p["theta"]
    share = capital_share(K, output(K, years, q), years, q)
    assert abs((1 - beta(years, q)) - left) < 1e-9
    gy = math.exp(growth_C(q)) - 1
    return share, (p["s"] / (gy + p["delta"])) ** p["rho"], gy


rows = []
for name, change in [("main set", {}), ("K in year 0 = 0.01", {"K0": 0.01}), ("K in year 0 = 1", {"K0": 1.0}),
                     ("K in year 0 = 2 (steady state with no automation)", {"K0": 2.0}),
                     ("rho = -1, s = 0.15, delta = 0.03, theta = 0.01", dict(rho=-1.0, s=0.15, delta=0.03, theta=0.01)),
                     ("rho = -1, s = 0.20, delta = 0.05, theta = 0.01", dict(rho=-1.0, s=0.20, delta=0.05, theta=0.01)),
                     ("rho = -1, s = 0.30, delta = 0.08, theta = 0.01", dict(rho=-1.0, s=0.30, delta=0.08, theta=0.01))]:
    p = dict(BASE, **change)
    _, share, _ = solve(p, [0, 100, 500, 2000])
    rows.append([name] + [f"{x:.4f}" for x in share[1:]] + [f"{limit_share(p):.4f}"])
# In annual steps C grows by the factor (1 - theta)^((1-rho)/rho). The first row sets theta so that this is 1.02, as printed.
theta_annual = 1 - 1.02 ** (BASE["rho"] / (1 - BASE["rho"]))
for name, th in [("annual steps, C growing 2 percent a year", theta_annual),
                 ("annual steps, automation rate of the main set", BASE["theta"])]:
    runs = [annual(dict(BASE, theta=th), n) for n in (100, 500, 2000)]
    lim, gc = runs[0][1], runs[0][2]
    rows.append([f"{name} (theta {th:.6f}, C grows {100 * gc:.2f} percent)"] + [f"{r[0]:.4f}" for r in runs] + [f"{lim:.4f}"])
with open(os.path.join(out, "sensitivity.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["change", "capital_share_year_100", "capital_share_year_500", "capital_share_year_2000", "printed_formula"])
    w.writerows(rows)

n_sets = n_settled = n_below = 0
worst = 0.0
with open(os.path.join(out, "grid_runs.csv"), "w", newline="") as f, open(os.path.join(out, "limit_grid.csv")) as g:
    w = csv.writer(f)
    w.writerow(["rho", "s", "delta", "s_minus_delta", "printed_formula", "capital_share_year_500",
                "capital_share_year_5000", "gap_to_formula_year_5000", "simulated_share_settles_below_one"])
    for r in csv.DictReader(g):
        rho, s, d = float(r["rho"]), float(r["s"]), float(r["delta"])
        p = dict(BASE, rho=rho, s=s, delta=d, theta=0.02 * (-rho) / (1 - rho))
        _, share, _ = solve(p, [0, 500, 5000])
        lim = limit_share(p)
        gap = abs(share[2] / lim - 1)
        settled = gap < 1e-6 and share[2] < 1            # read from the run, not from our bound
        n_sets += 1
        n_settled += settled
        n_below += s - d > 0.02 + 1e-12
        worst = max(worst, gap)
        w.writerow([rho, s, d, f"{s - d:.2f}", f"{lim:.4f}", f"{share[1]:.4f}", f"{share[2]:.4f}", f"{gap:.1e}",
                    "yes" if settled else "no"])
print(f"grid: {n_sets} sets, {n_below} with 2 percent below s - delta; {n_settled} settle at the limit formula, below one, "
      f"by year 5000; largest gap {worst:.1e}")
