# The Exact Finiteness Threshold for Real Factor Analysis
## Sharp local tests and off-diagonal Gram representations

**AI-generated mathematical preprint · Version 0.1 · Awaiting independent review**

[Article page](https://enpchad.github.io/papers/factor-analysis/) · [Read the paper (PDF)](Paper.pdf) · [LaTeX source](Paper.tex) · [Verify the examples](VERIFICATION.md) · [Research process](AI_DISCLOSURE.md) · [Research index](https://enpchad.github.io/)

Can three factors explain all nine variables if they can explain every group of eight? **No, according to the construction in Section 3.** The paper gives a positive definite correlation matrix for which each of the nine smaller models has strictly positive specific variances. The proposed proof rules out a joint three-factor representation even when zero specific variances are allowed.

## How many variables suffice?

A real factor model with at most $k$ common factors represents a population covariance matrix as

$$
\Sigma=\Lambda\Lambda^\top+\mathrm{diag}(d), \qquad
\Lambda\in\mathbb R^{n\times k}.
$$

Choose either strictly positive specific variances ($d_i>0$) or nonnegative ones ($d_i\ge 0$). Use the same convention for every restriction.

**Theorem 1** proposes the following smallest universal test size for each integer $k\ge 0$.

$$
N_k=\max\left(2k+2,\left\lfloor\frac{(k+3)^2}{4}\right\rfloor\right).
$$

For $n\ge N_k$, the full matrix admits the decomposition if and only if every principal submatrix of order $N_k$ admits one. The local decompositions may differ on the variables they share.

| Common factors allowed | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Proposed minimum test size | 2 | 4 | 6 | **9** | **12** | **16** | **20** | **42** |

[Drton and Xiao, Theorem 1](https://arxiv.org/abs/0908.1736) established the first three sizes for the strict model on positive definite matrices. The examples here show why the extrapolation $2k+2$ would fail for every $k\ge 3$ in the real model. Questions about the [Zariski closure](https://arxiv.org/abs/0811.3503) remain separate.

## A nine-variable example

Divide the variables into three groups of three. Set the diagonal to one. For each pair of distinct variables, use correlation $3/50$ within a group and $-1/25$ between groups. [Section 3](Paper.pdf#page=4) explains the obstruction and constructs a fit after each possible deletion.

The following command checks this example and three larger ones using exact fractions and the Python standard library. Run it from the repository root with assertions enabled.

~~~sh
python -B check.py
~~~

The expected last line is `All checks passed.` The [verification guide](VERIFICATION.md) separates the 57 deletion checks from the analytical argument for global infeasibility.

## Further claims and scope

- **Theorem 2** selects a single set of at most $N_k$ indices from the off-diagonal data and norm constraints. Every realization on that selected set extends to the full data. An arbitrary subset of that size need not have this property.
- **Theorem 6** bounds the global uniform error by a constant depending only on $k$ times the square root of the worst local error. This estimate uses bounded off-diagonal entries and the closed unit ball.
- **Theorem 9** gives a lower bound on the chance of detecting a local obstruction when sampling variable labels from a weighted population for a correlation matrix.

These results concern given matrix entries. A statistical test based on finitely many observations would also need a model for estimation error and a calibration procedure.

## Attribution and citation

I initiated and coordinated the research project. OpenAI Codex generated the mathematical arguments, manuscript and verification code. The manuscript is unsigned. See the [disclosure](AI_DISCLOSURE.md) for details.

Please cite the unsigned manuscript by title.

> *Sharp local tests for real factor analysis and off-diagonal Gram representations.* AI-generated mathematical preprint, version 0.1. Project coordinated by enpchad. [Repository](https://github.com/enpchad/factor-analysis-finiteness).

The [citation metadata](CITATION.cff) cover the verification software. Include the commit identifier when citing a specific revision.

Corrections are welcome. Please identify the statement, equation or function you are questioning and, where possible, provide a calculation or counterexample.
