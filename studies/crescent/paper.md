## Abstract

A thin crescent isolates a small fraction of a planet but returns few photons. Cowan et al. (2009) already noted that crescent phases should give the finest spatial detail, and that the small signal and the glare of the host star prevent this in practice. We solve the resulting phase-design problem for small albedo perturbations of degree $\ell$ on a diffusely reflecting sphere. For a fixed exposure budget, source Poisson noise and freely chosen illumination and viewing directions, the best worst-direction Fisher information is asymptotic to $0.76787926886\,\ell^{-4}$ in our units. Every maximizing phase has illuminated lune width $\delta\sim5.37448090455/\ell$ radians. Any fixed nondegenerate phase yields only order $\ell^{-5}$. We derive a universal scaling function in the shrinking crescent, certify its unique maximum, and show why fixed positive background removes the power gain. At degree 32 the ideal gain over a half-lit view is about 26. A background of only 1% of the half-lit count rate cuts it to about 3.4 at the same width, and to about 5.8 after widening the crescent to about 23 degrees.

## The observing question

Imagine a small surface marking on a planet too distant to resolve into pixels. At full phase, bright and dark patches in a large area are averaged together. Near the dark phase only a narrow crescent is visible and illuminated, at the cost of a much fainter return. How much narrower should one go to see finer patterns?

We study a benchmark where one can choose the pair of source and observer directions on the sphere. For a distant exoplanet on a prescribed orbit most of these geometries will be inaccessible. The result is an upper benchmark for such schedules and a design rule when illumination and viewing can be controlled. The resource is exposure time at fixed incident flux.

The qualitative tradeoff is not new. Cowan et al. [4, §6] wrote in 2009 that observations at crescent phase would give the greatest spatial resolving power, but not in practice, because the flux is smaller and the planet is lost in the glare of its star. Farr et al. [5, §2] used a rule of thumb for the pixel map a given phase requires. The kernel is a lune of width $\pi-\alpha$ and at least three pixels should cross it, which gives $N_{\mathrm{side}}\gtrsim3/(\pi-\alpha)$. Neither paper has a noise model for this choice or an optimal width. We add the optimum under source photon noise, its constants, and a proof that a fixed background removes the gain in order. In this model the smaller flux alone does not defeat the crescent. A fixed background removes the gain in scaling, although a smaller gain can remain at a given degree.

## Model and result

Let $s,o$ be unit vectors pointing to a point source and an observer, $\alpha=\arccos(s\cdot o)$ the phase angle and $\delta=\pi-\alpha$ the width of the illuminated visible lune. A small $\delta$ is a thin crescent. With $x$ a unit surface normal and $a_+=\max(a,0)$ let
$$
 k(x)=(x\cdot s)_+(x\cdot o)_+,\qquad
 F(\delta)=\int_{S^2} k\,d\Omega=\frac23(\sin\delta-\delta\cos\delta).
$$
The baseline albedo is a uniform interior value. Measure a fractional perturbation $p$ with mean count rate $F+\int k p\,d\Omega$ in units absorbing the baseline albedo, distance and Lambert factor. Independent counts are Poisson. We work locally at $p=0$ with $p$ in the real spherical harmonics of degree $\ell$, normalized in $L^2(d\Omega)$. The criterion is the least Fisher information over unit directions in that space, for a total exposure of one.

Write $\Pi_\ell$ for degree projection. For a single geometry, the Fisher matrix is the outer product of $\Pi_\ell k$ with itself divided by $F$. Its trace is orientation independent at a given phase. The smallest eigenvalue of any exposure mixture is bounded above by trace divided by dimension. Uniformly rotating the geometry over $SO(3)$ makes the matrix scalar by irreducibility, attaining this bound. Thus the optimum is the maximum over $0<\delta\le\pi$ of
$$
 I_\ell(\delta)=\frac{\|\Pi_\ell k\|^2}{(2\ell+1)F(\delta)} .
$$
A finite exposure mixture with the same matrix exists by the convex hull theorem in finite dimension. With a single unknown harmonic degree this optimizes the worst direction. Uniform rotations also make different degrees orthogonal in information.

**Theorem.** In these units, if $\delta_\ell$ maximizes $I_\ell$, then
$$
 \ell\delta_\ell\longrightarrow t_*,\qquad
 \ell^4 I_\ell(\delta_\ell)\longrightarrow L(t_*),
$$
where
$$
 5.374480904552<t_*<5.374480904553,\qquad
 0.7678792688<L(t_*)<0.7678792690 .
$$
For fixed $0<\delta<\pi$,
$$
 I_\ell(\delta)\sim\frac{\sin^2\delta}{2 F(\delta)}\,\ell^{-5}.
$$
For independent background with any fixed known positive count rate added to $F$, the optimized order falls to $\ell^{-5}$.

## A degree projection on a semicircle

We first describe a limit that controls the angular resolution of the bright strip. Use unit vectors $(X,Y,Z)$ as fixed axes. Put a measure on the meridian
$$
 x=(\sin\theta,0,\cos\theta),\qquad 0\le\theta\le\pi ,
$$
with density $w(\theta)d\theta$ and extend $w$ by zero to the rest of the circle. We need $w=\sin^3\theta$ or $w=\sin\theta$ there. In both cases its Fourier coefficients are $O((1+|m|)^{-2})$ by integration by parts. Denote its projected vector by $h_\ell$. Use the $Y$ polar axis, with the other axes ordered $Z,X$ so the equatorial azimuth is $\theta$.

In the complex orthonormal harmonic basis with Condon–Shortley convention the $m$ coordinate is $Y_{\ell m}(\pi/2,0)\int w(\theta)e^{-im\theta}d\theta$. It vanishes for $\ell+m$ odd. Otherwise, with $j=(\ell+m)/2$, $k'=(\ell-m)/2$,
$$
 Y_{\ell m}(\pi/2,0)
 =(-1)^j \left(\frac{2\ell+1}{4\pi}
 \frac{\binom{2j}j\binom{2k'}{k'}}{4^\ell}\right)^{1/2}.
$$
This follows from the associated Legendre value at zero. The squared magnitude is bounded by
$C\sqrt{(\ell+1)/(\ell+1-|m|)}\le C\sqrt{1+|m|}$
by central binomial estimates. At fixed allowed $m$ the magnitude tends to $1/\pi$. Padding with zeros outside $|m|\le\ell$, the Fourier decay gives norm convergence along each parity after multiplying the vector by $i^{-\ell}$. Identify sequences with Fourier series in $L^2(d\beta/(2\pi))$. The limit is
$$
 H(\beta)=w(\beta+\pi/2)+(-1)^\ell w(\beta+3\pi/2) .
$$
Indeed the surviving coefficients acquire the phase $i^m$ and a factor two relative to the normalized Fourier coefficients. For $w=\sin^p\theta$ on the semicircle we therefore have $|H|^2=\cos^{2p}\beta$ for either parity.

Let $J_Z$ generate rotations around $Z$, written $U_Z(u)=\exp(-iuJ_Z)$. In this basis $J_Z/\ell$ has off-diagonal entries
$\sqrt{(\ell-m)(\ell+m+1)}/(2\ell)$ between $m,m+1$, with zero diagonal. This is the usual angular momentum raising and lowering identity. The padded operators have norm at most one and converge on finite sequences to shifts with coefficients $1/2$ each way. By density they converge strongly to multiplication by $\cos\beta$. Thus $U_Z(u/\ell)$ on the degree space converges in this representation to multiplication by $e^{-iu\cos\beta}$, locally uniformly in $u$, by the exponential power series. In particular each projected meridian has bounded norm independent of degree.

## The shrinking crescent

In the original $Z$-polar spherical coordinates $(\theta,\phi)$ center the lune on $\phi=0$. Its kernel is
$$
 k=\sin^2\theta\,\frac{\cos(2\phi)-\cos\delta}{2}
 \quad (|\phi|\le\delta/2)
$$
and zero elsewhere. This also gives the displayed flux by integration. Include the measure factor $\sin\theta$ to obtain the exact representation
$$
 \Pi_\ell k=\int_{-\delta/2}^{\delta/2}
 \frac{\cos(2\phi)-\cos\delta}{2}U_Z(\phi) h_\ell\,d\phi
$$
with $p=3$. It yields $\|\Pi_\ell k\|\le C\delta^3$ and continuity of information down to zero with value zero.

Set $\delta=t/\ell$ and $u=\ell\phi$. The preceding strong convergence and a uniform Taylor expansion show that $\ell^3\Pi_\ell k$, up to the harmless global phase, has limiting Fourier representation
$$
 H(\beta)\int_{-t/2}^{t/2}(t^2/4-u^2)e^{-iu\cos\beta}\,du
$$
along each parity, locally uniformly in $t$. At $x=\cos\beta\ne0$ the integral is $4(\sin v-v\cos v)/x^3$ where $v=tx/2$. Its removable value at zero is $t^3/6$. Since $|H|^2=x^6$ and $F(t/\ell)\sim2t^3/(9\ell^3)$, we obtain
$$
 \ell^4 I_\ell(t/\ell)\longrightarrow
 L(t)=\frac{36}{t^3}
 \int_0^{2\pi}(\sin v-v\cos v)^2\frac{d\beta}{2\pi}.
$$
This convergence is uniform on compact positive intervals. Small $t$ is controlled by the earlier norm bound and $F(\delta)\ge c\delta^3$ on $[0,\pi]$, so the scaled information is at most $C t^3$ there.

## Excluding wider phases

Let $A=x\cdot s$, $B=x\cdot o$ and $\mathcal W$ be the lune. On the sphere, distributional differentiation gives
$$
 (\Delta+6)k=2\cos\alpha\,1_{\mathcal W}
 +\delta_0(A)B_++\delta_0(B)A_+.
$$
In the interior this uses $\Delta A=-2A$ and $\nabla A\cdot\nabla B=\cos\alpha-AB$. Each boundary term is arclength on a semicircle with weight $\sin\delta\sin\theta$. The previous projection bound with $p=1$ gives norm $O(\sin\delta)$ for each.

The indicator has projected norm $O(1/\ell)$ uniformly in lune width. Indeed Green's identity expresses its coefficients times $-\ell(\ell+1)$ as the two arc integrals of normal derivatives of harmonics. On the equator of either boundary circle the derivative magnitudes are
$$
 \left(\frac{2\ell+1}{2\ell-1}(\ell^2-m^2)\right)^{1/2}
 |Y_{\ell-1,m}(\pi/2,0)|
$$
with zero at $|m|=\ell$. The binomial estimate above bounds them by $C\ell$ uniformly in $m$. Parseval on the circle bounds the sum of squared arc Fourier coefficients independently of orientation. This proves the indicator estimate, including the full hemisphere by continuity. Consequently
$$
 \|\Pi_\ell k\|\le C\ell^{-2}(\sin\delta+\ell^{-1}),\qquad \ell\ge3.
$$
Writing $t=\ell\delta$ gives $\ell^4 I_\ell(\delta)\le C(1+t)^2/t^3$. No maximizing sequence escapes to $t=\infty$ or $t=0$.

For fixed interior phase, the two arc projections each have squared norm tending to $\sin^2\delta/2$ by the $p=1$ formula. Their inner product tends to zero. To see this, in each arc's own polar basis one may truncate to fixed $|m|\le K$ with arbitrarily small uniform error by the Fourier bound. For axes separated by $\alpha$, the other axis generator divided by $\ell$ in the first basis converges strongly to multiplication by $\sin\alpha\cos\beta$ up to an azimuth shift. Its axial diagonal $m\cos\alpha/\ell$ tends strongly to zero. For each fixed basis vector the limiting spectral measure therefore has no atom at zero, by polynomial approximation on $[-1,1]$. The mass for the other axis's $|m|\le K$ lies in $[-K/\ell,K/\ell]$ and tends to zero by continuous upper approximations to that shrinking interval. This proves the desired orthogonality. Dividing the projected distributional identity by $6-\ell(\ell+1)$ gives the fixed-phase asymptotic. Replacing the flux denominator by $F+B_0$ for $B_0>0$ gives the uniform $O(\ell^{-5})$ bound, achieved in order by any fixed interior phase.

## Certifying the maximum

For $t\ge7$ Cauchy's inequality gives
$$
 L(t)\le36(1+t^2/8)/t^3<3/4 .
$$
On $0<t\le7$, expansion of the angular integral gives
$$
 L(t)=36t^3G(t^2),\qquad
 G(x)=\sum_{j=3}^\infty
 \frac{(-1)^{j+1}(2j-1)(j-2)}{4^{j+1}(j!)^2}x^{j-3}.
$$
For example, averaging $\cos(t\cos\beta)$ gives $J_0(t)=\sum(-1)^j t^{2j}/(4^j(j!)^2)$ by integrating powers. The averaged square in $L$ is
$1/2+t^2/16+(t^2/8-1/2)J_0(t)+(5t/8)J_0'(t)$
by expanding the square and differentiating under the integral.

Write $D(x)=3G(x)+2xG'(x)$, so $L'(t)=36t^2 D(t^2)$. The replay uses rational arithmetic. Truncating at $j=17$ gives upper bounds for $D$ and $D'$ on $[0,49]$ by alternating tails. For $j\ge17$ the ratio of successive absolute terms even for $D'$ is bounded by
$$
 \frac{49(2j+1)(j-1)(2j-1)(j-2)}
 {4(j+1)^2(2j-1)(j-2)(2j-3)(j-3)}<1.
$$
Transforming a polynomial $P(a+(b-a)y)=\sum p_i y^i$ of degree $n$ to the Bernstein basis gives coefficient $k$ equal to $\sum_{i\le k}p_i\binom{k}i/\binom ni$. The largest coefficients for the truncated $D'$ on $[0,40]$ and $D$ on $[40,49]$ are below $-4\times10^{-6}$ and $-10^{-4}$ respectively. Hence $D(0)>0$ decreases to a unique zero before $40$ and stays negative through $49$. The $j=24,25$ lower and upper truncations certify opposite signs at the squared endpoints for $t_*$ and the displayed peak enclosure. The peak exceeds $3/4$. This proves uniqueness globally. Compact convergence and the two tail bounds then prove the theorem.

## Checks and observational limits

The replay also computes finite-degree information by a different route. It integrates associated Legendre polynomials termwise using exact beta moments and integrates the azimuthal cosine terms explicitly, following the separated light-curve representation [1]. Illustrative local peaks searched near the limit are shown below. Quadrature means $\alpha=90^\circ$.

| Degree | $\ell\delta$ near peak | $\ell^4 I$ near peak | $\ell^4 I$ at quadrature |
|---:|---:|---:|---:|
| 15 | 5.2031 | 0.6753 | 0.04481 |
| 32 | 5.2922 | 0.7221 | 0.02810 |
| 63 | 5.3323 | 0.7441 | 0.01148 |
| 128 | 5.3536 | 0.7560 | 0.00656 |

At degree 32 the idealized narrow phase gives about 26 times the information per exposure of quadrature.

That factor assumes no background at all. The crescent about $9.5^\circ$ wide returns only 0.15% of the half-lit flux, so a small background matters. Let a known, steady background add Poisson counts at a stated fraction of the source rate at quadrature. The table gives the degree-32 information relative to quadrature under the same background.

| Background | Gain at $9.5^\circ$ | Best gain | Best width |
|---:|---:|---:|---:|
| 0 | 25.7 | 25.7 | $9.5^\circ$ |
| 1% | 3.4 | 5.8 | $23^\circ$ |
| 10% | 0.42 | 2.3 | $45^\circ$ |

This table was added in the revision of 31 December 2026. It comes from a separate numerical calculation with associated Legendre functions, and the best widths are numerical maxima on a fine grid with local refinement. It is not part of `check.py`.

The replay also checks the exact full-phase null for even degrees above two up to numerical tolerance. Lean verifies the large-$t$ square identity and bound, a series identity, the tail ratio and the truncated root sign tests. The harmonic limits and Bernstein certificates are separate.

Haggard and Cowan [1] already derive analytic reflected-light harmonics for arbitrary geometry. Cowan et al. [2] discuss missing modes, and Schwartz et al. [3] study the kernel geometry for inferring obliquity. We study a different quantity, the maximum information rate for each fine angular degree and its sharp large-degree phase law. The model assumes known geometry, static Lambert reflection and equal incident flux. Stellar angular size, occultation, an instrument's minimum separation, surface scattering and background can all matter at thin crescents. The optimized signal still declines rapidly with degree. The result does not guarantee a map from any particular planet's light curve.

## References

1. H. M. Haggard and N. B. Cowan, [Analytic reflected light curves for exoplanets](https://arxiv.org/abs/1802.02075), Eqs. (9)–(16) and Appendix A.
2. N. B. Cowan, P. A. Fuentes and H. M. Haggard, [Light curves of stars and exoplanets](https://arxiv.org/abs/1304.6398), §§2–4.
3. J. C. Schwartz et al., [Inferring planetary obliquity using rotational and orbital photometry](https://doi.org/10.1093/mnras/stw068), abstract and kernel geometry.
4. N. B. Cowan et al., [Alien Maps of an Ocean-Bearing World](https://arxiv.org/abs/0905.3742), Astrophysical Journal 700, 915 (2009), §6.
5. B. Farr, W. M. Farr, N. B. Cowan, H. M. Haggard and T. Robinson, [exocartographer: A Bayesian Framework for Mapping Exoplanets in Reflected Light](https://arxiv.org/abs/1802.06805), §2.
