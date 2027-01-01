## Abstract

Consider a vacuum spacetime in four dimensions, smooth on the open past side of a future edge. Suppose the edge is a $C^1$ null hypersurface in a $C^2$ Lorentzian continuation. In a small tube of freely falling observers, two scalar tidal readings per observer suffice to decide whether the vacuum metric admits a smooth local continuation through a chosen point. The readings are along two suitably oriented parallel axes. At each integer order $k$, local square integrability up to the edge of their $k$th proper-time derivatives is equivalent to the same regularity for **every** component of the full $k$th covariant curvature derivative. No derivatives between observers enter the test.

The exact rank condition is visibility of the two gravitational polarizations traveling along the edge. Four fixed axes suffice without knowing the edge direction. Plane waves show that both counts are sharp. We determine the unique four-axis design maximizing the worst response, up to rotations, signs and relabeling. With missing entries or arbitrary errors in individual derivative reports, the optimal count increases by one for each erasure and two for each unmarked error. The proof combines null fluxes for a wave equation and a first-order system. A second proof uses boundary ellipticity. We also give an extension argument preserving the vacuum equations and an order-by-order propagation result along the null generators. These results give a test on the exceptional generator in the recent gravitational collapse construction of OpenAI. They leave the outcome of that test on the particular spacetime open.

## 1. A question about the determined side

[OpenAI, *Vacuum gravitational collapse I*, Proposition 2.1, §9 and Appendix Aj](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf) reports a vacuum spacetime with a continuation across a null face at a prescribed high finite order. Smooth passage is asserted away from a single generator $\gamma_*$ and left open there. Theorem 9.1 distinguishes that direction by the rate at which light arrives. The authors point out that the rate alone has no implication of inextendibility.

What can be determined about smooth passage from tidal measurements confined to the past side? We answer this local question independently of that construction. We work at interior physical points of a null face. The result concerns the metric. Smoothness of a particular embedded hypersurface, the conformal boundary, uniqueness on the other side and global causal properties of an extension are separate questions.

### Setting

Let $p$ lie on a locally achronal $C^1$ null hypersurface $H$ in a $C^2$ Lorentzian chart of signature $(-+++)$. Let $M$ denote its open past side locally. There the chart and metric are smooth and $\operatorname{Ric}=0$. No field equation is imposed on the given continuation past $H$. A small spacelike cap inside $M$ gives normal unit timelike geodesics with initial labels $z\in\mathbb R^3$ and proper time $t$. Take the tube small enough to have a nonsingular synchronous chart through $p$. Use an orthonormal spatial triad $e_1,e_2,e_3$ chosen smoothly on the cap and parallel along the geodesics, and write $u=e_0=\partial_t$. Thus
$$
 M:\ t<\phi(z),\qquad H:\ t=\phi(z),\qquad
 g=-dt^2+h_{ij}(t,z)\,dz^i dz^j .
 \tag{1}
$$
The chart and $\phi$ need only be $C^1$ at the edge. Such a tube exists by taking a short segment of a timelike geodesic ending at $p$ and a transverse cap orthogonal at its foot. In a compact smaller tube the volume densities of $dt\,dz$ and $d\operatorname{vol}_g$ are comparable. Components and their norms below are in the parallel frame, with a positive Euclidean sum of squares.

A fixed unit axis $a\in\mathbb R^3$ gives the record
$$
 Y_a(t,z)=W(a\cdot e,u,a\cdot e,u),\qquad W=\operatorname{Riem}=\operatorname{Weyl}\quad\text{in }M .
 \tag{2}
$$
The time derivatives act at fixed label. A finite list of axes is denoted by $\mathcal A$. Write the future-side defining covector $d(t-\phi)$ at $p$ in the frame as $(1,-n)$, where $|n|=1$. Call the list visible at $p$ if
$$
 T=T^\top,\qquad \operatorname{tr}T=0,\qquad Tn=0,\qquad
 a^\top T a=0\quad(a\in\mathcal A)
 \quad\Longrightarrow\quad T=0 .
 \tag{3}
$$
This tests a two-dimensional space. Visibility is open along $H$.

A smooth local vacuum passage means that on some neighborhood of $p$ in the tube a smooth Lorentzian vacuum metric agrees with the original on the whole past side. We can use the coordinates in (1) as the new smooth chart. No match to the specified metric in the open future side is requested. Even allowing an arbitrary smooth Lorentzian continuation in which just the central timelike geodesic through $p$ acquires a regular endpoint gives the same criterion, provided the nearby open past is isometrically included. Section 6 explains why.

**Theorem 1.** Suppose (3) holds.

1. For each integer $k\ge 0$, the following are equivalent as local properties at $p$, with integration over the open past up to the edge in a neighborhood of $p$.
$$
 \partial_t^k Y_a\in L^2\ \ (a\in\mathcal A)
 \qquad\Longleftrightarrow\qquad
 \nabla^k W\in L^2 .
 \tag{4}
$$
2. A smooth local vacuum passage exists if and only if the record condition in (4) holds for every $k$ in **one common neighborhood**. The same equivalence holds with a smooth local Lorentzian passage without a vacuum requirement.
3. The full curvature condition of order $k$ propagates to later points along a regular null generator of the face. Suppose smooth passage is already known locally off a single generator that is locally an embedded arc in the face. If smooth passage fails at $p$ on that generator, then at **each** strictly earlier point on it some finite order of the record test fails in every neighborhood, for every visible array. The order at that earlier point works all the way farther back.

Here and below statements along a generator concern compact subsegments inside regular face charts. Failure at order $k$ means divergence of the sum of the integrals for the listed axes. It need not single out the same axis in different tubes.

**Theorem 2.** Condition (3) is necessary for a list to work for every such vacuum germ with the indicated edge direction. Two axes are optimal for a prescribed $n$. Four are optimal for one fixed list that works for every $n$.

The apparatus in these statements is an idealized continuum of observers. The number being optimized is the number of scalar records per observer. The results do not give a finite sampling method or a stability guarantee for noisy differentiation. Section 8 treats a specific model with missing and erroneous derivative reports.

## 2. Which axes work, and how an invisible wave defeats the test

The two coefficients and the doubled-angle response are classical gravitational polarimetry. See [Will, §6.2](https://arxiv.org/abs/gr-qc/0510072). We ask whether their visibility suffices for a differential regularity test on a vacuum germ. For unknown direction we require a common list that has no invisible polarization. This need not determine the tensor uniquely across different directions.

Rotate to $n=e_3$ in coefficient space. Each permissible $T$ has transverse block
$$
 \begin{pmatrix}a_+&a_\times\\a_\times&-a_+\end{pmatrix}.
$$
An axis projecting to length $r$ and angle $\theta$ in the transverse plane reads $r^2(a_+\cos 2\theta+a_\times\sin 2\theta)$. Two transverse axes at angles $0$ and $\pi/4$ read the two coefficients separately. Fewer than two cannot have rank two.

For a universal list, normalize each of
$$
 (1,1,1),\qquad (1,-1,1),\qquad (-1,1,1),\qquad (7,1,5).
 \tag{5}
$$
The first three zero readings on a trace-free matrix force all three off-diagonal entries to vanish. The last then forces equality of the first two diagonal entries. Every nonzero multiple of $\operatorname{diag}(1,1,-2)$ is invertible. Conversely, at most three readings leave a subspace of dimension at least two in the five-dimensional trace-free symmetric space. The determinant is odd on its unit sphere and has a zero by connectedness. A nonzero singular member kills some unit $n$ and escapes detection at that direction.

Here is why such an algebraic blind spot defeats even the all-orders smoothness test. Rotate the missed $T$ into a transverse block $A$ as above and take a plane wave in $(s,v,x^1,x^2)$,
$$
 g=-2\,ds\,dv+|dx|^2+b(s)(x^\top A x)\,ds^2,\qquad
 b(s)=(-s)_+^{N+1/4},\quad N\ge2 .
 \tag{6}
$$
Use $s<0$ as the past. The metric is $C^N$ through $s=0$ and smooth in the past. The only independent nonzero curvature entries are $W_{sAsB}=-b(s)A_{AB}$ up to the common curvature sign. In particular the metric is vacuum by trace-freeness. The vector $K=\partial_v$ is parallel null, and future timelike observers have $c=ds(u)>0$ constant along each geodesic. Take a short normal tube from any suitable smooth cap and choose
$$
 e_3=K/c-u,\qquad e_A=\partial_{x^A}+(u^A/c)K,\quad A=1,2 .
$$
This is an orthonormal spatial frame. It is parallel since $\nabla_u\partial_{x^A}$ is a multiple of $K$ and the correction maintains orthogonality to $u$. At the edge $ds$ has components $c(1,0,0,-1)$. Everywhere the tidal matrix in this frame is the missed block times $-c^2 b(s)$ with zero third row and column. Rotate the frame by the fixed rotation needed for the original list.

All its records vanish identically. Yet an order $N+1$ proper-time derivative of a visible component grows like $(-s)^{-3/4}$ right up to the edge. This fails the square integral even on each crossing worldline. A smooth continuation of the observer would make that parallel-frame derivative bounded. This proves the obstruction in Theorem 2 and shows why checking integrability only through a fixed finite order cannot decide smooth passage.

## 3. The field equations and the missing part of the flux

For a covariant derivative word of length $j$, decompose its curvature slots in the same way as the curvature itself. Write $F_j$ for the resulting array of pairs of symmetric trace-free matrices. In particular
$$
 F_0=(E,B),\quad E_{i\ell}=W_{i0\ell0},\qquad
 B_{i\ell}=\tfrac12\epsilon_i{}^{ab}W_{ab\ell0}.
$$
These components determine the tensor, also after covariant differentiation, since the trace and algebraic curvature identities are parallel. We write $D_a$ for componentwise differentiation along $e_a$. Frame connection coefficients in these equations are bounded. Indeed the geodesic flow and parallel frame are $C^1$ in the ambient chart, with nonsingular label map, even though (1) might give only a continuous matrix $h$ at the edge.

For a covector $(\tau,\xi)$ define
$$
 A(\tau,\xi)(E,B)=(\tau E-\xi\times B,\ \tau B+\xi\times E),\qquad
 C(\xi)(E,B)=(\xi^\top E,\xi^\top B)
 \tag{7}
$$
using columnwise cross products. These are the evolution and divergence symbols from the vacuum Bianchi identities. In fact $W_{\mu\nu\ell0}$, with the last pair regarded as tensor labels, obeys the closed and divergence-free two-form equations with covariant derivatives on all its indices. The $0i$ and $ab$ equations give the Maxwell pair (7). The evolution matrices are symmetric on the ambient column arrays. We can use them there without needing the individual spatial matrices to preserve the symmetric trace-free subspace.

For each $F_j$ the equations have the form
$$
 |A(D) F_j|+|C(D_{\rm sp}) F_j|
 \le C_j\left(|F_j|+\sum_{a+b=j-1}|F_a||F_b|\right).
 \tag{8}
$$
The notation means to apply (7) to each derivative word. Empty sums are zero. Passing the Bianchi derivative through $j$ covariant derivatives gives the products in (8) by $[\nabla,\nabla]S=W*S$, with $*$ denoting tensor contractions. Replacing covariant by component derivatives costs bounded multiples of the array itself. Also, up to the same right side, the $j+1$ derivative slots in $D F_j$ can be permuted freely. This follows by adjacent interchanges of covariant derivatives and the same commutator rule, including the product rule for outer derivatives. In particular no high derivatives of a chosen chart connection enter these bounds.

Consider the current $J_j$ defined by
$$
 (\tau,\xi)(J_j)=\sum_I\langle A(\tau,\xi)(F_j)_I,(F_j)_I\rangle ,
 \tag{9}
$$
where $I$ ranges over words. It has time component $|F_j|^2$. Its spatial norm is at most that number by the cross-product inequality. Thus it is future causal or zero. Differentiating (9), using symmetry, bounded frame divergences and (8), gives
$$
 |\operatorname{div}_g J_j|
 \le C_j\left(|F_j|^2+\left(\sum_{a+b=j-1}|F_a||F_b|\right)^2\right).
 \tag{10}
$$
At the base point set $\nu=(1,-n)$ and freeze the nonnegative quadratic form
$$
 Q(F)=\sum_I\langle A(\nu) F_I,F_I\rangle .
$$
It vanishes on a pair precisely when
$$
 E n=0,\qquad B=n\times E .
 \tag{11}
$$
Indeed $A(\nu)$ is positive semidefinite, and its null equations give these relations by substitution and the symmetry of $E$. Conversely (11) gives zero. These are exactly the two transverse polarizations in (3). In particular it is only at this null flux kernel that an additional observation is needed.

### Products in the induction

For later use assume $F_j$ is locally square integrable up to the edge for all $j<k$. The base $F_0$ is bounded by the ambient hypothesis. Any $F_j$ with $j\le k-2$ also belongs locally to $L^4$ by the first-order Sobolev inequality in dimension four, since
$$
 |D F_j|\le C_j(|F_{j+1}|+|F_j|).
 \tag{12}
$$
This uses smaller Lipschitz graph patches and ordinary first derivatives only, equivalent in norm to frame derivatives there. Thus all the products in (8) for $j\le k$ are locally $L^2$. A product involving $F_{k-1}$ has the other factor $F_0$. The argument includes $k=1$. Here and throughout, local integrability up to the edge means finite integrals over the intersection of $M$ with compact subpatches of the indicated open chart.

## 4. Resolving the derivative directions

At positive derivative order, the Bianchi flux alone tests the polarization of each word. It need not force the derivative slots themselves to point along $\nu$. To recover them we add a wave energy.

Fix $k\ge1$, now using the full tensor $V=\nabla^{k-1}W$. The vacuum curvature wave equation and its commuted forms are
$$
 \Box_g V=\sum_{a+b=k-1}\nabla^a W*\nabla^b W .
$$
For $k=1$ apply a covariant divergence to the closed two-form identity and use the zero divergence equation. Only commutators survive. At higher orders each commutation with the wave operator adds $W*\nabla S$ and $\nabla W*S$ terms for the tensor being commuted, giving the displayed total order.

Contract the tensor slots of $V$ by the positive metric $g+2u^\flat\otimes u^\flat$ in the parallel frame, with the normalization $1/8$ in the inner product. Thus $|V|^2=|F_{k-1}|^2$, since the Euclidean squared norm of the four curvature slots is $8(|E|^2+|B|^2)$ by the vacuum curvature decomposition. Denote this inner product by $(\ ,\ )_+$ and define
$$
 T_{\mu\lambda}=(\nabla_\mu V,\nabla_\lambda V)_+
  -\tfrac12 g_{\mu\lambda}(\nabla^\alpha V,\nabla_\alpha V)_+,
 \qquad J^{\rm w}=-2T^\mu{}_{\lambda}u^\lambda e_\mu .
$$
Here $e_\mu$ denotes the frame including $u$. The derivative of the positive contraction is bounded by the frame bounds on $\nabla u$. Differentiating $T$ gives $(\Box_g V,\nabla_\lambda V)_+$ plus the term $(\nabla^\mu V,[\nabla_\mu,\nabla_\lambda]V)_+$ and bounded multiples of $|\nabla V|_+^2$. The commutator is $W*V$, already among the indicated products. Differentiating the multiplier $u$ costs another bounded multiple of $|F_k|^2$. Thus (10) holds equally for $J^{\rm w}$.

The current is future causal with time component $|F_k|^2$ and frozen flux
$$
 Q_{\rm w}(F_k)=\nu(J^{\rm w})
 =|\nabla_0 V+\nabla_n V|_+^2+\sum_{A\perp n}|\nabla_A V|_+^2 ,
 \tag{13}
$$
where the sum uses an orthonormal pair. This follows by expanding the squares. In particular (13) holds in every choice of unit direction, proving causality. From now on use the average of the current in (9) and $J^{\rm w}$ as $J_k$ and the average of their frozen quadratic forms as $Q$. For $k=0$ keep (9) alone.

**Lemma 3.** For any array $D$ of $k$ derivative slots and a symmetric trace-free pair in the curvature slots, write $\Delta D$ for the list of differences under permutation of derivative slots. At a visible edge point,
$$
 |D|^2\le C\left(Q(D)+|\Delta D|^2+
       \sum_{a\in\mathcal A}|a^\top D_{0\cdots0,E}a|^2\right).
$$

**Proof.** If the right side is zero, (13) says the first derivative slot is proportional to $\nu=(1,-n)$. Permutation symmetry therefore forces $D=\nu^{\otimes k}\otimes(E,B)$. The flux of (9) gives (11). The last tests are the readings of $E$ since $\nu_0=1$. Thus (3) kills $E$, and (11) kills $B$. The bound follows by compactness on the finite-dimensional unit sphere. $\square$

The constant in this lemma cannot be uniform in derivative order. For the pure conormal array in the proof with $E\ne0$, $|D|^2=2^{k+1}|E|^2$ and the last sum is at most $|\mathcal A|\cdot |E|^2$.

Write $d=\phi(z)-t$. In a sufficiently small patch truncate at
$$
 \Omega_\epsilon=\{d>\epsilon e^{Lt}\}
 \tag{14}
$$
for a fixed $L>0$ to be chosen below. Suppose the lower orders are known and $\partial_t^k Y_a$ is locally square integrable for each listed axis. Take $D=F_k$ in Lemma 3. The permutation differences cost only the products of total order $k-2$ by covariant commutation. Because the frame is parallel along each observer, the last outputs are exactly $\partial_t^k Y_a$. Thus for any fixed bounded $C^1$ cutoff $\chi$ supported inside this patch, integration on $\Omega_\epsilon$ in spacetime volume gives
$$
 \int\chi^2|F_k|^2
 \le C_0\int\chi^2 Q(F_k)+C_\chi .
 \tag{15}
$$
Here $C_0$ is independent of $\chi$ and $C_\chi$ includes only the observation norms and known lower products with cutoff. Both constants are independent of the truncation. Up to the truncated edge the fields are smooth on the compact support. No high-order integrability at $H$ has been assumed.


## 5. Recovering the flux by an interior estimate

Choose $L$ in (14) large enough that on the truncated boundary all future causal vectors are outgoing. Indeed a future causal $X$ normalized by $dt(X)=1$ has
$$
 Xd\le -1+|d_z\phi|_{h(t,z)^{-1}}\le C d .
 \tag{16}
$$
At $t=\phi(z)$ the spatial norm is one. The variation in $t$ is uniformly Lipschitz since the spatial metric consists of inner products of Jacobi fields along the observers, with bounded first time derivatives on our compact tube. Thus $X(d-\epsilon e^{Lt})\le0$ on its zero set for $L>C$. This sign avoids any boundary data, including in the limit $\epsilon\downarrow0$.

We need a cutoff whose variation near the null face is paid for by the flux itself. Translate $z(p)$ to zero. For a small radius $\rho$, put
$$
 \beta=\rho^2/4,\qquad s=d-|z|^2+\beta,\qquad
 f(s)=\begin{cases}e^{-1/s}&s>0,\\0&s\le0.\end{cases}
$$
Let $0\le\theta(d)\le1$ equal one up to $\beta/2$ and zero from $\beta$ on, with a smooth transition. Take
$$
 w=f(s)\theta(d)^2,\qquad \chi=\sqrt{f'(s)}\,\theta(d).
$$
These weights are $C^1$ on the tube, supported for $d\ge0$ inside $|z|<\rho$ and $d\le\beta$ in the sense of their restriction to the past. They are positive near $p$ there. Where nonzero, $w=s^2\chi^2\le4\beta^2\chi^2$. We may cut them off on the open future side as well. The part of $J_k w$ differentiating $\theta$ is supported in a compact subset of $M$. All its integrals are bounded uniformly in $\epsilon$ for fixed $\rho$ by interior smoothness.

Since $-ds=d(t-\phi)+d(|z|^2)$ is close to the frozen covector $\nu$ in frame components, (9) and (13) give
$$
 -J_k w\ \ge\ \chi^2\big[ Q(F_k)-o_{\rho\to0}(1)|F_k|^2\big]
                -\text{an integrable interior error} .
$$
By (16) the total boundary flux of $wJ_k$ on (14) is nonnegative. The divergence theorem, then (10) and §3, give
$$
 \int\chi^2 Q(F_k)
 \le \left(o_{\rho\to0}(1)+4C_k\beta^2\right)\int\chi^2|F_k|^2+C_\rho .
 \tag{17}
$$
This is the reason for the particular two weights. An arbitrary spatial cutoff could have produced a top-order integral in an uncontrolled collar.

Choose $\rho$ so that the coefficient in (17) is smaller than $1/(2C_0)$ in (15). Absorb, and let $\epsilon$ decrease to zero. We obtain a finite local square integral for $F_k$.

The induction starts with bounded curvature. If only the order $k$ record condition is given, lower orders follow by integration down each observer line from an interior cap and Cauchy–Schwarz on uniformly bounded time intervals. Conversely, projection of $F_k$ onto the all-time word gives the record derivatives directly. This proves (4). In the all-orders case the induction can be made on a fixed open patch of visibility and finite record integrals. At each order the argument works locally at **every** edge point in that patch. A compact subpatch is covered by finitely many such neighborhoods at each order. This quantifier is important for obtaining smoothness on a common region.

## 6. From square integrals to a smooth vacuum passage

### Necessity, including another choice of extension

If the metric has a smooth continuation in the synchronous chart, the geodesics and frames from an interior cap are smooth locally across the edge, and all integrals are finite on a smaller patch. This reasoning also works for any smooth Lorentzian extension containing the nearby open past and giving the central timelike geodesic a regular endpoint. Indeed the tangent has a finite limit there. In a small chart with temporal coordinate $T$ all velocities on the final segment have coordinate size bounded by $C\dot T$. The geodesic equation gives $|\ddot T|\le C\dot T^2$, so $|d\log\dot T/dT|\le C$ on a finite $T$ interval. Bounded velocity and acceleration give the limit and the curve continues.

Solve the smooth geodesic and parallel transport equations from the cap in this extension. By continuous dependence along the central compact segment their solutions for nearby labels exist through a neighborhood of the crossing. By uniqueness they agree on the common open past up to each corresponding crossing time. The resulting geodesic map has nonsingular differential at $p$ because the pulled-back metric on the past has nondegenerate limit by (1). This recovers a smooth metric in the required local chart.

### Smooth jets up to the edge

With all orders in (4) available, every $F_j$ is locally bounded up to the edge. For example (12) first puts all orders in $L^4$, then in $W^{1,4}$ in components and hence in $L^8$ on smaller Lipschitz patches, and finally in $W^{1,8}$ and $L^\infty$. No derivatives of coefficients beyond those in (12) are needed.

We explain how to return to ordinary metric derivatives. For each label field $X=\partial_{z^i}$ let $X^a$ be its frame components and $P_{ab}=g(\nabla_X e_a,e_b)$. The Jacobi equation and commutation with parallel transport give
$$
 \partial_t^2 X^a=(R(u,X)u)^a,\qquad
 \partial_t P_{ab}=g(R(u,X)e_a,e_b)
 \tag{18}
$$
in the convention $R(u,X)=[\nabla_u,\nabla_X]-\nabla_{[u,X]}$. The label derivative of any $F_j$ is a contraction of $X$ with $F_{j+1}$ plus terms $P*F_j$. Starting at a compact cap inside the past, all the $X^a,\partial_t X^a,P_{ab}$ are bounded by (18). Induct on label order $m$. Differentiating $F_j$ in the labels $m$ times uses only derivatives of $X,P$ through order $m-1$. Differentiating (18) $m$ times therefore gives linear ODEs with bounded coefficients and bounded forcing for the new derivatives. The initial data are smooth and the flight times bounded. This gives all label bounds and then all mixed bounds by (18) and time parallelism. Thus $h_{ij}$, the Gram matrix of the label fields, has bounded derivatives of every order on a common smaller past patch.

These are smooth Whitney jets on its closure locally. Near a Lipschitz graph, nearby interior points can be joined inside by a path of length at most a fixed multiple of their distance, by moving below the graph, across and back. Applying this first to derivatives and then to their Taylor remainders gives continuous limits and the Whitney estimates of every order. More explicitly, subtract the degree $m$ Taylor polynomial at the first point. Integrating from its vanishing jets along the path, from order $m$ down, bounds the order $j\le m$ error by $C_m$ times distance to power $m+1-j$. Whitney's smooth extension theorem on a smaller closed patch gives a smooth auxiliary Lorentzian metric $\bar g$ agreeing on the past. It need not satisfy the vacuum equations on the future side.

### Extending the vacuum constraints across the cut

We give the local argument because an unconstrained extension of smooth metric jets would not by itself prove the vacuum assertion. The method uses [Rácz, §4.2 and Theorem 4.3](https://arxiv.org/abs/1508.01810) on the algebraic-hyperbolic constraints.

Use smooth spacelike caps in $\bar g$ of the form $t=b(z)-\delta$, $b(0)=\phi(0)$ and $db(0)=0$, for small $\delta\ge0$. At $\delta=0$ take coordinates $(x,y^1,y^2)$ in $z$ so the cut of $H$ on this cap has tangent plane $x=0$, the past lying toward negative $x$. For nearby caps the cut is $x=\psi_\delta(y)$ with small first derivatives in a uniform patch, by transversality. Choose $x,y$ orthonormal at the center of the first cap. Write $h_c$ for the induced three-metric and $N$ for the unit normal to the two-leaves $x=\text{constant}$ in this metric, pointing toward increasing $x$. In a tangential orthonormal frame decompose the second fundamental form $K$ of the cap as
$$
 K_{NN}=\kappa,\qquad K_{NA}=v_A,\qquad K_{AB}=Q_{AB}+\tfrac12 L\delta_{AB},\qquad \operatorname{tr}Q=0.
$$
Here $L$ is the tangential trace and $Q$ denotes the tangential trace-free tensor only in this subsection. Choose the Hessian of $b$ at zero so $\kappa L<0$ there. The Hessian contributes to $K$ by an arbitrary symmetric matrix times a nonzero scalar with the slope and metric fixed. This is a choice of a local cap, with no global foliation requirement. The strict inequality persists uniformly nearby.

Retain $h_c,Q$ of the smooth auxiliary metric throughout the cap. The vacuum Hamiltonian constraint gives
$$
 2\kappa L=2|v|^2+|Q|^2-R(h_c)-\tfrac12 L^2 .
 \tag{19}
$$
Use it to eliminate $\kappa$. The momentum constraint $\operatorname{div}K-d\operatorname{tr}K=0$ has principal equations
$$
 \partial_N L-\partial_A v_A=\cdots,\qquad
 \partial_N v_A+(\kappa/L)\partial_A L-(2v_B/L)\partial_A v_B=\cdots .
 \tag{20}
$$
The dots contain smooth functions of position, $L,v$ and the given data with their derivatives. Indeed differentiating (19) in the unknowns gives $\kappa_L=-\kappa/L-1/2$ and $\kappa_{v_B}=2v_B/L$. With $c=-\kappa/L>0$, $b_0=2v/L$ the tangential symbol and a symmetrizer are
$$
 \begin{pmatrix}0&-\xi^\top\\-c\xi&-\xi b_0^\top\end{pmatrix},
 \qquad
 S=\begin{pmatrix}c&b_0^\top\\b_0&I+b_0 b_0^\top/c\end{pmatrix}.
$$
The product with $S$ on the left is symmetric and $S$ is positive by the Schur complement. The evolution variable is $x$, since the covector $dx$ evaluates positively on $N$ and vanishes on the tangential frame.

Start (20) at $x=-a$ with $L,v$ from $\bar g$ on a full fixed $y$ patch. By local smooth symmetric hyperbolic existence choose $a>0$ small so this solution covers a neighborhood of the cut center, uniformly for small $\delta$. To make the uniformity explicit, the input families for $a,\delta$ near zero are smooth on a common patch with bounded norms and a strict sign margin. The local existence interval on a smaller patch has a positive lower bound before choosing $a$ and then $\delta$ sufficiently small. We need no assertion that the whole initial sheet lies in the past. On the part that does lie there the auxiliary data satisfy the constraints. The cut is spacelike for (20) with positive $x$ conormal because its slopes are small and the characteristic speeds bounded. Backward dependence from points $x<\psi_\delta(y)$ therefore stays on the past side on its way to $x=-a$. Equivalently the cut is a strict outflow boundary for the difference energy there. Uniqueness yields agreement with the auxiliary data on the past part of a uniform smaller cap patch through (19)–(20). We now have smooth vacuum Cauchy data on both sides of the cut.

### A vacuum solution matching the whole past side

Use the ordinary smooth local Cauchy theorem for Einstein's equations in generalized wave gauge, with fixed gauge source equal to the contracted Christoffel symbols of $\bar g$ in the chart. Use the lapse and shift of $\bar g$ on the cap. The spatial metric and $K$ fix the normal derivatives of the spatial metric and the four wave gauge equations fix the remaining four derivatives. Thus these data agree with the full auxiliary Cauchy data on the past portion. The reduced quasilinear wave equations have a smooth solution on a uniform smaller patch for a uniform positive time. This again follows from smooth local existence with bounded data and a uniform spacelike margin. The gauge differences solve the homogeneous constraint wave system by the contracted Bianchi identity. They vanish initially by construction, their normal derivatives vanish by the four vacuum constraints, and hence the solution is vacuum.

For small positive $\delta$ the resulting patch reaches a whole neighborhood of $p$ to the future of the cap. In the past side of this patch the difference from $\bar g$ satisfies a linear wave system with the principal operator of $\bar g$. In fact the difference of inverse metrics multiplying second derivatives of the new smooth solution is a lower-order difference term. The gauge source is the same and $\bar g$ already solves the reduced equations there. The past causal paths from a pre-edge point stay on that side down to the cap, by (16) applied to $\bar g$, shrinking the patch so they avoid lateral boundaries. Zero difference data and domain uniqueness give equality on the whole local past side. This proves the vacuum assertion without any smoothness assumption on the cut beyond $C^1$. No field equation has been inferred on the future side of the unconstrained Whitney extension itself.

## 7. What one earlier cross section can determine

We prove the propagation statement for the curvature condition in (4). It is independent of which regular chart and parallel frame were chosen, by equivalence of norms on compact sets in the given continuation. Take a short generator segment from $p_0$ to $q$ in a small normal patch with a little room at the ends. Use a short synchronous tube covering it, with a universal array as in (5). We can take sufficiently short geometric steps independently of the radii of any high-regularity neighborhoods.

Assume order $k$ holds near $p_0$. The lower orders do also by (4) and time integration. Inductively suppose the lower orders hold near all points of the segment. They hold up to the edge on compact subpatches of an open set around the segment, so the products in (10) for $j=k$ are integrable there after squaring.

The truncated causal past of $q$ down to a time just after $p_0$ meets $H$ only on the segment. Indeed (16) prevents a past-directed causal curve that enters the open past from returning to the face. A causal curve staying on the face is part of its null generator by local achronality, and the tangent null direction and the geodesic through each point are unique. The rest of this compact past is in $M$. Choose the bottom time $t_0$ just after $p_0$ so that the integral of $|F_k|^2$ on the past part of its slice near the generator is finite, by Fubini in the initial neighborhood. The rest of the bottom is compactly interior away from that neighborhood.

Enlarge the truncated past slightly by moving its tip a short timelike distance to the future of $q$ in the given ambient metric. Its intersection with $H$ still lies in the open set of lower-order control and its bottom meets $H$ only in the initial neighborhood. This follows by taking limits in the normal chart. Here the segment has been made small enough that the whole backward cone down to the bottom remains in the chart.

Integrate (10) in the enlarged cone above $t_0$, below a variable time and inside (14). The lateral cone boundary is outgoing for the current, as is the truncation by (16). Consequently the slice integral $I_\epsilon(t)$ of $|F_k|^2$ obeys
$$
 I_\epsilon(t)\le I_\epsilon(t_0)+C\int_{t_0}^t I_\epsilon(r)\,dr+C'
$$
with constants independent of $\epsilon$. The last constant bounds the integral of the lower products. The boundaries can be used as Lipschitz graphs, with the cone tip omitted by stopping below it. The slice estimate, Gronwall's inequality and passage to the limit yield the desired local integral near $q$. This proves the induction on the segment. A finite chain of short pieces gives the result along any indicated compact subsegment.

For a face with smooth passage already known off one generator, suppose at some earlier point on it every finite order is locally integrable, possibly in successively smaller neighborhoods. Propagating each order to **every** strictly later point makes that order locally integrable along a whole open later segment. Off the generator all orders are locally integrable already. A compact neighborhood about any interior point of that later segment therefore has finite integrals at every order, by a finite cover separately for each order. Here the generator is locally a single arc in the patch, as in the null graphs in Proposition 2.1 of the source. Section 6 gives smooth passage. Taking the contrapositive proves part 3, including persistence of failure toward the past for any given failing order.

In particular, conditional on the finite passage and the punctured smooth passage in the gravitational collapse preprint, a failure anywhere on the physical exceptional generator would force finite-order divergence detectable throughout an earlier tail. Alternatively, finding all finite orders locally integrable at a sequence of points tending to its past end would give local smooth vacuum passage at every interior point of that generator. These conclusions do not evaluate the integrals, decide whether the **given** future continuation is smooth, or glue the possible local replacements into a global extension.

## 8. Exact tolerance of missing and incorrect readings

The ideal count has a sharp extension to a damaged array. Suppose the input to a decision rule consists of the labels, times up to the graph, fixed axes and the derivative readings for each order. In the aligned problem $n$ is supplied when the axes are chosen. In the universal problem the axes must be fixed independently of $n$. No other metric data are supplied. At each point and order, up to $r$ entries may be missing, and up to $s$ of the remaining entries can be arbitrarily wrong with unknown locations. The reports and masks are measurable. They may change with observer, time and derivative order. This is an oracle for derivative values. Differentiating a corrupted time series need not give data in this model.

The count below has the classical form for erasures and errors. In the present problem it requires both a uniform observation estimate when the surviving entries change at each point and order, and pairs of actual vacuum metrics with indistinguishable reports below the threshold.

**Theorem 4.** The least possible number of fixed axes for an exact smooth passage decision in this model is
$$
 m=q+r+2s,\qquad q=2\ \text{aligned},\qquad q=4\ \text{universal}.
$$
For the corresponding arrays, drop the $s$ largest magnitudes in each available list and sum squares of the rest. Smooth passage is equivalent to local integrability of these sums for every order on one common patch. Integrability through order $k$ is equivalent to the full curvature condition through order $k$. Ties may be resolved arbitrarily.

**Construction.** Use $\theta_j=j\pi/(2m)$, $0\le j<m$. In the aligned problem use transverse axes at these angles. Any two have independent doubled angles. In fact the smaller eigenvalue of the two-reading Gram matrix on $(a_+,a_\times)$ is $1-|\cos(2\theta_i-2\theta_j)|$, at least $1-\cos(\pi/m)$. This worst-pair value is optimal since among $m$ lines of doubled angles modulo $\pi$, some pair has gap at most $\pi/m$. Shorter transverse projections can only decrease their Gram matrix.

For the universal array choose
$$
 a_j=(\sqrt2\cos\theta_j,\sqrt2\sin\theta_j,1)/\sqrt3 .
$$
For any trace-free symmetric $T$ write $h=(T_{11}-T_{22})/2$, $b=T_{12}$, $c=T_{13}$ and $d=T_{23}$. Its reading at angle $\theta$ is
$$
 y(\theta)=\tfrac23(h\cos 2\theta+b\sin 2\theta+\sqrt2 c\cos\theta+\sqrt2 d\sin\theta).
$$
Any four zeros at the listed angles force all four coefficients to vanish. Indeed $z^2y(\theta)$, for $z=e^{i\theta}$, is a polynomial of degree at most four with zero quadratic coefficient. If it were nonzero with four distinct such roots, the sum of their six pair products would vanish. But each pair product has strictly positive imaginary part. We have recovered the invertible kernel direction of (5).

For a five-axis example with more angular spread, one may instead take all five equally spaced azimuths on the full circle. Any four retain the quantitative bound
$$
 \sum_{\rm retained} y_j^2\ \ge\ \tfrac1{36}|T|^2
 \quad\text{for singular trace-free symmetric }T
$$
in Frobenius norm. The five readings sum to zero, so dropping one keeps at least a fifth of their squared sum. By orthogonality the total is $\tfrac{10}{9}(h^2+b^2+2c^2+2d^2)$. This is at least $5/9$ times the squared norm after projecting off $\operatorname{diag}(1,1,-2)$. The removed norm squared is $3T_{33}^2/2\le 3|T|^2/4$ since the nonzero eigenvalues of a singular trace-free matrix are opposite.

For comparison, the explicit four-axis list (5) has a squared response at least $16|T|^2/1043$ for every such $T$. Indeed on the orthogonal complement of $\operatorname{diag}(1,1,-2)$ in trace-free space the normalized axes give the matrix
$$
 M=\frac{\sqrt2}{75}
 \begin{pmatrix}0&25&25&25\\0&-25&25&-25\\0&-25&-25&25\\24&7&35&5\end{pmatrix}
$$
in the orthonormal basis of diagonal difference and symmetric off-diagonals $12,13,23$. Direct inversion gives $\operatorname{tr}[(M^\top M)^{-1}]=1043/64$. The same projection argument yields the stated lower bound.

### Optimal conditioning with four axes

One can do sharply better than the lower bound just given by changing the four axes. Over all four unit axes, the largest possible worst squared response
$$
 \min_{\substack{T=T^\top,\ \operatorname{tr}T=0\\
                 \det T=0,\ |T|=1}}
 \sum_{j=1}^4 (a_j^\top T a_j)^2
$$
is **exactly $1/9$**, in Frobenius norm. This measures the visible polarization at order zero, without the higher-order constants of Lemma 3.

Use the cone of universal axes above with azimuths $0,\pi,\pi/4,5\pi/4$. Pairing opposite azimuths, the response is
$$
 \tfrac89\big(h^2+b^2+2c^2+(c+d)^2\big)
 \ \ge\ \tfrac89\big(h^2+b^2+(2-\sqrt2)(c^2+d^2)\big).
$$
Put $r^2=c^2+d^2$. The eigenvalues of $T$ are $0,\pm1/\sqrt2$, so $r^2+T_{33}^2\le1/2$. Thus
$$
 h^2+b^2=1/2-r^2-3T_{33}^2/4\ge1/8-r^2/4 .
$$
This proves the lower bound, attained for $T=\operatorname{diag}(1,0,-1)/\sqrt2$.

For the upper bound we may assume universal visibility. The four measurements on trace-free matrices have a one-dimensional kernel, spanned after rotation and scaling by $\operatorname{diag}(1+u,1-u,-2)$ with $0\le u<1$. For each axis $(x,y,z)$ put $X=x^2-y^2$, $Y=2xy$. Then
$$
 3z^2=1+uX,\qquad X^2+Y^2=(2-uX)^2/9 .
$$
Test $T=(v v^\top-e_3 e_3^\top)/\sqrt2$ with $v=(\cos\theta,\sin\theta,0)$. The reading is
$$
 \frac{X(\cos2\theta-u)+Y\sin2\theta}{2\sqrt2}.
$$
Write $\langle\cdot\rangle$ for the average over the four axes and $A=\langle X^2\rangle$. If $\theta=0$ gives response at most $1/9$ we are done. Otherwise $A(1-u)^2>2/9$. Average the two responses at $\theta=\pm\pi/8$. Twice this average is
$$
\begin{aligned}
 \tfrac12\langle X^2+Y^2\rangle-(\sqrt2 u-u^2)A
 &=\tfrac29-\tfrac{2u}{9}\langle X\rangle
      -u(\sqrt2-19u/18)A \\
 &\le \tfrac29+u\sqrt A\big(\tfrac29-(\sqrt2-19u/18)\sqrt A\big).
\end{aligned}
$$
The parenthesis is negative, since $\sqrt2-19u/18\ge\sqrt2(1-u)$ and $\sqrt A(1-u)>\sqrt2/3$. So one response is at most $1/9$. In particular a noncircular cone, $u>0$, cannot improve on the circular design.

In fact equality determines the four axes up to rotation, signs and permutation. For $u>0$ the same strict bound from $\theta=\pm\pi/8$ works even if the response at zero is exactly $1/9$, because the proof needs only $\sqrt A(1-u)\ge\sqrt2/3$. Thus $u=0$. Choose signs so that $z>0$ and write the four cone azimuths as $\phi_j$. On the trial matrices parametrized by $\theta$, the mean response over $\theta$ is $1/9$. It must therefore be constant, giving $\sum_j e^{4i\phi_j}=0$ by expanding the squared cosines.

Each such trial matrix is a minimum also under rotations mixing $e_3$ with the horizontal plane. The two horizontal eigenvalues are different from the third, so the first variations span all changes of $(c,d)$ with $(h,b)$ unchanged to first order. Stationarity at every $\theta$ implies that the two columns of first harmonics in the reading formula are orthogonal to both columns of second harmonics, since the trials span the $(h,b)$ plane after projection. By the product formulas this gives $\sum_j e^{i\phi_j}=0$. The four complex units are two opposite pairs. Indeed the monic polynomial with these roots has no cubic term, and the linear term also vanishes since the sum of reciprocals is the conjugate of the sum. The vanishing fourth moment now forces the two pair angles to differ by $\pi/4$ modulo $\pi/2$, as claimed.

### Proof of the damage threshold

**Sufficiency.** In a smooth passage the trimmed sum is bounded by the sum of squares of all true readings at that order, since trimming minimizes the sum and all corruptions could have been dropped. Conversely, at least $q$ correct entries survive. Lemma 3 holds with one common constant for every choice of $q$ of the axes by finiteness. Apply it pointwise to any surviving correct subset. Its observation term is bounded by the trimmed sum, so (15) and the induction in §§3–6 still work. The same argument through any finite order proves the finite-order assertion. Even the nominally correct reports may carry additive errors of finite local squared integral at each order on the common patch. The two implications still follow by the triangle inequality for the selected entries, and the lower bound below already uses exact undamaged entries.

**Necessity.** With fewer axes, erase up to $r$ of them. Excluding at most $2s$ more leaves fewer than $q$. Select a missed polarization for that remaining list as in §2. In the aligned case keep the supplied direction fixed. In the universal case take the missed direction after the list has been fixed.

Compare (6) to flat spacetime using **identical** observer labels and crossing times. To see that this is possible solve $P''=b(s)A P$ with $P(0)=I$, $P'(0)=0$ for a two by two matrix. It stays invertible locally and $P^\top P'$ is symmetric by the ODE. The substitutions
$$
 x=P(s)w,\qquad v=V+\tfrac12 w^\top P^\top P'w,\qquad
 s=(t-z_3)/\sqrt2,\qquad V=(t+z_3)/\sqrt2
$$
give the Rosen form $-dt^2+dz_3^2+dw^\top P^\top P\,dw$. Thus the label lines of fixed $(w,z_3)$ are synchronous observers with $c=1/\sqrt2$ and common graph $t=z_3$, also in the flat case $P=I$. Use the same frame convention of §2 and the same constant rotation in both worlds. The graph and the normalized conormal in the frame agree. The measurement decision problem supplies no transverse distance matrix.

The reports can be identical in the two worlds. Only the excluded set of at most $2s$ nonerased axes could differ. Split it into two groups of size at most $s$ and report the plane-wave values on one and the flat values on the other, at every time and order. Each world satisfies the budget. This lower bound already works for a fixed, time-independent pattern of failures, proving necessity for the more permissive model. $\square$


## 9. Scope and related work

* For related array design, [Boyle, equations (29) and (34a)](https://arxiv.org/abs/1008.4997) studies equal response of a short-baseline gravitational wave network with single-axis detectors. Its isotropy condition requires the full fourth moment. Section 8 instead maximizes the least response on the singular trace-free polarizations for four equal, unit-axis measurements. This finite problem concerns visibility, with no model of hardware noise. The resonant-sphere literature also studies angular layouts. See [Johnson and Merkowitz](https://doi.org/10.1103/PhysRevLett.70.2367), [Merkowitz and Johnson, §VII](https://arxiv.org/abs/gr-qc/9706062) and [their study of imperfections](https://arxiv.org/abs/gr-qc/9801027) for six radial transducers and five quadrupole channels. [Lobo and Serrano, §5](https://arxiv.org/abs/astro-ph/9904198) analyze five equally spaced azimuths on one parallel. The colatitude of our five-axis example loses the $m=0$ channel in their (43). The lost tensor $\operatorname{diag}(1,1,-2)$ is nonsingular. The criterion here can tolerate such a loss.
* [Rácz, *Space-time extensions II*, Theorems 4.2 and 6.1](https://arxiv.org/abs/0803.0648) uses parallel frames, bounds on curvature and its lower covariant derivatives and line integrals at the top order to give extension results in a more general singularity setting. [Rácz, *Spacetime singularities and curvature blow-ups*, Proposition 2 and Theorem 3](https://arxiv.org/abs/2301.00572) uses tidal and frame-drag components together with transverse differentiation of the tidal field for extensions in a weak metric class. Our $C^2$ starting hypothesis already puts us beyond that low-regularity question. It is the recovery of **all directions at the same derivative order from two time traces per observer** that is at issue here.
* Breakdown criteria on spacelike foliations address other geometries. For example [Parlongue, Theorem 3.5.1](https://arxiv.org/abs/1107.0473) uses deformation tensor control and a non-crushing condition in a local time-harmonic setting. A null edge carries the kernel (11) even with regular background geometry. [Cabet, Chruściel and Tagne Wafo, §5.1](https://arxiv.org/abs/1406.3009) develop the curvature equations in their characteristic initial value theory. Our data lie in the open past and prescribe no characteristic initial values.
* The coercive estimate in the appendix, symmetric hyperbolic existence, Whitney extension and wave reduction are established tools. For the local vacuum theorem see [Isenberg, Theorem 1 and its proof discussion](https://arxiv.org/abs/1304.1960). A fixed smooth wave gauge source changes only lower-order terms. For a different constraint extension problem [Czimek, Theorem 3.1](https://arxiv.org/abs/1609.08814) extends small maximal data on a ball to asymptotically flat maximal data. Here a freely bent local cap secures the sign needed for the Rácz method. No global maximal cap or asymptotic prescription is involved. In particular the global slicing obstruction discussed in [Winicour, §2](https://arxiv.org/abs/1704.00863) does not apply to choosing a local two-jet.
* The forward smooth propagation idea for the given finite-order solution is used already in [OpenAI, Appendix Aj2.3 and Appendix Am](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf). Section 7 works at separate one-sided curvature orders and does not require smooth data on the future side of an earlier slice. Their §7.2.2, Lemma 7.4, uses the very same parallel-axis observable to distinguish different futures by varying the wave after crossing. Appendix Zb1.2 identifies the transverse traceless characteristic kernel for their reduced metric linearization. We use the corresponding polarization space for curvature in (11) to test existence of a smooth passage from the past.

## 10. Finite checks

The companion script uses exact rational elimination on symmetric derivative words at orders one through five. For the joint flux it finds nullities $2,1,0,0$ with no axes, one transverse axis, two aligned axes and the four axes in (5). A control deletes the wave flux. Then even a static linear field with transverse electric entries $E_{11}=x$, $E_{12}=-y$, $E_{22}=-x$ and $B=e_3\times E$ passes the linear Bianchi and time tests with nonzero transverse jet. This explains the need for either the extra wave estimate or a differential argument such as the appendix.

The separate **challenge.py** computes the weaker response of the two transverse polarizations at each of many directions, checks the minimizing family and probes the upper bound on eccentric cones. The original script also checks four-axis sublists, a pentagonal design, the cap symmetrizer, the Rosen transformation and the damage threshold including ambiguity one below it. The Lean file verifies the four-axis kernel, scalar flux and symmetrizer identities over the rationals and the integer error counts. These finite checks do not formalize the spacetime estimates or existence theorems.

## Appendix. A proof with only the first-order flux

An alternative proof of (15) and §5 works with just the Bianchi current. Throughout this appendix let $J_k,Q$ refer only to (9) and its frozen flux. This shows how to replace the wave energy by a coercive first-order estimate at a null edge.

Fix $k\ge1$ and put $U=F_{k-1}$. The aim is to control $DU$ by the proper-time records, the flux that will be estimated in §5 and lower orders. At one boundary point use the following first-order principal parts on $U$.

* Use $A(D),C(D_{\rm sp})$ on each word.
* Take the differences of $DU$ under all permutations of its $k$ derivative slots.
* Include the linear output $A(\nu)^{1/2}DU$ on every word, taking the nonnegative square root on the column space.
* Include $a^\top D_0 U_{0\cdots0,E} a$ for each recorded axis. This is exactly $\partial_t^k Y_a$ on the actual array because the frame is parallel in time.

The first two sets of outputs on the actual array cost only the right side of (8) with $j=k-1$. Denote the combined operator by $\mathcal L$ with its input restricted to arrays of symmetric trace-free pairs. The only frozen coefficients needed in use below are the flux matrix and the frame descriptions of axes. The frame derivatives themselves may vary.

**Lemma 5.** At a visible edge point the frozen symbol of $\mathcal L$ is injective for every nonzero real covector and also for every covector of the form $\zeta=\xi+i\lambda\nu$, where $\xi$ is real and $\lambda\ne0$.

**Proof.** In the kernel the permutation equations give
$$
 U=\zeta^{\otimes(k-1)}\otimes (E,B).
$$
For this, choose a slot value for which $\zeta$ has a nonzero component and interchange it with each remaining derivative slot in $\zeta\otimes U$. For $k=1$ there are no interchanges. Write $w=(E,B)$. The flux output forces $A(\nu)w=0$ also over the complex numbers. The Bianchi equations impose $A(\zeta)w=C(\zeta_{\rm sp})w=0$. Hence $A(\xi)w=C(\xi_{\rm sp})w=0$ by (11), using $\lambda=0$ for the real case.

For $w\ne0$ and $\xi\ne0$ these real Bianchi equations force $\xi_0^2=|\xi_{\rm sp}|^2$ by the double cross product and divergence. Moreover (11) gives
$$
 \langle A(\xi)w,w\rangle
   =(\xi_0+n\cdot\xi_{\rm sp})\,|w|^2
$$
with the Hermitian product. Thus $\xi$ is proportional to $\nu$, a conclusion also true if $\xi=0$. It follows that $\zeta$ is a nonzero multiple of $\nu$. Its time component is nonzero, so the last outputs are $\zeta_0^k a^\top E a$. Condition (3) forces $E=0$, also by complex linearity, and then $B=0$. $\square$

For precision we recall the half-space estimate behind the argument. This is the first-order $L^2$ case of Aronszajn's coercive inequality, see [Gmeineder, Raiță and Van Schaftingen, (1.2) and conditions (a)–(b)](https://arxiv.org/abs/2211.08167). For a constant homogeneous first-order system with the two symbol properties of Lemma 5 one has
$$
 \|Dv\|_2\le C\|\mathcal L v\|_2
 \tag{21}
$$
on a half-space with normal $\nu$ for smooth functions supported compactly up to its boundary. After a linear change of variables take the Fourier transform along the boundary. At a unit tangential frequency $\eta$, the operator on the half-line is $B_0 v'+iB(\eta)v$ with $B_0$ injective. If the $H^1$ bound by this expression failed uniformly, pass to a converging sequence of frequencies and weak $H^1$ limit of unit-norm functions with outputs tending to zero. The limit solves the homogeneous system. A left inverse of $B_0$ makes this a constant matrix ODE. Its nonzero $L^2$ solutions would contain a decaying exponential times a polynomial, with a leading vector satisfying the full symbol equations at a nonreal normal frequency. To see this take the leading coefficient separately at each exponential, which is valid by linear independence. Lemma 5 excludes it.

The weak limit is therefore zero, so the boundary traces tend to zero by continuity of the trace to a finite-dimensional space. Subtract the traces times $e^{-s}$ on $s\ge0$ and extend by zero. The full-line Fourier estimate from real injectivity contradicts unit $H^1$ norm. Rescaling the tangential frequency proves (21), with zero frequency following directly from $B_0$.

For any fixed $L>0$ the same estimate holds on (14) for sufficiently small $\epsilon>0$ and with support sufficiently close to $p$, uniformly in $\epsilon$. Flatten by taking $d-\epsilon e^{Lt}$ as the inward coordinate. Its derivative and the frame coefficients are uniformly close to their limiting frozen values after shrinking the patch and then the range of $\epsilon$. The error in (21) is a small multiple of the derivative norm and can be absorbed. This argument only differentiates the coordinate change once. The constant-coefficient estimate extends to $H^1$ by density.

Suppose the lower orders are known and $\partial_t^k Y_a$ is locally square integrable for each listed axis. For any fixed bounded $C^1$ cutoff $\chi$ supported inside this patch, apply (21) to $\chi U$. Replacing $DU$ by $F_k$ in the resulting estimate costs lower orders by (12) and the connection formula. With all integrals on $\Omega_\epsilon$ and using spacetime volume this gives (15). Here $C_0$ may be fixed on a whole sufficiently small patch, independent of further shrinking and of $\chi$. The finite $C_\chi$ includes the observation norms, the products in §3 and products of first derivatives of the cutoff with $F_{k-1}$. Both constants are independent of the truncation. The actual fields are smooth up to the truncated edge on the compact support, so (15) has used no unproved high-order integrability at $H$.
