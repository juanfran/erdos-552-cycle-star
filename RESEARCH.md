# Erdős problem 552

## 20 December 2026 — selection

The [tracker](https://erdosproblemaday.com/board) and [database](https://github.com/teorth/erdosproblems/blob/77a93b3cd751c80ddd5005cb95a05d356600458e/data/problems.yaml) were compared. Excluded #848 ([all orders](https://github.com/crabsatellite/erdos-848-squarefree-product)) and #506 ([completion](https://arxiv.org/abs/2610.18918)). Considered #188, #217 and #1159. Chose #552 because an extremal coloring would give a highly constrained integer matrix and exact arithmetic can test necessary conditions.

[Full problem](https://www.erdosproblems.com/552) as [transcribed](https://aixiv.online/problems/erdos-552). Determine R(C4,K1,n), where the star has n leaves. In particular, for every c > 0, do infinitely many n have R ≤ n + sqrt(n) − c?

Read [Boza](https://arxiv.org/abs/2409.12770), [recent comparison and excess-two results](https://aixiv.online/problems/erdos-552), [Kawane](https://zenodo.org/records/24952193). For N=d(d−1)+1+r, r<d−1, minimum red degree d implies regularity in a C4-free graph. Its adjacency matrix A satisfies A²=(d−1)I+J−D with D the r-regular graph of missing common neighbours. The sign trace alone has arithmetic crossings and earlier papers already use it. Next step is to bound the overlap of A and D using commutation, then look for an obstruction uniform in r.

## 20 December — local constraints

For an edge xy lying in a triangle, every untriangulated neighbour of y must be adjacent to a different distance ≥3 vertex from x (count slots in the neighbourhood partition of x). Thus t(x)+t(y) ≤ r, where t counts untriangulated neighbours. For r=3, d even, S={t=2} induces only the 2-factor of untriangulated edges. For r=5, d odd, S={t=3} induces maximum degree 3. In both cases the nonprincipal eigenvalue bound gives |S| ≤ d^(3/2)+O(d). Trying to transfer the r=3 odd-degree estimates to all m via sign-trace integrality leaves narrow crossings. For even d near a square it is necessary to bound the fifth moment more sharply. Next test how two edges within a deficiency neighbourhood interact across an ordinary edge via AD=DA.

## 20 December — candidate under adversarial review

See [PROOF.md](PROOF.md). The neighbourhood comparison uses AD=DA and a bipartite graph on two triples. If it has no perfect matching it contains two opposite stars. The comparison bounds T=tr(AD²) by 2N+O(d^(3/2)), which gets the sign estimate through the square endpoint. The general estimate loses too much at d=16. Using the triangle congruence, a two-set mixing inequality and the length-three walk count recovers this case. The claims concern offsets 3 and 5, with matching lower witnesses for a family of powers of two at offset 3. The near-square bound at d=8 is inconclusive. The large-deficit question requires excess on the scale of d or larger, beyond the regularity argument. Next step is to check the finite arithmetic, enumerate local obstructions and test the construction, then resolve the referee's objections.


## 20 December — review completed

A fresh GPT-6 subagent received the manuscript with a request to refute it. The review identified two improvements. The degree-16 finite loop is now replaced by a concave quadratic estimate, with the original integer test retained as a check. The lower bound is explicitly credited to Parsons plus Boza, with a direct construction after Kawane. The revised proof and both scripts passed a second check by the same reviewer, with no outstanding objections. This is AI review. Priority and correctness remain open to outside assessment.

Python 3.10 reproduced the fractions −179/10 and −1006487/86400 for the degree-16 bounds on F. Of 32,768 labelled graphs, 2,004 passed the local hypotheses and none contradicted the conclusion. For q=8,16,32,64 the explicit graphs had respectively 59,243,995,4035 vertices and minimum degrees 7,15,31,63. Through one million the two parameter counts were 248,994 and 237,656 out of 500,000 each. These finite checks support the proof and serve as reproducibility tests.

## Remaining work

The current submission is partial. A concrete next experiment for n=52, d=8 is to enumerate the allowed pairs (s,T) using (2) with non-returning walk counts through length five, then test surviving patterns of the cubic graph D for consistency with AD=DA. For the unbounded-deficit question, the immediate obstacle is that the same excess condition no longer forces regularity. See [the minimum-order reformulation](https://aixiv.online/abs/2612.01553) and [the regular factor approach](https://aixiv.online/abs/2612.01475). No claim of a proof in that regime is made.


## 20 December — submission

The [archived version submitted for review](https://github.com/juanfran/erdos-552-cycle-star/tree/187543520656ee938c0703932629352289735ee7) was cloned and both programs were rerun successfully. Erdős Problem a Day acknowledged receipt of the partial result under X9BMGN. The external verdict is pending. The [submission page](https://erdosproblemaday.com/submission/x9bmgn) will be available only if the site publishes it.
