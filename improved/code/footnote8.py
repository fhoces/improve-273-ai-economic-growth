"""Footnote 8: what happens when automation is faster. Only theta changes. Writes fn8.csv."""
import csv
import os
import sys

from logform import solve
from model import BASE, growth_C, limit_share

out = sys.argv[1] if len(sys.argv) > 1 else "out"
bound = BASE["s"] * BASE["A"] - BASE["delta"]          # ours: the footnote gives no bound
theta_star = bound * (-BASE["rho"]) / (1 - BASE["rho"])
with open(os.path.join(out, "fn8.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["theta", "growth_of_C", "growth_of_C_against_bound", "printed_formula", "capital_share_year_500",
                "capital_share_year_2000", "capital_share_year_10000", "growth_of_K_near_the_end"])
    for th in (BASE["theta"], 0.03, 0.05, 0.06, theta_star, 0.075, 0.09, 0.12):
        p = dict(BASE, theta=th)
        lnK, share, ky = solve(p, [0, 500, 2000, 10000])
        gc = growth_C(p)
        side = "at" if abs(gc - bound) < 1e-12 else ("below" if gc < bound else "above")
        w.writerow([f"{th:.6f}", f"{gc:.4f}", side, f"{limit_share(p):.4f}"]
                   + [f"{x:.6f}" for x in share[1:]] + [f"{p['s'] / ky[-1] - p['delta']:.4f}"])
print(f"bound on the growth of C: {bound:.4f}; on theta: {theta_star:.4f}")
