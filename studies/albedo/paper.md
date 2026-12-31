## Abstract

How much can the energy budgets of two planets differ if they look identical from Earth at every orbital phase and thermal wavelength? That reflected light can mislead was shown by Cowan, Fuentes and Haggard in 2013 [6]. Their edge-on, tidally locked planet has Bond albedo 0.25 and the reflected phase curve of a uniform planet with albedo 0.20. We find the sharp limit of this ambiguity, and we require the two thermal spectra to agree as well. The model has a fixed dayside seen edge-on, arbitrary local shortwave reflectivity, diffuse reflection and local blackbody reradiation. The largest possible difference in Bond albedo is between 12.99 and 13.00 percentage points. With only reflected light and total heat it is 13.37 points, so complete spectra remove only about 0.4 points of the ambiguity. Even if every patch reflects between 10% and 90% of incident light, we exhibit a gap above nine points. The full spectrum determines a distribution of temperatures at each longitude but loses their latitudes. Matching these distributions reduces the sharp global bound to a one-variable integral. This is an identifiability limit within an idealized radiation model.

## What does the telescope measure?

Bond albedo is the fraction of incident stellar power reflected back to space in all directions. A telescope samples a sequence of viewing directions. A bright patch near a planet's pole contributes less to that sequence than an equally bright patch near its equator.

Use the edge-on geometry of Cowan and Agol [1, §2.1]. Consider a synchronously rotating sphere on a circular orbit, zero obliquity, a pointlike star, and calibrated disk flux outside any occultation. We give the observer the entire unocculted phase curve, even at geometries an eclipse would hide. Write latitude $\theta$, longitude $\lambda$ measured from the substellar meridian, $x=\cos\theta$ and $s=(\cos\lambda)_+$. The incident power per surface area in suitable units is $xs$.

Let $A(\theta,\lambda)\in[0,1]$ be any measurable local shortwave reflectivity. Work in the ideal two-stream energy model with Lambert reflection of a fixed stellar spectrum, unit thermal emissivity, no heat transport, no storage and no internal power. The shortwave and thermal streams are treated separately. We do not model a single material's microscopic absorptance in overlapping spectral bands. Define

$$
 y=x(1-A),\qquad 0\le y\le x,\qquad T^4=sy .
$$

Up to fixed factors, the local reflected radiance is $s(x-y)$ and the outgoing thermal spectral radiance is $B_\nu(T)=\nu^3/(\exp(\nu/T)-1)$, set to zero at $T=0$. Constants are absorbed into units so the bolometric thermal power is $T^4$. Both streams vanish at night.

For either radiance $L$ let $\alpha$ be the subobserver longitude. The projected area and surface area factors give

$$
 F(\alpha)=\int_{-\pi}^{\pi}(\cos(\lambda-\alpha))_+J(\lambda)\,d\lambda,\quad
 J(\lambda)=\int_{-\pi/2}^{\pi/2}L(\theta,\lambda)x^2\,d\theta .
$$

The energy budget has a different weight. For the probability measure $d\mu=(2/\pi)x^2d\theta$ at fixed longitude, the absorbed fraction of the planet's total incident power is

$$
 1-A_B=\tfrac12\int_{-\pi/2}^{\pi/2}
       \cos\lambda\, \mathbb E_\mu[y/x]\,d\lambda.
$$

The outer weight integrates to one. Pole values are immaterial.

**The 2013 example.** Cowan, Fuentes and Haggard [6, §4.6 and Appendix B] take the map $A=\sin^2\theta$, with perfectly reflecting poles and a black equator. Its Bond albedo is $1/4$. Its reflected phase curve is that of a uniform planet with albedo $1/5$. They introduce it as the worst case and conclude that precision is no guarantee of accuracy. In our notation $y=x^3$ for their planet and $y=\tfrac45x$ for its uniform twin, and both have $\mathbb E_\mu y=\tfrac45\mathbb E_\mu x$. The ambiguity is therefore theirs. We ask how large it can become over all maps, and whether a full thermal spectrum removes it.

## A full spectrum still loses the latitude labels

**Lemma.** Two models give identical thermal spectra at every orbital phase if and only if the $\mu$-distributions of $y$ agree at almost every dayside longitude. Their reflected curves then agree as well.

For one direction of the proof, identical distributions give identical $J_\nu$ directly. The reflected curve also agrees since $\mathbb E_\mu x$ is fixed.

Conversely, take thermal frequency moments of order $4k-4$, $k=1,2,\dots$. Substituting $\nu=Tt$ gives

$$
 \int_0^\infty \nu^{4k-4} B_\nu(T)\,d\nu
 = T^{4k}\int_0^\infty\frac{t^{4k-1}}{e^t-1}\,dt .
$$

The factor multiplying $T^{4k}$ is finite and positive. These observations supply phase curves whose longitudinal brightnesses are proportional to $s^k\mathbb E_\mu[y^k]$. In distributions on the circle, the kernel $K(\alpha)=(\cos\alpha)_+$ satisfies $K''+K=\delta_{\pi/2}+\delta_{-\pi/2}$ by its derivative jumps. Consequently

$$
 F''(\alpha)+F(\alpha)=J(\alpha+\pi/2)+J(\alpha-\pi/2).
$$

For every interior dayside longitude the opposite longitude is dark. Thus equality of phase curves gives equality of each moment of $y$ almost everywhere on the dayside. There are countably many moments, and polynomial approximation on $[0,1]$ determines the probability distribution. This proves the lemma. The dark nightside assumption is essential to this inversion.

## Sharp worst-case ambiguity

Write $X(p)$ for the increasing quantile of $x$ under $\mu$. Explicitly

$$
 X(p)=\sin t,\qquad 2t-\sin(2t)=\pi p,\qquad 0\le t\le\pi/2 .
$$

Indeed $t$ is the angle from the nearer pole. Assigning ranks $p$ in this way gives a uniform distribution on $[0,1]$.

**Theorem.** Over all pairs with the same full reflected and thermal data, the largest absolute difference in Bond albedo is

$$
 D=\max_{0\le m\le1} I(m),\qquad
 I(m)=\int_0^m\left(1-\frac{X(p)}{X(1-m+p)}\right)dp .
$$

The integrand at the single indeterminate endpoint is defined by continuity in $p$. Deterministic, north-south symmetric maps attain the maximum.

**Upper bound.** Fix a dayside longitude. By the lemma we can match the two planets at common values of $y$, drawing their respective $x_1,x_2$ conditionally at that value. This is the elementary gluing of two joint probability distributions with a common marginal on a compact interval. Both $x_i$ have quantile $X$. The difference of their absorbed fractions satisfies the pointwise inequality

$$
 y(1/x_1-1/x_2)\le (1-x_1/x_2)_+
$$

because $0\le y\le\min(x_1,x_2)$. Ignore the zero-measure poles. Let $m$ be the probability of $x_1<x_2$. On that part of the coupling the retained marginals are submeasures of the same probability law, each of mass $m$. At rank $p\in(0,m)$ their increasing quantiles $U(p),V(p)$ obey $U(p)\ge X(p)$ and $V(p)\le X(1-m+p)$. These inequalities follow by counting the discarded mass, at most $1-m$.

Among matchings of these retained marginals the minimum of the integral of $x_1/x_2$ pairs increasing ranks together. One direct proof writes the product $x_1(1/x_2)$ as an integral of indicators of simultaneous upper-level events. Each overlap is at least the positive part of the sum of the event masses minus $m$, and pairing both $x_i$ increasingly attains all these lower bounds at once. Thus the gap is at most

$$
 m-\int_0^m U(p)/V(p)\,dp\le I(m).
$$

The same bound holds upon reversing the two planets. Integrating with the normalized longitudinal weight proves the upper bound. The matching argument uses classical rearrangement. Here the common distribution of absorbed heat is free to vary, unlike a transport problem with two prescribed heat and latitude marginals [2].

**Attainment.** For any $m$, put $h=1-m$. On every dayside longitude choose

$$
 y_1(p)=
 \begin{cases}X(p)&p<m,\\0&p\ge m,\end{cases}
 \qquad
 y_2(p)=
 \begin{cases}0&p<h,\\X(p-h)&p\ge h.\end{cases}
$$

Both maps satisfy $0\le y_i\le X(p)$, and both have the same distribution of $y$. Their absorbed fractions differ by precisely $I(m)$. A shift of the paired ranks toward the equator has moved the heat distribution without changing its appearance. The lemma handles every thermal frequency and the reflected stream simultaneously.

**Unique maximum.** The cumulative distribution of $x$ has increasing density $(4/\pi)x^2/\sqrt{1-x^2}$, so $X$ is strictly increasing and concave. Hence $g=1/X$ is decreasing and convex on $(0,1]$. For $0<m<1$,

$$
 I'(m)=1-X(m)+\int_0^m X(p)g'(1-m+p)\,dp .
$$

This derivative is strictly decreasing. Increasing $m$ decreases the first term, decreases the integrand on the previous interval and adds a nonpositive tail. Continuity and $I(0)=I(1)=0$ with a positive interior gap give the claim.

## What complete spectra add

This section was added in the revision of 31 December 2026. Suppose we record the reflected phase curve and only the total thermal power at each phase. The inversion in the lemma, applied to reflected light, gives $\mathbb E_\mu y$ at almost every dayside longitude, because $\mathbb E_\mu x$ is fixed. The total thermal power measures $s\,\mathbb E_\mu y$ and nothing more. In this model equal reflected curves thus already force equal total thermal curves. The 2013 pair passes both tests, although its thermal spectra differ. A check that reflected and emitted power add up cannot detect the error.

**Proposition.** With these data the largest difference in Bond albedo is
$$
 D_0=2c-1=0.13373\ldots,\qquad
 \int_0^cX\,dp=\frac12\int_0^1X\,dp ,
$$
where $c=(2t_c-\sin 2t_c)/\pi$ and $\cos t_c=2\sin(\pi/18)$.

**Proof.** At a fixed longitude let $\varphi=(y_1-y_2)/x$. Then $|\varphi|\le1$ and $\mathbb E_\mu[x\varphi]=0$. With $x_c=X(c)$,
$$
 \mathbb E_\mu\varphi=\mathbb E_\mu\!\left[\varphi\left(1-\frac{x}{x_c}\right)\right]
 \le\int_0^1\left|1-\frac{X(p)}{x_c}\right|dp=2c-1 .
$$
The two integrals of $X$ cancel in the last step by the choice of $c$. Averaging over longitude gives the bound. It is attained when planet one absorbs everything at ranks below $c$ and reflects everything above, and planet two does the opposite. Since $dp=(4/\pi)\sin^2t\,dt$, the condition on $c$ reads $C^3-3C+1=0$ for $C=\cos t_c$, whose root in $(0,1)$ is $2\sin(\pi/18)$. $\square$

Compared with $D<0.12998$, complete spectra at every phase lower the worst case by between 0.37 and 0.39 points. Both worst cases are far above the 5 points of the 2013 example.

## A less extreme pair

The extremizer allows perfect mirrors and perfectly absorbing areas. To exclude both, use two paired rank bands $p\in[0.01,0.505)$ and $p+0.495$. Write $x=X(p)$ and $z=X(p+0.495)$. Planet one assigns the two bands $y=0.9x$ and $y'=0.1z$. Planet two exchanges these absorbed-heat values. In the unmatched polar region both use $y=x/2$. Since $x/z\ge X(0.01)>0.28$, all four local albedos are in $[0.1,0.9]$. The two planets have the same spectrum at every phase and the gap is

$$
 \int_{0.01}^{0.505}\left(1-0.9r-\frac{0.1}{r}\right)dp,\qquad
 r=\frac{X(p)}{X(p+0.495)} .
$$

It exceeds 0.0903. This is a witness under the material restriction, with no claim of optimality there.

## Certification and controls

We enclose $X$ on a uniform grid of 80,000 intervals. Floating-point bisection proposes an angle. Fixed-point sine bounds check both ends of a bracket of radius $3\times10^{-12}$ radians. At scale $10^{19}$ the Taylor series through degree 33 has truncation error below one scaled unit on $[0,\pi]$. In the term recurrence the first multiplication incurs less than one unit of rounding, and subsequent error multipliers are at most $\pi^2/20<1/2$. The total error is below 40 units. Machin's arctangent identity encloses $\pi$.

For fixed $m$, the integrand of $I$ decreases with $p$ by concavity of $\log X$. Outward-rounded left and right sums show $I(0.54)>I(0.53),I(0.55)$. Concavity puts the maximizer between 0.53 and 0.55 and bounds its value above by $2I(0.54)-\min(I(0.53),I(0.55))$, extending the neighboring secants across the central point. The resulting rigorous enclosure is

$$
 0.12991<D<0.12998 .
$$

For the restricted pair we bracket each ratio by its grid endpoint bounds. Concavity of $1-0.9r-0.1/r$ makes the smaller endpoint value a valid lower bound on each interval.

As separate checks, an exhaustive eight-rank permutation search agrees with the best rank shift. Direct angular quadrature for the restricted pair, using two viewing longitudes, the reflected band and three thermal frequencies, agrees within $5\times10^{-7}$ relative. Moving the observer 0.55 radians out of the equatorial plane produces a 3.14% difference in one channel. Lean verifies the cleared heat cap inequality over rationals and polynomial identities for rank exchanges, energy differences and the restricted cost. The continuum arguments and numerical certification are separate.

## Scope and use

Cowan and Agol [1] derive the projection that loses latitude. Cowan, Fuentes and Haggard [6] turned it into an error in the Bond albedo of an edge-on, tidally locked planet, with the 5-point example above. Morris et al. [3] discuss albedo from two-dimensional temperature maps with latitude structure controlled by model parameters. Heng, Edwards and Cowan [4] consider, among other cases, a reflector that varies in longitude while remaining homogeneous in latitude. Splinter et al. [5] illustrate the observational value of spectrally resolved energy budgets. What we add is the sharp limit over all maps in the stated model when the exact thermal spectra must also agree, and the value 13.37 points when only reflected light and total heat are known.

The gap is a worst case across possible data sets. It is neither an error bar on a specific planet nor a bound for general atmospheres. Thermal transport, internal heating, non-Lambert reflection and directional emission alter the forward model. Eclipse mapping or a different viewing latitude supplies different spatial weights. The construction offers a concrete test for retrieval codes. Fit both synthetic worlds with the same prior and check whether the reported precision reflects an assumed latitude pattern.

## References

1. N. B. Cowan and E. Agol, [Inverting Phase Functions to Map Exoplanets](https://arxiv.org/abs/0803.3622), §2.1.
2. M. Nutz and R. Wang, [The Directional Optimal Transport](https://arxiv.org/abs/2002.08717), constrained transport and fixed marginals.
3. B. M. Morris et al., [Physically-motivated basis functions for temperature maps of exoplanets](https://arxiv.org/abs/2110.11837), §§2–3.
4. K. Heng, B. Edwards and N. B. Cowan, [The Albedo Problem and Cloud Cover on Hot Jupiters](https://arxiv.org/abs/2511.18497), §2.2.
5. J. Splinter et al., [Precise Constraints on the Energy Budget of WASP-121 b from its JWST NIRISS/SOSS Phase Curve](https://arxiv.org/abs/2509.09760), thermal and reflected phase-curve modeling.
6. N. B. Cowan, P. A. Fuentes and H. M. Haggard, [Lightcurves of Stars & Exoplanets: Estimating Inclination, Obliquity, and Albedo](https://arxiv.org/abs/1304.6398), §4.6 and Appendix B, MNRAS 434, 2465 (2013).
