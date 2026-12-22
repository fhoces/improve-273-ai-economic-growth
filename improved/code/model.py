"""The automation model of Aghion, Jones and Jones (2019), section 9.2.2, with constant A and L.

Equation numbers are those of the chapter. MODEL.md gives the page of each one.
The parameter values are our choices (out/choices.tsv): the chapter does not print them.
"""
import numpy as np

BASE = dict(rho=-2.0, s=0.20, delta=0.10, theta=0.02 * 2 / 3, A=1.0, L=1.0, K0=0.1)


def beta(t, p):
    """Automation: dbeta/dt = theta (1 - beta), beta(0) = 0 (p. 245)."""
    return -np.expm1(-p["theta"] * t)


def output(K, t, p):
    """Equation (12). The labor term uses 1 - beta = exp(-theta t)."""
    rho = p["rho"]
    b = beta(t, p)
    labor = np.exp(-p["theta"] * t * (1 - rho)) * p["L"] ** rho
    return p["A"] * (b ** (1 - rho) * K ** rho + labor) ** (1 / rho)


def dK(K, t, p):
    """Equation (8) with I = s Y."""
    return p["s"] * output(K, t, p) - p["delta"] * K


def simulate(p, years=500, step=0.05):
    """Fourth-order Runge-Kutta. Returns one value of K for each whole year, from year 0."""
    n = round(1 / step)
    K = p["K0"]
    path = [K]
    for year in range(years):
        for i in range(n):
            t = year + i * step
            k1 = dK(K, t, p)
            k2 = dK(K + step / 2 * k1, t + step / 2, p)
            k3 = dK(K + step / 2 * k2, t + step / 2, p)
            k4 = dK(K + step * k3, t + step, p)
            K += step / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        path.append(K)
    return np.array(path)


def capital_share(K, Y, t, p):
    """Equation (13)."""
    return beta(t, p) ** (1 - p["rho"]) * p["A"] ** p["rho"] * (K / Y) ** p["rho"]


def labor_share(Y, t, p):
    """Equation (14), with the authors' correction: 1 - beta, not beta."""
    rho = p["rho"]
    return np.exp(-p["theta"] * t * (1 - rho)) * p["A"] ** rho * (p["L"] / Y) ** rho


def growth_C(p):
    """Growth rate of C = (1 - beta)^((1-rho)/rho)."""
    return p["theta"] * (1 - p["rho"]) / (-p["rho"])


def limit_share(p):
    """Printed limit of the capital share (note to Figure 9.1), with gY equal to the growth of C.
    A is kept for completeness: it is 1 here, and the printed formula has none."""
    return (p["A"] * p["s"] / (growth_C(p) + p["delta"])) ** p["rho"]
