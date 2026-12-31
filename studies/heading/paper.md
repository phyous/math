## Abstract

Following a particle's exact position and heading preserves all information under deterministic geodesic flow. Following only its position can lose that information sharply. We analyze the intermediate experiment of an exact position and a heading corrupted by an arbitrary independent angular error. We first assume the nonconstant spectrum starts at or above $1/4$. On specified regions of prime-level surfaces a separate local estimate gives the limiting results using only the proved $3/16$ bound. Under this assumption the transition in total variation is determined up to logarithmic slack by the probability of the realized error's angular cell at scale $e^{-t}$. We give matching entropy bounds for relative entropy and $L^q$, $1<q\le2$. The total variation and squared-error tests can settle at different times. We show this with an error law built for the purpose, with independent base-four digits 0 and 3 of probabilities $1/4$ and $3/4$. It gives a Gaussian total variation cutoff at $2.46525\log V$ but a squared-error transition at $2.94954\log V$, where $V$ is surface area. These two numbers belong to that law and are not typical of measurement noise. The spectral estimate for position averages is due to Golubev and Kamber. With Pareto-distributed turns the observer need not know the time of the last turn. The same argument gives a dimension-dependent family of profiles without cutoff and a separate edge for increasing sensor precision.

## The observation

Let $X=\Gamma\backslash\mathbb H^2$ be an oriented complete hyperbolic surface of curvature $-1$, finite area $V\ge e$, with Laplacian on the orthogonal complement of constants bounded below by $1/4$. Write $T=\log V$. On its unit tangent bundle use the unnormalized measure $m$ given by area times uniform probability on each direction circle, and Liouville probability $\lambda=m/V$. The geodesic flow $g_t$ and fiber rotations $k_\theta$ both preserve $m$. Let $\pi$ forget the direction.

Start with density $f$ in area, supported in a ball of fixed radius $b$ about $x_0$, with $\|f\|_2\le B$. Choose a uniform initial heading independently given location. At time $t$ report
$$
 Y=k_\Theta g_t Z_0,\qquad \Theta\sim\nu ,
$$
where the error, in radians, is independent of the flight. Only the reported phase point is available. The error law may have atoms or be singular and may depend on the surface. The comparison distribution under equilibrium is still $\lambda$. Write $h$ for the density of $Y$ **relative to** $\lambda$, and $D(t)=\frac12\|h-1\|_{L^1(\lambda)}$ for total variation.

An exact heading makes the experiment invertible, leaving total variation unchanged. Uniform angular error makes the reported heading completely uninformative, giving exactly the position distance. Bordenave and Mathien [2, §1] explicitly distinguish the two experiments for a single geodesic. Golubev and Kamber [1] give the spectral estimate for position averages. The earlier Pareto flight study [3] analyzes positions alone, with random turns. None of those position distances determines the joint law of the position and a partial heading.

## A cell probability governs the error

Set $k=\lfloor t/\log 2\rfloor$. Divide the angle circle into $2^k$ equal half-open cells, starting at zero. Write $p_i$ for their masses, $J$ for the cell containing $\Theta$ and
$$
 I_t=-\log p_J .
$$
Empty cells have zero sampling probability. All logarithms are natural. For $1<q\le2$ set $E_q=(1-q)^{-1}\log\sum_i p_i^q$, the Rényi entropy of the cell probabilities.

**Theorem 1.** Constants depend only on $B,b$ and, for the moment bounds, on $q$. For $t,w\ge0$,
$$
 \Pr(I_t\le T-w)-C e^{-w}
 \ \le D(t)\le\
 \Pr(I_t\le T+w)+C(1+t)e^{-w/2}.                         \tag{1}
$$
Moreover
$$
 \begin{aligned}
 c_q e^{(q-1)(T-E_q)}
 &\le \|h\|_{L^q(\lambda)}^q,\\
 \|h-1\|_{L^q(\lambda)}^q
 &\le C_q(1+t)^{2(q-1)}e^{(q-1)(T-E_q)},\\
 \int h\log h\,d\lambda
 &=\mathbb E[(T-I_t)_+]+O(\log(2+t+T)).
 \end{aligned}\tag{2}
$$
Thus different tests can give different mixing times for the same observation. In (2) the lower bound concerns the uncentered density. When it diverges, the triangle inequality gives divergence of the centered norm as well.

### Backward tracing

For two equal geodesic segments of length $s$ with common origin and angle difference $\delta$, their endpoints in the covering plane are at distance
$$
 d(s,\delta)=2\operatorname{arsinh}(\sinh s\,|\sin(\delta/2)|).
                                                               \tag{3}
$$
This follows from the hyperbolic cosine law. Given the report, undo the angle at the center of cell $i$ and travel backwards for $k\log 2$. If $J=i$, the endpoint lies within distance $3$ of the actual start of the flight. Indeed the length discrepancy is at most $\log 2$, and (3) at $s=k\log 2$ and $|\delta|\le\pi 2^{-k}$ contributes at most $2\operatorname{arsinh}(\pi/4)$. Projection cannot increase distance.

Consequently the conditional report density $h_i$ given cell $i$ is supported on a set $A_i$ of $\lambda$-measure at most $C_b/V$, by invariance and the area $2\pi(\cosh(b+3)-1)$ of a ball in the plane. There are at most $e^{T-w}$ cells with $I_t\le T-w$. Their union of possible reports proves the lower bound in (1). Jensen gives $\int h_i^q\,d\lambda\ge(V/C_b)^{q-1}$. Since $h=\sum_i p_i h_i$ and all terms are nonnegative, taking the $q$th power proves the first part of (2).

### Angular averaging on the frame bundle

For a function $F$ on $X$ with zero area integral define
$$
 A_\theta F(y)=F(\pi g_{-t}k_{-\theta}y).
$$
In $L^2(m)$ its exact pair correlation satisfies
$$
 \langle A_\theta F,A_\phi F\rangle
 =\langle F,M_{d(t,\theta-\phi)}F\rangle_{L^2(X)},               \tag{4}
$$
where $M_r$ averages over endpoints of geodesics of length $r$ started in uniform directions. Indeed, change variables to the frame at the first reconstructed point. At fixed base point the initial frame is uniform. The second reconstructed point in the lift is at distance (3) from the first and rotates equivariantly with that frame. This also proves (4) in the presence of multiple projected geodesics.

By [1, Proposition 1.4], the norm of $M_r$ on mean-zero functions is at most $(1+r)e^{-r/2}$. If the cells of $\theta,\phi$ have cyclic index distance $j$, (3) gives
$$
 (1+d)e^{-d/2}\le C(1+t)/(1+j).
$$
For $j\ge2$ use the circular angular separation at least $2\pi(j-1)2^{-k}$, the chord bound for the sine and $\exp(\operatorname{arsinh} x)\ge x$. For $j\le1$ use $d\le2t$. Summing these majorants across any row costs at most $C(1+t)^2$.

Let $\nu_i$ be $\nu$ conditioned on a nonempty cell. For $F=f-1/V$, $h_i-1=V\int A_\theta F\,d\nu_i(\theta)$. For complex coefficients $a_i$, (4) and $2|a_i a_j|\le |a_i|^2+|a_j|^2$ yield
$$
 \left\|\sum_i a_i(h_i-1)\right\|_{L^2(\lambda)}^2
 \le C V (1+t)^2\|F\|_{L^2(X)}^2\sum_i|a_i|^2 .            \tag{5}
$$
There is also the $L^1(\lambda)$ bound $2\sum |a_i|$. Riesz–Thorin interpolation, using the same conditional densities for both maps, gives the second inequality of (2) at $a_i=p_i$ since $\|F\|_2\le B$. For (1), use the $L^1$ bound directly on cells with $I_t\le T+w$. In the rest $\sum p_i^2\le e^{-T-w}$, so (5) and Cauchy–Schwarz prove the upper bound.

For relative entropy, retain the cells with $p_i\ge1/V$ and group the others in a single class. Each retained cell has conditional relative entropy at least $T-\log C_b$ by its support. For each mixture term the full density is at least its weight times its conditional density. Integrating the logarithm of that bound proves the lower estimate up to $O_b(1)$, using $x\log x\ge-1/e$ on the residual class.

For the upper estimate, group by $\ell=\min(\lfloor I_t\rfloor,\lceil T\rceil)$. In a group of total mass $v_\ell>0$ the normalized weights have sum of squares at most $e^{-\ell}/v_\ell$. Formula (5) and Jensen for the logarithm bound the conditional relative entropy by
$$
 \log(1+C V(1+t)^2e^{-\ell}/v_\ell)
 \le (T-\ell)_+ + O_B(\log(2+t))-\log v_\ell .
$$
Convexity gives the weighted upper bound. The entropy of the group weights is at most $\log(1+\lceil T\rceil)$ and rounding costs at most one. This completes the proof.

## A separation between two mixing tests

Take an error $\Theta/(2\pi)$ with independent base-four digits $0,3$ of probabilities $p,1-p$, where $0<p<1$ and $p\ne1/2$. The first $k$ binary digits determine and are determined by the first $n=\lceil k/2\rceil$ base-four digits almost surely. Each base-four digit has two equal binary digits. Let
$$
 H=-p\log p-(1-p)\log(1-p),\quad
 \sigma^2=p(1-p)\log^2((1-p)/p),
$$
$$
 d_q=\frac{\log(p^q+(1-p)^q)}{(1-q)\log4},\quad d_1=H/\log4 .
$$
Then $I_t$ is the sum of $n$ independent surprises $-\log p$ or $-\log(1-p)$ and $E_q=n d_q\log4$. As $T\to\infty$, (1) with $w=8\log(2+t)$ and the central limit theorem give
$$
 D\!\left(T/d_1+x\,\frac{\sigma\log4}{H^{3/2}}\sqrt T\right)
 \ \longrightarrow\ \Phi(-x),                                      \tag{6}
$$
where $\Phi$ is the standard normal distribution function. This gives a genuine cutoff. For any sequence with $t/T$ tending to a constant strictly on either side of $1/d_1$, the law of large numbers in (1) gives the corresponding limit one or zero. The same holds at ratios zero and infinity by the radius-$(t+b)$ support bound and by $I_t/t\to d_1>0$, respectively. At $t=cT$ with $c>0$ the relative entropy divided by $T$ tends to $(1-c d_1)_+$ by the law of large numbers. For each fixed $1<q\le2$, (2) gives $\|h-1\|_q\to0$ if $c>1/d_q$ and $\|h-1\|_q\to\infty$ if $c<1/d_q$.

For $p=1/4$ the thresholds for total variation and $L^2$ are respectively $2.465246\,T$ and $2.949540\,T$. At time $2.7\,T$ even the best yes-or-no test has vanishing probability advantage while the mean squared density error diverges. A small fraction of very predictable errors can still produce large density spikes. This example uses an idealized noise law to separate the tests. The finite bounds apply to ordinary angular jitter as well. For example, if the error is uniform on an arc of width $2\pi 2^{-m}$ starting at zero, then $I_t=(k-m)_+\log 2$. Each extra bit of angular precision delays the predicted transition by $\log 2$ to leading order when $m$ is proportional to $T$.

## Random turns and an unknown last-turn time

We now start at a single point $x_0$ with injectivity radius at least a fixed positive number. Every heading, including the first, is sampled independently and uniformly. Run lengths $L_i$ are independent of all headings and of each other, with
$$
 \Pr(L_i>u)=u^{-\alpha}\quad (u\ge1),\qquad 0<\alpha<1.
$$
Travel is at unit speed along geodesics. Write $S_n=\sum_{i=1}^n L_i$, $N=\max\{n:S_n\le t\}$, $a=t-S_N$, and let $R$ be the covering-plane distance from the start to the position at $S_N$. Use $S_0=0$. The observation is still exact location and heading with independent angular error. It contains neither $N$ nor $a$. Denote its total variation distance to $\lambda$ by $D_*(t)$. For example a path with no turns contributes singular mass, so no absolute continuity is assumed here.

**Theorem 2.** Assume $I_s/s\to d$ in probability as $s\to\infty$ for a fixed error law, $0\le d\le1$. Let $U$ have the $\operatorname{Beta}(\alpha,1-\alpha)$ law. For every fixed $c>0$,
$$
 \lim_{V\to\infty}D_*(cT)=
 \begin{cases}
  \Pr\{d+(1-d)U<1/c\},& d<1,\\
  1_{\{c\le1\}},& d=1.
 \end{cases}                                                \tag{7}
$$
The hypothesis holds for exact-dimensional measures. By definition, $\log\nu(B(\theta,r))/\log r\to d$ at almost every sampled angle as $r\downarrow0$. Indeed the ball of radius one cell width around a sample contains its cell and meets only a bounded number of adjacent cells. The ratio of its mass to the sampled cell mass has bounded expectation by summing over the cells. Thus the logarithms differ by $O_{\Pr}(1)$.

For $d<1$ there is no cutoff. At positive multiples of $T$ the distance takes a continuum of intermediate values. Exact measurement, $d=0$, leaves distance $1/2$ at $t=2T$ when $\alpha=1/2$, even though positions alone are then asymptotically uniform. At $d=1$ there is cutoff at $T$. Here cutoff means that some sequence of times $t_*$ gives distance tending uniformly to one before $(1-\epsilon)t_*$ and to zero after $(1+\epsilon)t_*$ for every fixed $0<\epsilon<1$, following [2, Definition 1.1].

### A bound with an unobserved age

For $M>1$ and $t>4M$ we prove
$$
 \begin{aligned}
 D_*(t)&\ge\Pr(R+I_a\le T-w)-C(1+t)e^{-w},\\
 D_*(t)&\le\Pr(R+I_a\le T+w+4M)+4M^{-\alpha}
                          +C_M(1+t)^2 e^{-w/2}.
 \end{aligned}\tag{8}
$$
The constants are independent of the angular error law. For the lower bound try every possible integer $k=\lfloor a/\log 2\rfloor$ and cell $i$ in that partition. Trace backwards as before for $k\log 2$ after correcting by the center angle of the cell. Accept if the reconstructed point is within
$$
 T-w+\log p_i+3
$$
of $x_0$, ignoring empty cells and negative radii. Whenever $R+I_a\le T-w$ one of these trials succeeds. The volume of its acceptance set under $\lambda$ is at most $C e^{-w}p_i$ by the hyperbolic ball formula. Summing over cells costs one and summing over possible ages costs $O(1+t)$. This test depends on the report alone.

For the upper bound omit the event that one of the first four lengths exceeds $M$, at cost at most $4M^{-\alpha}$. Condition on all lengths. For fixed lengths in $[1,M]$ the first four steps produce a uniformly $L^2$ density $f_4$ in area. Here is the argument from the position analysis [3], included because a point source is singular. In two steps of lengths $b_1,b_2$ the hyperbolic cosine law gives an arcsine density in $z=\cosh r$ over $[\cosh(b_1-b_2),\cosh(b_1+b_2)]$. Its length $2\sinh b_1\sinh b_2$ is bounded below. As radial area is $2\pi\,dz$, the two-step density has a bounded $L^{4/3}$ norm in the plane. Lift these radial functions to the orientation-preserving isometry group with compact rotation subgroup of mass one. Independent isotropic pairs compose by convolution. Young's inequality gives the four-step $L^2$ bound. Projection to the surface costs only a bounded factor depending on $M$ and the initial injectivity bound. Indeed the contributing translates of $x_0$ lie within distance $4M$ in the lift and are uniformly separated.

Condition further on the covering distance $r$ traveled from step four to the last turn, using $r=0$ if $N=4$. This distance is independent of the first four directions. By rotation invariance the last-turn density is $M_r f_4$ and $|R-r|\le4M$. The outgoing heading at that turn is fresh and independent. Apply (5) for elapsed time $a$ to this initial density, using
$$
 \|M_r f_4-1/V\|_2 \le C_M(1+r)e^{-r/2}.
$$
Use the trivial total variation bound on cells with $r+I_a\le T+w$. On the remaining cells the sum of squared masses is at most $e^{r-T-w}$. Equation (5) therefore bounds their total variation contribution by $C_M(1+a)(1+r)e^{-w/2}$. Averaging these conditional bounds proves (8). No directional spectral estimate beyond the scalar one is needed.

### The two renewal variables

Write $U_t=S_N/t$ and $W_t=N/t^\alpha$. Their joint limit $(U,W)$ has density
$$
 (1-u)^{-\alpha} g_v(u)\,du\,dv,\qquad 0<u<1,\quad v>0,
 \qquad \int_0^\infty e^{-zu}g_v(u)\,du=e^{-v\Gamma(1-\alpha)z^\alpha}.
                                                               \tag{9}
$$
This is classical renewal behavior, including the age law of Dynkin and Lamperti [4, Theorem 1.1 and Corollary 3.1]. We give the derivation to specify the dependence and normalization.

Integrating the Pareto tail gives $1-\mathbb E e^{-zL_1}\sim\Gamma(1-\alpha)z^\alpha$ as $z\downarrow0$. Thus $S_n/t$ converges to the law with density $g_v$ when $n/t^\alpha\to v>0$. This positive stable law has a continuous density by Fourier inversion, since the characteristic function has modulus $\exp(-v\Gamma(1-\alpha)\cos(\pi\alpha/2)|z|^\alpha)$. Against continuous test functions compactly supported inside the stated region, sum over $N=n$. Given $S_n/t=u$ the next length must exceed $t(1-u)$, with probability $t^{-\alpha}(1-u)^{-\alpha}$ on that support for all large $t$. The resulting sum converges as a Riemann sum in $v$ with mesh $t^{-\alpha}$. The convergence of the summands after removing the mesh is uniform on compact $v$ intervals by the preceding limit along every convergent sequence. Integrating the Laplace transform over $v$ gives
$$
 \int_0^\infty g_v(u)\,dv
 =\frac{u^{\alpha-1}}{\Gamma(\alpha)\Gamma(1-\alpha)}
$$
as densities. Thus (9) has total mass one, proving joint convergence with no mass lost at the boundary.

There is a finite mean distance lost per completed turn,
$$
 \delta=\mathbb E\left[2\log\frac{2}{1+e^{-L_1}}\right]>0,\qquad
 R=S_N-\delta N+o_{\Pr}(t^\alpha).                            \tag{10}
$$
Indeed in the upper half-plane the increment of $-\log y$ on a step of length $l$ in a direction $\psi$ from downward vertical is $\log(\cosh l+\sinh l\cos\psi)$. Subtract this from $l$ to obtain
$$
 -\log\bigl(\cos^2(\psi/2)+e^{-2l}\sin^2(\psi/2)\bigr)
 \le -2\log|\cos(\psi/2)|.
$$
The right side is integrable for uniform $\psi$. The angular mean on the left is $2\log(2/(1+e^{-l}))$ by factoring the modulus of the sum of a constant and a smaller rotating exponential. These losses are independent and identically distributed before stopping. Their strong law holds along $N\to\infty$ even though the count depends on lengths. By rotational symmetry at the last turn in the lift, replacing the accumulated signed height increment by $R$ contributes only $O_{\Pr}(1)$ by the same angular bound. This proves (10).

### Profiles

Use $w=8\log(2+t)$ in (8), first sending $V$ and then $M$ to infinity. The age divided by $t$ tends in distribution to $1-U>0$, so $a\to\infty$ in probability. Independence of the error gives $I_a/t-d(1-U_t)\to0$ in probability. Now (9) and (10) give (7) at continuity points. At $c=d=1$ use the uniform inequality
$$
 \Pr(I_a>a+y\mid a)\le 2^{\lfloor a/\log2\rfloor}e^{-a-y}\le e^{-y}
 \quad(y\ge0).
$$
Since $(S_N-R)/t^\alpha$ tends in law to $\delta W>0$, the lower bound then tends to one. These arguments also apply along sequences $t/T\to c$ away from the discontinuity. If $t/T\to\infty$, $R/t$ alone has a positive limiting variable and the upper bound tends to zero. If $t/T\to0$, support in the radius-$t$ ball gives distance tending to one. This proves uniform cutoff for $d=1$ by subsequences. For $d<1$ any proposed cutoff sequence has a subsequence with $t_*/T$ converging in $[0,\infty]$. An intermediate value of (7) at a different positive multiple of $T$ contradicts the cutoff definition.

### The edge for a progressively more precise heading

Take error uniform on a dyadic arc $[0,2\pi\,2^{-m})$ with $m=\lfloor\beta T/\log2\rfloor$, $\beta\ge0$. Then
$$
 I_a=(\lfloor a/\log2\rfloor-m)_+\log2=(a-\beta T)_++O(1).
$$
Thus $R+I_a=\max(S_N,t-\beta T)-\delta N+o_{\Pr}(t^\alpha)$. For $0<c<1+\beta$ the limit at $t=cT$ is $\Pr(U<1/c)$ and for $c>1+\beta$ it is zero. At the edge
$$
 t=(1+\beta)T+x T^\alpha,\qquad
 D_*(t)\ \longrightarrow\
 \Pr\{U<1/(1+\beta),\ \delta(1+\beta)^\alpha W>x\}.          \tag{11}
$$
Indeed $S_N/T$ tends in law to $(1+\beta)U$ with no atom at one. Below that boundary the maximum is controlled by $t-\beta T$ with probability tending to one away from a shrinking neighborhood of the boundary. The competing correction has scale $T^\alpha$ by (9)–(10), giving (11) via (8). At $\beta=0$ this recovers the position-only law.

For $\alpha=1/2$ and $\beta=1$ the limit in (11) equals
$$
 \frac12\operatorname{erfc}^2\!\left(\frac{\sqrt\pi\,x_+}{2\sqrt2\,\delta}\right).
$$
In fact $g_v(u)=v(2u^{3/2})^{-1}e^{-\pi v^2/(4u)}$, as one checks by Laplace transform. Integrating (9) over $v>x_+/(\delta\sqrt2)$ gives the arcsine density in $u$ times $e^{-z^2/u}$ for the displayed argument $z$. Substitution $y=\sqrt{1/u-1}$ turns the remaining integral into $(2/\pi)\int_1^\infty e^{-z^2(1+y^2)}(1+y^2)^{-1}\,dy$. Differentiating in $z>0$ and using its value $1/2$ at zero gives the expression. At $x=\delta/\sqrt\pi$ this gives $0.190391$. Treating $U$ and $W$ as independent would give $0.308538$.

## Spectral assumption and arithmetic application

The upper bounds use [1, Proposition 1.4]. Lower bounds by tracing back need no spectral assumption. For instance the theorem can be applied conditionally to $X_0(p)=\Gamma_0(p)\backslash\mathbb H$ for primes $p\equiv11\bmod12$. Here $\Gamma_0(p)$ is the subgroup of integral determinant-one matrices with lower left entry divisible by $p$. Its index is $p+1$ by reduction on projective lines, so $V=\pi(p+1)/3$. Order two and three elliptic stabilizers would require roots of $x^2+1$ or $x^2+x+1$ modulo $p$, respectively. This prime class excludes both. Lifts of a fixed ordinary point in the modular surface give a uniform injectivity bound, also allowing small initial balls of fixed area in Theorem 1.

Use the classical interpretation of the [real-place inequality](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30998-L31006) in the [classical forms clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31131-L31133) of the proposed [Ramanujan–Selberg statement](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632). Over $\mathbb Q$ at weight zero, the alternative requiring $2\le l\le |k|$ is impossible. Weight-zero cuspidal eigenfunctions on $X_0(p)$ also have principal congruence level, so the proposed bound rules out eigenvalues below $1/4$ among them.

For completeness, in the standard finite-area spectral decomposition [5] the continuum starts at $1/4$. The two cusps have representatives infinity and zero. The level-one Eisenstein series $E(z,s)$ and $E(pz,s)$ supply the two incoming waves with coefficient matrix
$$
 \begin{pmatrix}1&p^s\\p^s&1\end{pmatrix}
$$
in coordinates related by $z\mapsto-1/(pz)$. The matrix is invertible for $\Re s>1/2$. Comparing incoming terms first for $\Re s>1$ gives the two cusp series by inversion, then by continuation. The level-one Fourier formula has just the constant residue at $s=1$ in this half-plane, since $\zeta(2s)$ has no zero there. Hence no nonconstant residual eigenfunction below $1/4$ remains. The stated cusp inequality therefore supplies the required full scalar spectral bound for this family. We have not verified the external release or proved that its full strength is necessary.

Without the release, the status is as follows. Booker, Lee and Strömbergsson [9, Theorem 1.1] prove Selberg's bound for $\Gamma_1(N)$ with $N\le880$, hence for $\Gamma_0(p)$ at every prime $p\le880$. The finite inequalities of Theorem 1 and (8) are therefore unconditional on the surfaces of this family with $p\le880$. The argument so far would require the unproved uniform bound for the entire family. The local method below gives the limits at specified starting points, with different finite-size estimates.

## A local argument that avoids the conjecture

The next argument concerns both this paper and the position study [3]. Let $X=\Gamma\backslash\mathbb H$ have curvature $-1$, unnormalized area $V$ and $T=\log V$. Work in the projective group. Consider the following sequences with prime $p\to\infty$.

* $\Gamma=\Gamma_0(p)$ for $p\equiv11\bmod12$, so $V=\pi(p+1)/3$. Use the image of a point in a fixed compact subset of the upper half-plane. The lift here is specified in the standard coordinates in which $p\mid c$ for the lower left matrix entry $c$.
* For a fixed ordinary point of the modular surface, the same conclusions also hold for a proportion $1-o(1)$ of its $p+1$ lifts to $X_0(p)$.
* $\Gamma=\Gamma(p)$ for primes $p\ge5$, so $V=\pi p(p^2-1)/6$. Use **any** lift of a base point ranging in a fixed compact subset of the modular surface.

For clarity one can choose $2i$ throughout in the first case. These groups act freely on the plane. The elliptic traces $0,\pm1$ are incompatible with being scalar $\pm I$ modulo $p\ge5$, and triangular reduction at the indicated primes would require a root of $x^2+1$ or $x^2\pm x+1$. The indices follow from reduction onto $\mathrm{PSL}_2(\mathbb F_p)$ and the size of the projective line. The actions have a uniform positive injectivity bound at the chosen centers. Only finitely many elements of the full group move a point of a given compact set by at most one, and the nonidentity elliptic elements among them have been excluded. Normality gives the same assertion on all principal lifts.

**Claim.** In these cases one can replace the assumed gap $1/4$ by Selberg's proved $3/16$ theorem in the following asymptotic conclusions.

1. All five position profiles in the position manuscript, with their centers, scales and constants.
2. The Gaussian total-variation profile, the relative entropy divided by $T$, and the distinct $L^q$ thresholds for $1<q\le2$ for the digit law above, in “A separation between two mixing tests”.
3. The hidden-age profile and precision boundary above, equations (7) and (11), including loss of cutoff at information dimension $d<1$.

All other hypotheses on the stochastic models are retained. For the single geodesic take the initial area density $f$ supported in a ball of fixed radius $b$ at the chosen center, with $\|f\|_{L^2(dA)}\le B$. For the random turns start at the chosen point. We use the elementary probabilistic and geometric lower-bound arguments above and in [3]. This argument replaces their spectral upper bounds. It gives weaker finite-size error rates. It does not establish the gap $1/4$, a uniform estimate for every lift in the second case, or an extension to all thick points on all surfaces.

The general strategy of using density of exceptional modes in place of a sharp gap is classical. See [Golubev and Kamber, §§7–8](https://arxiv.org/abs/1712.10149). Here we need a local estimate with losses at most polynomial in $T$ to preserve windows as small as $T^\alpha$ for every fixed $\alpha>0$. We give the argument for these starting regions and apply it to angular observations as well.

## A local spectral estimate

Let $M_R$ denote averaging over a circle of radius $R$ in the covering plane, projected onto $X$. Use the standard scalar spectral decomposition and spherical multiplier in [Golubev and Kamber, §2, Lemma 7.1 and Proposition 7.2](https://arxiv.org/abs/1712.10149). All nonconstant eigenvalues below $1/4$ have the form $1/4-s_j^2$ with $0<s_j\le1/4$ by Selberg. Write $\phi_j$ for an orthonormal basis of these modes in area. Constants are excluded. For $R\ge0$ the scalar multipliers satisfy
$$
  e^{-(1/2-s)R}\le m_R(s)\le C(1+R)e^{-(1/2-s)R}\quad(0\le s\le1/4).
$$
Indeed they are angular means of $(\cosh R+\sinh R\cos\theta)^{-1/2+s}$. Bound the base by $e^R$ for the lower bound and the factor of exponent $s$ by $e^{sR}$ for the upper. At $s=0$ use the ordinary edge bound $C(1+R)e^{-R/2}$. The latter also bounds the absolute value on the entire tempered part.

The local estimate we will need is
$$
  \sum_j e^{2s_jT}|\langle f,\phi_j\rangle|^2\ \ll_b\ (1+T)^5.                    \tag{L1}
$$
Here $f$ is any probability density as in the scope paragraph of this section. The implicit constants can depend on the fixed compact set. In the $\Gamma_0(p)$ cases the exponent 5 can be replaced by 1. For the typical-lift case the exceptional set can be taken independently of all such $f$ with fixed $b$.

**Overlaps.** Periodize the ball kernel
$$
  K_T(x,y)=e^{-T/2}\sum_{\gamma\in\Gamma}
       {\mathbf{1}}_{\{d(\tilde x,\gamma\tilde y)\le T\}},
$$
where tildes denote representatives in the plane. Its multiplier on mode $j$ is $2\pi e^{-T/2}\int_0^T m_r(s_j)\sinh r\,dr\gg e^{s_jT}$ by restricting to the last unit interval, for $T\ge2$. Bessel's inequality and Jensen's inequality bound the left side of (L1) by a constant times
$$
 \|K_T f\|_2^2
 \le\int f(y)\|K_T(\cdot,y)\|_2^2\,dA(y).
$$
Unfold the first indicator in the squared kernel. Two radius-$T$ disks with center separation $D$ intersect only for $D\le2T$. Their intersection lies in a disk about the midpoint with $\cosh$ of the radius at most $\cosh T/\cosh(D/2)$, by adding the two cosine laws. Its area is at most $C e^{T-D/2}$. Hence
$$
 \|K_T(\cdot,y)\|_2^2\ll
 \sum_{\gamma:\ D_\gamma\le2T}e^{-D_\gamma/2},\qquad
 D_\gamma=d(\tilde y,\gamma\tilde y).                                    \tag{L2}
$$
Use one fixed compact set of representatives for this estimate. Every point of the support lifts within $b$ of a representative of the starting point. For a lift corresponding to a conjugated subgroup we work with that subgroup on the fixed compact set. Since $2\cosh d(i,\gamma i)$ equals the sum of the four squared entries, for $m\le D_\gamma<m+1$ every entry is at most $R=C_b e^{m/2}$ in absolute value. We can bound counts by counting both signs.

### Standard starting region on $X_0(p)$

Here $R\le C'_b p$. If $c=0$ the determinant-one condition leaves $O(1+R)$ choices. Otherwise $c$ is a nonzero multiple of $p$ with only $O_b(1)$ possible values. For each choice of the upper left entry $a$ there is at most one class for the lower right entry modulo $|c|$, since the determinant is one. There are $O_b(1)$ representatives and the last entry is determined. The count is $O_b(1+R)$. Summing in (L2) proves the bound $O_b(1+T)$.

### Most lifts on $X_0(p)$

For an ordinary point, a lift is specified by a line in $\mathbb F_p^2$ and its stabilizer modulo $p$. Each nonscalar matrix fixes at most two lines. The number of unrestricted integral determinant-one matrices of height at most $R$ is $O(R^2)$ for $R\ge1$. For a first column of maximum entry size $j$ there are $O(j)$ such columns and $O(1+R/j)$ completions, since two completions differ by a multiple of that primitive column. A scalar reduction is $\pm I$ modulo $p$ and contributes only $O_b(1)$ matrices at $R\le C'_b p$. Thus the mean count is $O_b(1+R^2/p)$. Summing with weights $e^{-m/2}$ to $2T$ gives $O_b(1)$ since $e^T\asymp p$. By Markov's inequality a fraction $1-O_b(1/T)$ of the lifts has this weighted sum at most $O_b(T)$. The majorant is uniform over the chosen compact region. We may use the same good lifts at all fixed truncations. For each integer support radius $j\ge1$ take a mean bound $C_j>0$ uniform in the sequence, enlarging it over any finite exceptional initial part. Give the corresponding majorant threshold $2^j C_j T$. Markov's inequality and a union bound discard a fraction at most $1/T$ in total. For fixed $M$ take $j\ge 4M$, then pass to the sequence limit before increasing $M$.

### Principal covers

For the principal group choose sign $+I$ modulo $p$ and write the matrix as
$$
 \begin{pmatrix} 1+pA & pB'\\ pC' & 1+pD \end{pmatrix}.
$$
Set $H=1+2R/p$. All four new entries have absolute value at most $H$. The determinant condition reads
$$
 A+D=p n,\qquad B'C'=A(p n-A)+n .
$$
There are $O(1+H/p)$ choices of $n$. If the product is zero then $A=D=0$, as $(1+pA)(1+pD)=1$, giving $O(H)$ matrices in all. For a nonzero product of absolute value $m'\le H^2$, there are at most $2\tau(m')$ choices of signed factors, where $\tau$ counts positive divisors.

For each $n$, the sum of these divisor bounds over permitted $A$ is $O(H\log^5(2H))$ uniformly. To see this, remove the power of 2 from $m'$ at cost $O(\log(2H))$ and pair the odd divisors about the square root of the odd part. It suffices to count odd $d\le H$ dividing the quadratic in $A$. For $r(d)$ roots modulo $d$ the contribution is at most $C H r(d)/d$. The counts are multiplicative. For any odd prime $\ell$, completing the square gives $r(\ell^j)\le2\ell^{\lfloor j/2\rfloor}$. Indeed, a zero discriminant modulo $\ell^j$ forces divisibility of the shifted variable by $\ell^{\lceil j/2\rceil}$. Otherwise a solution forces the discriminant valuation to be even, say $2a<j$, leaving at most two unit roots modulo $\ell^{j-2a}$ and $\ell^a$ lifts for each. Thus
$$
 \sum_{d\le H,\ d\ \mathrm{odd}}\frac{r(d)}d
 \ \le\prod_{2<\ell\le H}\left(1+\frac4{\ell-1}\right)
 \ \ll\ \log^4(2H)
$$
by the elementary Mertens product bound. The total count is therefore $O((1+R/p)(1+R/p^2)\log^5(2R+2))$. In (L2) the sum without the logarithmic factor costs $O(1+T/p+e^T/p^3)=O(1)$. This completes (L1).

## Angular error without a sharp gap

First let the starting density be $M_r f$, with $r\ge0$, and start with a fresh uniform direction at this new position. Run a geodesic for time $a\ge0$ and then add the independent angular error. Compare the reported position and heading to Liouville probability $\lambda$. The case $r=0$ is the single-geodesic experiment. Later, $r$ will represent the distance before the last turn.

Use the angular cells from Theorem 1, $N_a=2^{\lfloor a/\log 2\rfloor}$ equal arcs, and denote the conditional relative densities by $h_i$. Within each cell the angular distribution can be arbitrary. For any nonnegative weights $b_i$ on nonempty cells with sum at most one, put $S=\sum b_i^2$, $L=e^{T-r}S$ and $P=2+T+r+a$. We claim
$$
 \left\|\sum_i b_i(h_i-1)\right\|_{L^2(\lambda)}^2
       \ \ll_{b,B}\ P^9\left(L+\sqrt L\right).                             \tag{L3}
$$
We distinguish the fixed support radius $b$ from the individual weights $b_i$.

For two errors $\theta,\phi$ the two reconstructed endpoints are separated in the plane by
$$
 D=2\,\operatorname{arsinh}(\sinh(a)|\sin((\theta-\phi)/2)|).
$$
Invariance of Liouville measure and the cosine law give their inner product after centering as
$$
 V\langle M_r F,M_D M_r F\rangle_{dA},\qquad F=f-1/V .
$$
Indeed, fixing the first reconstructed point leaves an independent uniform frame there. The second reconstructed point then has the circle law at distance $D$. This is equation (4) above applied to $M_r f$.

Write $j$ for the cyclic separation of the two cell indices. Then $e^{-D/2}\le C/(1+j)$. For $j\ge2$ use separation at least $2\pi(j-1)/N_a$ and the chord bound for sine on $[0,\pi/2]$. For $j\le1$ use the trivial bound. The multiplier product on a mode with parameter $s$ is bounded in absolute value by
$$
 C(1+r)^2(1+a)e^{-\gamma r}(1+j)^{-\gamma},
 \qquad \gamma=1-2s\in[1/2,1].
$$
For the tempered spectrum take $\gamma=1$.

For each fixed cyclic displacement the total pair weight is at most $S$ by Cauchy–Schwarz, and the total over all displacements is at most one. Uniformly in $\gamma$ this gives
$$
 \sum_{i,k} b_i b_k(1+j(i,k))^{-\gamma}\ll (1+a)S^\gamma .
$$
For $S>0$, sum up to $1/S$ using $(1+j)^{-\gamma}\le(1+1/S)^{1-\gamma}/(1+j)$ there and the harmonic sum up to $N_a$. Bound the rest by $S^\gamma$. The zero case is automatic.

Multiplication by $V$ now gives at most $C P^4 e^{2sT} L^\gamma$ per unit of spectral mass. Since $L^\gamma\le L+\sqrt L$, (L1) and the tempered $L^2$ bound on $F$ prove (L3). In particular, setting $a=0$ and taking all mass in one cell gives
$$
 V\|M_r f-1/V\|_{L^2(dA)}^2
 \ll_{b,B}(2+T+r)^9\left(e^{T-r}+e^{(T-r)/2}\right).                     \tag{L4}
$$

## How these losses affect the profiles

Write $w=40\log(2+T+t)$ at observation time $t$. All the positive-power windows in the two manuscripts dominate this buffer at the stated transition times. At $t/T\to\infty$, $w=o(t)$.

### Position with turns

As in Argument 2 of the position paper, first take $M>1$ fixed and omit lengths exceeding $M$ among the first four runs, at probability cost at most $4M^{-\alpha}$. Eventually $t>4M$ at the times of interest. Conditional on the four lengths the resulting density $f$ has uniformly bounded $L^2(dA)$ norm and support in the radius-$4M$ ball. The proof uses the arcsine law for the hyperbolic cosine of a two-run distance, Young's convolution inequality for two independent pairs of runs, and the bounded overlap implied by the injectivity bound. The constants may depend on $M$.

Condition on the remaining lengths and on their total displacement radius $r$ in the plane, including the unfinished run. Isotropy gives the position density $M_r f$. The covering distance $R_t$ from the original start differs from $r$ by at most $4M$. Where $r>T+w$, (L4) and Cauchy–Schwarz give total variation $O_M((2+T+t)^{9/2}e^{-w/4})=o(1)$. The general upper estimate therefore becomes
$$
 D_V(t)\le \Pr(R_t\le T+w+4M)+4M^{-\alpha}+o_M(1).
$$
The lower estimate from the area of a disk of radius $T-w$ is unchanged. Take the sequence limit and then $M\to\infty$. The position paper's Argument 1, which only uses the lift to the plane and the run lengths, gives all five profiles. Even when $\alpha$ is arbitrarily small but fixed, $\log T=o(T^\alpha)$.

### Angle observed after a single geodesic

Put $r=0$, $a=t$. Write $p_i$ for cell masses and $I=-\log p_J$ for the sampled cell's information. On cells with $I>T+w$ the squared masses sum to at most $e^{-T-w}$. On other cells use the trivial total variation bound. Equation (L3) yields
$$
 \Pr(I\le T-w)-O(e^{-w})\le D(t)\le\Pr(I\le T+w)+o(1).
$$
The unchanged lower bound follows by tracing back to a fixed enlargement of the initial ball for each retained cell center. This proves the same total-variation profile for independent base-four digits, since $\log T=o(\sqrt T)$.

For the entropy upper bound group cells by $\ell=\min(\lfloor-\log p_i\rfloor,\lceil T\rceil)$ and let $v$ be a group's mass. With normalized weights within the group we have $L\le e^{T-\ell}/v$. For its relative density $h_G$, Jensen gives
$$
 \int h_G\log h_G\,d\lambda\le\log(1+\|h_G-1\|_2^2)
 \le (T-\ell)_+-\log v+O(\log(2+T+t)).
$$
Average by convexity, using that the entropy of the group weights is at most $\log(1+\lceil T\rceil)$. Together with the original support lower bound this gives $\mathbb E[(T-I)_+]+O(\log(2+T+t))$ and the same limit after dividing by $T$ when $t=cT$.

For $1<q\le2$ put $A_q=e^{(q-1)T}\sum_i p_i^q$. For the specified digit law at $t=cT$ it decays exponentially in $T$ if $c>1/d_q$. We show that $\|h-1\|_q\to0$ there. Group now by the *uncapped* integer $\ell=\lfloor-\log p_i\rfloor$. For one group of mass $v>0$, interpolation of $\|h_G-1\|_1\le2$ with (L3) yields
$$
 \|v(h_G-1)\|_q^q
 \ll_q (2+T+t)^{9(q-1)}v^q
  \left[(e^{T-\ell}/v)^{q-1}+(e^{T-\ell}/v)^{(q-1)/2}\right].
$$
The first expression after the polynomial is at most $e^{q-1}A_q$ because each cell has mass greater than $e^{-\ell-1}$. The second is the square root of the first times $v^{q/2}$. There are only $O_p(1+t)$ groups for this digit law, since each of its independent digits has either of two fixed positive probabilities. Here the subscript refers to the digit probability, unrelated to the prime level. Summing norms by the triangle inequality proves the upper conclusion. The original lower estimate on $\|h\|_q^q$ uses support only and gives divergence for $c<1/d_q$. This preserves both distinct thresholds.

### Direction after random turns

Keep the first-four-runs restriction. Now $r$ is the displacement radius in the plane from the end of the fourth run to the last completed turn, $a$ is the unfinished run's age and $R$ is distance to the last turn from the original start. Thus $|R-r|\le4M$. Condition on all lengths and on $r$. Isotropy and independence give a fresh heading at the last turn and position density $M_r f$ there. For cells with $r+I_a>T+w$, $S\le e^{r-T-w}$ and (L3) gives the same vanishing bound as above. The result is
$$
 D_*(t)\le\Pr(R+I_a\le T+w+4M)+4M^{-\alpha}+o_M(1).
$$
The lower bound in (8) above has error $O((1+t)e^{-w})=o(1)$ because one can test all possible age cells at once. Apply its joint renewal limit (9) and radial loss (10). The extra $w+4M$ is $o(T^\alpha)$ at the edge for each fixed $M$. Away from the edge on times proportional to $T$ it is $o(T)$. If $t/T\to\infty$ the last-turn distance alone divided by $t$ has a positive limiting variable. If $t/T\to0$ use the support bound. Letting $M\to\infty$ proves the stated cases.

The code `windows.py` compares direct and trace-based counts, averaging over lines where appropriate. It also tests the angular estimate on finite weights. The counts concern height boxes and cannot establish asymptotic estimates or the spectral decomposition.

## Comparisons and checks

Entropy-based cutoff arguments are established in other models [6, 7]. Here the entropy comes from an external observation channel. A geodesic without turns, a fixed measurement error distribution and the growth of the observed surface alone already produce (6) and the separation of $L^q$ thresholds. For Pareto flights, replacing the measured state by its position in [3] discards the possibility of testing many plausible past locations by reversing the reported direction. That distinction changes even the existence of cutoff. Motion among hyperbolic obstacles [8] has a different turning process.

We checked 2,000 hyperboloid frame calculations including reconstruction from a cell center. The largest reconstruction error was about 1.94 distance units, within the bound of 3. For the biased-digit example, binomial summation at $T=262144$ gave cell-score probabilities $0.841170,0.500112,0.158925$ at $x=-1,0,1$ in (6). At the spectral edge the multiplier for a separation $r$ is $(2/\pi)e^{-r/2}K(1-e^{-2r})$, by integrating the inverse square root of $\cosh r+\sinh r\cos\theta$ over a uniform direction. Here $K$ uses the parameter convention. Weighting this kernel over pairs of finite digit representatives at 9 and 10 digits gave a decay slope per unit time of $0.339866$, versus collision dimension $0.339036$.

We separately simulated actual Pareto run lengths and used the hyperbolic cosine law to obtain $R$. Each entry below is the fraction with $R+I_a\le T$ among 40,000 paths, at $\alpha=1/2$. The first three rows use $t=1.5T$ and share paths. The last uses $\beta=1$ at $t=2T+(\delta/\sqrt\pi)\sqrt T$.

| Error law | $T=4096$ | $T=65536$ | Limiting profile |
|---|---:|---:|---:|
| Perfect heading | 0.619975 | 0.605650 | 0.608173 |
| Fair base-four digits $0,3$ | 0.409750 | 0.394225 | 0.391827 |
| Uniform over circle | 0 | 0 | 0 |
| Progressively narrower arc | 0.186975 | 0.189575 | 0.190391 |

These tests measure ingredients of the inequalities. They give no direct measurement of total variation on a large quotient. A finite coarse map could hide singular mass. The Lean checks cover a geometric identity, finite kernel and cell-mass inequalities, the volume sum and the precision-budget identity. The analytic and probabilistic arguments are on paper.

## References

1. K. Golubev and A. Kamber, [Cutoff on hyperbolic surfaces](https://arxiv.org/abs/1712.10149), Proposition 1.4 and §§4–5.
2. C. Bordenave and J. Mathien, [Cutoff for geodesic paths on hyperbolic manifolds](https://arxiv.org/abs/2502.06325), §1 and Proposition 2.3.
3. [Mixing profiles for heavy-tailed flights on congruence surfaces](https://github.com/phyous/math/blob/main/studies/flight/paper/paper.tex), companion study in this collection, Arguments 1–2.
4. B. Basrak, [Limits of renewal processes and Pitman–Yor distribution](https://arxiv.org/abs/1504.03897), Theorem 1.1 and Corollary 3.1.
5. H. Iwaniec, [Spectral Methods of Automorphic Forms](https://bookstore.ams.org/gsm-53/), 2nd ed., Eisenstein series and spectral decomposition.
6. C. Lancia, F. R. Nardi and B. Scoppola, [Entropy-driven cutoff phenomena](https://arxiv.org/abs/1102.4517).
7. J. Salez, [Modern aspects of Markov chains](https://arxiv.org/abs/2508.21055), §5.
8. E. Orsingher, C. Ricciuti and F. Sisti, [Motion among random obstacles on a hyperbolic space](https://arxiv.org/abs/1510.02883).
9. A. R. Booker, M. Lee and A. Strömbergsson, [Twist-minimal trace formulas and the Selberg eigenvalue conjecture](https://arxiv.org/abs/1803.06016), Theorem 1.1.
