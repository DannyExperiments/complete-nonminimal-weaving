# Claims and evidence

| Claim | Scope | Evidence |
|---|---|---|
| Every weaving is complete; one deletion on the chosen half-line preserves density, and two distinct deletions have codimension one. | Proved (internally reviewed) | [Paper](paper/main.pdf), [independent reconstruction](audits/REFEREE.md) |
| strict positivity for all indices of the scaled Taylor partial-sum recurrence used at the singular boundary | Supporting lemma, Lean checked | [Lean source](formalization/Supporting.lean) |
| 81 exact analytic coefficients checked, including the scaled partial-sum recurrence. | Computational diagnostic | [Python](verification/check.py) |

Lai and Tang’s critical half-shift already supplies a complete half-line system after the necessary deletion. A short Fourier argument extends the observation to all weavings. The paper also proves the claim for an explicitly modulated phase. Classify the broad answer as an application of prior work.
