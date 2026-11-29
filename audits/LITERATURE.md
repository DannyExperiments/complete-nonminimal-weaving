# Q3734 literature and scope audit

Checked 29 November 2026. **High confidence in the negative answer and in the reduction to a published half-line example.** The problem's all-weavings quantifier follows from a short Fourier argument. The nonminimal half-line weaving is already a classical critical half-shift and is explicitly covered by Lai and Tang's Theorem 3.9. The packet's modulated symbol gives an independent construction of the same phenomenon.

## Exact scope in Pai, Rocha and Yu

In [arXiv:2608.14393v1, printed p. 10, PDF page 11](https://arxiv.org/pdf/2608.14393v1#page=11), immediately before Corollary 3.14, the second question asks whether woven completeness implies woven minimality when the two constituent systems of weighted exponentials are frames. The first question there asks about the reverse implication with general weights. The frame assumption is on the two constituents. Definition 2.1 quantifies over every subset of the integer index set, including both empty and full choices.

- Definition 2.1 and §3.3 use Hilbert-space minimality, equivalent to existence of a biorthogonal family and to every member lying outside the closed span of the others. Exactness means complete and minimal. Theorem 2.2 gives the individual-system conditions, including the orthonormal basis condition `|f|=1`. [Definition 2.1 and Theorem 2.2](https://arxiv.org/pdf/2608.14393v1#page=3)
- Proposition 3.4 is the real strict-sign sufficient criterion. The proof mechanism extends to strict positivity of a rotated real part in the bounded case. Theorem 3.7 gives the general criterion via complementary Fourier spectra. Example 3.5 uses a strict Kadets bound and produces Riesz bases for every weaving. [Proposition 3.4 and Example 3.5](https://arxiv.org/pdf/2608.14393v1#page=7) · [Theorem 3.7](https://arxiv.org/pdf/2608.14393v1#page=8)
- Lemma 3.11 treats ordinary minimality and completeness under reciprocal weights for frame constituents. Proposition 3.12 equates woven completeness with woven ℓ²-minimality for frame constituents. The latter means absence of nonzero ℓ² coefficient relations. Example 3.13 states its conclusion as ℓ²-minimality, even though its intermediate reductions say “minimal.” Corollary 3.14 derives woven completeness and exactness from ordinary woven minimality for frame constituents. [Lemma 3.11](https://arxiv.org/pdf/2608.14393v1#page=9) · [Proposition 3.12 and Example 3.13](https://arxiv.org/pdf/2608.14393v1#page=10) · [Corollary 3.14](https://arxiv.org/pdf/2608.14393v1#page=11)
- Example 3.15 gives a wovenly complete pair of nonframes with failure of woven minimality already in a constituent. Example 3.16 gives two exact constituents and a nonminimal even-index split, with neither constituent a frame by the upper and lower weight bounds in Theorem 2.2. These cases leave the frame-constituent question open in the text. [Examples 3.15–3.16](https://arxiv.org/pdf/2608.14393v1#page=11)

## The published half-line example gives the counterexample

Put `e_λ(t)=exp(2πiλt)` for real λ and `g(t)=i exp(−πit)` on `0<t<1`. Both `E(1)` and `E(g)` are orthonormal bases. The critical split and the deletion have the following frequencies. Scalars of modulus one on individual vectors are suppressed.

```text
Indices                  …       −2       −1    |    0        1        2       …
Selected frequencies     …       −2       −1    |   −1/2     1/2      3/2     …
After deleting ge_0      …       −2       −1    |     ×       1/2      3/2     …
Under λ ↦ −λ−1          …      −7/2     −5/2    −3/2    |    0        1       …
```

For any subset J, if h is orthogonal to the weaving, h and `bar(g)h` have disjoint integer Fourier supports, contained in `Jᶜ` and J respectively. Hence `0=Re⟨h,bar(g)h⟩=∫sin(πt)|h(t)|²dt`, which forces `h=0`. This proves the all-subsets conclusion using the same Fourier mechanism as Pai–Rocha–Yu's completeness criterion.

For the displayed weaving with J the negative integers, reflection of the independent variable and a unit-modulus multiplier implement the map `λ↦−λ−1`, up to constant scalars after translating the interval to `[−1/2,1/2]`. The full system becomes Lai–Tang's `F(g_{1/2})`, with frequencies `Z_{≥0}∪(Z_{<0}+1/2)`. Removing the frequency `−1/2` (the image of the original `ge_0`) leaves exactly their `F(g_{−1/2})`. In Theorem 3.9(4), the latter is proved exact and the former complete. Thus the full half-line weaving has excess one in the sense that deleting the specified single member leaves an exact family. Lai–Tang cite Redheffer–Young, Theorem 4 and §8, for exactness at `−1/2`. [Lai–Tang, *Undersampled Windowed Exponentials and Their Applications*, §3.2 and Theorem 3.9](https://web.math.ucsb.edu/~suitang/Files/WindowsExponentials.pdf) · [Redheffer–Young, *Completeness and Basis Properties of Complex Exponentials*, Trans. AMS 277 (1983), 93–111](https://doi.org/10.1090/S0002-9947-1983-0690042-8)

This reduction combines a published special weaving with an elementary all-subsets proof. The strict Kadets theorem cited in the question source does not decide minimality at the boundary. After modulation by `e_{1/4}`, the original inward half-shift has frequencies `n+1/4` for `n<0` and `n−1/4` for `n≥0`. The inclusion of the shifted zero index is decisive when comparing it with an exact critical example. [Kadets's original paper, listed as reference 17 by Pai–Rocha–Yu](https://arxiv.org/pdf/2608.14393v1#page=17)

## Independent check of the modulated packet

The packet uses `a=(1-z)^(1/2) exp(z/4)` and `g=bar(a)/a`. The boundary branch has argument `(θ−π+sin θ)/4`; its absolute value is strictly below `π/4` for `0<θ<2π`. Thus `Re g>0` almost everywhere. Modulating the critical symbol by the indicated phase preserves the Fourier disjointness argument.

After removing `ge_m` for `m≥0`, any orthogonal vector lies in H², and the condition on its remaining weighted coefficients reads `P_+(bar(g) h)=c z^m`. The bounded coanalytic multiplier `bar(a)` preserves strictly negative frequencies, giving `a h=c P_+(bar(a) z^m)`. The projected polynomial is nonzero at 1 by the packet's strictly negative Taylor coefficients after the constant and absolute summability at 1. The reciprocal square-root yields the required logarithmic divergence. The two-deletion diagnostic uses density of `aH²`; the bounded approximants in the packet converge to 1 by dominated convergence and multiplication by monomials gives density. The codimension count follows from the resulting one nonzero linear relation between the two omitted coefficients. I found no gap in these arguments. For the unmodulated symbol `a=(1-z)^(1/2)`, the same coefficient argument applies directly using the binomial series; it also gives completeness under deletion of any one member on the nonnegative half-line.

## Search for a subsequent answer

The [arXiv record](https://arxiv.org/abs/2608.14393) showed one version submitted 14 August 2026. Title, identifier, author/title, quoted-question and dissertation-title searches did not surface a newer text explicitly deciding the frame-constituent implication. The [Georgia Tech dissertations list](https://math.gatech.edu/node/96) confirms Pai's Summer 2026 thesis. The repository item linked in the packet was inaccessible in this audit, and [Pai's defense abstract](https://grad.gatech.edu/events/phd-defense-rohit-pai) describes the completeness criterion and sufficient perturbation conditions for woven Riesz bases.

[Rocha's November 20 defense abstract](https://grad.gatech.edu/events/phd-defense-ivan-rocha) states that its joint chapter includes examples distinguishing completeness and minimality, but gives no example with frame constituents in the abstract. I found no accessible full Rocha thesis during the search. A related earlier result, [Cabrelli–Molter–Negreira, *Weaving Riesz Bases*](https://doi.org/10.1007/s00041-024-10134-7), concerns when every weaving is a frame or Riesz basis. The counterexample here has one nonminimal complete weaving.

The mathematical implication is resolved by the reduction above. Whether an earlier or later source explicitly draws the all-subsets inference at exactly this scope remains unverified. The half-line pathology itself was published well before the question.
