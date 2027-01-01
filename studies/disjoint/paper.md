## Abstract

In a graph pebbling move two units at one vertex pay for one at a neighbor. How much stock, placed arbitrarily, guarantees a list of simultaneous deliveries? For every sufficiently large $k$, uniformly in $s\ge1$, let $G=K(2k+s,k)$ be the disjointness graph of $k$-sets, of order $n$ and degree $d$. A demand for $t$ units on $a$ vertices has exact pebbling number
$$
n+2t-a-1
$$
through $t=\lfloor d/3\rfloor$ if the diameter is at least three, through $t=\lfloor d/2\rfloor$ if the diameter is two. In each case the range is best possible even for one destination. In particular the sparse Kneser graphs in Hurlbert's 1999 question, including the odd graphs, are eventually Class 0 and have the two-pebbling property. We use actual moves. For sources with many pairs we extract small disjoint sets of pebbles that can form pairs at accessible sites, then link these sites to the leaves of carefully thinned binary trees. For fewer pairs we account for the costs at both ends of paths through occupied vertices. Empty neighborhoods at these ends explain the factor three. The proof is asymptotic and leaves individual small graphs open.

## 1. What the price measures

A configuration $C$ on a finite connected simple graph assigns a nonnegative integer to each vertex. A move $x\to y$ spends two pebbles at $x$, adding one at an adjacent vertex $y$. The price $\pi(G,D)$ of a nonzero demand $D$ is the least mass such that every configuration of that mass can reach a configuration dominating $D$ pointwise. All deliveries must be present together. Extra pebbles can be ignored. Write $t=\sum D(v)$, $a=|\{v:D(v)>0\}|$, and let $\pi_t(G)$ be the maximum price for $t$ units at a single vertex. Class 0 means $\pi_1(G)=|V(G)|$.


**Theorem 1.** There is an absolute $k_0$ with the following property. For every $k\ge k_0$ and $s\ge1$ let
$$
G=K(2k+s,k),\quad n=\binom{2k+s}k,\quad d=\binom{k+s}s .
$$
Its vertices are the $k$-subsets of $[2k+s]$, adjacent when disjoint. Define
$$
T=\begin{cases}
\lfloor d/3\rfloor & 1\le s\le k-2,\\
\lfloor d/2\rfloor & s\ge k-1 .
\end{cases}
$$
Then
$$
\pi(G,D)=n+2t-a-1\qquad(1\le t\le T). \tag{1}
$$
For every $t>T$, $\pi_t(G)>n+2t-2$.

The first line is precisely the regime of diameter at least three. In fact two different nondisjoint vertices have a common neighbor if and only if their union has size at most $k+s$. The largest union of two nondisjoint vertices has size $2k-1$.

At $t=1$ the price equals $n$. At $t=2$ it is $n+1$ for two different destinations and $n+2$ for one destination. In particular the standard two-pebbling property holds. If the mass plus the number of occupied sites exceeds $2\pi_1(G)=2n$, either the mass is at least $n+2$ or all sites are occupied. In the latter case reserve one unit at the destination and apply Class 0 to the remaining mass of at least $n$.

### Prior results and the scope of the answer


[Hurlbert's survey, Theorem 2.11 and Question 2.12, pp. 7–8](https://arxiv.org/abs/math/0406024), gives Class 0 for $s\ge c\sqrt{k/\log_2 k}$ at large $k$ for each fixed $c>0$, asks about the sparser graphs, and also asks about two-pebbling at diameter at least three. Theorem 1 answers both questions for sufficiently large $k$, uniformly even down to $s=1$. [Adauto and coauthors](https://doi.org/10.1007/978-3-031-55601-2_4) and [Akdogan and Yerger, §§1 and 4 and Future Research](https://arxiv.org/abs/2612.37687v1) study odd graphs $K(2k+1,k)$. The latter prove Class 0 for $K(7,3)$ and discuss an upper bound with exponent $1.09$ for large odd graphs. A [December note on linear upper bounds](https://doi.org/10.5281/zenodo.25627205) reports finite $2n$ checks and asks for an improvement in the leading constant.

The closest developments are in [Appozai's collection](https://github.com/Appozai/Graph-Pebbling). [Paper J](https://hexagonmath.org/2612.10747v1) gives Class 0 for $K(9,4)$ and limitations of single-gate weight certificates. [J2, Theorems 1–2 and concluding questions](https://hexagonmath.org/2612.13033v1), includes every diameter at most four, $k\le2s(s+1)+1$ for $s\ge3$, and a stronger binomial criterion which breaks down at fixed $s$ and large $k$. It gives conditional obstructions on large odd graphs. We use J2's one-step rounding idea, with proof below. We require neither conditional obstruction. [Z](https://hexagonmath.org/2612.13043v1) studies the general vertex-transitive two-pebbling question, including a sufficient condition $n\ge2^{24\,\mathrm{diam}(G)}$. Odd graphs have diameter $k$ and $n<2^{2k+1}$.


For simultaneous requests [Herscovici, Hester and Hurlbert, Conjecture 3.1](https://arxiv.org/abs/0905.3949), ask whether $\pi(G,D)\le\pi_t(G)$. [Hurlbert and Seddiq, §3](https://arxiv.org/abs/2011.10623) treat $K(m,2)$ by combining routes through occupied sites with a common-neighbor argument. [Alcón and Hurlbert, Conjecture 3](https://arxiv.org/abs/2112.09753), ask about the stronger inequality saving $a-1$ more units. Both conjectures fail on general graphs according to [Appozai's two-target counterexample](https://github.com/Appozai/Graph-Pebbling/tree/dad3022cc4a426f3d79a87b96f9993ed65faa679/results/target-counterexample). In [Appozai L, common-neighbor section](https://hexagonmath.org/2612.11261v1), the strong inequality and exact stacked formula already give (1) for $s\ge2k-2$. We include a short argument for this end of the range. Our contribution is the uniform result across the intervening and sparse regimes, with precise first failure. A price for a graph product, as in [Gu's counterexample](https://hexagonmath.org/2612.02445v1), asks a different question.

We do not compute $k_0$, decide $K(11,5)$, or settle Class 0 for all small Kneser graphs. The first failure assertion concerns the formula, and says nothing against the strong inequality using the actual larger $\pi_t(G)$ above $T$.

### Structure of the proof

Each site contributes its pairs and at most one leftover unit. A pair can be moved along an arbitrarily long string of occupied sites, using a single leftover at each relay. Empty sites can be expensive. We first bound the number of pairs on a failing board. If there are many more pairs than the degree, we can assemble enough pairs at suitable sites by working inward from all directions and charging rounding losses to even sites. The demand side needs no initial concentration of stock. We assign the last moves using trees with many possible leaves, to avoid consuming any particular empty site as a relay. For pair counts comparable with the degree, we can see directly which two neighborhoods make delivery most expensive.


## 2. Lower bounds, reservations and the common-neighbor case

For a lower bound in (1), leave every target empty, put one pebble on each other site, and add $t-1$ pairs off target. There is such a site since $t\le d/2<n$. The number of disjoint pairs off target plus the total stock on target cannot increase in a move. It starts at $t-1$. This gives (1)'s lower bound.

For one destination $r$ and diameter at least three, choose $x$ at distance at least three. Set $C(r)=0$, leave both disjoint neighborhoods $N(x)$ and $N(r)$ empty, use $C(x)=2(t+d)$ and one everywhere else. The mass is $n+2t-2$.

Here is a potential that allows returns and arbitrary directions. At a site of rate $w$ and base $z\in\{0,1\}$ count $w\max(C(v)-z,0)$. Each move from a base-zero site drops at least twice its rate at the source, and one from a base-one site drops at least its rate. The receiving site gains at most its rate. Assign the following types.

| Site | Rate | Base |
|:--|--:|--:|
| $x$ | 1 | 0 |
| $N(x)$ | 2 | 0 |
| $N(r)$ | 4 | 0 |
| $r$ | 8 | 0 |
| Others | 4 | 1 |

The disjoint neighborhoods ensure that every allowed step is nonincreasing. The initial potential is $2(t+d)$ and the final potential must reach at least $8t$, so $3t\le d$ is necessary.

In diameter two take $x$ nonadjacent to $r$, leave $N[r]$ empty, use $C(x)=2t+d$ and one elsewhere, again giving mass $n+2t-2$. Give $x,r$ rates $1,4$ respectively, all other sites rate $2$, and use base one exactly on the initial singletons. Again the potential cannot increase. Necessarily $4t\le 2t+d$. Such $x$ exists for $k\ge2$. This proves the first-failure assertions.

For upper bounds reserve pebbles at their destinations whenever possible, removing them and the matching demand from consideration. Removing one unit decreases $n+2t-a-1$ by at least one, so we may assume all remaining targets $R$ are empty. Continue to write $t,a$ for the remaining total and support size. If $t=0$ we are done. Write
$$
P=\sum_v\left\lfloor C(v)/2\right\rfloor,\quad
Q=\{v\notin R:C(v)\ \text{even}\},\quad q=|Q|,\quad E=q+a .
$$
Even sites include zeros. The mass is $n+2P-E$, so
$$
E\le 2P,\qquad P\ge p:=t+\lfloor q/2\rfloor . \tag{2}
$$
A **source** holds one or more pairs. An odd site has one additional pebble, called its singleton. Pairs and singletons are kept separate in the accounting even when at the same vertex.

When $s\ge 2k-2$, two arbitrary pairs can meet any one request. If either source is a neighbor of the target, just use it. Otherwise each source meets the target in a label, so the union of all three sets has size at most $3k-2$. A common disjoint $k$-set exists. Send both contributions to it and then one to the target, leaving its original stock intact. This includes two pairs at one source.

We recall the route argument for this range. The vertex connectivity of $G$ is $d$ by [Hurlbert and Seddiq, Corollary 12](https://arxiv.org/abs/2011.10623). Use $t$ of the $P$ pairs and the $t$ requests as endpoints, allowing repetitions. We can match at least
$$
h=\min(t,\max(0,d-q))
$$
by paths using only disjoint off-target singletons internally. To see this, give each singleton unit vertex capacity, allow an extra input at each source equal to its selected multiplicity and extraction at each target up to its demand.


Formally split vertices into in and out, with capacity one between them exactly at the allowed relays and zero elsewhere. Source arcs go directly to out, sink arcs leave from in, and arcs from out to neighboring in have arbitrarily large capacity. A cut below $h$ would pay for fewer than $h$ vertices in split or endpoint arcs, counting distinct vertices only. Together with $Q$ these remove fewer than $d$ vertices. Some input and some extraction remain unpaid. Even if an unpaid input lies in $Q$, it has a neighbor outside the deleted set. In the connected remainder reach an unpaid target, truncating at the first target encountered. This would pass through the cut for free, a contradiction. In this argument all paid endpoint sites were deleted. An input site with an unpaid injection that itself paid a split arc can also start directly from out. Integral flow gives the paths. The moves use one pair per path. A source also used internally can spend its prescribed pairs while preserving its singleton.

If $h<t$, then $P-h\ge2(t-h)$ by (2), $d\ge2t$, and $h=(d-q)_+$. Use the two-pair rule for the other requests. Those pairs remain available since the paths consumed only their designated starting pairs and the relays' singletons.

Henceforth $s<2k-2$. To prove a uniform threshold it suffices to rule out any sequence of failures with $k\to\infty$. We pass to subsequences freely, taking $s/k\to c\in[0,2]$ and keeping the same diameter regime. A bounded finite list of nonnegative quantities divided by $d$ may likewise be assumed to have limits whenever the ratios are bounded. All little-oh estimates refer to such a sequence. We cover the two alternatives $P/d\to\infty$ and $P=O(d)$.

## 3. What can be collected at a temporary destination?

The following calculation uses the legal rounding of [Appozai J2, §2](https://hexagonmath.org/2612.13033v1). Its usefulness here comes from averaging over **temporary** destinations. These can later be connected to the required destinations on paths of occupied sites.


Take disjoint levels $0,\ldots,m$ about $y$, with level 0 equal to $\{y\}$. Suppose every site at level $i\ge1$ has at least $b_i\ge1$ neighbors in the preceding level. We need not include every vertex of the graph. Let $P_i(y),E_i(y)$ count initial pairs and even sites on level $i$. It is possible to assemble at least
$$
\sum_{i=0}^m 2^{-i}P_i(y)
-\frac12\sum_{i=0}^{m-1}2^{-i}E_i(y)/b_{i+1} \tag{3}
$$
pairs at $y$ by moving down one level at a time.

Indeed, when dispatching $u$ pairs from level $i+1$, group two whenever they have a common destination in level $i$, deliver to it together and repeat. Remaining pairs have disjoint destination sets. Send each to an initially odd destination if possible, gaining a pair there since earlier deliveries arrived in twos. Each exception has at least $b_{i+1}$ private initially even choices. Thus the net gain of pairs in level $i$ is at least $(u-E_i(y)/b_{i+1})/2$. Iteration proves (3).

If a pair is obtained, mark just its two units and trace each marked arrival back to the two units paying for its move. Replay only the marked moves. This uses at most $2^{i+1}$ initial units at each level $i$ and at most $2^{m+1}$ in total, by the binary ancestry. The rest of the initial board can be left untouched.

Let $\Delta$ denote diameter. No vertex on a failing board can ever acquire $t2^\Delta$ pebbles, since these suffice for separate shortest-path payments. For levels of actual graph distance use $b_i=1$. Their sizes $L_i$ are independent of $y$ by transitivity and the level relation is symmetric.


Sum (3) over $y$ and use $E\le2P$. At every radius $m\le\Delta$ this gives
$$
 2^{-m}L_m P\le nt2^\Delta,\qquad
 P\le(\Delta+1)t4^\Delta , \tag{4}
$$
the second inequality by choosing a largest level. Crucially the outer level pays no rounding costs.

We give two other level systems. Let $A=y$, $I=[2k+s]\setminus A$, and $j=|x\setminus y|$. The first uses index
$$
\ell(x,y)=\min(2j,\,2(k-j)+1)
$$
and levels $0,\ldots,k$. Call these the single-label levels. Level $2u$ has $j=u$, level $2u+1$ has $k-j=u$, and the sizes and inward degrees are
$$
\begin{aligned}
 L_{2u}&=\binom ku\binom{k+s}u,
 &b_{2u}&=u\binom{k+s-u}{s-1}\quad(u>0),\\
 L_{2u+1}&=\binom ku\binom{k+s}{u+s},
 &b_{2u+1}&=\binom{u+s}{s}.
\end{aligned} \tag{5}
$$
For the even descent choose $u-1$ of the $u$ available inside labels and omit $s-1$ further outside labels beyond those already forbidden. For the odd descent the inside labels are forced and we choose $u$ of $u+s$ available outside labels. In particular $\Delta\le k$. When $s=1$ these are the actual distance levels. On an edge the outside counts sum to $k$ or $k+1$, so along a walk of length $2u$ from $y$ one has $j\le u$, and at length $2u+1$ one has $k-j\le u$, by induction.


More generally we can replace up to $s$ labels in two steps through a common neighbor. We can also start with a neighbor containing all $j$ desired new labels and then replace the $k-j$ others in groups. Thus
$$
\Delta\le \min(2\lceil j/s\rceil,\,1+2\lceil(k-j)/s\rceil)
$$
when $j$ is the outside count of a farthest vertex, giving $\Delta\le k/s+3$. When $s=o(k)$ the second level system, for any fixed number of levels, uses $j=us$ for $2u$ and $k-j=us$ for $2u+1$. Call these the group levels. Their sizes are
$$
 M_{2u}=\binom k{us}\binom{k+s}{us},\quad
 M_{2u+1}=\binom k{us}\binom{k+s}{(u+1)s}.
 \tag{6}
$$
Successive levels are joined by the two-step replacements just described. For every fixed $i$, $M_i=d^{i+o(1)}$, by
$\log\binom{k+O(s)}{hs}=hs\log(k/s)+O_h(s)$ for fixed positive integer $h$. These initial levels are disjoint at large $k$.

Suppose $P/d\to\infty$. Then (4) forces $s=o(k)$ since $t\le d$, so $\log_2 d=o(k)$. Write $B=\log_2 P$. For $s\ge2$, (4) gives $B\le k+o(k)$. For $s=1$ use the first inequality in (4) with $m=2\lfloor k/3\rfloor$ and (5). With $H(z)=-z\log_2 z-(1-z)\log_2(1-z)$ this gives
$$
 B/k\le 3+2/3-2H(1/3)+o(1).
$$
Hence in all these cases
$$
 B\le 1.831 k \tag{7}
$$
for sufficiently large $k$.


## 4. Paths through occupied sites

We give two symmetric nonnegative kernels $K(x,v)$, bounding the probability of visiting $v$ when traveling from $x$ to a uniform random site. The row and column sums are $O(k)$ and the entries off the diagonal are $o(1)$ uniformly. A route may fail to be defined with probability $o(1)$, counted separately.

For the single-label kernel, choose a uniform site $z$ and a path descending the levels (5) from $z$ to $x$ by uniform inward choices. Reverse the path. By the permutations preserving $x$, conditionally on visiting a level the visited point there is uniform. Take
$$
 K(x,v)=1/L_{\ell(x,v)} .
 \tag{8}
$$

For $s=o(k)$ we also use a group kernel. Restrict the uniform site $z$ to $k/3\le |z\setminus x|\le 2k/3$, declaring failure outside. The failure probability tends to zero by the mean $k(k+s)/(2k+s)$ and variance $O(k)$ of this sample count. Starting at $x$, replace groups of $s$ labels as above until the last group of size at most $s$. After $us$ replacements the current set consists of the retained original labels and $us$ labels of $z\setminus x$. For the next intermediate neighbor take all $us$ discarded original labels and enough outside labels to avoid both consecutive sets. This is possible since at most $(u+1)s$ outside labels need be avoided. Thus every strict intermediate lies on a group level with $us<2k/3$, even on the last partial step. Take all choices invariant under permutations, for instance by uniform random orderings and uniform padding.


Take $K$ to be $1/n$ for the possible final site plus the sum of the layer indicators divided by their sizes (6) for these $u$, including $u=0$. Different indices may now refer to the same set of vertices. Both the symmetry and probability estimate persist. The neighbor entries are $O(1/d)$ and at nonneighbors other than $x$ the entries are at most $d^{-2+o(1)}$. Indeed at most two levels contain any such vertex and for $s\le us<2k/3$ each binomial factor in (6) is at least $\binom{k}s=d^{1+o(1)}$ for large $k$. Also $1/n=d^{-\omega(1)}$ since $\log d=o(k)$.

**Linkage criterion.** Let $Y,X$ be disjoint equally sized sets of vertices outside a forbidden set $F$. Suppose
$$
\max_v\sum_{x\in X\cup Y,\ x\ne v} K(v,x)=o(1),
\qquad
\max_{x\in X\cup Y}\sum_{v\in F} K(x,v)=o(1).
\tag{9}
$$
Then there are vertex-disjoint paths from $Y$ onto $X$ avoiding $F$.

Indeed, pair the sets arbitrarily. For each pair independently, take the two paths to a common uniform site and concatenate, erasing loops. Before any conditioning the probability for that pair of failure or hitting $F$ or another endpoint is $o(1)$ by (9). Condition on success and avoiding those sites, separately for each pair. The sum over the pairs of the conditional probabilities of visiting a fixed nonterminal $v$ is at most $(1+o(1))\sum_{x\in X\cup Y} K(x,v)=o(1)$. These distributions yield a fractional flow with unit vertex capacities, hence an integral flow by vertex splitting. The pairing can change. This last freedom is essential.

## 5. Extracting usable pairs when $P/d$ diverges


Assume $P/d\to\infty$. Use the following even depth $m$, level system and matching kernel. We distinguish two ranges by taking subsequences.
$$
\begin{array}{lll}
 P<d^{10000} & m=20020 & \text{group levels},\\
 P\ge d^{10000} & m=2\lfloor 0.363 B/2\rfloor & \text{single-label levels}.
\end{array} \tag{10}
$$
Write $N_i$ for the corresponding level sizes. We will extract a pair at each of
$$
J=4t\,2^m
$$
distinct auxiliary vertices. We have $J2^m=o(P)$. In the first range $m$ is fixed and $t\le d=o(P)$. In the second range $J^2 k^{10}=o(P)$ by $2m\le0.726 B$ and $d\le P^{1/10000}$.

### 5.1. Many possible destinations

Even after withholding any $o(P)$ initial pebbles, for **any** set of at most $Pk^3$ excluded destinations there is a vertex outside that set where a pair can be formed by (3) or is already present.

To see this let $W=\sum_{i=0}^m N_i 2^{-i}$. We use two facts. The first is
$$
 \sum_{i<m} N_i2^{-i}/b_{i+1}=o(W).
 \tag{11}
$$
The second is that excluding the given destinations reduces the coefficient of each fixed initial pair in the aggregate of (3) over all $y$ from $W$ by $o(W)$. The unrestricted coefficient is $W$ by symmetry. These facts finish the claim, since at least $P-o(P)$ pairs remain and there are at most $2P+o(P)$ even sites. In the group case the outer level alone contributes $(1-o(1))W$, by (6), and $N_m\gg Pk^3$ with ratio tending to infinity, proving both facts.


For single-label levels, by (7), $m\le0.664653k$. The ratios of weighted sizes two steps apart are
$$
\frac{(k-u)(k+s-u)}{4(u+1)^2},\qquad
\frac{(k-u)^2}{4(u+1)(s+u+1)}
$$
starting at $2u,2u+1$ respectively. They exceed $1.002$ up to $m$ for large $k$ since $s=o(k)$. The part $i<0.362 B$ therefore contributes $o(W)$. On the rest $b_{i+1}\ge(i+1)/2$, proving (11). Also
$$
 \log_2 N_i \ge 2k H(0.181B/k)-4\log_2(k+1)
                \ge 1.0004 B\qquad(0.362B\le i\le m).
 \tag{12}
$$
Indeed $N_i\ge\binom{k}{\lfloor i/2\rfloor}^2$. Use the entropy lower bound with denominator $k+1$ (the largest term in the binomial law with parameter $h/k$ occurs at $h$), and allow another factor $k+1$ per binomial for rounding down from the ceiling. For the second inequality, $H(z)/z$ decreases by concavity, $2H(0.181\cdot1.831)/1.831>1.0009$ and $B\ge10000\log_2(k+1)$. Thus the removed fraction at each of these levels tends to zero, since $Pk^3/N_i\to0$. This proves the claim.

### 5.2. Keeping the sites accessible


Choose the auxiliary sites $y$ one at a time. For each, trace the pair from §5.1 to its initial units and remove just those units from the pool for future use. We call the removed units committed. Their plays can be superposed and the resulting pairs held aside. At most $J 2^{m+1}=o(P)$ initial units are committed in total. The **remainder** is the initial board less all commitments so far. It includes any units protected for relaying as specified below. Protected units are unavailable to the extraction step.

Every $y$ is chosen distinct, occupied in the current remainder and satisfying
$$
 \sum_{v\ \text{empty in the current remainder}} K(y,v)\le 1/\log k .
 \tag{13}
$$
This excludes at most $O(Pk\log k+J)$ choices, by the column sums and (2). Its own extraction increases the sum, omitting $v=y$, by $o(1)$. For group levels there are only a constant number of committed units at this step and the kernel is $o(1)$ off the diagonal. For single-label levels use $\sum_{i=1}^m 2^{i+1}/L_i=o(1)$ by the two-step ratios above and the first two positive levels.

In the group case additionally forbid any site sharing a neighbor with an earlier chosen site. This excludes $O(Jd^2)=O(d^3)$ sites, which might exceed $Pk^3$ when $s$ varies. Here and in this case alone §5.1 is used with this extra exclusion. Its proof is unchanged since $d^3=o(N_m)$ in (6). With $Y_0$ all the chosen sites, for every $v$,
$$
 \sum_{y\in Y_0,\ y\ne v}K(y,v)\le O(1/d)+Jd^{-2+o(1)}=o(1)
$$
by the absence of two neighbors of $v$ and $J=O(d)$. Summing over the $O(J)$ sites made empty by commitments shows that later extractions add $o(J)$ in total to (13), always omitting self entries.


For the single-label case put
$$
 V=P/(Jk^5),\qquad
 I(y,z)=\sum_v K(y,v)K(z,v).
$$
We have $J/V=o(1)$ and $2^m k/V=o(1)$. Require
$$
 \sum_{z\ \text{earlier}} I(y,z)\le1/V. \tag{14}
$$
This excludes at most $VJ(k+1)^2$ sites by summation. Right after committing the units for $y$, protect one remaining unit, if present, at every $v$ with $K(y,v)>1/V$. Only one protection is needed per site. The total protected is at most $JV(k+1)=o(P)$. These requirements and (13) fit the exclusions and withholding of §5.1.

For any $v$ the sum over $y\in Y_0$, $y\ne v$, of $K(y,v)$ is bounded by its largest off-diagonal term plus $\sqrt{2J/V}$. Indeed the cross products sum to at most $J/V$ by (14), and the square of the sum except for the largest term is bounded by twice the cross products. This proves the required $o(1)$ bound.

Let $U$ be the set of all sites newly emptied at some step. Later losses in (13) after a site $y$'s own step involve only the truncated kernel
$$
 K_*(y,v)=K(y,v)\mathbf1_{\{K(y,v)\le1/V\}},
$$
thanks to protection. Since $\sum_v K_*(y,v)^2\le(k+1)/V$, Cauchy–Schwarz and (14) give
$$
 \sum_{v\in U}\sum_{y\in Y_0}K_*(y,v)
 \le \sqrt{J2^{m+1}\,J(k+3)/V}=o(J).
$$


In either case at least half the chosen sites now see $o(1)$ total kernel weight of final empty sites other than themselves, uniformly, by the total loss estimates. Keep $t2^m$ of these as $Y$. Let $F$ consist of final empty sites of the remainder and all other auxiliary sites, excluding $Y$. Then $|F|=O(P)$. The two bounds in (9) hold on the supply side.

## 6. Building the last moves

For each of the $t$ units of demand we want a binary tree of depth $m$ with that target as root, and all leaves distinct across the whole collection. We need only a graph map from each tree, allowing internal vertices to coincide. Each leaf should have its singleton in the remainder. If a pair is sent along an occupied path from $Y$ to that leaf, it gains one unit, so it has a pair. Once every leaf has a pair, each child sends one unit to its parent, from the leaves up. This delivers two units per tree at the root, more than required. Intersections of internal vertices impose no restriction because each use consumes only the designated arrivals.

Let $X$ denote the desired leaf set. Always exclude $F\cup Y$ and vertices $x$ for which $\sum_{v\in F} K(x,v)>1/\log k$. This costs $O(Pk\log k)$ exclusions as before. We will ensure (9).

For group levels take successive choices of a group of $s$ outside labels and then a group of $s$ inside labels, alternating to depth $m$. Use two fresh disjoint groups to distinguish the children at each depth. Even vertices in the tree retain the original set except for all chosen inside groups, replaced by all chosen outside groups. Odd vertices consist of all chosen inside groups and all outside labels except the chosen outside groups. These sizes and adjacencies follow directly from the alternating counts. There are enough labels since $m$ is fixed and $s=o(k)$. Every leaf is distinct within its tree.


At each new tree also exclude earlier leaves and every site having a common neighbor with an earlier leaf. This adds $O(Jd^2)$ exclusions. A random relabeling preserving the root makes each leaf uniform on level $m$ in (6). The exclusion fraction is $o(1)$ by (10), so a union bound over the fixed $2^m$ leaves gives a valid tree. At any $v$ at most $2^m$ leaves can be neighbors, all from one tree. Hence the off-diagonal sum for $X$ is $o(1)$ as for $Y$.

For single-label levels the leaf count grows. We use two elementary facts about fixed-size sampling.

### 6.1. A pair of choices

Fix $\eta=10^{-4}$. For a uniform $l$-subset of $h$ labels, $1\le l\le h/2$, allow also independent auxiliary randomness. For any event of probability $\delta$, if $h$ is sufficiently large in terms of $\eta$, there are distinct labels $i,j$ such that both conditional probabilities
$$
 \Pr(\text{event}\mid i\text{ in},j\text{ out}),\quad
 \Pr(\text{event}\mid j\text{ in},i\text{ out})
$$
are at most $(1+\eta)\delta$.

To prove this assume $\delta>0$. The probabilities $p_i$ conditional on $i$ being in have mean $\delta$. A positive fraction are at most $(1+\eta/8)\delta$. Dividing that range into intervals of width $\eta\delta/8$ gives a set $J'$ of $b\ge c_\eta h$ labels in one interval. Write $\rho=l/h$. On $J'$ the two ordered probabilities for any pair differ by at most $\eta\delta/4$. Indeed subtract $p_j$ from $p_i$ and divide by $(1-\rho)h/(h-1)$.


For $Z$ selected labels in $J'$ we have $\mathbb E[Z\mid\text{event}]\le(1+\eta/8)\rho b$. By concavity,
$$
 \mathbb E[Z(b-Z)\mid\text{event}]
 \le (1+\eta/8)\rho(1-\rho)b^2 .
$$
For a conditional mean at most $\rho b$ use monotonicity to $b/2$. For a larger mean bound its first factor by the stated upper bound and its complementary factor by $(1-\rho)b$. Dividing by $b(b-1)\rho(1-\rho)h/(h-1)$ and multiplying by $\delta$ now bounds the mean ordered probability over pairs in $J'$ by $(1+\eta/8)\delta b/(b-1)$. Choose a pair with average over its two directions no larger. The difference estimate finishes the proof for large $h$. At $\delta=0$ any pair works.

### 6.2. A sparse family of possible leaves

Fix a sufficiently large constant integer $L$ for §6.1. For a tree root $A$ designate $s-1$ outside labels as padding. Separately partition the $k$ inside and the $k+1$ other outside labels into blocks, with blocks of size $3L$ to be used for the choices and unused labels in singleton blocks. We require $m/2$ selected labels on each side, at most $L$ from each block, with counts fixed in advance. This fits because
$3L\lceil m/(2L)\rceil\le k$ for large $k$, by (7) and (10). Padding labels are never selected.

Let $\mathcal F$ be all sets obtained by deleting the selected inside labels and adding the selected outside labels. Membership imposes a fixed count on every block, including further singleton blocks for the padding. For every vertex $v$ we have
$$
 \sum_{x\in\mathcal F,\ x\ne v} K(v,x)
      = O_L(\log k/k). \tag{15}
$$


Indeed at a positive even level $2u$ about $v$, a uniform set is obtained by dropping $u$ labels of $v$ and adding $u$ outside it. At odd level $2u+1$, keep $u$ labels of $v$ and omit $u+s$ from its complement. In each case condition on choices in $v$. On the complement of size $k+s$ we must sample $h=u$ or $h=u+s$ labels with specified counts in all induced blocks. The probability is at most
$$
 \frac{(3L)^2}{h(k+s-h-3L)} .
$$
In fact from each successful sample one can swap a selected label and an unselected label in distinct blocks in at least the denominator's number of ways. The resulting two count errors identify the two blocks and give at most $(3L)^2$ inverse choices. Sum over levels, using $k+s-h\ge k/2$, to get (15).

For each new tree, in addition to the basic exclusions, exclude $x$ such that
$$
 \sum_{z\ \text{earlier leaf}} I(x,z)>1/V .
$$
This includes earlier leaves themselves since $K(x,x)=1$. As in (14), the total exclusions are at most $Pk^3$ for large $k$. Their fraction on level $m$ is less than $(1+\eta)^{-m}$ by (12), since $3\log_2 k\le0.0003 B$ and $m\log_2(1+\eta)<0.000053 B$. Randomize the block identities and padding by relabeling at the root. By symmetry some $\mathcal F$ has excluded fraction below that bound.

Take uniform selections within blocks, independently. Alternate selecting an outside label and an inside label, in a fixed schedule respecting the counts. At each node in this procedure apply §6.1 in the current block, with event that the final leaf is excluded. Use the two labels as the two possible next choices, in each branch permanently forbidding its sibling label. The new conditional law is still a product of uniform fixed-count samples on the remaining blocks.


At all active steps at least $L$ labels remain in the block and the remaining sampling fraction is at most $1/3$. Hence every branch ends with conditional bad probability less than one. At the end this probability is zero or one, so all leaves are good. The sibling exclusions make the leaves distinct. Map the tree to the graph by the group-level rule with one label at a time, at each odd step omitting also the fixed padding labels. In particular at odd depth $2u+1$ there are $u$ selected inside labels and $u+s$ omitted outside labels, giving a vertex of size $k$ disjoint from its predecessor and each successor.

For a fixed $v$, each tree contributes $o(1)$ to the off-diagonal kernel sum by (15). The sum of cross products between different trees is at most $J/V=o(1)$ by the overlap exclusions. Bounding the total by the largest tree contribution plus $\sqrt{2J/V}$ proves (9).

In both cases linkage from §4 and the leaf payments above finish the play. This contradiction rules out $P/d\to\infty$.

## 7. Local structure for $P=O(d)$

In the rest of the proof we use precisely the $p$ pairs of (2), ignoring surplus pairs while keeping all odd singletons. We have $|R\cup Q|=O(d)$. The following facts apply to **any** set $S$ of $O(d)$ sites. Fix $\beta=1/1000$.

1. All but $o(d)$ vertices see fewer than $\beta d$ neighbors in $S$.
2. Deleting $S$ leaves a component containing all but $o(d)$ of the remaining vertices.
3. For $S=R\cup Q$ call vertices with at least $\beta d$ neighbors there bad, and the others good. The bad vertices admit a partition into $O(1)$ groups. Members of each group are nonadjacent and any two distinct ones have a common neighbor. For different groups the unions of their neighborhoods intersect in $o(d)$ vertices.


Here and below, **seen** means adjacent. To prove these assertions, note first that for two vertices at Johnson distance $j=|x\setminus y|$,
$$
 |N(x)\cap N(y)|=\binom{k+s-j}k
 \le \left(\frac{s}{k+s}\right)^j d \le (2/3)^j d . \tag{16}
$$
In particular adjacent vertices have $o(d)$ common neighbors. If $c=0$ even the largest distinct-vertex codegree is $o(d)$. In that case only $O(1)$ vertices see at least $\beta d$ neighbors in $S$. Otherwise take any sufficiently large fixed number of them and count their neighbors in $S$, subtracting pairwise overlaps, to exceed $|S|$. Use singleton groups.

For $c>0$, $d$ grows exponentially in $k$. Put $|S|\le C d$ with $C\ge1$ and fix $M$ with $(2/3)^M<\beta^2/(2C)$. A family of $b$ vertices seeing at least $\beta d$ neighbors in $S$ at pairwise Johnson distance greater than $M$ has bounded size. Counting incidences with multiplicities and applying Cauchy–Schwarz gives
$$
 (b\beta d)^2 \le Cd\big(bd+b^2(2/3)^M d\big).
$$
By maximality, $O(1)$ Johnson balls of radius $M$ cover these vertices. Each ball has polynomial size. Join centers at Johnson distance at most $C'\log k$, taking $C'$ sufficiently large, and use the resulting connected components as groups, assigning each covered vertex to one of its centers. Within a group the distance is $O(\log k)<s$ for large $k$. Across groups the distance is at least $C'\log k-2M$, so (16) even summed over all cross pairs gives $o(d)$ for sufficiently large $C'$. This proves 1 and 3.


For 2 when $c=0$, the group kernel of §4 gives a path from any vertex outside $S$ seeing fewer than $\beta d$ of its members to a uniform site with probability at least $1-\beta-o(1)$ of avoiding $S$. Here neighbor entries are $1/d+1/n$, and beyond the first neighbors $O(d)d^{-2+o(1)}=o(1)$ suffices. Thus its component contains more than half the graph.

When $c>0$ take a random walk with uniform neighbor choices. Its two-step transition to a site at Johnson distance $j$ is at most $(2/3)^j/d$ by (16), including returns. From anywhere the probability of being in $S$ at any fixed step at least two is $o(k^{-3})$. For step two split at $j=C''\log k$ with large fixed $C''$, bounding the number of nearby sites by $\exp(O(\log^2 k))$ and summing over $O(d)$ sites farther away. For a later step apply this to the last two steps. By time a sufficiently large constant times $\log k$ the walk is within $o(1)$ of uniform in total variation. Indeed couple with a walk started uniformly. Given states at distance $j$, biject their complements fixing common labels. Use matched uniform $k$-sets in the complements, giving expected next distance $jk/(k+s)$. This contracts by a constant factor. Uniform measure is stationary and the coupling fails with probability bounded by the expected distance. Starting outside $S$ with fewer than $\beta d$ neighbors in $S$, the walk avoids $S$ until that time with probability at least $1-\beta-o(1)$. Its component therefore has more than half the vertices. This proves 2.

## 8. Accounting for two ends of an occupied route

We spell out how the local choices fit together. A **gate** is a neighbor of a target assigned to supply one of its requested units. A **port** is a neighbor of a source assigned to start a transmission using pairs at that source. These assignments will use distinct gates, one per unit, and distinct ports, at most one per transmission. Gates lie outside $R$. A port may itself be a gate or target.


A gate needs one arrival if odd, two if in $Q$. When supplied it spends two units to deliver. A port in $Q$ costs two pairs of its source. Any other port costs one pair, either to make a pair using its singleton or to satisfy a request there if the port is itself a target. Call this latter price of one pair cheap. All counts here refer to the initial board after target reservations.

### 8.1. Linkage and cancellation

For the sets of assigned ports $A_P$ and gates $A_G$ it suffices that each port has $\Omega(d)$ neighbors outside
$$
 R\cup Q\cup A_P,
$$
and each gate has $\Omega(d)$ neighbors outside $R\cup Q\cup A_G$. We require these conditions only of endpoints that remain active after the operations below. For example they hold at good endpoints when both sets have size at most $2d/3$.

First consider requests with gates needing a total of $b$ arrivals. Assume $b$ distinct ports are affordable. Send the assigned pairs to the ports, holding previous stock separate. Every port at a target fills one request there, so cancel a gate assigned to that target. This removes at least one arrival requirement per such port. If a remaining port is also a remaining gate it can fulfill that gate by itself, removing one port and one or two arrival requirements. Drop any surplus transmissions. We are left with $b_0$ active ports and active gates with total arrival demand $b_0$, the two endpoint sets disjoint. Each active port can send one unit on a path. The interior may use odd singletons, excluding active endpoints and already spent singletons. An odd gate canceled before spending or an unused odd port can still relay by its original singleton. Every already spent off-target singleton in the cancellation step is in **both** assigned sets. Sources can also be ports, gates or interior vertices. The total number of pairs spent at any source is at most its assigned stock of pairs, so its original singleton if any is separately available. This convention works also for crossed assignments of ports to sources.

We sometimes supply certain requests directly, using a pair at an adjacent source or two source pairs via a common neighbor. A direct payment via a neighbor leaves all previous stock at the neighbor intact. Such payments use separate pairs. Their coordination with cancellation will be specified where needed.


To link the active endpoints, use unit vertex capacities at allowed interior vertices as in §2. Place arcs from a supersource to active ports of capacity one, and arcs from active gates to a supersink of capacity their arrival requirements. All arcs through adjacencies from a port into the interior, within the interior in either direction, from interior to gate or directly from port to gate have capacity greater than $b_0$.

If a cut has capacity below $b_0$, let $Z$ be the set of interior split arcs paid, $z=|Z|$. Denote the ports still on the source side by $U$ and the gates on the sink side by $V$. With $c(V)$ their total arrival requirement,
$$
 |U|+c(V)>b_0+z . \tag{17}
$$
The allowed interiors minus $Z$ have a component containing all but $o(d)$ of those vertices by §7, since only $O(d)$ vertices were removed. All but $o(d)$ endpoints touch this component by §7 applied to its complement. An attached port in $U$ and attached gate in $V$ would give an unpaid crossing path. Thus $|U|=o(d)$ or $c(V)=o(d)$ since gate capacities are at most two. By (17), $z=o(d)$ and the opposite set includes all but $o(d)$ of its active endpoints.

Neither $U$ nor $V$ can be empty. Take any endpoint on the small side. By the stated endpoint condition it has $\Omega(d)$ neighbors available as interiors or as active opposite endpoints. Indeed any already spent off-target singleton is excluded by its own side's assigned set. So it touches the component or has a direct arc across the cut. In the former case the opposite side has an attached endpoint if $b_0$ is of order $d$. If $b_0=o(d)$, every active endpoint touches the component by the same endpoint condition and $z=o(d)$. These alternatives suffice on subsequences. This contradiction gives an integral flow. Along each resulting path send one pair's contribution, then spend the gate pairs. This proves the sufficiency.


### 8.2. Selecting gates

In each bad group containing targets let $a_i$ be their number and $t_i$ their total demand. Let $g_i$ be the largest $|N(r)\cap Q|$ for such a target $r$ in group $i$. Assign their gates first, processing groups in decreasing order of $g_i$. Use only good off-target vertices, preferring odd ones. Within each group start at a maximizing $r$, take as many odd gates there as possible up to its quota and defer its remaining assignments until the other roots in the group have chosen. For each other root take odd gates first, then even if needed.

The targets within the group are nonadjacent. Before accounting for choices within that group, every member has at least
$$
 d-(a-a_i)-o(d)
$$
eligible neighbors, of which at least $d-g_i-(a-a_i)-o(d)$ are odd. The loss $o(d)$ covers bad sites and choices in previous groups by §7. Since $t_i+a-a_i\le t\le d/2$, there are enough choices even for the deferred assignments. If some request must use an even gate, at least the indicated lower bound on odd options has been taken by the group, since a root needing an even gate exhausted its odd options. Thus with $u_i$ even gates in the group,
$$
 u_i\le [t_i+a-a_i-d+g_i+o(d)]_+
      \le [t-d+g_i+o(d)]_+. \tag{18}
$$
Every remaining target is good and can use odd gates greedily, since at most $t$ sites have already been taken. Put
$$
 U=\sum_i u_i,\quad b=t+U,\quad w=|\{i:u_i>0\}|.
$$
These denote extra arrivals, total arrivals, and number of groups with shortage, respectively. In particular $U\le t$. The groups with shortage require
$$
 q\ge\sum_{u_i>0}g_i-o(d)
   \ge w(d-t)+U-o(d) \tag{19}
$$
by their negligible cross intersections.


We claim $p\ge b$. This is immediate for $w=0$. If $w>0$, then
$$
 p-b\ge \tfrac12\big(w(d-t)-U\big)-o(d).
$$
For $t\le d/3$ this leaves $\Omega(d)$ spare pairs. For $t\le d/2$ it still does except, on subsequences, when
$$
 w=1,\quad t=d/2+o(d),\quad U=t-o(d),\quad q=d+o(d).
 \tag{20}
$$
In that case $g_i=d-o(d)$ for the group with shortage. Let $r$ be its maximizing root. All but $o(d)$ of $Q$ lie in $N(r)$. We have $a=o(d)$ since $t_i\ge U$ and the group has $o(d)$ sites. All neighbors of $r$ are good by (16) for adjacent pairs. Every other target sees at most $(2/3)d+o(d)$ of $Q$ by (16). The odd gates taken first at $r$ number $o(d)$. Thus the other targets in this group, if carrying total demand $\Omega(d)$, would take $\Omega(d)$ odd gates, a contradiction. The demand $t_r$ at $r$ satisfies $t_r=t-o(d)$, and all others use odd gates. The only loss among the $d-g_i$ odd or target neighbors of $r$ is at most $a-1$ target sites, **provided this group is served first**. This is why we choose group order by decreasing $g_i$. Under (20) all other groups have $g_j=o(d)$ by (19)'s intersection argument and $q=d+o(d)$, so this condition holds. Hence
$$
 U\le t_r-(d-g_i)+(a-1)\le t-d+g_i\le g_i/2.
$$
As $U$ is integral, $p\ge b$ in this case too.

### 8.3. Selecting ports when at most two thirds of the degree are needed


Suppose $p'$ pairs are available at specified sources, $p'\ge b'$ and $b'\le2d/3$ ports are needed. Let $f$ be the maximum number of neighbors in $Q$ of an available source, taking $f=0$ if none. Require ports to be good, with a further $o(d)$ sites optionally forbidden. Each source has $d-o(d)$ options counting both prices, at least $d-f-o(d)$ cheap. Each good source has at least $d-\beta d-o(d)$ cheap options, more than $b'$.

Try to assign cheap ports greedily until the quota is met or no further cheap port can be assigned to a source with pairs left. In the latter case at least $d-f-o(d)$ cheap ports have been assigned if the quota is still unmet. Some source has pairs left because $p'\ge b'$, and all its cheap options have been used. Every such source is bad. Use the remaining pairs two at a time on distinct further ports. While below quota this is always possible for any two pairs at the same source. Rounding loses at most one pair **per bad source**, hence $o(d)$ in total. A failure therefore implies
$$
 p'+d-f-2b'\le o(d). \tag{21}
$$
More precisely, if a first set of choices already assures $h$ cheap transmissions, failure implies $p'+h-2b'\le o(d)$.

Here is how we will use this observation near equality. If all sources except one $x$ have at least a fixed positive fraction of $d$ cheap options, and $p'=2b'+o(d)$, any failure implies that all but $o(d)$ pairs are at $x$. Otherwise starting with other sources would either reach the quota or ensure $\Omega(d)$ cheap transmissions. This conclusion uses the actual sufficiency of the port choices, so a failed arbitrary order can simply be replaced by this better one.


## 9. The last possible failures at diameter at least three

Here $t\le d/3$. We start with the gates of §8.2. A bad group with even gates may also contain sources whose neighborhoods overlap those of its targets. We take advantage of their proximity before counting.

### 9.1. Separating the two costs

For each group with $u_i>0$, pay as many of its even-gate requests as possible using two pairs at a time at a source in that group. The payment goes directly via a common neighbor, guaranteed by §7. No original stock is required on the relay. Each payment replaces the entire demand for two arrivals at a gate. If any such requests remain in a group, discard the remaining pairs at its sources, at most one per bad site. Forbid as ports all targets served in this step. These exclusions cost $o(d)$ vertices, so every port at a target in the subsequent application of §8.1 has a still active request there.

Let $L$ be the number of payments, $U'=U-L$, $w'$ the number of groups with unpaid even-gate requests. There remain
$$
 b'=t+U-2L\le2d/3,\qquad
 p'=p-2L-o(d)\ge b'
$$
arrivals needed and pairs available. The inequality uses the margin in §8.2 when $U>0$. When $U=0$ nothing has been discarded. If $b'=0$ we are done.

Under failure, (21) gives
$$
 p+d-f-2t-2U'\le o(d). \tag{22}
$$
If $f$ is attained at a good source then $f\le\beta d$ and (19) using just the unpaid groups gives
$$
 p+d-f-2t-2U'
 \ge d-t-\beta d+\tfrac12 w'(d-t)-\tfrac32 U'-o(d).
$$
This is $\Omega(d)$ for $t\le d/3$, since $U'=0$ if $w'=0$ and $U'\le t$ otherwise. The same bound applies with no remaining source.


Otherwise the maximizing source $x$ is bad and belongs to none of the unpaid groups. Their demands on $Q$ are separate from its own, up to $o(d)$. Thus
$$
\begin{aligned}
 q &\ge f+w'(d-t)+U'-o(d),\\
 p+d-f-2t-2U'
   &\ge d-t-\tfrac12 f +\tfrac12 w'(d-t)-\tfrac32 U'-o(d).
\end{aligned} \tag{23}
$$
For $w'=0$ the last expression is at least $d/6-o(d)$. For $w'\ge2$ it is at least $d/3-o(d)$. If $w'=1$, writing $U'\le t$ gives the lower bound $d-3t-o(d)$. Therefore the only remaining regime in (22) is
$$
 w'=1,\quad t=d/3+o(d),\quad U'=t-o(d),\quad
 f=d-o(d),\quad q=2d+o(d). \tag{24}
$$
Here $q$ is forced by the first inequality of (23) and (22). In particular $L=o(d)$. A maximizing root $r$ in the unpaid group has $g=|N(r)\cap Q|=d-o(d)$ by (18). All but $o(d)$ of $Q$ lie in $N(x)\cup N(r)$, with intersection $o(d)$.

### 9.2. Exact payment at the boundary

Return to the original $p$ pairs and requests, undoing all provisional assignments and ignoring the previous direct-payment scheme. We retain its implications about the initial board. Every vertex other than $x,r$ sees at most $(2/3)d+o(d)$ of $Q$. Indeed when $c=0$ even both overlaps are $o(d)$. Otherwise the two bad groups are separated by Johnson distance tending to infinity, so by (16) at least one overlap is $o(d)$ uniformly, and the other is at most $(2/3)d$.


Since the group of $r$ carries at least $U'$ requests, $a=o(d)$. Every other target has at least $d/4$ good odd options. If the total demand away from $r$ were $\Omega(d)$, choosing those odd gates first would give $\Omega(d)$ odd gates. Completing the gate selection with good sites is then easy since $a=o(d)$ and $t\le d/3$. This would reduce $b$ by $\Omega(d)$ below $2t$ and (21) would rule out failure, since $p=4d/3+o(d)$. Therefore $t_r=t-o(d)$. Also all but $o(d)$ pairs must be at $x$. Indeed use the original gates of §8.2, for which $p=2b+o(d)$, and observe that every other source has at least $d/4$ cheap good choices. Apply the last observation of §8.3.

If $x$ is within distance two of $r$, it can pay all $t_r$ requests there with at most $2t_r$ pairs. Its remaining $\Omega(d)$ pairs can meet the other $o(d)$ requests. Choose distinct good odd gates for the latter, and an equal number of good ports at $x$, disjoint from the gates and all targets, even allowing two pairs per port. Apply §8.1. We can therefore assume $N(x)$ and $N(r)$ disjoint and $x,r$ nonadjacent.

Now take as many odd gates as possible at $r$ outside $R$, **including** any bad ones. There are at most $d-g=o(d)$ such gates. The other requests away from $r$ can all use good odd gates. Finally fill $r$'s remaining quota with even gates. Availability follows since only $o(d)$ other sites are barred and $t\le d/3$. The new arrival count satisfies
$$
 b\le t+t_r-d+g+a-1\le2t-d+g ,
$$
and $b=2t-o(d)$. Here $t_r+a-1\le t$ is what permits an exact estimate for many destinations.


At $x$ use all $d-f=o(d)$ cheap ports, including bad sites and targets. Other sources use their $o(d)$ pairs one per port, choosing good cheap sites greedily. Finish with two-pair ports at $x$. There are enough distinct choices since $b\le2d/3$ and other sources used $o(d)$ of them. The exact budget suffices. Indeed $q\ge f+g$ and
$$
\begin{aligned}
 p+d-f-2b
 &\ge t+(f+g-1)/2+d-f-2(2t-d+g)\\
 &= (d-3t)+\tfrac32(d-g)+\tfrac12(d-f)-\tfrac12
 \ge -\tfrac12 .
\end{aligned} \tag{25}
$$
The left side is an integer. Thus even rounding once on the remaining pairs at $x$ poses no problem.

The extra sites allowed in this selection satisfy the condition of §8.1. A port in $N(x)$ sees $o(d)$ ports by (16) for adjacent vertices, since all but $o(d)$ ports lie there. It is distinct from $x,r$, so it sees at most $(2/3)d+o(d)$ of $Q\cup R$. The same argument applies to gates in $N(r)$. All other endpoints are good. The play of §8.1 succeeds, contradicting failure even at the integer boundary.

## 10. Diameter two below the common-neighbor range

It remains to handle $k-1\le s<2k-2$. Now $c\ge1$ and $t\le d/2$. Any two pairs **at one source** can meet any request. For a neighbor use one and ignore the other. For distance two, send two contributions via a common neighbor. We cannot in general choose arbitrary pairs at distinct sources for this shortcut.

Start with the $p$ pairs of (2), mass at source $x$ counted in pairs as $p_x$. Take gates as in §8.2. Put
$$
 A=\sum_x\lfloor p_x/2\rfloor,\quad L=\min(A,U).
$$


Set aside $L$ direct deliveries now by reserving $L$ groups of two pairs each, every group at one source. Defer choosing their destinations. We need to supply only
$$
 b'=t+U-2L\quad\text{ports from}\quad p'=p-2L\ge b'
 \tag{26}
$$
remaining pairs. Indeed first use any ports at targets as in §8.1. If this cancels $j$ requests, use the reserved deliveries on the remaining requests, preferring those with even gates. If any requests are still unmet, their gate arrivals number at most
$$
 t-j-L+(U-L)=b'-j
$$
since $L\le U$. Any port coinciding with a surviving gate covers it as before. In particular no port at an already paid target was counted as satisfying a second request there. Direct payments preserve all assigned stock except the reserved pairs they spend.

### 10.1. Too few groups of two pairs to replace all even gates

If $A<U$, after reserving the direct deliveries every remaining source has exactly one pair. We want $b'$ **distinct** good cheap ports. Also we want that every port sees a positive fraction of its neighbors outside the chosen ports and $Q\cup R$, even when $b'$ approaches $d$.

Choose a set $W$ with every vertex seeing between $0.94d$ and $0.96d$ of its neighbors in $W$. Independent inclusion with probability $0.95$ works with positive probability by a binomial tail bound and a union bound over $n$, since $d$ grows exponentially and $\log n=O(k)$. Require the ports to be in $W$. This ensures the condition of §8.1, since ports are good. Good gates already satisfy it since $t\le d/2$.

If $p-b=\Omega(d)$, ignore all remaining bad sources, at most $o(d)$. Otherwise, passing to a subsequence, $p-b=o(d)$ and (20) holds since $U>0$. In this case $Q$ lies up to $o(d)$ sites in the neighborhood of the maximizing root $r$ of §8.2. Every source is distinct from $r$ and so sees at most $(2/3)d+o(d)$ of $Q$.


Select $b'$ of the remaining pairs in either case. Any selected bad sources can choose good cheap ports in $W$ first, since they each have at least $d/4$ choices and number $o(d)$. For the good sources, use Hall's marriage theorem. Each has choices left, and for any two distinct good sources the union of their original neighborhoods has size at least $(4/3)d$ by (16). Restricting to good cheap options in $W$ and excluding used ports leaves at least
$$
 (4/3)d-2(0.06+\beta)d-o(d)>d\ge b'
$$
in the union. The Hall condition follows for every subset. This supplies the ports and completes this case.

### 10.2. All even gates can be replaced

For $A\ge U$ we have $b'=t-U\le d/2$. If this is zero we are done. Otherwise try §8.3 on the residual pairs. With $f$ the largest number of neighbors in $Q$ at a residual source, failure forces
$$
 0\le d-t-\lceil f/2\rceil
 \le p+d-f-2t=p'+d-f-2b'\le o(d).
 \tag{27}
$$
Here $q\ge f$ and $t\le\lfloor d/2\rfloor$. Thus $t=d/2+o(d)$ and $f=q+o(d)=d-o(d)$. Take $x$ attaining $f$. Almost all of $Q$ is in $N(x)$, so every other source and every target sees at most $(2/3)d+o(d)$ of $Q$. If $w\ge2$, (19) gives $U=o(d)$. For $w=1$, (18) gives $U\le d/6+o(d)$. In all cases $b'\ge d/3-o(d)$.


Now $p'=2b'+o(d)$, and other sources have at least $d/4$ good cheap options. By §8.3 all but $o(d)$ residual pairs are at $x$. Use every cheap port at $x$, including bad sites and targets, totaling $d-f=o(d)$. The other residual pairs can each use a distinct good cheap port, then finish at $x$ with expensive ports. As in (25), the exact integer inequality $p'+d-f\ge2b'$ from (27) suffices, since only at $x$ do we round.

Every $y\in N(x)$ sees $o(d)$ ports and $o(d)$ neighbors in $Q$, by (16) for adjacent vertices and concentration in $N(x)$. There may be many targets in this case, but $a\le d/2$. Thus the endpoint condition in §8.1 holds, including at bad ports. This completes the contradiction and the proof of Theorem 1.


## 11. Finite stress tests and formal scope

The accompanying Python program uses only the standard library. It computes the entropy margins in (7) and (12) with rational bounds from the power series of the inverse hyperbolic tangent, including the geometric tail. It builds 16 graphs with $2\le k\le8$, checks (5) by direct enumeration and tests the obstruction rates on all 1,236,664 directed edges. Separately it constructs paths by backward search from possible last neighbors, committing two disjoint transmissions per requested unit in the two-empty-neighborhood examples. The threshold suite runs 26 plays with 1,988 legal moves at the candidate boundary, including simultaneous deliveries on 28 distinct sites. These plays verify particular configurations only.

For example, take $K(15,6)$ with $5,005$ vertices and degree $84$. Use the two empty neighborhoods of §2, and change the starting stack with $t$ so the total mass is $n+2t-2$. Each target pebble needs four starting pairs. The table shows exactly when this layout fails in the example, by legal plays up to 28 and the potential thereafter.

| Requested units | Starting pairs | Pairs needed |
|---:|---:|---:|
| 24 | 108 | 96 |
| 26 | 110 | 104 |
| 28 | 112 | 112 |
| 29 | 113 | 116 |
| 30 | 114 | 120 |
| 32 | 116 | 128 |

The Lean file proves monotonicity for arbitrary finite plays in the rate relaxation of §2. The graph-specific assignment of types to sites is checked in the text, and only the two lower-bound examples are encoded as plays subject to those rate constraints. Further proofs cover reservation, the common-neighbor residual count, the exact budgets (25) and (27), the one-group shortage estimate and the flexible direct-payment count. The asymptotic extraction, incidence and linkage arguments remain written proofs. Neither the finite computation nor the formal checks provide a value of $k_0$.
