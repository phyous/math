# Filling, a finite grid identity and a low-temperature consequence

Use the assumptions of [the main derivation](README.md). The filling ν is the occupied fraction of all twelve bands for one spin. Include the flat states at −2. The signs of energies refer to positive adjacency hopping.

## Exact fillings

[Tsuchiizu, Fig. 3 caption](https://arxiv.org/abs/1609.09762) gives related K₄ occupations 2/3 and 4/3 in a two-spin convention. The per-spin dispersive fractions 1/3 and 2/3 translate to 5/9 and 7/9 on adding the four flat states. The counting proof below also gives the finite-mesh correction.

For any k the four roots of each dispersive factor in s=E−1 have zero sum and sum of squares 12 by the polynomial coefficients. All are real by Hermiticity. Three roots greater than 1 would force a fourth below −3, contradicting that sum of squares. All roots at most 1 would force the boundary multiset (1,1,1,−3). Indeed, the four nonnegative numbers 1−sᵢ have sum 4 and sum of squares 16 in that case. Thus away from the Fermi planes the number above 1 in one factor is one or two, and equals 1+1{D(1)>0} by the sign of the monic polynomial at 1.

For uniform independent A,B,C in [0,π], write x=2cos A, y=2cos B, z=2cos C. The sign flip in D(s,x,y,−z) preserves the distribution. For D(1)>0 one needs

$$
-2\cos(A-B)<2\cos C<-2\cos(A+B).
$$

This interval has angular length 2min(A,B,π−A,π−B). The folded angles of A and B are independent uniform on [0,π/2]. Their minimum has mean π/6, so the success probability is 1/3. Hence the fraction above 2 is 2(1+1/3)/12=2/9. Adding the flat states for the reflected lower tail gives

$$
\nu(0)=5/9,\qquad \nu(2)=7/9.
$$

For a midpoint grid of m points per momentum axis, kᵢ=2π(jᵢ+1/2)/m with 0≤jᵢ<m, no sample lies on any Fermi plane because three signed half-integers cannot sum to an integer. The interval endpoints for C are integer multiples of π/m and therefore the midpoint count in C is exact. For fixed A,B its count equals 1+2min(j₁,j₂,m−1−j₁,m−1−j₂). Summing over the pair gives

$$
m^2+2\sum_{h=1}^{\lfloor(m-1)/2\rfloor}(m-2h)^2
=\frac{m^3+2m}{3}.
$$

Thus the exact finite-grid filling fractions are

$$
\nu_m(0)=5/9+1/(9m^2),\qquad \nu_m(2)=7/9-1/(9m^2).
$$

The included filling.py checks both identities using direct twelve-band diagonalization at 16 grid sizes, odd and even, through m=36.

## Conditional physics interpretation

The DOS and transport expansions imply that as a function of *filling*, the transport density has a finite derivative ±1/12, positive at 5/9 and negative at 7/9. Indeed near E=2,

$$
\nu(2+\varepsilon)-\nu(2)=\frac{\varepsilon}{\pi^2}\log(1/|\varepsilon|)+O(|\varepsilon|).
$$

Compare the coefficient with that of τ. This statement pertains to the band structure alone.

To translate to a thermoelectric response impose the additional approximation of an independent-particle Boltzmann law with a smooth positive relaxation time R depending only on energy. Use units k_B=|e|=1. Define the sign convention by S=−L₁/(T L₀), with

$$
L_j=\int_{\mathbb R} x^j \tau(\mu+x) R(\mu+x)
\frac{\mathrm{sech}^2(x/(2T))}{4T}\,dx.
$$

At chemical potential μ=2 this gives

$$
S(T)=\frac{\pi^2}{9\log(4/3)}T\log(1/T)+O(T).
$$

At μ=0 the leading sign is reversed. Substitute x=Tu in L₁. The constant term integrates to zero. The logarithmic cusp contributes −R(2)T²log(1/T)/36 since the scaled Fermi weight has second moment π²/3. Terms O(|x|) contribute O(T²), and L₀=R(2)τ(2)+O(T log(1/T)). The formula uses no differentiation at the singular energy.

The same leading result follows when filling is fixed at the indicated fraction. At the unshifted chemical potential, smooth Fermi occupation changes ν by O(T) because the leading even DOS singularity cancels against the odd difference between Fermi and step occupation. Uniformly for |μ−E_c|≤T, the derivative of thermally smeared ν in μ is asymptotic to π⁻² log(1/T). Monotonicity gives μ(T)−E_c=O(T/log(1/T)). Under such a shift the coefficient of log(1/T) in L₁ is unchanged by oddness of u times the scaled Fermi weight. The remaining integrals with logarithmic factors stay bounded after rescaling.

These are predictions of the explicitly assumed clean-band, relaxation-time model. They do not assert a specific behavior in an actual compound, where scattering may be singular, spin-orbit terms may matter and bands or occupations may differ.
