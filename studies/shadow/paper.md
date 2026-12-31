## Abstract

A rotating star marks different vertical strips of a transit with different Doppler shifts. Does repeated spectroscopy determine what blocks each strip? For a fully visible transit on one side of the projected equator, with rigid rotation and a known quadratic limb law, we give sharp noiseless counts. An opaque mask with at most $m$ intervals per strip is identifiable within that class from $2m$ distinct profiles. Ruling out *any* other fractional opacity requires $2m+1$ in the worst case. Both results hold for every finite $m\ge1$. We apply classical moment theory by proving a Chebyshev property for the shifted stellar kernel at every order. We give sharp exponents for the worst error in the resolved strip. We also exhibit a failure of practical distinguishability. Two masks differing by 0.478 in average absolute opacity across a patch differ in missing light by less than $2.18\times10^{-12}$ per unit projected length throughout a range of stellar positions. An exact rational polynomial bound certifies this over the continuum.

## What is measured

Let $x,y$ be sky coordinates in units of stellar radius, with $x$ in the direction of the projected rotational velocity gradient. The planet translates along $x$ without changing its mask. At epoch $i$, a strip of the planet with fixed offset $t$ lies at $x_i=X_i+t$, where $X_i$ is known. Assume a compact allowed vertical interval $[L,U]\subset[0,1)$ with $x_i^2+U^2<1$ for every epoch. The same analysis applies on the lower half after reflection. The strip opacity $T(y)$ lies in $[0,1]$ and can be otherwise arbitrary. Set $\alpha_i=1-x_i^2$ and use the stellar law

$$
I(\mu)=1-u_1(1-\mu)-u_2(1-\mu)^2=a+b\mu+c\mu^2,
\qquad
u_1,u_2\ge0,\quad 0<u_1+u_2\le1 .
$$

Then $a\ge0,\ b=u_1+2u_2>0,\ -b/2\le c=-u_2\le0$. In units where the central brightness is one, the ideal missing light per unit projected length is

$$
M_i(t)=\int_L^U T(y)f_i(y^2)\,dy,\qquad
f_i(z)=a+b\sqrt{\alpha_i-z}+c(\alpha_i-z).
$$

A “profile” means the function of strip position $t$ after subtracting a calibrated out-of-transit reference and resolving the velocity axis. We require distinct $\alpha_i$ at the strip under study. Taking all strips on one side of the stellar meridian at every epoch is one way to arrange this. Opposite velocities of the same magnitude repeat a weight. With distinct $X_i$ an isolated collision at a particular $t$ does not affect an almost-everywhere statement about the two-dimensional mask.

This model takes the velocity-strip limit of line-profile spectroscopy [1, 2]. A common, known, integrable local broadening kernel with nonzero integral leaves exact uniqueness intact if the convolved profile is measured continuously on the whole velocity axis. Its Fourier transform is nonzero near zero. A compactly supported difference has an entire Fourier transform and hence vanishes if the convolution vanishes. That argument gives no stable deconvolution. The theorem assumes instantaneous, noiseless profiles or the equivalent resolved information.

## The sharp profile counts

**Theorem.** For any integer $m\ge1$, consider an opaque strip $H$ that is the indicator of at most $m$ disjoint intervals. Endpoints and null sets have no significance.

1. Any $2m$ profiles as above determine $H$ uniquely among such indicators. In general $2m-1$ do not.
2. Any $2m+1$ profiles determine $H$ uniquely among all measurable $0\le T\le1$. Given $2m$ profiles and an $H$ with exactly $m$ intervals and all $2m$ endpoints distinct and interior, there are other fractional masks with the same readings.

These are per-strip statements without a symmetry assumption or relations tying different strips together. For example, a single solid chord takes two profiles to recover with its model known, and a third to exclude every translucent impostor. A strip through a three-part silhouette takes six and seven respectively. The theorem does not recover an arbitrary fractional mask in the absence of a binary solution.

### The kernel at every order

The argument uses classical Chebyshev systems and the theory of bounded-density moment problems [7,8]. For the stellar kernel the essential check is that at **any** finite order $n$ the chosen shifts form an extended Chebyshev system on $[L^2,U^2]$. In other words every nontrivial real combination has at most $n-1$ zeros there, counted with multiplicity.

Write $f(s)=a+b\sqrt s+cs$ on $0<s\le1$. It is strictly positive because $a\ge0,b>0,c\ge-b/2$. Start with the Wronskian of $f,f',\ldots,f^{(n-1)}$ at a common $s$. Its matrix $H$ has entries $f^{(i+j)}(s)$ indexed from zero. For $n=1$ this is positive. For $n\ge2$ the principal submatrix $B$ indexed from 1 to $n-1$ is strictly negative definite. Indeed
$$
  -f''(s)=\frac b4 s^{-3/2}
     =\frac{b}{4\Gamma(3/2)}\int_0^\infty e^{-st} t^{1/2}\,dt .
$$
Differentiation under this integral is justified at every finite order on compact subintervals of $s>0$. For a nonzero real vector $v$, the quantity $-v^TBv$ is the integral of the square of the nonzero polynomial $\sum_{i=1}^{n-1}v_i(-t)^{i-1}$ against a measure positive on $(0,\infty)$. The Schur complement of $B$ is $f(s)-w^TB^{-1}w\ge f(s)>0$, where $w$ is the first column below its initial entry. Thus $H$ is nonsingular.

When every initial Wronskian of a list of functions is nonzero, divide by the first function and differentiate the remaining ratios. Each initial Wronskian of $k$ such derivatives equals the original one of order $k+1$ divided by the $(k+1)$st power of the first function. Rolle's theorem, retaining zeros with their multiplicities, gives the claim by induction. A combination proportional to the first function has no zeros, and a vanishing combination is excluded by nonsingularity.

Apply this argument first in $s$. The matrix evaluating the first $n$ derivatives starting at order zero at any $n$ distinct values $s_i$ is nonsingular. Now hold $z$ fixed and set $s_i=\alpha_i-z$. This matrix, up to alternating column signs, is the Wronskian in $z$ of the $n$ shifted weights. The same holds for every initial subsystem. Apply the argument again in $z$ to obtain the desired extended Chebyshev property. The proof works more generally for smooth positive $f$ such that $-f''$ is the Laplace transform of a positive measure with infinite support and finite exponentially weighted moments at all required orders.

The earlier calculation checked only $n\le7$ by a coefficient inequality. That inequality changes sign at eight. This is a limitation of the earlier proof. Its polynomial identities remain in the Lean file as finite checks.


### Distinguishing masks

For any $k$ ordered points inside $[L,U]$, take $k+1$ weights and evaluate them at the squared points and a final variable $y^2$. This determinant $D(y)$ is a linear combination of the weights. It vanishes at the specified points and changes sign at each, with no other zeros. Indeed the determinant has constant sign on the connected region of strictly ordered nodes, and a column transposition reverses it.

The nonzero signs of a difference of two indicators, each with at most $m$ intervals, change at most $2m-1$ times. In an alternating sequence of signs, successive positive runs separated by a negative must use different intervals of the first mask, and vice versa for the second. Choose the determinant roots at the sign transitions, allowing a root in a gap where the difference vanishes. Adjust its overall sign. A nonzero difference on a set of positive measure then integrates strictly positively against $D$, contradicting equal moments. This proves the first upper bound.

For arbitrary $T$, the sign of $H-T$ is nonnegative within opaque intervals and nonpositive outside. Choose the roots at the interior endpoints of $H$. At most $2m$ are needed. The same integral argument proves the second upper bound. In fact, writing $D=\sum_i q_i f_i(y^2)$ and normalizing $\sum_i|q_i|=1$ gives the diagnostic

$$
\int_L^U |D(y)|\,|H(y)-T(y)|\,dy
 \le \max_i|M_i(H)-M_i(T)|.
$$

The weight can be extremely small. Replacing it with one in this inequality would be incorrect.

For the first lower bound, vary the $2m$ distinct interior endpoints. The Jacobian of $2m-1$ moments consists of signed evaluations at those endpoints. Every maximal minor is nonzero. The implicit function theorem gives a local one-parameter family of different ordered endpoints with the same moments.

For the second lower bound, choose one positive-length subinterval in each of the $2m+1$ regions alternating outside and inside $H$. Integrate the $2m$ weights over each subinterval to form a matrix. Its maximal minors are nonzero with the same sign, by multilinearity and integration of ordered determinants. The vector of signed minors lies in its nullspace and alternates signs. Take the first entry positive, rescale to maximum absolute entry one, and add these constants to $H$ on the corresponding subintervals. The result remains between zero and one. A further factor strictly between zero and one gives a continuum of fractional alternatives. Both constructions extend over an open range of strips by continuity, so a full profile need not resolve these ambiguities.

## How much error can remain hidden?

Let $D$ be the integral of absolute opacity difference over one strip $[L,U]$ of positive length. Let $E$ be the largest absolute difference of the stated strip measurements. Put $d=2m-1$ for two opaque masks each of at most $m$ intervals, and $d=2m$ for an opaque mask of at most $m$ intervals against *any* bounded opacity in $[0,1]$. With at least $d+1$ distinct weights, a constant depending on the weights, strip and $m$ gives
$$
 D\le C E^{1/(2d+1)}\ \text{if }L=0,\qquad
 D\le C E^{1/(d+1)}\ \text{if }L>0.
$$
Both exponents are sharp for a fixed finite set of such measurements. For three intervals at the equator the powers are $1/11$ and $1/13$. These are extremely weak inverse guarantees. They control **resolved** profiles, before any attempt to invert instrumental broadening.

### Uniform inequality even for colliding edges

Write $z=y^2$. The kernel argument gives the extended Chebyshev property in $z$ for each initial set of $r+1$ distinct weights. In particular a nontrivial linear combination cannot have $r+1$ zeros counting multiplicity. Use the same successive divisions and differentiations, with each zero of multiplicity $k$ giving a zero of multiplicity $k-1$ at a differentiation step, in addition to the intervening Rolle zeros. All weights are smooth on a neighborhood of the compact strip.

Consequently the evaluation determinant divided by the Vandermonde product is bounded away from zero in absolute value on the whole compact cube of $r+1$ nodes. Indeed the quotient extends continuously to collisions by successive divided differences or Taylor expansion. At a collision its numerator after cancellation is a confluent determinant of derivative columns divided by the respective factorials, with the remaining nonzero node differences divided out. Such a determinant cannot vanish by the multiplicity property.

Take the $r\le d$ sign transitions of the difference $h$ of the two masks as in the paper, with transition positions $t_i$ in the $y$ variable. In the partially transmitting case use the opaque endpoints interior to the strip. Evaluate the determinant with nodes $t_i^2$ and a last variable $z$. Divide out the Vandermonde among the fixed nodes only. The coefficients of the resulting linear combination are uniformly bounded by the same continuous-extension argument for the minors. After choosing the overall sign it multiplies $h$ nonnegatively. Hence
$$
 C E\ \ge\ \int_L^U |h(y)|\prod_{i=1}^r |y^2-t_i^2|\,dy.
$$
For $r=0$ this already bounds $D$. Otherwise remove intervals of radius $D/(4r)$ around all transition points. As $|h|\le1$ at least $D/2$ remains in integral. Each factor there is at least $(D/(4r))^2$, and at least $2L D/(4r)$ when $L>0$. This gives the stated powers since $D\le1$ and $r\le d$.

### Matching pairs

On $[0,h]$ take the sign of $U_{2d}(y/h)$, where $U_j(\cos t)=\sin((j+1)t)/\sin t$ is the second-kind Chebyshev polynomial. It has $d$ interior sign transitions. On $[L,L+h]$ for $L>0$ take the sign of $U_d(2(y-L)/h-1)$. Orient it so that there are $m$ positive intervals. Use the positive regions for the first opaque mask and the negative regions for the competitor, both zero outside the test patch. The competitor has $m$ or $m+1$ intervals respectively in the two comparison classes. Thus $D=h$.

The sign of $U_j$ on $[-1,1]$ integrates to zero against every polynomial of degree below $j$. Substitute $\cos t$ and use sine orthogonality against the square wave $\operatorname{sign}(\sin((j+1)t))$. For the equatorial patch use even symmetry and only even powers. Taylor expansion of the analytic weights in $y^2$ gives $E=O(h^{2d+1})$ at the equator. Expanding in $y-L$ gives $O(h^{d+1})$ on the other patch. No larger uniform exponent is possible. These pairs need not describe a plausible planet.

This test does not address [Zhang and Cui’s separate 19 December 2026 single-transit question](https://github.com/DelicateNorman/single-transit-stability/blob/main/proof.md). Their continuous **photometry** combines the strips, includes ingress and egress, and assumes small smooth uniformly convex shapes.

The independent numerical check in `shadow_error.py` compares the rates as the width of each test patch is halved. It uses fixed smooth weights.

## A certified near-degeneracy across a range of stellar positions

Take $u_1=0.4,\ u_2=0.2$, so $I=0.4+0.8\mu-0.2\mu^2$. On any rectangular patch with $|x|\le0.75$ at the epochs of interest, use seven equal bands in $y$ with endpoints $0.39,0.41,\ldots,0.53$. The first mask has opacities $0,1,0,1,0,1,0$ from bottom to top. For the second, add the following exact decimal differences in order.

| Band | Change in opacity |
|---:|---:|
| 1 | $+0.1164815734535922$ |
| 2 | $-0.532286040558444$ |
| 3 | $+1$ |
| 4 | $-0.9869143048611579$ |
| 5 | $+0.5384731442687682$ |
| 6 | $-0.1535790509035807$ |
| 7 | $+0.01782467842704035$ |

The masks can agree everywhere else. We obtained the changes by approximately nulling the six positions $x=0.06,0.23,0.45,0.58,0.70,0.745$ and rounding. The proof uses the displayed numbers directly. Both masks are admissible and their mean absolute opacity difference across the patch is $0.47793697$. For **every** $|x|\le0.75$ the absolute missing-light discrepancy is below $2.18\times10^{-12}$. Relative to the first patch signal it is below $5.4\times10^{-11}$. This is a worst-case ambiguity for unstructured opacity. The two maps are deliberately constructed and do not model a particular observed ring system.

To certify the uniform bound, set $\delta=1-2(x^2+y^2)$. Throughout the rectangle $|\delta|<0.7$. Expand

$$
I=0.3-0.1\delta+\frac{0.8}{\sqrt{2}}(1+\delta)^{1/2}
$$

through degree 95 in $\delta$, replacing $1/\sqrt2$ by $0.7071067811865475244$ with error below $10^{-19}$. The absolute binomial coefficients are at most one. The integrated tail and rounding error together are bounded by $0.14(0.8)(0.7^{96}+10^{-19})/0.3$. Integrating powers in $y$ band by band gives a rational polynomial in $u=16x^2/9\in[0,1]$. If its power coefficients are $p_j$, its degree-95 Bernstein coefficients are

$$
B_i=\sum_{j=0}^i p_j\binom ij\big/\binom{95}j .
$$

This follows by expanding $u^j(u+(1-u))^{95-j}$. The Bernstein weights are nonnegative and sum to one. The maximum $|B_i|$ plus the tail is below $2.18\times10^{-12}$ by the exact calculation in the accompanying code. Direct integration using the circular-arc antiderivative at 1,501 locations agrees within $10^{-15}$ in absolute units.

Any common nonnegative unit-area blur preserves this absolute upper bound if it holds over the full input profile, for example with the patch otherwise surrounded by identical masks. A stronger signal could appear elsewhere, especially when ingress or egress clips the patch. Brightness changes also matter. For $I=0.4+0.6\mu$, the same masks give a discrepancy of about $8.76\times10^{-11}$ at $x=0.75$.

## Interpretation and comparison

De Mooij et al. [2] demonstrated recovery of parameters of particular ring systems from simulated line distortions. Our count addresses the unrestricted strip ambiguity in their quadratic law. Tada [3] characterized a different null space for ingress and egress in a straight-limb photometric approximation, and Pereira et al. [4] tested photometric silhouette recovery. Resolving velocities in the transit interior changes the observation operator. The abstract idea of bounding sign changes with Chebyshev systems belongs to classical moment theory. Related $2k+1$ sampling results for sparse positive point measures appear in Eftekhari et al. [5]. The calculation here concerns bounded opacity, verifies the property for a specific stellar kernel, and gives a continuum counterexample to good practical conditioning.

The counts alone cannot set instrument requirements. A uniform star makes every weight constant. Masks crossing the projected equator can redistribute opacity between $y$ and $-y$ without changing the data. An unknown velocity field or varying local line profile invalidates the strip model. The latter is observed in HD 189733 [6]. No inference of a three-dimensional planet shape, instrument sensitivity or ring detection is intended. A useful next experiment is to inject the pair into a full rotating-star simulator with measured local line profiles and add ingress data to test which assumptions break the cancellation.

## References

1. Collier Cameron et al., [Line-profile tomography of exoplanet transits I](https://arxiv.org/abs/0911.5361), §§2.1–2.2.
2. De Mooij, Watson & Kenworthy, [Characterising exo-ringsystems around fast-rotating stars using the Rossiter-McLaughlin effect](https://arxiv.org/abs/1709.00680), §2, especially equations (1)–(3).
3. Tada, [A Radon Transform Perspective on Exoplanet Transits](https://arxiv.org/abs/2608.13163), §3.2.
4. Pereira et al., [On the Detectability of Planetary Shape Distortions with Shadow Imaging](https://arxiv.org/abs/2612.29542), abstract and §§2–4.
5. Eftekhari et al., [Sparse non-negative super-resolution — simplified and stabilised](https://arxiv.org/abs/1804.01490), §1 and Proposition 3.
6. Gonçalves et al., [Exploring the surface of HD 189733 via Doppler shadow analysis of planetary transits](https://arxiv.org/abs/2603.13463), results on line depth and width.
7. S. Karlin and W. J. Studden, *Tchebycheff Systems. With Applications in Analysis and Statistics*, Interscience (1966).
8. M. G. Krein and A. A. Nudelman, *The Markov Moment Problem and Extremal Problems*, AMS (1977).
