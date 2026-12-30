# Improvement report: Artificial intelligence and economic growth

| | |
|---|---|
| Study | Artificial Intelligence and Economic Growth |
| Authors | Philippe Aghion, Benjamin F. Jones and Charles I. Jones, 2019 |
| Version used | Chapter 9 of The Economics of Artificial Intelligence: An Agenda (University of Chicago Press), pp. 237-282, https://doi.org/10.7208/chicago/9780226613475.003.0009, with the authors' own corrections, https://web.stanford.edu/~chadj/AJJ-AIandGrowth.pdf |
| Census score before | 2 of 6: method described in detail; no code or data published |
| Census score after | 3 of 6: code exists and runs; marks "our code", "parameter values chosen by us" |
| Date | 22 December 2026 |
| Done by | Claude Fable 5.2 (plan) and Claude Opus 5.6 (code, checks and a second check by a separate agent), under the census project's improvement protocol |
| Cost | 3.59 dollars at API list prices: 1.97 for the code and its checks and 1.62 for the second check, both of 22 December |

## 1. Summary
The chapter states a growth model in full and shows a simulation of it (Figure 9.1), but the authors published no code and do
not print the parameter values. This work adds code written from the chapter, with values chosen by us, and it shows the
chapter's finding: the capital share stays bounded below one while the automated fraction goes to one. The new score means
that the analysis can be run, not that the authors' figure was reproduced.

## 2. What the authors published
The chapter, a working paper of 2017, slides, and a copy of the chapter with their corrections. No code and no data. These
places were searched on 22 December 2026:

- **Charles Jones's pages** (papers, data, Matlab functions): nothing for this chapter beyond the paper, the slides and notes on
  a proof. Other papers on the page have replication files.
- **The slides**: the same figures and formulas, no parameter values.
- **Benjamin Jones's Kellogg page, Philippe Aghion's pages at LSE and the College de France**: no link to code or data.
- **OSF and GitHub**: 0 results. **Zenodo**: none by the authors. **DataCite**: deposits by the authors for other
  papers, none for this one.
- **Not looked at**: the Oxford University Press chapter page, the NBER pages, ICPSR and Philippe Aghion's Harvard page (refused the
  script), Harvard Dataverse (its search was down), and the personal sites of Benjamin Jones and Philippe Aghion (no
  page came back). On 17 November 2026 the NBER pages had no code link and Dataverse had no result. DataCite also lists what the
  authors deposited at Dataverse and openICPSR.

## 3. What was improved
- `MODEL.md` sets out the model, equation by equation, with the page of each. It applies the authors' two corrections (the sign of
  rho in equation 5, and 1 - beta in equation 14), and derives the limit of the capital share, which the chapter gives without a derivation.
- `code/` simulates the model for 500 years (`fig1.py`) and checks the result (`checks.py`, `derivation.py`).
- `footnote8.py` speeds up automation. The chapter says that the capital share can then go to one.
- `sensitivity.py` repeats the run under other choices.

## 4. How it was checked
The agent that wrote the code ran all the checks. A second agent then read the code against the chapter's pages, ran it in a clean
copy (identical files) and wrote its own short version from equation 11, with the share taken as a numerical derivative. That version
gives the same capital share in years 100 and 500 to eight decimals. The second agent corrected two side outputs, marked below. The main
number did not move. Both agents are the same model, so this is not an outside check.

- **Simulated limit against the authors' formula: passed.** 0.3585 in year 500 against 0.3600, a gap of 0.41 percent. In year
  2000 it is 0.360000. This is the main test. It does not rest on our values: it also passes for the 80 sets of the grid. It needs
  automation that is not too fast (footnote 8, below). The formula is the one in the working paper and the slides. The chapter's note
  typesets it differently (section 6).
- **The two shares add up to one, and their ratio equals equation 15, every year: passed.**
- **Start and end: passed.** The capital share is 0 in year 0. The automated fraction is 0.9987 in year 500.
- **Growth settles at 2 percent: passed on average, missed year by year.** The average of years 400 to 500 is 1.997. In years 400 to 410
  growth rounds to 1.99, not 2.00 (1.994 in year 400).
- **Time step: passed.** Half the step changes nothing that can be seen.
- **Second implementation, in logs with another solver (added): passed.** The largest gap is below one in a billion.
- **Share equations and limit (added): passed**, by symbolic algebra. The work plan named Wolfram Engine, which has no kernel on the machine used.
- **Footnote 8: the run supports it.** When C, the labor term of the model, grows faster than the investment rate minus depreciation (0.10
  here), the capital share goes to one. Below that it settles at the authors' formula. This bound is ours. The footnote gives none.
- **Other choices (added).** The starting capital does not matter. Annual steps give 0.3584 in year 500 when C grows 2 percent
  a year. All 80 sets of values in the grid settle at the authors' formula, with limits from 0.005 to 0.89, all below one. The second
  check corrected both outputs. The first annual run let C grow 2.03 percent (0.3606). The column that said a set stays below one was
  filled from our bound, not from the run. It now comes from the run, and it still says yes for all 80. `code/test_second_check.py`
  tests both.
- **Against the printed figure, by eye only.** The shape is the same: growth starts at 2 percent, dips to 1.88 around year 94 and
  returns, and the capital share rises from zero and levels off a little above one-third. This is a comparison, not a match.

## 5. What it does not do
- It does not reproduce Figure 9.1. The authors' values are not known, so a close resemblance proves nothing about them.
- "Around one-third" was not tested. We picked values that give a limit near it. Other round values give other limits.
- It does not estimate anything. The chapter gives no estimate of an effect of AI, and this work adds none.
- It does not cover Figures 9.2 and 9.3 (two other simulations) or Figures 9.6 to 9.8 (capital shares by industry).

## 6. Choices the paper does not state
All are in `out/choices.tsv`. The ones that matter most:

- **Parameter values.** rho = -2 (elasticity of substitution 1/3), investment rate 0.20, depreciation 0.10. They are the only set, in a grid
  of 80 round values, that meets three rules fixed before the first run. C grows 2 percent a year, as printed. The limit of the
  capital share is between 0.33 and 0.37. The share is within 1 percent of its limit by year 500, the end of the printed axis.
  The automation rate, 0.0133, follows from the first rule.
- **What the rules lean on.** The band of 0.33 to 0.37 was set in the work plan from the printed "around one-third" and from a look at the
  figure, where the curve seems to end near 0.36. No curve was measured. The third rule is not in the
  work plan. It was added before the first run, but after the agent had opened the printed figure and the work plan's rough eye readings of its
  curves. So the likeness of our curves to the figure is not independent evidence. Three sets with rho = -1 also fall in the band. They
  come within about 1.5 percent of their limit by year 500, so the third rule leaves them out. They show the same finding.
- **One value is unusual.** With these values capital is 1.67 years of output in the long run, below the ratio of about 3 that the
  three other sets give.
- **The limit formula.** The printed chapter sets it as s/gY + delta. The working paper, the slides and the derivation all
  have gY + delta together below the line, and that is what we use. Read as typed, the chapter's form gives 0.0098 with our values.
  The simulation does not use the formula, and it settles at 0.3600. We take the chapter's form as a typesetting slip. The authors have
  not marked it.
- **Scale and time.** Technology and labor are 1, starting capital is 0.1, and time is continuous.

## 7. How to get the data
None. The model uses no data. The documents read are listed in `inputs/SOURCES.tsv`.

## 8. How to run it
Python 3 with numpy, scipy, sympy and matplotlib. Run with Python 3.11.11, numpy 1.26.4, scipy 1.13.1, sympy 1.13.3 and matplotlib 3.10.0.

From the folder `improved/`:

```
sh run_all.sh
```

It takes a few seconds.

## 9. Files
- The authors published no code or data, so there are no original materials to point to but the chapter.
- improved/ (the files of this work): `README.md`; `MODEL.md`, the equations and the derivation; `run_all.sh`; `code/`, the scripts;
  `out/`, the results, the checks and the choices; `inputs/SOURCES.tsv`, the documents read.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 3 of 6, does not change.
