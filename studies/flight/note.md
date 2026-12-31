> **Scope of this earlier working note.** Golubev and Kamber already supply the mean drift for a fixed step. This paper combines it with the random number of turns to give five position profiles on the physical clock, including the two borderline exponents. See the [revised paper](paper/paper.tex) and the [review](review.md).

# How long does a wandering particle remember where it started?

A particle moves at constant speed across a surface that curves like a saddle. It picks a fresh random direction each time it turns. Sometimes it travels a very long way before turning. How long until a snapshot of its position gives away almost nothing about its starting point?

**Proposed result.** For a particular family of mathematical surfaces the entire transition curve can be predicted from how often the particle turns. There is a sharp change at the run-length distribution with infinite mean. Below that boundary the leading time is as short as geometry permits. Even there the delay from turning has a measurable shape. We get five regimes, including the two borderline cases.

**Why this matters.** A simulation needs to know how long to run before trusting a snapshot. This supplies a test problem with tunable delays for transport codes in negative curvature. It gives no mixing time for particles in an ordinary box.

## The premise from the release

Write $V$ for the area of a finite-area surface of curvature $-1$. Let $T=\log V$. We assume the nonconstant scalar spectrum starts at or above $1/4$. Choose starting points with injectivity radii bounded below by a fixed positive number. The result concerns the distribution of positions, averaged over random paths, at one time. It does not assert anything about the distribution of travel directions, ages or the trajectory of one particle.

[The real-place statement](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30998-L31006) in [the proposed Ramanujan–Selberg result](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632) has precisely the desired lower bound for weight-zero cusp forms. The alternative in the real-place clause has an integer between 2 and the absolute weight and so cannot occur at weight zero. We assume its classical interpretation. All deductions here are on paper, with no Lean verification of our bridge.

For a concrete example take the surfaces $\Gamma_0(p)\backslash\mathbb H$ for primes $p\equiv11\bmod12$. The index is $p+1$ and $V=\pi(p+1)/3$. There are no elliptic fixed points, by the two quadratic residue tests for orders 2 and 3. Lifts of any fixed regular point on the modular surface have a uniform positive injectivity bound.

Here is why the cusp condition suffices. A cuspidal eigenfunction on this quotient is invariant under the smaller principal congruence group and satisfies the weight-zero Maass conditions. The continuous spectrum starts at $1/4$. For these prime levels the two cusp Eisenstein series are obtained from $E(z,s)$ and $E(pz,s)$ by inverting the leading-coefficient matrix with rows $(1,p^s)$ and $(p^s,1)$ in the coordinates at infinity and its Fricke image. Its determinant has no zero in $\Re s>1/2$. The classical level-one Eisenstein series there has only the constant residue at $s=1$, as is seen from its Fourier expansion with zeta denominator $\zeta(2s)$. Thus the residual spectrum adds no other obstruction. This uses the standard finite-area spectral decomposition. See [Iwaniec, Spectral Methods of Automorphic Forms](https://bookstore.ams.org/gsm-53/) and [Golubev and Kamber](https://arxiv.org/abs/1712.10149).

## Precise claim and units

The particle starts at a point at time zero with a uniform direction. Run lengths $L_i$ are independent, with $\Pr(L_i>u)=u^{-\alpha}$ for $u\ge1$, and independent of all directions. Each new direction is uniform on the unit circle at the current location. Speed is one. Include the unfinished run. Write $D_V(t)$ for the total variation distance of its position from normalized area, taking values in $[0,1]$.

Put $d=E[2\log(2/(1+e^{-L}))]$. This is the mean radial distance lost per completed run, in the sense established below. Write $S_\alpha$ for a positive stable variable of Laplace transform $\exp(-z^\alpha)$ when $0<\alpha<1$, and set $\kappa_\alpha=d/\Gamma(1-\alpha)$.

**Infinite mean, below the boundary.** For $0<\alpha<1$ and every fixed real $s$,

$$
 D_V(T+\kappa_\alpha sT^\alpha)\ \longrightarrow\ \Pr(S_\alpha^{-\alpha}>s).
$$

The limit equals one for $s\le0$. For $\alpha=1/2$ it equals $\operatorname{erfc}(s/2)$ for $s>0$ and $\kappa_{1/2}\simeq0.691818$. Thus, at $T+0.691818\sqrt{T}$ the limiting distance is about $0.47950$. This is a dimensionless large-area statement. It is not a precise prediction at small areas.

**The other four regimes.** Write the observation time as $c+sb$. All auxiliary values $n$ below are real, with rounding to integers allowed in probability arguments. At $\alpha=1$, choose the large solution of $T=n(\log n-d)$. For $\alpha>1$, write $\mu=\alpha/(\alpha-1)$ and $n=T/(\mu-d)$. In each case $D_V(c+sb)\to\Pr(Z\le-s)$.

* $\alpha=1$. Use $c=n\log n$, $b=dn/\log n$. The characteristic exponent of $Z$ at $u$ is the integral of $(e^{iux}-1-iux\,1_{x\le1})x^{-2}$ from zero to infinity.
* $1<\alpha<2$. Use $c=\mu n$, $b=dn^{1/\alpha}/(\mu-d)$. The characteristic exponent is the integral of $(e^{iux}-1-iux)\alpha x^{-1-\alpha}$ from zero to infinity.
* $\alpha=2$. Use $c=\mu n$, $b=d\sqrt{n\log n}/(\mu-d)$. The limit uses a standard normal $Z$.
* $\alpha>2$. Use $c=\mu n$, $b=\sigma\sqrt n/(1-d/\mu)$. Again $Z$ is standard normal. Here $\sigma^2$ is the variance of $H-(d/\mu)L$ with $H$ defined below. The angular randomness makes it positive.

## Argument 1 · A clock on the covering plane

Lift the path to the hyperbolic plane. Let $R_t$ be distance from the starting point there. Take the signed height change $B_t=-\log(y_t/y_0)$ in the upper half-plane model. For a run of length $l$ the height increment is $\log(\cosh l+\sinh l\cos\theta)$, with $\theta$ a fresh uniform angle relative to the downward vertical. The loss in height compared with path length is

$$
 H(l,\theta)=-\log(\cos^2(\theta/2)+e^{-2l}\sin^2(\theta/2)).
$$

This is bounded above by $-2\log|\cos(\theta/2)|$, which has finite second moment. The angular mean is $2\log(2/(1+e^{-l}))$, by averaging the logarithm of the modulus of the sum of a constant and a smaller rotating term. Write $H_i=H(L_i,\theta_i)$. The loss on the unfinished run is bounded in probability uniformly in time because its direction is independent of the length process.

The endpoint law on the plane is rotationally invariant about the start. Conditional on $R_t$, the same one-step identity shows $0\le R_t-B_t$ is bounded in probability uniformly in $t$. Thus with $N_t$ completed runs,

$$
 t-R_t=\sum_{i\le N_t} H_i+O_P(1).
$$

This identity requires no uniformity assumption for endpoints on the quotient.

For $\alpha<1$, $1-E[e^{-zL}]\sim\Gamma(1-\alpha) z^\alpha$ as $z\downarrow0$, by integrating the tail. Raising the transform to the power $\lceil x t^\alpha\rceil$ with argument $z/t$ and inverting the counting event gives $N_t/t^\alpha\Rightarrow S_\alpha^{-\alpha}/\Gamma(1-\alpha)$. The strong law along the diverging random count gives the claimed loss distribution. Each run contributes a finite mean delay even though the run length itself can have infinite mean.

For the next three regimes use the centered sums of lengths. At $\alpha=1$ subtract $n\log n$ and divide by $n$. At $1<\alpha<2$ subtract $\mu n$ and divide by $n^{1/\alpha}$. In the characteristic functions, substitute the rescaled variable into the density $\alpha l^{-1-\alpha}$, subtract the stated compensator and use dominated convergence. The error in replacing the logarithm of the characteristic function by its linear term after centering is $O((\log n)^2/n)$ at one and $O(n^{1-2/\alpha})$ above one. This yields the exponents given above. At two the truncated second moment is $2\log x$, giving the standard normal scaling $\sqrt{n\log n}$ by truncating there. The chance of a larger length is $O(1/\log n)$, the discarded centering divided by the scale tends to zero, and the last fixed fraction of the retained scale contributes a vanishing fraction of the variance.

In these three cases the centered sum of $H_i$ up to $N_t$ is $O_P(\sqrt t)$ by the maximal inequality for the independent centered partial sums and $N_t\le t$. This is negligible compared with $b$. Hence $R_t\le T$ is, up to perturbing thresholds by $o_P(b)$, the event $N_t\ge(t-T)/d$. This last event is equivalent to the sum of the first $\lceil(t-T)/d\rceil$ lengths being at most $t$. At one the index is $n+sn/\log n+O(1)$ and its centering is $n\log n+sn+o(n)$. Above one the index is $n+sb/d+O(1)$ and the time minus its centering is $-s$ times the sum scale, up to rounding. Bracket the perturbed thresholds by fixed small multiples of $b$ and use the continuity of the limiting laws. The resulting limit is $\Pr(Z\le -s)$.

For $\alpha>2$ the unfinished portion divided by $\sqrt t$ tends to zero in probability by a union bound over the first $\lfloor t\rfloor+1$ lengths. Center the loss by $(d/\mu)t$. Its fluctuation is the sum of $H_i-(d/\mu)L_i$ up to $N_t$ with negligible error. Since $N_t/n\to1$ in probability at these times, the fixed-index central limit theorem applies by the maximal inequality on a shrinking relative neighborhood of $n$. The normal symmetry gives the stated sign. In all five cases replacing $T$ in the radius comparison by $T+o(b)$ or $T-o(b)$ gives the same limit, using $b=\kappa_\alpha T^\alpha$ below one.

## Argument 2 · Why the plane controls the finite surface

For any $w\to\infty$ with $w=o(b)$, a projected ball of radius $T-w$ has normalized area at most $2\pi(\cosh(T-w)-1)/V=O(e^{-w})$. This gives the lower bound $\Pr(R_t\le T-w)-O(e^{-w})$.

For the upper bound take $w=6\log T$. Separate the first four completed runs and discard the event that any of those lengths exceeds a constant $M>1$, at cost at most $4M^{-\alpha}$. For the times in the result eventually $t>4M$. Conditional on those four lengths in $[1,M]$, the endpoint already has a uniformly bounded $L^2$ density in unnormalized area.

To see this, the density of the distance after two runs $a,b$ in the variable $z=\cosh r$ is the arcsine density on $[\cosh(a-b),\cosh(a+b)]$. Radial area is $2\pi\,dz$. Its $L^{4/3}$ norm is uniformly bounded since the interval has length $2\sinh a\sinh b$ bounded below. Convolving two such radial densities on the hyperbolic isometry group, with the rotation subgroup of mass one, gives an $L^2$ bound by Young's inequality. Projection to the quotient preserves a bound depending on $M$ and the starting injectivity bound. Only a bounded number of translates of the starting ball of radius $4M$ can overlap, by packing disjoint smaller balls about the orbit of the start.

Given these lengths the remaining displacement is isotropic about the new starting point. Its conditional radius law is independent of that point. Conditional on remaining radius $r$, this acts on the first density by spherical averaging. By [Golubev–Kamber, Proposition 1.4](https://arxiv.org/pdf/1712.10149#page=3) the mean-zero operator norm is at most $(1+r)e^{-r/2}$. At $r\ge T+w$, Cauchy–Schwarz bounds the total variation contribution by $C_M\sqrt{V}(1+T+w)e^{-(T+w)/2}=o(1)$. A shorter remaining displacement forces $R_t\le T+w+4M$ by the triangle inequality in the lift. This gives

$$
 D_V(t)\le \Pr(R_t\le T+w+4M)+4M^{-\alpha}+o(1).
$$

First pass to large $V$, then let $M$ tend to infinity. The radii on both sides have the same limiting probabilities, proving the claimed profiles. The spectral hypothesis enters only in the upper bound. In particular, one cannot infer it from the simulations.

## Attempts to break the result

**A singular initial point.** With probability $t^{-\alpha}$ no turn has occurred at time $t\ge1$. This entire mass lies on a projected circle of zero area. Treating the walk as having a density at every positive time fails. The first-four-run split handles the atom without pretending it is smooth.

**A surface with a slow mode.** In a numerical negative control at spectral parameter $i\,0.28$ and radius 35, the spherical multiplier exceeds the bound used above by a factor of about 766. This does not refute the conditional theorem. It shows why the spectral assumption cannot simply be dropped from this argument.

**A finite grid can mislead.** A separate simulation took real geodesic steps in upper half-plane coordinates and identified sheets of the modular surface using integer matrices. At level 16,319 and time 24.865 the held-out event chosen by a sheet-only classifier showed a probability difference of about 0.00037 with standard error 0.00112. Yet the no-turn probability alone is about 0.201. Even a perfectly mixed sheet label cannot certify full position mixing.

**Numerical checks.** A direct hyperbolic cosine-law simulator at $\alpha=1/2$, $T=1,048,576$, $s=1$ found 38,157 of 80,000 lifted positions within radius $T$, compared with an asymptotic probability of 0.47950. The binomial standard error is about 0.00177. Three hundred extreme-distance checks used independent high-precision arithmetic. A separate coordinate walk tested the height identity, and a full-matrix calculation checked 3,500 sheet labels. The archive includes other exponents and all the finite-size misses. At the borderline $\alpha=2$, the observed fraction at $s=1$ was 0.227 versus a limiting 0.159 even at $n=32,768$. Convergence at the border can be slow. None of the trials measured the full limiting total variation directly.

## What was already known

[Golubev and Kamber](https://arxiv.org/abs/1712.10149) treat fixed-length walks and Brownian motion, including smoothing and passage from an escape estimate to cutoff. [Bordenave and Mathien](https://arxiv.org/abs/2502.06325) treat a single geodesic with a randomized start. [Orsingher, Ricciuti and Sisti](https://arxiv.org/abs/1510.02883) study motion among hyperbolic obstacles. [Gnetov and Konakov](https://arxiv.org/abs/2512.04667) study a scaled random walk on the covering space. [Vergara](https://arxiv.org/abs/2611.09890) studies a fractional diffusion equation. The heavy-tail sum limits themselves are classical.

Our proposed contribution is the full position mixing profile in physical time for unit-speed Pareto flights, including the two boundary laws and a point start. The argument adapts known tools. A separate proof may allow more general spectral assumptions. No search establishes priority, and no outside referee has reviewed this note.
