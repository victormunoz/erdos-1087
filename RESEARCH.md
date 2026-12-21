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
