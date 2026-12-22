"""Symbolic check of the shares and of the limit in MODEL.md (sympy). Writes derivation.txt."""
import os
import sys

import sympy as sp

out = sys.argv[1] if len(sys.argv) > 1 else "out"
A, K, L, b, s, d, g, n = sp.symbols("A K L b s d g n", positive=True)
lines = []
r = -n                                                # rho below zero, written as -n with n > 0
Y = A * (b ** (1 - r) * K ** r + (1 - b) ** (1 - r) * L ** r) ** (1 / r)
bs = sp.Rational(3, 5)
for v in (sp.Rational(1, 2), 1, 2, 3):
    pt = {n: v, A: sp.Rational(7, 5), K: 5, L: sp.Rational(3, 2), b: bs}
    yk = sp.diff(Y, K) * K / Y - b ** (1 - r) * A ** r * (K / Y) ** r
    yl = sp.diff(Y, L) * L / Y - (1 - b) ** (1 - r) * A ** r * (L / Y) ** r
    gk, gl = (abs(sp.N(x.subs(pt), 30)) for x in (yk, yl))
    ok = gk < 1e-20 and gl < 1e-20
    lines.append(f"{'PASS' if ok else 'FAIL'}  rho = -{v}: equations (13) and (14, corrected) equal the income shares of (12)")
x = sp.symbols("x", positive=True)                    # K/Y on the balanced path
ky = sp.solve(sp.Eq(g, s / x - d), x)[0]
share = sp.simplify(sp.limit(b ** (1 - r), b, 1) * A ** r * ky ** r)
ok = sp.simplify(share / (A * s / (g + d)) ** r) == 1
lines.append(f"K/Y on the balanced path: {ky}")
lines.append(f"{'PASS' if ok else 'FAIL'}  limit of (13) as beta goes to one: (A s / (g + d))^rho")
with open(os.path.join(out, "derivation.txt"), "w") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines))
if any(l.startswith("FAIL") for l in lines):
    sys.exit("derivation check failed")
