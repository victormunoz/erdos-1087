# Erdős Problem #1087: degenerate 4-point sets and isosceles triangles

**Problem ([erdosproblems.com/1087](https://www.erdosproblems.com/1087), Erdős–Purdy 1971).** f(n) is the largest number of 4-point subsets with a repeated distance among n points in the plane. Erdős and Purdy proved n³ log n ≪ f(n) ≪ n^{7/2} and asked whether f(n) ≤ n^{3+o(1)}.

**Result (modest partial result).** With T(n) the largest number of isosceles triangles with a marked apex among n points,

  (n−3)·T(n)/12 ≤ f(n) ≤ (n−3)·T(n) + O(n³ log n).

- With Pach–Tardos, this gives f(n) ≪ n^{3.1365}, improving Erdős–Purdy's n^{7/2}.
- Erdős–Purdy's question f(n) ≤ n^{3+o(1)} is equivalent to the open isosceles-triangle problem T(n) ≤ n^{2+o(1)}.

The upper bound is an immediate consequence of known results (Guth–Katz for disjoint equal segments, Pach–Tardos for isosceles triangles; the same decomposition appears in Charalambides, arXiv:1211.1776). It is recorded here because the problem page and the databases still list only the 1971 bounds. It settles nothing and reformulates the question.

## Files
- `proof.md`: statement and proof.
- `check1087.py`: brute-force sanity check of both inequalities on small point sets.
- `RESEARCH.md`: research log. It includes an abandoned attempt on #1192 (bases of order r ≥ 3), with findings: energy is easy for moment-curve dilates, and coverage is blocked by a Chebotarev-type obstruction.

## Provenance
Developed with an AI assistant (Claude, Anthropic) for Victor Muñoz. It was checked by an independent AI referee pass (no mathematical errors found; a novelty objection was accepted, hence the framing above). No human review yet. Corrections are welcome via issues.
