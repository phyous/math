## Abstract

Consider a three-dimensional fluid singularity that repeats up to rotation on shrinking scales. What happens when the fluid conducts electricity? At equal magnetic diffusivity and viscosity the fluid vorticity gives an exact growing magnetic mode. At sufficiently large magnetic diffusivity all rescaled magnetic modes decay. We prove that the boundary between these behaviors has a consequence for the **fully coupled** viscous, resistive, incompressible equations.

Given any nonzero returning Navier–Stokes profile in $L^4(\mathbb R^3)$, for every $0<\varepsilon<1/4$ there is an open interval of diffusivities on which smooth compactly supported data give simultaneous blowup. The velocity grows as $(T-t)^{-1/2}$. The magnetic field grows at least as fast as $(T-t)^{-(1-\varepsilon)/2}$ in a shrinking core even while its ratio to the peak speed goes to zero. For a fluid profile of transverse rank four this holds on an open set of data. Near equal diffusivities, in contrast, even staying close at late scales to that family of fluid profiles is exceptional in the coupled data space.

These are transfer theorems. We prove them from the stated profile hypotheses. We do not verify the recently announced constructions of the fluid profiles. Nothing here gives a magnetically dominated singularity or rules out other types of blowup.

## 1. Which stability question?

A fluid blowup at zero magnetic field is automatically a solution of the magnetohydrodynamic equations. That observation gives no example with magnetic feedback. Moreover the Lorentz force has exactly the same scaling as the inertial term. One cannot justify ignoring it on shrinking scales by simply taking a weak field initially.

[OpenAI, Robust blowup in unforced 3D Navier–Stokes V, Theorem 1.5 and §7](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf), hereafter Paper V, reports returning profiles with open hydrodynamic basins. [Alpöge and Buckmaster, Theorem 7.1 and Eqs. (1.2)–(1.4)](https://github.com/tristanbuckmaster/navier-stokes/blob/04d6f97e4a3092e2ab0f210a319eb97b551068ee/paper/finite-time-blow-up-navier-stokes.pdf) give a separate route to a returning profile from a computational certificate. We ask whether such a collapse survives magnetic perturbations and whether the field itself can become singular.

[Kadlec, §3.1](https://doi.org/10.5281/zenodo.25853874) identifies the scaling issue and gives a sufficient decay condition at low magnetic Prandtl number for the **linearized** induction equation in the homogeneous gradient norm. That source explicitly leaves nonlinear feedback outside the estimate. The relation of vorticity and magnetic induction is classical, also discussed in [OpenAI, Paper I, p. 10](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-I-Vorticity-preparation-by-potential-flows-December-28-2026/paper.pdf). We use it to pin down a growing multiplier and then vary the diffusivity. The nonlinear proof adapts the return and tracking method of Paper V, §7. The magnetic transition, simultaneous growth, quantitative estimates and exclusion of a full neighborhood even for drifting phase and orientation are the questions addressed here.

### Equations and hypothesis

Use Alfvén units, fluid viscosity one and magnetic diffusivity $\eta>0$. The magnetic Prandtl number is $1/\eta$. In the whole space, without external forces, use
$$
 \begin{aligned}
 u_t+u\cdot\nabla u+\nabla p&=\Delta u+B\cdot\nabla B,\\
 B_t+u\cdot\nabla B&=\eta\Delta B+B\cdot\nabla u,\\
 \nabla\cdot u&=\nabla\cdot B=0 .
 \end{aligned}
 \tag{1}
$$
Pressure includes the magnetic pressure. Write $X=L^4_\sigma(\mathbb R^3)$ and $H=H^3_\sigma(\mathbb R^3)$ for solenoidal real fields. Launch data are in $H\times H$ unless indicated otherwise.

Assume a nonzero ancient mild solution $v$ of the fluid equation alone, continuous into $X$ for $t<0$, such that
$$
 \ell=e^{-s},\qquad W(s,y)=\ell\,v(-\ell^2/2,\ell y),\qquad
 W(s+D)=R W(s)
 \tag{2}
$$
for $D>0$ and $R\in SO(3)$. Here $Q f$ means $Q f(Q^{-1}y)$. Use the same action on the magnetic field, since its independent sign reversal is a symmetry of (1). We allow all orientations in $O(3)$ in the family of states $\mathcal P=\{Q W(a)\}$. A return with an improper rotation can be doubled. Write $Y=W(0)$. A launch **tracks** the fluid profile if there are $T>0$, $z\in\mathbb R^3$, $Q,a$ and $\gamma>0$ such that the solution exists for $0\le t<T$ and
$$
 (U_s,C_s)(y)=\ell (u,B)(T-\ell^2/2,z+\ell y),\qquad
 \|(U_s,C_s)-(QW(s+a),0)\|_{X^2}=O(e^{-\gamma s}) .
 \tag{3}
$$
Use the sum norm on $X^2$. We later allow a weaker condition in which the orientation and phase can be chosen afresh at each $s$.

The scale evolution through time $h$ from any regular state is denoted by $F_h$. It evolves (1) physically through $(1-e^{-2h})/2$, then applies $f(y)\mapsto e^{-h} f(e^{-h}y)$ to each field. The closed return $G=R^{-1} F_D$ fixes $(Y,0)$. Its derivative there is block diagonal,
$$
 DG(Y,0)=M_{\rm f}\oplus M_\eta .
 \tag{4}
$$
The magnetic block is passive induction in the prescribed returning flow. Let $r_\eta$ be its spectral radius on $X$ and $m_\eta$ the total algebraic multiplicity of its eigenvalues of modulus at least one, on complexification. These definitions are for one fixed return. Section 2 gives finiteness and invariance facts.

Let $b$ be the dimension of the space of tangents generated by rotations and clock translations of $Y$. We use the **rank-four hypothesis** only where specified. It means that the corresponding count for $M_{\rm f}$ equals $4+b$. The unavoidable additional four directions describe location and singular time. This is the minimal transverse rank in Paper V.

### Results

**Theorem 1 (transition).** For any profile (2),
$$
 r_1\ge e^D,\qquad
 r_\eta<1\quad\text{if}\quad
 \eta^7>0.000732\,A,\qquad
 A=\frac1D\int_0^D\|W(s)\|_4^8\,ds .
 \tag{5}
$$
In particular
$$
 \eta_*=\inf\{\eta>1:r_\eta<1\}
$$
lies strictly between one and infinity. At $\eta_*$, $r_\eta=1$. In a punctured neighborhood of this value the radius is strictly above one to the left and strictly below one to the right. This need not be the only transition. The same calculation gives $A^{1/8}>4.42179$ in the normalization (2).

**Theorem 2 (coupled blowup).**

1. For every $\eta>0$ there are smooth compactly supported launches tracking (2) with nonzero projected Lorentz force at launch. The initial magnetic field can be arbitrarily small. The event $T,z$ and target path in (3) can be prescribed.
2. For every $0<\varepsilon<1/4$ there is a $\delta>0$ such that for **each** $\eta\in(\eta_*,\eta_*+\delta)$ some such launches also satisfy, at all sufficiently late times,
$$
 \begin{aligned}
 \|u(t)\|_\infty&\asymp \ell^{-1},\\
 c\,\ell^{-1+\varepsilon}
 &\le \|B(t)\|_{L^\infty(|x-z|<K\ell)}
 \le \|B(t)\|_\infty=o(\ell^{-1}),\\
 \|\nabla B(t)\|_2&\ge c\,\ell^{-1/2+\varepsilon},
 \qquad \ell=\sqrt{2(T-t)}.
 \end{aligned}
 \tag{6}
$$
3. Under the rank-four hypothesis, tracking is open in $H\times H$ whenever $r_\eta<1$. For each diffusivity in part 2 there is a nonempty open set of launches satisfying (6), with event and target allowed to vary. For **every** $\eta>0$, if a hydrodynamic launch tracks the profile, there is a local smooth submanifold through zero of magnetic seeds in $H$, of codimension $m_\eta$, giving tracking at that **fixed initial velocity**. This submanifold is a sufficient family. It need not describe trajectories that depart and return later.

**Theorem 3 (instability).** If $r_\eta>1$, then for some $\rho>0$ the launches for which there are $T,z$ with
$$
 \operatorname{dist}_{X^2}\big((U_s,C_s),\mathcal P\times\{0\}\big)\le\rho
 \quad\text{for all sufficiently large }s
 \tag{7}
$$
are contained in a meager Borel set of measure zero for every nondegenerate Gaussian law on $H\times H$. Here nondegenerate means every nonzero continuous real linear functional has positive variance. No rank assumption is needed. Under the rank-four hypothesis, even at $r_\eta=1$ this smallness conclusion holds for **exponential tracking** (3).

For a passive comparison let a fixed fluid solution from $H$ track (2) with zero magnetic field. Remove magnetic feedback and evolve the induction equation along that solution. For each $0<\varepsilon<1/4$ and $\eta$ sufficiently near one, outside a proper closed finite-codimensional linear subspace of magnetic seeds,
$$
 \int_{|x-z|<K\ell}|B(t,x)|^2\,dx\ \ge\ c\,\ell^{-1+2\varepsilon}
 \tag{8}
$$
at all sufficiently late times, with positive constants. This growth cannot persist with feedback, since (1) dissipates total energy.

### Reading the implications

Theorem 2 does not require a verification of a particular profile to prove the transfer. Applying it to produce actual singular solutions requires existence. In the normalization of Alpöge and Buckmaster, put $T=1$ in their (1.4) and shift the singular time to zero. Their profile becomes $\sqrt2\,W_{\rm AB}(2s+\log 2,\sqrt2\,y)$ here. Their decay (1.3) ensures $L^4$ membership and their period gives (2), using the usual mild equation obtained by projecting the smooth decaying solution. Thus their Theorem 7.1 **with a valid certificate** would suffice for parts 1–2. We make no rank claim about their profile. Theorem 1.5 of Paper V, if valid, supplies the stronger rank hypothesis for its own profiles. We have not checked either construction. No assertion about the torus follows from this proof.

## 2. Evolution and return coordinates

We record the analytic facts used below, extending the arguments of Paper V, Lemmas 7.1, 7.3 and 7.4. In product spaces we often identify a fluid profile with $(Y,0)$. All estimates at fixed positive diffusivities are local in those coefficients.

### Regular segments and density of derivatives

Apply the solenoidal projection to (1). Each nonlinear term is a projected divergence of a bilinear product. For regular time $t>0$ the heat estimate from $L^2$ to $L^4$ with one derivative is $C t^{-7/8}$ in three dimensions. Thus the bilinear mild map has norm $O(t^{1/8})$ on continuous $X^2$ paths over $[0,t]$. Contraction, iteration and differentiation give local existence, uniqueness and analytic dependence on the launch over every regular segment. This also works for complex perturbations of either diffusivity in a neighborhood of its positive value. Gaussian kernel estimates are uniform in closed subsectors of the right half-plane. Complexifying the time multiplier in the integral equation gives positive-time analyticity. Adding a common constant drift $a\cdot\nabla$ costs $O(|a|\sqrt t)$ on a short segment and for real $a$ translates the solution by $ta$ up to sign. Analyticity in $a$ therefore gives positive-time smoothing into every $W^{k,4}$, including for launch derivatives. These arguments use only boundedness of the Leray projection on $L^p$, $1<p<\infty$, and the analytic contraction principle.

For the launch space $H\times H$, the same argument uses the $H^3$ algebra bound and an integrable one-derivative heat estimate. The two lifespans agree. Indeed persistence across a putative earlier strong endpoint follows from bounded $L^\infty$ by smoothing of the mild path and the product estimate
$$
 \|fg\|_{H^3}\le C(\|f\|_\infty\|g\|_{H^3}+\|g\|_\infty\|f\|_{H^3})
$$
on successive short intervals. Such launches have finite energy, with the identity
$$
 \tfrac12\frac{d}{dt}\int (|u|^2+|B|^2)=-\int(|\nabla u|^2+\eta|\nabla B|^2)
$$
by the solenoidal cancellations.

At each positive regular time the derivative of physical evolution from $H\times H$ to $X^2$ has dense range. Here are details because density will be needed even along solutions with nonzero feedback. Represent an annihilating functional by a solenoidal pair in $L^{4/3}$ and run the linearized adjoint in elapsed backward time $\tau$. Write
$$
 V'=-\mathcal L V+g,\qquad
 \mathcal L=\operatorname{diag}(-\Delta,-\eta\Delta),\qquad
 \|g\|_2\le C\|\mathcal L^{1/2}V\|_2 .
$$
The last inequality follows by pairing each projected bilinear divergence against the dual field. Only its gradient is differentiated, with bounded forward coefficients. Rewriting the perturbation as projected divergences and zeroth order terms uses also the bounded first derivatives of the forward fields. Thus the adjoint has a continuous $L^{4/3}$ mild solution by the one-derivative bound. It is in $L^2$ for positive $\tau$ by the $L^{4/3}$ to $L^2$ bounds $C\tau^{-3/8}$ and $C\tau^{-7/8}$ for the heat kernels and their gradients. It is smooth in the open time interval by parabolic smoothing and continuous in $L^2$ up to the final backward time. Duality gives zero there. The pairing identity follows by differentiating on interior segments and taking limits using $L^{4/3},L^4$ continuity.

Where $V\ne0$ let $N=(\mathcal LV,V)/\|V\|_2^2$. Then
$$
 N'=\frac{-2\|(\mathcal L-N)V\|_2^2+2((\mathcal L-N)V,g)}
 {\|V\|_2^2}\le C^2 N,\qquad
 (\log\|V\|_2)'\ge-N-C\sqrt N .
$$
This precludes any first zero after a positive time of nonvanishing, proving density. Along a zero-field launch this gives density separately in the two blocks by (4) and its physical analogue.

### Spectrum

The derivative over $D$ in either block differs by a compact operator from the heat step followed by dilation and rotation. In the Duhamel integral the first and last time intervals of length $h$ have norms tending to zero with $h$, by the integrable $t^{-7/8}$ estimate. On the middle part, products of the fixed path with solutions of the variational equation from the unit $L^4$ ball range in a relatively compact set of $L^2$. Use local smoothing and Rellich compactness on bounded sets and uniform $L^4$ tails of the fixed continuous path for the remainder. Applying the remaining positive-time heat derivatives and taking integrals preserves relative compactness, by norm continuity on this interval and compactness of closed convex hulls of compact sets. The heat part on $X$ has norm at most $e^{-D/4}$. The spectrum outside this disk consists of isolated eigenvalues of finite multiplicity, with possible accumulation only at the disk, by the analytic Fredholm theorem. Spectral subspaces defined by conjugation-invariant contours are taken over the reals.

Changing orientation conjugates the blocks. Changing the starting clock by $0\le h\le D$ interchanges the factors
$$
 DF_h(Y),\qquad R^{-1}DF_{D-h}(F_h Y)
$$
in the closed step, where the derivative in the second factor is taken before undoing the rotation. Indeed equivariance identifies the reversed product with the closed step at the shifted state. Thus nonzero isolated spectral data agree, and the intervening forward map is an isomorphism on the corresponding finite-dimensional spaces. This applies to both blocks. Multiple periods simply take powers with the matching rotation undone.

The compact set $\mathcal P$ is equicontinuous under the entire scale evolution. To see this, two representations of the same state have the same full path by forward uniqueness and time analyticity in physical variables. Parameterize by the compact space $O(3)\times[0,D]$. At any time $kD+h$ with $0\le h<D$ the path from $QW(a)$ is $Q R^k W(a+h)$. These values are uniformly continuous in $(Q,a)$ uniformly over $k,h$ by compactness of the rotation group. Consequently the map into bounded entire paths is continuous and descends continuously to $\mathcal P$.

### The geometric directions

We detail a smoothness issue. An arbitrary $L^4$ field need not depend differentiably on rotations or dilation. Near $Y$ the sequences
$$
 Y_j(Q,a)=R^{-j} Q R^j W(a),\qquad j\in\mathbb Z ,
 \tag{9}
$$
are smooth into bounded sequences, near $(I,0)$. To prove this write $M=DG(Y,0)$ and split the state space into $S\oplus Z$ by modulus below one and at least one. Powers on $S$ decay exponentially. Powers of the inverse on $Z$ grow at most polynomially. With $x_j=Y_j(Q,a)-Y$ and $\mathcal N(x)=G(Y+x)-Y-Mx$ we have
$$
 x_{j+1}=Mx_j+\mathcal N(x_j).
$$
Use a bounded linear map $J:X^2\to Z$ built from finitely many pairings with smooth compactly supported tests and equal to the identity on $Z$. Such tests separate that finite-dimensional space. The sequence $Jx_j$ is smooth in $(Q,a)$ in supremum norm. Move rotations and dilation onto the tests and use physical time smoothness of $v$. The bounds are uniform in $j$ since all rotations lie in a compact group. If $s_j=P_S x_j$, then
$$
 x_j=Jx_j+(I-J)s_j,\qquad
 s_j=\sum_{i<j}M_S^{j-1-i}P_S\mathcal N(x_i).
$$
The second equality uses boundedness back to $-\infty$. After substitution its right side has zero derivative in $s$ at the reference sequence. The implicit function theorem on bounded sequences proves the assertion.

In particular the tangent fields generated by clock shifts and rotations have bounded forward and backward iterates, so lie in the unit-modulus subspace. Their span has constant rank $b$ along $\mathcal P$. Rotating conjugates the construction, and advancing through a fraction of the period maps the tangent span onto the next by equivariance, invertibly by the factor interchange above. The constant rank theorem in the finite parameter space gives local descriptions by $b$ parameters, including the full sequences (9) since their values are determined by the zeroth state. To make this last point explicit, choose $b$ scalar tests with independent differentials. In local coordinates using these tests, derivatives of the state along the remaining parameter directions vanish by constant rank. Thus the state and all its iterates factor through these $b$ parameters. Finitely many local parameter patches suffice by compactness, recentering the description at the corresponding poses.

The three fields $\partial_iY$ and the physical velocity time derivative $\mathcal A(Y)=\Delta Y-\mathbb P(Y\cdot\nabla Y)$, with $\mathbb P$ the solenoidal projection, span four expanding directions. Translation and physical time shifts scale by $e^D$ and $e^{2D}$ respectively under the closed derivative, with a rotation of the translation coordinates. The translation map is injective since a nonzero $L^4$ field cannot be invariant along a line. The time derivative is nonzero since a stationary physical solution would have constant $L^4$ norm while repeated return requires growth by $e^{D/4}$ per step in physical variables. The distinct growth rates give independence. These arguments justify the minimal count $4+b$ and identify the directions used below.

## 3. Locating the change of stability

### A mode at equal diffusivities

At $\eta=1$ the physical vorticity $\omega=\nabla\times v$ solves the induction equation along $v$. Its magnetic normalization in (3) is $e^s\nabla\times W(s)$. The curl belongs to $X$ by smoothing and is nonzero by the divergence condition and the absence of nonzero harmonic fields in $X$. Proper rotation commutes with curl, so
$$
 M_1(\nabla\times Y)=e^D\nabla\times Y .
 \tag{10}
$$
This additional expanding direction lies entirely in the magnetic block, regardless of its eigenvalue coinciding with a translation multiplier.

### An energy bound with explicit coefficients

We derive a sufficient condition involving only the period mean of the eighth power of the fluid norm. For a real passive seed write $b(t)$ for its physical field along $v$ and $C(s)$ for the rescaled one. For $p=2$ or $p=3.47$ we show
$$
 \frac{d}{ds}\log\|C(s)\|_p^p
 \le -(p-3)+c_p\eta^{-7}\|W(s)\|_4^8 ,
 \qquad
 c_p=\frac{p\,7^7}{8^8}
 \left(\frac{p}{2}\right)^6 G^8
 \frac{(a x_*+r)^4}{(p-1+x_*)^7}.
 \tag{11}
$$
The integrated form applies to $L^p$ inputs on regular segments by approximation. We derive the constants below. There are two ways to use incompressibility before taking absolute values.

Work in physical space with $n=b/|b|$ where defined and $D_b=\nabla b$ with columns $\partial_i b$. Put $d=p-1$,
$$
 X_p=\int |b|^p,\quad
 J=\int |b|^{p-2}|D_b^T n|^2,\quad
 K=\int |b|^{p-2}|(I-nn^T)D_b|^2,\qquad
 H_p=d J+K .
$$
Use zero integrands on the zero set, where gradients vanish a.e. Multiplication by $|b|^{p-2}b$ gives
$$
 X_p'/p=-\eta H_p+ I_p,\qquad
 I_p=\int |b|^{p-2} b\cdot (b\cdot\nabla)v .
$$
At each point take a frame with first axis $n$ and write
$$
 D_b=\begin{pmatrix}\sigma&z^T\\w&B\end{pmatrix},\qquad
 \operatorname{tr}B=-\sigma.
$$
After integration by parts the vector multiplying $-v$ is $|b|^{p-1}(d\sigma,w)$. Since $v$ is solenoidal, we may subtract $\beta\nabla|b|^p/p=\beta |b|^{p-1}(\sigma,z)$. This gives the vector $|b|^{p-1}U$ with $U=((d-\beta)\sigma,w-\beta z)$.

Next the divergence of $|b|^{p-2}(b\cdot\nabla)b$ integrates to zero. Since $\operatorname{div} b=0$, expansion in fixed Cartesian coordinates gives
$$
 0=\int |b|^{p-2}\left[\operatorname{tr}(D_b^2)
 +(p-2)(D_b^T n)\cdot(D_b n)\right]
 =\int |b|^{p-2}\left[d\sigma^2+p\, w\cdot z+\operatorname{tr}(B^2)\right].
$$
The computation is valid first for smooth fields in $W^{2,p}$ by cutoff, as the vector field being differentiated is integrable. The derivatives can be taken on $|b|^{p-2}b$ directly. The identity extends to solenoidal $W^{1,p}$ by approximation and Hölder.

Use the following exact choices.
$$
\begin{array}{c|rrr}
p&\beta&\lambda&\epsilon\\ \hline
2&0.15767185&0.02486&0.10370\\
3.47&0.92541494&0.07645&0.68933
\end{array}
\qquad
 a=1+\epsilon,\quad r=\beta^2+\frac{(\beta-p\lambda/2)^2}{\epsilon}.
$$
In $\int |b|^{p-2}|U|^2$ add $\lambda$ times the zero integral. For each transverse pair apply
$$
 |w-\beta z|^2+p\lambda w\cdot z\le a|w|^2+r|z|^2.
$$
Write $|B|$ for the Frobenius norm, so $\operatorname{tr}(B^2)\le |B|^2$ and $|B|^2\ge\sigma^2/2$. Since $0<\lambda<a$, this bounds the modified integrand divided by $|b|^{p-2}$ by
$$
 a(|w|^2+|B|^2)+r(\sigma^2+|z|^2)
 +\left[(d-\beta)^2+\lambda d-(a-\lambda)/2-r\right]\sigma^2 .
$$
The square bracket lies strictly between $-2\cdot10^{-8}$ and $-10^{-8}$ in both rows by rational substitution. Thus $\int |b|^{p-2}|U|^2\le aK+rJ$.

For the scalar factor we use
$$
 \|f\|_4\le G\|f\|_2^{1/4}\|\nabla f\|_2^{3/4},\qquad
 G^8=\frac{2^{14}}{3^{12}\pi^2}.
$$
Indeed the [sharp Hausdorff–Young inequality](https://doi.org/10.2307/1970980) in unitary angular-frequency convention bounds $\|f\|_4$ by $(2\pi)^{-3/4}(4/3)^{9/8}4^{-3/8}\|\widehat f\|_{4/3}$. Hölder gives
$$
 \|\widehat f\|_{4/3}
 \le (\|\nabla f\|_2^2+\tau\|f\|_2^2)^{1/2}
 \left(\int_{\mathbb R^3}(|\xi|^2+\tau)^{-2}\,d\xi\right)^{1/4}.
$$
The integral is $\pi^2/\sqrt{\tau}$. Choose $\tau=\|\nabla f\|_2^2/(3\|f\|_2^2)$ for nonzero $f$. This yields the stated $G$ without requiring optimality for the interpolation inequality.

Apply Hölder with exponents $4,4,2$ to $v,|b|^{p/2},|b|^{p/2-1}U$. This gives
$$
 |I_p|\le \|v\|_4 G X_p^{1/8}(p/2)^{3/4}J^{3/8}(aK+rJ)^{1/2}.
$$
The eighth power of the last two factors involving $J,K$, divided by $H_p^7$, is $(ax+r)^4/(d+x)^7$ for $x=K/J$. Its derivative has sign $4ad-7r-3ax$. The maximum occurs at $x_*=(4ad-7r)/(3a)>0$. Zero factors are covered by continuity. Maximizing $h H_p^{7/8}-\eta H_p$ over $H_p\ge0$ gives $7^7 h^8/(8^8\eta^7)$. Since $\|C\|_p^p=\ell^{p-3}X_p$, $dt/ds=\ell^2$ and $\|v\|_4^8=\ell^{-2}\|W\|_4^8$, this proves (11).

We must justify use of these norms on eigenfields initially given only in $X$. The compact Duhamel part of $M_\eta$ maps $X$ into $L^2\cap L^4$, by the same product estimate as in §2 using also the $L^2$ heat derivative bound. The remaining scaled heat step has norm at most $e^{-D(1-3/p)}$ on $L^p$. For an eigenvalue above this modulus and above $e^{-D/4}$, the Neumann resolvent of the heat part in the eigenvector equation puts the eigenvector in $L^p$. Both Neumann sums agree as distributions.

At $p=2$ this applies to the vorticity eigenfield in (10). Its $p$th power norm grows by $e^{2D}$ per period. Thus $c_2 A\ge1$, giving the stated lower bound on $A^{1/8}$. At $p=3.47$ it applies to every eigenvalue of modulus at least one. If $\eta^7>(c_{3.47}/0.47) A$, (11) forces exponential decay on this space, impossible on any such eigenfield. For nonreal eigenvalues apply decay to the real and imaginary parts separately. Since $c_{3.47}/0.47<0.000732$, (5) follows.

### Why there is a stable interval immediately beyond the first edge

The family $M_\eta$ is real analytic in operator norm by the regular evolution estimates. The condition $r_\eta<1$ is open by the spectral radius formula. Near $r_\eta\ge1$, the radius varies continuously since the outer eigenvalues are isolated above the common essential radius bound. In detail, use a circle of radius between $e^{-D/4}$ and one avoiding the spectrum. Outside that circle a finite-rank Riesz projection varies analytically locally, and the restricted matrix has continuously varying eigenvalues as a multiset. Thus $1<\eta_*<\infty$ and $r_{\eta_*}=1$.

In a neighborhood of a boundary point of $\{r_\eta<1\}$ use such a matrix $A_\eta$ in a local real analytic frame. Whenever $r_\eta=1$,
$$
 \det(I-A_\eta\otimes A_\eta)=0.
 \tag{12}
$$
A unit eigenvalue and its complex conjugate have product one. The determinant cannot vanish identically because there are nearby points with all eigenvalues strictly inside the unit disk. Hence the boundary point is locally isolated even among all points with radius exactly one. This proves the two strict one-sided statements at $\eta_*$. It also gives finitely many stability boundaries on any compact subinterval of $(0,\infty)$. This proves Theorem 1.

## 4. Exact tracking with magnetic feedback

### Local equations

Use the splitting $S\oplus Z$ of §2 for the derivative of the **coupled** map $G$, of which $Z$ has dimension $N_{\rm f}+m_\eta$ with $N_{\rm f}$ the fluid count. We give the graph argument, including how it works when a neutral multiplier has a Jordan block. Choose $\gamma>0$ small enough that
$$
 \sum_{j\ge0} e^{\gamma j}\|M_S^j\|<\infty,\qquad
 \sum_{j\ge1} e^{-\gamma j}\|M_Z^{-j}\|<\infty.
$$
Near the base path take a target sequence $Y_j$ as in (9), $j\ge0$. For a difference $w_j$ from that target put
$$
 N_j(w)=G(Y_j+w)-G(Y_j)-Mw .
$$
Uniformly for nearby targets these remainders have arbitrarily small Lipschitz constants on sufficiently small balls. Seek sequences with $\sup_{j\ge0}e^{\gamma j}\|w_j\|$ small, satisfying
$$
 \begin{aligned}
 P_Sw_j&=M_S^j d+\sum_{i<j,\ i\ge0}M_S^{j-1-i}P_S N_i(w_i),\\
 P_Zw_j&=-\sum_{i\ge j}M_Z^{j-1-i}P_Z N_i(w_i).
 \end{aligned}
 \tag{13}
$$
These are the forward recurrence on the stable space and its backward summation on the finite-dimensional space. Every solution decaying at the indicated rate satisfies them, since the backward endpoint term vanishes. Conversely subtraction gives the exact recurrence. The two summability bounds give a contraction for small $d$ and nearby targets. The solution is smooth in $d$ and in the $b$ target parameters by (9) and the implicit function theorem. Uniform derivative bounds on this neighborhood follow from smoothness of $G$ near $Y$, and every nonlinear sequence term contains a factor of $w$.

Writing $\varphi(d,\text{target})=P_Zw_0$, the local equations for the entered state $x$ are
$$
 \Phi(x,\text{target})=
 P_Z(x-Y_0)-\varphi(P_S(x-Y_0),\text{target})=0 .
 \tag{14}
$$
At the base point $\varphi$ and its first derivatives vanish. Thus the derivative in $x$ is $P_Z$, and remains onto in a neighborhood. Equation (14) yields actual solutions for all future scale times by regular evolution between successive entries and uniform closeness to the target. It gives (3) between them as well by bounded derivatives of finite steps and isometry of the rotations. These equations are equivariant under magnetic sign reversal. At a zero-field input the magnetic equations vanish, and the derivative in the input separates into the two blocks.

Any tracking solution must have a finite strong endpoint $T$. In the normalization (3) the fluid norm stays away from zero on a common bounded ball by compactness of $\mathcal P$ and exclusion of zero. One fixed positive step of smoothing gives $\|U_s\|_\infty\le C$ and $\|C_s\|_\infty\to0$, while the bounded-ball lower bound gives $\|U_s\|_\infty\ge c$. This proves the speed estimate in (6) and $\|B(t)\|_\infty=o(\ell^{-1})$. It precludes regular continuation through $T$.

### Nonzero feedback for every diffusivity

First prescribe the normalized event $T=1/2,z=0$ and target $W(s)$. Use (14) at scale zero. Approximate $Y$ by smooth compactly supported solenoidal fluid fields in $X$. For density one can first approximate by smooth data projected by the Leray projection, then truncate in Fourier space to smooth annuli in $H^3$, represent the result as a curl, and approximate the potential in $H^4$ by compactly supported smooth fields. Here the first approximation uses the $L^4$ boundedness of the projection, and the later $H^3$ approximations control $L^4$.

Choose finitely many such fluid corrections on which the projection onto the $N_{\rm f}$ fluid directions is an isomorphism. The implicit function theorem at $Y$ corrects the approximations by small amounts and gives a smooth compactly supported zero-field launch $(u_0,0)$ on (14) as close to $(Y,0)$ as desired. At this launch the derivative of (14) is still onto separately in the two blocks. Choose smooth compactly supported corrections in both blocks spanning its image.

There is a smooth compactly supported seed $b_0$ in the kernel of the magnetic derivative at this point for which $\nabla\times((b_0\cdot\nabla)b_0)$ is nonzero. Indeed take $m_\eta+1$ seeds in disjoint balls, each with nonzero such curl, and a nontrivial linear combination canceling the finite-dimensional derivative. Disjointness preserves a nonzero curl. For each seed one may rescale the curl of a compactly cut off vector potential $(0,0,x_1^2 x_2)$, since on an open set its field is $(x_1^2,-2x_1x_2,0)$ and the third component of the force curl is $4x_1x_2$.

Correct $(u_0,\alpha b_0)$ by the chosen finite list of fields to solve (14) exactly. The corrections are $O(\alpha^2)$ in every fixed smooth norm by the kernel choice and the implicit function theorem. The leading force curl is nonzero at order $\alpha^2$, proving genuine feedback for all sufficiently small nonzero $\alpha$. This construction does not require a stable hydrodynamic profile. To prescribe any $T,z$, rescale the physical solution by the length $\sqrt{2T}$ and translate. A fixed clock offset from that scaling and the desired orientation can be included in the initial choice of target. This proves Theorem 2, part 1.

### Letting the event move

Assume now $N_{\rm f}=4+b$. Near $(Y,0)$ enter (14) **one step later**, at length $e^{-D}$, undoing the rotation $R$ as well. For a launch $f$, event $T,z$ and physical solution operator $\mathcal S$, the entered state is
$$
 x(y)=R^{-1}\cdot\left[e^{-D}
 (\mathcal S_{T-e^{-2D}/2} f)(z+e^{-D}y)\right] .
 \tag{15}
$$
The dot denotes action on the displayed function of $y$. All evaluations are at positive regular times and smooth in $f,T,z$. The reference launch $f=(Y,0)$ at $T=1/2,z=0$ enters exactly at $Y$. Varying $T,z$ gives the expanding time and translation directions of §2 with factors $e^{2D},e^D$ and a fixed rotation of translation parameters. Varying the entered target gives the negatives of its $b$ independent tangents. Together they are an isomorphism onto the fluid part of $Z$. Thus (14) determines these parameters smoothly from the fluid equations. If $m_\eta=0$, there are no further conditions. All nearby launches track, allowing the fitted event and target to vary. The $Y_j$ and the differences in (13) stay uniformly close to $Y$ and zero respectively, with bounds tending to zero as the initial deviation does.

This local fit also works near any tracking launch. Restart sufficiently late at a fixed length $\ell_0$ about its event site and normalize by that length. The remaining reference duration is then $1/2$. By (3) the restart is close to some element of $\mathcal P$, where the same construction applies. Compactness gives a common smallness tolerance by a finite cover. Changing the physical scale only shifts clocks and rescales event parameters. This proves openness for $m_\eta=0$.

If the original tracking launch has zero field, the local fit of its **fluid** equations at such a restart has a solution with zero magnetic equations. Keep that initial velocity fixed and let the magnetic seed at physical launch vary in $H$. After eliminating the fluid equations, the magnetic equations still have onto derivative to their $m_\eta$-dimensional target. Indeed all derivatives of the magnetic equations in fluid and target parameters vanish at zero field. The derivative of (14) in the entered magnetic state is onto by proximity to $P_Z$ on that block. The magnetic derivative from launch to this entered state has dense range by §2 and the invertible fixed rescalings. A dense linear range after an onto finite-dimensional projection is the whole target. This gives the asserted submanifold by the implicit function theorem. The fitted parameters on it differ from their zero-field values by $O(\|B(0)\|_{H}^2)$ by sign symmetry.

## 5. The magnetic field in a shrinking core

The field evolves by **exact linear induction along the actual velocity**, even in the coupled system. A spectral cone for that equation therefore controls the field all the way to collapse if the nonlinear velocity stays close enough in rescaled variables.

### A cone estimate

Fix $\lambda>e^{-D/4}$ strictly below $r_\eta$, chosen so no eigenvalue has modulus $\lambda$. Use the splitting $X=E\oplus L$ of $M_\eta$ into modulus larger and smaller than $\lambda$. The first space is finite dimensional and nonzero. Some positive integer $k$ gives, for $P=kD$ and $a=\lambda^k$,
$$
 \|(M_\eta^k|_E)^{-1}\|\le(4a)^{-1},\qquad
 \|M_\eta^k|_L\|\le a/4 .
 \tag{16}
$$
Use the spectral radius formula on the two restrictions. Consider induction on consecutive blocks of length $P$ in the scale clock with the accumulated rotations $R^{jk}$ undone on block $j$. Suppose that on each such block the normalized prescribed velocity in this orientation is uniformly close to $W(h)$ for $0\le h\le P$, in $X$. Denote by $A_{j,h}$ the linear operator on magnetic fields through a partial block, before undoing the next rotation. The full operator $A_j=R^{-k} A_{j,P}$ is then uniformly close in norm to $M_\eta^k$. The partial operators are uniformly close to their reference operators as well. To see this, undo the scale change on a single finite block. The difference in prescribed velocities is small in the physical continuous $L^4$ norm with a constant depending on the block. Subtract the mild linear equations and apply the $t^{1/8}$ estimate of §2 on finitely many short intervals.

Write $\xi_j$ for the magnetic state at the start of each block in that orientation, with $\xi_{j+1}=A_j\xi_j$. For small enough errors a nonzero vector in
$$
 \|P_L\xi_j\|\le\|P_E\xi_j\|
 \tag{17}
$$
remains in this cone, and its $E$ component grows by a factor at least $2a$ per block, directly by (16). In particular from entry onward $\|\xi_j\|\ge c a^j$. This estimate allows $a<1$.

We need a **local** lower bound also between samples. For the reference partial step $A_h^0$, the full step factors through it. On $E$ it is therefore injective. Moreover $P_E M_\eta^k$ is finite rank and annihilates $L$. For any $0\le h\le P$ one may observe the $E$ component by applying the remaining reference step, undoing the rotation and projecting onto $E$. These observation maps into $E$ are uniformly bounded. Their scalar coordinates belong to a compact family in $X^*$: the adjoint finite-time evolution is strongly continuous on $L^{4/3}$, as are rotations and dilations, by the adjoint mild estimates of §2 and continuity of the smooth base flow. This includes the zero-duration limit. Thus these coordinates can be uniformly approximated to any fixed tolerance by a finite list of smooth compactly supported tests in a common ball $|y|<K$. For $\xi$ in (17) the exact observations on $A_h^0\xi$ have norm at least $4a\|P_E\xi\|$. The errors from test approximation and perturbed partial evolution are at most a small constant times $\|\xi\|$ by the uniform bounds. Using Cauchy–Schwarz against the tests, we conclude that
$$
 \|A_{j,h}\xi_j\|_{L^2(|y|<K)}\ge c\|\xi_j\|\ge c' a^j
 \qquad (0\le h\le P)
 \tag{18}
$$
after cone entry. Rotations preserve the ball and its norm. This proof requires neither a real simple eigenvalue nor a pointwise sign of the field.

### Simultaneous blowup

Use Theorem 1 to choose a right interval of $\eta_*$ with
$$
 e^{-\varepsilon D}<r_\eta<1 .
$$
For any such $\eta$ choose $\lambda$ between $e^{-\varepsilon D}$ and $r_\eta$ as above. Then $m_\eta=0$. In the construction of §4 at fixed settings, take the compact fluid approximation as close to $Y$ as needed. Since the magnetic block has no nondecaying modes, the initial magnetic field is free. Take it small in a direction strictly inside (17), approximating a nonzero vector in $E$ by compactly supported smooth solenoidal fields. One may also require nonzero projected force by adding an arbitrarily small disjoint bump of the kind used in §4. Correct only the fluid field by the finite list in that section. The graph estimates make the velocity close to the reference on all blocks, including the first. Thus (18) gives
$$
 \|C_s\|_{L^2(|y|<K)}\ge c e^{-\varepsilon s}
$$
for all large $s$. By finite volume the same lower order holds in $L^\infty$ and $L^6$. The latter controls $\|\nabla C_s\|_2$ from below by Sobolev. Undoing the scaling proves (6), since $\|\nabla C_s\|_2=\ell^{1/2}\|\nabla B(t)\|_2$.

For rank four, the fit (15) at the constructed launch can use the original settings. Indeed they already solve the small graph equations one step later, and the solution in the stated neighborhood is unique by the implicit function theorem. At a nearby launch all fitted parameters and the fluid path in the rotated blocks stay uniformly close to the reference, by (9), (13) and regular evolution within a step. To use strict cone entry at scale zero without evaluating a perturbed launch at negative time, begin the test at scale $P=kD$ instead. At the constructed launch (16) and the small perturbation give a nonzero vector strictly inside the cone there. The perturbed fitted time for that observation remains positive and regular. Its scaled field varies continuously, proving the open-set assertion and completing Theorem 2.

### Passive seeds near diffusivity one

Fix $\varepsilon$ as in (8). Equation (10) and continuity keep $r_\eta>e^{(1-\varepsilon)D}$ for $\eta$ near one. Choose $\lambda$ above that last number and below $r_\eta$. Along the tracking fluid solution, start at a sufficiently late scale with the limiting pose used as reference. The full blocks meet the required error bound by (3).

Here the operators $A_j$ are independent of the seed. The exceptional subspace at this start scale is the space of trajectories with $\sup_j a^{-j}\|\xi_j\|<\infty$. It is the graph of a bounded linear map $L\to E$. Indeed, divide each step by $a$, so the reference on $L$ has norm at most $1/4$ and the inverse on $E$ has norm at most $1/4$. Solve (13) with these two blocks, the linear errors $(A_j-M_\eta^k)/a$ and the unweighted bounded sequence norm. Both geometric series converge, giving a contraction and exactly the stated graph. Any orbit never entering (17) has bounded normalized norm, since its $L$ component then controls the whole orbit and contracts after division by $a$. Nonzero strict cone entry precludes boundedness. Thus (18) holds outside the graph. Pulling the graph back to physical seeds gives a closed linear subspace of the same positive finite codimension by density of the derivative in §2.

The local squared $L^2$ norm in physical space equals $\ell$ times that of the normalized field on the fixed ball. Applying (18) proves (8). Any lower bound of this form would contradict the total energy identity in the coupled problem. In (6) the magnetic amplitude can instead diverge on a shrinking volume at bounded energy.

## 6. No robust tube at the unstable end

We now prove the coupled assertion of Theorem 3. An expanding passive mode alone would not settle it. The fitted event might move, and the closest reference profile in (7) could drift in both phase and orientation. We first control the entire tube of the compact family and only then allow the four event parameters.

### A uniform splitting along the family

Assume $r_\eta>1$. Use both blocks of (4). At each $Y'\in\mathcal P$ choose a closing rotation at the same period. Split $X^2=E_{Y'}\oplus L_{Y'}$ into moduli above one and at most one. The expanding space has common dimension $d\ge5$ by §2 and the magnetic hypothesis. Write $\Pi_{Y'}$ for its projection along the other space.

Here are details ensuring this projection is continuous and intrinsic. At a fixed reference, the complement consists exactly of forward tangent vectors growing at most subexponentially under the actual steps $DF_{jD}$, by undoing the isometric rotations and using the spectral splitting. The expanding space consists exactly of vectors admitting a backwards tangent sequence on the reference orbit decaying exponentially as $j\to-\infty$. In the fixed rotating frame this is iteration of one operator. Invert its expanding block to get such sequences, and use subexponential forward powers on the complementary block to see that its component must vanish. These descriptions eliminate any ambiguity in the closing rotation. The entire past path was unique in §2. In particular the unclosed derivatives transport both subspaces forward, isomorphically on the expanding space.

At $F_hY$, $0\le h\le D$, keep the same closing rotation. The closed derivative is continuous in operator norm by regular evolution, and the spectra away from zero agree by the factor interchange in §2. A common contour gives continuous finite-rank projections. Rotating the base conjugates these projections continuously in norm, since the rotations act strongly continuously on $X^2$ and its dual. By compact parameterization and the intrinsic description this proves continuity on $\mathcal P$. All power bounds with a strict spectral gap are uniform by the contour formula on the compact clock interval, then by isometry under rotations.

Choose $1<\lambda$ below the smallest expanding modulus. With $k$ sufficiently large, $P=kD$, $a=\lambda^k$ and $\mathcal F=F_P$, for every $Y'\in\mathcal P$,
$$
 \|D\mathcal F(Y')e\|\ge16a\|e\| \quad(e\in E_{Y'}),\qquad
 \|D\mathcal F(Y')l\|\le a\|l\|/16 \quad(l\in L_{Y'}).
 \tag{19}
$$
These bounds apply to the unclosed step since the accumulated rotation is isometric.

### Expansion forces a graph, even with drift

Call $v$ in the cone of aperture $q$ at $Y'$ if
$$
 \|(I-\Pi_{Y'})v\|\le q\|\Pi_{Y'}v\|.
$$
There is a uniform small tolerance with the following property. Let $x,x'$ be within this tolerance of $Y'$, and let $Y''$ be within the tolerance of $\mathcal F(Y')$. If $v=x'-x$ is in the cone of aperture two at $Y'$, then $\mathcal F(x')-\mathcal F(x)$ belongs to the cone of aperture $1/4$ at $Y''$ and has norm at least $2\|v\|$. Indeed (19) gives an expanding component of size at least $16a\|\Pi_{Y'}v\|$ and a complementary one of size at most $(a/8)\|\Pi_{Y'}v\|$. Replacing the derivative by a secant and the final projection by the nearby one incurs arbitrarily small errors times $\|v\|$, uniformly by compactness.

Distinct sufficiently close reference points $Y',Z'\in\mathcal P$ cannot have $Z'-Y'$ in the cone of aperture two at $Y'$. Otherwise uniform equicontinuity in §2 keeps their forward iterates within the preceding tolerance forever, contradicting repeated expansion.

Now let $x,x'$ be two nearby states whose entire forward $\mathcal F$-orbits stay within $\rho$ of $\mathcal P$. At each step $j$ take a nearest point $Y_j$ for the first orbit and $Z_j$ for the second. We have
$$
 \|Y_{j+1}-\mathcal F(Y_j)\|\le (1+C)\rho
$$
by a uniform local Lipschitz bound $C$ for $\mathcal F$. Choose a fixed $h>0$ small enough for the expansion test up to distances $2h$ and the preceding exclusion between exact references up to distances $(C+2)h$. Then take $\rho\ll h$, also small enough for the last displayed error.

Suppose $0<\|x'-x\|<h$ and the initial difference is in the cone of aperture one at $Y_0$. Repeated expansion reaches a first separation at least $h$. At this step the separation is at most $Ch$ and is in the cone of aperture $1/4$ at the new nearest point $Y_j$. Replacing the two states by $Y_j,Z_j$ changes their difference by at most $2\rho$. Since the projection norms are uniformly bounded and the separation is at least $h$, this leaves a nonzero difference in the cone of aperture two, a contradiction.

It follows that the entire trapped set in this tube is locally contained in a Lipschitz graph of codimension $d$. In fact, on a sufficiently small ball about one reference $Y'$ the cone of aperture $1/2$ at that fixed reference is contained in the aperture-one cones at the relevant nearest points. Hence the projection $I-\Pi_{Y'}$ is injective on the trapped set there, with its missing coordinates Lipschitz functions of that projection. Extend these $d$ scalar functions to the full complement by Lipschitz extension. Finitely many such patches cover the tube after reducing $\rho$ if needed. No phase convergence has been assumed.

### Projecting away a fitted event

We give the measure argument in detail. Let $\mathcal H=H\times H$ and $X_0=X^2$. For a fixed late integer $s$ put $\Psi(f,T,z)=(U_s,C_s)$, on the open domain of positive regular evaluation times. This map is smooth and its derivative in $f$ has dense range by §2. For any one of the preceding graphs write the condition for membership as
$$
 \Pi\Psi=g((I-\Pi)\Psi)
 \tag{20}
$$
where $g$ is Lipschitz into a $d$-dimensional space. Near each point of the domain take $d$ launch directions whose derivative images approximate a basis of $\operatorname{ran}\Pi$ arbitrarily well. Use their span as the finite-dimensional coordinate $v$ and a closed complementary coordinate $w$. In these coordinates the derivative of $\Pi\Psi$ in $v$ is as close to the identity as desired, and the derivative of $(I-\Pi)\Psi$ in $v$ is arbitrarily small. Thus (20) is locally a Lipschitz graph $v=G(w,T,z)$ on its domain. Indeed subtract the two equations at two solutions. The coefficient of $|v_1-v_2|$ in the error is strictly below one by the derivative bounds and the Lipschitz constant of $g$. Extend the coordinate functions of this graph if necessary.

The following observation applies equally to a Lipschitz graph $v=G(w,p)$ with $p$ in a finite-dimensional parameter space of dimension $j<d$. Restrict $p$ to a compact cube. After allowing all $w$, its projection to the launch space is closed by compactness and has empty interior because each $v$ slice is a Lipschitz image of that cube. The same slice-null property holds along every sufficiently near $d$-plane. Write the plane as $w=L v$ with $\|L\|$ small. On a translate the equation is $v=G(w_0+Lv,p)$. At fixed $w_0$ any solutions depend Lipschitzly on $p$ since $\operatorname{Lip}(G)\|L\|<1$. Thus the intersection has zero $d$-dimensional Lebesgue measure.

Every nondegenerate Gaussian law on this separable Hilbert space has an orthonormal covariance eigenbasis with all eigenvalues positive. Choose the nearby plane in a sufficiently large finite coordinate span of that basis. The Gaussian marginal of the entire finite coordinate span has a density and is independent of the tail outside that span. Finite-dimensional Fubini on the parallel slices and then integration over the remaining coordinates give probability zero. Countably many charts suffice by second countability, and countably many compact cubes exhaust the parameter space. This gives a common meager Borel null cover, independent of the Gaussian. Taking $j=4<d$ for $T,z$ proves the assertion for (7), since the start of trapping may be chosen at an integer scale time.

Finally suppose $r_\eta=1$ and $N_{\rm f}=4+b$. For (3) use (14) instead of the tube graph. Take countably many rates in (13) tending to zero, a finite cover by local target charts for each rate, and integer scale times of entry. Every exponential tracker eventually satisfies one of these systems. Indeed its difference with the true target at every later sample is small in the weighted sequence norm for a rate below its actual decay rate per step. Compactness of the target parameter set gives common smallness thresholds for a finite subcover. The derivative in launch data is onto the $d=4+b+m_\eta$ equations by density and (14), so the implicit function theorem gives a local smooth graph allowing $j=4+b$ parameters. Since $m_\eta\ge1$, the same projection argument proves the remaining assertion of Theorem 3.

## 7. Interpretation and independent checks

What makes (6) possible is that the two notions of decay use different units. A magnetic return can shrink its normalized amplitude by a factor close to one while the physical length shrinks by $e^{-D}$. The physical field then grows. In the coupled dynamics the fluid velocity reacts to the field quadratically, and the tracking equations ensure that the changes to the induction operator stay small on every later block. At equal diffusivities the magnetic mode instead grows even in the normalized units. Inferring simultaneous physical blowup from the passive calculation alone would disregard the energy constraint.

The interval in Theorem 2 is existential and depends on the profile and on $\varepsilon$. We have neither computed the crossing diffusivity for a particular profile nor proved monotonicity in diffusivity. The neighborhoods may shrink as the edge is approached. A small set for the joint Gaussian law need not be small on the slice of a fixed fluid velocity. No claim is made that all weak seeds suppress a singularity. Further, (6) is a norm and shrinking-core result. It does not identify a unique point of magnetic singularity.

### Reproduction

Run `python3 check.py` with the Python standard library. The script uses rational bounds on $\pi$ from alternating arctangent sums. Substituting into (11) gives
$$
 4.42179313317 < c_2^{-1/8} < 4.42179313318,\qquad
 0.00073197938593 < c_{3.47}/0.47 < 0.00073197938594 .
$$
For example, if $A^{1/8}=10$, $\eta=4.954$ suffices for decay of all normalized magnetic modes. This is an illustration of the bound, with no input from a computed singular solution.

There are 202 further rational checks of the modified integrand and ratio estimates in oblique frames. A separate convolution test uses exact Gaussian integers for real, solenoidal Fourier polynomials on the three-torus. It checks the vorticity–induction identity for the nonlinear terms at all 729 output frequencies. The nonlinear kinetic and magnetic work sums are $-211556$ and $211556$ in its Fourier normalization. This tests the feedback signs independently of the spectral proof. The finite example is not a returning profile.

`formal/Induction.lean` checks nine component lemmas, including the paired Fourier identity giving the nonlinear part of (10), the trace gain, the optimization over dissipation, the weighted trace expansion, transverse estimate and derivative numerator, an eigenvalue product identity and a cone inequality. These checks do not verify PDE evolution, infinite-dimensional spectral or manifold arguments, or existence of a returning profile.

### References and dependencies

* [OpenAI, Paper V, §§1.3 and 7](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf), especially Lemmas 7.1, 7.3–7.5 and Theorem 7.7. Source of the return convention, the hydrodynamic count and the graph strategy. The application to stable examples relies on its Theorem 1.5.
* [Alpöge and Buckmaster, December 31 version](https://github.com/tristanbuckmaster/navier-stokes/blob/04d6f97e4a3092e2ab0f210a319eb97b551068ee/paper/finite-time-blow-up-navier-stokes.pdf), Theorems 1.1 and 7.1 and Appendix D. Their first theorem assumes a profile. The second takes a certificate as input.
* [Kadlec, Formal Dependency Slicing of the Alpöge–Buckmaster Navier–Stokes Proof and the Critical 3D Magnetohydrodynamic Dichotomy in Astrophysical Fluid Interiors](https://doi.org/10.5281/zenodo.25853874), §3.1, Eqs. (1)–(3). Linear comparison using a different norm.
* [Beckner, Inequalities in Fourier analysis](https://doi.org/10.2307/1970980), for the sharp Hausdorff–Young inequality used in §3.
