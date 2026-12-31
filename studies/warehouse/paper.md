## Abstract

A picker starts at a depot, needs specific quantities of several products and can collect each product from many shelves. Can we get arbitrarily close to the shortest walk while filling every order exactly? For a fixed number $d$ of product types and fixed graph treewidth, we give a polynomial-time approximation scheme (PTAS) with exact quotas, even for binary-encoded stocks. We cut a route description into pieces of small cost. A linear program mixes the possible choices in each piece. At most $d$ extra realizations suffice to recover the full order. Connectivity follows by comparing whole tours that differ in one piece. One product admits a fully polynomial scheme by bucketing costs and tracking stock in a bounded-width dynamic program. Two products already exclude an efficient PTAS under the usual parameterized Clique assumption, even in a single rectangular block.

## Setting and comparison

The network is a connected undirected graph with positive rational edge lengths, depot $s$, and nonnegative integer stock vector $a_v$ at vertex $v$. A walk begins and ends at $s$. For each product $j$ it must visit vertices with total stock at least $q_j$. We count each stock once, however often the picker passes it. Products have independent storage, there is no cart limit, and the picker may take any amount up to stock. Thus surplus available along a route need never be carried. Remove depot supply from demand in advance. Empty orders and insufficient aggregate stock can be detected immediately.

This includes the general-demand single-picker problem of [Heßler and Irnich](https://download.uni-mainz.de/RePEc/pdf/Discussion_Paper_2303.pdf), especially their discussion of unit versus general demand and Eulerian routes, pp. 5–6. See also the general-demand model of [Lüke, Hessenius and Irnich](https://download.uni-mainz.de/RePEc/pdf/Discussion_Paper_2502.pdf), the coverage inequalities in [Dunn, Appendix A.2](https://arxiv.org/abs/2604.27622), and the multi-block branch-and-cut approach in [Irnich and Lüke](https://doi.org/10.1002/net.70076). We use the last paper's published abstract for comparison. These works develop practical exact formulations. The question here is an approximation guarantee polynomial in the **bit lengths** of quantities, for a bounded number of product types and corridors.

For the single-product case the nearest prior result is [Ren and Salavatipour](https://arxiv.org/abs/2405.00818), who state in their abstract that for graphs of treewidth $\omega$ they solve $k$-stroll and point-to-point orienteering exactly in polynomial time, and give an approximation scheme for deadline TSP. Our $d=1$ statement is that exact bounded-treewidth case with costs bucketed and the vertex count replaced by binary-encoded stock against a quota. We credit them for the ingredient and claim only the bucketing and the stock state.

In the related traveling purchaser literature, [Ravi and Salman](https://doi.org/10.1007/3-540-48481-7_4) describe a polylogarithmic guarantee for metric travel with product prices, and [Xiao, Zhang and Lin](https://doi.org/10.1007/s10878-020-00608-x) report fixed-parameter algorithms for product and supplier counts. We compared their publisher abstracts. Here a single type can require many partial pickups, with no unit expansion permitted in the running time. Unit demand alone is much simpler in our setting. A subset of covered types suffices as an additional dynamic programming state.

**Theorem.** Given a tree decomposition of width $w$, for $0<\epsilon\le1$ we can find a quota-feasible tour of length at most $(1+\epsilon)\operatorname{OPT}$ in polynomial time for fixed $w,d,\epsilon$. The algorithm only needs $O(d/\epsilon)$ guessed decomposition nodes. With $d=1$ the running time for fixed $w$ is polynomial also in $1/\epsilon$. With $d=2$, even on a single rectangular block with two stocking depths, a running time $f(1/\epsilon)\,|I|^{O(1)}$ would imply a fixed-parameter algorithm for Clique. Here $|I|$ includes all input bits.

A warehouse with $b$ blocks has $b+1$ cross-aisles. Bags containing successive pairs of aisle columns of intersections give width at most $2b+1$ before subdivision. Subdivide vertical edges by attaching chains of bags of size three retaining one endpoint. A single block is a subdivided ladder of width two, as each elementary square can instead be split along its diagonal.

## A finite set of route labels

A shortest walk uses each edge at most twice. Removing two copies from any larger multiplicity preserves positive support and even degrees. Conversely a connected support containing $s$ with even degrees gives a closed walk by Euler's theorem.

For clarity we describe the local description used in the proof. A tree decomposition covers each edge by a bag and has a connected set of bags for each vertex. Root the tree, add $s$ to all bags and use binary branching. Arrange adjacent bags to differ by one introduced or forgotten vertex or to be identical. Each edge has a designated processing node with identical incoming and outgoing bags containing its endpoints. Each join has the same bag as its two children. Leaves and root have only $s$. Subdividing bag transitions, replicating joins and adding end paths achieves these properties with polynomial size and width at most $w+1$.

Read towards the root. A label stores the following data on a bag.

- A bit at each vertex declaring it globally selected. The depot is always selected.
- The degree parity accumulated so far at each selected vertex.
- A partition of selected bag vertices by connection using edges processed so far, initially with isolated vertices allowed.

Selection bits agree wherever a vertex persists. Processing an edge chooses zero, one or two copies, with positive use requiring selected ends. Update the parities and merge the endpoint classes for positive use. A newly introduced selected vertex starts isolated. At joins add parities modulo two and take the transitive closure of both partitions. A selected vertex being forgotten must have even parity and another vertex in its class still in the bag. Charge its stock at that unique forget node. The root accepts even depot degree.

These are exact local checks. Forgotten components cannot disappear before connecting to the root. Conversely a globally connected walk never loses the last boundary vertex of an unfinished component, since vertices confined below that cut have no edges outside it. Every selected nondepot vertex is therefore actually visited. In particular all choices agreeing on the labels along cut tree edges can be recombined. The labels have bounded size for fixed width. Importantly they include selection even at a boundary vertex with no positive incident edge processed yet.

## Cutting the cost rather than the orders

Let $N=2|E|$. Guess a power of two $B$ with $\operatorname{OPT}\le B<2\operatorname{OPT}$. Try all possibilities from the minimum edge cost through twice the doubled spanning-tree bound, rounding the endpoints outwards. The bit length bounds their number. For the correct guess set
$$
 L=\lceil 8d/\epsilon\rceil,\qquad
 \eta=B/(NL),\qquad \widehat c_e=\lfloor c_e/\eta\rfloor .
$$
Count rounded costs with multiplicities. The optimum has total rounded cost at most $NL$. We do not round stock, demands, or the objective of the linear program.

There exists a set of at most $L$ marked nodes in the decomposition tree such that each remaining component of the optimal description costs at most $N$ rounded units. Process from leaves upward. When a node and the unmarked remainders below it exceed $N$, mark the node and pass zero upwards. Each mark accounts for more than $N$ new units. Each child remainder already met the cap. This also handles an edge individually more expensive than the cap.

Enumerate the marked nodes, their transitions and all incident labels. Their costs and rewards are now fixed. In each remaining piece allow every consistent choice of local transitions having rounded cost at most $N$. Its true cost is bounded by
$$
 C = 2N\eta = 2B/L,
$$
since at most $N$ edge copies can occur and each loses less than one rounded unit. We use one zero-cost empty piece if necessary. There are polynomially many guesses for fixed $w,d,\epsilon$.

## Exact-demand relaxation and rounding

For each of the $p$ remaining pieces put a unit of probability on its set of allowable realizations. Minimize the sum of their expected true costs plus all fixed costs subject to the $d$ lower bounds on combined expected stock plus all fixed stock. The correct guess is feasible at cost at most $\operatorname{OPT}$.

### Exact decomposition on a tree

Each piece is a rooted subtree with fixed labels on the cut edges. At each node list its allowed transitions. Such a transition specifies its outgoing label, the labels requested of its children, and its local action. In addition to the route data, carry in each internal edge label the sum of the rounded costs at and below its lower endpoint **inside this piece**. A transition adds its local cost to the child totals. Incoming cut edges have fixed route labels and contribute zero to the sum. At an outgoing cut edge, fix the route label but allow every piece total up to $N$. Discard all overflows, including at the piece root. Nonnegativity makes this equivalent to the single cap on the whole piece. For fixed width there are a bounded number of route labels, at most $N+1$ choices of total, and at most two children per node. Hence all transition lists have polynomial size.

Give each transition $t$ at node $u$ mass $m_{ut}\ge0$, summing to one at that node. For every internal tree edge and every augmented label $a$, require the sum of masses requesting $a$ at the parent to equal the sum emitting $a$ at the child. Stock and true cost at a node are linear in its transition masses. Thus we have a polynomial-size linear program with rational data.

**Lemma 1 (peeling).** On a piece with $h$ nodes and $M$ positive transition masses, these constraints describe exactly the marginals of distributions on complete realizations. A rational solution can be decomposed in polynomial time into at most $M-h+1$ realizations, preserving every transition mass.

**Proof.** Any complete realization gives consistent unit point masses, and mixtures preserve the equalities. For the converse keep a common residual mass $r$, initially one. When $r>0$ select any positive transition at the root. The mass of its requested label on each child edge is positive at the parent, so the matching sum at the child is positive. Choose a positive child transition with that label and descend. Each child has exactly one parent in the piece. There is no second request that can conflict with this choice. At every cut, admissibility already enforces the external data. This selects one compatible transition per node.

Let $\lambda$ be the least of the selected masses. Output the realization with weight $\lambda$ and subtract $\lambda$ from each selected variable. Every node total changes to $r-\lambda$. For each edge the two sums for the selected label both decrease by $\lambda$ and all other sums are unchanged. No mass becomes negative. At least one previously positive variable vanishes permanently. Every nonzero residual has at least $h$ positive variables, so at most $M-h+1$ rounds are possible. At zero residual all variables are zero. Summing the subtractions recovers each original mass exactly, hence all costs and stocks.

Take a rational basic optimum of the compact program. Its bit size is polynomial by the determinant bound for rational linear programs. The product of the denominators of its coordinates has bit length bounded by their total encoding length. Subtractions can use that fixed common denominator throughout. This proves the time claim as well. $\square$

### Sparse support and joining the walks

Retain the lists from Lemma 1 separately for each piece. Optimize the original expected-cost objective on these lists using only the $p$ normalization equations, nonnegativity and the $d$ stock inequalities. The decomposed optimum is feasible here, and any solution on the lists projects back to a compact solution. Thus their optimal costs agree. Take a basic optimum. It has at most $p+d$ positive entries. Otherwise a nonzero linear dependence of the supported columns preserves every normalization and stock sum. Small perturbations in both directions would be feasible, contradicting extremality. As each piece has at least one positive entry, there are at most $d$ extras.

In each piece choose a cheapest positive realization. With the fixed decisions these form a **base** route $H_0$, at cost at most the fractional objective. It may miss a quota. For each other positive realization $r$ in a piece $i$, add twice the edge multiset of $r$ to the base. Write $H$ for the result.

**Lemma 2 (whole-tour comparison).** The multigraph $H$ is connected on its used vertices and the depot, has even degrees, and supplies at least the fractional stock in every coordinate when each shelf is counted just once.

**Proof.** For each extra $(i,r)$ let $H_{ir}$ be the entire base description with its choice at $i$ **replaced** by $r$. This is an accepting description. Every transition internal to a piece is legal, and every cut still has its fixed route label on both sides. By the label invariant each $H_{ir}$ is connected to $s$, even though a piece by itself can be disconnected.

Ignore multiplicity for a moment. The edge support of $H$ is exactly the union of the supports of $H_0$ and all the $H_{ir}$. Each substitution uses only edges of the base and of $r$, and each added edge appears in its substitution. Since all the complete walks contain $s$, their union is connected, including the case of a stationary base. The base has even degrees and every added edge contributes an even increment at each end. Consequently $H$ admits a closed walk from $s$ visiting this entire support.

For a nondepot vertex $v$, let $u(v)$ be its unique forget node. It is unique because the bags containing $v$ form a connected subtree and the root contains only $s$. If that node is fixed, let $z_v$ be its selection bit. Otherwise let $z_v$ be the sum of probabilities of the realizations in its piece selecting $v$ there. Then $0\le z_v\le1$ and the relaxed stock is precisely $\sum_v a_v z_v$. If $z_v>0$, either the base or a single complete substitution selects $v$. In either case the accepting labels force a visit to $v$. Thus the visit indicator of $H$ dominates $z_v$ separately for each vertex. Multiply by the nonnegative vector $a_v$ and sum. This comparison does not count a second visit to any shelf. $\square$

At most $d$ extras cost at most $2dC=4dB/L\le\epsilon\operatorname{OPT}$ in total. With the base this gives the desired factor. Reducing any multiplicity greater than two by two preserves the support and parity. Retain the cheapest quota-feasible answer over all guesses.

### One product

For just one product the extra linear program is unnecessary, and the result is close to the exact bounded-treewidth orienteering of Ren and Salavatipour. Keep only the maximum stock at each label and rounded cost from 0 through $NL$, with the same edge scale and $d=1$. At the root choose the smallest rounded cost meeting demand. Its true cost is at most $\operatorname{OPT}+N\eta\le(1+\epsilon)\operatorname{OPT}$. All loops now have polynomial length also in $1/\epsilon$.

## Why two products change the running time

We give the reduction explicitly. For an $n_0$-vertex graph and clique size $k\ge2$, make $r=k+\binom{k}{2}$ classes of numbers. There is one class of vertex choices per position and one class of ordered adjacent pairs per pair of positions. Use base $r(n_0+1)+1$, with one digit per class and one per incidence between a position and a pair containing it. Each candidate number has a 1 at its own class, zeros at the other classes, and the following incidence digits.

- A vertex $x\in\{1,\ldots,n_0\}$ places $x$ at all incidences of its position.
- An ordered edge puts $n_0+1-x$ at the incidence corresponding to its endpoint $x$, for each of its two endpoints. Unmentioned digits are zero.

The target $T$ has class digits 1 and incidence digits $n_0+1$. Any sum of $r$ numbers is carry-free. Such a sum hits $T$ exactly when every position has a vertex choice and the chosen edges certify all pairwise adjacencies. The number of digits is $O(k^2)$.

Write the resulting $n$ numbers as $a_i$ and choose $M>\max(T,\max_i a_i)$. Aisle $i$, at unit horizontal spacing, has stocks $a_i$ and $M-a_i$ of two different products at respective depths $D$ and $D+1$ from the front. Let $D=8(n+r)$ and the back corridor depth be $(r+2)D$. The depot is at the first front intersection. The demands are $T,rM-T$. A tour must reach stock depth in at least $r$ aisles since each offers at most $M$ units combined. Exactly $r$ require taking everything in those aisles and hence a clique.

If a clique exists, use front excursions at cost at most $2[n+r(D+1)]$. Otherwise a tour either reaches the back corridor or must return up each of at least $r+1$ aisles. Either way it costs at least $2(r+1)D$, with outright infeasibility also a negative answer. With $\epsilon=1/(4r)$,
$$
 (4r+1)[n+r(D+1)] < 4r(r+1)D.
$$
The difference is $(20r-1)(n+r)$. An efficient PTAS, meaning an exponent independent of $\epsilon$, would distinguish these cases in fixed-parameter time in $k$. The same construction from ordinary Clique also excludes a fully polynomial scheme unless P equals NP. It uses potentially very large stocks. Expanding units into separate records would destroy this lower bound.

## Checks and limits

The replay independently compares edge multiplicities with a walk search on a three-aisle ladder. It verifies all 19 possible visited sets, 71 recombinations and 662 alternative additions. In 42 of these, adding an alternative once fails the even-degree test. A separate example forces two distinct fractional pieces at two quotas. Without light-piece control, the expected-stock relaxation can have arbitrarily bad cost. The reduction's arithmetic is checked against all 64 labeled four-vertex graphs for triangles, using subset sums without class restrictions.

An additional rational check decomposes 126 tree instances with up to 31 nodes. It reconstructs every marginal exactly. Of 4,479 output terms, 3,734 are combinations absent from their input mixtures. An intentionally inconsistent child label is rejected. We also test 64 mixtures on two route fragments sharing a shelf. Counting its stock in both fragments would exceed the actual supply. These checks exercise the two lemmas on limited examples. They do not implement the large separator search.

Lean verifies connectivity under the common-depot support identity, the weighted credit bound at a single charge node, the sum of doubled costs, the final approximation inequality and the strict aisle gap. The label invariant, peeling algorithm and reduction are written arguments. This is a worst-case guarantee for unrestricted return walks on narrow networks. We do not claim a production solver or an improvement on the observed runtimes of the exact warehouse algorithms. The separator enumeration may be expensive, and the method does not handle limits on cart loads or collection schedules.
