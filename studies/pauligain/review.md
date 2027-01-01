## Adversarial review, 1 January 2027

### Scope and priority

* [Fawzi, Oufkir and Salzmann](https://doi.org/10.1103/qd1c-1fk9), Proposition 4 and equation (111), bracket the Haar state copy cost by bounds with a logarithmic gap. Their [arXiv version](https://arxiv.org/abs/2409.04189v1), §5.1, gives the same comparison. Our contribution is the two-sided rate including the transition as accuracy increases, a proof for constrained channel alternatives and the physical sensitivity bounds. The neighboring explicit worst-case target question stays open here.
* [Savadatti and Zhang](https://arxiv.org/abs/2611.27724v1), Theorems 2–4 and §VIII, already identify the linear channel baseline, strict-gain criterion and numerical Haar examples. [Chen](https://github.com/OpenRSI-Foundation/physics-commons/issues/8454) addresses the separate two-qubit conjecture. [EDGE](https://github.com/LUOLINGc325/EDGE-Public/blob/main/papers/pauli-coordinate-certificates-20261124/paper.md) gives structured separations. The new Haar result quantifies the optimized physical loss in large dimensions.
* [Acharya et al.](https://arxiv.org/abs/2609.35547v2), Theorem 1, allow all individual qubit outcomes. The transcript tested here records only one binary sign per query. Extra outcomes may invalidate the information bound.
* Last priority screen on 1 January 2027 included arXiv, Crossref, DataCite including Zenodo, Physics Commons, EDGE and recent open research indexes including HexagonMath and RStation. Search terms included direct fidelity estimation, Haar fidelity, Pauli sampling, smoothed Pauli norms, Pauli certificates and witness gain, with primary identifiers and author names. No matching all-accuracy result was located. Delayed indexing, other terminology or unpublished work may affect priority.

### Failure modes tested

* Treating the Pauli coefficients as independent loses a term of leading order in the fourth moment. The inverse Gram calculation needs both the common four-cycle and each split with its negative sign. The standard-library check finds 18 nonzero split contributions in 42 cases and verifies the normalized leading equality by direct convolution. It also exhibits failure with paired repetitions in both registers. Such quadruples are covered separately by the crude bound.
* A fourth-moment bound alone controls operator error at low accuracy. At high accuracy the proof pays for the large residual eigenvalues separately and uses (17) to bound their measured cost. The logarithm may be bounded, in which case using the target itself avoids the odd-degree cutoff.
* State trace normalization alone is insufficient for the channel lower bound. Centering the odd polynomial removes the full leading four-block term in (19), including the split terms. The non-scalar remainder in the marginal is retained through (20)–(26). The final added matrix is positive and gives the exact marginal. The channel bound would have a dimensional loss if one used just the global Frobenius norm.
* The lower pair is uniformly full rank, ensuring the adaptive relative-entropy calculation has a fixed denominator. Randomized measurement choice adds no divergence conditional on a common history. The concentration events are finite intersections independent of the requested precision and confidence.
* The eight Lean statements check only the discrete and algebraic steps listed in §8. Analytic remainder estimates and Haar integrals remain paper proofs. The Python contractions and Taylor checks are finite exact arithmetic. Matrix simulations use floating point. The optional table illustrates one feasible cubic family and cannot certify optimality or the asymptotic slope.

## Separate review and exact character check

A separate derivation before comparing proof plans led to the same odd-power estimator and the same logarithm in the proposed sample cost. That attempt left the finest precisions and the channel constraint open. I checked those arguments on reading the manuscript. The spectral correction uses the sum of fourth powers divided by the squared threshold. Bounding the full Frobenius error alone loses the improvement. The hard pair uses a common positive envelope. Both its marginal and the trace-free difference are needed. In particular multiplying a trace-norm bound by the channel dimension would not give (26).

The audit of (8) tracked permutations splitting a length-four cycle into two pairs. The minus sign comes from the inverse Gram matrix. Ignoring these terms changes the leading answer for a repeated first-register label. In (19) the all-distinct second-register case loses its leading term because of $b(f)=0$. Repeated labels need two smaller counts, including the case of a repeated row. The adaptive lower bound concerns a history of one-bit products. Retaining individual outcomes of a full basis would change that statistical experiment.

The [second arithmetic test](challenge.py) uses Schur characters with no path expansion of the inverse Gram matrix. Take the same balanced diagonal Pauli $A$ in all four factors. Let $B=\sum t_i B_i$ for the four commuting diagonal strings with labels $001,010,100,111$ on three qubits, padded by identities. To extract the normalized mixed moment take the monomial of degrees $r_i$ in
$$
 \mathbb E(\operatorname{Tr}AUBU^\dagger)^m
 =\sum_{\lambda\vdash m}f^\lambda
 \frac{s_\lambda(A)s_\lambda(B)}{s_\lambda(I_d)} .
$$
Here $s_\lambda$ is a Schur polynomial and $f^\lambda$ counts standard tableaux. Decompose the tensor power as in Schur–Weyl duality. Haar averaging on each irreducible replaces the second operator by its trace divided by its dimension. This gives the displayed identity. The hook and content formulas give $f^\lambda/s_\lambda(I_d)=m!/\prod_{(i,j)\in\lambda}(d+j-i)$. The script computes the character coefficients by antisymmetric polynomial expansion. For states the squared coordinate moduli have Dirichlet law, so the unscaled moment of the diagonal observable is $m! h_m(B)/(D(D+1)\cdots(D+m-1))$ with $h_m$ the complete homogeneous symmetric polynomial.

For all twelve unordered positive odd quadruples through total degree twelve, the leading channel coefficient of $d^{-2}$ in $J$ is exactly $-6$. The state coefficient of $D^{-1}$ is $+6$. The mixed powers $(3,3,3,3)$ give channel values of $d^2 J$ near $-5.30198,-5.95418,-5.99713,-5.99999$ at $d=16,64,256,4096$. These are checks of the signs and multiplicities in selected configurations. The analytic proof is required for general labels, growing powers, concentration and both uniform rates.

## Further source check, January 1, 2027

The unsmoothed coefficient sum is a known quantity from the stabilizer literature. We checked the omitted identity and the vanishing channel terms. The pure-state Haar formula gives the leading mean by one integral. A normalized Choi vector drawn from a Haar unitary does not have the unrestricted Haar-vector distribution. The primary comparison concerns the logarithmic improvement with approximation and the matching lower bound against valid physical alternatives.
