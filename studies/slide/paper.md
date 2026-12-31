## Abstract

Move one token at a time along edges of a graph, always keeping the occupied vertices pairwise nonadjacent. Can a fixed number of tokens ever require more than linearly many moves? We give a negative answer to the linear bound already with three tokens. There are $n$-vertex graphs of independence number three whose entire reconfiguration graph is a path of length at least $n^2\exp(-O(\sqrt{\log n}))$. For all graphs of independence number three we also prove an $o(n^2)$ upper bound, using triangle removal. An elementary version uses two sets of positional digits and already forces order $n^{3/2}$ moves. Both constructions prevent every unintended shortcut.

## The fixed-token question

For a simple undirected graph $G$, the vertices of $R_k(G)$ are independent sets of size $k$. Two are adjacent if they differ in one token and that token slides along an edge of $G$. Let $\mu_k(n)$ be the maximum finite distance in these graphs over all $n$-vertex hosts.

[Briański, Felsner, Hodor and Micek, §1.1](https://arxiv.org/abs/2105.03402) asked about superlinear distances with a constant number of tokens, even on unrestricted hosts. [Nived and Francis, p. 2 and Theorem 1](https://arxiv.org/abs/2608.13130) pose the question whether $\mu_k(n)=O(n)$ for each fixed $k$ and prove $\mu_2(n)\le4n$. Our examples show a transition between two and three. They concern general graphs. We do not claim the same conclusion on interval graphs.

Reconfiguration graph realizability is studied, for instance, by [Hoang](https://arxiv.org/abs/2606.03765). Here the ratio of reconfiguration length to the number of **host vertices** is crucial. A related construction problem for [pure simplicial complexes](https://arxiv.org/abs/1603.06238) allows a family of triples to be specified freely. In our host, whenever three pairs are simultaneously compatible the corresponding triple is automatically legal. Preventing the additional triples is the main restriction.

## Turning the problem into a triangle path

Work in the complement $H$ of the host $G$. Legal triples are triangles of $H$. If $H$ has no four-clique then **two distinct triangles are one slide apart precisely when they share an edge**. Indeed their two other vertices cannot be adjacent in $H$, as that would complete the four-clique. They are therefore adjacent in $G$, which is exactly the required token move.

We first construct many disjoint paths of triangles with a shared vertex set. We then connect their ends with a controlled number of new vertices. The result has no four-cliques and the graph of all triangles sharing an edge is one path.

## A construction from selected sums

Choose two finite sets of labels $D,E$ in the cyclic group $\mathbb Z/M\mathbb Z$. Consider them as separate parts of a bipartite graph, so a numeric label may occur once in each part. Let a simple alternating path on these labels have $L\ge2$ edges. Every label is used once as a vertex of the path. Require the following property.

**Unique selected sums.** For every edge $(d,e)$ of the label path, $d+e$ has exactly one representation in $D+E$ as an ordered pair from those parts. Other sums need not be unique.

Write $S$ for the $L$ selected sums. Take three parts $A,B,C$ with subscripts in $\mathbb Z/M\mathbb Z$. Join only the following pairs:
$$
 A_a B_b\ \text{if } b-a\in D,\quad
 B_b C_c\ \text{if } c-b\in E,\quad
 A_a C_c\ \text{if } c-a\in S .
$$
This graph is tripartite. For every fixed $b$, its triangles containing $B_b$ are exactly
$$
 (A_{b-d},B_b,C_{b+e}),\quad
 (d,e)\text{ a label-path edge}.
$$
The forward implication uses the unique selected sums, and the converse follows from the edge definitions. Each $AC$ edge belongs to just one triangle because its sum determines the pair, then the value of $b$. Triangles sharing an $AB$ or $BC$ edge have the same $b$. Within that row they share exactly when the two label edges are incident, hence consecutive. We have $M$ paths of $L$ triangles each. Rows may share vertices without sharing edges.

For $b=0,\ldots,M-2$, use the unique $AC$ edge of the last triangle in row $b$ and that of the first triangle in row $b+1$. Write these ordered edges as $(A_1,C_1)$ and $(A_2,C_2)$ locally. Insert six private vertices and join entries at distance one or two in the list
$$
 A_1,\ C_1,\ p_1,\ p_2,\ p_3,\ p_4,\ p_5,\ p_6,\ A_2,\ C_2 .
$$
The two previously present end edges are kept. No edge joins private vertices of different lists.

Each list adds exactly eight triangles, the consecutive triples. To check that none were missed, triangles on three private vertices must be consecutive. A triangle with two private vertices and one old vertex uses the first two or last two private vertices, with $C_1$ or $A_2$ respectively. With just one private vertex it must use one of the two prescribed end edges. If an old vertex occurs at both ends, its two groups of private neighbors are still separated by more than two positions. No triangle containing private vertices uses a different list. All new triangles involving a given private vertex are therefore just the consecutive ones containing it. Its neighbors in these triangles induce no triangle themselves, so no four-clique was added. The only old edges in the new triangles are the two terminal edges, each previously in a single triangle and used by just this bridge. Thus the concatenated triangle sequence has no extra adjacencies.

Taking the complement now gives
$$
 \boxed{\quad n=9M-6,\qquad
 R_3(G)\text{ is a path on }ML+8(M-1)\text{ vertices}.\quad} \tag{1}
$$
Every path endpoint-to-endpoint solution must visit every state.

### Two positional digits already suffice

For $s\ge2$ use $M=s^2$, $D=\{0,\ldots,s-1\}$ and $E=\{0,s,\ldots,(s-1)s\}$. All pair sums are unique by base $s$. Interleave the two lists in increasing order within each part, giving $L=2s-1$. Equation (1) yields exactly
$$
  2s^3+7s^2-9
$$
moves between the ends. This alone refutes a fixed-token linear bound without any asymptotic number theory.

| $s$ | Host vertices | Legal triples | Required moves |
|---:|---:|---:|---:|
| 3 | 75 | 109 | 108 |
| 9 | 723 | 2,017 | 2,016 |
| 16 | 2,298 | 9,976 | 9,975 |
| 32 | 9,210 | 72,696 | 72,695 |

## Nearly quadratic distances

To do better, make just the **selected** sums unique. For integers $q\ge2$, $r\ge1$ take the grid $\{0,\ldots,q-1\}^r$. List every grid point once in a path of unit steps. Such a path is obtained recursively by traversing successive parallel slices in alternating order. Assign alternate positions to $D$ and $E$. With $B=2q$ encode a point $x$ by
$$
 a(x)=\sum_{i=0}^{r-1}x_i B^i+\|x\|^2 B^r,\qquad
 M=(2r(q-1)^2+1)B^r.
$$
There is no carry among the first $r$ digits in a pair sum and no wrap modulo $M$. Suppose $a(x)+a(y)=a(u)+a(v)$ with $x,y$ consecutive on the grid path. Then
$$
 x+y=u+v,\qquad \|x\|^2+\|y\|^2=\|u\|^2+\|v\|^2 .
$$
These equalities force $\|u-v\|^2=\|x-y\|^2=1$. Exactly one coordinate of the common sum is odd. It must be the changing coordinate of both integer unit edges. Their midpoint then determines the same unordered endpoints. The bipartition fixes the order, proving unique selected sums. This gives $L=q^r-1$.

Now choose $q=2^r$ and let $r$ grow. We have $\log_2 M=r^2+O(r)$ and $\log_2 L=r^2+O(1)$. Equation (1) proves the lower bound
$$
 \mu_3(n)\ge n^2\exp(-O(\sqrt{\log n})).
$$
It holds for all sufficiently large $n$. Consecutive host sizes have ratio at most $\exp(O(r))$, so take the last construction fitting the available size and add vertices adjacent in $G$ to all others. They cannot be in any legal triple. The independence number stays three. For each fixed $k>3$, adding $k-3$ isolated vertices instead to a size-adjusted host forces every legal $k$-set to use all those vertices, so the same lower-bound order holds.

## A subquadratic upper bound when three is the maximum

Let $G$ have independence number three and let $T_0,\ldots,T_D$ be a shortest path of triples in $R_3(G)$. In its complement take the subgraph given by the union of the edges of $T_0,T_3,T_6,\ldots$. These selected triangles are edge-disjoint. Otherwise two states at distance at least three on a shortest path would be adjacent. There can be no extra triangle in that union. Such a triangle would use edges from at least two different selected triangles. As a state it would give a route of length at most two between them, contradicting shortestness.

Thus the union has exactly $\lfloor D/3\rfloor+1$ triangles, each edge belonging to one. There are $O(n^2)$ triangles simply by edge counting. By the [Ruzsa–Szemerédi triangle removal lemma](https://arxiv.org/abs/1211.3487) one can remove all of them by deleting $o(n^2)$ edges. Each triangle needs its own deletion, so $D=o(n^2)$.

This matches the lower bound in its power of $n$ and rules out a positive quadratic leading constant in this host class. The upper argument does not cover hosts with larger independent sets. In their complements, sharing an edge need not permit a slide.

## Adversarial checks

The replay constructs the complement using the three label sets and the joining lists. It enumerates all triangles by neighbor intersections, checks for four-cliques and tests the actual host-edge condition for every pair of triples with a common edge. It verifies two endpoints, degree two elsewhere, and a complete path traversal. The largest full grid test has 21,306 host vertices and exactly 54,456 states. A separate $5^5$ grid test checks all 2,441,406 candidate ordered offsets.

The final squared-norm digit has a purpose. Dropping it on the $3\times3$ grid produces 432 triangles before joining rows, where only 288 were intended, including branching adjacencies. Lean verifies the unique-unit-edge implication from equal coordinate and squared-norm sums for an arbitrary list of unchanged integer coordinates and one changing coordinate. The graph construction, distance arguments and asymptotics use written proofs.
