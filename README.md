# Erdős Problem #1087: degenerate 4-point sets and isosceles triangles

**Problem ([erdosproblems.com/1087](https://www.erdosproblems.com/1087), Erdős–Purdy 1971).** f(n) is the largest number of 4-point subsets with a repeated distance among n points in the plane. Erdős and Purdy proved n³ log n ≪ f(n) ≪ n^{7/2} and asked whether f(n) ≤ n^{3+o(1)}.

**Result (modest partial result).** With T(n) the largest number of isosceles triangles with a marked apex among n points,

  (n−3)·T(n)/12 ≤ f(n) ≤ (n−3)·T(n) + O(n³ log n).

- With Pach–Tardos, this gives f(n) ≪ n^{3.1365}, improving Erdős–Purdy's n^{7/2}.
- Erdős–Purdy's question f(n) ≤ n^{3+o(1)} is equivalent to the open isosceles-triangle problem T(n) ≤ n^{2+o(1)}.

The upper bound is an immediate consequence of known results (Guth–Katz for disjoint equal segments, Pach–Tardos for isosceles triangles; the same decomposition appears in Charalambides, arXiv:1211.1776). It settles nothing and reformulates the question.

**Priority: this is not a new record.**
- W. Wan (Zenodo manuscript, 9–10 Dec 2026) already used the same reduction with a stronger isosceles bound, obtaining f(n) = O(n^{25/8}(log n)^{1/8}), which is better than the n^{3.1365} here.
- A repository from 12 Dec 2026 (Ghuffy1/erdos-1087) claims the full bound n^{3+ε}. By the equivalence above, that would also settle the isosceles-triangle conjecture, so it deserves careful scrutiny.
- We were not aware of these when writing. This note is best read as a clear, verified statement of the equivalence.

**Review status.** The Erdős Problem a Day reviewers rated this note VERIFIED, as a consequence of Guth–Katz and Pach–Tardos.

## Files
- `proof.md`: statement and proof.
- `check1087.py`: brute-force sanity check of both inequalities on small point sets.
- `RESEARCH.md`: research log. It includes an abandoned attempt on #1192 (bases of order r ≥ 3), with findings: energy is easy for moment-curve dilates, and coverage is blocked by a Chebotarev-type obstruction.

## Provenance
Developed with an AI assistant (Claude, Anthropic) for Victor Muñoz. It was checked by an independent AI referee pass (no mathematical errors found; a novelty objection was accepted, hence the framing above). No human review yet. Corrections are welcome via issues.
