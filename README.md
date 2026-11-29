# Two orthonormal bases with complete weavings and a nonminimal weaving

[![Repository verification](https://github.com/DannyExperiments/complete-nonminimal-weaving/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/complete-nonminimal-weaving/actions/workflows/verify.yml) [![Exact diagnostic](https://github.com/DannyExperiments/complete-nonminimal-weaving/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/complete-nonminimal-weaving/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/complete-nonminimal-weaving/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/complete-nonminimal-weaving/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/complete-nonminimal-weaving/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/complete-nonminimal-weaving/actions/workflows/pdf.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24653063-blue)](https://doi.org/10.5281/zenodo.24653063)

**Prior-work application.** This paper applies a published half-shift theorem to the question about all weavings and gives an independent analytic proof.

If every mixing of two bases of weighted exponentials is complete, must every mixing be minimal? **No.** For the two bases here, every mixing has dense span. In one mixing, deleting any one nonnegative-index member still leaves a dense span.

Strict positivity of the real part of the phase handles every index set at once. In the half-line mixing, a boundary singularity forces any vector orthogonal to the reduced family to vanish.

[Paper (PDF)](paper/main.pdf) · [Full proof](proof/PROOF.md) · [Original question](https://arxiv.org/pdf/2608.14393v1#page=11) · [Literature audit](audits/LITERATURE.md)

## Explore the proof in 3D

![Animated proof diagram](figures/guide.gif)

[Download the interactive diagram](figures/guide.html) and open it locally to rotate the view.

## Prior work and verification

Lai and Tang’s critical half-shift already supplies a complete half-line system after the necessary deletion. A short Fourier argument extends the observation to all weavings. The paper also proves the claim for an explicitly modulated phase. Classify the broad answer as an application of prior work.

Internally reviewed, not peer reviewed. The partial Lean check proves strict positivity for all indices of the scaled Taylor partial-sum recurrence used at the singular boundary. [Reproduction instructions](REPRODUCIBILITY.md) · [Evidence matrix](CLAIMS_EVIDENCE_MATRIX.md)
