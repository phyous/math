# Testing the proposed coefficients at fixed Kerr spin

[Review note](../output/pdf/Kerr-review.pdf) · [Recovered fractions](reconstructed.json) · [Leading terms](../family/leading.json) · [Horizon argument](../fixedproof/fixed-spin.md) · [Quartic extension](../fixedproof/extension.md) · [Precession calculation](../soft/README.md)

## What was tested

The earlier rational mode program uses a projection onto leading powers of spin. The C++ runs here instead keep the spin fixed through the angular, radial and geodesic problems and the full flux sum. The worker inputs were just the C++ files, a Python driver and a scheduler ignore file. They contained no proposed expression for the answer, no projected moments and no literature tables. The implementation was written with knowledge of the predictions. This is a separate internal calculation, not a blind external replication.

Two kinds of results should be distinguished.

* For the 9.5PN and 11.5PN angular terms we reconstruct rational numbers from finite fields, then compare to the proposed functions. The analytical interpolation bounds for these cases are discussed in the two horizon notes. At 9.5PN all six extra coefficients through e³² agree. At 11.5PN all twelve coefficients through e²² agree including the circular zero.
* For the later terms we compare the predicted rational numbers **modulo each prime**. No claim of unique rational recovery is made here. We test the interpolation degrees using extra points. The subsequent [analytical supplement](../publication/bounds/README.md) proposes a derivation of these bounds under explicit matching assumptions. The tests also cannot exclude a shared systematic error in the source, the special-function convention or the PN expansion.

## What each worker computes

The five directories are frozen versions of the fixed-spin solver, each matching the hashes in its result files. The newest two add the low-eccentricity transition tests. Each output row is the coefficient of a relative power of v, in increasing order from zero, in the flux with the Newtonian prefactor divided out. Its entries run over increasing even powers of e, also from zero. All arithmetic in a worker is modulo the indicated prime.

1. Use a rational parameter \(t\), with \(q=2t/(1+t^2)\), \(\kappa=(t^2-1)/(1+t^2)\). Every input comes from a subextremal rational point with \(|t|>1\). A modular square root of minus one represents \(i\). Conjugation is effected in the equations by changing its sign before evaluation.
2. In each directory, jet.hpp implements Laurent series and the angular eigenproblem expanded in the spin-weighted spherical basis. mst.hpp solves the minimal recurrence in both directions, including the integer-index resonances and the central equation for \(\nu\). It forms the two matching sums and their ratio, shifting the gamma functions to unit real argument. A common incident phase of modulus one is immaterial.
3. kernel.hpp combines the two radial branches to the order needed, including the incident-wave denominator. The kernel is represented by powers of \(X=\omega r\), \(Y=M/r\), \(\log r\) and \(\log|\omega|\) in units \(M=1\). A term with powers \(X^iY^j\) has minimum velocity order \(i+2j\). Negative powers must cancel. The solver requires unit leading normalization and zero residual of the radial equation through the working order for each included angular mode. A homogeneous residual alone cannot certify the boundary conditions.
4. orbit.hpp constructs the turning-point solution, periods and integrated phases. The variables \(h=e\exp(i\chi), k=e\exp(-i\chi)\) have separate cutoffs. flux.hpp contracts the three pieces of the point source against the radial function and its derivatives. For the coefficient through \(e^{2d}\) it suffices to retain both indices through d and \(|n|\le d\). For the angular flux sum over \(m>0\) with the partner included. For energy the factor m is replaced by the scaled frequency and \(m=0,n>0\) also contributes. For \(m+n=0\), factor out the extra \(v^2\) before taking the frequency log when it can contribute. The runs at orders 19, 23, 41 and 45 include multipoles through 11, 13, 22 and 24.
5. A spin pair uses the **same formal values** for the bare special functions on either side. These values are algebraic probes after applying the functional identities, not the values of the functions evaluated at the rational spins. In particular the explicit spin coefficient is different from the Taylor coefficient obtained by differentiating all the special functions at zero spin. Preserving the rational series from orbital and frequency logarithms is essential.

### Substitutions and controls

Probes 0–2 set \(\pi,\gamma,\zeta\) and the constant logarithms to zero, with zero, real and complex polygamma assignments respectively. Probes 3–8 use \(\pi=13,\gamma=17,\zeta(3)=19,\zeta(5)=31,\log\kappa=23\) and \(\log r_0=35+r_0\) for each integer prime \(r_0\). Use multiplicativity for composite arguments. The log of the orbital parameter p is zero for probes 3–5 and 29 from probe 6 onward. Probes 9–14 set \(\pi=0\) again, retain the other active symbols and supply higher odd zeta values. For probes 3–14 the real and imaginary parts of the order-j polygamma at \(1+imq/\kappa\) for \(m>0\) are assigned \(b+11(j+1)+m^2\) and \(b+7(j+1)+m\), where b is the probe number. The axisymmetric case uses the gamma expansion at unity.

The restricted parser in [reference.py](reference.py) verifies file digests and interprets the authors' algebraic series in the same ring. Comparisons extend to \(v^{19}\) in the first six batches and \(v^{20}\) thereafter. The count includes zeros and repeated evaluations of the same published formula. There are 88,488 angular and 22,596 energy comparisons, including 67,320 in the first nine batches. Probes and input points are deterministic, and the test assignments are correlated. These totals must not be converted into a confidence level.

## Extraction and falsification tests

For the \(q^s v^{2s+1}\) test use \((s,b)=(9,2),(11,4)\), with b now denoting the denominator exponent. After summation [recover.py](recover.py) interpolates
\[
 \kappa^b\frac{F(q)-F(-q)}{2q}
\]
in \(\kappa\), degree at most \(s+b-1\). Multiply the top coefficient by \((-1)^{(s-1)/2}\). Eleven or fifteen pairs determine the interpolant and four or five additional pairs test it. A second interpolation in [check.py](check.py) uses \((1+t^2)^s(t^2-1)^bF(t)\) directly. Its degree is at most \(2(s+b)\). Evaluating at \(t=i\) eliminates the lower powers. This second route shares the degree assumption. The Chinese remainder theorem and the Euclidean algorithm yield a rational with numerator and denominator bounded by \(\lfloor\sqrt{\prod p_i/2}\rfloor\). Uniqueness holds in this box. An actual coefficient outside the box could alias a smaller one. No coefficients from the conjecture enter the reconstruction.

[transition.py](transition.py) uses both parities for the two later runs. It checks degrees at each order j up to the cap \(\max(\lfloor j/2\rfloor,j-T)\), with \(T=20,22\) for angular momentum and energy respectively. It checks the claimed leading coefficients with two choices of denominator padding, 10 and 12. The padding is motivated by the inverse powers of \(\kappa\) carried by frequency shifts in the response. Each shift costs at least three velocity powers, and the first bare response at \(\ell=2\) costs 13. This argument motivates the fit and does not independently establish its generality. There are at least five unused pairs even at the highest tested order with the wider padding. The finite tests do not establish the all-order theorem.

For the decisive comparison [ablate.py](ablate.py) reruns only \((2,2,-2)\) and its partner in field 998244353 with the positive v powers in the frequency logarithm set to zero. The frequency, phase, derivatives, constant and purely eccentric logs remain in place. Subtract the modified result from the original single mode, then compare the change at the three transition powers to the combined prediction minus the separately computed local contribution. The difference vanishes below the onset in eccentricity, appears at \(e^4\), and explains the whole new earlier term at the last power. At the first two powers the ordinary contribution of this individual mode need not vanish. The isolated mode itself is not the correction there.

## Reproduction

From this directory with Python, uv and a C++17 compiler, use the commands below. The first two commands verify stored data and need no fleet. The replay program takes the desired probe numbers or defaults to all fifteen. It obtains only the run parameters from the archive, computes in a temporary directory and compares all output residues. The C++ builds and runs are CPU intensive. The last command repeats the two single-mode ablations and checks the saved results.

    python3 check.py
    uv run --no-project --with python-flint==0.9.0 python transition.py
    python3 replay.py 0 --workers 4
    python3 replay.py --workers 4
    python3 ablate.py

The exact compile command, node values, timings and source hashes are in each result file. Sample keys use alternating \(+t,-t\) for consecutive positive integers. For example, to start the first run independently of any results, from the solver directory run the following command with an unused output filename.

    python3 sweep.py 998244353 0 --workers 4 --count 30 --half 13 --shift 0 --output fresh.json

## Archived runs

The raw solver outputs are included in the results directory. The two single-mode controls are [angular](results/nolog.json) and [energy](results/nologE.json). The command, formal substitution index, timing and source hashes are recorded with each complete sweep. Local scheduler metadata is omitted.
