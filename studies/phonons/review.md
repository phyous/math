## Adversarial review

The tempting bound $P+2$ is sufficient in every case with $P\ge5$, but it fails as a universal minimum. An orientable cycle already works at $N=35$, and one ternary split saves a wave at $N=63$. Transferring the same split to $N=45$ fails. A proof just testing standalone cycles would leave a gap because overlapping relations can cancel. The low-weight argument classifies every row with nonzero projection through the relevant order, even mixed rows, and exhibits a coefficient vector missed by the others.

The initial checking code had two defects. A row reduction reused stale pivot candidates after normalizing an integer row and failed the published $N=9$ count. The pair correction also needed division by two in the momentum sum. Both were corrected. The replay now matches all four odd-length entries of Comito, Lotriglia and Bustamante, Table 1, checks upper ranks to 101 and searches all reduced rows one order short at six distinct test lengths.

The closest earlier results are the cyclotomic classification in Bustamante et al., §§6, 7 and 11 and the five-wave invariant computation of Comito et al., §4.1. We found no matching sharp odd-length saturation rule in the FPUT resonance studies checked. The all-order dimension alone follows readily from existing frequency methods. A priority claim would require further checking of normal-form work under other terminology.

Admitting every signed resonance is deliberately more permissive than a specific Hamiltonian. A zero coefficient in an actual transformed chain may prevent saturation at the predicted order. The physical reading is a kinematic limit for exact resonances. Independent verification and coefficient calculations remain open.


## Additional check before inclusion

We checked that the prior paper singles out orders above five, that the signed indices can be oriented independently and that a cancelling pair can fix the momentum. We reviewed the special five-cycle split including the lower bound on q when it is a multiple of three. The order is the first complete one at or above six and refers to all resonances allowed by the equations. Vanishing physical coefficients would change the inference for a real chain.

## Second review, 31 December 2026

Two AI-assisted reviews checked the paper again. Both found the rule correct. A separate brute-force search agreed at the low orders it could reach, up to eight waves, for every odd length through 51 and for lengths 105, 147 and 165.

What the review found:

* The public summary did not say that the cutoff assumes nonzero interaction strengths. In a chain with only a quartic anharmonic term every odd-order process vanishes. The 49-particle ring then keeps its extra laws until at least 14 waves, not 9.
* The source asked how the count changes at every order. This paper gives the final count and the order at which it is reached.
* Lin, Zhang and Zhao (arXiv:2608.03180) report that exact resonances alone do not guarantee energy diffusion.

What changed: the abstract, the main text and the public summary state the assumption. We added the short argument for 14 waves, and a note that the nine-wave strengths are nonzero in two chains with a cubic term.

What is still open: the count at each order in between, whether 14 waves suffice for the quartic chain, interaction strengths at other lengths, and even lengths.
