## Abstract

A collapsing geometry can amplify short gravitational waves in a Sobolev norm even as their effect on the metric and the ordinary tidal field becomes small. We prove this for exact, constraint-satisfying vacuum data on an outflow ball. Suppose a rescaled vacuum interior repeats with period $P$ and has a periodic light ray whose coordinate frequency falls by $e^{-\kappa P}$ per period. A nonzero transverse tide somewhere on the ray suffices. At every integer order $6\le j<1/2+1/\kappa$, initial errors tending to zero in $H^j\times H^{j-1}$ can give unbounded squared integrals of a dimensionless **scalar** curvature reading in a shrinking region located by a geodesic experiment. The construction uses different smooth data for different observation times. The theorem applies unconditionally to explicit Kasner metrics, even on closed three-tori where spatial inversion removes a constraint obstruction. It also addresses a question in the December 2026 vacuum-collapse preprint about constraint violations in a linear stability test, conditionally on the existence of the geometry claimed there.

## 1. The physical question

A calculation on a coordinate formulation of the Einstein equations can detect growth in data that fail the constraints, or in waves that are changes of coordinates. Does the low-regularity amplification predicted for a repeating collapse survive both tests?

[OpenAI, *Vacuum gravitational collapse V*, §§1.5, 2.1, 3.2 and 87.2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-V-Stable-attractors-and-curvature-growth-in-vacuum-collapse-December-30-2026/paper.pdf) identifies the exponent
$$
 1-(j-\tfrac12)\kappa
 \tag{1}
$$
for physical polarization transport on the marked ray. Here $\kappa$ denotes the **actual** redshift rate called $\kappa_*$ there. Proposition 87.1 and Corollary 87.2 concern the full linearized reduced system and explicitly leave the instability question on vacuum data aside. Their large-order attraction assertion is compatible with a positive (1) at lower orders.

We prove a local theorem. It does not use the existence argument, the period operator, the exterior continuation or any spectral assertion of that preprint. Section 8 checks the hypotheses directly on explicit metrics, then describes the separate conditional application. In particular this work supplies no verification of claims about cosmic censorship.

### Geometry and data

Let $D$ be a smooth closed three-ball. Assume a Ricci-flat Lorentz metric of signature $(-+++)$ on $[0,\infty)\times D$,
$$
 g=e^{-2\tau}G,\qquad G(\tau+P,x)=G(\tau,x),
 \qquad a=e^{-P}.
$$
We require $G$ of class $C^{j+6}$, $\tau$ temporal and increasing to the future, and a strictly spacelike outflow side. This means every future nonzero causal vector at the side points strictly out of the ball. Data at $\tau=0$ are free of boundary conditions and subject to the vacuum constraints. For a spatial metric $\gamma$ and second fundamental form $k$ these are
$$
 \Phi(\gamma,k)=
 (R_\gamma+(\operatorname{tr}_\gamma k)^2-|k|^2_\gamma,\
 \operatorname{div}_\gamma(k-(\operatorname{tr}_\gamma k)\gamma))=0 .
$$
Measure data differences in $X_j=H^j(D)\times H^{j-1}(D)$ in a fixed smooth atlas. All orders $j$ in the theorem are integers at least six.

Let a future null ray $\Gamma$ in the interior repeat in position and direction at time $P$. For its physical affine tangent $\ell$, write $\xi=g(\ell,\cdot)$. Assume, in the cylinder coordinates,
$$
 \xi(\tau+P)=b\xi(\tau),\qquad b=e^{-\kappa P},\qquad 0<\kappa<1 .
$$
The relation at one phase implies it at all phases by the homothety and the geodesic equation. The **screen** is the Euclidean two-space $\ell^\perp/\langle\ell\rangle$. In an orthonormal screen frame define the transverse tide
$$
 \alpha_{AB}=C(\ell,e_A,\ell,e_B),
$$
where $C$ is the Weyl tensor. It is symmetric and trace free. We require $\alpha\ne0$ somewhere on $\Gamma$. Section 3 proves that repulsion in all projective ray directions implies this condition.

### Observable

Using the metric being tested, set
$$
 K=C_{abcd}C^{abcd},\qquad
 B_{abcd}= C_{a p c q}C_b{}^p{}_d{}^q,\qquad
 I_j=(\nabla^{j-6}B)^{a_1\ldots a_{j-2}}\nabla_{a_1}\cdots\nabla_{a_{j-2}}K .
 \tag{2}
$$
Derivative slots come first in $\nabla^{j-6}B$. Under $g\mapsto c^2g$, $B$ as a covariant tensor is unchanged, $K$ scales by $c^{-4}$ and $I_j$ by $c^{-2j}$. This reading uses high curvature derivatives. A large reading need not imply a large change in curvature itself.

Fix a phase $s\in(0,P)$ specified in §3. Use a marked initial point and orthonormal frame, with the normal and a spatial frame, to specify the initial tangent of $\Gamma$. For the $n$th test take the following calibration from the reference metric.

* Record the physical affine length to the point at $\tau=nP+s$.
* At that point take the tetrad at phase $s$ translated by $nP$ and multiplied by $a^{-n}$. Parallel transport it back to the launch and record its components in the initial frame.

For a nearby solution $q$ launch with the same tangent components in the marked frame, use the same affine length and transport the recorded tetrad forward. The marked frame on the initial data can be obtained by orthonormalizing a fixed spatial basis and adding the future unit normal. Let $\Omega_n(q)$ be the image, under the exponential map at the endpoint, of vectors with components $a^n z$ in the transported tetrad, $|z|_{\mathbb R^4}<r$. A fixed sufficiently small $r>0$ works at every reference endpoint by the homothety. For each finite $n$ it works for sufficiently close metrics. Use
$$
 \mathcal E_n(q)^2
 =a^{(4j-4)n}\int_{\Omega_n(q)} |I_j(q)|^2\,dV_q ,
 \tag{3}
$$
where $dV_q$ is the positive spacetime volume density. Equivalently use $a^{-2n}q$ in both integrand and volume without the prefactor. The reference value is independent of $n$. The marking and the $n$-dependent clock and frame calibration are part of this experiment. The scalar, the region and its integral then transform covariantly under changes of coordinates.

## 2. Result

Put
$$
 R_j=a^{-1}b^{j-1/2}=\exp\big(P[1-(j-\tfrac12)\kappa]\big).
$$

**Theorem.** Under the above assumptions there exist constants $c,C_0>0$ independent of $n$ with the following property. Fix any $n\ge1$ and $0<\delta\le1$. There are smooth vacuum data on $D$ and corresponding vacuum solutions $q_\eta$ through $(n+1)P$, indexed by arbitrarily small $\eta>0$, such that, as $\eta\downarrow0$,
$$
 \begin{aligned}
 \limsup \|\operatorname{data}(q_\eta)-\operatorname{data}(g)\|_{X_j}
 &\le C_0\delta,\\
 \sup_{[0,(n+1)P]} \|e^{2\tau}(q_\eta-g)\|_{C^{j-2}} &\longrightarrow 0,\\
 \liminf\big(\mathcal E_n(q_\eta)^2-\mathcal E_n(g)^2\big)
 &\ge c^2\delta^2 R_j^{2n}.
 \end{aligned}
 \tag{4}
$$
The middle estimate includes mixed time and space derivatives in the comparison gauge of §6. Physical measurements in (3) require no use of that gauge.

For $j<j_c=1/2+1/\kappa$, take $\delta_n=R_j^{-n/2}$ and then choose $\eta_n$ sufficiently small at each $n$. This gives arbitrarily small initial errors and arbitrarily large terminal readings while the lower derivatives stay close throughout. If $j=j_c$ is an integer, keeping a small $\delta$ fixed rules out uniform relaxation of this reading on that data neighborhood.

The order of the choices matters. A wave packet need only remain concentrated for a **prescribed finite** number of echoes. This is an instability of uniform control near the reference data. It gives neither a single perturbed evolution with infinitely many growing episodes nor a conclusion about the global singularity of the perturbed development. No upper stability assertion for $j>j_c$ follows.

### A linear consequence

On the kernel of the linearized constraints at the reference data, take the linear response to the scalar $a^{2jn}I_j$ pulled back to the normal coordinate ball in (3), with the fixed reference rescaled volume there. Its distance in operator norm from the compact operators $X_j\supset\ker D\Phi\to L^2$ is at least $c_1 R_j^n$ for some $c_1>0$ independent of $n$. This is the derivative on regular one-parameter families extended by the bounded linearized equations. Section 7 proves the estimate without assuming Fréchet differentiability of the nonlinear flow at top order.

## 3. Finding a visible polarization

Write $\lambda$ for physical affine parameter. The tangent $\ell$ gains a factor $b/a^2$ per echo, so the affine increment loses that factor. The affine endpoint $\lambda_*$ is finite. In a null frame, the tensor $C(\ell,\cdot,\ell,\cdot)$ vanishes on inserting $\ell$ in either open slot. Raising both slots in a contraction leaves only the screen terms. Consequently
$$
 B(\ell,\ell,\ell,\ell)=|\alpha|^2=:L(\lambda).
 \tag{5}
$$

**A sufficient dynamical test.** Suppose the differential of the return after one period on the five-dimensional space of slice positions and null directions has all eigenvalues of modulus greater than one. If $\alpha$ vanished everywhere, the affine Jacobi equation projected to a parallel screen would be $J''=0$. In particular it would have a solution with screen displacement $(\lambda_*-\lambda)e_1$. This is realized by varying the initial position and direction of null geodesics. Indeed take initial orthogonal Jacobi data with those screen values and derivatives, adding a multiple of $\ell$ to put the initial displacement in the slice. Orthogonality of the initial derivative to $\ell$ is exactly the linearized null condition. The longitudinal component evolves by the ordinary Jacobi equation and drops out on the screen.

At fixed slice time the position variation is obtained by adding a multiple of $\ell$. It is therefore a spatial vector of physical length $\lambda_*-\lambda$. On the $n$th period its rescaled length is $O((a/b)^n)$, tending to zero. The full state variation at the start of that period is bounded by a constant times the supremum of its position variation through the period. In fact the linear map from initial state variation to position history on a period is injective since position and its first time derivative specify the null direction. Its domain is finite dimensional and the same map repeats. We have found a nonzero vector tending to zero under iteration of an expanding differential, a contradiction.

**Selecting the phase.** Along the ray $L$ repeats with factor $(b/a^2)^4$ by (5). It is unbounded near the finite endpoint. Thus for $m=j-6$, its $m$th affine derivative cannot vanish identically, since otherwise $L$ would be a bounded polynomial there. On some open interval both $L>0$ and $L^{(m)}\ne0$, by continuity and nonnegativity. Repetition, with the affine parameter rescaled from period to period, allows a phase $s\in(0,P)$ in such an interval.

For a high-frequency metric variation with covector $\xi$ and tensor amplitude $E$ satisfying $E(\ell,\cdot)=0$ and $\operatorname{tr}_g E=0$, the principal symbol of the variation of (2) is, up to a constant phase of modulus one,
$$
 4L^{(m)}\,\alpha^{AB}E_{AB}.
 \tag{6}
$$
To see this, the only term of order $j$ differentiates one Weyl factor in $K$. The background Weyl annihilates all trace adjustments in the principal variation of the Riemann tensor. Twice the latter symbol, omitting the overall sign, is
$$
 \xi_b\xi_c E_{ad}+\xi_a\xi_d E_{bc}
 -\xi_a\xi_c E_{bd}-\xi_b\xi_d E_{ac}.
$$
Pairing with $2C^{abcd}$ after dividing by two gives the factor $4$ times the screen contraction up to sign. The other $j-2$ covectors contract with $\nabla^{m} B$, giving exactly $L^{(m)}$ by affine geodesic transport. A gauge term $\xi\otimes v+v\otimes\xi$ gives zero already in the displayed Riemann symbol.

Choose a unit real trace-free screen polarization aligned with $\alpha$ at the selected phase. For each $n$ transport it back on the screen from the corresponding terminal phase. Take the representative supported on the initial spatial screen, then parallel transport this spacetime tensor forward. Its norm on the screen remains one. The longitudinal components have no effect on (6). In the terminal metric $a^{-2n}g$, using the translated unit-scale covector $b^{-n}\xi$ and the correspondingly rescaled amplitude $a^{-2n}E$, (6) is bounded away from zero on a small fixed time interval about $nP+s$. This follows from periodicity of the metric and screen transport in these units. The input polarization may depend on $n$, but its initial size is uniformly bounded.

## 4. A short wave on any fixed observation interval

Fix $n$ and $\delta$ for now. Estimates denoted by $O_n$ below can depend on the full finite interval, with no uniformity in $n$ required. Use wave map gauge relative to the reference $g$,
$$
 Z^\mu(q)=q^{ab}\big(\Gamma(q)^\mu_{ab}-\Gamma(g)^\mu_{ab}\big),
 \qquad
 \mathcal P(q)_{ab}=\operatorname{Ric}(q)_{ab}-\nabla^q_{(a}Z(q)_{b)} .
$$
Here the one-form is lowered with $q$. The principal part is $-\tfrac12 q^{cd}\partial_c\partial_d q_{ab}$. At $g$ the linearization is $-\tfrac12\Box_g$ on tensors plus a smooth curvature potential, as follows by commuting the covariant derivatives in the variation of Ricci.

We use a Gaussian beam, recalling the construction because we need both the derivative errors and the physical normalization. See [Sbierski, Theorems 2.1 and 2.44](https://arxiv.org/abs/1311.2477v2) for the scalar method and [Dolan, §3.3, Eqs. (26)–(27)](https://arxiv.org/abs/1806.08617v1) for gravitational polarization transport.

In a fixed coordinate tube about the ray write $y=x-x_\Gamma(\tau)$ and choose a phase $\phi$ quadratic in $y$ with real value and gradient on the ray, $d\phi=\xi$ there, and
$$
 \operatorname{Im}\phi\asymp_n |y|^2,\qquad
 g^{-1}(d\phi,d\phi)=O_n(|y|^3).
 \tag{7}
$$
For details, take the future root $\phi_\tau+\mathcal H(\tau,x,\phi_x)=0$ of the eikonal equation. Its real characteristic flow gives the ray and covector. The root extends locally to complex spatial covectors near this nonzero one, by the quadratic formula. Set the constant term by the action integral and the spatial linear term by the ray momentum. If the linearized Hamilton flow has real symplectic blocks $A,B_1,C_1,D_1$, take the quadratic Hessian
$$
 M=(C_1+D_1 M_0)(A+B_1 M_0)^{-1},\qquad M_0=iI .
$$
The initial complex graph has positive form $\operatorname{Im}(\bar x^\top M_0 x)$, preserved by this real symplectic flow. A vertical vector has zero form, proving invertibility at every time. The image is Lagrangian, so $M$ is symmetric with positive imaginary part. Differentiating gives
$$
 \dot M=-\mathcal H_{xx}-\mathcal H_{x\xi} M-M\mathcal H_{\xi x}
          -M\mathcal H_{\xi\xi}M,
$$
precisely cancellation of the quadratic Taylor term in the eikonal equation. This proves (7) even through real caustics.

Let $E$ be the parallel tensor from §3. Choose $c(\tau)$ on the ray by
$$
 2\ell(c)+(\Box_g\phi)c=0 ,
$$
with nonzero fixed initial normalization. Extend $c,E$ constantly in the spatial offsets in the chosen chart. With a real cutoff $\zeta$ supported inside the tube and equal to one near the ray put
$$
 u_\eta=\eta^{-3/4}\zeta c\,e^{i\phi/\eta},
 \qquad
 H_\eta=\delta\,\eta^j\operatorname{Re}(u_\eta E),
 \qquad q_a=g+H_\eta .
 \tag{8}
$$
The tube stays off the side. The amplitude power normalizes the three transverse spatial dimensions in $L^2$.

Use $[v]_k=\sup_\tau\sum_{i=0}^k\|\partial_\tau^i v\|_{H^{k-i}(D)}$. For the beam,
$$
 [H_\eta]_k=O_n(\eta^{j-k}),\quad
 \|H_\eta\|_{C^k}=O_n(\eta^{j-k-3/4})\qquad (0\le k\le j+1).
$$
For $k=j-1,j-2$,
$$
 [\mathcal P(q_a)]_k+[Z(q_a)]_k
   =O_n(\eta^{j-k-1/2}).
 \tag{9}
$$
Indeed, in the wave equation the two-phase-derivative term costs $\eta^{-2}$ times a cubic transverse zero by (7). The transport term costs $\eta^{-1}$ times a first-order zero by the two transport equations. In the gauge one-form the leading $\eta^{-1}$ term vanishes on the ray by transversality and zero trace. Each transverse zero gains $\eta^{1/2}$ in the Gaussian integral. After differentiating $k$ times the same estimates lose at most $\eta^{-k}$, since differentiating a vanishing coefficient costs only a half power per lost zero. Cutoff derivative errors are exponentially small. Nonlinear errors contain at least two perturbation factors and at most $k+2$ derivatives in total. Putting one factor in $L^2$ and the rest in $L^\infty$ bounds the quadratic terms by $O_n(\eta^{2j-k-2-3/4})$, more than sufficient. Smooth inverse-metric coefficients are uniformly controlled. At the initial time the limsup of the pair norm of $H_\eta$ is at most a fixed constant times $\delta$ independent of $n$, since the leading terms involve only the fixed initial phase gradient, normalization and a unit initial polarization.

### Physical action of the packet

Let $N$ be the future unit slice normal and $\omega=-\xi(N)>0$ on the ray. There is a constant $A_0>0$ fixed by the initial Gaussian such that
$$
 \omega(\tau)\int_D |u_\eta|^2\,dV_{\gamma(\tau)}
   \longrightarrow A_0
 \tag{10}
$$
uniformly on the fixed interval. Here $\gamma(\tau)$ is the physical spatial metric. Indeed $[\Box_g u_\eta]_0=O_n(\eta^{-1/2})$ by the scalar calculation above. The current $\eta\operatorname{Im}(\bar u_\eta\nabla u_\eta)$ has integrated absolute divergence $O_n(\eta^{1/2})$, with zero lateral flux. Its signed slice flux differs up to orientation from the left side of (10) by $o_n(1)$, by Gaussian concentration and differentiation of (8). At the initial slice the limit is positive by rescaling $y=\sqrt\eta\,z$. This proves the physical normalization without any assumption of a caustic-free path.

## 5. Putting the initial packet on the nonlinear constraint set

A first-order gauge condition on a central ray is far weaker than the vacuum constraints on a whole slice. We describe the correction on a ball with **free** data at the boundary.

### A right inverse with two controlled norms

At the background data $d_0=(\gamma,k)$ the linearized constraint map $D\Phi(d_0)$ has a single right inverse $S$ bounded $H^{l-2}\to X_l$ for $l=j-1,j$. The output of $\Phi$ consists of a scalar and a covector. To prove the assertion, first use the ansatz
$$
 (u,Y)\longmapsto
 \left(u\gamma,\ \mathcal L_Y\gamma-\tfrac23(\operatorname{div}_\gamma Y)\gamma\right)
 \tag{11}
$$
with homogeneous Dirichlet conditions on $u,Y$. In the composition with $D\Phi$ the second-order terms are
$$
 -2\Delta u,\qquad \Delta Y+\tfrac13\nabla\operatorname{div}Y
$$
up to identifying vectors and covectors. The Dirichlet system is Fredholm $H^2\cap H^1_0\to L^2$, with the usual elliptic gains at higher orders. Indeed after a sign choice its principal part is strongly elliptic, coercive with a large zeroth-order shift, and the shift and lower-order terms are compact into $L^2$ on the indicated domain. We use the classical elliptic boundary estimates for systems, as in [Agmon, Douglis and Nirenberg, Part II](https://doi.org/10.1002/cpa.3160170104).

It suffices to add finitely many smooth unrestricted data variations to (11) to make the composite onto. To see this, suppose $(w,v)$ annihilates the image of (11) and all smooth free variations in the $L^2$ pairing with background volume. By adjoint Dirichlet regularity it is classical through the required orders, with $w=v=0$ at the boundary. This trace follows also by testing the free normal derivatives of the Dirichlet potentials, since the normal principal matrix is invertible. In the interior $D\Phi^*(w,v)=0$. The $k$ variation gives
$$
 \nabla_{(i}v_{j)}=-2w k_{ij}
$$
by taking the trace and substituting it back. The $\gamma$ variation has second-order part $\nabla_i\nabla_j w-(\Delta w)\gamma_{ij}$, with the remaining terms linear in $w,v,\nabla w,\nabla v$. Taking the trace therefore expresses the entire Hessian of $w$ in these lower jets. Differentiating the symmetric-gradient equation, permuting the three indices and commuting derivatives does the same for the Hessian of $v$.

At the boundary the arbitrary trace of the scalar variation $u\gamma$ forces $\partial_\nu w=0$ by the $-2\Delta u$ term. All first-order boundary terms vanish since $w=v=0$. Tangential derivatives vanish and the symmetric-gradient equation gives the remaining normal derivatives of $v$. The full first jets are thus zero. Along any path the two Hessian equations form a linear homogeneous system for these jets, so both fields vanish everywhere. This proves the claim on the finite-dimensional cokernel, including for backgrounds with Killing fields.

Take a complement to the finite kernel of the augmented system, using the same complement at both orders. Elliptic regularity gives a bounded inverse on that complement. Composing with the augmented data ansatz gives $S$. We may replace the coefficients in (11) by sufficiently close smooth ones, retaining the finite added columns and complement. The small bounded changes in the augmented operator preserve invertibility at both levels by the Neumann series. This allows a smooth data ansatz even if $d_0$ has only the stated finite regularity.

### Size and smoothness of the correction

The induced approximate data $d_a$ satisfy
$$
 \begin{array}{c|cc}
   &l=j-1 & l=j\\ \hline
 \|d_a-d_0\|_{X_l}&O_n(\eta)&O_n(1)\\
 \|\Phi(d_a)\|_{H^{l-2}}&O_n(\eta^{3/2})&O_n(\eta^{1/2}) .
 \end{array}
 \tag{12}
$$
The first line follows from (8). For the second use the normal components of the Einstein tensor by Gauss–Codazzi. They are controlled by $\mathcal P(q_a)$ and first derivatives of the gauge one-form, hence by (9). Smooth the two initial fields to within $o_n(\eta^2)$ in $X_j$ if necessary. This preserves (12).

For completeness solve by iteration on corrections $w$ in the range of $S$,
$$
 w\longmapsto w-S\Phi(d_a+w)
 =-S\left[\Phi(d_a+w)-D\Phi(d_0)w\right].
 \tag{13}
$$
At level $j-1$ this is a contraction on a ball of radius $C_n\eta^{3/2}$ by (12) and smoothness of the constraint map there. The range of $S$ is closed since $D\Phi(d_0)S=I$. The iterates from zero stay bounded by $C'_n\eta^{1/2}$ at level $j$. Here is the estimate for that step. On a bounded $X_j$ ball about $d_0$,
$$
 \|(D\Phi(d)-D\Phi(d_0))v\|_{H^{j-2}}
 \le C_n\big(\|d-d_0\|_{X_{j-1}}\|v\|_{X_j}+
                     \|v\|_{X_{j-1}}\big).
$$
The highest derivatives are second derivatives of the metric and first derivatives of the second form, appearing linearly. If they fall on $v$, the coefficient difference is controlled by the low norm. If they fall on $d$, its high norm is bounded and the other factors use low norms. The remaining first-derivative metric terms obey the same estimate by Sobolev multiplication in three dimensions. Inserting it in (13) gives the claimed bound by induction, since the high iterate has coefficient $O_n(\eta)$. Weak compactness at the high level transfers the bound to the low-level limit.

The resulting data solve $\Phi=0$ exactly. They are smooth. In the smooth version of (11), with the finite coefficients now fixed, this is a quasilinear elliptic Dirichlet system for $u,Y$ with smooth data and coefficients depending on the unknowns and first derivatives. The principal matrices stay close to those at (11) by the low norm, with the same ellipticity and boundary condition. Starting with $H^j$ potentials, differentiation and Dirichlet regularity bootstrap through every order. In particular we used no hypothesis of an invertible global constraint problem on a compact universe or an asymptotically flat end.

## 6. Nonlinear propagation for the prescribed number of echoes

Use the lapse and shift of $q_a$ initially. The corrected spatial metric and second form prescribe the spatial velocities. Determine the other four velocities by $Z=0$. The normal symbol is invertible. In a normal frame the leading coefficients on the undetermined $00,0i$ velocity components are $-1/2,-1,-1,-1$ up to raising the output index. These choices change the approximate spacetime Cauchy pair by $O_n(\eta^{1/2})$ at level $j$ and $O_n(\eta^{3/2})$ at level $j-1$, by (9), (12) and the correction estimates. The formulas are algebraic in fields and first spatial derivatives, with uniform inverse bounds at fixed $n$.

Solve $\mathcal P(q)=0$ from this pair. The vacuum constraints and vanishing tangential derivatives of $Z$ give vanishing normal derivative of $Z$ by the normal Einstein components. The contracted Bianchi identity gives the homogeneous wave equation for $Z$ with a Ricci endomorphism term. Uniqueness gives $Z=0$ and $\operatorname{Ric}(q)=0$ on the whole slab.

We give the estimates that justify using the exact solution through the fixed time and replacing it by (8) at the top order. We use the classical local Cauchy theorem and energy estimates for quasilinear wave systems, as in [Hughes, Kato and Marsden](https://doi.org/10.1007/BF00251584). The lateral face is strict outflow, an open condition. One can extend the slice fields a short distance for local existence and use domain of dependence for the restriction. In the energy inequality on the ball the boundary carries only outgoing flux. Equivalently one uses the positive energy relative to a timelike multiplier and the nonnegative future flux on the spacelike side. The same argument applies to differentiated equations.

At level $j-1$ the exact initial perturbation is $O_n(\eta)$. On the fixed interval, finite-time stability around the regular background gives existence and a bound tending to zero at that level. This follows by the difference energy estimate against $g$ on successive short intervals, since its derivatives of one higher order are bounded. The top order of $q$ is bounded by a constant depending on $n$, since the high initial norm is bounded and the coefficients in its tame energy estimate are controlled by the low norm. More explicitly, spatially differentiating through $j-1$ in the wave equation, the commutator with $q^{-1}\partial^2$ is bounded in $L^2$ by a constant times the sum of $\|\partial q\|_\infty\|\partial^2q\|_{H^{j-2}}$ and $\|q^{-1}\|_{H^{j-1}}\|\partial^2q\|_\infty$, with the pure second time derivative eliminated by the equation. The low norm supplies both supremum bounds. These estimates require no uniform lifetime as $n$ increases.

Write $w=q-q_a$. Its wave operator with coefficients from $q$ has sources from the residual, the principal coefficient difference multiplying $\partial^2 q_a$, and differences of smooth first-derivative expressions. At level $j-1$ the forcing norm is $H^{j-2}$. The principal difference is bounded there by $C_n$ times the low pair norm of $w$, since $[q_a]_j$ is bounded. First-order differences are bounded in the same way. By (9), the initial estimates and Gronwall the low error is $O_n(\eta^{3/2})$.

At level $j$ the potential loss of a derivative now costs at most
$$
 C_n\|w\|_{H^{j-1}}\|\partial^2 q_a\|_{H^{j-1}}
   = O_n(\eta^{3/2})\,O_n(\eta^{-1})
   = O_n(\eta^{1/2}).
$$
The first-order differences cost a constant times the high pair error. Commutators for the principal operator of $w$ have the same bound by the preceding energy estimates. This gives top pair error $O_n(\eta^{1/2})$. Substitution in the equations gives all mixed derivatives through total order $j$ with this error. Indeed for two or more time derivatives solve for $\partial_\tau^2 w$ and induct on their number, differentiating the sources through total order at most $j-2$. Then $\partial^2 q_a$ needs at most its already bounded total order $j$ for this product. We obtain
$$
 [q-g-H_\eta]_j=O_n(\eta^{1/2}).
 \tag{14}
$$
Sobolev embedding gives the middle assertion of (4), and the initial estimates give its first assertion.

## 7. Size of the measured signal

On a fixed terminal coordinate neighborhood (14) allows us to compute the reading to $o_n(1)$ in $L^2$ using $g+H_\eta$. In fact (2) is smooth in the metric jets and linear in derivatives of order $j$. Terms of lower order and quadratic errors in the variation vanish in $L^2$ after subtracting the background and the principal linear response. This follows by the derivative bounds after (8) and (14), placing the highest derivative in $L^2$. For $H_\eta$, even the derivatives of order $j-1$ tend to zero uniformly. For the error in (14) derivatives through $j-2$ tend to zero uniformly, and products involving a derivative of order $j-1$ have all remaining derivatives of lower order. The latter fact follows directly from $\nabla^{j-2}K$ and the order $j-4$ of the other factor.

Consider the metric in units $a^{-2n}g$ near $\tau=nP+s$. It is an exact translate of the background about phase $s$. The following three factors determine the squared signal.

1. The packet amplitude in the rescaled spatial volume, by (10), has limiting squared integral $a^{-3n} A_0/\omega(\tau)$. The frequency is $(b/a)^n$ times the frequency at the translated phase, since the physical normal scales by $a^{-n}$. This yields a factor $a^{-2n} b^{-n}$.
2. The order-$j$ symbol contributes $b^{jn}$ in amplitude. Indeed each phase derivative supplies $\eta^{-1}b^n$ times the translated covector, and the $\eta^{-j}$ cancels the factor in (8). The rescaled tensor polarization has unit screen norm. The remaining coefficient is bounded below on a fixed time interval by the choice in §3.
3. Taking the real part in (8) divides the limiting squared integral by two. The cross term oscillates at twice the phase with nonzero spatial gradient near the ray. In the coordinates $y=\sqrt\eta\,z$ its linear frequency tends to infinity, while the remaining quadratic phase and Gaussian are fixed at each slice time. Dominated convergence after spatial integration applies on the fixed interval.

More explicitly, at fixed $n$ all coefficients multiplying the Gaussian in the principal term can be evaluated at $y=0$ up to $o_n(1)$ in $L^2$. Derivatives hitting the amplitude or a phase Hessian instead of giving $j$ copies of $d\phi$ likewise give $o_n(1)$. The translated lapse in the spacetime integral is bounded above and below. The rescaled lab contains a fixed small tube about the chosen interval of the ray. For the perturbed lab this follows from $C^2$ convergence for fixed $n$ and continuous dependence of the geodesic, parallel transport and normal chart, including the chart differential.

The leading scalar variation is bounded in $L^2$ and concentrates on a curve of zero spacetime volume. Thus its cross integral with the smooth reference reading tends to zero, also over the perturbed lab. The reference integral over that lab tends to its unperturbed value by convergence of the domains and density. Integrating the three factors on the interior tube proves
$$
 \liminf_{\eta\downarrow0}
  \left(\mathcal E_n(q_\eta)^2-\mathcal E_n(g)^2\right)
 \ge c^2\delta^2 a^{-2n} b^{(2j-1)n}.
$$
All constants in this last lower bound come from the fixed phase, the initial normalization and fixed translated interval. The smallness of $\eta$ needed for the preceding approximations may depend arbitrarily on $n$. This proves (4).

**Linear response.** Use the linearization of the induced initial data from (8) with $\delta=1$ and apply $I-SD\Phi(d_0)$ to put them in the tangent space. The linear constraint error is $O_n(\eta^{1/2})$ in $H^{j-2}$ by the linear version of (9), so the correction vanishes at level $j$. The resulting pairs are bounded there with limsup bounded independently of $n$ and tend weakly to zero for fixed $n$, since they tend strongly to zero one level lower. These really are tangent directions to vacuum data by the right inverse and the implicit function theorem.

Use background initial lapse and shift for the linearized wave map problem. The initial polarization was chosen spatial, so its leading lapse and shift variations vanish. Any subleading adjustment from spatial variations of the frame is $o_n(1)$ at top pair level by concentration. Completing the gauge velocities as in §6 and propagating the resulting linearized equations therefore recovers the same leading packet by the finite-time energy estimate. The differential of the normal chart acts only on the reference reading in the linear response, and its contribution tends to zero by lower-order convergence. The same signal lower bound now holds for the linearized scalar alone in the fixed chart.

This response is bounded for each $n$ by the wave estimates, (2) and the ordinary differential equations of the chart. Regular tangent vectors are dense by projecting regular pairs with the constraint right inverse. The response agrees on them with variation along constrained families, by smooth finite-time differentiation with extra derivatives available. A compact operator sends the weakly null sequence just constructed to a strongly null one. Dividing by the initial upper norm gives the claimed distance lower bound.

## 8. Examples and interpretation

### An unconditional vacuum family

Take the classical Lifshitz–Khalatnikov parameterization, with the axes permuted. See [Luminet, Eq. (2.68) and Fig. 3](https://arxiv.org/abs/2609.25112). We use the integer subfamily $u\ge2$ and set
$$
 Q=u^2+u+1,\qquad
 (p_1,p_2,p_3)=Q^{-1}(u(u+1),u+1,-u).
$$
Use the Kasner metric, oriented toward $t=0$,
$$
 g=-dt^2+\sum_i t^{2p_i}dx_i^2.
$$
The identities $\sum p_i=\sum p_i^2=1$ give vacuum by direct substitution. In $\tau=-\log t$ and $X_i=t^{p_i-1}x_i$,
$$
 G=-d\tau^2+\sum_i(dX_i-(1-p_i)X_i\,d\tau)^2 .
$$
This is stationary, hence any $P>0$ works. On a sphere of radius $R>Q$ the outward radial speed of any causal trajectory per unit $\tau$ is at least $R/Q-1>0$. On the axis $X_1=-Q,\ X_2=X_3=0$ the future null tangent with constant comoving spatial covector $(1,0,0)$ is
$$
 \ell=t^{-p_1}(-\partial_t+t^{-p_1}\partial_{x_1}).
$$
The rescaled-coordinate spatial covector decays as $t^{1-p_1}$, giving $\kappa=1/Q$. In the transverse orthonormal frame the two tidal eigenvalues are
$$
 p_A(1+p_1-p_A)\,t^{-2(1+p_1)},\qquad A=2,3,
$$
up to curvature sign convention. They are opposite with nonzero coefficient magnitude $u(u+1)(2u+1)/Q^2$. Thus $j_c=Q+1/2$ in (4), arbitrarily large in this family. The axis need not be a repeller here, since the tide is known directly.

For example, for exponents $(6,3,-2)/7$ and $P=\log2$, the beam amplitude gain in the limiting measurement over 14 echoes is $8$ at order six and $2$ at order seven. The factor at order eight is $1/2$ for this beam. Other instabilities at high order are not ruled out by that last number.

### Closed initial slices and the translation obstruction

**Corollary.** For the Kasner exponents above, take a fixed rectangular comoving three-torus with every period larger than $2R$. The data in (4) can be taken on this whole torus, with the **global** initial $X_j$ norm in place of the ball norm. The observation and the middle estimate in (4) remain in the local cylinder. The developments exist on the full compact slices for the prescribed finite span. The compact-operator lower bound also holds on the invariant tangent space described below.

A closed slice requires care. The torus has translation Killing fields. Linearized constraint solutions need not in general be tangent to nonlinear vacuum data in the presence of symmetries. See [Moncrief I](https://doi.org/10.1063/1.522572), [II](https://doi.org/10.1063/1.522814) and the discussion following Theorem 1.8 of [Petersen](https://arxiv.org/abs/2609.20809v1).

**Proof.** For $0<t\le1$ the $X$-ball embeds by $x_i=t^{1-p_i}X_i$. The coordinates $X$ are only used locally. Let $\iota$ be spatial inversion $x\mapsto-x$ on the torus. Use $\iota$-invariant data and keep the torus itself as the spatial manifold. In the approximate spacetime metric, add to (8) the pullback of the perturbation by $\iota$. Choose the cutoff so the two tubes about $X_1=\pm Q$ have disjoint closures and lie inside the cylinder. Extend the perturbations by zero. This gives (9) and (12) on each fixed global slab, with the initial upper bound at most twice the previous one.

The constraint output in this subspace has even scalar and odd covector components in the flat coordinates at launch. The system (11) on the closed manifold is elliptic Fredholm. It commutes with inversion, so has the same property on the invariant subspaces, by averaging a parametrix or restricting an invariant kernel complement. An invariant cokernel element $(w,v)$ that also annihilates all invariant smooth data variations annihilates all smooth data variations, by averaging each test with its pullback. It satisfies the full adjoint equation. In the global coordinates at $t=1$ we have constant $\gamma=I$ and $k=\pm\operatorname{diag}(p_i)$, of rank three. At Fourier frequency $m$ the symmetric-gradient equation in §5 reads
$$
 \tfrac{i}{2}(m\otimes\widehat v+\widehat v\otimes m)
       =-2\widehat w\,k .
$$
The left side has rank at most two, even over the complex numbers, so $\widehat w=0$ for every $m$. For $m\ne0$ the symmetric product now forces $\widehat v=0$, as follows by inspecting a nonzero component of $m$ and its row. The constant vector is excluded by odd parity. This proves surjectivity after adding finitely many smooth invariant columns, and §5 gives the same two-level nonlinear correction on the invariant subspace.

For fixed $n$ the time interval $[e^{-(n+1)P},1]$ stays away from zero. The estimates of §6 hold on the torus with no side flux, using the comoving chart and its translates. Pullback on the embedded cylinder costs constants depending on $n$, allowed in every error tending to zero. Choose the original marking and shrink the lab radius once to miss the reflected reference tube. The exact correction may be global. Its error still tends to zero at top order for fixed $n$, so the lower bound of §7 is unchanged. The same projection and weak convergence argument works on the invariant linear tangent space with the global initial norm. This proves the corollary. No continuation of a perturbed development all the way to $t=0$ is used.

### Application to the proposed attracting interior

The local hypotheses used here are exactly the temporal periodic cylinder and outflow geometry of §3.1 of *Vacuum gravitational collapse V*, plus the marked projective repeller of §3.2, Ricci flatness and sufficient differentiability. The stated $C^{\lfloor1.2J\rfloor}$ bound of Theorem 3.1 is ample for $j\le J$ at sufficiently large $J$. The perturbed solutions in the present work are constructed independently of that paper's feedback coordinates. The source's claimed rate identity $\nu=4/(2-\kappa_*)$ would give
$$
 j_c=\frac12+\frac1{\kappa_*}=\frac{\nu-1}{\nu-2}.
$$
Conditional on those model claims, the instability of the physical scalar at integer orders $6\le j<j_c$ therefore occurs at the very exponent identified for unrestricted reduced evolution. The source's high-order attraction theorem assumes closeness in its high-order data norm. The smooth packets used here need not be small at that order. For this conditional application the free boundary of the data ball matters. An extension to any prescribed global end would need a separate argument.

### Earlier work and the distinction in limits

[Sbierski, Theorem 2.44](https://arxiv.org/abs/1311.2477v2) relates the energy of a scalar wave to that of a chosen null geodesic over arbitrarily long fixed times. For a gravitational blueshift instability in a different setting, [Sbierski](https://arxiv.org/abs/2201.12295v2) analyzes linearized perturbations at the Kerr Cauchy horizon. [Dolan, §3.3](https://arxiv.org/abs/1806.08617v1) gives the gravitational transport law. [Touati, Theorem 2.1](https://arxiv.org/abs/2206.13062v2) and [Theorem 2.2 of the evolution paper](https://arxiv.org/abs/2206.12318v4) construct much larger oscillatory data and exact vacuum waves with nontrivial backreaction. Here all low-order fields stay close to a vacuum background. This permits an elementary two-norm correction and a direct comparison with the leading packet.

Instability of Kasner metrics is a longstanding subject. [Gümrükçüoğlu, Kofman and Peloso](https://arxiv.org/abs/0807.1335v1) discuss amplification of long gravitational waves. [Li, §1](https://arxiv.org/abs/2401.08437v1) studies singular scattering for scalar waves and the linearized Einstein–scalar system in specified Kasner regimes. [Petersen, Theorem 1.8](https://arxiv.org/abs/2609.20809v1) characterizes nondecaying modes for a fixed smooth linearized vacuum solution near a Kasner observer. Our control problem varies the initial data with the observation scale, uses exact nonlinear vacuum solutions and detects growth of a scalar in the high-frequency limit even while low derivatives converge. In particular, subtracting a fixed finite-rank linear response cannot eliminate it.

## 9. Reproduction

Run `uv run check.py`. The script computes the Kasner curvature from the frame connection, tests the principal response directly with two polarizations and four independent gauge directions, and follows the affine derivatives of (5). It also checks the packet gain by a different calculation. In comoving coordinates the null Hamiltonian is $\sqrt{\sum_i k_i^2 t^{-2p_i}}$. At unit axial momentum its spatial-momentum Hessian integrated from $t$ to one is
$$
 D_t=\operatorname{diag}\left(0,\int_t^1 s^{p_1-2p_2}\,ds,
                                    \int_t^1 s^{p_1-2p_3}\,ds\right).
$$
For initial Hessian $M_0=W+iI$, the endpoint Hessian is $M_0(I+D_t M_0)^{-1}$. The scalar transport equation gives squared amplitude relative to launch $1/(t^{1-p_1}|\det(I+D_t M_0)|)$. This follows by differentiating the log determinant and using the comoving volume factor $t$ in $\Box_g$. The squared Gaussian integrates with factor $\det(\operatorname{Im}M)^{-1/2}$. The script combines these with the rescaled spatial volume $t^{-2}d^3x$ and the scalar symbol. All 36 choices of Kasner parameter, terminal time and wavefront Hessian give the predicted squared gains at the four tested orders, in exact arithmetic.

Run `python3 challenge.py` for independent Fourier and constraint checks on the torus. From the repository root run `lean formal/Kasner.lean` with Lean 4.37.1 to verify six algebraic lemmas, including the Kasner identities, screen contraction, gauge cancellation and conversion between threshold formulas. Neither computation proves the nonlinear estimates or verifies existence of the proposed attracting models.
