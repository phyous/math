## Abstract

How much link loss can a low-diameter interconnect absorb while keeping **every** router pair within four hops? For the 993-router PolarFly graph, we prove a probability above 97.3% when each link independently fails with probability 55%. With failure probability 52% the guarantee exceeds 99.84%. The first guarantee is conservative. Direct simulation gives about 98.5% for 55% loss. We also bound failure under a fixed number of surviving links. A pairwise matching bound handles dependence between alternate paths. Following the diameter argument of Bollobás (1981), for each fixed hop budget $k\geq4$ we also obtain a sharp asymptotic transition and Poisson limit. A negative control shows why the limiting expression should not be used as a finite-size reliability calculator.

## 1. Network and question

For a prime power $q$, consider the projective points of $\mathbb F_q^3$, identifying nonzero scalar multiples. Join distinct points $[x],[y]$ when $x\cdot y=0$. Ignore loops throughout. This graph $ER_q$ is the unexpanded PolarFly topology. Its $n=q^2+q+1$ routers are the vertices. Use each undirected link independently with probability $r$. Write $D=\infty$ for a disconnected surviving network, and otherwise let $D$ be its maximum shortest-path length.

The projective line perpendicular to any point contains $q+1$ points. Its center is among them exactly for a point satisfying $x\cdot x=0$, called a quadric vertex. Thus degrees are $q$ or $q+1$. Perpendicular lines for two distinct points meet in just one point. Consequently each vertex pair has at most one common neighbor, and every nonadjacent pair has exactly one. In particular there are no four-cycles. For the finite calculation at $q=31$, direct enumeration also verifies these facts and the counts of pair types.

Lakhotia and coauthors [introduced PolarFly](https://arxiv.org/abs/2208.01695). Their Table V specifies 993 routers at $q=31$, Table VI counts short paths, and Section IX.B and Figure 14 report a trajectory selected for median disconnection ratio, including diameter four at 55% link breakage. Our question differs. For independent link failures at a given probability we bound the chance of success for the entire network, including disconnected outcomes. We allow arbitrary routing on surviving links. We make no throughput or latency claim.

## 2. A finite reliability certificate

Fix routers $x,y$. Put $e=1$ if adjacent and 0 otherwise, and let $c$ count common neighbors. Define

$$
A=N(x)\setminus(N(y)\cup\{y\}),\qquad
B=N(y)\setminus(N(x)\cup\{x\}).
$$

Exchange $x,y$ if needed to have $a=|A|\le b=|B|$. For $u\in A,v\in B$, prefer the edge $uv$ if present. Otherwise there is a unique path $u,z,v$ of length two. Its middle vertex cannot be $x$ or $y$ by exclusivity. Discard this option if $z\in A$ or $z\in B$. Appending $xu,vy$ to a kept option yields a path of at most four hops.

**Matching lemma.** The discarded pairs form the union of two disjoint matchings between $A$ and $B$. Here disjoint means that a pair cannot occur in both. The retained interior paths use disjoint edge sets. If $x,y$ are adjacent nothing is discarded.

For a discarded pair with $z\in A$, fixing $u$ determines $z$ as a common neighbor of $x,u$, then determines $v$ as a common neighbor of $z,y$. Fixing $v$ determines $z$ as a common neighbor of $x,v$, then determines $u$ from $x,z$. This proves one matching. Interchanging sides gives the second. For kept two-edge interiors, $z$ is outside both sets and determines $u,v$ uniquely from $x,z$ and $y,z$. Distinct pairs therefore use different middle vertices and cannot share an interior edge. Direct interiors go from $A$ to $B$ and do not conflict. For adjacent $x,y$, any direct interior or discarded pair would give a four-cycle. This proves the lemma.

Write $s=1-r^2$. Condition on the surviving first and last links to $A,B$, and denote their counts by $X,Y$. These sets are independent and uniform given the counts. Each retained option between live endpoints succeeds independently with conditional probability at least $r^2$. The independence is for the **interiors** after conditioning. It need not hold for complete paths.

If $e=0$, extend each discarded matching to an injection from $A$ into $B$. Let $H_1,H_2$ count live pairs in those injections. Conditional on $X,Y$, these counts have the same marginal distribution, possibly with dependence. The probability of no surviving option is bounded by

$$
s^{XY} \mathbb E[s^{-H_1-H_2}\mid X,Y]
 \ \le\ s^{XY}\mathbb E[s^{-2H_1}\mid X,Y]
$$

by Cauchy–Schwarz. The inequality remains valid if the right side exceeds one. Given $X=i$ and the first live set, the $i$ matched elements of $B$ contribute exponent $i-2$ when live, the other $b-i$ elements contribute $i$. For $e=1$ no matching correction is needed. A direct link or the length-two shortcut through the common neighbor uses separate edges independent of all the options.

Putting this together, the probability that $x,y$ are farther apart than four hops is at most

$$
(1-r)^e s^c
\sum_{i=0}^a {a\choose i} r^i(1-r)^{a-i}
(1-r+r s^{i-2})^{j}
(1-r+r s^i)^{b-j},
\qquad j=(1-e)i .
$$

For adjacent pairs this is an equality. A three-edge detour would make a four-cycle. A simple four-edge detour cannot use a common neighbor as its first internal vertex, since the other endpoint would then be a second common neighbor of the first and last internal vertices. The same holds at the last internal vertex. Thus the list of possibilities is exhaustive in the adjacent case.

### Applying the bound

At $q=31$ there are 32 quadric vertices and 961 others. No two quadrics are adjacent, since that would put a two-dimensional totally isotropic space inside its one-dimensional orthogonal complement. The 992 links incident to quadrics have no common neighbor. The other 14,880 links have one. Counting the remaining pairs by their degrees yields the table below, also checked by constructing all 492,528 unordered pairs.

| Adjacent $e$ | Shared $c$ | $a$ | $b$ | Pairs |
|:---:|:---:|---:|---:|---:|
| 1 | 0 | 30 | 31 | 992 |
| 1 | 1 | 30 | 30 | 14,880 |
| 0 | 1 | 30 | 30 | 496 |
| 0 | 1 | 30 | 31 | 29,760 |
| 0 | 1 | 31 | 31 | 446,400 |

A union bound over pairs requires no independence between pairs. The resulting sums, displayed rounded upward, are

| Failure probability | Upper bound on $\Pr(D>4)$ | Lower bound on $\Pr(D\le4)$ |
|---:|---:|---:|
| 0.55 | 0.066987 | 0.933013 |
| 0.52 | 0.004883 | 0.995117 |
| 0.50 | 0.000887 | 0.999113 |

The code computes the sum by exact fractions and again by counting matched live pairs with hypergeometric weights. Lean separately checks the integer evaluation giving a bound below 0.067 at $r=9/20$. It does not assume global independence of the paths or verify the preceding graph proof.

## A stronger calculation for both sampling laws

| Surviving links | Chance that all pairs are within four hops, rigorous lower bound | Successes in an additional 20,000 trials |
|---|---:|---:|
| Independently with probability 0.45 | 0.9730798542 | 19,701 |
| Uniformly selected set of exactly 7,142 out of 15,872 | 0.9745765649 | 19,710 |
| Uniformly selected set of exactly 7,143 | 0.9747283356 | — |
| Independently with probability 0.48 | 0.9984514992 | — |

The fixed counts bracket 45% of the links. These are **unconditional** guarantees, counting a disconnected network as a failure. Neither law covers shared rack, power or cable failures. The two bounds cannot be compared to infer which model actually fails more often. The original 0.933013 certificate under independent loss stands separately. The simulations use a different graph labeling and compare two-hop balls, without reliance on the analytical calculation.

### Disjoint paths that were left out of the original estimate

Use the same graph, $x,y$ the endpoints, $e$ their adjacency indicator, $c$ their common neighbor count, $A,B$ the exclusive neighbor sets of sizes $a,b$. Expose all $n=a+b+e+2c$ edges incident to either endpoint. A surviving direct edge or both edges to a shared neighbor give success for this pair, so consider only the other cases. Let $S\subset A,T\subset B$ be the live sets with sizes $i,j$. Given the counts, $S,T$ are independent uniform subsets under either law. Only interior links remain to be considered.

The edges directly between $A,B$ are a matching, by the common-neighbor property. For adjacent $x,y$ the matching is empty by absence of four-cycles. Otherwise all but at most one vertex on either side have such an edge. Indeed each $u\in A$ is nonadjacent to $y$ and has a unique common neighbor with it. This neighbor is in $B$ unless it is the common neighbor of $x,y$. At most one $u$ can be exceptional, by the same uniqueness applied to $x$ and this common neighbor. Exchange sides for the other bound.

For each of the $ij$ live pairs $u,v$ use the single edge $uv$ if available in the original graph. Let $t$ be the number of such live pairs with direct interiors, before sampling the interior links. For every other pair the unique two-link interior $u,z,v$ has $z$ different from $x,y$. **Keep it if $z$ lies outside $S\cup T$**, including when $z$ lies in the inactive part of $A$ or $B$. All the kept interiors have disjoint link sets. Each retained middle vertex lies outside the live sets and has at most one neighbor in $S$ and one in $T$, by the common-neighbor property with $x$ and $y$. No interior link is an exposed endpoint link.

Each discarded two-edge option with $z\in S$ charges to a direct edge $z,v$ on the live sets. For fixed $z,v$, at most one $u\in S$ can charge there since $u$ must be a common neighbor of $x,z$. This needs $i>1$. The analogous charge on the other side needs $j>1$. Thus besides the $t$ independent single-link opportunities in the independent model, there are at least
$$
 H=\max\{0,ij-t(1+\mathbf 1_{i>1}+\mathbf 1_{j>1})\}
$$
disjoint two-link interiors. Discarding other possible routes only weakens the estimate.

### Failure probability of disjoint blocks

For independent retention $r$ put $p=1-r,\ s=1-r^2$. For a uniformly chosen quota $K$, let $U=15872-n$, $V=K-i-j-w$, where $w$ is the number (zero or one) of live links to the common neighbor. The remaining links are a uniform $V$-subset of the $U$ links. In this case put
$$
 p=1-\frac VU,\qquad s=1-\frac{V(V-1)}{U(U-1)}.
$$
In either case the chance that all the selected opportunities fail is at most $p^t s^H$. To justify multiplication for uniform subsets, take any one block. Conditional on its number of live links, the chosen subsets inside and outside it are independent. Its failure probability decreases with that count, and the chance of all the other failures increases, by coupling samples of different sizes through a uniform permutation. Oppositely ordered functions of one random count have nonpositive covariance, as seen by subtracting two independent copies. Iterating on the remaining events bounds the joint probability by the product of the original marginal probabilities. No assumption of independent complete routes is involved.

### Average without enumerating every live subset

For adjacent pairs $t=0$. For nonadjacent pairs, after fixing $S$, the number $d$ of its direct partners in $B$ is either $i$ or $i-1$, truncated to the range $[0,b]$. Conditional on these choices, $t$ has probability
$$
 \binom{d}{t}\binom{b-d}{j-t}/\binom{b}{j}.
$$
Average $p^t s^H$ over this distribution and use the larger of the two answers over possible $d$. One may also condition in reverse and take the smaller upper bound. This last minimum is between two **averaged** bounds on exactly the same event for given $i,j,w$, not a data-driven choice between pointwise conditional probabilities.

Finally charge once for **any vertex with surviving degree below $D$** via a union bound over 32 vertices of degree 31 and 961 of degree 32, using the binomial or hypergeometric lower tail. For the rest, sum pairwise failure bounds only where both observed endpoint degrees are at least $D$. This avoids counting many bad pairs at a rare low-degree vertex. Do not condition the rest of the network on its minimum degree. The test takes $D=3$ for the four rows. For the two choices with $w=1$, increment either $i$ or $j$ by one when checking the respective endpoint degrees.

There are $\binom ai\binom bj$ patterns for each specified common-link state, absent $xy$ if originally present. Each pattern has weight $r^{i+j+w}(1-r)^{n-i-j-w}$, or $\binom U V/\binom{15872}K$ under the fixed quota. Sum over these choices and the five pair counts of the study. Subtract the union bound from one. The script uses integer weights and rounds every conditional bound **up** at scale $10^{34}$, then rounds the final success probability **down** to ten decimals.

### Independent controls

- The small-graph test verifies disjointness and the count for every live endpoint choice at orders 2, 3 and 5, totaling 344,904 cases. At order 3 it also compares the uniform-quota bound to exact inclusion-exclusion over every short path for each pair and all 25 link counts, 1,950 comparisons.
- An earlier check in `polar_cut.py` keeps direct links but drops every route through $A$ or $B$. It gives the weaker bound 0.967801567 for independent 45% survival. For fixed $S$ its correction to $s^{ij}$ is the mean product on a uniform $j$-subset of $B$ of weights $s^{-h_v}(1+r)^{-d_v}$. The holes $h_v$ are at most two per position and $2i$ total (at most one per position if $i=1$), and the direct indicators $d_v$ sum to at least $i-1$. The largest upper envelope puts all allowed holes in as few places as possible and all compulsory direct penalties at the opposite end. To see this, every sum of the top $k$ log weights is then as large as possible, with total fixed after padding holes and removing surplus penalties. The sum of products is symmetric and convex in the log weights. Equivalently, transferring log mass from a smaller coordinate to a larger one only increases the sum since terms with both factors are unchanged and terms with exactly one contain their sum. This check is not needed for the stronger bound.
- Run `python3 polar_quota.py` and `python3 polar_paths.py` for the rigorous calculation. The C++ illustration in `polar_trial.cpp` (compile with C++17 and run with 20000 as argument) independently constructs the graph, samples uniform link subsets (binomial size for the independent model), and tests whether every pair of closed radius-two neighborhoods intersects. Library random distributions can differ between platforms. Neither simulation is used in the proof.

## 3. Large-system transition

**Theorem.** Fix an integer $k\ge4$ and a real $t$. Along prime powers tending to infinity, suppose

$$
q^{k-2}r^k=4\log q+t+o(1).
$$

Let $W$ count the unordered router pairs at distance greater than $k$. Then

$$
W\ \Rightarrow\ {\rm Poisson}(e^{-t}/2),\qquad
\Pr(D=k)\longrightarrow \exp(-e^{-t}/2).
$$

The remaining probability lies at $D=k+1$ in the limit. Thus the chance of meeting a given hop budget has a sharp transition under independent failure. The $4\log q$ reflects the number of router pairs, of order $q^4$, rather than the number of routers.

### Counting paths

All constants below may depend on fixed path lengths and fixed numbers of pairs. For any distinct endpoints the number of simple paths of length $\ell\ge2$ is at most $(q+1)^{\ell-2}$. Choose successive vertices until the last two steps, where the common neighbor is unique if it exists. For $\ell=4$ the matching lemma gives $ab-O(q)$ simple four-edge paths uniformly, since direct interiors form a further matching by the common-neighbor property. Thus the number is $q^2+O(q)$.

Inductively for every fixed $\ell\ge4$ the uniform count is $q^{\ell-2}+O(q^{\ell-3})$. After the first step to a neighbor distinct from the target, exclude paths of length $\ell-1$ from this neighbor to the target that revisit the original vertex. Splitting at that vertex gives $O(q^{\ell-4})$ exceptions per neighbor for $\ell\ge5$, by the preceding upper bound and the trivial bound of one for a prescribed single edge. Multiplication by the $q+O(1)$ valid first choices gives the induction.

For a fixed path, the number of paths of length $\ell$ for a prescribed endpoint pair sharing exactly $h\ge1$ edges with it is $O(q^{\max(\ell-h-2,0)})$. Specify the shared edges, order, orientations and positions in finitely many ways. The remaining runs are paths between fixed vertices. The sum of their exponents $\max(\text{length}-2,0)$ is at most $\max(\ell-h-2,0)$.

### The probability of missing all short paths

Here is the elementary form of the usual Harris and Janson argument. Increasing events of independent binary trials are positively correlated. This follows by induction, conditioning on the last bit and observing that both conditional means vary in the same direction. The same holds for decreasing events, with the inequality reversed for opposite directions.

For a list of distinct candidate paths let $E_i$ denote the event of survival and let $M=\sum_i\Pr(E_i)$. Let $\Gamma$ be the sum of $\Pr(E_i\cap E_j)$ over unordered pairs sharing an edge. Then

$$
\prod_i(1-\Pr(E_i))\le \Pr(\text{none})\le\exp(-M+\Gamma).
$$

For the upper bound, condition first on failure of earlier candidates edge-disjoint from path $i$. This does not affect its survival. Intersections of $E_i$ with survival of earlier overlapping paths have conditional probability at most their original probability by opposite monotonicity. Subtract this sum by a union bound and then condition on failure of the overlapping paths as well, dividing by a probability at most one. This lower-bounds each successive conditional chance of survival. Multiplying the complementary bounds proves the display.

Take any fixed $j$ distinct endpoint pairs, allowing shared endpoints. For all their length-$k$ paths, $M=j(4\log q+t)+o(1)$. Distinct simple paths can share at most $k-1$ edges, counting a path and its reversal only once. The overlap count gives

$$
\Gamma=O\left(q^{k-2}\sum_{h=1}^{k-1}
q^{\max(k-h-2,0)} r^{2k-h}\right)=o(1).
$$

Indeed the terms through $k-2$ are bounded by a constant times $(\log q)^2/(qr)$ in total. The last is $O(r\log q)$. Both vanish since $qr$ grows like $q^{2/k}(\log q)^{1/k}$. For the lower bound include all shorter paths, whose expected number is $O(r+(\log q)/(qr))=o(1)$. The sum of squared event probabilities is $o(1)$ too. The product lower bound and exponential upper bound therefore agree to relative error $o(1)$, giving

$$
\Pr(\text{all } j\text{ pairs missed})=(1+o(1))q^{-4j} e^{-jt}
$$

uniformly. With $\binom n2\sim q^4/2$ pairs this gives all factorial moments of the stated Poisson law. The factorial moment criterion proves convergence. A given pair has a shorter-than-$k$ path with probability $o(1)$, so diameter smaller than $k$ is negligible.

Finally use length $k+1$ paths for a single pair. Now $M$ has order $qr\log q$ and the same overlap count gives $\Gamma=O(M^2/(qr)+Mr)$. Independently mark each candidate path with probability $w=\min(1,M/(2\Gamma))$, taking $w=1$ if $\Gamma=0$. Apply the upper bound to marked surviving paths, using $wM,w^2\Gamma$. Failure of every path implies failure of every marked path. The resulting probability is at most $\exp(-\Omega(qr))$, sufficient for a union bound over all pairs. This completes the proof.

## 4. Attempts to break the prediction

The code tests all 512 surviving subgraphs at $q=2$ against the pairwise bound at retention one half, including equality for adjacent pairs. It checks the discarded matchings and internal edge disjointness on 12,512 endpoint pairs from six graphs. The $q=31$ pair census is exhaustive. These finite tests do not establish the limiting theorem.

The finite-size distinction is substantial. At retention 0.35 and $q=31$, substituting $t=q^2r^4-4\log q$ directly into the limiting formula suggests a success probability near 0.777. Direct radius expansion found **zero** successes in 150 seeded trials. At retention 0.45 it found 147 successes in 150 trials. These are illustrations of finite-size effects, not estimates used in the certificate.

Independence matters. Choose one router uniformly and remove every incident link. Keep each other link independently with probability $0.45/(1-2/n)$. Every link still has marginal retention 0.45, yet the network is always disconnected. Common causes such as rack-level losses therefore need their own analysis.

## 5. Context

The limiting threshold and Poisson argument follow [Bollobás’s 1981 diameter theorem for random graphs](https://doi.org/10.1090/S0002-9947-1981-0621971-7) and standard correlation inequalities. Here the available edges are constrained in advance by a sparse deterministic geometry. Our proposed contributions are the matching correction and finite bound for this host, together with the uniform overlap analysis for each fixed hop budget. The host and path-count comparisons use [Lakhotia et al., Tables V–VI and Figure 14](https://arxiv.org/abs/2208.01695). The asymptotic form itself is classical.
