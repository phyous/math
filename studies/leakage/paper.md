## Abstract

How much of the future does a dispatch controller need to know to match a planner? We consider discharge without recharging under per-store power limits and fractional standing losses. For any fixed number $k$ of stores, one advance message of $O_k(\log(1/\varepsilon))$ bits suffices for all finite horizons with an extra fraction $\varepsilon$ of initial energy in every store except the slowest leaking. We construct schedules with at most one priority reversal per pair and encode the energy used at reversals. For any $k$ distinct loss rates a fixed installation can require at least $(k-1)\log_2(1/\varepsilon)-O(1)$ bits even with extra energy in every store and fixed lookahead. A matching upper bound up to an additive constant holds uniformly over installations when every store receives extra energy, by coding splits at an optimal vertex. For two stores with unequal rates the worst-case extra fraction in the faster store alone is exactly $1/M$ with $M$ correct messages. We also quantify error in the input to the encoder. The sharp two-store obstruction uses peaks within $\beta^k$ of a fixed power cap at gap $k$ and fast retention $\beta$.

## Which losses change the problem?

Power limits restrict how quickly a store can discharge. Standing losses change how much of today's energy will be available tomorrow, even if the store does nothing. Let the initial energies be $A,B$, the per-slot output limits $P,Q>0$, and the fractions retained per slot $1\ge\alpha\ge\beta>0$, respectively. Energies are usable output units. For slots $t=0,\dots,T-1$, serve a nonnegative demand $d_t$ by $x_t+y_t=d_t$, with $0\le x_t\le P$ and $0\le y_t\le Q$. Discharge comes before retention, so next-slot energy in the first store is $\alpha(A_t-x_t)$, and analogously in the second. With no recharge, feasibility of a split is equivalent to
$$
\sum_t x_t\alpha^{-t}\le A,\qquad
\sum_t y_t\beta^{-t}\le B.
$$
Indeed all summands are nonnegative, so the final budgets imply every intermediate one.

Evans, Tindemans and Angeli [1, Theorem V.1] obtain a controller without future information for the discharge integrator, and [2, Eq. 1] also covers costs on recharge. Zachary [3, the model preceding Eq. 1] explicitly sets aside significant time-dependent leakage. Öztürk et al. [4, Eq. 1b] incorporate self-discharge in a wider storage model and study approximations of aggregate flexibility. A recent [two-store preprint](https://doi.org/10.5281/zenodo.24978709) studies finite preview with transfers and conversion losses. A separate [aggregation study](https://evidencepress.org/releases/storage-fleet-standing-loss/) asks how many empty rechargeable stores can represent the same feasible set. Here we keep all the stores and limit the information sent to a controller. For every feasible demand sequence, what advance information or extra fast-store energy suffices to decide the split online?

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
These inequalities for all subsets are sufficient by a flow network from a source to the two stores through budget arcs, onward to slots through the scaled power arcs, then to a sink through demand arcs. For a fixed subset of slots on the sink side, putting each store on its cheaper side gives precisely the two minima. The total $A'+B'$ after the current slot is fixed. The two minima sum to the minimum of $A'+B'$, $(P+Q)w$, $A'+Qw$ and $B'+Pw$. If $A'/P\le B'/Q$, the subset capacity is
$$
\min\{(P+Q)w,\ A'+Qw,\ A'+B'\}.
$$
This follows by considering $w$ below, between and above the two durations. With fixed sum this is nondecreasing in $A'$ up to equality of the durations. Interchange stores above equality. The chosen split therefore maximizes the bound for every subset simultaneously. Induction preserves all feasible continuations. This explains the boundary with the known forecast-free integrator case.

## What if the forecast itself can be wrong?

The result in the study assumes an oracle that knows the right category. Consider the variant where the encoder sees **only** one estimate $\widehat s$ of $s=W/B$ before demand begins, with $|\widehat s-s|\le\eta$. Here $B>0$ and the controller sees one of $M$ messages from this encoder. It has the same online demand information as before. With unequal retentions, fixed finite lookahead, and the same worst case over all finite horizons and installations, the least extra fraction of initial fast-store energy in this variant is
$$
 \delta_*=\theta+\frac{1-\theta}{M},\qquad \theta=\min(2\eta,1).
$$

For $\eta<1/2$, clamp the estimate to $[\eta,1-\eta]$ and partition this interval into $M$ equal bins with a fixed tie rule. Clamping keeps the estimation error at most $\eta$ since $0\le s\le1$. Expand the received bin by $\eta$ on each side. Its width is $\delta_*$. With lower endpoint $l$, give the greedy policy optional budget $B(1-l)$. It has at least the optional budget of the exact planner and uses at most $B(1+\delta_*)$ including the compulsory budget. For $\eta\ge1/2$ use $[0,1]$ throughout.

Conversely use the common-prefix demands above. Feed the encoder the $M+1$ evenly spaced values from $\eta$ to $1-\eta$, inclusive. Two share a message. At the smaller estimate choose the true $s$ lower by $\eta$, and at the larger choose it higher by $\eta$. Both are admissible and the true separation is at least $\delta_*$. At $\eta\ge1/2$ use the common estimate $1/2$ and the two extremes of truth. Initial demands, the installation, horizon and any fixed amount of lookahead can be identical. The two first-action inequalities above therefore give $\delta\ge[1-(\beta/\alpha)^k]\delta_*$. Take the gap $k$ arbitrarily large to finish.

Sixteen perfect messages cost 6.25% in the worst case. With an input estimate of $W$ known only to within 1% of $B$ this becomes 8.125%, or 15.625% for a 5% estimation bound. If the forecast can be arbitrarily wrong, doubling the fast energy may be necessary. A guaranteed error in this particular scalar is a strong extra assumption. These are worst cases for the model, not measured operating reserves.

## What if demand is rounded?

The sharp family uses peaks at most $\beta^k$ above the slow store's cap. Even coarsely spaced demands can impose a positive cost. Take $A=2$, $P=Q=B=\alpha=1$, $\beta=0.97$, $r=\beta^k$. Use the profiles
$$
  d_0=1,\quad d_k=q_j+1,\quad d_{k+1}=h_j,\quad
  q_j=j/100,\quad h_j=\lfloor100(1-q_j/r)\rfloor/100
$$
for $j=0,\ldots,\lfloor100r\rfloor$ and zero elsewhere. The planner can use $q_j/r$ of the slow store initially, one at the peak and $h_j$ at the end. The fast budget is then used exactly. Each peak identifies its own label after the initial choice is committed.

Now let the controller have an additional slow power $g$, extra slow energy $e$ and extra fast energy $\delta$. Its first slow output $v$ must obey
$$
 v\ge L_j-\delta,\qquad (1-r)v\le U_j+r\delta,\qquad
 L_j=(q_j-g)_+/r,\quad U_j=1+e-h_j-q_j.
$$
The first inequality pays for the peak. The second bounds future output by the energy remaining at the peak. Both $L_j,U_j$ are nondecreasing since $h_j$ drops by at least $0.01$ per step. A common message for $i\le j$ requires $\delta\ge(1-r)L_j-U_i$.

At $M=16$, $e=g=0$ and gap 60 the exact minimum for this family is $4.2797134\%$ to the digits shown. At $g=0.01$ that obstruction vanishes, but gap 36 still requires $1.8191569\%$. For each positive optimum $d$ the file `grid.py` certifies 17 ordered labels with every adjacent threshold at least $d$. Thus no two may share a message below $d$. For the matching upper bound the script exhibits a partition into at most 16 consecutive groups. In a group ending at $j$ use $v=\max(0,L_j-d)$, then use $\min(1,r(v+d))$ from the fast store at the peak and the slow store for the final demand. The script checks every label. These are optima for finite families and lower bounds for larger classes containing them. The lower bounds hold for any lookahead shorter than the gap.

## A finite message for any number of stores

A controller might seem to need a new forecast every time a different pair of stores changes priority. Even a very long horizon admits a fixed message length. We now give an upper bound, followed by a lower bound that grows with the number of distinct retention factors.

Number the stores $0,\ldots,k-1$ from slowest to fastest leakage, breaking ties arbitrarily. The per-slot power limits $P_i$ and time-zero energy budgets $E_i$ are positive. Empty stores can be omitted. In slots $t=0,\ldots,T-1$ we need
$$
 0\le x_{it}\le P_i,\qquad \sum_i x_{it}=d_t,\qquad
 \sum_t \alpha_i^{-t}x_{it}\le E_i,\qquad
 1\ge\alpha_0\ge\cdots\ge\alpha_{k-1}>0 .
$$
The model and horizon are known, and the encoder sees the whole demand profile. The controller sees its single message and the demands as they arrive. A message selects a deterministic causal policy, with no other transmission. We count messages, allowing exact arithmetic and unrestricted offline computation.

**Fleet theorem.** Let $k\ge2$, $0<\varepsilon\le1$, $L=k(k-1)/2$ and $m_i=\lceil i/\varepsilon\rceil$ for $i\ge1$.

1. Every feasible profile can be served online with at most $(1+\varepsilon)E_i$ in stores $i\ge1$ and the original $E_0$ in the slowest. It suffices to use
$$
   (k-1)^L \prod_{i=1}^{k-1}\binom{m_i+i}{i}
$$
messages, independent of the horizon, rates and power limits.
2. For **any** fixed strictly ordered retentions, some fixed installation with equal power limits needs at least $c\varepsilon^{-(k-1)}$ messages for all sufficiently small $\varepsilon$, for a constant $c>0$. This remains true if all stores get the extra fraction and if any fixed lookahead is allowed. The installation and constant can depend on that lookahead.

At fixed $k$ and strictly ordered rates, the worst-case number of bits has order $\log(1/\varepsilon)$. The leading coefficient in base two lies between $k-1$ and $L$. The two-store theorem gives the sharper exact message count for its version of the guarantee. For $k\ge3$ the gap here concerns the guarantee without extra energy in store zero. We close it below for the variant allowing all stores extra energy.

### Step 1. An offline witness whose priorities cross once

A permutation lists stores in order of use. In that order fill each up to its power limit or the remaining demand, whichever is smaller. Within a slot we allow mixtures of these allocations. Think of time as continuous from 0 to $T$ for this proof, with both demand and the cost per unit $\alpha_i^{-t}$ held constant throughout slot $t$. Taking the slot average gives an ordinary discrete allocation and the budgets are unchanged. This bookkeeping adds no information about future slots.

We claim that some feasible witness begins with order $k-1,\ldots,0$ and ends with order $0,\ldots,k-1$, exchanging adjacent pairs exactly once each. Swaps can coincide or occur at either endpoint. The witness always uses the current permutation greedily.

Subdivide each slot into $n$ equal pieces. Take the linear program of the displayed constraints with a separate rate on each piece, weighting each rate by $1/n$ in the budgets. Feasibility follows by duplicating the original allocation. Let $b=\alpha_{k-1}$ and let $v=1,\ldots,nT$ be the serial piece index. Minimize the sum of the rates weighted on each piece by
$$
     (i+1)v b^{-t}/n .
$$
By finite linear programming duality, for some budget multipliers $\mu_i\ge0$ an optimal solution on each piece minimizes the linear cost with unit prices
$$
    c_i=(i+1)v b^{-t} + \mu_i \alpha_i^{-t}.
$$
Indeed, relaxing the budget constraints with these multipliers separates the minimization over the pieces, leaving the box and demand constraints on each one. A primal optimum achieves the dual value after relaxation by complementary slackness. With distinct prices, increasing price order gives the unique greedy minimizer.

For $i>j$ the sign of $c_i-c_j$ is the sign of
$$
 (i-j)v(\alpha_j/b)^t+\mu_i(\alpha_j/\alpha_i)^t-\mu_j .
$$
This increases strictly with the piece index. In particular, at most $L$ pieces have any price tie. Replace the allocation on each tied piece by any greedy minimum in price order, resolving ties by a permutation. This can raise store $i$'s total use by at most $L P_i\alpha_i^{-(T-1)}/n$. Pairwise order can only change by moving the higher index later. Insert adjacent swaps at boundaries to implement these changes, including the initial and final permutations at times zero and $T$. Such a sequence exists by moving each desired next entry left past exactly the entries out of order with it. Each pair crosses once over the augmented sequence.

There are finitely many sequences of $L$ swaps. Along a subsequence as $n\to\infty$ the sequence is fixed and all $L$ swap times converge in $[0,T]$. For that sequence the slot averages depend continuously on the times, including collisions and endpoints. The tied-piece error vanishes for the fixed instance. This proves the claim, with no genericity assumption on demands or retentions.

### Step 2. Encode amounts instead of times

Fix such a witness. Let $X_i(u)$ be its cumulative energy use in time-zero units through continuous time $u$. Number the swaps $s=1,\ldots,L$ at times $\tau_s$. At swap $s$ the higher-index store $i$ moves one position later in the list. Call this its $\ell$-th demotion. It is demoted exactly $i$ times. For $i\ge1$ put $h_i=E_i/m_i$. Send the adjacent positions of the swaps and the integers
$$
      q_s=\lfloor X_i(\tau_s)/h_i\rfloor .
$$
For each $i$ its $i$ entries are nondecreasing and belong to $\{0,\ldots,m_i\}$. Counting nondecreasing lists and allowing $k-1$ positions per swap gives the message bound. The times themselves are not sent.

The decoder begins at the initial permutation. Let $p$ be the number of swaps it has passed and $Y_i(u)$ its cumulative use. It follows the current greedy allocation until the slot ends or any **later** swap $s>p$ reaches its threshold
$$
      Y_i(u)=H_s=(q_s+\ell)h_i .
$$
When a threshold is reached, jump to the permutation just after swap $s$, passing the intervening swaps as well. If several thresholds are reached, take the furthest. At a slot boundary process any thresholds there before continuing. All tests use just the message and present or past demands. Piecewise constant rates give the next threshold by division. Store zero has no threshold.

**Why the decoder cannot run ahead.** Let $a$ count the witness swaps through the present time, and $n_i(a)$ count store $i$'s demotions among the first $a$. We prove
$$
      p\le a,\qquad Y_i-X_i\le n_i(a)h_i,                 \tag{1}
$$
where the right side is zero for store zero. Initially all uses vanish. As long as $p\le a$, there are two cases on any interval between events.

* With no demotion of $i$ between $p$ and $a$, it can only have moved earlier from the decoder's permutation to the witness's. Its greedy rate in the decoder is at most its rate in the witness. The difference $Y_i-X_i$ cannot increase.
* Otherwise one such demotion $s$ is still monitored. Up to the next event,
$$
 Y_i\le H_s\le X_i(\tau_s)+\ell h_i\le X_i(u)+n_i(a)h_i .
$$

A witness swap can only increase the permitted upper bound. At a threshold event the decoder cannot pass a swap $s>a$. Otherwise for that swap's store $i$ one would have $n_i(a)\le\ell-1$ and
$$
  Y_i\le X_i(u)+(\ell-1)h_i
       \le X_i(\tau_s)+(\ell-1)h_i < H_s .
$$
The last inequality is strict even if the forecast lies on a bin edge. Simultaneous witness swaps can be processed first, since uses are continuous. This proves (1) by induction over finitely many events. At the end $i h_i\le\varepsilon E_i$ for $i\ge1$. Nonnegative consumption ensures that terminal budget bounds imply all intermediate bounds. This proves the upper claim.

### Step 3. Why a message has to distinguish many profiles

Fix distinct retentions in the stated order. Set $P_i=1$. Define positive prices $p_i=(\alpha_i/\alpha_0)^i$ and per-unit slot costs $w_{it}=p_i\alpha_i^{-t}$. We construct profiles for which a planner minimizes these prices in every slot and spends each budget exactly.

At time $t=i$ for $1\le i<k$, stores zero and $i$ have equal cost, with every other cost strictly above or below theirs. Indeed $w_{jt}/w_{0t}=(\alpha_0/\alpha_j)^{t-j}$. Use every cheaper store fully, leave more expensive ones idle, and divide one unit between the two tied stores. Store $i$ supplies $1/2+z_i$ and store zero supplies $1/2-z_i$, where $|z_i|\le1/(4k)$. All these choices give exactly the same demands.

Choose a separate later slot $T_j$ for each store $j$, after the fixed lookahead and late enough that all prices are distinct. Such slots exist since unequal exponential rates eventually separate. In slot $T_j$ use every cheaper store fully, every more expensive store at zero and $j$ initially at $1/2$. Demand in all unmentioned slots is zero. Define $E_j$ as total discounted use in this plan at $z=0$. For general $z$, the change in early use is
$$
   D_i=z_i\alpha_i^{-i}\quad(i\ge1),\qquad
   D_0=-\sum_{i=1}^{k-1}z_i\alpha_0^{-i}.
$$
Change store $j$'s rate in its later slot to $1/2-\alpha_j^{T_j}D_j$, adjusting that demand accordingly. These rates stay in $[1/4,3/4]$. All budgets are again exactly exhausted and the selections are still cheapest. The installation, horizon and entire early demand record are common to the family.

Compare any controller serving one profile with up to $(1+\varepsilon)E_i$ for every store. Write $x$ for the plan and $y$ for its allocations, and put $M_0=\sum_i p_i E_i$. The excess cost in a slot is
$$
  \Delta_t=\sum_j (w_{jt}-w^*_t)(y_{jt}-x_{jt})\ge0 ,
$$
using the marginal cost $w^*_t$ of the tied pair or partial store. At zero demand set $\Delta_t=0$. Every term at a nonzero demand is nonnegative since all cheaper stores in the plan are full and dearer ones idle. Summing gives $\sum_t\Delta_t\le\varepsilon M_0$. Moreover each store's own total cost change has absolute value at most $\varepsilon M_0$. The upper bound follows from its budget, and the lower bound follows since the total change is nonnegative while the other increases sum to at most $\varepsilon M_0$.

For the finite set of nonzero-demand slots let $K$ bound $\max(w_{jt},w_t^*)/|w_{jt}-w^*_t|$ for all strictly unequal pairs. This is uniform over $z$. Each nonmarginal change in absolute cost is at most $K\Delta_t$. In a late slot the sole partial store's change also has this bound, by conservation of demand and summing the other terms with the common factor $w_t^*$. Thus for store $i\ge1$ only its own early tie escapes the bound. Subtracting the other slots from the total gives
$$
   |y_{ii}-(1/2+z_i)|\le (1+K)M_0\varepsilon / w_{ii}.
$$
With the same message, the controller must make identical early decisions. A grid in the $(k-1)$-dimensional box of $z$ with spacing strictly greater than twice the largest of these bounds requires distinct messages. This proves the lower claim. This is a fixed-installation result and its constants need not be useful at practical accuracies. If a randomized controller must succeed with probability one on each input, fix its random seed in the intersection of the finitely many success events on the grid. The same lower bound follows. This argument gives no expected-loss result.

## The sharp bit count with a reserve in each store

We now determine the leading constant when all $k$ stores receive the same relative energy reserve. The number of messages still bounds an entire horizon. No extra power is allowed.

**Theorem.** Fix $k$ and $1\ge\alpha_0>\cdots>\alpha_{k-1}>0$. Over all positive budgets, powers and finite horizons, with initial energy $(1+\varepsilon)E_i$ everywhere, the least worst-case message length in bits is
$$
      (k-1)\log_2(1/\varepsilon)+O_{k,\alpha}(1)
      \qquad (0<\varepsilon\le1).
$$
The lower bound holds even with fixed lookahead, with the constant then allowed to depend on it.

The preceding profiles prove the lower bound. For the upper bound, sending every time at which a price order matters would introduce unnecessary bits. The idea is to transmit a time together with an amount. The less comparable the stores at that time, the fewer amounts have to be distinguished.

### Where a split can occur

For each feasible demand profile take a vertex $x$ of the feasible polytope minimizing total time-zero use. Linear programming duality as in Step 1 shows that it minimizes cost in each slot at prices $\lambda_i\alpha_i^{-t}$, where $\lambda_i$ is one plus a nonnegative budget multiplier. All are positive. Call an entry partial if $0<x_{it}<P_i$. All partial stores in a slot have the same unit price $\sigma_t$.

The bipartite graph joining stores to slots at partial entries is a forest. Indeed, restrict the budget rows and slot balances to these entries. Scale the store rows by $\lambda_i$, the slot rows by $-\sigma_t$ and the columns by $1/\sigma_t$. Each column now has one $+1$ and one $-1$. A cycle would give a nonzero direction preserving all those equations, after undoing the column scaling. Both signs would be feasible for small displacements, contradicting the choice of a vertex. In particular, if we connect the partial stores at each slot in any path, the union of these paths is a forest on the $k$ stores. To see this, each connected component stays connected on its stores and replacing a slot of degree $d$ by $d-1$ edges removes one vertex and one edge. There are at most $k-1$ links, including multiplicities.

### On which slots does the price order matter?

Let $B_i(t)=E_i\alpha_i^t$ be the physical output bound obtained from energy alone, and set $\delta=\varepsilon/(2k)$. Mark a slot if some pair of bounds has smaller divided by larger at least $\delta$. The marked list is known to the controller in advance. Its length $H$ is $O_{k,\alpha}(1+\log(1/\varepsilon))$ because the log ratio for each pair changes by a fixed nonzero amount per slot.

In every unmarked slot fill the stores in decreasing order of $B_i(t)$ to their power limits or until demand is met. Denote the allocation by $y$. If $y_{it}>x_{it}$ then all preceding stores are full under $y$ and the excess is at most the sum of $x_{jt}$ on later stores. For each such $j$,
$$
 \frac{x_{jt}}{B_i(t)}
    = \frac{B_j(t)}{B_i(t)}\frac{x_{jt}}{B_j(t)}
    \le\delta\frac{x_{jt}}{B_j(t)} .
$$
Summing first over slots, each $j$ accounts for at most $\delta$ of the budget fraction of $i$. Thus at most $(k-1)\delta E_i$ of extra discounted energy per store is needed here.

On marked slots transmit the order of the prices, including ties, as counted below. On any slot with a tie send also which stores are full, empty and partial. This costs a bounded factor in message count, since no pair can tie twice. At distinct prices use the unique greedy minimum. At a tie set the full and empty entries as prescribed. A single partial entry is fixed by the remaining demand.

If several entries are partial, form their path in decreasing order of $B_i(t)$, breaking ties by index. For each consecutive pair $i,j$ send the time and one integer
$$
     q=\left\lfloor
            \frac{\sum_{l\ {\rm after}\ i}x_{lt}}{\delta B_i(t)}
        \right\rfloor ,
$$
where the sum uses only this path. When $D$ units of residual demand remain at $i$, set
$$
      y_{it}=\min\{P_i,\max\{0,D-q\delta B_i(t)\}\}
$$
and subtract this from $D$. Give the last entry the final residual.

At each step $D$ lies between zero and the corresponding witness residual. This holds at the start with equality. Without clipping, the new residual is the rounded tail, at most the witness tail. Clipping the output to zero leaves no more than the rounded tail. Clipping it to $P_i$ leaves at most the witness tail since $x_{it}\le P_i$. In every case the excess at $i$ is at most $\delta B_i(t)$ by the downward rounding error. Thus the last output respects its cap and has no excess. There are at most $k-1$ rounded entries across all slots. This adds at most $(k-1)\delta E_i$ per store. Together both parts cost less than the reserve, and nonnegativity guarantees feasibility at every intermediate time.

### Why there is no extra logarithm

The choice of marked forest has bounded cost depending only on $k$. On a link $i,j$, at time $t$ there are at most $1+k B_j(t)/(\delta B_i(t))$ choices of the integer. Summing over possible marked times with $B_i(t)\ge B_j(t)$ gives at most
$$
     H+\frac{k}{\delta}\sum_{t\ge0}
       \frac{\min(B_i(t),B_j(t))}{\max(B_i(t),B_j(t))}
     \ \le\ H+\frac{2k}{\delta(1-\rho_{ij})},
     \qquad
     \rho_{ij}=\frac{\min(\alpha_i,\alpha_j)}{\max(\alpha_i,\alpha_j)} .
$$
The last bound sums the two geometric tails on either side of the real equality time, extending to all integer times if necessary. Each link, **including its time**, thus costs $O_{k,\alpha}(1/\varepsilon)$ choices.

If the marked forest has $k-1$ links it spans the stores. On each link the prices agree at the encoded time, so these times determine all the $\lambda_i$ up to common scaling. This recovers every price order. With at most $k-2$ links send, for each pair, the position of its one possible order change among the $H$ marked slots, allowing equality. At most $(2H+1)^{k(k-1)/2}$ possibilities suffice. This is $O_{k,\alpha}(1/\varepsilon)$, absorbed by the unused power. The total number of messages is $O_{k,\alpha}(\varepsilon^{-(k-1)})$ in both cases. A single index into these possibilities, using the known installation, needs only the ceiling of the base-two logarithm. This proves the theorem. $\square$

### When can the slowest store keep its original budget?

For a fixed installation with $\alpha_0<1$, the same upper exponent holds with no extra energy in store zero, uniformly over the horizon. The implicit constant in this statement may depend on the powers and budgets. Choose $t_0$ such that $B_i(t)\le P_i$ for every store at every $t\ge t_0$. Use the optimal vertex above. In the first $t_0$ slots send the statuses and leave one partial entry per split as the residual, choosing store zero whenever it is partial. Round the other partial entries upwards in units $\varepsilon B_i(t)/(k-1)$, clipping at power and remaining demand. If the residual runs out, the remaining rates are zero. The last store never needs more than planned and there are at most $k-1$ rounded entries. Each uses $O_k(1/\varepsilon)$ possibilities. At the end of this prefix the remaining augmented budgets in time-zero units dominate those of the witness.

Discard any remaining budget above $E_i$ for each store. All subsequent power limits are redundant. Fill demand from the fastest leaking store first, to exhaustion, then from the next fastest and so on. To prove this rule, take any feasible remaining plan and move an amount $z$ of a faster store into the current slot $t$, displacing $z$ from a slower store. Use available slack of the faster store first. If future output must be reduced to pay the balance, replace the removed amounts by equal outputs of the slower store. For a later slot $u$ each replaced unit costs the slower store $\alpha_{\rm slow}^{t-u}$ in slot-$t$ units, at most the $\alpha_{\rm fast}^{t-u}$ freed. Hence the released amount $z$ suffices. Repetition enforces the greedy order slot by slot. For a fixed finite horizon one may just code the entire horizon as the prefix even if $\alpha_0=1$.

Uniformity over installations when only the faster stores receive extra energy remains open here. The earlier crossing construction is uniform even as the rates approach one another. The sharp all-store argument uses distinct rates and its constant deteriorates as two rates coalesce.

## Checks and limitations

The Python audit compares the policy against exact vertex enumeration of the two-store split polytope in 16,502 cases. Of these, 3,072 are feasible and each is replayed with four message budgets. It separately tests 726 forced first actions using residual feasibility. The decoder replay in `fleet.py` tries every possible adjacent swap sequence through five stores, with two random rational schedules per sequence. Of 1,574 trials, 1,333 have coincident swaps. The decoder skips 3,593 intermediate swaps and exceeds an original budget in 1,546 trials. All meet the augmented bounds. The audit checks (1) on a common refinement of the two schedules. A separate test constructs 363 forcing profiles for two through six stores, verifying the shared prefix, strict price gaps away from ties and exact budgets. These tests take the witness as given. The linear programming existence argument and limiting step are on paper.

An independent implementation in `eliminate.py` uses exact Fourier–Motzkin elimination to search for the witnesses themselves in 2,880 three-store cases, including equal rates. It runs the decoder with reserves of one half, one third and one seventh. All 8,640 runs passed, with 3,560 skipped swaps and 8,021 cases using some reserve. The separate all-store test `sharp.py` covers 400 rational instances with two to six stores. It includes 6,049 unmarked slots, of which 749 changed allocations, 104 ties of three or more partial stores and 167 clipping operations. In 282 trials a spanning tree of marked ties recovered the prices. Every trial used some of the reserve. These tests check constructed vertices and the decoder, not every possible optimal face.

The Lean file proves the exchange inequality for arbitrary rational lists, its dominance corollary and the two-profile separation bound given the energy inequalities. For the fleet proof it checks the arithmetic of the thresholds, the two error cases including the greedy rate comparison and the recovery of the deviation at a tie given the other bounds. It does not formalize the complete dispatch algorithm.

The guarantees concern **initial energy** at fixed power. They assume constant known retention factors, discharge only, exact demand as each slot arrives and correct messages for the specified encoder. The noisy variant bounds error in one forecast input. There is no guarantee for corrupted messages. These are worst cases, with no statistical model for demand, economic cost calculation or measured installation data.

## References

1. M. P. Evans, S. H. Tindemans and D. Angeli, [Minimising Unserved Energy Using Heterogeneous Storage Units](https://arxiv.org/abs/1807.09044), IEEE Transactions on Power Systems (2019).
2. M. P. Evans, S. H. Tindemans and D. Angeli, [Flexibility Framework with Recovery Guarantees for Aggregated Energy Storage Devices](https://arxiv.org/abs/2110.08549), IEEE Transactions on Smart Grid (2022).
3. S. Zachary, [Scheduling and dimensioning of heterogeneous energy stores, with applications to future GB storage needs](https://doi.org/10.1007/s12667-025-00734-7), Energy Systems (2025), [author manuscript](https://arxiv.org/abs/2112.00102).
4. E. Öztürk, T. Faulwasser, K. Worthmann and K. Rheinberger, [Alleviating the Curse of Dimensionality in Minkowski Sum Approximations of Storage Flexibility](https://arxiv.org/abs/2311.01614), IEEE Transactions on Smart Grid (2024).
