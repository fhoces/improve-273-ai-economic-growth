"""Self checks of the main run. Writes checks.txt. Stops with an error if a check the build depends on fails."""
import csv
import os
import sys

import numpy as np

from logform import solve
from model import BASE, beta, capital_share, growth_C, labor_share, limit_share, output, simulate

out = sys.argv[1] if len(sys.argv) > 1 else "out"
p, rho = BASE, BASE["rho"]
t = np.arange(501)
K = simulate(p, 500)
Y = output(K, t, p)
ak, al, b = capital_share(K, Y, t, p), labor_share(Y, t, p), beta(t, p)
lim = limit_share(p)
lines, must = [], True


def report(name, ok, text, needed=False):
    global must
    lines.append(f"{'PASS' if ok else 'MISS'}  {name}: {text}")
    if needed and not ok:
        must = False


e = np.abs(ak + al - 1).max()
report("(a) the two shares add up to one, every year", e < 1e-10, f"largest gap {e:.1e}", True)

al_printed = beta(t, p) ** (1 - rho) * (p["L"] / Y) ** rho
lines.append(f"      with equation (14) as printed (beta, not 1 - beta) the sum in year 100 is {ak[100] + al_printed[100]:.2f}")
r15 = (b[1:] / (1 - b[1:])) ** (1 - rho) * (K[1:] / p["L"]) ** rho
e = np.abs((ak[1:] / al[1:]) / r15 - 1).max()
report("(b) ratio of the shares equals equation (15), every year", e < 1e-9, f"largest relative gap {e:.1e}", True)
report("(c) capital share zero in year 0, fraction automated above 0.99 in year 500", ak[0] == 0 and b[500] > 0.99,
       f"{ak[0]:.4f} and {b[500]:.4f}")
with open(os.path.join(out, "fig1.csv")) as f:
    g = np.array([float(r["growth_Y"]) for r in csv.DictReader(f)]) * 100
avg = 100 * np.log(Y[500] / Y[400]) / 100
report("(d) growth of Y, average of years 400 to 500, is 2.00 percent at two decimals", round(avg, 2) == 2.00, f"{avg:.4f}")
first = int(np.argmax(np.round(g[400:], 2) == 2.00)) + 400
report("(d, read year by year) growth of Y is 2.00 at two decimals in every year from 400 to 500",
       bool((np.round(g[400:], 2) == 2.00).all()), f"{g[400]:.4f} in year 400, {g[500]:.4f} in year 500; 2.00 from year {first}")
fd = 100 * (np.log(output(K, t, p))[2:] - np.log(output(K, t, p))[:-2]) / 2
e = np.abs(fd - g[1:-1]).max()
report("(added) growth formula against differences of log Y", e < 1e-3, f"largest gap {e:.1e} percentage points")
gap = ak[500] / lim - 1
_, s2, _ = solve(p, [0, 500, 2000])
report("(e) capital share in year 500 within 1 percent of the limit formula", abs(gap) < 0.01,
       f"{ak[500]:.4f} against {lim:.4f}, {100 * gap:.2f} percent", True)
literal = (p["s"] / growth_C(p) + p["delta"]) ** rho
report("(added by the second check) the run tells the two typeset forms of the limit apart",
       abs(s2[2] / lim - 1) < 1e-6 and abs(s2[2] / literal - 1) > 0.5,
       f"(s / (gY + delta))^rho gives {lim:.4f}, the chapter's s / gY + delta read as typed gives {literal:.4f}, "
       f"the run gives {s2[2]:.4f} in year 2000")
report("(e) closer in year 2000", abs(s2[2] / lim - 1) < abs(gap), f"{s2[2]:.6f}, relative gap {abs(s2[2] / lim - 1):.1e}", True)
K2 = simulate(p, 500, step=0.025)
ak2 = capital_share(K2[500], output(K2[500], 500, p), 500, p)
report("(f) half the time step moves the share in year 500 by less than 0.1 percent", abs(ak2 / ak[500] - 1) < 1e-3,
       f"{abs(ak2 / ak[500] - 1):.1e}")
_, sh, _ = solve(p, t)
e = np.abs(sh - ak).max()
report("(added) second implementation, in logs with scipy, every year", e < 1e-6, f"largest gap {e:.1e}", True)
gc = growth_C(p)
report("(added) C grows 2 percent a year, as printed", abs(gc - 0.02) < 1e-12, f"{100 * gc:.4f}")
c7 = (K[1:] / b[1:] > p["L"] / (1 - b[1:])).all()
report("(added) condition of footnote 7, K/beta above L/(1-beta), every year from 1", bool(c7),
       f"smallest ratio {((K[1:] / b[1:]) / (p['L'] / (1 - b[1:]))).min():.2f}")
report("(added) the capital share rises every year and stays below one", bool((np.diff(ak) > 0).all() and ak.max() < 1),
       f"largest value {ak.max():.4f}")
with open(os.path.join(out, "checks.txt"), "w") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines))
if not must:
    sys.exit("A check the build depends on failed.")
