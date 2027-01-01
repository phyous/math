## Abstract

Can magnetic diffusion drive a fast dynamo when every particle retraces its path and the ideal magnetic evolution resets exactly once per period? Niebel already constructed a Lipschitz fast dynamo with zero entropy. Here exact path reversal is the additional requirement. We give a single time-dependent Lipschitz velocity on the three-torus that does this at every sufficiently small positive resistivity. It can be arbitrarily small in Lipschitz norm. For norm budget $\varepsilon$ the optimal order of the field growth exponent is $\varepsilon^4$. Every fixed spatially $C^1$ retracing velocity loses the fast effect. For smooth velocities chosen separately at each resistivity $\eta$, a small $C^{1,\alpha}$ budget gives sharp growth of order $\varepsilon^4\eta^{2\alpha}$ for $0<\alpha<1/2$. At $\alpha=1/2$ the answer is $\varepsilon^4\eta\log^2(1/\eta)$. The summability threshold within this last regularity class is exactly square summability of the half-order gradient increments.

Two helical waves with distinct temporal frequencies produce a localized growing mode. A partial change of coordinates controls all the other scales in the same flow. For the upper bounds, a correction to a fractional energy cancels the first-order effect of unresolved motion.

## 1. The question and results

### 1.1. Exact reversal

On $\mathbb T^3=(\mathbb R/2\pi\mathbb Z)^3$ prescribe a real divergence-free velocity $u$ of period one, with

$$
u(1-t,x)=-u(t,x).
\tag{1}
$$

Call such a motion retracing. If $\Phi_t$ is its flow from time zero then $\Phi_{1-t}=\Phi_t$ and $\Phi_1=I$. Thus even a particle that is stretched in the first half of the cycle comes back with its deformation undone. At zero resistivity the magnetic induction equation transports flux by this same map. At resistivity $\eta>0$ we study

$$
\partial_t B=\operatorname{curl}(u\times B)+\eta\Delta B,\qquad
\operatorname{div}B=0,\qquad \int_{\mathbb T^3} B=0.
\tag{2}
$$

There is no feedback on the prescribed motion. Let $P_\eta$ be the period operator on the indicated $L^2$ space. The growth exponent is

$$
\gamma(u,\eta)=\lim_{m\to\infty}\frac1m\log\|P_\eta^m\|=\log r(P_\eta),
$$

where $r$ is the spectral radius. This is the exponent of field amplitude. Energy has twice the exponent. A fast dynamo has $\liminf_{\eta\downarrow0}\gamma(u,\eta)>0$ for a **fixed** $u$.
Use the spatial Lipschitz norm $\|u\|_\infty+\|\nabla u\|_\infty$ and take a supremum over time in all velocity norms. Velocities here are smooth in time with values in the indicated spaces, except that for the $C^1$ exclusion continuity into $C^1$ suffices. Constants below are positive and independent of $\varepsilon,\eta$ unless indicated.

**Theorem 1.** For every sufficiently small $\varepsilon>0$ there is a single retracing Lipschitz velocity of norm at most $\varepsilon$ for which

$$
c\varepsilon^4\le \gamma(u,\eta)\le C\varepsilon^4
\quad\text{for every sufficiently small }\eta>0.
\tag{3}
$$

It is differentiable everywhere and smooth off one circle. The upper bound holds throughout the retracing Lipschitz ball. Every fixed retracing velocity continuous into spatial $C^1$, of any size, satisfies $\limsup_{\eta\downarrow0}\gamma(u,\eta)\le0$.

In particular, the particle maps and their inverses for the fast example have Lipschitz constants bounded uniformly for all time. The growing field can depend on $\eta$. Each lower bound will come from a genuine exponentially growing solution.

### 1.2. Sharp estimates for smooth motions

For $0<\alpha<1$, let $G_\alpha(\varepsilon,\eta)$ be the supremum of $\gamma$ over smooth retracing velocities of spatial $C^{1,\alpha}$ norm at most $\varepsilon$. Write $G_0$ for the same supremum with just the Lipschitz norm. Define

$$
\omega_D(r)=\sup_{|h|\le r}\|D(\cdot+h)-D(\cdot)\|_\infty,\qquad
X_q(u)=\|u\|_{\rm Lip}
+\left\|\big(2^{j/2}\omega_{\nabla u}(2^{-j})\big)_{j\ge0}\right\|_{\ell^q}.
$$

The norm is taken at each time, followed by the time supremum. These are difference norms for $B^{3/2}_{\infty,q}$, with $X_\infty$ equivalent to $C^{1,1/2}$. Let $H_q$ be the corresponding supremum of $\gamma$ under $X_q(u)\le\varepsilon$.

**Theorem 2.** For each indicated exponent, for sufficiently small $\varepsilon>0$ and then sufficiently small $\eta$ depending on $\varepsilon$,

$$
\begin{aligned}
 G_\alpha(\varepsilon,\eta)&\asymp \varepsilon^4\eta^{2\alpha},
 &&0\le\alpha<1/2,\\
 H_q(\varepsilon,\eta)&\asymp \varepsilon^4\eta\big(\log(1/\eta)\big)^{2-4/q},
 &&2<q\le\infty .
\end{aligned}
\tag{4}
$$

Comparison constants can depend on the exponent. In the second line, for every $A>0$ a **single smooth** velocity from the same ball can achieve $\gamma\ge A\eta$ for all sufficiently small $\eta$. By contrast, sufficiently small $X_2$ implies $\gamma\le-\eta/2$ for every $\eta>0$. This includes small $C^{1,\alpha}$ velocities for $\alpha>1/2$. Every fixed smooth retracing velocity has $\gamma\le C(u)\eta$.

The smooth optimizations in (4) allow smaller and smaller spatial structures as $\eta$ decreases. The theorem makes no assertion of a fixed smooth optimizer. A small supremum over length scales and a small square sum over the same scales give different predictions even for exact reversal.

### 1.3. Relation to existing results

The point here is the combination of exact reversal, a sharp velocity budget and growth sustained indefinitely. Several parts of the underlying physics have long histories.

* [Peyrot, Gilbert and Plunian](https://arxiv.org/abs/0905.0415v1), Eq. (41) and the following discussion, study oscillating screw flow, including zero temporal mean. They explain why an apparent fast asymptotic must be distinguished from growth at fixed flow as diffusivity decreases. [Wei](https://arxiv.org/abs/1407.6633v1), §§2–4, numerically studies two helical waves. [Gilbert and Vanneste](https://arxiv.org/abs/1911.06592v2), Appendix B, Eq. (B.3), compute the resistive coefficient from signed area in the plane of **derivatives** of transverse displacement. This is the local coefficient that reappears in our critical construction.
* [Coti Zelati, Sorella and Villringer](https://arxiv.org/abs/2603.09861v3), Theorem 1 and §§1.1–1.2, obtain fast dynamo action using hyperbolic dynamics. [Niebel](https://arxiv.org/abs/2608.02586v3), Theorem 1.2, constructs an autonomous Lipschitz fast dynamo with zero topological entropy, at most linear ideal growth and corresponding bounds on particle maps. His §§2–8 are especially relevant. We use the idea of many separated cells, a Fourier mode along an invariant direction and a localized resolvent. Our cell obtains instability from two oscillatory helical waves. A change of coordinates on just the large cells allows the other cells to be controlled without a permanent axial drift. This keeps the full period map equal to the identity. The $C^1$ question in his Remark 1.3 for **autonomous** velocities with zero entropy remains open here.
* The immediate impetus was the December 31 release of [OpenAI, *Robust blowup in unforced 3D Navier–Stokes I*](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-I-Vorticity-preparation-by-potential-flows-December-28-2026/paper.pdf). In §1.1, pp. 2–3, small circular shears wind many times in space. Diffusion between a motion and its inverse permits net amplification. Section 1.6, p. 10, distinguishes their single-period result from a fast dynamo, citing the [Klapper–Young entropy bound](https://doi.org/10.1007/BF02101659). We ask how little spatial motion can suffice when amplification must continue through unlimited repetitions. We use that geometric idea and prove the needed properties directly. We assume no blowup, preparation or dynamo theorem from any of these sources.

## 2. Pullback and upper estimates

We complexify the field space and use the real part of the usual $L^2$ inner product in energy identities. For Lipschitz velocities all finite-time energy estimates below follow first on smooth approximants. Spatial mollification preserves (1), and the curl form gives convergence in $C_t L^2$ on compact intervals by testing the difference of solutions against itself, integrating one curl by parts and absorbing into diffusion. The resulting parabolic evolution exists by the same energy estimate and Fourier Galerkin approximation. At positive times it smooths from $L^2$ into $H^1$ for fixed $\eta$. Indeed the transport and stretching terms are bounded in $L^2_tL^2_x$ by the energy estimate, and the heat equation with this forcing gives the claim away from the initial time. This also gives compactness of $P_\eta$. A spectral value of modulus larger than one therefore corresponds to actual growth.

### 2.1. Material coordinates

Let $\phi$ be the flow of a smooth spatial approximation $u_*$ satisfying (1) and $\operatorname{div}u_*=0$. Write

$$
 F=D\phi,\quad g=F^TF,\quad Y=F^{-1}B\circ\phi,\quad
 v=F^{-1}(u-u_*)\circ\phi .
$$

The determinant of $F$ is one. The pullback preserves the solenoidal mean-zero space. For instance the flux two-form of a field in that space is exact, by Fourier inversion, and its pullback is the flux two-form of $Y$. The relation
$F^{-1}(\operatorname{curl} b)\circ\phi=\operatorname{curl}(F^T b\circ\phi)$
follows by differentiating and using symmetry of second derivatives. Also $F^T((Fa)\times(Fb))=a\times b$. Differentiating in time cancels transport and stretching by $u_*$, giving

$$
Y_t=\operatorname{curl}(v\times Y)-\eta\operatorname{curl}\big(g\operatorname{curl}(gY)\big).
\tag{5}
$$

Since $\phi_{1-t}=\phi_t$, $v$ is odd about the middle of the period. Both endpoint coordinate changes are the identity.

We will also use the unrestricted vector Laplacian in these coordinates. It becomes
$F^{-1}\operatorname{div}(g^{-1}\nabla(FY))$, where the scalar divergence form acts componentwise. If $F,F^{-1}$ are bounded by a fixed constant, its real quadratic form is at most

$$
 -c\|\nabla Y\|_2^2+C\|\nabla F\|_\infty^2\|Y\|_2^2.
\tag{6}
$$

Indeed, integrate by parts with tests $F^{-T}Y$ against gradients of $FY$. The leading term has coefficient $g^{-1}$ in the derivative indices and identity in the component indices. A derivative on either matrix costs at most $C\|\nabla F\|_\infty$. This proves (6) by Young's inequality.

Taking $u_*=u$ in (6) gives $\gamma\le C(u)\eta$ for a fixed smooth motion. For a fixed $C^1$ motion take an even spatial mollifier of radius $\delta=\sqrt\eta$. Then $\|v\|_\infty=o(\delta)$ by uniform continuity of the derivative and cancellation of the first moment. Also $\|\nabla F\|_\infty=o(1/\delta)$, by differentiating the flow equation twice and using the corresponding bound for $\nabla^2 u_*$. Pairing the remaining curl against $Y$ costs at most $\|v\|_\infty\|Y\|_2\|\nabla Y\|_2$. The resulting upper exponent is $o(1)$. This argument has no smallness requirement.

### 2.2. The half derivative and square summability

Let $\Lambda=(-\Delta)^{1/2}$ and $R=\operatorname{curl}\Lambda^{-1}$, zero on constants. On mean-zero solenoidal fields, $R^2=I$ and $\operatorname{curl}=\Lambda R$. For general fields write $\|f\|_{\dot H^s}=\|\Lambda^s f\|_2$ with constants omitted. In particular $\|\operatorname{curl}f\|_{\dot H^{-1/2}}\le\|f\|_{\dot H^{1/2}}$.

For a matrix $D$ set $S(D)^2=\sum_{j\ge0}2^j\omega_D(2^{-j})^2$. We need

$$
 \|Df\|_{\dot H^{1/2}}
 \le C\|D\|_\infty\|f\|_{\dot H^{1/2}}+C S(D)\|f\|_2.
\tag{7}
$$

Indeed the squared seminorm is comparable to the integral of $\|f(\cdot+h)-f\|_2^2/|h|^4$ over $|h|\le1$. On each nonzero Fourier mode $p$, scaling the integral by $|p|$ gives bounds above and below by constants times $|p|$. Expand the product increment and sum dyadic annuli for the difference of $D$.
Pair the diffusion part of (5) with $\Lambda^{-1}Y$. The dissipative form is
$\operatorname{Re}\langle g RY,\operatorname{curl}(gY)\rangle$.
At $g=I$ it is exactly $\|Y\|_{\dot H^{1/2}}^2$. By (7), if $\|g-I\|_\infty$ is sufficiently small then the form is bounded below by

$$
 \tfrac12\|Y\|_{\dot H^{1/2}}^2-C S(g)^2\|Y\|_2^2.
\tag{8}
$$

Both errors tend to zero relative to the leading form when $\|g-I\|_\infty+S(g)\to0$. For this last statement one uses the expansion before Young's inequality and $\|Y\|_2\le\|Y\|_{\dot H^{1/2}}$.

Small $X_2$ gives $\|g-I\|_\infty+S(g)\le C\varepsilon$ when $u_*=u$. In fact $F_t=(\nabla u_*)\circ\phi\, F$, so $\|F-I\|_\infty\le C\varepsilon$, and subtracting at points distance $r$ apart gives

$$
\omega_{F(t)}(r)\le C\int_0^t \omega_{\nabla u_*(s)}(2r)\,ds .
\tag{9}
$$

Here the flow is at most 2-Lipschitz, and Gronwall controls the term linear in the difference of $F$. Apply Minkowski's inequality to the sum, bounding the first scale separately. Thus at least half the leading form remains. We obtain decay of $\|Y\|_{\dot H^{-1/2}}$ at rate at least $\eta/2$. This bounds the exponent of $P_\eta$ on $L^2$ as well, by applying the inequality to each eigenvector with nonzero eigenvalue and using compactness. For nonsmooth fields with small $X_2$, use smooth spatial mollifications first. They preserve the bound, so the period iteration in $\dot H^{-1/2}$ passes to the limit at each finite iteration by the $L^2$ convergence above, before applying the compactness argument. This proves the antidynamo assertion.

### 2.3. The sharp upper bound below the threshold

Let $\delta=\sqrt\eta<1/2$, $J=1+\lceil\log_2(1/\delta)\rceil$ and choose the even mollifier above. Set

$$
 \tau=
 \begin{cases}
 \varepsilon\delta^\alpha &\text{in the first line of (4), including }\alpha=0,\\
 \varepsilon\sqrt\delta\, J^{1/2-1/q}&\text{in the second line}.
 \end{cases}
$$

We use the following bounds with constants allowed to depend on the exponent,

$$
\begin{aligned}
 &\|g-I\|_\infty\lesssim\varepsilon,\quad
 \|\nabla F\|_\infty+\|\nabla g\|_\infty\lesssim\tau/\delta,\quad
 S(g)\lesssim\tau/\sqrt\delta,\\
 &\|v\|_\infty\lesssim\delta\tau,\qquad
 \|\nabla v\|_\infty\lesssim\tau .
\end{aligned}
\tag{10}
$$

The velocity approximation gives $\|u-u_*\|_\infty\lesssim\delta\tau$ and $\|\nabla(u-u_*)\|_\infty\lesssim\tau$, using first-moment cancellation or just Lipschitz continuity at $\alpha=0$. The mollified second derivative is bounded by $C\tau/\delta$, which gives the estimate on $\nabla F$. In (9), for scales down to $\delta$, the square sum costs at most $C\varepsilon^2\delta^{2\alpha-1}$ by geometric summation in the first case, or $C\varepsilon^2 J^{1-2/q}$ by Hölder in the second. Finer scales use $\omega_g(r)\lesssim r\tau/\delta$. This proves (10).
Put $w(t)=\int_0^t v(s)\,ds$. It has the bounds for $v$ in (10) and vanishes at both period endpoints. Use the corrected energy

$$
 E=\tfrac12\big(\|Y\|_{\dot H^{-1/2}}^2+\delta\|Y\|_2^2\big)
   -\operatorname{Re}\langle RY,w\times Y\rangle .
$$

This is comparable to the sum of the two positive terms since $\tau$ is small. Differentiating $w$ cancels the entire $\operatorname{Re}\langle RY,v\times Y\rangle$ from (5). This cancellation is where full retracing enters the quantitative estimate.

Write $b=\|Y\|_2$, $d=\|\nabla Y\|_2$, $h=\|Y\|_{\dot H^{1/2}}$. By (8) the first diffusion contribution is at most $-\delta^2 h^2/2+C\delta\tau^2 b^2$. By (6) the second is at most $-c\delta^3 d^2+C\delta\tau^2 b^2$. The remaining advection is bounded by $C\delta^2\tau bd$. For the two terms obtained by differentiating a $Y$ in the correction, use

$$
 \|Y_t\|_{H^{-1}}\lesssim\delta^2 d+\delta\tau b,\qquad
 \|w\times Y\|_{H^1}+\|w\times RY\|_{H^1}\lesssim \delta\tau d+\tau b.
$$

The first follows directly from (5) and (10). The product is bounded by $C(\delta^3\tau d^2+\delta^2\tau bd+\delta\tau^2b^2)$. Absorbing with small $\tau$ and using $b^2\le h\|Y\|_{\dot H^{-1/2}}$ gives

$$
 E'\le -c\delta^2 h^2-c\delta^3 d^2+C\delta\tau^2 b^2
 \le C'\tau^4 E .
\tag{11}
$$

At period endpoints the energy is the same positive quadratic form of the Eulerian field. For fixed $\eta$ this form is equivalent to the $L^2$ norm squared. Iteration proves the upper bounds of (3) and (4).

## 3. A localized growing mode

We next construct one oscillating velocity of compact transverse support on an infinite cylinder. Its growth will survive the presence of a whole family of smaller and larger motions on the torus.

### 3.1. Coordinates and a periodic eigenproblem

Use one axial coordinate $x$ and two transverse coordinates $(y,z)=r$. All velocities below are independent of $x$. For axial mode $e^{i\xi x}$ use gradient $D_\xi=(i\xi,\partial_y,\partial_z)$, with curl $D_\xi\times$ and Laplacian $\Delta_\xi=\Delta_r-\xi^2$. In the next lemma the transverse domain is $\mathbb R^2$. A mode of exponent $\lambda$ means $e^{\lambda t+i\xi x}b(t,r)$ with $b$ nonzero, period one in $t$, square integrable over a period and the transverse plane.

Here and below we use two unrestricted vector equations when finding modes. In the **curl equation**, use the right side of (2) on all three components. In the **transport equation**, use
$\eta\Delta B-u\cdot\nabla B+B\cdot\nabla u$.
They agree on solenoidal fields. In the curl equation the divergence solves the heat equation. In the transport equation it solves scalar advection-diffusion with drift $u$, by differentiating and cancelling the two gradient contractions. Either equation forces zero divergence on a mode with $\operatorname{Re}\lambda>0$ by the scalar energy inequality over a period. These identities hold weakly also for Lipschitz velocities, by testing against gradients and integration by parts. In the constructions the periodic mode has two spatial derivatives and one time derivative in $L^2$, sufficient for the scalar energy argument by time regularization.
Let $0<a\ll1$ and $\rho=a^2$. Use two waves

$$
 W_y=(\sin y,0,\cos y),\qquad W_z=(\cos z,\sin z,0).
$$

For each $i\in\{y,z\}$, $W_i\times\partial_i W_i=e_i$. Fix a smooth compactly supported $0\le\chi\le1$ on the transverse plane, equal to one on a large disk. Localize $W_i$ by multiplying its axial component and its transverse stream function by $\chi(\rho r)$. For transverse components $(\partial_z\psi,-\partial_y\psi)$ the respective stream functions are $-\sin y$ and $-\cos z$. Thus the localized $V_i$ are divergence-free and
$V_i=\chi(\rho r)W_i+O(\rho)$, with the same error for first derivatives in $r$. Set

$$
 U(t,r)=\sin(2\pi t)V_y(r)+\sin(4\pi t)V_z(r).
\tag{12}
$$

**Lemma 3.** There exist such a cutoff, an interval $I=[\beta_0,2\beta_0]$ with $\beta_0>0$ and a constant $c_*>0$ such that for every sufficiently small $a$, all $1\le\mu\le4$ and $\beta\in I$, the velocity $aU$ at diffusivity $\mu$ has a mode at $\xi=\beta\rho$ with $\operatorname{Re}\lambda>c_*\rho^2$.

### 3.2. Elimination of the time oscillation

Pass to slow transverse variables $Y=\rho r$. In these variables set $D=(i\beta,\nabla_Y)$ and $\Delta_\beta=\Delta_Y-\beta^2$. The full physical gradient in the mode is $\rho D$. Write $U$ also for $U(t,Y/\rho)$. Seek $\lambda=\rho^2 s$ with $s$ in a bounded set of the right half-plane. Use the curl equation for this step,

$$
 (\partial_t+\rho^2(s-\mu\Delta_\beta))b=a\rho D\times(U\times b).
\tag{13}
$$

Let $P$ denote average over a time period, $Q=1-P$, and write $b=b_0+b'$, $b_0=Pb$. On the range of $Q$ define
$T=(\partial_t+\rho^2(s-\mu\Delta_\beta))^{-1}$.
Both $T$ and $T\rho D\times$ are bounded on $L^2$, uniformly for small $a$. Indeed their Fourier denominators at temporal index $\ell\ne0$ and transverse frequency $p$ are

$$
 2\pi i\ell+\rho^2(s+\mu(|p|^2+\beta^2)),
$$

of modulus at least $c(|\ell|+\rho^2(|p|^2+\beta^2))$. Consequently the equation
$b'=a T Q\rho D\times(U\times(b_0+b'))$
is a contraction for fixed $b_0$. Its solution depends analytically on $s$ and satisfies

$$
 b'/a=T Q\rho D\times(U\times b_0)+O_{L^2}(a\|b_0\|_2).
\tag{14}
$$

Here $O_{L^2}(L)$ means error bounded in $L^2$ by a constant times $L$. Substituting into the mean and using $PU=0$ and $a^2=\rho$ gives the exact equation

$$
 (s-\mu\Delta_\beta)b_0=D\times P(U\times(b'/a)).
\tag{15}
$$
Put $\omega_y=2\pi$, $\omega_z=4\pi$. The forcing in the leading term of (14) is

$$
 \sum_i \sin(\omega_i t)\,\chi(Y)(b_0)_i\,(\partial_i W_i)(Y_i/\rho)
 +O_{L^2}(\rho\|b_0\|_{H^1}).
$$

In fact differentiating the carrier contributes $(b_0)_i\partial_i W_i$ by the curl product rule. All derivatives on slow factors, including the divergence of $b_0$ if present, carry $\rho$. To leading order $T$ replaces each sine by the periodic solution $h_i$ of $h_i'+\mu h_i=\sin(\omega_i t)$. The error is $O_{L^2}(\rho\|b_0\|_{H^1})$. To see this, multiply a slow factor $f$ by $e^{\pm iY_i/\rho}$. Its Fourier variable in the denominator becomes $\rho p\pm e_i$. The multiplier $(2\pi i\ell+\mu|\cdot|^2+\rho^2(s+\mu\beta^2))^{-1}$ at the four temporal frequencies has bounded first derivative, and its change from evaluation at $\pm e_i$ with the $\rho^2$ term omitted is at most $C(\rho|p|+\rho^2)$.

The distinct temporal frequencies make all mixed averages vanish. Since $W_i\times\partial_i W_i=e_i$,

$$
 P(U\times(b'/a))=\chi^2 M b_0+O_{L^2}(a\|b_0\|_{H^1}),\qquad
 M=\operatorname{diag}(0,c_y,c_z),\quad
 c_i=\frac{\mu}{2(\mu^2+\omega_i^2)}.
\tag{16}
$$

Indeed $c_i=P(h_i\sin(\omega_i t))$. The two factors $\chi$ come from the two occurrences of the localized velocity. The derivative outside the average in (15) is kept as a map into $H^{-1}$. No derivative estimate for the error in (16) is required.

### 3.3. A positive discrete eigenvalue

The reduced operator from $H^1$ to $H^{-1}$ is therefore
$s-L+E_a(s)$ with $\|E_a(s)\|\le Ca$, where

$$
 L=\mu\Delta_\beta+D\times(\chi^2 M\,\cdot).
\tag{17}
$$

Its transverse equations close. After a constant invertible change of components the two transverse operators are

$$
 L_\pm=\mu(\Delta_Y-\beta^2)\ \pm\ \beta\sqrt{c_y c_z}\,\chi^2,
$$

since the transverse coupling matrix has rows $(0,-i\beta c_z)$ and $(i\beta c_y,0)$. The axial component is forced by the transverse components and has free diagonal $\mu\Delta_\beta$.

Choose $\beta_0$ so small that throughout $1\le\mu\le4$, $\beta\in I$ one has $\beta\sqrt{c_y c_z}-\mu\beta^2>4c_*$ for some $c_*>0$. Then choose the disk of value one so large that a smooth test function supported there has Dirichlet quotient less than $c_*/4$. The Rayleigh quotient for $L_+$ exceeds $3c_*$. The compactly supported potential is relatively compact by local Rellich compactness, so the top of this spectrum is an isolated eigenvalue of finite multiplicity. Both other diagonals have negative spectrum.
Here are details of the perturbation argument. Enclose the top eigenvalue by a small circle in $\operatorname{Re}s>c_*$ separating it from the rest of the spectrum. Over the closed disk the complementary block is invertible from $H^1$ to $H^{-1}$ with bounded inverse. This follows by first removing the eigenspace in the $L_+$ component. For the scalar blocks it follows from the free isomorphism and compactness of the potential, and the axial forcing is bounded $H^1\to H^{-1}$. Projections onto the finite-dimensional eigenspace are bounded on both spaces by elliptic regularity. The complementary block stays invertible under $E_a$ and under small changes of $(\mu,\beta)$. Eliminate it. The determinant of the remaining finite matrix tends on the circle to $(s-s_*)^d$ for top eigenvalue $s_*$ of multiplicity $d$, since the unperturbed system is triangular. Rouché's theorem gives a zero inside. For parameter changes this argument uses the same fixed projections at the center parameter and sufficiently small perturbations. A finite cover of the parameter rectangle makes the choice of small $a$ uniform.

The kernel gives a nonzero solution via (14)–(15). Initially in $L^2$, it has one spatial derivative in $L^2$ by the inverse free periodic operator in (13) applied to a curl of an $L^2$ field. The right side is then $L^2$ for fixed $a$, yielding two spatial derivatives and one time derivative in $L^2$ by the same Fourier multipliers. Its divergence vanishes by §3.1. This proves Lemma 3.

### 3.4. The smooth lower bound for $0\le\alpha<1/2$

First use the waves (12) with no cutoff on a transverse $2\pi$ torus in the carrier coordinates. At $\xi=\beta\rho$ the same conclusion holds. We include the argument since this case concerns a period operator, and finite transient gain would be insufficient.

In slow variables the transverse periods are $2\pi\rho$. The proof of (13)–(16) applies with Fourier sums and $\chi=1$, uniformly in $\rho$, using normalized measure. Split the mean equation into the spatial constant and its complement. The constant block of (17) has eigenvalues $-\mu\beta^2$ and $-\mu\beta^2\pm\beta\sqrt{c_y c_z}$. On the complement the smallest transverse frequency is $1/\rho$. Thus on a bounded disk around the positive eigenvalue the free inverse $H^{-1}\to H^1$ is uniformly bounded there, and the first-order term relative to the free operator has norm $O(\rho)$ since $\|f\|_2\le\rho\|\nabla_Y f\|_2$. Eliminate this complement and use the same circle argument. This proves the assertion on the carrier torus.

For a given small $\eta$ take $k=\lceil\eta^{-1/2}\rceil$ and $a=c_0\varepsilon k^{-\alpha}$ with $c_0$ sufficiently small. Use the velocity $(a/k)U(t,kr)$ with no cutoff and choose an integer $n$ with $n/(k a^2)\in I$. This is possible for small enough $\eta$ since $ka^2\to\infty$. The spatial norm is at most $\varepsilon$ by scaling. In the axial mode $e^{inx}$ and with transverse frequencies multiples of $k$, rescaling the coordinates gives the carrier problem with $\mu=\eta k^2\in[1,4]$ and $\xi=n/k$. The exponent exceeds $c_*a^4$, proving the first lower bound of (4). We next retain all required scales in one field for the Lipschitz case.

## 4. One fixed fast dynamo

### 4.1. All the scales in one flow

Fix $a=c_0\varepsilon$, $\rho=a^2$ with $c_0$ sufficiently small, and use the **localized** $U$ of Lemma 3. On a coordinate patch of the transverse torus take

$$
 k_l=2^l,\qquad p_l=(2^{-l/2},0),\qquad
 u_l(t,r)=\frac{a}{k_l}\,U(t,k_l(r-p_l)),\qquad
 u=\sum_{l\ge l_0}u_l .
\tag{18}
$$

For large enough $l_0$ the supports are disjoint. In carrier units their radii are bounded for fixed $a$, while the distance to the nearest other center in those units grows as $2^{l/2}$. The Lipschitz norm is at most $Ca$, since each piece vanishes outside its own disk and the derivative bound is uniform. The ratio of speed to distance from the accumulation circle is $O(a2^{-l/2})$ on cell $l$. Hence the velocity is differentiable there with derivative zero. Temporal smoothness and (1) follow from the two common sine factors. Uniqueness of particle paths and Gronwall on a single period imply the uniform Lipschitz bounds on the maps and inverses stated in Theorem 1.

As $\eta\downarrow0$ choose $j$ with $1\le\mu=\eta k_j^2<4$ and a positive integer $n$ nearest to $(3\beta_0/2)\rho k_j$. Write $\beta=n/(\rho k_j)\in I$ for large $j$. Work in the axial mode $e^{inx}$. In carrier coordinates of cell $l=j+d$, the diffusivity and axial frequency are

$$
 \mu_d=4^d\mu,\qquad \xi_d=2^{-d}\rho\beta .
\tag{19}
$$

We will keep a fixed finite group $|d|\le M$ of cells, called middle cells. The constant $M$ may depend on $a$. The rest of the velocity is the background.

### 4.2. Periodic inverses

On periodic functions of time and the two transverse coordinates use the operator for the unrestricted transport equation

$$
 \mathcal A b=\partial_t b-\eta\Delta b+u\cdot\nabla b-(b\cdot\nabla)u .
$$

Axial differentiation on the field is $in$. We seek noninvertibility of $\lambda+\mathcal A$ at $\operatorname{Re}\lambda>0$. The space is $L^2$ in time and space and the domain is $H^1_t L^2\cap L^2_t H^2$. We use the same notation with the appropriate parameters for the background and the plane cells.

On the torus $\lambda+\mathcal A$ is Fredholm of index zero for $\operatorname{Re}\lambda>0$. The free inverse maps into the domain by Fourier series, and is compact into $L^2_t H^1$ by the decay of its multiplier including one spatial derivative. The velocity terms are bounded from there into $L^2$. For a single plane cell the same compactness after applying the velocity terms follows by restricting to a bounded region containing the support. For example one can multiply by a smooth cutoff and use the torus compact embedding on a larger square. For large real $\lambda$ the velocity terms times the free inverse have norm less than one. Thus the analytic Fredholm theorem gives a meromorphic inverse for each plane cell, with isolated poles in the open right half-plane and finite-rank principal parts. These facts concern unrestricted fields. By §3.1 a growing mode from Lemma 3 is also a mode for this transport operator.

### 4.3. The other scales

We claim that $M$ can be chosen so the background inverse exists on $\operatorname{Re}\lambda\ge c_*\rho^2/2$, uniformly in large $j$, with

$$
 \|b\|_2+\sqrt\eta\|\nabla b\|_2\le C(a)\|(\lambda+\mathcal A_{\rm bg})b\|_2 .
\tag{20}
$$

The norms include a time period. Here $\nabla$ includes the axial frequency. Pull back by the flow of just the coarse cells $l<j-M$. This is a smooth retracing map $\phi$ and is the identity near the fine cells $l>j+M$. It preserves the axial Fourier mode since the axial displacement is independent of $x$. Its derivative $F$ and inverse are bounded, and

$$
 \|\nabla F\|_\infty\le Ca k_j2^{-M},\qquad
 \|u_{\rm fine}\|_\infty\le Ca/(k_j2^M).
$$

The first estimate follows from the second spatial derivatives of the coarse velocities and the flow equation. The constant is uniform for small $a$ because $U$ has bounded second derivatives.

Use $Y=F^{-1}b\circ\phi$. The coarse transport and stretching cancel exactly, even on unrestricted fields. The time derivative has zero integrated real form by periodicity. The diffusion satisfies (6). The fine transport is unchanged and skew in the real energy. For the fine stretching integrate its derivative by parts. The absolute value of the integrated form is at most $C\|u_{\rm fine}\|_\infty\|Y\|_2\|\nabla Y\|_2$, including the term in $\operatorname{div}Y$. Thus the cost after absorbing part of the diffusion is at most

$$
 C\left(\eta\|\nabla F\|_\infty^2+\eta^{-1}\|u_{\rm fine}\|_\infty^2\right)\|Y\|_2^2
 \le C'a^2 4^{-M}\|Y\|_2^2 .
$$

Choose $M$ so this coefficient is below $c_*\rho^2/4$. The real energy controls both norms in (20) in material coordinates. Returning to the original field preserves the estimate, since $\sqrt\eta\|\nabla F\|_\infty$ is bounded. This proves (20) and Fredholm index zero gives invertibility. The estimate does not require a frequency separation of the spectra of the middle cells.

### 4.4. Persistence of a pole

We give a subsequence argument to handle all small $\eta$ at once. If there were a sequence tending to zero without growth exceeding $c_*\rho^2/2$, pass to a subsequence with $(\mu,\beta)$ converging in $[1,4]\times I$. At the limiting parameters choose a small circle $\Gamma$ around a pole of the selected plane cell $d=0$ given by Lemma 3, with closed disk in $\operatorname{Re}\lambda>c_*\rho^2/2$. Avoid on the circle the poles of **all** the finitely many middle plane cells in (19). This is possible even if poles coincide inside. Along the subsequence all these plane inverses exist on $\Gamma$ and converge there in operator norm into the common domain. Indeed (19) converges with strictly positive limiting $\mu_d$, and the operators converge as maps from the domain to $L^2$. A Neumann series on the compact contour applies. After dilation back to the torus patch each inverse therefore has the estimate (20) in its own coordinates with a uniform constant depending on $a,M,\Gamma$.
For $l=j+d$ in the middle group use smooth real cutoffs $\psi_d$ equal to one within radius $D_j/k_l$ of $p_l$ and zero outside twice that radius, with $D_j=2^{j/4}$. For large $j$ the disks are disjoint, contain their own supports and meet no other cell. Complete to a partition of squares
$\psi_b^2+\sum_{|d|\le M}\psi_d^2=1$
using a cosine and a sine in each transition. All first and second derivatives there are bounded by $C(k_l/D_j)^m$ for derivative order $m=1,2$. All transitions are in motionless regions.

Let $R_b$ be the background inverse, $R_d$ a middle plane inverse, and $J_d$ the change to carrier coordinates on the patch with unitary $L^2$ scaling. Use extension by zero from the patch and restriction back to the patch in

$$
 \mathcal R=\psi_b R_b\psi_b+
 \sum_{|d|\le M}\psi_d J_d^* R_d J_d\psi_d .
$$

Applying $\lambda+\mathcal A$ gives $I+E_j$. The only errors are commutators of diffusion with the cutoffs on the output, because the equations agree locally and the velocity vanishes in the transitions. Their total operator norm is bounded by a constant times

$$
 \sum_{|d|\le M}\left(
 \frac{\sqrt\eta\,k_{j+d}}{D_j}+
 \frac{\eta k_{j+d}^2}{D_j^2}\right)=o(1),
$$

by (20) and the plane bounds. This holds uniformly on $\Gamma$. Thus the full operator has a right inverse there, hence an inverse by index zero. Since $\mathcal R$ is uniformly bounded, the inverse differs from $\mathcal R$ by $o(1)$ in $L^2$ operator norm.

The integral of the limiting selected plane inverse around $\Gamma$, divided by $2\pi i$, is a nonzero spectral projection. Take two test functions with compact transverse support giving a nonzero matrix element, by density. Insert their normalized dilations into cell $j$. For large $j$ only $\psi_0$ acts on them and it equals one there. Consequently the matrix element of the full contour integral tends to that nonzero value. The full inverse must have a pole inside. This gives a mode with real growth exponent greater than $c_*\rho^2/2$, contrary to the chosen sequence.

By §3.1 this mode is divergence-free. Its spatial mean vanishes because $n\ne0$. Taking the real part gives a real solution with the same exponent since integration over $x$ removes the cross term between the two opposite frequencies. Together with (11) this proves Theorem 1.

## 5. Accumulating the critical scales

For the second line of (4), using the scales one at a time would spend too much of a period. We put many waves into the same excursion. It is essential to control products between different waves. A phase average of a single wave would miss this issue.

### 5.1. Smooth excursions

Fix $2<q\le\infty$ and a large integer $N$. Let

$$
 k_j=2^{N+j},\quad
 b_j=\frac{c_1\varepsilon N^{-1/q}}{\sqrt{k_j}},
 \quad 1\le j\le N,\qquad
 K=2^{2N},\quad L=2^N .
$$

For $i=y,z$ define a transverse displacement $S_i$ by its derivative in the coordinate $r_i$,

$$
 S_i' = w_i=\sum_{j=1}^N b_j W_i(k_j r_i),
$$

using periodic primitives of zero mean. Here “transverse” means perpendicular to $e_i$. Use two fixed smooth temporal profiles $f_y,f_z$ with disjoint supports, symmetric about $1/2$, vanishing near 0 and 1, each of mean zero and squared integral one. Such profiles result from disjoint bump differences on the first half followed by reflection and normalization.
The particle map is
$\phi_t(X)=X+f_y(t)S_y+f_z(t)S_z$ in the original spatial variables $X=(x,y,z)$. At each time there is at most one shear, so the Eulerian velocity is $u=\sum_i f_i' S_i$. This is smooth and retracing. For each $m\ge0$,

$$
 2^{m/2}\omega_{w_i}(2^{-m})
 \le C c_1\varepsilon N^{-1/q}
 \sum_{j=1}^N 2^{-|m-N-j|/2}.
$$

This follows by bounding each wave difference by $C\min(1,k_j2^{-m})$. The geometric kernel is summable, so the $\ell^q$ norm is at most $C c_1\varepsilon$. Including the lower-order norms and time factors, choose $c_1$ so that $X_q(u)\le\varepsilon$.

### 5.2. The mean operator

In exact material coordinates the equation is $\partial_t Y=\eta\mathcal L_tY$ where $\mathcal L_t$ is the pulled-back vector Laplacian of (6). Write $\overline{\mathcal L}$ for its time average, and $\Pi=\operatorname{diag}(0,1,1)$. We claim

$$
 \overline{\mathcal L}=\Delta+\sigma\operatorname{curl}\Pi+\mathcal E,\qquad
 \sigma=\sum_j k_j b_j^2=c_1^2\varepsilon^2 N^{1-2/q},\qquad
 \|\mathcal E\|_{H^1\to H^{-1}}\le C B_*^2,\quad B_*=\sum_j b_j .
\tag{21}
$$

For one active direction write $f=f_i$, $w=w_i$. Pulling back a scalar derivative in direction $i$ gives $\partial_i-f w\cdot\nabla$, with perpendicular derivatives unchanged. The vector pushforward multiplies the field by $F=I+f w\otimes e_i$, and $F^{-1}=I-f w\otimes e_i$. Differentiating $FY$ and applying $F^{-1}$ gives

$$
\begin{aligned}
 \mathcal L_tY={}&\Delta Y
 +f\big(-2 w\cdot\nabla\partial_iY-w'\cdot\nabla Y
             +2 w'\partial_iY_i+w''Y_i\big)\\
 &+ f^2\big((w\cdot\nabla)^2Y-2w'(w\cdot\nabla Y_i)\big).
\end{aligned}
\tag{22}
$$

The linear terms have zero time mean. The first quadratic term is in divergence form with coefficient bounded by $B_*^2$. For the second, put $J_i v=e_i\times v$. The spatial mean of $2w'\otimes w$ is $\sigma J_i$. Indeed $\partial_i W_i=J_i W_i$ at unit frequency, and the mean of a wave outer product is half the transverse projection. Hence the constant contribution is
$-\sigma J_i\nabla Y_i=\sigma\operatorname{curl}(e_iY_i)$.

The remaining oscillatory matrix has a periodic primitive of supremum norm at most $C B_*^2$. For a term with wave indices $j,l$, the derivative costs $k_j$, while its nonzero frequencies $|k_j\pm k_l|$ are at least $k_j/2$ by dyadic separation, also for the surviving self harmonic. Integration therefore costs at most $C b_j b_l$ per pair. To bound its form, consider a coefficient $p'(r_i)$ multiplying $\partial_m Y_i$ with $m\perp i$. Integrate once in $r_i$. When both derivatives fall on $Y_i$, integrate $\partial_m$ onto the test function since $\partial_m p=0$. The bound is $2\|p\|_\infty$ times the two gradient norms. Summing proves (21).

### 5.3. The oscillatory part of the periodic eigenproblem

The mean operator alone cannot establish a growing mode. We quantify the reduction for positive $\eta$. Use $n$ nearest to $\sigma/2$ and take $N$ large enough at fixed $\varepsilon,q$ that $n$ is large. Restrict to spatially solenoidal fields at axial frequency $n$ with both transverse frequencies multiples of $L$. This space is invariant since the shear maps preserve the two transverse periods, commute with axial translation and preserve flux under pullback. In all Sobolev norms here the axial frequency is included.

Seek a periodic profile times $e^{\eta s t}$ with

$$
 s_0=-n^2+\sigma n,\qquad |s-s_0|\le s_0/2 .
\tag{23}
$$

In particular $\operatorname{Re}s\gtrsim n^2$ and $|s|\lesssim n^2$. Assume for now $\eta|\operatorname{Im}s|\le\pi$. As in §3 use $P,Q$ for the time mean and its complement. Write $\mathcal R_t=\mathcal L_t-\Delta$, and split the profile as $Y_0+Y'$ with $Y_0$ its time mean.

We need just two coefficient bounds in (22). Write
$\mathcal R_t=\operatorname{div}(A_t\nabla)+D_t\cdot\nabla+V_t$
with matrix or tensor coefficients as appropriate. Then

$$
 \|A_t\|_\infty\le C B_*,\qquad
 \|D_t\|_\infty+\|\nabla D_t\|_\infty+\|V_t\|_\infty\le C K^4 .
\tag{24}
$$

Indeed the second-order terms have a factor $w$ or two such factors. Their divergence-form corrections involve only first derivatives of coefficients. Derivatives of $w$ of order $m$ cost at most $K^m B_*$. The bound $K^4$ is deliberately loose.

On the range of $Q$ use the space with norm
$\|Z\|_{\mathcal W}=\|\nabla Z\|_2+\eta^{-1/2}\|Z\|_2$
over one period. Set $T_\eta=(\partial_t+\eta(s-\Delta))^{-1}Q$. Then

$$
 \|\eta T_\eta\operatorname{div}H\|_{\mathcal W}\le C\|H\|_2,\qquad
 \|\eta T_\eta h\|_{\mathcal W}\le C\sqrt\eta\,\|h\|_2.
$$

These follow by the Fourier denominator bound $c(1+\eta|p|^2)$ for nonzero temporal frequency and spatial frequency $p$. If needed insert the orthogonal solenoidal Fourier projection, which has norm one on the spaces involved. With $d_*=B_*+\sqrt\eta K^4$, the equation

$$
 Y'=\eta T_\eta\mathcal R_t(Y_0+Y')
$$

therefore has operator norm on $Y'$ at most $C d_*$. For small $d_*$ this gives an analytic solution with $\|Y'\|_{\mathcal W}\le C d_*\|Y_0\|_{H^1}$. Furthermore

$$
 \|P\mathcal R_tY'\|_{H^{-1}}\le C d_*\|Y'\|_{\mathcal W}.
$$

For this last estimate integrate the first-order term in (24) by parts so its cost is bounded by $C K^4\|Y'\|_2$. The factor $\sqrt\eta$ from the norm is essential. The exact mean equation now has the form

$$
 (s-\Delta-\sigma\operatorname{curl}\Pi+\mathcal D(s))Y_0=0,\qquad
 \|\mathcal D(s)\|_{H^1\to H^{-1}}\le C d_*^2
\tag{25}
$$

by (21).

### 5.4. Spectral separation

With transverse frequency zero there are two polarizations. The eigenvalues of $\Delta+\sigma\operatorname{curl}\Pi$ on them are $-n^2\pm\sigma n$. All other spatial frequencies have magnitude at least $L$, much larger than $\sigma$. On them the curl term relative to $s-\Delta$ has operator norm at most $\sigma/L$. On the negative polarization the distance to (23) is at least a constant times $n^2$. Thus the complementary inverse after removing the positive polarization is bounded uniformly from $H^{-1}$ to $H^1$ throughout (23).

For sufficiently small $d_*$ the complementary block of (25) is still invertible. Eliminating it leaves a scalar analytic equation
$s-s_0+e(s)=0$
with $|e(s)|\le C(1+n^2)d_*^2$. The factor $1+n^2$ is the product of the $H^1$ norms of the two $L^2$-normalized low test vectors, one on each side of the form. Rouché's theorem gives a zero inside (23). The solution, initially in $L^2_tH^1$, is a periodic weak solution after undoing the coordinate change and is a genuine mode by uniqueness of parabolic evolution. In particular the endpoint changes are the identity. It yields $\gamma\ge\eta s_0/2\gtrsim\eta\sigma^2$.

Finally take $N=\lfloor\log_2(1/\eta)/100\rfloor$. Then $\sqrt\eta K^4\to0$, $\eta |\operatorname{Im}s|\to0$ uniformly in (23), $B_*\to0$, and $\sigma\to\infty$. This proves the second lower bound of (4). Given $A$, we may instead fix $N$ so large that $s_0/2>A$ and $B_*$ is sufficiently small. The same velocity then gives $\gamma\ge A\eta$ for every sufficiently small $\eta$. This completes Theorem 2.

## 6. Interpretation and limitations

The fast motion has a simple time trace with two harmonics. The complexity lies in the transverse geometry. At each resistivity, a spatial scale with carrier diffusion of order one produces a field on a longer scale. The effective coupling between two transverse components is second order in the velocity amplitude. Optimizing axial frequency against diffusion then gives the fourth power in (3). A smaller field gain could have resulted from interference between the infinitely many cells. The resolvent calculation is what excludes that failure.

The model prescribes motion independently of magnetic stresses. It has no wall losses, nonlinear saturation, bound on the required mechanical power or claim about achievable laboratory rates. In (18) the indefinitely fine spatial structure and loss of continuous differentiability are essential to our construction. The threshold in Theorem 2 is for the stated **small** norms under exact reversal. It does not classify all individual velocities at those regularities, nor all flows of zero entropy.

## 7. An explicit smooth example and independent calculation

The asymptotic proof above has smallness parameters. For a reproducible example we can bypass them and certify growth directly for a particular smooth velocity. In this section alone use time $s$ of period $2\pi$, and set

$$
 k=2048,\qquad \eta_s=4/k^2,\qquad
 u_s=\frac{1}{2k}\big(\sin s\, W_y(ky)+\sin(2s)\, W_z(kz)\big).
\tag{26}
$$

The unit-period version is $u(t)=2\pi u_s(2\pi t)$, with resistivity $2\pi\eta_s$ and exponent multiplied by $2\pi$. Here $W_i$ takes its scalar phase as argument.

**Proposition 4.** For each axial frequency $n=1,\ldots,13$, (26) admits a growing mode. The following are strict lower and upper bounds on **one** real exponent in each mode, in millionths per unit of $s$.

| $n$        | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|-----------|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lower | 10 | 21 | 29 | 36 | 40 | 43 | 45 | 43 | 40 | 35 | 28 | 19 | 8 |
| Upper | 14 | 25 | 33 | 40 | 44 | 47 | 46 | 47 | 44 | 39 | 32 | 25 | 14 |

**Proof with exact arithmetic.** Use the carrier torus of §3.4 and $\xi=n/k$. In the curl equation take the Fourier series over time and both transverse coordinates. Keep the joint mean at indices $(\ell,p,q)=(0,0,0)$ as a two-component transverse unknown. Its axial equation decouples there because the curl has zero axial output at zero transverse frequency. On the complement the free inverse times curl has norm at most $1/4$ for real $\lambda\ge0$. In fact its multiplier norm is

$$
 \frac{|v|}{\left|\lambda+4|v|^2+i\ell\right|},\qquad v=(\xi,p,q),
$$

bounded by $1/(4|v|)$ for nonzero transverse frequency and by $\xi$ otherwise. The carrier velocity including its amplitude $1/2$ has supremum at most one. Thus the complement is eliminated by a convergent Neumann series. The resulting two by two matrix is $(\lambda+4\xi^2)I$ minus the sum over paths leaving the mean and first returning to it.

In detail a step convolves with the eight velocity Fourier coefficients by cross product, applies $i v\times$ at the destination, and divides by $\lambda+4|v|^2+i\ell$ **except** on the return step. A path of length $m$ includes $m-1$ complement inverses. Each step changes one transverse index by one, so returns have even length. The last curl on the mean costs $\xi$. Truncating after even length $d$ gives entrywise absolute error at most

$$
 r=\xi\,4^{-(d+1)}/(1-1/16).
$$
The determinant is real. The proper rotation with translation $(x,y,z)\mapsto(-x,-y,z+\pi)$ in carrier coordinates preserves the prescribed velocity as a vector field. Composing with complex conjugation preserves the given axial frequency and commutes with the equation at real $\lambda$. On the two center components it acts by conjugation followed by $\operatorname{diag}(-1,1)$. Thus diagonal entries are real and off-diagonal entries purely imaginary.

Write the truncated matrix with rows $(A,iB)$ and $(iC,D)$. Its determinant is $AD+BC$ and the exact determinant differs by at most
$r(|A|+|B|+|C|+|D|)+2r^2$.
The accompanying calculation multiplies Gaussian rationals through length six, or eight for $n=7$. It discards a partial path only if the remaining steps cannot return, allowing a shorter even return by padding the reachability test with opposite pairs. At each lower endpoint the determinant including its error is below $-10^{-11}$ and at each upper endpoint it is above $10^{-11}$. Continuity gives a zero inside every bracket. Complement inversion recovers a periodic solution, regular as in §3.3. This proves the proposition.

Run **check.py** with Python 3 to repeat all 26 determinant tests. The calculation bounds the full Fourier tail and uses no growth-rate fit. The Lean file checks seven algebraic steps over integers after clearing denominators, including the determinant error bound, even-return geometry, a dyadic frequency gap and the fourth-power energy estimate. These checks cover parts of the calculation and proof. The analytic operator arguments and the verification of the Python implementation remain mathematical review tasks.
