## Abstract

When can two tracks of background sources determine an unknown gravitational lens? We prove a uniqueness theorem for two parallel tracks. For calibrated complex diffraction data at a single source distance, two nonempty open segments of distinct parallel lines suffice if the true travel time is convex transverse to the tracks. We allow arbitrary smooth compact nonnegative competitor densities with no common exterior potential assumed. We recover one-dimensional delay distributions, force agreement of all exterior coefficients and rule out an interior change by a common-secant argument. The curvature threshold is sharp in a worst-case sense. For any $\delta>0$, two lenses with surface density below $\delta$ in critical units and travel-time Hessian at least $-\delta I$ can be indistinguishable on any given finite collection of affine lines. That different lenses can agree exactly along any finite set of lines is not new. It was proved by Tsuzurugi (26 November 2026) [6] and in EDGE-Public [5], and by Tao [7] for one line and for concurrent lines. We add the two-track uniqueness theorem and, on the negative side, the control of curvature at arbitrarily low density.

## The question

Geometric rays probe the stationary points of the travel time. A wave probes an integral over the whole lens plane. Meena [1, §4.1] shows that wave optics distinguishes a particular redistribution of central mass and discusses time-delay contour areas. Section 5 then argues that **any** local degeneracy can be broken in wave optics because it changes the arrival-time surface. The examples here test that last inference. Changing a contour need not change the area assigned to its time bin. Tsuzurugi [6] already gives counterexamples to it, for one source by an area-preserving deformation and for whole lines by alternating patches. The calculation in [1] for the point mass plus sphere is unaffected.

Use dimensionless thin-lens coordinates $x=(X,Y)$ and a source $y=(p,q)$ at fixed distance. The surface density in critical-density units is $\kappa$. Write

$$
\psi(x)=\frac1\pi\int \kappa(z)\log|x-z|\,d^2z,\qquad
\Phi(x)=\tfrac12 |x|^2-\psi(x),\qquad
\Delta\Phi=2(1-\kappa).
$$

With a fixed additive reference, the travel time and amplification are

$$
T_y(x)=\Phi(x)-y\cdot x+\tfrac12 |y|^2,\qquad
F(\omega,y)=\frac{\omega}{2\pi i}\int e^{i\omega T_y(x)}\,d^2x.
$$

The absolute integral uses the usual oscillatory prescription. In our nonuniqueness constructions the phase differences have compact support, so the differences of integrands are absolutely integrable. Source positions, amplitudes and frequencies stay fixed. In geometric optics the image equation is $\nabla\Phi(x)=y$.

A useful physical check is that adding any smooth compact function $P$ to $\Phi$ changes the convergence by $-\Delta P/2$. This signed change has zero total mass and generates precisely the change $-P$ in $\psi$ by integration by parts and $\Delta\log|x|=2\pi\delta_0$. We always keep the **total** convergence nonnegative. Thus the constructed functions correspond to actual nonnegative mass maps, without adding an external potential by fiat.

## A two-track uniqueness boundary

The full finite-line ambiguity is known. Tsuzurugi [6, Theorem 1] constructs, for any $m\ge1$ distinct lines, two smooth nonnegative lenses of equal mass with a common exterior potential whose complex amplifications agree at every positive frequency exactly on those lines. The first version is dated 26 November 2026. For any finite set of source positions it also gives a pair with both densities at most $1-\delta$, for some $\delta>0$ that may depend on the configuration. The version of 4 December extends this density bound to whole lines [6, Proposition 3]. Both versions note that the bound “leaves the shear uncontrolled”. Both prove uniqueness from segments of infinitely many lines when the exterior is fixed. The second version shows that if the fields agree on $m$ lines, then elsewhere their difference starts no earlier than order $m+2$ in frequency [6, Corollary 1]. EDGE-Public [5, Appendix B, Theorem 2.1] gives the finite-line ambiguity together with any prescribed finite order of source derivatives. Tao [7] (22 December 2026) gives exact ambiguity along one line and along any finite family of concurrent lines, with no uniqueness theorem. All of these proofs of the many-line case use the alternating cancellation used below, with central density equal to one or approaching it in the basic constructions. EDGE-Public also gives a sharp derivative threshold on one line [5, Appendix C]. In its simplest case, when the travel times of both lenses have single-interval sublevel sets across the line and share an exterior potential, the value and the first normal derivative on that line determine the lens. Its Appendix A treats acquisition at different lens strengths. Those are important distinctions here. We use **values alone at a single lens strength**, with no transverse derivative data. We ask which curvature prior would make two distinct parallel tracks sufficient, and whether simply imposing a low upper bound on surface density would suffice.

**Theorem 1.** Let both lenses have smooth nonnegative compactly supported densities, with the potential convention above. Suppose the first satisfies $\Phi_{1,XX}\ge0$ everywhere. If the absolutely referenced complex amplifications agree for every positive frequency on two source segments
$$
p=p_1,\ q\in I_1,\qquad p=p_2,\ q\in I_2,
$$
where $p_1\ne p_2$ and each interval contains a nonempty open set, then $\Phi_1=\Phi_2$. No convexity assumption is needed for the competitor. We need neither a known mass nor a common exterior potential.

**Theorem 2.** Given any nonempty finite collection of affine source lines, parallel or otherwise, and any $0<\delta<1$, two distinct smooth compact-density lenses exist with
$$
0\le\kappa_\pm\le\delta,\qquad
-\delta I\preceq \nabla^2\Phi_\pm\preceq (2+\delta)I .
$$
They have equal mass, agree outside a compact set and have identical complex amplification at every positive frequency on the lines. Every geometric image and its neighborhood are unchanged there. At each source off their union, the responses differ at all sufficiently small positive frequencies.

Only the simultaneous bounds in the display are new in Theorem 2. The existence of the pairs is the earlier result. Thus zero transverse curvature is included in the sufficient condition. Relaxing its global lower bound by any positive amount allows exact failures, even with a ceiling on surface density as low as desired. This is a worst-case boundary. The examples need order-one tidal shear, and the proof places no uniform limit on lens diameter or mass.

**Two perpendicular lines do not suffice.** Tsuzurugi [6, Supplement, Theorem S1] constructs two different lenses with arbitrarily small potential Hessian, hence globally strictly convex travel times, that agree at all frequencies for any finite set of sources on two perpendicular lines. The proof exchanges the two lenses by reflection in each line. Without the extra marker terms added there to rule out a rigid motion, the same exchange gives agreement along both whole lines, for two lenses that are mirror images of each other. So strict convexity in every direction does not identify a lens from two perpendicular tracks, and the parallel geometry in Theorem 1 matters. This remark was added in the revision of 31 December 2026.

### Proof of Theorem 1

**Recover one-dimensional length distributions.** Fix a source. The pushforward of area under $T_y$ is a positive tempered measure supported on a half-line, since $T_y(x)=|x|^2/2+O(|x|+\log |x|)$ at infinity. Away from frequency zero its Fourier transform is the diffraction integral with the stated convention. To see this, beyond a large time every level is a radial graph $r=r(t,\theta)$. The exterior expansion of the logarithmic kernel gives $T_r=r+O(1)$ and $T_{rr}=1+O(r^{-2})$. The tail density $\int r/T_r\,d\theta$ is $2\pi+O(t^{-1/2})$ with derivative $O(t^{-3/2})$. One integration by parts, or its exponentially damped limit, gives a continuous transform away from zero. The rest of the measure is compactly supported.

Equality at positive frequencies gives equality at negative frequencies by conjugation. The transform of the measure difference is therefore supported at zero. A distribution supported at one point is a finite sum of derivatives of a point mass, so the original difference is a polynomial density. Since it vanishes below a finite time it is zero.

Now fix $p$ on either track and $\sigma>0$. Take the Laplace transform in travel time and cancel the common source factor. We have equality for both lenses of
$$
\int_{\mathbb R} e^{\sigma qY}
 \left(\int_{\mathbb R}e^{-\sigma(\Phi(X,Y)-pX)}\,dX\right)dY .
$$
This is entire in $q$ by Gaussian decay. Its values on the segment determine those at all imaginary $q$. Fourier inversion and continuity yield equality of the inner integrals for every $Y$. This holds for every $\sigma>0$. Uniqueness of Laplace transforms gives equal pushforward measures of $dX$ by the two functions $\Phi_i(X,Y)-pX$. Indeed one can continue in $\operatorname{Re}\sigma>0$ and then Fourier invert at a fixed positive real part. In particular, at fixed $Y$, writing $f=\Phi_1(\cdot,Y)$ and $g=\Phi_2(\cdot,Y)$, we have
$$
|\{X:f(X)-pX\le t\}|=|\{X:g(X)-pX\le t\}|
\quad\text{for every } t,\quad p=p_1,p_2.
\tag{2}
$$

**Even the competitor has interval sublevel sets.** For either $p$, the minimum level is common by (2), continuity and coercivity. Above that minimum, the convex function $f-pX$ has exactly two endpoints at each level, both with nonzero derivative. Its sublevel length is locally Lipschitz there. A critical point of $g-pX$ above the minimum is impossible. An interval of length $2h$ about it would map into a level interval of width $o(h)$, contradicting the common measure bound as $h\downarrow0$. Thus $g-pX$ also has a single interval below every level above its minimum. A gap would give an interior local maximum above that level. Both sets of endpoints depend continuously on the level. Flat minima are allowed.

**First force the tails to coincide.** At fixed $Y$ the logarithmic kernel outside both mass supports yields the convergent expansion
$$
h(X)=g(X)-f(X)=c_{\log}\log|X|+c_0+\sum_{k\ge1}c_k X^{-k}
$$
with the same coefficients at both ends. This follows by expanding the real part of $\log(1+(iY-z)/X)$ for complex mass coordinate $z$. A nonzero leading logarithm or constant would make $h$ strictly of one sign at both remote endpoints, strictly changing the sublevel length for large $t$. Thus both vanish.

Suppose the first nonzero coefficient is $c_N$, $N\ge1$. Put $s=\sqrt{2t}$. The two endpoints of either interval are $p\pm s+O(\log s/s)$ by quadratic growth with logarithmic correction. By (2) the displacement from the first lens to the second is the same at both ends. At the first lens endpoint $x_\pm$, the displacement is
$$
-\frac{h(x_\pm)}{g'(\xi_\pm)-p}
=-c_N(\pm s)^{-N-1}-(c_{N+1}-Np c_N)(\pm s)^{-N-2}
 +O(s^{-N-3}\log s),
$$
where $\xi_\pm$ lies between corresponding endpoints. Indeed the denominator is $\pm s+O(\log s/s)$ by the exterior expansion of $g$. Equal leading terms require odd $N$, then equal next terms require $c_{N+1}=Np c_N$. Two different $p$ contradict $Nc_N\ne0$. Therefore $f=g$ on both tails.

**The last differing level.** If $D=\{X:f(X)\ne g(X)\}$ is nonempty, write $a=\inf D<b=\sup D$, now finite. For either $p$, let $T$ be the supremum of the levels above the minimum at which the two sublevel intervals differ. These levels exist by taking a level strictly between the two values at any point of $D$. They are bounded above by the largest value on $[a,b]$ of the two tilted functions. At $T$ the intervals coincide by continuity.

For every differing level the two intervals have equal length, so the extreme left and right endpoints of their union lie in the closure of their symmetric difference, hence in $\overline D$. Taking differing levels approaching $T$, both endpoints of the common interval at $T$ lie in $\overline D$. Conversely every point of $D$ belongs to a symmetric difference at a level below $T$, so it belongs to that common interval. Its endpoints must be $a,b$. Consequently
$$
f(b)-f(a)=p(b-a).
$$
The same $a,b$ work for both tilts, an impossibility. This proves equality on each slice and hence equality of the lenses.

**Why one track fails.** Even strong convexity permits a mirror ambiguity. Center a smooth radial lens of small positive core density on the line, and perturb its potential in a small disk strictly on one side inside the core. Reflect the perturbed lens across the line. The two integrals agree by reflection for every source on the line. The perturbation can be made small in second derivatives to preserve positive density on its support and uniform strict convexity globally. Both disks can be kept free of stationary points for every such source by keeping their transverse gradient separated from the line. This is also consistent with the stronger one-line obstruction of [5, Appendix C].

### Proof of Theorem 2

The switch in [5, Appendix B] requires matching local gradients and prescribed height differences across separated patches. Here the local quadratic terms retain trace close to two. Instead of flattening both directions, we flatten just one at a time. Large logarithmic ratios between scales let us change the flat direction at arbitrarily small cost in density and negative curvature.

Write the lines as $n_j\cdot y=b_j$, $|n_j|=1$, $1\le j\le m$. Select $g_0$ off their union, let $\eta=\min_j |b_j-n_j\cdot g_0|>0$, and put $\beta=1-\delta/2$. Start with a radial lens centered at $g_0$ with density $\delta/2$ through a large disk, tapered smoothly and monotonically to zero. On its plateau $\Phi$ has gradient $g_0$ at the center and Hessian $A_0=\beta I$. Outside, the tangential and radial eigenvalues of the potential Hessian are the mean enclosed density $\bar\kappa$ and $2\kappa-\bar\kappa$, both of absolute value at most $\delta/2$. Our other target Hessians for $\Phi$ are
$$
A_j=2\beta(I-n_jn_j^{\mathsf T}),\qquad A_{m+1}=\beta I.
$$
All have trace $2\beta$ and eigenvalues in $[0,2\beta]$.

**Changing a quadratic.** Choose a smooth cutoff $\chi$ equal to one on $(-\infty,0]$, zero on $[1,\infty)$, with values in $[0,1]$ and first two derivative bounds $4,64$. For example, clip the quintic $1-10t^3+15t^4-6t^5$ to constant ends, compress its transition into $[1/4,3/4]$, then convolve with a smooth probability kernel supported in $(-1/8,1/8)$. Put $L=256/\delta$. In a disk with quadratic Hessian $A$, write $s$ for displacement from its center and $r=|s|$. To install Hessian $B$ on $r\le a$ while leaving $r\ge ae^L$ unchanged, add
$$
\tfrac12 s^{\mathsf T}(B-A)s\,\chi(\log(r/a)/L).
$$
Use the constant cutoff value near zero. The new Hessian is a convex combination of $A,B$ plus a remainder of operator norm at most
$$
\|B-A\|\left(\frac{10}{L}+\frac{32}{L^2}\right)
\le\frac{20}{L}+\frac{64}{L^2}<\frac{\delta}{8}.
$$
Indeed the radial cutoff gradient is at most $4/(rL)$, and the Hessian at most $(4/L+64/L^2)/r^2$. Apply the product rule. The convex combination preserves the trace, and half the absolute trace of the remainder is bounded by its norm.

**Making the switches.** Fix $d_{m+1}=\rho$ with $0<\rho<\eta/4$, then choose distances backwards satisfying
$$
d_j>8e^L d_{j+1},\qquad
d_j>16384\,|b_j-n_j\cdot g_0|/\delta .
$$
Take the original plateau large enough to install $A_1$ on radius $d_1$ about $g_0$. At level $j$ we have a parental quadratic on radius $d_j$ with value $K$, gradient $g_0$ at its center $c$ and Hessian $A_j$. Make two children at $c+\sigma d_j n_j/2$, $\sigma=\pm1$. They already have gradient $g_0$ because $A_j n_j=0$. Centered on each child, add the height correction
$$
\frac{\sigma d_j}{2}(b_j-n_j\cdot g_0)\,\chi(8r/d_j-1).
$$
Its Hessian norm is at most $2048 |b_j-n_j\cdot g_0|/d_j<\delta/8$, by the radial and tangential derivative bounds on $d_j/8\le r\le d_j/4$. The two supports are disjoint and lie strictly inside the parent. The new value at each child center is $K+\sigma d_j b_j/2$. In its constant-height core install $A_{j+1}$ on radius $d_{j+1}$ by the preceding quadratic change. The scale inequalities put every new transition inside a region where all preceding cutoffs are constant.

With initial central value $K_0$, the resulting $2^m$ leaf disks of radius $\rho$ have centers and values
$$
c_\sigma=g_0+\tfrac12\sum_j\sigma_j d_j n_j,\qquad
K_\sigma=K_0+\tfrac12\sum_j\sigma_j d_j b_j .
$$
Their gradients at the centers are $g_0$, with common Hessian $\beta I$. Add to each disk the perturbations $\pm(\prod_j\sigma_j)B(s)$ for the two lenses, with the same nonnegative, nonzero smooth bump supported strictly inside the disk. Scale it so that $\|\nabla B\|_\infty<\eta/4$ and $\|\nabla^2 B\|_\infty<\delta/8$. Each leaf gradient then stays within $\eta/2$ of $g_0$, excluding every source on the lines. Elsewhere the two phases coincide.

The disjoint transition regions ensure that at every modified point the Hessian is within $\delta/8$ of a matrix of trace $2\beta$ and spectrum in $[0,2\beta]$. Consequently the stated curvature bounds hold, and density there lies between $3\delta/8$ and $5\delta/8$. Compact phase modifications produce the required physical potentials by the Poisson identity above. The masses are equal and the densities distinct, since a nonzero compact perturbation cannot be harmonic.

**Exact response.** Before the common prefactor the difference of diffraction integrals is
$$
\begin{aligned}
& e^{i\omega(K_0-y\cdot g_0+|y|^2/2)}
 \left(\int_{|s|<\rho}e^{i\omega[(g_0-y)\cdot s+\beta|s|^2/2]}
                   2i\sin(\omega B(s))\,d^2s\right)\\
&\hspace{1cm}\times
 \prod_{j=1}^m
 \left(e^{i\omega d_j(b_j-n_j\cdot y)/2}
       -e^{-i\omega d_j(b_j-n_j\cdot y)/2}\right).
\end{aligned}
$$
Summing over the two signs at each level gives the product. On any prescribed line a factor vanishes. Elsewhere the leading coefficient at order $\omega^{m+1}$ is $2i^{m+1}\int B\,d^2s$ times $\prod_j d_j(b_j-n_j\cdot y)\ne0$. This proves Theorem 2.

## Smaller examples and independent checks

The following local rearrangement and shorter parallel-track realization illustrate how exact ambiguities arise. General finite-line nonuniqueness and open-region uniqueness are prior results [5,6]. The single-source rearrangement by an area-preserving flow is also in [6, Supplement, §S1]. These examples also permit direct numerical checks without resolving the large scales in Theorem 2.

### A local ambiguity for one source

Fix a source $y_0$ and a small disk on which $\kappa>0$ and $\nabla T_{y_0}\ne0$. Assume the lens is smooth there. Choose a smooth, divergence-free vector field compactly supported in the disk and transverse to a time contour at one point. For instance, take the perpendicular gradient of a cutoff times a suitable linear function. Its short-time flow $U$ is an area-preserving diffeomorphism that equals the identity near the disk boundary. Define

$$
\Phi'(x)=\Phi(x)+T_{y_0}(U(x))-T_{y_0}(x).
$$

Then $T'_{y_0}=T_{y_0}\circ U$. The travel time changes but its integral against any test function on the disk is preserved by change of variables. This proves equality of complex amplifications at every frequency. The chain rule excludes any new stationary point in the disk. Elsewhere even the derivatives of the potential are unchanged. In particular, using the global minimum as the time reference gives the same answer in both lenses.

The perturbation tends to zero in the twice continuously differentiable norm as the flow time goes to zero. Positivity on the compact support therefore survives. The mass map really changes, since a harmonic compactly supported function is zero, while the chosen transversality makes the perturbation nonzero for small nonzero flow times. The construction works inside arbitrarily small disks satisfying the two local conditions. It can preserve strict convexity there whenever the initial Hessian is uniformly positive definite.

### An alternative background for parallel lines

**Example.** Given any finite family of distinct parallel source lines in one source plane, there exist two distinct smooth compactly supported convergences with $0\le\kappa_\pm\le3/4$ and equal total mass. Their potentials differ only on disjoint bounded disks. For every source on the given lines, all stationary points and their neighborhoods are unchanged, and the full complex amplifications agree for every frequency. For a fixed source off these lines the amplifications differ at all sufficiently small positive frequencies.

Rotate and translate the coordinate frame so the lines are $p=p_j$ with $p_j\ge1$ for $j=1,\ldots,m$. The lens in this example can depend on the prescribed lines. Each finite collection of source points is covered by finitely many such lines. We do not assert an ambiguity for every given mass map and every family of sources.

#### The patch arrangement

Choose a large distance $D$, let $d_j=D2^{j-1}$, and for a binary word $e=(e_1,\ldots,e_m)$ put

$$
a_e=D+\sum_j e_jd_j,\qquad
A_e=\sum_j e_jd_jp_j,\qquad
\sigma_e=(-1)^{\sum_j e_j}.
$$

The centers $(a_e,0)$ are spaced by at least $D$. In each unit disk about a center write $x=(a_e+u,v)$ and $s=(u,v)$. The two Fermat functions there will be

$$
\Phi_\pm(x)=C+A_e+\tfrac12(v^2+\lambda u^2)
                   \ \pm\ \epsilon\sigma_e b(s). \tag{1}
$$

Here $C$ is common, $b$ is a nonnegative, nonzero smooth bump supported inside the unit disk, and $\lambda,\epsilon>0$ are small. We construct the physical background below. Outside these disks the functions coincide. At a source on $p=p_j$, flipping bit $j$ shifts $a_e$ by $\pm d_j$ and $A_e$ by $\pm d_jp_j$ with the same sign. The source term $-pX$ cancels that shift and the bump sign reverses. Hence exchanging these two disks by translation preserves the full travel-time distribution between the two lenses. This pairing works for every $q$ on that line.

More explicitly, write $J$ for the difference of the diffraction integrals before the factor $\omega/(2\pi i)$. Then

$$
\begin{aligned}
J(\omega,p,q)&=e^{i\omega(C+|y|^2/2-pD)}
  L(\omega,p,q)
  \prod_{j=1}^m [1-e^{i\omega d_j(p_j-p)}],\\
L(\omega,p,q)&=\int_{|s|<1}
 e^{i\omega[(v^2+\lambda u^2)/2-pu-qv]}
 2i\sin(\omega\epsilon b(s))\,d^2s .
\end{aligned}
$$

This follows by summing the two choices of each bit. For $p\ne p_j$ for all $j$, the coefficient of $\omega^{m+1}$ in $J$ is

$$
2i\epsilon(-i)^m \left(\int b(s)\,d^2s\right)\prod_j d_j(p_j-p),
$$

which is nonzero. The actual difference in amplification has order $m+2$ at zero. This supplies an off-track control. It gives no large lower bound within a realistic detector band.

#### A compact, nonnegative lens that realizes the patches

First create a region with $\Phi=C+Y^2/2$. A uniform central disk of convergence $1/2$ supplies $\Phi=C+(X^2+Y^2)/4$ by radial symmetry. Choose its radius $R$ large enough to include every forthcoming modification. Extend its radial background smoothly, keeping it at $1/2$ through an exterior annulus and tapering it to zero farther out. Exterior radial mass changes only the constant in the core.

In the annulus add convergence

$$
-\tfrac14 h(\log(r/R))\cos(2\theta),
$$

where $h$ is smooth, compactly supported in $(0,4)$, bounded between zero and one, and has integral two. Such an $h$ can be formed by smoothing the indicator of $[1,3]$ with a unit-integral kernel supported in $(-1/2,1/2)$. The annular density stays in $[1/4,3/4]$ on this support. For an interior point of polar coordinates $(\rho,\varphi)$ expand

$$
\log|r e^{i\theta}-\rho e^{i\varphi}|
 =\log r-\sum_{n\ge1}\frac{(\rho/r)^n}{n}\cos(n(\theta-\varphi)).
$$

Only $n=2$ survives the angular integral against the added density. The interior change in $\psi$ is $\rho^2\cos(2\varphi)\int h/8=(X^2-Y^2)/4$. The resulting $\Phi$ is exactly as required.

Now add the following compact perturbations in the core.

* Add $A_e\chi(s/D)$ near each center with smooth $\chi=1$ for $|s/D|\le1/8$ and $\chi=0$ for $|s/D|\ge1/4$. For fixed lines, $A_e$ grows linearly in $D$, so the Laplacian is uniformly $O(1/D)$. Take $D$ large enough to bound its absolute value by $1/4$ and to contain the next two modifications in the constant region.
* Add $\lambda u^2\chi_0(s)/2$ with $\chi_0$ smooth, equal to one on the unit disk and zero outside radius two. Choose $0<\lambda<1/4$ so the absolute Laplacian of this term is below $1/4$.
* Add the signed perturbation in (1). Choose $\epsilon$ small enough that $\epsilon\|\nabla b\|_\infty<1/4$ and the operator norm of $\epsilon\nabla^2 b$ is below $\lambda/2$.

The height transitions and inner modifications have disjoint supports of their Laplacians. In the unit disks the total Laplacian differs from one by less than $2\lambda<1/2$. Everywhere in the modified core the convergence therefore lies between $1/4$ and $3/4$. The Hessian inside the changed disks is positive definite, and $|\partial_X\Phi_\pm|<1/2$ there. No prescribed source has a stationary point there since $p_j\ge1$. The potentials agree in neighborhoods of all images for these sources. Compactness of the mass, convergence bounds and equality of total mass follow from the construction. The maps differ because $b$ is nonzero and compactly supported.

## Reproducible example and failure tests

For Theorem 1, replacing continuous sublevel lengths with discrete histograms would give a false analogue. Sample $X^2+X$ at integers from $-3$ to $3$ and permute the values to $(0,2,0,12,2,6,6)$. Both histograms agree at tilts 0 and 2. At tilt zero and level one, the linear interpolants have sublevel lengths $2$ and $13/12$ on the sampled span. For Theorem 2 the replay checks the signs, heights and leading signed moments for four intersecting track directions at distance ratios $2^{1028}$ using exact rational arithmetic.

For a concrete finite-smoothness version of the shorter parallel example take $p_j=1,2,3$, $D=65536$, $\lambda=1/256$, $\epsilon=1/32768$ and $b=(1-|s|^2)_+^4$. For a transition from radius $a$ to $b_0$ use the polynomial $1-10t^3+15t^4-6t^5$ with $t=(|s|^2-a^2)/(b_0^2-a^2)$ clipped to $[0,1]$. This gives twice continuously differentiable potentials. The smooth construction uses smooth cutoffs and may adjust its parameters.

The polynomial's first and second derivatives in $t$ have absolute bounds $15/8$ and 6, so the cutoff Laplacian has bound

$$
\frac{24b_0^2}{(b_0^2-a^2)^2}+\frac{15/2}{b_0^2-a^2}.
$$

The largest $A_e$ is $17D$. The displayed bound with radii $D/8,D/4$ and the product rule with radii 1, 2 verify both transition margins in the code. The bump has gradient norm at most 8 and Hessian norm at most 56 by direct differentiation. For the annulus, the independent quadrature check uses a sharp window on $[0,2]$ in log radius, with the same interior coefficient as the smooth version.

Twelve rational delay histograms from the eight disks match exactly at the three prescribed horizontal coordinates and four vertical coordinates. Flipping just one patch sign destroys all twelve matches. For $p=1/2$, $q=1/5$, $\omega=2\pi(11/79)$, direct quadrature on grids of spacing $1/10$ and $1/20$ gives $|J|$ about $0.0001268293$ and $0.0001268294$, respectively. Both agree with the factored calculation on the same grids within $5\times10^{-14}$. The analytical pairing above establishes the continuum identity.

## Limits and implications

Suppose $\Phi_1-\Phi_2$ has compact support and we know the absolutely referenced complex amplification at one fixed positive frequency over an **open two-dimensional source region**. Equality there makes the Fourier transform of the compact function $e^{i\omega\Phi_1}-e^{i\omega\Phi_2}$ vanish on an open set after removal of the common source phase. Analyticity and injectivity imply that this function vanishes everywhere. Continuity and agreement outside a compact set force $\Phi_1-\Phi_2=0$. The distinction between finitely many tracks and a two-dimensional region is therefore substantive. Unknown source-dependent time origins would require a separate analysis.

This open-set argument also appears in [5, Appendix B] and in [6, Theorem 2]. Theorem 1 instead uses all frequencies on two segments. Its analytic continuations imply no robust recovery from finite or noisy data. A calibrated absolute time reference and the transverse curvature condition are consequential assumptions.

The single-source rearrangement applies on ordinary smooth positive patches. The multiple-track construction is deliberately special. It requires $2^m$ disks, can span very large scales and is a worst-case statement for one lens and one source plane. It does not estimate how often an exact ambiguity occurs in realistic halos. The result suggests a specific stress test for lens reconstructions. Recover both maps from identical on-track wave data with the same priors, then check how much an off-track source or independent dynamical information changes the inferred map.

## Prior work and references

The contour-area representation and the familiar local mass ambiguities are established [1, 2]. Global changes of scale studied in [3] have different observables and assumptions. The alternating construction is related to switching components in discrete tomography [4]. The closest works are [5] and [6]. The first version of this paper did not cite [6] or [7]. Tsuzurugi [6] has the earliest dated version of the finite-line theorem that we know, 26 November 2026. In EDGE-Public [5] the relevant part is the retained manuscript *Exact nonuniqueness of wave-optics gravitational lenses on finitely many source tracks* dated 28 November 2026. It already supplies the finite-line product, identical geometric images, off-track distinction, smooth physical realization and open-region uniqueness. In Appendix B, Lemmas 3.2–3.3, the core density used for the affine patches is $1-1/R$ as $R$ grows. Proposition 3 of [6] keeps the density below one by a margin that depends on the lines and does not bound the shear. Our contribution on this side is only the simultaneous control, density at most $\delta$ and Hessian at least $-\delta I$ for any chosen $\delta$, by nested changes of direction. The positive result uses two translated tracks in place of normal derivatives in [5, Appendix C] and requires a transverse convexity prior on just one lens.

1. Meena, [Which gravitational lensing degeneracies are broken in wave-optics?](https://arxiv.org/abs/2409.00145), equations (10)–(11), §§4.1 and 5, [published article](https://doi.org/10.1103/PhysRevD.110.103024).
2. Liesenborgs & De Rijcke, [Lensing degeneracies and mass substructure](https://arxiv.org/abs/1207.4692), §3.1.
3. Chen et al., [Invariance transformations in wave-optics lensing](https://arxiv.org/abs/2408.03856), §§II–III.
4. Dulio & Frosini, [On some geometric aspects of the class of hv-convex switching components](https://arxiv.org/abs/2012.08332), abstract and introduction.
5. EDGE-Public, [Curvature and noise in nonlinear wave-optics lens certification](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/wave-lens-finite-track-nonuniqueness/paper.en.md), in particular Appendices A–C and their retained preceding manuscripts, public working draft.
6. J. Tsuzurugi, Gravitational Lenses with Identical Broadband Spectra along Prescribed Source Lines, [first version](https://doi.org/10.5281/zenodo.24547168), Zenodo, 26 November 2026, and [second version with supplement](https://doi.org/10.5281/zenodo.24812030), 4 December 2026. Theorem, proposition and section numbers refer to the second version.
7. L. Tao, [Exact diffraction ambiguity for finite families of source lines in gravitational thin lensing](https://hexagonmath.org/abs/2612.05774), Hexagon 2612.05774, 22 December 2026, Theorems 1 and 2.
