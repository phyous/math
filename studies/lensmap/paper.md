## Abstract

Wave diffraction probes regions of a gravitational lens that contain no geometric image. Does this remove every local mass ambiguity? We construct different smooth, nonnegative, compact lenses producing the same full complex wave amplification at every frequency. One ambiguity exists in any patch with positive density and no stationary point for a single source. A second construction hides a change from **any prescribed finite family of parallel source tracks**, hence from any finite collection of source positions in one source plane. The lens convergences can both lie between zero and $3/4$. The proof uses an area-preserving rearrangement for one source and an alternating array of mass perturbations for many. We give a factorization of the residual off the tracks, an explicit numerical example and a contrasting uniqueness result for two-dimensional source coverage.

## The question

Geometric rays probe the stationary points of the travel time. A wave probes an integral over the whole lens plane. Meena [1, §4.1] shows that wave optics distinguishes a particular redistribution of central mass and discusses time-delay contour areas. Section 5 then argues that **any** local degeneracy can be broken in wave optics because it changes the arrival-time surface. The examples here test that last inference. Changing a contour need not change the area assigned to its time bin. The calculation in [1] for the point mass plus sphere is unaffected.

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

The absolute integral uses the usual oscillatory prescription. All differences below have compact support in the lens plane, so their integrals are ordinary integrals with no ambiguity at infinity. Source positions, amplitudes and frequencies stay fixed. In geometric optics the image equation is $\nabla\Phi(x)=y$.

A useful physical check is that adding any smooth compact function $P$ to $\Phi$ changes the convergence by $-\Delta P/2$. This signed change has zero total mass and generates precisely the change $-P$ in $\psi$ by integration by parts and $\Delta\log|x|=2\pi\delta_0$. We always keep the **total** convergence nonnegative. Thus the constructed functions correspond to actual nonnegative mass maps, without adding an external potential by fiat.

## A local ambiguity for one source

Fix a source $y_0$ and a small disk on which $\kappa>0$ and $\nabla T_{y_0}\ne0$. Assume the lens is smooth there. Choose a smooth, divergence-free vector field compactly supported in the disk and transverse to a time contour at one point. For instance, take the perpendicular gradient of a cutoff times a suitable linear function. Its short-time flow $U$ is an area-preserving diffeomorphism that equals the identity near the disk boundary. Define

$$
\Phi'(x)=\Phi(x)+T_{y_0}(U(x))-T_{y_0}(x).
$$

Then $T'_{y_0}=T_{y_0}\circ U$. The travel time changes but its integral against any test function on the disk is preserved by change of variables. This proves equality of complex amplifications at every frequency. The chain rule excludes any new stationary point in the disk. Elsewhere even the derivatives of the potential are unchanged. In particular, using the global minimum as the time reference gives the same answer in both lenses.

The perturbation tends to zero in the twice continuously differentiable norm as the flow time goes to zero. Positivity on the compact support therefore survives. The mass map really changes, since a harmonic compactly supported function is zero, while the chosen transversality makes the perturbation nonzero for small nonzero flow times. The construction works inside arbitrarily small disks satisfying the two local conditions. It can preserve strict convexity there whenever the initial Hessian is uniformly positive definite.

## Hiding from many sources simultaneously

**Theorem.** Given any finite family of distinct parallel source lines in one source plane, there exist two distinct smooth compactly supported convergences with $0\le\kappa_\pm\le3/4$ and equal total mass. Their potentials differ only on disjoint bounded disks. For every source on the given lines, all stationary points and their neighborhoods are unchanged, and the full complex amplifications agree for every frequency. For a fixed source off these lines the amplifications differ at all sufficiently small positive frequencies.

Rotate and translate the coordinate frame so the lines are $p=p_j$ with $p_j\ge1$ for $j=1,\ldots,m$. The lens in this existence theorem can depend on the prescribed lines. Each finite collection of source points is covered by finitely many such lines. We do not assert an ambiguity for every given mass map and every family of sources.

### The patch arrangement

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

### A compact, nonnegative lens that realizes the patches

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

For a concrete finite-smoothness version take $p_j=1,2,3$, $D=65536$, $\lambda=1/256$, $\epsilon=1/32768$ and $b=(1-|s|^2)_+^4$. For a transition from radius $a$ to $b_0$ use the polynomial $1-10t^3+15t^4-6t^5$ with $t=(|s|^2-a^2)/(b_0^2-a^2)$ clipped to $[0,1]$. This gives twice continuously differentiable potentials. The theorem above uses smooth cutoffs and may adjust its parameters.

The polynomial's first and second derivatives in $t$ have absolute bounds $15/8$ and 6, so the cutoff Laplacian has bound

$$
\frac{24b_0^2}{(b_0^2-a^2)^2}+\frac{15/2}{b_0^2-a^2}.
$$

The largest $A_e$ is $17D$. The displayed bound with radii $D/8,D/4$ and the product rule with radii 1, 2 verify both transition margins in the code. The bump has gradient norm at most 8 and Hessian norm at most 56 by direct differentiation. For the annulus, the independent quadrature check uses a sharp window on $[0,2]$ in log radius, with the same interior coefficient as the smooth version.

Twelve rational delay histograms from the eight disks match exactly at the three prescribed horizontal coordinates and four vertical coordinates. Flipping just one patch sign destroys all twelve matches. For $p=1/2$, $q=1/5$, $\omega=2\pi(11/79)$, direct quadrature on grids of spacing $1/10$ and $1/20$ gives $|J|$ about $0.0001268293$ and $0.0001268294$, respectively. Both agree with the factored calculation on the same grids within $5\times10^{-14}$. The analytical pairing above establishes the continuum identity.

## Where the ambiguity ends

Suppose $\Phi_1-\Phi_2$ has compact support and we know the absolutely referenced complex amplification at one fixed positive frequency over an **open two-dimensional source region**. Equality there makes the Fourier transform of the compact function $e^{i\omega\Phi_1}-e^{i\omega\Phi_2}$ vanish on an open set after removal of the common source phase. Analyticity and injectivity imply that this function vanishes everywhere. Continuity and agreement outside a compact set force $\Phi_1-\Phi_2=0$. The distinction between finitely many tracks and a two-dimensional region is therefore substantive. Unknown source-dependent time origins would require a separate analysis.

The single-source rearrangement applies on ordinary smooth positive patches. The multiple-track construction is deliberately special. It requires $2^m$ disks, can span very large scales and is a worst-case statement for one lens and one source plane. It does not estimate how often an exact ambiguity occurs in realistic halos. The result suggests a specific stress test for lens reconstructions. Recover both maps from identical on-track wave data with the same priors, then check how much an off-track source or independent dynamical information changes the inferred map.

## Prior work and references

The contour-area representation and the familiar local mass ambiguities are established [1, 2]. Global changes of scale studied in [3] have different observables and assumptions. The alternating construction is related to switching components in discrete tomography [4]. The contribution proposed here is to preserve the full continuous travel-time distribution under **local** mass changes, realize the simultaneous cancellations with smooth positive mass backgrounds, and exhibit the off-track obstruction.

1. Meena, [Which gravitational lensing degeneracies are broken in wave-optics?](https://arxiv.org/abs/2409.00145), equations (10)–(11), §§4.1 and 5, [published article](https://doi.org/10.1103/PhysRevD.110.103024).
2. Liesenborgs & De Rijcke, [Lensing degeneracies and mass substructure](https://arxiv.org/abs/1207.4692), §3.1.
3. Chen et al., [Invariance transformations in wave-optics lensing](https://arxiv.org/abs/2408.03856), §§II–III.
4. Dulio & Frosini, [On some geometric aspects of the class of hv-convex switching components](https://arxiv.org/abs/2012.08332), abstract and introduction.
