"""Closed-form limits on a grid of parameter values. No simulation is run here.

limit = (s / (gY + delta))^rho   (note to Figure 9.1, with A = 1)
theta = gC * (-rho) / (1 - rho)  (so that C = (1 - beta)^((1-rho)/rho) grows at gC)
"""
import csv
import math
import os
import sys

out = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(out, exist_ok=True)
G = 0.02  # printed: C grows "2 percent per year in this example" (p. 246)

rows = []
for rho in (-0.5, -1.0, -2.0, -3.0):
    for s in (0.15, 0.20, 0.25, 0.30):
        for delta in (0.03, 0.05, 0.06, 0.08, 0.10):
            ky = s / (G + delta)
            limit = ky ** rho
            theta = G * (-rho) / (1 - rho)
            beta500 = 1 - math.exp(-500 * theta)
            # On the balanced path the share is about beta^(1-rho) times its limit
            gap500 = 1 - beta500 ** (1 - rho)
            in_band = 0.33 <= limit <= 0.37
            rows.append([rho, s, delta, round(1 / (1 - rho), 4), round(theta, 6), round(ky, 4),
                         round(limit, 4), round(beta500, 4), round(gap500, 4),
                         "yes" if in_band else "no",
                         "yes" if in_band and gap500 < 0.01 else "no"])
            if ky > 1:
                assert 0 < limit < 1
with open(os.path.join(out, "limit_grid.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rho", "s", "delta", "elasticity", "theta", "capital_output_ratio", "limit_share",
                "beta_year_500", "expected_gap_to_limit_year_500", "limit_in_0.33_0.37",
                "in_band_and_gap_below_1pct"])
    w.writerows(rows)
print("grid rows", len(rows), "| in band", sum(r[9] == "yes" for r in rows),
      "| in band and close to the limit by year 500", sum(r[10] == "yes" for r in rows))
