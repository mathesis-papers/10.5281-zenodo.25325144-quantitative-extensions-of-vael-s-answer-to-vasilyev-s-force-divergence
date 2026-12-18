# Quantitative extensions of Vael's answer to Vasilyev's force-divergence question

Haobo Ma and Wenlin Zhang. CC BY 4.0.

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0), or run
`pdflatex note.tex` twice. The bibliography is included in `note.tex`.

The pinned Lean declaration `result` proves the negative answer to
Vasilyev's Question 7.7. The supporting lemma `all_positive_not_eventually_periodic`
excludes eventual periodicity for every positive start and every fixed
superset of the constructed witness.
https://github.com/the-omega-institute/trureturing/blob/ca74b0147c8f6d0262f5ebc31b73b593a858eb4c/D5/S1/Dynamics/Recurrence/VasilyevForceDivergenceRefutation.lean#L179

The spacing criterion for time-dependent choices, orbit estimates, normalized
limit and prescribed sparsity have written proofs in the note. Run
`python3 check.py` for finite checks of the gap inequalities, the first two
prescribed up-orbit intersections and the orbit inequalities on the specified
finite domain. The checker prints the domain and counts of states and transitions.
