## Abstract

A rotating star marks different vertical strips of a transit with different Doppler shifts. Does repeated spectroscopy determine what blocks each strip? For a fully visible transit on one side of the projected equator, with rigid rotation and a known quadratic limb law, we give sharp noiseless counts. An opaque mask with at most $m$ intervals per strip is identifiable within that class from $2m$ distinct profiles. Ruling out *any* other fractional opacity requires $2m+1$ in the worst case. Both results hold for $1\le m\le3$, including strips through a planet and two separate ring segments. The key step proves a Chebyshev property of the quadratic stellar kernel through order seven. We also exhibit a failure of practical distinguishability. Two masks differing by 0.478 in average absolute opacity across a patch differ in missing light by less than $2.18\times10^{-12}$ per unit projected length throughout a range of stellar positions. An exact rational polynomial bound certifies this over the continuum.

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

**Theorem.** For $m=1,2,3$, consider an opaque strip $H$ that is the indicator of at most $m$ disjoint intervals. Endpoints and null sets have no significance.

1. Any $2m$ profiles as above determine $H$ uniquely among such indicators. In general $2m-1$ do not.
2. Any $2m+1$ profiles determine $H$ uniquely among all measurable $0\le T\le1$. Given $2m$ profiles and an $H$ with exactly $m$ intervals and all $2m$ endpoints distinct and interior, there are other fractional masks with the same readings.

These are per-strip statements without a symmetry assumption or relations tying different strips together. For example, a single solid chord takes two profiles to recover with its model known, and a third to exclude every translucent impostor. A strip through a three-part silhouette takes six and seven respectively. The theorem does not recover an arbitrary fractional mask in the absence of a binary solution.

### The kernel calculation

We show that for $1\le n\le7$ every $n$ weights form a Chebyshev system on $[L^2,U^2]$. This means that the evaluation determinant at any $n$ distinct points never vanishes. The property also holds after choosing any subset.

For $n=1$ the weight is positive. For $n\ge2$, fix $z$ and form the Wronskian of the weights with derivatives of orders $0,\ldots,n-1$ as columns. In row $i$ write $s=\alpha_i-z>0$. Multiply the row by $s^{n-3/2}$. After changing the sign of the first derivative column and removing nonzero column constants from higher derivatives, these columns evaluate

$$
F(s)=a s^{n-3/2}+b s^{n-1}+c s^{n-1/2},
\qquad G(s)=\tfrac b2 s^{n-2}+c s^{n-3/2}
$$

and the monomials $s^{n-3},\ldots,1$. There are no monomials when $n=2$. Put $d=n-2$, $r=\sqrt{s}$ and

$$
K=\prod_{j=1}^{d}\frac{2j+1}{2j}.
$$

Differentiating $d$ times **in $s$** and dividing by $d!$ gives

$$
F_d=aKr+(n-1)b r^2+\tfrac{2n-1}{3}cK r^3,\qquad
G_d=b/2+cKr .
$$

For $n=2,\ldots,7$, the margin $6(n-1)-(2n-1)K$ is positive. At $n=7$ it equals $207/256$. Thus $F_d>0$ using $r\le1$ and $c\ge-b/2$. The margin is negative at order eight, so this argument alone gives no further threshold for the full coefficient range.

Put $A=aK$, $C=cK$, $P=3F_d$, $Q=2G_d$. With primes now denoting differentiation **in $r$**, we obtain

$$
\begin{aligned}
8(n-1)(P'Q-PQ'-3Ab)
  = r\{&3[4(n-1)b+(4n-3)Cr]^2\\
       &+(4n-1)(4n-5)(Cr)^2\}.
\end{aligned}
$$

The right side is positive since $b>0$. Thus $G_d/F_d$ strictly decreases. A vanishing determinant at the distinct $s_i=\alpha_i-z$ would give a nonzero combination of $F,G$ and a polynomial of degree at most $d-1$ with $n$ distinct zeros. Rolle’s theorem applied $d$ times leaves at least two zeros of a combination of $F_d,G_d$, impossible by positivity and strict monotonicity. The polynomial alone cannot have $n$ roots either. This proves that every required Wronskian is nonzero.

For completeness, nonvanishing for every initial Wronskian implies the stated evaluation property by induction. Divide all functions by the positive first one and differentiate the remaining ratios. The initial Wronskians of these new functions are the original ones divided by the first function raised to the original Wronskian order, by the product rule and expansion along the constant column. The first new function has constant nonzero sign and can be sign-adjusted. A combination with $n$ distinct zeros would therefore give a differentiated combination with $n-1$ zeros at order $n-1$. The case of a constant ratio cannot produce distinct zeros. This is the usual Chebyshev-system argument.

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
