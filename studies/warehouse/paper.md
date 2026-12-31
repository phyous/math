## Abstract

A picker starts at a depot, needs specific quantities of several products and can collect each product from many shelves. Can we get arbitrarily close to the shortest walk while filling every order exactly? For any fixed number $d$ of product types and fixed graph treewidth we give a polynomial-time approximation scheme (PTAS) with exact quotas, even for binary-encoded stocks, conditional on two steps named below. We guess a few separators of a route description, solve a relaxation on the pieces, and combine the fractional alternatives into one connected walk. The number of extras required is at most $d$. Two steps of that scheme are stated and argued here but not proved in full: that a marginal-consistent solution of the relaxation decomposes into polynomially many complete realizations, and the recombination lemma saying that every positive component of an extra realization touches the base walk and that the stock of the union is counted once. The general scheme should be read as conditional on those two statements. We also show why the degree of the polynomial matters. One product admits a fully polynomial scheme, but two products already exclude an efficient PTAS under the usual parameterized Clique assumption, even in a one-block rectangular warehouse. Those two results do not depend on the conditional steps. The single-product scheme is close to prior work: Ren and Salavatipour (1 May 2024) solve point-to-point orienteering and $k$-stroll exactly in polynomial time on graphs of bounded treewidth, and what we add there is cost bucketing and a binary-encoded stock state.

## Setting and comparison

The network is a connected undirected graph with positive rational edge lengths, depot $s$, and nonnegative integer stock vector $a_v$ at vertex $v$. A walk begins and ends at $s$. For each product $j$ it must visit vertices with total stock at least $q_j$. We count each stock once, however often the picker passes it. Products have independent storage, there is no cart limit, and the picker may take any amount up to stock. Thus surplus available along a route need never be carried. Remove depot supply from demand in advance. Empty orders and insufficient aggregate stock can be detected immediately.

This includes the general-demand single-picker problem of [Heßler and Irnich](https://download.uni-mainz.de/RePEc/pdf/Discussion_Paper_2303.pdf), especially their discussion of unit versus general demand and Eulerian routes, pp. 5–6. See also the general-demand model of [Lüke, Hessenius and Irnich](https://download.uni-mainz.de/RePEc/pdf/Discussion_Paper_2502.pdf), the coverage inequalities in [Dunn, Appendix A.2](https://arxiv.org/abs/2604.27622), and the multi-block branch-and-cut approach in [Irnich and Lüke](https://doi.org/10.1002/net.70076). We use the last paper's published abstract for comparison. These works develop practical exact formulations. The question here is an approximation guarantee polynomial in the **bit lengths** of quantities, for a bounded number of product types and corridors.

For the single-product case the nearest prior result is [Ren and Salavatipour](https://arxiv.org/abs/2405.00818), who state in their abstract that for graphs of treewidth $\omega$ they solve $k$-stroll and point-to-point orienteering exactly in polynomial time, and give an approximation scheme for deadline TSP. Our $d=1$ statement is that exact bounded-treewidth case with costs bucketed and the vertex count replaced by binary-encoded stock against a quota. We credit them for the ingredient and claim only the bucketing and the stock state.

In the related traveling purchaser literature, [Ravi and Salman](https://doi.org/10.1007/3-540-48481-7_4) describe a polylogarithmic guarantee for metric travel with product prices, and [Xiao, Zhang and Lin](https://doi.org/10.1007/s10878-020-00608-x) report fixed-parameter algorithms for product and supplier counts. We compared their publisher abstracts. Here a single type can require many partial pickups, with no unit expansion permitted in the running time. Unit demand alone is much simpler in our setting. A subset of covered types suffices as an additional dynamic programming state.

**Theorem.** Given a tree decomposition of width $w$, for $0<\epsilon\le1$ we can find a quota-feasible tour of length at most $(1+\epsilon)\operatorname{OPT}$ in polynomial time for fixed $w,d,\epsilon$. For $d\ge2$ this statement is conditional on the decomposition and recombination steps marked below, which we argue but do not prove in full. The algorithm only needs $O(d/\epsilon)$ guessed decomposition nodes. With $d=1$ the running time for fixed $w$ is polynomial also in $1/\epsilon$. With $d=2$, even on a single rectangular block with two stocking depths, a running time $f(1/\epsilon)\,|I|^{O(1)}$ would imply a fixed-parameter algorithm for Clique. Here $|I|$ includes all input bits.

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

This is a polynomial linear program in an extended description. Within a piece augment labels by the rounded cost accumulated inside that piece, from 0 through $N$. Incoming cut labels contribute zero internal cost. Disallow overflows. Give each allowed local transition a nonnegative mass, normalized to one at each node. On each internal tree edge, the two marginal sums for each shared label must agree. Costs and stocks are sums over transition masses. The marginals are realizable. Choose a positive transition at the top and recursively compatible positive ones below, which exist by the equalities. Subtract their minimum mass from every chosen transition. The residual marginals remain consistent, all node totals decrease equally, and at least one variable disappears. Iterating produces a polynomial list of complete realizations with weights. The same argument works with fixed cut labels at many boundaries. All coefficients are rational with polynomial bit length.

On just those lists take an optimal basic feasible solution of the original probability formulation. With $p$ normalization equations and $d$ stock inequalities it has at most $p+d$ positive probabilities, since any larger support has a nonzero dependence preserving all these sums. Thus there are at most $d$ **extra** realizations beyond taking one per piece. Basic solutions and their decomposition can be computed in polynomial time by rational linear programming, using a common denominator for each subtraction pass.

Choose the cheapest positive realization per piece as a base, keeping the fixed transitions. The base recombines into a connected even walk, though it may miss quotas. Its cost is at most the fractional objective. For every extra realization add **two copies** of each of its edge occurrences to that walk.

Three points justify this operation.

1. Every positive component in the extra piece touches the base. Complete that alternative by keeping the other base pieces. In this accepting description take a path from the component to $s$. It either stays in the piece or passes to an outside edge at a selected boundary vertex. The latter vertex lies in a cut bag by the connected-bags property. Its selected bit is fixed there, so it is visited by the base too.
2. Doubling preserves even degrees. Every selected vertex charged by an extra realization now lies on the walk. Indeed it is either incident to a positive edge of that piece or selected at a fixed boundary, as seen by completing the alternative. Each vertex has a unique stock charge node. Consequently the stock of the union dominates every weighted average of the piece rewards coordinate by coordinate. Overlapping visits never require counting stock twice.
3. At most $d$ extras contribute at most $2dC=4dB/L\le\epsilon\operatorname{OPT}$. Larger multiplicities may again be reduced by two. Retain the cheapest quota-feasible answer over all guesses.

**What is not proved in full.** Two of the steps above are arguments rather than finished proofs, and the general scheme is conditional on them. The first is the decomposition: that a marginal-consistent solution of the extended linear program always reduces, by the repeated subtraction described, to a polynomial list of complete realizations with the same cost and stock sums. The second is the recombination lemma, points 1 and 2 of this section, that every positive component of an extra realization touches the base walk and that the stock of the union dominates each piece reward coordinatewise. The two recombination points were checked on the small instances of the replay. No test there reaches the decomposition, and neither statement has a written proof here. A reader who wants the unconditional part of this paper should read the hardness section and the single-product case.

Subject to those two statements, this proves the scheme. For just one product the extra linear program is unnecessary, and the result is close to the exact bounded-treewidth orienteering of Ren and Salavatipour. Keep only the maximum stock at each label and rounded cost from 0 through $NL$, with the same edge scale and $d=1$. At the root choose the smallest rounded cost meeting demand. Its true cost is at most $\operatorname{OPT}+N\eta\le(1+\epsilon)\operatorname{OPT}$. All loops now have polynomial length also in $1/\epsilon$.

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

Lean certifies the sum of doubled costs, the final approximation inequality over rationals and the strict aisle gap over integers. The reductions and the label argument are written proofs. The decomposition of the linear program and the recombination lemma are the two steps marked above as arguments rather than finished proofs. This is a worst-case guarantee for unrestricted return walks on narrow networks. We do not claim a production solver or an improvement on the observed runtimes of the exact warehouse algorithms. The separator enumeration may be expensive, and the method does not handle limits on cart loads or collection schedules.
