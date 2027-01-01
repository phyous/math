## Abstract

Can asteroid orbits bound the amount of unseen spherical matter between 1.5 and 3.5 astronomical units (au) even if all of it lies in one arbitrarily thin shell? An existing upper limit requires constant density within each of 16 bins. We refit 183,497 Gaia DR4 transits of 3,437 asteroids and calculate the response of a mass test to **every shell radius**, including both endpoints. One score built from four radii has at least 99.98% of the best possible minimum linear sensitivity in our numerical model. Its nominal one-sided 95% upper limit is about $2.97\times10^{21}$ kg. Adding 55 motion-dependent calibration terms, four extra gravitational rings and radial recoil on every asteroid raises the limit to $5.24\times10^{21}$ kg.

The model uses a fixed linearization, a specified interpolation of the orbital response, two free constant densities outside the belt and a common noise scale after weighting. We give a coverage proof for general radial mass measures, a sensitivity formula for anisotropic errors, and a bound on the error of linearizing through shell crossings. Our numerical enclosure uses floating-point calculations. The mass limits are conditional astrometric constraints. Unmodeled error correlations, ephemeris uncertainty and catalog selection can affect the interpretation.

## 1. A gap between a density fit and a mass bound

A thin spherical shell of radius $a$ adds nothing to the acceleration inside it and acts like a central mass outside. The same mass placed near aphelion or perihelion can produce very different changes in angular position. A uniform-density estimate alone cannot bound either effect.

[Tsai (2026)](https://arxiv.org/abs/2612.31722v1), §§6–7 and Supplement S8, developed a maximin test for nonnegative masses in shells of fixed widths. On 79,363 transits of 1,777 asteroids, Eq. (8) gives $9.24\times10^{21}$ kg for 16 belt shells, each with constant density. The paper explicitly excludes arbitrarily thin shells and demonstrates undercoverage with narrower injections. [Perivolaropoulos (2026)](https://arxiv.org/abs/2612.43910v1), §§3–6 and Appendices A–C, analyzed a larger, overlapping sample and released the astrometry, orbit software and projected likelihood for smooth forces.

We use the latter sample and its nuisance fit, adding Tsai's two free exterior densities. We recompute a **16-bin comparator on this same design**. It has only 0.7372 of its assumed minimum response to a shell at 1.5 au. At the $4.43\times10^{21}$ kg test mass of Tsai's Fig. 4, applying that binned limit to such a shell gives 85.3% coverage in a Gaussian experiment. We can lower its denominator to cover all radii. The resulting upper limit is $4.53\times10^{21}$ kg, compared with $2.97\times10^{21}$ kg from the four-radius score. Part of that difference comes from the particular residuals. The improvement in noise per guaranteed response is 10.4% against the repaired 16-bin fit and only 0.03% against a repaired 256-bin fit.

The main advance is a continuous radial guarantee in a specified numerical astrometry model. The maximin idea, released sample, orbit software and original calibration choices belong to the cited sources. Our new computations are the thin-shell and volume response operators, their continuum bounds, the recalculated mass constraints and calibration experiments. Planetary and individual-asteroid bounds with other assumptions include [Pitjev and Pitjeva (2013)](https://arxiv.org/abs/1306.5534), around Eq. (7), and [Tsai et al.](https://arxiv.org/abs/2210.03749), the Bennu discussion.

## 2. Physical and observation models

Write $A=1.5$, $B=3.5$, and measure distance in au. One mass unit is $10^{-9} M_\odot$, here $1.9884098713\times10^{21}$ kg using the archive's solar gravitational parameter and $G=6.67430\times10^{-11}$ in SI. The unknown belt mass is $m\ge0$ units with any probability distribution $F$ on $[A,B]$. At heliocentric vector $X$, $r=|X|$, the added acceleration is
$$
10^{-9}m f(X) \int {\bf1}_{r>a}\,dF(a),
\qquad f(X)=-\mu_\odot X/r^3 .
\tag{1}
$$
Ties can take any fraction of a shell's force. They have zero time measure on the interpolated orbits below. We also allow independent, signed **constant density corrections** below $A$ down to the Sun and beyond $B$ through the range of the orbits. Their enclosed-mass columns are proportional to $\min(r^3,A^3)$ and $(r^3-B^3)_+$. The observer is always inside $A$. Its response matters for the first correction.

We use the primary sample from [the version 4.0.0 archive](https://doi.org/10.5281/zenodo.25684819) of Perivolaropoulos. It contains the transit times, directions, Gaia positions relative to Earth, error parameters and starting states. We keep the sample and transit masks. We rerun its nominal orbit fit with DE440s, planetary and asteroid perturbations, the nominal solar relativistic correction, observer and light travel calculations. The homogeneous variational equations use the **Newtonian** force Jacobian. We retain the source's conventions for fixed perturber ephemerides and linearized observation geometry. This is the reference approximation in §§3–4 and Appendix B of that paper.

The two residual coordinates per transit are weighted by an inverse Cholesky factor of the source's tangent-plane covariance plus $(0.5\ {\rm mas})^2 I$. Let $P$ project off the following weighted columns.

* Per object we remove six starting state coordinates, a transverse recoil amplitude, two photocenter coefficients and a radial recoil amplitude for perihelion distance below 1.3 au. The impulse columns for (3200) Phaethon follow the archive.
* We remove the solar gravitational parameter, solar quadrupole, masses of Ceres, Pallas and Vesta, a softened 2.8 au ring, six observer state corrections, three frame rates and three frame angles in each of 279 weeks.
* We then remove both exterior columns. Implementation details are in §7.

The retained dimension is $366994-31229-852-2=334911$. Write $y$ for the projected data and $p(a)$ for the projected response to one unit in a thin shell. Our statistical hypothesis is
$$
y=m\int p(a)\,dF(a)+P\epsilon .
\tag{2}
$$
This freezes the design, including the fitted reference trajectories. It does not assert a conditional law for the original nonlinear catalog processing given its output.

The exterior assumption is essential. With completely free signed distributions just below $A$, the endpoint response is a limit of nuisance responses by continuity. In a full-rank Gaussian noise model even a nonlinear procedure with uniform coverage would have to give an infinite endpoint with probability at least 95% at zero signal. Indeed for any mass $m$ at $A$ one could subtract that same mass just below $A$. The resulting observed laws approach the zero-signal law in total variation. Apply coverage, then send $m$ to infinity. This argument concerns unrestricted **signed** exterior corrections.

## 3. Why an infinitesimal shell has a tangent response

There are two distinct questions. Does a discontinuous force admit a first variation? How closely does a numerical response represent it? We answer the first under explicit assumptions and assess the second by numerical checks.

**Uniform variation lemma.** Consider a reference solution $v_0$ of $\dot v=b(t,v)$ on a compact time interval, with initial epoch anywhere on it. Let $b$ be continuous in time with bounded first and second state derivatives in a tube around the solution. Let $R(t,v)$ and vector $d(t,v)$ be bounded and uniformly Lipschitz in state there, with the functions continuous in time. Put $R_0(t)=R(t,v_0(t))$ and assume every level set of $R_0$ has time measure zero. Define
$$
\omega(\delta)=\sup_a |\{t:|R_0(t)-a|\le\delta\}| .
$$
For any probability measure $F$ and small $\lambda>0$, take any absolutely continuous solution with the same initial state and additional term $\lambda d(t,v) C(t)$, where $C$ is measurable and
$$
F((-\infty,R(t,v)))\le C(t)\le F((-\infty,R(t,v)]) .
$$
Uniformly over all such $F$ and choices at ties,
$$
\|v-v_0-\lambda z_F\|_\infty
\le K\lambda\{\lambda+\omega(K\lambda)\},
\quad
\dot z_F=b_v(t,v_0)z_F+d(t,v_0)F((-\infty,R_0(t))) ,
\tag{3}
$$
with zero initial variation. In particular the right side is $o(\lambda)$.

To see this, Grönwall's inequality on each side of the initial epoch first gives $\|v-v_0\|_\infty\le K_1\lambda$, so solutions stay inside the tube for sufficiently small $\lambda$. The integral over time of the absolute change in the cumulative fraction is at most
$$
\int \int {\bf1}_{|R_0(t)-a|\le K_2\lambda}\,dt\,dF(a)
\le\omega(K_2\lambda).
$$
Taylor expansion of $b$, the Lipschitz bound on $d$ and a second Grönwall estimate give (3). If $\omega$ did not tend to zero, compactness would give convergent radii with positive time mass in arbitrarily small intervals about their limit, contrary to the level-set hypothesis. Smooth the cumulative fraction in a radius window shrinking to zero for existence with the stated tie convention. The resulting solutions are uniformly bounded and equicontinuous, and the smoothed fractions take values in $[0,1]$. Along a uniformly convergent subsequence take a weak-star limit of the fractions in $L^\infty$. The state integral equation passes to the limit. For any $\delta>0$ the fractions are eventually bounded by the original cumulative function at the limiting radius plus or minus $\delta$, in the respective directions. The same bounds hold almost everywhere after weak-star passage. Sending rational $\delta$ down to zero gives the required interval at ties.

For finitely many smooth arcs on compact intervals, if every stationary point (including one-sided stationary endpoints) has nonzero second derivative, $\omega(\delta)=O(\sqrt\delta)$ by Taylor's theorem and monotonicity away from the turns. A single derivative of the force with respect to radius need never be taken. This uniform estimate addresses the discontinuity in (1). It supplies no numerical constant for an actual Gaia fit. In particular the source's omission of relativistic terms in the variational Jacobian is a separate approximation.

## 4. Response at all radii

### Integrating each asteroid once

Let $J(t)$ be the $6\times6$ state transition matrix from the nominal initial epoch $t_0$ and $L_j$ the two rows of the archive's weighted transit derivative with respect to the six initial coordinates. Along the orbit define
$$
g(t)=J(t)^{-1}(0,f(X(t)))^T,\qquad x(t)=r(t)^3 .
$$
The stacked pair in the first expression denotes a six-vector. For a fractional gravity law $u(x)$ the first-order weighted response at reception $t_j$ is
$$
L_j\int_{t_0}^{t_j}g(t)u(x(t))\,dt .
\tag{4}
$$
This is variation of constants with the reference linearization of the observation applied after propagation. The light travel derivative already contained in $L_j$ acts on both position and velocity. For the belt we insert $u(x)=10^{-9}{\bf1}_{x>a^3}$, stack the outputs and project. For an observer force one also needs the baseline displacement of the observer, treated below.

Write the position row blocks of $J$ as $C,D$ in initial position and velocity order. The homogeneous acceleration Jacobian is symmetric and has no velocity term. Therefore $J$ is symplectic, as follows directly by differentiating $J^T\Omega J$ with the usual symplectic matrix $\Omega$. Thus
$$
g=(-D^Tf,C^Tf)^T.
$$
Differentiate this expression using the velocity row blocks and the nominal heliocentric velocity. We obtain both $g$ and its time derivative without inverting an ill-conditioned matrix at every evaluation.

### Specified interpolation and volume columns

Our numerical model is piecewise cubic Hermite interpolation **separately of $x$ and of the six components of $g$**. Mesh points include the initial epoch and each reception time. We split consecutive gaps into equal parts with the smallest count giving step at most $0.99999$ times the adopted object step. The reference integrator is the archive's DOP853 method with nominal two-day maximum, reduced for low perihelion and selected perturber encounters. We propagate the fitted initial states and six variational columns to the mesh. No radial step is smoothed into a Gaussian.

On each cubic arc we split at the real interior zeros of $x'$. The reconstruction checks that no cubic is constant. A threshold on a resulting monotone piece cuts a single interval, located by 50 bisections. Thus both choices of strictness in (1) give the same integrals. For a bin $[a,b]$ with uniform density, its response per mass unit is obtained by using
$$
u(x)=10^{-9}\frac{(x-a^3)_+-(x-b^3)_+}{b^3-a^3}.
\tag{5}
$$
On each side of a crossing the polynomial integrands in (4)–(5) have degree at most six, so the antiderivatives have degree at most seven. The outer column uses $(x-B^3)_+$. For the inner column we take the archive's full uniform $x$ column including the observer and subtract the new $(x-A^3)_+$ response. This enforces the uniform-column sum identity. It also specifies which propagation is used for the common uniform component. The thin response is continuous by dominated convergence, including at all turning radii.

### The adjoint and the gaps between radii

Take any fixed $w=Pw$ and split it into two-entry transit blocks $w_j$. Inside each time step for an object form the six-vector
$$
d=10^{-9}
\begin{cases}
\sum_{t_j>t} L_j^Tw_j,& t>t_0,\\
-\sum_{t_j<t} L_j^Tw_j,& t<t_0 .
\end{cases}
$$
Interchanging the sum and integral in (4) expresses $w^Tp(a)$ as the integral of the signed weight $h(t)=d^Tg(t)$ over $x(t)>a^3$, summed over all objects. Time before the epoch has the opposite sign. We cannot infer the minimum by checking endpoints of a radius grid.

Use a partition $A=a_0<\cdots<a_N=B$. Let $T_i$ integrate $h$ over $a_i^3<x<a_{i+1}^3$ and let $T_N$ integrate over $x>B^3$. We compute a number $K_i$ no larger than the integral over **any selected portion** of strip $i$. On a time subarc in the strip of duration $l$, the cubic $h$ has Bernstein coefficients
$$
h_0,\quad h_0+lh_0'/3,\quad h_1-lh_1'/3,\quad h_1 .
$$
These use values and derivatives at the two ends. The Bernstein basis has nonnegative weights summing to one. Multiply the least of the four coefficients and zero by $l$, then sum these lower bounds over all subarcs and objects in the strip. This gives $K_i$. The same expression holds with reversed traversal by reversing derivatives too. The reconstruction incorporates the change of variable in $h$ on each unit time panel. For every $a\in[a_i,a_{i+1}]$,
$$
K_i+\sum_{j>i}T_j\ \le\ w^Tp(a)\
\le\sum_{j\ge i}T_j-K_i .
\tag{6}
$$
For the upper bound apply the lower bound to the discarded portion. No common Lipschitz constant in shell radius is assumed. Since the signed weights are bounded on finitely many time panels and the radial occupation is atomless, these strip uncertainties vanish uniformly with the mesh width.

Our partition starts with 2,048 equal intervals. Subdivide into 16 equal parts each interval meeting the open bands below 1.51, above 3.49, or between 2.36 and 2.66 au. This leaves 6,998 intervals. The distributed table rounds each $T_i,K_i$ down individually to units of $10^{-10}$. Summation as integers provides the lower bounds in (6) up to the numerical errors in obtaining the integrals themselves. Forward responses at the four chosen radii and the unrounded reverse calculation agree to better than $2\times10^{-7}$ in score units for each design. This is a numerical enclosure based on analytic inequalities. We have no machine interval proof of the fitted trajectories, projection or floating-point crossing calculations.

## 5. The statistic and a coverage guarantee

### Choosing a score without using its observed value

For a finite list of columns $X$ choose a probability vector $b$ minimizing $\|Xb\|$. Write $z=Xb$ and $w=z/\|z\|^2$, assuming $z\ne0$. Then $w^TX_j\ge1$ for each column, with equality at every positive weight. Differentiate the squared norm toward the $j$th vertex to see this. Conversely these inequalities certify optimality. This is the construction of Tsai S8.3, related to separating convex hypotheses in [Goldenshluger, Juditsky and Nemirovski (2015)](https://doi.org/10.1214/15-EJS1054). Our additional step is to enforce an inequality over a continuum of unmodeled responses using (6).

We used the projected geometry to start with 65 equally spaced thin radii and then include low local minima of the adjoint response on the coarse radial partition. More precisely, include the interior local minima below 1.003 on the 2,049 breakpoints before subdivision. This left positive weights at just four radii. We retain these four fixed radii for all calculations below. The search uses the design and response alone. The procedure does not choose among scores by comparing mass upper limits. As in any analysis conditional on estimated trajectories, the freezing of the reference design in (2) is important.

| Radius in au | 1.5 | 2.400390625 | 2.6279296875 | 3.5 |
|---|---:|---:|---:|---:|
| Reference mixture | 0.1502994 | 0.0004453 | 0.0039090 | 0.8453463 |

This is a **test design**, with no evidence that matter accumulates at those locations. The reference integer strip bound gives $\inf_{a} w^Tp(a)\ge 0.9998582$. We use $c=0.9998$. The same $c$ passes the four sensitivity variants in §§6–7.

For any unit direction $u$,
$$
\inf_{F}u^T\int p(a)\,dF(a)=\min_{a\in[A,B]}u^Tp(a)\le u^Tz\le\|z\|.
$$
The selected unit direction $w/\|w\|$ has minimum response at least $c\|z\|$. This proves the 99.98% claim. There is also a power interpretation with **known** white Gaussian scale $\sigma$. For testing zero against fixed total mass $m>0$, the worst power of any level $\alpha$ test is at most $\Phi(m\|z\|/\sigma-\Phi^{-1}(1-\alpha))$, by testing against the particular mean $mz$. The one-sided unit score guarantees the same expression with $c\|z\|$ in place of $\|z\|$. This follows from the Gaussian likelihood ratio. The power statement is separate from the unknown-scale confidence bound.

### Unknown scale and correlated errors

In the range of $P$, project off the four thin columns and all 16 volume bins. Use an orthonormal residual basis $Q$ with $\nu=334891$ columns and set $s=\|Q^Ty\|/\sqrt\nu$. The two compared scores lie in the removed span. The true profile need not. In general $Q^Ty$ has a nonzero mean and the usual central Student argument for a correctly specified finite fit needs modification.

**Proposition.** Suppose $\epsilon=D U$ where $U$ has a spherically symmetric density nonincreasing in radius and all singular values of the square matrix $D$ lie in $[\sigma,\rho\sigma]$ for some unknown $\sigma>0$. For any fixed score with $Pw=w$, $Q^Tw=0$ and $w^Tp(a)\ge c>0$ throughout the interval,
$$
U_{.95}=\max\!\left(0,\frac{w^Ty+\rho\, t_{\nu,.95}\,s\|w\|}{c}\right)
\tag{7}
$$
covers $m$ with probability at least $0.95$ for every $F$. The nominal computation uses $\rho=1$, which includes independent equal-variance Gaussian noise in the weighted coordinates. For Gaussian errors, $\rho$ bounds the ratio of largest to smallest standard deviation over unit directions.

**Proof.** Write $u=w/\|w\|$ and $b=D^Tu/\|D^Tu\|$. Condition on $b^TU=t$. For $m>0$, noncoverage implies
$$
\rho\,t_{\nu,.95}\|Q^Ty\|/\sqrt{\nu}
< -\|D^Tu\| t ,
$$
so $t<0$. The remaining part of $Q^Ty$ after its conditional shift is $Q^TD(I-bb^T)U$. For every $v\in\mathbb R^\nu$,
$$
\|(I-bb^T)D^TQv\|
=\min_\lambda\|D^T(Qv-\lambda u)\|
\ge\sigma\|v\|.
$$
Choose orthonormal coordinates $V$ of $U$ in this operator's $\nu$-dimensional row space in $b^\perp$. Thus $Q^Ty$ equals a shift plus $H V$, where the least singular value of $H$ is at least $\sigma$. Noncoverage requires $V$ to lie in a possibly translated ball of radius $-t\sqrt\nu/t_{\nu,.95}$, since $\|D^Tu\|\le\rho\sigma$.

Given $t$, the density of $V$ is radial nonincreasing by integrating out the unused orthogonal coordinates. A ball then has greatest probability when centered. This special case of [Anderson's inequality](https://doi.org/10.1090/S0002-9939-1955-0069229-1) also follows by writing the density in layers of concentric balls and maximizing each overlap. Integrating the centered bound over $t$ gives
$$
\Pr\{-b^TU\sqrt\nu/\|V\|>t_{\nu,.95}\}=0.05.
$$
Indeed this ratio uses only direction, distributed as for independent standard normals. At $m=0$ clipping gives automatic coverage. The factor $\rho$ cannot generally be decreased when the sensitivity floor is attained by a profile in the removed span. Align the largest axis with $u$ and use the smallest scale on the residual space, with Gaussian errors and that profile. Every probabilistic inequality then becomes equality for positive mass. $\square$

For example, allowing a factor two in standard deviation across directions changes the reference bound to about $6.87\times10^{21}$ kg. We have no empirical guarantee that two bounds the actual ratio. Arbitrary biases and arbitrary correlation matrices are outside (7) for any declared finite $\rho$.

## 6. What the data give

With $s=1.105813$ the four-radius reference score is $-0.468401$ with formal standard error $s\|w\|=1.192667$, in the mass units of §2. The negative score is compatible with noise. We use the slightly rounded-up critical value 1.64486 in (7). With $c=0.9998$ this gives $2.97003\times10^{21}$ kg rounded up. The corresponding volume mean is about $5.36\times 10^{-15}$ kg per cubic meter, with no upper bound on a local density peak implied. There is no evidence here for a dark matter detection.

### Comparing to finite bins

Divide $[1.5,3.5]$ into 16 equal radial intervals and compute the columns (5). With the same exterior and scale treatment, the minimizing mixture puts 14.25% in the first interval and 85.75% in the last. Its normalized score is $0.065151$ with formal error $0.981057$. Using $c=1$ gives $3.34\times10^{21}$ kg under the bin assumption. In contrast, (6) gives a safe numerical floor of 0.7371 for arbitrary profiles. The responses at the inner and outer endpoints are 0.737196 and 0.775243.

For a Gaussian coverage experiment put mass $m$ at the inner endpoint and take the fitted $s$ as the **true** scale $\sigma$ for generating hypothetical data. Re-estimate the scale each time. The endpoint column is in the 20-column fit, so the residual norm has its central law. The uncorrected binned limit has inclusion probability
$$
\Pr\{T_{\nu,\delta}\le1.64486\},\qquad
\delta=\frac{(1-w^Tp(A))m}{\sigma\|w\|},
$$
where $T_{\nu,\delta}$ denotes a noncentral Student variable. At $4.43\times10^{21}$ kg this is $0.85269$. This diagnoses misuse of a finite-resolution procedure. Tsai already states the resolution restriction.

We also rerun the design with finer volume bins. Each row uses its own minimizing mixture, the common reference nuisance model and a continuous strip check. The minimum on the radial partition is an **upper** bound on the true minimum. The fourth column divides score length by the continuum lower bound. It measures noise per guaranteed response for unit dispersion. The last column uses known $\sigma=1.105813$, a thin shell at the weakest probed radius and the Gaussian 95% critical value. It illustrates use of each bin test without the continuum correction at the same trial mass.

| Number of bins | Lowest probe | Strip lower bound | Adjusted length | Unadjusted coverage |
|---:|---:|---:|---:|---:|
| 16 | 0.73720 | 0.73717 | 1.20350 | 85.27% |
| 32 | 0.86591 | 0.86588 | 1.12216 | 91.42% |
| 64 | 0.93694 | 0.93690 | 1.09066 | 93.58% |
| 128 | 0.97015 | 0.97012 | 1.08158 | 94.38% |
| 256 | 0.98558 | 0.98557 | 1.07908 | 94.71% |

The table shows values rounded to nearest. The four thin columns give length 1.07876 after division by 0.9998. Fine volume binning with a continuum check thus works nearly as well. The practical difference is the number of input columns and the ability to defend the denominator. We claim no substantial gain over the repaired 256-bin test.

### Motion-dependent offsets and additional accelerations

[Bayraktar (2026), version 1.1](https://doi.org/10.5281/zenodo.25467032), §§3–4 and the half-year table, reports a motion-dependent Gaia DR4 along-scan offset varying with brightness and time. That preprint recommends fitting such effects by brightness group. As a sensitivity experiment we add 55 free coefficients multiplying apparent angular velocity along the precise axis of each transit's two-coordinate covariance. They represent independent effective time shifts for each combination of five brightness groups and eleven time periods.

The groups are $G<17$, $17\le G<18$, $18\le G<19$, $G\ge19$ and missing (8,887 transits). The time cuts are 2015.05, 2015.56, 2016.06, 2016.57, 2017.07, 2017.58, 2018.08, 2018.59, 2019.09 and 2019.60 in $2010+t/365.25$, with the archive's TDB day count. Let $p$ here denote the line of sight, $L$ the range, $v$ the retarded asteroid velocity, and $v_E$ the Earth velocity. With $d=v-v_E$ we project
$$
L^{-1}\left(d-v\frac{p\cdot d}{c_{\rm light}+p\cdot v}\right)
$$
onto the precise tangent axis, map that signed velocity back along the same axis, convert to milliarcseconds per millisecond and apply the transit weight. This proxy uses Earth velocity in the apparent motion, neglecting Gaia velocity relative to Earth. We fit the grouping freely and do not transfer the other sample's fitted amplitudes or reconstruct individual CCD effects.

If $T$ contains those 55 columns, the worst possible absolute score change for group shifts bounded by one millisecond is $\|T^Tw\|_1$. In the reference model this is 0.1314 mass units and in the augmented fit it is below $10^{-7}$. This change in sensitivity has a small cost in formal precision. The estimate itself moves noticeably.

Separately we allow all objects a radial recoil coefficient and add the four softened rings at 2.15, 2.50, 2.85 and 3.20 au from the public fit. The following scores, formal and two-way cluster errors are in $10^{-9}M_\odot$. The last two columns are approximate upper limits in $10^{21}$ kg, rounded to nearest. They use the common $c=0.9998$ for four radii and each 16-bin direction's own strip floor rounded down to four decimal places. We keep the four test radii fixed and optimize their weights within each design.

| Fit | Score | Formal | Cluster | Four radii | Repaired 16 |
|---|---:|---:|---:|---:|---:|
| Reference | −0.4684 | 1.1927 | 1.0658 | 2.97 | 4.53 |
| Timing terms | −0.1660 | 1.1934 | 1.0669 | 3.57 | 4.94 |
| All recoils and rings | 0.1160 | 1.3647 | 1.2067 | 4.70 | 6.57 |
| Both changes | 0.3891 | 1.3641 | 1.2098 | 5.24 | 6.97 |
| Half integration step | −0.4684 | 1.1927 | 1.0658 | 2.97 | 4.53 |

With the 20-column fit residual $e$, we sum coordinate products $w_j e_j$ within clusters, square each sum and add over clusters. The diagnostic variance adds the asteroid and week totals and subtracts their intersection total, following Tsai S6 and Perivolaropoulos §6. It does not calibrate (7). For the reference score 1.94% of squared weight belongs to asteroid (2629), the largest contribution. The reciprocal sum of squared object shares is 269.3. In the combined fit the corresponding numbers are 3.59%, asteroid (944) and 182.1. These results underline sensitivity to model specification even when a single-object influence is small. They are separate model checks with overlapping data, with no simultaneous 95% assertion or selection by the smallest upper limit.

## 7. Reproduction and checks

### Projection and numerical validation

We scale each local nuisance column to unit norm and retain singular values above $10^{-9}$. After local projection we accumulate the shared normal equations by object, scale the normal matrix to unit diagonal and retain eigenvalues above $10^{-12}$. We remove that fitted component twice for numerical accuracy. The exterior columns are removed by a final two-column singular value decomposition. We compute the residual scale after removing all 20 test columns jointly. Their reference design matrix has condition number about 120.5. The published nuisance conventions, original masks, astrometry, planetary tables and orbit software are inputs to this calculation.

We checked the following possible errors.

1. **Regenerating the wrong observations or nuisance fit.** Before adding the two exterior columns we recover the archive's projected normal submatrix for residuals, the 11 central Gaussian force templates and the uniform-density column. Absolute entrywise differences divided by the corresponding product of column norms are below $4.5\times10^{-9}$. The reference peak contrast in the archive is $-0.02230095$ in parts per billion. We recover $-0.02230078$.
2. **Sign or normalization error in (4).** With $u=1$ and no observer displacement the relative norm discrepancy against the archive's asteroid-only central-force derivative is at most $8.4\times10^{-10}$ over the 3,437 individual cases. This is a smooth-force check. Equation (6) and the forward thin-shell comparisons address crossing and sign changes separately.
3. **Integration precision.** We halved the nominal and reduced asteroid steps and the observer integration step, refitted the states and repeated the entire shell calculation. The change in the reference upper limit is below $10^{-5}$ in units of $10^{21}$ kg. The unrounded strip floor changes from 0.999858538 to 0.999858569. Refinement supports numerical stability and cannot rule out a common model error.

### Compact replay

Use Python 3.11 or later in the study directory.

    python3 check.py

The standard-library program reads two new derived tables. In **gravity.json** each Gram matrix has 21 rows in the order data, 16 uniform-density bin responses, four thin responses. All have already been projected off the nuisance columns. The file also contains residual ranks, cluster and motion diagnostics and the finer-bin comparison summaries. **strips.csv** gives one row per radial strip plus the outer tail. The first column represents $a=1.5+\mathrm{index}/16384$. In each design the next group of four integers gives $10^{10}$ times the two total weights and two lower bounds rounded down, in the order 16-bin, four-radius. In the final row the totals represent the whole contribution beyond 3.5 au and the lower entries are unused zeros.

The compact code solves the finite problems by independent active-set elimination, checks all inequalities, reconstructs the scale and critical value bracket, scans the strip table with integer sums, compares the two representations at the four radii, and integrates the coverage illustration over a chi density. It also checks the sensitivity summaries. Regeneration of the orbit matrices and of the finer-bin sweep requires the optional program. The Lean file proves the rational Bernstein lower inequality, summation over partial time intervals, a finite-mixture coverage reduction and a direction norm ceiling. It does not formalize the numerical data, dynamics, real integrals or probability calculations.

### Rebuilding from the reduced astrometry

The separate **rebuild.py** requires the original GaiaDR4_AJ_analysis.zip from [Zenodo 25684819](https://doi.org/10.5281/zenodo.25684819). It accepts only the archive with SHA-256

    bcac02dede3b14e79b9346528eb34b952dccebbc3d658f782993aa1a63c77ffa

This optional path explicitly **runs third-party nominal orbit code** after the checksum test. The three imported files are ephem.py, dynamics.py and orbits.py. Inspect them before use. We used Python 3.12 with NumPy 2.3.5, pandas 3.0.1, SciPy 1.18.1, Numba 0.68.1, llvmlite 0.50.0 and jplephem 2.24. With these installed, a local input archive and a new work directory name, run

    python3 rebuild.py --run-nominal-code GaiaDR4_AJ_analysis.zip run
    python3 check.py run/derived

The program imports the nominal routines unchanged, records fitted states, reconstructs the matrices and writes its compact results to the new directory. It needs several GB of temporary storage. It takes no network action. Last digits and downward-rounded integers can depend on the numerical platform. Use the reported summaries to compare different runs.

### Data provenance and limits

This study uses data from the European Space Agency mission [Gaia](https://www.cosmos.esa.int/web/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). National institutions participating in the Gaia Multilateral Agreement fund DPAC. See the [Gaia credits](https://www.cosmos.esa.int/web/gaia/credits) and [archive](https://gea.esac.esa.int/archive/). Leandros Perivolaropoulos's 2026 deposit [DOI 10.5281/zenodo.25684819](https://doi.org/10.5281/zenodo.25684819) licenses the author's original contributions under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We use its reduced observations, motion-independent baseline weighting, fitted-orbit procedure, photometry grouping inputs and numerical ephemeris tables from JPL DE440s and CODES. The shell fits, timing fits, continuous checks and tables here are new calculations. Original third-party rights and notices, including [JPL/NAIF rules](https://naif.jpl.nasa.gov/naif/rules.html), remain applicable. No upstream software or kernels are included.

The astrophysical interpretation requires spherical symmetry, the exterior model in §2, negligible changes to fixed perturber trajectories and a good first-order approximation. The experiment constrains an extra gravitational field. It cannot identify the material causing it. Residual brightness and scan effects, unmodeled asteroid masses, selection by an existing orbit fit and shared errors beyond the working noise law may bias the quoted limits. Neither the likelihood nor the sensitivity variants reprocess individual CCD observations. Priority and source checks were last made January 1, 2027.
