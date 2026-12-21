# Verifying the examples and reviewing the proof

[Overview](README.md) · [Manuscript](Paper.pdf) · [Source](Paper.tex) · [Python script](check.py)

## Run the arithmetic checks

Use Python 3.10 or later with the standard library. Run the command from the repository root with assertions enabled. The script stops if Python optimization disables assertions.

~~~sh
python -B check.py
~~~

A successful run prints four rows followed by `All checks passed.` Each row gives the factor limit $k$, the number of classes $m$ and the number of variables $n$. The six fractions that follow are the within-class entry, the between-class entry, the absolute off-diagonal row sum, the squared projection length, the increment $\Delta$ and the largest squared norm after deletion.

| $k$ | $m$ | $n$ | $q$ | Row sum | Largest squared norm after deletion | Deletions checked |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 3 | 9 | 2/5 | 9/25 | 13/50 | 9 |
| 4 | 4 | 12 | 3/10 | 41/100 | 47/100 | 12 |
| 5 | 4 | 16 | 3/10 | 57/100 | 67/100 | 16 |
| 6 | 4 | 20 | 3/10 | 73/100 | 87/100 | 20 |

The first two cases reproduce the table on [page 5](Paper.pdf#page=5). The other two exercise the case $m<k$. All four use $c=1/10$.

## What the computation establishes

1. **Inputs.** The function `check_case` constructs the class block in equation (9) and the unit-diagonal correlation matrix. It checks positive definiteness of the input, the row sum in (10), and the negative eigenvalue of the class block along the all-ones vector.
2. **Deletions.** For each possible deletion it keeps every remaining off-diagonal entry and chooses the diagonal of the common-factor Gram matrix using (11) and (12). The residual specific variances are one minus these diagonal entries.
3. **Feasibility after deletion.** The function `psd_rank` performs symmetric elimination using exact fractions. It accepts a zero pivot only if the residual row vanishes. All 57 proposed Gram matrices are positive semidefinite of rank $k$ with diagonal entries strictly below one.

In the nine-variable case the shortened class has two remaining variables. The proposed common-factor Gram matrix has diagonal $13/50$ for those two and $3/50$ for the other six. Subtracting these values from one gives strictly positive specific variances.

## What still requires mathematical review

A negative eigenvalue of the class block alone cannot rule out every possible choice of diagonal for the full data. The argument that forces a forbidden block uses Lemma 4 and Proposition 5. The script checks the displayed constructions only. It does not solve general factor models or prove the universal threshold.

| Claim | Where to look | Question for reviewers |
|---|---|---|
| Determining restriction | [Sections 1 and 2](Paper.pdf#page=2) | Do the successive disjoint bases leave an exception-free basis for each realization, including when rank drops? |
| Sharpness | [Section 3](Paper.pdf#page=4) | Why must a global realization contain representatives with the prescribed class Gram matrix? |
| Uniform stability | [Section 4](Paper.pdf#page=5) | Do the estimates in Lemmas 7 and 8 stay uniform as the chosen block becomes ill-conditioned? |
| Weighted sampling | [Section 5](Paper.pdf#page=7) | Does the empirical comparison handle repeated labels and the omission of diagonal pairs? |

The sampling statement concerns draws of variable labels from a given correlation matrix. Estimating that matrix from noisy observations is a separate problem.

## Build the PDF

Use a TeX installation with pdfLaTeX, Latin Modern and the packages listed at the start of [Paper.tex](Paper.tex). Compile from the repository root. The bibliography is included in the source.

~~~sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Paper.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Paper.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Paper.tex
~~~

The supplied English PDF has ten pages. Check the last log for unresolved citations or references. Pagination can vary with the TeX distribution.
