# A finite transport density at two singular energies of the nearest-neighbor hyperkagome lattice

**Working result, 29 December 2026.** This is an exact calculation for an ideal Bloch Hamiltonian. The novelty of the formulas and the proof need independent review. No transport measurement, scattering lifetime or many-body calculation is implied. The successful route uses an elementary specialization of the determinant of Nasr and Maillard. It does not depend on their modular parametrization, Lean, or any newly claimed Langlands result.

## Statement

Use a conventional cubic cell, positive adjacency hopping, zero on-site potential and one spin. Set the hopping, cell side and ℏ to one. Wavevectors run over a torus of period 2π in each coordinate. For the twelve Bloch eigenvalues λⱼ, define the per-site density of states ρ and the per-site intraband transport density T by

$$
(\rho,T_{ab})(E)=\frac{1}{12}\sum_{j=1}^{12}\int_{\mathbb T^3}
(1,\partial_a\lambda_j\,\partial_b\lambda_j)
\delta(E-\lambda_j)\,\frac{d^3k}{(2\pi)^3}.
$$

Interpret these as pushforwards from ordinary volume. Almost-everywhere branch derivatives suffice. At a singular energy report the continuous representative for the weighted density. The spectrum as a multiset is invariant under independent coordinate reflections and permutations. Thus T is scalar, with each diagonal element denoted by τ. The four flat bands at −2 contribute to ρ only.

For the dispersive part the exact reflection E↦2−E preserves both densities. The result at E=2 therefore determines the result at zero. With ε→0 from either side,

$$
\rho(2+\varepsilon)=\frac{1}{\pi^2}\log\frac1{|\varepsilon|}+O(1),
\quad
\tau(2+\varepsilon)=\frac{\log(4/3)}{4\pi^2}
 - \frac{\varepsilon}{12\pi^2}\log\frac1{|\varepsilon|}+O(|\varepsilon|).
$$

At zero replace ε by −ε in the right sides. In particular τ(0)=τ(2)≈0.007287072023374. A large number of states sit near these energies, but states near the saddle lines move slowly. The logarithm survives in the slope of the weighted density. The unweighted singularity and the finite value belong to different observables.

## Source and factorization

See [Varma & Monien, Eqs. 16–17](https://arxiv.org/abs/1211.5666), [Nasr & Maillard, Eq. 35](https://arxiv.org/pdf/2608.28141v3#page=23) and [Arsenault & Tremblay, Eq. 7 for the transport convention](https://arxiv.org/pdf/1305.6999#page=2). For the related K₄ lattice see [Tsuchiizu, Fig. 3 and discussion](https://arxiv.org/abs/1609.09762). The K₄ work discusses enhanced density at ±1. We make no priority claim about locating the singularities.

Write s=E−1, x=2cos(k₁/2), y=2cos(k₂/2), z=2cos(k₃/2). Then

$$
\det(EI-H)=(E+2)^4 D(s,x,y,z)D(s,x,y,-z),\quad
D=(s^2-3)^2-x^2-y^2-z^2-sxyz.
$$

The half-angle signs are a local choice. Translating a momentum by 2π can permute the factors. Their product is single valued. The factorization immediately gives the reflection symmetry. The script verify.py proves this identity independently from the 24 undirected hopping bonds by exact Laurent expansion with integer arithmetic.

## Evaluation of the finite value

Put A=k₁/2, B=k₂/2. At s=1 the equation D=0 becomes 4−x²−y²−z²−xyz=0, with roots z=−2cos(A±B). Including the sign-reversed factor gives four generic intersections k₃=±k₁±k₂ modulo 2π at fixed transverse momentum. The exceptional projections form a set of area zero.

The component of the velocity along the third axis has magnitude

$$
f(A,\pm B)=\frac{|\sin A\sin B\sin(A\pm B)|}
{\sin^2 A+\sin^2 B+\sin^2(A\pm B)}.
$$

Indeed at z=−2cos(A±B) one has |D_z|=4|sin A sin B|, |dz/dk₃|=|sin(A±B)|, and |D_s|=8(1−cos A cos B cos(A±B)). The elementary double-angle identity reduces the ratio to f. Each graph is a plane, so all three velocity components have the same magnitude on it.

Coarea in k₃ cancels one power of the velocity. For fixed k₁,k₂ there are at most four intersections counting multiplicity at any nearby energy, since the determinant is a quadratic in cos k₃ with nonzero leading coefficient. The entries of the velocity are uniformly bounded by the operator norm of the derivative of the finite Bloch matrix. The sum of absolute speeds over the roots is bounded and converges for almost every transverse momentum by simplicity. Dominated convergence proves that the weighted coarea formula has a continuous limit. In contrast the plain DOS counts inverse speeds.

Average over a period of each transverse momentum. Both signs give the same average by reflection. The resulting value is

$$
\tau(2)=\frac{1}{6\pi}J,\qquad
J=\frac{1}{\pi^2}\int_0^\pi\int_0^\pi f(A,B)\,dA\,dB.
$$

Set X=cot A and Y=cot B. Then f=|X+Y|/[2(1+X²+XY+Y²)], with measure dX dY/[(1+X²)(1+Y²)]. Put p=X+Y, q=X−Y. The Jacobian 1/2 cancels the doubling from p↦−p, giving

$$
J=\frac{32}{\pi^2}\int_0^\infty p\,dp\int_{-\infty}^{\infty}
\frac{dq}{((q+p)^2+4)((q-p)^2+4)(q^2+4+3p^2)}.
$$

For p>0 the upper poles are ±p+2i and i√(4+3p²). Their residues yield the inner integral

$$
\frac{\pi}{16p^2(1+p^2)}\left(\frac{p^2-2}{p^2+4}+\frac1{\sqrt{4+3p^2}}\right).
$$

With t=p² and u=√(4+3t), πJ equals the integral of [(t−2)/(t+4)+1/u]/[t(t+1)] over t>0. A primitive is

$$
\log(t+1)-\tfrac12\log[t(t+4)]+
\tfrac12\log\frac{u-2}{u+2}-\log\frac{u-1}{u+1}.
$$

The exponential of twice this primitive has limits 27/64 at zero and 1 at infinity. Thus πJ=(3/2)log(4/3), proving the value stated above. All cancellations are made before taking endpoints. The absolute-velocity density with one power of |v₃| in place of v₃² has limit 1/(6π) by the same root count.

## Logarithmic coefficients

The identity enabling a local calculation is

$$
\tau'(E)=\frac{1}{36}\sum_j\int (\Delta_k\lambda_j)\,
\delta(E-\lambda_j)\frac{d^3k}{(2\pi)^3}.
$$

Test against a smooth compactly supported energy function near 2 and integrate by parts in momentum. Away from the origin the relevant bands can be labeled analytically in each chart, including crossings between opposite factors. The sum over labels is well defined on overlaps. At the origin excise a small ball. Its boundary term goes to zero by bounded velocities. The Laplacians are locally integrable by the expansions below.

The only points on D=0 at s=1 at which D_s vanishes have |x|=|y|=|z|=2, hence k=0 on the torus. If all three half-angle sines are nonzero, stationarity would imply 2x=−yz and its cyclic counterparts. The only possibilities are the zero triple, which is not on the surface, or all magnitudes 2. If one sine is zero, say k₁=0, the surface equation reduces to −(y±z)²=0. This gives six closed saddle lines kᵢ=0, kⱼ=±kₖ, with multiplicity understood on analytic sheets. At a crossing of the two sign factors away from the origin, each contributes separately.

Use u=kᵢ, v=kⱼ∓kₖ, t=kⱼ along a line. This choice has unit Jacobian. For t away from zero, a Taylor expansion of the proper sign factor gives

$$
\lambda-2=\tfrac18(u^2-v^2)+O((|u|+|v|)^3),\qquad
\Delta_k\lambda=-\tfrac14\quad\text{on the line}.
$$

One check of the quadratic form is the pair of planar zero sets v=±u. At u=0 the factor itself is −sin²(t/2)v²+O(v³) and its energy derivative is −8sin²(t/2). The physical Laplacian sees the v derivative twice because v involves two coordinates.

A smooth weighted transverse integral of δ(ε−(u²−v²)/8) has coefficient 8 times the weight at the origin in front of log(1/|ε|). To see this set a=u+v, b=u−v. The area element becomes da db/2 and the delta factor sets b=8ε/a. Both signs of a contribute 4log(1/|ε|). For a smooth weight its deviation from the central value is O(|a|+|b|), giving a bounded integrated remainder. The Morse lemma with parameters handles the higher terms using coordinates tangent to the identity. This computes the coefficients everywhere on the six lines except for their common point, addressed next.

### The triple crossing at the origin

Let k=rω with |ω|=1, use the factor with **positive** sxyz and insert s=1+rw. Dividing by r³ extends smoothly to r=0 and gives

$$
4w^3-w+r(w^4+q(\omega))+O(r^2),\qquad
q(\omega)=\frac{1-2\sum_i\omega_i^4}{16}.
$$

The roots at r=0 are simple and uniformly separated. Thus the three sheets consist of two cones λ−2=r(±1/2+O(r)) and a middle branch λ−2=r²g(r,ω) with g smooth and g(0,ω)=q(ω). For either cone the radial derivative is bounded away from zero and Δλ=O(1/r). Its DOS and Laplacian-weighted densities contribute O(ε²) and O(|ε|), respectively. For the middle branch Δλ is smooth on the blown-up domain [0,R)×S². This follows from the spherical-coordinate decomposition of the three-dimensional Laplacian.

The only critical zeros of q are the twelve signed permutations of (1,1,0)/√2. Lagrange multipliers force all nonzero coordinate magnitudes equal and q=0 then forces precisely two nonzero coordinates. The tangent Hessian has opposite nonzero signs in the in-plane and out-of-plane directions. These saddles remain exactly at the same angles for all small r, since the straight saddle lines persist and the implicit function theorem gives uniqueness. There are no other critical points near g=0.

For precision, split a ball with a smooth radial cutoff and an angular partition into |g| near zero and the complement. On the complement solve radially using |∂ᵣ(r²g)|≥c r for small r. This contributes O(√|ε|) for either bounded weight. Near g=0 the angular coarea integral at fixed r has delta argument ε/r²−g, as the r² Jacobian cancels the delta scaling. By uniform Morse coordinates (and regular coordinates elsewhere), for |ε|/r² small this integral has form

$$
C(r)\log(r^2/|\varepsilon|)+O(1).
$$

The error is uniform to r=0 by smoothness and nondegeneracy. Take the angular cutoff inside a small fixed interval about zero. In the remaining range |ε|/r² bounded away from zero the angular coarea is uniformly bounded or vanishes. The coefficient C(r) stays bounded and equals the same transverse line coefficient already calculated for every r>0, with the along-line measure |dt|=dr/√2 per ray. This identification also follows by using (u,v,r) in place of (u,v,t) at each positive radius and noting that the transverse Hessian is unchanged, with volume Jacobian 1/√2 at the ray. Integrating over r adds exactly the line coefficients. The log r term is integrable and the omitted interval r=O(√|ε|) cannot change the coefficient or produce an unbounded remainder.

Together the six lines therefore give the ordinary DOS log coefficient 6·2π·8/[12(2π)³]=1/π². The trace-averaged Laplacian weight is −1/12 on every line. This gives −1/(12π²) for the log coefficient of τ′. Integrating at the continuous value yields the asserted expansion.

## Reproduction

Use Python 3.12 with NumPy and SymPy, or run

```sh
uv run --python 3.12 verify.py
uv run --python 3.12 cusp.py
```

The [authors’ lattice data](https://github.com/bryannasr4-gif/hyperkagome-lgf/blob/main/numerics/lattice.pkl) have Git blob ID 1967a83444836bcc92e10fd66912d9dcaffd62ed. The fixture bonds.json keeps (i,j,a,b,c) for i<j. Set Hᵢⱼ=exp(i(a k₁+b k₂+c k₃)) and fill its conjugate entry. No site positions are required for band slopes. The original source is MIT-licensed, see SOURCE-LICENSE.

* verify.py proves the exact 210-coefficient determinant identity, residue reduction and endpoint constants. It recovers 800 generic intersections by numerical determinant interpolation over the third coordinate, with largest root error below 4×10⁻¹³. It then evaluates the original Hamiltonian and Hellmann–Feynman derivatives on the analytically predicted sheets. The 16- and 24-point orders give the proposed constant to absolute error below 10⁻¹⁷ at both energies. This is a numerical consistency check with a different velocity computation.
* cusp.py evaluates the projected coarea off the singularity, without using the proposed central value. For each x,y it solves the quadratic for z in D and integrates the absolute speed and inverse speed in the third direction. The last two dyadic offsets 0.000625 and 0.0003125 give slopes 0.1006053 for the symmetric DOS and −0.0084527 for the symmetric difference quotient of τ, against 0.1013212 and −0.0084434 predicted in the limit. The quadrature is a diagnostic, not an interval proof.

These calculations establish special-energy values and leading behavior only. They give neither the full energy-dependent transport function nor the exact conductivity of an interacting material. In particular, a velocity-squared sum omits all interband terms. A comparison to measured transport needs an independent physical model.

Further consequences and a separate whole-grid diagonalization are in [filling.md](filling.md). Run `uv run --python 3.12 filling.py` for the finite-grid counts.


See [the center supplement](center.md) for exact values of the DOS and transport density at E=1 and a check using the projected velocity operator at a degeneracy.

## What happened to the differential-equation hypothesis?

The same scalar operator cannot simply be reused. Define the weighted Stieltjes transform Gᵥ(z)=∫τ(E)/(z−E)dE, and set F(t)=sGᵥ(1+s) for s positive on the real branch, t=s⁻². If the unmodified equation M F′=0 of [Nasr and Maillard, Eqs. 6–8](https://arxiv.org/pdf/2608.28141v3#page=6) held, the boundary jump of F would be proportional to sτ(1+s). The two analytic continuations to a subinterval beside t=1 solve the same real equation there, so the derivative of their difference must solve M. Its behavior by the local result above is a nonzero pure leading logarithm, with bounded remainder. The regular singular exponents of M there are −1, −1/2 and 1/2. A Frobenius basis thus permits power divergences and a subleading resonant logarithm but no solution with a leading logarithm at power zero. This rules out the direct substitution. It leaves open transformed equations and different modular descriptions.

## Limits of the prior-art check

Targeted arXiv searches for hyperkagome, hyper-kagome, hyperoctagon, K₄ crystal, transport function, and related author searches were supplemented by Crossref and INSPIRE. OpenAlex was rate limited. In addition to the sources above, [Udagawa and Motome](https://arxiv.org/abs/1002.3693) discuss DOS singularities in the Hubbard context, and [Yoshida et al.](https://arxiv.org/abs/2601.13011) study topological features of the K₄ crystal. We found no explicit matching special-energy transport value or pair of logarithmic coefficients in this targeted review. That does not certify novelty. The singularities, related K₄ band fillings and determinant structure have clear antecedents.
