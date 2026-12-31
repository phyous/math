## Abstract

For rainflow fatigue damage on $M+1$ levels, let the convex range cost have constant-slope runs of lengths $L_1,\ldots,L_s$, with positive first slope. A deterministic online machine that emits the exact scalar damage increment at every sample needs exactly $\prod_i(1+L_i)$ persistent states. One-step scalar responses already distinguish all those states. We use this product to optimize a convex conservative surrogate for the quadratic law. At 4,096 levels, the minimum persistent memory falls from 4,095 bits for the exact law to 176 bits with a one-percent upper error budget for every history. We determine the leading asymptotic memory at any fixed relative tolerance in this surrogate class.

## Problem and related work

A component under repeated stress can accumulate damage even when the stress stays safely below a static limit. Rainflow counting separates nested excursions into full and unfinished cycles. A controller reading new stresses needs to preserve enough of the history to handle excursions that close long after they start. See [Loew and Bottasso, §§2.2–2.3](https://doi.org/10.5194/wes-7-1605-2022) for this operational memory and the residue in wind-turbine control. A related range-only cost is used by [Shi et al., Algorithm 1](https://arxiv.org/abs/1703.07968) for battery cycling.

We read integer levels $x_0=0,x_1,\ldots,x_T\in[0,M]$ starting at the bottom. For a half-cycle of range $d$ the charge is $\phi(d)$, and a full cycle counts twice. We assume $\phi(0)=0$ and nondecreasing discrete slopes $\Delta_d=\phi(d)-\phi(d-1)$ with $\Delta_1>0$. Damage $D_t$ includes the unfinished half-cycles of the prefix through $t$. The machine receives just the next level and emits $D_t-D_{t-1}$. It has fixed parameters and no readback of earlier outputs. We count only states retained between samples. Program code, arithmetic work space, and a separate totalizer are excluded.

The relation between rainflow and hysteresis is established, including [Brokate, Dressler and Krejčí (1996), pp. 705–737](https://zbmath.org/980296). [Terzi and Mungan, property P4](https://arxiv.org/abs/2001.08486) count reachable states for the Preisach model via increasing subsequences of a threshold permutation. We use a tied integer grid. Our question concerns the minimum state space after discarding all observations except a single scalar damage increment. We derive that minimum, then choose a stress law to minimize it. The relay representation itself is background.

## A discrete relay identity

Use the four-point convention. Reduce consecutive equal values and monotone segments to turning points and endpoints. When four successive values satisfy $A\le C<B\le D$, or the reversed inequalities, remove $B,C$ and charge a full cycle of range $|B-C|$. Repeat to exhaustion and charge each remaining edge as a half-cycle.

For each $0\le a<b\le M$, use an initially off switch that turns on at levels at least $b$, off at levels at most $a$, and otherwise holds. Give each change weight
$$
 w_{b-a},\qquad w_d=\Delta_d-\Delta_{d-1},\qquad\Delta_0=0.
$$
The sum of weights over all switches whose two thresholds lie in any interval of length $r$ is
$$
 \sum_{d=1}^r(r-d+1)w_d=\phi(r).
$$

**Claim.** The total weighted number of switch changes equals the specified damage at every prefix.

Monotone reduction preserves all switch changes. In $A\le C<B\le D$, replacing the three edges by the single edge $A,D$ leaves every final switch value unchanged. It loses precisely two changes for each switch with $C\le a<b\le B$. These switches start off and go on, off, on. Others cannot switch both ways in the excursion, with any downward change requiring $C\le a$ and the switch to be on at $B$ despite $A\le C$. Reversal gives the other case. Thus the charge removed is exactly the full-cycle cost.

The first residual edge starts at zero, so the second cannot be longer than the first. From then on the ranges decrease, since otherwise there would be a removable interior minimum, ties included. These alternating edges have nested intervals. Each changes exactly the switches with both thresholds in that interval. For example, on a fall $B\to C$ the preceding rise began at or below $C$, so a switch that can turn off at $C$ must have turned on by $B$ to contribute. The first edge starts with every switch off. This proves the identity, including independence of reduction order.

## Exact state count

Keep only distances $d$ with $w_d>0$. On each such diagonal $(a,a+d)$ of the threshold grid, the active switches form an initial interval of length $h_d$. Initially all lengths are zero. The next level $x$ gives
$$
 h'_d=\min\{x,\max\{x-d+1,h_d\}\},\qquad
 D_t-D_{t-1}=\sum_d w_d|h'_d-h_d|. \tag{1}
$$
Indeed rows $a\le x-d$ turn on and rows $a\ge x$ turn off. This clips the previous initial interval, changing switches in at most one direction per diagonal.

Let $0=q_0<q_1<\cdots<q_s=M$ mark the endpoints of the maximal constant-slope runs of $\phi$. The retained diagonals are $d_i=q_{i-1}+1$ for $1\le i\le s$. Adjoin a sentinel $d_{s+1}=M+1$ with $h_{M+1}=0$.

**Theorem.** The minimum number of states is
$$
  S(\phi)=\prod_{i=1}^s(1+q_i-q_{i-1}). \tag{2}
$$

**Upper bound and reachability.** For the full grid the active set is a lower ideal in the two coordinates. If a switch is on, every switch with both thresholds no greater is also on. The update preserves this fact since a smaller switch turns on no later during a rise and off no earlier during a fall. Hence
$$
 0\le h_d-h_{d+1}\le1.
$$
For the second inequality, an active $(a,a+d)$ with $a>0$ forces $(a-1,a+d)$ to be active. Conversely these inequalities describe every ideal. The first ensures downward closure when reducing the upper threshold, the second when reducing the lower threshold.

Every ideal is reachable. Write $x=h_1$. Its nonempty rows are $a=0,\ldots,x-1$, and the last active upper thresholds $B_a$ in these rows are nonincreasing with $B_a\ge x$. For $x>0$, rise to $B_0$. At every row $a$ where $B_a$ drops, move down to $a$ to clear that row and all subsequent rows, then rise to $B_a$. Finally descend to $x$. Earlier rows keep their larger thresholds, and the last descent clears all rows from $x$ onward. The empty ideal is the initial state.

On retained diagonals the successive differences $h_{d_i}-h_{d_{i+1}}$ now independently take the integer values from zero to $q_i-q_{i-1}$. To realize them, fill each intervening block of unit differences by that many ones and the rest zeros. This proves reachability and gives a mixed-radix state index of size (2).

**Why no two states can merge.** For a given state let $I(y)$ be the scalar increment when the next sample is $y$. The current level $x=h_1$ is its unique zero, since $w_1>0$ and all changes have nonnegative weight. For $y\le x$ equation (1) gives
$$
 I(y)=\sum_i w_{d_i}(h_{d_i}-y)_+.
$$
Extend this descending response by zero above $x$. Its consecutive differences at $y,y+1$ give the sum of the weights with $h_{d_i}>y$. They form a prefix of the ordered weights. Since all retained weights are positive, that sum uniquely identifies the prefix length. Thus the entire vector is recovered from possible one-step outputs. Two distinct reachable vectors cannot share a deterministic state. This proves (2).

A strictly convex discrete law costs exactly $M$ persistent bits. A linear law costs $\lceil\log_2(M+1)\rceil$. Keeping all past extrema would obscure this difference.

## How to spend a one-sided error budget

For fixed $0<\epsilon<1$, consider every convex surrogate $\psi$ satisfying
$$
 d^2\le\psi(d)\le(1+\epsilon)d^2,\qquad 0\le d\le M.
$$
These inequalities are necessary and sufficient for the same guarantee on cumulative damage for **every history**. Sufficiency follows by summing nonnegative cycle contributions. Necessity follows from histories $0,d$. We require exact online increments for the chosen surrogate. The guarantee is on totals at every prefix, not on individual differences.

On any linear run $[a,b]$, lower its endpoints to the exact squares and interpolate. This chord remains above the squares by convexity. It stays below the old line and hence under the cap. Adjacent chord slopes $a+b$ increase strictly. Thus an optimal surrogate exists among partitions into feasible chords. The exact chord error at $d$ is $(d-a)(b-d)$. Define $F(0)=1$ and
$$
 F(b)=\min_{\substack{0\le a<b\\{[a,b]}\ \mathrm{feasible}}}
        (1+b-a)F(a), \tag{3}
$$
where feasibility means $(d-a)(b-d)\le\epsilon d^2$ for every integer $d$ in the interval. This dynamic program minimizes **state count** using (2). A single nearest integer to $(a+b)/(2+2\epsilon)$, clipped to the interval, suffices for the test by concavity of the error minus the allowed budget. Once a fixed starting point fails, larger endpoints fail at the same witness.

For $\epsilon=0.01$ the integer computation gives

| Levels | Exact quadratic bits | Slope runs in chosen surrogate | Minimum surrogate bits |
|---:|---:|---:|---:|
| 256 | 255 | 27 | 69 |
| 1,024 | 1,023 | 34 | 116 |
| 4,096 | 4,095 | 41 | 176 |

The final row stores a packed index in 22 bytes. The replay prints every knot and implements the index update. This is a persistent-state budget. It excludes storage for the chosen knot list and temporary arithmetic.

## Sharp leading growth

Use natural logarithms. At fixed tolerance put $\rho=(\sqrt{1+\epsilon}+\sqrt\epsilon)^2$. Then
$$
 \log F(M)=\frac{(\log M)^2}{2\log\rho}+O_\epsilon(\log M).
$$
The first segment ends at one since $d=1$ forbids $b\ge2$ when $a=0$. For $a\ge1$, a ratio $b/a\le\rho$ is sufficient even on the continuous interval. Indeed the maximum of $(d-a)(b-d)/d^2$ there is $(b-a)^2/(4ab)$. Conversely a feasible integer chord gives a feasible continuous bound with tolerance $\epsilon+O(a^{-2})$. The concave quadratic $(d-a)(b-d)-\epsilon d^2$ has continuous maximum at most $(1+\epsilon)/4$ by rounding its maximizer to the nearest integer. Dividing by $d^2\ge a^2$ gives the claim. Hence every feasible ratio is at most $\rho+O_\epsilon(a^{-2})$.

For an upper bound, use unit steps through a fixed initial segment and then $b=\lfloor\rho a\rfloor$ capped at $M$. The logarithms of successive endpoints grow by $\log\rho+O(1/a)$ before the final step, and $a$ grows geometrically. Summing $\log(1+b-a)=\log a+O_\epsilon(1)$ on these untruncated steps gives the stated leading term, with at most $O_\epsilon(\log M)$ for truncation and rounding.

For the reverse bound, $\log(1+t)/\log(1+t/a)$ is nonincreasing in $t>0$ because the ratio of the derivatives $(a+t)/(1+t)$ decreases. Thus, by testing at the allowed upper bound on $t=b-a$,
$$
 \log(1+b-a)\ge
 \left(\frac{\log a}{\log\rho}-O_\epsilon(1)\right)\log(b/a).
$$
Sum over chords starting at one or higher. The sum of $\log(b/a)$ is $\log M$, and the sum of their squares is $O_\epsilon(\log M)$ by the ratio bound. Using $2\log a\log(b/a)=(\log b)^2-(\log a)^2-\log^2(b/a)$ proves the lower bound.

## Checks and limits

The replay enumerates all $255$ positive-slope support patterns up to eight steps, traverses every reachable binary relay state, and checks one-step scalar separation with equal retained weights. A direct four-point implementation agrees on all 78,125 seven-sample continuations of zero over five levels. All knot partitions up to endpoint 13 are compared at five budgets. Random 400-sample histories at the three larger resolutions verify the packed implementation against direct cycle removal with integer arithmetic. Lean checks identifiability from all descending probes for arbitrary nonincreasing vectors with positive natural weights, plus the chord error identity. The written proof handles real weights and the optimal state count.

The starting reset, range-only model and half-cycle convention matter. Mean stress, an unknown initial state and material calibration errors lie outside the result. The optimized lower bound applies to machines exactly realizing a single convex surrogate. More general approximate streaming machines are a separate problem.
