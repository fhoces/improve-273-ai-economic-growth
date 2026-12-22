"""Our simulation of the model of Figure 9.1. Writes fig1.csv and fig1.png."""
import csv
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from model import BASE, beta, capital_share, dK, labor_share, limit_share, output, simulate

out = sys.argv[1] if len(sys.argv) > 1 else "out"
p = BASE
t = np.arange(501)
K = simulate(p, 500)
Y = output(K, t, p)
ak, al, b = capital_share(K, Y, t, p), labor_share(Y, t, p), beta(t, p)
# Growth of Y at an instant: share-weighted growth of the two augmented inputs, equation (16)
rho = p["rho"]
with np.errstate(divide="ignore", invalid="ignore"):
    gB = (1 - rho) / rho * p["theta"] * (1 - b) / b
gC = p["theta"] * (1 - rho) / (-rho)
g = np.where(t == 0, gC, ak * (np.where(t == 0, 0, gB) + dK(K, t, p) / K) + al * gC)

with open(os.path.join(out, "fig1.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year", "fraction_automated", "K", "Y", "growth_Y", "capital_share", "labor_share"])
    for row in zip(t, b, K, Y, g, ak, al):
        w.writerow([int(row[0])] + [f"{x:.10g}" for x in row[1:]])

fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 7.2))
a1.plot(t, 100 * g, color="#1f4e79", lw=2)
a1.set(ylim=(0, 3), xlim=(0, 500), ylabel="Growth of GDP (percent a year)", xlabel="Year")
a2.plot(t, b, color="#1f4e79", lw=2)
a2.plot(t, ak, color="#b5532a", lw=2, ls="--")
a2.axhline(limit_share(p), color="#777777", lw=0.8, ls=":")
a2.text(160, 0.80, "Fraction of tasks automated", color="#1f4e79")
a2.text(260, 0.25, "Capital share", color="#b5532a")
a2.text(340, limit_share(p) + 0.02, "Limit by the authors' formula", color="#555555", fontsize=8)
a2.set(ylim=(0, 1), xlim=(0, 500), xlabel="Year")
fig.suptitle("Our simulation, with our parameter values (not the authors' run)", fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(out, "fig1.png"), dpi=150)
print(f"capital share in year 500: {ak[500]:.4f}; limit by the authors' formula: {limit_share(p):.4f}")
