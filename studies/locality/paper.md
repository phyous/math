## Abstract

A win with a deadline may require a very large part of a board. Consider any game in which Maker and Breaker take turns claiming one site, and Maker wants all the sites in some goal. If Maker moving first can win within $d$ claims, how many sites must be kept? The exact universal bound is $N_d$, given by
$$
 N_1=1,\qquad N_{d+1}=1+\left\lfloor\frac{(N_d+2)^2}{4}\right\rfloor .
$$
Thus the answer grows doubly exponentially. The same bound applies to the number of still free sites in a simple stone-placing game of finite positive value $d$ with the winner next. The exact bound with the opponent next is $N_{d+1}-1$. The examples attaining these bounds can have every goal of size $d$. Even for goals of **exactly four sites**, some wins by $d$ require doubly exponentially many sites to retain any winning strategy, regardless of its duration.

Spatial range behaves differently. Take goals of diameter at most one, on a board initially empty. If each goal has at least $k\ge3$ sites, the exact worst-case supporting diameter is $2^{d-k+2}-2$, with half that radius about a suitable first move. These bounds hold simultaneously with the size bound. In particular for making a three-edge path in a graph, the optimal universal radius in the edge-ball convention of Duchêne and coauthors is $2^{d-1}-1$. Their general bound for connected graph targets was $3^d$. We also determine the exact time to force a three-edge path on every finite simple graph. In a triangle-free winning component with shortest odd walk of length $\delta$ between vertices of degree at least three, the time is $\lceil\log_2(\delta+5)\rceil$. The two ends can coincide.

## 1. What a supporting board must do

The sites form a possibly infinite set. A goal is a finite nonempty subset. Maker wins upon owning any goal and Breaker tries to stop this. Each claim takes one previously free site. The two players alternate. Either may also pass, consuming a turn. We count only Maker's turns in the deadline $d$.

A supporting board is a subset of the sites on which Maker can still force victory by the deadline using only goals contained there. In particular outside hits can be ignored. Allowing passes gives the same positive-deadline conclusions as usual play. A side can replace a planned pass by an extra mark, pretending the mark is still free until the strategy calls for taking it. In that event it takes another extra mark. The extra marks restrict the opponent's options, so the opponent's actual moves are always legal in the simulation. To cover an extra pass by the opponent one may symmetrically simulate a fresh hostile mark. A full board is terminal. When the simulated board is full, its winner is already determined.

The qualitative statement that finite support exists is older. [Leonessi, Theorem 2.40 and Lemma 2.41](https://arxiv.org/abs/2111.01630) and [Hamkins and Leonessi, Theorems 18–19](https://arxiv.org/abs/2201.06475) prove locality in stone-placing settings including infinite Hex. [Duchêne and coauthors, Theorem 5.1](https://arxiv.org/abs/2302.10972) give a quantitative radius bound for forming a connected graph by claiming edges. Their proof separates subgames in balls of decreasing radii. Here the local object is a family of goals with winning continuations. A choice of such a family will give both bounds. For spatial range it is important to keep track of which early marks can be omitted by the goal ultimately completed.

**Theorem 1.** The least universal number of sites sufficient in a supporting board is $N_d$ with Maker next and $N_{d+1}-1$ with Breaker next. Both are sharp for finite games where all goals have size $d$. With marks already assigned, count only the still free sites that have to be kept. The same bounds hold.

The first six values of $N_d$ are $1,3,7,21,133,4557$. They satisfy $\log N_d=\Theta(2^d)$, as follows by iterating $N_{d+1}\ge N_d^2/4$ from $N_3>4$ and $N_{d+1}\le N_d^2$ from $d=2$.

**Theorem 2.** With Maker first on the empty board, suppose a win in at most $d\ge2$ claims is possible. If all goals have diameter at most $D$ in some metric, one can meet the size bound and simultaneously require the following diameter and radius bounds.

| Assumption on goals | Diameter | Radius about the chosen opening |
|:--|--:|--:|
| Any sizes | $2^{d-1}D$ | $2^{d-2}D$ |
| At least $k$ sites, $3\le k\le d$ | $(2^{d-k+2}-2)D$ | $(2^{d-k+1}-1)D$ |

All four bounds are sharp individually. In the second row the examples can be $k$-uniform. At the least winning deadline any winning opening for that deadline can serve as center, with a suitable continuation. With slack one may have to change the opening. A redundant first mark might be arbitrarily far away. There is no general diameter bound with Breaker next, since the board can consist of two distant singleton goals.

## 2. Constructing a small witness

Use induction from arbitrary positions. A witness is a finite family of original goals, none blocked, such that Maker can win on their union using only them and staying within the remaining deadline. The support of a witness is their union. We bound the number of currently free sites in it. For diameter use the entire support, including the old sites in these goals. In an already won position keep one completed goal. With Maker to play and one remaining claim a single goal works too.

Suppose Maker wins within $d$ claims from a position where Breaker is next, and assume the $d$-claim bound with Maker next. For each legal hit $b$ choose a witness after $b$. The free part of that witness has size at most $N_d$ and omits $b$. A hit anywhere else avoiding that set works just as well for Maker. The free sets have empty intersection. A finite subfamily already has empty intersection. Start with one set and, for each of its points, take a set omitting that point.

Take an inclusion-minimal such subfamily of size $s$. If it consists of an empty set the position was already won. Otherwise for each $i$ there is a site $x_i$ in every selected set except number $i$. These $s$ sites are distinct. Each set has room for at most $N_d-(s-1)$ other sites. The union therefore uses at most
$$
 s+s(N_d-s+1)=s(N_d+2-s)\le N_{d+1}-1
$$
free sites. This is the classical one-step Erdős–Gallai bound $\eta(N_d,2)$ for minimal families that cannot be hit by one point, seen here directly for sets of bounded size. See [Kim and Lew, p. 2 and reference 4](https://arxiv.org/abs/2109.03030). The union of witnesses wins against every hit and against a pass. Sharpness will require arranging such overlaps repeatedly in games, without inadvertently creating a win on fewer sites.

Now let Maker move first with $d+1$ claims. Take a winning first choice $m$. If it wins directly, keep one goal. Otherwise use the preceding construction at the resulting Breaker position. If a selected witness uses no goal containing $m$, use **that whole strategy one turn earlier**, omitting $m$ and the imagined hit. This is possible because its goals and moves do not need either site. Maker can treat any later hostile occupation of an omitted site as a pass. The strategy wins within $d$ claims, so in this case use the smaller witness alone. A first pass can also be omitted.

In the other case every selected witness contains $m$. Their union costs at most $1+(N_{d+1}-1)$ currently free sites. The inductive diameter bound for $d$ claims gives radius at most $2^{d-1}D$ about $m$ and hence diameter at most $2^dD$. Here the diameter bound with one claim is $D$ because old sites are included. This proves the upper bound in Theorem 1 and the first upper bounds of Theorem 2. At the least possible deadline the early-strategy shortcut cannot occur at the top, so the initial choice is preserved.

The recursive description is a finite tree. Its nodes record actual Maker choices. At an internal node its children are the selected witnesses for the next Maker turn. Each child support contains that node's choice, even when different children use it in different goals. At a terminal node there is a single completed goal. On an initially empty board each terminal goal uses only the choices on its path, of which there are at most $d$. Restricting to the graph where two sites are adjacent when they belong to one of the witness goals, the support is connected by the common-point property and the same diameter argument holds with $D=1$.

## 3. Sharpness of size

Construct a $d$-uniform game $H_d$ on $N_d$ sites where Maker wins in $d$ claims but loses at this deadline after removal of any site and all its incident goals. There is a root contained in every goal.

For $d=1,2,3$ use the root-to-leaf paths in a full binary tree with $d$ levels including the root. Maker takes the root and always follows an untouched subtree. With one site deleted, if the root survives Maker must still start there or Breaker takes it. Breaker can then take the root of the undamaged half. The damaged half loses by induction. In $H_3$ designate three of the four leaves. For each such leaf every goal containing it contains the same pair of distinct **undesignated** sites, its two ancestors.

Inductively, let $n=N_d$, $d\ge3$, and $s=(n+1)/2$. The recurrence keeps $n$ odd and gives $N_{d+1}=1+s+s^2$. Suppose $H_d$ has $(n-1)/2=s-1$ designated sites with the common-pair property above, none the root. Take $s$ copies, and introduce labels $x_1,\ldots,x_s$. In copy $i$ identify the designated sites bijectively with the labels other than $x_i$. All undesignated sites stay private to their copies. Adjoin a new root to every goal. Each copy contributes $n-(s-1)=s$ private sites, giving the required total.

Maker takes the new root. Every hit misses some entire copy, so that copy wins in time. For the deletion argument remove any site other than the new root and choose a copy $i$ containing the deleted site. After Maker takes the new root, Breaker takes $x_i$, which is legal since it was absent from copy $i$. Now every copy has suffered a deletion.

If Maker next chooses a private site, only its own copy can win in the remaining time. Every winning goal has $d+1$ sites, so it must use every claim. The local deletion defense in that copy suffices. If Maker chooses a label, in every copy using that label the surviving goals through it all contain a fixed pair of private sites. The pairs in different copies are disjoint. Whenever Maker takes one member of a pair, Breaker takes the other if free. This stops completion in every copy, regardless of subsequent switching. A pass cannot win at this deadline. This proves criticality.

To continue the induction, among the private sites omit the old root of each copy. Every remaining private site certifies the common-pair property via its old root and the new root. There are $s(s-1)\ge s(s+1)/2=(N_{d+1}-1)/2$ such sites, enough to choose the next designated set. Finally, removing the root from every goal of $H_{d+1}$ and from its board gives a sharp Breaker-first example with $d$ Maker claims, since this is exactly the position following the forced first claim.

## 4. Counting the moves unavailable to a distant goal

Suppose all goals have at least $k\ge3$ sites. Use the same tree with an initially empty board. Each terminal goal contains all but at most $h=d-k$ of the choices on its path. Work in the connected graph of its witness goals from §2. Any intrinsic distance bound here gives the same bound multiplied by $D$ in the given metric.

Fix a site $x$ in the support and label each site by its graph distance from $x$. Labels in a goal differ by at most one. Take a second site at label $L$. We describe a binary search on the $L$ cuts between successive labels. Call the cut separating $j$ from $j+1$ cut $j$.

At each node keep two sites in its support with labels on opposite sides of every cut still sought there. Initially these are the chosen two sites. If the node is terminal, at most one cut remains. Otherwise let the node's chosen site have label $t$. Send cuts $j<t$ to a child whose support contains the lower of the two sites. In this child keep that site and the chosen site, which belongs to every child support. Send the remaining cuts to a child containing the upper site and use the symmetric rule. The two children may even be copies of the same subtree, used with different pairs of endpoints. Empty parts are ignored.

Charge a cut one unit whenever it is compared to $t\notin\{j,j+1\}$. At the end its terminal goal has sites of both labels $j,j+1$. No charged choice belongs to that goal. Consequently each cut is charged at most $h$ times.

**Search lemma.** A consecutive interval of cuts with budget $h\ge0$ each has length at most
$$
 F(h)=2^{h+2}-2 .
$$
Indeed set $F(-1)=0$. Ignore comparisons that do not split the interval until the first split. If the process stops first there is at most one cut. At a split, only the two cuts immediately adjacent to the pivot escape a charge. On each side discard that one cut. The rest are still consecutive, the subtree search restricts to them, and each now has budget at most $h-1$. Thus the upper bounds satisfy $F(h)=2+2F(h-1)$.

This proves the diameter bound. For radius choose $x$ to be the opening. If the root is internal, every cut except cut zero pays at the root itself, giving radius at most $1+F(h-1)=2^{h+1}-1$. A terminal root already has radius at most one.

**Distance to a whole goal.** In fact each terminal goal in this same witness contains a site at distance at most $(2^{h+1}-2)D$ from the opening. This improves the radius by one unit of goal diameter. To see it, use intrinsic labels and fix a terminal occurrence all of whose sites have label at least $a$. Search for **$a+1$ cuts**, numbered $0,\ldots,a$. In place of the upper endpoint at the start use this whole occurrence as an upper marker. Whenever the upper marker is sent to a child, take the child leading to that occurrence. At a split the lower part has two ordinary endpoints and the upper part keeps its marker. At any node still carrying the marker the lower endpoint has label at most the least remaining cut. Hence at the terminal node carrying the marker only cut $a$ could remain, since the lower endpoint is in the designated goal. A comparison charging that cut has label below $a$ or above $a+1$. To ensure that both are excluded, take $a$ equal to the minimum label of the designated goal. Its labels then lie in $\{a,a+1\}$. All other cuts have the old guarantee. The opening comparison charges every cut except zero if the root is internal. Thus $a+1\le1+F(h-1)$ as required. If the root is terminal its goal contains the opening. In §5 the distant end goals attain this bound.

## 5. A long board that cannot be shortened

First consider arbitrary goal sizes. Set $L=2^{d-1}$. A path has internal sites $v_i$ for $1\le i<L$. The ends $v_0,v_L$ are virtual and are omitted from the goals. Segment $i$ has a private site $e_i$ and goal $\{v_{i-1},e_i,v_i\}$ with virtual ends removed. This is the nunchaku of [Galliot, Gravier and Sivignon, Lemmas 5.2 and 5.6](https://arxiv.org/abs/2209.12819) with the two marked ends omitted. Their logarithmic length and bisection strategy on this family are prior results. Maker bisects the interval between owned ends, starting with the two virtual ends. A hit affects at most one half. Proceed on the untouched half, taking $e_i$ at length one. This takes at most $d$ claims.

If any segment $j$ is missing, Breaker pairs $e_i$ with $v_i$ for $i<j$ and with $v_{i-1}$ for $i>j$. These disjoint pairs cover every surviving goal. In particular every supporting board contains $e_1$ and $e_L$. Give site $v_i$ label $i$, site $e_1$ label zero and $e_i$ label $i$ for $i\ge2$. On distinct sites use distance equal to the maximum of one and the absolute label difference. This is a metric. Each goal has diameter one and the two indispensable sites are at distance $L$, forcing diameter at least $L$ and radius at least $L/2$.

Now require every goal to have **exactly** $k\ge3$ sites. Write $h=d-k$ and use
$$
 L=2^{h+2}-2.
$$
Keep the internal sites. Replace each private site by a private full binary tree, whose root is still denoted $e_i$. Use $k-2$ levels for an interior segment and $k-1$ for either end segment. For each segment take all goals consisting of its one or two actual endpoints together with a root-to-leaf path in its tree. Label all private sites of a segment as its root was labeled. The goals have diameter one. The pairing above works unchanged if any segment is absent, proving the required lower bound on the size of the span.

For a winning strategy add two dummy segments, one at each end, temporarily giving $2^{h+2}$ segments. Take the complete binary subdivision at midpoints. Trim away the first and last dummy leaves and suppress their parents, keeping the real boundary leaves in their place. Now the internal nodes are exactly the real separation points $v_i$. Each end segment has depth $h+1$ and every other segment has depth $h+2$. Maker plays the separating site at each internal node, descending to a half untouched by Breaker. All still needed sites in different halves are disjoint after the separating claim. At a leaf every real endpoint of this segment has been claimed, and its private tree is untouched. Following an untouched branch there takes $k-1$ more claims at an end segment and $k-2$ otherwise. Both totals are $d$. This proves the second sharpness assertion, including $d=k$, when there are only the two end segments.

## 6. Exact edge-ball radius for a three-edge path

In the $H$-game on a graph $G$ the sites are edges and Maker wants a copy of $H$. For an edge $f=uv$, let $B_G(f,R)$ consist of edges $ab$ with all four distances from $\{u,v\}$ to $\{a,b\}$ at most $R$ in $G$. These are the balls in [Duchêne, Gledel, Mc Inerney, Nisse, Oijid, Parreau and Stojaković, Theorem 5.1, pp. 25–26](https://arxiv.org/abs/2302.10972v3). They prove that for connected $H$ a $d$-claim win localizes in some such ball of radius $3^d$. Their Figure 14 also gives the family of long trees we use below, as an example of unbounded duration. We determine the sharp radius at a specified deadline.

**Theorem 3.** For $d\ge3$ and connected $H$ with at least one edge, a $d$-claim win is possible if and only if one is possible in some $B_G(f,2^{d-1}-1)$. This radius is best possible already for $H=P_4$, the path on four vertices, and $G$ a tree.

Let $k$ be the number of edges of $H$. For $3\le k\le d$, each goal has diameter at most $k-1$ in the line graph, whose vertices are edges with adjacency at a common endpoint. An edge at line-graph distance $a$ from $f$ lies in $B_G(f,a+1)$. The radius from Theorem 2 therefore gives the stronger bound
$$
 1+(k-1)(2^{d-k+1}-1)\ \le\ 2^{d-1}-1 .
$$
The left side decreases with $k$. For $k=1$ radius one suffices. For $k=2$ a win requires an edge with at least two neighbors in the line graph, since otherwise Breaker can pair disjoint winning pairs. Such an edge gives a two-claim win in radius two. For $k>d$ winning in time is impossible. The converse follows by ignoring outside claims.

Take $L=2^{d-1}-2$. Construct a tree with a central path of $2L-1$ edges in the order
$$
 e_1,v_1,e_2,v_2,\ldots,v_{L-1},e_L.
$$
Attach two extra pendant edges at each end. The interior triples $v_{i-1},e_i,v_i$ are copies of $P_4$. At the left end each of the two extra edges forms a copy with $e_1,v_1$, and the right end works the same way. These goals contain exactly the winning system in §5 for $k=3$, so $d$ claims suffice.

One must check that **other** paths in the tree do not allow a smaller board. Removing any edge of the central path leaves two components, each a chain with at most one fork at its outer end. In each component pair successive chain edges, starting at the fork, leaving a last edge unpaired if necessary. Every three-edge path on the chain contains such a pair. Any three-edge path using an extra pendant also contains the first two chain edges at its fork. Two pendants from the same fork cannot both belong to a simple three-edge path. If instead a pendant is removed, the remaining tree is a single chain with a fork at the opposite end. Pair from that fork in just the same way. Thus even without a deadline every winning subboard contains all edges.

The opposite pendant leaves are at distance $2L+1$. A ball containing the entire winning board must contain both leaves within $R$ of the same endpoint of its center, so $2R\ge2L+1$ and $R\ge L+1=2^{d-1}-1$. This also exhibits trees with exact winning time $d$, by the upper bound for smaller deadlines or by the size of the goal when $d=3$.

## 7. The time to make a three-edge path on any graph

The locality estimate also determines the exact winning time on an arbitrary finite simple graph. Call a vertex of degree at least three a branch vertex. Put
$$
 \delta(G)=\min\{\,\text{length of an odd walk between branch vertices of }G\,\},
$$
where the two ends may coincide, and use infinity for an empty minimum. For example this number can be read as the least distance between the two copies of the branch set in the bipartite double cover described below.

**Theorem 4.** For each connected component, the least number of Maker turns to force $P_4$ is given by the following rules. The time for $G$ is the least of the component times.

* If the component contains a triangle, the time is three, except that Breaker wins on subgraphs of $K_4$ or of the bull. The bull is a triangle with pendant edges at two different vertices.
* For a triangle-free component, Breaker wins when $\delta=\infty$ or the component is a five-cycle with just one pendant edge. In every other case the exact time is
$$
                   \left\lceil\log_2(\delta+5)\right\rceil .
$$

The eventual-winner classification is [Duchêne and coauthors, Theorem 4.1](https://arxiv.org/abs/2302.10972v3). We use their short configurations and forcing moves, giving details for clarity. The quantitative issue is the transition from one deadline to the next. For instance, a shortest odd walk of length eleven in the triangle-free winning case permits four claims, while length thirteen requires five. The criterion includes arbitrarily complicated graphs attached to these walks.

Different components can be defended independently, responding each time in the component just played in or passing. It thus suffices to prove the result for connected $G$.

### The obstruction in a bipartite graph

Suppose $G$ is bipartite and there is a win by $d\ge3$. Put $s=2^{d-1}-2$. Use the connected witness of §2. Its support, viewed now as a subgraph $J$ with these edges and their endpoints, admits a center edge $uv$ about which every edge has line-graph distance at most $s$ **within $J$**. Indeed the distance proof uses chains of goals in the witness itself, and each $P_4$ has line-graph diameter two.

If all branch vertices of $J$ lay on one side of the bipartition, Breaker could pair the incident edges at every degree-two vertex of the other side. These pairs are disjoint. Every $P_4$ has an internal vertex on that side, so this would stop every goal. There are therefore opposite-colored branch vertices. Each vertex has distance at most $s$ from $\{u,v\}$. Any branch vertex at distance at most $s-1$ is within $2s$ of an opposite-colored branch vertex, via the center if necessary. The distance is odd, so at most $2s-1$.

Such a nearer branch vertex must exist. Otherwise take a branch vertex $w$ at distance $s$, say from $u$. Its distance from $v$ is $s+1$ by parity. Every incident edge of $w$ has another endpoint within $s-1$ of the center edge, by the line-graph bound. All these neighbors are at distance $s-1$ from $u$. Take shortest paths from $u$ to two different such neighbors and append their edges to $w$. At their first divergence is a branch vertex closer than $s$, using $uv$ as the third edge if the divergence is at $u$. This contradiction proves
$$
                    \delta(G)\le 2s-1=2^d-5 .
$$

### Lifting continuations to handle odd cycles

The bipartite double cover has vertices $(a,i)$ for $i\in\{0,1\}$. Each edge $ab$ gives edges from $(a,i)$ to $(b,1-i)$. Degrees are preserved. Opposite-colored branch vertices joined by a path in the cover project to an odd walk between branch vertices in $G$.

Suppose that $G$ is triangle-free and $\delta(G)>2s-1$ despite a win by $d$. The graph has a branch vertex. Without one it is a path, a cycle or an isolated vertex. Consecutive disjoint pairs cover the triples on a path. On a cycle, answer the first edge with the preceding edge and pair consecutive remaining edges starting with the following edge. This prevents any run of three. Every odd cycle of the connected graph with a branch vertex contains one, since either the cycle has a chord or some edge leaves it. Thus the odd girth is at least $2s+1$.

We need only lift the immediate child witnesses after the opening edge $f$ in §2. Each child's entire support, including $f$, is bipartite. For $d=3$ all goals in such a witness use $f$ and the second choice. Two possible distinct finishing edges suffice against the last hit. This uses at most four edges, too few for an odd cycle in a triangle-free graph. For $d\ge4$ the general radius estimate of §2 for $d-1$ remaining choices, including old sites, gives a line-graph radius at most $2^{d-2}=s/2+1$ in each child. Thus from one endpoint of its center edge every vertex of that support has distance at most $s/2+2$. A nonbipartite graph with that property has an odd cycle of length at most $s+5$. Indeed two adjacent vertices on the same distance level give an odd closed walk by following shortest paths to the center. Since $s\ge6$, this length is below $2s+1$.

Choose one lift of $f$. Each child then lifts isomorphically, by coloring its vertices consistently with this choice. Different children need not agree elsewhere. Against a hit in the cover, project the hit to $G$ and select a child avoiding it. If it projects to $f$, treat it as a pass, since the chosen lift of $f$ is occupied and the other lift is absent from each child. Play within the chosen lift thereafter. This gives a win in the bipartite cover by $d$, yielding a projected odd walk of length at most $2s-1$, a contradiction.

### A second proof by separating the outside vertices

Here is a direct way to get the same obstruction without lifting, suggested in independent review. For the whole witness $J$ use the center edge $uv$ and radius $s$ as before. The last paragraph of §4 says that every selected goal contains some edge at line-graph distance at most $s-2$ from $uv$. A vertex at distance $s$ from $\{u,v\}$ meets only edges of level $s$ in the line graph. Split each such vertex into a distinct leaf for every incident edge. Every selected goal survives. A path using two edges through the split vertex would have those two edges at level $s$ and the third at level at least $s-1$. Thus the new graph is still winning.

All its nonleaves are within $s-1$ of $\{u,v\}$ because their shortest routes to the center survive. The graph stays connected, since each level-$s$ edge has an endpoint within $s-1$ of the center. Form a breadth-first forest rooted at $u,v$ and join the trees by $uv$. Two branch vertices of opposite tree colors would give an odd path of length at most $2s-1$. An edge violating the tree coloring would give an odd cycle of length at most $2s-1$ since the tree route between its ends is even and at most $2s-1$. Such a cycle contains a branch vertex, as the graph is winning. Each outcome projects to the desired odd walk in $G$. If neither occurs, the graph is bipartite with all branches on one side and loses by pairing. This proves the obstruction directly.

### Meeting the deadline

Take a shortest odd walk of length $\delta$ between branch vertices. No internal vertex can be a branch vertex, since splitting there would give a shorter odd walk of the required kind. There is no immediate reversal either. Thus the walk follows a chain of degree-two vertices between distinct branches or goes around an odd cycle with just one branch. Indeed upon leaving its starting branch, a non-reversing walk through degree-two vertices must follow that chain until it reaches a branch again.

Suppose $\delta\le 2^d-5$. For distinct ends and $\delta=1$, take the joining edge and use a pair of other edges at each end. Maker can secure one from each pair in two more claims, and the absence of triangles guarantees a path. For $\delta\ge3$ put $L=(\delta+1)/2\le 2^{d-1}-2$. As in §6, use two extra edges at each end. The same construction applies with fewer segments. Take the trimmed subdivision in §5 at $k=3$, retain the end leaves and any $L-2$ interior leaves, and suppress nodes with only one child. Depths cannot increase. Assign the actual segments to the leaves in order. Every interior goal and each of the four end options is a path. Even if extra edges at opposite ends meet at a vertex, the strategy uses them as distinct sites.

For an odd cycle with a unique branch and $\delta\ge7$, write the edges in cycle order starting at that branch,
$$
                 e_1,v_1,e_2,\ldots,v_{L-1},e_L .
$$
There is an external edge $a$ at the branch. For the first segment take the two extra choices $a,e_L$, and for the last take $a,e_1$. These end options overlap, so a hit need not leave an entire half untouched. To handle this choose the first split with at least two segments on each side, using the same depth bounds. This is possible since $4\le L\le 2^{d-1}-2$, and the full trimmed tree has $2^{d-2}-1$ leaves in each half. Keep at least two per half when pruning.

The first move $v_j$ has $2\le j\le L-2$. If Breaker misses both cycle edges immediately adjacent to it, Maker can choose an adjacent edge for which both extensions to three consecutive cycle edges remain free. Indeed the two potential outer extensions are distinct. This wins on the next turn. If Breaker hits an adjacent edge, it is neither $e_1$ nor $e_L$. The opposite half is untouched including its two end options. It has only one original end, so the remaining strategy in that half has no overlap problem.

For a five-cycle write its edges in order as $f_1,\ldots,f_5$, beginning at the branch. With a single pendant edge the board has only six edges, so a win would need at most three claims. The lower bound just proved rules this out. With two external edges at that branch, take $f_2$. A first reply outside $f_1,f_3$ allows the quick cycle win. If Breaker hits $f_1$, take $f_4$, forcing $f_3$, then take $f_5$ and use either external edge. If Breaker hits $f_3$, take $f_1$ and use an external edge. Finally suppose the only external edge at the branch is $a$, continuing to an edge $b$ away from the cycle. Take $a$. Unless Breaker takes $b$, Maker can choose $f_1$ or $f_5$ leaving its next cycle edge and $b$ free as two extensions. After a reply at $b$, take $f_2$, forcing $f_1$, then $f_4$, threatening $f_3$ and $f_5$. This takes four claims as required.

If $\delta$ is infinite, there is no finite winning deadline by the lower bound, so Breaker wins on the finite board.

### Triangle cases

For a triangle $abc$ with a path $axy$ to two new vertices, take $ax$ and play for one edge of each pair $(ab,ac)$ and $(xy,bc)$. With two extra neighbors $x,y$ at $a$, take $bc$ and use $(ab,ac)$ and $(ax,ay)$. These are three-claim wins. Suppose neither situation occurs for any triangle, and the connected graph has at least five vertices. Every other vertex attaches directly to the triangle, there are no edges between outside vertices, and each triangle vertex has at most one outside neighbor. If an outside vertex has two attachments, the resulting second triangle has a two-edge path to the omitted triangle vertex and a second outside vertex, already handled. Thus one has a bull or three separate pendants $ax,by,cz$. In the latter case take $ab$. Against a hit at $ax$ choose $ac$, leaving $by,cz$ as extensions. Against $by$ use the symmetric choice. Against $ac$ or $cz$ take $ax$ with options $by,bc$, and against $bc$ take $by$ with options $ax,ac$.

On $K_4$ take the edge opposite Maker's first edge, leaving at most one extension after the second. In the bull take $ax$ against $ab$, leaving only the goal $ab,by,ac$ that uses Maker's first edge. Against $ax$ take $ab$, leaving all goals dependent on $ac,bc$. Against $ac$ take $bc$, leaving all goals through $ab,by$. In each case there is at most one possible winning extension to block on the next turn. The symmetric cases cover all openings. This completes the proof.

## 8. Stones already in place and several hostile claims

In a simple stone-placing game as defined by [Hamkins and Leonessi, §5.2](https://arxiv.org/abs/2201.06475), each side has sufficient winning configurations and every configuration of one side intersects every configuration of the other. Take any initial position, possibly with infinitely many assigned sites, and a winner with finite positive game value $d$, counting the winner's remaining moves. Use as goals the still unoccupied parts of the winner's unblocked sufficient configurations having at most $d$ sites still to claim. Larger remainders cannot matter by the deadline. An earlier opposing victory would prevent finishing every such goal, by the intersection condition. Thus Theorem 1 applies to this residual game. A supporting board bounds the free sites on which the winner has to play or take account of hostile claims, with the original preassigned sites left fixed. This applies to the finite-value positions of infinite Hex. Sharpness for the full class of simple stone-placing games follows by choosing the opposing sufficient configurations to be all sets meeting every goal in the finite examples of §3. We do not claim sharpness for Hex itself.

There is also an extension of the growth law to several opposing claims per turn. Let $b\ge1$ be fixed. Let $M_{d,b}$ be the least universal supporting size when Maker starts with one claim and Breaker may take up to $b$ sites at a time. Then
$$
 \log M_{d,b}=\Theta_b((b+1)^d).
$$
For this assertion we give order bounds rather than an exact recursion.

For the upper bound, replace empty intersection in §2 by absence of a hitting set of size at most $b$. At a Breaker node the witness family has this property since every such hit can be avoided. A finite subfamily suffices. Start with one nonempty set. For each choice of one site in it add a set avoiding that choice, then for each possible second hit in the new set add one avoiding both, and continue through $b$ hits. This finite construction defeats all proposed hitting sets. A witness with empty free set already suffices by itself.

In a minimal subfamily the $i$th free set $A_i$ has a disjoint set $B_i$ of at most $b$ sites meeting all other selected free sets. With $n=M_{d,b}$, $|A_i|\le n$. In a random order on the union of these finite sets, the events that all of $A_i$ precedes all of $B_i$ are pairwise disjoint by cross-intersection. Each has probability at least $1/\binom{n+b}{b}$. This is the Bollobás set-pairs argument. The resulting recursion
$$
 M_{d+1,b}\le1+n\binom{n+b}{b},\qquad M_{1,b}=1
$$
gives the required upper bound by taking logarithms. We can use $M_{d,b}$ for a position with previously placed marks because deleting the old marks from unblocked goals leaves a game on free sites.

For the lower bound start with the full $(b+1)$-ary tree of height three levels and the root-to-leaf goals. All $n=b^2+3b+3$ sites are necessary by the subtree argument of §3. At each stage require $\ell-b$ designated sites with the same common-pair property, where
$$
 \ell=\left\lfloor\frac{bn}{b+1}\right\rfloor.
$$
The initial leaves suffice. Take $\ell$ labels and one copy for each $b$-element subset $I$ of them. Identify the designated sites of copy $I$ bijectively with the labels outside $I$. Add the new root as before. If Breaker takes $j$ distinct labels after the root, at least $\binom{\ell-j}{b-j}>b-j$ copies avoid those labels because $\ell\ge b+1$. Thus some copy is untouched. Upon deletion of a site in copy $I$, Breaker can take exactly the labels in $I$, damaging every other copy. The private-site or label defense in §3 again works. Uniformity still forces every claim to be used at the deadline.

Writing $s=\binom{\ell}{b}$ and $p=n-\ell+b$, the new number of sites is
$$
 n'=1+\ell+sp=\Theta_b(n^{b+1}).
$$
For the next designation there are $s(p-1)$ private sites other than old roots. Since $p\ge2b+2$ and $s\ge\ell$, we have $s(p-1)\ge bn'/(b+1)-b$. This continues the induction. The sequence tends to infinity, so iterating the logarithmic lower estimate starting from a sufficiently late stage proves the claim.

## 9. Fixed goal size. Four sites suffice for doubly exponential support

**Theorem 5.** Write $N_{d,4}$ for the smallest universal size of a supporting board when every goal has exactly four sites and Maker can win within $d$ claims. For large $d$,
$$
 c\,2^d\,\frac{\log d}{d}\ \le\ \log N_{d,4}\ \le\ C\,2^d.
$$
In particular $\log_2\log_2 N_{d,4}=d-O(\log d)$. The four-site lower bound will even hold for the size of a board allowing a win without a deadline, on instances admitting a $d$-claim win.

The upper bound follows from the general size estimate. For the lower bound we use two sets of distinguished sites, $T$ and $X$, disjoint. The following three conditions will be maintained. Maker moves next in each condition.

* With just $T$ already owned by Maker and everything else free, Maker wins within $D$ further claims.
* Deleting any one $x\in X$ leaves a Breaker win even with every other site of $T\cup X$ already owned by Maker.
* Deleting any one $t\in T$ leaves a Breaker win even with every other site of $T\cup X$ and **one arbitrary further site** already owned by Maker.

Deleting a site removes its incident goals. The second and third conditions impose no deadline on the defense. A defense can be used when fewer sites are preassigned to Maker or when more sites are deleted. In particular, when such defenses are run in several games sharing only preassigned or deleted sites, they do not interfere. A play on an extra preassigned site in the simulation of a defense can be ignored.

### A starting board with many distinguished sites

Fix $h\ge4$. Use two cycles, each of length $2h$, meeting in just one vertex $o$. Their vertices are sites. Number the edges from one to $2h$ in each cycle and give every edge $e=uv$ a private site $p_e$. The first $h$ edges in each cycle use sites $T=\{t_1,\ldots,t_h\}$, shared between the two cycles. For such an edge of index $i$, the goal is
$$
                         \{u,v,p_e,t_i\}.
$$
For each remaining edge take distinct new sites $x_e,y_e$ and the two goals
$$
            \{u,v,p_e,x_e\},\qquad \{u,v,p_e,y_e\}.
$$
Use $X=\{x_e\}$, so $|X|=2h$.

If Maker already has $T$, take $o$. The next hit leaves an entire cycle untouched apart from owned sites. Regard it as an interval with both ends owned. Bisect, each time choosing the untouched half after taking the separating vertex. At length one take $p_e$, followed if necessary by a surviving one of $x_e,y_e$. This gives $D=3+\lceil\log_2(2h)\rceil$.

If $x_e$ is deleted, pair $p_e$ with $y_e$ and omit that edge of the graph. The remaining graph has a single cycle. Orient it cyclically and its attached trees away from the cycle. Pair each remaining $p_f$ with the head of the oriented edge $f$. These are disjoint pairs meeting every surviving goal, as required.

If $t_i$ is deleted, remove the corresponding edge in each cycle. The remaining graph is a tree. Given one extra Maker site at a vertex, root the tree there and pair each remaining $p_e$ with the endpoint farther from the root. If the extra site is $p_e$ of a remaining edge, instead pair the two endpoints of $e$ with each other and root the two components after its removal at those endpoints. For any other choice of extra site root the tree arbitrarily. These pairs again meet every surviving goal and use only free sites.

### Squaring the number of indispensable sites

Put $n=|X|$ and $s=\lfloor n/2\rfloor$. Given such a board with $T$ nonempty, take $s$ copies and identify their $T$ sites by name. Select one $m\in T$. The new distinguished first set is $T'=T\setminus\{m\}$. Introduce sites $a_1,\ldots,a_s$. In copy $i$, identify $s-1$ among its $X$ sites bijectively with the $a_j$ for $j\ne i$. The new $X'$ consists of all remaining $X$ sites, kept private to their copies. No other sites are identified. Each goal still contains at most one distinguished site, as it does on the initial board. Thus
$$
                 |X'|=s(n-s+1)\ge n^2/4 .
$$

With $T'$ owned take $m$. One hit still misses an entire copy. In particular a hit at $a_i$ misses copy $i$. The old positive strategy there gives the new deadline $D+1$.

Delete a site of $X'$ in copy $i$. Even granting every other site of $T'\cup X'$ to Maker, Breaker wins. Against a first choice of $m$ take $a_i$. It was not one of the granted sites. Every copy has suffered a deletion in its old $X$, so the second condition supplies disjoint defenses with the remaining shared sites treated as already owned by Maker. Against **any other** first choice take $m$. Now every copy has lost a member of its old $T$, and Maker has made at most one extra choice in it. The third condition suffices, even if the choice was at a site shared between several copies. This proves the new second condition. Both responses are in time. Each goal contains at least three sites outside the old distinguished sets, and at most one of those sites could have been taken.

Finally delete any site of $T'$. Use the old third condition independently in every copy, treating $m$ and all $a_j$ as already owned by Maker. The one further site allowed to Maker gives at most one such site in each copy. This proves the new third condition.

Iterate $h$ times. Now $T$ is empty and each of the remaining $X$ sites is indispensable, even without a deadline. Since $n'/4\ge(n/4)^2$, their number is at least
$$
 4(h/2)^{2^h}.
$$
All goals still have exactly four sites. The deadline is $h+3+\lceil\log_2(2h)\rceil$. Choosing the largest $h$ for which this is at most $d$ gives $h=d-\log_2 d+O(1)$, proving the lower bound. The argument does not determine the leading factor between the two logarithmic estimates.

The same two growth estimates hold for every fixed goal size $k\ge4$ with constants depending on $k$. To add one to the size, take two disjoint copies and add one common new site to every goal. Maker claims it first and can use an untouched copy, costing one additional turn. After deletion of an indispensable site of one copy, Breaker can respond to the new opening by deleting an indispensable site of the other copy and then defend independently in the two copies. Against any other opening Breaker takes the common new site. Thus all previous indispensable sites in both copies remain necessary even for an eventual win.

## 10. Applications and limits

For example a Snaky placement has six sites and diameter four in the maximum coordinate metric. Any ordinary win in $d\ge6$ claims anywhere on the square lattice therefore has a winning board in a square of side at most
$$
 1+4(2^{d-4}-2).
$$
The cutoff is large even for modest deadlines. It says little about the smallest board for that particular shape. Similarly Theorem 1 limits the sites that have to be available across all branches of a strategy. The number seen on one play is much smaller.

The size and diameter examples are different. We leave open whether one game can attain both worst cases. The exact size problem for fixed goal size also remains open beyond the growth estimates of §9. The sharp spatial examples do include a fixed target graph and arbitrarily long deadlines.

## 11. Replication

Run `python3 check.py` with Python 3.10 or later. All tests use the standard library.

1. The size construction is generated through $d=6$. Exact minimax checks wins and failure after each deletion through $d=5$, including the $133$-site example. For $d=6$ the checks are structural. The uniformity assumption is used in this first minimax test only.
2. A search over all effective cut comparisons checks the predicted threshold and the first impossible length for slack zero through four. A comparison which never splits the remaining cuts can only use up their budgets.
3. On the two-fork trees the check enumerates **all** three-edge paths, verifies the distance radius by graph searches and tests the disjoint pairs against every path after each single-edge deletion for $d=3,\ldots,9$. Independent minimax with variable slack checks duration through $d=5$ on this family.
4. The code generates all 996 connected simple graphs up to isomorphism on one through seven vertices. It compares the claimed duration to direct play, with 942 three-claim wins, two four-claim wins and 52 Breaker wins. It tests ten additional odd cycles of lengths seven through 31 with a pendant edge, including the transitions from eleven to thirteen and 27 to 29. These are finite checks of the proofs.

5. For §9 the program checks 3,968 defenses, including every choice of the extra site in the starting boards with one through ten shared sites, using length three for the first example. Two small positive examples are also tested by direct play. The growth inequality is checked through thirteen stages.

The accompanying Lean file proves the cut budget and search bounds for arbitrary binary comparison trees and constructs matching comparison trees, along with the arithmetic of the overlap and designation bounds and iterated growth in §9. Passing from a game to that search, the sharp game constructions, and the graph and bias arguments remain paper proofs.
