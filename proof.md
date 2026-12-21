# Erdős Problem #1087: degenerate 4-point sets and isosceles triangles

**Problem ([ErPu71], erdosproblems.com/1087).** Let $f(n)$ be the largest number of 4-point subsets with fewer than $6$ distinct distances (*degenerate* quadruples) that a set of $n$ points in $\mathbb R^2$ can have. Estimate $f(n)$. In particular, is $f(n)\le n^{3+o(1)}$?

Erdős and Purdy proved $n^3\log n\ll f(n)\ll n^{7/2}$.

Here "degenerate" means that two of the six distances are equal. Erdős and Purdy (1971, §4) speak of quadruplets "with not all the distances distinct" and conjecture a maximum below $n^{3+\varepsilon}$. The formalisation of the problem in google-deepmind/formal-conjectures uses the same definition.

**Status of this note.** The upper bound below is an **immediate consequence of known results**. The decomposition "isosceles triangles plus Guth–Katz quadruples" is standard; Charalambides (arXiv:1211.1776) uses it for distinct-distance subsets. The only new part is applying it to #1087. As far as we can find, the problem page, the teorth/erdosproblems database and the formal-conjectures file record only the 1971 bounds $n^3\log n\ll f(n)\ll n^{7/2}$. The note **does not settle** the question. It shows that the question is equivalent to the open isosceles-triangle problem.

## Notation

For a finite $P\subset\mathbb R^2$:

- $T(P)$ is the number of pairs $(a,\{b,c\})$ with $a,b,c\in P$ distinct and $|ab|=|ac|$. This includes degenerate cases where $a$ is the midpoint of $bc$; there are at most $\binom n2$ of those, since each segment has one midpoint. Hence $T(P)\le 3\,I(P)+n^2$, where $I(P)$ is the number of triples spanning a non-degenerate isosceles triangle.
- $Q(P)$ is the number of ordered pairs $(\{a,b\},\{c,d\})$ of vertex-disjoint segments with $|ab|=|cd|$.
- $D(P)$ is the number of degenerate 4-subsets.
- $T(n)=\max_{|P|=n}T(P)$, so $f(n)=\max_{|P|=n}D(P)$.

## Theorem

For every $n\ge4$,
$$\frac{n-3}{12}\,T(n)\ \le\ f(n)\ \le\ (n-3)\,T(n)+C\,n^3\log n .$$

Consequently:

1. $f(n)\ll_\varepsilon n^{1+\frac{11e-3}{5e-1}+\varepsilon}$ for every $\varepsilon>0$ (here $e$ is Euler's number, and the exponent is $\approx 3.13647$). This improves the Erdős–Purdy bound $n^{7/2}$. The earlier bound $T\ll n^{7/3}$ of Pach–Sharir would already give $n^{10/3}$ once the type-(ii) term is bounded by Guth–Katz.
2. $f(n)\le n^{3+o(1)}$ **if and only if** $T(n)\le n^{2+o(1)}$, i.e. $n$ points in the plane span at most $n^{2+o(1)}$ isosceles triangles. This is a well-known open question; the best upper bound is still Pach–Tardos's $n^{2.1365}$. So Erdős–Purdy's question is exactly as hard as that problem. This is a reformulation, not progress on it. The gap for $f$ is now $n^3\log n$ against $n^{3.1365}$.

## Proof

**Classification.** Let $S=\{a,b,c,d\}$ be degenerate, so two of its six segments have equal length. Two distinct segments on four points either share exactly one endpoint or are vertex-disjoint (complementary). So one of the following holds:

- (i) $|xy|=|xz|$ for some distinct $x,y,z\in S$. Then $(x,\{y,z\})$ is counted in $T(P)$, and $S$ is that triple plus one of the remaining $n-3$ points.
- (ii) $|xy|=|zw|$ with $\{x,y\}\cap\{z,w\}=\emptyset$ and $S=\{x,y,z,w\}$.

**Upper bound.**

- The number of sets of type (i) is at most $(n-3)\,T(P)$.
- The number of sets of type (ii) is at most the number of unordered pairs of disjoint equal segments, which is $Q(P)/2$.
- Guth and Katz [GK15] bound the distance quadruples by $\#\{(p_1,p_2,q_1,q_2)\in P^4:|p_1p_2|=|q_1q_2|\neq0\}\ll n^3\log n$. Every pair counted in $Q(P)$ gives $4$ such quadruples, so $Q(P)\ll n^3\log n$.

Hence $D(P)\le (n-3)T(P)+Cn^3\log n$.

**Lower bound.** Fix $P$ with $T(P)=T(n)$. Each pair (configuration $(x,\{y,z\})$, point $w\notin\{x,y,z\}$) gives a degenerate set $\{x,y,z,w\}$. A 4-set contains $4$ triples, and each triple has at most $3$ choices of apex. So each 4-set arises from at most $12$ such pairs, and $D(P)\ge (n-3)T(n)/12$.

**Consequences.**

1. Pach and Tardos [PT02] show that, for every $\varepsilon>0$ and $n>n_0(\varepsilon)$, $n$ points span at most $n^{(11e-3)/(5e-1)+\varepsilon}$ isosceles triangles. With $T\le 3I+n^2$, the upper bound gives (1).
2. If $T(n)\le n^{2+o(1)}$, the upper bound gives $f(n)\le n^{3+o(1)}$. Conversely, if $f(n)\le n^{3+o(1)}$, the lower bound gives $T(n)\le 12f(n)/(n-3)=n^{2+o(1)}$. $\blacksquare$

**Remark.** The lower bound of the theorem is not new in strength: the best known lower bound for $f$ is still Erdős–Purdy's $n^3\log n$.

## Evidence

`check1087.py` is a sanity check only, since both inequalities are proved. It compares $D$ against $(n-3)T+Q/2$ and $(n-3)T/12$ by brute force on grids and random integer point sets with $n\le 40$. It uses $Q/2$ itself, not the Guth–Katz bound.

## References

- [ErPu71] P. Erdős, G. Purdy, Some extremal problems in geometry, J. Combin. Theory Ser. A 10 (1971) 246–252.
- [GK15] L. Guth, N. H. Katz, On the Erdős distinct distances problem in the plane, Ann. of Math. 181 (2015) 155–190. They bound the number of distance quadruples by $O(N^3\log N)$.
- [PT02] J. Pach, G. Tardos, Isosceles triangles determined by a planar point set, Graphs Combin. 18 (2002) 769–779.
- [PS92] J. Pach, M. Sharir, Repeated angles in the plane and related problems, J. Combin. Theory Ser. A 59 (1992) 12–22 (isosceles triangles $\ll n^{7/3}$).
- [Ch13] M. Charalambides, A note on distinct distance subsets, arXiv:1211.1776 (the same two-term decomposition).
