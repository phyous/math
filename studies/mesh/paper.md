## Abstract

A Fourier approximation of a viscous flow can stay smooth forever even if the underlying equation develops a singularity. We prove a test using the energy in the upper half of the retained frequencies of the approximation itself. One sufficiently quiet record, with measured growth and initial error accounted for, certifies smoothness of the three-dimensional Navier–Stokes solution through a proposed event time $T$.

At a first singularity under a Type I $L^4$ bound the upper octave obeys a two-sided law. With cutoff $N$, its energy integrated over **every** fixed nonempty interval in the clock $N^2(t-T)$ is of order $N^{-3}$ in physical time, even on intervals strictly after the event. The total velocity error at $T$ is of order $N^{-1/2}$ in $L^2$, the best possible with that bandwidth. The results hold on the periodic cube and in the whole space. On the cube we also give a sufficient time-stepping rule that preserves the law. We bound the signal on arbitrary measurable portions of a record, including portions selected for low energy.

Under the additional hypothesis of a profile repeating up to rotation we identify the coefficient of the law. It is a positive continuous function of $\log N$, computed from a unique solution of the cutoff-one equation matched in the distant past. We assume no particular singularity construction for the general bounds and do not establish existence of a singularity here.

## 1. What can a single resolution tell us?

[Newton, Gibbon and Sreenivasan, p. 52](https://arxiv.org/abs/2612.09131v2) ask whether the scaling of proposed Navier–Stokes singularities can be seen in simulations and whether localized extreme events present a fundamental resolution problem. We study a precise version. In a computation with a sharp frequency cutoff, must a detectable amount of energy reach the last octave? Can it arrive only before the putative collapse, so that a late check would miss it? Spectral estimates on the exact flow alone need not answer either question. At the relevant length the truncated flow can have a different shape.

Use $\mathbb R^3$ or the torus of side $2\pi$. All spatial integrals use Lebesgue measure, including on rescaled tori. Use angular frequencies, Euclidean lengths and the Frobenius norm on tensors. Write $P_N$ for orthogonal projection onto $|\xi|\le N$, $\mathbb P$ for the solenoidal projection, and $Q_N=P_N-P_{N/2}$. Take smooth solenoidal data $f$, Schwartz in the whole space. Set viscosity to one, with no external force. Let $u$ be the maximal strong solution and use its Fourier–Galerkin approximation
$$
 \begin{aligned}
 u_t-\Delta u&=-\mathbb P\operatorname{div}(u\otimes u),& u(0)&=f,\\
 (u_N)_t-\Delta u_N&=-P_N\mathbb P\operatorname{div}(u_N\otimes u_N),
    &u_N(0)&=P_N f .
 \end{aligned}                                                   \tag{1}
$$
Here $N\ge1$ can be real. Multiply before projecting, with no aliasing. The second equation is global by its energy identity and local Lipschitz continuity on the band of $L^2$. It is finite dimensional on the torus. By default time is continuous. Section 8 addresses finite steps.

Fix $T>0$. Measure
$$
 \begin{aligned}
 A_N&=\sup_{0\le t\le T}(T-t+N^{-2})^{1/8}\|u_N(t)\|_4,\\
 B_N(a,b)&=N^3\int_{T+a/N^2}^{T+b/N^2}\|Q_N u_N(t)\|_2^2\,dt ,
 \qquad a<b,\quad a\ge -N^2T .
 \end{aligned}                                                   \tag{2}
$$
The integrand is twice kinetic energy in the octave. A **Type I event** below means a first finite singular time $T$ with
$$
                          \sup_{t<T}(T-t)^{1/8}\|u(t)\|_4<\infty . \tag{3}
$$
This specific convention matters. Merely bounding $(T-t)^{1/2}\|u(t)\|_\infty$ does not enter as a substitute hypothesis.

**Theorem 1.** For any fixed $K<\infty$, there are $R,\eta>0$ and $N_0$ such that one record satisfying
$$
                 N\ge N_0,\qquad A_N\le K,\qquad B_N(-R,0)<\eta    \tag{4}
$$
certifies smoothness through $T$. These constants can be taken uniformly for $f$ with specified upper bounds in finitely many Sobolev norms, given $T,K$. Section 2 gives a direct one-record inequality with explicit constants, also valid with a measured residual.

**Theorem 2.** A bounded subsequence of $A_N$ as $N\to\infty$ is equivalent to either smoothness through $T$ or a Type I event there. In either case all $A_N$ are bounded.

* In the smooth case $B_N(-N^2T,b)=O_j(N^{-j})$ for every fixed $b$ and every $j>0$.
* At a Type I event, for **every** fixed finite $a<b$,
$$
 B_N(a,b)\asymp_{a,b}1,\qquad B_N(-N^2T,b)\asymp_b1 .              \tag{5}
$$
Uniformly on compact sets of $\tau\in\mathbb R$,
$$
 \|\nabla^j u_N(T+\tau/N^2)\|_p\asymp N^{1+j-3/p}
 \quad\text{if }\quad
 \begin{cases}j=0,\ 4\le p\le\infty,\\ j\ge1,\ 2\le p\le\infty .\end{cases}       \tag{6}
$$
Here and below the comparison constants may depend on the solution and fixed parameters, and are independent of sufficiently large $N$.

**Theorem 3.** At a Type I event $u(T)$ exists strongly in $L^2$ and
$$
  \|u_N(T)-u(T)\|_2\asymp
  \inf_{\operatorname{supp}\widehat f_*\subseteq\{|\xi|\le N\}}
               \|f_*-u(T)\|_2\asymp N^{-1/2}.                         \tag{7}
$$
For every fixed $b\ge0$ and every Leray–Hopf continuation,
$$
 \sup_{0\le t\le T+b/N^2}\|u_N(t)-u(t)\|_2^2+
 \int_0^{T+b/N^2}\|\nabla(u_N-u)\|_2^2\,dt\ \lesssim_b\ N^{-1}.     \tag{8}
$$
Both terms separately have this order already at $b=0$. This comparison says nothing about the selection of a solution at a fixed positive time past $T$.

Section 7 identifies a positive periodic leading coefficient for (5) and for the errors in (7) with an extra hypothesis. Section 8 gives a finite-step version of (5)–(8) for the periodic cube. The singularity hypothesis enters these conclusions explicitly. Section 2's finite test requires no hypothesis on the behavior of the true solution.

## 2. A one-record inequality

Put $\tau=N^2(t-T)$, $\tau_0=-N^2 T$, $a_\tau=1-\tau$ for $\tau\le0$. At an arbitrary center $z$ write
$$
 U(\tau,y)=N^{-1}u(T+\tau/N^2,z+y/N),\qquad
 v(\tau,y)=N^{-1}u_N(T+\tau/N^2,z+y/N).                           \tag{9}
$$
The new cutoff is one and the rescaled torus has side $2\pi N$. Then
$$
 A_N=\sup_{\tau_0\le\tau\le0}a_\tau^{1/8}\|v(\tau)\|_4,\qquad
 h(\tau)=\|Q_1 v(\tau)\|_2=\sqrt N\|Q_N u_N(t)\|_2,\qquad
 B_N(a,b)=\int_a^b h^2\,d\tau .
$$

For this test we may more generally use any continuous piecewise smooth, solenoidal, unit-band record $v$ in (9) with
$$
 v_\tau-\Delta v=-P_1\mathbb P\operatorname{div}(v\otimes v)
                      +\mathbb P\operatorname{div} H
$$
and compute $A_N,h$ from it. Assume spatial $L^2$ and bounded $L^2$ tensor residual on the record. For the exact Galerkin solution $H=0$. Define
$$
 \begin{aligned}
 g&=\|H\|_2+c h(2\|v\|_4+c h),\qquad c=3/5,\\
 e_0&=a_{\tau_0}^m\|U(\tau_0)-v(\tau_0)\|_4,\qquad
 G_m=\sup_{\tau_0\le\tau\le0} a_\tau^{m+1/8}g(\tau),\\
 C_m&=\tfrac16\,\mathrm B(1/8,m),\qquad m\ge1 .
 \end{aligned}
$$
The initial error uses only the initial data. The supremum for a piecewise record can be essential. The following is sufficient for smoothness through $T$ when it holds for some $r>0$.
$$
                e_0+C_m(G_m+2A_Nr+r^2)<r .                          \tag{10}
$$
It guarantees $\|U(\tau)-v(\tau)\|_4<r a_\tau^{-m}$ to the last time.

### The heat constants

On either domain, uniformly also with a spherical cutoff inserted,
$$
 \|e^{s\Delta}\mathbb P\operatorname{div}\|_{2\to4}
                  \le \tfrac16 s^{-7/8}, \qquad s>0 .             \tag{11}
$$
The $2\to2$ bound is $(2es)^{-1/2}$ by Plancherel. For $2\to\infty$, test the output against a unit vector at a point and apply Fourier Cauchy–Schwarz. Squared, the bound is
$$
 \frac23(2\pi N)^{-3}\sum_{k\in N^{-1}\mathbb Z^3}|k|^2 e^{-2s|k|^2}
 \le \frac23\frac3{4s}(8\pi s)^{-3/2} .
$$
The factor $2/3$ follows by signed coordinate permutations in $I-\hat k\hat k^\top$, with zero frequency contributing nothing. Dropping any frequency cutoff only increases the sum. In the whole space replace the normalized sum by $(2\pi)^{-3}$ times an integral, giving equality in the last estimate. For the lattice sum apply Poisson summation to the Gaussian and differentiate in $s$. Beyond the term at the origin of the reciprocal sum the additional terms are
$$
 (8\pi s)^{-3/2}
 \sum_{l\ne0}\left(\frac3{4s}-\frac{\pi^2N^2|l|^2}{4s^2}\right)
                  e^{-\pi^2N^2|l|^2/(2s)}
$$
before the factor $2/3$. They are nonpositive through $s=\pi^2 N^2/3$. For larger $s$ every $s^{5/2}|k|^2 e^{-2s|k|^2}$ decreases. Interpolation gives constant $(4e(8\pi)^{3/2})^{-1/4}<1/6$. Also $\|w\|_4\le c\|w\|_2$ for unit-band $w$. Use the same Fourier count without derivatives and interpolate, obtaining at most $(3/(2\pi))^{3/4}$ since $(2N+1)^3\le(3N)^3$. The volume estimate in the whole space is smaller.

### The test

Write $v=v_{\rm low}+Q_1v$. The low-low product has frequencies at most one, hence
$$
       \|(I-P_1)(v\otimes v)\|_2\le c h(2\|v\|_4+c h).
$$
Up to any regular time let $D$ be the running supremum of $a_\tau^m\|U-v\|_4$. Heat contraction on the data and (11) on the mild equation for the difference give
$$
 D\le e_0+C_m(G_m+2A_ND+D^2),
 \qquad
 \int_0^\infty s^{-7/8}(a+s)^{-m-1/8}\,ds
      =a^{-m}\mathrm B(1/8,m).
$$
We used $2m\ge m+1/8$ and $a_\tau\ge1$. Condition (10) excludes a first crossing of $r$ by continuity. Bounded $L^4$ ensures extension, for instance by restarting the mild integral on intervals of length proportional to $(1+\|U\|_4)^{-8}$ by (11). This proves (10). It controls roundoff or temporal approximation only if an actual initial and residual enclosure is supplied.

The radius can be chosen explicitly. If $2C_m A_N<1$, take $r=(1-2C_m A_N)/(2C_m)$. Then (10) is precisely $4 C_m(e_0+C_m G_m)<(1-2C_m A_N)^2$. Completing the square shows this is the best choice in that inequality.

One can replace the time supremum on the shell by a weighted energy reading, even without derivative measurements. For the exact Galerkin solution set
$$
 I=\int_{\tau_0}^0 a_\tau^{3m}h(\tau)^2d\tau,\qquad
 L=h(\tau_0)+5A_N^2,\qquad l=\min(1,|\tau_0|/2).
$$
Then
$$
 M=\sup a_\tau^m h(\tau)\le
 2^{3m/2+2}\max\big\{(LI)^{1/3},(I/l)^{1/2}\big\},
 \qquad G_m\le c M(2A_N+c M).
$$
Indeed the shell heat kernel decays at least as $e^{-s/4}$ on $L^2$, so $h\le h(\tau_0)+4A_N^2$ by the projected mild equation. Its norm is $L$-Lipschitz by the shell equation. Where $M$ is attained with shell norm $h_*$, there is a one-sided interval of length $\min(l,h_*/(2L))$ with norm at least $h_*/2$ and weight base at least half its value at the maximum. Integrating yields the stated bounds, with the vanishing case immediate. The short-window form (4) instead uses uniform decay far from the event.

## 3. Uniform control away from the last grid times

We will use two versions of the following estimates. For $w=u_N$ suppose $A_N\le K$ and put $q=T-t+N^{-2}$. For $w=u$ suppose (3) with bound $K$ and put $q=T-t$. For integers $j\ge1$,
$$
 \|\nabla^j w\|_4\lesssim_j q^{-1/8-j/2},\qquad
 \|\nabla^j w\|_2\lesssim_j q^{1/4-j/2},\qquad
 \|\nabla^i w\|_\infty\lesssim_i q^{-(1+i)/2}\quad(i\ge0).          \tag{12}
$$
The constants use only $K,T$ and finitely many data norms at each order. Sharp ball projection need not be bounded on $L^4$.

For the first estimate use induction. At a chosen time with value $q$, work on the preceding interval of length $\delta q$, shortened at zero, where the parameter stays comparable to $q$. In the mild equation at elapsed time $s$ from its left endpoint, bound $s^{1/2}\|\nabla^j w\|_4$. The initial term costs $C_j q^{-1/8-(j-1)/2}$ using one heat derivative. For the product put all $j$ derivatives on its factors and apply (11). The terms with $j$ on a single factor cost at most $C_j K\delta^{1/8}$ times the supremum being estimated, by integration of $(s-b)^{-7/8}b^{-1/2}$ and the time weight. Lower products cost at most $C_j s^{5/8}q^{-1/4-j/2}$ by induction. Choose $\delta$ small to absorb. For shortened intervals use the unweighted supremum and initial $\|\nabla^j w(0)\|_4$ controlled by Sobolev from $H^{j+1}$, uniformly in the projection. The absorption is unchanged and the initial cost fits since $q\le T+1$. This proves the $L^4$ estimates. The sup estimates follow by scaled Sobolev on balls of radius comparable to $\min(1,\sqrt q)$ using one more $L^4$ derivative.

For the $L^2$ derivative bound, place the $j$ derivatives on the tensor at heat lags $s\le q$, and on the kernel for larger lags. In addition to the initial bound this costs at most
$$
 C_j\int_0^q s^{-1/2}q^{-1/4-j/2}\,ds
 + C_j\int_q^\infty s^{-(j+1)/2}(q+s)^{-1/4}\,ds
 \lesssim_j q^{1/4-j/2}.
$$
Here only Plancherel is needed on the heat operator. In particular in the Galerkin case
$$
              h(\tau)\lesssim_l a_\tau^{-l}\qquad(l\ge1)           \tag{13}
$$
by taking $j$ large and using $|\xi|>N/2$ on the octave.

To finish Theorem 1, choose $m$ so $C_m(2K+1)<1/2$, possible by dominated convergence in the beta integral. For the exact Galerkin initial data $e_0\to0$ by $H^1\hookrightarrow L^4$ and a sufficiently high Sobolev bound on $f$. Use (13) to make the contribution of $\tau<-R$ to $C_m G_m$ smaller than $1/8$ uniformly by choosing $R$. On $[-R,0]$ the shell equation gives
$$
             |h'|\le h+\|v\|_4^2
$$
almost everywhere, by the unit bandwidth. Thus $h$ is uniformly Lipschitz by (13). Its supremum on this fixed interval is arbitrarily small if its squared integral is sufficiently small, since any peak persists to half its height over a one-sided interval of length at least the smaller of $R/2$ and the half-height divided by the Lipschitz bound. With $r=1$, (10) now follows from (4) for sufficiently large $N$. This argument takes measurements on the approximation throughout.

## 4. From a true growth bound to approximation error

Assume (3). Write $d=(T-t)^{1/2}$, $H_N=(I-P_N)u$, $Z=P_Nu$. In the region $Nd\ge1$, for every $m\ge1$,
$$
 \|H_N\|_2\lesssim_m d^{1/2}(Nd)^{-m},\qquad
 \|\nabla^i H_N\|_\infty\lesssim_{m,i}d^{-1-i}(Nd)^{-m}
 \quad(i\ge0).                                                   \tag{14}
$$
The first follows from (12). For the second sum over doubled shells starting at $N$, using Bernstein and the first bound at higher order. Interpolation gives $\|Z\|_4\lesssim d^{-1/4}$ and $\|\nabla Z\|_\infty\lesssim d^{-2}$.

Test the equation for $w=u_N-Z$ by $w$. Transport by $u_N$ cancels, leaving stretching by $\nabla Z$ and the discrepancy of $u\otimes u$ from $Z\otimes Z$. The latter has $L^2$ norm at most $C_j d^{-1/2}(Nd)^{-j}$ by (12) and (14). Absorbing half the dissipation gives
$$
 \frac{d}{dt}\|w\|_2^2+\|\nabla w\|_2^2
             \le C d^{-2}\|w\|_2^2+C_j d^{-1}(Nd)^{-2j}.
$$
The initial difference vanishes. The amplification from $s$ to $t$ is at most $(d(s)/d(t))^{2C}$ and in the variable $x=d(s)$ one has $|ds|=2x\,dx$. Integrating with $2j>2C+1$ and increasing $j$ arbitrarily yields
$$
 \|u_N(t)-u(t)\|_2^2+
 \int_0^t\|\nabla(u_N-u)\|_2^2\,ds
               \lesssim_m d(t)(N d(t))^{-m}\qquad(N d(t)\ge1) .       \tag{15}
$$
Indeed the same estimate for the discarded gradients follows directly by using $\|\nabla H_N\|_2\lesssim_j d^{-1/2}(Nd)^{-j}$ in the integral. By bandwidth, $\|w\|_4\lesssim N^{3/4}\|w\|_2$, so $\|u_N\|_4\lesssim d^{-1/4}$ here. Also $h(\tau)$ obeys (13) for $\tau\le-1$ directly from (12) and (15).

### The last step in length

For sufficiently large $N$ freeze $F=P_Nu(t_*)$ at $t_*=T-N^{-2}$. Then
$$
 \|\nabla F\|_2+\|F\|_4^2\lesssim\sqrt N,\qquad
 \|\nabla F\|_\infty\lesssim N^2.
$$
For $W=u_N$ and for $W=u$ separately, with $b\ge0$ fixed, we have
$$
 \sup_{t_*\le t\le T+b/N^2}\|W-F\|_2^2+
 \int_{t_*}^{T+b/N^2}\|\nabla(W-F)\|_2^2\,dt
                         \lesssim_b N^{-1}.                          \tag{16}
$$
In fact the energy estimate relative to $F$ has the same structure, with stretching coefficient $C N^2$ and squared tensor residual bounded by $C(\|\nabla F\|_2^2+\|F\|_4^4)\lesssim N$. Start with squared error $O(N^{-1})$ by (14)–(15) and integrate for $(1+b)N^{-2}$. For a Leray–Hopf solution this follows in integrated form by testing weakly against the fixed smooth $F$ and using the energy inequality. Frequency truncation and Sobolev approximation justify this test on the whole space. Weak–strong uniqueness and strong continuity before $T$ allow the start at $t_*$ by approximation with good earlier times. Use weak continuity and lower semicontinuity at the right endpoints.

Thus (8) holds. In (9), (16) for $u_N$ and Bernstein give uniform $L^4$ and gradient $L^2$ bounds on bounded intervals of grid time, with (12)–(15) covering earlier times. In particular $A_N$ is bounded. All higher rescaled derivatives in the norms of (6) are bounded by bandwidth. This proves the upper half of (5)–(6) since $h\le2\|\nabla v\|_2$ and (13) handles the long past.

If the true solution is smooth through $T$, the comparison for (15) with a fixed positive lower time margin gives convergence faster than every power on a slightly longer fixed interval, hence the stated smooth-case estimates. The same comparison on each proper regular interval shows that a bounded subsequence of $A_N$ forces the bound $\|u(t)\|_4\lesssim(T-t)^{-1/8}$ before the earlier of $T$ and the first singularity. Any first event strictly earlier would contradict $L^4$ continuation. This proves the equivalence in Theorem 2.

## 5. Why the upper octave must be active

We give the compactness argument since estimate (10) alone does not force a signal on every time interval.

### Limits at the resolution scale

Assume (3). Along any $N\to\infty$ with arbitrary centers $z=z_N$, a subsequence of (9) satisfies
$$
                  U\longrightarrow V\quad(\tau<0),\qquad
                  v\longrightarrow W\quad(-\infty<\tau<\infty)
$$
locally smoothly on the indicated spacetime domains in $\mathbb R^3$. The limit $V$ solves the full equation, $W$ the unit-cutoff equation, and
$$
 \begin{aligned}
 &\|V(\tau)\|_4\lesssim(-\tau)^{-1/8},\qquad
 \|W(\tau)\|_4\lesssim(1+|\tau|)^{-1/8}\quad(\tau<0),\\
 &\|W(\tau)-V(\tau)\|_2\lesssim_m|\tau|^{-m}
                                  \quad(\tau\le-1,\ m\ge1).
 \end{aligned} \tag{17}
$$
Moreover $\nabla W\in L^2$ and $W\in L^4$ locally bounded in time. Global $L^2$ of either velocity is not required. The bounds are inherited by exhaustion and (15), since the rescaled squared $L^2$ error has factor $N$. The same convergence for $U$ alone holds for continuous length rescalings tending to zero.

Here are details of compactness and the equations. At negative times all positive spatial derivatives of $U$ in $L^2$ and all spatial derivatives in $L^4$ are bounded uniformly on compact time intervals by (12). The pressure from the double Riesz transform of the velocity tensor has all spatial derivatives, including order zero, bounded in $L^2$ by Plancherel. Take zero mean pressure on the torus. The equation now gives uniform $L^2$ bounds for all spatial derivatives of the first time derivative. Iteration with Sobolev embedding gives the higher time bounds too. Local compactness and extraction give the full equation with global $L^2$ pressure on each time slice. This determines the pressure uniquely by its Poisson equation. In particular $V$ satisfies the mild equation on every compact negative interval. For $v$ use unit bandwidth and the preceding $L^4$ and gradient estimates. The nonlinear projected derivative is bounded in $L^2$ with all derivatives because its input is bounded in $L^2$. Time derivatives follow as above.

For clarity about the sharp cutoff, testing by inverse transforms of smooth functions supported away from the unit ball shows $\operatorname{supp}\widehat W\subseteq\{|\xi|\le1\}$. On expanding tori periodize the Schwartz tests. Convergence follows by the uniform $L^4$ norm on each period cell and rapid decay. To pass the nonlinearity, the convolution kernel of $P_1\mathbb P\operatorname{div}$ lies in $L^2$. On the expanding tori the kernels on centered fundamental cubes, extended by zero, converge in $L^2$ to this kernel. Indeed the Fourier sums converge locally uniformly by Riemann sums over the ball with bounded symbol, whose discontinuities have measure zero. The squared $L^2$ norms converge by the same argument and Plancherel. This yields strong convergence, also for kernels at fixed translates, and suffices for local convergence of the output by splitting into a large ball and its complement. Thus the equation for $W$ uses the actual sharp projection.

The path $W$ is real analytic in time into $L^4$. On the closed subspace of unit-band $L^4$ the Laplacian is bounded, by inserting a smooth enclosing multiplier. The projected quadratic term maps $L^4\times L^4$ boundedly to that subspace by $L^2$ contraction on the product followed by Bernstein. The limiting equation integrates in $L^4$ by these bounds, first weakly on compactly supported tests and then in norm. Local smoothness gives strong measurability. This is an ordinary equation with bounded linear and bilinear coefficients. Picard iteration on a small complex time disk gives analyticity, with the same contraction proof as on a real interval.

### Matching from the distant past

For each $V$ there is at most one such $W$ satisfying (17). The difference $w$ of two candidates is in $L^2$ in the past, hence in $H^1$ by bandwidth. In the usual energy estimate one integrates the stretching term by parts. Pairing against the difference removes the projection. For one of the candidates $Z$ the nonlinear cost is at most
$$
 C\|\nabla w\|_2\|Z\|_4\|w\|_4
 \le \tfrac12\|\nabla w\|_2^2+C'\|Z\|_4^8\|w\|_2^2                 \tag{18}
$$
by the $L^2$ to $L^6$ Sobolev interpolation. These tests follow by approximation, since the products are in $L^2$ and $w$ has square integrable derivatives. The coefficient grows the energy by at most a power of $A$ from $-A$ to $-1$. The initial discrepancy decays faster than every such power. Letting $A\to\infty$ proves equality, then uniqueness of the cutoff equation extends it. If $W$ also solves the **full** equation, the same argument applies to $W-V$ on the negative half-line by (17) and the derivative bounds of the limits. The $L^2$ difference propagates to any later fixed negative time by the mild integral of the $L^2$ products. Thus in this case $W=V$ before zero.

Use the classical speed lower bound $\|u(t)\|_\infty\ge c_0(T-t)^{-1/2}$ near $T$. For instance the full heat operator with projected divergence has integrable kernel of $L^1$ norm $O(s^{-1/2})$, by integrating the third derivatives of the heat kernel from $s$ to infinity for the projection part. Periodization keeps this bound. Iteration from bounded data gives a time of order the inverse square of the speed, and a bounded speed on a finite interval prevents blowup, also by the mild equation on $L^4$ with this kernel.

There is a constant $C_0$ bounding the rescaled Galerkin speeds on $[-1,0]$ independently of centers. Fix $\delta\in(0,1)$ so $c_0/(2\sqrt\delta)>C_0$. For each $N$ now choose a center at which the true speed at $T-\delta/N^2$ is at least half its maximum. Then every extracted limit satisfies
$$
                   |V(-\delta,0)|>C_0 .
$$
Hence $W$ cannot solve the full equation. It is also nonzero at every time, since a zero at one time would force it to vanish identically by uniqueness of the band equation in both directions.

### An obstruction even after the proposed singularity

Suppose along a sequence $B_N(a,b)\to0$ for one fixed $a<b$. Use the centers just selected. Smooth Fourier tests supported in $1/2<|\xi|<1$ give zero on $W$ throughout $(a,b)$, by the vanishing integrated squared norm, the extraction argument and time continuity. Since $\nabla W$ belongs to $L^2$, its Fourier transform cannot have mass on the sphere $|\xi|=1$. Thus $W$ is supported in frequencies at most $1/2$ on this interval. Analyticity in time propagates this support to **all** times by testing against every smooth Fourier test away from the smaller ball. Then $W\otimes W$ is supported in frequencies at most one, by convolution of compactly supported distributions, and lies in $L^2$. Consequently $W$ solves the full equation. This is impossible.

This contradiction proves the first lower bound in (5). Choosing a subinterval ending at $b$ proves the second. If any lower bound in (6) failed, extract along a sequence of offending times converging within the indicated compact interval. Local smooth convergence forces $W$ or all its derivatives of the indicated order to vanish at that time. A polynomial in $L^4(\mathbb R^3)$ vanishes identically. This again contradicts nonvanishing, completing Theorem 2.

## 6. The error at the event

At a Type I event the mild formula converges strongly in $L^2$ at $T$ since $\|u\otimes u\|_2\lesssim(T-t)^{-1/4}$. Two useful estimates are
$$
     \|u(T)-u(t)\|_2\lesssim(T-t)^{1/4},\qquad
     \|Q_M u(T)\|_2\lesssim M^{-1/2}\quad(M\ge1).                 \tag{19}
$$
These use the argument of [OpenAI, Paper IV, Theorem 22.1 and (23.5)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-IV-Stability-of-a-self-sustaining-cascade-December-28-2026/paper.pdf), there in a setting with spatial localization. Directly, over the remaining duration $l=T-t$, the contribution of heat evolution of $u(t)$ to the difference is bounded by $C\sqrt l\|\nabla u(t)\|_2$ using Plancherel, and that of the nonlinearity by $C\int_0^l s^{-3/4}\,ds$. For the second estimate the nonlinear term costs at most $C M\int_0^\infty e^{-sM^2/4}s^{-1/4}\,ds$, and the initial term decays rapidly. Summing the shells with Bernstein and using bounded energy at low frequencies gives $\|P_Nu(T)\|_\infty\lesssim N$.

The best approximation in (7) is the orthogonal projection. Suppose that along a sequence $\sqrt N\|(I-P_N)u(T)\|_2\to0$. Take $\epsilon_N\downarrow0$ sufficiently slowly along it and set $r_N=\epsilon_N/N$ so that $r_N^{-1/2}\|(I-P_N)u(T)\|_2\to0$. About **any** centers $z_N$ the rescaled terminal fields $r_N u(T,z_N+r_N y)$ then tend to zero in local $L^2$. Their low part has sup norm $O(\epsilon_N)$, and their high part tends to zero in $L^2$ on the whole rescaled domain.

Center at points of at least half maximum speed at $T-r_N^2$. Extract $V$ as in §5, now at scale $r_N$. It is nonzero at $(-1,0)$. But (19) and local convergence to zero at the terminal time give
$$
           \|V(\tau)\|_2\lesssim(-\tau)^{1/4}\qquad(\tau<0) .
$$
Indeed on each fixed ball the bound holds with that same constant, so it holds globally. Interpolation with (17) gives a uniform $L^3$ bound. By [Tao, Theorem 1.2](https://arxiv.org/abs/1908.04958), the speed is uniformly bounded on $[-1,0)$. Apply the theorem on $[-2,-\epsilon]$ and let $\epsilon$ decrease. The classical hypotheses hold there since the velocity is now in $L^2$, and all positive order velocity derivatives and all pressure derivatives are uniformly in $L^2$ on each such interval by §5.

For completeness a bounded speed prevents this solution from reaching zero in $L^2$. While $E=\|V\|_2^2>0$, let $Q=\|\nabla V\|_2^2/E$, $A=-\Delta$, $F=-\mathbb P(V\cdot\nabla V)$. Then
$$
 E'=-2QE,\qquad
 Q'=\frac{-2\|(A-Q)V\|_2^2+2\langle(A-Q)V,F\rangle}{E}
       \le \frac{\|F\|_2^2}{2E}\le \tfrac12\|V\|_\infty^2 Q.
$$
So $Q$ stays bounded and $E$ stays above a positive constant. This contradicts the limit at zero. Together with (8) this proves (7).

Finally the speed lower bound and $\|\nabla u(t)\|_\infty\lesssim d^{-2}$ give speed at least $c/d$ on a ball of radius $c'd$ for $d=\sqrt{T-t}$ small. Hence $\|u\|_6\gtrsim d^{-1/2}$ and $\|\nabla u\|_2\gtrsim d^{-1/2}$ by Sobolev, using the energy bound to handle the torus mean. For $0<T-t<\delta_0/N^2$ and small enough fixed $\delta_0$ this is at least twice $\|\nabla u_N\|_2\lesssim\sqrt N$. Integrating the square gives the remaining lower bound in (8). This completes Theorem 3.

## 7. A coefficient depending on the resolution

Now take $\mathbb R^3$ and assume an additional return property. For an ancient nonzero mild solution $v_*$ continuous in $L^4$ at negative times, write
$$
 V_\theta(\tau,y)=e^{-\theta}v_*(e^{-2\theta}\tau,e^{-\theta}y),
 \qquad V_{\theta+D}=R\cdot V_\theta,\qquad D>0,\quad R\in SO(3),    \tag{20}
$$
where $(R\cdot w)(y)=Rw(R^{-1}y)$. Assume for one center $z$ that the true rescaling (9) tracks $V_{\log N}$ in $L^4$, with error tending to zero uniformly on each compact negative time interval. Take all real $N\to\infty$ in this assumption. These are consequences of the profile and basin definitions in [OpenAI, Paper V, (1.6)–(1.7)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf) at viscosity one, absorbing the fixed phase and pose into $v_*$. Indeed use $\ell=\sqrt{-2\tau}/N$ in those definitions. The model has bounded rescaled $L^4$ norm by return and continuity, so (3) follows from tracking at one fixed negative time with $N$ varying. We use the assumption itself and have not verified existence or stability of the returning examples in that series.

**Theorem 4.** For each $\theta$ there is a unique entire solution $W_\theta$ of the unit-band equation with the regularity and matching (17) for $V_\theta$. It satisfies $W_{\theta+D}=R\cdot W_\theta$. With $v$ from (9), on every compact interval of grid time including through and after zero,
$$
       \|v-W_{\log N}\|_4+\|\nabla(v-W_{\log N})\|_2=o(1).           \tag{21}
$$
In particular,
$$
 B_N(a,b)=\mathcal B_{a,b}(\log N)+o(1),\qquad
 \mathcal B_{a,b}(\theta)=\int_a^b\|Q_1 W_\theta(\tau)\|_2^2\,d\tau   \tag{22}
$$
for fixed $a<b$, with a continuous strictly positive $D$-periodic coefficient. Both errors in (7), after multiplication by $\sqrt N$, have continuous strictly positive periodic coefficients in the same sense. This allows constant coefficients and makes no assertion about a minimal period.

### Proof

Write $\log N=lD+\theta$ and undo $R^l$ in (9), which commutes with the centered spherical cutoff. Along any sequence of phases tending to $\theta_*$ on a bounded interval, the rotated true field converges to $V_{\theta_*}$ in $L^4$ on compact negative intervals. Applying §5 gives a matching $W_{\theta_*}$ and uniqueness. Each phase is accessible using real cutoffs $N=\exp(lD+\theta_*)$. Equivariance follows from uniqueness. All the matching and bounded-time estimates so obtained have uniform constants on $0\le\theta_*\le D$ since they were inherited from the original flow and its approximations.

We give details for global norms, which do not follow from local compactness. In these rotated frames the true gradients converge in $L^2$ on compact negative intervals. Indeed start a mild formula at $-A$ far in the past. The initial gradient contribution from either field is at most $C A^{-1/4}$ by (12) and the limit bounds. For fixed $A$ the nonlinear tensors converge in $L^2$ with one derivative up to the chosen negative end time, by $L^4$ convergence and interpolation using uniform second derivatives in $L^4$. This makes the heat cost $C s^{-1/2}$ integrable at small lags $s$. Let $A\to\infty$.

At $-A$, $A\ge1$, (15) gives $O_m(A^{-m})$ for the difference between the scaled cutoff and true solutions in $L^2$. It gives the same in $L^4$ and for the gradient in $L^2$, using Bernstein on the retained difference and (12), (14) above the cutoff. The matching limits inherit all three estimates. Thus at $-A$ the upper limits of the $L^4$ and gradient $L^2$ differences between the cutoff field and $W_{\theta_*}$ are bounded by $C_m A^{-m}$.

Propagate these differences to the compact time interval of interest at only polynomial cost in $A$. On $[-A,-1]$ use subintervals of length a fixed small fraction of the absolute starting time, clipping the last one. The mild difference in $L^4$ grows by at most a factor two on each by (11) and the bound $C|\tau|^{-1/8}$. There are $O(1+\log A)$ intervals. On a fixed later interval use bounded $L^4$ norms with a fixed small subdivision. For gradient $L^2$ differences use the propagated $L^4$ differences in Duhamel, with the gradient of the unit-band projected divergence costing at most one on $L^2$, at most another polynomial loss. Taking $m$ arbitrarily large proves global convergence to $W_{\theta_*}$ in these norms. The same argument applied to matching limits at nearby phases gives their continuity, since the $V_\theta$ converge in $L^4$ on fixed negative intervals and the preceding bounds are uniform. This proves (21) by the subsequence criterion. The octave projection away from zero is bounded by twice the gradient in $L^2$. Orthogonal invariance and (5) now prove (22).

At zero set $D_\theta=(W_\theta-V_\theta)(0)$, understood as the $L^2$ limit of the difference from below. By (17) the difference is in $L^2$ far back. Use Duhamel up to zero, where the nonlinear terms cost at most $C|\tau|^{-3/4}$ near zero in the $L^2$ integrand and strong continuity gives the limit. In the rotated frames the scaled error $v(0)-U(0)$ converges in $L^2$ to $D_{\theta_*}$. Indeed from $-A$ the heat term has norm at most $C_m A^{-m}$ for either error. On $[-A,0)$ the nonlinear terms converge by the established $L^4$ convergence and the same integrable bound. Then let $A\to\infty$. Continuity in phase follows identically. Consequently the two normalized errors in (7) have coefficients
$$
               \|D_\theta\|_2,\qquad \|(I-P_1)D_\theta\|_2.
$$
The second formula uses only that $v(0)$ has unit bandwidth. Positivity follows from (7) at each phase. This proves Theorem 4.

## 8. A finite time step

We give one sufficient algorithm in the periodic box. Use exact arithmetic for the coefficients, which removes roundoff from this theorem. It is enough to advance a sufficiently high, **fixed** Taylor order $p$ with maximum physical step $k/N^2$. In particular $k$ can tend to zero arbitrarily slowly. There is no need to know the event time when placing the steps.

Here and in this section put $a_\tau=1+\max(0,-\tau)$. At each left endpoint $\sigma$ use $w_0$ equal to the previous numerical endpoint value, starting with the exact projected data. In the scaled variables compute
$$
 \begin{aligned}
 (i+1)w_{i+1}&=\Delta w_i-P_1\mathbb P\operatorname{div}
                               \sum_{j+l=i}w_j\otimes w_l,\qquad 0\le i<p,\\
 w(\sigma+s)&=\sum_{i=0}^p s^i w_i,\qquad 0\le s\le k
 \end{aligned}                                                    \tag{23}
$$
up to the next endpoint. Use exact convolutions. Scaling back gives an ordinary Fourier Taylor scheme, with no dependence on the spatial center or on $T$ in its physical form.

**Theorem 5.** Under (3), for all sufficiently large fixed $p$ depending on the flow and each fixed $b\ge0$, there are $k_0>0,C_p$ such that for $0<k\le k_0$ and large $N$, the solution $v$ of the scaled Galerkin equation and (23) satisfy
$$
 \|w(\tau)-v(\tau)\|_2^2+
 \int_{\tau_0}^{\tau}\|\nabla(w-v)\|_2^2\,ds
       \le C_p k^{2p} a_\tau^{-2p+1/2},\qquad \tau_0\le\tau\le b .   \tag{24}
$$
The constants can depend on $b$. Consequently (5)–(8) remain true for the interpolated scheme as $k\to0$. For any one fixed window the comparison of orders also holds for sufficiently small fixed $k$. There is no assertion here for an arbitrary fixed order such as four.

### Time derivatives and the residual

Uniformly for $i,j\ge0$,
$$
 \|\nabla^j\partial_\tau^i v\|_4\lesssim_{i,j} a_\tau^{-i-j/2-1/8},
 \qquad
 \|\nabla^j\partial_\tau^i v\|_2\lesssim_{i,j} a_\tau^{-i-j/2+1/4}
                         \quad(2i+j\ge1\text{ for the second bound}).      \tag{25}
$$
For $i=0$ these are (12) rescaled, and bandwidth with (16) for nonnegative times. To pass from $i$ to $i+1$ use the equation. For $L^2$ use two spatial derivatives on the linear term and one derivative on the tensor, with $L^4$ factors. To get the $L^4$ bound for the new derivative use
$\|F\|_4\lesssim\|F\|_2^{1/4}\|\nabla F\|_2^{3/4}$.
This estimate holds for mean-zero fields with constant independent of torus size by scaling. Time derivatives of positive order have zero mean. This proves (25).

Let $e=w-v$ and work up to the first $\|e\|_2=1$. The difference has mean zero. Write $a=a_\sigma$ and
$$
                  X_\sigma=\|\nabla e(\sigma)\|_2+a^{-1/8}\|e(\sigma)\|_4 .
$$
All steps below have $k\le1$, so $a$ and $a_{\sigma+s}$ are comparable. Let $v_i=\partial_\tau^i v(\sigma)/i!$. Then
$$
                    \|w_i-v_i\|_2\le C_p X_\sigma
                           \quad(1\le i\le p).                        \tag{26}
$$
Indeed $\|\Delta e(\sigma)\|_2\le\|\nabla e(\sigma)\|_2$ by bandwidth. Terms linear in $e(\sigma)$ in the product cost $C_p a^{-1/8}\|e(\sigma)\|_4$ by (25), and its square costs at most
$$
       \|e(\sigma)\|_4^2\le C\|e(\sigma)\|_2^{1/2}
                        \|\nabla e(\sigma)\|_2^{3/2}
                        \le C\|\nabla e(\sigma)\|_2
$$
by the bootstrap and unit bandwidth. All positive-index differences already estimated in the recursion cost $C_pX_\sigma$ also in $L^4$ and gradient $L^2$, and $X_\sigma$ is bounded. This gives (26) by induction, using the $L^2$ multiplier bound for projected divergence on the unit ball.

In
$$
   w_\tau-\Delta w+P_1\mathbb P\operatorname{div}(w\otimes w)
                        =P_1\mathbb P\operatorname{div} J
$$
take $J$ to be the powers $s^i$ with $i\ge p$ of $w\otimes w-\nabla w$, where $(\nabla w)_{ij}=\partial_j w_i$. The lower powers cancel by (23). For coefficients formed with the $v_i$ the $L^2$ bound is $C_p a^{-p-1/4}$ by (25). The cost of changing coefficients to the $w_i$ is at most $C_p X_\sigma$ by the preceding product estimates. Thus
$$
                    \|J\|_2\le C_p k^p(a^{-p-1/4}+X_\sigma).
$$
Taylor's remainder and (25)–(26) give
$$
 \|e(\sigma+s)-e(\sigma)\|_2
       \le C_p k X_\sigma+C_p k^{p+1}a^{-p-3/4}.
$$
Unit bandwidth controls both norms in $X_\sigma$ by $L^2$. For $C_p k$ sufficiently small absorb this loss to obtain, with $t'=\sigma+s$,
$$
 \|J(t')\|_2\le C_p k^p
 \left(a_{t'}^{-p-1/4}+\|\nabla e(t')\|_2+a_{t'}^{-1/8}\|e(t')\|_4\right).       \tag{27}
$$
The gradient dependence here avoids amplifying a small time defect exponentially in the number of grid times.

### Integrating the error

Apply (18) with $Z=v$, and pair (27) with $\nabla e$. By reducing $k_0$ depending on $p$ so the factor $C_p k^p$ on the last two terms is at most $1/8$, Sobolev interpolation and Young's inequality give
$$
 \frac{d}{d\tau}\|e\|_2^2+c\|\nabla e\|_2^2
   \le C_* a_\tau^{-1}\|e\|_2^2+C_p k^{2p} a_\tau^{-2p-1/2}.        \tag{28}
$$
Here $c>0$. On negative times $C_*$ is bounded by an absolute constant times $1+\sup_N A_N^8$, independently of $p$. For instance the mixed term is at most $C(1+A_N)a_\tau^{-1/8}\|\nabla e\|_2^{7/4}\|e\|_2^{1/4}$ before absorption. On $[0,b]$ a different constant depending on $b$ suffices. Choose $2p>C_*+1/2$ with the negative-time constant. Integrating up to $\tau\le0$ from zero initial discrepancy costs at most
$$
  C_p k^{2p} a_\tau^{-C_*}
                  \int_{a_\tau}^\infty x^{C_*-2p-1/2}\,dx .
$$
This controls the squared error and integrated dissipation, giving (24). A bounded further interval costs a fixed additional factor. The estimate closes the bootstrap for small enough $k_0$, uniformly in $N$.

Unit bandwidth transfers (24) to every scaled norm in (6). It also bounds the $L^2$ difference of the octave signals over the entire record in grid time by $O(k^p)$ since $2p-1/2>1$. On scaling back, the error in (8)'s two squared norms between the discrete and continuous Galerkin paths is $O(k^{2p}/N)$. This proves the claims. For a fixed finite window in (5) one may even use the sum of squared octave norms at left endpoints with actual grid-time step weights, clipping to the window. The integral for $v$ differs from that sum for $v$ by $O(k)$ using the bounded derivative of the shell on the window. The sum for $w$ differs from that for $v$ by $O(k^p)$ by (24).

## 9. A finite check with actual transfer into the octave

As a normalization check take $N=2$, $T=1$ on the periodic cube, with
$$
               f=\gamma(\sin y,\sin z,\sin x),\qquad \gamma>0 .
$$
The initial octave is empty. The initial nonlinearity generates the solenoidal field
$$
-\gamma^2(\cos y\sin z,\cos z\sin x,\cos x\sin y)
$$
at radius $\sqrt2$, entirely inside that octave. The test can use upper enclosures of the exact Galerkin trajectory. Write $V_0=(2\pi)^3$, $E_0=\sqrt{3V_0/2}\,\gamma\le19.4\gamma$. There are 32 retained nonzero frequencies. Mean zero, energy decay and Fourier counting give
$$
 \|u_2(t)\|_4\le (32/V_0)^{1/4}E_0 e^{-t}\le(3/5)E_0 e^{-t}.
$$
The shell has squared frequencies at least two. Its $L^2$ norm is at most $2t e^{-2t}(3E_0/5)^2$ by its mild equation. With $m=1$ this gives
$$
 A_2\le12\gamma,\qquad h\le71\gamma^2=H_*,\qquad
 G_1\le 3H_*(24\gamma+3H_*/4)
$$
since $a_{\tau_0}=5$ and $(3/5)5^{1/8}<3/4$. At $r=17/100$, $e_0=0$, $C_1=4/3$, these bounds give a left side in (10) below $0.166$ at $\gamma=0.017$. At $\gamma=0.018$ this particular enclosure exceeds $0.177$ and no longer certifies. The boundary of this check is not a physical threshold.

The accompanying Python script verifies the enclosures and, independently of the energy estimate, computes rational Taylor coefficients through order seven by both tensor divergence and velocity crossed with curl. It checks time and length normalizations, retained energy cancellation, the nonzero first transfer and projection of the low-low product. The checks exercise a smooth example with exact convolution. They do not simulate a singularity.

## 10. Closest results and scope

Certification from an approximate solution has a long history. [Chernyshenko, Constantin, Robinson and Titi, Corollary 5 and Theorem 8](https://arxiv.org/abs/math/0607181) give a residual test and prove eventual passage on smooth records. [Dashti and Robinson, §6](https://arxiv.org/abs/math/0701341) treat lower regularity. [Silva, Theorem 2.3](https://arxiv.org/abs/2609.16157) uses finite reference paths in a computer-assisted scheme, and [Gillson, Theorems 3.1 and 5.1](https://doi.org/10.5281/zenodo.24961540) discusses residual control for the periodic problem. [Li, Theorem 4.21](https://arxiv.org/abs/2604.23159) assumes a numerical breakdown scenario with an energy residual. The exact Galerkin energy balance here remains valid even in the singular regime of the comparison. Equation (10) is designed to use that approximation's own upper octave on the time scale of the proposed event. The proposed advance concerns the localization in (4) and the two-sided characterization with (5).

[Bradshaw and Grujić](https://arxiv.org/abs/1501.01043) study frequency windows in the true weak solution. [Kiriukhin, Theorem 10.2](https://arxiv.org/abs/2603.23293) studies a stretching criterion in a cubic Galerkin system. The terminal projection obstruction in (7) is related to existing concentration criteria. In particular [Choe, Wolf and Yang, Theorem 1](https://arxiv.org/abs/1611.04725) give a one-time local criterion under a uniform weak-$L^3$ bound in the whole space. The shell estimate in (19) holds also before $T$ and implies such a bound. Split at frequency $M$ with sup norm below $C M$ on the low part and $L^2$ norm below $C M^{-1/2}$ on the high part, then apply Chebyshev at level $2CM$. Thus a small rescaled terminal field as in §6 would already run against that criterion in its setting. Our proof treats both domains. We use the projection obstruction as a benchmark for the **evolving** Galerkin approximation.

The distinctive prediction is that the approximate field has a nonvanishing upper-octave signal on every fixed interval in grid time, with a canonical coefficient in the returning case. A single noisy octave does not certify a singularity. Neither do the results decide what statistical sampling of a turbulent experiment would reveal. The estimates address unforced, incompressible flows with fixed viscosity, initial data and observation time. The sharp projection and exact convolution matter to the support argument. The Taylor order in Theorem 5 can be large and depends on a growth bound. We have no comparable assertion for arbitrary discrete solvers, unspecified numerical error, a Type II event or a fixed positive interval of physical time after collapse.

## 11. Irregular observation times

The lower bound in (5) survives even if the observer discards most of the time record, deliberately targeting moments when the shell is quiet. The following extension gives a power law in the amount retained. It uses real derivatives of the computed solution only.

**Theorem 6.** At a Type I event, fix a compact interval $I$ of positive length in grid time, possibly strictly after zero. For some integer $n\ge2$ and constants $c>0$ and $J\ge1$, uniformly for all sufficiently large $N$,

1. For every measurable $E\subset I$,
$$
                 \int_E h(\tau)^2\,d\tau\ \ge\ c |E|^{2n-1}.
                 \tag{29}
$$
2. Among any $J(n-1)+1$ times in $I$ with pairwise distances at least $\delta>0$, at least one has
$$
                   h(\tau)\ge c\delta^{n-1}.                         \tag{30}
$$

Here $h=\sqrt N\|Q_Nu_N\|_2$. The sets or times may depend on the entire computed path. Neither the number of observations nor the power is asserted to be optimal. In the smooth case the maximum on $I$ tends to zero faster than every power of $N$ by the smooth comparison in §4.

**Proof.** Take $M\ge1$ bounding both $h$ and $\|v\|_4$ on $I$ using §4. By (5) we have $\max_I h\ge\gamma_0>0$. The remainder of the proof applies to any exact scaled Galerkin record on an interval with these three bounds. In particular one can take an interval containing the observation window and the earlier test window of (4). In that case the starting peak need only be known on the earlier window. Failure of smoothness with the hypotheses on $A_N,N$ in (4) supplies such a peak of size at least $\sqrt{\eta/R}$.

For an absolute constant $C_\Delta$ the Laplacian has norm at most $C_\Delta$ on unit-band $L^4$, by a smooth enclosing multiplier and its periodized kernel. Put $L=1+C_\Delta+M$ and $v_j=\partial_\tau^j v/j!$. At every time in the interval,
$$
       \|v_j\|_4,\ \|Q_1v_j\|_2\le M L^j .
$$
Indeed apply the recursion of (23) at that time. The first linear term costs at most $C_\Delta M L^j$ before division by $j+1$, and the projected divergence on products has $L^2$ to $L^4$ norm at most $3/5$ by §2. In the shell $L^2$ norm both linear and product operators have norm at most one from the corresponding $L^2$ spaces. The sum of the $j+1$ product costs divided by $j+1$ is at most $M^2 L^j$ in either estimate. This gives the induction.

Use a fixed real unit vector in the shell Hilbert space to take a scalar component $g$ of $Q_1v$, choosing the vector along its value at a maximum. Thus $\max_I |g|\ge\gamma_0$, $|g|\le h$, and $|g^{(j)}|/j!\le M L^j$. Divide $I$ into $J=\max(1,\lceil 4L |I|\rceil)$ equal cells of length $d$. If there is a value $|g(x)|\ge\gamma$ in a cell, choose the least $m\ge2$ with $M2^{-m}\le\gamma/2$. For $m$ nodes $t_i$ in that cell or one neighboring cell, all separated by at least $\delta$, real polynomial interpolation with remainder gives
$$
 \gamma\le \frac{(4d/\delta)^{m-1}}{(m-1)!}\max_i |g(t_i)|+M(2Ld)^m .
 \tag{31}
$$
Each numerator distance in the interpolation weights is at most $2d$. For the $i$th node in increasing order, counting from one, the denominator product is at least $\delta^{m-1}(i-1)!(m-i)!$. Sum the reciprocal bounds by the binomial theorem. The same bound on the numerator distances bounds the remainder. If $x$ is one of the nodes no remainder estimate is needed.

Take equally spaced nodes including the endpoints in a neighboring cell. The prefactor of the maximum is at most $(4e)^{m-1}$ by the elementary factorial bound. Thus a peak of size $\gamma$ forces one of size at least $\gamma/(2(4e)^{m-1})$ there. Starting with $\gamma_0$, iterate this rule $J$ times, choosing $m$ anew each time. The resulting positive lower bound $\gamma_*$ works on **every** cell by walking outwards from the first peak. Take $n$ to be the order $m$ for $\gamma_*$. A cell containing $n$ of the times in (30) exists by counting. Equation (31) on it proves (30), with constant $\gamma_* (n-1)!/(2(4d)^{n-1})$.

For $\delta>0$, the subset where $h$ is strictly below that last constant times $\delta^{n-1}$ is covered by at most $J(n-1)$ intervals of radius $\delta$. Otherwise one could successively select the forbidden separated times. For $|E|>0$ choose $\delta=|E|/(4J(n-1))$. At least half of $E$ lies outside this cover. Integrating there proves (29), decreasing $c$ as needed. This proves Theorem 6.

For the Taylor approximation of §8, the shell amplitude differs pointwise by at most $C_p k^p$ on $I$ by (24). Thus (30) still holds with that amount subtracted from the right. The square root of (29) incurs a subtraction of at most $C_p k^p |E|^{1/2}$. These observations concern adaptive sampling of a simulated record with a specified bandwidth. They need not be useful for sparse laboratory data. In particular the recurrence for $\gamma_*$ can produce extremely small numbers.

### Why a measurement can miss a real transfer

For the finite-record implication in the proof, an example shows why an arbitrary single sample, or an estimate just proportional to $|E|$, cannot suffice. Use cutoff two in the original periodic box. There is an invariant family of the exact Galerkin equation given by
$$
 u_2(t,x,y,z)=\big(A(t)\sin y,\ 0,\ B(t)\sin x+C(t)\cos x\sin y\big).
$$
The only transport is by the first component on the third. It has zero divergence. The term $\sin x\cos(2y)$ is removed at frequency $\sqrt5$ and one gets
$$
 A'=-A,\qquad B'=-B+AC/2,\qquad C'=-2C-AB .
$$
Choose $A(0)=B(0)=1,\ C(0)=0$. With $b(t)=e^t B(t)$ this gives
$$
 C(t)=-e^{-2t}\int_0^t b(s)\,ds,\qquad
 b'(t)=-\tfrac12 e^{-2t}\int_0^t b(s)\,ds .
$$
Thus $7/8\le b\le 1$ for $t\ge0$. Indeed while $b$ stays positive it is decreasing and its total drop is at most $\frac12\int_0^\infty t e^{-2t}\,dt=1/8$, which excludes a first zero. The shell squared norm is $(2\pi)^3 C(t)^2/4$, comparable to $t^2$ on $[0,1]$. Its integral on a set of length $s$ in this interval is at least a constant times $s^3$, with that order realized on $[0,s]$. This uses the fact that $t^2$ is increasing. One may shift the initial observation slightly into the interior of a record by solving the finite system a little backwards and taking that value as data. The example concerns the general implication from a finite peak, with no claim about the optimal exponent for a singular limit.
