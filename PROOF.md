# Two near-square families for the four-cycle versus star Ramsey number

**Juanfran Alcántara · 20 December 2026 · Research note for review**

AI assistance and reproduction instructions are recorded in the [README](README.md).

## 1. Statements

Write $f(n)=R(C_4,K_{1,n})$, with $n$ leaves. [Erdős problem 552](https://www.erdosproblems.com/552) asks for $f(n)$ and in particular whether every $c>0$ admits infinitely many $n$ with $f(n)\le n+\sqrt n-c$. The following results address the first question on infinite subfamilies. The second question remains open.

**Theorem 1.** Suppose $d$ is even, $d\ge64$, and for an even integer $k\ge8$,

$$
 k^2\le d\le (k+1)^2-5 .
$$

Then for $n=(d-1)^2+3$ we have $f(n)\le n+d$. The same bound holds at $d=16$.

**Corollary.** For every power of two $q\ge16$ with $\lfloor\sqrt q\rfloor$ even,

$$
 f((q-1)^2+3)=q^2-q+4.
$$

In particular this holds for every $q=4^j$ with $j\ge2$. The first examples are $f(228)=244$, $f(3972)=4036$, $f(65028)=65284$ and $f(261124)=261636$.

**Theorem 2.** Suppose $m\ge100$ is even and for an integer $j\ge0$,

$$
 2j+12/\sqrt m < \sqrt m/2 < 2j+1-12/\sqrt m .
$$

Then $f(m^2+5)\le m^2+5+m+1$.

Each theorem saves one over [Parsons' general upper bound](https://arxiv.org/abs/2409.12770) $n+\lceil\sqrt n\rceil+1$ on a set of relative density $1/2$ within its parity class of parameters. Indeed, in each successive block between even squares for $d$, or between $(4j)^2$ and $(4j+4)^2$ for $m$, the selected subinterval covers half the length up to $O(1)$ endpoints. For Theorem 2 the margins in $\sqrt m$ remove only bounded length in $m$ per block, by multiplying by the sum of the square roots. The final incomplete block contributes $O(\sqrt X)$ up to $X$.

**Context.** [Boza, Theorem 4](https://arxiv.org/abs/2409.12770) treats $n=m^2+3$ for $m\equiv2\bmod 6$, $m\ge8$. [Kawane, Theorems 1–4](https://zenodo.org/records/24952193) treats density one of **even** $m$ at offset 3, and develops a sign approximation, a pair count and a polarity construction, including an even-degree argument at offset 2. [Yi Yu's recent preprint](https://aixiv.online/abs/2612.01411) also treats offset 2. We use these ideas. Theorem 1 treats **odd** $m=d-1$ at offset 3. The new steps proposed here are a local inequality on triangle edges, control of the fifth moment by comparing two cubic deficiency neighbourhoods, and applications including the square endpoint and offset 5.

## 2. Local structure

Put $d=m+1$, $n=m^2+r$, $N=n+d=dm+1+r$, with $r=3$ or $5$ in the stated ranges. A colouring witnessing $f(n)>N$ would give a simple red graph on $N$ vertices without a four-cycle and with minimum degree at least $d$. From a vertex of degree $b$ the endpoints of all non-returning walks of length two are distinct, so $b(d-1)\le N-1$. Since $r<m$, this forces regularity of degree $d$.

Write $A$ for its adjacency matrix, $J$ for the all-ones matrix and

$$
 D=mI+J-A^2.
$$

Distinct vertices have at most one common red neighbour. Thus $D$ is a simple graph joining distinct vertices with no common red neighbour. It is $r$-regular and $AD=DA$. Write $A(x),D(x)$ for neighbourhoods. Put $U(x)=A(x)\cap D(x)$ and $t_x=|U(x)|$. These are the red neighbours on edges in no red triangle. The other neighbours pair up in triangles, so $t_x\equiv d\bmod 2$ and $0\le t_x\le r$.

**Local inequality.** If $xy$ is in a red triangle, then $t_x+t_y\le r$.

Indeed, for each $w\in U(y)$, $(DA)_{wx}\ge1$ via $y$. Thus $w$ has a red neighbour $z$ in $D(x)$. It cannot belong to $A(x)$, since $w,x$ already have common red neighbour $y$ and $y\notin D(x)$. Different $w$ give different $z$, since two of them already have $y$ in common. This injects $U(y)$ into $D(x)\setminus U(x)$.

For $r=3$ and even $d$, put $S=\{x:t_x=2\}$. No edge inside $S$ lies in a triangle, and the two edges from each member counted by $t_x$ end inside $S$. Thus $A[S]$ is 2-regular. For $r=5$ and odd $d$, $t_x=5$ is impossible since $x$ would have a triangle edge and its other endpoint has $t_y\ge1$. Here put $S=\{x:t_x=3\}$. The local inequality gives maximum degree at most 3 in $A[S]$. With $s=|S|$, we have respectively

$$
 \operatorname{tr}(AD)=2s \quad\text{or}\quad N+2s.
$$

## 3. Spectral estimates

The nonprincipal eigenvalues of $A$ have absolute values between $\sqrt{m-r}$ and $L=\sqrt{m+r}$ by the formula for $D$ on the orthogonal complement of the constants. For sets $X,Y$ of sizes $a,b$, projection off the constants and Cauchy–Schwarz give

$$
 \left|\mathbf{1}_X^t A\mathbf{1}_Y-dab/N\right|
 \le L\sqrt{a(1-a/N)b(1-b/N)}.
 \tag{1}
$$

In particular a set of induced maximum degree $c$ has size at most $N(c+L)/(d+L)$.

Let $\sigma$ be the sum of the signs of the $N-1$ nonprincipal eigenvalues of $A$. It is an odd integer in both cases since $N$ is even. Expanding $(1-z)^{-1/2}$ for the eigenvalues of $D/m$ off the constants gives the absolutely convergent identity

$$
 F:=\sqrt m\,\sigma=-d+\sum_{i\ge1} b_i
 \frac{\operatorname{tr}(AD^i)-dr^i}{m^i},
 \qquad b_i=4^{-i}\binom{2i}{i}.
 \tag{2}
$$

Indeed $A$ and $D$ diagonalize together and each eigenvalue $\theta$ of $A$ off the constants contributes $\theta/\sqrt{1-(m-\theta^2)/m}$. The term of index zero is $-d$ since $\operatorname{tr}A=0$. The $b_i$ decrease, starting at indices 1 through 4 with $1/2,3/8,5/16,35/128$. Since $0\le\operatorname{tr}(AD^i)\le Nr^i$ by counting walks, the tail starting at $i=\ell$ lies between

$$
 -\frac{b_\ell d r^\ell}{m^{\ell-1}(m-r)}
 \quad\text{and}\quad
 \frac{b_\ell N r^\ell}{m^{\ell-1}(m-r)}.
 \tag{3}
$$

## 4. Cubic deficiency neighbourhoods

In this section $r=3$ and $d$ is even. Define $e_x$ as the number of red edges within $D(x)$, and $P,H,Z$ as the sets where $e_x$ is at least 1, 2, 3 respectively. Write $p,h,z$ for their sizes. Then

$$
 T:=\operatorname{tr}(AD^2)=2\sum_x e_x=2(p+h+z).
$$

If $x\in S$, the two members of $U(x)$ cannot be adjacent, and neither can be adjacent to the third member of $D(x)$ since that would give a common neighbour with $x$. Thus $p\le N-s$.

**Neighbourhood comparison.** Every vertex of $H$ has at most six red neighbours in $H$. Every vertex of $Z$ has at most six red neighbours in $P$.

Take a red edge $xy$ with $D(x),D(y)$ disjoint. The bipartite graph of red edges between these triples has no isolated vertices. For $w\in D(x)$ use $(DA)_{wy}\ge1$ via $x$ and $DA=AD$, and similarly on the other side.

If there is a perfect matching, transport the internal edges of one triple to the other. Any coincidence creates a four-cycle, so $e_x+e_y\le3$. If there is no perfect matching, Hall's theorem and absence of isolates force two vertices on one side to have the same single neighbour on the other. The remaining vertex on the first side must hit both remaining vertices on the other. Call the two centres $a,b$, one on each side. If both triples have at least two internal edges, each centre has an internal neighbour. Those neighbours and the two centres form a red four-cycle by the two cross stars. Also neither triple can be a triangle, since two of its vertices have a common neighbour across and already share its third vertex. This proves both exclusions for disjoint triples. At most $3\cdot2$ other vertices share a $D$-neighbour with any fixed vertex, proving the comparison.

It follows from (1) that $h\le N(6+L)/(d+L)$, and

$$
 T\le 2(N-s)+4h. \tag{4}
$$

For a sharper estimate on $s$, count red neighbours in $S$ from outside $S$. Their counts sum to $(d-2)s$. The sum of their squares is at most $(d-2)s+s(s-1)-2s-2s=s(s+d-7)$. Indeed of the ordered distinct pairs in $S$, the $2s$ directed edges have no common neighbour and another $2s$ ordered pairs already have a common neighbour inside $S$, since its induced graph is 2-regular and the ambient graph is four-cycle free. By Cauchy–Schwarz, $(d-2)^2s^2\le(N-s)s(s+d-7)$. Thus, also for $s=0$,

$$
 s^2-(2d+7)s-N(d-7)\le0. \tag{5}
$$


## 5. Proof for even degrees at least 64

Write $u=\sqrt d\ge8$. Equations (1) and (5) imply

$$
 s\le S_0=u^3+u^2-3u,\qquad h\le H_0=u^3+5u^2.
$$

Indeed the quadratic in (5) at $S_0$ equals $x^4+25x^3+207x^2+581x+132$ for $x=u-8$, and $S_0$ is positive. For $h$ use $L=\sqrt{d+2}\le u+1/u$ in the increasing ratio $(6+L)/(d+L)$. The difference $u[H_0(d+u+1/u)-N(6+u+1/u)]$ is $5u^4+7u^3+2u^2-24u-4>0$.

By (2)–(4),

$$
 F\le -d+\frac{2S_0-3d}{2m}
 +\frac{3[2(N-S_0)+4H_0-9d]}{8m^2}
 +\frac{135N}{16m^2(m-3)}
 < -d+\frac12+u-\frac1u.
 \tag{6}
$$

The combined coefficient of $s$ before substitution is positive. For the strict inequality, multiplying the rightmost bound minus the middle expression by $16u m^2(m-3)$ gives, with $x=u-8$,

$$
 4x^7+228x^6+5351x^5+66788x^4+474215x^3
 +1876008x^2+3646404x+2302560.
$$

Since $\sqrt m\ge u-1/u$ and $u\sqrt m\le d-1/2$, (6) gives $\sigma<1-u$. For the other direction, (2)–(3) give

$$
 F\ge-d-\frac{3d}{2m}-\frac{27d}{8m(m-3)}>-d-\frac85.
$$

The two subtracted fractions decrease with $d$ and sum to less than $8/5$ at 64. Also $(d+9/4)^2(d-1)-d(d+8/5)^2=3d^2/10-799d/400-81/16>0$. Hence

$$
 -u-\frac{9}{4u}<\sigma<1-u .
$$

Under the hypotheses of Theorem 1 we have $(k+1)-u\ge5/(2u+1)>9/(4u)$. The odd integer $\sigma$ lies strictly between the consecutive odd integers $-k-1$ and $-k+1$, a contradiction.

## 6. The endpoint at degree 16

Here $N=244,m=15,L^2=18$. Equation (5) gives $s\le70$. Since $Nd-2s$ counts six times the red triangles, $s\equiv2\bmod3$, hence $s\le68$. The neighbourhood comparison and (1) give $h\le123$. Applying (1) to $Z,P$ gives, when $16p>6N$ and $z>0$,

$$
 z(16p-6N)^2\le18p(N-p)(N-z).
$$

We show $p+h+z\le369$. For $p\le123$ this is immediate. Otherwise put $x=p-124$, so $0\le x\le120$. Direct expansion gives

$$
\begin{aligned}
 &(246-p)(16p-1464)^2-18p(244-p)(p-2)\\
 &\quad=312320+x[1500624+x(16860-238x)]\\
 &\quad\ge312320+96624x>0.
\end{aligned}
$$

The bracket is concave, so its minimum is attained at an endpoint. This contradicts the preceding mixing inequality if $z\ge246-p$, since its left side increases with $z$ and the right side decreases. Thus $z<246-p$, giving the claim with $h\le123$.

Consequently $T\le738$. For $\operatorname{tr}(AD^3)$, from each start the length-three walks in the cubic graph with an immediate reversal give five walks per incident edge to its other endpoint (three with the first reversal and three with the second, with one overlap). The remaining walks number $3\cdot2^2=12$ per start. Thus $\operatorname{tr}(AD^3)\le10s+12N$. Substitution in (2)–(3) gives

$$
 -5\sqrt{15}< -16-\frac{48}{30}-\frac{27\cdot16}{8\cdot15\cdot12}
 \le F
$$

and

$$
 F\le -16+\frac{136-48}{30}
 +\frac{3(738-144)}{8\cdot15^2}
 +\frac{5(680+12N-432)}{16\cdot15^3}
 +\frac{35\cdot81N}{128\cdot15^3\cdot12}
 < -3\sqrt{15}.
$$

The rational bounds simplify to $-179/10$ and $-1006487/86400$. Both strict comparisons follow by squaring. Again no odd sign sum is possible.

## 7. Matching lower bound

For $q=2^a\ge16$ with even $\lfloor\sqrt q\rfloor=k$, the difference $(k+1)^2-q$ is positive and congruent to 1 modulo 8. It cannot be 1 since that would factor $q=k(k+2)$ into two powers of two differing by 2, possible only at $q=8$. Thus it is at least 9. Theorem 1 applies for $q\ge64$, and $q=16$ was handled separately ($q=32$ has odd floor).

The lower bound already follows from the literature. Set $M=q^2-q+4=n+q$. Parsons' result with $t=q-4$ gives $f(M)=M+q+1$ (see [Chen et al., Theorem 2.3](https://ccj.pku.edu.cn/Article/DownLoad?id=679227200979013&type=ArticleFile#page=5)). Then [Boza, Corollary 7](https://arxiv.org/pdf/2409.12770) gives $f(2M+1-f(M))\ge M$, i.e. $f(n)\ge M$. For related offsets $1,0,-2$, see Zhang, Chen and Cheng as quoted in Theorem 2.5 of the same survey.

For completeness we give the offset-3 version of the polarity deletion in [Kawane, Theorem 4](https://zenodo.org/records/24952193). On the one-dimensional subspaces of $\mathbb F_q^3$, join distinct orthogonal points under the ordinary dot product. There are $q^2+q+1$ points. Two different points have only one projective point orthogonal to both, so there is no four-cycle. Each polar line has $q+1$ points. The $q+1$ self-orthogonal points form the line $X+Y+Z=0$ since the characteristic is two. They have degree $q$ and the remaining points have degree $q+1$. The pole $[1:1:1]$ is off this line and adjacent to all its points. No two points on this line are adjacent since the polar line of each meets it only at itself. Every other point except the pole has exactly one neighbour on it.

Delete $q-3$ self-orthogonal points. Of the $q^2+4$ points left, all except the pole have degree at least $q$. A surviving self-orthogonal point has degree exactly $q$. Delete it and its neighbours, which include the pole. Every remaining point loses at most one neighbour in this last step by the common-neighbour property. This leaves $q^2-q+3=n+q-1$ points of minimum degree at least $q-1$, so the complement has maximum degree at most $n-1$. This proves the corollary.

## 8. Offset five

Here $m\ge100$ is even, $r=5$, $N=m^2+m+6$, $d=m+1$. By (1),

$$
 s\le N(3+\sqrt{m+5})/(d+\sqrt{m+5})\le m^{3/2}+5m
$$

since $N/d\le m+1$ and $\sqrt{m+5}\le\sqrt m+1$. Use $0\le T=\operatorname{tr}(AD^2)\le20N$ by counting ordered distinct pairs among five neighbours. Formula (2) becomes

$$
 F=-m/2-3+1/(2m)+s/m+3(T-25d)/(8m^2)+E,
$$

where $|E|\le625N/(16m^2(m-5))<1/2$ by (3). Using $N/m^2\le1.011$ gives

$$
 -\sqrt m/2-12/\sqrt m < \sigma <
 -\sqrt m/2+1+12/\sqrt m.
$$

By the hypothesis of Theorem 2 this lies strictly between $-2j-1$ and $-2j+1$, which completes the proof.

## 9. Limit of the argument

These exact values have $f(n)>n+\sqrt n$. The excess parameter stays bounded in the proofs. For a test order near $n+\sqrt n-c$, the minimum degree $d$ is smaller and $N-1-d(d-1)$ grows on the scale of $d$ or larger. Neither the regularity reduction nor the comparisons of two triples supply the required control there. No assertion about unbounded deficits follows.

