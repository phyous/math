# What prior work establishes about a bounded mixing window

Research note, 29 December 2026. The literature review and the deduction below are separate. The deduction is a proposed argument for checking. It has had no independent external review.

## Verdict

The strongest defensible target is a **uniform, bounded absolute window for the position law of geodesics on growing compact hyperbolic manifolds**. One concrete family admits a promising unconditional argument for every source radius shrinking at least as fast as a fixed negative power of volume. The same argument does not settle the fixed-radius case. In that regime the proposed Selberg bound could make a real difference.

Two qualifications matter for any priority claim. Bordenave and Mathien already proved bounded windows on a fixed manifold and anticipated a joint limit. Nestoridi and Sarnak already used the crucial multiple-angle inequality on graphs. The investigation below did not identify a paper giving the precise uniform statement on growing three-manifolds. That is a search result, not a guarantee of novelty.

Throughout, curvature is −1. Initial position is uniform in a radius-$\delta$ ball and, given the position, initial velocity is uniform on its unit tangent sphere. At time $t$ we compare the distribution of **position** to normalized Riemannian volume in total variation. The process follows the same geodesic throughout. A point source would give a singular distribution at each fixed time.

## Closest results and what to credit

| Source | What it establishes | Relevance to the candidate |
|---|---|---|
| [Bordenave and Mathien, *Communications in Mathematical Physics* 407, 111 (2026)](https://doi.org/10.1007/s00220-026-05607-3), [preprint §§1–2](https://arxiv.org/pdf/2502.06325#page=3) | Their Definition 1.1 is relative cutoff. Theorem 1.2 and the paragraph following it give an order-one window uniformly in the center as $\delta\to0$ for a **fixed** compact manifold. Theorem 1.3 is relative cutoff as $V\to\infty$ with fixed $\delta$, a near-optimal spectral edge and a condition on the starting point. Theorem 1.4 gives relative cutoff for most starting points under a spectral gap and a Sarnak–Xue density condition. | Immediately after Theorem 1.4 they explicitly anticipate combining limits. Their comment about lacking examples in dimensions ≥3 concerns Theorem 1.3 at the time of writing. It should never be generalized to all mixing results. Credit their support estimate, spherical multiplier and high-frequency estimates, especially Propositions 2.2–2.4. |
| [Nestoridi and Sarnak, *Combinatorica* 43 (2023), Theorem 1.1 and Lemma 4.4](https://arxiv.org/pdf/2103.15176#page=10) | Bounded cutoff window for non-backtracking walk on large-girth Ramanujan graphs. Their proof compares long paths with embedded short paths via Chebyshev polynomials and the inequality for the sine of an integer multiple of an angle. | The three-dimensional argument is a continuous analogue of this proof. Its scalar multiplier is especially simple. One can take a fractional short time to avoid an integer remainder. |
| [Golubev and Kamber, *Geometriae Dedicata* (2019), §§1, 5–8](https://arxiv.org/abs/1712.10149) | Hyperbolic surface distances, fixed-length random walks with a fresh direction at each step, and Brownian motion. They relate spherical averaging to the spectral gap and study congruence families with exceptional spectrum. | The clock and the law differ from one uninterrupted geodesic. Their Proposition 1.4 bounds the nontrivial spherical operator norm by $(1+r)e^{-r/2}$ under the two-dimensional gap. The factor linear in time is important for absolute widths. |
| [Golubev and Kamber, *On Sarnak's Density Conjecture and its Applications*](https://arxiv.org/abs/2004.00373), Theorem 1.9, §2.4 and Lemma 7.1 | In rank one the weak injective radius property gives spherical density. Section 2.4 states the full parameter $\alpha=1$ for principal congruence towers of cocompact arithmetic lattices in $\mathrm{SL}_2(\mathbb R)$ and $\mathrm{SL}_2(\mathbb C)$ from [Sarnak and Xue (1991)](https://doi.org/10.1215/S0012-7094-91-06410-0). | Lemma 7.1(2) gives the **weighted** estimate needed below, with a $V^\varepsilon$ loss. The original Sarnak–Xue paper is cited here through Golubev–Kamber. |

**Normalization correction.** The [published Proposition 2.3](https://link.springer.com/content/pdf/10.1007/s00220-026-05607-3.pdf) of Bordenave–Mathien has an extra factor of two in the denominator. The authors thank Baptiste Dugué for this correction on [p. 7 of arXiv v2](https://arxiv.org/pdf/2502.06325v2#page=7). Use the [corrected expression](https://arxiv.org/pdf/2502.06325v2#page=10). The unit-mass condition $m_0=1$ and the radial Laplace equation both fix the normalization.

## A specific compact tower

Take $E=\mathbb Q(i)$ and a quaternion algebra $D/E$ ramified precisely at the two distinct primes $(2+i)$ and $(2-i)$. These places have norm 5. The ramification set is nonempty and even, so $D$ exists and is a division algebra. It splits at the unique complex place. Choose a maximal order $\mathcal O$. Let $\Gamma_m$ be the image in $\mathrm{PSL}_2(\mathbb C)$ of

$$
\{x\in\mathcal O^1 : x-1\in 3^m\mathcal O\},\qquad m\ge1,
$$

where the superscript 1 denotes reduced norm one. Write $M_m=\Gamma_m\backslash\mathbb H^3$ and $V_m=\mathrm{vol}(M_m)$.

* **Compactness and torsion.** See [Voight, *Quaternion Algebras*, Main Theorems 14.6.1 and 38.4.3 (Hey)](https://doi.org/10.1007/978-3-030-56694-4). Left multiplication on the rank-eight integral lattice $\mathcal O$ embeds each kernel into integral matrices congruent to the identity modulo 3. This kernel has no torsion. Indeed a nontrivial finite-order element would have a nontrivial power of prime order $p$, say $I+3^aB$ with $a\ge1$ and $B$ nonzero modulo 3. For $p\ne3$ its $p$-th power differs from $I$ modulo $3^{a+1}$, and for $p=3$ it differs modulo $3^{a+2}$. Also $-1$ is excluded, so projection does not create torsion.
* **Normal covers.** These are nested finite-index normal subgroups of the base group at $m=1$. Their intersection is trivial by divisibility, so indices and volumes tend to infinity. Each deck group has order $V_m/V_1$ and preserves the lifted metric.
* **Injectivity.** [Katz, Schaps and Vishne, Theorem 6.3](https://arxiv.org/pdf/math/0505007#page=18) give $\operatorname{sys}(M_m)\ge(2/3)\log V_m-O(1)$. Their simplicial volume differs by a fixed factor from hyperbolic volume. Thus **every** center has injectivity radius at least $(1/3)\log V_m-O(1)$.
* **Historical gap.** [Agol, §5, Theorem 5.2](https://arxiv.org/pdf/math/0512560#page=5) states $\lambda_1\ge3/4$ for arithmetic congruence Kleinian groups. The preceding definition uses precisely projective norm-one congruence subgroups of maximal quaternion orders. [Agol, Belolipetsky, Storm and Whyte, Theorem 5.9](https://arxiv.org/pdf/math/0612132#page=11) explicitly allows all arithmetic congruence groups in dimension three. This is sufficient for the unconditional argument. It is not claimed to be the sharpest historical bound.
* **Conditional transfer.** [Burger and Sarnak, *Ramanujan duals II*, Lemma 4.1 and its proof on p. 8](https://link.springer.com/content/pdf/10.1007/BF01243900.pdf#page=8) explicitly reduce the problem for norm-one quaternion congruence groups over an imaginary quadratic field to congruence subgroups of $\mathrm{SL}_2(\mathcal O_E)$ by Jacquet–Langlands. The nonconstant spherical constituents transfer to cuspidal representations. A character factoring through the reduced norm acts trivially on this norm-one group. The split complex place is unchanged. For $\lambda=1+r^2$ the sign convention is the nonnegative hyperbolic Laplacian. The [proposed GL₂ complex-place statement](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30982-L31006) uses this normalization and states $\lambda\ge1$ for nonzero congruence Maass cusp modes. A finite ideal level contains a nonzero integral level. This identifies the intended mathematical bridge. A formal verification of the definitions, formal transfer and acceptance of the claimed theorem are separate matters.

## An unconditional deduction to check for the compact tower

Fix $\beta>0$. For all sufficiently large $V=V_m$, allow **any** $0<\delta\le V^{-\beta}$. Put $T=\tfrac12\log(V/\delta)$. With the historical gap and spherical density estimate alone, the proposed bound for every center is

$$
d_{\rm TV}(T-u)\ge1-C e^{-2u}\quad(0\le u\le T),
\qquad
d_{\rm TV}(T+u)\le C_\beta(1+u)e^{-u/2}\quad(u\ge0).
$$

Here constants can depend on the tower. The proof uses a fixed lower bound on injectivity from covering one compact base. The logarithmic lower bound from Katz–Schaps–Vishne is unnecessary in this shrinking-source argument. Preserving the factor $\delta$ in the support estimate and treating the exceptional spectrum separately are essential.

**Lower estimate.** The support projects from a shell of radii $\max(0,t-\delta)$ and $t+\delta$ in $\mathbb H^3$. For $0<\delta\le1$ its volume is at most $C\delta e^{2t}$ by integration of $4\pi\sinh^2 r$. Divide by $V$ and test the support event.

**Spectral setup.** Use orthonormal scalar eigenfunctions $\phi_j$ in unnormalized volume, counting multiplicity. Write $f$ for the initial probability density and $f_j=\langle f,\phi_j\rangle$. The spherical mean $A_t$ is self-adjoint and gives the position density. Its multiplier at $\lambda=1+r^2$ is $m_t(r)=\sin(rt)/(r\sinh t)$, with the continuous extension at zero. Cauchy–Schwarz and Parseval give

$$
4d_{\rm TV}(t)^2\le V\sum_{j:\lambda_j>0}|m_t(r_j)|^2|f_j|^2 .
$$

**High frequencies, $\lambda_j\ge2$.** Fix $0<h<\min(1/4,\mathrm{inj}(M_1)/4)$. Eventually $\delta<h$. For $s\in[h,2h]$ the lifted radius-$s+\delta$ ball embeds. Put $b=\pi(\sinh(2\delta)-2\delta)$. The hyperbolic cosine rule gives the spherical fraction of the source ball at distance $a$ from its center as $[\cosh\delta-\cosh(a-s)]_+/(2\sinh a\sinh s)$. Thus

$$
\sinh^2s\,\|A_s f\|_2^2
=\frac{\pi}{b^2}\int_{-\delta}^{\delta}(\cosh\delta-\cosh v)^2\,dv
\ll\delta^{-1}.
$$

Integrate over $s\in[h,2h]$ and retain the nonnegative terms with $r_j\ge1$. The integral of $\sin^2(rs)$ on this interval has a positive infimum for $r\ge1$, by continuity, strict positivity and convergence to $h/2$ as $r\to\infty$. Consequently $\sum_{\lambda_j\ge2}|f_j|^2/r_j^2\ll\delta^{-1}$. At $t=T+u$ their contribution to the total variation bound squared is $O(e^{-2u})$.

**Near the edge, $1\le\lambda_j<2$.** The normalized radius-$h$ ball average acts by a scalar bounded below by a fixed positive constant on this range. This follows by averaging the positive multipliers for $0\le r\le1$ and $0\le s\le h$. Bessel's inequality applied to the normalized indicator of the ball about $x$ now gives $\sum_{1\le\lambda_j<2}|\phi_j(x)|^2\ll1$. Integrate against the probability density $f$ and use Jensen to get the same bound for the coefficients. Since $|m_t|\le t/\sinh t$, this contribution is $O(\delta t^2e^{-2u})$.

**Exceptional terms, $0<\lambda_j<1$.** Put $\sigma_j=\sqrt{1-\lambda_j}$ so $0<\sigma_j\le1/2$. The spherical function $\sinh(\sigma_j t)/(\sigma_j\sinh t)$ decays like $e^{-(1-\sigma_j)t}$ for each fixed $\sigma_j>0$. Radial Haar density grows like $e^{2t}$, giving the integrability exponent $p_j=2/(1-\sigma_j)$. Each spherical copy contributes one scalar eigenfunction. [Golubev–Kamber, Lemma 7.1(2)](https://arxiv.org/pdf/2004.00373#page=39) with $\alpha=1$, by their Theorem 1.9 and §2.4, gives for every $\varepsilon>0$

$$
\sum_{0<\lambda_j<1} V^{\sigma_j-1}\ll_\varepsilon V^\varepsilon.
$$

For completeness, set $D(x)=\sum_{0<\lambda_j<1}V^{\sigma_j}|\phi_j(x)|^2$. Full eigenspaces are included, making $D$ invariant under every deck transformation. The radius-$h$ ball multiplier is bounded below uniformly here too, since $\sinh(\sigma s)/(\sigma\sinh s)\ge s/\sinh s$. Cauchy–Schwarz on the average therefore gives $D(x)\ll_h\int_{B(x,h)}D$. The $V/V_1$ deck translates of this ball are disjoint by the choice of $h$. Summing and integrating the eigenfunctions gives

$$
\sup_xD(x)\ll V^{-1}\sum_{0<\lambda_j<1}V^{\sigma_j}\ll_\varepsilon V^\varepsilon,
\qquad
\sum_{0<\lambda_j<1}V^{\sigma_j}|f_j|^2\ll_\varepsilon V^\varepsilon.
$$

The second inequality follows by Jensen. For $t\ge1$, use $|m_t(i\sigma)|\ll t e^{-(1-\sigma)t}$ uniformly, including the limit $\sigma\to0$. At $t=T+u$ the contribution to the squared bound is at most

$$
C_\varepsilon\,t^2 V^\varepsilon\delta^{1/2}e^{-u}.
$$

Choose $0<\varepsilon<\beta/2$. Since $\delta\le V^{-\beta}$, we have $V^\varepsilon\le\delta^{-\varepsilon/\beta}$ and $T\le(1+1/\beta)\log(1/\delta)/2$. Thus the positive power of $\delta$ absorbs $T^2$ uniformly, even if $\delta$ shrinks faster than every power of $V$. Taking square roots yields the proposed late bound.

**Why this does not prove the fixed-radius result.** At fixed $\delta$ the density bound still has a $V^\varepsilon$ loss, and the near-edge estimate also loses powers of $\log V$. A fixed positive $\varepsilon$ cannot be made to depend on volume without controlling its implicit constant. A full spectral gap at 1 removes exceptional terms, and the short-time multiple-angle argument then controls the edge. A new estimate of weighted exceptional mass could provide another route.

## Other evidence and search limits

* [Magee, Roig-Sanchis and Thomas, August 2026, Theorem 1.1 and Remarks 1.2–1.3](https://arxiv.org/pdf/2608.00386#page=1) prove near-optimal gaps on closed hyperbolic three-manifolds for two-torsion line bundles. Equivalently they control the odd functions under a free involution. This leaves the even scalar modes uncontrolled. [Hide–Magee](https://arxiv.org/abs/2107.05292) concern surfaces, and [Magee–Puder–van Handel](https://arxiv.org/abs/2504.08988) prove results on relative gaps for random covers of surfaces. Base modes persist in a cover.
* [Sarkar](https://arxiv.org/abs/1903.00825) gives uniform exponential correlation estimates in congruence covers. A correlation estimate for smooth test functions alone does not give this total variation window or its coefficient of $\log V$. [Lutsko (2026), Theorem 3 and §3](https://arxiv.org/pdf/2608.18236#page=3) reviews the $V^\varepsilon$ loss in the classical arithmetic lattice density result and considers a different setting of geometrically finite groups.
* [Optimal expansion in unitary groups I (2025), §6](https://arxiv.org/abs/2509.09047) treats walks on quotients of Bruhat–Tits buildings over non-Archimedean local fields. It also points to the bounded-window graph result above.
* [Blomer–Brumley, Theorem 1](https://arxiv.org/pdf/1003.0559#page=2) gives the stronger historical GL₂ local exponent bound $7/64$ over number fields. Over $\mathbb C$, the normalized local absolute value is the square of the ordinary modulus. In the spherical normalization $\lambda=1-\sigma^2$ this corresponds to $|\sigma|\le 7/32$, after transfer. The proposed unconditional proof deliberately uses the directly stated geometric bound $3/4$ for the eigenvalue.

Searches on 29 December 2026 used arXiv author, title and all-field searches, Crossref bibliographic results, an initial OpenAlex pass and the bibliographies of the papers above. Queries included “cutoff hyperbolic manifolds”, “geodesic cutoff”, “bounded cutoff window”, “cutoff shrinking manifold”, “cutoff geodesic hyperbolic Brownian”, “Sarnak Xue density”, “Sarnak Xue multiplicity”, “geodesic cutoff Ramanujan”, “spectral gap Kleinian” and author searches for Mathien, Kamber and Magee. The published and preprint versions of Bordenave–Mathien were compared. OpenAlex searches were subsequently rate limited. Searches of titles and abstracts can miss a bound in a proof, an unpublished note or a result expressed in different terminology. A final priority review should check the latest citing papers and the precise result with specialists before advertising a discovery.

