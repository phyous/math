## Abstract

Which quantum energy spectra can accompany a given distribution of initial conditions for Newtonian motions that escape to infinity in finite time? We characterize every possible limiting spectrum on the scale of Planck's constant. Disintegrate the classical law by trajectory and time remaining until escape. The spectral limits are mixtures of squared Fourier amplitudes, with a separate bound on intensity along each trajectory. Every allowed limit can be realized by pure states. This gives the sharp energy variance for a prescribed initial law and the optimal mass in a narrow energy window. Two ensembles can have identical explosion times, energies and pair separations while one admits a sharp spectral peak and the other loses all its mass from every window of width proportional to Planck's constant. We give the needed fixed-time escape argument by adapting the virial method of the December 2026 preprint on Newtonian explosions in the semiclassical limit.

## 1. The physical question

Write $h=\hbar$. In the classical Newtonian problem the diameter of a system can diverge at a finite time without a collision. The quantum evolution remains unitary. How narrowly can the energy of such a state be prepared if its initial classical distribution is specified?

The starting point is [OpenAI, *Newtonian explosions and superlinear escape in the semiclassical limit*](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf), dated December 29 and released December 31, 2026. We call it the propagation paper below. Its Corollary 9.1 bounds the Fourier transform of the narrow-window spectrum by the overlap of the lifetime law with its translate. Its Theorem 9.4 already proves that finite limiting lower energy width in units of $h$ forces the finite-lifetime marginal to have a density whose square root, extended by zero, is in $H^1$ with derivative norm at most that width. It derives the sharp interval bound $\pi/L$ in these units, including one-orbit pure-state attainment. The question here is which full spectra are possible after fixing the entire initial law.

Here we retain the entire initial law. The distinction matters even on a single energy shell. A smooth lifetime density can result either from spreading a state along one trajectory or from picking just one point on each of many trajectories. Only the former permits energy concentration at scale $h$ in this comparison. We prove a necessary and sufficient spectral representation, including partial loss of spectral mass, and construct pure states reaching every allowed law.

### Assumptions and dependence

Take $N\ge2$ positive masses in physical dimension two or three. In mass-weighted laboratory or centered orthonormal coordinates let
$$
H(x,p)=|p|^2/2+V(x),\qquad
V(x)=-\sum_{i<j}Gm_i m_j/|q_i(x)-q_j(x)|,\qquad G>0 ,
$$
where $q_i$ are the physical position maps. Let $H_h=-h^2\Delta/2+V$ be the self-adjoint form sum on the full configuration space $\mathbb R^n$, as in the propagation paper, Lemma 2.1. Let $\Omega$ be phase space with all collision configurations removed. Denote the ordinary classical flow by $\Phi_t$. Each orbit stops at its first singularity in each time direction. Write $T,T_-$ for its remaining forward and backward lifetimes.

Fix a probability $\mu$ on $\Omega$ carried by points of energy $E$ with $0<T<\infty$ at which the motion ends in a forward explosion. By this we mean that its diameter tends to infinity as time increases to $T$. We impose no absolute continuity on $\mu$. No backward hypothesis is needed.


Consider density operators $\rho_h$ with initial Husimi laws tending weakly to $\mu$. The Husimi law is the joint probability of the usual Gaussian coherent-state measurement. At a sequence of real centers $E_h$ with $E_h\to E$ we ask about the spectral probability law of
$$
(H_h-E_h)/h .
$$
A vague limit tests continuous compactly supported functions of this variable. It can have mass less than one.

We need the following special case of Theorem 1.1 of the propagation paper. For a probability supported on the launches above, the initial Husimi limit propagates at any fixed $a\ge0$ by $\Phi_a$ on $\{T>a\}$, with the remaining probability escaping every compact set. This applies also to any normalized subfamily with a weak initial limit on these launches. The needed statement is about forward measurements at fixed times. No quantitative rate at the singularity is used. Appendix A proves this part using the virial method of §7 of that paper. The existence of examples requires only one exploding orbit, available for instance from [Xue's planar four-body construction](https://arxiv.org/abs/1409.0048). The new positive-volume results are unnecessary for the proof.

## 2. The joint classification

### A label for each classical trajectory

Use remaining lifetime $s=T(z)$ as the time coordinate. Its range along a maximal trajectory is $(0,\ell)$ with $\ell=T+T_-$. The range is half-infinite if $T_-=\infty$. Fix an enumeration of the positive rationals. Let $\theta$ be the first in the enumeration with $\theta<\ell$, and let
$$
y=\Phi_{s-\theta}z,\qquad z=z_y(s)=\Phi_{\theta-s}y .
$$
Thus $T(y)=\theta$. Flowing forward by $a<s$ leaves the label $y$ unchanged and replaces $s$ by $s-a$. These are Borel coordinates. The flow has open domain and continuous evaluation there, the lifetimes are lower semicontinuous, and the explosion condition can be tested by countably many radius and time bounds on the continuous orbit. The representative points are the Borel subset satisfying $T(y)=\theta(\ell(y))$ in the explosive set.

Disintegrate
$$
\mu(dy\,ds)=\pi(dy)\,\mu_y(ds).
$$
Here $\pi$ is the law of the representative, and $\mu_y$ a conditional probability on $(0,\ell(y))$, extended by zero to $\mathbb R$. Use the unitary Fourier transform
$$
\mathcal F u(\xi)=(2\pi)^{-1/2}\int_{\mathbb R} e^{i\xi s}u(s)\,ds,
\tag{1}
$$
understood in $L^2$. The plus sign reflects decreasing remaining lifetime.


**Theorem 1.** For any prescribed $E_h\to E$, the set of possible vague spectral limits consists exactly of the measures
$$
\boxed{\quad
\sigma(d\xi)=\int \sum_j|\mathcal F u_{yj}(\xi)|^2\,\pi(dy)\,d\xi,\qquad
\sum_j |u_{yj}(s)|^2\,ds\le\mu_y(ds)\quad\text{for }\pi\text{-almost every }y .
\quad}
\tag{2}
$$
The functions are a countable family of measurable $L^2(\mathbb R)$ fields in $y$. Every such measure is realized along the full limit $h\downarrow0$ by pure states. In particular the same classification holds for pure and mixed preparations.

Thus the largest total mass that can remain on the rescaled line is
$$
\int \mu_y^{\rm ac}(\mathbb R)\,\pi(dy)
\tag{3}
$$
with the absolutely continuous part taken with respect to time on each trajectory. Indeed take a single amplitude equal to the square root of each conditional density. A jointly measurable density is obtained by differentiating the conditional measures on shrinking intervals. Formula (3) may vanish even if the unconditioned lifetime law is smooth.

**Theorem 2 (sharp standard deviation).** Define
$$
\mathcal D(\mu)^2=
\int\!\!\int_{\mathbb R} |(\sqrt{f_y})'(s)|^2\,ds\,\pi(dy),
\qquad \mu_y(ds)=f_y(s)\,ds .
\tag{4}
$$
Use the value $+\infty$ unless the displayed density condition and $\sqrt{f_y}\in H^1(\mathbb R)$ hold almost surely, with zero extension outside the available time interval. Then for the energy standard deviation $\Delta_h$,
$$
\liminf_{h\to0}\Delta_h/h\ \ge\ \mathcal D(\mu).
\tag{5}
$$
When finite, this is attained in the limit by pure states. The derivative in (4) acts along one classical motion. Taking a derivative after mixing the trajectories can discard information.

With the translation Fisher information $I(f)=4\|(\sqrt f)'\|_2^2$, equation (4) is one quarter of the average conditional Fisher information. Mixing can lower it by the ordinary norm contraction applied to $(\sqrt{f_y(s)})_y$ in $L^2(\pi)$. This has the form of the [Braunstein–Caves information inequality](https://doi.org/10.1103/PhysRevLett.72.3439). For the limiting lower bound one could also retain the trajectory label in the positive matrix argument of Corollary 9.1 in the propagation paper and apply the difference quotients of its Theorem 9.4 in $L^2(d\pi\,ds)$. Our purpose in deriving (5) from (2) is to treat necessity and attainability within the spectral classification.

The overlap estimates of the propagation paper already imply lifetime-based bounds. Our proof first constructs a positive operator for each trajectory separately. Its time diagonal is dominated by the conditional law, and its frequency diagonal contributes to the spectrum. Conversely we build pure states that reproduce both diagonals, with no choice of the prescribed energy centers left to the construction.


## 3. Localizing initial states

Use inner products linear in their second argument. Purify $\rho_h$ to a unit vector $\Psi_h\in\mathcal H=L^2(\mathbb R^n;\ell^2)$ by using its orthonormal eigenvectors weighted by the square roots of their eigenvalues. Scalar operators act on each component. Write
$$
V_h(a)=e^{-ia(H_h-E_h)/h}.
$$
Let $W_h$ be coherent-state analysis with normalized Gaussian windows of width $\sqrt h$ and phase measure $dz/(2\pi h)^n$, so $W_h$ is an isometry. Its squared pointwise norm on a vector gives the Husimi density. Put $\operatorname{AW}_h(b)=W_h^* b W_h$.

We will need many measurable cuts of a launch law, including cuts by lifetime. Applying such indicators directly to the measured locations would require unjustified continuity properties.

**Lemma 3.** There are linear contractions $I_h:L^2(\mu)\to\mathcal H$ with $I_h1=\Psi_h$ such that the Husimi measures of $I_h f$ converge to $|f|^2\mu$ for every $f\in L^2(\mu)$.

**Proof.** Couple the initial Husimi law and $\mu$ by $(Z_h,Z)$ with $|Z_h-Z|\to0$ in probability, possible by weak convergence on Euclidean space. Set
$$
I_h f=W_h^*\big(\mathbb E[f(Z)\mid Z_h=\cdot]\,W_h\Psi_h\big).
$$
The contraction follows from conditional Jensen and the isometry. For smooth compactly supported $f$ this differs from $\operatorname{AW}_h(f)\Psi_h$ by $o(1)$ in norm by the coupling. Also
$$
\|W_h\operatorname{AW}_h(f)\Psi_h-f W_h\Psi_h\|\to0 .
$$
Indeed $W_h W_h^*$ fixes $W_h\Psi_h$, and the commutator with multiplication by $f$ has kernel bounded in modulus by
$\|\nabla f\|_\infty |z-z'|\exp(-|z-z'|^2/(4h))$ from the Gaussian overlap. Its integral in either variable against phase measure is $O(\sqrt h)$, giving the norm bound by the Schur test. This proves convergence of the weighted measurements for smooth $f$. Approximate any $L^2(\mu)$ function by smooth ones, using contraction and Cauchy–Schwarz to bound the total variation error of the quadratic measures. This proves the lemma.

**Separation rule.** If the two finite measures $|f|^2\mu$ and the forward propagation of $|g|^2\mu$ at $a\ge0$ are mutually singular, including the escaped part at infinity, then
$$
\langle I_h f,V_h(a)I_h g\rangle\longrightarrow0 .
\tag{6}
$$
This follows by Lemma 3 and the propagation input. Indeed choose a continuous cutoff separating the two limiting laws up to arbitrarily small mass, apply it and its complement in the coherent-state representation and use Cauchy–Schwarz. The same argument gives vanishing overlap of any two families with mutually singular limiting Husimi measures. No regularity of the separating measurable sets is needed.


## 4. A positive operator on the time line

Take a sequence giving vague spectral limit $\sigma$. Fix $\epsilon>0$ and a finite measurable partition $\mathcal P$ of the label space, ignoring null cells. For $A\in\mathcal P$ and $t\ge0$ use the mask
$$
m_{A,t}(y,s)=\mathbf 1_A(y)\,\mathbf 1_{\{t<s\le t+\epsilon\}},
\qquad v_A(t)=\epsilon^{-1/2} V_h(t)I_h m_{A,t}.
$$
Extend $v_A$ by zero at negative times. These are strongly measurable fields, since the masks are measurable into the separable space $L^2(\mu)$ and $V_h$ is strongly continuous. By contraction,
$$
\int_{\mathbb R}\|v_A(t)\|^2dt\le\pi(A).
\tag{7}
$$
If $v_{Aj}$ are the scalar components in a fixed orthonormal basis of $\mathcal H$, define a field of positive trace-class operators on $L^2(\mathbb R)$ by
$$
R_h(y)=\frac1{\pi(A)}\sum_j |v_{Aj}\rangle\langle v_{Aj}|,\qquad y\in A .
\tag{8}
$$
Its trace is at most one. We suppress its dependence on the partition and window size.

### Recovering spectral overlaps without assuming tightness

Write $T_a u(t)=u(t+a)$. Under (1), $T_a$ is multiplication by $e^{-ia\xi}$ in frequency. For $a\ge0$,
$$
\begin{aligned}
\int \operatorname{Tr}(R_h(y)T_a)\,\pi(dy)
&=\sum_A\int_0^\infty\langle v_A(t),v_A(t+a)\rangle\,dt\\
&=\epsilon^{-1}\sum_A\int_0^\infty
\langle I_h m_{A,t},V_h(a) I_h m_{A,t+a}\rangle\,dt .
\end{aligned}
\tag{9}
$$
For fixed $A,t,a$, changing the last mask to $1$ gives an error tending to zero by (6). A surviving point in the first mask must have originated in the second mask $m_{A,t+a}$. Any exploded mass is disjoint from the first mask.

For the integration, first restrict to $0\le t\le R$, where dominated convergence applies at fixed $\epsilon,\mathcal P,a$. The integrated replacement there equals
$$
\langle I_h b_{\epsilon,R},V_h(a)\Psi_h\rangle,\qquad
b_{\epsilon,R}(s)=\epsilon^{-1}|[0,R]\cap[s-\epsilon,s)|.
$$
The omitted tail of (9) before replacement is at most $\mu\{s>R\}$ by Cauchy–Schwarz and (7) restricted to that tail. As $R$ increases, $b_{\epsilon,R}\to b_\epsilon(s)=\min(1,s/\epsilon)$ in $L^2(\mu)$. Thus at each fixed $a$, including negative $a$ by conjugation, the upper limit of the modulus of the difference between (9) and $\langle\Psi_h,V_h(a)\Psi_h\rangle$ is at most $\|1-b_\epsilon\|_{L^2(\mu)}$. This bound goes to zero with $\epsilon$.


Vague convergence need not give pointwise convergence of the quantum overlaps. Instead, integrate the preceding comparison against inverse Fourier coefficients of any smooth compactly supported frequency test $b$. They are integrable, and both overlaps are bounded by one. The upper limit of the integrated error is bounded by their $L^1$ norm times $\|1-b_\epsilon\|_2$, with the Fourier normalization included. Choose $\epsilon\downarrow0$ and finite partitions increasing to generate the Borel sets of the label space. By a diagonal subsequence in $h$ for a countable uniformly dense family in $C_0(\mathbb R)$ of smooth tests, we therefore have
$$
\int \operatorname{Tr}(R_h(y)\mathcal F^* b\mathcal F)\,\pi(dy)
\longrightarrow\int b\,d\sigma
\tag{10}
$$
for every $b\in C_0(\mathbb R)$. Here $b$ in operator notation denotes multiplication. The partitions and $\epsilon$ now depend on the subsequence. The argument first took $h$ to zero for fixed masks, so (6) needs no uniformity in their number or widths.

### Passing to a conditional operator

Take a further subsequence so that
$$
\int l(y)\operatorname{Tr}(R_h(y)B)\,\pi(dy)
\longrightarrow
\int l(y)\operatorname{Tr}(R(y)B)\,\pi(dy)
\tag{11}
$$
for all $l\in L^1(\pi)$ and compact operators $B$ on the time line. Indeed take weak-star limits of entries in the unit ball of $L^\infty(\pi)$, using separability of $L^1(\pi)$. Positivity of rational finite quadratic forms and the bounds on all partial diagonal sums pass to the limit almost everywhere by nonnegative tests. Thus the limit matrices determine positive operators with trace at most one. Approximation by finite matrices proves (11). This construction yields measurable entries and hence measurable square roots by uniform polynomial approximation on $[0,1]$.

For nonnegative $l\in L^1(\pi)$ and $b\in C_c(\mathbb R)$ nonnegative, the left side of (11) with $B$ replaced by multiplication by $b$ is bounded above, at each $h$, by
$$
\int \mathbb E_\pi[l\mid\mathcal P](y)
\left(\epsilon^{-1}\int_{\max(0,s-\epsilon)}^s b(t)\,dt\right)\mu(dy\,ds)
\tag{12}
$$
using the masks and contraction. This tends to $\int l(y)b(s)\,\mu(dy\,ds)$ by uniform continuity of $b$, dominated convergence and convergence in $L^1$ of the conditional means. The latter follows also by approximation with functions constant on a fixed finite partition in the refining sequence.


Although multiplication by $b$ is generally noncompact, replace it first by $b^{1/2}P_m b^{1/2}$ for finite-rank projections $P_m\uparrow I$. The bound (12) still applies. Taking the limit by (11) and then $m\to\infty$ gives the measure inequality
$$
\operatorname{Tr}(R(y)\mathbf 1_{\,ds})\le\mu_y(ds)
\quad\text{almost surely}.
\tag{13}
$$
The expression on the left denotes the measure of a set $J$ given by $\operatorname{Tr}(R(y)\mathbf 1_J)$. A countable dense family of nonnegative tests suffices to obtain a common full-measure set.

For (10) the direction of the inequality matters. We must retain the full spectrum at finite frequencies. Both the approximating operators and $R$ have time mass beyond $[0,R_0]$ at most $\mu\{s>R_0\}$ on average, by (7) with a tail cutoff and by (13). Let $Q$ be multiplication by $\mathbf 1_{[0,R_0]}$. For $b\in C_c(\mathbb R)$, $Q\mathcal F^* b\mathcal F Q$ is compact, since it has bounded kernel on a finite square. Compressing by $Q$ changes the integrated trace against either family by at most
$$
2\|b\|_\infty\sqrt{\mu\{s>R_0\}},
$$
by expanding in vectors and applying Cauchy–Schwarz. We can now pass to the limit by (11) and then remove the time cutoff. It follows that (10) holds with the limiting operator field $R$ on the left as an equality.

Set $u_{yj}=R(y)^{1/2}e_j$ for an orthonormal basis $(e_j)$ of the time space. Then $R(y)=\sum_j|u_{yj}\rangle\langle u_{yj}|$ in trace norm. Equation (13) and the frequency identity give precisely (2). This proves necessity without a moment assumption on the energy.


## 5. Realizing a profile on a regular arc

Time averaging propagated packets is a standard way to form narrow-energy states. See [Eswarathasan and Nonnenmacher](https://arxiv.org/abs/1507.08371), §5, and the propagation paper, proof of Theorem 9.4. Here we need to keep the specified $E_h$, allow arbitrary complex time profiles, and separate coherent superpositions giving a mixed limiting time operator. We give the local estimates. An earlier coherent-state superposition on periodic orbits appears in [Paul and Uribe, Eq. (4)](https://www.numdam.org/item/AIHPA_1993__59_4_357_0.pdf).

Write $g_{h,z}$ for the normalized packet at $z=(x_0,p_0)$ with wave function
$$
(\pi h)^{-n/4}\exp\left(-|x-x_0|^2/(2h)+ip_0\cdot(x-x_0)/h\right).
$$
Fix one label $y$, and finitely many smooth compactly supported functions $\phi_j$ on $(0,\ell(y))$. Choose a closed subinterval of this open interval containing all supports and $\theta=T(y)$ in its interior.

The Hamiltonian has nonzero differential, since $x\cdot\nabla V(x)=-V(x)>0$ away from collisions. There are local coordinates at $y$ consisting of time along the flow, energy and transverse coordinates. Indeed take a hypersurface transverse to the nonzero Hamiltonian vector field. Energy is a submersion there because its differential annihilates that vector field. Use ordinary local coordinates on the hypersurface and its short-time flow. There is at least one transverse coordinate in addition to energy. Choose points $y_{hj}$ on this section of energy $E_h$, with transverse coordinates equal to those of $y$ except for offsets $\alpha_j h^{1/4}$ in one coordinate, with distinct fixed $\alpha_j$. There is no requirement that the nearby trajectories explode.

For any smooth profile supported on the selected interval, define
$$
A_{hj}\phi=\int\phi(s)\, V_h(\theta-s)g_{h,y_{hj}}\,ds,
\qquad
c_y=\frac{2\sqrt\pi}{|\nabla H(y)|}.
\tag{14}
$$
The gradient uses the Euclidean phase coordinates of the packet. We claim
$$
\frac{\langle A_{hi}\phi,A_{hj}\chi\rangle}{c_y\sqrt h}
\longrightarrow \mathbf 1_{i=j}\langle\phi,\chi\rangle,
\tag{15}
$$
and with $\operatorname{AW}_h(b)$ inserted between these vectors for $b\in C_c^\infty(\Omega)$, the limit is
$$
\mathbf 1_{i=j}\int \overline{\phi(s)}\,b(z_y(s))\chi(s)\,ds .
\tag{16}
$$
The statements hold on any fixed compact interval of regular orbit times containing the reference time, enlarging the selected interval inside $(0,\ell(y))$ if needed.


### Local packet estimates

On a compact regular arc and for all nearby starts of energy $E_h$, let $(x_t,p_t)$ be the ordinary trajectory. A propagated packet $V_h(t)g_{h,z}$ differs by $O(\sqrt h)$ in norm, uniformly on this time interval, from a Gaussian
$$
h^{-n/4} e^{i(S_t+p_t\cdot(x-x_t))/h}\,a_t((x-x_t)/\sqrt h)
$$
where $S_0=0$, $\dot S_t=p_t\cdot\dot x_t-H(x_t,p_t)+E_h$ and
$$
i\partial_t a_t=\left(-\Delta_X/2+ X^\top V''(x_t)X/2\right)a_t,\qquad
a_0(X)=\pi^{-n/4}e^{-|X|^2/2}.
$$
For details, solve $\dot Q=P,\ \dot P=-V''(x_t)Q$ with $Q_0=I,\ P_0=iI$. The conserved identities $Q^*P-P^*Q=2iI$ and $Q^{\mathsf T}P=P^{\mathsf T}Q$ imply $Q$ is invertible and $P Q^{-1}$ symmetric with imaginary part $(Q^*)^{-1}Q^{-1}$. Substitution gives
$$
a_t(X)=\pi^{-n/4}(\det Q)^{-1/2}
\exp(i X^\top P Q^{-1}X/2)
$$
with the continuous square root starting at one. Gaussian widths and their inverses stay bounded on the compact time set. Cut the approximation off smoothly inside a fixed collision-free tube around the configuration arc. The initial error and the terms differentiating the cutoff are smaller than any power of $h$ by Gaussian decay. Substitution into the Schrödinger equation cancels through quadratic order, leaving a residual of norm $O(h^{3/2})$ from the cubic Taylor bound on $V$. By unitarity the norm error is at most the time integral of the residual norm divided by $h$. Removing the cutoff in norm gives the stated approximation. This argument also works for negative regular times.

The overlaps of two such Gaussian approximations with phase centers $z,z'$ are bounded by $C\exp(-c|z-z'|^2/h)$ in modulus. In position space the integral of the product of the absolute values gives this estimate with just the position difference, and the Fourier Gaussian gives it with just the momentum difference. Take the geometric mean. These Gaussians have Husimi mean squared distance $O(h)$ from the phase center by the same Gaussian bounds. Consequently a Lipschitz anti-Wick observable applied to the propagated packet acts by its value at the center with norm error $O(\sqrt h)$, by the coherent-state isometry. Here and below we use bounded smooth observables.


### Normalization at a prescribed energy

For each fixed $u$, in the original centered packet coordinates one has
$$
\langle g_{h,y_{hj}},V_h(u\sqrt h)g_{h,y_{hj}}\rangle
\longrightarrow \exp(-u^2|\nabla H(y)|^2/4).
\tag{17}
$$
Indeed, writing $y_{hj}=(x_0,p_0)$, conjugate by the initial modulation, translation and dilation to scale $\sqrt h$. In the $u$ variable the generator is
$$
p_0\cdot(-i\nabla_X)+\nabla V(x_0)\cdot X
+\sqrt h\left(-\Delta_X/2+O(|X|^2)\right)
$$
on a fixed regular neighborhood in the original coordinates. The constant cancels by $H(y_{hj})=E_h$. For the first two terms the solution is the translated Gaussian $a_0(X-u p_0)$ multiplied by
$\exp(-iu\nabla V(x_0)\cdot(X-u p_0/2))$. Its overlap with $a_0$ is the expression in (17) with $y_{hj}$ in place of $y$. A cutoff as above and the bounded Gaussian moments for bounded $u$ give $O(\sqrt h)$ error in norm by variation of constants.

On the compact interval the map from the time coordinate $s$ and nearby section coordinates to $\Phi_{\theta-s}z$ has a uniform lower Lipschitz bound on distances after shrinking the section. Locally this follows from the invertible derivative, uniformly on a finite cover. For times separated by a fixed positive amount it follows from compactness and absence of self-intersections of the limiting arc. An exploding motion cannot be periodic. The Gaussian overlap bound for the two approximations at $s,t$ is thus
$$
C\exp\left[-c\left((s-t)^2/h+(\alpha_i-\alpha_j)^2/\sqrt h\right)\right].
\tag{18}
$$
Integrating this estimate shows that the norm of the integrated approximation is $O(h^{1/4})$ for bounded profiles. The replacement error in the integrated vector is only $O(\sqrt h)$ by the local packet estimate, so replacing both vectors in (15) changes its left side by $o(1)$.

For equal indices change variables $s-t=u\sqrt h$ in the double integral of Gaussian overlaps. At each fixed $u$, the two approximating packets differ from the true packets by $O(\sqrt h)$, so unitarity and (17) give the pointwise overlap limit. Equation (18) supplies an integrable bound. Integration in $u$ yields $c_y$. For unequal indices (18) gives zero in the limit. This proves (15). For (16) replace the observable on the second packet by its value at the moving center with integrated error $O(\sqrt h)$. These values tend uniformly to $b(z_y(t))$, so the same dominated convergence proves (16).


## 6. Pure states and the converse

Normalize the maps in (14) by $B_{hj}=(c_y\sqrt h)^{-1/2} A_{hj}$. For a fixed compactly supported profile the limiting squared norm is $\|\phi\|_2^2$ and its initial law is the image of $|\phi(s)|^2ds$ on that trajectory. These conclusions follow from (15)–(16), since the limiting mass on the open phase space accounts for the entire norm.

**Time shifts.** For two profiles on the same trajectory and any fixed real $a$,
$$
\lim_{h\to0}\langle B_{hi}\phi,V_h(a) B_{hj}\chi\rangle
=\mathbf 1_{i=j}\int\overline{\phi(s)}\chi(s+a)\,ds .
\tag{19}
$$
It suffices to treat $a\ge0$ by adjoints. Multiply $\chi(t)$ by a smooth cutoff $\eta(t-a)$, where $\eta$ has compact support inside $(0,\ell(y))$ and equals one on a neighborhood of $\operatorname{supp}\phi$. After evolution by $a$, changing variables in the packet integral gives exactly $B_{hj}$ applied to $s\mapsto\eta(s)\chi(s+a)$. The new support still lies in a compact regular arc. Equation (15) therefore gives the claimed contribution. The omitted part has initial Husimi support on remaining times that after propagation are disjoint from the support of $\phi$. This includes mass reaching the explosion, which goes to infinity by the propagation input. The separation rule proves vanishing overlap with that entire part. In particular the proof does not assume that an explosion persists under transverse perturbation of its initial conditions.

For distinct trajectory labels the analogue of (19) is zero by the same separation argument. The initial phase cross terms vanish as well, since the trajectories are disjoint. More explicitly the integral of the product of the two coherent-transform norms tends to zero by the cutoff argument for (6), so inserting a bounded anti-Wick observable does not change the conclusion.

A finite superposition of these vectors is still a single wave function. Its norm squared tends to the sum of the profile masses. Equations (15)–(16) give the summed initial law. By (19), Fourier translation and continuity of the limiting characteristic function, its rescaled energy law tends weakly to the sum of the corresponding squared Fourier magnitudes. Normalize by the total mass when using the probability version of the characteristic function theorem.

There is also an exact derivative identity. For smooth compactly supported $\phi$,
$$
\frac{H_h-E_h}{h} B_{hj}\phi=B_{hj}(i\phi').
\tag{20}
$$
This follows by integration by parts in the spectral representation. The right side has finite norm, so no domain assertion about the unaveraged Gaussian is needed. Thus for any fixed finite superposition the limiting second moment about $E_h$ in scaled units is the sum of the squared derivative norms, divided by total mass.


**Missing spectral mass.** An ordinary packet at one explosive launch has spectral law tending vaguely to zero. For each $a>0$ its propagated law and original point mass are disjoint. Thus its characteristic function tends to zero away from zero by (6) and conjugation. Integrating against the Fourier transforms of smooth tests proves the assertion. Cross terms against every bounded continuous energy test of compact support also vanish by spectral Cauchy–Schwarz. We can add finitely many such packets at distinct points with squared weights equal to the missing masses. Their initial laws are mutually singular and singular to the continuous time profiles, so the initial cross terms vanish too.

**Approximation.** Given (2), the phase and frequency measures are now a mixture of pairs of the following forms.

* One normalized time profile in $L^2(0,\ell(y))$ gives its squared magnitude on that orbit and its squared Fourier magnitude on the line.
* One launch point gives its point mass and the zero frequency measure.

For the first type use mixture weights $\|u_{yj}\|^2\pi(dy)$ and normalize every nonzero profile. Use the remainder of the initial measure in (2) for the second type. These weights have total one. For finitely many bounded continuous phase and frequency tests the mixture can be approximated arbitrarily closely by finite weighted sums of its members. This follows by approximating the integral of the finite vector of test values by simple averages, or by partitioning its range into small boxes. Approximate each selected profile by smooth compactly supported ones in its open time interval and renormalize. Both squared-magnitude laws vary continuously in total variation by Cauchy–Schwarz and Plancherel.

The finite mixtures are realizable in the limit by the preceding pure superpositions, assigning distinct transverse offsets for repeated labels. Apply a diagonal choice over a countable dense family of compactly supported continuous tests in each space. Specifically use the $k$th finite construction below a threshold in $h$ at which its first $k$ errors are small, until reaching the next threshold. The initial limit is a probability and therefore weak, while the frequency limit is vague. This proves Theorem 1.


## 7. Proof of the energy variance formula

First, if a sequence of centers $E_h$ tends to a finite energy other than $E$, or to either infinity, the spectral law centered there tends vaguely to zero. We use the compact localization argument of the propagation paper, Remark 9.3. In brief, for $b\in C_c^\infty(\Omega)$, the local Weyl operator $C_h(b)$ cut off in position away from the singularities is within $O(h)$ of $\operatorname{AW}_h(b)$ and
$$
H_h C_h(b)=\operatorname{AW}_h(Hb)+O(h)
$$
in operator norm, as in Lemma 2.2 there and Appendix A here. At a different finite limiting energy $E'$ take $b$ away from that energy and apply the formula to $b/(H-E')$. On a spectral window of width $O(h)$ about $E_h$, the norm of $H_h-E'$ restricted to the window tends to zero. This makes the spectral projection of $\operatorname{AW}_h(b)\Psi_h$ tend to zero. At infinite limiting energy use the boundedness of $H_h C_h(b)$ directly. In either case such cutoffs approximate the initial vector arbitrarily well in the limit by taking $b\to1$ in $L^2(\mu)$, as in Lemma 3. This proves the assertion.

If the left side of (5) is finite, pass to a subsequence realizing it and center at the mean energies. Bounded rescaled variances give tight rescaled laws. The preceding paragraph forces these centers to tend to $E$. Take a weak limit and apply (2). Its total mass is one, so the intensity inequalities in (2) are equalities almost surely. In particular the conditional laws are absolutely continuous. Lower semicontinuity of the second moment and Plancherel give
$$
\liminf_{h\to0}(\Delta_h/h)^2\ \ge\
\int \sum_j\|u_{yj}'\|_2^2\,\pi(dy)
\ \ge\ \mathcal D(\mu)^2 .
$$
Indeed the Euclidean norm of the vector $(u_{yj}(s))_j$ is $\sqrt{f_y(s)}$, and the norm is a contraction. The last Sobolev bound follows by taking difference quotients and using the Hilbert-valued derivative bound on the full line. This is the Hilbert-valued diamagnetic inequality. For the scalar phase and Fisher decomposition see [Hamilton, Mosna and Delle Site, Eqs. (11)–(14)](https://arxiv.org/abs/physics/0609148).

When (4) is finite use the single profile $\sqrt{f_y}$ for each $y$. It is in $H^1(\mathbb R)$ and vanishes off the time interval, hence is approximable in $H^1$ by smooth functions compactly supported inside that interval. This uses the zero boundary traces, also valid at a finite endpoint of a half-line. In the finite-mixture approximation in §6 include the integrable scalar squared derivative norm among the quantities to be matched. Finite sums approximate its expectation along with the bounded test values, for example by the law of large numbers. Equation (20) and the diagonal argument then give a limiting second moment about $E_h$ equal to $\mathcal D(\mu)^2$ in scaled units. Since the variance is no larger, (5) gives equality. This proves Theorem 2.


## 8. Sharp finite bandwidth

Suppose $T$ is in a bounded interval $I$ of length $L>0$ almost surely. Let $B>0$ denote the full width in rescaled energy units. Define
$$
k_B(x)=\frac{\sin(Bx/2)}{\pi x},\qquad k_B(0)=\frac B{2\pi}.
$$
Let $S_{I,B}$ be the integral operator with kernel $k_B(s-t)$ on $L^2(I)$.

**Corollary 4.** For every family with this lifetime constraint,
$$
\limsup_{h\to0}\ \sup_{c\in\mathbb R}
\Pr_{\rho_h}\big\{|H_h-c|\le Bh/2\big\}
\le\lambda_{\max}(S_{I,B})<1 .
\tag{21}
$$
Equality is attainable if one can choose the initial law on a single orbit whose available time range contains the interior of $I$. For a fixed $\mu$ the sharp value is the supremum over the amplitudes in (2) of
$$
\int \sum_j \langle u_{yj}, S_{I,B}u_{yj}\rangle\,\pi(dy).
\tag{22}
$$
In particular, if $BL\le2\pi$, the sharp value for that $\mu$ is
$$
\int \left(\int_I\int_I k_B(s-t)
\sqrt{f_y(s)f_y(t)}\,ds\,dt\right)\pi(dy),
\qquad f_y=d\mu_y^{\rm ac}/ds .
\tag{23}
$$

**Proof.** Pass to any near-maximizing sequence of centers. Extract a subsequence converging on the extended line and a vague spectral limit. Only centers tending to $E$ can give a nonzero answer by §7. The limits (2) have no endpoint atoms, so bounded-interval probabilities converge. Fourier inversion on the band gives (22), and every candidate in (22) is realizable. If $BL\le2\pi$ then $k_B$ is nonnegative on the possible differences. Pointwise Cauchy–Schwarz in the component index bounds the kernel pairing by (23), and the scalar profiles $\sqrt{f_y}$ attain it.

The positive compact operator $S_{I,B}$ is the compression to $I$ of the orthogonal frequency projection onto $[-B/2,B/2]$. Its top eigenvalue bounds (22), and a normalized leading eigenfunction on one available orbit attains (21) by Theorem 1. An eigenvalue of one would give a nonzero function supported on a finite interval whose Fourier transform vanishes outside a bounded band. This is impossible by analyticity. This proves the corollary.


The eigenvalue problem here is the classical time and frequency concentration problem of [Slepian and Pollak](https://doi.org/10.1002/j.1538-7305.1961.tb03976.x). Equation (21) transfers it to escaping states at a specified energy. Equation (22) keeps the additional information in the prescribed trajectory law. The sign restriction in (23) is substantive. For example put equal uniform lifetime mass on $[1,1.1]$ and $[2.5,2.6]$ on one orbit and take $B=2\pi$. The kernel is positive within each interval and negative between them. Changing the sign of the second square-root profile strictly improves the band probability and saturates the bound obtained by replacing $k_B$ with $|k_B|$ in (23).

## 9. Identical explosion times, different spectral limits

Choose an exploding orbit and an interval $[a,a+L]$ within its range of remaining lifetimes. Give $s$ the density
$$
f(s)=\frac2L\sin^2\!\left(\frac{\pi(s-a)}L\right)
$$
there, zero elsewhere. The first law takes the point $z_y(s)$ on the chosen orbit. For the second, rotate the entire position and momentum vector of that point by a common physical rotation $R_s$. Choose rotations along an arc of angles shorter than $\pi$ with angle strictly increasing in $s$. In space choose an axis that moves at least one nonzero position at the representative $y$. The same choice can be made in centered coordinates, since the bodies are distinct.

Rotations commute with the equations and preserve every pair separation, speed magnitude, energy and remaining lifetime. The second law has representative $R_s y$ because the total orbit length and hence the chosen section time $\theta$ are unchanged. The map $s\mapsto R_s y$ is injective. The conditional law of remaining time for this second ensemble is therefore almost surely a point mass.

The first law admits $\Delta_h/h\to\pi/L$ and a full limiting spectrum from the sine amplitude. This recovers the sharp example of the propagation paper. For the second law, (3) is zero. For every fixed $B<\infty$ the supremum probability of an energy window of width $Bh$ tends to zero by the same subsequence argument as in (21). Moreover $\Delta_h/h\to\infty$. These conclusions apply to every preparation giving the second law. Ignoring the orbit labels would give identical time-based uncertainty bounds for both ensembles.

### Arbitrary energy cost from a small change in the initial law

The difference need not involve point masses on trajectories. Take two distinct fixed rotations of the same orbit, with equal probabilities. Write $x=(s-a)/L$. Give the two rotations the respective conditional densities in $x$
$$
 w_\pm(x)=2\sin^2(\pi x)\big(1\pm\rho\cos(2\pi kx)\big),\qquad
 k\ge2\text{ integral},\quad 0\le\rho<1,\quad 0<x<1 .
$$
Each integrates to one by orthogonality. The marginal lifetime density is again $f$, and the joint law of remaining time, energy, speeds and pair separations is unchanged. Yet
$$
 \frac{L^2\mathcal D(\mu)^2}{\pi^2}
   = 1+k^2\left(1-\sqrt{1-\rho^2}\right).
 \tag{24}
$$
Indeed write $g=\sqrt2\sin(\pi x)$ and $r=\rho\cos(2\pi kx)$. Averaging the squared derivatives of $g\sqrt{1\pm r}$ cancels the cross terms and gives
$$
 |g'|^2+\frac{g^2 |r'|^2}{4(1-r^2)}.
$$
In the last term $g^2=1-\cos(2\pi x)$ may be replaced by one after integration since the remaining factor has period $1/k$. The average of $\rho^2\sin^2 t/(1-\rho^2\cos^2 t)$ is $1-\sqrt{1-\rho^2}$. To see it, subtract this integrand from one and integrate over a quadrant with $u=\tan t$. The resulting integral is $\int_0^\infty (1-\rho^2)/(1-\rho^2+u^2)\,du$. This proves (24).

The total variation distance from the same two-label law at $\rho=0$, in the convention of supremum over events, is exactly $\rho/\pi$, by averaging the absolute cosine. Consequently every prescribed finite coefficient $\mathcal D\ge\pi/L$ can be reached with arbitrarily small total variation change, taking $k$ sufficiently large and solving (24) for $\rho$.

For a sharper contrast, choose countably many such pairs, with all rotation labels distinct, weights proportional to $k^{-2}$ for $k=2,3,\ldots$ and one fixed $0<\rho<1$. All time laws along individual orbits are absolutely continuous and have square roots of finite derivative energy. Theorem 1 therefore allows a full probability limit on the scale $h$. But averaging (24) over the pairs diverges, so **every** preparation has $\Delta_h/h\to\infty$. This shows why tightness at this scale alone gives no finite upper bound on the rescaled standard deviation.

All statements concern the semiclassical limit with the specified initial laws. No rate of approach in $h$, stability at finite collision endpoints or attainable preparation cost is asserted.


## 10. Reproducible spectral bounds

Run **python3 check.py** with Python 3.10 or later. These are certified evaluations of the classical leading prolate concentration eigenvalue at $c=BL/4$. They enclose the largest possible limiting probability in (21) when the launch law can be chosen on a sufficiently long orbit. Entries are rounded to nine decimals with absolute error below $10^{-9}$.

| $BL/(2\pi)$ | Probability |
|---:|---:|
| 0.10 | 0.099726534 |
| 0.25 | 0.245783041 |
| 0.50 | 0.467791059 |
| 0.75 | 0.649105423 |
| 1.00 | 0.783368789 |

Here is a certificate for the calculation. Scale the interval to $[-1,1]$ with measure $dt/2$. The operator has kernel $\kappa\,\operatorname{sinc}(\pi\kappa(t-u)/2)$ with $\kappa=BL/(2\pi)$ and $\operatorname{sinc}(x)=\sin(x)/x$. For $0<\kappa\le1$ this kernel is nonnegative. A nonnegative top eigenfunction exists by taking the absolute value in the Rayleigh quotient. Thus if $v\ge m>0$ and $\|Sv-\lambda v\|_\infty\le e$, pairing against that eigenfunction gives $|\lambda_{\max}-\lambda|\le e/m$.

The program uses exact rational arithmetic. It encloses $\pi$ by the alternating arctangent series in Machin's formula, replaces $\pi$ by a rational $p$ with error below $10^{-20}$ and keeps the first 15 terms of the even Taylor series of the sinc. Integrating $\cos(tx)$ over $0\le t\le1$ bounds the sinc derivative by $1/2$ and the series error by $|x|^{30}/31!$. The resulting kernel error is at most
$$
\kappa\left(10^{-20}\kappa/2+(p\kappa)^{30}/31!\right).
$$
Polynomial iteration with rounding merely selects a test polynomial. The program then integrates exactly against the truncated kernel, bounding the polynomial residual by the sum of absolute coefficients and adding the kernel error times the absolute coefficient sum of $v$. The lower bound $m$ is the constant term minus the sum of all other absolute coefficients. The final enclosures do not depend on convergence of the iteration.

Additional checks verify 516 exact signed correlations in a finite translation model of (9), demonstrate loss of spectral concentration under distinct orbit labels, and bound the gain in the two-interval example of §8 below by 0.037. These finite models test the operator arguments and examples. They do not simulate an exploding Newtonian orbit or test the propagation argument.

Run `python3 challenge.py` for the separate numerical check of (21) and (24). From the repository root, `lean formal/Clockband.lean` checks a discrete moving-window sum with its short-lifetime boundary correction, norm contraction for vectors of positive rational norms, and the scalar spectral enclosure after pairing against a positive eigenfunction. The disintegration, analytic operator limits and packet construction remain paper proofs.


## Appendix A. The fixed-time propagation used here

For clarity we give the input to §3 separately. This is the compact phase space part of Theorem 1.1 of OpenAI's propagation paper for the Newtonian problem at fixed classical energy. The argument adapts that paper's Lemma 7.2 and §7.3 on dilation and virial observables. We use a bounded arctangent and a partition in decreasing order of observation times. We need no statement about the separate position and momentum marginals at escape.

For the launch laws of §1 and fixed $a\ge0$, we claim convergence on the one-point compactification of *joint* phase space to
$$
(\Phi_a)_*(\mathbf 1_{\{T>a\}}\mu)+\mu\{T\le a\}\delta_\infty .
\tag{A1}
$$
The same proof applies to subfamilies with their own limiting laws of this type. We prove (A1) using the lift of Lemma 3, whose proof uses only time-zero measurements.

### Compact regular observations

Write $H_h=K-U$, with $K=-h^2\Delta/2$ and $U=-V$. In the $d$ orthonormal coordinates $x'$ normal to a pair collision plane,
$$
\int|v|^2/|x'|\le 2\|v\|\,\|\nabla v\|/(d-1)
$$
by integrating against the divergence of $x'/|x'|$ and applying Cauchy–Schwarz, first for smooth compact tests and then by density. Thus the form sum is well-defined on $H^1$ at each fixed $h$.

Use the notation $C_h(b)$ of §7 for compact Weyl tests in $\Omega$, with smooth spatial cutoffs on both sides equal to one around the spatial projection of the symbol support and vanishing near collisions. The norm estimates there follow by Gaussian convolution of the symbol for anti-Wick quantization and ordinary Weyl composition with a smooth version of the potential on the cutoffs. Terms from cutoff derivatives off the spatial symbol support are $O(h^\infty)$ by integration by parts in the momentum variable of the kernel. In particular,
$$
H_hC_h(b)=C_h(Hb)+O(h),\qquad C_h(b)=\operatorname{AW}_h(b)+O(h).
$$
If the classical support of $b$ stays regular through a compact time interval from $0$ to $s$, the same argument with a commutator gives
$$
V_h(s)C_h(b)V_h(-s)=C_h(b\circ\Phi_{-s})+O(h).
$$
The transported symbol is extended by zero. Its transport derivative cancels the leading commutator in the Heisenberg equation, and integration of the bounded remainder gives this formula in either time direction.

Two consequences will be used. First, restricting $I_h f$ to the spectral interval $[-M,M]$ for $H_h$, with fixed $M>|E|$, costs $o(1)$ in norm. Indeed $C_h(b) I_h f$ approximates $I_h f$ arbitrarily well in limiting norm as compact regular cutoffs $b$ tend to one in $L^2(|f|^2\mu)$. Its image under $H_h-E$ tends to zero in norm by the two estimates and the support on energy $E$. Apply the spectral theorem and then pass to the approximation limit.

Second, write $D_s=\{T_->s\}$ for $s>0$. For any $b$ compactly supported in $D_s$ the backward formula gives
$$
\lim_{h\to0}\langle V_h(s)I_h f,C_h(b)V_h(s)I_h f\rangle
=\int_{\{T>s\}} b(\Phi_s z)|f(z)|^2\,d\mu(z).
$$
Thus if $f$ is carried by $\{T>s\}$, it has a tight regular limiting law at $s$. If another function $g$ has disjoint support modulo $\mu$, any subsequential limit for $V_h(s) I_h g$ on the compactification is mutually singular to that law. Inside $D_s$ this follows by injectivity and the formula. Outside $D_s$ the first law has zero mass. This conclusion requires no propagation rule yet for singular trajectories.

### A bounded estimate

Let $P=-ih\nabla$, $A=(x\cdot P+P\cdot x)/2$ be the self-adjoint generator of dilations and
$$
F_R(u)=1/2+\pi^{-1}\arctan(u/R),\qquad R\ge20 .
$$
For $B=K,U$ set $m=2,1$ respectively. Homogeneity gives, on the form domain,
$$
B^{1/2}F_R(A)=F_R(A-ihm/2)B^{1/2}
\tag{A2}
$$
and similarly for $F'_R$. Indeed the relation holds for $e^{ivu}$ because $e^{ivA}$ dilates the argument of a wave function by $e^{hv}$ with the unitary normalization factor. For each of the two multipliers, multiply it first by $e^{-\epsilon u^2}$. The resulting functions have Fourier transforms integrable with exponential weights of rate two by shifting lines in the holomorphic strip. Integrate the group identity in the form norm for $h\le1$, then let $\epsilon$ tend to zero by bounded convergence on the real and shifted lines and closedness of $B^{1/2}$. This proves (A2), including preservation of the form domain.

For $|v|\le1$ we have
$$
|F'_R(u+iv)/F'_R(u)-1|\le1/16 ,
$$
since the relative change in the denominator $R^2+u^2$ is bounded by $1/R+1/R^2$. Put $J_m(u)=-(2/h)\operatorname{Im}F_R(u-ihm/2)$ and $L_m(u)=\operatorname{Re}F'_R(u-ihm/2)$. Integrating on the vertical segment gives $J_2\ge3L_2/2$ and $J_1\le3L_1/2$. For $\psi(t)=V_h(t)\psi$ of $H_h$ spectral support in $[-M,M]$, it follows that
$$
\begin{aligned}
\frac{d}{dt}\langle\psi(t),F_R(A)\psi(t)\rangle
&=-\frac2h\operatorname{Im}\langle H_h\psi(t),F_R(A)\psi(t)\rangle\\
&\ge\frac32\operatorname{Re}\langle H_h\psi(t),F'_R(A)\psi(t)\rangle
\ge-\frac{3M}{2\pi R}\|\psi\|^2 .
\end{aligned}
\tag{A3}
$$
For the first inequality expand the forms by (A2) in the spectral measures of $A$ for $K^{1/2}\psi(t)$ and $U^{1/2}\psi(t)$. Subtracting the $U$ form gives the required reversed comparison.

For any compact smooth phase symbol $b$, including one meeting a collision plane, plain Weyl quantization satisfies
$$
F_R(A)\operatorname{Op}^w_h(b)
=\operatorname{Op}^w_h(F_R(x\cdot p)b)+O_R(h).
\tag{A4}
$$
Indeed the formula for $A$ in place of $F_R(A)$ follows by direct composition. For $e^{ivA}$ Duhamel gives an error of norm $O(h|v|(1+|v|)^l)$ for some finite $l$, by the polynomial bounds on the compact symbol derivatives of $e^{ivx\cdot p}b$. Use
$$
\arctan(u/R)=\int_0^\infty e^{-Rv}\sin(vu)\,\frac{dv}{v}.
$$
Truncating near zero gives uniformly bounded spectral multipliers by the Dirichlet estimate, with strong convergence there and norm convergence on the compact symbol side. The error bound integrates absolutely. Adjoints give the reversed product in (A4). Thus a family with tight regular limiting law sees the multiplier $F_R(x\cdot p)$ in the limit, by compact approximation. Its cross term against a family with a mutually singular limiting law vanishes by (A4), compact approximation and Cauchy–Schwarz in the coherent-state representation.

### Decreasing observation times

First suppose $\mu\{T\le a\}=1$. Along each such launch $x\cdot p\to+\infty$ at escape, since
$$
(|x|^2)'=2x\cdot p,\qquad (x\cdot p)'=2E+U\ge2E
$$
and $|x|\to\infty$ in finite time. Given $R$ and $\epsilon>0$, choose finitely many rational times $0<s_1<\cdots<s_m<a$ so that except on mass $\epsilon$ every launch still exists at some $s_j$ and has $x\cdot p>R^2$ there. This follows by continuity before escape and a countable cover. Assign each such launch to just one time. Denote the disjoint indicators by $f_j$, the unused indicator by $f_0$ and set $g_j=\sum_{i=0}^j f_i$.

Apply (A3) from $s_m$ to $a$ to the spectral truncation of $I_h g_m=\Psi_h$. At $s_m$ split $g_m=f_m+g_{m-1}$. The cross term tends to zero by the regular observation argument and (A4), and $f_m$ contributes at least $F_R(R^2)\int f_m\,d\mu$ in the limit. All truncations for this finite partition have vanishing cost. Now carry the remaining expectation backwards to $s_{m-1}$ using (A3) on $I_h g_{m-1}$ with the same spectral cutoff. Repeat, using positivity at the last remainder. The errors from (A3) sum over disjoint time intervals and every remainder norm is at most one. Hence
$$
\liminf_{h\to0}\langle V_h(a)\Psi_h,F_R(A)V_h(a)\Psi_h\rangle
\ge F_R(R^2)(1-\epsilon)-3Ma/(2\pi R).
$$
Send $\epsilon$ to zero. For compact $b$, write $c_R=b/(1-F_R(x\cdot p))$, with uniformly bounded symbol derivatives on that compact as $R\to\infty$. By (A4),
$$
\operatorname{Op}^w_h(b)=\operatorname{Op}^w_h(c_R)(I-F_R(A))+O_R(h).
$$
Because $0\le I-F_R(A)\le I$, the last lower bound, followed by $R\to\infty$, shows that every compact phase test tends to zero. This includes Husimi tests by Gaussian smoothing. For general $\mu$, split with the two complementary indicators of $\{T>a\}$ and $\{T\le a\}$ using Lemma 3. Apply the regular and escape arguments separately to the normalized nonzero parts. Their limiting laws are mutually singular, so the coherent-state cross terms vanish. This proves (A1).
