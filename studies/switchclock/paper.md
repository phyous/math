## Abstract

Can feedback improve a classical clock if the controller sees the order of jumps but never their times? Miller and Erker showed that it cannot for symmetric choices of the two transition rates and asked about other control sets. Two classical bits suffice for a positive answer. Fix the upward rate at one, allow each downward rate in $[1,10]$ and give every jump the same weight. Feedback achieves a precision rate $351/140$, exceeding the best constant policy $1+\sqrt2$ even with its weights optimized. We also allow the fixed rates a stronger comparison, with full memory for choosing the weights. An exact convex minimization gives the best feedback at every array size $G$. For ranges $[1,5G]$ the deficit from $2G$ is asymptotic to $2\sqrt G$ at the best fixed rates and $2|a_1|G^{1/3}$ under feedback, where $a_1$ is the first negative zero of the Airy function. Both policies now have full memory for readout. The smaller loss comes from control of the dynamics.

## The problem

A bit in state 0 jumps to 1 at rate 1. A bit in state 1 jumps to 0 at a selectable rate $r\in[1,R]$. Here $1<R<\infty$ in the chosen time unit. There are $G$ such bits. Given the state and the selected rates their jump mechanisms are independent. The controller can select a different $r_i$ for each bit. It changes settings only at jumps. A jump label identifies the bit and direction. Memory updates are deterministic functions of the old memory and this label, with finitely many memory states. Rates are functions of memory. We initialize the joint process in a stationary law.

A readout $N(t)$ sums real weights over all jumps up to time $t$. The weight can depend on the label and the memory immediately before the jump. The figure of merit is the long-time precision rate

$$
S=\lim_{t\to\infty}\frac{\mathbb E[N(t)]^2}{t\,\operatorname{Var}N(t)}.
$$

We consider readouts with nonzero drift. Multiplying all weights by a common nonzero number leaves $S$ unchanged.

This is the classical model of [Miller and Erker](https://arxiv.org/abs/2603.04556), Definition 1 and Appendices D and F, with the Cartesian rate set $\{1\}\times[1,R]$. Their Theorem 2 and Corollary 3 rule out a gain for sets $B_i\times B_i$. The Discussion on page 7 and Remark 11 ask whether this conclusion extends to arbitrary sets. The symmetry assumption matters even when the two coordinates are independently constrained and all rates are positive.

There are two distinct comparisons.

* A **constant policy** in Definition 1 uses one memory state. It optimizes every fixed rate and every weight by bit and direction.
* A **fixed-rate policy with memory** leaves the rates constant but allows the full readout memory described above. Write $S_{\rm fix}$ for its best score and $S_{\rm fb}$ for the best score when memory can also control the rates.

[Miller's thesis](https://doi.org/10.3929/ethz-c-000785372), pp. 62–64, demonstrates the value of memory for the readout alone at two specified fixed rates. We use uniform weights in the first comparison. In the second we give *both* readouts memory and optimize the fixed rates jointly. No switching cost or delay is charged.

## A two-bit test without changing the weights

We record the variance formula used throughout. In a finite irreducible class let $q_e$ be the rate of edge $e$ from $i$ to $j$, $\lambda_i$ the total exit rate, and $w_e$ its weight. With generator $Q$, drift function $b_i=\sum_{e:i\to j}q_ew_e$ and stationary mean $\mu=\mathbb E b$, solve $Qh=\mu-b$. A solution exists because the right hand side has mean zero and constants span the right kernel. Then $N(t)+h(X_t)-h(X_0)-\mu t$ is a martingale with jump increments $d_e=w_e+h(j)-h(i)$. Its predictable quadratic variation yields

$$
\lim_{t\to\infty}t^{-1}\operatorname{Var}N(t)=
\mathbb E\sum_{e:i\to j}q_e d_e^2,\qquad
\sum_{e:i\to j}q_e d_e=\mu.
$$

The bounded endpoint correction changes variance by at most $O(\sqrt t+1)$. A stationary mixture of classes with distinct drifts has zero precision rate because of the quadratic between-class variance. When drifts agree the variance rates average. We may thus bound each class separately.

For a single bit at a fixed rate $r$ the two corrected increments must equal $\mu$ and $\mu/r$ respectively. The stationary masses are $r/(1+r)$ and $1/(1+r)$. Hence

$$
S(r)=\frac{r(r+1)}{1+r^2}\le\frac{1+\sqrt2}{2},
$$

with equality at $r=1+\sqrt2$. Independent bits with fixed label weights add their means and variances, so Cauchy–Schwarz bounds their joint score by the sum of these optima. Zero-drift summands cannot improve it. Equality holds for identical maximizing bits and unit weights.

Now take $G=2$ and $R=10$. Store the number $n$ of bits in state 1. Set both downward rates to $u=10/3$ when $n=1$ and $v=3/2$ when $n=2$. At $n=0$ the setting has no effect. Count all jumps with weight one. A counter updated by the jump direction implements the memory. In general, clipping at 0 and $G$ gives a legal update even on inconsistent inputs. Starting from a synchronized stationary law the counter is exact. It can also synchronize from an arbitrary value when the actual count goes from 0 to $G$.

The stationary masses for $n=0,1,2$ are proportional to $(1,2/u,1/(uv))$ by adjacent flux balance. Their sum before normalization is $Z=9/5$. Thus $\mu=4(1+1/u)/Z=26/9$. Set the corrected upward increments to

$$
A=\mu/2=13/9,\qquad B=2-\mu/(2v)=28/27.
$$

The reverse increments are $2-A,2-B$. These come from successive differences of $h$ equal to $A-1,B-1$. The middle drift $B+u(2-A)$ also equals $\mu$. The resulting score is

$$
\frac{\mu^2 Z}{2(A^2+(2-A)^2)+(2/u)(B^2+(2-B)^2)}
=\frac{351}{140}>\frac52>1+\sqrt2 .
$$

The mechanism is to hasten the return when one bit is up and slow it when both are up. Individual fixed rates can differ, but they cannot select the return rate using the state of the other bit. The example resolves the arbitrary-set question with the original comparison.

## Optimizing the dynamics and the readout together

The clock uncertainty relation of [Prech et al.](https://arxiv.org/abs/2406.19450), Eq. (1) and their construction of the best linear unbiased estimator, and [Macieszczak](https://arxiv.org/abs/2407.09839), Eqs. (1)–(2), gives

$$
S\le \big(\mathbb E[1/\lambda]\big)^{-1}.
$$

Indeed Cauchy–Schwarz at each source state bounds its variance contribution from below by $\mu^2/\lambda_i$. Using weight $1/\lambda_i$ on every departure from $i$ attains the bound whenever the readout knows the exit rate, since then $b_i=1$. One can store the full bit string, updating the known bit at every jump. This gives the fixed rates the entire benefit of observing the joint state.

**Theorem 1.** Write $u_n=G-n$, and set $a_n=u_n\pi_n$ with $a_{-1}=0$. Then

$$
S_{\rm fb}^{-1}=\min_\pi C(\pi),\qquad
C(\pi)=\sum_{n=0}^G\frac{\pi_n^2}{a_n+a_{n-1}},
\qquad n\pi_n\le a_{n-1}\le nR\pi_n\ \ (1\le n\le G).
$$

The minimum is over probability vectors and has a unique optimizer. Memory of size $G+1$ suffices. For the fixed rates,

$$
S_{\rm fix}^{-1}=\min_{1\le r\le R}\mathbb E\frac{1}{G+(r-1)Y},
\qquad Y\sim\operatorname{Bin}\big(G,1/(r+1)\big).
$$

In particular, allowing heterogeneous fixed settings does not improve the optimum. With $R=5G$ and $G\ge2$ one has $S_{\rm fb}>S_{\rm fix}$.

**Proof of the feedback formula.** Let $D$ be the total downward rate and $\pi_n$ the stationary mass at count $n$. Balance across the cut at $n-1$ gives $\mathbb E[D\mid n]\pi_n=a_{n-1}$. All levels have positive mass because the rates are positive. The bounds on $D$ give the constraints. Jensen's inequality conditional on $n$ gives $\mathbb E[1/(u_n+D)]\ge C(\pi)$. Conversely select $r_n=a_{n-1}/(n\pi_n)$ at every bit for $n>0$. The birth and death process on counts has stationary law $\pi$ and memory of $n$ allows the attaining readout. The feasible set is compact and its constraints propagate positivity to each level. Each summand is convex by the perspective of the square. Equality in convexity between two feasible vectors forces their ratios $\pi_n/(a_n+a_{n-1})$ to agree at every level. This determines all adjacent mass ratios, proving uniqueness.

**Proof of the fixed formula.** Put $x_i=r_i-1$. The exit rate has the law $G+\sum_i x_i B_i$ for independent Bernoulli variables with success probabilities $1/(x_i+2)$. Write $F$ for the expected reciprocal. With all contributions except coordinate $i$ fixed at a sum $D$ including the base $G$, averaging that coordinate gives

$$
\frac1D-\frac{x_i}{(x_i+2)D(D+x_i)}.
$$

Its derivative times $(x_i+2)^2$ is $h_x(D)=(x^2-2D)/(D(D+x)^2)$ at $x=x_i$. To compare two coordinates $x,y$ condition on the remaining sum $D\ge G\ge2$. The conditional scaled derivative for $x$ becomes

$$
f(x,y)=\frac{(y+1)h_x(D)+h_x(D+y)}{y+2}.
$$

For $y>x$ we have $f(y,x)>f(x,y)$. Here is a polynomial certificate. With $s=x+y$, $p=xy$, multiply the difference by $D(D+x)^2(D+y)^2(x+2)(y+2)(D+s)^2$. The result is $(y-x)$ times

$$
\begin{aligned}
&8D^4+s(12D^4+20D^3)+s^2(2D^4+28D^3+16D^2)\\
&+s^3(4D^3+20D^2+4D)+s^4(2D^2+4D)\\
&+p\big[4D^3(D-1)+s(D^4+11D^3)+s^2(2D^3+12D^2+4D)+s^3(D^2+5D)\big]\\
&+p^2\big[2D(D-2)(D+1)+4sD(D-1)+s^2(2D-1)\big].
\end{aligned}
$$

All terms are nonnegative and the first is positive. Thus the ordering of scaled derivatives survives averaging. At a minimum with $x<y$ the derivative for $x$ must be nonnegative because it can increase, and that for $y$ nonpositive because it can decrease. This is impossible. All rates agree. The single-bit case needs no comparison.

For numerical optimization, the common-rate objective is unimodal. For $x>0$ its derivative has the sign of $x^2-2\mathbb E_*D$, where $D=G+xW$, $W$ has the binomial law on $G-1$ trials with probability $1/(x+2)$, and the star weights the law by $1/[D(D+x)^2]$ before normalization. Under this weighting the probability ratio of $W=w+1$ to $W=w$ is

$$
\frac{G-1-w}{(w+1)(x+1)}
\frac{(G+xw)(G+x(w+1))}{(G+x(w+2))^2}.
$$

It decreases with $x$, so the weighted distribution of $W$ decreases stochastically by single crossing. Thus $\mathbb E_*D/x^2=G/x^2+\mathbb E_*W/x$ strictly decreases. There is at most one interior critical point and it is a minimum.

**Strict gain at finite size.** For a minimizing equal setting $x=r-1$, the conditional derivative formula gives

$$
\min(R-1,\sqrt{2G})\le x\le\min(R-1,2\sqrt G).
$$

Indeed $D\ge G$. Also $\mathbb E D\le 2G-1$ since each added contribution has mean at most one. Its mean weighted by $1/[D(D+x)^2]$ can only be smaller by monotonicity. Thus the derivative is positive above $2\sqrt G$.

For $R=5G$ the fixed optimizer is interior. If its binomial law minimized $C$, all partial derivatives of $C$ would agree because the constraints on the rates are strict. At that law set $\lambda_n=G+nx$. Differentiation gives $2/\lambda_n-u_n(\lambda_n^{-2}+\lambda_{n+1}^{-2})$, omitting the last part at $n=G$. Equating the last two derivatives with $L=\lambda_G$ gives

$$
x=\tfrac12\left(\frac{L}{L-x}+\frac{L-x}{L}\right)\le\frac54,
$$

since $1\le L/(L-x)\le2$. But $x\ge\sqrt{2G}\ge2$. This proves strict improvement with the stronger readout comparison. $\square$

## Sharp large-array laws

Let $H=G^{1/3}$, $m=G/(R+1)$ and $K=2(G-m)$. Every stationary process satisfies $\mathbb E\lambda=2(G-\mathbb E n)$ by balance, and $\mathbb E n\ge m$ because $D\le Rn$. Thus $S\le K$. The bound ignores variation in the exit rate. The excess in the reciprocal score will separate this variation from the cost of occupying state 1.

**Theorem 2.** Let the upper rate obey $R/H\to\infty$ as $G\to\infty$. With $t=\min(R-1,2\sqrt G)$ and $\alpha=2.338107\ldots$ the absolute value of the negative Airy zero closest to 0,

$$
\begin{aligned}
S_{\rm fix}&=2G-\frac{2G}{t+2}-\frac{t}{2}+O(1),\\
S_{\rm fb}&=K-2\alpha H+o(H).
\end{aligned}
$$

In particular $R=5G$ yields losses from $2G$ of $2\sqrt G+O(1)$ and $2\alpha G^{1/3}+o(G^{1/3})$. At smaller caps with $H\ll R\le1+2\sqrt G$ the fixed loss from $K$ is $(R-1)/2+O(1)$ while feedback retains the same leading Airy loss from $K$.

**Fixed rates.** By Theorem 1 we can restrict to $0\le x=r-1\le 2\sqrt G$. For $L=G+xY$ with $Y$ binomial as there, write $\ell=\mathbb E L=2G(x+1)/(x+2)$ and $Z=L-\ell$. Then

$$
\operatorname{Var}L=\frac{Gx^2(x+1)}{(x+2)^2},\qquad
\mathbb E L^{-1}=\ell^{-1}+\ell^{-3}\mathbb E Z^2-
\ell^{-4}\mathbb E Z^3+\ell^{-4}\mathbb E(Z^4/L).
$$

Expanding sums of independent centered Bernoulli variables gives $|\mathbb E Z^3|\le Gx^3/(x+2)$ and $\mathbb E Z^4\le Gx^4/(x+2)+3(\mathbb E Z^2)^2$. Since $L\ge G$, the last two terms in the reciprocal expansion total $O(G^{-2})$ uniformly. Inverting gives $\ell-\operatorname{Var}L/\ell+O(1)=2G-2G/(x+2)-x/2+O(1)$. The displayed loss is minimized at $x=2\sqrt G-2$ clipped to the available interval. Using $t$ changes the result by $O(1)$.

**Energy for feedback.** For an admissible vector set $w_n=a_n+a_{n-1}$. The identity $\sum w_n=2(G-\mathbb E n)$ gives the nonnegative excess

$$
\mathcal E(\pi)=K^2 C(\pi)-K
=2(\mathbb E n-m)+\sum_{n=0}^G
\frac{(a_n-a_{n-1}+2(n-m)\pi_n)^2}{w_n}.
\tag{1}
$$

We prove $\min\mathcal E/H\to 2\alpha$. Since $K\sim2G$ this implies the claimed score by $S_{\rm fb}=K^2/(K+\min\mathcal E)$.

The continuous variational problem that will appear is

$$
\inf_f\int_0^\infty (|f'|^2+x f^2)\,dx=\alpha,
\quad f(0)=0,\quad \int_0^\infty f^2\,dx=1.
\tag{2}
$$

Here $f$ has a square-integrable weak derivative. To see the value, bounded energy makes the mass tight at infinity and gives compactness on finite intervals. A minimizer exists and can be taken nonnegative. Its Euler equation $-f''+xf=\alpha f$ has only the decaying Airy solution up to normalization at infinity. A nonnegative nonzero solution has no interior zero by uniqueness for the differential equation, so its boundary zero must be the first one. Equivalently one may take positive first Dirichlet eigenfunctions on $[0,B]$ and let $B\to\infty$. Their energies approach (2) by cutoff of a finite-energy minimizer. The endpoint zeros of each such eigenfunction are simple.

**Lower bound.** Consider any sequence with $\mathcal E=O(H)$. Compare $\pi$ with $Y\sim\operatorname{Bin}(G,1/(R+1))$. The ratio of their mass functions is nondecreasing by the upper rate constraint, hence $\pi$ stochastically dominates $Y$ by a single crossing. Thus

$$
\mathbb E_\pi(m-n)_+\le\sqrt{\operatorname{Var}Y}\le\sqrt m=o(H).
$$

Equation (1) gives $\mathbb E_\pi|n-m|=O(H)$. The scaled laws of $(n-m)/H$ are tight and every limit is supported on the nonnegative half-line.

Put $x_n=(n-m)/H$ and interpolate $b_n=\sqrt{H a_n/G}$ linearly on this grid, with values zero outside the indices $0,\ldots,G$. On any fixed bounded grid window we may omit the term $2(n-m)\pi_n$ in the square in (1) at cost $o(H)$. Indeed its squared norm with weights $1/w_n$ is $O(H^2/G)$ since $w_n\ge (G-n)\pi_n$ and $n=o(G)$ there. Use the triangle inequality and the $O(H)$ bound on the full sum. On the same window the remaining sum divided by $H$ is exactly

$$
\sum_n H(b_n-b_{n-1})^2
\frac{(b_n+b_{n-1})^2}{b_n^2+b_{n-1}^2}.
\tag{3}
$$

Use zero for a summand with both values zero. The factor lies between 1 and 2 for nonzero pairs. Consequently the interpolants have locally bounded squared derivative integrals, also across the first edge from index $-1$. Their squared integrals are bounded by the nodal sums $\sum b_n^2/H\le1$. A subsequence converges locally uniformly and weakly in the local Sobolev space $H^1$ to a continuous $f$. On compact windows the nodal measures $b_n^2/H=(1-n/G)\pi_n$ identify the limiting probability density as $f^2$. Tightness gives norm one and the support property gives $f(0)=0$.

On closed subintervals where $f>0$ the factor in (3) tends uniformly to 2. Weak lower semicontinuity, then exhaustion of the open positivity set, gives the lower bound $2\int |f'|^2$ for the scaled square sum. An absolutely continuous function has vanishing derivative almost everywhere on its zero set. The scaled first term in (1) has lower limit at least $2\int x f^2$ by truncation and the bound on the negative part. This proves the lower bound in (2) with factor 2.

**Attaining the bound under both rate constraints.** It is important to enforce the upper rate bound even in the tails. Choose a normalized positive first eigenfunction $f$ on $[0,B]$ as above. Take $N=\lfloor BH\rfloor$, $h=B/(N+2)$ and define a mass function $q_k$ proportional to $f((k+1)h)^2$ for $0\le k\le N$, zero elsewhere. Then $hH\to1$, $q_k/q_{k-1}$ is bounded independently of $G$ for $1\le k\le N$ by the simple endpoint zeros, and

$$
\begin{aligned}
H^{-1}\sum kq_k&\longrightarrow \int_0^B x f^2\,dx,\\
H^2\sum_{k=0}^{N+1}\frac{(q_k-q_{k-1})^2}{q_k+q_{k-1}}
&\longrightarrow 2\int_0^B |f'|^2\,dx.
\end{aligned}
$$

The second limit follows by factoring the squared difference as in (3). On compact interior intervals the ratio factor tends to 2 and ordinary difference quotients converge. The contribution from endpoint strips of width $\epsilon$ is $O(\epsilon+h)$ by the bounded derivative.

Let $P_j=\Pr(Y=j)$, extending by zero, and use the convolution $\widetilde\pi_n=\sum_{k=0}^N q_kP_{n-k}$, restricted to $0\le n\le G$ and normalized. For fixed $k$, shifting a binomial mass to the right increases adjacent ratios relative to $P_n/P_{n-1}$. Thus $nR\widetilde\pi_n\ge (G-n+1)\widetilde\pi_{n-1}$, including the first nonzero term of any shift. For the other constraint, when $n\le G/2$, split $n=(n-k)+k$ inside the convolution and apply the binomial recurrence and $q_k\le c q_{k-1}$ for $k\ge1$. This yields

$$
n\widetilde\pi_n\le
\left(\frac{G-n+1+N}{R}+cN\right)\widetilde\pi_{n-1}
\le(G-n+1)\widetilde\pi_{n-1}
$$

for sufficiently large $G$. For $n>G/2$ the ratio of $nP_{n-k}$ to $(G-n+1)P_{n-1-k}$ is at most
$\frac{n}{n-N}(1+N)/R=o(1)$. Thus the trial is feasible. The mass above $G/2-1$ is exponentially small by $\mathbb E e^Y\le e^{(e-1)m}$ and $N+m=o(G)$. Normalization changes the first moment by an exponentially small amount.

For $n>G/2$ the summands of the square in (1) are bounded by $2K^2\pi_n^2/w_n+2w_n=O(G)(\pi_n+\pi_{n-1})$ since $w_n\ge G\pi_n$. On $n\le G/2$, use

$$
a_n-a_{n-1}=(G-n)(\pi_n-\pi_{n-1})-\pi_{n-1}.
$$

The squared norm of $-\pi_{n-1}+2(n-m)\pi_n$ with weights $1/w_n$ is $O((1+m+H^2)/G)=o(H)$ by the second moment of the convolution. The main squared norm is at most

$$
G\sum_{n\le G/2}\frac{(\pi_n-\pi_{n-1})^2}{\pi_n+\pi_{n-1}}
\le (1+o(1))G\sum_k\frac{(q_k-q_{k-1})^2}{q_k+q_{k-1}} .
$$

The last inequality is Cauchy–Schwarz for mixtures of translates of $q$ with weights $P_j$, with the normalization factor restored. Dividing by $H$ gives the upper bound $2\int |f'|^2$ because $G/H=H^2$. The first term of (1) supplies $2\int x f^2$ after scaling, as $\mathbb E Y=m$. Letting $B\to\infty$ proves the claim. $\square$

The same compactness proof identifies the occupancy law of an optimal array. The scaled excess count $(n-m)/G^{1/3}$ approaches a density proportional to $\operatorname{Ai}(x-\alpha)^2$ on $x>0$. Thus feedback deliberately spreads the count over a particular range. Keeping too many bits up reduces the supply of upward jumps. Concentrating the count too tightly makes the total jump rate fluctuate. The two terms of (1) quantify this tradeoff.

## Numerical tests and scope

Run `python3 check.py`. An exact four-state calculation differentiates the tilted counting generator at zero to recover $351/140$. To test the variational reduction at larger sizes, the script uses an average-cost equation with $u=G-n$ and value differences $z_n=h(n+1)-h(n)$,

$$
c=\min_{n\le d\le nR}\big[1/(u+d)-dz_{n-1}+uz_n\big].
$$

Absent edges are omitted. A lower bound on the right side at every state is a lower bound on the average reciprocal rate by stationarity. The script solves backward from $G$, bisects the boundary condition at 0 and checks the resulting policy by stationary products. It also searches the one-dimensional fixed-rate formula numerically. These floating-point checks illustrate the asymptotics. The proof of optimality is analytical.

| $G$ | Feedback $S$ | Fixed rates with memory $S$ | $(2G-S_{\rm fb})/G^{1/3}$ | $(2G-S_{\rm fix})/\sqrt G$ |
|---:|---:|---:|---:|---:|
| 2 | 2.59734 | 2.59479 | 1.113 | 0.994 |
| 27 | 46.03090 | 45.49115 | 2.656 | 1.638 |
| 512 | 992.97796 | 980.72245 | 3.878 | 1.913 |
| 4096 | 8123.53726 | 8065.99212 | 4.279 | 1.969 |
| 32768 | 65392.67601 | 65175.95856 | 4.479 | 1.989 |

The table uses $R=5G$. The ratios tend to $4.6762\ldots$ and $2$. The fractional gain in the total score tends to zero. The change of exponent concerns the *loss* from the common ceiling. The asymptotic result assumes a growing control range. The two-bit advantage uses a fixed finite range. No comparison with optimal quantum clocks, net thermodynamic gain, or robustness to feedback latency follows here.

`formal/Switchclock.lean` checks the two-bit arithmetic, a uniform single-bit bound, the polynomial identity in the energy and the expanded derivative comparison for unequal rates. The stochastic arguments, optimization and continuum limit are proved above.

## References

* J. Miller and P. Erker, [Feedback-Induced Advantage in Quantum Clockworks](https://arxiv.org/abs/2603.04556), Definition 1, Theorem 2, Corollary 3, Discussion and Appendices D and F.
* J. Miller, [Incoherent Feedback Protocols in Timekeeping Devices](https://doi.org/10.3929/ethz-c-000785372), pp. 62–64, Theorem 4.3.4 and p. 103.
* K. Prech et al., [Optimal time estimation and the clock uncertainty relation for stochastic processes](https://arxiv.org/abs/2406.19450), Eq. (1) and the optimal estimator.
* K. Macieszczak, [Ultimate Kinetic Uncertainty Relation and Optimal Performance of Stochastic Clocks](https://arxiv.org/abs/2407.09839), Eqs. (1)–(2).
