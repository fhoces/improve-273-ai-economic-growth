# Artificial intelligence and economic growth (Aghion, Jones and Jones, 2019): a simulation written from the chapter

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the
chapter by the census project, that simulates the growth model behind Figure 9.1 and checks its main finding (the capital share stays below
one while the share of automated tasks goes to one). The parameter values are ours, so this is not a match with Figure 9.1. Everything is in
`improved/`. It holds none of the authors' materials and no data. The model uses no data.

## Where to get the original materials

- **The chapter**: Aghion, Jones and Jones, "Artificial Intelligence and Economic Growth", chapter 9 of The Economics of Artificial
  Intelligence: An Agenda (University of Chicago Press, 2019), pp. 237-282, https://doi.org/10.7208/chicago/9780226613475.003.0009.
- **The authors' copy, with their corrections** (equations 5 and 14): https://web.stanford.edu/~chadj/AJJ-AIandGrowth.pdf
- **The working paper (2017) and the slides**: https://web.stanford.edu/~chadj/papers.html and https://web.stanford.edu/~chadj/slides-ai.pdf
- **Code and data by the authors**: none were published. Section 2 of the report lists the places searched.
- **Inputs**: none. `improved/inputs/SOURCES.tsv` lists the documents read, with addresses and checksums.

## Running

Python 3 with numpy, scipy, sympy and matplotlib. No data are needed. From `improved/`:

    sh run_all.sh

It takes a few seconds and writes the results to `out/`.
