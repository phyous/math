## Abstract

Can particles that repel one another and cannot pass in a single file produce arbitrarily noisy currents? Gu and Zhang conjectured an upper limit $\coth(A/2)$ on the long-time variance rate divided by the mean current at chemical affinity $A>0$. A homogeneous seven-site chain with a strictly decreasing positive pair potential violates it. Even with **both the affinity and a nonzero mean current fixed**, and a common rate law with fixed time units, the noise is unbounded. The effect occurs because a conducting cycle and a blocked configuration have comparable stationary weights and communicate very slowly. An open set of fixed potential shapes suffices for divergence at fixed affinity. For an explicit family we find the prefactor, the crossover all the way to linear response and the current statistics on the time scale of opening the blockage. At affinity $2$ one finite example gives more than $75{,}000$ times the conjectured upper limit.

## 1. What is being tested?

Write $Z_t$ for net particle transfer to the right up to time $t$, and set
$$
 J=\lim_{t\to\infty}t^{-1}\mathbb E Z_t,\qquad
 V=2D=\lim_{t\to\infty}t^{-1}\operatorname{Var} Z_t,\qquad
 F=V/J.
$$
In [Gu and Zhang, *Upper Bounded Current Fluctuations in One-Dimensional Driven Transport Systems*](https://arxiv.org/abs/2412.14293v3), Eq. (1), the conjecture for $A=\beta(\mu_L-\mu_R)>0$ is
$$
 F\le \coth(A/2).
 \tag{1}
$$
Two independent Poisson streams at forward to backward rate ratio $e^A$ give equality. The proposed direction of the inequality reflects the expectation that repulsion and the inability to pass suppress fluctuations. See §§1–2 and 6 of that paper and [Gu, Eq. (64) and the end of §4](https://arxiv.org/abs/2412.14385v2) for a discussion including diffusion and reaction.

We test the broad conjecture in a classical, isothermal, reversible-at-zero-bias lattice gas. The pair interaction depends only on distance. There is one conserved particle species in the bulk, no internal state, no extra gate and no drive apart from the reservoirs. Our result leaves intact the quantum ballistic calculation and the ordinary symmetric exclusion calculation in §§3–4 of Gu and Zhang. Their particular charged channel of §5 has a different electrostatic energy and occupancy rule.

### Model

Set $\beta=1$ and use sites $1,\ldots,7$ in order from left to right. In a configuration $x$, site $i$ has occupancy $n_i\in\{0,1\}$. The only jumps exchange adjacent unequal occupancies or flip the occupancy of an end site through its adjacent reservoir. With $N=\sum_i n_i$ let
$$
 G(x)=\sum_{i<j} U_{j-i} n_i n_j-\bar\mu N,\qquad
 \mu_L=\bar\mu+A/2,\quad \mu_R=\bar\mu-A/2.
$$
Here $U_i$ is the repulsion at separation $i$. For a jump $x\to y$, let $d_{xy}$ be half the number entering the chain from the left reservoir minus half the number entering from the right, counting exits negatively at each end. Thus a left entry and a right exit each have $d=1/2$, and interior jumps have $d=0$. Take $Z_t$ to be the sum of these marks. By conservation it differs from the count at any one bond by a bounded endpoint term. All long-time rates here are unchanged by that term.

Every allowed jump uses the same function of its energy cost after chemical work,
$$
 k_{xy}=\psi(G(y)-G(x)-A d_{xy}),\qquad
 \psi(u)=u/(e^u-1),\quad \psi(0)=1 .
 \tag{2}
$$
This is the rate function of Gu and Zhang, Eq. (19), with the energy cost and contacts of our model. In particular
$$
 \log(k_{xy}/k_{yx})=G(x)-G(y)+A d_{xy}.
$$
The finite chain is irreducible since any state can be emptied by shifting particles toward an end and all moves reverse. Denote its unique stationary law by $\pi$.

### Three conclusions

1. At any fixed $A>0$, with $U_i$ and $\bar\mu$ in fixed proportions multiplied by an energy scale $T$, an open set of shapes gives $F$ growing at least exponentially in $T$. This conclusion even allows other local rate laws.
2. With $U_i=T\mathbf1_{\{i\le 2\}}+c(7-i)$ and $\bar\mu=2T$, any fixed $c>0$ gives $J$ approaching a positive limit and $F\sim C(A,c)e^T/T$. Varying $c$ in a compact positive interval can hold $J$ **exactly** fixed as $T$ grows.
3. For each fixed $c>0$ and each $A_*>0$, one sufficiently large $T$ violates (1) simultaneously for **every** $0<A\le A_*$. Equality in the limiting linear response relation holds at each finite $T$. The excess becomes order one on the shrinking affinity scale $\sqrt{T e^{-T}}$.

Throughout, $T$ denotes energy in thermal units. Temperature is fixed.

## 2. Two components at the bottom of the energy landscape

Let
$$
 h(x)=6+\sum_{j-i\in\{1,2\}} n_i n_j-2N .
$$
There are 15 states at the minimum $0$. The state $f=1001001$ is isolated among them. The other 14 form a connected graph $C$ with a single cycle. Here is the cycle in the positive direction, with the last row followed by the first. The right column lists any tree branch outwards from the cycle at that row.

| Cycle | Branches |
|:--|:--|
| 1100110 | |
| 1100101 | 1101001 to 1011001 |
| 1100011 | |
| 1010011 | 1001011 to 1001101 |
| 0110011 | |
| 1110011 | |
| 1101011 | 1101101 and 1011011, separately |
| 1100111 | |

The fifth step is a left entry and the eighth a right exit. The net mark is one. All four internal moves out of $f$ lead to level one. Only two of these intermediates have another ground neighbor. Write $s=+1$ for the left and $s=-1$ for the right. The paths are

| $s$ | $f$ | $y_s$ at level one | $u_s$ in $C$ |
|:--|:--|:--|:--|
| $+1$ | 1001001 | 0101001 | 1101001 |
| $-1$ | 1001001 | 1001010 | 1001011 |

The other two intermediates have $f$ as their sole ground neighbor. Both end removals from $f$ go to level two.

One more finite fact will be useful. Every state at positive height has a route of at most six steps to height zero, choosing a strictly downhill step whenever one exists and a same-level step otherwise. To reproduce the enumeration, visit the 128 bit strings, flipping each end bit and swapping each adjacent unequal pair to make the neighbor lists. The counts by increasing height from zero through six are $15,46,33,26,7,0,1$. Start with the zero set and repeat the following update six times in parallel. Add a state with a lower neighbor if any lower neighbor is in the old set. Add a state without a lower neighbor if any same-level neighbor is in the old set. The resulting set has size 128. The accompanying kernel computation checks the finite assertions with an explicit decreasing rank for these paths.

## 3. An open set of fixed shapes with no upper bound

**Theorem 1.** Fix $A>0$, $U_i=T v_i$ and $\bar\mu=T m$. Suppose
$$
 P=\max_x |6+G(x)/T-h(x)|<1/6.
$$
For (2) and large $T$ there is a constant $K>0$ independent of $T$ such that
$$
 F\ \ge\ K\,e^{(1-6P)T}/T .
 \tag{3}
$$
For instance $v_i=\mathbf1_{\{i\le2\}}+(7-i)/1000$, $m=2$ gives $P=91/1000$. The shape is strictly decreasing, positive, and has a neighborhood with these properties and $P<1/6$.

**Proof.** The stationary tree formula compares $\pi$ to the Gibbs law. Given trees directed into root $x$, reverse the unique path from $y$ to $x$ to obtain trees into $y$. This is a bijection. The ratio of weights telescopes in the energies and each of at most 127 edges contributes at most $A/2$ in absolute log bias. Hence
$$
 e^{-127 A/2}\frac{e^{-G(x)}}{\sum_y e^{-G(y)}}
 \le \pi_x \le
 e^{127 A/2}\frac{e^{-G(x)}}{\sum_y e^{-G(y)}} .
 \tag{4}
$$
In particular, $\pi_f\gtrsim e^{-2PT}$. The constants in $\gtrsim$ can depend on the fixed parameters. Also every directed flux $\phi_{xy}=\pi_x k_{xy}$ along a ground edge is at least a constant times $e^{-2PT}$. Indeed $\psi(u)\ge e^{-\max(u,0)}$, so in (4) one needs only the **larger** endpoint energy, which is at most $(-6+P)T$. The minimum energy is at least $(-6-P)T$.

On the cycle the product of forward to backward flux ratios is $e^A$, so some ratio is at least $e^{A/8}$. By stationarity and (2),
$$
 AJ=\sum_{\{x,y\}}(\phi_{xy}-\phi_{yx})\log(\phi_{xy}/\phi_{yx}),
$$
summing each undirected edge once. The log stationary weights and the energies cancel because net flux has zero divergence. Each term is nonnegative, so that one edge gives $J\gtrsim e^{-2PT}$.

For the generator $L u(x)=\sum_y k_{xy}(u_y-u_x)$ solve
$$
 L u(x)= J-\sum_y k_{xy} d_{xy}.
$$
The right side has stationary mean zero. The corrected count $Z_t+u(X_t)-u(X_0)-Jt$ is a martingale. Its mean squared jumps per unit time in stationarity give
$$
 V=\sum_{x,y}\pi_x k_{xy}(d_{xy}+u_y-u_x)^2.
 \tag{5}
$$
The correction is bounded for each fixed chain, so its removal does not change the variance rate. At $f$ the sum of rates times corrected increments is $J$. Thus Cauchy–Schwarz gives
$$
 V\ge \pi_f J^2/q_f,\qquad q_x=\sum_y k_{xy}.
$$
Every exit from $f$ costs at least $(1-2P)T-A/2$. Consequently $q_f\lesssim T e^{-(1-2P)T}$ and (3) follows. $\square$

The exponential conclusion is robust to kinetics. For any positive continuous common rate function with $\psi(u)/\psi(-u)=e^{-u}$ and $\log\psi(-u)=o(u)$ as $u\to+\infty$, the same argument gives $\liminf T^{-1}\log F\ge 1-6P$. On the finite edge set, $\log k_{xy}=-\max(G(y)-G(x)-A d_{xy},0)+o(T)$. This includes Metropolis and heat-bath rates.

## 4. Sharp law at fixed affinity

Return to (2). Allow any fixed residuals $r_i$ in
$$
 U_i=T\mathbf1_{\{i\le2\}}+r_i,\quad
 \bar\mu=2T,\quad R(x)=\sum_{i<j}r_{j-i}n_i n_j,\quad
 \epsilon=T e^{-T}.
$$
Then $G=T(h-6)+R$. We will usually use $r_i=c(7-i)$ for $c>0$.

Restrict the chain to $C$, deleting every edge that leaves it. Rates inside $C$ are independent of $T$. Write $\nu$ for its stationary distribution and $j=j(A)$ for its mean current. The entropy argument gives $j>0$ for $A>0$. Define
$$
 a=\frac12\sum_{s=\pm1} e^{R(f)-R(y_s)},\qquad
 b=b(A)=\frac12\sum_{s=\pm1}
 \nu_{u_s} e^{R(u_s)-R(y_s)-sA/2},\qquad
 \rho=a+b,\quad p=a/\rho .
 \tag{6}
$$
The factor $1/2$ in each term is the limiting probability that a visit to the indicated intermediate takes the process across to the other component.

Let $\Psi_T(A,z)=\lim_{t\to\infty}t^{-1}\log\mathbb E e^{z Z_t}$ for real $z$. It is the largest real eigenvalue of the tilted row generator $Q$, with off-diagonal entries $k_{xy} e^{z d_{xy}}$ and unchanged diagonals $-q_x$. In fact the marked transition kernels solve the matrix evolution with generator $Q$, and its exponential is strictly positive at positive times. The simple leading eigenvalue is analytic locally and the other modes decay relatively fast for each fixed chain, giving $\partial_z\Psi_T(A,0)=J$ and $\partial_z^2\Psi_T(A,0)=V$. Define $\Psi_C$ in the same way for the restriction to $C$.

**Theorem 2.** Uniformly on compact real $A,w$ sets,
$$
 \frac{\Psi_T(A,\epsilon w)}{\epsilon}
 =\lambda_{\max}
 \begin{pmatrix}
 -a&a\\ b&-b+jw
 \end{pmatrix}
 +O(1/T).
 \tag{7}
$$
Here $\lambda_{\max}$ is the larger eigenvalue. The estimate holds also after any fixed number of derivatives in $A,w$. In particular
$$
 J=pj+O(1/T),\qquad
 \epsilon V=\frac{2p(1-p)}{\rho}j^2+O(1/T),\qquad
 \epsilon F=\frac{2b j}{\rho^2}+O(1/T)\quad(A>0\text{ fixed}).
 \tag{8}
$$
For fixed $A>0$ and fixed sufficiently small real $z$ the limit instead is
$$
 \lim_{T\to\infty}\Psi_T(A,z)=\max(0,\Psi_C(A,z)).
$$
It has a corner at $z=0$. All estimates are locally uniform in the residuals.

### Proof of Theorem 2

**Excursions out of the ground set.** Use the ordering $f,C,E$, where $E$ consists of the positive-height states. Remove from the ground rows every upward jump, including its contribution to the diagonal. Then
$$
 Q=Q^0+\epsilon B,\qquad
 Q^0=
 \begin{pmatrix}
 0&0&0\\
 0&Q_C&0\\
 P_f&P_C&D
 \end{pmatrix},
 \qquad P_E=(P_f\ P_C).
$$
The only nonzero rows of $B$ are ground rows. For each such jump to level one,
$$
 k_{xy}/\epsilon=e^{R(x)-R(y)+A d_{xy}}(1+O(1/T)).
 \tag{9}
$$
For a jump to a higher level the quotient is exponentially small. Thus $B$ is bounded. These estimates persist for complex $A$ near any fixed real $A$ and $z$ near zero. The singularity of $\psi$ at zero is removable and the other poles stay away.

We need a bound uniform in $T$ on the elimination of $E$. At the base real affinity and zero tilt each excited row has total rate bounded below by a positive constant. Downhill rates are of order $T$ and same-level rates are of order one. Each step of a route from §2 therefore has transition probability bounded below in the embedded jump chain. The substochastic jump matrix on $E$ has sixth power with row sums at most $1-\eta$, for some $\eta>0$ independent of large $T$.

Consequently for some $\gamma>0$,
$$
 (vI-D)^{-1}\quad\text{and}\quad H(v)=(vI-D)^{-1}P_E
 \quad\text{are uniformly bounded for }\operatorname{Re} v\ge-\gamma
 \tag{10}
$$
in sufficiently small complex neighborhoods of the base parameters. To see this, divide each row by $v+q_x(A)$. The absolute values of the normalized off-diagonals within $E$ are bounded by those of the base jump matrix plus an arbitrarily small constant. Indeed the rate perturbations relative to the base row total are uniformly small by (2), the lower bound on that total and the uphill and downhill estimates. Also $|v+q_x(A)|$ is bounded below by a factor arbitrarily close to one times that base total if $\gamma$ and the neighborhood are small. Thus the absolute matrix still has sixth power with norm below one in the maximum row-sum norm. Sum the geometric series, noting that the normalized right sides for both expressions in (10) are bounded.

At a level-one neighbor $y$ of a ground state and bounded $v$ in (10), the row of $H(v)$ has the simpler form
$$
 H_y(v)=\frac{1}{|S_y|}\sum_{x\in S_y} e_x^{\mathsf T}
       +O(1/T+|z|),\qquad
 S_y=\{x\text{ adjacent to } y\mid h(x)=0\}.
 \tag{11}
$$
Here $e_x$ denotes a ground coordinate. All downhill jumps from $y$ have rate $T+O(1)$ and land in $S_y$. The diagonal before division is $|S_y|T+O(1)$, and the remaining terms involve bounded rates times bounded rows. This proves (11) directly from the row equation.

**The two slow eigenvalues.** At zero tilt, $Q_C$ has simple eigenvalue zero and its other eigenvalues have strictly negative real parts. Shrinking the neighborhoods and $\gamma$, a fixed small circle about zero encloses just $0,\Psi_C(A,z)$ in $Q^0$, and all other eigenvalues have real part below $-\gamma$. On and outside this circle in the half-plane of (10), the block triangular resolvent of $Q^0$ is bounded by (10) and the fixed-size ground resolvent. A Neumann series therefore gives the same separation for $Q$ and an $O(\epsilon)$ difference between the two contour spectral projections. Multiplicity inside the circle is two, including when the unperturbed eigenvalues agree.

Let $U$ consist of two right columns of $Q^0$. On the ground set these are the indicator of $f$ and the leading right eigenvector of $Q_C$, extended by zero at $f$. Normalize the latter analytically so it is constant one on $C$ at $z=0$. Below the ground rows extend each column with $H(v)$ applied to its ground values at its own eigenvalue $v$. Let $L_*$ be the dual left rows, supported on $f$ and $C$, so $L_*U=I$. The second row on $C$ is $\nu$ at zero tilt. These matrices are bounded and analytic. If $\Pi$ is the two-dimensional projection for $Q$, the basis
$$
 U'=\Pi U(L_*\Pi U)^{-1}=U+O(\epsilon)
$$
has $L_*U'=I$. Hence the *exact* matrix on this invariant subspace is
$$
 M=L_* Q U'
   =\operatorname{diag}(0,\Psi_C(A,z))+\epsilon L_* B U'.
 \tag{12}
$$
The identity uses $L_*Q^0=\operatorname{diag}(0,\Psi_C)L_*$, so no error is multiplied by a large downhill rate.

For $z\to0$,
$$
 L_* B U'=
 \begin{pmatrix}
 -a&a\\ b&-b
 \end{pmatrix}+O(1/T+|z|).
 \tag{13}
$$
Indeed (9) and (11) send mass between the two ground components only at the two shared intermediates. Returning to the same component cancels the corresponding diagonal loss. Going from $u_s$ to $y_s$ is a reservoir exit with $d=-s/2$. Averaging these openings over $\nu$ gives (6). The other upward jumps contribute only to the error.

Put $z=\epsilon w$ and divide (12) by $\epsilon$. Since $\Psi_C(A,z)=jz+O(z^2)$ this gives the matrix in (7) up to $O(1/T)$. Its leading eigenvalue is simple on real parameters, with discriminant $(b-a-jw)^2+4ab>0$. The eigenvalue estimate therefore holds analytically on small complex neighborhoods, giving the derivative claims by Cauchy's formula and compactness. Differentiating the quadratic
$$
 \lambda^2+(\rho-jw)\lambda-a j w=0
$$
at zero gives (8). For fixed small $z$, (12) has an $O(\epsilon)$ perturbation of its diagonal limit. The leading eigenvalue thus converges to the stated maximum. The derivative of $\Psi_C$ at zero is strictly positive for $A>0$. $\square$

### Holding the mean exactly fixed

Fix $A>0$ and write $J_\infty(c)=pj$ at $r_i=c(7-i)$. For each target $0<J_*<J_\infty(0)$, there exist $0<c_1<c_2<\infty$ such that every sufficiently large $T$ admits $c_T\in[c_1,c_2]$ with
$$
 J=J_*,\qquad F\ge K_* e^T/T,\qquad K_*>0 .
$$
To prove this, $J_\infty$ is continuous and positive for finite $c$. It tends to zero at infinity. Indeed the tree comparison on $C$ implies that any cycle state with $R$ above its minimum by a positive multiple of $c$ has exponentially small probability. For example $R(1110011)=38c$ while $R(1100011)=20c$. All rates on $C$ are $O(1+c)$. The net current along each directed cycle edge is $j$, since the tree branches carry zero net flux and the cycle mark is one. The outgoing flux of that rare state bounds $j$ from above. Choose $c_1,c_2$ bracketing $J_*$ in limiting mean. The same bracketing holds for large $T$ by (8), and continuity gives $c_T$. The limiting coefficient of $\epsilon F$ in (8) has a positive minimum on this interval.

Thus no finite bound from $A$ and $J$ alone can hold even at fixed size and with the clock in (2) unchanged.

## 5. Linear response and a shrinking window

For both the full and active chains the pressure has the symmetries
$$
 \Psi(A,z)=\Psi(A,-A-z)=\Psi(-A,-z).
$$
The first follows by transposing the tilt at $-A-z$ and conjugating by the diagonal with entries $e^{G(x)}$ on the left and its inverse on the right. The second follows by reflecting the sites. Thus $J$ is odd and $V$ even in $A$. Expansion of $\Psi(A,-A)=0$ at the origin gives $V(0)=2J'(0)$, with the analogous identity on $C$. Put $\chi=j'(0)$. Then
$$
 \chi=\left(\sum_{x\to y\ {\rm on\ cycle}}
       \frac{1}{\nu_x(0) k_{xy}(0)}\right)^{-1}>0 .
$$
Indeed the cycle log flux ratios sum to $A$. At equilibrium each derivative of a log ratio equals the common net flux derivative divided by that edge's equilibrium flux.

**Theorem 3.** With subscript 0 denoting $A=0$, uniformly as $A\to0^+$ and $T\to\infty$,
$$
 F\tanh(A/2)=1+
 \left(\frac{b_0\chi}{\rho_0^2}+O(A^2+1/T)\right)
 \frac{A^2}{\epsilon}.
 \tag{14}
$$

**Proof.** The analyticity in (7) controls the remainder even when $A^2\ll\epsilon$. Under reflection $b$ and $p$ are even. Subtracting the zero-bias values in (8) and using the differentiated error estimates gives
$$
 \begin{aligned}
 \epsilon[V(A)-V(0)] &=
 \frac{2p_0(1-p_0)}{\rho_0}\chi^2 A^2+
 O(A^4+A^2/T),\\
 J(A)&=J'(0)A+O(A^3),\qquad
 J'(0)=p_0\chi+O(1/T).
 \end{aligned}
$$
The contribution $V(0)\tanh(A/2)/J(A)$ is $1+O(A^2)$ by the exact response identity. Substitution gives (14), absorbing $O(\epsilon)$ into $O(1/T)$ in the coefficient. $\square$

The leading coefficient is strictly positive. This proves simultaneous violation for all sufficiently small positive biases at large $T$, however fast the bias vanishes. On any remaining compact subinterval of $(0,A_*]$, (8) is uniform with a positive leading coefficient. In the flat case $r_i=0$ one has $a=1$, $b_0=1/14$ and $\chi=1/112$, so the coefficient in (14) is $1/1800$.

## 6. How long would one have to watch?

The variance rate takes a long-time limit first. It matters that the time needed to see repeated transitions between blocked and active configurations diverges.

**Theorem 4.** Start in stationarity. Let $\mathcal T_\tau$ be the time in the active state up to time $\tau$ in a stationary two-state Markov chain with opening rate $a$ and closing rate $b$. Let $W$ be an independent standard Brownian motion. The following limits hold in finite-dimensional distributions and joint moments.

* For fixed $A$, with $b=b(A)$,
$$
 \epsilon Z_{\tau/\epsilon}\ \Longrightarrow\ j(A)\mathcal T_\tau .
$$
* For $A=\alpha\sqrt\epsilon$ with fixed real $\alpha$, use $b=b_0$. Then
$$
 \sqrt\epsilon\, Z_{\tau/\epsilon}
 \ \Longrightarrow\
 \chi\alpha\mathcal T_\tau+\sqrt{2\chi}\,W(\mathcal T_\tau).
 \tag{15}
$$

**Proof.** Joint moment generating functions for increments on successive intervals of lengths $\tau_i/\epsilon$ are products of the corresponding tilted exponentials between the stationary row and the column of ones. Take fixed positive $\tau_i$ and a bounded complex mark parameter $w_i$ near zero for each. In the first case $z_i=\epsilon w_i$. The reduced matrices $M_i/\epsilon$ converge as in (7). In the second case $z_i=\sqrt\epsilon\,w_i$. Analyticity, the response identity and $\Psi_C(A,0)=0$ give
$$
 \Psi_C(A,z)=\chi z(A+z)+O((|A|+|z|)^3).
$$
Equations (12)–(13) now give the zero-bias two-state generator plus $\chi w_i(\alpha+w_i)$ on the active diagonal.

For clarity, the fast part of each exponential tends to zero uniformly. The complementary projection is bounded, the restriction has norm $O(T)$ and its spectrum has real parts below $-\gamma$. On an orthonormal Schur basis, successively integrating the strictly upper triangular terms bounds the exponential by $K(1+Tt)^{128}e^{-\gamma t}$ at $t\ge0$. This vanishes at $t=\tau_i/\epsilon$. The slow part equals
$$
 U'_i\exp(\tau_i M_i/\epsilon)L_{*,i}\Pi_i.
$$
For consecutive factors $L_{*,i}\Pi_i U'_{i+1}\to I$, and the last left coordinate map sends the ones column to a vector tending to $(1,1)^{\mathsf T}$. Indeed $U'$ differs from $U$ by $O(\epsilon)$, and (10) and analytic dependence give $U(z_i)-U(0)=o(1)$ uniformly. The corresponding left maps differ from $L_*$ at zero by $o(1)$. At zero tilt $U'(0)$ sends $(1,1)^{\mathsf T}$ exactly to the constant column, since that column is in the slow subspace and $L_*$ sends it to $(1,1)^{\mathsf T}$. Thus the initial stationary row times $U'(0)$ is a normalized left null vector of $M(0)/\epsilon$. It tends to the stationary row of the limiting two-state chain.

These products give the stated generating functions by conditioning on the active occupation in each interval. Locally uniform complex convergence also gives joint moments. $\square$

In particular define $F_t=\operatorname{Var}Z_t/\mathbb E Z_t$. At $A=\alpha\sqrt\epsilon$ with $\alpha>0$, (15) gives
$$
 \lim_{T\to\infty} F_{\tau/\epsilon}\tanh(A/2)
 =1+\frac{\alpha^2 b_0\chi}{\rho_0^2}
 \left(1-\frac{1-e^{-\rho_0\tau}}{\rho_0\tau}\right).
$$
Indeed the stationary active indicator has covariance $p_0(1-p_0)e^{-\rho_0|s|}$ at lag $s$. Integrating it twice gives the variance of $\mathcal T_\tau$. A short observation on this scale can miss most of the excess.

## 7. Finite checks and limits of the conclusion

The following are rounded computations with $A=2$, $c=1/20$. The ratio in the last column is to the conjectured limit.

| Energy scale $T$ | Mean current $J$ | Noise $F$ | $F\tanh(1)$ |
|---:|---:|---:|---:|
| 10 | 0.01222223 | 8.80581 | 6.70645 |
| 12 | 0.01215177 | 50.89090 | 38.75821 |
| 16 | 0.01212597 | 2168.564 | 1651.566 |
| 20 | 0.01211614 | 98626.85 | 75113.64 |
| 24 | 0.01210946 | 4622477 | 3520451 |
| 32 | 0.01210068 | $1.07589\times10^{10}$ | $8.19388\times10^9$ |

Equation (8) gives $J_\infty\approx0.0120696188$ and $\lim\epsilon F\approx0.00505613638$. At $T=96$ the scaled noise is within $5.5\%$ of its limit. Increasing $c$ to $1/5$ gives $J_\infty\approx0.0010968876$. These two positive slopes bracket a target current $0.01$. At much lower affinity $A=0.001$, $c=1/20$ and $T=24$, the ratio to the conjecture lies between $2.0020$ and $2.0021$.

Run `uv run check.py` to solve the full stationary and Poisson equations in 480-bit real ball arithmetic, with the pinned Python dependency in the script. The code checks positivity, the finite geometry, (5), the separate restricted-chain prediction, the fixed-shape example of Theorem 1 and a shrinking-bias test. In the latter, $r_i=0$ and $A=40\sqrt\epsilon$ give a predicted limiting ratio $17/9$, compared with $1.84313$ at $T=96$. The finite calculations avoid resolving long waiting times in simulation. From the repository root run `lean formal/Current.lean` with Lean 4.37.1 to check the exact ground states and edges, the four one-step level-one escapes of the isolated state and the descent ranks. The spectral and stochastic arguments are mathematical proofs outside Lean.

Run `uv run challenge.py` for a second calculation. At $A=2$, $c=1/20$, $T=20,40,80$ and $w=-8,2,25$ it bounds the left side of (7) within $1\%$ of the two-state prediction in all nine cases. It counts crossings of one interior bond, which changes the integrated mark by a bounded endpoint term. For a trial scaled pressure $r$, solve
$$
 (\epsilon r I-Q)v=\epsilon\mathbf1 .
$$
A strictly positive $v$ gives an upper bound on the scaled pressure and a strictly negative $v$ gives a lower bound, by multiplying by the positive leading left eigenvector. The test checks all coordinates using interval arithmetic.

### Relation to earlier noise mechanisms

Enhanced noise and switching between current sectors have substantial precedent. [Sverdlov, Kaplan, Korotkov and Likharev, p. 2](https://arxiv.org/abs/cond-mat/0009477) distinguish a two-dimensional soliton avalanche mechanism from the one-dimensional array where the carriers in question cannot pass. [Aghassi, Thielmann, Hettler and Schön, pp. 1 and 3](https://arxiv.org/abs/cond-mat/0505345) find strongly enhanced noise in interacting chains of quantum dots with coherent hopping, correlated levels and switching between current channels. [Rudge and Kosov, §II](https://arxiv.org/abs/1909.07052v2) model telegraphic switching directly in a transport master equation. Our contribution is to derive the switch and its quantitative effect on (1) from distance-dependent repulsion and unmodified local rates in a homogeneous classical file. The fast and slow time scales arise in the same 128-state Markov process. They coexist with exact fluctuation symmetry.

The potential here has a pronounced shoulder spanning two sites. It is decreasing but need not be convex in separation. The theorem does not address a requirement of convexity, a specified screened Coulomb law or a thermodynamic limit. It concerns an upper limit using only the affinity and mean and permits arbitrarily large energy barriers. A bound using kinetic, spectral or energy information could detect precisely the slow opening that causes the excess. No experimental transport data enter the conclusion.
