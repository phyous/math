## Abstract

What shape gives the lowest electromagnetic resonance of a thin convex cavity with specified surface area and volume? Write $J$ for surface area times the first solenoidal Maxwell eigenvalue, in units with wave speed one. For area $2\pi$ and volume $V$ tending to zero we prove
$$
 \inf J = 2\pi j_{0,1}^2+\frac{\pi}{2}j_{0,1}^2 V+o(V),
$$
where $j_{0,1}$ is the first positive zero of $J_0$. Rounding a disk with a semicircular rim attains the first correction. The correction for the known circular-cylinder comparison family of Henrot et al., Theorem 1.7, is larger by a factor $4/\pi$. The proof strengthens Wang’s recent solution of the planar collapse problem of Henrot, Mazari-Fouquer, Privat and Stantejsky. For every convex cavity in a slab we compare the entire positive spectrum with a planar Dirichlet problem weighted by reciprocal thickness. At bounded frequencies the error is quadratic in slab width, uniformly through corners, vertical sides and closing edges. We do not determine the infimum over all volumes.

## 1. Which part of a thin cavity controls its frequency?

A perfectly conducting cavity can be squeezed almost flat without sending its first resonant frequency to infinity. The electric field can point across the narrow gap. The question is how much one can lower that frequency by redistributing a small amount of volume while preserving the amount of conducting surface.

[Henrot, Mazari-Fouquer, Privat and Stantejsky, §1.7](https://arxiv.org/abs/2609.21794v1) ask for dimension reduction on arbitrary convex domains converging to a planar body. Their Theorems 1.4–1.9 give divergence for collapse to a segment, a positive lower bound for planar collapse, sharp information for cylinders, and a first-mode limit for a fixed smooth graph above a flat base with uniformly positive rescaled thickness. Their Conjecture 1.6 predicts a global infimum $2\pi j_{0,1}^2$ with no three-dimensional optimizer. [Provenzano and Ferraresso, Theorem 1.1](https://arxiv.org/abs/2510.01846) give convergence of every fixed mode for constant-width normal tubes over smooth embedded surfaces, including curved ones.

[Wang, preprint, Theorem 1 and Corollary 2, December 2026](https://doi.org/10.5281/zenodo.25743096) already gives the general first-mode profile limit with reciprocal thickness weight and the sharp limiting lower bound, including the necessity of a disk. We use the same scalar form, vertical integral and trial field. Wang’s upper estimate (3) depends on the chosen compactly supported test function and the mass estimate (7) has an $o(1)$ error. The fixed-mode extension by min-max alone would leave the first correction undetermined.

A related quadratic comparison is due to [Hu, Theorem 2.1 and Proposition 9.1](https://arxiv.org/abs/2609.13710v1). That paper treats the scalar Neumann problem for collapse to a segment and tests sharpness with thin rectangles. Here the field is solenoidal, the limiting domain is planar and the weight involves reciprocal thickness. The parallel concerns the order of the error and the use of explicit thin examples.

Two issues enter at the next order. The test space must follow the actual profile up to edges of unbounded slope. Even when the limiting profile is constant, a shrinking edge region can change the answer at first order. We first give a uniform comparison that allows both effects. We then optimize the first correction over the full convex class.

### Geometry and statements

Let $\Omega$ be a bounded nonempty open convex set in $\mathbb R^3$. Denote its surface area by $P$, its volume by $V$ and its positive electric eigenvalues by $\lambda_k$, starting at $k=1$ and counted with multiplicity. These are squared angular frequencies. They have the min-max quotient
$$
 \frac{\int_\Omega|\operatorname{curl} E|^2}{\int_\Omega |E|^2},
 \qquad E\in H_0(\operatorname{curl},\Omega),\qquad
 \operatorname{div}E=0 .
 \tag{1}
$$
The boundary condition is zero tangential trace. Equivalently, extension by zero preserves the distributional curl without a boundary term. We use real fields. For the formulation see [Henrot et al., §1.3](https://arxiv.org/abs/2609.21794v1). On convex sets such fields lie in $H^1$ with
$$
 \int_\Omega |\nabla E|^2\le\int_\Omega|\operatorname{curl} E|^2
 \tag{2}
$$
by the convex Maxwell estimate, e.g. [Pauly, Lemma 3](https://arxiv.org/abs/1311.2186). This gives compactness. A constant vector with zero tangential trace must vanish, so (1) has no zero mode.

Use horizontal coordinates $x\in\mathbb R^2$, vertical coordinate $z$, horizontal projection $D$ and vertical intervals
$$
 \alpha(x)<z<\beta(x),\quad H=\beta-\alpha,\quad
 T=\sup_D H,\quad h=H/T .
$$
The functions $-\alpha,\beta$ are concave on $D$. Thus $0<h\le1$ is concave with supremum one. We allow any bounded open convex $D$ and any such $h$ in the following planar problem. Write $\mu_k(D,h)$ for the successive min-max values of
$$
 \frac{\int_D|\nabla u|^2/h}{\int_D u^2/h},\qquad
 u\in H_0^1(D),\quad \int_D|\nabla u|^2/h<\infty .
 \tag{3}
$$

**Theorem 1.** Suppose $\Omega\subset\{|z|\le\epsilon\}$, $D$ contains a disk of radius $\rho$, $\operatorname{diam} D\le d_0$ and $\epsilon<\rho/2$. For $C$ depending only on $d_0/\rho$ and every $k$,
$$
 \frac{\mu_k}{1+C\epsilon^2\mu_k}
 \ \le\ \lambda_k\ \le\
 \mu_k(1+36\sqrt3\,\epsilon^2\mu_k).
 \tag{4}
$$
The upper estimate does not require the size restriction on $\epsilon$. No slope bound occurs in (4).

For a sequence converging in Hausdorff distance of closures to a planar convex body with nonempty relative interior, choose the plane horizontal. Projections converge to the closure of its interior $D_*$. The profiles $h$ are precompact locally uniformly on $D_*$. For any subsequential limit $h_*$ the fixed eigenvalues converge to $\mu_k(D_*,h_*)$. Every such normalized concave profile is possible. In particular, writing $\Lambda=j_{0,1}^2$,
$$
 \liminf J\ge 2\pi\Lambda,\qquad J=P\lambda_1 .
 \tag{5}
$$
Along a profile-convergent subsequence equality holds in the limit precisely for a disk and constant $h_*$. The base alone need not determine the limit.

**Theorem 2.** Among all such convex cavities with $P=2\pi$ and $V$ prescribed, a minimizer exists for every feasible $V>0$. As $V\downarrow0$,
$$
 \min J = 2\pi\Lambda+\frac{\pi}{2}\Lambda V+o(V).
 \tag{6}
$$
An asymptotically optimal construction takes all points within distance $T/2$ of a flat disk of radius $1-T/2$, then rescales to the prescribed surface area. This is a first-order assertion, without a uniqueness claim for the rim. For arbitrary $P$, replace $V$ in (6) by $V(2\pi/P)^{3/2}$.

In particular all sufficiently small positive normalized volumes give $J$ strictly above the planar benchmark. Any exception to the conjectured strict inequality in three dimensions would have to stay away from this regime.

## 2. The reciprocal thickness problem

Let $d(x)=\operatorname{dist}(x,\partial D)$. Concavity along a segment through $x$ from a near-maximizer to the boundary gives $h(x)\ge d(x)/d_0$. The usual convex Hardy inequality is
$$
 \int_D w^2/d^2\le4\int_D|\nabla w|^2,\qquad w\in H_0^1(D).
$$
Indeed $d$ is concave with $|\nabla d|=1$ almost everywhere. Integrate $-\operatorname{div}(\nabla d/d)\ge1/d^2$ against a compactly supported square and apply Cauchy–Schwarz, then take limits. Hence the weighted mass in (3) is finite and the form domain embeds compactly into $L^2(dx/h)$. The mass in $d<s$ is at most $4d_0s\int|\nabla u|^2$ and ordinary Rellich compactness applies on interiors. The energy norm is complete by completeness of $H_0^1$ and local identification of the weighted gradient limit.

Compact smooth functions are dense in that norm by the dilation argument of Wang, Lemma 3. Shrink the support of the zero extension about an interior point by a factor $1-s$. At a point moved from $x$ the new value of the weight function $h$ is at least $(1-s)h(x)$. Thus the energy of the shrunk function is at most $(1-s)^{-1}$ times the original energy in two dimensions. It converges weakly in the form domain by ordinary $H^1$ convergence and boundedness, then strongly by this norm bound. Now mollify away from the boundary.

For $v=u/\sqrt h$ we have $v\in H_0^1(D)$ and
$$
 \int_D\frac{|\nabla u|^2}{h}
 \ge \int_D |\nabla v|^2+\frac34\int_D v^2|\nabla\log h|^2.
 \tag{7}
$$
As in Wang, Lemma 5, on compact supports expansion and integration by parts give the potential
$-\Delta\log h/2+|\nabla\log h|^2/4$.
For smooth concave $h$ this is at least $3|\nabla\log h|^2/4$. Mollification on interiors preserves concavity and gives (7) for compact tests by local Lipschitz bounds and almost everywhere convergence of gradients. Apply density to differences to extend the statement. In particular
$$
 \int_D \frac{u^2}{h d^2}\le4\int_D\frac{|\nabla u|^2}{h}.
 \tag{8}
$$
Also $\mu_1\ge\lambda_1^D(D)$, the ordinary first Dirichlet eigenvalue, with equality only for constant $h$. Indeed equality makes $|v|$ a Dirichlet ground state, positive in the interior, forcing $\nabla h=0$ there. On the smooth uniformly positive profiles of Theorem 1.8 of Henrot et al., (3) gives their first weighted eigenvalue. To see this, write $L u=-h\operatorname{div}(h^{-1}\nabla u)$. Their quotient (1.9) is $\|Lu\|_{L^2(dx/h)}^2/\langle u,Lu\rangle_{L^2(dx/h)}$. The first eigenfunction belongs to $H^2$ by Dirichlet regularity under those hypotheses. Spectral expansion gives the same minimum.

We record continuity for later use. Suppose convex projections $D_i$ converge to $\overline D$ in the sense of closures with a uniform inradius and diameter bound. Bounded concave normalized profiles $h_i$ are uniformly Lipschitz on each compact interior set for large $i$, hence subsequentially locally uniformly convergent. The limit $h$ is positive by the distance bound, and still has supremum one. Indeed contracting a near-maximizer a fraction $s$ toward a fixed common inball center puts it a distance at least $s\rho$ from the boundary and loses at most the fraction $s$ in height. Here and below, inclusions of compact interior sets and convergence of interior distances follow from uniform convergence of convex support functions.

For $h_i\to h$ this way, $\mu_k(D_i,h_i)\to\mu_k(D,h)$. The upper limit follows by compact smooth test spaces. For the lower limit take the first $k$ orthonormal eigenfunctions with weighted mass one, extended by zero. Extract weak $H^1$ and strong $L^2$ limits on a large disk. They vanish off $\overline D$ and belong to $H_0^1(D)$. Estimate (8) gives a uniform $O(s^2)$ weighted mass bound within distance $s$ of the varying boundary, so weighted orthonormality passes to the limit. On compact interiors the energy is lower semicontinuous for each linear combination. Exhausting $D$ proves the lower limit by min-max. The same argument applies if the weights have uniformly bounded positive suprema tending to any positive number, since normalization cancels in (3).

## 3. Integrating the electric field across the gap

Write $E=(E_\parallel,E_3)$ and $Q=\int_\Omega|\operatorname{curl}E|^2$. Set
$$
 u(x)=\int_\alpha^\beta E_3(x,z)\,dz .
$$
Following Wang, §5, use zero extension in (1) and integrate the first two curl components vertically. The resulting vector, rotated by a right angle, is the distributional gradient of the zero extension of $u$ in the plane. Thus $u\in H_0^1(D)$ and Cauchy–Schwarz gives
$$
 \int_D|\nabla u|^2/H\le Q,\qquad
 \int_D u^2/H\le\int_\Omega E_3^2 .
 \tag{9}
$$
We claim
$$
 \int_\Omega |E|^2-\int_D u^2/H\le C\epsilon^2 Q.
 \tag{10}
$$
The vertical variance bound follows from one-dimensional Poincaré and (2), since $H\le2\epsilon$.

For the horizontal bound, first restrict to $d\ge\epsilon$. At almost every such point the upper graph has slope $|\nabla\beta|\le 2\epsilon/d$ by concavity, and the trace condition gives
$E_\parallel(x,\beta)=-E_3(x,\beta)\nabla\beta(x)$.
These traces agree with the one-dimensional representatives by local Lipschitz regularity of the graph and $H^1$ regularity of $E$. The difference between any fiber value and either its endpoint value or its mean has squared norm at most $H\int_\alpha^\beta|\partial_z E|^2$. Replacing the horizontal component by its top value and the vertical top value by $u/H$ therefore gives
$$
 \int_{\Omega\cap\{d\ge\epsilon\}}|E_\parallel|^2
 \le C\epsilon^2\left(\int_D u^2/(H d^2)+
                                   \int_\Omega|\partial_z E|^2\right)
 \le C'\epsilon^2 Q
$$
by (8), (9) and (2).

For the rest of the cavity let $p$ lie in $\Omega$ over the inball center. The map $y\mapsto y_s=(1-s)y+sp$ stays in $\Omega$ and puts every point above $d\ge\epsilon$ at $s=\epsilon/\rho$. Along this contraction
$$
 \int_\Omega |E(y_s)-E(y)|^2\,dy
 \le 8s^2(\operatorname{diam}\Omega)^2\int_\Omega|\nabla E|^2
$$
by integrating on the segments, using $(1-s)^{-3}\le8$ for the change of variables. Smooth approximation justifies the estimate in $H^1$. Since $\operatorname{diam}\Omega\le d_0+2\epsilon$, changing variables once more proves (10).

On the span of the first $k$ electric modes the map to $u$ is injective if $C\epsilon^2\lambda_k<1$. Equations (9)–(10) imply $\mu_k\le\lambda_k/(1-C\epsilon^2\lambda_k)$ then. Otherwise the asserted lower estimate is automatic. This proves the left side of (4).

## 4. A trial field that tolerates a vertical tangent

Assume first $D$ smooth convex and $\alpha,\beta$ smooth with $H>0$ on $\overline D$. Use the trial field of Wang, Lemma 4, now on the first $k$ planar modes. For $u$ in their span set
$$
 F(x,z)=\frac{z-\alpha(x)}{H(x)},\qquad E^a=u\nabla F .
$$
The field has zero tangential trace, since $F$ is constant on each graph and $u=0$ along the side. Project away $\nabla H_0^1(\Omega)$ in $L^2$. This closed subspace consists of fields with zero tangential trace and zero curl. Its orthogonal complement imposes the divergence constraint. The projection leaves $\int_\alpha^\beta E_3^a=u$ unchanged because gradients of zero-trace functions integrate vertically to zero. Thus the map is injective and the projected mass is at least $\int_D u^2/H$.

Use $\nabla^\perp u=(-u_{x_2},u_{x_1})$ and $w=\nabla^\perp u/H$. Changing variables $z=\alpha+tH$ in $\operatorname{curl} E^a=\nabla u\times\nabla F$ gives
$$
 \int_\Omega |\operatorname{curl} E^a|^2=
 \int_D|\nabla u|^2/H+
 \int_D H\int_0^1 |w\cdot((1-t)\nabla\alpha+t\nabla\beta)|^2\,dt .
 \tag{11}
$$
The slopes in (11) can be arbitrarily large. We estimate only their components along $w$.

For any positive smooth density $m$ and smooth tangent plane field $w$ with $w\cdot\nu=0$ on $\partial D$, let
$\operatorname{div}_m w=m^{-1}\operatorname{div}(mw)$
and let $\operatorname{rot} w=\partial_1 w_2-\partial_2 w_1$. Integration by parts gives
$$
 \begin{aligned}
 \int_D m\left(|\operatorname{rot}w|^2+|\operatorname{div}_m w|^2\right)
 &=\int_D m\left(|\nabla w|^2-\nabla^2\log m(w,w)\right)\\
 &\quad+\int_{\partial D}m\kappa |w|^2 .
 \end{aligned}
 \tag{12}
$$
Here $\kappa\ge0$ is curvature with the outward normal convention. Indeed, subtract the integral of $m|\nabla w|^2$ from the left. The rotation leaves $-m\partial_i w_j\partial_j w_i$, summed on both indices. Integrate by parts in $j$. The interior term is $m w_i(\partial_i\operatorname{div}_m w-w_j\partial_{ij}\log m)$, whose first piece cancels the divergence square. The boundary term is $-m\nu\cdot\partial_w w=m\kappa|w|^2$.

The particular $w$ in (11) is tangent and satisfies $\operatorname{div}_H w=0$. Let $g$ denote either $2-\alpha/\epsilon$ or $2+\beta/\epsilon$. Both functions are concave with $1\le g\le3$. Take
$$
 m=H\sqrt g .
$$
Then $\operatorname{div}_m w=\tfrac12 w\cdot\nabla\log g$, while
$-\nabla^2\log m(w,w)\ge\tfrac12|w\cdot\nabla\log g|^2$
by concavity of $H$ and $g$. Absorbing the divergence square in (12) gives
$$
 \frac14\int_D m|w\cdot\nabla\log g|^2
 \le\int_D m|\operatorname{rot} w|^2 .
$$
Consequently each slope term $\int_D H|w\cdot\nabla\alpha|^2$ or $\int_D H|w\cdot\nabla\beta|^2$ is bounded by
$$
 36\sqrt3\,\epsilon^2\int_D H|\operatorname{rot} w|^2
 =36\sqrt3\,\epsilon^2\int_D |Lu|^2/H
 \le36\sqrt3\,\epsilon^2\mu_k^2\int_D u^2/H .
 \tag{13}
$$
Smoothness of the finite family used here follows by ordinary elliptic regularity. Convexity of the square in (11) and (13) give the desired upper bound by min-max.

### Removing all smoothness and positivity bounds at the edge

We give details since a cutoff differentiated near a closing edge could cost more than (13). Choose smooth convex bases $D_i$ compactly inside $D$ and converging to it. For example, take sublevel sets near level one of a mollified Minkowski functional of $D$ about an interior origin, with levels below one by more than the uniform mollification error. These levels are regular by convexity since they exceed the minimum. Mollify $\alpha,\beta$ on neighborhoods of $\overline D_i$ with an even kernel of sufficiently small radius tending to zero. Then $\alpha_i\ge\alpha$, $\beta_i\le\beta$, their absolute values are at most $\epsilon$, and we can arrange $H_i>0$ on $\overline D_i$. The resulting convex cavities $\Omega_i$ are contained in $\Omega$ and contain each compact subset eventually. The weighted eigenvalues converge by §2 since $H_i\to H$ locally uniformly and $\sup H_i\to T$.

We use the following lower semicontinuity, also useful for the existence assertion. If convex cavities converge in Hausdorff distance to a full-dimensional convex body, then
$$
 \lambda_k(\operatorname{int}K)\le\liminf_i\lambda_k(\Omega_i),
 \qquad \overline{\Omega_i}\longrightarrow K .
 \tag{14}
$$
Take a subsequence with bounded $k$th eigenvalue realizing the lower limit and orthonormal first $k$ eigenfields. By (2) they are uniformly bounded in $H^1$ on their own sets. Choose a common interior origin with fixed inball. On compact interior sets of $K$ take strong $L^2$ subsequential limits. No mass can concentrate near the boundary. Indeed for any small fixed $s>0$ the contractions $(1-s)\Omega_i$ are eventually in a compact interior subset of $K$. For any one of the normalized fields $E_i$, the segment estimate in §3 gives
$$
 \left(\int_{(1-s)\Omega_i}|E_i|^2\right)^{1/2}
 \ge(1-s)^{3/2}(1-Cs)
$$
uniformly in $i$. Thus the zero extensions converge strongly in $L^2$, preserving orthonormality. The zero extensions of the curls converge weakly along another subsequence, giving the global distributional curls of the limits and hence the zero tangential trace. Divergence vanishes by interior testing. Lower semicontinuity on every combination proves (14). Applying it to the smooth graph approximations proves the upper bound in full generality.

## 5. Limits, multiplicities and the two constraints

The first convergence claim follows from §2 and (4) since a fixed limiting plane gives slabs with $\epsilon\to0$ and the projections retain an inball. Each normalized profile is realized by $\alpha=-T h/2$, $\beta=T h/2$ over a fixed $D$. The Cauchy projection formula gives $P\to2|D_*|$ as in Wang, §6. Indeed, integrate projected areas over $S^2$ and divide by $\pi$. Projected areas converge by convexity and the limiting projection has area $|D_*|$ times the absolute vertical component of the direction. Thus (7) and the planar Faber–Krahn inequality give (5) and its equality criterion.

In fact $\mu_k\le C k/\rho^2$ with $C$ depending only on $d_0/\rho$. Use a square of side $\rho$ concentric with the inball, where $h$ is bounded below by the distance estimate. Take the Dirichlet sine modes of that square with both indices at most $\lceil\sqrt k\rceil$ and extend them by zero. Thus for $\epsilon^2 k/\rho^2\to0$ with bounded shape ratio, even the relative error between $\lambda_k$ and the **current** planar eigenvalue tends to zero. This statement permits growing mode number without assuming spectral gaps.

Two examples delimit these rates. Use [Costabel and Dauge, Theorems 1.4 and 3.6 and §6.2](https://arxiv.org/abs/1809.01509) for product spectra.

* Take $|x|<1/2$, $0<y<1$, $|z-\epsilon x|<\epsilon/2$. This has $T=\epsilon$ and $\mu_1=2\pi^2$. In the $(x,z)$ parallelogram let $f$ be a first nonconstant Neumann mode with eigenvalue $\nu$. The electric field $(-f_z,0,f_x)\sin(\pi y)$ gives $\lambda_1\le\pi^2+\nu$. For the Neumann quotient try $\sin(\pi(x+\epsilon z)/(1+\epsilon^2))$, odd under inversion. For each fixed $z-\epsilon x$ its phase is $\pi x$ plus a constant, so the squared sine and cosine each integrate to $1/2$ in $x$. Thus $\nu\le\pi^2/(1+\epsilon^2)$ and $\mu_1-\lambda_1\ge\pi^2\epsilon^2/(1+\epsilon^2)$. The quadratic error order for a given projection is sharp.
* Take a unit square times an interval of length $\epsilon$. For fixed $\pi^2<\tau<4\pi^2$ the number of solenoidal modes below $\tau/\epsilon^2$ is
$$
 \frac{\tau+2(\tau-\pi^2)}{4\pi\epsilon^2}+o(\epsilon^{-2}).
$$
Indeed the constant vertical branch gives the planar Dirichlet count, and the next vertical index contributes both planar Dirichlet and positive Neumann counts at the shifted threshold. Each planar count uses the area of a quarter disk of lattice points, up to a lower-order boundary term. At $k=\lfloor\pi/\epsilon^2\rfloor$ this yields $\epsilon^2\lambda_k\to2\pi^2$, by bracketing with $\tau$ on either side. The planar count gives $\epsilon^2\mu_k\to4\pi^2$. The growing-index assertion need not hold at order $\epsilon^{-2}$.

For prescribed $P,V$ use John’s ellipsoid theorem, with semiaxes $a_1\ge a_2\ge a_3$ of a maximal inscribed ellipsoid. The body lies in the concentric triple of that ellipsoid. Projection onto the long axes gives a lower surface bound and an enclosing box gives the upper one by monotonicity of surface area on convex bodies. Thus with absolute comparison constants
$$
 P\asymp a_1 a_2,\qquad V\asymp a_1a_2a_3 .
 \tag{15}
$$
At fixed positive $P,V$ these imply an upper diameter and lower inradius bound. Centering the ellipsoids and applying Blaschke selection gives a full-dimensional limiting body along a minimizing subsequence, still with the prescribed surface and volume by convex continuity. Inequality (14) proves existence.

Now let $P=2\pi$, $V\to0$. We need only consider sequences with
$$
 J\le2\pi\Lambda+O(V),
 \tag{16}
$$
since the lower bound for all other sequences follows by testing any subsequence where the scaled excess is bounded above. Then $a_3\asymp V$ and $a_2$ is bounded below. The latter follows from [Henrot et al., Proposition 2.4](https://arxiv.org/abs/2609.21794v1), giving $\lambda_1\ge c/a_2^2$ by the enclosing ellipsoid. To recall the estimate, use the equivalent magnetic quotient with $\operatorname{div} B=0$ and zero normal trace. The two short-axis components satisfy
$\int B_i^2=-\int x_i B\cdot\nabla B_i\le 3a_2\|B\|_2\|\nabla B_i\|_2$
by testing with $x_iB_i$. The long-axis component has zero integral on each transverse slice by the flux identity, hence satisfies the convex Poincaré inequality there with diameter at most $6a_2$. Summing and using (2) for the normal boundary condition proves the estimate.

Use the shortest axis as vertical. After extraction and rotations the bases converge to a fixed convex body of positive area. We have $2a_3\le T\le6a_3$ and $\epsilon=3a_3$ suffices. By (5) and (16) the base tends to a unit disk up to translation and $h\to1$ locally uniformly. For the first-order calculation rescale each domain once more so that
$$
 |D|=\pi .
$$
This scale factor tends to one. It does not change $J$, and the rescaled volume is $(1+o(1))V$. From now through §7 write $T,P,D$ for the dimensions after this rescaling. In particular $T\asymp V$, $P\ge2\pi$ by projection and
$$
 T\int_D h=(1+o(1))V,\qquad T\sim V/\pi .
 \tag{17}
$$
Write $\mu=\mu_1(D,h)$. By (4) and boundedness of $\mu$,
$$
 \lambda_1=\mu+O(T^2),\qquad
 0\le\mu-\Lambda=O(T),\qquad
 0\le P-2\pi=O(T).
 \tag{18}
$$
Here the last two bounds use $\mu\ge\Lambda$, (16) and the nonnegativity of both excesses. We next estimate their sum sharply.

## 6. The energy cost of a missing edge layer

Let $u\ge0$ be a first eigenfunction of (3), normalized by $\int_D u^2/h=1$. Let $\phi$ be the positive unit $L^2$ ground state on the unit disk and let $b=-\partial_r\phi(1)>0$. The disk ground state is radial, and
$$
 b^2=\Lambda/\pi,\qquad
 M_0=\int_{\text{disk}}\phi=2\pi b/\Lambda .
 \tag{19}
$$
For the first identity multiply $\phi''+r^{-1}\phi'+\Lambda\phi=0$ by $2r^2\phi'$ and integrate. The second follows by integrating the equation with area measure.

After aligning the limiting disk, the compactness argument in §2 gives $u\to\phi$ strongly in ordinary $L^2$ for the zero extensions. The limit is identified by (18), (7) and positivity. Also
$$
 M=\int_D u/h\ \longrightarrow\ M_0 .
$$
On compact interiors this follows directly. On a strip $d<s$, (8) and $h\ge d/d_0$ give
$$
 \int_{d<s} u/h\le
 \left(\int_D u^2/(h d^2)\right)^{1/2}
 \left(\int_{d<s}d^2/h\right)^{1/2}=O(\sqrt s).
$$

Fix a small positive level $t$ and write
$$
 S_t=\{x\in D:u(x)\le t\},\quad L_t=|S_t|,\quad
 W_t=\int_{S_t}h .
$$
Applying (7) to $(u-t)_+$ and using the Faber–Krahn bound for a function with nonzero set of measure at most $\pi-L_t$ gives
$$
 \int_{D\setminus S_t}\frac{|\nabla u|^2}{h}
 \ge\frac{\pi\Lambda}{\pi-L_t}(1-2tM).
 \tag{20}
$$
The support bound follows also by Schwarz rearrangement of $(u-t)_+/\sqrt h$. For $t$ below a fixed $t_0$ take $2tM\le1/2$. This and (18) give
$$
 L_t\le C(T+t) .
 \tag{21}
$$
For the other part use the coarea formula on the zero extension of $u$. The sets $\{u>s\}$ have area at least $\pi-L_t$ for $0<s<t$. By the plane isoperimetric inequality,
$$
 \int_{S_t}\frac{|\nabla u|^2}{h}
 \ \ge\ \frac{(\int_{S_t}|\nabla u|)^2}{W_t}
 \ \ge\ \frac{4\pi(\pi-L_t)t^2}{W_t}.
 \tag{22}
$$
In particular $W_t>0$ since the coarea lower bound is positive.

Now take $t=K T$ for fixed $K\ge1$. Add (20)–(22) and expand only (20). The term $o_K(T)$ is little-oh as $T\to0$ for fixed $K$. This gives
$$
 \begin{aligned}
 \mu-\Lambda
 &\ge b^2 L_t-2\Lambda M_0t+
       \frac{4\pi(\pi-L_t)t^2}{W_t}+o_K(T)\\
 &\ge b^2(L_t-W_t)
      +4b\sqrt{\pi(\pi-L_t)}\,t-2\Lambda M_0t+o_K(T)\\
 &=b^2\int_{S_t}(1-h)+o_K(T).
 \end{aligned}
 \tag{23}
$$
The second line uses an arithmetic-geometric mean bound with $b^2W_t$. The cancellation in the third is (19) and (21). This estimate charges the lost thickness where the mode is small. A uniform charge for lost thickness throughout the disk would require a different argument.

We need to know that this small-value set captures almost all of the variation of $h$. With $v=u/\sqrt h$, (7) and $\int|\nabla v|^2\ge\Lambda$ give
$$
 \int_D v^2|\nabla\log h|^2\le C T .
$$
For $0<t<t_0$, (21) gives $\int_{u>t}u^{-2}\le C(1/t+T/t^2)$ by summing over dyadic intervals $2^i t<u\le 2^{i+1}t$ up to $t_0$, and bounding the rest by a constant. Since $h^2/v^2=h^3/u^2\le u^{-2}$ where $u>t$, Cauchy–Schwarz at $t=K T$ yields
$$
 \int_{D\setminus S_t}|\nabla h|
 \le C\sqrt{T(1/t+T/t^2)}\le C'K^{-1/2}
 \tag{24}
$$
with constants independent of $K$. No boundary gradient estimate for the varying eigenfunction is used.

## 7. Trading surface for spectral cost

Write $\widetilde h$ for $h$ extended by zero to the plane. The derivative $D\widetilde h$ is a finite vector measure. Let $B$ be the total variation of its part on $\partial D$. We have
$$
 P-2\pi\ge
 2\int_D\left(\sqrt{1+T^2|\nabla h|^2/4}-1\right)+T B .
 \tag{25}
$$
To see this, push the vector surface measure $(n_\parallel,|n_3|)\,dS$ to the horizontal plane, with $n$ the outward unit normal. The pushforward has variation at most $P$. Its horizontal part equals $-T D\widetilde h$ by the divergence theorem on horizontal test fields. Its last component is $2\mathbf 1_D\,dx$ by the area formula on vertical fibers. On the interior $h$ is locally Lipschitz. Splitting the variation between interior and boundary gives (25), including possible vertical sides.

Define
$$
 A(s)=\int_0^s\sqrt{1-y^2}\,dy,\qquad 0\le s\le1 .
$$
For $0\le h\le1$ and $q\ge0$ the scalar inequality
$$
 2\big(\sqrt{1+q^2/4}-1\big)+2(1-h)
 \ge q\sqrt{1-h^2}
 \tag{26}
$$
is the inner product bound between $(2,q)$ and the unit vector $(h,\sqrt{1-h^2})$. By (18), (19), (23) and (25), at $t=K T$,
$$
 \begin{aligned}
 \frac{J-2\pi\Lambda}{\Lambda}
 &=P-2\pi+\frac{2\pi}{\Lambda}(\mu-\Lambda)+O(T^2)\\
 &\ge T\left(B+\int_{S_t}|\nabla A(h)|\right)+o_K(T)\\
 &\ge T\left(B+\int_D|\nabla A(h)|-C K^{-1/2}\right)+o_K(T).
 \end{aligned}
 \tag{27}
$$
We used (26) on $S_t$, nonnegative surface excess elsewhere, and (24) in the last line.

The variation of $A(\widetilde h)$ on the whole plane is at most $B+\int_D|\nabla A(h)|$. For example, mollify $\widetilde h$ with a positive smooth kernel. In differentiating the composition the part from the mollified boundary derivative has $L^1$ norm at most $B$ since $|A'|\le1$. The mollified interior gradient converges in $L^1$ to the zero extension of $\nabla h$ and its multiplier converges almost everywhere to $A'(\widetilde h)$. Lower semicontinuity of variation proves the assertion. But $A(\widetilde h)$ converges in $L^1$ to $A(1)$ times the disk indicator, since the profiles converge locally and are bounded. Its limiting variation is bounded below by $2\pi A(1)=\pi^2/2$. Taking the lower limit in (27) first with $K$ fixed and then letting $K$ increase proves
$$
 \liminf\frac{J-2\pi\Lambda}{T}\ge\frac{\pi^2}{2}\Lambda .
 \tag{28}
$$
Equation (17) gives the desired lower coefficient in (6).

## 8. A matching rim

Use the unit projection disk and the body described in Theorem 2. It is the Minkowski sum of a disk and an open ball, hence convex. Its profile is $h(r)=f((1-r)/T)$ with
$$
 f(s)=
 \begin{cases}
 \sqrt{1-(1-2s)^2},&0\le s\le1/2,\\
 1,&s\ge1/2 .
 \end{cases}
$$
The two faces have heights $\pm T h/2$. This choice satisfies equality in (26) at $q=f'(s)$ almost everywhere. Let
$$
 I=\int_0^{1/2}(1-f(s))\,ds .
$$
The volume is $\pi T+O(T^2)$ and, by the surface area of the two radial graphs,
$$
 P-2\pi
 =2\pi T\int_0^{1/2}2(\sqrt{1+f'(s)^2/4}-1)\,ds+O(T^2).
 \tag{29}
$$
The integrable vertical tangent at $s=0$ adds no side area.

Use the radial test function
$$
 u(r)=\int_r^1 h(\sigma)(-\phi'(\sigma))\,d\sigma .
$$
Then $u'=h\phi'$. On the strip $1-r\le T/2$, $|u(r)|\le C(1-r)h(r)$ by monotonicity, so the strip contributes $O(T^3)$ to the weighted mass. In the core $u=\phi-bT I+O(T^2)$ uniformly by Taylor expansion. Consequently
$$
 \int_D u^2/h=1-2bT I M_0+O(T^2),\qquad
 \int_D|\nabla u|^2/h=\Lambda-2\pi b^2 T I+O(T^2).
$$
The latter follows by integrating $h|\phi'|^2$ and using $\phi'(1)=-b$. Thus $\mu\le\Lambda+2\Lambda T I+O(T^2)$ by (19). The upper bound (4) and (29) now give
$$
 \begin{aligned}
 J-2\pi\Lambda
 &\le 2\pi\Lambda T\int_0^{1/2}
  \left[2(\sqrt{1+f'^2/4}-1)+2(1-f)\right]ds+O(T^2)\\
 &=2\pi\Lambda T A(1)+O(T^2).
 \end{aligned}
$$
This matches (28). Restoring $P=2\pi$ leaves $J$ unchanged and gives volume $\pi T+O(T^2)$ varying continuously from zero, so every sufficiently small prescribed volume occurs. This proves (6).

For comparison, a circular cylinder over the unit disk of height $T$ has $P=2\pi(1+T)$, $\mu=\Lambda$, and by (4) its product is $2\pi\Lambda+2\pi\Lambda T+O(T^2)$. Restoring the area gives first correction $2\Lambda V$. Thus the rounded rim removes a fraction $1-\pi/4$ of the leading excess. This comparison concerns the **excess** in squared frequency above the limiting value. It says little about a cavity with appreciable volume or with nonideal conducting walls.

### A continuous family of rim shapes

For a fixed $w>0$, stretch the semicircular cross section horizontally by $w$, keeping the outer radius one. This replaces $f(s)$ by $f(s/w)$ and the core radius by $1-wT/2$. The capsule is still convex, being a disk plus an ellipsoid. For this family, with $V$ measured after restoring the area,
$$
 \lim_{V\to0}\frac{J-2\pi\Lambda}{2\Lambda V}
 =\int_0^{\pi/2}\sqrt{w^2\cos^2\theta+\sin^2\theta}\,d\theta
   -\frac{\pi w}{4}.
 \tag{30}
$$
Indeed the preceding test argument now replaces $I$ by $wI$. For the matching spectral lower bound use (23) and (24). On the rim $1-h\le(wT/2)|\nabla h|$ by the ellipse formula, and in the core $1-h=0$. Thus the loss from replacing $S_t$ by $D$ in (23) is $O_w(T K^{-1/2})$. Letting $K$ increase after the small-volume limit yields $\lambda_1=\Lambda+2\Lambda T w I+o(T)$. In the surface integral replace the semicircle arc length by the quarter ellipse arc length on the right of (30), and the subtracted flat width by $w$. The identity $2I=1-\pi/4$ gives (30). The derivative of its right side vanishes at $w=1$, and strict convexity in $w$ follows from the integrand for $0<\theta<\pi/2$.

### A necessary slope law at the optimum

There is also a sense in which every sequence attaining the first correction must follow the semicircular profile. In the normalization of §7 let $Z=T|\nabla h|$. Set
$$
 e(z)=\frac{(2,z)}{\sqrt{4+z^2}},\qquad
 b_*(h)=(h,\sqrt{1-h^2}) .
$$
If the quotient in (28) converges to the stated lower bound, then
$$
 B\longrightarrow0,\qquad
 \int_D |\nabla h|\,|e(Z)-b_*(h)|^2\longrightarrow0 .
 \tag{31}
$$
The weight counts changes of thickness. For each continuous function $F$ on $[0,1]$,
$$
 \int_D F(h)|\nabla h|\longrightarrow 2\pi\int_0^1 F(y)\,dy .
 \tag{32}
$$
On each compact subinterval of $0<h<1$, the scaled slope $Z$ thus approaches $2\sqrt{1-h^2}/h$ in measure for $|\nabla h|\,dx$, the semicircular relation. This is an averaged statement. It gives neither pointwise convergence at the rim nor uniqueness at any fixed volume.

Indeed write $h_\partial$ for the interior trace of $h$. The zero-extension formula for a Sobolev function on a Lipschitz domain gives $B=\int_{\partial D} h_\partial$ and the boundary term for $A(\widetilde h)$ equals $\int_{\partial D} A(h_\partial)$. Here $h\in W^{1,1}(D)$ by the measure bound in (25), and the trace commutes with the Lipschitz composition. The excess of $B$ over this last term is at least $\int_{\partial D}h_\partial^3/6$ because $1-\sqrt{1-y^2}\ge y^2/2$. This nonnegative difference was discarded in (27). Another discarded term, before dividing by $T$, was the integral on $S_t$ of the deficit in (26). That deficit is exactly
$$
 \tfrac12\sqrt{4+Z^2}\,|e(Z)-b_*(h)|^2 .
$$
Keep both terms in (27). The complementary contribution to the second claim of (31) is $O(K^{-1/2})$ by (24). Since the lower limit of the full variation of $A(\widetilde h)$ is at least $\pi^2/2$, equality in (28) along the sequence forces both discarded terms in the normalized inequality to vanish, taking $K$ large after the upper limit in the sequence. The perimeters of the projections stay bounded, so Hölder's inequality gives $B\to0$. This proves (31).

For (32) apply the coarea formula to $h$ in $D$. The integral over levels of the perimeters lost when restricting the perimeter to the interior of $D$ equals $B$ by coarea for the zero extension. For each fixed level in $(0,1)$, the convex superlevel sets converge in the sense of closures to the unit disk by local convergence of $h$ and convergence of the bases. Their perimeters converge to $2\pi$ by the planar projection formula and are bounded above by those of $D$. Dominated convergence proves (32).

## 9. Reproduction

Run `uv run check.py`. For the eight normalized volumes $0.256$ through $0.002$ in successive halvings, the script checks a cylinder and four ellipse widths against the predicted limits, using three-dimensional magnetic trial fields. In cylindrical coordinates set
$$
 B=r\,p(r,\zeta)e_\theta,\qquad \zeta=2z/T .
$$
These fields are divergence-free and tangent. The magnetic form of (1) therefore gives a trial quotient with numerator and denominator proportional, with the same factor, to
$$
 \int\left[(2p+r p_r)^2+(2r p_\zeta/T)^2\right]r\,dr\,d\zeta,
 \qquad \int r^2p^2 r\,dr\,d\zeta .
$$
The spaces use polynomials in $r^2$, functions localized to the rim and its neighborhood, and even Legendre polynomials across the thickness. Quadrature uses the cylindrical core and a half ellipse in polar coordinates. The calculation permits vertical variation and uses no planar eigenfunctions. It checks two quadrature orders, enlarged trial spaces and the cylindrical control. The following entries are the estimated trial excess divided by $2\Lambda V$.

| Rim width $w$ | $V=0.128$ | $V=0.016$ | $V=0.002$ | Limit for the first mode |
|---|---:|---:|---:|---:|
| 0 (cylinder) | 1.06584 | 1.00771 | 1.00096 | 1.00000 |
| 0.5 | 0.86265 | 0.82360 | 0.81901 | 0.81836 |
| 1 | 0.82762 | 0.79040 | 0.78602 | 0.78540 |
| 1.5 | 0.85127 | 0.81055 | 0.80576 | 0.80508 |
| 2 | 0.90493 | 0.85764 | 0.85210 | 0.85132 |

These are floating-point variational checks in a symmetry class. They give no certified lower bounds and do not identify the exact minimizing shape at positive volume.

From the repository root run `lean formal/Planar.lean` with Lean 4.37.1. Seven lemmas verify the min-max rearrangement, pointwise algebra behind (12)–(13), the square completion in (23) and the rim inequality (26). The functional analysis, geometric limits and full theorem use the proofs above.
