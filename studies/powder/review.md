# Review of the diffraction limits

**Closest results.** [Baake, Frettlöh and Grimm](https://arxiv.org/abs/math-ph/0610012) already give the radial lattice model. The [distinct-zero theorem](https://doi.org/10.4064/aa-83-3-271-281) is also established. Our contribution is a sharp stopping rule with explicit indistinguishable samples for the two arbitrary scale distributions, plus the link from the classical zero result to full identifiability and the sign changes in a forced fit. Searches included lattice-parameter distributions, microstrain inversion, inverse powder diffraction, radial Poisson sums, phase mixtures, and Mellin and Möbius inversion. We found no equivalent stopping rule for these two families. Searches can miss prior work, especially in crystallography.

**Tests to defeat the claims**

* Directly enumerate points in both integer lattices. Compare raw patterns before any inversion. All four families of pairs agree below the proposed cutoff and differ at it. The code checks 156 ranges including all three jumps and the value 2.49999. Removing the last observation defeats uniqueness. The certificate uses scaled integer coordinates for the entire families.
* Include signed differences, nonuniform weights, coincidences and atoms at both ends of each band. All 780 exact rational recoveries returned the initial inputs. Treating the inner boundary as closed in both bands would count some common atoms twice. The proof partitions those atoms explicitly.
* A standard finite-dimensional rank check would not establish uniqueness of continuous mixtures. The upper proof uses bounded linear operations on measures. Keeping only the jumps in the response would discard continuous data and invalidate the proof.
* Count multiplicity excess, rather than assuming the two Dirichlet functions have disjoint zeros or that their zeros are simple. Theorem 1 on page 273 in Bombieri and Perelli is exactly the needed statement. Their discussion confirms Fujii's density estimate. The oscillation proof also needs absence of positive real poles. Both short character series are sums of positive pair differences there.
* The conditional upper bound alone uses a Dirichlet Riemann hypothesis. A bound for a quotient cannot in general prove that hypothesis, because common zeros may cancel. The computation through 50,000 gives no direct evidence for an asymptotic exponent.

**Calibration risk.** The scan rule depends on measuring the whole interval in squared radius. Treating squared radius as angle, convolving with an unknown instrument response or assuming known total abundances can alter it. The model concerns distributions of lattice constants, not finite crystallite sizes.


## Additional check before inclusion

An additional reading checked closed endpoints, the false-fit oscillation argument and the precise zero theorem. Rechecking the next coefficient led to an extended fourth range below R = 5/2. The code and Lean checks were updated to include this boundary case. The inverse acts on arbitrary measures. Instrument response remains a separate problem.

## Reassessment · 31 December 2026

This is a scale-mixture question posed for an ideal model. The finite scan threshold is proved for a spacing range parameter below 5/2. The all-scales result applies a theorem of Bombieri and Perelli.

Baake, Frettlöh and Grimm give the radial data model. The revised calculations treat the older closed scan separately from uncertain positions with an edge where rings can disappear. The latter change in model matters. The fourteenth peak can lie exactly at the endpoint. A finite rational check proves the separator inequalities between every pair of breakpoints by constancy and tests the signed difference of the ambiguous samples. These bounds concern neither unknown backgrounds nor measured detector response.
