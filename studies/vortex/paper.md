## Abstract

A stochastic formula recovers vorticity by following Brownian trajectories backward and stretching the vorticity found at the other end. Large fluctuations in this procedure can have two causes. Large contributions might be rare, or positive and negative contributions might nearly cancel. Sampling the large contributions preferentially could overcome the first obstacle. We prove that the second obstacle is unavoidable near any first Navier–Stokes singularity obeying a finite-$p$ Type I bound.

At a point and in a direction with vorticity of order $(T-t)^{-1}$, every independent path sampler using a change of probability law and the corresponding likelihood weight needs at least a positive power of $(T-t)^{-1}$ samples for fixed relative root mean square error. No periodicity or fixed center is needed. A deterministic consequence is a strict gap above one in the necessary average rate of maximum strain in logarithmic time.

For a flow approaching a nonzero profile repeating up to rotation, we identify the sharp powers and their leading coefficients. Ordinary sampling costs order $(T-t)^{-\lambda_2}$, optimal reweighting order $(T-t)^{-2\lambda_1}$, with $\lambda_2>2\lambda_1>0$. The exponents are determined by a positive operator for the profile. We derive the required movement of directions from incompressibility, pressure and spatial decay. The singularity and, in the second result, the returning profile are hypotheses.

## 1. Two different sources of error

In a numerical study of turbulent channel flow, [Eyink et al., pp. 20–24, especially (3.16)–(3.18)](https://arxiv.org/abs/1912.06677) found rapidly increasing variance in tracing the origin of vorticity. For one of their events they estimated that ordinary sampling might require about $10^{14}$ paths to maintain accuracy of a few percent over 150 wall time units. [Xiang, Eyink and Zaki, introduction and §3](https://arxiv.org/abs/2501.17958) describe this obstacle and develop a deterministic adjoint approach.

Here we investigate the cost of backward sampling near a mathematical singularity, where the natural time scale itself shrinks to zero. Does the growth of the true signal keep pace with that of individual contributions? Can an ideal choice of probabilities avoid a large sampling cost? We work in the whole space, away from any walls. We measure backward duration from $t$ to an earlier fixed time $s$. We allow arbitrary changes of path law, even ones that require advance information about the answer.

Take a strong solution of
$$
 \partial_t u+(u\cdot\nabla)u+\nabla P=\Delta u,\qquad
 \nabla\cdot u=0,\quad \omega=\nabla\times u
$$
on $\mathbb R^3$ from smooth $H^3$ data. Viscosity is one by choice of units. Use column vectors for velocity and the convention $(\nabla u)_{ij}=\partial_j u_i$. From $x$ at time $t$ use the backward age $a$ to define
$$
 \begin{split}
 dX_a&=-u(t-a,X_a)\,da+\sqrt 2\,dB_a,\qquad X_0=x,\\
 \dot J_a&=J_a\nabla u(t-a,X_a),\qquad J_0=I,\\
 Z&=\ell J_{t-s}\omega(s,X_{t-s}),\qquad 0\le s<t ,
 \end{split}                                                       \tag{1}
$$
where $B$ is standard three-dimensional Brownian motion and $\ell$ a unit row. Under this law $\mathbb P$,
$$
                         \mathbb E Z=\ell\omega(t,x).
$$
Indeed $\ell J_a\omega(t-a,X_a)$ is a martingale by Itô's formula and the vorticity equation. The relevant derivatives and $J_a$ are bounded on each finite strong record, with continuity at the initial endpoint. This is the stochastic Cauchy invariant, see [Constantin and Iyer](https://doi.org/10.1002/cpa.20192) and [Eyink et al., (2.47)–(2.52)](https://arxiv.org/abs/1912.06677).

For a proposal law $\mathbb Q$ dominating the signed measure $Z\,d\mathbb P$, use the density of that signed measure relative to $\mathbb Q$ as the sample value. Write $m=\mathbb E Z\ne0$. The best possible relative variance per sample and the ordinary one are respectively
$$
     V_{\rm best}=\frac{(\mathbb E|Z|)^2}{m^2}-1,\qquad
     V_{\rm ord}=\frac{\mathbb E |Z|^2}{m^2}-1.                     \tag{2}
$$
The first follows from Cauchy–Schwarz, with equality by sampling in proportion to $|Z|$ under $\mathbb P$. If domination of $\mathbb P$ itself is required, mix this law with an arbitrarily small fraction of $\mathbb P$ to obtain the same infimum. The mean of $N$ independent samples has relative mean square error $V/N$. Only the contribution to error from sampling the exact formula is at issue. Formula (2) gives no lower bound against control variates, analytic integration over paths, dependent sampling, or Eulerian methods.

### 1.1. Results

Assume a finite first singular time $T$ and for some $3<q<\infty$ the Type I bound
$$
           \|u(t)\|_q\le K(T-t)^{-(1-3/q)/2}.                       \tag{3}
$$
It suffices to assume this near $T$. The proof uses $q=4$. We explain the reduction from other finite exponents below. Take $s<T$ fixed. Put $r=T-t$, and require
$$
                     r|\ell\omega(t,x)|\ge c_0>0 .                \tag{4}
$$
The point and direction may change with $t$. Such measurements exist for every $t$ near $T$ with some $c_0$ depending on the Type I bound.

**Theorem 1.** For some $\delta>0$ and $t$ sufficiently close to $T$, uniformly under (4),
$$
  c\, r^{-\delta}\le \frac{\mathbb E|Z|}{|m|}
       \le \frac{(\mathbb E|Z|^2)^{1/2}}{|m|}\le C\,r^{-C}.           \tag{5}
$$
Consequently both positive and negative path contributions must grow relative to the net signal. Even the best proposal in (2) requires polynomially many independent samples for fixed relative root mean square accuracy. In addition, writing $S=(\nabla u+\nabla u^\top)/2$,
$$
 \liminf_{t\uparrow T}
 \frac{\displaystyle\int_s^t \sup_x \lambda_{\max}(S(\tau,x))\,d\tau}
      {\log((T-s)/(T-t))}>1 .                                     \tag{6}
$$
There is no asserted universal numerical gap independent of the Type I bound.

We next ask for sharp exponents when the flow tracks a recurring motion. Fix $0<r_*\le T-s$ and a spatial point $z$. In the backward clock $\tau=\log(r'/r_*)$ put
$$
 U(\tau,y)=\sqrt{r'}\,u(T-r',z+\sqrt{r'}\,y).
$$
Suppose that for $\tau\to-\infty$
$$
 \|U(\tau)-W(\tau)\|_4=O(e^{\gamma\tau}),\quad \gamma>0,\qquad
 W(\tau+D,y)=R W(\tau,R^{-1}y),\quad D>0,\quad R\in SO(3),           \tag{7}
$$
where $W$ comes by the same rescaling from a nonzero ancient mild solution on negative physical times, continuous in $L^4$. This is the returning behavior specified in [OpenAI, Robust blowup in unforced 3D Navier–Stokes V, (1.6)–(1.7) and Theorems 1.5–1.6](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf). Our clock runs backward and counts log time, so the return has twice the cited log-length period and the closing rotation is inverted in the corresponding pose. The factor $\sqrt 2$ in the length convention is absorbed into the rescaling. We use (7) as a hypothesis and do not verify the construction. It implies (3) with $q=4$.

**Theorem 2.** Under (7), for each $1\le p<\infty$ there is a profile exponent $\lambda_p$ with
$$
                  0<\lambda_1,\qquad
      \frac{\lambda_p}{p}<\frac{\lambda_b}{b}\quad(1\le p<b).
                                                                    \tag{8}
$$
The exponent is real analytic in $p$ on $(1,\infty)$. Under (4),
$$
 \mathbb E|rZ|^p\asymp r^{-\lambda_p},\qquad
 V_{\rm ord}\asymp r^{-\lambda_2},\qquad
 V_{\rm best}\asymp r^{-2\lambda_1}.                               \tag{9}
$$
Thus importance weighting can change the power of the sampling cost, but even its optimum leaves a positive power.

More precisely write $\log(r_*/r)=nD+\theta$, $0\le\theta<D$, and $x=z+\sqrt r\,y$. There are $a_p,\epsilon_p>0$ and bounded continuous functions $H_{p,\theta}$, strictly positive for every finite position and unit row, such that
$$
 \left(\frac{r}{r_*}\right)^{\lambda_p}\mathbb E|r Z|^p
   =a_p H_{p,\theta}(R^n y,\ell R^{-n})+O(r^{\epsilon_p}).          \tag{10}
$$
The error is uniform in $y$ and the unit row, without (4). The functions join at $\theta=D$ by $H_{p,D}(y,\ell)=H_{p,0}(Ry,\ell R^{-1})$. They are specified by the period operator of §5 up to normalization. The constant $a_p$ also involves the earlier evolution to $s$. Under (4) the rescaled $y$ stays bounded, so (10) implies the first estimate of (9). No numerical value of $\lambda_p$ is assumed.

## 2. Logarithmic time and compact windows

We give the regularity details that make the constants in the argument uniform. Put $\eta=\sqrt{T-t}$. Bound (3) implies
$$
                  \|\nabla^j u(t)\|_4\le C_j\eta^{-1/4-j},\qquad
             \|\nabla^j u(t)\|_\infty\le C_j\eta^{-1-j}            \tag{11}
$$
near $T$ for each fixed integer $j\ge0$.

Indeed, in units of length $\eta$ and time $\eta^2$, a bounded $L^q$ launch gives a uniform short interval of existence, smoothing and Lipschitz dependence. In the mild equation the heat operator followed by the divergence and solenoidal projection from $L^{q/2}$ to $L^q$ costs $C h^{-1/2-3/(2q)}$ at elapsed time $h$, by heat kernel bounds and boundedness of Riesz transforms. This is integrable. In the sup norm of $h^{j/2}\|\nabla^j u\|_q$ and lower orders split the integral at $h/2$, assigning derivatives to the kernel on the first half and the product on the second. Both give the same power after weighting. The bilinear estimate has a positive power of the interval length, giving contraction on a fixed ball for sufficiently short intervals and the difference estimate there. Restarting at $t-c\eta^2$ for small fixed $c$, and using Sobolev embedding in rescaled space, gives (11) with $q$ instead of $4$ in the first norm and $3/q-1-j$ as exponent.

For $q\le4$ interpolate with the supremum bound. If $q>6$, the mild equation also gives (3) with $q/2$, since the nonlinear term has $L^{q/2}$ norm bounded by
$$
 C\int_0^{t} h^{-1/2}(\eta^2+h)^{-1+3/q}\,dh
                    \lesssim \eta^{-1+6/q}.
$$
Here and below the early smooth part of the integral can be absorbed into a bounded term. Repeat until $3<q\le6$. For $4<q\le6$ use $L^{q/2}\to L^4$ on that same term. The kernel costs $h^{-1/8-3/q}$ and the bound is $O(\eta^{-1/4})$. Restarting in $L^4$ proves (11) in all cases. The same smoothing applies to $W$ by compactness modulo rotation of one period in $L^4$. The difference estimate, taken from a slightly earlier physical time at a fixed rescaled distance, improves (7) to the same bound in each fixed $C^j$ spatial norm.

Use $A=\nabla U$, $\Omega=\nabla\times U$ and the analogous notation for a model profile. The rescaled equation is
$$
 \partial_\tau U=\tfrac12 U+(y/2+U)\cdot\nabla U-\Delta U+\nabla P_U,
 \qquad \nabla\cdot U=0,                                         \tag{12}
$$
with $P_U$ the double Riesz transform of the quadratic tensor. In particular $P_U$ is bounded in $L^2$ together with each fixed spatial derivative, by (11). One can start each clock anew and recenter at any fixed physical point. In rescaled coordinates the change of center is a translation by $e^{-\tau/2}h$ with a constant vector $h$. These operations preserve the equation and the bounds. On any fixed closed clock interval near collapse the resulting class is precompact locally in space and time, with any fixed number of spatial derivatives. Indeed (12) gives local bounds on their first time derivatives. Limits retain the spatial norms, the pressure equation with $L^2$ pressure and (12), by weak compactness of the pressure and local convergence. A limit is smooth in the interior by the equation and the spatial estimates. For fixed time, each limiting velocity and its spatial derivatives vanish at spatial infinity by uniform continuity and $L^4$ integrability. For a single profile on a compact time interval this decay is uniform by $L^4$ continuity and smoothing.

The standard local $L^\infty$ lifespan estimate gives $\eta\|u(t)\|_\infty\ge c>0$ near $T$, see [Ożański and Pooley, Corollary 3.12](https://arxiv.org/abs/1708.09787). Hence $\sup_y|\Omega(\tau,y)|$ is bounded away from zero. Otherwise recenter at a large velocity value and take a limit at that time. It is divergence free and curl free, thus harmonic, in $L^4$ and nonzero, a contradiction. This proves the availability of (4). For (7), the uniform spatial decay of the profile derivatives and the $C^1$ error give the claimed boundedness of $y$ under (4).

### 2.1. The normalized path

As the backward age $a$ increases from zero, $r'=r+a$. In position coordinates $Y=(X-z)/\sqrt{r'}$ and row coordinates $L=(r/r')\ell J$ we have
$$
 dY=-(Y/2+U(\tau,Y))\,d\tau+\sqrt 2\,dB_\tau,\qquad
       L'=L(A(\tau,Y)-I).                                         \tag{13}
$$
Here $B_\tau$ denotes Brownian motion in the new clock, starting at the clock value of the observation. The process
$$
                              M=L\Omega(\tau,Y)                   \tag{14}
$$
is a scalar martingale, ending at $r Z$. On any window of length $b$ the row norm stays between $e^{-Cb}$ and $e^{Cb}$ times its initial value. We use the same equations for limits in (12). The finite-window martingale identity follows either by passage to the limit or by differentiating (12). For example, convergence of velocities and gradients locally gives path convergence with the same Brownian motion by Gronwall, since the velocity bounds keep paths in a random bounded ball on a fixed window. Thus all fixed moments of (14) converge there.

The law of $Y$ has full support on continuous paths from its start. In fact prescribing such a path prescribes a continuous Brownian input by solving the integral equation (13) for that input. The solution map is continuous in uniform norm and Brownian motion has full support. Results about rows along **all** continuous position paths will matter, including paths that have extremely small probability in a small neighborhood.

## 3. A rigidity property of three-dimensional flow

**Lemma 3.** Suppose (12) holds on an open interval with the bounds of §2. If a fixed nonzero row $b$ has $bU=0$ there, the velocity vanishes identically on that interval.

Rotate $b$ to the vertical direction. Equation (12) gives $\partial_3 P_U=0$, so $P_U=0$ by its $L^2$ bound. Hence
$$
                          \sum_{i,j=1}^2\partial_{ij}(U_iU_j)=0 .
$$
Use as test a nonnegative smooth vertical cutoff times
$\sqrt{1+|y_h|^2}\,\chi(y_h/R)$, with $y_h=(y_1,y_2)$ and $\chi$ smooth and equal to one on the unit disk, zero outside the disk of radius two. The horizontal Hessian on the inner disk is positive definite, and its norm in the annulus is at most $C/R$. On a fixed vertical support the annular integral of $|U|^2/R$ tends to zero by Hölder, the $O(R^2)$ volume and $U\in L^4$. Exhaust the horizontal disks and vary the vertical cutoff to get $U=0$.

**Lemma 4.** On an interval containing nonzero flow, no fixed closed convex cone of rows other than $\{0\}$ and the whole space can be preserved by (13) on every subinterval along every continuous position path. This includes proper nonzero linear subspaces.

Such a cone would have a nonzero boundary row $b$ and a nonzero supporting column $v$ with $bv=0$ and $hv\ge0$ for every row $h$ in the cone. Indeed a supporting plane at a boundary point must pass through zero by positive scaling. This works also for lower-dimensional cones. Start at $b$ and hold the position at $y$ for a short time. The initial derivative against $v$ gives
$$
                         \partial_v(bU)(\tau,y)=bA(\tau,y)v\ge0 .
$$
A monotone function on a whole line with finite fourth-power integral is zero. Fubini and continuity thus give $bU=0$ at every position and time, contradicting Lemma 3.

### 3.1. How a fixed sign constrains every path

From a fixed unit row and position at time zero of a window, let $K_\tau$ be the closed convex cone generated by all possible rows at time $\tau$ along continuous position paths. Each row in the generating set can be reached in the limit with **any** specified final position, by changing position on an arbitrarily short final segment. The bounded coefficient in the row equation makes the error tend to zero. The same argument allows concatenation at arbitrary positions. Thus every controlled row propagator from $\tau$ to $\rho$ takes $K_\tau$ into $K_\rho$, including at the starting time by rapid initial travel.

Moreover $K_\tau\subset K_\rho$ for $\rho>\tau$. Indeed after rapid travel one may hold a position tending to infinity on the additional interval. The integral of $|A|$ there tends to zero by spatial decay and dominated convergence. The resulting row change in the limit is just multiplication by $e^{-(\rho-\tau)}$. The closed **linear spans** of the attainable rows have the same two properties. In particular during any interval with nonzero flow the final span must be all of $\mathbb R^3$. If it were proper, the nested nonzero spans would be constant on some open subinterval with nonzero velocity, since their dimensions increase at most twice. This contradicts Lemma 4.

Write $F(\tau)=\mathbb E |M(\tau)|$. This is nondecreasing. If it is constant through a window, reverse the initial row if needed to make the initial value of $M$ nonnegative. The martingale then has nonnegative sign at every time almost surely, including the case of initial value zero. Full support, path continuity and the endpoint adjustment imply
$$
                     h\Omega(\tau,y)\ge0
                        \quad(h\in K_\tau,\ y\in\mathbb R^3)      \tag{15}
$$
at every positive time. At any time with nonzero flow $K_\tau$ is proper, since otherwise the vorticity would vanish everywhere and $U$ would be a harmonic $L^4$ field. Likewise $F$ cannot end at zero on a window containing nonzero flow. In that case every attainable row would annihilate every vorticity at each positive time. Apply the span result at a time with nonzero flow preceded by an open interval of nonzero flow.

## 4. A cost on every long window

Let $D_1(\tau)=\mathbb E|L(\tau)|$. We prove that there is a fixed window length $b>0$ with
$$
         D_1(b)\le\tfrac12 D_1(0)+C\big(F(b)-F(0)\big) .            \tag{16}
$$
This is uniform over initial positions and rows and over the near-collapse windows with the bounds in §2. One can include all locally compact limits after shifting the center and resetting the clock. This step makes no assumption about the number, persistence or positions of spatial peaks.

First, for all sufficiently large integer lengths $b$ there is no such window and unit row with both $D_1(b)\ge1/2$ and $F(b)=F(0)$. Suppose there were a sequence with $b\to\infty$. By the row equation,
$$
                    \int_0^b \sup_y|A(\tau,y)|\,d\tau
                             \ge b-\log 2,
$$
where matrix norms can be taken to be operator norms. The integrand is uniformly bounded. Therefore a fixed positive fraction of the unit intervals contain a time and position with $|A|\ge 1/2$. Call these intervals active.

For each window use (15) and the nested cones. Among the active unit intervals $[j,j+1]$ there are choices, along the sequence, with the following properties.

* $[j-1,j+2]$ is inside the window and a further active interval follows it. Thus even $K_{j+2}$ is proper.
* The Hausdorff distance between $K_{j-1}$ and $K_{j+2}$ intersected with the closed unit ball tends to zero.

For the second point, if that distance is at least $\epsilon$ take a point in the larger compact set at distance at least $\epsilon$ from the smaller. For disjoint interiors of the enlarged intervals these witnesses are pairwise $\epsilon$-separated by nesting. Their number is bounded by packing in a unit ball, and the enlarged intervals fall into three classes with disjoint interiors. This proves the two properties by first discarding the bounded number of end intervals.

Shift to the indicated enlarged window and recenter at an active point by the translation of §2. Such a recentering changes none of the propagator statements with arbitrary position paths on the subinterval. Take a local limit of the fields and a common Hausdorff limit of the endpoint cones in the ball. The latter is the unit-ball section of a closed convex cone, by passage of convex combinations and radial rescaling within the ball. It contains a unit vector and lies in a closed half-space through zero by taking a limit of unit supporting normals. It is proper and nontrivial. For any subinterval and any fixed continuous position path, a row approximated from the smaller cone propagates into the larger one. The bounded row evolution along that path converges by local convergence of $A$, so the limiting cone is preserved. The active point leaves a nonzero flow in the interior of the limiting interval, contradicting Lemma 4.

Now fix such a large $b$. If (16) fails for every $C$, normalize the initial rows and recenter the windows at the starting positions. The row norms at $b$ are uniformly bounded. We would have a sequence with $D_1(b)>1/2$ and $F(b)-F(0)\to0$. Compactness on this fixed window gives precisely the excluded limit. Homogeneity extends (16) to all rows.

Apply (16) conditionally on successive blocks of length $b$. Use subscripts $j$ for the values of $D_1,F$ at the block endpoints, denoting the former by $d_j$. Then
$$
 d_{j+1}\le d_j/2+C(F_{j+1}-F_j),\qquad
             F_j\le C_0 d_j .
$$
Choose $\epsilon>0$ so small that $\epsilon C\le1$ and $\epsilon<c_0/2$. For $B_j=F_j-\epsilon d_j$ this yields
$$
       B_{j+1}\ge B_j+\epsilon d_j/2
                    \ge (1+\epsilon/(2C_0))B_j .
$$
By (4), $B_0\ge c_0/2$. There are $\log(1/r)/b+O(1)$ whole blocks before we reach a fixed earlier date at which the near-collapse estimates start. Monotonicity of $F$ extends the lower bound all the way to $s$. The upper bound follows by (13), (11) and finite smooth norms over the earlier part. This proves (5). Finally, before the normalization in (13) the length of a row $\ell J$ can increase at most at the rate $\sup_x\lambda_{\max}(S)$ times its length. Since
$$
    \mathbb E|Z|\le \|\omega(s)\|_\infty
        \exp\left(\int_s^t\sup_x\lambda_{\max}(S(\tau,x))\,d\tau\right),
$$
(4) and (5) give (6). This completes Theorem 1.

## 5. Returning motion and a positive operator

For §§5–7 use $W$ in (13) and write $A,\Omega$ for its gradient and vorticity. We work on the space $\mathcal X=\mathbb R^3\times S^2$ of positions and unit rows. A function $f$ there is evaluated at arbitrary nonzero rows by positive homogeneity of degree $p$, namely $f(y,h)=|h|^p f(y,h/|h|)$. The one-period operator on bounded measurable functions is
$$
                 T_p f(y,\ell)=\mathbb E_{y,\ell}
                                f(R^{-1}Y_D,L_D R).              \tag{17}
$$
The last rotation restores the initial frame by (7). Iteration is the motion over successive periods followed by the same frame restoration. In particular, with $\phi_p(y,\ell)=|\ell\Omega(0,y)|^p$ and $\mathbf 1$ the unit function on $\mathcal X$,
$$
     F_n=T_p^n\phi_p,\qquad G_n=T_p^n\mathbf 1,\qquad
     M_n=\|F_n\|_\infty,\quad N_n=\|G_n\|_\infty                    \tag{18}
$$
are the two powered expectations and their suprema. The operator norm of $T_p^n$ on bounded functions is $N_n$. Define
$$
                 \lambda_p=\lim_{n\to\infty}
                         \frac{\log N_n}{nD}
                    =\inf_{n\ge1}\frac{\log N_n}{nD}.              \tag{19}
$$
The limit follows by submultiplicativity and the uniform bounds on row stretch and inverse stretch in one period. We will show $N_n$ is comparable to $e^{\lambda_p nD}$ with bounded factors and that the normalized powers have a rank-one limit.

### 5.1. Why the orientation cannot be trapped

We need a uniform overlap of transition probabilities in both position and direction. In the following statement the unweighted transition is (13) followed by the coordinate rotation in (17) and normalization of the final row to length one.

**Lemma 5.** For any fixed ball $B$ in position space, all sufficiently large powers of the unweighted transition have a common density lower bound from $B\times S^2$ to $B\times S^2$. More precisely each such power dominates a positive constant times the product of volume and sphere area restricted to that set. The constant can depend on the power and $B$. The same conclusion holds for $T_p$.

Here is a proof of the movement in direction, the issue not directly covered by the noise in position. At fixed initial row $\ell$ let $P_\ell$ denote projection onto its tangent plane. The tangent vectors
$$
     P_\ell\big(\ell A(\tau,y)\big),\qquad 0<\tau<D,\quad y\in\mathbb R^3,
                                                                    \tag{20}
$$
have zero in the interior of their convex hull in that plane. Otherwise some nonzero $v$ perpendicular to $\ell$ would have $\ell A v\ge0$ everywhere. The directional argument of Lemma 4 and Lemma 3 would force $W=0$. Choose finitely many of (20) with zero still interior, at distinct times $\tau_i$ by a small perturbation. Call the vectors $b_i$ and the positions $y_i$. Take strictly positive weights $w_i$ summing to one with $\sum w_i b_i=0$. Such weights exist since we can assign tiny positive weights first and still represent the required nearby residual average. Two vectors, say $b_1,b_2$, are independent.

We claim that from any position $y$ to any prescribed endpoint position $z'$ there is a smooth position path with unchanged final orientation before rotation, at which the map to position and orientation has rank five under smooth path variations fixing the initial position. To prove this, first allow instantaneous travel and use coefficient $A=0$ except for visits to $y_i$ starting at $\tau_i$ of durations $\epsilon(w_i+d_i)$. Only $d_1,d_2$ vary, in a fixed small neighborhood of zero. In local sphere coordinates centered at $\ell$ the final direction is
$$
                 \epsilon(d_1 b_1+d_2 b_2)+O(\epsilon^2)            \tag{21}
$$
also in first parameter derivatives. Indeed discard the scalar damping for directions. Each short matrix evolution is the identity plus the duration times the starting matrix, with a quadratic error. Differentiating in the duration evaluates the coefficient at its moving endpoint. The finite product and normalization give (21).

Fix $\epsilon$ small. Replace the resting portions by a fixed position very far away. The spatial gradient is uniformly small there throughout the period. The piecewise evolution and its duration derivatives are therefore arbitrarily close to those above. This uses only endpoint matrix values and the intervening propagators. Next smooth each transition over a short interval, including travel from $y$ and to $z'$. One may interpolate by a fixed smooth step flat at its two ends. A moving transition is translated with its endpoint time. In the translated time variable its contribution to the propagator and its parameter derivative differ from the identity and zero by $O(\text{transition length})$, since the field is now evaluated on a fixed compact set with bounded time derivative. The changes of the adjacent constant-position segments and their derivatives tend to zero as well. Thus (21), divided by $\epsilon$, can be approached in $C^1$ by smooth controls. The invertible two-dimensional linear map in (21) gives a regular hit of zero direction coordinates by the inverse function theorem with room in the parameter neighborhood. Finally allow the three terminal position coordinates to vary, by varying only the terminal transition. The endpoint derivative has a triangular block form and full rank.

To obtain a probability lower bound, transform the chosen path to its driving input
$$
       h(t)=\big(Y(t)-y+\int_0^t\big(Y(a)/2+W(a,Y(a))\big)\,da\big)/\sqrt2 .
$$
The five driving variations have square-integrable derivatives and are independent by the endpoint rank. Choose an orthonormal basis $h_j$ of their span in the inner product of derivatives. Split Brownian motion into $\sum_{j=1}^5 N_j h_j$ and the independent Gaussian remainder, where $N_j=\int_0^D \dot h_j\,dB$ are independent standard normals. These coefficients are continuous functionals of the path by integration by parts for the smooth shifts. The remainder therefore has positive probability in every neighborhood of the corresponding remainder of $h$, by full support.

Condition on a remainder sufficiently close to this one. The map of the five coefficients to the terminal chart is continuously differentiable, with derivative continuous in that remainder and in the initial position and row. This follows by differentiation of the integral equations on a fixed bounded set. The inverse function theorem on a small coefficient ball, with a uniform Jacobian upper bound there, now gives a density lower bound on an open patch about the target by change of variables. It is uniform for nearby starting states. Only this part of the probability law needs a density.

By compactness, for starts in $B\times S^2$ the resulting one-step law dominates a positive multiple of volume and area for end positions in $B$ and end directions within some fixed angle $\alpha>0$ of $\ell R$. Indeed take a finite subcover of the compact graph of targets given by all $z'$ in the rotated ball and the unchanged directions before rotation. The patch inequalities can be applied to disjoint portions of a measurable set in their union. For large enough $k$, successive caps of radius $\alpha$ about the rotated directions connect any direction to any other. In frames undoing the rotations, follow a shortest spherical arc in $k$ steps of size less than $\alpha/3$, allowing intermediate directions in balls of radius $\alpha/4$ and intermediate positions in $B$. Integrating the lower bounds proves the assertion for every such $k$. One-step row lengths have a positive uniform lower bound, which gives the same assertion for the weighted operator.

## 6. Exponential rates with bounded factors

Fix $p\ge1$. Supremum norms include every point, and all row functions in estimates can be evaluated by their degree-$p$ extension. The $p$th roots of $F_n$ and $G_n$ in (18) are seminorms of the initial row for each position. This follows by linearity of the row equation and Minkowski's inequality. More generally, if $f^{1/p}$ has this property and $\|f\|_\infty\le M$, then
$$
           |f(y,h)-f(y,h')|\le p M \max(|h|,|h'|)^{p-1}|h-h'| .    \tag{22}
$$
We use also two one-period continuity bounds.

* $T_p f$ has Lipschitz constant at most $C M$ in position and unit row.
* Changing $W$ on a period by at most $\delta\le1$ in uniform spatial $C^1$, with the same frame convention, changes $T_p f$ by at most $C M\delta$ in supremum norm.

For the first assertion use (22) directly for the row. For nearby positions $y,y'$ add the shift $(1-\tau/D)(y'-y)$ to the path from $y$. The shifted path starts at $y'$ and has the same endpoint as the original, and solves the desired position equation up to an adapted drift bounded by $C|y-y'|$. The row propagators differ by $O(|y-y'|)$ by Gronwall and bounded second derivatives. A change of probability by Girsanov removes the drift with an $L^1$ cost $O(|y-y'|)$ for the likelihood ratio minus one. Indeed a Brownian drift adjustment bounded by $\alpha$ has a likelihood with second moment at most $e^{D\alpha^2}$ by the exponential martingale identity. The same argument for the second assertion keeps the position path unchanged and uses the difference of the drifts and the gradients. There is no spatial regularity requirement on $f$. For positions more than a unit apart boundedness suffices.

### 6.1. Comparing the moments

The functions $F_n$ are pointwise nondecreasing in $n$ by (14), recurrence and Jensen. In particular $M_n\ge M_0>0$. At spatial infinity $G_1(y,\ell)\to e^{-pD}$ uniformly in direction. Indeed the integral solution for position is $e^{-\tau/2}y$ plus a bounded drift contribution and a continuous Gaussian term. As $|y|\to\infty$ it escapes every fixed ball uniformly on the period, for each Brownian input. Uniform spatial decay of $A$ and bounded convergence give the assertion. By §3.1, $F_1$ is strictly positive for every position and unit row. Thus for some $q_0<1$ and $C<\infty$ we have
$$
             G_1\le q_0\mathbf 1+C F_1,\qquad
             N_n\le q_0 N_{n-1}+C M_n .
$$
Iteration and $F_n\le M_0 G_n$ imply
$$
                              N_n\asymp M_n .                     \tag{23}
$$
For $n\ge1$ the maximum of $F_n$ lies in a fixed compact set, since $F_n\le M_{n-1}G_1$ and $G_1<q_0$ outside a fixed ball, enlarging $q_0$ if needed. By (22) and the continuity estimate the Lipschitz constant of $F_n$ is at most $C M_n$. Thus a fixed-size ball about a maximizing pair has values at least $M_n/2$. On any prescribed compact set of starts Lemma 5 gives $F_{n+k}\ge c M_n$ for a fixed $k$, while $M_{n+k}\le N_k M_n$. With the lower bound on $F_1$ on compacts this yields
$$
                F_n(y,\ell)\asymp M_n\qquad(n\ge1)                 \tag{24}
$$
uniformly on each compact set of positions and unit rows.

We need the lower bound to survive concatenating two long records. On the ball of radius one in starting position, (24) and (23) give
$$
          T_p^n(\mathbf 1_B)(y,\ell)\ge cN_n\quad(n\ge1)            \tag{25}
$$
for a sufficiently large fixed ball $B$ centered at zero. Here the indicator refers to position and is extended with power $p$ in the row. Indeed the part of $F_n$ from outside $B$ at the end costs at most $\sup_{y\notin B,\ell} \phi_p(y,\ell)\, N_n$, which can be made arbitrarily small relative to $N_n$. With $B$ now fixed, prepend one step to reach the unit ball from any point in $B$ with probability uniformly positive, by full support, continuity and compactness. The weight on that step is bounded below. Since $N_n\le N_1 N_{n-1}$, (25) holds with possibly smaller $c$ on all of $B$ for $n\ge2$. The same reasoning gives $n=1$ there directly.

It follows that $c^2 N_n N_m\le N_{n+m}\le N_n N_m$. For example apply (25) to each of two successive intervals and require the endpoint of each to lie in $B$. Taking multiples of $n$ in the lower inequality gives
$$
                     e^{\lambda_p nD}\le N_n\le c^{-2}e^{\lambda_p nD}.
                                                                    \tag{26}
$$
Also $\lambda_1>0$. Indeed (16) and the iteration that follows it apply directly on arbitrarily long intervals of the returning model, starting at a nonzero vorticity component. This yields exponential growth of $M_n$ for $p=1$. Jensen yields $\lambda_p\ge p\lambda_1$.

### 6.2. The leading eigenfunction and strict separation

Let $A_p=e^{-\lambda_p D}T_p$. On bounded measurable functions with the supremum norm there are a bounded continuous $h_p>0$ and a finite positive measure $\nu_p$ of full support, with $\nu_p(h_p)=1$, such that
$$
          \|A_p^n f-h_p\nu_p(f)\|_\infty
                           \le C e^{-\alpha n}\|f\|_\infty        \tag{27}
$$
for some $\alpha>0$.

To see this, take locally uniformly convergent Cesàro means along a subsequence of $A_p^n\mathbf 1$. Boundedness and equicontinuity follow from (26) and (22) with the continuity estimate. The limit $h_p$ is positive on every compact set by (23)–(24), and $A_p h_p=h_p$ by bounded convergence and telescoping. Normalize it to have supremum one. It tends to zero at spatial infinity, uniformly in direction. For any fixed $k$, $h_p\le A_p^k\mathbf 1$ and the latter tends to $e^{-kD(\lambda_p+p)}$ at infinity by the escape argument used for $G_1$. Let $k\to\infty$.

The kernel $\mathcal P f=h_p^{-1} A_p(h_p f)$ is Markov. With $V=1/h_p$,
$$
             \mathcal P V\le q_1 V+C_1,\qquad q_1<1,
$$
since $A_p\mathbf 1<q_1$ at large radius for a suitable $q_1$. Sublevel sets of $V$ are compact. Apply [Hairer and Mattingly, Assumptions 1–2 and Theorem 1.2](https://arxiv.org/abs/0810.2777) to a fixed power $\mathcal P^k$. Its drift constants can be taken to be $q_1^k,C_1/(1-q_1)$. Choose the sublevel threshold larger than $2C_1/(1-q_1)^2$ before choosing $k$. For all sufficiently large $k$, Lemma 5 supplies the required common probability lower bound there, since $h_p$ is bounded above and bounded away from zero on the chosen compact. Thus $\mathcal P^k$ converges exponentially in the $V$-weighted supremum norm to its invariant probability $\pi$, with $\pi(V)<\infty$. The probability is also invariant for $\mathcal P$ by uniqueness. The intermediate powers are bounded in the weighted norm by the drift inequality. Every open set is reached from a ball of positive $\pi$-measure in sufficiently many steps, by Lemma 5, so $\pi$ has full support. Conjugation gives (27) with $\nu_p(f)=\pi(f/h_p)$.

For $b>p$ Jensen gives, on unit rows,
$$
                 T_b(h_p^{b/p})\ \ge\
                      e^{(b/p)\lambda_p D} h_p^{b/p}.             \tag{28}
$$
It is strict. The one-step variable $|L_D|^p h_p(R^{-1}Y_D,L_D R/|L_D|)$ has positive mean but can be arbitrarily small with positive probability by sending the final position far out, since one-step row stretch is bounded. Integrating (28) against $\nu_b$ proves (8).

Finally the map $p\mapsto T_p$ is analytic in operator norm on the common space of bounded measurable functions. In (17) the only dependence is the exponential of $p\log|L_D|$ with bounded logarithm. By (27) the leading eigenvalue is simple and isolated, with all remaining spectrum in a strictly smaller disk. For clarity, take the resolvent on a small circle about the leading eigenvalue and on a smaller-radius circle about zero enclosing the rest of the spectrum. For sufficiently small parameter changes, Neumann series on the contours give analytic contour projections, whose ranks on the first circle stay one by norm continuity. Spectra remain inside these two regions by the same estimate on the bounded remaining closed region and the uniform operator bound at infinity. Applying the first projection to the old eigenfunction and a fixed nonvanishing functional gives the new eigenvalue by a ratio of analytic functions. Taking its logarithm proves the asserted analyticity.

## 7. Why the exponents survive tracking

Use the clock of (7) with $\tau=0$ a fixed earlier date. For the actual flow define $f_0$ by continuing (13) from that date to the fixed $s$ and taking the $p$th absolute moment of the terminal scalar (14). For $s=T-r_*$ this is just the actual $\phi_p$ at zero. It is bounded, and its $p$th root is a seminorm in the starting row. At clock $-nD$, use coordinates $(R^n y,\ell R^{-n})$. These restore the model phase to zero. Let $f_n$ in these coordinates be the corresponding moment continuing to $s$, multiplied by $e^{-\lambda_p nD}$. It has the same seminorm property.

In these frames the actual step from $-nD$ to $-(n-1)D$ differs from (17) only by the change of field. By (7), (11) and the second continuity bound of §6,
$$
 f_n=A_p f_{n-1}+e_n,\qquad
                   \|e_n\|_\infty\le C e^{-\beta n}\|f_{n-1}\|_\infty
                                                                    \tag{29}
$$
for some $\beta>0$. Finitely many early physical periods are harmless. The frame change at the end of each period is exactly the rotation in (17). No approximation of a long trajectory by a single coupled path is used.

The powers of $A_p$ are uniformly bounded. Iterating (29) and using the finite product $\prod_{j\ge1}(1+C'e^{-\beta j})$ bounds all $\|f_n\|_\infty$. Thus (27) in
$$
                  f_n=A_p^n f_0+\sum_{j=1}^n A_p^{n-j} e_j
$$
gives $f_n=a_p h_p+O(e^{-\beta' n})$ uniformly for any $0<\beta'<\min(\alpha,\beta)$, where $a_p=\nu_p(f_0)+\sum_{j\ge1}\nu_p(e_j)$.

We check strict positivity since a signed perturbation estimate alone would not give it. Stop first at $-jD$ with $j$ large and fixed, using the actual terminal function $|\ell\Omega(-jD,y)|^p$ in its restored frame. It differs from $\phi_p$ by $O(e^{-\beta j})$. With normalization only for the $n-j$ periods used, the result differs from $A_p^{n-j}\phi_p$ uniformly by $O(e^{-\beta j})$, by the same bounded power and product estimates. The latter model quantity has a uniform positive lower bound on a fixed compact set of starts for $n>j$ by (23)–(26). Choose $j$ first so that the error is smaller than half that bound. Continuing to $s$ can only increase the unnormalized absolute moment by Jensen for (14). Thus $f_n$ has a positive lower bound on that compact set, with the additional fixed factor $e^{-\lambda_p jD}$. This proves $a_p>0$.

For the initial fractional period $-\theta$ to zero in the restored frame let $T_p[-\theta,0]$ use the model (13) without rotation at the end, evaluating the terminal row by degree-$p$ homogeneity. Then
$$
                    H_{p,\theta}= e^{-\lambda_p\theta}
                                      T_p[-\theta,0]h_p .         \tag{30}
$$
The continuity estimate for a change of field applies uniformly over $0\le\theta\le D$ on the bounded seminorm powers $f_n$. It uses no shift of the initial position. Inserting the limit of $f_n$ proves (10), since exponential error in $n$ is a positive power of $r$. The functions in (30) are positive and jointly continuous by continuous dependence and bounded convergence. Rotating a full period from $[-D,0]$ to $[0,D]$ and using $A_p h_p=h_p$ gives the stated endpoint relation. This completes the proof.

## 8. Comparison and limits

The stochastic representation, optimal proposal for a single signed integral and connection between sampling error and the second moment are standard. The point of Theorem 1 is the forced growth of the **absolute first moment relative to the signed mean**, even with arbitrary changes of path law. This uses a restriction on whole families of controlled directions, stronger than a large norm on some stretching paths. A large second moment alone cannot give the conclusion.

The computations of [Eyink et al.](https://doi.org/10.1017/jfm.2020.491) and the [adjoint alternative](https://doi.org/10.1017/jfm.2025.134) concern regular, wall-bounded flows over long backward times. Our hypothesis is about an unforced whole-space equation at finite time. We have no theorem that the measured events in those papers are near a mathematical singularity, nor that the exponents here are the rates in their experiments. For an elementary strain comparison, [Michael, Theorem 11.1, (104)](https://doi.org/10.5281/zenodo.22774250) states the sufficient pointwise condition $(T-t)\sup_x\lambda_{\max}(S)\le1-\epsilon$. We refer only to that conditional estimate. Equation (6) gives a strict lower gap in a logarithmic **average** under (3).

Moment growth of random matrix products and its relation to positive operators are well established. For example [Vanneste](https://arxiv.org/abs/0911.2161) discusses generalized Lyapunov exponents and numerical resampling. [Baxendale, Theorems 3.2–3.4](https://arxiv.org/abs/2507.16092) proves leading eigenvalue and analyticity results for autonomous diffusions under hypoellipticity, a positivity condition and growth bounds. Even ignoring the periodic clock, positivity on all open sets at every positive time as in that paper's Assumption (P) is unavailable for the row dynamics here. The angular speed is bounded. We instead proved local movement of the row direction and a compact-set lower bound over sufficiently many periods. The strict gap in (8) uses spatial escape and the nonzero growing signal. These are moment rates. They are not asserted to be ordinary almost-sure Lyapunov exponents of fluid particles.

The constants of the sampling lower bound in (5) are not effective numerical thresholds. Equations (17) and (19) define the sharper exponents from a given recurring motion without solving the flow backward from a singular time. We did not compute those exponents for the reported collapse construction. No claim is made about the endpoint $q=\infty$ of (3), about the existence of singularities, or about the cost of determining vorticity by other algorithms.

## 9. Independent finite checks

Run `python3 check.py` using the standard library. We give an exact calibration in which the two sources of high variance can be changed independently. These smooth fields on an unbounded domain have linear strain at infinity and infinite kinetic energy. They test the formula and its interpretation, outside the hypotheses of the singularity theorems.

In cylindrical coordinates $(\rho,\vartheta,z)$ set $d=\rho^2/4$. Use $u_\rho=-\rho/2$, $u_z=z$, and respectively
$$
 \begin{array}{c|c|c}
 &u_\vartheta&\omega_z\\ \hline
 {\rm I} & (\rho/2)e^{-t-d}&e^{-t}(1-d)e^{-d}\\
 {\rm II}&2(1-e^{-d})/\rho&e^{-d}
 \end{array}
$$
with the smooth extension at $\rho=0$. Both are exact viscous flows. Their only vorticity component is the displayed one and it satisfies
$\partial_t\omega_z=d\partial_{dd}\omega_z+(1+d)\partial_d\omega_z+\omega_z$.
Integrating the vorticity equation in radius gives the swirl equation by regularity at zero. The pressure derivatives are $P_z=-z$ and $P_\rho=-\rho/4+u_\vartheta^2/\rho$.

Observe the axial component on axis, tracing to time zero. Put $b=e^t>1$. The axial row acquires exactly factor $b$. The squared terminal radius divided by four has the law of $(b-1)E$ for $E$ exponential of mean one. Indeed the backward planar motion has outward linear drift plus pure rotation at a rate depending on radius and time. Undoing this rotation by a time-dependent orthogonal frame of finite variation leaves Brownian noise by orthogonal invariance and the linear drift. The resulting terminal coordinate variances are $2(b-1)$. In I the path value is $b(1-d)e^{-d}$, hence direct integration gives
$$
   \mathbb E Z=b^{-1},\quad
   \mathbb E |Z|=\frac{1+2(b-1)e^{-b/(b-1)}}{b},\quad
   \mathbb E Z^2=\frac{b^2(2b^2-2b+1)}{(2b-1)^3}.
$$
Consequently $V_{\rm ord}\sim b^3/4$ while $V_{\rm best}\sim 4b^2/e^2$. In II the path value is $b e^{-d}$, with mean one and second moment $b^2/(2b-1)$. Here ordinary variance diverges and optimal variance is **zero**. This illustrates why establishing cancellation is essential.

At 24 stretch factors up to 64 the code integrates all three moments in both columns and independently solves the second-moment radial equation. The latter uses the same radial differential operator as above with zero-order coefficient two and initial value the squared vorticity. The form $e^{-c d}(d_0+d_1d+d_2d^2)$ closes under this equation when $c'=c-c^2$. All relative discrepancies were below $2\cdot10^{-9}$. This is a numerical consistency check.

For a separate check of directional movement, take the periodic Beltrami velocity $(\sin z+\cos y,\sin x+\cos z,\sin y+\cos x)$ at one instant. On the 64 points of the quarter-period grid the gradient $A$ occurs with both signs. The program checks all 81 second moments of its entries in exact arithmetic. Thus for any unit row $\ell$ and perpendicular unit column $v$ the grid mean of $(\ell A v)^2$ equals $\tfrac12\sum_i(1-\ell_i^2)v_i^2\ge1/4$. The last inequality follows by expanding $\sum_{i<j}(\ell_i v_j+\ell_j v_i)^2\ge0$. Symmetry then gives a tangent support value at least $1/2$ in every direction, as a finite example of (20). Unlike the column test this field involves noncommuting gradient matrices. Reversing the two gradient factors changed the scalar result in 406 of 500 product tests.

Nine Lean proofs check algebraic parts of the sampling comparison, horizontal convexity, window gain and iteration, moment bounds and the finite examples. They do not verify the stochastic representation, the compactness and control arguments, the spectral analysis or the external hypotheses.

## 10. How rare are the paths that carry the absolute signal?

Here is a further consequence of the period analysis. It distinguishes the cost of reaching the important paths from the cost of their signs. Work under (7) and (4). With $r=T-t$ put
$$
   X_r=|rZ|,\quad H=\log(1/r),\qquad
   \frac{d\mathbb Q_*}{d\mathbb P}=\frac{X_r}{\mathbb E X_r}.
$$
The law $\mathbb Q_*$ is the ideal proposal in (2). Define $d_*=\lambda'_1-\lambda_1$, with derivative from the right. Then
$$
  0<d_*<\lambda_2-2\lambda_1,\qquad
  \lim_{r\downarrow0} \frac{D_{\rm KL}(\mathbb Q_*\Vert\mathbb P)}{H}=d_* .
                                                                    \tag{31}
$$
Here relative entropy is the expectation under the proposal of the log density ratio. For each fixed $0<a<1$,
$$
       \inf_{\mathbb Q_*(E)\ge a} \mathbb P(E)
                       = r^{d_*+o(1)}.                             \tag{32}
$$
The infimum is over measurable path events for each observation. Thus the most concentrated fixed fraction of absolute weight occupies a vanishing fraction of ordinary paths. Its exponent is strictly smaller than the exponent of the variance ratio in (9). The estimates below are uniform over the measurements in (4).

### Strict convexity and a left neighborhood of one

For $1\le p<b$ and $0<\theta<1$ put $q=\theta p+(1-\theta)b$. Hölder gives
$$
 T_q(h_p^\theta h_b^{1-\theta})\le
 e^{D(\theta\lambda_p+(1-\theta)\lambda_b)}
          h_p^\theta h_b^{1-\theta}.
$$
If $\lambda_q=\theta\lambda_p+(1-\theta)\lambda_b$, integration against $\nu_q$ forces equality everywhere by continuity and full support. Equality in Hölder implies, for every initial state $(y,\ell)$,
$$
 |L_D|^{b-p}
 \frac{h_b}{h_p}\left(R^{-1}Y_D,\frac{L_D R}{|L_D|}\right)
   =e^{D(\lambda_b-\lambda_p)}\frac{h_b(y,\ell)}{h_p(y,\ell)} .
$$
Continuity and full support extend this to every continuous position path. Choose the initial position $y=0$. Travel rapidly to a distant point, stay there, and return rapidly to zero, which is fixed by the frame rotation. In the limit of negligible travel duration and vanishing gradient at that point, $L_D=e^{-D}\ell$ and $Y_D=0$. The identity would multiply $h_b(0,\ell)/h_p(0,\ell)$ by $e^{D(\lambda_b-\lambda_p+b-p)}>1$ on replacing $\ell$ by $\ell R$. Iteration contradicts the bounded ratio at fixed position on the sphere. Hence $\lambda$ is strictly convex on $[1,\infty)$.

The isolated simple eigenvalue at one also gives a real analytic branch $\lambda(q)$ on an open interval about one by the contour argument of §6, with $\lambda(q)=\lambda_q$ to the right. On a sufficiently small interval the eigenvalue is positive and strictly larger in modulus than the rest of the spectrum. The limit of $e^{-nD\lambda(q)}T_q^n$ in operator norm is a positive rank-one projection. This follows from the decomposition by the two contours, with the smaller contour contributing an exponentially decreasing remainder. In particular $\lambda(q)$ is the limiting log norm per period divided by $D$, and is convex by Hölder on row moments and passage to this limit.

For $q<1$ sufficiently close to one, evaluate that projection at a fixed state to get a positive left eigenfunctional $\mu_q$. It depends continuously on $q$ and at one is a positive multiple of $\nu_1$. Thus $\mu_q$ gives positive weight to the indicator of a fixed compact ball times the sphere with nonempty interior. Jensen gives
$$
                   T_q h_1^q < e^{qD\lambda_1} h_1^q
$$
at every state, with strict inequality because the one-step variable used in (28) has positive mean and can be arbitrarily small. For fixed $q$ the gap has a positive minimum on that compact set by continuity. Applying $\mu_q$ proves $\lambda(q)<q\lambda_1$. The slope from $q$ to one is therefore greater than $\lambda_1$. The derivative at one is at least that slope, and by strict convexity to the right is strictly less than $\lambda_2-\lambda_1$. This proves the strict inequalities in (31).

### Concentration under the best proposal

For fixed $q$ in this left neighborhood the upper estimate
$$
                        \mathbb E X_r^q\le C_q r^{-\lambda(q)}
                                                                    \tag{33}
$$
continues to hold for the actual flow. To check the change from §7, bound the absolute terminal scalar by a constant times row length. For normalized expectations $f$ of the $q$th power of a transported row length the inequality
$$
         |f(y,h)-f(y,h')|\le \|f\|_\infty |h-h'|^q
$$
follows from $|u^q-v^q|\le|u-v|^q$ for $u,v\ge0$ and linearity of the row propagator. Here the norm of $f$ is over unit rows. The same argument works for the terminal row paired with bounded vorticity. The one-period field comparison in §6 therefore costs $O(\delta^q)\|f\|_\infty$, still summable over the periods by (7). Normalizing with $\lambda(q)$, the bounded powers and product estimate of (29) apply unchanged. One bounded fractional period suffices at the start. This proves (33) without any lower estimate for fractional moments. For $q>1$ we have (33) from (9).

Under $\mathbb Q_*$ the event $X_r=0$ is null. For $z$ positive or negative and small,
$$
 \mathbb E_{\mathbb Q_*}
    \exp\!\big[z(\log X_r-H\lambda'_1)\big]
    \le C_z\exp\!\big[H(\lambda(1+z)-\lambda_1-z\lambda'_1)\big].
$$
This uses (33) and the lower bound of (9) at one. The last parenthesis is $O(z^2)$. For any $\epsilon>0$ choose $z$ of either sign sufficiently small relative to $\epsilon$. The two exponential tail bounds imply that $\log X_r/H$ converges to $\lambda'_1$ in probability and in mean absolute deviation under $\mathbb Q_*$. Indeed beyond deviation $\epsilon$ each tail is bounded by $C_z e^{-|z|H u/2}$ at deviation $u\ge\epsilon$. Subtracting $\log\mathbb E X_r/H=\lambda_1+O(H^{-1})$ proves the entropy limit.

Finally let $B_r$ be the event that the log density ratio divided by $H$ differs from $d_*$ by at most $\epsilon$. Its proposal probability tends to one. Its ordinary probability is at most $e^{-H(d_*-\epsilon)}$, while any event of proposal mass at least $a$ intersects it in ordinary probability at least $(a-o(1))e^{-H(d_*+\epsilon)}$. Letting $\epsilon$ tend to zero proves (32). This is a statement about changing the probabilities of the paths in (1). It places no restriction on algorithms that change the representation itself.

### A finite calibration of (31)–(32)

The separate program `challenge.py` uses a two-state path law started in state zero. The transition rows are $(18,2)/20$ and $(9,11)/20$. Each visit to state zero multiplies the signal by one. Each visit to state one multiplies it by $4$ or $-4$ with probabilities $5/8$ and $3/8$. The conditional multiplier mean is one. The transfer matrix for absolute moments multiplies the second column of the transition matrix by $4^q$. With $\lambda(q)$ the logarithm of its larger eigenvalue, the predicted entropy rate is $0.42935$ and the moment gap is $0.49646$ per step. The calculation counts paths by visits in integer arithmetic, checking raw signs independently through eight steps. At 1,024 steps the relative entropy per step is $0.42947$ and the negative log of the least ordinary mass for half of the tilted law, divided by the number of steps, is $0.43365$ with uniform tie breaking. This example tests the distinction between the exponents. These numbers do not estimate the exponents of a fluid.
