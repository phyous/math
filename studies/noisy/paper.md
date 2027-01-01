## Abstract

Can a white-in-time random body force keep three-dimensional Navier–Stokes flow regular? We prove a conditional result in the other direction. Suppose the deterministic whole-space equation has one stable collapse of the kind reported in OpenAI's Navier–Stokes Paper V. Then a single Brownian motion acting through a generic smooth spatial field gives **almost sure finite-time loss of regularity**, starting from every $H^3$ velocity, including rest. One field works at all positive viscosities and noise strengths, even in the presence of other independent smooth additive noise. Here generic means a dense countable intersection of open sets in the specified function space.

We prove all polynomial lifetime moments. A low-frequency condition gives an exponential tail. For sufficiently small initial data and noise amplitude $\varepsilon$ the mean lifetime is between $\exp(c/\varepsilon^2)$ and $\exp(C/\varepsilon^2)$ under a weaker low-frequency condition. The argument uses the time spent at bounded enstrophy, without a Poincaré inequality. A localization argument makes a single spatial direction effective even when the rest of that direction is much larger and moves with exactly the same Brownian motion.

We state the deterministic input separately. We have not verified the announced construction. The lifetime concerns the maximal strong solution in $\mathbb R^3$. We draw no conclusion about uniqueness or continuation of weak solutions.

## 1. The question and the result

[Flandoli and Luo, §1.1](https://arxiv.org/abs/1910.05742) describe the question of regularization by additive noise and distinguish regularity at each fixed time almost surely from absence of random singular times. Their positive result concerns transport noise, as does [Agresti, Theorem 4.1](https://arxiv.org/abs/2607.15140) for global smoothness with high probability on the torus. Other positive results use special multiplicative coefficients, for instance [Brzeźniak, Zhang and Zhou, Theorem 3.8](https://arxiv.org/abs/2609.08284). A close precedent for a negative result is [Romito, Proposition 5.3 and Theorem 6.2](https://arxiv.org/abs/1111.0536). There recurrence and a uniform probability of explosion give almost sure blowup in a viscous dyadic model. We address the actual incompressible equation, using an explicit deterministic hypothesis. The issue includes whether a single arbitrarily weak noise direction can cause eventual singularity even from rest.

Let $H^k_\sigma$ and $L^q_\sigma$ be the divergence-free real spaces on $\mathbb R^3$. Let $\mathbb P$ denote Leray projection. Consider
$$
 \mathrm du=(\nu\Delta u-\mathbb P\operatorname{div}(u\otimes u))\,\mathrm dt+G\,\mathrm dW_t,\qquad
 u(0)=u_0\in H^3_\sigma,\quad \nu>0.
 \tag{1}
$$
Here $W$ is cylindrical Brownian motion on a separable real Hilbert space and $G$ is deterministic Hilbert–Schmidt into $H^5_\sigma$. This includes $G\,\mathrm dW=g\,\mathrm d\beta$ with just one scalar Brownian motion. Let $\tau$ be the maximal $H^3$ lifetime. Write
$$
 S=\|G\|_{\mathrm{HS}(L^2)}^2,\qquad
 \mathcal R(G)=\overline{\operatorname{ran}G}^{\,H^5}.
$$
All assertions for every initial state are for each fixed state, without asserting a common probability-one event over uncountably many choices.

### Deterministic input

The only blowup input is the following **uniform fit property** of the unforced equation at viscosity one. Write $S_t f$ for its solution from $f$ and $\mathcal D_{r,z} f(x)=r f(z+rx)$. Assume a nonempty compact set $\mathcal P\subset L^4_\sigma$ excluding zero, with the following properties.

* From each $Y\in\mathcal P$, $S_tY$ is regular for $0\le t<1/2$.
* For every $f$ in some fixed $L^4_\sigma$ neighborhood of $\mathcal P$ there are $T(f)>0$ and $z(f)\in\mathbb R^3$ with regular evolution up to $T(f)$, excluding the endpoint. Uniformly as $\operatorname{dist}_4(f,\mathcal P)\to0$, $T(f)\to1/2$. With common positive $C,\gamma,r_0$, for $0<r\le r_0$,
$$
 \operatorname{dist}_4\!\left(\mathcal D_{r,z(f)}
          S_{T(f)-r^2/2} f,\mathcal P\right)\le C r^\gamma .
 \tag{2}
$$
One may shrink $r_0$ so all the times are positive.

[OpenAI, Robust blowup in unforced 3D Navier–Stokes V, Theorem 1.5, (7.3) and Lemma 7.6](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf) would supply this input. Take the compact set of phases and orientations of one nonzero returning profile of transverse rank four. These are the ancient slices with settings $(1/2,0,Y)$. The fitted tracking estimate at scale time $-\log r$ gives (2). Common constants follow by fixing one tolerance in Lemma 7.6. Further shrinking the neighborhood makes the fitted time as close to $1/2$ as desired by continuity and exactness on the poses. This invocation is conditional throughout. One singular deterministic trajectory alone gives no such premise.

### Statements

**Theorem 1.** Assume the uniform fit property. There is a dense $G_\delta$ set $\mathcal U\subset H^5_\sigma$ such that if $\mathcal R(G)$ meets $\mathcal U$, then
$$
 \Pr(\tau<\infty)=1,\qquad \mathbb E\,\tau^m<\infty\quad(m>0).
 \tag{3}
$$
The same set restricts to a dense $G_\delta$ in the space of fields in every $H^k_\sigma$, with its usual countable seminorms, also if we include the homogeneous $\dot H^{-1}$ norm. Thus one may take any nonzero multiple of one such smooth field as a single noise coefficient. Any independent additive noise satisfying the stated Hilbert–Schmidt assumption can be added. Dense range in $H^5_\sigma$ is another sufficient condition.

If, for $0<s\le1$, we additionally have
$$
 \|G\|_{\mathrm{HS}(\dot H^{-s})}^2
 =\sum_j\int_{\mathbb R^3} |\xi|^{-2s}|\widehat{Ge_j}(\xi)|^2\,d\xi<\infty ,
 \tag{4}
$$
using an orthonormal basis and unitary Fourier transform, then $\Pr(\tau>T)\le C\exp(-cT^s)$. In particular (4) with $s=1$ gives a finite exponential moment.

**Compact version.** Given a compact viscosity interval in $(0,\infty)$ and a bound on $S$, one smooth compactly supported solenoidal field $g$ suffices, in the sense that $g\in\mathcal R(G)$ gives finite mean lifetime and the tail bound under (4). The field can instead have smooth Fourier transform supported in a bounded annulus. The claim of a common compact field is for the indicated parameter range. There is no required positive lower bound on its noise strength.

**Theorem 2.** Assume the uniform fit property, let $\mathcal R(G)$ meet $\mathcal U$ and use noise $\varepsilon G$ at fixed $\nu$. Denote the lifetime by $\tau_\varepsilon$ and the unforced lifetime by $\tau_0$. Then every interval $(a,b)$ with $0\le a<b<\infty$ and $a<\tau_0$ has positive lifetime probability at every $\varepsilon>0$. For sufficiently small $\varepsilon$,
$$
 \Pr(a<\tau_\varepsilon<b)\ge \exp(-C_{a,b}/\varepsilon^2).
 \tag{5}
$$
If $b<\tau_0$, an upper bound $\exp(-c_b/\varepsilon^2)$ also holds. With dense range one may omit $a<\tau_0$ from the lower bound.

If (4) holds with $s\ge1/2$ and the weak-$L^3$ norm of $u_0$ is sufficiently small depending on $\nu$, then for some $0<c<C<\infty$,
$$
 e^{c/\varepsilon^2}\le\mathbb E\,\tau_\varepsilon\le e^{C/\varepsilon^2}
 \qquad (0<\varepsilon\ll1).
 \tag{6}
$$
This last statement holds also for the compact version with a positive upper bound on $S$, at a viscosity in its interval. The constants are not claimed to be optimal or numerically known.

The small-noise lower bound in (6) will be unconditional. For the upper bounds on lifetime, §§2–4 construct a single event of future increments forcing explosion from **all** launches at bounded enstrophy. The event can be exceedingly rare. Sections 5–6 prove that the process cannot avoid such trials indefinitely and give the time scales.

## 2. A robust pulse

### Pathwise formulation

For a realized path $Z=GW\in C([0,T],H^5_\sigma)$ starting at zero, solve for $u-Z$ with the usual projected nonlinearity at $u$ and the additional source $\nu\Delta Z$. The $H^3$ algebra bound and the one-derivative heat estimate $Ct^{-1/2}$ give contraction on short times, pathwise uniqueness, continuous dependence through regular segments and continuation until the norm diverges. This construction is adapted, with restarting at a deterministic time using fresh increments. In $L^q_\sigma$ for $q=4,6$ the bilinear kernel bound from $L^{q/2}$ to $L^q$ is $C_\nu t^{-1/2-3/(2q)}$, again integrable. These bounds follow from the Gaussian heat estimates and $L^p$ boundedness of $\mathbb P$.

Bounded $L^6$ on a finite interval precludes earlier $H^3$ explosion. Indeed first bound $L^{12}$ by the mild equation using $L^3$ products and derivative cost $Ct^{-7/8}$, then $L^\infty$ using $L^6$ products and cost $Ct^{-3/4}$. Use $\mathbb P$ on the input Lebesgue space before heat smoothing. The tame product bound $\|u\otimes u\|_{H^3}\le C\|u\|_\infty\|u\|_{H^3}$ and successive short intervals give persistence in $H^3$. All path terms above are bounded in $H^3$ on finite intervals. In particular the small $L^6$ solutions used below can have large but finite energy.

### Stability with errors on the whole time interval

In this section time and space have been scaled to unit viscosity. Consider the mild equation
$$
 X_t=\Delta X-\mathbb P\operatorname{div}
   (X\otimes X+B\otimes X+X\otimes B+C)+\mathbb P F .
 \tag{7}
$$
We use $B,C,F$ for an auxiliary field, tensor and force. They can vary in time. Write
$$
 \mathcal E=\|B\|_{L^\infty_t L^6_x}
       +\|C\|_{L^\infty_t L^3_x}
       +\|F\|_{L^\infty_t L^2_x}.
$$
On a bounded time interval and about an unperturbed path bounded in $L^4$, small $\mathcal E$ and small $L^4$ launch error give a uniformly small $L^4$ error. In fact the derivative kernel for $B\otimes X$ maps $L^{12/5}$ to $L^4$ at cost $Ct^{-3/4}$. The costs for $C,F$ are $Ct^{-5/8},Ct^{-3/8}$ respectively. Together with $Ct^{-7/8}$ for the quadratic term this gives the assertion by subdividing into intervals with contraction factor at most $1/2$ on a unit tube about the bounded path. Only the bound and interval length enter the number of subintervals. This is an a priori comparison whenever an $L^4$ mild solution exists. The error fields need not be independent of $X$.

**Lemma 3.** Under (2) there is a smooth compactly supported solenoidal field $a$ and a smooth monotone ramp $\beta$, zero at and before time zero and one from some time $h<1$ on, with the following property. Add $a\beta'(t)$ to (7). If $\|X(0)\|_4+\mathcal E$ is sufficiently small, no $C([0,2],L^4_\sigma)$ mild solution exists.

**Proof.** First work without the ramp and start sufficiently near $\mathcal P$. Take $r_0<1/4$ as in (2). Shrink the tube about $\mathcal P$ so that
$$
 |T(f)-1/2|\le r_0^2/4
$$
and the unforced paths are uniformly bounded in $L^4$ through time $1/2-r_0^2/4$. This uses compactness and regular dependence through a fixed regular interval. Fix a tube radius $\delta$ now, also smaller than half the minimum norm on $\mathcal P$. Choose $0<\rho<r_0$ with $C\rho^\gamma<\delta/4$. From any $f$ in the tube run a block of duration
$$
 d(f)=T(f)-\rho^2/2 .
$$
It lies between $1/4$ and $5/8$. The unforced trajectories are uniformly bounded through these blocks. The early bound just chosen overlaps the range of (2), and at scales $r\in[\rho,r_0]$ that estimate bounds the physical norm by a constant times $\rho^{-1/4}$.

By the comparison for (7) choose a common small tolerance on $\mathcal E$ so that, at block end and after applying $\mathcal D_{\rho,z(f)}$, the perturbed and unperturbed states differ by less than $\delta/4$ in $L^4$. The rescaling multiplies this norm by $\rho^{1/4}$. Thus the new state lies back in the tube. Under this change of units, with time reset and dilated by $\rho^2$, the three error fields have amplitude factors $\rho,\rho^2,\rho^3$, and hence norm factors $\rho^{1/2},\rho,\rho^{3/2}$. The same comparison works again. The sum of physical durations is at most $(5/8)/(1-\rho^2)<1$. Yet the original $L^4$ norm at block starts is bounded below by a positive multiple of $\rho^{-j/4}$ at step $j$. This contradicts continuity through time one. No convergence of the fitted sites or orientations is needed.

Approximate any $Y\in\mathcal P$ to within $\delta/4$ in $L^4$ by such an $a$, using density of solenoidal test fields. Take $\beta$ increasing from zero to one over $[0,h]$. In the mild equation its contribution differs uniformly from $\beta(t)a$ by at most $\sup_{0\le t\le h}\|e^{t\Delta}a-a\|_4$. The quadratic term on a fixed bounded path costs $O(h^{1/8})$. A first-exit estimate on the ball of radius $2+2\|a\|_4$ now puts the state at $h$ inside the tube for small $h$ and small $\|X(0)\|_4+\mathcal E$. Apply the preceding argument. $\square$

## 3. A pulse far from other forcing

If the prescribed force were just the pulse in Lemma 3, we could proceed to probability immediately. The following step permits a large second force multiplied by the **same** ramp. It is needed for genericity among single spatial fields.

**Lemma 4.** Fix $M_0<\infty$. Consider a divergence-free field $b$ with small $L^\infty_t L^6_x$ norm. Suppose
$$
 \begin{aligned}
 v_t&=\Delta v-\operatorname{div}T-\nabla p
           +(a+H)\beta'(t),\qquad v(0)=0,\quad \operatorname{div}v=0,\\
 T&=v\otimes v+b\otimes v+v\otimes b,\qquad
 p=(-\Delta)^{-1}\partial_i\partial_j T_{ij}.
 \end{aligned}
 \tag{8}
$$
Here and below repeated indices are summed. Suppose $H$ is smooth, solenoidal and compactly supported with $\|H\|_2\le M_0$. If $H$ is supported outside a sufficiently large ball centered at zero, (8) cannot have a regular solution through time two. It suffices to consider $b,v\in C_t H^3_\sigma$. The smallness required of $b$ is independent of $M_0$. The required distance can depend on $M_0$.

**Proof.** Suppose such a solution exists. Throughout, space-time norms refer to $[0,2]$ unless specified. Testing by $v$, the only uncanceled transport term is bounded by
$$
 \|b\|_6\|v\|_3\|\nabla v\|_2
 \le \tfrac12\|\nabla v\|_2^2+C\|b\|_6^4\|v\|_2^2 .
$$
The forcing is bounded in $L^1_t L^2_x$. Thus for $M$ depending on $M_0$ and the fixed pulse, taking $\|b\|_{L^\infty L^6}\le1$,
$$
 \|v\|_{L^\infty L^2}+\|\nabla v\|_{L^2 L^2}\le M.
 \tag{9}
$$
In particular $\|v\|_{L^3 L^3}$ and $\|p\|_{L^{3/2}L^{3/2}}$ are bounded in terms of $M$. For pressure use the Riesz transforms, $v\in L^3 L^3$ by interpolation and $bv\in L^\infty L^{3/2}$.

### The intervening annulus

Use $A_{ij}=\{iD<|x|<jD\}$ for $D$ large, with $a$ supported in $|x|<D$ and $H$ outside $|x|\le8D$. Multiply by $\psi^2 v$ where $\psi$ is one on $A_{27}$, supported in $A_{18}$, and has first and second derivative bounds $C/D,C/D^2$. The integrated fluxes with derivatives of the cutoff are bounded by $C(M)/D$. Indeed they are bounded using the space-time integrals of $|v|^2,|v|^3,|b||v|^2,|p||v|$, all bounded by (9) and the preceding interpolation. The remaining drift term is bounded at each time by
$$
 \|b\|_6\|\psi v\|_3\|\psi\nabla v\|_2
 \le \tfrac12\|\psi\nabla v\|_2^2
    +C\|b\|_6^4\|\psi v\|_2^2+C D^{-2}\|v\|_2^2 ,
$$
using Sobolev on $\psi v$. There is no forcing term here. Gronwall gives
$$
 \sup_t\int_{A_{27}} |v|^2+
       \int_0^2\int_{A_{27}}|\nabla v|^2\le C(M)/D .
 \tag{10}
$$
Consequently the $L^3$ space-time norm on $A_{27}$ tends to zero by interpolation with the global $L^2 L^6$ bound.

For pressure, the part from $T$ on $A_{27}$ tends to zero in $L^{3/2}$ in space-time, by (10) and the same product estimates as before. On a subannulus separated from its complement sources by at least $D/2$, the remaining part of $p$ is bounded pointwise by
$$
 C\big(D^{-3}M^2+D^{-2}M\big).
 \tag{11}
$$
Indeed the kernel away from zero is $O(|x|^{-3})$, and the $v^2$ and $bv$ terms are bounded globally in $L^\infty L^1$ and $L^\infty L^{3/2}$ respectively. Use the supremum and $L^3$ norms of the kernel outside radius $D/2$.

Apply [Jia and Šverák, Theorem 2.1, equations (2.1)–(2.3)](https://arxiv.org/abs/1204.0529) with drift $b$ and $m=6$ in unit backward cylinders centered spatially in $A_{36}$. Extend $v,p,b$ by zero to negative times. The local equation and local energy identity continue across zero, since $v(0)=0$ and there is no forcing in the annulus. Thus the extended fields meet the local suitability requirement. On each cylinder $\|v\|_3$ and $\|p\|_{3/2}$ are uniformly small by (10)–(11), and $\|b\|_6$ is small by assumption. The interior bound gives $|v|\le C$ on $A_{36}$ through the time interval by taking cylinders ending up to time two and using continuity. This uses small pressure on **unit cylinders**, avoiding any volume loss from multiplying (11) by an entire annulus.

Interpolating this bound with (10) now gives
$$
 \|v\|_{L^\infty L^q(A_{36})}=o(1)\quad(2\le q<\infty).
$$
For $p$ on $A_{45}$, split again, now using $A_{36}$ as the near set. Its source is small in $L^\infty L^2$ by the $L^4$ and $L^3$ bounds on $v$ and the $L^6$ drift bound. The far estimate (11) times $O(D^{3/2})$ tends to zero. Hence
$$
 \|p\|_{L^\infty L^2(A_{45})}=o(1).
 \tag{12}
$$

### Restoring the divergence constraint

Take a radial cutoff $\chi$ equal to one inside $4D$ and zero outside $5D$ with the same derivative bounds. Put
$$
 X=\mathbb P(\chi v),\qquad w=\chi v-X=\nabla\Delta^{-1}(\nabla\chi\cdot v).
$$
Sobolev and the $L^2$ multiplier bound give $\|w\|_{L^\infty L^6}\le CM/D$. Direct differentiation of (8) gives exactly (7) with pulse $a\beta'$ and
$$
 \begin{aligned}
 B&=b+w,\\
 C&=w\otimes w+b\otimes w+w\otimes b
        +(\chi-\chi^2)v\otimes v+2v\otimes\nabla\chi,\\
 F&=v\Delta\chi+T\nabla\chi+p\nabla\chi .
 \end{aligned}
 \tag{13}
$$
Indeed $\chi\Delta v=\Delta(\chi v)-2\operatorname{div}(v\otimes\nabla\chi)+v\Delta\chi$ and the projection removes $\nabla(\chi p)$. Every term of $C$ tends to zero in $L^\infty L^3$, and $F$ tends to zero in $L^\infty L^2$ by (10)–(12). For $B$ first take the drift small, then $D$ sufficiently large. Now $X(0)=0$ and Lemma 3 contradicts existence through time two. $\square$

## 4. A trial uniform over bounded enstrophy

We use enstrophy in the convention $D(u)=\|\nabla u\|_2^2$, equal to squared $L^2$ vorticity for these fields. Here is the probability estimate used in the sequel.

**Lemma 5.** Under (2), for each integer $n\ge1$ there is an open dense set $\mathcal U_n$ in $H^5_\sigma$. If $\mathcal R(G)$ meets $\mathcal U_n$ and $1/n\le\nu\le n$, there are $0<d\le1/n$ and $0<p<1$ such that
$$
 \Pr(\tau\le d)\ge p\qquad\text{for every }u_0\in H^3_\sigma
                      \text{ with }D(u_0)\le n^2 .
 \tag{14}
$$
A single event of the driving path works for all these launches. On replacing $G$ by $\varepsilon G$, the same event in the space of *applied force integrals* has probability at least $e^{-C/\varepsilon^2}$ for small $\varepsilon$. The sets remain open dense in the stronger topologies of Theorem 1.

**Proof.** Fix $n$. Choose a small spatial scale $\ell>0$, independent of the initial energy and higher derivatives. With a center $z$ to be specified, use units
$$
 U(t,x)=\frac{\ell}{\nu}u\left(\frac{\ell^2t}{\nu},z+\ell x\right),\quad
 Z_*(t,x)=\frac{\ell}{\nu}Z\left(\frac{\ell^2t}{\nu},z+\ell x\right).
 \tag{15}
$$
These give unit viscosity. We can take $2n\ell^2\le1/n$ and make
$$
 \|U(0)\|_6\le C\ell^{1/2}n^2
$$
as small as desired by Sobolev. For any initial data with this bound and any path $J$ small in $C([0,2],H^5)$ starting at zero, the solution $b$ from $U(0)$ driven by $J$ exists on $[0,2]$ and is small in $L^\infty L^6$. This follows by the $L^6$ contraction around zero and $H^3$ persistence in §2. Choose the smallness for Lemma 4.

Start with an arbitrary compactly supported smooth solenoidal field $k$ and number $\eta>0$. Form
$$
 g_*=k+\eta\,\ell^{-1}a((\,\cdot-z)/\ell).
$$
Consider the following path in physical units through $d=2\ell^2/\nu$,
$$
 Z^*(t)=\frac{\nu}{\eta}\,g_*\,\beta(\nu t/\ell^2).
 \tag{16}
$$
Its normalized version in (15) is $(a+H)\beta(t)$ with $H(x)=\ell k(z+\ell x)/\eta$. The norm $\|H\|_2=\ell^{-1/2}\|k\|_2/\eta$ is independent of $z$. Move $z$ far enough for Lemma 4. For all paths close enough to (16) in $C H^5$, the normalized difference $J=Z_*-(a+H)\beta$ is small as above. The radius can be chosen uniformly for $\nu\in[1/n,n]$ since $\ell$ is now fixed. If the solution survived through $d$, the difference $v=U-b$ would solve (8), an impossibility. In particular, a single coherent pulse works regardless of the huge possible amplification of $k$ in (16).

An $H^5$ ball around $g_*$ is small enough that (16) with the new field stays inside half that path tolerance, for all these viscosities. Let $\mathcal U_n$ be the union of such balls as $k,\eta,z$ vary. For any fixed compact $k$, the added bump tends to zero with $\eta$ in each of the stated norms, even though its center may escape to infinity. Compact solenoidal test fields are dense in these topologies. Indeed first take smooth Fourier cutoffs bounded away from zero and infinity. The result has a vector potential in all the required Sobolev spaces via $\operatorname{curl}(-\Delta)^{-1}$. Cut the potential off in physical space before taking its curl, also giving convergence in $\dot H^{-1}$ by its $L^2$ convergence. The same construction successively approximates any finite list of seminorms. Thus $\mathcal U_n$ is open dense in all the stated spaces.

If $\mathcal R(G)$ meets a ball, choose $Gq$ in that ball. The corresponding path in (16) is the image of an absolutely continuous driving shift with square integrable derivative, say of norm $L$. A centered Gaussian in $C H^5$ gives positive probability to every ball about zero. For the tube around this shifted path for $\varepsilon G W$, Cameron–Martin translation and symmetry bound the probability below by
$$
 e^{-L^2/(2\varepsilon^2)}
   \Pr\!\left(\|\varepsilon GW\|_{C H^5}<\text{tube radius}\right).
 \tag{17}
$$
Indeed the two signs of the shift have equal probabilities, and averaging their densities introduces a hyperbolic cosine at least one. The last probability tends to one. This proves (14) and the small-amplitude bound. $\square$

Take $\mathcal U=\bigcap_n\mathcal U_n$ and apply Baire's theorem. For the compact version, only a single $n$ is needed. Take $k=0$ in the proof to obtain a compact $g_*$ for that $n$. Approximating its Fourier transform by smooth cutoffs away from zero and infinity also gives the claimed annular choice.

## 5. From a trial to a lifetime law

Write $E_t=\|u(t)\|_2^2$ and $D_t=D(u(t))$. Itô's formula and solenoidal cancellation, localized before $\tau$, give
$$
 E_t+2\nu\int_0^t D_r\,dr=E_0+St+M_t,\qquad
 d\langle M\rangle_t=4\|G^*u(t)\|^2dt\le4SE_t\,dt .
 \tag{18}
$$
The adjoint is for the $L^2$ pairing. The drift is continuous into $L^2$ up to localization, so the Hilbert-space formula applies. Use stops $\sigma$ at the first $H^3$ norm of size $N$ or time $N$, whichever comes first, with $N$ increasing to infinity. They increase to $\tau$.

### Occupation

Fix $R=n$ and the corresponding $p,d$ in (14). Call $t$ good if $\tau>t$ and $D_t\le R^2$. By independent future increments, on this event the conditional probability of $\tau\le t+d$ is at least $p$. For every nonnegative adapted continuous weight $V_t$ defined before explosion,
$$
 \begin{aligned}
 p\,\mathbb E\!\int_0^\sigma 1_{\rm good}(t)V_t\,dt
 &\le \mathbb E\!\int_0^\sigma 1_{\{t<\tau\le t+d\}}V_t\,dt\\
 &\le d\,\mathbb E\sup_{0\le t\le\sigma} V_t .
 \end{aligned}
 \tag{19}
$$
The first line uses conditioning separately at each deterministic $t$, the second the length of the final time window. Dependence between overlapping trials does not enter.

Take $V=1$. At other times before $\sigma$, use $1\le D_t/R^2$. By (18), for $2\nu R^2>S$,
$$
 \mathbb E\,\tau\le
 \frac{E_0+2\nu R^2 d/p}{2\nu R^2-S}.
 \tag{20}
$$
Indeed (19) gives this for $\sigma$ and then monotone convergence applies. With the full intersection $\mathcal U$ there is no restriction on choosing $R$ large. For the compact version choose one $n$ ahead of time large enough for the viscosity interval and the bound on $S$.

The dependence on the load $S/(2\nu R^2)$ in (20) cannot be improved uniformly using the trial and energy bounds alone. For an abstract process with $E_0=0$, spend one unit with $D=0$, then terminate with probability $p$. On failure spend $S/(2\nu B-S)$ units with $D=B>R^2$ before repeating independently. Let energy follow (18) with zero martingale. It rises to $S$ then returns to zero. At every good time termination within one unit has probability at least $p$, with the decision made at the end of the good segment. The mean duration is
$$
 \frac1p\left(1+(1-p)\frac{S}{2\nu B-S}\right).
 \tag{21}
$$
Its ratio to (20) with $d=1$ tends to one as $p\downarrow0$ and $B\downarrow R^2$. This is a test of the abstract inequalities only.

### Higher moments without low-frequency assumptions

For integer $m\ge1$ set $L_t=1+t+E_t$, $I=\mathbb E\int_0^\sigma L_t^{m-1}dt$ and $A=\mathbb E\sup_{t\le\sigma}L_t^m$. Itô's formula for $L_t^m$ in (18) gives
$$
 2\nu\mathbb E\!\int_0^\sigma L_t^{m-1}D_t\,dt
 \le L_0^m/m+[1+(2m-1)S] I.
 \tag{22}
$$
Dropping the dissipation and taking suprema gives $A\le C_m(L_0^m+I)$, with dependence on $S$ allowed. Indeed the expected martingale supremum is bounded by the Burkholder–Davis–Gundy inequality by a constant times
$$
 \sqrt S\,\mathbb E\left(\sup_{t\le\sigma}L_t^m
            \int_0^\sigma L_t^{m-1}dt\right)^{1/2}
 \le \sqrt{SAI}.
$$
Use Young's inequality to absorb half of $A$. Choose $R=n$ with $2\nu R^2>2[1+(2m-1)S]$. By (19) with $V=L^{m-1}$ and (22),
$$
 I\le (d/p) A^{1-1/m}+L_0^m/(2m\nu R^2)+I/2 .
$$
The sublinear term yields a uniform bound on $A$ as $N\to\infty$, proving (3) since $L_\sigma\ge1+\sigma$. The required trial set is allowed to depend on $m$.

### Stretched exponential tails

Assume (4). Take $S<K<2\nu R^2$. Until time $T$ or the first crossing of $KT$ by $E_t+2\nu\int_0^tD_r\,dr$, localizing as above,
$$
 \begin{aligned}
 \langle M\rangle
 &\le4\|G\|_{\mathrm{HS}(\dot H^{-s})}^2\int E_t^{1-s}D_t^s\,dt\\
 &\le C (KT)^{1-s} T^{1-s}(KT/(2\nu))^s\le C' T^{2-s}.
 \end{aligned}
 \tag{23}
$$
Use Fourier interpolation and then Hölder in time. For $T$ large compared with $E_0/(K-S)$, crossing requires $M_t\ge (K-S)T/2$. The exponential martingale bound gives probability at most $\exp(-cT^s)$ for crossing before explosion by $T$, letting the localization increase.

On survival to $T$ without crossing, the good times have length at least $(1-K/(2\nu R^2))T$. To use this fact let $m=\lfloor T/d\rfloor-1$. For each offset $h\in[0,d]$ let $N_h$ count good times among $h+jd$ for $0\le j<m$. Conditional survival over the next $d$ is at most $1-p$ on a good start. Multiplying one step at a time therefore gives
$$
 \mathbb E\left[1_{\{\tau>T\}}(1-p)^{-N_h}\right]\le1.
$$
Average over $h$ and apply Jensen inside the expectation. The mean of $N_h$ over offsets is the good length in $[0,md]$ divided by $d$. This leaves out less than $2d$ of the original interval. Thus survival without crossing has probability at most $\exp(-c'T)$ for large $T$. This proves the tail bound in Theorem 1.

## 6. Weak noise

**Prescribing a window.** First take $a<\tau_0$. With positive probability the force integral is small enough up to $a$ that the stochastic solution follows the deterministic one on $[0,a]$ and has bounded enstrophy there, by §2. This probability tends to one as $\varepsilon\to0$. Choose $n$ large enough to cover the bound and viscosity, with $1/n<b-a$. Apply Lemma 5 using fresh increments at $a$, proving (5). Conversely if $b<\tau_0$, explosion by $b$ requires the $C([0,b],H^5)$ norm of the applied path to exceed a fixed positive number. Gaussian tails give the claimed upper bound.

For dense range, if $a>0$ is arbitrary, prescribe a smooth-in-time interpolation $v$ from $u_0$ to zero on $[0,a]$ in $H^3$. The required force
$$
 v_t-\nu\Delta v+\mathbb P\operatorname{div}(v\otimes v)
$$
is continuous into $H^1_\sigma$. Approximate it uniformly there by a piecewise constant function with values in the range of $G$, dense in $H^1_\sigma$. The forced trajectory is close to $v$ in $C H^2$ by the $H^2$ algebra bound and integrable one-derivative heat estimate on short subintervals. Persistence in $H^3$ follows by the $L^\infty$ bound as before, since the approximating force itself takes values in $H^5$. A small $C H^5$ tube about its time integral still gives regularity to $a$ and bounded enstrophy. This tube costs at most an exponential factor as in (17), using the piecewise constant lift. Restart as before.

**Mean lifetime.** With $\varepsilon G$ the load in (20) is $\varepsilon^2 S/(2\nu R^2)$. Choose $R$ fixed so this is below $1/2$ for all sufficiently small $\varepsilon$. Equations (17) and (20) give the upper bound in (6). For the lower bound set
$$
 z(t)=\int_0^t e^{\nu(t-r)\Delta}G\,dW_r .
$$
For $a=1/2,1$, Itô isometry and integration of the heat symbol give
$$
 \sup_t\mathbb E\|z(t)\|_{\dot H^a}^2
 \le (2\nu)^{-1}\sum_j\int |\xi|^{2a-2}|\widehat{Ge_j}(\xi)|^2\,d\xi<\infty.
$$
Here (4) for any $s\ge1/2$ suffices, using $G$ Hilbert–Schmidt into $L^2$ at high frequencies. These centered Gaussian Hilbert variables have uniform Gaussian tails, by diagonalizing their covariances and bounding the exponential moments of the squared norms using the traces. On each unit interval the old contribution is bounded by its initial norms there. For the new contribution, integration by parts gives the fresh path plus the integral of $\nu\Delta$ times the heat semigroup applied to that path. Its $C H^3$ norm is at most $C_\nu$ times the $C H^5$ norm of the fresh Brownian increments. Sobolev embedding, Fernique's theorem on a unit interval and a union bound yield, for fixed small $\alpha>0$,
$$
 \Pr\left(\sup_{0\le t\le T}\varepsilon(\|z(t)\|_3+\|z(t)\|_6)>\alpha\right)
 \le C(1+T)\exp(-c_\alpha/\varepsilon^2).
 \tag{24}
$$

We give the endpoint estimate needed to turn (24) into long survival. This belongs to the weak-$L^3$ theory of [Yamazaki](https://doi.org/10.1007/PL00004418). Write
$$
 \|v\|_{3,w}=\sup_{0<|A|<\infty}|A|^{-2/3}\int_A |v|,\qquad
 U_T=\sup_{0<t\le T}\left(\|u(t)\|_{3,w}
                  +\min(t^{1/4},1)\|u(t)\|_6\right).
$$
On each regular segment $\int_A |u(t)|^2\le C U_T^2 |A|^{1/3}$ by integrating the distribution bound $\min(|A|,U_T^3/\lambda^3)$ for the part above $\lambda$. The kernel $K_r$ of $e^{\nu r\Delta}\mathbb P\operatorname{div}$ satisfies
$$
 |K_r(x)|\le C_\nu(\sqrt r+|x|)^{-4}.
$$
Indeed the projection term uses the third derivatives of the Gaussian integrated in heat time from $\nu r$ to infinity, and the direct term uses its first derivatives.

At lag $r$ the absolute convolution with the product integrates over $A$ to at most $C_\nu r^{-1/2}U_T^2 |A|^{1/3}$ by the kernel $L^1$ norm and translation. Its pointwise bound is $C_\nu r^{-3/2}U_T^2$ by summing the kernel bound over the ball of radius $\sqrt r$ and dyadic shells outside. Integrate the first estimate up to $|A|^{2/3}$ and the second, multiplied by $|A|$, thereafter. Both give $C_\nu U_T^2 |A|^{2/3}$. This proves the weak-$L^3$ bound for the entire bilinear integral. The part from lags above one also has $L^\infty$ norm at most $C_\nu U_T^2$, hence $L^6$ norm of that order by interpolation with its weak-$L^3$ bound. For shorter lags use $L^6$ twice to $L^6$ and
$$
 \int_{(t-1)_+}^t (t-r)^{-3/4}\min(r^{1/4},1)^{-2}\,dr
            \le C\max(t^{-1/4},1),
$$
by scaling when $t\le1$ and splitting at $r=1$ otherwise.

The heat evolution of $u_0$ contributes at most $C_\nu\|u_0\|_{3,w}$ to $U_T$, by contraction in the displayed weak norm and the $Ct^{-1/2}$ pointwise heat bound from that norm, interpolated to $L^6$. Thus on the complementary event in (24) the mild equation gives, on every regular subinterval $[0,t]\subset[0,T]$,
$$
 U_t\le C_\nu(\|u_0\|_{3,w}+\alpha+U_t^2).
$$
The running norm is continuous there by $H^3$ continuity, and its initial limit is $\|u_0\|_{3,w}$. For small enough initial norm and $\alpha$ it stays small. The resulting $L^6$ bound away from zero precludes an earlier singularity by §2. Taking $T=\exp(c_\alpha/(2\varepsilon^2))$ proves the lower bound in (6), reducing the exponent constant if necessary.

## 7. What the result tests

The conditional conclusion is that spatially smooth additive noise of the stated class cannot ensure global strong regularity on the whole space. Even the weak-noise regime from rest combines high survival probability on every fixed short interval with almost sure failure on a long enough random time scale. The argument yields neither a rate constant for a specific fluid nor a description of the first singularity on typical paths. Other singularities could precede the trial. It does not address transport noise, rough forcing, walls, or arbitrary nongeneric rank-one fields.

The companion exact-arithmetic checks test the projected cutoff identity (13) on finite Fourier fields and the occupation estimates on finite probability models, including the load dependence in (21). These are tests of the derivation. They cannot establish the deterministic premise or simulate a continuum singularity.
