"""A second implementation: the same model in logs, solved by scipy. It is used to check model.py, and for long
runs and fast automation, where the levels overflow."""
import numpy as np
from scipy.integrate import solve_ivp


def _parts(lnK, t, p):
    rho = p["rho"]
    k = lnK - np.log(p["L"])
    with np.errstate(divide="ignore"):
        ln_beta = np.log(-np.expm1(-p["theta"] * t))
    ratio = (1 - rho) * (ln_beta + p["theta"] * t) + rho * k              # log of equation (15)
    share = np.exp(-np.logaddexp(0, -ratio))
    lnYK = np.log(p["A"]) + (-(1 - rho) * p["theta"] * t - rho * k + np.logaddexp(0, ratio)) / rho
    return share, lnYK


def solve(p, times):
    """Returns ln K, the capital share and K/Y at the given years (the first must be 0)."""
    def rhs(t, y):
        return [p["s"] * np.exp(_parts(y[0], t, p)[1]) - p["delta"]]
    times = np.asarray(times, dtype=float)
    r = solve_ivp(rhs, (0, times[-1]), [np.log(p["K0"])], t_eval=times, method="LSODA", rtol=1e-10, atol=1e-10)
    if not r.success:
        raise RuntimeError(r.message)
    share, lnYK = _parts(r.y[0], times, p)
    return r.y[0], share, np.exp(-lnYK)
