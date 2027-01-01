## Abstract

A recent theorem of Agresti gives high-probability global regularity for three-dimensional Navier–Stokes on a torus under a suitable finite system of transport noises. It allows the noise to depend on the size of a subcritical ball of initial data and on the desired confidence. We prove three limitations, conditional on a stable deterministic collapse in the whole space of the kind reported in OpenAI's Navier–Stokes Paper V.

First, there is one sequence of smooth initial velocities in a fixed sufficiently large **critical** ball along which the probability of breakdown tends to one for each fixed finite system of the stated form. Second, on growing subcritical balls there is a necessary lower bound on the frequency or intensity of the noise. Third, a single smooth launch has positive probability of breakdown for every such finite system, however high its frequency or intensity. The probability in this last assertion can depend on the system. The fixed-system obstruction also holds for a class of countable smooth noises.

The proof controls the pressure remaining after a stochastic change of coordinates, carries a deterministic collapse through successive changes of scale in periodic boxes, and uses weak compactness to connect a rare initial path to a probable final collapse. We have not verified the announced deterministic construction. These results are consistent with the high-probability theorem at strictly subcritical regularity.

## 1. Which choices matter?

On $\mathbb T^3=\mathbb R^3/\mathbb Z^3$ consider
$$
 du=(\Delta u-\mathbb P\operatorname{div}(u\otimes u))\,dt
       +\sum_{j=1}^m \mathbb P(\sigma_j\cdot\nabla u)\circ dW^j_t .
 \tag{1}
$$
Here $\mathbb P$ is orthogonal projection onto the solenoidal fields, retaining constants. The $W^j$ are independent real Brownian motions and the integrals are Stratonovich. Use any finite collection
$$
 \sigma_j(x)=c_j e_j h_j(2\pi k_j\cdot x),\qquad
 |e_j|=1,\quad e_j\cdot k_j=0,\quad
 k_j\in\mathbb Z^3,\quad 1\le |k_j|\le N,
 \qquad I=\sum_j c_j^2 ,
 \tag{2}
$$
with $h_j$ a sine or cosine, allowing phases. Take integer $N\ge1$. We call $I$ the squared amplitude. The viscosity is one. All launches below are smooth, solenoidal and mean zero.

[Agresti, Theorem 4.1](https://arxiv.org/abs/2607.15140) gives a choice with global regularity probability above $1-\varepsilon$ for every launch of norm at most $M$ in $B^{1-2/p}_{q,p}$, where $2<p,q<\infty$ and $2/p+3/q<2$. Its normalized finite Fourier systems are included in (2). Indeed equations (1.1), (3.2) and (3.11) there give real coefficients of magnitude $\sqrt{6\mu}\,|\theta_k|$ per signed index and transverse polarization. Thus $I=12\mu$ in dimension three. Theorem 1.1 there gives the corresponding conclusion in $H^\gamma$, $\gamma>1/2$.

This raises three questions. Can the strict exponent be removed? How fast must the chosen noise parameters grow with the ball? Can the probability be raised all the way to one on a large fixed ball by one finite system?

### The input

We use the following property of the unforced, unit-viscosity equation in $\mathbb R^3$. Write $S_t$ for its regular evolution and $\mathcal D_{\rho,z} f(x)=\rho f(z+\rho x)$. Assume there is a nonempty compact set $\mathcal P$ in solenoidal $L^4$ excluding zero. Its members evolve regularly up to, but excluding, time $1/2$. All solenoidal launches $F$ sufficiently close to $\mathcal P$ in $L^4$ have fitted time $T(F)$ and center $z(F)$, continuous in $F$, equal to $1/2$ and zero on $\mathcal P$, respectively. The solution is regular on $[0,T(F))$ and with fixed positive $C,\gamma_*,\rho_*$,
$$
 \operatorname{dist}_4(\mathcal D_{\rho,z(F)}
         S_{T(F)-\rho^2/2} F,\mathcal P)
       \le C\rho^{\gamma_*},\qquad 0<\rho\le\rho_* .
 \tag{3}
$$
One may take $\rho_*<1/4$. This is the uniform fit estimate from [OpenAI, Robust blowup in unforced 3D Navier–Stokes V, (7.3), Lemma 7.6 and Theorem 1.5](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf) applied to the phases and orientations of one returning profile of transverse rank four, with scale time $-\log\rho$. All consequences below invoking (3) are conditional. A finite-time blowup without stability would not suffice.

### Results

Write $\tau$ for the maximal regular lifetime in (1). For instance [Goodair, §3.1, (43) and Proposition 3.1](https://arxiv.org/abs/2507.00787) gives local existence and uniqueness at high Sobolev order for projected transport, taking the pure transport coefficient there. For Agresti's systems one can equally use his unique maximal solution in the stated subcritical classes. With smooth data the high-order local solution belongs to those classes, and positive-time smoothness on survival follows from his (4.5) and the local theory cited there. The proofs rule out regularity throughout the indicated intervals. We make no claim that a weak solution cannot continue.

**Theorem 1.** Assume (3). There is one smooth compactly supported solenoidal field $a$ in the whole space and there are $r_*,c,C>0$ with the following properties. Put
$$
 u_{0,r}(x)=r^{-1}a(x/r)
 \tag{4}
$$
on the centered fundamental cube, $0<r\le r_*$. Its support is interior, and its mean vanishes by integration of $\operatorname{div}(x_i a)$ for each component. For every system (2) with $Nr\le1$,
$$
 \Pr_{u_{0,r}}(\tau>2r^2)
 \le C N^3 \exp\!\left(-\frac{c}{I N^2 r^2}\right).
 \tag{5}
$$
The right side is zero at $I=0$. With **no** restriction on $Nr$ and $I$, for each of the same launches,
$$
 \Pr_{u_{0,r}}(\tau\le 2r^2)>0 .
 \tag{6}
$$
The constants are independent of the number of Brownian motions. Inequality (5) is useful at high concentration relative to the noise wavelength. It can be vacuous in the regime of (6).

**Corollary 2.** Under (3), on a sufficiently large fixed ball in $H^{1/2}$, or in $B^{1-2/p}_{q,p}$ with $2/p+3/q=2$ and $2<p,q<\infty$, the infimum of global regularity probabilities over smooth data is zero for every system (2). On a ball of radius $M$ in a strictly subcritical space of either family, to have probability at least $1/2$ for every smooth launch it is necessary for all large $M$ that
$$
 N\max\{1,\sqrt{I\log(2+N)}\}
 \ge c_0 M^{1/\lambda},\qquad
 \lambda=\gamma-1/2\ \text{in }H^\gamma,\quad
 \lambda=2-2/p-3/q\ \text{in } B^{1-2/p}_{q,p}.
 \tag{7}
$$
Even on a fixed sufficiently large subcritical ball, no finite system gives probability one for all launches.

Indeed the norm of (4) is at most $C_a r^{-\lambda}$ by scaling. For $H^\gamma$ interpolate between integer orders, and for the Besov bound use differences at scales below and above $r$, with $\|\delta_h u_{0,r}\|_q\le C r^{3/q-1}\min(1,|h|/r)$. At criticality take $r\downarrow0$ in (5). For $\lambda>0$ choose $r=(C_a/M)^{1/\lambda}$. Either $Nr>1$ already or (5) must be at least $1/2$, giving (7). For the probability-one assertion fix a single small $r$ and use (6).

The earlier transport results include [Flandoli and Luo, high-mode vorticity control](https://arxiv.org/abs/1910.05742) and Agresti's global result cited above. Their mechanism involves high spatial frequencies. Our estimate goes in the small-length direction relative to those frequencies. The energy and projected transport estimates have precedents in [Goodair](https://arxiv.org/abs/2507.00787). A separate obstruction for high moments in a time-dependent linear Stokes system is given by [He, Theorem 1](https://worldresearchstate.com/research/papers/WRS-P003593/v/1/). The weak stability argument in §6 closely follows the rough transport framework of [Hofmanová, Leahy and Nilssen](https://arxiv.org/abs/1710.08093) and [Cardona, Hofmanová, Nilssen and Rana, Theorem 3.3](https://arxiv.org/abs/2104.14312). We need no uniqueness statement for general rough weak solutions.

## 2. Transferring a regular block to a periodic box

A return to the neighborhood in (3) is needed at each step, including when the actual launch has a small $L^4$ error spread over a large torus. Estimating a large derivative of the entire long-time map on that error can lose the neighborhood. We split off the far field.

Use the torus $\mathbb T^3_L$ of side $L\ge1$, with **unnormalized** integrals, and write $J_L f$ for restriction of a whole-space function to its centered fundamental cube interpreted periodically. Let $S^L_t$ be the unforced flow there. For each sufficiently large $L$ consider smooth solenoidal mean-zero launches with
$$
 \inf_{Y\in\mathcal P}\|f-J_LY\|_4<\delta .
 \tag{8}
$$
We first show that for fixed suitably small $\delta,\rho>0$ and all sufficiently large $L$ there is a time $d\in(1/4,5/8)$ and a center $z$, bounded independently of $L$, such that $w=S^L_t f$ exists through $d$ and
$$
 \sup_{t\le d}\|w(t)\|_4\le C_0,\qquad
 \inf_{Y\in\mathcal P}\|\mathcal D_{\rho,z} w(d)-J_{L/\rho}Y\|_4<\delta/3 .
 \tag{9}
$$
The dilation acts on periodic functions to give a torus of side $L/\rho$.

### Splitting the initial field

Take $\delta$ so that a $2\delta$ tube lies in (3), the times there satisfy $|T-1/2|<\rho_*^2/4$ and the centers have norm at most one. We may also assume a uniform regular $L^4$ bound through $1/2-\rho_*^2/4$, by compactness and continuity on fixed regular intervals. Make $\delta$ less than one quarter of the minimum norm on $\mathcal P$.

We use a uniform mild estimate on $\mathbb R^3$ and all these tori up to time one. The kernel of $e^{t\Delta}\mathbb P\operatorname{div}$ on the whole space satisfies
$$
 |K_t(x)|\le C(\sqrt t+|x|)^{-4}.
 \tag{10}
$$
The projection contributes third Gaussian derivatives integrated in heat time from $t$ to infinity. Summing the kernel over translations by $L\mathbb Z^3$ gives the periodic kernel by Fourier coefficients. On the centered cube all the noncentral images together are $O(L^{-4})$. Thus the $L^{4/3}$ kernel norms are bounded by $Ct^{-7/8}$, also giving uniform mild existence for small data through time one and perturbation bounds around any $L^4$-bounded path satisfying the mild equation up to a small $C_tL^4$ residual. To see the latter, the norm of the difference is bounded by the residual plus a constant times its convolution with $t^{-7/8}$ while in a unit tube about the path. Subdivide into short intervals to absorb the last segment and iterate. Bounded $L^4$ implies regular continuation by subcritical local existence. Shrink $\delta$ now so data of norm up to $2\delta$ have norm at most twice their initial norm through time one.

For large $L$, choose an annulus $R<|x|<8R$ inside $[L^{1/3},L^{2/3}]$ in radius, on which $\|f\|_4=o(1)$, uniformly by pigeonholing disjoint such annuli. With $\chi$ one through $R$ and zero beyond $2R$, split
$$
 f=J_L F+g,\qquad F=\chi f-b ,
$$
where $b$ is the zero extension of a divergence correction on $R<|x|<2R$. The source $\nabla\chi\cdot f$ has zero mean by solenoidality. The Bogovskiĭ right inverse on the fixed annulus and rescaling give $\operatorname{div}b=\nabla\chi\cdot f$ and $\|b\|_4\le CR\|\nabla\chi\cdot f\|_4=o(1)$. Both fields are solenoidal. Since $\mathcal P$ has uniformly small $L^4$ tails,
$$
 \operatorname{dist}_4(F,\mathcal P)\le\delta+o(1),\qquad
 \|g\|_4\le\delta+o(1),\qquad \|g\|_{L^4(|x|\le 8R)}=o(1).
$$
All choices can be measurable. For example minimize the annular norm over a finite ordered list, use fixed linear right inverses, and use the given continuous fit for $F$.

Choose $\rho>0$ after $\delta$, with $\rho<\min(\rho_*,1/16)$, $C\rho^{\gamma_*}<\delta/10$ in (3), and $3\rho^{1/4}<1/10$. Use
$$
 d=T(F)-\rho^2/2,\qquad z=z(F).
$$
The unforced flows $U=S_tF$ and $V=S^L_tg$ are uniformly bounded in $L^4$ up to $d$. For $U$ use the early bound and then (3) at scales down to $\rho$. For $V$ the bound is at most $3\delta$.

### Separation over the block

Uniformly up to $d$,
$$
 \|U(t)\|_{L^4(|x|>3R)}+
 \|V(t)\|_{L^4(|x|<4R)}=o(1).
 \tag{11}
$$
Indeed commute a smooth cutoff at scale $R$ through the mild equation. Use a cutoff zero through $2R$ and one outside $3R$ for $U$, and one through $4R$ and zero outside $6R$ for $V$. The heat commutator costs $C\sqrt t/R$ on $L^4$. The commutator with (10) from $L^2$ to $L^4$ costs $Ct^{-3/8}/R$, since multiplying the kernel by distance gives that $L^{4/3}$ bound without $1/R$. On the torus use periodic distance, with the image term contributing at most $C L^{-3/4}$ before division by $R$. The remaining nonlinear convolution uses the $L^4$ norm after cutoff times the full bound and $Ct^{-7/8}$. The same short-interval iteration proves (11).

The path $J_L U+V$ now solves the periodic mild equation from $f$ up to $o(1)$ in $C_tL^4$. Indeed the mixed products are $o(1)$ in $L^\infty L^2$ by (11). In transferring $U$'s equation, discard the part of $U\otimes U$ beyond $3R$ at the same cost. For the interior part, all noncentral images on the cube give a kernel error bounded by $C L^{-4}$ since $R/L\to0$. Its $L^4$ output norm is at most $C L^{3/4-4}R^{3/2}$ by the $L^2$ product bound. The heat term from $F$ has exponentially small image error. No solenoidality of the restricted path is needed for the residual comparison. Consequently $w=J_L U+V+o(1)$ on this segment. At rescaling the bounded shift can wrap only a boundary strip, whose $U$ contribution is negligible by (11). The $V$ term shrinks by $\rho^{1/4}$. This proves (9).

### A derivative budget independent of box size

Choose $a$ smooth, compactly supported and solenoidal with $L^4$ distance less than $\delta/4$ to some member of $\mathcal P$. This uses density of solenoidal test fields. Fix a large $M_0$ exceeding $\|\nabla a\|_2$. If (8) holds and $\|\nabla f\|_2\le M_0$, then
$$
 \sup_{t\le d}\|\nabla w(t)\|_2\le M_0+C_1,\qquad
 \int_0^d\|\Delta w\|_2^2\,dt\le C_2(M_0),
 \tag{12}
$$
where $C_1$ is independent of $M_0$. In fact differentiating the mild equation with one derivative on the product gives
$$
 \|\nabla w(t)\|_4\le C t^{-1/2}
       + C\int_0^t (t-s)^{-7/8}\|\nabla w(s)\|_4\,ds
 \le C' t^{-1/2}.
$$
The last bound follows by absorbing on a short initial segment with weight $t^{1/2}$ and then subdividing. The same derivative formula into $L^2$ uses $C(t-s)^{-1/2}\|w\|_4\|\nabla w\|_4$, integrable with uniform bound. This proves the first estimate in (12). For the second, use the standard mean-zero Sobolev estimate $\|v\|_6\le C\|\nabla v\|_2$ with constant independent of $L$ by scaling. In particular
$$
 \|v\cdot\nabla y\|_2
 \le C\|\nabla v\|_2\|\nabla y\|_2^{1/2}\|\Delta y\|_2^{1/2}.
 \tag{13}
$$
Test the equation with $-\Delta w$ and absorb by Young's inequality. Choose $M_0$ sufficiently large that $\rho^{1/2}(M_0+C_1+1)<M_0/2$.

We will use the following deterministic stability consequence. Write
$$
 \|v\|_{\mathcal X(J)}
   =\sup_{t\in J}(\|v(t)\|_4+\|\nabla v(t)\|_2)
        +\|\Delta v\|_{L^2(J;L^2)}.
$$
Suppose a mean-zero $v$ starts at $f$ and satisfies the mild equation with drift $\Delta v-\mathbb P(v\cdot\nabla v)$ up to an added force $F$ and an added continuous path $Z$ in the **mild** formula, $Z(0)=0$. There is no requirement that $v$ be solenoidal. The difference from $w$ through $d$, or any earlier time, is small in $\mathcal X$ if
$$
 \|F\|_{L^2_t L^2_x}+\|Z\|_{\mathcal X}
$$
is sufficiently small. This holds also for errors depending on $v$, up to a first exit from a unit $\mathcal X$ tube.

Indeed the heat integral of an $L^2_tL^2_x$ force has $\mathcal X$ norm bounded by a constant times its norm. For the derivative terms test by minus the Laplacian. For $L^4$ use the heat estimate $Ct^{-3/8}$ from $L^2$ and Cauchy–Schwarz in time. The free heat term is bounded in $\mathcal X$ by initial $L^4$ and gradient $L^2$. On a segment of length $\eta$, (13) gives a factor $\eta^{1/4}$ in the bilinear bound from $\mathcal X\times\mathcal X$ to $L^2_tL^2_x$ for advection. The bound (12) therefore permits absorption on segments of a fixed sufficiently short length. Restart $Z$ by subtracting the heat evolution of its initial value on each segment, at a cost controlled by its original norm. Iteration yields the assertion uniformly in $L$. This argument uses the advective form for $v$ even if its divergence is nonzero.

## 3. Transport and its stochastic pressure

On the physical scale $\ell$, resetting around $x_0$ at time $t_0$, use
$$
 U(t,x)=\ell u(t_0+\ell^2 t,x_0+\ell x),\qquad L=1/\ell.
$$
The deterministic coefficients in (1) are unchanged. Brownian scaling replaces $\sigma_j(x)$ by $\sigma_j(x_0+\ell x)$, which we denote again by $\sigma_j$. The derivative brings $\ell$ in the frequencies. No smallness of the velocity of the random translation itself follows. In what follows consider one normalized time block with $N\ell\le1$, write
$$
 \alpha=N\ell\sqrt I,\qquad D_j=\sigma_j\cdot\nabla,\qquad A_j=\mathbb P D_j .
$$
On solenoidal inputs, $A_j=D_j+B_j$, where the following formula defines $B_j$ even off the solenoidal subspace,
$$
 B_j u=-\nabla\Delta^{-1}\partial_k[(\partial_l\sigma_j^k)u_l].
 \tag{14}
$$
Use summed Cartesian indices $k,l$ and the zero-mean inverse Laplacian. Identity (14) follows by expanding $\operatorname{div}D_j u$. Since $A_j u$ is solenoidal, the extension $D_j+B_j$ also gives the correct square on solenoidal inputs.

We need three bounds,
$$
 \begin{aligned}
 \|B_j u\|_2 &\le C |c_j| N\ell\|u\|_2,\\
 \|\nabla B_j u\|_2 &\le C |c_j| N\ell
       (\|\nabla u\|_2+N\ell\|u\|_2),\\
 \|(B_j^2+[B_j,D_j])u\|_2
        &\le C c_j^2(N\ell)^2\|u\|_2 .
 \end{aligned}
 \tag{15}
$$
Only the commutator needs explanation. For a shear write $\kappa=2\pi\ell k_j$, $e=e_j$. Each of the two frequency shifts $q=\pm\kappa$ contributes, apart from its scalar Fourier coefficient, $i(e\cdot\xi)$ for $D_j$ on input frequency $\xi$. For $B_j$ it contributes $-i Q(\xi+q)e\,q^{\mathsf T}$, where $Q(\zeta)=\zeta\zeta^{\mathsf T}/|\zeta|^2$ and $Q(0)=0$. For the second shift $s=\pm\kappa$ from $D_j$, the commutator thus uses
$$
 (e\cdot\xi)\,[Q(\xi+q+s)-Q(\xi+q)]e\,q^{\mathsf T}.
$$
For $x=\xi+q$, $y=x+s$, the two rank-one projections at nonzero $x,y$ differ in operator norm by the sine of the angle. This follows by restriction to their plane. Since $e\cdot x=e\cdot y=e\cdot\xi$,
$$
 |e\cdot\xi|\,\|Q(y)-Q(x)\|\le |s|
 \tag{16}
$$
by taking the perpendicular component of $x=y-s$ to $y$. At zero input to either projection the prefactor vanishes. Summing the shift bounds proves (15), without a derivative of $u$ in the last line.

### The random coordinates

Start a fresh volume-preserving stochastic flow from identity,
$$
 d\phi_t=-\sum_j\sigma_j(\phi_t)\circ dW^j_t .
$$
The fields are smooth on a compact torus and solenoidal, giving smooth diffeomorphisms of determinant one by the usual stochastic flow theorem, or by the differentiated flow and the Stratonovich determinant rule. Write $T_t f=f\circ\phi_t$, $K_\phi=T_t K T_t^{-1}$. Then $v=T_t U$ satisfies, in Itô form,
$$
 \begin{aligned}
 dv={}&\left[\Delta_\phi v-
   \mathbb P_\phi\big(v\cdot\nabla_\phi v\big)
   +\tfrac12\sum_j(B_j^2+[B_j,D_j])_\phi v\right]dt\\
 &+\sum_j (B_j)_\phi v\,dW^j_t .
 \end{aligned}
 \tag{17}
$$
Here $\nabla_\phi$ denotes the conjugated derivatives. For clarity, Itô–Wentzell gives noise $T_t(A_j-D_j)U$ and additional drift
$$
 \tfrac12 T_t(A_j^2+D_j^2-2D_j A_j)U
       =\tfrac12 T_t(B_j^2+[B_j,D_j])U .
$$
These calculations apply on localizations at bounded high Sobolev norms, including for the stochastic pressure. Dropping it would incorrectly set all these remainders to zero.

Suppose, with a small $\epsilon$ chosen later,
$$
 \|D\phi-\mathrm{Id}\|_\infty+\|D^2\phi\|_\infty\le\epsilon .
 \tag{18}
$$
This bound does not restrict the displacement. Then $\mathbb P_\phi$ is an orthogonal projection in $L^2$ and
$$
 \|\mathbb P_\phi-\mathbb P\|_{2\to2}\le C\epsilon .
 \tag{19}
$$
In fact its range is $D\phi$ times the range of $\mathbb P$, by the divergence change of variables with unit determinant. Every unit vector in either range is within $C\epsilon$ of the other range. This bounds $(1-\mathbb P)\mathbb P_\phi$ and $(1-\mathbb P_\phi)\mathbb P$, giving (19) by subtraction and adjunction. By the chain rule,
$$
 \|(\Delta_\phi-\Delta)v\|_2
   \le C\epsilon(\|\Delta v\|_2+\|\nabla v\|_2).
$$
Also the difference of the two projected advections costs at most $C\epsilon\|v\|_6\|\nabla v\|_3$ in $L^2$. Since $v$ remains mean zero by volume preservation, (13) applies. Thus the errors from these two drifts are $O(\epsilon)$ in $L^2_tL^2_x$ on any part of the block where $v$ stays in the unit tube of §2.

## 4. Probability of losing a block

We give estimates uniform over (2). Constants below can depend on the selected tube and deterministic profile data.

### Flow deformation

The probability that (18) fails anywhere by time one is at most
$$
 C N^3\exp(-c/\alpha^2).
 \tag{20}
$$
To see this, change space once more to $y=N\ell x$, a torus of side $N$. In these variables $\Psi_t(y)=N\ell\,\phi_t(y/(N\ell))$ has diffusion coefficients with squared sup norms of derivatives through any fixed order summing to at most $C\alpha^2$. Each shear has zero directional derivative along itself, so the Itô drift is zero. We record details of the moment dependence to justify (20).

At each fixed $y$, for $p\ge4$ and $\alpha\sqrt p$ sufficiently small,
$$
 \left\|\sup_{t\le1}
       |D^k(\Psi_t-\mathrm{Id})(y)|\right\|_{L^p(\Pr)}
       \le C\alpha\sqrt p,\qquad k=1,2,3 .
 \tag{21}
$$
Use the continuous martingale maximal bound with constant $C\sqrt p$. For instance, stopping at the first absolute value $x$, the probability of then reaching $2x$ while total quadratic variation stays below $\delta^2 x^2$ is at most $2e^{-1/(2\delta^2)}$ times the probability of the first hit. This follows by the conditional exponential martingale inequality. Add the probability that quadratic variation exceeds that threshold, integrate the tails for the $p$-th moment and take $\delta=c/\sqrt p$ to absorb the first term. Coordinatewise application in fixed dimension suffices.

Differentiate the Itô flow. The first derivative satisfies a linear stochastic equation whose right side after the maximal estimate is at most $C\alpha\sqrt p$ times the first derivative supremum norm in $L^p$. Absorb for the increment from identity. The same linear term appears at the next orders. The other terms are products of lower derivatives of total order at most three, bounded by Hölder using exponents up to $3p$ for first derivatives and $3p/2$ for second derivatives, taking the smallness constant correspondingly smaller. This proves (21) successively, with localization if needed.

On each unit cube the $W^{1,4}$ bound into $L^\infty$ and Minkowski's inequality give the same estimate for the spatial and temporal suprema for $k=1,2$. On undoing the change of space the first derivative is unchanged and the second gets the factor $N\ell\le1$. Choose $p$ of order $\epsilon^2/\alpha^2$ with a sufficiently small prefactor. Markov's inequality then gives the exponential bound per cube. Sum over $N^3$ cubes. If this choice gives $p<4$, increase the constant in (20) to use the trivial bound.

### Remaining pressure noise

Suppose $\|f\|_2\le K$ at the block start. The original Stratonovich operators are skew on solenoidal $L^2$, so exactly
$$
 \|U(t)\|_2^2+2\int_0^t\|\nabla U\|_2^2=\|f\|_2^2
 \tag{22}
$$
up to loss of regularity. In particular $\|v\|_2\le K$. Stop at loss of (18), departure of $v$ from the unit tube around $w$ in §2, or the end of regular evolution or the block, whichever is first. One may first stop at a high Sobolev bound and let it increase. By (15) and (18) the additional Itô drift in (17) has $L^2_tL^2_x$ norm at most $C\alpha^2 K$, while
$$
 \sum_j \|(B_j)_\phi v\|_{H^1}^2\le C\alpha^2(1+K^2)=Q .
$$
The constant absorbs the fixed bound on $\|\nabla v\|_2$ in the tube. Let $Z$ be the stochastic heat convolution of these stopped diffusion coefficients with zero initial data. For a fixed small $b>0$,
$$
 \Pr\left(\sup_{t\le1}\|Z(t)\|_{H^1}^2+
                 \int_0^1\|\Delta Z\|_2^2\,dt>b^2\right)
            \le C_b\exp(-c_b/Q).
 \tag{23}
$$
Indeed apply Itô's formula to $\|Z\|_{H^1}^2$, or first do so with Fourier truncation. After adding twice the integral of $\|\nabla Z\|_{H^1}^2$, the resulting process equals a drift bounded by $Q$ in total and a martingale whose quadratic variation rate is at most $4Q\|Z\|_{H^1}^2$. Stop when the process reaches $b^2/2$. Without such a hit the event on the left cannot occur. If $Q<b^2/4$, a hit requires martingale size at least $b^2/4$ while its quadratic variation is at most $2Qb^2$. This gives (23). For larger $Q$ use the trivial bound.

The mean-zero $Z$ has $\mathcal X$ norm bounded by $C b$ off this event, by Sobolev interpolation. Take $\epsilon,b$ sufficiently small and $\alpha^2(1+K^2)$ sufficiently small. The deterministic comparison in §2 with (17)–(19) now keeps $v$ arbitrarily close to $w$ in $\mathcal X$ through $d$, provided the solution survives and neither bad event occurs. The stop at the boundary of the tube is excluded by strict improvement. In this use of stochastic convolution the multiplication operators are adapted. No bound on a stochastic integral with an anticipative kernel is needed.

### Returning in the original coordinates

The new center in the normalized physical variables is $\phi_d(z)$. The rescaled $U(d)$ is the rescaled $v(d)$ composed with
$$
 x\longmapsto
 \frac{\phi_d^{-1}(\phi_d(z)+\rho x)-z}{\rho}.
$$
This map of the length $L/\rho$ torus preserves volume, fixes zero and has derivative within $C\epsilon$ of identity. Composition thus preserves the $L^4$ error in (9) and moves the target $J_{L/\rho}Y$ arbitrarily little in $L^4$ for small $\epsilon$ and large $L$, uniformly in $Y$. Approximate the compact family by finitely many smooth compactly supported fields, then use the derivative bound on a fixed ball and the inverse bound on the support. The gradient norm of the new field is bounded by
$$
 (1+C\epsilon)\rho^{1/2}(M_0+C_1+1)<M_0.
$$
Thus if the initial launch satisfies (8) and $\|\nabla f\|_2\le M_0$, the next one satisfies both with strict slack, say $\delta$ replaced by $3\delta/4$ in (8). This conclusion holds except for earlier termination or a bad event of probability at most
$$
 C N^3 \exp\!\left(-\frac{c}{I N^2\ell^2(1+K^2)}\right).
 \tag{24}
$$
The constants can be enlarged to cover also the regime where $\alpha^2(1+K^2)$ was too large for the stability argument. All estimates hold conditionally at a restarting time by Brownian independence after that time, with the initial state, scale, center and planned duration then known.

## 5. Iteration and the critical ball

Take the initial center zero and length $r$, so (4) becomes $a$ on a large box. Take $r_*$ small enough for all the preceding large-box estimates and $2r_*^2<1$. After each successful block reduce length by $\rho$, resetting time and center as in §4. The starts are stopping times. The planned duration is measurable at the start and the new center is determined at the end on survival. Write $\ell_j=r\rho^j$. The total physical time of infinitely many blocks is bounded by
$$
 \frac{5r^2}{8(1-\rho^2)}<r^2.
$$
If every block succeeds, regularity through this interval is impossible. Indeed (8) gives a uniform positive lower bound on the normalized norm since $J_LY$ retains almost all its $L^4$ mass uniformly on $\mathcal P$ for large $L$. Undoing scaling gives at least $c\ell_j^{-1/4}$ in the original $L^4$ norm at block starts.

By (22) the initial energy bound on block $j$ is
$$
 K_j^2\le \ell_j^{-1}\|u_{0,r}\|_2^2=\|a\|_2^2 r/\ell_j .
$$
Consequently (24) at this step is at most
$$
 C N^3\exp\!\left(-\frac{c}{I N^2 r^2\rho^j}\right).
 \tag{25}
$$
Union bounding the successive conditional losses gives (5), using the trivial probability bound if $I N^2 r^2$ is large. With zero noise the deterministic construction alone returns at every step. This proves the critical-ball and growth assertions.

We retain a second conclusion from the same calculation. At any sufficiently late scale $\ell_j$, a state obeying (8), the derivative budget and the same physical energy bound has conditional probability at least $1/2$ of breakdown within $\ell_j^2$. Indeed start (25) at index $j$ large enough that $N\ell_j\le1$ and the remaining sum is small. The original product $Nr$ need not be small. We next reach such a state with positive probability or else have earlier breakdown.

## 6. A fixed launch against any finite system

In this section the coefficients are fixed and estimates need not be uniform in them. Ordinary smallness of the Brownian path alone is insufficient for the argument, since the projected transport operators can fail to commute. We use smallness of the Brownian path together with its iterated integrals.

### A weak support argument

Fix a regular time interval $[0,T]$, $T\le1$, for the **deterministic** evolution $u^0$ from the chosen smooth launch. Fix $1/3<\beta<1/2$ and write
$$
 W_{st}=W_t-W_s,\qquad
 \mathbb W^{ij}_{st}=\int_s^t (W_r^i-W_s^i)\circ dW_r^j,\qquad
 \eta=\sup_{s<t}\left(
 \frac{|W_{st}|}{(t-s)^\beta}
 +\frac{|\mathbb W_{st}|^{1/2}}{(t-s)^\beta}\right).
$$
There is positive probability of $\eta$ smaller than any prescribed positive constant. See [Friz and Victoir, Theorem 30](https://arxiv.org/abs/math/0308238), using the zero Cameron–Martin path and modulus $x^\beta$.

We claim that on survival through $T$ the stochastic paths approach $u^0$ in $L^2(0,T;H^1)$ as $\eta\to0$, outside a null set. This claim is only an implication on the surviving paths. For detail we give the weak estimate and compactness argument.

Let $F(u)=\Delta u-\mathbb P\operatorname{div}(u\otimes u)$ and set $A_i=\mathbb P(\sigma_i\cdot\nabla)$ in the original coordinates. Each $A_i$ loses one Sobolev derivative. By (22), $u$ is uniformly bounded in $L^2$ and $F(u)$ in $H^{-3}$, using $H^3\hookrightarrow W^{1,\infty}$ for the product pairing. With $\delta u_{st}=u_t-u_s$ use the expansion
$$
 \delta u_{st}=\int_s^t F(u_r)\,dr
     + A_i u_s W^i_{st}+A_j A_i u_s\mathbb W^{ij}_{st}+R_{st}.
 \tag{26}
$$
In this section repeated noise indices are summed. On regular paths the following two quantities are finite,
$$
 D_1=\sup_{s<t}\frac{\|\delta u_{st}\|_{H^{-2}}}{(t-s)^\beta},
 \qquad
 D_2=\sup_{s<t}\frac{\|\delta u_{st}-A_i u_s W^i_{st}\|_{H^{-3}}}{(t-s)^{2\beta}} .
$$
Also $R$ sums to zero on refining dyadic partitions of intervals with dyadic endpoints, by which we mean the sum tends to zero in $H^{-4}$.

Here are direct justifications of these regular-path facts. Localize at bounded high Sobolev norms, for instance $H^6$. In Itô form the drift is $F+\tfrac12 A_i^2u$. On an interval of length $h$ the increment in $H^4$ has $L^p(\Pr)$ size $O_p(h^{1/2})$ by the martingale moment bound. Subtracting $A_i u_s W^i_{st}$ leaves size $O_p(h)$ in $H^3$ by using that increment estimate inside the stochastic integral. These bounds can be applied to stopped increments with stopped first-level drivers, and hence on paths surviving the localization through $T$. With arbitrarily large $p$, the dyadic bounds of orders $\beta,2\beta$ follow by summability over all adjacent dyadic intervals. They extend to every interval by decomposing into at most two dyadic pieces of each size and using the product of a velocity increment and a Brownian increment as the extra term when joining the second remainders. For the claim on $R$, on a refining partition the first-level sum tends to the Itô integral, the centered Itô second levels sum to zero with the displayed adapted coefficients, and the diagonal corrections converge to $\tfrac12\int A_i^2u$. These convergences hold almost surely along dyadic refinements by the same localization, Itô isometry with squared errors $O(h)$ for the martingale terms and continuity for the drift. Use a countable exhaustion of the regular paths. One can take dyadic points with respect to the given interval $[0,T]$.

Subtract (26) on adjacent intervals $[s,b],[b,t]$ from its value on $[s,t]$. The cross term $W_{sb}^i W_{bt}^j$ of the second level cancels the corresponding first increment, giving
$$
 \|R_{st}-R_{sb}-R_{bt}\|_{H^{-4}}
 \le C(\eta D_2+\eta^2D_1)(t-s)^{3\beta}.
$$
Bisection and summation, using $3\beta>1$, bound $R_{st}$ by the same right side with another constant. First use dyadic endpoints, then continuity.

For $h=t-s$, split at spatial frequency $h^{-\beta}$. At higher frequencies the $H^{-2}$ norm of $\delta u$ is at most $Ch^\beta$ by the uniform $H^{-1}$ bound. For the second remainder at high frequencies, going from $H^{-1}$ to $H^{-3}$ gains $h^{2\beta}$ on $\delta u$, and from $H^{-2}$ to $H^{-3}$ gains $h^\beta$ on $A_i u_s W^i_{st}$. At lower frequencies apply (26). The drift integral and second-level term in $H^{-3}$ cost $C(h+\eta^2 h^{2\beta})$, the first-level term in $H^{-2}$ costs $C\eta h^\beta$, and each extra derivative on the low part costs $C h^{-\beta}$. For $\eta\le1$ this gives
$$
 D_1+D_2\le C+C\eta(D_1+D_2).
$$
Absorption shows that the difference between $\delta u$ and the drift integral of $F$ tends uniformly to zero in $H^{-4}$.

For any sequence of such surviving paths with $\eta\to0$, the uniform $D_1$ and energy bounds give subsequential convergence in $C_t H^{-1}$ by compactness and interpolation, and in $L^2_tL^2$ by the integrated $H^1$ bound. The limit solves the unforced equation in distributions by (26) and strong product convergence. It obeys the energy inequality from time zero by weak lower semicontinuity, with weak $L^2$ continuity supplied by $C_t H^{-1}$ and the uniform energy bound. Weak–strong uniqueness identifies the limit with $u^0$. Indeed test against the smooth solution and use its bounded gradient in the relative energy inequality. The exact equality (22), weak convergence at $T$ and equality for $u^0$ give convergence of the integrated squared gradient norms as well. This proves the claim in $L^2(0,T;H^1)$ by the subsequence criterion.

### Connecting the two parts of the evolution

In the deterministic iteration from (4), fix a late block start at time $t_j<r^2$ where the second conclusion of §5 applies to the finite noise system under consideration. At that time the rescaled state obeys the tube and derivative bounds with strict slack. Since $j$ is now fixed, these conditions hold on an open physical $H^1$ neighborhood of the deterministic state, using the same center and length $\ell_j$. Choose a short closed time window beginning at $t_j$ and ending at $T<r^2$ while the deterministic path stays in a smaller such neighborhood, all within its regular interval.

On a sufficiently small enhanced Brownian event, either $\tau\le T$ or the path enters the larger neighborhood in that window. Otherwise the $L^2_tH^1$ comparison would fail on the whole window. The event has positive probability. If early breakdown already has positive probability we are done. Otherwise there is a fixed time in the window with positive probability of reaching that neighborhood on survival, by continuity and a countable dense set. At that time (22) supplies the physical energy bound. Discard the future part of the small-path condition and apply the conditional estimate in §5 from the reached state. With probability at least $1/2$ given this start the lifetime ends within $\ell_j^2$, hence by $2r^2$. This proves (6).

## 7. Two extensions

### A weighted frequency bound

Even a mode of extremely small amplitude can change the largest frequency $N$. For a bound accounting for this, let
$$
 A_j^2=\sum_i c_i^2|k_i|^{2j},\qquad
 H=\left\lceil\sqrt{A_3/A_1}\right\rceil
$$
when $I>0$, using $A_j$ here only for frequency moments. Then $1\le H\le N$. Without assuming $Nr\le1$, (5) strengthens to
$$
 \Pr(\tau>2r^2)\le
 C H^3\exp\!\left(-\frac{c}{A_1^2 r^2(1+H^2r^2)}\right).
 \tag{27}
$$
In (15) use each actual $|k_j|$ in place of $N$. The summed drift coefficient is bounded by $C\ell^2 A_1^2$. For the stochastic term, $A_2^2\le A_1 A_3\le H^2 A_1^2$ gives the new bound $C\ell^2 A_1^2(1+H^2\ell^2)(1+K^2)$ in place of $Q$. For the flow estimate use $y=H\ell x$. The squared sup norms of diffusion derivatives of each order from one to three now sum to at most $C\ell^2 A_1^2$. These are the only derivatives needed in (21). On returning to the original coordinates the second derivative costs $H\ell$, possibly above one. Use (21) with threshold divided by $\max(1,H\ell)$ and sum over $H^3$ cubes. This gives (24) with the new prefactor and exponential scale. The same geometric summation proves (27).

### Smooth fields beyond Fourier shears

The obstruction persists without the shear structure. In (1) take any fixed finite or countable collection of divergence-free mean-zero fields with
$$
 \sum_j\|\sigma_j\|_{C^{10}}^2<\infty.
$$
Use the high-order local solution as above. Then (6) holds for the very same launches. Moreover for each integer $N\ge1$ put
$$
 I_N=\sum_i\max_{0\le j\le4}
     N^{-2j}\|\nabla^j\sigma_i\|_\infty^2 .
$$
This $N$ is a free parameter, with no spectral cutoff assumption. There are constants as in (5) with
$$
 \Pr(\tau>2r^2)
 \le C N^3\exp\!\left(-\frac{c}{I_N N^2r^2(1+N^2r^2)}\right).
 \tag{28}
$$
In particular for fixed fields take $N=1$ to see exponential decay in $1/r^2$ with a system-dependent constant.

Here is the pressure argument. On a block with scaled field $\sigma$, omit the index and put $D=\sigma\cdot\nabla$, $A=\nabla\sigma$ as a matrix of multiplication operators, $Q=1-\mathbb P$. Then (14) is $B=-QA$ and
$$
 [\mathbb P,D]\mathbb P=-QA\mathbb P,\qquad
 [\mathbb P,D]Q=-\mathbb P A^{\mathsf T}Q,\qquad
 [B,D]=[\mathbb P,D]A+Q(DA).
$$
The first equality follows from (14). For the second, $D\nabla h=\nabla(Dh)-A^{\mathsf T}\nabla h$. In the last term $D$ differentiates the matrix alone. This gives the commutator bound $2\|\nabla\sigma\|_\infty^2+\|\sigma\|_\infty\|\nabla^2\sigma\|_\infty$ on $L^2$. Thus the preceding weighted argument applies with first and second derivative bounds squared and summed at most $\ell^2 N^2 I_N$ and $\ell^4 N^4 I_N$, and summed correction bound $C\ell^2 N^2 I_N$.

With $y=N\ell x$ the diffusion derivatives through third order have squared sup norms summing to at most $\alpha^2=\ell^2N^2I_N$. There is an additional Itô drift from the flow correction. Its derivatives through third order are bounded by $C\alpha^2$ by the fourth-derivative condition. This gives the same moment induction with $C(\alpha\sqrt p+\alpha^2)$ in place of $C\alpha\sqrt p$. The differentiations and change of variables extend to the countable system by the smooth stochastic flow and Itô–Wentzell formulas, with absolutely convergent drift series and square summable diffusion derivatives on Sobolev stops. Equivalently for the change of coordinates, test the equation against a smooth field transported by the inverse flow and use Itô's product rule, whose coefficient sums converge by the same bounds. As for (27), this proves (28) and the late-block estimate.

For (6) with countably many fields, consider the Hilbert Brownian motion $X=\sum_i \sigma_i W^i$ in the divergence-free mean-zero $H^9$ space. Its covariance has finite trace. In an orthonormal eigenbasis $(e_i)$ the coordinates are independent Brownian motions with variances given by the eigenvalues per unit time, allowing zero coordinates. Use these drivers in (26) with operators $\mathbb P(e_i\cdot\nabla)$. This is the same equation by linearity of the stochastic integral in the driving field, with the quadratic correction obtained by contracting with its covariance. Both statements also follow by expanding $\sigma_j$ in this basis in the Itô equation and passing to limits by square summability.

These operators are square summable in operator norm on the Sobolev steps used there. Indeed $\sum_i\|e_i\|_{C^5}^2\le C\sum_i\|e_i\|_{H^7}^2<\infty$ by Sobolev embedding and the Hilbert–Schmidt embedding $H^9\to H^7$ in dimension three. The product rule and duality give the one-derivative costs, including the negative orders in (26). The increment and second-level estimates thus extend to this $X$ and its Hilbert tensor lift. The product operators are square summable over pairs, and the Itô isometry and martingale moment bounds apply to the converging series.

For completeness the enhanced small-ball assertion also passes to this lift. Fix the desired $\beta$-Hölder bound and use the finite-dimensional result on the first $m$ coordinates, with a smaller tolerance. For the remaining independent coordinates the trace $a_m=\sum_{j>m}d_j$ tends to zero. On intervals of length $h$ their first- and second-level increments have $L^p(\Pr)$ sizes at most $C_p\sqrt{a_m h}$ and $C_p a_m h$, respectively, by the martingale moment bound including the diagonal correction. Conditional on the first coordinates with Hölder norm at most one, the mixed integral of their increments against the tail has $L^p$ size at most $C_p\sqrt{a_m}\, h^{\beta+1/2}$ by conditional Gaussianity. The reverse integral follows by integration by parts. These estimates give the required small Hölder norms for all tail and mixed terms with conditional probability at least $1/2$ for large $m$. Indeed apply Markov on the $2^n$ dyadic intervals at level $n$ with thresholds proportional to $h^\beta,h^{2\beta}$ and take $p(1/2-\beta)>1$. Pass to all intervals by dyadic decomposition using the second-level cross-product rule. The bound is uniform on the head event even if that event has very small probability. This verifies the support step and completes the extension.

## 8. Interpretation

The order in (7) is a necessary bound. We have no matching sufficiency estimate and no claim that the logarithm is necessary. A fixed finite collection of transport modes becomes close to translation over the shrinking fluid region. Translation can move the center freely. What must remain small in the proof is deformation, together with the pressure terms coming from projection. This differs from additive forcing of a fluid from rest. In fact zero data stay zero in (1). The summability condition in §7 is substantial. No conclusion for general rough spatial coefficients is asserted. None of the estimates certifies the stable deterministic input.

### Checking the scale in a solvable flow

For the single shear $\sigma=c e_1\sin(2\pi N x_2)$ the flow of the negative noise is exactly $\phi_t(x)=x-c W_t e_1\sin(2\pi N x_2)$. Set $b=2\pi N |c|r$. Over $0\le t\le r^2$ the probability that $\|D\phi_t-1\|_\infty$ ever exceeds one is
$$
 2\sum_{j\ge0}(-1)^j
   \operatorname{erfc}\!\left(\frac{2j+1}{\sqrt{2}\,b}\right)
 =1-\frac4\pi\sum_{j\ge0}
 \frac{(-1)^j}{2j+1}
 e^{-\pi^2b^2(2j+1)^2/8}.
$$
These are the reflected Gaussian and Dirichlet heat expansions for exit of a standard Brownian motion from $(-1/b,1/b)$ by time one. Thus the small-$b$ exponential cost in the deformation estimate occurs even for one mode. The probability is about $0.000127$ at $b=0.25$ and $0.6292$ at $b=1$. This calculation concerns the change of coordinates alone. A large deformation does not imply either survival or breakdown.

Run `python3 check.py` to compare the two series and reproduce the curve. The same script uses exact fractions to check the ordered Fourier shifts in the pressure and Itô corrections, including the zero mode, and the transform of the divergence condition under a shear. The Lean file verifies seven algebraic steps. Neither computation verifies stochastic compactness or the deterministic collapse.
