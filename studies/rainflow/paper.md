## Abstract

For rainflow fatigue damage on $M+1$ levels, let the convex range cost have constant-slope runs of lengths $L_1,\ldots,L_s$, with positive first slope. A deterministic online machine that emits the exact scalar damage increment at every sample needs exactly $\prod_i(1+L_i)$ persistent states. One-step scalar responses already distinguish all those states. We use this product to optimize a convex conservative surrogate for the quadratic law. At 4,096 levels, 176 bits suffice for a one-percent one-sided allowance on **accumulated** damage at every prefix, but a single update can be 11% high. Enforcing this tolerance on every update requires at least 920 bits even for an arbitrary deterministic approximation. For a fixed factor $r>1$ between the upper and lower relative multipliers we determine the leading log state count, $(\log M)^2/(2\log r)$, for this stronger task. We determine the leading asymptotic memory at any fixed relative tolerance in this surrogate class.

## Problem and related work

A component under repeated stress can accumulate damage even when the stress stays safely below a static limit. Rainflow counting separates nested excursions into full and unfinished cycles. A controller reading new stresses needs to preserve enough of the history to handle excursions that close long after they start. See [Loew and Bottasso, §§2.2–2.3](https://doi.org/10.5194/wes-7-1605-2022) for this operational memory and the residue in wind-turbine control. A related range-only cost is used by [Shi et al., Algorithm 1](https://arxiv.org/abs/1703.07968) for battery cycling.

We read integer levels $x_0=0,x_1,\ldots,x_T\in[0,M]$ starting at the bottom. For a half-cycle of range $d$ the charge is $\phi(d)$, and a full cycle counts twice. We assume $\phi(0)=0$ and nondecreasing discrete slopes $\Delta_d=\phi(d)-\phi(d-1)$ with $\Delta_1>0$. Damage $D_t$ includes the unfinished half-cycles of the prefix through $t$. The machine receives just the next level and emits $D_t-D_{t-1}$. It has fixed parameters and no readback of earlier outputs. We count only states retained between samples. Program code, arithmetic work space, and a separate totalizer are excluded.

The relation between rainflow and hysteresis is established, including [Brokate, Dressler and Krejčí (1996), pp. 705–737](https://zbmath.org/980296). [Terzi and Mungan, property P4](https://arxiv.org/abs/2001.08486) count reachable states for the Preisach model via increasing subsequences of a threshold permutation. We use a tied integer grid. Our question concerns the minimum state space after discarding all observations except a single scalar damage increment. We derive that minimum, then choose a stress law to minimize it. The relay representation itself is background. [Kalmár-Nagy et al.](https://arxiv.org/abs/1709.06960) give the binary staircase for the discrete Preisach model. That representation already supplies the 4,095-bit exact upper bound at 4,096 levels. The lower bound for a scalar output needs a distinguishability argument.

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

## Comparison with ordered segment storage

[Xu et al., 2017, Appendix, Eqs. (34)–(40) and Theorems 1–2](https://arxiv.org/pdf/1707.04567v2) already store one amount per linear segment. They fill and empty in order, starting with the shallowest segment. They use a discharge cost and analyze convergence in the limit of increasingly fine segments. They do not state a minimum number of states for every exact scalar-increment machine.

Write our state as counters $b_i=h_{d_i}-h_{d_{i+1}}$ of capacities $L_i$. Their sum is the current level $x$ and $h_{d_i}=\sum_{j\ge i}b_j$. For a rise of $u$ units, our clipping equation increases $h_{d_i}$ by
$$
  (u-\sum_{j<i}(L_j-b_j))_+ .
$$
For a fall it decreases $h_{d_i}$ by $(u-\sum_{j<i} b_j)_+$. Taking differences shows that these are exactly the old fill and empty rules in stored energy units with ordered capacities and no efficiency loss. Charging both directions, each unit change of $b_j$ costs the sum of weights up to $j$, precisely the $j$-th slope. This explains the equivalence even for unequal segments and the difference in the objective. The finite check compares 515,791 transitions over all partitions of up to nine units. This comparison does not rely on Xu et al.'s proof of optimal dispatch.

For a realistic memory baseline we used those counters, packed exactly as a mixed-radix integer. we chose the longest next chord meeting the 1% constraint at integer levels, without solving the dynamic program. The comparison between two **approximate** curves at the same total error budget is much smaller than the comparison with the exact quadratic. This greedy comparator is a benchmark built for this comparison.

| Levels | Greedy using continuous bound or unit step | Greedy using integer bound | Minimum among exact implementations of convex surrogates |
|---:|---:|---:|---:|
| 256 | 71 | 70 | 69 |
| 1,024 | 120 | 117 | 116 |
| 4,096 | 182 | 178 | 176 |

## Two histories that distinguish the guarantees

On the 4,096-level design the final chord runs from 3,354 to 4,095. Its slope is 7,449. The sequence $0,3354,3355$ charges 7,449 on the second update, compared with an exact 6,709, about 11.03% high. The sequence $0,4094,4095$ charges the same 7,449 instead of 8,189, about 9.04% low. In the second case the surrogate total is exactly right at the last sample. Both histories satisfy the total-error guarantee.

## A test for all individual updates

Keep the reset, integer levels, four-point convention, positive first slope and exact implementation of one fixed convex range cost. Let $\Delta_d$ be its slope between $d-1$ and $d$. For the quadratic cost the slope is $2d-1$. For constants $0<L\le U$, every scalar increment lies between $L$ and $U$ times the true increment for every history if and only if
$$
 L(2d-1)\le\Delta_d\le U(2d-1)
 \quad\text{for each }1\le d\le M.
$$
Necessity follows from $0,d-1,d$. For sufficiency consider a unit rise from $x$ to $x+1$. In the full relay grid, even for distances whose weight is zero, only relays with upper threshold $x+1$ can newly turn on. Along that column the off relays form the last block of lower thresholds, because the active set is downward closed. Their distances are $1,\ldots,k$. The total charge telescopes to $\Delta_k$. On a unit descent only relays with lower threshold $x-1$ can turn off. The on relays are an initial block of upper thresholds, giving the same argument. Splitting a longer monotone update into unit changes preserves each relay’s final state and number of flips. Identical consecutive levels give zero for both laws. This proves the criterion and explains why the two extreme slope ratios are attainable.

For a linear run from $a$ to $b$ the criterion becomes $L(2b-1)\le U(2a+1)$. Set the slope equal to the lower bound on that run. It increases strictly at each new run, so no extra convexity constraint is needed. By the state-count theorem above, the smallest state count satisfies
$$
 F(0)=1,\qquad F(b)=\min_{\substack{0\le a<b\\L(2b-1)\le U(2a+1)}}(1+b-a)F(a).
$$
Each column below is a minimum within this fixed-surrogate class, measured in bits of retained history. Scratch space, the cost table and a totalizer are extra.

| Levels | Exact quadratic | Totals from 100% to 101% | Every update from 100% to 101% | Every update from 99% to 101% |
|---:|---:|---:|---:|---:|
| 256 | 255 | 69 | 217 | 181 |
| 1,024 | 1,023 | 116 | 565 | 416 |
| 4,096 | 4,095 | 176 | 1,172 | 787 |

The test in `rain_increments.py` uses integer arithmetic for the optimization, reads the selected knots and checks 50,421 last-step examples with a four-point counter. It tests the two different requirements. This comparison uses fixed cost laws. Next we allow arbitrary deterministic algorithms.

## A bound for every deterministic increment estimator

Suppose that on every input the emitted increment must lie in $[LI,UI]$ where $I$ is the true **quadratic** increment and $0<L<U$. Write $r=U/L$. The machine may use any deterministic update, including a history-dependent approximation unrelated to a fixed cost law. There is still no feedback from a totalizer.

**Theorem.** If $N(M,r)$ is the least possible number of persistent states, then
$$
 \lim_{M\to\infty}\frac{\log N(M,r)}{(\log M)^2}=\frac{1}{2\log r}.
$$
A finite lower bound is twice the number of subsets of $\{1,\ldots,M-1\}$ in which, after prepending zero, each consecutive pair $u<v$ satisfies $2v+1>r(2u+1)$. At 4,096 levels, one-sided 1% accuracy at every step requires at least 920 bits. This theorem is about increments. It does not give a 920-bit lower bound for approximate totals.

### Which histories force different answers?

By (1) and reachability, the exact state is an arbitrary word of $M$ bits $b_d=h_d-h_{d+1}$. All words can be reached at the same time by padding shorter traces with initial zeros. Its number of ones is the current input level $x$. A unit rise flips the first zero to one, and a unit descent flips the first one to zero. At position $d$ the emitted increment is $2d-1$. Indeed, on a rise to $x+1$ the diagonals changed by (1) are those with $h_i=x+1-i$, equivalently with all $i-1$ preceding bits one. On a descent they are those with $h_i=x$, equivalently with all preceding bits zero. These are exactly the diagonals through the flipped position and their weights sum to $2d-1$.

Different counts of ones require different states. A repeat of the level of one word has zero cost in that word and strictly positive cost in the other. For equal counts, match the zeros by occurrence order between words, and likewise the ones. For a matched pair in positions $p\le q$, test
$$
 2q-1\le r(2p-1). \tag{4}
$$
If this fails, a common continuation forces disjoint output intervals. Descend in unit steps to expose the matched ones, or rise in unit steps to expose the matched zeros. On the step reaching this occurrence, the two intervals are disjoint by (4) failing.

Conversely, when every match passes (4), every common continuation allows overlapping output intervals at every step. For a unit rise the two first zeros pass (4), and deleting them leaves valid matches of the remaining zeros. Insert the changed bits as a matched pair of ones. Sorting the new lists restores occurrence order while preserving the bound. Indeed, under any matching satisfying (4), the first $k$ positions on either side map to $k$ positions with slopes at most $r$ times the $k$th slope on that side. Apply this argument both ways. The same reasoning applies to a descent. Split any jump into unit changes in one direction and sum the two inequalities, using the relay identity. This proves a pairwise criterion. Overlap need not be transitive, so the criterion alone does not construct a single machine.

### Counting mutually distinguishable histories

Choose the first bit freely and allow changes after precisely a subset of the positions in the theorem. Two different such words first differ at $u+1$. When $u=0$ they have different first symbols. For $u>0$ exactly one word changes there. If the counts agree, consider the symbol at $u+1$ in the word that did not switch, choosing either word when $u=0$. Its matched occurrence in the other word comes at $v+1$, where $v$ is the next change after $u$ in that other word. Such a change must exist since the prefix counts agree. The required gap gives $2v+1>r(2u+1)$, so (4) fails.


Set $g(u)=\lfloor r(u+1/2)+1/2\rfloor$, the least integer $v$ giving strict separation. Count subsets by
$$
 C(i)=C(i+1)+C(g(i))\quad(1\le i<M),\qquad C(i)=1\quad(i\ge M).
$$
The terms omit and include $i$, respectively. Thus $2C(g(0))$ words force different states. The following bit counts round up after taking the base-two logarithm. The upper bounds use the fixed-surrogate program for individual updates.

| Levels | 100–101% lower | 100–101% upper | 99–101% lower | 99–101% upper |
|---:|---:|---:|---:|---:|
| 256 | 201 | 217 | 158 | 181 |
| 1,024 | 472 | 565 | 335 | 416 |
| 4,096 | 920 | 1,172 | 608 | 787 |

For fixed $R>r$, choose $c>1$ with $cr<R$ and a large constant $A$. Take one change from each full interval $[AR^j,cAR^j]$ for $j\ge0$ lying below $M$. The gaps suffice for all choices, including the initial gap. There are $(\log M)/\log R+O(1)$ intervals with $\log$ counts $j\log R+O(1)$ each. Hence the lower limit is at least $1/(2\log R)$. Take $R$ down to $r$.

For an upper bound choose the longest feasible next run in the slope test, ending at $\min(M,\lfloor r(a+1/2)+1/2\rfloor)$ when it starts after $a$. Each untruncated step advances by at least one and sends $a$ to $ra+O(1)$, with the endpoint at least $ra$ for $r>1$. From the first positive endpoint onward the logarithm at step $j$ is $j\log r+O_r(1)$, since the accumulated error in the logarithms is bounded by a convergent geometric sum. Each step contributes at most $j\log r+O_r(1)$ to the log state count in (2). Summing through $(\log M)/\log r+O_r(1)$ gives the matching upper limit.

## Checks and limits

The replay enumerates all $255$ positive-slope support patterns up to eight steps, traverses every reachable binary relay state, and checks one-step scalar separation with equal retained weights. A direct four-point implementation agrees on all 78,125 seven-sample continuations of zero over five levels. All knot partitions up to endpoint 13 are compared at five budgets. Random 400-sample histories at the three larger resolutions verify the packed implementation against direct cycle removal with integer arithmetic. Lean checks identifiability from all descending probes for arbitrary nonincreasing vectors with positive natural weights, plus the chord error identity. The written proof handles real weights and the optimal state count.

The starting reset, range-only model and half-cycle convention matter. Mean stress, an unknown initial state and material calibration errors lie outside the result. The optimized lower bound applies to machines exactly realizing a single convex surrogate. For individual updates the packing lower bound also covers arbitrary deterministic streaming machines. The continuation test checks every pair through eight bits at seven error ratios using direct cycle counts. A separate forward recursion counts words by their last change, cross-checking the backward bound.
