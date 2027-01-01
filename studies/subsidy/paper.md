## Abstract

An allocation rule may ask bidders to accept rising prices or to pass up decreasing compensations. The second option can greatly increase welfare under obvious strategyproofness, at the cost of paying people who receive no service. We quantify the necessary outside funding.

Let $n$ be the number of bidders and allow expected net payments to them of at most $\Lambda$ times expected optimal welfare. In downward-closed binary allocation the best worst-case welfare factor, under ex-post individual rationality and universal obvious strategyproofness, is
$$
\Theta\left(g(\log n)+g\left(\frac{n}{1+\Lambda}\right)\right),
\qquad g(x)=1+\frac{\log(1+x)}{\log(2+\log(1+x))}.
$$
The lower bound allows known independent and identically distributed values. The upper bound is prior-free and even limits gross payments on each profile. When the second term dominates asymptotically, its leading constant is one. Thus even funding equal to $n^\alpha$ times optimal welfare, for fixed $0\le\alpha<1$, leaves a factor asymptotic to $(1-\alpha)\log n/\log\log n$. With no outside funding the same leading constant holds under exact balance.

## 1. Two ways to learn a value

A seller faces bidders who each want service or no service. The collection $\mathcal F$ of feasible sets of winners is public, nonempty and closed under taking subsets. Bidder $i$ has private value $v_i\ge0$. A payment $p_i$ is positive if the bidder pays and negative if the bidder receives funds. With service decision $x_i\in\{0,1\}$ the bidder has utility $v_ix_i-p_i$. Define
$$
f(v)=\max_{S\in\mathcal F}\sum_{i\in S}v_i,\qquad
w=\sum_i v_ix_i,\qquad
d=-\sum_i p_i,\qquad b=\sum_i(-p_i)_+ .
$$
The quantities are optimal welfare, realized welfare, net deficit and gross outflow respectively. Transfers are excluded from welfare. Write $F=\mathbb E f(v)$, $W=\mathbb E w$, $D=\mathbb E d$ and $B=\mathbb E b$, taking expectations over any values and randomization in use. We assume finite expectations and compare instances with $F>0$. Ex-post individual rationality, abbreviated IR, means nonnegative utility for every bidder on prescribed play for every profile and random seed. In particular
$$
B\le W+D. \tag{1}
$$

Consider the extensive-form model of [Li](https://doi.org/10.1257/aer.20160425), as specified for binary allocation in [Afshinmehr et al.](https://arxiv.org/abs/2612.15114v1), Appendix A.1, and [Zhang](https://arxiv.org/abs/2612.30975v1), Section 2. At an information set of earliest departure, the worst utility from following a prescribed strategy must weakly exceed the best utility from the alternative. We call this obvious strategyproofness, or OSP. We assume perfect recall, finite prescribed play, measurable strategies and outcomes, and randomization independent of values giving an OSP mechanism at every fixed seed. Simultaneous action can be serialized with actions hidden. Computation is unrestricted.

[Afshinmehr et al., Theorems 7.1 and 8.1 and Appendix A](https://arxiv.org/abs/2612.15114v1) give order $\log n/\log\log n$ for ascending clock auctions, extending their lower bound to OSP under IR when the mechanism never pays bidders. A clock can increase a price and keep the bidder available on acceptance. Rejection permanently removes the bidder. [Zhang, Theorems 1 and 2](https://arxiv.org/abs/2612.30975v1) obtains the much smaller order $\log\log n/\log\log\log n$ for OSP with unrestricted transfers, using offers of decreasing compensation for remaining unserved. Rejection of service can now preserve later options. The difference between these results makes the source of the compensation consequential. For example, allowing a bidder to be paid still leaves open whether the other bidders can finance the improvement.

For the class forbidding payments to bidders, Theorem 8.1 and Corollary A.9 of Afshinmehr et al. already give the lower bound with **every** leading coefficient $\gamma<1$ for arbitrarily large $n$. We do not claim that endpoint constant as new. A zero budget for *net* transfers here still permits payments financed by other bidders. The argument must control such transfers even at $\Lambda=0$ and must track their effect as the permitted deficit grows. On the upper side we optimize the sampling probability in the earlier window construction.

### Theorem 1

For every $n$ and $\Lambda\ge0$, put
$$
r=\frac{n}{1+\Lambda},\qquad U=g(\log n),\qquad V=g(r).
$$
Use natural logarithms. The smallest worst-case approximation factor for universally OSP, ex-post IR mechanisms is of order $U+V$ with absolute constants. This holds both for known iid values subject to
$$
D\le \Lambda F \tag{2}
$$
and for prior-free mechanisms guaranteeing the factor and budget on every profile in expectation over the random seed. In the former case the factor is $F/W$. In the latter it is the supremum of $f(v)/\mathbb E[w\mid v]$.

* The same prior-free upper bound satisfies $b\le\Lambda f(v)$ for every profile and seed, and $\mathbb E[b\mid v]\le\Lambda\mathbb E[w\mid v]$.
* Along every sequence with $V/U\to\infty$, the best factor in either model is $(1+o(1))V$. More generally the lower bound is $(1-o(1))V$ whenever $r\to\infty$.
* The lower bounds hold with finite-support iid values, or with positive, absolutely continuous iid values. The public feasibility family may depend on $n,\Lambda$.
* At $\Lambda=0$ imposing $\sum_i p_i=0$ on every profile and seed still gives factor $(1+o(1))\log n/\log\log n$. This last upper bound redistributes receipts and makes no claim of zero gross outflow.

The leading constant assertion does not resolve the constants in the region $V=O(U)$. For instance a budget $n/(\log n)^2$ already attains the unrestricted order. A budget $n^{0.99}$ still leaves order $\log n/\log\log n$ as $n$ tends to infinity. Budgets here are measured in multiples of welfare.

## 2. A price interval with leading constant one

We first optimize the sampling proportion in the Window auction of [Afshinmehr et al., Algorithm 7 and Lemmas 7.3–7.5](https://arxiv.org/abs/2612.15114v1). The improvement in the constant is useful even without compensation.

**Lemma 2.** Suppose $0<l\le h$ and $R=h/l$. There is an OSP rule making no payments to bidders with expected welfare at least
$$
\frac{f(u)}{A(R)},\qquad u_i=\min(v_i,h)\mathbf 1_{\{v_i\ge l\}},
$$
where $A(R)=O(g(R))$ and $A(R)\sim\log R/\log\log R$ as $R\to\infty$.

**Proof.** Choose
$$
p=\min\{1/2,(\log(2+\log R))^{-1/2}\}
$$
and take $\beta>1$ satisfying
$$
\frac{\beta\log\beta-\beta+1}{\log(R\beta)}=\frac{p}{1-p}. \tag{3}
$$
The left side increases continuously from zero to infinity. Indeed the numerator is $\int_1^\beta z\log z\, dz/z$. Thus the ratio averages the increasing function $z\log z$ with measure $dz/z$ and an additional mass $\log R$ of value zero.

Independently for each eligible bidder, meaning one with feasible singleton, take a sample with probability $p$. Exclude a sampled bidder at zero payment and ask for the value, assigning score $Z_i=u_i/\beta$. Otherwise draw $z$ from $[l/\beta,h]$ with density $1/(z\log(R\beta))$, offer the price $\max(l,z)$, and give score $z$ on acceptance and zero on rejection. Choose a feasible set of eligible bidders maximizing total score with fixed tie order. Prescribe acceptance at equality. Serve only accepting bidders in this set and charge their offered prices. Other bidders pay zero. Each decision is an obviously dominant one. The samples have no stake in their reports, and accepting an affordable price risks no negative utility while rejecting guarantees zero.

For the analysis replace $v_i$ by $u_i$, which has no effect on scores or acceptance and can only decrease welfare. Condition on the other scores. Membership in the maximizing set is an upper interval of own scores with either endpoint convention, by comparing the best sets with and without this bidder. Write $Q$ for this interval and $I_i$ for the indicator of an accepting unsampled bidder. We claim
$$
\mathbb E[(u_i I_i-Z_i)\mathbf 1_{\{Z_i\in Q\}}]\ge0.
$$
It is immediate if $u_i=0$ or $Q$ omits $u_i/\beta$. Otherwise the loss $p u_i/\beta$ from sampling is covered by
$$
\frac{1-p}{\log(R\beta)}\int_{u_i/\beta}^{u_i}\frac{u_i-z}{z}\,dz
 =\frac{(1-p)u_i(\beta\log\beta-\beta+1)}
         {\beta\log(R\beta)}.
$$
Equation (3) gives equality and the continuous draw avoids all endpoint issues. Summing gives welfare at least $\mathbb E f(Z)\ge f(\mathbb E Z)\ge (p/\beta)f(u)$, since $f$ is a maximum of linear functions. Ineligible bidders can be ignored throughout.

Take $A(R)=\beta/p$. For $z=\log R\to\infty$, substitute $(1\pm\epsilon)p z/\log z$ for $\beta$ in (3). The left side divided by $p/(1-p)$ tends to $1\pm\epsilon$, since $\log p=o(\log z)$ and $p\to0$. This proves the asymptotic estimate, and on any bounded range $A$ stays bounded. $\square$

## 3. Paying only for the low values

We use a consequence of [Zhang, Theorem 1 and Section 3.1](https://arxiv.org/abs/2612.30975v1). For a known ceiling $l>0$ one can capture $f(\min(v,l))/(C U)$ in expectation with every individual compensation at most $l$. Here $C$ is an absolute constant and the minimum is coordinatewise. Indeed, run Zhang's algorithm on values capped at $l$. In the rescaling of his Lemma 1 every offer is at most the highest sampled capped value, and the fallback singleton price has the same bound. A bidder facing a posted price can receive service only at that price. In the descending procedure an acceptance guarantees free service, and a never-accepting bidder receives at most the last compensation offered. A true value above the cap can use the prescribed decisions at the cap, accepting affordable offers, since keeping the option of a lower compensation is no better. There is one tie convention to adjust. In Zhang's singleton fallback, if the sampled maximum equals $l$, prescribe acceptance to every bidder of value at least $l$. This retains his bound on capped welfare because any such winner already has the highest possible capped value. When the sampled maximum is below $l$, keep the original priority test at equality. The discrete branches already prescribe acceptance at equality. Sampled agents with fixed outcomes can have their reports capped directly. Thus the actual values satisfy OSP and IR and true welfare is at least the capped welfare. In using a restricted family on fewer agents the ignored positions may be simulated internally at zero with their singletons infeasible. A change to $C$ suffices for bounded $n$, using one uniformly chosen eligible bidder.

Now fix a profile. Ignore all ineligible bidders throughout and let $H$ be the largest eligible value, or zero if there is none. With fewer than two eligible bidders we can give service for free where feasible. Otherwise put
$$
t=\min\{1/4,\sqrt{U/V}+V^{-1/4}\},\qquad
R=\max\{1,n/\max(1,\Lambda/8)\}.
$$
Choose among the following three experiments independently of reports. Except for a specified tie convention in the singleton experiment, acceptance is prescribed at equality.

1. With probability $t$ take an independent half sample, excluding those sampled at zero payment and asking for their values. If there is a sample, offer its largest value as a price to unsampled bidders in public order until one accepts. At equality prescribe acceptance precisely when the bidder outranks the highest sampled bidder in a fixed order used to break value ties. Conditional on this experiment the expected welfare $W_S$ is at least $H/4$, since with probability $1/4$ the top eligible bidder is unsampled and the second sampled.
2. With probability $1-2t$ sample each eligible bidder independently with probability $t$, again excluding those sampled at zero payment and learning their values. Let $h$ be the largest sampled value, zero for an empty sample. On the remaining bidders run Lemma 2 with $l=h/R$ and upper end $h$. If $h=0$ serve nobody.
3. With probability $t$ take the same kind of sample as in experiment 2. If $\Lambda\ge 8$ and $h>0$, apply the capped procedure with $l=h/R$ to the remaining bidders. Otherwise serve nobody.

These are universally OSP and ex-post IR. Only experiment 3 makes payments to bidders, at most $nl\le \Lambda H/8$ in total. This proves both funding assertions, since $H\le f(v)$ and overall conditional welfare is at least $tH/4$.

Write $W_H,W_L$ for the conditional expected welfare of experiments 2 and 3 on the fixed profile, and $\overline W=tW_S+(1-2t)W_H+tW_L$. Couple their samples. In expectation they leave at least $(1-t)f(v)$ of the value of a fixed optimal set available. The loss from capping high values at $h$ is at most $H$ times the number of bidders before the first sampled bidder in decreasing value order, counting all if none is sampled. Its expectation is at most $H/t$. Below $l$ the remaining contribution is covered by the optimum at capped values in experiment 3. If that procedure is omitted the contribution below $l$ is at most $H$, since either $h=0$ or $nl=h$. Thus
$$
(1-t)f(v)\le A(R) W_H + C U W_L + H(1+1/t).
$$
Dividing by overall expected welfare and using the singleton bound shows the approximation factor is at most
$$
\frac{1}{1-t}\left[\max\left\{\frac{A(R)}{1-2t},\frac{CU}{t}\right\}
+\frac{4(1+1/t)}{t}\right]. \tag{4}
$$
Here $\max(1,r)\le R\le 9\max(1,r)$. This proves the required order. When $V/U\to\infty$, $t\to0$, $U/t=o(V)$, $1/t^2=o(V)$ and $A(R)\sim V$. The leading upper constant follows.

For exact balance and $\Lambda=0$, first remove one uniformly random bidder without asking for any information. Give that bidder all receipts of the remaining rule. No participant's incentives change, and the omitted bidder has no decision. At most a $1/n$ fraction of optimal welfare is lost in expectation by downward closure. This proves the exact balance upper bound.

## 4. A transfer bound at a split in possible winners

Suppose ascending offers have removed values that could never win. The first time different possible winners prescribe different actions, OSP forces their winning prices to agree. If a higher value can still lose, keeping that option open can require a large payment even to a zero value that had already dropped out. The point is to account for this zero **before** conditioning on the preceding offers.

Fix an integer $q\ge8$ and put $a=1/q$. For depth $L$ set
$$
M=Lq^4,\qquad \rho=a/M,\qquad y_j=M^{-j}\quad(0\le j\le L).
$$
A positive value is drawn by first picking a tier with probabilities
$$
p_0=\rho^L,\qquad p_j=(1-\rho)\rho^{L-j}\quad (1\le j\le L).
$$
These are the tiers in [Afshinmehr et al., Section 8.2](https://arxiv.org/abs/2612.15114v1). Modify the distribution in two ways.

* Each bidder independently has value zero with probability $1-\theta$, $0<\theta\le1/2$. With the remaining probability $\theta$ the bidder has a positive value.
* Within each positive tier replace $y_j$ uniformly by one of $J$ values $y_j(1+k\epsilon/J)$, $k=0,\ldots,J-1$, where $0<\epsilon<1/2$ and $J$ is a positive integer.

All choices are independent across bidders. Call $\mathcal C$ the supremum of expected welfare under this iid law achievable by an adaptive ascending clock with knowledge of the law and of the family. We may stop and retain any feasible subset of the bidders who have never rejected an offer, as in the clock lower bound of Afshinmehr et al., Section 8.1.

**Lemma 3.** For every feasibility family and every universally OSP mechanism satisfying ex-post IR,
$$
W\le (1+\eta)\mathcal C+C_0\theta B,\qquad
\eta=\max\{\epsilon,(1+\epsilon)/(Ja)\},\qquad
C_0=\frac{2J(1+\epsilon)}{\epsilon(1-a)}. \tag{5}
$$
The mechanism can know the prior.

### 4.1. What the transfers reveal

Fix the random seed and restrict attention to the finite product of supported values. At a prescribed history reached by a rectangle of profiles, if types $s$ and $t$ of the acting bidder take different actions, OSP gives
$$
s x_i(s,w)-p_i(s,w)\ \ge\ s x_i(t,w')-p_i(t,w') \tag{6}
$$
for any compatible opponent profiles $w,w'$. This is the comparison of prescribed continuations with imitation at the current action. For completeness, one can use the alternative strategy that follows the prescription up to this information set and imitates the other value thereafter. Perfect recall ensures that this is a comparison at a first departure. The two continuations start at the same history. We also use ordinary dominant-strategy truthfulness for any two reports with opponents fixed, by comparing at their first divergence. Adding the two resulting incentive inequalities gives monotonicity of allocation. Equal service decisions against the same opponents imply equal payments by the same inequalities.

Call a type a possible winner if it wins against some compatible opponent profile. These types form an upper segment. Suppose at the current action two possible winners behave differently. Across all winning continuations of these types the price is the same, by applying (6) in both directions. Comparing through a different action also equates prices within either action, so **all** possible winning continuations have one price $p$. If $s$ is the least possible winner, then $p\le s$ by IR.

Consider a loss by a supported type $z$ at this history. There exists a different action with a winning continuation. Inequality (6) shows the losing bidder receives at least $z-p\ge z-s$. Against these very same opponents, type zero also loses by monotonicity and receives exactly the same amount. This last step uses dominant strategies on the original domain. It holds even if zero could never reach the history.

### 4.2. Simulating with one last offer

An ascending clock simulates the history of the prescribed play. For each unresolved bidder the current possibilities are the original support above all previously accepted prices, including equality. Resolved bidders are represented by fixed proxy types. The clock uses the rectangular set consisting of these possibilities and proxies. This set reaches the simulated history. When an unresolved bidder acts, proceed as follows.

1. If there is no possible winner, drop the bidder and draw a proxy from the current conditional distribution.
2. If all possible winners take a common action, offer their least value $s$. A rejection drops the bidder and we draw a proxy conditional on rejection. That proxy's prescribed action and all later actions are used in the simulation. On acceptance continue at the common action with the remaining upper segment.
3. At a split among possible winners, make a last offer $r_*$ and draw a proxy conditional on its answer. The bidder remains available only on acceptance. Use the proxy from now on. If $s$ is in the highest tier, set $r_*=s$. Otherwise set $r_*$ to the next support point strictly above $s$, including when $s=0$.

At terminal histories use the simulated winning set restricted to the bidders still available. Any bidder unresolved at termination has an outcome independent of the remaining possibilities in the rectangle. Resolved bidders simply use their prescribed proxy strategies. A drop without an offer can be implemented by pricing above all supported values. All prices for each bidder are nondecreasing, and downward closure gives feasibility. There is no need to know any unavailable true value.

Here is a useful coupling. Begin with independent virtual values drawn from the prior. Run the simulation using them for all answers, fixing the virtual value itself as proxy when the bidder is resolved. The virtual play is prescribed play. For a resolved bidder draw the actual value independently from its conditional law given its answers at resolution. For an unresolved bidder one can keep the virtual value. This has the same joint law as running the clock on independent actual values and drawing conditional proxies. Indeed the earlier answers restrict an unresolved coordinate only by offers. On an accepted common action the actual value inside that answer class is unused. At resolution, after conditioning on the last answer if there is one, the actual and proxy values are independent draws from the same conditional law. Swapping the order of these draws at each resolution gives the coupling. This argument also verifies the rectangle assertion by induction on the simulation history.

### 4.3. Charging one split per bidder

Fix a bidder and the full vector of virtual opponents. Until resolution, all accepted offers that precede a split among possible winners follow a unique path for this bidder. Every alternative ending in an earlier rejection gives the bidder zero virtual welfare, since only impossible winners are rejected in step 2. The paths of other bidders along this accepting path are determined by the fixed virtual opponents. Hence for these opponents there is at most one split of step 3 to charge. If there is none, the virtual welfare of this bidder is captured in expectation.

At a top-tier split the last offer $s$ keeps all potentially winning values. Conditional on acceptance both true and proxy values lie between $1$ and $1+\epsilon$, so the virtual welfare is bounded by $1+\epsilon$ times actual clock welfare in expectation.

At any other split consider the supported values at least $r_*$. If they all win against the fixed opponents, the clock serves whenever the last offer is accepted. It captures the full expected contribution from these values. The only possible missing contribution is the atom at $s$. It is zero if $s=0$. If $s$ lies in tier $j\ge1$, the missing amount is at most $\theta(1+\epsilon)p_jy_j/J$, whereas just the next higher tier gives the clock at least
$$
\theta p_{j-1}y_{j-1}\ \ge\ \theta a p_j y_j.
$$
All these expectations use the original unconditional mass of this bidder's types with the virtual opponents fixed.

Finally suppose some supported $z\ge r_*$ loses. For $s$ in tier $j\ge1$, $z-s\ge\epsilon y_j/J$. Use $j=L$ if $s=0$, when the same gap bound holds. By Section 4.1 the expected gross outflow to this bidder against these opponents is at least $(1-\theta)\epsilon y_j/J$ from the zero atom alone. Meanwhile its virtual welfare is at most
$$
\theta(1+\epsilon)\sum_{i=0}^j p_i y_i
\le \theta(1+\epsilon)y_j/(1-a).
$$
The last inequality uses $p_i y_i\le y_j a^{j-i}$ for $i\le j$. Thus the virtual welfare here is at most $C_0\theta$ times the bidder's expected gross receipts. It is important that we have charged only one split, even when there were many earlier offers.

Average over the virtual opponents and the seed and sum over bidders. The simulation is an admissible randomized ascending clock, which proves (5). $\square$

## 5. Enlarging the economy without enlarging the clock's opportunities

### 5.1. The input from clock auctions

Write $b_0=L^3$ and $m=b_0\rho^{-L}=L^3(Lq^5)^L$. Use the random public tree of [Afshinmehr et al., Instance 11, Sections 8.2–8.7](https://arxiv.org/abs/2612.15114v1). All $m$ bidders start at the root. At depth $j-1$ give each node $q^{4b_0 M^{j-1}}$ children. Each child keeps each of its parent's bidders independently with probability $a$, with fresh choices at every step. The feasible sets are all subsets of leaves. These choices are independent of the private values. For now give the bidders the original values $y_j$ with probabilities $p_j$ and no zero atom.

We use the following two estimates from that paper, writing $\mathbb E_{\mathcal T}$ for averaging over public trees and $C_m,F_m$ for the conditional best clock and first-best expected welfare.
$$
\mathbb E_{\mathcal T}F_m\ge (1-o(1))L b_0,\qquad
\mathbb E_{\mathcal T}C_m\le (R_q+o(1))b_0,\qquad
R_q=\frac{e^a-1+a^2}{a(1-a)}. \tag{7}
$$
Specifically Lemma 8.3 gives the first inequality, and Lemma 8.9 and Proposition 8.11 give the second. Exceptional trees have probability at most $2/m^2$ and cost at most $m$ in welfare. This uses the clock bound on each good tree, which already allows adapting to the realized public tree. The limit is for fixed $q$ as $L$ tends to infinity. We subsequently use $R_q\to1$ as $q\to\infty$.

### 5.2. Projection

Take a larger population $n$ and generate the same random tree with the same branching and retention probabilities, now on $n$ bidders. Give these bidders the values of Section 4 with
$$
\theta=(1-1/L)m/n\le 1/2. \tag{8}
$$
The following estimates hold uniformly when (8) holds and $q,\epsilon,J$ are fixed.
$$
\mathbb E_{\mathcal T} F\ge (1-o(1))L b_0,\qquad
\mathbb E_{\mathcal T}\mathcal C\le (1+\epsilon)(R_q+o(1))b_0. \tag{9}
$$

To see this, reveal for free which bidders have positive values. Their number $K$ is binomial with mean $(1-1/L)m$. Conditional on the positive set, projecting the tree onto it gives exactly the same construction on $K$ bidders. This follows from the independent inheritance choices. An arbitrary clock knowing the entire tree and the positive set can be simulated on that projection by answering all queries to zero bidders internally and deleting them from the winning set. Extra public information cannot help against a supremum over all clocks on the projected family with the same independent positive prior. The within-tier spread can increase the optimal clock welfare by at most a factor $1+\epsilon$. Indeed draw the independent multipliers inside the clock on the original values, and for each bidder divide every simulated price by that bidder's multiplier. The answers agree and every served value was multiplied by at most $1+\epsilon$.

For $K\le m$, a tree on the positives has the law of the projection of the $m$-bidder tree onto a uniform $K$-subset. The best clock value on this projection for the original tier law is at most that on the larger tree, since the latter can ignore all other bidders. In the other direction, restricting any maximizing set to an independent uniform $K$-subset keeps in expectation a $K/m$ share of its welfare. The spread can only increase first-best welfare.

Finally $\Pr(K>m)\le \exp(-c m/L^2)$ for an absolute $c>0$, by the binomial Chernoff bound. Since $\mathbb E K^2\le m^2+m$, Cauchy–Schwarz gives $\mathbb E[K\mathbf 1_{\{K>m\}}]=o(1)$. Even if $n$ is extremely large, the welfare on this event is at most $(1+\epsilon)K$, and $\mathbb E[K\mathbf 1_{\{K\le m\}}]/m=1-o(1)$. This proves (9).

By averaging there is a deterministic public family with $F>0$ for which
$$
\frac{\mathcal C}{F}\le \frac{(1+\epsilon)(R_q+o(1))}{L}. \tag{10}
$$
For instance the ratio of the two averages in (9) is a weighted average of ratios, weighting trees by their first-best welfare. Trees with zero first-best contribute zero to both averages.

### 5.3. The subsidy factor

Suppose $r=n/(1+\Lambda)$ tends to infinity and fix $0<\nu<1$. Choose
$$
L=\left\lfloor(1-\nu)\frac{\log r}{\log\log r}\right\rfloor.
$$
For fixed $q$ we have $\log m=L\log L+O_q(L)$, so $m=r^{1-\nu+o(1)}$. In particular (8) holds eventually and
$$
L\theta(1+\Lambda)\le Lm/r=o(1).
$$
On the family in (10), every mechanism satisfying (2) has $B\le(1+\Lambda)F$ by (1). Lemma 3 therefore yields
$$
\frac{W}{F}\le
\frac{(1+\eta)(1+\epsilon)(R_q+o(1))}{L}+C_0\theta(1+\Lambda).
$$
First take $q$ large, then $\epsilon$ small and $J$ large, all fixed before $r$ grows. The leading coefficient can be made arbitrarily close to one. Since $\nu$ can also be arbitrarily small, the best welfare factor is at least $(1-o(1))V$. In particular this argument applies when a mechanism is chosen after seeing the prior.

For the $U$ term use [Zhang, Theorem 2](https://arxiv.org/abs/2612.30975v1) directly. For every sufficiently large $n$, his finite-support iid example forces factor $\Omega(\log\log n/\log\log\log n)$ even with arbitrary signed transfers. Taking the worse of the two lower bounds gives the claimed order on all ranges, using the trivial factor one for bounded parameters.

### 5.4. Positive continuous values

Both lower bounds persist under sufficiently small independent additive noise, with an adjustment to transfers. Replace every finite value $v_i$ by $v_i+z_i$ for independent uniform $z_i\in(0,\xi)$. The new law is positive and absolutely continuous. Given an OSP mechanism for it, draw the noise as an independent seed on the old domain. Simulate the new mechanism, prescribing the strategy for $v_i+z_i$, with payment changed to $p_i-z_i x_i$ at **every** outcome. Conditional on the noise, all utilities including deviations then agree exactly, so OSP and IR are preserved.

Welfare and first-best each differ by at most $n\xi$. Net deficit on the old domain increases by at most $n\xi$ relative to the new mechanism. If (2) holds on the new prior, then on the old prior the bound used in (5) becomes $B\le(1+\Lambda)(F+n\xi)$, with $F$ the original first-best expectation. Taking $n\xi/F=o(1/L)$ suffices for the $V$ lower bound. The unrestricted lower bound uses only the welfare comparison and permits arbitrarily small positive $\xi$ as well.

Finally, any pointwise prior-free guarantees would average to the same guarantees on these iid instances. This proves Theorem 1. $\square$

## 6. Why a fixed discrete prior can behave differently

At a tie, a low bidder can be asked to wait for a possible allocation while a high bidder takes a guaranteed one, at no cost to the seller. This can give an advantage even without any payments to bidders. It matters that Lemma 3 constructs a prior with carefully divided atoms, rather than claiming general clock equivalence under a budget constraint.

Consider three iid bidders with values $1,3$ and probability $p$ of three. The two maximal feasible sets are the pair $\{1,2\}$ and the singleton $\{3\}$. There is an OSP rule attaining the optimum. Ask the pair in order whether to take guaranteed service at price one, stopping on acceptance. If one accepts, serve the pair at price one. If both wait, offer the singleton guaranteed service at price one, serving the pair if the singleton waits. At these initial decisions prescribe taking service only at the high value. On any final allocation, those waiting or unqueried can individually decline service at price one, with acceptance prescribed at equality. The guaranteed service is as good as any continuation for a high type and a low type always gets zero. Even a value below one can safely reject at every offer. Thus the rule is OSP and IR, and on the given prior it serves the pair whenever it includes a high type or the singleton is low.

The first-best expectation exceeds the best ascending-clock value by exactly
$$
p(1-p)\min\{p,1-p\}. \tag{11}
$$
For an upper bound on the clock, reveal the singleton's value from the start. When it is low the pair is best. When it is high, without testing the pair the best value is $\max(3,2+4p)$. The first informative test of a pair member retains a high type and eliminates a low one. On acceptance the pair gives $4+2p$ in expectation. On rejection only one pair member remains and can give at most three. So the best value in this case is the larger of $2+4p$ and $p(4+2p)+(1-p)3$. The clock attains it by testing the singleton first, since losing a low singleton is harmless. The conditional optimum given a high singleton is $2+4p+(1-p)^2$. The difference multiplied by $p$ is (11). This illustration is consistent with the atomless hypothesis in [Afshinmehr et al., Theorem A.2](https://arxiv.org/abs/2612.15114v1).

## 7. Replication and limitations

Run `python3 check.py`. The exact tests include 75,332 marginal threshold cases for (5). They allow every monotone decision boundary against fixed opponents and charge only the guaranteed transfer to zero. They also solve small ascending clocks by dynamic programming over remaining support intervals, compare with the maximum over feasible sets on each profile, and test projection and within-tier spread over all nontrivial downward-closed families on three labeled bidders and every subset. A separate floating-point check concerns strict and weak score thresholds in Lemma 2.

A second program, `python3 challenge.py`, compares the entire joint law under the two orders of drawing proxies in §4.2 for 48 compensated single-seat examples. It uses exact probabilities for all three-bidder histories. In every case the laws match despite a loss in welfare.

The accompanying Lean 4 file verifies seven steps using integer units, including equality of winning payments, the payment to zero, aggregation of inequalities and the conditional gap calculation behind (11). No part of the computer checks independently establishes the random tree or unrestricted OSP theorems used above.

The analysis presumes prescribed behavior even at indifference, universal OSP and ex-post IR. A policy that only guarantees optimal incentives after averaging over secret randomness would require a different lower-bound argument. The hard distributions and feasibility systems are constructed examples. They do not give a prediction of funding needs in a particular real auction.
