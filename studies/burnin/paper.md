## Abstract

The unadjusted Langevin algorithm can stay far from equilibrium long after its most obvious initial error has disappeared. A recent conjecture predicts an abrupt drop in total variation from every deterministic start when the condition number is little-oh of log dimension. We prove this for the dense random ridge model used to illustrate the conjecture, for arbitrary products of one-dimensional potentials, and for a class of interacting potentials with radial symmetries. In the random ridge model we give a logarithmic lower bound even with an exact start at the mode. The proof bounds the stationary covariance from below by tracking the effect of past Gaussian noise through a product of noncommuting contractions. Two other arguments cover cases where this test has no power. One uses total positivity at three initial points, the other order of radii and persistence of direction. For heterogeneous curvature bounds on the latter classes we give a necessary and sufficient condition for a guarantee uniform in the choice of potential and starting point.

## Why starting near the answer can obscure a transition

How many early steps of a sampler must we discard? A bound on the rate of forgetting a starting point gives a safe upper estimate. It need not say whether one can safely stop far earlier. With many coordinates, individually small discrepancies can keep the joint law almost perfectly distinguishable from equilibrium. Starting at a mode can remove the mean discrepancy while leaving such a discrepancy in the spread.

Let $V$ be a twice continuously differentiable function on $\mathbb R^d$ and put
$$
 \alpha I\preceq \nabla^2 V\preceq\beta I,\qquad
 0<h\le 1/(2\beta),\qquad 0<\alpha\le\beta.
$$
For independent standard normal vectors $\xi_j$ set
$$
 F(x)=x-h\nabla V(x),\qquad
 X_{j+1}=F(X_j)+\sqrt{2h}\,\xi_{j+1},\qquad X_0=x.
$$
Write $\mu_t^x$ for its law at step $t$ and $\nu$ for the unique invariant law. Our question concerns $\nu$. It can differ from the distribution of density proportional to $e^{-V}$. We use
$$
 b=1-h\alpha,\qquad G=\frac{2h}{1-b^2},\qquad
 \kappa=\frac{\beta}{\alpha}.
$$
All of these can depend on dimension. Since $F$ is $b$-Lipschitz, coupling with common noises contracts the quadratic Wasserstein distance $W_2$ by $b$. Completeness gives existence, uniqueness and convergence among laws with finite second moments. Coupling fixed starts to an arbitrary invariant start and using almost sure contraction gives uniqueness among all probability laws.

Let $t_q$ be the first step when $\mathrm{TV}(\mu_t^x,\nu)\le q$, using total variation in $[0,1]$. Cutoff means that $t_\epsilon/t_{1-\epsilon}\to1$ for every fixed $0<\epsilon<1/2$, with a positive mixing time. We will have $t_{1-\epsilon}\to\infty$. [Papagiannouli, Romito and Settecasi](https://arxiv.org/abs/2612.45645v1), abbreviated PRS, proved in Theorem 3.3 that
$$
  t_\epsilon-t_{1-\epsilon}
       \le \left\lceil \frac{3\log(1/\epsilon)}{\alpha h}\right\rceil .
                                                               \tag{1}
$$
Thus we seek a lower bound on $t_{1-\epsilon}$ in units of $1/(\alpha h)$. PRS establish cutoff for general potentials as $\kappa\to1$ and for Gaussian targets under $\kappa=o(\log d)$, with a sharper spectral characterization at the mode. Their Conjecture 5.1 asks for the latter sufficient condition for general potentials and deterministic starts. A comparison of the widest possible transient with the narrowest possible equilibrium can lose its force as soon as $\kappa$ is bounded away from one.

Here are the three mechanisms we will use.

- Partial derivatives with respect to old innovations retain a large projection on directions where the **mean stationary Hessian** is near its floor. These directions can be a vanishing fraction of the space. A random square array of ridge directions has enough of them to force an order $\log d$ lower bound in relaxation units for fixed condition number.
- Even if the mean and variance from one scalar start appear close to equilibrium, the curve of the first two moments as a function of the start has quantitative convexity. This separates the fixed start from a stationary mixture of starts, uniformly over asymmetric scalar potentials.
- In a class of coupled systems the noise preserves order in block lengths. Starting at the center then leaves a measurable deficit in length. A reflection argument handles starts too far away for the first comparison to work.

The second and third mechanisms give a sharp guarantee for heterogeneous bounds. None requires a lower limit on the step size. We do not resolve the conjecture for all smooth strongly convex potentials.

## Common estimates

We use the following two estimates throughout. First, for every unit vector $v$,
$$
 \operatorname{Var}_{\mu_t^x}(v^\top X)\le G(1-b^{2t}),
 \qquad \operatorname{Var}_\nu(v^\top X)\le G .
                                                               \tag{2}
$$
Second, writing $w=W_2(\mu_t^x,\nu)$, we have
$$
 1-\mathrm{TV}(\mu_t^x,\nu)\le \exp(-w^2/(8G)).                 \tag{3}
$$

Indeed, the map from the full standard Gaussian input to $X_t$ has squared Lipschitz constant at most $2h\sum_{j<t} b^{2j}$. Gaussian Poincaré gives (2), with the stationary case by convergence in $W_2$. For (3), any such image law $\rho$ satisfies $W_2^2(\tau,\rho)\le2G D(\tau\Vert\rho)$ by [Talagrand's Gaussian transportation inequality](https://doi.org/10.1007/BF02249265). To see the transfer, lift the density of $\tau$ relative to $\rho$ back along the map. The lift has the same relative entropy $D$, and transport distances contract by at most the Lipschitz factor upon projection.

Compare two deterministic-start laws at possibly different times. If they overlap in positive mass $m$, the normalized common part has density bounded by $1/m$ relative to each. Applying this transport estimate twice and using the triangle inequality gives squared distance at most $8G\log(1/m)$. Zero overlap causes no problem. Send the second time to infinity. Convergence also holds in total variation, since after one step the total variation distance between two laws is at most $b/(2\sqrt{2h})$ times their preceding $W_2$ distance. This follows by coupling initial points and applying Pinsker's inequality to the two Gaussian updates. As $m=1-\mathrm{TV}$, we obtain (3). The use of the common part is closely related to [Pedrotti and Salez, §2.1](https://arxiv.org/abs/2509.08560), who use a transport-variance inequality, and to the window argument of PRS.

## A stationary covariance bound in selected directions

**Theorem 1.** Write $H=\mathbb E_\nu\nabla^2 V$ and let $\lambda_i$ be its eigenvalues. Then
$$
 \operatorname{Cov}_\nu(X)
 \succeq G\left[I-\frac{4b}{1+b}\frac{H-\alpha I}{\alpha}\right].
                                                               \tag{4}
$$
In particular, with $z_+=\max(z,0)$,
$$
 \begin{aligned}
 S_t&=\sum_{i=1}^d\left(b^{2t}-2\frac{\lambda_i-\alpha}{\alpha}\right)_+^2,\\
 W_2^2(\mu_t^x,\nu)&\ge G S_t/4,\qquad
 \mathrm{TV}(\mu_t^x,\nu)\ge1-\exp(-S_t/32).
 \end{aligned}                                                 \tag{5}
$$
The same tests hold if $H$ is replaced by any upper bound in positive semidefinite order. Thus if for every fixed $s>0$ the number of eigenvalues at most $(1+s)\alpha$ tends to infinity, cutoff holds at every deterministic start, with no restriction on $\kappa$.

*Proof.* First consider an arbitrary deterministic sequence $0\preceq M_j\preceq I$. Starting with a unit vector $v=w_0$, put $w_j=(I-M_j)w_{j-1}$. We need a bound that never assumes these factors share eigenvectors. Set $D=1-v^\top w_k\ge0$. Then
$$
 \sum_{j=1}^k w_{j-1}^\top M_jw_{j-1}
 \le 1-\|w_k\|^2\le 2D.
$$
The first step uses $M_j^2\preceq M_j$, the second uses $\|v-w_k\|^2\ge0$. Telescoping the displacement and applying Cauchy–Schwarz gives
$$
 D^2=\left(\sum_{j=1}^k v^\top M_jw_{j-1}\right)^2
 \le 2D \sum_{j=1}^k v^\top M_jv .
$$
Hence $D\le2\sum_j v^\top M_jv$, including $D=0$.

Now start the chain with law $\nu$, independently of the next $n$ noises. At any state $z$ we can write
$$
 DF(z)=b(I-M(z)),\qquad M(z)=\frac h b(\nabla^2 V(z)-\alpha I).
$$
These matrices $M(z)$ satisfy the preceding assumptions. Gaussian integration by parts against the innovation $k$ steps before the last one yields
$$
 \mathbb E\!\left[(v^\top X_n)(v^\top \xi_{n-k})\right]
     =\sqrt{2h}\, b^k q_k,\qquad 0\le k<n ,
$$
where $q_k$ is the expected projection $v^\top w_k$ for the chronological product starting at $X_{n-k}$. The derivatives are bounded, so integration by parts is valid. Each of the $k$ Hessians has the same marginal law. The pathwise estimate gives
$$
 1-q_k\le 2k(h/b)v^\top(H-\alpha I)v,\qquad
 q_k^2\ge 1-2(1-q_k).
$$
The random variables $v^\top\xi_{n-k}$ are orthonormal in mean square and have zero mean. Their projections account for at least $2h\sum_{k<n} b^{2k}q_k^2$ of the variance. Let $n$ tend to infinity and sum the geometric series and its first moment. The relative loss is at most
$$
 4\frac h b\,\frac{b^2}{1-b^2}\,v^\top(H-\alpha I)v,
$$
which proves (4).

In any coupling, the mean squared discrepancy on one axis is at least the squared difference of the standard deviations on that axis. By (2) their sum is at most $2\sqrt G$. Apply (4) and (2) on an orthonormal eigenbasis, divide positive variance differences by $2\sqrt G$, square and add. This gives (5) by (3). For fixed $L>0$ and $t=\lfloor L/(\alpha h)\rfloor$, $b^{2t}\ge e^{-4L}$ since $\alpha h\le1/2$. Take $s=e^{-4L}/4$ and apply the counting hypothesis. Now (1) gives cutoff. $\square$

A refinement will sometimes help with finite-dimensional estimates. Set $\theta=h(\beta-\alpha)/b\le1/2$. The matrices here satisfy $M_j^2\preceq\theta M_j$. Thus the bound on the sum of the $M_j$ forms at $w_{j-1}$ improves to $2D/(2-\theta)$, and every ensuing relative loss improves by the factor $1/(2-\theta)$. One may use $4b/[(1+b)(2-\theta)]$ in (4) and in place of the two multiplying the eigenvalue gap in (5). For fixed curvature bounds this coefficient tends to one as $h\downarrow0$. We use the simpler version in the examples.

For example, even the quadratic potential with just one slow coordinate and all other curvatures twice as large need not pass this test. This is a sufficient condition, aimed at models with many nearly slow directions.

## The dense random example

Consider independent uniform unit vectors $u_i$ in dimension $d$, $1\le i\le d$, and stack the rows $u_i^\top$ into $U$. For any offsets $a_i$ and $0\le\phi_i''\le1$ continuous, set
$$
 V(x)=\tfrac12\|x\|^2+c\sum_{i=1}^d \phi_i(u_i^\top x-a_i),
 \qquad c=\frac{\kappa-1}{\|U\|_{\mathrm{op}}^2}.
                                                               \tag{6}
$$
This includes exactly the log-cosh ridge family of PRS, Appendix E.4, with $\phi(z)=\frac14\log\cosh(2z)$. The directions need not be orthogonal. We can take $\alpha=1,\ \beta=\kappa$.

**Theorem 2.** Let $\kappa=\kappa_d\ge1$ be deterministic. If $\kappa=o(d^2)$, with probability tending to one over the directions, simultaneously for all choices in (6), all deterministic starts, all $0<h\le 1/(2\kappa)$ and $0<\epsilon<1/2$,
$$
 (-\log(1-h))\, t_{1-\epsilon}
 \ \ge\ \tfrac15 \log(d/\sqrt{\kappa})-C_\epsilon,              \tag{7}
$$
where one can take $C_\epsilon=\tfrac12\log(1024+\sqrt{256\log(1/\epsilon)})$. In particular the window divided by the location tends to zero in probability. For $\kappa=o(\log d)$ the conclusion holds almost surely along the sequence. At a minimizer and fixed condition number this proves order $\log d$ in units of $1/h$, using PRS Theorem 3.8 for the upper bound.

*Proof.* We include the random matrix argument to specify the shrinking spectral interval, since convergence of a global spectral distribution alone would not give (7). Let $A$ have independent $N(0,1/d)$ entries, so normalizing its rows gives $U$. Put $S=A^\top A$, and for $y>0$ set
$$
 R=(S+y^2I)^{-1},\qquad f_y=\frac{y^2}{d}\operatorname{tr}R.
$$
For $y\to0$ and $dy\to\infty$ we claim $f_y/y\to1$ in mean square.

To see this, write $m=\mathbb E f_y$. For the row $a_i^\top$ of $A$ use $R_i=(S-a_i a_i^\top+y^2I)^{-1}$. The rank-one inverse formula gives
$$
 f_y=\frac1d\sum_i\frac{1}{1+a_i^\top R_i a_i},
 \qquad 0\le\operatorname{tr}(R_i-R)\le y^{-2}.
$$
Indeed the trace difference is $a_i^\top R_i^2a_i/(1+a_i^\top R_i a_i)$. By independence and Jensen's inequality,
$$
 m\ge\frac{1}{1+m/y^2+1/(dy^2)}.
$$
Thus $\liminf m/y\ge1$, by solving the quadratic inequality.

For the reverse estimate, Gaussian integration by parts in $\operatorname{tr}SR=\sum_{ij} A_{ij}(AR)_{ij}$ uses
$$
 \partial_{A_{ij}}(AR)_{ij}
    =(1-(ARA^\top)_{ii})R_{jj}-(AR)_{ij}^2 .
$$
Summing and dividing by $d^2$, including the factor from the entry variance, gives
$$
 1-m=\mathbb E(f_y^2)/y^2-\mathbb E\operatorname{tr}(SR^2)/d^2,
 \qquad \mathbb E f_y^2\le y^2+m/d.
$$
Here $SR^2\preceq R$. Since $m^2\le\mathbb E f_y^2$, these inequalities prove the claim.

Take $y=d^{-1/5}\kappa^{-2/5}$. Under the hypothesis, $dy\to\infty$. With probability tending to one $f_y\ge y/2$ and $f_{16y}\le32y$. For an eigenvalue $\lambda\ge256 y^2$ its contribution to $f_y$ is at most $2/256$ times its contribution to $f_{16y}$. At least $dy/4$ eigenvalues of $S$ are therefore at most $256y^2$. For $\kappa=o(\log d)$ the two trace bounds hold eventually almost surely. Replacement of a row changes $f_y$ by at most $1/d$ by the same rank-one formula, so bounded differences give failure probability at most $4e^{-c_0dy^2}$ for some absolute $c_0>0$ and large $d$. This is summable.

The minimum squared row norm of $A$ is eventually at least $1/2$ almost surely by a chi-square tail bound and a union bound. On this event $U^\top U\preceq 2S$, while $\|U\|_{\mathrm{op}}\ge1$ by the identity $\operatorname{tr}(U^\top U)=d$. Thus
$$
 H\preceq I+c U^\top U\preceq I+2\kappa S.
$$
In (5) at least $dy/4$ terms are bounded from below by $(b^{2t}-1024\kappa y^2)_+^2$. Whenever
$$
 b^{2t}\ge(1024+\sqrt{256\log(1/\epsilon)})\kappa y^2,
$$
we have $S_t\ge64\log(1/\epsilon)$ because $d\kappa^2 y^5=1$. Total variation is then strictly greater than $1-\epsilon$. Using $\kappa y^2=(d/\sqrt\kappa)^{-2/5}$ gives (7). Finally $h\le-\log(1-h)\le2h$, so (1) applies. $\square$

This proof works conditionally on the directions, hence also for data-dependent offsets and starts after they are fixed. The exponent $1/5$ in (7) is a lower bound. We have no matching constant. The proof uses the square design. A tall Gaussian design such as the separate $2d$-row logistic experiment in PRS can have a positive lower spectral edge, and our deduction from (6) does not cover it.

## A different guarantee from local curvature bounds

Consider an orthogonal decomposition into sectors of dimensions $k_j$ summing to $d$, with additive potentials across sectors. The Hessian on sector $j$ lies between $\alpha I$ and $\beta_j I$ where $\beta=\max_j\beta_j$. Allow either of the following within each sector.

1. A single coordinate with arbitrary potential subject to the stated bounds.
2. Split the sector further into vector blocks of any positive dimensions, and allow translations of their origins. In the resulting coordinates write $r_i=\|u_i\|$ for the block lengths. The potential is $\phi(r_1,\ldots,r_m)$ with $\partial_{i\ell}\phi\le0$ for $i\ne\ell$ on the positive orthant. Smoothness at faces means that the potential in the original Cartesian coordinates is $C^2$.

The second case includes all radial potentials subject to the curvature bounds. For a coupled example, add to $\alpha\|u\|^2/2$ any sum of terms
$$
 \lambda_A\sqrt{1+\sum_{i\in A}\|u_i\|^2},
 \qquad \lambda_A\ge0 .
$$
The sets $A$ may overlap. Each summand is convex with Hessian bounded above by $\lambda_A$ times projection onto its blocks. The mixed derivatives in the radii have the required sign. The whole space may be a single sector.

Set
$$
 p_j=1-h\beta_j,\qquad \ell_j=\frac{2h}{1-p_j^2},\qquad
 R_j(t)=\frac{\ell_j}{G}\left(\frac{p_j^3}{b}\right)^t.
$$

**Theorem 3.** For either class and every deterministic start,
$$
 W_2^2(\mu_t^x,\nu)\ \ge\ \frac G{16}\sum_j k_j R_j(t)^2,\qquad
 1-\mathrm{TV}(\mu_t^x,\nu)
 \ \le\ \exp\left(-\frac1{128}\sum_j k_j R_j(t)^2\right).
                                                               \tag{8}
$$

**Theorem 4.** Prescribe the sector dimensions and curvature bounds at every $d$, allowing the internal block partitions in case 2 to vary. Every sequence of such potentials, admissible steps and deterministic starts exhibits cutoff if and only if
$$
 \text{for every fixed }C>0,\qquad
 \sum_j k_j\exp(-C\beta_j/\alpha)\longrightarrow\infty.
                                                               \tag{9}
$$
In particular, $\kappa=o(\log d)$ suffices. Even if $\kappa$ is arbitrarily large, it suffices to have a growing number of coordinates in sectors with bounded ratios. Conversely, failure of (9) means that some choices lack cutoff. It says nothing decisive about one specified nonlinear potential.

### The scalar calculation

Drop the sector subscript and suppose first that $k=1$. The number $p=1-h\beta_j$ satisfies $1/2\le p\le F'(x)\le b<1$. In one coordinate we have
$$
 \operatorname{Var}_\nu X\ge\ell.
$$
Indeed, take two independent stationary inputs. Their squared separation after applying $F$ is at least $p^2$ times the original, and a fresh innovation adds $2h$ to the variance.

Write $m_t(x)=\mathbb E_x X_t$ and $s_t(x)=\mathbb E_x X_t^2$. For $x_1<x_2<x_3$ put
$$
 \Delta(x)=\prod_{i<j}(x_j-x_i),\qquad
 D_t(x)=\det [1,m_t(x_i),s_t(x_i)]_{i=1}^3,
$$
where the three displayed entries specify each row. We claim
$$
 D_t(x)\ \ge\ p^{3t}\Delta(x).                                 \tag{10}
$$
The determinant starts at $\Delta(x)$. If $K(x,y)$ is the Gaussian transition density, then
$$
 D_{t+1}(x)=\int_{y_1<y_2<y_3}
       \det[K(x_i,y_j)]\, D_t(y)\,dy_1dy_2dy_3 .
$$
This follows by integrating the three rows independently and sorting the variables with their signs. The kernel determinant is positive. Up to positive row and column factors it equals the determinant of $\exp(F(x_i)y_j/(2h))$. Dividing out the first row leaves columns $(1,z_j,z_j^q)^\top$ with $0<z_1<z_2<z_3$ and $q=(F(x_3)-F(x_1))/(F(x_2)-F(x_1))>1$. Strict convexity proves the sign. Applying the same integral to $\Delta(y)$ gives exactly $\Delta(F(x))$, since each row becomes $(1,F(x_i),F(x_i)^2+2h)$. The three differences give a factor at least $p^3$. This proves (10) by induction. The positive kernel and Vandermonde determinant belong to the classical theory of [total positivity](https://doi.org/10.1016/0022-247X(60)90020-2). The point of taking three starts is to control a centered second moment even for an asymmetric drift.

Fix $x$, suppress $t$, and take the starts $x,x+\varepsilon,y$. For $y<x$ this is a cyclic permutation of increasing order. Divide (10) by $\varepsilon>0$ and let $\varepsilon\downarrow0$ to get
$$
 m'(x)(s(y)-s(x))-s'(x)(m(y)-m(x))
 \ \ge\ p^{3t}(y-x)^2 .                                       \tag{11}
$$
This also holds at $y=x$. Indeed the pathwise derivative $B=\partial X_t/\partial x$ lies in $[p^t,b^t]$, so differentiation under the expectation is justified by finite second moments and local domination. Then $m'=\mathbb E B$ and $s'=2\mathbb E(X_t B)$.

Define the center $z=s'/(2m')$ and weight $w=m'/b^t\in(0,1]$. Integrating (11) in $y$ against $\nu$ and using stationarity gives
$$
 w\big(\mathbb E_\nu(X-z)^2-\mathbb E_x(X_t-z)^2\big)
       \ge (p^3/b)^t\ell=G R(t).                              \tag{12}
$$
The weight controls the possible displacement of the tangent center. In fact,
$$
 \begin{aligned}
 \mathbb E_x(X_t-z)^2
 &=\operatorname{Var}_x X_t+
     \frac{\operatorname{Cov}_x(X_t,B)^2}{(m')^2}\\
 &\le\operatorname{Var}_x X_t\,\frac{\mathbb E_x B^2}{(m')^2}
 \le G/w,
 \end{aligned}
$$
since $B^2\le b^t B$. Taking the difference of the two weighted root mean squares in (12) gives
$$
 W_2(\mu_t^x,\nu)\ge \sqrt G\big(\sqrt{1+R(t)}-1\big)
             \ge \sqrt G\, R(t)/3 .
$$
Here the reverse triangle inequality applies in any coupling, $\sqrt w\le1$, and $0\le R(t)\le1$. This handles any offset from the mode, including a point chosen to match the stationary mean after $t$ steps.

### Coupled lengths

In the second case, let $k$ be the dimension of the sector. In its translated coordinates the noiseless step keeps each direction, with new length
$$
 f_i(r)=r_i-h\partial_i\phi(r).
$$
The function $f_i$ vanishes when $r_i=0$ by symmetry. Its own partial derivative is at least $p$, and its other partial derivatives are nonnegative. These facts extend the resulting monotonicity inequalities to the faces by continuity. In particular for $r\ge s$ coordinatewise,
$$
 f_i(r)\ge p r_i,\qquad
 f_i(r)^2-f_i(s)^2\ge p^2(r_i^2-s_i^2).
$$
After the noise, each conditional length is stochastically increasing in its input length. To see this, align the input with the first axis. Conditional on the other squared noises, the claim reduces to monotonicity of $|a+\sqrt{2h}Z|$ in distribution for $a\ge0$, obtained by differentiating the Gaussian probability of a centered interval. The noises in distinct blocks are independent. We can therefore use common uniform variables for the respective quantiles to preserve order of lengths from two ordered starts.

Compare the zero start with a stationary start in this coupling. The noise adds the same conditional expected squared length in each copy. The expected squared norm gap is thus at least $p^{2t}\mathbb E_\nu\|X\|^2$. By the preceding lower bound on $f_i$, stationarity gives $\mathbb E_\nu\|X\|^2\ge k\ell$. By symmetry the stationary mean is zero, so (2) gives the upper bound $kG$. Taking square roots yields
$$
 W_2(\mu_t^0,\nu)\ge A_t:=p^{2t}k\ell/(2\sqrt{kG}).
$$

A second estimate controls the mean from nonzero starts. For each block there exists a scalar $g_{i,t}(r)\ge p^t$ such that
$$
 \mathbb E_x X_{t,i}=g_{i,t}(r)x_i.
$$
Indeed rotations give the form (assign $p^t$ on a zero block), and time zero starts with coefficient one. For induction, condition first on $Y=F(x)+\sqrt{2h}\xi$. The contribution $p^t\mathbb E_x Y_i$ has length at least $p^{t+1}r_i$ in the original direction when $r_i>0$. The residual coefficient $g_{i,t}(\|Y_1\|,\ldots,\|Y_m\|)-p^t$ is nonnegative and unchanged by reflection across the plane perpendicular to $x_i$ through the origin in block $i$. In each reflected pair the Gaussian density is larger on the forward side. The residual expected projection is therefore nonnegative. This proves the induction, and $\|\mathbb E_x X_t\|\ge p^t\|x\|$.

If $b^t\|x\|\le A_t/2$, common noises and the triangle inequality give $W_2(\mu_t^x,\nu)\ge A_t/2$. Otherwise the mean gives at least $(p/b)^t A_t/2$. In both cases the result is at least $\sqrt{kG}R(t)/4$.

If the sector consists of a single radial block, there is a stronger estimate. The conditional expected squared length has increments bounded above by $b^2$ times the increment in squared input length, by $f'\le b$ and $f(0)=0$. Ordered coupling from zero and $x$ now bounds their squared-moment difference by $b^{2t}\|x\|^2$. When this is at most $p^{2t}k\ell/2$, at least half the original squared-moment deficit remains and the difference of root mean squares is at least $p^{2t}k\ell/(4\sqrt{kG})$. Otherwise the mean has norm at least $(p^2/b)^t\sqrt{k\ell/2}$. Thus in either case (8) allows $R(t)=(\ell/G)p^{2t}$ on this sector. The argument uses only one radius for this improvement.

Finally any full coupling induces couplings on the sectors. Squared distances add, so (8) follows from the two estimates and (3). $\square$

### Proof of Theorem 4

For $t=\lfloor L/(\alpha h)\rfloor$, $L>0$ fixed, use $p_j\ge e^{-2h\beta_j}$ and $\ell_j/G=(\alpha/\beta_j)(1+b)/(1+p_j)\ge\alpha/\beta_j$. It follows that
$$
 R_j(t)^2\ \ge\ \exp\big(-(12L+2)\beta_j/\alpha\big).
$$
Thus (9) forces total variation to tend to one at every such time. Use (1) to conclude. The stated special case follows from $d e^{-C\kappa}\to\infty$.

For the converse suppose the sum is bounded by $K$ along a subsequence at some $C>0$. Then $\beta/\alpha\to\infty$ there, so $\alpha h\to0$ for every admissible choice of steps. Take a centered quadratic potential with one curvature $\alpha$ and all others equal to their sector ceilings, and start at zero. This is admissible since the inner blocks may all be scalar. This obstruction is Gaussian, as in PRS §4. For curvature $\lambda$, the variance at time $t$ divided by its stationary value is $1-v_\lambda$, where $v_\lambda=(1-h\lambda)^{2t}$. At $t=\lceil L/(\alpha h)\rceil$ with $L$ large, $v_\lambda\le e^{-2L\lambda/\alpha}\le1/2$. The Gaussian entropy formula and $-v-\log(1-v)\le v^2$ on this interval give
$$
 2D(\mu_t^0\Vert\nu)\le\sum_\lambda v_\lambda^2
 \le e^{-4L}+K e^{-(4L-C)}\qquad(4L\ge C).
$$
Choose a fixed $L$ for which total variation is below $1/2$ by Pinsker. At $2t$ the remaining deficit on the slow coordinate tends to $e^{-4L}>0$. The probability of lying within one stationary standard deviation of the center still differs by a fixed positive amount in the limit. Choose $0<\epsilon<1/2$ smaller than that limiting difference. Then $t_{1-\epsilon}\le t$ and $t_\epsilon>2t$ along the subsequence for large $d$, excluding cutoff. $\square$

### Stability under perturbations

The bounds also permit some interactions that destroy both additivity and reflection symmetry. Let $V_0$ be a benchmark with the same $\alpha$ and admissible step, and let $V$ satisfy the original curvature and step assumptions. Write $E_i$ for the root mean square of $\|\nabla V-\nabla V_0\|$ under the benchmark law from $x$ at time $i$, and $E_\infty$ under its invariant law. If $B_t$ denotes any lower bound on the benchmark $W_2$ distance, then for the actual chain
$$
 W_2(\mu_t^x,\nu)\ge B_t-h\sum_{i<t} b^{t-1-i}E_i-E_\infty/\alpha.
                                                               \tag{13}
$$
Indeed common noises for the two chains and the triangle inequality in mean square give the recursion $d_{i+1}\le b d_i+h E_i$ for their distance. At stationarity the same estimate starting with an optimal coupling gives $d_\infty\le E_\infty/\alpha$. The triangle inequality proves (13).

In particular suppose the benchmark satisfies Theorem 3 with $\max_j\beta_j/\alpha=o(\log d)$. At each fixed $L$ as above, (8) gives a distance of at least $d^{1/2-o(1)}/\sqrt\alpha$. If the gradient discrepancy is uniformly $O(\sqrt\alpha\,d^{1/2-\eta})$ for fixed $\eta>0$, then (13), (3) and (1) still give cutoff. For instance one may add $\log\cosh(\sqrt\alpha\,v_i^\top x-a_i)$ over $\lfloor d^{1-2\eta}\rfloor$ dense orthonormal directions with arbitrary shifts, for $0<\eta<1/2$. Orthogonality gives the stated gradient bound, and the added Hessian lies between zero and $\alpha I$. The step must remain admissible.

## Interpretation and tests

The four theorems concern a single question about burn-in. The tests are complementary. The square design may have no independent coordinates at all, while the scalar argument works without any flat spectral edge. For a general interacting potential whose average Hessian has a gap above the floor, all the displayed lower bounds may be uninformative. The results give no stopping rule based solely on observing a single trajectory. They also do not control discretization bias, errors in stochastic gradients or convergence to a different prescribed law.

Product-chain cutoff theory, for instance [Chen and Kumagai](https://arxiv.org/abs/1701.06665), helps explain why small discrepancies accumulate. Here the principal task is to find a quantitative discrepancy for an arbitrary start under a nonlinear step. The determinant method uses familiar ingredients from noncolliding paths, including the Vandermonde determinant as in [Katori and Tanemura](https://arxiv.org/abs/0705.2460). The new comparisons proposed here are (4), its use on the dense model, and the uniform sector estimates leading to (9). The window (1) and the Gaussian obstruction come from PRS.

### Reproducing the comparisons

The main check uses 15,625 exact six-step products of two-dimensional contractions. The largest ratio of projection loss to $\sum v^\top M_jv$ in this test is $1.09375$, so a tempting replacement of the constant two by one for general positive contractions fails. This test concerns the matrix lemma alone.

For a second check, set $h=0.1$ and $F(x)=0.7x-0.2\log\cosh(x)+0.18$. Propagating the Gaussian kernel itself on $[-32,12]$ with spacings $1/24$ and $1/40$ gives stationary mean $0.44815108$ and variance $0.33949001$ to the digits shown. The two runs check (12) at 34 initial points for each of ten time horizons, including the point chosen to match the stationary mean. This point is approximately $0.40600127$ at one step and $0.32367616$ at ten steps. The corresponding variance deficits are $0.13949001$ and $0.00013196$.

Finally with one square Gaussian array at each of five dimensions and unit row normalization, the replay evaluates (5) using the uniform Hessian upper bound $I+c U^\top U$ for (6), with $\kappa=5$ and $h=0.1$. At step five, the resulting $S_t$ values are about $1.0544,2.1749,4.2248,8.6764,17.5852$ in dimensions $64,128,256,512,1024$ respectively. This is a lower bound calculation from a design, not an estimate obtained by sampling chains. These numerical checks use floating point without interval enclosures. Lean verifies finite algebraic steps, including summing $4v^\top Mw\le4v^\top Mv+w^\top Mw$ over a path to obtain the projection estimate. The analytic and probability arguments are on paper.
