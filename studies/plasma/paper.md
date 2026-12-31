## Abstract

When a radio ray passes through a spherical shell of cold plasma, several different altitudes can share the same refractive radius. We prove a sharp relation between this multiplicity and the amount of local frequency information needed to recover the profile. With at most $m$ branches, the angular response and its first $m-1$ derivatives in inverse squared frequency suffice. In general one fewer derivative leaves infinitely many profiles. For three branches, ray angles and both phase and group delays at one frequency can agree exactly despite a 766 m shift in a layer crossing. The frequency slope of the group delay distinguishes the profiles. These statements assume noiseless angular coverage and a collisionless, unmagnetized radial model.

## Background and geometry

Nonuniqueness of ionospheric profiles with a valley is longstanding. Paul [1] considered phase and virtual heights in ionograms, and Beloff et al. [2] studied regularization in vertical sounding. The spherical occultation problem uses refractive radius and Abel inversion [3]. The related neutral-atmosphere ducting problem has multiple inverse branches [4]. Here we study rays transmitted across a plasma shell from its lower to its upper boundary. They traverse all its layers. This differs from a vertical ionogram whose rays turn, and from a limb occultation with two external endpoints.

Let $R$ be a reference radius, $u=(r/R)^2\in[u_0,u_1]$, and $\zeta=(f_0/f)^2$. For the elementary plasma law [5], put

$$
 n^2=1-\frac{f_p(r)^2}{f^2},\qquad B(u)=u\,\frac{f_p(r)^2}{f_0^2},
 \qquad X_\zeta(u)=u-\zeta B(u).
$$

Here $f_p^2$ is proportional to electron density. At the reference frequency write $X=X_1$. Its square root is the refractive radius in units of $R$. Assume $0<X<u$, with known endpoint values, and a continuous profile composed of finitely many strictly monotone smooth branches with nonzero derivative on each branch interior. The number of preimages of a regular level is at most $m$.

The conserved dimensionless impact parameter is $p=nr\sin\alpha/R$, with $\alpha$ measured from the radial direction. Set $a=p^2$ and use only rays with $a<\min X_\zeta$. Let $d\ell=dr/r=du/(2u)$. The angle accumulated in the shell divided by $p$, phase path in units of $R$, and group delay in units of $R/c$ are respectively

$$
 A_\zeta(a)=\int\frac{d\ell}{\sqrt{X_\zeta-a}},\qquad
 P_\zeta(a)=\int\frac{X_\zeta\,d\ell}{\sqrt{X_\zeta-a}},\qquad
 G_\zeta(a)=\int\frac{u\,d\ell}{\sqrt{X_\zeta-a}} .
$$

Indeed $d\theta=\tan\alpha\,dr/r$ and path length is $dr/\cos\alpha$. The group index is $1/n$ under this plasma law. Frequency derivatives below hold $p$ fixed. A data set indexed by launch angles would require regridding by $p$ using the boundary indices.

## How many frequency derivatives?

The algebraic step is the finite signed Markov moment problem, see Gosse and Runborg [6, problem (5) and Theorem 2]. A closely related threshold for derivatives and sublevel moments appears for gravitational lenses in EDGE-Public [7, Appendix C, Theorem 2.1]. Our question is which angular, frequency and delay data provide these moments for a plasma, and how far the ambiguity can move a physical layer.

**Theorem.** Knowledge of $\partial_\zeta^j A_\zeta(a)|_{\zeta=1}$ for $0\le j<m$ on any nonempty open interval of transmitted impact parameters determines $X$ uniquely. For $m\ge2$ this consecutive derivative count is sharp in the worst case. If a band contains $m$ regular branches, the data through order $m-2$ admit infinitely many local alternatives under the strict assumptions above.

**Step 1. Recover weighted level distributions.** Denote pushforward under $X$ by $X_\#$. Differentiation gives

$$
 \left.\partial_\zeta^j A_\zeta(a)\right|_1
 = (1/2)_j\int (t-a)^{-j-1/2}\,d[X_\#(B^j d\ell)](t),
$$

where $(1/2)_j$ is a rising factorial. Each transform determines its compactly supported measure. For two equal transforms, analyticity extends the equality to all $a$ below both supports. Expanding at $a=0$ gives every moment in $1/t$ after weighting the measure by the strictly positive $t^{-j-1/2}$. Polynomial approximation on the compact reciprocal interval proves uniqueness. Since $u=B+X$, triangular expansion recovers all measures

$$
 \mu_k=X_\#(u^k d\ell),\qquad 0\le k<m.
$$

**Step 2. Recover the crossing radii.** Fix a regular value $t$ distinct from both endpoint values. Along increasing $u$, let the crossings be $\xi_i$ and give them signs $\sigma_i=+1$ at an exit from $\{X<t\}$ and $-1$ at an entry. The boundary contributions to the following expressions are known. Removing them from $2\mu_0((-\infty,t))$ gives $\sum_i\sigma_i\log\xi_i$. Removing them from $2k\mu_k((-\infty,t))$ gives $\sum_i\sigma_i\xi_i^k$ for $k=1,\dots,m-1$.

Form the rational function

$$
 Q(z)=\frac{\prod_{\sigma_i=1}(1-z\xi_i)}
            {\prod_{\sigma_i=-1}(1-z\xi_i)} .
$$

The power sums determine the series of $\log Q$ and hence of $Q$ through degree $m-1$ at zero. The logarithmic sum gives the ratio of the leading products. The difference in numerator and denominator degrees is fixed by endpoint membership in the sublevel set.

For two candidate functions, cross-multiplication gives products of equal degree, at most $m$, since their degrees equal half the combined number of crossings. The constant and all coefficients up to degree $m-1$ agree from the series. The leading coefficients agree by the product ratio. Thus the rational functions agree identically. The disjoint simple zeros and poles determine every crossing and sign. This holds away from finitely many exceptional levels. Continuity recovers the entire profile.

**Step 3. Sharpness.** Inside a compact regular band of multiplicity $m$, retain only the logarithmic sum and the power sums through degree $m-2$. Their Jacobian with respect to the $m$ crossing positions has rank $m-1$. After scaling each column by $\sigma_i\xi_i$ and removing constant row factors, it is a rectangular Vandermonde matrix with distinct nodes. Every choice of $m-1$ columns is invertible. Perturb one inverse branch by a smooth bump in a smaller band. Solve the remaining equations for the other branches by the implicit function theorem, uniformly on that compact band. Small enough perturbations preserve ordering, monotonicity and $0<X<u$, and agree with the original near the band edges. These alternatives preserve all the lower cumulative measures exactly, so the lower derivatives agree. Arbitrary bump shapes give an infinite family.

## The three-branch measurement

For $m=3$, $A_1$ recovers $\mu_0$ and $G_1$ recovers $\mu_1$. The phase path $P_1$ adds no independent measure. Neither does the first frequency derivative of $A$. But

$$
 \left.\partial_\zeta G_\zeta(a)\right|_1
 =\frac12\int (t-a)^{-3/2}\,[d\mu_2(t)-t\,d\mu_1(t)]
$$

recovers the missing second moment. This offers a measurement alternative to taking two derivatives of the angle.

At three crossings $x<y<z$ with signs $+,-,+$, let $s=x+z-y$, $v=xz/y$ and $Q_2=x^2+z^2-y^2$. Then

$$
 y=\frac{Q_2-s^2}{2(s-v)},\qquad
 y(s-v)=(y-x)(z-y)>0.
$$

The remaining crossings are the roots with sum $s+y$ and product $vy$. This calculation also exposes sensitivity when two layers nearly merge.

## A 766 m ambiguity invisible in three channels

Take $R=6371$ km, $1.06\le u\le1.10$ and

$$
 h=(u-1.08)/0.01,\qquad X(u)=1.04+0.005(h^3-3h).
$$

Here $1.03\le X\le1.05<u$. At a level $t=1.04+0.005c$ with $|c|\le1/2$, denote the three crossings by $x,y,z$. Leave $s,v$ fixed, replace $y$ by

$$
 Y=y+\delta,\qquad \delta=0.00025(1-4c^2)^3 ,
$$

and replace $x,z$ by the ordered roots with sum $s+Y$ and product $vY$. Outside this band keep the original profile. At $c=0$, the middle crossing moves from $u=1.08$ to $1.08025$, corresponding to 766.27 m. The endpoints and the original turning levels remain fixed.

We check that this defines a profile. The outer cubic roots have $1.64<|h|<1.82$, and the middle has $|h|<0.17$. Their $u$ derivatives with respect to $c$ are $0.01/[3(h^2-1)]$, so the outer slopes lie between 0.0014 and 0.002 and the middle between $-0.0035$ and $-0.0033$. Write $D=z-x>0.0328$. If $e$ is the shift of the smaller root, then

$$
 e(D+\delta-e)=\delta(v-x).
$$

Because $x<v<z$, the smaller solution has $0\le e\le\delta$ and the larger root shifts by $\delta-e$. Putting $\ell=\delta-e$ and using the product of the shifted roots gives
$$
 \ell(D-\delta+\ell)=\delta(z-v).
$$
The two implicit denominators are $D+\delta-2e$ and $D-\delta+2\ell$, both bounded below by $D-\delta$. With $|v'|<0.008$, $|D'|<0.004$ and $|\delta'|<0.00086$, differentiating either equation bounds the shift derivative by

$$
 \frac{0.00086D+0.00025(0.008+0.002+0.004)}
      {D-0.00025}<0.001 .
$$

All branches therefore retain their slope signs and remain separated. The shifts join smoothly through second derivatives at the band edges.

The angular, phase and group observations agree at every transmitted angle. For the second cumulative measure the alternative minus the original is

$$
 \Delta M_2(t)=\Delta\mu_2((-\infty,t))=\tfrac12(s-v)\delta>0
$$

in the band interior. Integration by parts gives the signed separating signals

$$
 \Delta A''(a)=\frac{15}{8}\int\frac{\Delta M_2(t)}{(t-a)^{7/2}}dt,\qquad
 \Delta G'(a)=\frac{3}{4}\int\frac{\Delta M_2(t)}{(t-a)^{5/2}}dt .
$$

Primes here denote $\zeta$ derivatives. Both are strictly positive for every transmitted ray.

## Checks and implications

Direct integration along the original and changed branches agrees with the cumulative formulas. The first four channels $A,P,G,\partial_\zeta A$ agree to within $10^{-12}$ in the dimensionless checks. Converting the group derivative to physical delay per unit change of log frequency multiplies by $-2R/c_{\rm light}$.

| Squared impact $a$ | $\Delta A''$ | Group-delay slope difference |
|:--|--:|--:|
| 0, by continuity | $1.29\times10^{-10}$ | $-2.29$ ps |
| 0.5 | $1.28\times10^{-9}$ | $-11.77$ ps |
| 0.9 | $1.45\times10^{-7}$ | $-344$ ps |
| 0.99 | $5.32\times10^{-6}$ | $-4517$ ps |

Thus a one-percent frequency shift corresponds to only about 45 ps of first-order separation even in the last row. A single precise delay at the reference frequency can miss the structure entirely. A frequency sweep adds distinct information. Lean verifies the three-crossing algebra, determinant and second-moment identities. The program also checks 59 exact rational inversions.

The theorem assumes an open continuum of launch parameters and uses analytic continuation. Its uniqueness guarantee can be very poorly conditioned. It does not determine a sufficient finite number of observing frequencies, nor does it incorporate magnetic splitting, absorption, lateral gradients, drifting plasma or wave propagation at a turning point. These can overwhelm the predicted delays. The example is synthetic and concerns a through-shell geometry, without a claim that standard GNSS occultation can measure the required derivatives.

## References

1. A. K. Paul, [Phase Height and the Ionospheric Valley Ambiguity](https://doi.org/10.1002/rds196614441), 1966, abstract on the remaining ambiguity with phase information.
2. N. Beloff et al., [Reconstruction of nonmonotonic height profiles of electron density from vertical sounding ionograms by the regularization method](https://doi.org/10.1029/2000RS002390), 2002, abstract on vertical inversion and stability.
3. S. Zhang et al., [Ionospheric inversion of the Venus Express radio occultation data](https://arxiv.org/abs/1502.01445), Eq. (2).
4. K.-N. Wang et al., [Correcting negatively biased refractivity below ducts in GNSS radio occultation](https://doi.org/10.5194/amt-10-4761-2017), §2.1 and Fig. 1.
5. C. Bianchi et al., [A method to test HF ray tracing algorithm in the ionosphere by means of the virtual time delay](https://arxiv.org/abs/1104.2248), Eqs. (2)–(3).
6. L. Gosse and O. Runborg, [Existence, uniqueness and a constructive solution algorithm for a class of finite Markov moment problems](https://arxiv.org/abs/0809.3714), 2008.
7. EDGE-Public, [Curvature and noise in nonlinear wave-optics lens certification](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/wave-lens-finite-track-nonuniqueness/paper.en.md#appendix-c-the-transverse-source-jet-threshold), Appendix C, Theorem 2.1.
