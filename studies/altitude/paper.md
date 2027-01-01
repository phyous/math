## Abstract

An increasing path follows the edges of a graph in increasing order without repeating a vertex. The altitude of a graph is the longest length guaranteed under every ordering of its edges. We prove that every subgraph of a hypercube has altitude at least one twentieth of its average degree. For the $d$-dimensional cube this determines the order of its altitude as $\Theta(d)$. The new bound exceeds the earlier $d/\log_2 d$ only for $d>2^{20}$. The proof uses a random walk that may move only as each edge is presented. We erase loops and estimate the loss by combining the probabilities of a visit before and a visit after a given move. A weighted sum of squared hitting probabilities controls how often these events can occur. The argument extends to products of forests and gives a deterministic polynomial-time algorithm for finding a long increasing path.

## How long a chain survives a schedule of contacts?

Let $G=(V,E)$ be a finite simple graph with at least one vertex. Think of each edge as a contact taking place just once, at its own time. In which order can the contacts be scheduled to minimize the longest chain passing from vertex to vertex in chronological order, without ever returning to a vertex?

Formally the edges are given a total order. A path has distinct vertices and its length is its number of edges. It is increasing if in one direction its edges occur in strictly increasing order. Write $f(G)$ for the minimum, over edge orders, of the maximum length of such a path. For the graph $Q_d$ on binary strings of length $d$, adjacent at Hamming distance one, [De Silva, Molla, Pfender, Retter and Tait, Theorem 5][1] gave
$$
                d/\log_2 d\le f(Q_d)\le d\qquad(d\ge2).
$$
[Kulamarva, Theorems 3–5 and 15][2] recently disproved the conjecture $f(Q_d)=d$ by ordering $Q_4$ with no increasing path of length four. Cartesian products give $f(Q_d)\le\lceil3d/4\rceil$. The first question in the concluding remarks of [2] asks whether the order of growth is linear. For context only, the [abstract of a subsequent unrefereed preprint by Crick][3] reports exact values for $Q_6$ and $Q_8$. Neither of those computations enters our proof.

**Theorem 1.** Every subgraph $G$ of any hypercube, of average degree $\bar d=2|E|/|V|$, satisfies $f(G)\ge \bar d/20$. In particular
$$
           \frac{d}{20}\le f(Q_d)\le\left\lceil\frac{3d}{4}\right\rceil .
$$
Moreover $\lim_{d\to\infty} f(Q_d)/d$ exists in $[1/20,3/4]$.

The limit follows from subadditivity in [2, Theorem 4]. Indeed one can order one factor's edges first and the other factor's second, using a minimizing order in each copy. The two parts of an increasing path are paths within their respective copies. Splitting the dimensions into blocks of any given size and a bounded remainder then proves convergence to the infimum.

We prove a more general statement. Fix an integer $C\ge1$. Suppose that for every vertex $x$ the vertices of its component have nonnegative integer levels with the following properties.

1. Only $x$ is at level zero, and every edge joins consecutive levels.
2. A vertex at level $r>0$ has at most $Cr$ neighbors in the level below it.

**Theorem 2.** Under these assumptions $f(G)\ge \bar d/(20C)$. Given the edge order and $C$, a path of at least this length can be found in deterministic polynomial time.

On a cube take Hamming distance from $x$ as the level. The $r$ differing coordinates give at most $r$ downward choices, even if some edges are missing. This proves Theorem 1 from Theorem 2. The same $C=1$ applies to any subgraph of a Cartesian product of forests, by taking the sum of the factor distances from the root. Each differing coordinate has only one possible step toward its root. More generally, products of bipartite graphs of maximum degree at most $C$ work, as do their subgraphs. The level may be measured in the ambient product.

## A walk and a charge for erasing loops

Write $n=|V|$. Start uniformly on $V$. Scan the edges in order. If standing at either endpoint of the current edge, move across with probability
$$
                        p=\frac1{16C},
$$
independently at each opportunity. The position remains uniform at every step, since each transition matrix is doubly stochastic. The expected number of moves is $p\bar d$. After suppressing waiting, these moves form an increasing trail. Repeated vertices are the only problem.

Mark a move once for each vertex $x$ **different from both endpoints** which the walk visits both before and after that move. Denote the total number of marks by $K$ and the number of moves by $M$. The trail contains an increasing path of length at least
$$
                            M-2K .                                \tag{1}
$$
To see this, keep erasing a shortest portion between equal vertices of the current trail until no repetition remains. Each removed portion is a simple cycle. It has length $k\ge4$ because levels give a bipartition and no edge repeats. Each of its $k-2$ internal moves was marked in the original walk by the repeated vertex. To see why gaps cause no difficulty, retain the original time label on each edge. Erasure splices equal vertices, so the remaining ordered edges still form a trail. At each deletion the earliest edge of the cycle started at the repeated vertex and the last ended there. Every internal edge therefore has that vertex strictly on both sides in the original time order. Since each deleted edge loses its label permanently, a later cycle cannot reuse the same mark. Finally $k\le 2(k-2)$, so at most $2K$ moves disappear.

Fix a vertex $x$ and an edge $uv$ not incident to it. Denote by $F_u$ the probability, conditional on being at $u$ immediately before the edge is scanned, that the walk has visited $x$. Denote by $G_v$ the probability of visiting $x$ in the future if at $v$ immediately after this step. Use the analogous notation with $u,v$ exchanged. The contribution of this edge to the expected marks for $x$ is
$$
                   \frac pn(F_u G_v+F_v G_u).                     \tag{2}
$$
For example, write $X_i$ for the position after scanning edge $i$. Generate an independent coin for every edge, even when the walk is elsewhere. The event $X_{i-1}=u$ has probability $1/n$ and depends only on the start and the earlier coins. On this event the traversal to $v$ needs a fresh coin of probability $p$. Once it succeeds, a future visit depends only on $v$ and the later coins, independently of the prefix that reached $u$. The product is $F_u(p/n)G_v$. Reversing the direction gives the second term. Neither endpoint is $x$, so neither part counts the traversal itself.

The $F$ values can be computed by a forward pass. Initialize $F_x=1$ and every other value to zero. On each edge replace the values at its endpoints by their convex combinations with weights $1-p$ on the old value and $p$ on the other, keeping the value at $x$ fixed at one. For the step matrix $P_i$, Bayes' rule gives $\Pr(X_{i-1}=a\mid X_i=b)=(1/n)P_i(a,b)/(1/n)=P_i(b,a)$. Given $X_{i-1}=a$, the coin does not change the probability of an earlier visit to $x$. Thus at $b\ne x$ the new value averages the old ones against row $b$ of $P_i$. At $x$ the visit is certain. The $G$ values are computed by the identical rule in reverse edge order. Both passes use the value just before the update in their own direction. Edges outside the component of $x$ contribute zero.

## A bound on how far the visit probabilities spread

We analyze one pass on the component of $x$. Let $D$ be the degree of $x$ and assume $D>0$. For each vertex $v\ne x$ let $m_v$ be the maximum of its values over the entire pass and let $r_v$ be its level. Put
$$
 W_1=\sum_{r_v=1}m_v^2,\qquad W_2=\sum_{r_v\ge2}r_v m_v^2.
$$
Orient each edge away from level zero for notation only. On an edge $uv$ away from $x$ (neither endpoint equal to $x$), use $r=r_v=r_u+1\ge2$, write $a,b$ for the respective values just before its update, and put $\Delta=a-b$. Define
$$
                        E_* = \sum_{uv} r^2\Delta^2
$$
over all these edges. The level condition gives the basic count
$$
                \sum_{uv} m_v^2\le C W_2 .                        \tag{3}
$$
It counts each edge only once, at its higher end.

**Lemma.** Each pass satisfies
$$
           W_2\le \frac D{100 C^2},\qquad
           E_*\le \frac{16 D}{25C}.                             \tag{4}
$$

### Two ways of accounting for an update

At an edge from $x$ to $v$, let the old value at $v$ be $b$ and the increase $s=p(1-b)$. We have $b+s\ge p$, $s\le p$ and $m_v\ge b+s$. Hence
$$
 (b+s)^2-b^2=s(2(b+s)-s)\le p(2m_v-p).
$$
Summing these changes of squares over root edges costs at most
$$
                       2p\sqrt{D W_1}-p^2D                       \tag{5}
$$
by Cauchy–Schwarz. Each neighbor is touched by the root just once. Level one can contain additional vertices.

On an edge $uv$ away from $x$, the new values are $a-p\Delta,b+p\Delta$. Consider first the running maxima, counting a maximum at level $r$ with weight $r$ on its square. Only the endpoint whose value rises can increase its maximum. If $b$ rises, its squared increase is at most $2p m_v|\Delta|$ since its new value is at most $m_v$. If $a$ rises its new value is at most $b\le m_v$, giving the same bound. Both weights are at most $r$. Therefore (3), (5) and Cauchy–Schwarz give
$$
       W_1+W_2\le 2p\sqrt{D W_1}-p^2D+2p\sqrt{E_* C W_2}.         \tag{6}
$$

For a second estimate use current values $F_v$ instead of maxima, and weights $w_r=r(r+1)/2$. The potential $\sum_{v\ne x}w_{r_v}F_v^2$ starts at zero, stays nonnegative and receives the same bound (5) at root edges since $w_1=1$. Its change on $uv$ divided by $p$ is
$$
\begin{aligned}
  2r b\Delta-\{r(r-1)-p r^2\}\Delta^2
   &\le 2r m_v |\Delta|-(1/2-p)r^2\Delta^2 .
\end{aligned}
$$
Here the difference of the two weights is $r$, their sum is $r^2$ and $r\ge2$. Summing and using (3) yields
$$
        (1/2-p) E_*\le 2\sqrt{D W_1}-pD+2\sqrt{E_* C W_2}.         \tag{7}
$$
The use of levels allows the same weighted difference term to appear in (6) and (7).

### Solving the two inequalities

Take
$$
       u=\sqrt{W_1/D},\qquad z=\sqrt{W_2/D},\qquad
       y=\sqrt{C E_*/D}.
$$
Equations (6) and (7), with $p=1/(16C)$, imply
$$
 (u-p)^2+(z-py)^2\le p^2 y^2,\qquad
 7p y^2\le 2u-p+2yz .
$$
The first inequality gives $z\le2py$. It also gives, by taking a scalar product with $(1,y)$,
$$
      2u-p+2yz\le p+2py^2+2py\sqrt{1+y^2}.
$$
Divide by $p$ and use $2y\sqrt{1+y^2}\le(3/2)y^2+(2/3)(1+y^2)$. The result is $17y^2\le10$, so $y\le4/5$ and $z\le1/(10C)$. This proves the lemma. $\square$

## Bounding the loss and finding a path

Apply the lemma to both passes for a fixed root $x$. Superscripts $F,G$ on the maxima or the sums distinguish the passes. From $F_u\le m_v^F+|\Delta^F|$ and $G_v\le m_v^G$, (3) and Cauchy–Schwarz give
$$
\begin{aligned}
 \sum_{uv} F_u G_v
 &\le C\sqrt{W_2^F W_2^G}
       +\tfrac12\sqrt{E_*^F C W_2^G}\\
 &\le \frac{D}{100C}+\frac{D}{25C}=\frac{D}{20C}.
\end{aligned}                                                    \tag{8}
$$
The factor $1/2$ uses $r\ge2$. The same estimate holds for $F_v G_u$ by exchanging passes. An isolated root gives zero directly. From (2), summing the degrees $D$ over the roots,
$$
        \mathbb E K\le \frac{p\bar d}{10 C}.
$$
By (1) the expected length after erasure is at least
$$
             p\bar d\left(1-\frac1{5C}\right)\ge\frac{\bar d}{20C}.
$$
This proves the existence assertion.

To make the procedure deterministic, first select the starting vertex and then the successive move or wait decisions to maintain the conditional expectation of $M-2K$. This quantity is computable for each trial prefix. Propagate the position probabilities forward and, for each $x$, the joint probabilities of position and having visited $x$. The latter follow the same transition up to setting the value at $x$ equal to the position probability there. The future visit probabilities still use a backward pass. For a move from $u$ to $v$, multiply the joint probability at $u$, the transition probability of this move and the future visit probability at $v$. Summing over allowed roots gives its expected marks. Fixed transitions can be implemented with probabilities zero or one. The conditional prefix is deterministic, so this computation is equivalent to starting from that prefix. One of the available outcomes always preserves at least the current expectation. All probabilities use polynomially many bits, since a common denominator for the original experiment is $n(16C)^{|E|}$. A polynomial number of trial passes and the loop erasures finish the construction. $\square$

## Comparisons and checks

The linear estimate determines the asymptotic order on cubes. Its constant is modest. The older $d/\log_2 d$ lower bound from [1] is stronger below $2^{20}$ dimensions. The proof of that bound controls how many edges can lie inside a small vertex set. Here the key count (3) instead uses the number of lower-level neighbors of a vertex. The bounds do not identify the limiting fraction. An [unrefereed abstract][4] claims a sublinear upper bound for complete graphs. We have not verified it and use no such assertion.

The replay checks the visit probabilities by direct enumeration of possible walks and verifies the energy and erasure bounds with exact arithmetic. It includes the four-dimensional order from [2, Theorem 15]. The Lean file checks local algebra for the two weighted updates and the deductions from the resulting inequalities. The conditional probability calculation, assignment of levels and loop erasure proof are on paper.

## References

[1] J. De Silva, T. Molla, F. Pfender, T. Retter and M. Tait, [Increasing paths in edge-ordered graphs: the hypercube and random graphs][1], Theorem 5.

[2] S. Kulamarva, [Altitude of Hypercubes: A Counterexample to the Conjecture and an Improved Upper Bound][2], arXiv:2612.43876v1, Theorems 3–5 and 15.

[3] K. Crick, [Exact Altitudes of the Six- and Eight-Dimensional Hypercubes, Infinite Zero-Slack Extensions, and Complete Structural Barriers in Pure-Init Lean 4][3], version 2, 30 December 2026. Comparison based on the published abstract.

[4] [No linear lower bound for increasing paths in edge-ordered complete graphs][4], HexagonMath 2612.09999, abstract.

[1]: https://arxiv.org/abs/1502.03146
[2]: https://arxiv.org/abs/2612.43876
[3]: https://doi.org/10.5281/zenodo.25808701
[4]: https://hexagonmath.org/abs/2612.09999
