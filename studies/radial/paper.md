## Abstract

An electrical distribution network can have few extra lines beyond a tree and still offer many possible switch settings. We study the exact minimum of squared line currents over spanning trees. We give a parameter-linear reduction from Partitioned Subgraph Isomorphism to the threshold version of the single-source problem with **unit line resistances and unit demand at every other vertex**. A pattern with $k$ classes and $m$ pair constraints gives a graph with exactly $3m+k$ extra lines. In fact the number of trees at or below the threshold equals the number of legal labelings. This proves W[1]-hardness for the feedback edge number, addressing a structural question raised in Section 5 of [Wallisch et al.](https://arxiv.org/abs/2607.07600). It puts a limit on what counting extra lines alone can promise for exact optimization.

## 1. Problem and interpretation

For a connected simple graph on $N$ vertices with designated source $s$, give each line resistance one and each other vertex demand one. The source supplies all $N-1$ units. In a spanning tree $T$, the current magnitude on edge $e$ is the size of the component of $T-e$ missing $s$. Write

$$
\mathcal L(T)=\sum_{e\in T} I_e^2,\qquad
r=|E|-N+1.
$$

We ask whether some spanning tree has $\mathcal L(T)\le K$. Here $r$ is the number of edges one must remove to obtain a tree, also called the feedback edge number or cycle rank. Direct enumeration is polynomial at each fixed $r$ but its exponent grows with $r$. The stronger goal, fixed-parameter tractability, asks for time $f(r)N^c$ with one exponent $c$ working for **every** $r$.

Our result implies that such an algorithm would also give one for parameterized Clique. This is the sense in which the problem remains hard with respect to $r$. We do not claim an unconditional separation between complexity classes. Nor does the result forbid effective heuristics, approximation, or fast exact search on particular feeders. This is a linear current model with a quadratic cost, without voltage or capacity constraints.

## 2. Turning a load target into an energy threshold

We first prove a construction lemma. Start with $h$ hubs and a collection of directed specifications, each joining distinct hubs. The directions specify accounting conventions only. A specification $e$ has an even positive size $D_e$ and an increasing list of integer choices

$$
0=z_0<z_1<\dots<z_j=D_e.
$$

Choosing $z_i$ contributes $z_i$ units of load to its head and $D_e-z_i$ to its tail. A hub's target $T_v$ is half the sum of incident sizes. A **balanced** choice meets every target.

**Lemma.** There is a unit-demand, unit-resistance graph with feedback edge number equal to the number of specifications, and a threshold $K$, whose qualifying spanning trees correspond bijectively to the balanced choices. Its size is polynomial in the number of specifications and the sum of their sizes.

### Graph construction

For each specification place a path of $\ell_e=j+1$ edges between its hubs, with $j$ new internal vertices ordered from head to tail. Attach $z_i-z_{i-1}-1$ new leaves to the $i$-th internal vertex. The internal vertices and their leaves total $D_e$. Omitting one path edge realizes exactly the desired list of possible splits. Even a two-choice list produces a path with a fresh internal vertex, so the graph stays simple.

Let $b=1+\max_v T_v$. Attach $b-1-T_v$ leaves to hub $v$ to make its intended total load, including itself, equal to $b$. Put

$$
U=\sum_e\ell_e D_e^2,\qquad L=U+1 .
$$

From a new source connect a distinct path of $L$ edges to each hub. These paths, called spokes, have no branches at their internal vertices. Every new vertex other than the source demands one. The total order is $1+h(b+L-1)$, because the sum of all targets equals the sum of all specification sizes. The spokes and hub padding form a tree before adding specification paths. Each such path adds one more edge than new vertices, leaves included. This gives the claimed feedback edge number.

Let $F$ count all attached leaves. Their edges have fixed total cost $F$. Set

$$
K=F+h\sum_{j=1}^{L}(b+L-j)^2+U .
$$

A balanced choice with all spokes intact meets the threshold. Each spoke edge at distance $j$ from the source carries $b+L-j$, and each retained edge of specification $e$ carries at most $D_e$.

### Why cutting a spoke cannot help

The reverse direction must cover **every** spanning tree, even one that transfers the supply to a hub by a different route. Orient the spoke edges away from the source. Let $f_{v,j}$ be the signed current at position $j$ along the spoke to $v$, counting a missing edge as zero. Across the cut separating the source and the first $j-1$ internal positions of all spokes from the rest of the graph, conservation gives

$$
\sum_v f_{v,j}=h\,M_j,\qquad M_j=b+L-j.
$$

Thus the exact layer cost is

$$
\sum_v f_{v,j}^2=h M_j^2+\sum_v(f_{v,j}-M_j)^2 .
$$

If a spoke loses an edge, it loses only one because two deletions would isolate a segment. Upstream of the cut, its outward flow supplies only the remaining upstream internal vertices, at most $L-j$. At the cut or downstream its signed flow is zero or negative. This spoke therefore contributes a deviation of at least $b$ in absolute value at **each** layer. The excess cost is at least $Lb^2>U$. No savings on the other paths can offset it.

When all spokes are intact, each specification path must lose one edge to avoid a cycle, and cannot lose more without disconnecting an internal segment. If any hub misses its load target, its deviation has absolute value at least one and persists at every layer of its intact spoke. Again the excess is at least $L>U$. Therefore exactly the balanced choices qualify, with one tree for each. This proves the lemma.

## 3. Encoding many consistency constraints with few paths

Take an instance of Partitioned Subgraph Isomorphism. Each of $k$ pattern vertices has a nonempty class of labels. For each of $m$ pattern edges $i<j$ a relation $R_{ij}$ lists permissible label pairs. We seek one label per class respecting all relations. We restrict to patterns without isolated vertices, so $k\le2m$. This restricted problem already contains multicolored Clique by taking a complete pattern. Label the members of each class from zero up to one less than its size. Let $n$ bound the largest class size.

A difficulty is that a hub can check a **single sum**, while an assignment may need many copies of the same label. We will combine the first and second moments in a single integer. Define

$$
M=n+1,\qquad B=1+(2k+1)Mn,\qquad H(x)=x+B x^2 .
$$

Use one hub per class, one per relation, and one extra hub $o$. The specifications below have positive integer **tags** $w$. Give each incidence of a class in a relation weight $\alpha=1$ for the first class and $\alpha=M$ for the second. Let $W_i$ be the sum of incidence weights at class $i$. Create the following directed specifications.

| Tail to head | Tag $w$ | Raw options $z$ |
|---|---:|---|
| Relation $ij$ to class $i$ | 1 | $H(x)$ for labels of $i$ |
| Relation $ij$ to class $j$ | 2 | $M H(y)$ for labels of $j$ |
| Extra hub $o$ to relation $ij$ | 4 | $H(x)+M H(y)$ for $(x,y)\in R_{ij}$ |
| Class $i$ to extra hub $o$ | 1 | $W_i H(x)$ for labels of $i$ |

Set $G=1+4m(1+M)H(n-1)$. For a tag $w$ give the specification size $2wG$ and the list consisting of $0$, $2wG$ and every value $wG+z$ for its raw options. These offsets make the unavoidable end cuts harmless. The sum of the maximum raw options over the entire table is at most $3m(1+M)H(n-1)<G$, treating an empty row as zero.

### Forcing internal cuts

A hub meets its target exactly when the sum of incoming deviations from $wG$ equals the sum of outgoing deviations. An internal choice has deviation $z$. An end choice has deviation $-wG$ or $+wG$. At any hub the signed sum of internal deviations has magnitude less than $G$, so the end deviations must cancel separately. At a relation hub, the three tags $1,2,4$ cannot cancel with coefficients from $\{-1,0,1\}$ unless all coefficients vanish. All three choices must be internal. Then at each class hub only the extra-hub specification could use an end cut, which by the same balance requirement is impossible. An empty relation consequently makes balance impossible, as desired.

### Forcing correct label copies

At relation hub $ij$ the incoming raw value must equal the sum of the two outgoing raw values. Reducing modulo $B$ gives equality between two numbers of the form $x+M y$. Both are below $B$, and both labels are below $M$. Therefore the labels sent to the classes form the exact pair selected from $R_{ij}$.

At class hub $i$, let $x_j$ be the labels on its incoming incidences, $\alpha_j$ their weights, and $x$ the label selected on its outgoing specification. Balance requires

$$
\sum_j\alpha_j H(x_j)=W_i H(x).
$$

The linear parts on both sides are below $B$, so reduction modulo $B$ gives $\sum_j\alpha_j x_j=W_i x$. Subtracting and dividing by $B$ gives $\sum_j\alpha_j x_j^2=W_i x^2$. These imply

$$
\sum_j\alpha_j(x_j-x)^2=0 .
$$

All weights are positive, so every copy is correct. The second moment is essential to this particular argument. Equal-weight inputs 0 and 2 have mean 1 but are not two copies of 1.

Conversely a legal labeling specifies all the raw choices uniquely. It balances both the relation and class hubs, and the extra hub then balances by conservation. The coding is injective by the same digit bounds. Thus legal labelings are in bijection with balanced choices, hence with the trees satisfying the energy threshold.

## 4. Parameter and size consequences

There are $h=1+k+m$ hubs and $r=3m+k\le5m$ specifications. The numbers $B,G,D_e$ are bounded by fixed polynomials in $k,m,n$, as are path lengths and $L$. In particular the explicitly expanded graph is polynomial in the input size even though it uses only unit demands and resistances. The large polynomial is a worst-case proof device, not a recommendation for building network instances.

The construction is a parameter-linear reduction from the edge-parameter version of Partitioned Subgraph Isomorphism. It implies W[1]-hardness by restriction to complete patterns. For the familiar reduction from ordinary Clique, give each pattern class a copy of the input vertices and allow a pair exactly when the two original vertices are adjacent. The output parameter is then $3\binom{k}{2}+k$. A repeated original vertex cannot pass a constraint in a simple loopless graph. No exponential-time hypothesis is needed for this classification.

## 5. Adversarial checks

The accompanying program compares the number of balanced transfers with direct label enumeration for every one of the $16^3=4,096$ systems of binary relations on three two-label classes. This includes empty relations and both end choices of every specification. The counts agree in all cases, with 1,699 having no legal labeling. It also tests a false positive that would survive averaging without the second moment.

The interface tests omit the enormous graph expansion. Separate tests build literal graphs and count squared subtree sizes in every spanning tree of two small balance constructions. At 70 vertices, none of 1,539 trees qualifies. The minimum loss is 13,008 versus threshold 12,980. At 82 vertices, one of 2,184 qualifies, with loss 20,781 versus 20,801. A literal two-class singleton instance has 1,137 vertices, 1,141 edges and a qualifying loss of 30,702,744 versus 30,702,974. Lean verifies the layer identity, tag obstruction and weighted-copy implication on arbitrary finite lists of integers. The full graph construction and complexity reduction are proved in the text.

## 6. Position relative to prior work

[Khodabakhsh et al.](https://arxiv.org/abs/1711.03517) proved strong NP-hardness with uniform loads and resistances. [Gupta et al.](https://arxiv.org/abs/1909.04759) studied approximations for electrical flows over spanning trees. [Ito et al., Section 2](https://arxiv.org/abs/2412.14583) discuss earlier treewidth-two hardness with varying demands and give hardness results on grids. General hardness or small treewidth alone does not bound the number of extra edges. [Wallisch et al., Section 5](https://arxiv.org/abs/2607.07600) explicitly raise analysis by feedback edge number. The parameter-linear result here concerns exact loss on general graphs and does not change the approximation guarantees in these papers.

For the source problem see [Marx, Section 6](https://theoryofcomputing.org/articles/v006a005/), [Kern, Firbas and Sorge, Definition 1](https://arxiv.org/abs/2611.32927) and [Downey and Fellows on W[1]](https://doi.org/10.1016/0304-3975(94)00097-3). The present construction uses a load-balancing identity and elementary integer arithmetic. It is independent of the recent number-theory release.
