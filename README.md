# Quantitative extensions of Vael's answer to Vasilyev's force-divergence question

**Authors:** Haobo Ma, Wenlin Zhang

We extend Vael's negative answer (13 December 2026, Theorem 1) to Vasilyev's Question 7.7 (arXiv:2611.20344v2, p. 33). We omit a point on each forward up-orbit so that a down step always forces two up steps, even when choices at the omitted points can change with time. Every admissible trajectory diverges at exponential rate 3/2. After accounting for the number of down steps, the rescaled trajectory converges to a positive limit with a uniform geometric error bound. The omitted set can be chosen with any prescribed nondecreasing unbounded upper bound on its counting function.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25325145](https://doi.org/10.5281/zenodo.25325145)
- Concept DOI: [https://doi.org/10.5281/zenodo.25325144](https://doi.org/10.5281/zenodo.25325144)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [vasilyev-2026-force-divergence-question-7-7](https://mathesis-omega-research.apps.chrono-ai.fun/papers/vasilyev-2026-force-divergence-question-7-7?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Quantitative extensions of Vael's answer to Vasilyev's force-divergence question. Mathesis, version 2. https://doi.org/10.5281/zenodo.25325145

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ca74b0147c8f6d0262f5ebc31b73b593a858eb4c/D5/S1/Dynamics/Recurrence/VasilyevForceDivergenceRefutation.lean#L179) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ca74b0147c8f6d0262f5ebc31b73b593a858eb4c/D5/S1/Dynamics/Recurrence/VasilyevForceDivergenceRefutation.lean#L179) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
