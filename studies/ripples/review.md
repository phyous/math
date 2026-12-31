## What was challenged

The closest result is Xin Guan's [Journal of Fluid Mechanics study](https://doi.org/10.1017/jfm.2026.11815), especially (3.32), (4.8), (4.11) and Fig. 26. It gives the first geometry and three of four anticipated mixed sign combinations. We compared the journal text to the [preprint](https://arxiv.org/abs/2512.11191v2) and searched for standing gravity-capillary resonances, mixed Wilton ripples and three-wave bifurcations. Nearby work on traveling waves or linear resonance alone does not establish the sign, isolation and continuation claims here. Earlier normal-form computations for exactly this geometry could weaken the novelty. This is an internal comparison, with no claim of priority or outside review.

* A fourth sign combination might be impossible if there is even one extra exactly resonant mode. Degree-eight irreducibility and a comparison of both ends of the polynomial exclude all other rational harmonics, including modes with either spatial index zero. The modular check exhausts all lower-degree monic divisors through degree four. The exact polynomial root is selected by strict endpoint signs and positive scales.
* An incorrect cubic coefficient could produce the right ratios but a wrong frequency. A sparse expansion of both original boundary conditions, independent of the cubic action calculation, cancels all 24 signed solvability defects per example below $1.5\times10^{-17}$. Nonlinear Fourier iteration and direct off-grid residuals test the negative-negative orientation. The solver uses floating point. Its projected tolerance supplies no infinite-dimensional existence theorem.
* Merely rounding the displayed wavevectors breaks exact commensurability. Restricting the point height and the fundamental coefficient to positive values rules out the fourth sign near zero. A half-period shift also relates signed continuations. Counting a new physically inequivalent family on that basis would overstate the result. We have no record of which restrictions the earlier author imposed in every run.

The paper proves the amplitude expansion formally and establishes local existence in each fixed paired projection. A shrinking radius of convergence with projection size, small divisors at positive amplitude or instability could all matter for a real experiment. The Lean file checks algebraic identities only.


## Additional check before inclusion

Checked the reported missing pair of signs against Guan’s text adjoining Figure 26. The defining polynomial fixes both coefficients through its highest and lowest pairs of powers. The reduced Jacobian is nonsingular. A half-period translation reverses the fundamental, so a claim of four physically distinct new families would be excessive.

## Reassessment · 31 December 2026

The missing sign continues a branch Guan had already computed. The result explains how the choice of coordinates can hide it. It adds no physically distinct family.

Translating the negative-negative orientation at positive fundamental amplitude maps it into the positive-negative orientation at negative amplitude. The local identification concerns the formal expansion and the stated truncations. A full-system existence or stability theorem would require control of small divisors.
