## Abstract

Two power-limited stores must jointly meet a nonnegative demand, without recharging. We study what a controller needs to know about future demand to serve every sequence that a planner with full knowledge could serve. If the stores have different fractional standing losses, one advance number suffices. It is the amount of fast-leaking energy that must be reserved for demands above the slower store's power limit. A finite menu of advance messages cannot in general replace that number exactly. With $M$ possible messages the sharp worst-case extra energy requirement, expressed as a fraction of initial fast-store energy and allowing arbitrary finite horizons, is $1/M$. For equal fractional losses, no forecast or extra capacity is necessary.

## Which losses change the problem?

Power limits restrict how quickly a store can discharge. Standing losses change how much of today's energy will be available tomorrow, even if the store does nothing. Let the initial energies be $A,B$, the per-slot output limits $P,Q>0$, and the fractions retained per slot $1\ge\alpha\ge\beta>0$, respectively. Energies are usable output units. For slots $t=0,\dots,T-1$, serve a nonnegative demand $d_t$ by $x_t+y_t=d_t$, with $0\le x_t\le P$ and $0\le y_t\le Q$. Discharge comes before retention, so next-slot energy in the first store is $\alpha(A_t-x_t)$, and analogously in the second. With no recharge, feasibility of a split is equivalent to
$$
\sum_t x_t\alpha^{-t}\le A,\qquad
\sum_t y_t\beta^{-t}\le B.
$$
Indeed all summands are nonnegative, so the final budgets imply every intermediate one.

Evans, Tindemans and Angeli [1, Theorem V.1] obtain a controller without future information for the discharge integrator, and [2, Eq. 1] also covers costs on recharge. Zachary [3, the model preceding Eq. 1] explicitly sets aside significant time-dependent leakage. Öztürk et al. [4, Eq. 1b] incorporate self-discharge in a wider storage model and study approximations of aggregate flexibility. Our question is narrower. For every feasible demand sequence, what advance information or extra fast-store energy suffices to decide the split online?

## One sufficient forecast

Suppose $d_t\le P+Q$. Let
$$
l_t=(d_t-P)_+,\qquad u_t=\min(d_t,Q),
\qquad W=\sum_t \beta^{-t} l_t .
$$
A demand above $P$ forces the second store to deliver at least $l_t$. Consequently $W\le B$ is necessary. The advance message is $W$ alone, known before slot zero. Initialize the optional budget $H=B-W$ in time-zero energy units. At each slot compute
$$
z_t=\min\{H,\beta^{-t}(u_t-l_t)\},\qquad
y_t=l_t+\beta^t z_t,\qquad H\gets H-z_t .
$$
Use the first store for the remainder. There is no additional forecast in this rule.

**Proposition.** The rule serves every feasible profile and gives an exact feasibility test. After checking the power limit and $W\le B$, rejection occurs precisely if the slow store runs out.

**Proof.** All schedules must spend the forced portion of the second store. Their remaining choices are exactly $0\le z_t\le\beta^{-t}(u_t-l_t)$ with total at most $B-W$. Each unit of $z_t$ saves $(\beta/\alpha)^t$ units of the first budget. These weights are nonincreasing. Spending the optional budget as early as possible maximizes the saving, by fractional knapsack or comparison of all prefixes. The rule therefore minimizes energy drawn from the first store among all splits respecting the second budget. Its second budget and both power limits hold by construction. $\square$

The ingredient here is elementary. The important feature is that the controller does not need future positions or sizes of individual peaks once it knows their weighted excess in total.

## A sharp cost for limited information

Fix $\alpha>\beta$ and an integer $M\ge1$. Allow an oracle that knows the entire future and sends one of $M$ possible messages before slot zero. A controller knows the model and horizon and sees the current and past demands. The comparison fleet has initial energies $A,B$. The controller may start with $A,(1+\delta)B$ at the same power limits. We require guaranteed service on every sequence feasible for the comparison fleet, for all powers, initial energies and finite horizons.

**Theorem.** The least nonnegative $\delta$ admitting such a controller is $1/M$. The bound still holds if the controller can see a fixed number of future slots at each decision.

**Upper bound.** For $B>0$ let $h=B/M$. Send the index $j$ of the interval $[jh,(j+1)h]$ containing $W$, using $0\le j<M$ with a fixed convention for shared endpoints. Allocate $H=B-jh$ to optional use. This is at least the exact optional budget, so the first store draws no more than before. The total second-store energy used is bounded by $W+B-jh\le B+h$. There is no change of power limits. If $B=0$ the split is already forced.

**Lower bound.** Take $P=Q=B=1$, $A=1+\alpha^{-k}$, and horizon $k+2$, with $k\ge1$. For any $s\in[0,1]$, request
$$
d_0=1,\qquad d_k=1+\beta^k s,\qquad
d_{k+1}=\alpha^{k+1}(1-s)
$$
and zero elsewhere. A planner uses $s$ from the first store now, $1$ from it at $k$, and the whole final demand from it. The second store supplies the two remainders. Both budgets are met with equality.

Consider a controller using $v$ from the first store at slot zero. The remaining second budget in initial units is $v+\delta$. The peak forces $s\le v+\delta$. Let $r=(\beta/\alpha)^k<1$. All future outputs from the second store contribute at most $r(v+\delta)$ in first-store budget units. Thus
$$
\alpha^{-k}+rs+1-s
\le 1+\alpha^{-k}-v+r(v+\delta).
$$
Equivalently $(1-r)v\le (1-r)s+r\delta$. Any two values $s_1\le s_2$ handled by the same first action obey
$$
(1-r)(s_2-s_1)\le\delta.
$$
In particular $\delta=0$ forces the first action to equal $s$ exactly. To see the quantitative obstruction without a measurability assumption, use $M+1$ equally spaced choices $0,1/M,\ldots,1$. At least two share the same message and therefore the same first action, giving $\delta\ge(1-r)/M$. Take $k$ arbitrarily large, beyond any fixed lookahead. Then $r$ tends to zero and the lower bound reaches $1/M$. $\square$

This is a worst case over horizons. The lower bound also shows why a small difference in fractional losses can matter in a sufficiently long horizon. At $\alpha=1,\beta=0.97,k=100$, four bits allow 16 messages. The example gives a lower bound of $5.9528\%$ extra fast-store energy to four decimal places, while $6.25\%$ always suffices. The retention numbers are illustrative. When $\alpha<1$, the construction can require very large $A$ at long horizons.

## The equal-retention boundary

If $\alpha=\beta=\rho$, scale outputs in slot $t$ by $\rho^{-t}$. The future slots have known lengths $\rho^{-t}$ and the two stores have time-zero energy budgets. After serving the current demand, choose the feasible split bringing the remaining normalized durations $A'/P$ and $B'/Q$ as close together as possible.

To see this is universal, for any subset of future slots with total scaled length $w$, feasible demand over that subset is bounded by
$$
\min(A',Pw)+\min(B',Qw).
$$
These inequalities for all subsets are sufficient by a flow network from a source to the two stores through budget arcs, onward to slots through the scaled power arcs, then to a sink through demand arcs. For a fixed subset of slots on the sink side, putting each store on its cheaper side gives precisely the two minima. The total $A'+B'$ after the current slot is fixed. The two minima sum to the minimum of $A'+B'$, $(P+Q)w$, $A'+Qw$ and $B'+Pw$. Below equal durations the smaller of the two mixed terms is $A'+Qw$, which increases as $A'$ increases. Above equal durations it is $B'+Pw$, which decreases. The chosen split therefore maximizes the bound for every subset simultaneously. Induction preserves all feasible continuations. This explains the boundary with the known forecast-free integrator case.

## Checks and limitations

The Python audit compares the policy against exact vertex enumeration of the two-store split polytope in 16,502 cases. Of these, 3,072 are feasible and each is replayed with four message budgets. It separately tests 726 forced first actions using residual feasibility. The Lean file proves the weighted exchange inequality for arbitrary rational lists, its dominance corollary and the separation bound given the two energy inequalities. The storage reduction and limiting argument remain in the paper.

The $1/M$ bound buys additional **initial energy in the fast store**. It does not price capacity, allow a larger inverter, protect against inaccurate forecasts of $W$, or describe statistical average performance. The rule assumes known constant retentions, exact demand at each slot and no charging. A fixed physical installation with a short horizon can need much less backup. Extending this information bound to three distinct loss rates remains open here.

## References

1. M. P. Evans, S. H. Tindemans and D. Angeli, [Minimising Unserved Energy Using Heterogeneous Storage Units](https://arxiv.org/abs/1807.09044), IEEE Transactions on Power Systems (2019).
2. M. P. Evans, S. H. Tindemans and D. Angeli, [Flexibility Framework with Recovery Guarantees for Aggregated Energy Storage Devices](https://arxiv.org/abs/2110.08549), IEEE Transactions on Smart Grid (2022).
3. S. Zachary, [Scheduling and dimensioning of heterogeneous energy stores, with applications to future GB storage needs](https://doi.org/10.1007/s12667-025-00734-7), Energy Systems (2025), [author manuscript](https://arxiv.org/abs/2112.00102).
4. E. Öztürk, T. Faulwasser, K. Worthmann and K. Rheinberger, [Alleviating the Curse of Dimensionality in Minkowski Sum Approximations of Storage Flexibility](https://arxiv.org/abs/2311.01614), IEEE Transactions on Smart Grid (2024).
