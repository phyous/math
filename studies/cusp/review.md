# Review of the cusp transition

**Scope.** Treat the full squarefree statement as conditional. An exact threshold state would change the conclusion even if the weak Selberg inequality were available. The comparison between asymptotic size and strict gap runs in both directions. It does not imply general Langlands reciprocity.

## Closest work checked

* [Ercolani, Sigal and Zhang](https://arxiv.org/abs/2203.14179), Theorems 1.1 and 1.2, Corollary 1.6 and Remark 10, give an important magnetic comparison. The branch, bundle and eigenfunction hypotheses matter. They cannot supply the prefactor for the real scalar continuum-onset problem.
* [Berestycki, Berestycki and Schweinsberg](https://arxiv.org/abs/1009.0406), Theorems 1 and 2, already give a translated critical front in a half-line problem. We checked this specifically because the same inverse square root and factor of pi occur. The proposed contribution is how the central scattering data couple several fronts, with an exact optimum and arithmetic equivalence.
* [Müller](https://arxiv.org/abs/math/0703340), Theorem 0.2 and [Balkenhol](https://arxiv.org/abs/2303.10424), §2, address the linear cutoff. [Booker, Lee and Strömbergsson](https://arxiv.org/abs/1803.06016), Theorem 1.1 and §5, have known small-level spectral checks. We give a short nodal proof for level two to include equality.
* Additional title and abstract searches covered nonlinear bifurcation from the essential spectrum, Allen–Cahn on cusped and hyperbolic surfaces, and automorphic Ginzburg–Landau equations. Priority remains open to independent literature review.

## Attempts to break the proof

1. Counting the zero of the constant term at spectral parameter zero as an eigenvalue would kill the cutoff estimate. The whole series vanishes there. The spectral lower bound and absence of an actual eigenfunction exclude equality for an attained Rayleigh minimum. Nonzero roots were checked against direct matrix inversion.
2. Tightness of the unscaled functions would not imply tightness after multiplication by the large exponential. The proof uses a separate lifted disk bound on the inner half, a circle variation estimate beyond it, and a weighted forced equation for the mean. Keeping the quartic energy in that argument prevents a lost power of the small parameter.
3. A single symmetry constraint does not impose the all-negative character. We compare to the separately constrained minimum, use equality in both convexity and spectral bounds and claim the selected signs only in the limit. At level six, the two odd-at-two branches have distinct phase shifts.
4. The direct energy integral checks the fourth-power cancellation and normalization at five lengths. A trial interval half as long has the wrong sign. The front calculation varied mesh and starting displacement and checked its fourth integral as well as its left-tail intercept.
5. A cusp eigenfunction at equality cannot be excluded by the lower bound alone. Both a conductor match and a determinant match are needed to rule it out in the conditional branch. The proof at level two bypasses that assumption.

The numerical controls do not solve the nonlinear equation on the whole surface. The precise assumptions on the classical interpretation of the release are explicit in the manuscript. No complete Lean formalization or independent peer review is claimed.


## Additional check before inclusion

A second internal proof review recalculated the phase derivative, sign choice, sine-trial integral, scaled fourth-power compactness, limit pairing and derivative of the optimum. We checked the lift to the three-punctured sphere and the converse using old functions at higher level. The overall sign is chosen separately for each minimizer. All claims about the full family retain the two arithmetic assumptions.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper again and an adjudication compared them. The adjudication went through the two steps that earlier readers had left unchecked, that no scaled quartic energy is lost and that the pairing with the Eisenstein wave passes to the limit. It found no gap. Two points about presentation came up.

* The paper presented level two as the only unconditional case. That undersold it. A theorem of Huxley and Otal excludes cusp eigenvalues up to and including one quarter on surfaces of genus zero or one. It covers levels 6, 11, 14 and 15, and therefore 3, 5 and 7. Theorem 2 and the abstract now say so.
* Level two cannot test the sign rule, because its symmetry already forces opposite signs. We added level six, where two sign patterns compete. Two separate finite-element programs give a ratio of gains of 6.703 at the largest size, against a predicted limit of 6.705. A third program, written separately for the last check with spectral elements, reproduces every entry of the table to the printed digits.

The abstract now also credits the distance scale to Berestycki, Berestycki and Schweinsberg.

Still open. The law for every squarefree level needs strict exclusion of the eigenvalue one quarter, which remains conditional. One review reported a computer certificate of the spectral premise at 780 levels. It has not been rerun and the paper does not use it. The level-six computation is a floating-point check and does not certify a global minimum.
