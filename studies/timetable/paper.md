## Abstract

The periodic event scheduling problem chooses repeating arrival and departure times subject to bounds on elapsed travel, transfer or separation times. Lindner and Reisch [1, §4.2.2] ask whether feasibility and optimization are polynomial for a fixed number of vertices covering every activity. We give affirmative algorithms running in $L^{O(k)}$ for cover size $k$ and $L^{O(2^d)}$ for the more general parameter tree-depth $d$, where $L$ is the binary input length. A common period may be exponentially large. Under the sparse exponential-time hypothesis, the exponents cannot be reduced to $o(k)$ or $o(2^d)$, even with an arbitrary parameter-dependent multiplier. We obtain the upper bounds by encoding the phases on a boundary using short pieces of one tight spanning tree. The lower bounds already hold for simple bipartite event graphs.

## Problem and prior work

An activity $a=ij$ has integer bounds $0\le l_a<T$ and $u_a\ge l_a$, and nonnegative rational weight $w_a$. The common positive integer period is $T$. Event phases $\pi_i\in[0,T)$ are initially allowed to be real. Each activity needs a duration
$$
l_a\le x_a\le u_a,\qquad x_a\equiv \pi_j-\pi_i\pmod T.
$$
Minimize $\sum w_a x_a$ or just decide feasibility. At fixed phases the best duration is $l_a+[\pi_j-\pi_i-l_a]_T$ if this is at most $u_a$. Here brackets give the representative in $[0,T)$. Parallel activities are allowed. Self-loops are independently checked and removed. All graph parameters use the underlying undirected simple graph.

Lindner and Reisch [1, Theorem 4.23] prove W[1]-hardness for vertex cover. Their treewidth algorithms have dependence on the numeric period. They explicitly leave open membership in XP for vertex cover, meaning polynomial time for each fixed bound, with exponent allowed to depend on that bound. Our proof uses the established spanning-tree structure of timetable vertices [2, Theorem 3.7 and Observation 4.19]. We supply the short argument needed here. Different periods as studied in [3] are outside this theorem.

## A tree of tight bounds

Consider a connected component and anchor one event at zero. If the component is feasible, some optimum exists, as the bounded duration box meets closed cycle-congruence conditions and every feasible duration vector defines phases by propagation. Alternatively there are finitely many integer wraps for representatives in $[0,T)$. Take an optimal solution and keep its wraps fixed in
$$
x_a=y_j-y_i+z_aT.
$$
Allow the potentials $y$ to vary on the real line with the anchor fixed. The associated linear program is bounded in potentials since each edge bounds a difference and the graph is connected. Every feasible potential vector reduces to valid phases modulo $T$. Therefore some optimal vertex of this linear program is globally optimal.

At a vertex the arcs attaining either bound connect all events. Otherwise a tight component disjoint from the anchor could move slightly in both directions without leaving feasibility. Choose a spanning tree of tight arcs. On every tree path the phase difference is the signed sum of lower or upper bounds modulo $T$. In particular all phases of this witness are integral. The tree can depend on the optimum and need never be constructed explicitly.

## Vertex cover

Let a cover $C$ of $k$ vertices touch every edge, and first suppose the graph is connected and nontrivial. Anchor a cover vertex. In the tight spanning tree take the minimal subtree containing $C$. Its non-cover vertices have degree at least two and are independent. Consequently it contains at most $k-1$ such vertices and at most $2k-2$ edges. For $k=1$ the anchor alone suffices.

Enumerate trees of signed bound choices with at most $2k-2$ edges and propagate cover phases. Equivalently, each pair of cover vertices can use direct tight arcs or two-arc paths through one outside vertex. These links connect the cover and hence contain a tree of $k-1$ links. Enumerating the links overcounts harmlessly. For each cover assignment, check the internal activities and choose each remaining event independently. It suffices to test positions making any one incident activity tight, since the optimum witness has such an arc at every outside vertex. At all candidate positions use the actual least feasible durations and reject any violation.

This costs $L^{O(k)}$ including guessing a cover by enumeration. It works separately on components and isolated vertices. It does not enumerate a period's worth of times.

## Extending to tree-depth without losing a factor in the exponent

A rooted forest of height $d$, counting vertices, witnesses tree-depth at most $d$ if every graph edge links an ancestor to a descendant. Work on one connected component. A decomposition can be supplied or found in $L^{O(d)}$ by trying a root, deleting it and recursing independently on the resulting components. A graph of tree-depth at most $s$ has no simple path with more than $2^s-1$ vertices. Removing its root splits any path through the root into at most two paths of depth at most $s-1$, proving this by induction.

For a node $v$ let $B=(b_1,\ldots,b_h=v)$ be the root-to-node chain. We need a short list of phase assignments on $B$ containing the restriction of one common optimal witness. Anchor $b_1$. In the tight tree, connect two members of $B$ whenever the path between them has no other member of $B$ inside it. The resulting graph on $B$ is connected. Take a tree of these links and orient it away from $b_1$.

**Depth charge.** The link directed into $b_j$, $j\ge2$, contains at most $2^{d-j}+1$ original edges. Indeed, if there are internal vertices, they are connected after deleting $B$ and hence lie in one subtree branching away from $B$ or below its end. To have an edge to $b_j$ without passing through another chain vertex, that subtree must start strictly below $b_j$. It has height at most $d-j$. Apply the path bound to its internal vertices, then add the two endpoint edges. A direct link satisfies the bound as well.

Thus the sum of link lengths is at most
$$
\sum_{j=2}^{h}(2^{d-j}+1)
=2^{d-1}-2^{d-h}+h-1.
$$
This sum charges repeated edges too. It avoids paying the maximum path length independently at every depth.

For each chain enumerate rooted link trees and, for the link entering $b_j$, all signed endpoint sums of the permitted length. Propagate from zero. There are at most $h^{O(h)}$ choices for the tree and at most $(1+4|A|)^{2^{d-1}-2^{d-h}+h-1}$ choices for the sums, allowing padding. Restricting to actual simple paths with interiors disjoint from the chain only reduces the list. Call the resulting assignments $S_v$.

For $\sigma\in S_v$ compute the minimum subtree cost, charging each original arc to its deeper endpoint. The local cost of $v$ uses the phases in $\sigma$. For each child $u$ add the least table value over entries in $S_u$ extending $\sigma$. Discard impossible entries. There are no arcs between different child subtrees. Every finite answer is a consistent feasible timetable, while the one tight tree fixed above provides compatible optimal entries throughout. Even quadratic table joins keep the running time $L^{O(2^d)}$. Only binary modular arithmetic and weighted sums are needed.

## Why the exponents are necessary

We assume the sparse exponential-time hypothesis, in the form that for some $c,\eta>0$ no algorithm solves all three-literal CNF formulas on $n$ variables and at most $cn$ clauses in time $O(2^{\eta n})$. See [4] for sparsification background. We give the reduction because hardness at bounded treewidth alone would not yield these exponents.

For $m\ge1$ clauses use period $T=7^m$. Split variables into $s$ nearly equal groups and clauses into $s$ nearly equal groups. Create a path of $2s$ activities and one closing constraint between its endpoints. At first, allow finite lists of phase differences.

* For each variable group, list the numbers with $m$ base-seven digits obtained by assigning its variables. Digit $j$ counts the satisfied literal occurrences of clause $j$ contributed by this group.
* For each clause group, list every choice of digits $0,1,2$ in its positions with zeros elsewhere.
* Require the endpoint difference in the forward path direction to have all digits equal to three.

There is no carry or wrap because the total in each digit is at most five. A clause's digit can reach three exactly when at least one occurrence is satisfied. Thus feasibility is equivalent to satisfiability.

A sorted list $0\le c_1<\cdots<c_r<T$ is imposed by the interval $[c_1,c_r]$ together with $[c_i,c_{i-1}+T]$ for $2\le i\le r$ on parallel activities, the circular gap construction used in [1, §4.2]. Each excludes one open gap. Replace each resulting activity by a two-edge path through its own new vertex, fixing the first duration at zero and keeping the second interval. This yields a simple bipartite graph. All old vertices form a cover of size $2s+1$. The old cycle has a depth decomposition of height at most $1+\lceil\log_2(2s+1)\rceil$ by removing one vertex and bisecting the remaining path recursively. The old endpoints of each replaced edge are comparable, so place the new vertex below the deeper endpoint. The new depth is at most one larger.

The bit length and construction time are $\operatorname{poly}(n,s)2^{O(n/s)}$, since the largest lists have at most $2^{\lceil n/s\rceil}$ or $3^{\lceil m/s\rceil}$ elements. Therefore an algorithm of time $f(k)L^{o(k)}$ or $f(d)L^{o(2^d)}$ would contradict the stated hypothesis. To see this, choose $s$ a sufficiently large constant. The respective exponents are $o(s)$ uniformly over parameters at most the displayed bounds, by maximizing over smaller values as well. The parameter multiplier is then constant in $n$. Both construction and solution fit below the forbidden exponential rate. The same lower bound applies to optimization that reports infeasibility.

## Audit and scope

Python independently compares both algorithms with full period-grid enumeration on 480 small connected instances, including 30 infeasible cases. It tests every nonempty list for periods two through eight and 119 packed Boolean examples, 19 unsatisfiable. A 102-event instance with period $10^{15}+37$ reaches all 200 lower bounds without enumerating that period. The large-period case checks arithmetic and search behavior on a constructed instance. Lean checks the modular gap encoding, recognition of a sorted list by the gap tests, and the exact depth-charge sum.

These are structural complexity guarantees. Neither algorithm is expected to outperform mature optimization software on an arbitrary railway network. Feasibility here concerns the specified activity graph. Crew schedules, routing choices and uncertainty would require additional modeling.

## References

1. N. Lindner and J. Reisch, [An analysis of the parameterized complexity of periodic timetabling](https://doi.org/10.1007/s10951-021-00719-1), Journal of Scheduling 25 (2022), 157–176, especially §4.2.2.
2. E. Bortoletto, N. Lindner and B. Masing, [The tropical and zonotopal geometry of periodic timetables](https://doi.org/10.1007/s00454-024-00686-2), Discrete & Computational Geometry 73 (2025), 719–763.
3. R. N. van Lieshout and N. Lindner, [A compact cycle formulation for the multiperiodic event scheduling problem](https://arxiv.org/abs/2507.17566), 2025.
4. R. Impagliazzo, R. Paturi and F. Zane, [Which problems have strongly exponential complexity?](https://doi.org/10.1006/jcss.2001.1774), Journal of Computer and System Sciences 63 (2001), 512–530.
