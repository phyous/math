## Abstract

How long does hyperbolic Brownian motion remember where it started? On a finite-volume manifold with no nonconstant spectrum below that of the universal cover, the relevant logarithm is
$$
 S=\log\frac{\operatorname{vol}(M)}{\operatorname{vol}(B(x,1))}.
$$
The initial point may run arbitrarily far into a thin part. For the Laplace operator as generator and $h=\dim M-1$, total variation has a Gaussian transition near time $S/h^2$, with a negative $\tfrac12\log S$ correction in units of $h^2t$. We determine its fixed-error mixing time to bounded additive error. Relative entropy drops later, with a narrower window and an exponential profile. A unit-ball start moving along a random geodesic has a bounded window in distance.

The sharp general upper bound for each fixed $1<p<\infty$ on the $L^p$ mixing time is $p(S-\tfrac12\log S)/h^2+O(1)$. The estimate holds in both directions at **every** start for $1<p<2$. Above two the worst case differs from ordinary walk on regular Ramanujan graphs. A cusp can realize the whole scale by very rare motion *away* from the bulk. We compute the limiting norms for a start receding into a cusp of any one fixed finite-volume hyperbolic manifold. This last result needs no optimal spectral gap. We give conditions in varying manifolds for this cusp profile to persist. A separate uniform estimate bridges the entropy and power windows when the order of Rényi divergence tends down to one.

## 1. Local volume and the questions

Take a connected complete real hyperbolic manifold $M$ without boundary, of fixed dimension $d\ge2$, curvature $-1$ and volume $V<\infty$. Use Riemannian volume $dx$ and probability $\pi=dx/V$. Write $P_t=\exp(-tA)$ with $A=-\Delta\ge0$. In this convention the variance per unit time on the line is two. Put
$$
 v=\operatorname{vol} B(x,1),\quad K=V/v,\quad S=\log K,\quad
 h=d-1,\quad \rho=h/2,\quad T=h^2t .
$$
Our main spectral assumption is
$$
 \operatorname{spec}\big(A|_{\mathbf 1^\perp}\big)\subset[\rho^2,\infty).
 \tag{1}
$$
Continuous spectrum and equality at the endpoint are allowed. All limits below have $S\to\infty$. This includes $V\to\infty$ as well as motion of the start $x$ into a cusp at fixed $V$.

Let $f_t$ be the heat density from $x$ relative to $\pi$, and write
$$
 D(t)=\tfrac12\|f_t-1\|_1,\qquad
 I(t)=\int f_t\log f_t\,d\pi,\qquad D_p(t)=\|f_t-1\|_p ,
$$
with norms in $\pi$. Each decreases in the weak sense by Markov contraction. Let $t_{\mathrm{TV}}(u),t_p(u)$ be the first times the corresponding distances are at most $u$. Write $\Phi$ for the standard normal distribution function, $\phi$ for its density. All logarithms are natural.

**Theorem 1 (probability and information).** Under (1), for each fixed $C$, uniformly in $|T-S|\le C\sqrt S$,
$$
 D(t)=\Phi\!\left(\frac{S-\tfrac12\log S-T}{\sqrt{2T}}\right)+O_C(S^{-1/2}).
 \tag{2}
$$
In particular, for $0<u<1$ fixed,
$$
 h^2 t_{\mathrm{TV}}(u)= S-\sqrt{2S}\,\Phi^{-1}(u)-\tfrac12\log S+O_u(1).
$$
For $z=(T-S)/\sqrt{2T}>0$ and fixed real $s$,
$$
 z^2=\log S-2\log\log S-\log\pi_{\rm c}+2s+o(1)
 \quad\Longrightarrow\quad I(t)\longrightarrow e^{-s}.
 \tag{3}
$$
Here $\pi_{\rm c}=3.14159\ldots$ distinguishes the circle constant from the stationary measure. A fixed change in $s$ costs order $\sqrt{S/\log S}$ in $T$, at a delay of order $\sqrt{S\log S}$ from the first transition.

For geodesic motion at unit speed, start uniformly in $B(x,1)$ instead and choose the direction uniformly at the starting point. At length $r$, total variation tends to one as $S-hr\to+\infty$, and to zero as $hr-S\to+\infty$. These bounds hold uniformly, giving a bounded window. A single point traced for a fixed length gives a singular law and is excluded from this geodesic assertion.

**Theorem 2 (finite powers).** Under (1), for fixed $1<p<\infty$ and fixed $u>0$,
$$
 h^2 t_p(u)\le p(S-\tfrac12\log S)+O_{p,u}(1).
 \tag{4}
$$
For $1<p<2$ this is an equality to bounded error at every start. The bound is attained to that precision for every finite $p>1$ on the same sequence of cusp starts described next. No bounded upper time for $L^\infty$ convergence is meant. On a noncompact finite-volume quotient, for each fixed start and time the density becomes arbitrarily small high in a cusp, so $D_\infty(t)\ge1$.

**Theorem 3 (a cusp profile).** In an embedded cusp use coordinates $(y,\theta)\in[0,\infty)\times F$ with metric
$$
 dy^2+e^{-2y}g_F ,
$$
where $F$ is compact connected flat of volume $A_0$. Start at height $b\to\infty$ and use
$$
 S_*=\log(V/A_0)+hb,\quad a=1-1/p,\quad
 H_p(t)=p^{-1/(2p)}\left(\frac{e^{S_*}}{\sqrt{4\pi_{\rm c} t}}\right)^a
                    e^{-a(1-a)T}.
 \tag{5}
$$
For fixed $M$ we have $S=S_*+O(1)$. **Without (1)** both conclusions (2)–(3) for the heat flow hold on this fixed $M$, and
$$
 D_p(t)=H_p(t)+o(1)\quad
 \text{if}\quad T=p(S_*-\tfrac12\log S_*)+O(1).
 \tag{6}
$$
In particular the variation of the bounded term in $T$ by $c$ multiplies the limiting norm by $\exp(-a(1-a)c)$. Equation (6) holds also on varying manifolds under (1), if the flat sections are isometric to one fixed $F$, the unit ball volumes at the cusp entrance have a common positive lower bound, and
$$
 \frac{hb-(2-p)S_*}{\sqrt{S_*}}\longrightarrow+\infty
 \quad\text{when }1<p\le2 .
 \tag{7}
$$
For $p>2$ only $b\to\infty$ is required under these entrance hypotheses.

### What the spectral assumption buys

[Golubev and Kamber, Theorems 1.1–1.3](https://arxiv.org/abs/1712.10149) prove concentration and cutoff on surfaces at points with an injectivity bound, including Gaussian tail bounds under (1). [Bordenave and Mathien, Theorem 1.3 and Corollary 1.5](https://arxiv.org/abs/2502.06325v2) obtain leading cutoff in every dimension with weaker asymptotic spectral hypotheses on compact manifolds and restrictions on the initial scale. Their Brownian generator is $\Delta/2$. We use the exact bound (1) for our uniform estimates. The dependence on $v$ is essential even for the leading term if thin points are allowed. The upper bound and the lower volume test use the **same** $v$.

[OpenAI, The arithmetic tensor curve VII, Theorem 1.2 and Corollary 10.3](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.pdf) reports (1) for every congruence quotient of the upper half-plane. Conditional on that claim, Theorems 1–2 apply in particular on every torsion-free such quotient with $h=1$, whatever the cusp widths or starting heights. We use only the stated spectral hypothesis and do not check that series. For example on principal congruence surfaces one can take the standard cusp at infinity above imaginary height $N$ for level $N\ge3$, with normalized entrance circle of length one. Distinct translates of this horoball have disjoint interiors unless the element stabilizes it, by the imaginary part formula. Nonzero translations have size at least $N$ and matrices with nonzero lower left entry have its magnitude at least $N$. This also gives a uniform injectivity bound on the entrance circle. At height $N e^b$ in the upper half-plane, $S_*=\log V+b$. If $b$ is comparable to $\log V$, ignoring this extra term would change even the leading mixing time.

There is also an unconditional sharpness example within (1) in dimension two. Double an ideal triangle to obtain a sphere with three punctures. For each simple boundary loop of a relatively compact smooth domain choose the side with at most one puncture. This side lifts to the plane or a parabolic cyclic cover, according to the image of its fundamental group. On those spaces a unit field of divergence one comes from the negative logarithm of height, using the fixed point of the parabolic as infinity. Thus each chosen side has area at most its boundary length by integration, truncating any cusp with vanishing extra length. The sum of the side indicators modulo two agrees either with the domain indicator or with its complement almost everywhere, since each boundary crossing toggles both. Hence the smaller of the two areas is at most the total boundary length. Cheeger's inequality gives (1). To apply the coarea proof to the positive and negative parts about a median of a compactly supported smooth test, use complements for levels with noncompact superlevel set. The squared norm after subtracting a median dominates that after subtracting the mean. This surface therefore realizes (4) to bounded error along the same sequence for every fixed finite $p>1$. We make no claim of existence in each dimension.

The graph comparison matters for both method and scope. [Lubetzky and Peres](https://arxiv.org/abs/1507.04725) give the Gaussian total variation limit and leading power-norm times on regular Ramanujan graphs. [Grenfell, Mixing windows on Ramanujan graphs and bigraphs, §§1, 2 and 5](https://hexagonmath.org/2612.11459v3) obtains bounded windows, the half-logarithm correction and a relative entropy profile on graphs. We adapt the rescaled difference, summation by size and rare-radius arguments of that paper. [Grenfell, Sharp mixing bounds for simple random walk on Ramanujan graphs, Theorems 1–2](https://hexagonmath.org/2612.12264v2) also treats large powers, including infinity, on finite graphs. Our results concern manifolds with no restriction on starting depth. We need continuous spherical and wave estimates, a local resolvent argument at the spectral edge and a different mechanism for sharpness above two. In a cusp probability can be concentrated on arbitrarily small stationary sets, with no analogue of a minimum atom.

## 2. Uniform estimates on small and large spheres

All implied constants may depend on $d$ and any fixed norm exponent. We use
$$
 \operatorname{vol} B(x,r+1)\le C v e^{hr}
 \tag{8}
$$
by Bishop–Gromov comparison. A useful dual estimate is that a fixed bounded nonnegative radial density on the universal cover supported in the unit ball projects to a density bounded by $C/v$ in volume measure. Indeed the number of lifts of any one point in the unit ball about a lift of $x$ is at most the number of translates of that center within distance two, when the first number is nonzero. For each such translate the ball of radius one about it contains a lift of almost every point in $B(x,1)$. For the multiplicity bound more explicitly, choose **one** lift of each point of $B(x,1)$ in the central ball and apply all these group elements to it. All the resulting lifts are distinct and lie in the ball of radius three. Integration gives the bound $C/v$.

The one-unit heat law at $x$ has the same bound. The universal kernel at time one is bounded by $C\exp(-c r^2)$ at distance $r$ by the usual Gaussian heat estimate on hyperbolic space. The preceding counting argument out to distance $r$ costs at most $C e^{2hr}/v$, and summing unit shells proves the assertion. We use the ordinary heat kernel on the cover projected to the quotient, valid by stochastic completeness. These facts also give $v(y)\asymp v$ for points $y$ at bounded distance from $x$ by volume comparison.

Use $B_r$ for the operator that averages over uniform directions at distance $r$ on the cover. It is self-adjoint, Markov and commutes with the heat semigroup. On spectral value $\lambda$ its multiplier $u(r)$ satisfies
$$
 u''+h\coth r\,u'+\lambda u=0,\qquad u(0)=1,\qquad u'(0)=0 .
 \tag{9}
$$
One way to see the formula on the whole spectrum is the spherical mean equation. Averaging the polar-coordinate Laplacian around the lifted point removes the angular term. The averages commute with the Laplacian by radial kernel symmetry, first for smooth radial averages by integration by parts and then for the spheres by approximation. Project onto bounded spectral intervals and solve (9) there, using the integral equation obtained by multiplying by $(\sinh r)^h$. The initial data give uniqueness on each interval and the intervals exhaust $L^2$. This argument can start on smooth compactly supported functions, since for bounded $r$ their averages are supported on a fixed compact set. It needs no eigenbasis on a noncompact quotient.

**Difference estimate.** If $\lambda\ge\rho^2$ and $0\le b\le1$, then
$$
 |e^{\rho(r+b)}u(r+b)-e^{\rho r}u(r)|\le C .
 \tag{10}
$$
Indeed $u'^2+\lambda u^2\le\lambda$ by (9). For $r\ge1$ put $z=e^{\rho r}u$, $\sigma^2=\lambda-\rho^2$. Then
$$
 z''+\sigma^2 z=-h(\coth r-1)(z'-\rho z).
$$
For $\sigma\ge1$, the free oscillator preserves $(|z|^2+|z'|^2/\sigma^2)^{1/2}$. This is bounded at one, and the right side divided by $\sigma$ is bounded by $C e^{-2r}$ times that norm. Variation of constants and Gronwall bound $|z|$ uniformly. For $0\le\sigma\le1$ use $|z'|+|z|/(1+r)$. The free kernels for the displacement and its derivative are bounded by elapsed time and one respectively. Thus this quantity is at most a constant plus its integral against $C(1+r)e^{-2r}dr$ from one to the current time. Gronwall now bounds $|z'|$. The compact initial interval follows from $|u|\le1$. This proves (10), including the threshold.

Let $g$ be a probability density relative to $\pi$ with $\|g\|_\infty\le C_0 K$. This covers the uniform unit ball and the one-unit heat law. Put $g_r=B_r g$, $E_r=g_r-1$. For $r\ge1$ we have
$$
 \|E_r-e^{-\rho}E_{r-1}\|_2\le C\sqrt K e^{-\rho r}.
 \tag{11}
$$
Indeed $\|g-1\|_2\le\sqrt{C_0 K}$ and (10) applies on the complement of constants by (1). The same difference has $L^1$ norm at most four and $L^\infty$ norm at most $C K$. For $1<q<2$, interpolation between one and two and summation backwards in unit steps give
$$
 \|E_r\|_q\le C_q(K e^{-hr})^{1-1/q}.
 \tag{12}
$$
Here the geometric ratio is $\exp(h(1-1/q)-\rho)<1$, and $0\le r<1$ follows by contraction. For $2<q<\infty$ interpolate between two and infinity instead. The same argument with ratio $\exp(h/q-\rho)<1$ gives
$$
 \|E_r\|_q\le C_q K^{1-1/q}e^{-hr/q}.
 \tag{13}
$$
Together with (8), estimate (12) proves the geodesic assertion. Before the indicated distance the support has stationary mass at most $C e^{hr-S}$. After it even the norm in (12) goes to zero.

## 3. A radius compared to a Gaussian

Write $R_t$ for the distance from the start at time $t$ in the universal cover. In the upper half-space model, from height one, let $B$ be minus the logarithm of the final height. This coordinate has generator $\partial_b^2+h\partial_b$. Thus
$$
 B\sim N(ht,2t),\qquad R_t\ge B.
$$
Conditional on $R_t=r$, the direction is uniform and
$$
 B=\log(\cosh r-\omega\sinh r),\qquad
 Z=r-B\le\log\frac{2}{1-\omega},
$$
where $\omega$ is the component towards the vertical point at infinity. Consequently
$$
 \Pr(Z>z\mid R_t=r)\le C e^{-\rho z}\quad (z\ge0).
 \tag{14}
$$
This follows from the spherical cap area, also for $d=2$. The same symbol $Z$ denotes $R_t-B$ without conditioning. In particular
$$
 \sup_j \Pr(j\le R_t<j+1)\le C t^{-1/2},
 \qquad \sup_u|\Pr(R_t\le u)-\Pr(B\le u)|\le C t^{-1/2}
 \tag{15}
$$
for $t\ge1$. For the first inequality at least half the mass of each interval has $Z$ bounded by a fixed constant, so use the Gaussian density on a slightly longer interval. For the second sum (14) over unit intervals to the right of $u$ using the first estimate. Compare [Shiozawa, Theorem 1.1](https://arxiv.org/abs/2309.04325) on the radial Berry–Esseen bound.

For $0<c<1/2$ and $w_j=\Pr(j\le R_t<j+1)$,
$$
 \sum_{j\ge0} (w_j e^{-chj})^p
 \asymp_{c,p} e^{-pc(1-c)T} t^{-(p-1)/2}\qquad(1<p<\infty).
 \tag{16}
$$
Tilt by $\exp(-chB+c(1-c)T)$ to a probability law under which $B$ is normal of mean $(1-2c)ht$ and variance $2t$. Then
$$
 e^{c(1-c)T}\mathbb E[e^{-chR_t}\mathbf1_{\{j\le R_t<j+1\}}]
 =\mathbb E_c[e^{-chZ}\mathbf1_{\{j\le R_t<j+1\}}].
$$
The right side is at most $C_c/\sqrt t$. Split $Z$ into unit intervals, bound the probability for $B$ on the corresponding interval of length two and sum the geometric weights. The total mass is at most one and at least a positive constant, since $\mathbb E[e^{chZ}\mid R_t]$ is uniformly bounded by (14) and $\mathbb E[e^{-chB}]=e^{-c(1-c)T}$. A positive fraction lies in $O_c(\sqrt t)$ consecutive intervals about $(1-2c)ht$ by the tilted Gaussian tail and the factor $e^{-chZ}$. Replacing $R_t$ by $j$ in the exponential costs a fixed factor. Hölder gives the lower bound, and the maximum times the total mass gives the upper one.

## 4. Two different windows for the heat flow

For upper bounds at time $t>2$ take $g$ to be the one-unit heat density and average $g_r$ with $r$ distributed as $R_{t-1}$. This is precisely $f_t$ by isotropy and the semigroup identity. For lower bounds we may instead use $R_t$ directly and (8). Changes of a fixed unit of time below affect a central Gaussian probability by $O(t^{-1/2})$.

For (2) let $J=(S-\tfrac12\log S)/h$ and $m=S/h$. The ball of radius $J$ has stationary mass $O(S^{-1/2})$, whereas at least $\Pr(R_t\le J)$ of the heat mass lies there. This gives the required lower bound. For the upper bound put $\alpha=\Pr(R_{t-1}\le J)$, bounded away from zero for fixed $C$. Replace $g_r$ by one for $r>m$ at total $L^1$ cost $O(S^{-1/2})$ by (12) and (15). Write $G$ for the part with $J<r\le m$, including its probability weight. For fixed $1<q<2$, (12) summed on unit intervals gives
$$
 \|G\|_q\le C S^{-1/2}(K e^{-hJ})^{1-1/q}\le C S^{-1/(2q)} .
$$
Total variation is the integral of the positive excess over density one. The early part costs at most its mass $\alpha$, and the constant already substituted is at most $1-\alpha$. Thus the remaining cost is bounded by
$\int(G-\alpha)_+\,d\pi\le\alpha^{1-q}\|G\|_q^q$.
Use (15) to finish (2). Changing $T$ by a sufficiently large fixed constant on either side of the claimed quantile dominates the remainder, proving the mixing-time statement.

For (3) the elementary entropy estimate
$$
 \int g_r\log g_r\,d\pi\le \frac{q}{q-1}\log\|g_r\|_q
$$
follows by Jensen. For $r\le m$ it is at most $S-hr+O(1)$ by (12). For $r>m$ it is bounded by $C\exp(-c(r-m))$ for some $c>0$. The latter range contributes $O(t^{-1/2})$. At the times of (3), $\Pr(R_{t-1}\le m)$ is smaller than any fixed inverse power of $\log S$ by the Gaussian bound on $B$. Convexity of entropy gives
$$
 I(t)\le \mathbb E(S-hR_{t-1})_++o(1).
$$
For the reverse inequality partition the unsmoothed heat law by the unit intervals of $R_t$ up to $m$, including a final partial interval if needed. Give the remaining radii a single label. The entropy of this discrete label is $o(1)$ since its early mass is $O(S^{-1/2}\log S)$ and there are $O(S)$ early labels. A conditional law in the $j$th interval has entropy relative to $\pi$ at least $S-hj-O(1)$ by (8). The entropy of a mixture is at least the average of its conditional relative entropies less the entropy of the label, by bounding its density below by each weighted density. Thus $I(t)\ge\mathbb E(S-hR_t)_+-o(1)$.

For both radii replacing $R$ by $B$ costs $o(1)$, by (14), Cauchy–Schwarz and the small probability of $B\le m$. Changing the Gaussian time by one costs $o(1)$ by coupling with a fixed Gaussian increment and the same argument. Hence
$$
 I(t)=\sqrt{2T}\,[\phi(z)-z\Phi(-z)]+o(1).
$$
The bracket is asymptotic to $\phi(z)/z^2$ by integrating $(u-z)\phi(u)$ on $u>z$ with $u=z+w/z$. Substitution proves (3).

## 5. Summing by density for powers away from two

Write $a=1-1/p$. For $1<p<2$ consider the part of $f_t-1$ with $R_{t-1}\le m=S/h$, and for $2<p<\infty$ consider **all** radii. Let $w_j$ be their masses on $[j,j+1)$ and $F_j$ the corresponding conditional average of $E_r$. Terms with zero weight are omitted. Set
$$
 c=\min(a,1/p),\qquad
 b_j=
 \begin{cases}
 K^{-1}e^{hj} & p<2,\\
 K^{-1}e^{-hj} & p>2 ,
 \end{cases}
 \qquad A_j=K^a e^{-chj}.
$$
The bound we need is
$$
 \left\|\sum_j w_j F_j\right\|_p
 \le C_p\left(\sum_j (w_j A_j)^p\right)^{1/p}.
 \tag{17}
$$
This is the continuous counterpart of sorting by support size in [Grenfell, Lemma 8](https://hexagonmath.org/2612.11459v3). For large powers the useful sets now get **smaller** as $j$ grows.

Choose $q_-<p<q_+$ on the same side of two as $p$ and strictly between one and infinity. By (12) or (13),
$$
 \|F_j\|_q\le C_p A_j b_j^{1/q-1/p},\qquad q=q_-,q_+ .
$$
To see (17), pair against a function of $L^{p'}$ norm one, $1/p+1/p'=1$. Order its absolute value decreasingly on $(0,1)$, splitting ties as necessary, and extend by zero. Write $I_k=(e^{h(k-1)},e^{hk}]$ for $k\le0$ and $B_k=e^{hk/p'}\operatorname{ess\,sup}_{I_k}|g^*|$ for the decreasing rearrangement of the test. We have $\sum B_k^{p'}\le C$ by integrating on the preceding intervals. On the part corresponding to $I_k$, Hölder bounds the absolute pairing with $F_j$ by
$$
 C_p B_k A_j \min_{q\in\{q_-,q_+\}}
 (e^{hk}/b_j)^{1/p-1/q}.
$$
The minimum decays geometrically in $|k-\log b_j/h|$. The latter centers have spacing one. Summing by their integer offsets and using sequence Hölder gives (17), first for finite sums and then by convergence.

In (17) use the upper estimate of (16) with time $t-1$. For $p<2$ the omitted radii contribute $O_p(t^{-1/2})$ by (12) and (15). We obtain for $t\ge2$
$$
 D_p(t)\le C_p e^{aS-a(1-a)T}t^{-a/2}
       +\mathbf1_{\{p<2\}}C_p t^{-1/2}.
 \tag{18}
$$
For the reverse inequality at $1<p<2$, use **all** unit intervals with probabilities $w_j$ for $R_t$, now without the one-unit smoothing. Their conditional probability densities have $p$th moments at least $c_p(K e^{-hj})^{p-1}$ by (8) and Hölder. Positivity gives
$$
 (D_p(t)+1)^p\ge\|f_t\|_p^p
 \ge c_p K^{p-1}\sum_j w_j^p e^{-(p-1)hj}.
$$
Apply (16) with $c=a$. Thus $D_p(t)+1$ is at least a positive constant times the first term of (18) without its constant. This lower bound needs no spectral assumption. In (18) at $T=p(S-\tfrac12\log S)+s$ the leading factor is bounded above and below by positive constants times $e^{-a(1-a)s}$ for fixed $s$ and large $S$. This proves (4) away from two and the stated two-sided conclusion below two.

## 6. The spectral edge and the power two

The geometric series used in §2 degenerates at two. We prove that, for $2\le t\le C_0 S$ and $S$ large,
$$
 D_2(t)^2\le C K t^{-1/2}e^{-2\rho^2 t}.
 \tag{19}
$$
We give details because the thin part can change the polynomial factor in a heat estimate. The argument uses finite propagation in place of polynomials of a graph adjacency operator, and an explicit radial comparison for a local resolvent. Compare [Grenfell, §2.1](https://hexagonmath.org/2612.11459v3) on a regular tree quotient.

Work in volume measure. Let $f$ be the projection to $M$ at $x$ of a fixed smooth nonnegative radial probability bump supported in a sufficiently small ball of radius less than one on the cover. Then $\|f\|_\infty\le C/v$ by §2. The wave $\cos(r\sqrt{A-\rho^2})f$ is supported in $B(x,1+r)$ by finite propagation speed. Its integral is $\cosh(\rho r)$ and its squared norm is at most $C/v+\cosh^2(\rho r)/V$ by (1). Cauchy–Schwarz gives
$$
 c v e^{hr}\le\operatorname{vol} B(x,r)\le C v e^{hr}
 \qquad(1\le r\le S/(2h)).
 \tag{20}
$$
The shift of one in the radius costs only a constant. Finite propagation here and below is the domain-of-dependence theorem for the wave equation with a constant zeroth-order term. For instance the local energy identity on a backward cone with the positive energy including $|u|^2$ gives nonpositive boundary contribution and an interior term bounded by a constant times this energy. Gronwall preserves zero initial energy.

Choose $4\le R\le S/(8h)$. Take a relatively compact smooth domain containing $\overline{B(x,3R/2)}$ inside $B(x,2R)$ and let $A_D$ be its Dirichlet Laplacian. By projecting off the constant, any test compactly supported there has Rayleigh quotient at least
$$
 \rho^2(1-\operatorname{vol} B(x,2R)/V)
 \ge\rho^2-\tfrac12 R^{-2}
$$
for large $S$, by (8). Let
$$
 w=(A_D-\rho^2+R^{-2})^{-1}f,\qquad L=\langle w,f\rangle .
$$
The positive form gives $w\ge0$ by testing against the negative part, and $\|w\|_2^2\le 2R^2 L$. We claim
$$
 L\le C R/v .
 \tag{21}
$$
Lift the solution to the ball of radius $R$ in hyperbolic space at a lift of $x$. The inhomogeneous elliptic Harnack inequality on fixed interior balls gives
$\sup_{B_1}w\le C(\inf_{B_1}w+1/v)$
and the same bound on the closed unit ball by using slightly larger radii. Indeed the coefficients in these charts are uniformly elliptic with bounded lower-order terms and the lifted right side is bounded by $C/v$. The lifted supremum is at least $L$. Thus either $L\le C'/v$, sufficient already, or the values on the lifted unit sphere are at least $cL$.

In the latter case a positive subsolution on $1\le r<R$, up to a constant multiplier, is
$$
 U(r)=(\sinh r)^{-\rho}e^{B e^{-2r}}\sinh(1-r/R).
$$
Here $B$ is a sufficiently large positive constant depending only on $d$. In fact applying $\Delta+\rho^2-R^{-2}$ to $(\sinh r)^{-\rho}g$ gives that same radial factor times
$$
 g''-(R^{-2}+\rho(\rho-1)(\sinh r)^{-2})g .
$$
The last hyperbolic sine in $U$ solves the constant part. Both factors in $g$ are decreasing and the second derivative of the exponential divided by itself is at least $4B e^{-2r}$. This proves the subsolution inequality. The comparison principle applies on the lifted annulus since the bottom of the hyperbolic spectrum is $\rho^2$. One may also see the latter lower bound by completing the gradient square with $\rho$ times a unit vector field of divergence $h$, using the height coordinate of §3. The outer boundary value of $U$ is zero. Consequently
$$
 w(y)\ge cL e^{-\rho\,\operatorname{dist}(x,y)}
 \quad (1\le\operatorname{dist}(x,y)\le R/2)
$$
by lifting a shortest segment. Integrating its square and using (20) gives $\|w\|_2^2\ge cL^2 v R$ for large $R$. Indeed shells of a sufficiently large fixed thickness ending at $r$ have volume at least $c v e^{hr}$ by subtraction. This proves (21) by the upper bound for $\|w\|_2^2$. Bounded $R$ follows directly from the resolvent norm.

Use the spectral function
$$
 F_R(\lambda)=\int_0^R\cos(s\sqrt{\lambda-\rho^2})\,ds.
$$
For $\lambda\in[\rho^2,\rho^2+R^{-2}]$ it is at least $cR$. On the Dirichlet spectrum $|F_R|^2\le C/(\lambda-\rho^2+R^{-2})$, by the sine formula and the lower spectral bound. By finite propagation $F_R(A)f$ agrees with $F_R(A_D)f$ extended by zero, since the starting radius is less than one. Equation (21) therefore gives
$$
 \|\mathbf1_{[\rho^2,\rho^2+R^{-2}]}(A)f\|_2^2\le C/(Rv).
 \tag{22}
$$
To pass to the heat kernel $k_1(x,\cdot)$ in volume measure, average (9) against the radial probability bump to obtain a multiplier $\beta$. By (9) it is at least $1/2$ for $\rho^2\le\lambda\le\rho^2+1$ if the bump is small enough. Commuting the radial average with heat gives
$P_1 f=\beta(A) k_1(x,\cdot)$.
This follows by self-adjointness tested on smooth functions, with point evaluation after smoothing. Thus (22) holds for $k_1$ with a changed constant. Its full squared norm is at most $C/v$ by §2.

Finally
$$
 D_2(t)^2= V\|P_{t-1}(k_1(x,\cdot)-1/V)\|_2^2 .
$$
For large $t$ split the nonconstant spectrum into intervals $j/t\le\lambda-\rho^2<(j+1)/t$. Up to $(j+1)/t\le1/16$, (22) with $R=\sqrt{t/(j+1)}$ bounds the squared mass by $C\sqrt{(j+1)/t}/v$. These choices meet the upper restriction since $t\le C_0 S$. The heat weights, after extracting $e^{-2\rho^2(t-1)}$, are at most $e^{-j}$. The rest is exponentially small by the full norm bound, which also suffices for bounded $t$. This proves (19), hence (4) at two.

## 7. An exact norm profile in the end of a cusp

We now prove Theorem 3. At large $b$ the ball of radius one lies in the strip $|y-b|\le1$ and contains $|y-b|\le1/2$, since the flat diameter at those heights tends to zero. Thus $v\asymp A_0 e^{-hb}$ with constants uniform for the indicated flat section. In the cusp the height starts at $b$ and follows
$$
 Y_t=b-ht+\sqrt2\,W_t
$$
until the first time $\tau$ it reaches zero, where $W$ is ordinary real Brownian motion. The horizontal coordinate is independent Brownian motion on $F$ run for time $\int_0^t e^{2Y_s}ds$ given the height path. Both facts follow by writing $\Delta=\partial_y^2-h\partial_y+e^{2y}\Delta_F$. This time change is at least $t$ before exit, so the horizontal law relative to normalized flat volume is $1+O(e^{-c t})$ uniformly for $t\ge1$. This follows from the positive first eigenvalue and heat smoothing on fixed compact $F$.

Write $k_t$ for the density relative to $\pi$ of the subprobability that has not exited by $t$. Reflection of the driftless Gaussian and exponential tilting by the drift give, for $y>0$,
$$
 k_t(y,\theta)=\big(1+O(e^{-ct})\big)
 \frac{V e^{hy}}{A_0\sqrt{4\pi_{\rm c}t}}
 \exp\!\left(-\frac{(y-b+ht)^2}{4t}\right)
 (1-e^{-by/t}).
 \tag{23}
$$
The density is zero off the cusp. The first passage density at time $u>0$ is
$$
 \frac{b}{\sqrt{4\pi_{\rm c}u^3}}\exp\!\left(-\frac{(b-hu)^2}{4u}\right).
 \tag{24}
$$
For instance differentiation of the mass in the one-dimensional killed heat kernel gives (24).

Take the $p$th power in (23) and integrate. If the reflection factor is omitted and the height integral extended to the real line, completing the square gives $H_p(t)^p$ from (5), up to the uniform horizontal error. The normalized height integrand now has the Gaussian law
$$
 N\left(b+(1-2/p)ht,\ 2t/p\right).
 \tag{25}
$$
In (6)–(7) its center divided by $\sqrt t$ tends to positive infinity. Also $by/t\to+\infty$ in probability under (25). For $p<2$, $b$ has order at least $t$, for $p=2$ we use $b/\sqrt t\to\infty$, and for $p>2$ the center is at least a positive multiple of $t$. For fixed $M$ all these statements hold without (7). Thus
$$
 \|k_t\|_p=H_p(t)+o(1).
 \tag{26}
$$
Moreover its $p$th power is asymptotically supported at heights tending to infinity. The stationary mass of those heights tends to zero, so positivity and the triangle inequality there give $D_p(t)\ge H_p(t)-o(1)$. This also shows why large powers can be slow even if typical paths have returned. The relevant rare heights for $p>2$ exceed the start by order $t$.

For the upper bound fix a small $\delta>0$ and split the probability at time $t-\delta$ according to whether it has yet exited. The first portion costs at most $\|k_{t-\delta}\|_p$ after the final heat step by contraction. Its missing constant in the comparison to equilibrium costs at most $\Pr(\tau>t-\delta)=o(1)$, since $hb\le S_*+O(1)$ and $T\sim p S_*$. The contribution of earlier exits after subtracting their own constant is bounded by
$$
 \int_0^{t-\delta}\sup_{\theta\in F}
 D_p^{(0,\theta)}(t-u)\,\Pr(\tau\in du).
 \tag{27}
$$
The superscript indicates the starting point. On fixed $M$ the integrand is bounded and tends uniformly to zero as $t-u\to\infty$. Indeed after time $\delta$ the densities are bounded uniformly on the compact starting section by the lift estimate of §2. The ordinary $L^2$ spectral gap on this fixed finite-volume manifold gives decay, with $L^p$ convergence by interpolation. The fixed gap also follows directly from finite volume and the cusp geometry. Outside a compact core the Dirichlet form dominates $\rho^2$ times the squared norm by completing the square in the height variable on each cusp. A unit sequence of mean zero and energy tending to zero would converge locally along a subsequence to a constant by Rellich. The constant is zero by finite volume and the uniform $L^2$ bound. Cutting off outside the core then contradicts the exterior inequality. Here one uses the standard finite cusp decomposition of finite-volume real hyperbolic manifolds. By (24), $t-\tau\to+\infty$ in probability at the times in question, so (27) is $o(1)$.

For the varying case write $s_0=\log(V/A_0)=S_*-hb$ and $\lambda=a(1-a)h^2$. At an entrance point we have the bounds
$$
 D_p^{(0,\theta)}(r)
 \le C_\delta e^{a s_0-\lambda r} r^{-a/2}
      + C_\delta(1+r)^{-1/2}\mathbf1_{\{p<2\}},\qquad r\ge\delta ,
 \tag{28}
$$
for $p\ne2$, by (18), the entrance hypothesis and the fixed-time estimate of §2. For $p=2$ the first term alone holds up to $r\le C(1+\max(s_0,0))$ by (19). For larger $r$ we can use the same expression with $r^{-a/2}$ replaced by one by the spectral gap and fixed-time smoothing. In that case we may take the fixed $C$ so large that the latter bound is exponentially small in $r$. These bounds include bounded $s_0$ after adjusting constants.

The last term of (28) contributes $o(1)$ by $t-\tau\to+\infty$ in probability, which follows from (24) or the Gaussian bound at any fixed earlier time. The leading contribution, using (24), is bounded up to constants by
$$
 e^{-(a-c)hb}\int_0^{t-\delta}
 \left(\frac{t}{t-u}\right)^{a/2}
 \frac{b}{\sqrt{4\pi_{\rm c}u^3}}
 \exp\!\left(-\frac{(b-\nu u)^2}{4u}\right)\,du ,
 \quad c=\min(a,1-a),\quad \nu=h|1-2a|.
 \tag{29}
$$
Here we used $e^{a S_*-\lambda t} t^{-a/2}=O(1)$ and completed the square. The possible exponentially small term for $p=2$ has integral tending to zero separately.

For $p>2$, when $b\ge\nu t/4$ the exponential prefactor in (29) beats even $(t/\delta)^{a/2}$. Otherwise split at $t/2$. The first part costs at most a constant times that prefactor by the first passage formula with drift $\nu$, and the remaining Gaussian is exponentially small. For $p=2$, the first part tends to zero by $b/\sqrt t\to\infty$ and the driftless reflection principle. On $[t/2,t-\delta]$ the integral is at most $C (b/\sqrt t)e^{-b^2/(4t)}$ since $a/2<1$.

For $p<2$ we must retain the mixture over exit times **inside** the norm, since (29) alone can lose a power of $t$ when $\nu t$ is close to $b$. Use the last $\delta$ of heat at the entrance as the smoothing of §2, leaving radius time $r=t-u-\delta$. The spherical bounds (12) hold uniformly for these initial densities with $K$ replaced by $C_\delta e^{s_0}$. The part at radii above $\max(0,s_0/h)$ has norm $o(1)$ after mixing over $u$, by exponential decay in excess radius from (12), the interval estimate (15) and $t-\tau\to+\infty$ in probability. For lower radii, (17) applies to the full mixture, since conditional averages in any unit interval obey the same two bounds irrespective of the entrance point or exit time. In (17) use $K=e^{s_0}$, absorbing constant factors.

Write $w_j$ for the resulting mixed radius masses and $U_j=w_j e^{-ahj+\lambda(t-\delta)-ahb}$. We claim
$$
 \sum U_j=o(1),\qquad \sup U_j\le C_\delta t^{-1/2}.
 \tag{30}
$$
Indeed the first passage density tilted by $e^{\lambda u-ahb}$ is exactly (24) with $h$ replaced by $\nu>0$. Its mass through time $t$ tends to zero by (7), since $(b-\nu t)/\sqrt t\to+\infty$. The radius weights at time $r$ tilted by $e^{\lambda r-ahj}$ have bounded total mass by §3, proving the first estimate. For $u\le t/2$ their maximum is $O(t^{-1/2})$ by the same proof. On $u>t/2$ the tilted first passage density is $O(t^{-1/2})$ since $b=O(t)$. Each tilted radius weight has bounded integral over $0\le r<\infty$, uniformly in $j$. In fact the proof of (16) bounds it by a constant times
$$
 \sum_{l\ge0} e^{-ahl}
 \Pr\{N(\nu r,2r)\in[j-l-1,j-l+1]\}.
$$
Its integral is finite uniformly because the integrated Gaussian density at $x$ is
$\nu^{-1}\exp((\nu x-\nu |x|)/2)$,
by the elementary Gaussian integral. This proves (30). The contribution from (17) is therefore at most
$$
 C_\delta e^{a S_*-\lambda t}
 \left[(\sup U_j)^{p-1}\sum U_j\right]^{1/p}=o(1).
$$
This proves the necessary bound on the centered early exits themselves in the remaining case.

For all $p>1$ the upper bound is now $H_p(t-\delta)+o(1)$ for each fixed $\delta$. Taking the limit superior of the excess over $H_p(t)$ and then letting $\delta\downarrow0$ proves (6).

### Total variation and entropy in a fixed cusp

We finish the two claims for fixed $M$ without (1). In the central window the first passage density up to time $t$ is $O(t^{-1/2})$ by (24). Replace exits by their constant part in total variation at cost $O(t^{-1/2})$, using the integrable exponential convergence from the compact starting section for lags at least one, and the trivial bound one for shorter lags. Write $\alpha=\Pr(\tau>t)$. By reflection or (23) it differs from $\Pr(Y_t>0)$ by $O(t^{-1/2})$, since $b/t$ stays bounded below. In particular $\alpha$ is bounded away from zero at bounded central offsets. After the replacement, total variation is $\int(k_t-\alpha)_+\,d\pi$. The killed density is below $\alpha$ for $y<y_0-C$ with $y_0=(\log t)/(2h)$ and some fixed $C$, by (23). Above $y_0+C$ the stationary mass is $O(t^{-1/2})$. A strip of bounded width has killed mass $O(t^{-1/2})$. Thus the answer equals $\Pr(Y_t\ge y_0)+O(t^{-1/2})$, giving (2).

At the times of (3) use entropy contraction from $t-1$ followed by convexity for the mixture of paths still in the cusp at $t-1$ and the earlier exits, each run for one final unit. For the earlier exits the entropy cost is $o(1)$ by convergence from the section, uniformly bounded entropy after the extra unit, and $t-\tau\to+\infty$ in probability. For the surviving mass $\alpha'=\Pr(\tau>t-1)=o(1)$, the cost before this final heat step is at most
$$
 \int k_{t-1}\log k_{t-1}\,d\pi-\alpha'\log\alpha'
 \le \mathbb E(hY_{t-1})_++o(1)
$$
by (23). Shifting the mean by the bounded amount $S-hb$ and the time by one changes this last expectation by $o(1)$ by the same small-tail argument as in §4. The lower bound there used only support and remains valid. This proves (3) and completes Theorem 3. Finally the assertion about $D_\infty$ follows by testing on height tails. To reach height $y$ in fixed time requires universal covering displacement at least $y-O(1)$, with Gaussian tail, whereas stationary mass decays only exponentially.


## 8. Transition from entropy to powers

The constants for a fixed $p$ in (17)–(18) cannot simply be used as $p$ decreases to one. We give an additive estimate in a range that includes both the entropy window and the passage to a different mixing scale. In this section assume (1), and use the Rényi divergence
$$
 \mathcal R_{1+\eta}(t)=\frac1\eta\log\int f_t^{1+\eta}\,d\pi,\qquad \eta>0.
$$
Put
$$
 \sigma=\sqrt{2T},\quad z=(T-S)/\sigma,\quad a=\frac{\eta}{1+\eta},
 \quad k=a\sigma,\quad W=T^{-\eta/2}\exp(\eta S-aT).
$$

**Theorem 4.** Suppose $T\sim S$, $\eta\to0$, $\tfrac12\sqrt{\log S}\le z$, $k$ is bounded below by a positive constant, $k=O(z)$ and $W=o(1)$. Then
$$
 \int f_t^{1+\eta}\,d\pi=1+W\Phi(k-z)-\Phi(-z)+o(\eta).
 \tag{31}
$$
In particular these conclusions hold.

* At the times in (3), if $k/z\to\beta$ with $0\le\beta<1$, then $\mathcal R_{1+\eta}(t)\to e^{-s}/(1-\beta)$. This includes $k\to0$.
* If $k-z\to l\in\mathbb R$ and $W/\eta\to L\in(0,\infty)$, the limit is $L\Phi(l)$.
* If $k-z\to+\infty$ and $W/\eta\to L\in(0,\infty)$, the limit is $L$.

The last two statements retain the growth and lower bounds on $z,k$ in the theorem. The factor $T^{-\eta/2}$ in $W$ matters for orders approaching one slowly. The middle case is nonempty. For example take $k=z$, so $W=T^{-\eta/2}\exp(-(1+\eta)z^2/2)$, and solve $W/\eta=L$. At $z$ between $\tfrac34\sqrt{\log S}$ and $\tfrac54\sqrt{\log S}$ the ratio crosses every fixed positive value for large $S$ by continuity.

### Proof of (31)

Use integer shells of the variable $hR$ up to $S$, with a possible last partial shell. For $R=R_t$ or $R_{t-1}$ write $w_j$ for the shell masses and set
$$
 \mu_j=w_j e^{a(1-a)T-aj},\quad
 \overline w_j=T^{-1/2}e^{-a(1-a)T+aj},\quad
 L_j=e^{S-j}\overline w_j.
$$
We use four estimates, uniform in the given range,
$$
 \begin{aligned}
 \sum w_j &= \Phi(-z)+O(1/\sigma),&
 \mu_j &\le C/\sqrt T,\\
 \sum\mu_j&=\Phi(k-z)+O(\eta+1/\sigma),&
 \sum\mu_j\left|\log(\mu_j\sqrt T)\right|&\le C .
 \end{aligned}
 \tag{32}
$$
As usual zero masses contribute zero. For the maximum, on a fixed positive fraction of each shell the Gaussian $hB$ lies between $j-C$ and $j+1$ by (14). Under the tilt by $e^{a(1-a)T-ahB}$, this Gaussian has mean $(1-2a)T$ and variance $2T$ at time $t$. Using $t-1$ instead changes the mean and variance by bounded amounts and the normalization by $1+O(a)$. Thus $\mu_j$ is bounded by a constant times the tilted Gaussian mass on this enlarged interval. This proves the maximum bound as well as a Gaussian envelope
$$
 \mu_j\sqrt T\le C\exp\!\left(-c\,(j-(1-2a)T)^2/T\right).
$$
It implies the last bound in (32) using $x|\log x|\le C'\sqrt x$ on a bounded interval. For the sum of $\mu_j$, replacing the shell exponential by the tilt using $hB$ costs $O(a)$ in total, since (14) gives $\mathbb E[e^{ahZ}-1\mid R]=O(a)$. The total tilted shell mass before truncation is bounded by comparison to the normalized Gaussian tilt. Replacing the cutoff $hR\le S$ by $hB\le S$ costs $O(1/\sigma)$ under the tilt. Indeed on shells at distance $j'$ to the right the conditional exponential tail in (14) still holds with a smaller fixed rate, and each tilted shell has mass $O(1/\sigma)$. This proves the second line. The untilted version gives the first estimate.

For the **lower bound**, use $R_t$. As in §5, the conditional densities have powers of order $1+\eta$ integrating to at least $C^{-\eta}e^{\eta(S-j)}$. Including the remaining mass as one component gives
$$
 \int f_t^{1+\eta}\,d\pi\ge
 (1-\textstyle\sum w_j)^{1+\eta}
 + C^{-\eta} W\sum\mu_j(\sqrt T\,\mu_j)^\eta .
 \tag{33}
$$
The last sum equals $\sum\mu_j+O(\eta)$ by (32). As $\sum w_j=o(1)$, the first term is $1-\sum w_j+o(\eta)$. Here and below the first estimate of (32) can be sharpened to $\sum w_j=\Phi(-z)+o(1/\sigma)$. Indeed the Gaussian density at bounded distance from $S$ is $o(1/\sigma)$, so the crossing error summed with the fixed exponential weights is $o(1/\sigma)$ by dominated convergence. The fixed change of time has the same improved error by differentiating the Gaussian distribution function. Since $W=o(1)$ and $1/\sigma=O(\eta)$, (33) gives the desired side of (31).

For the **upper bound**, use $R_{t-1}$ and one-unit heat smoothing. The part $H$ beyond $S$ has mass $m=1-\sum w_j$ and satisfies
$$
 \int H^{1+\eta}\,d\pi\le m+o(\eta).
$$
Indeed by (12) and (15), $\|H-m\|_q=O(1/\sigma)$ for fixed $1<q<2$. Interpolate the moment between one and $q$ and use $m\to1$. Let $g_j$ be the probability density conditional on shell $j$ and $F_j=H+\sum_{i\ge j}w_i g_i$ for the early shells. From (12), with $b=1-1/q$,
$$
 \|g_j\|_q\le C e^{b(S-j)},\qquad
 \|F_j\|_q\le C\left(1+\overline w_j e^{b(S-j)}\right)
$$
since $w_i\le C\overline w_i$ and $a<b/2$ eventually. Add the shells in descending order. The increase in the moment from adding shell $j$ is at most
$$
 (1+\eta)w_j \int g_j F_j^\eta\,d\pi
 \le (1+\eta)w_j\left(\|g_j\|_q\|F_j\|_q^{q-1}\right)^{\eta/(q-1)}
 \le (1+\eta) C^\eta w_j
 \max\left(L_j^\eta,e^{\eta(S-j)/q}\right).
 \tag{34}
$$
The middle bound is Jensen in $g_j\,d\pi$ followed by Hölder. The sum of $w_j L_j^\eta$ is exactly $W\sum\mu_j$. On shells where the other term is larger, $b(S-j)<-\log\overline w_j$, whence
$$
 S-j\le C(\log T+z^2)
$$
by $k=O(z)$ and $a<b/2$. There the difference of the two factors inside the maximum is at most
$C\eta(\log T+z^2)\exp(C\eta(\log T+z^2))$
by the mean value theorem. The sum of the $w_j$ is at most $C e^{-c z^2}$ by the Gaussian lower tail since $R\ge B$. Thus the error after summation is $o(\eta)$, using $\log T=O(z^2)$. The prefactor $(1+\eta)C^\eta$ costs $O(\eta W)=o(\eta)$. Combining (32) and (34) proves (31).

### Consequences of the Gaussian formula

In (3), when $k$ is bounded below and $k/z\to\beta<1$,
$$
 W=\exp(k^2/2-kz)\left(1+O(\eta\log S)\right).
$$
Here $\eta S-aT=(1+\eta)(k^2/2-kz)$ and $W=o(1)$. Replacing $W$ by the leading exponential in $W\Phi(k-z)$ costs $o(\eta)$ by the Gaussian tail bound at $z-k$. The difference after replacement satisfies
$$
 e^{k^2/2-kz}\Phi(k-z)-\Phi(-z)
 =k\int_0^\infty e^{kv}\Phi(-z-v)\,dv
 \sim \frac{k\phi(z)}{z^2(1-\beta)} .
$$
The identity follows by integration by parts. Substitute $v=w/z$ and use the Gaussian tail bound for domination. Divide by $\eta$ and use (3). For $k\to0$, monotonicity of Rényi divergence in the order by convexity of the logarithmic moment puts it between entropy and the case $k=1$ at the same time. Subsequences give the full first assertion. Finally when $k-z$ tends to a finite number or to positive infinity,
$$
 \frac{\Phi(-z)}W\le \frac{C}{z}
 \exp\!\left(-\tfrac12(k-z)^2+
       \eta(\tfrac12\log T+kz-k^2/2)\right)=o(1).
$$
For the last step, if $z=O(\sqrt{\log T})$ then $\eta=O(z/\sigma)$ makes the second exponent term $o(1)$. If $z/\sqrt{\log T}\to\infty$, use $W/\eta\to L$ and $\eta\ge c/\sigma$ directly in the ratio on the left. This covers all subsequences. Taking logarithms in (31) proves the remaining claims.

**Orders below one.** In contrast, for each fixed $0<q<1$ and bounded $z$ the limit formula is
$$
 \mathcal R_q(t)=-\frac{q}{1-q}\log\Phi(z)+o(1).
$$
Indeed the part of the smoothed mixture beyond $hR=S$ equals its mass plus $o(1)$ in $L^1$ by (12) and (15). Its mass is $\Phi(z)+o(1)$. The strip $S-\log S<hR\le S$ has vanishing mass. The earlier part is concentrated on a set of vanishing stationary probability, since we can restrict the initial one-unit heat step to distances at most $(\log S)/(2h)$ with vanishing loss and then apply (8). For any such set $E$ the integral of the $q$th power of a subprobability density over $E$ is at most $\pi(E)^{1-q}$. The result follows by subadditivity of $x^q$ and $|x^q-y^q|\le|x-y|^q$ on the nonnegative axis.

## 9. Checks, scope and remaining questions

There is a direct diagnostic for the height restriction at two. In (23) suppress only the horizontal factor. The squared norm divided by $H_2(t)^2$ is exactly $1-\exp(-b^2/(2t))$. Under (25) the square of the reflection term contributes the missing negative half of the Gaussian centered at $b$, and the cross term gives the exponential subtraction. At fixed $b/\sqrt t$ dropping the reflection correction would be wrong. The independent integration in `challenge.py` tests this identity at 42 pairs of heights and times.

As a separate numerical test, keep the paths that hit zero by reflecting the drifted height there. This half-line process, with $h=1$, has stationary density $e^{-y}$ and distribution function at $y\ge0$
$$
 \Phi((y-b+t)/\sqrt{2t})-e^{-y}\Phi((t-b-y)/\sqrt{2t}).
$$
This follows by the reflection principle with drift, or by differentiating and checking the forward heat equation with zero flux at zero. The script `check.py` integrates its centered density directly. For the 15 combinations of $p\in\{1.25,1.5,2,3,5\}$ and $T=p(b-\tfrac12\log b)+c$ with $c=-3,0,3$, the largest relative discrepancy from (5) with $S_*=b$ is 5.51 percent at $b=64$ and below $10^{-6}$ at $b=4096$. The central total variation errors multiplied by $\sqrt b$ stay below 0.51 in the twelve tests. At $b=10^8$, $s=0$ in (3) and $k/z=1$, the moment excess divided by $\eta$ is about 5.301, versus 5.304 for the correction from (31). The convergence of the entropy estimate itself is slow. The same example at order one gives about 1.30 for a limit of 1.

Both tests use floating-point quadrature. The reflected process is a check on the asymptotic mechanism, not a quotient of hyperbolic space. Eight Lean proofs check the radial conjugation and subsolution algebra, the implication of the resolvent estimates, the height and hitting-time square completions and the shell weight identities. The analysis and geometry are proved in the text.

The half-logarithm correction does not give the bounded term of the total variation mixing time. For varying manifolds with small eigenvalues an additional estimate of their local spectral weights would be needed. For general starts at and above power two we give a sharp worst-case upper bound. We do not identify the fastest possible mixing there, or a uniform profile for intermediate cusp depths.
