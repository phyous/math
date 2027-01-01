## Abstract

A gravitational orbit can reach a binary collision in finite time. What becomes of quantum probability approaching that collision in the semiclassical limit? For moving Newtonian bodies in the plane or in space we prove transport through any finite chain of isolated binary collisions. For smooth tests at regular times on either side, the quantum evolution admits an operator-norm expansion to all even orders in $\hbar$ along the classically regularized trajectories. At the collision itself the limiting configuration is finite, the other momenta have finite limits in relative coordinates, and the colliding pair's relative momentum escapes every bounded set. The probability law requires only initial Husimi convergence. For attractive inverse powers $r^{-\beta}$ in the plane, $0<\beta<2$, we obtain this propagation at $\beta=2-2/k$ for integers $k\ge2$. At other exponents a planar zero-energy two-body example gives two preparations with the same incoming point mass and different outgoing point masses. This rules out a law determined by the incoming measure alone for all such data. In three dimensions we treat Newtonian attraction only.

## 1. A missing case of semiclassical transport

For an attracting system of particles, two failures of the ordinary classical flow have very different geometries. The diameter may become infinite at a finite time, or some positions may coincide while the configuration stays finite. [OpenAI, *Newtonian explosions and superlinear escape in the semiclassical limit*](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf), dated December 29 and released December 31, 2026, treats the first case. The authors leave finite collision mass open in §1.4, p. 5. We treat a class of the second case, including any ordinary encounter in which precisely one pair coincides and all other separations stay positive.

### Model

Let $N\ge2$ particles have positive masses. Use orthonormal mass coordinates $x$ in either laboratory configuration space or its center-of-mass reduction. Thus the kinetic energy is $|p|^2/2$ and the physical positions $q_a(x)$ are linear functions. Write $\Sigma$ for the union of pair collision planes, $\Omega$ for phase space with $\Sigma$ excluded, and set
$$
H(x,p)=|p|^2/2-\sum_{a<b} c_{ab}|q_a(x)-q_b(x)|^{-\beta},\qquad
H_h=-h^2\Delta_x/2-\sum_{a<b} c_{ab}|q_a(x)-q_b(x)|^{-\beta}
\tag{1}
$$
with $c_{ab}>0$, $0<\beta<2$ and $h=\hbar$. Use the self-adjoint form sum on the full configuration space, with form domain $H^1$. This choice matters at the singularity. Put $U_h(t)=e^{-itH_h/h}$.

Unless indicated otherwise the cases treated are

* physical dimension two with $\beta=2-2/k$ for an integer $k\ge2$,
* physical dimension three with $\beta=1$, where we set $k=2$.

The Newtonian law corresponds to $\beta=1$ and $c_{ab}=Gm_am_b$.


### Statements

At each isolated binary collision use the smooth regularization in §2. The pair emerges along the ray on which it arrived for even $k$, and along the opposite ray for odd $k$. This specifies the leading direction. The regularized flow also specifies the full continuation in the presence of the other bodies. Write $F_t$ for this flow and $\mathcal D_t\subset\Omega$ for the open set of ordinary launches with only finitely many isolated binary collisions up to time $t$, no other singularities and regular final point. Time may be negative.

**Theorem 1 (observations across collisions).** The map $F_t:\mathcal D_t\to\mathcal D_{-t}$ is a smooth bijection with smooth inverse. For each $a\in C_c^\infty(\mathcal D_{-t})$ and each integer $m\ge1$ there are symbols $a_{2j}\in C_c^\infty(\mathcal D_t)$ with $a_0=a\circ F_t$, extended by zero, such that
$$
U_h(t)^* \operatorname{Op}_h^w(a) U_h(t)
=\sum_{j=0}^{m-1} h^{2j}\operatorname{Op}_h^w(a_{2j})+O(h^{2m})
\tag{2}
$$
in operator norm on $L^2$. The expansion holds locally uniformly for nearby observation times with the test fixed. Here $\operatorname{Op}_h^w$ is Weyl quantization. The error is uniform over normalized states. There is no assumption on their energy.

The theorem observes the system at times separated from the collision on the chosen trajectories. The collision time itself requires a different topology.

**Theorem 2 (the probability law).** Let density operators have initial Husimi laws converging weakly to a probability $\mu$ on $\Omega$. Fix $t\ge0$ and let $t_h\to t$. Suppose $\mu$-almost every launch follows a trajectory with only finitely many isolated binary collisions up to $t$ and no other singularities. A binary collision is now allowed at $t$. The Husimi laws at $t_h$ converge on the product of the one-point compactifications of configuration and momentum space to the image of $\mu$ under the following map.

* At a regular observation use $F_t$.
* At an isolated binary collision use the limiting configuration and the point at infinity in momentum space.

The separate position and momentum probabilities have the corresponding limits. More precisely, for a law supported on a collision of a given pair at $t$, use relative mass coordinates $(q,y)$ with $q$ the separation coordinate of that pair, and momenta $(p_q,\eta)$. Then the joint Husimi law in $(q,y,\eta,p_q)$ converges with only $p_q$ compactified, to the image under
$$
z\longmapsto (0,y_c(z),\eta_c(z),\infty).
\tag{3}
$$
The subscript denotes the finite one-sided classical limit. No angular distribution at infinite momentum is asserted.


**Corollary (allowing ultimate escape).** If one takes Theorem 1.1 of the OpenAI preprint as an additional input, Theorem 2 also allows trajectories that after finitely many such encounters, possibly none, escape to infinite diameter at some time $s\le t$. Send these to $(\infty,\infty)$. Theorems 1 and 2 themselves require no escape theorem.

**Theorem 3 (failure at other planar powers).** If $0<\beta<2$ and $2/(2-\beta)$ is not an integer, then already for a centered pair in the plane there are two sequences of initial pure states with the same limiting phase point and different limiting phase points at one fixed later time. The common classical launch is an incoming radial orbit reaching a collision between the two times.

The last result concerns a law determined by leading initial probabilities. There may be meaningful selection rules if a preparation specifies additional scales. Even at the regularizable powers we do not treat simultaneous collisions, multiple-body coincidences, accumulation of collisions, point interactions at the collision set, or quantum laws initially concentrated on it.

### Relation to prior work

Passage through a Coulomb singularity has an important precedent. [Gérard and Knauf](https://doi.org/10.1007/BF02100283) obtained propagation of the semiclassical frequency set through a fixed center in three dimensions. [Keraani](https://doi.org/10.1063/1.1924705) treated propagation of Wigner measures for three-dimensional Coulomb-type singularities. See the comparison and references in [Lohr, pp. 5–6](https://arxiv.org/abs/2607.14313), which also explains the distinction between an instantaneous collision and transport off the center. Lohr studies negative-energy eigenstates for the fixed Coulomb problem. [Castella, Jecko and Knauf](https://doi.org/10.1007/s00023-008-0372-x) relate resolvent estimates to the flow continued through fixed centers. In particular, separating the center of mass for two Newtonian particles in space already leads to a known regular-time measure transport problem.

The classical geometry used below includes the Levi-Civita and Kustaanheimo–Stiefel maps. The planar exponent condition is classical as a *block* regularization criterion for a central potential. See [McGehee](https://doi.org/10.1007/BF02566226), recalled in [Belbruno, Gidea and Lam, Theorem 3.3](https://arxiv.org/abs/2209.13625) with their half-exponent equal to $\beta/2$. This differs from continuation of a single branch along a chosen radial solution.

Our contribution is a norm expansion for the unmodified form Hamiltonian with moving particles, an instantaneous probability law including singular observation times, and a sharp planar criterion for prediction from initial semiclassical probabilities. The comparison in the OpenAI preprint is Theorem 4.6, an expansion on trajectories avoiding finite collision endpoints. Our proof uses smooth transport in a larger space that includes a time variable. One must both match the quantum equation at the center and convert tests in that space back to ordinary observations.

## 2. Local continuation including the other particles

Choose a pair. In either frame we can take an orthonormal separation coordinate $q$ equal to its physical separation times the square root of its reduced mass, completed by coordinates $y$. Let $r=|q|$. Near an isolated encounter we have
$$
H=\tfrac12|p_q|^2-\kappa r^{-\beta}+\tfrac12|\eta|^2+W(q,y),
\tag{4}
$$
where $\kappa>0$ and $W$ is smooth throughout a position neighborhood including $q=0$. All arguments in this neighborhood are local. It can be shrunk so every other pair stays separated there.

In the plane put $q=Q(z)=z^k$ in complex notation. In space take $z=(u,v)\in\mathbb C^2$ and
$$
Q(u,v)=(2u\overline v,|u|^2-|v|^2)\in\mathbb C\times\mathbb R .
$$
In both cases
$$
r=|z|^k,\qquad w(z)=r^\beta=|z|^{2k-2},\qquad
DQ\,DQ^\top=k^2 w I,\qquad \Delta_z Q=0.
\tag{5}
$$
The identities follow by differentiation. For $q\ne0$, fibers are the orbits of a group $G$, respectively multiplication by $k$th roots of unity and simultaneous circle multiplication on $(u,v)$. Indeed in the second case the magnitudes of the components and the product $u\bar v$ are fixed. In local fiber coordinates the volume formula, with normalized invariant probability on each fiber, is
$$
dz=\frac{c}{w}\,dq\,d\theta,\qquad
c=\begin{cases}1/k&\text{in the plane},\\ \pi/4&\text{in space}.\end{cases}
\tag{6}
$$
For the plane count the $k$ sheets, each of Jacobian $k^2 w$. In space divide the circle length $2\pi|z|$ by the normal Jacobian $(2|z|)^3$.

Include ordinary time $t$ and its dual $\tau$. With $\zeta$ dual to $z$, set
$$
b=\frac{|\zeta|^2}{2k^2}-\kappa+w(z)\big(\tau+|\eta|^2/2+W(Q(z),y)\big).
\tag{7}
$$
This is smooth at zero. Away from zero impose
$$
\zeta=DQ^\top p_q,\qquad \tau=-H .
\tag{8}
$$
Equivalently $b=0$ and the momentum annihilates the tangent to the fiber. In space the latter constraint is $\zeta\cdot(iz)=0$ in real coordinates. This quantity is conserved by circle invariance. In local coordinates $(q,\theta)$ the cotangent transformation on this constraint has covector $(p_q,0)$. There $b$ reduces to $w(\tau+H)$, so on its zero level the projected Hamilton equations are the original ones with $dt/ds=w$ for the parameter $s$ of (7). These statements follow also by differentiating in $(q,p_q,y,\eta,t,\tau)$ while keeping the vertical covector zero. Different lifts of one initial value project to the same path by symmetry.

Consider a finite limiting configuration with precisely this pair coincident. As the encounter is approached, $\eta$ has a limit since $d\eta/dt=-\nabla_y W$ is bounded. The constant $\tau$ is finite. The lifted trajectory has $z\to0$ and $|\zeta|^2\to 2k^2\kappa$. Its parameter $s$ cannot run to infinity. In fact $dz/ds=\zeta/k^2$ stays bounded away from zero in norm, while $d\zeta/ds\to0$ by (7). On intervals of length one this contradicts $z\to0$. Thus the smooth system reaches a finite regular point with $\zeta_c\ne0$ and crosses $z=0$ uniquely. At this crossing
$$
z=(s-s_c)\zeta_c/k^2+O((s-s_c)^2),\qquad
t-t_c\sim\frac{|\zeta_c/k^2|^{2k-2}}{2k-1}(s-s_c)^{2k-1}.
\tag{9}
$$
The constraints persist. Homogeneity gives the asserted parity of the outgoing position ray. In the physical coordinates $r$ has order $|t-t_c|^{k/(2k-1)}$ and $|p_q|$ has order $|t-t_c|^{-(k-1)/(2k-1)}$.

Choose regular time sections just before and after an encounter, with small regular intervals about both sections. We call these intervals collars. In the larger phase space the flow is smooth, and both collars are transverse in the sense $dt/ds>0$. The map between these sections is smooth on an open neighborhood of the lifted orbit by the implicit function theorem. No inversion of $t(s)$ at the crossing is needed. On the interior $t$ is still strictly increasing for nearby orbits, since $w\ge0$ and a component of $dz/ds$ is bounded away from zero near the possible zero of $z$. There is at most one such zero after the neighborhood is shrunk. The flow from the first section with parameter $s$ gives smooth tube coordinates by uniqueness and transversality, also off the constraints. We can include the entire compact group orbit of lifts by symmetry. Passing to (8) and taking local sections of the fibers at the ends gives a smooth map in the original variables with a smooth inverse from the reversed construction. At a fixed interior time the configuration, $y$ momentum and lifted trajectory point depend continuously on the launch, by strict monotonicity and continuous dependence of $t(s)$.

A finite chain can be cut into these tubes and regular intervals. This proves the classical assertions of Theorem 1, including openness. It also gives measurable laws at collisions. More explicitly, one uses countably many local neighborhoods and rational regular section times, together with ordinary regular intervals. In each tube a collision at a specified time is the zero set of the continuous lifted position at that time. The existence of one anywhere in a closed subinterval is also measurable, by minimizing its norm. These descriptions suffice for all partitions of launches below.

## 3. The equation on the covering space

We first record estimates ensuring that the lift of the quantum solution has no hidden source at $z=0$. For any $0<\alpha<2$ there is a bound
$$
\int r^{-\alpha}|v|^2\le C_\alpha \|v\|^{2-\alpha}\|\nabla_q v\|^\alpha .
\tag{10}
$$
For $\alpha\ge1$ integrate against $\operatorname{div}_q(qr^{-\alpha})=(d-\alpha)r^{-\alpha}$ in the $d$ normal coordinates, then apply Cauchy–Schwarz. The other weighted integral that occurs is $\int r^{2-2\alpha}|v|^2$, bounded by interpolation between the left side and $\|v\|^2$, with exponent $(2\alpha-2)/\alpha$ on the left side. Rearranging proves (10). For $\alpha<1$ interpolate with $\alpha=1$. The divergence computation starts on smooth compact functions with the inner boundary term tending to zero as $d>\alpha$, and density gives the estimate on $H^1$.

The sum of potentials is infinitesimally form bounded at fixed $h$, proving the assertion on the form domain by the form sum theorem. For $\|\psi\|\le1$ and $\|H_h\psi\|\le C h^{-2m}$, $m\ge0$, the energy identity and (10) give
$$
\|\nabla\psi\|\le C_m(h^{-m-1}+h^{-2/(2-\beta)}).
\tag{11}
$$
Indeed either the energy bound or the potential bound controls at least half the kinetic term. This applies uniformly along the evolution.

Take $\psi(t)=U_h(t)\psi$ with this energy bound. In the encounter neighborhood set $u(t,z,y)=\psi(t,Q(z),y)$. The lift is in $L^2$ locally on every bounded time interval, with norm $O(h^{-A_m})$ for some finite $A_m$ by (6), (10) and (11). Its $z$ gradient is locally square integrable by (5) and (6), as is $\sqrt w\,\nabla_y u$. These assertions follow by smooth approximation in $H^1$ and include the weak $z$ derivative across $z=0$. Put $D=-i\partial$. On the entire neighborhood the lifted distribution solves
$$
\widetilde P u=0,\qquad
\widetilde P=-\frac{h^2}{2k^2}\Delta_z-\kappa
+w(z)\left(hD_t-\frac{h^2}{2}\Delta_y+W(Q(z),y)\right).
\tag{12}
$$
Off the center this is the pullback of $(hD_t+H_h)\psi=0$ multiplied by $w$. The chain rule uses exactly the two differential identities in (5) and is valid also distributionally in the local submersion coordinates. To pass across the center, cut a test function off to zero at $|z|\le\epsilon^2$ and to its original value at $|z|\ge\epsilon$, with transition smooth in $\log|z|$ and derivative bounded by $C/(|z|\,|\log\epsilon|)$. The gradient of this cutoff tends to zero in $L^2$ on bounded sets, even in dimension two. In the weak equation integrate the $z$ Laplacian once by parts. Its cutoff error tends to zero by the gradient bound, and every other term passes directly to the limit for each fixed $h$. This proves (12). In particular a logarithmic singularity with a nonzero source coefficient in the planar lift is excluded by its $H^1$ regularity in $z$. No operator-domain condition at a puncture is imposed after lifting.

## 4. Carrying an observable through the singular time

We prove the expansion locally across one tube of §2. In this section the symbol $b$ is (7). It is the exact Weyl symbol of $\widetilde P$ on full space-time, since $w$ is independent of $t,y$. We denote the Hamilton derivative by $X_b$ with position velocity $\partial_\xi b$ for phase coordinates $(x,\xi)$. We use ordinary compact Weyl calculus for smooth coefficients only. We spell out how it is localized and how the two ends of the calculation are interpreted.

### Regular intervals

For a compact regular phase symbol $a$ write $C_h(a)$ for its Weyl operator cut off on both sides by a smooth compact position cutoff in the regular set, identically one near the spatial projection of the support. The error relative to uncut Weyl quantization is $O(h^\infty)$ in operator norm. Indeed the kernel is rapidly decreasing in the difference variable divided by $h$, by integration by parts in momentum. A cutoff error requires this difference to be bounded below when the midpoint meets the symbol support. For products with $H_h$, act on the cut kernel first, so these differentiations involve only smooth coefficients. In particular
$$
\|H_h C_h(a)\|+\|H_h C_h(a)^*\|=O(1).
\tag{13}
$$
The same convention of spatial localization applies to smooth space-time operators inside a tube, with cutoffs in all base coordinates.

We recall the local calculation. For a smooth real Weyl symbol $p$ polynomial of degree at most two in momentum, and $a$ compact, the symbol of $(i/h)[p^w,a^w]$ through order $2M-2$ is
$$
X_p a+\sum_{j=1}^{M-1}h^{2j} L_j(p,a).
\tag{14}
$$
Here $L_j$ is the coefficient obtained by antisymmetrizing the Weyl product, namely applying the $(2j+1)$st power of
$\partial_\xi\cdot\partial_{x'}-\partial_x\cdot\partial_{\xi'}$
to $p(x,\xi)a(x',\xi')$, restricting to equal arguments and multiplying by $(-1)^j/(2^{2j}(2j+1)!)$. The local operator remainder is $O(h^{2M})$. This expansion follows by acting with the differential operator at either end of the Weyl kernel, Taylor expanding its coefficients about the midpoint, and integrating powers of the difference by parts in momentum. The remainders are bounded by the Schur test using rapid decrease in the difference divided by $h$, keeping one extra order before dividing by $h$. This argument works with smooth bounded coefficients on a larger compact neighborhood and the cutoffs just described. It also gives the symmetric product $(p^wa^w+a^wp^w)/2$ with only even powers, starting at $pa$, by retaining the even Taylor terms. We use these local formulas with compactly supported kernels on both sides of an identity.

On a regular time interval a compact symbol can therefore be moved along its flow, to every fixed order in even powers of $h$. Move the leading symbol by the classical flow. Solve successively the inhomogeneous transport equations canceling (14) against the time derivative, with zero initial values for the corrections. These are integrations on the same orbits because each $L_j$ is local. On a compact regular tube all symbols and derivatives are bounded and supports stay compact. Integrating the residual Heisenberg equation gives an $O(h^{2M})$ norm error by unitarity. It suffices to differentiate on the operator domain, where (13) justifies the calculation, and then use density. The procedure works in either time direction.

### A space-time commutator

Let $t_-,t_+$ be the regular end sections with $t_-<t_+$. Include slightly larger regular collars so these sections are in the interior of the time interval. Start with a compact real symbol $a_-$ on a small ordinary phase neighborhood at $t_-$. Extend its lift from (8) to a smooth compact invariant symbol on the larger phase section there. To do this, use local coordinates transverse to (8) at the regular section, extend with a cutoff equal to one nearby and average over $G$. The section support is chosen inside the open tube, which is possible by compactness of the fibers. The extension can be chosen to meet the constraint only over the given small phase neighborhood. Transport it by $X_b$ throughout the tube to obtain $B_0$. Off the constraint the same smooth flow and sections are available. Set recursively
$$
X_b B_j=-\sum_{l=1}^j L_l(b,B_{j-l}),\qquad
B_j|_{t_-}=0\quad(j\ge1).
\tag{15}
$$
These equations have smooth solutions by integration in $s$ in the tube coordinates of §2. All are supported away from its lateral boundary, by the support property of (14). They are invariant under $G$ since its action on $z$ is orthogonal. In particular the construction never divides by $w$ at a collision.

Choose a smooth function $\rho(t)$ rising from zero to one in the first collar and falling back to zero in the second. Use the compact symbol
$$
B=\rho(t)\sum_{j=0}^{M-1}h^{2j} B_j
$$
extended by zero outside the tube. In (14) for $\widetilde P$ and $B^w$ the leading term is $w\rho' B_0$. All the remaining coefficients through order $2M-2$ are supported in the regular collars, since every term not differentiating $\rho$ vanishes by (15). The kernel may be cut on both sides within the region of validity of (12), identically one on a neighborhood of the base projection of the symbol support. Pair this commutator with $u$. Its expectation is exactly zero by (12) and formal self-adjointness, since the cut operator and its adjoint are smoothing with compactly supported kernels. The remainder in the resulting equality costs at most
$$
O(h^{2M-2A_m})
\tag{16}
$$
by §3. We take $M>m+A_m$ for the target order $2m$. The collar symbols can themselves be cut on both sides inside their regular neighborhoods, by the same rapid decrease, with negligible error even against the polynomial norm of $u$. There $\|u\|_{L^2}$ is uniformly bounded by (6) and unitarity. Thus all terms of order $2m$ or higher in the collars can be dropped. We next reduce the remaining identity to ordinary observations at $t_\pm$.

## 5. Returning to ordinary observations

There are two changes of test. Keeping track of both explains why there is no gain or loss factor at an encounter.

### Removing the fiber

In a regular collar, a compact space-time symbol $A(t,z,y,\tau,\zeta,\eta)$ tested on $u$ gives an ordinary space-time Weyl expansion on $\psi$, to arbitrary order in even powers with a bounded quadratic-form remainder. Its principal symbol is
$$
\frac{c}{w}\int A(t,z,y,\tau,DQ(z)^\top p_q,\eta)\,d\theta .
\tag{17}
$$
Every coefficient uses only finite jets on this same set of zero vertical momentum.

Here are kernel details. Use a partition of the midpoint support in regular coordinate charts, and cut the difference off symmetrically close to the diagonal, with errors $O(h^\infty)$ after spatial localization. In a chart transform $z=Z(q,\theta)$ using a local section and the group parameter. In the planar case the chart has a fixed sheet and no continuous $\theta$ coordinate. Denote the complete change of base coordinates by $X$, with identity action on $t,y$. For midpoint $v$ and difference $d$ in the new chart, write
$$
X(v+d/2)-X(v-d/2)=L(v,d)d,\qquad
L(v,d)=\int_{-1/2}^{1/2} DX(v+sd)\,ds .
$$
The matrix is invertible on the chosen support and even in $d$. Change the covector in the phase by $L(v,d)^\top$. The amplitude now contains the Jacobians from the two base points divided by $|\det L(v,d)|$, the original symbol evaluated at the old midpoint and transformed covector, and the symmetric cutoffs. It is even in $d$. Taylor expansion through degree $2m-1$ therefore gives an even Weyl expansion, by moving each power of $d$ onto momentum derivatives in the Fourier kernel. The integrated absolute kernel error is $O(h^{2m})$ in either variable by the Schur estimate, since $|d|^{2m}$ multiplies a kernel rapidly decreasing on scale $h$.

The two copies of $\psi$ in the pairing are independent of the fiber variables. Thus integration in their angular difference gives vertical covector zero by Fourier inversion, and the angular midpoint is integrated. This step can be done on full chart coordinates after the expansion. Insert cutoffs equal to one near the remaining midpoint supports, then discard the far difference tails by rapid decrease. For a circle chart all angular midpoint supports lie strictly inside the chart. At $d=0$ the net base Jacobian is $|\det DX(v)|$, and the old covector equals $DQ^\top p_q$ in the $z$ variables. Summing the charts and applying (6) proves (17) and the support claim. All errors apply on bounded time intervals containing the collar. Kernels in the time difference can likewise have their distant tails removed since $\|\psi(t)\|\le1$ at every time.

### Removing the time covector

For a compact ordinary space-time symbol $a(t,x,\tau,p)$ supported off the collisions, define
$$
\widehat a(t,v,x,p)=\frac1{2\pi}\int e^{iv\tau}a(t,x,\tau,p)\,d\tau .
$$
The quadratic form of its space-time Weyl operator on the exact solution equals
$$
\int dt\,dv\,\left\langle\psi(t),
e^{ivH_h/2} C_h(\widehat a(t,v)) e^{ivH_h/2}\psi(t)\right\rangle
\tag{18}
$$
up to $O(h^\infty)$ from ordinary spatial localization. Indeed the time arguments in the kernel are $t+hv/2$ and $t-hv/2$. With inner products linear in the second entry, both exponentials in (18) have the same sign. The Fourier transform decays rapidly in $v$ with every fixed spatial symbol seminorm. Thus one can extend to all time differences using unitarity.

For fixed $t,v$ replace the two exponential arguments $v$ by a variable $l$ ranging from zero to $v$. The middle operator with these exponentials solves the equation $D'(l)=i(H_h D(l)+D(l)H_h)/2$. In its even Weyl expansion the leading symbol is
$$
e^{ilH(x,p)}\widehat a(t,v,x,p).
$$
Indeed use the symmetric product from §4. Each subsequent symbol solves a scalar inhomogeneous equation with generator $iH(x,p)$ and right side given by finite spatial derivatives of earlier symbols. With zero initial data it is $e^{ilH}$ times a polynomial in $l$ applied by differential operators to $\widehat a$. The supports remain compact in the original regular set. Cutting the operators in position as in (13) and substituting into the equation gives, through order $2m-2$, a residual bounded by
$$
C_L h^{2m}(1+|l|)^J(1+|v|)^{-L}
$$
for some fixed $J$ and every $L$. This follows from (14)'s symmetric version and polynomial growth of derivatives of $e^{ilH}$ on the compact support. The error after integration up to $l=v$ is bounded by the integral of this norm since both exact exponentials are unitary. One may prove this Duhamel estimate on a dense operator domain and extend as in §4. Choose $L>J+2$ to integrate the errors in (18).

Consequently (18) has an expansion as instantaneous observations integrated in $t$, with principal spatial symbol
$$
a(t,x,-H(x,p),p)
\tag{19}
$$
and higher terms depending only on derivatives there. This follows by Fourier inversion, including derivatives corresponding to the polynomial in $v$. In particular all support constraints in (17) and (19) are local, even though the original spectral evolution was unrestricted.

### Matching the ends

Apply (17) and (19) to the collar terms of §4. For the leading term $w\rho' B_0$, the factor $w$ cancels the denominator in (17). The group average leaves the invariant value, and (19) imposes the remaining condition in (8). Thus the test at each collar time is $c\rho'$ times the classical transport of $a_-$ there. Higher coefficients are supported near the same transported regular tube. Use the regular-interval calculation of §4 to move each collar test to its corresponding end section and integrate in $t$. Since $\int\rho'$ is $+1$ and $-1$ on the respective collars, dividing by $c$ gives an equality of endpoint expectations up to $O(h^{2m})$, with respective operators
$$
\begin{aligned}
A_-&=C_h(a_-)+\sum_{j=1}^{m-1}h^{2j}C_h(a^-_{2j}),\\
A_+&=C_h(a_-\circ F_{t_--t_+})+\sum_{j=1}^{m-1}h^{2j}C_h(a^+_{2j}) .
\end{aligned}
\tag{20}
$$
The symbols are smooth compact tests within the endpoint neighborhoods. Those neighborhoods can be taken inside slightly larger open sets joined by the same tube. The statement holds for real symbols with self-adjoint representatives, by taking symmetric parts. The estimates are uniform over unit initial vectors with $\|H_h\psi\|\le h^{-2m}$.

Let $\Pi_h$ be the spectral projection of $H_h$ on $[-h^{-2m},h^{-2m}]$. By (13), $\|(1-\Pi_h)A_\pm\|+\|A_\pm(1-\Pi_h)\|=O(h^{2m})$. Since $\Pi_h$ commutes with the evolution, the estimate on the truncated subspace therefore implies the full operator-norm equality
$$
A_-=U_h(t_+-t_-)^* A_+ U_h(t_+-t_-)+O(h^{2m}).
\tag{21}
$$
This explains the use of polynomial energy bounds in the lifted calculation without any final energy hypothesis.

For a specified final test choose $a_-$ to give it at leading order in (20). Correct the unwanted order-two final test by subtracting $h^2$ times the corresponding relation for that test, and continue up to order $2m-2$. At any fixed order all extensions can be supported in the tube, since the support of each new coefficient on the constraints is compact there. Equivalently one may start with a finite nested collection of endpoint neighborhoods. Real and imaginary parts give the complex formula. For a chain, cover the compact final support by finitely many such itineraries, use a smooth partition of unity there, and apply the resulting formula in reverse chronological order interspersed with regular transport. Compact supports and the finite number of steps control every remainder. Reversal of the tube gives the negative-time result. The final regular collar permits a short, smoothly varying ordinary time change, proving local uniformity. Removing the endpoint cutoffs by §4 proves (2).

## 6. Probability at the collision

Use normalized Gaussian coherent states of width $\sqrt h$, with measure $dx\,dp/(2\pi h)^n$ in $n$ configuration dimensions. The Husimi law is the squared norm of coherent-state analysis, summed over components of a purification of the state. Such a purification is given by normalized eigenvectors of the density operator weighted by square roots of their eigenvalues, with the component index in $\ell^2$. All scalar estimates apply unchanged to it. For a smooth compact test, Gaussian smoothing of its Weyl symbol gives the Husimi observable, differing in norm by $O(h)$. The same is true for smooth tests independent of a group of variables with bounded derivatives as used below. Husimi position and momentum marginals are Gaussian convolutions of the spectral laws of $x$ and $hD_x$. Thus the limits of these marginals also give the ordinary laws, since continuous tests on the one-point compactification are uniformly continuous on Euclidean space.

First, if the limiting initial law is entirely on $\mathcal D_t$, (2) gives the transported law when tested on compact subsets of $\mathcal D_{-t}$. The local uniformity permits $t_h\to t$. This accounts for all the mass, so it gives ordinary weak convergence. In particular it applies even if many trajectories have already crossed a binary collision.

### Localization for general probability laws

We describe the splitting of a state by measurable sets of initial conditions. Write $W_h$ for the coherent-state isometry, $\Psi_h$ for the purified vector at time zero. Couple its initial Husimi law to $\mu$ by a pair $(Z_h,Z)$ with $|Z_h-Z|\to0$ in probability, possible by weak convergence. For $f\in L^2(\mu)$ use
$$
I_h f=W_h^*\big(\mathbb E[f(Z)\mid Z_h=\cdot]\,W_h\Psi_h\big).
$$
This is linear, $I_h1=\Psi_h$, and conditional Jensen gives $\|I_h f\|\le\|f\|_{L^2(\mu)}$. The Husimi laws of these vectors converge to $|f|^2\mu$. In fact for smooth compact $f$ the coupling lets us replace the conditional expectation by $f(Z_h)$ in norm. The commutator of $W_h W_h^*$ with $f$ has kernel bounded by $\|\nabla f\|_\infty|z-z'|\exp(-|z-z'|^2/(4h))$, of operator norm $O(\sqrt h)$ by the Schur test. Since $W_h W_h^*$ fixes $W_h\Psi_h$ this proves the assertion for smooth $f$. Density and contraction give it for all $f$.

We may therefore isolate normalized pieces of the initial law, neglecting sets of arbitrarily small measure at a cost in norm at most the square root of that measure. At the observation time, if two pieces have limiting laws supported on disjoint measurable sets, their cross terms vanish for bounded continuous tests. This follows by Cauchy–Schwarz on the coherent-state side, separating the two limiting laws by continuous cutoffs up to arbitrarily small mass. For pieces both tending entirely to the same point, any continuous test may instead be replaced by its value there in cross terms, again by Cauchy–Schwarz. The resulting inner product is unchanged by evolution and tends to zero for disjoint initial pieces by the norm convergence for $I_h$ and polarization.

### Slow variables

Consider first probability one on a compact set of launches with a collision of the chosen pair at $t$. By localization we may work in a single final encounter neighborhood of §2 and choose a common preceding regular interval $(t-\epsilon,t)$. Indeed each launch has such a neighborhood, and for nearby launches the lift has at most one zero on the final tube. Those also colliding at $t$ have no earlier zero there. A countable cover, disjoint partition and compact approximation give the reduction. When different pieces collide in the same pair at the same time, their final slow variables need not separate them by position. To avoid using such separation, take any finite union of the compact pieces. It still has a common preceding regular interval, and the limiting encounter configurations stay a positive distance from every *other* collision plane. The following argument works directly on that union, using finitely many regular charts in $y$ if needed.

For this compact initial set we can assume
$$
\|H_h\psi\|\le C .
\tag{22}
$$
Indeed start with $C_h(a)\Psi_h$ for a smooth regular compact $a=1$ near that set. This changes the initial vector by $o(1)$ in norm by the coherent-state estimate, and (13) gives (22). Unitarity preserves both conclusions. Scalar products below refer to the solution $\psi(s)$ so obtained.

Take smooth compact $\chi(q)$ equal to one near $q=0$ and smooth compact $a(y,\eta)$ with end cutoffs for $C_h^y(a)$ in the $y$ positions. Use supports in a product region where (4) holds. The functions
$$
s\longmapsto\langle\psi(s),\chi(q) C_h^y(a)\psi(s)\rangle
\tag{23}
$$
are equicontinuous, with derivative bounded independently of $h$. To see this, commute with (4) in the form sense. The pair potential commutes exactly. The $y$ kinetic commutator divided by $h$ is bounded by compact calculus, and the smooth $W$ commutator is bounded after division by $h$ by the difference of its values on the two sides of the $y$ kernel. This difference is $O(|y-y'|)$ after a smooth local extension. The $q$ kinetic commutator contains $\nabla\chi\cdot h\nabla_q$ and $h\Delta\chi$ times bounded factors. On the support of the first term all pairs are separated. A smooth compact spatial cutoff $b$ there satisfies
$$
\tfrac12\|h\nabla(b\psi)\|^2
=\operatorname{Re}\langle H_h\psi,b^2\psi\rangle
-\langle b\psi,V b\psi\rangle+\tfrac12h^2\|(\nabla b)\psi\|^2
$$
for real $b$, where $V$ is the total potential. This is uniformly bounded by (22). These form calculations are justified since the localized operator and its adjoint preserve $H^1$, and the solution is differentiable in norm. If the remaining coordinate space has dimension zero, omit $C_h^y(a)$ and use the scalar one.

At each fixed $s<t$ sufficiently near $t$, the regular observation argument gives the limit of (23). The classical integrand tends as $s\uparrow t$ to $a(y_c,\eta_c)$. Equicontinuity gives the same limit at $t_h\to t$. Gaussian smoothing converts this to the joint Husimi test $\chi(q)a(y,\eta)$. These tests imply convergence to the full prescribed law of $(q,y,\eta)$. Indeed one may take $\chi$ supported arbitrarily close to zero and $a$ between zero and one, equal to one on the compact set of limiting $(y_c,\eta_c)$, still supported inside the isolated-pair region for small $q$. Their product has limiting integral one. This gives concentration at $q=0$ and tightness in the remaining variables, and arbitrary smooth $a$ there determine the limiting measure.

### The relative momentum

We next exclude bounded momenta. It is not enough that the energy be bounded, since both signs in the energy can be large. Let $G=g(hD_x)$ for a fixed compact smooth momentum cutoff $g$. Take $\chi_\delta(q)=\chi_1(q/\delta)$ between zero and one, equal to one near zero and supported on $r<2\delta$, and choose $\xi(y)$ smooth compact and identically one near all the limiting $y_c$. Choose $\delta$ small enough that all other pairs are separated on the product support. At observation time $t_h$ test $H_h\psi$ against
$$
v=r^\beta\chi_\delta(q)\xi(y)G\psi .
$$
This is in the form domain since $\beta\ge1$ in the positive results. The pairing and the contribution of the bounded $W$ are $O(\delta^\beta)$ by (22). The pair potential term equals $-\kappa\langle\psi,\chi_\delta\xi G\psi\rangle$. Integrate the kinetic term onto the product defining $v$. Two derivatives on $G\psi$ cost $O(\delta^\beta)$ after the $h^2$ factor. One derivative on the spatial multiplier costs $O_\delta(h)$, and the only potentially unbounded second derivative is $O_\delta(r^{\beta-2})$. Its contribution is at most
$$
C_\delta h^2
\|r^{-(2-\beta)/2}\psi\|\,\|r^{-(2-\beta)/2}G\psi\|
\le C'_\delta h^2 h^{-1} h^{-(2-\beta)/2}
=C'_\delta h^{\beta/2}.
\tag{24}
$$
Here (10) and (11) with $m=0$ give the first norm bound, while $\|\nabla G\psi\|\le C_g/h$ gives the second. One can first replace $r^\beta$ by $(r^2+\varepsilon^2)^{\beta/2}$. The bound for its second derivatives by $C r^{\beta-2}$ and (10) justify the limit at each fixed $h$. Thus
$$
\kappa |\langle\psi,\chi_\delta\xi G\psi\rangle|
\le C\delta^\beta+o_\delta(1)
$$
where the last term tends to zero with $h$ for fixed $\delta$. The slow-variable result gives $\|(1-\chi_\delta\xi)\psi\|\to0$. Letting $\delta\downarrow0$ now shows that every compact momentum test vanishes in the limit. Since $\eta$ is tight, $|p_q|\to\infty$ in probability. This proves (3), including observation times approaching the encounter from either side.

### Combining the laws

For the entire subgroup colliding in a specified pair, exhaust the law to arbitrary accuracy by finite unions of compact pieces as above. Contraction and unitarity prove the same limit without compactness. Now split into the regular subgroup and one subgroup for each possible colliding pair. The limiting laws are mutually singular in configuration by the isolated-pair hypothesis. The cross-term argument completes Theorem 2.

For the corollary, separate the additional launches by a rational regular time strictly after the last encounter and before the explosion, using a countable partition and truncating its tail in norm. At each chosen time the corresponding law propagates by Theorem 2 to an ordinary probability on the regular set. Theorem 1.1 of the cited preprint, applied from that time forward, sends it to $(\infty,\infty)$ at the required $t_h$. The pieces reaching that same point combine by preservation of their inner products, as explained above. The remaining pieces are disjoint from it in position. This proves the conditional extension.

## 7. Two preparations when the exponent misses the list

Consider a centered planar pair with potential $-\kappa r^{-\beta}$, now with arbitrary $0<\beta<2$. Set $\lambda=2/(2-\beta)$, which need not be integral. Start at $(R,0)$ with zero total energy, inward radial velocity and nonzero signed angular momentum $L$ of small magnitude. As $L\to0$ from either side, the initial phase point tends to the same radial launch. The radial collision would take time
$$
t_c=\frac{R^{1+\beta/2}}{\sqrt{2\kappa}(1+\beta/2)} .
$$
For $L\ne0$ the turning radius is $r_*=(L^2/(2\kappa))^{1/(2-\beta)}$. The angle swept from $R$ to the turn, in absolute value, is
$$
\int_1^{R/r_*}\frac{du}{u\sqrt{u^{2-\beta}-1}}
=\lambda\arccos((r_*/R)^{1/\lambda}) .
\tag{25}
$$
This follows from $\dot\theta=L/r^2$ and the radial energy identity, then the substitution $v=u^{-1/\lambda}$. The outward leg contributes the same angle. The time to turn is
$$
\frac1{\sqrt{2\kappa}}\int_{r_*}^R
\frac{r^{\beta/2}\,dr}{\sqrt{1-(r_*/r)^{2-\beta}}}\longrightarrow t_c .
$$
Indeed the integral through $2r_*$ is $O(r_*^{1+\beta/2})$ by scaling and the remaining part converges by domination.

The return to radius $R$ is therefore at a time tending to $2t_c$, with angle tending to $\operatorname{sgn}(L)\lambda\pi$ and velocity tending to the outward radial velocity at that angle. Smooth motion uniformly near radius $R$ gives the same limits at the *fixed* time $2t_c$. The two limiting positions have distance
$$
2R|\sin(\pi\lambda)|.
\tag{26}
$$
It is strictly positive exactly when $\lambda$ is nonintegral.

For each fixed pair of angular momenta $\pm L$ the trajectories are entirely regular through this time. Take coherent states at those initial points. Their measures converge at $2t_c$ to the classical outcomes by the ordinary compact regular calculation of §4, valid for every $\beta$ on these tubes. For a sequence $L_j\downarrow0$, choose a common $h_j\downarrow0$ for both signs making the initial and final probability laws within $1/j$ of their corresponding point masses in a metric for weak convergence. This gives Theorem 3. No estimate uniform in a shrinking classical turning radius is being assumed.

For example the separation divided by $R$ is $2$ at $\beta=2/3$, zero at $\beta=1$, $2$ at $\beta=6/5$, and zero at $\beta=4/3$. Vanishing separation on this particular comparison would by itself prove no quantum continuation rule. Theorems 1 and 2 supply that direction for all the integer values of $\lambda$.

## 8. Scope and reproducibility

The expansion compares ordinary tests with ordinary tests across an encounter. There is no claim of a uniform error as the supports of such tests approach the singular set. At the collision we use a different argument, giving probability limits without an operator expansion there. In particular the result does not identify a universal angular law or a magnification scale for the divergent momentum. It treats attraction with the given self-adjoint form and a finite sequence of isolated pairs.

The criterion (26) is a sharp obstruction for a law determined solely by the limiting phase probability. It does not preclude analysis using angular-momentum distributions at finer scales. Only the corollary for a subsequent escape uses a theorem from the December 2026 preprint.

Run **python3 check.py** with Python 3.10 or later. The code verifies (5) and 140 polynomial pullback Laplacians exactly for planar $k=2,\ldots,8$ and the spatial map. In 108 further rational comparisons it builds differential operators directly by midpoint ordering and checks the symmetric and antisymmetric Weyl expansions on monomials. Another 32 numerical checks use translated Gaussian time symbols in (18) with different left and right spectral energies, testing the signs and average in the reduction.

An independent orbit check uses the ordinary Binet equation for $u=r_*/r$ as a function of angle measured from the turn. With $R=1$, $\kappa=1/2$ and $L>0$, the equation is $u''+u=(\beta/2)u^{\beta-1}$. For conditioning, set $v=u'/u^{\beta/2}$ and use the energy identity $v^2+u^{2-\beta}=1$. We integrate
$$
u'=v u^{\beta/2},\qquad v'=(\beta/2-1)u^{1-\beta/2},\qquad
t'=(r_*/u)^2/L
$$
from $(u,v,t)=(1,0,0)$ until $u=r_*$. Reflecting the legs gives the separation of the two return positions for $\pm L$. This measurement is made at the common finite-$L$ return time. Section 7 proves the equivalent limiting result at the fixed time $2t_c$.

| Power $\beta$ | $L=0.1$ | $L=0.01$ | $L=0.001$ | Limiting separation |
|---:|---:|---:|---:|---:|
| $2/3$ | 1.910376 | 1.999100 | 1.999991 | 2 |
| $1$ | 0.780070 | 0.079980 | 0.008000 | 0 |
| $6/5$ | 1.754362 | 1.997500 | 1.999975 | 2 |
| $4/3$ | 1.130943 | 0.119930 | 0.012000 | 0 |

The orbit and Fourier checks are numerical diagnostics. They do not bound the quantum error. Run `uv run --python 3.12 challenge.py` to repeat the separate cubic-kernel and moving three-body tests in the review. From the repository root `lean formal/Rebound.lean` proves rational identities for the radii, differential metrics and vertical constraint, and a general finite coefficient elimination lemma for (20)–(21). The analytic transport and probability arguments remain paper proofs.
