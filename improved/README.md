# Artificial intelligence and economic growth: a simulation of the automation model

Aghion, Jones and Jones, "Artificial Intelligence and Economic Growth", chapter 9 of The Economics of Artificial Intelligence: An
Agenda, 2019, https://doi.org/10.7208/chicago/9780226613475.003.0009. The chapter states a growth model in full and shows a
simulation of it (Figure 9.1). The authors published no code, and the chapter does not print the parameter values.

This folder holds code written from the chapter. **The parameter values are ours, so this is not a match with Figure 9.1.**

**What the run shows: the capital share stays bounded below one while the automated fraction goes to one.** With our values the
fraction of tasks automated is 0.999 in year 500 and the capital share is 0.3585. The authors' formula gives a limit of 0.3600.

## Run

Python 3 with numpy, scipy, sympy and matplotlib (run with Python 3.11.11, numpy 1.26.4, scipy 1.13.1, sympy 1.13.3,
matplotlib 3.10.0). No data are needed. It takes a few seconds.

    sh run_all.sh

## Files

- `MODEL.md`: each equation with its page, the authors' two corrections, the derivation of the limit.
- `code/limit_grid.py`: the authors' limit formula on 80 sets of round values. The set used was picked from this table.
- `code/derivation.py`: symbolic check of the share equations and of the limit.
- `code/model.py`, `code/fig1.py`: the model, and the main run (`out/fig1.csv`, `out/fig1.png`).
- `code/checks.py`: the self checks (`out/checks.txt`). `code/logform.py` is a second implementation used there.
- `code/footnote8.py`: faster automation (`out/fn8.csv`).
- `code/sensitivity.py`: other choices (`out/sensitivity.csv`, `out/grid_runs.csv`).
- `code/test_second_check.py`: two tests added by the second check.
- `out/choices.tsv`: every choice, with its reason.

## Values used

rho = -2 (elasticity of substitution 1/3), investment rate 0.20, depreciation 0.10, automation rate 0.01333, A = L = 1, K = 0.1 in
year 0, continuous time with a step of 0.05 year.

The full account is in [`IMPROVEMENT-REPORT.md`](../IMPROVEMENT-REPORT.md).
