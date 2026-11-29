# Q3734: woven completeness does not imply woven minimality, even for two orthonormal bases

Rohit Pai, Ivan Rocha and Pu-Ting Yu, *Woven Weighted Exponentials*, [arXiv:2608.14393v1, p. 11](https://arxiv.org/pdf/2608.14393v1#page=11), before Corollary 3.14, ask “whether woven completeness implies woven minimality in the setting of frames of weighted exponentials.” We construct a pair of orthonormal bases for which every weaving is complete, but a particular weaving remains complete after removing any one of its nonnegative-index members.

Use normalized measure on the unit circle, identified with [0,1] by z=exp(2πit), and write e_n(z)=z^n. Let a(z)=(1−z)^{1/2}exp(z/4) on the unit disk, with the analytic square root normalized to 1 at zero. On the circle away from 1, put g(z)=overline{a(z)}/a(z) and f=1. Define g(1) arbitrarily with modulus 1. E(f) and E(g) are orthonormal bases since multiplication by g is unitary.

## Every weaving is complete

For z=exp(iθ) with 0<θ<2π, the continuous argument of a(z) is (θ−π)/4+sin(θ)/4. Set d=min(θ,2π−θ). This argument has absolute value at most π/4−d/4+|sin θ|/4, strictly less than π/4 because |sin θ|<d. Hence Re g>0 almost everywhere.

For an arbitrary J⊆ℤ, suppose h is orthogonal to e_n on J and to ge_n on its complement. Then h has Fourier support in J^c and overline g·h has Fourier support in J. Their inner product is zero. In particular its real part, ∫(Re g)|h|², is zero; strict positivity forces h=0. This covers every J, including infinite and irregular sets.

## A complete weaving that is not minimal

Choose J={n<0}. Fix any m≥0 and omit ge_m. If h is orthogonal to all remaining members, the negative unweighted frequencies force h into H² (the L² subspace of nonnegative Fourier frequencies), and
```
P_+(overline g·h)=c z^m
```
for some scalar c, where P_+ is the orthogonal projection onto H². The function overline a is bounded and coanalytic, so multiplication by it preserves the strictly negative-frequency subspace (by approximation or the adjoint of analytic multiplication preserving H²). Multiply the equation by overline a and project again. Since overline a·overline g=a almost everywhere, this gives
```
a h = c P_+(overline a z^m) = c p_m(z),   p_m(z)=∑_{j=0}^m overline(a_j) z^{m-j},
```
where a_j is the j-th Taylor coefficient of a. Each p_m(1)>0: all a_j are real, a_0=1 and a_j<0 for j≥1. Indeed write (1−z)^{1/2}=1−∑_{j≥1} c_j z^j, with c_j>0 and c_1=1/2; if b_j=1/(4^j j!) are the coefficients of exp(z/4), then a_j≤b_j−b_{j-1}/2<0 for j≥1. The power series converges absolutely at z=1 (the c_j sum to 1 by taking real z up to 1 and monotone convergence, and the b_j sum to exp(1/4)). Since a(1)=0 and every a_j beyond the constant is negative, every finite partial sum is strictly positive.

For c≠0 the square modulus of h=c p_m/a has a nonintegrable singularity comparable to |1−z|^{-1} near z=1, contrary to h∈L². For c=0 we have h=0 as a is nonzero almost everywhere. The remaining family is therefore already dense, so the omitted member lies in its closed span. This proves failure of minimality.

## A stronger diagnostic at this weaving

For any two distinct m,n≥0, deletion of ge_m and ge_n leaves a closed span of codimension exactly one. In the argument above the right side becomes c p_m+d p_n; the admissible combinations are exactly those vanishing at z=1. Necessity follows from the same singularity, and sufficiency follows because factoring out (1−z) makes the quotient by a bounded analytic. The projection inference reverses here: for b∈L², if P_+(overline a b)=0 and a is cyclic in H², then P_+(b)=0. In this case cyclicity is elementary: for 0<r<1 the bounded analytic multiplier exp(−z/4)/(1−rz)^{1/2} gives a times that multiplier tending to 1 in H² as r↑1. For r≥1/2, |1−z|²/|1−rz|²≤1/r on the circle, so dominated convergence applies. Multiplying by z^k proves density of aH² in H². Apply the projection inference to b=overline g·h−(c z^m+d z^n). The one linear constraint is nontrivial, and p_m,p_n are linearly independent because they have different degrees and leading coefficient 1. This last diagnostic is not needed for the counterexample.

## Literature check, 29 November 2026

The [arXiv landing page](https://arxiv.org/abs/2608.14393) gives v1 (14 August 2026); title and DOI searches did not locate a separate published edition or newer preprint. The [Pai thesis repository record](https://repository.gatech.edu/entities/publication/7e2de79e-641f-4b7f-bb16-7124d02e52e3) is the antecedent, and the [recent Rocha defense abstract](https://grad.gatech.edu/events/phd-defense-ivan-rocha) says the chapter is joint work with the same coauthors but does not state a resolution. The latest full source located expressly leaves this implication open. The paper's Theorem 3.7 is a completeness criterion, Proposition 3.12 is about ℓ²-minimality (not closed-span minimality), and Example 3.15 uses two nonframes. Example 3.5 uses the strict Kadets 1/4 theorem and produces Riesz bases, not this pathology. The unperturbed choice a=(1−z)^{1/2} has a half-step phase related to the classical Kadets boundary examples. Here exp(z/4) gives a nonconstant phase modulation, and we directly prove both the all-subsets completeness statement and the closed-span failure (not just failure of a Riesz bound for a halfline). Exact-phrase/paper-title and halfline Hardy/Toeplitz searches did not locate a prior answer at this scope. The completeness step uses standard Fourier orthogonality, and the Hardy argument is elementary; no exhaustive priority or peer-review claim is made.
