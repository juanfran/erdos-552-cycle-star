# Erdős 552 · Two near-square families

**Juanfran Alcántara · 20 December 2026 · Partial result for review**

[Read the proof](PROOF.md) · [Research log](RESEARCH.md) · [Problem statement](https://www.erdosproblems.com/552) · [Tracker](https://erdosproblemaday.com/problem/552)

Let $f(n)=R(C_4,K_{1,n})$. The star has $n$ leaves. For every power of two $q\ge16$ with $\lfloor\sqrt q\rfloor$ even, the proposed result is

$$
 f((q-1)^2+3)=q^2-q+4.
$$

This includes every $q=4^j$ for $j\ge2$. The note also gives upper bounds in two families at offsets 3 and 5 from a square. The value for general $n$ and the question about unbounded deficits below $n+\sqrt n$ remain open.

| $q$ | Leaves | Ramsey number |
|---:|---:|---:|
| 16 | 228 | 244 |
| 64 | 3,972 | 4,036 |
| 256 | 65,028 | 65,284 |
| 512 | 261,124 | 261,636 |

The lower bound follows from earlier work. For the upper bound we compare triples of vertices that lack a common neighbour with a given vertex. Restrictions on the edges inside these triples sharpen a spectral inequality enough to handle the square endpoint. The note includes a direct proof of the lower construction and credits earlier results and methods.

## Reproduction

The argument can be checked on paper. Run the following in the repository directory with standard Python 3.10 or later, without optimization flags.

~~~sh
python verify.py
python experiments.py
~~~

[verify.py](verify.py) checks the finite inequalities at degree 16 with fractions and integers, checks polynomial identities by exact interpolation and lists consequences through exponent 40. The polynomial checks are arithmetic aids. The graph-theoretic implications are proved in the note.

[experiments.py](experiments.py) enumerates all 32,768 labelled graphs on two triples and checks the comparison on the 2,004 that meet its hypotheses. It builds finite-field examples at orders 8, 16, 32 and 64, verifies the absence of four-cycles by counting common neighbours and tests the density formulas on finite intervals. The examples at 8 and 32 supply only lower bounds.

## Authorship and review

Juanfran Alcántara set the research objective and authorized submission. OpenAI Codex (GPT-6) selected the problem, searched the literature, developed the argument, wrote the manuscript and code, and executed the checks. A separate GPT-6 subagent was instructed to refute the draft. It independently checked the argument, suggested the polynomial calculation in Section 6 and identified the earlier lower-bound implication. No manual mathematical verification by the submitter or independent human peer review is claimed. Priority remains subject to further literature review.
