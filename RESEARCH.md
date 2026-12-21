# RESEARCH.md: second Erdős problem session (2026-12-21)

## Current state
- **Problem:** #1087 (Erdős–Purdy): how many 4-point subsets of n planar points can have a repeated distance? Is f(n) ≤ n^{3+o(1)}?
- **Result (partial):** (n−3)T(n)/12 ≤ f(n) ≤ (n−3)T(n) + C n³ log n, where T(n) is the maximum number of isosceles configurations.
  - Hence f(n) = O(n^{3.1366}), improving Erdős–Purdy's n^{7/2}.
  - Hence the question "f(n) ≤ n^{3+o(1)}?" is equivalent to the open isosceles-triangle conjecture T(n) ≤ n^{2+o(1)}. That is a real blocker: resolving #1087 means resolving that conjecture.
- **Proof:** `proof.md`. **Check:** `check1087.py`.
- **Status:** reviewed. No errors found. Novelty objection accepted: the result is an immediate consequence of known bounds (Charalambides uses the same decomposition) and is framed that way. Remaining fixes applied (collinear triples, citations). Published and submitted as a modest partial result.

## Attempt 1 in this session: #1192 (abandoned, with useful findings)
- Problem: for every r ≥ 2, is there a basis A of order r with Σ_{n≤x} f_r(n)² ≪ x? Ruzsa did r = 2 in 1990.
- The Lean repository charliehcannold-ui/ruzsa-just-basis-lean contains a machine-checked reduction, `erdos_at_of_fp`. For any r and d, it suffices to find, for all large p, a set A ⊂ F_p^d with rA = F_p^d and E_r(A) ≤ C p^d.
- **Finding (energy is easy).** Let A be a union of dilates λM of the moment curve M = {(t, …, t^r)}, with Λ ⊂ {1, …, K} and p > rK. Then every system Σ λ_i x_i^j = g_j (j ≤ r) has at most r! solutions (Vandermonde, plus Bézout with no zeros at infinity). So every element has at most K^r r! representations, and E_r ≤ C p^r.
- **Obstacle (coverage).** For Λ = {1, …, k}, the uncovered fraction is roughly constant in p (r = 3: k=3 gives about 1%, k=4 about 4·10⁻⁵ at p=211). That is consistent with Chebotarev: each pattern's fibre is the root set of a polynomial with Galois group S_r. Full coverage needs a "birational" pattern like Ruzsa's (x,x²) − (y,y²).
  - For r = 3, no diagonal-weight pattern exceeds about 75% coverage (exhaustive search at p = 11).
  - Roots-of-unity dilates gave 92% at p = 7, but only about 65% for larger p.
  - Composing with Ruzsa's difference surface provably cannot be made linear in the third variable.
- **Next idea, not pursued:** "intersective" families of covers, or double-translation surfaces (Lie) to cover non-split factorization types.

## Candidates looked at in this session
Additive problems 11–1206, then geometry 91–1208. #1087 was chosen because Guth–Katz plus Pach–Tardos give an immediate improvement and an exact reduction.

## #1192, second round (2026-12-21, 10:20–)
- **Linearization for r = 3 (proved by direct computation).** For the pattern m(x) − m(y) − m(z), write u = y+z, v = yz. The system becomes linear in x: (3/2)(g2+g1²)·x = g3 − g1³ + (3/2)g1(g2+g1²). So g is covered (outside g2+g1² = 0) iff δ(g) = −2F(g)/(9(g1²+g2)²) is a square in F_p, where F(g) = g1⁶ + 3g1⁴g2 − 8g1³g3 + 9g1²g2² − 12g1g2g3 + 9g2³ − 2g3². For the dilate λ·pattern the condition becomes F(g1, λg2, λ²g3). This is the r = 3 analogue of Ruzsa's (x,x²) − (y,y²).
- **Energy with signed weights.** Choose r of the 2r variables whose weights contain no opposite pair and no zero-sum triple. This gives E_3 ≤ C p³ even with ±1 ∈ Λ, provided a ∉ {−2, −1/2}.
- **Numerics.** Λ = {±1, ±2, ±3} and Λ = {±1, ±2, 3} cover F_p³ completely for every prime 29 ≤ p ≤ 113. With Λ = {1, −1, 2, 3} (p ≤ 199), the uncovered set is 0, 1 or 2 orbits of the symmetry g ↦ (μg1, μ²g2, μ³g3).
- **Why this is not a proof (the blocker).** The uncovered fraction falls about ×0.36 per added pattern, consistent with independent covers. With independent (linearly disjoint) pattern covers, Chebotarev predicts a positive density of uncovered g for large p, about 10⁻⁸ for 20 patterns, which is invisible at p ≤ 200.
  - A proof needs an intersective family. The natural complement of the quadratic pattern would represent the non-split pair sums m(θ)+m(θ^p) (θ ∈ F_{p²}) as sums of two F_p-rational curve points.
  - That would require the surface M+M to be a translation surface in a second way. A direct computation shows the only generation by curves of the form (s, b(s), ·) is the trivial one (translates of M). Diagonal twists of the third curve do not complement either (exhaustive search at p = 31).
- **Status:** blocked. Next idea: non-moment curves with a second quadratic pattern whose discriminant is a non-square multiple of δ, i.e. a genuinely Ruzsa-type twist in dimension 3.

## Round 3 (2026-12-21, 11:00–)
- **#1192.** Random search (3000 curves) over lower-triangular images c = L·m: none complements the quadratic pattern m(x) − m(y) − m(z); about 30% stays uncovered, consistent with independent covers. Blocker unchanged.
- **Search for a new problem via 2026 results.**
  - The Erdős–Szemerédi sunflower proof (Bucić–He–Lee, arXiv:2610.26686) is already reflected in #857 and #856.
  - The statuses decidable / verifiable / falsifiable in teorth/erdosproblems were used to pick computable targets.
- **#835 (χ(J(2k,k)) = k+1?).** The open cases are k+1 prime (Ma–Tang). There, a positive answer needs a partition of all k-subsets of [2k] into k+1 Steiner systems S(k−1,k,2k), closed under complement (forum).
  - Admissibility (divisibility of S(k−1,k,2k) and its derived designs) holds for every k+1 prime up to 200, so divisibility gives nothing.
  - The only known S(t−1,t,2t) are S(3,4,8) and S(5,6,12), and no Steiner system with t ≥ 6 is known. Ruling out k = 16 means proving that S(15,16,32) does not exist. Real blocker; not pursued.

## Round 4: ambitious attempt at #1192, r = 3 (2026-12-21, 11:15–)
**Precise diagnosis.** With A a union of curves, coverage of g by a pattern ⇔ the Frobenius of the fibre over g has a fixed point. Forced coverage for all large p ⇔ an intersective family of covers.
1. **Pair-type patterns** (P(x) − Q(y) − Q(z), linear in x). Their coverage condition is χ(R(g)) ≠ −1, where R is an irreducible sextic. For the base pattern −2F(g) = 36·Vandermonde(x,y,z)². Varying Q gives a one-parameter family (by Lie-style separability analysis, the only ones are L_k M, with L_k = [[1,0,0],[0,1,0],[3k/4,0,1]]). Their conditions are χ(δ(g) − k), plus affine images. Products of distinct irreducible sextics are never squares, so by Weil bounds any finite family leaves density about 2^{−K} uncovered. **These alone cannot work.**
2. **Linear symmetries of F.** Only multipliers a⁶ (squares) occur, from affine reparametrisations of M, so there is no "twisted" copy of the base.
3. **Equal-weight cubic pattern.** No weight-preserving change of variables makes its discriminant proportional to F (sympy: only the degenerate solution k = 0). Its fibre is regular in any case (6 ordered triples), so it only covers when Frobenius = id.
4. **Patterns m(x) − m(y) + λm(z).** Their fibre statistics match S₄ acting on 4 points (≈0.375/0.333/0.25/0.042 for 0/1/2/4 fixed points). Their joint coverage with the base does not show a shared discriminant (best joint uncovered fraction 0.116 at p = 61).
**What would close it:** a separable pattern whose cover is an S₃ cubic with discriminant in the square class of F, or three quadratic conditions A, B, AB. None found. Possible routes: d > r with surface pieces (ruled pieces {(m(x), s·e + ψ(x))} have acceptable self-energy, E_3 ≍ p⁶), or other curve families. Not pursued further today.

## Round 5: committed attempt at #1192, r = 3 (2026-12-21, 14:00–)
Prior work found on Zenodo: MacKenzie (10.5281/zenodo.24896113, 6 Dec 2026, Lean) gets O_r(x log x) for every r via exact digit tilings of (Z/p^kZ)^r with p fixed, k → ∞. He proves that exact tilings of cyclic p-groups force the log.

**Ideas tested and why each fails:**
1. **MacKenzie with p large and k fixed** (so the number of levels is bounded). His bound is H_r = r!(1 + k·p^{r−1})N^r, so the per-level constant grows like p^{r−1}. Fails.
2. **Monomial curves (±t^{e1}, ±t^{e2}, ±t^{e3}), e_i ≤ 7, three distinct curves** (Abel–Jacobi maps of cuspidal curves into G_a³, which have no symmetry between summands). Exhaustive search at p = 23: no pattern exceeds 70% coverage, so none is birational.
3. **Frobenius twists.** A twisted form of a pattern by a deck involution σ is realisable with F_p-rational curves only if σ acts by reparametrisations fixing each curve up to translations c_i with Σ c_i = 0. For polynomial curves this forces c = 0 (trivial action). So no degree-2 pattern has a realisable twist; the "pair" mechanism is dead.
4. **Higher dimension (d = 6, ruled surface pieces ψ_i(a,b) = α_i(a) + b·β_i(a)).** Ruzsa elimination on two pieces gives a_1, a_2 rationally in a_3. But to make the remaining equation linear in a_3, every extra coordinate of pieces 1 and 2 must lie in span{1, t, t²}. That puts those pieces in a hyperplane (degenerate: E_3 ≳ p⁷). In general, eliminating by a linear functional forces the pieces it kills into hyperplanes.
5. **Fixed-p digit tilings with structured (non-random) digits.** To beat the random rate 1/p per level one needs Sidon-type digit functions mod p, impossible for small p by pigeonhole. For large p this is the same F_p problem.

**Conclusion.** Every natural algebraic route reduces to: over F_p with large p, there must be either a birational separable pattern with non-degenerate pieces, or an intersective family of covers. All the constructions tried are obstructed. A new idea is needed (perhaps non-algebraic coverings of Z_m that are not tilings, which MacKenzie's obstruction does not rule out).
