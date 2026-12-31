## Abstract

A power network operator selects a spanning tree to minimize the sum of resistance times current squared. Let $r$ be the number of lines beyond a tree. We give a deterministic $(1+\varepsilon)$ approximation for a single source in time $(C/\sqrt{\varepsilon})^r$ times a polynomial in the input length, for arbitrary nonnegative rational loads and positive rational resistances. We also give an exact dichotomy on graphs of minimum degree two. For one common load the problem takes $2^{O(r)}$ times polynomial time, even with current limits. For **any two fixed distinct positive rational loads** it is W[1]-hard in $r$, even with unit resistances and no limits. Thus an arbitrarily small fixed difference in allowed demands changes the classification. With a common current limit even deciding feasibility is hard in the two-load case. The proof combines a search over paths to interrupt, a convex flow formulation for runs of equal load, and a way to encode sparse choices with just two load sizes. On unrestricted graphs even uniform loads give hardness closely related to earlier work on equitable connected partitions.

## The question

For a connected simple graph with source $s$, let $N$ count vertices and put $r=|E|-N+1$. Each other vertex has a demand $d_v\ge0$. The source supplies their sum. On a spanning tree the current on an edge is the total demand in the component separated from $s$ by that edge, directed away from $s$. Off-tree currents are zero. For line resistance $R_e>0$, minimize
$$
   \mathcal L=\sum_e R_e I_e^2 .
$$
The data are rational in binary. A current limit, when specified, means $|I_e|\le C_e$ with $C_e\ge0$. We impose no voltage constraints and do not feed losses back into the balance equation.

[Wallisch, Benigni, Hartmann and Kellerhals, §5](https://arxiv.org/abs/2607.07600) point to the feedback edge number $r$ as a useful direction for the study of distribution network reconfiguration. They discuss the small number of switchable edges beyond a spanning tree and possible line limits. [Khodabakhsh et al.](https://arxiv.org/abs/1711.03517) had shown strong NP-hardness with uniform loads and resistances. [Gupta et al.](https://arxiv.org/abs/1909.04759) and Wallisch et al. give approximation results, including the latter's $O(\sqrt{N})$ guarantee for uniform resistances. [Ito et al., §2](https://arxiv.org/abs/2412.14583) discuss earlier treewidth-two hardness with varying demands and give hardness results on grids. Those parameters and objectives for running time are different.

Enumerating the $r$ missing edges is polynomial for fixed $r$. We ask when one can put *all* dependence on $r$ outside the polynomial exponent. Write $B$ for the input length, including rational $\varepsilon$ when applicable, and FPT for running time $f(r)B^{O(1)}$. The conclusions are as follows.

* **Approximation.** For $0<\varepsilon\le1$ and no current limits we give a deterministic $(1+\varepsilon)$ approximation in $(C/\sqrt{\varepsilon})^r B^{O(1)}$ time for an absolute $C$. Under the Exponential Time Hypothesis (ETH) there is no such scheme in $f(r)(1/\varepsilon)^{o(r/\log r)} B^{O(1)}$ time, even for uniform unit data. These bounds leave a logarithmic gap in the exponent.
* **Exact optimization.** On graphs of minimum degree at least two, even a graph obtained by subdividing a small dense graph into very long chains, a single common positive demand gives $2^{O(r)} B^{O(1)}$ time. This includes line limits and extends to a bounded number of exceptional loads after pruning. In contrast, allowing any two distinct fixed positive rational values on such graphs gives W[1]-hardness for the threshold problem with unit resistances. W[1]-hardness means an FPT algorithm here would imply one for parameterized Clique.

* **Common line limit.** With two loads even feasibility becomes W[1]-hard. If a feasible tree is promised but resistances can take two values, W[1]-hardness extends to approximation within any fixed constant factor.

The approximation and lower bounds here concern one source. There is no polynomial approximation scheme for unrestricted $r$ implicit in the runtime. We make no prediction about practical speed on real power networks.

## The search over chains

If $r=0$, return the only tree. Repeatedly delete leaves other than the source, adding the demand of each to its neighbour. Each removed line contributes a fixed loss. Keep this constant. Mark the source and the vertices of degree at least three in the remaining graph. Suppress every maximal chain of unmarked degree-two vertices to one edge of a multigraph, remembering the full ordered chain. Loops and parallel edges are allowed in this multigraph. By $\sum(\deg-2)=2r-2$ there are at most $2r$ marks, since only the source can have degree one. There are at most $3r-1$ multigraph edges.

Any spanning tree leaves a spanning tree of the multigraph intact. Indeed breaking a chain separates its two ends along that chain. A second break on it disconnects internal vertices. The intact chains are connected on the marks and contain no cycle. Conversely keep any such multigraph tree and break each of the remaining $r$ chains once. This gives a spanning tree. There are at most $2^{3r}$ choices of intact chains. Work with one choice at a time and retain the cheapest result.

## Exact flow formula

Orient a broken chain from $u$ to $v$. Write $d_i$ for the ordered internal demands, $p_j=\sum_{i=1}^j d_i$, $p_0=0$, and $D$ for their total. Cutting after the first $j$ internal vertices assigns $x=p_j$ to $u$ and $D-x$ to $v$. Across edge $i$ the signed current is $x-p_{i-1}$, **including zero at the cut**. Additional zeros and repeated assignments when a demand vanishes are harmless.

Retain the internal vertices of intact chains in the rooted tree. Use resistance-weighted Euclidean length on the original edge coordinates, so a vector's squared norm is loss. The total flow is

$$
 f=f_0+\sum_{i=1}^r f_i(x_i).
$$

Here $f_0$ contains the fixed pruned-edge currents, and on the rooted tree the supply of its own demands. The vector $f_i(x)$ includes the signed currents on broken chain $i$ and the flow delivering $x$ and $D_i-x$ to its endpoints along the tree from the source. Currents from different vectors overlap only on the rooted tree, where they have the same direction. This includes loops, whose two endpoints coincide. Each $f_i$ is affine and

$$
 \|f_i(x)\|^2=a_i(x-z_i)^2+c_i,\qquad a_i>0,\quad c_i\ge0.
$$

Here $a_i$ is the sum of resistances on that chain plus the resistance length of the unique tree path between its endpoints. By the nonnegative inner products and Cauchy–Schwarz, the best loss $P$ for the fixed topology satisfies

$$
 S=\|f_0\|^2+\sum_i\min_{\text{allowed }x}\|f_i(x)\|^2\le P\le(r+1)S.
$$

The upper bound uses the individual minimizers. If $S=0$, they solve the problem.

## A search with a relative error guarantee

Try dyadic values $\tau=S,2S,\ldots$ up to $(r+1)S$. Some value satisfies $\tau\le P<2\tau$. For that value let

$$
 h_i^2=\frac{\varepsilon\tau}{ra_i},\qquad
 j_i(x)=\operatorname{sgn}(x-z_i)\left\lfloor |x-z_i|/h_i\right\rfloor .
$$

Retain only the smallest and largest allowed $x$ in each nonempty bin. Enumerate these choices for all bin tuples with $\sum_i j_i^2\le 2r/\varepsilon$. Exact comparisons use squared rational numbers, so square-root roundoff is unnecessary. At the optimum $x^*$ the sum of the individual squared norms is at most $P$. Thus its bin tuple passes this test.

In each optimal bin, independently round the optimal value to its two retained endpoints, with probabilities preserving its mean. The bin's diameter is at most $2h_i$, including the bin at zero. Therefore the variance is at most $h_i^2$. The linear terms in the loss change have mean zero. The mixed quadratic terms vanish by independence. The expected loss is at most

$$
 P+\sum_i a_i h_i^2=P+\varepsilon\tau\le (1+\varepsilon)P .
$$

At least one enumerated choice attains this bound. The search itself is deterministic.

To count tuples, place disjoint unit cubes at the integer points in the ball of radius $\sqrt{2r/\varepsilon}$. Their union fits in a ball of radius $\sqrt{2r/\varepsilon}+\sqrt r/2$. The volume of a ball of radius $R$ is at most $(2\pi e R^2/r)^{r/2}$ by integrating a Gaussian. This gives $(C_1/\sqrt\varepsilon)^r$ tuples. Enumerate by prefixes within the same squared budget. Each prefix extends by zeros in the full integer ball, and per-prefix scanning of nonempty bins costs a polynomial factor. The two endpoint choices per bin and enumeration of topologies are absorbed into $C$. Arithmetic has polynomial bit cost.

**Why the accuracy exponent matters.** [Marx, Corollary 6.3](https://theoryofcomputing.org/articles/v006a005/) rules out $f(G)n^{o(m/\log m)}$ for Partitioned Subgraph Isomorphism with pattern $G$ of $m$ edges under ETH. Isolated classes can be handled beforehand. The direct uniform-load reduction proved below is polynomial and $3m\le r\le5m$. With $N$ vertices and unit resistances and demands, loss is integral and at most $(N-1)^3$. Using $\varepsilon=1/(2N^3)$ would recover the exact optimum. An algorithm with the faster dependence stated at the top would therefore contradict the corollary. This conclusion is conditional on ETH.

## Exact optimization by splitting at exceptional loads

Consider one choice of intact chains. Pruned edges have compulsory flows, so check any limits on them immediately. All remaining demands and constants include the effects of pruning as described above. Fix a common step $p>0$. Let $s_i$ be the number of internal demands different from $p$ on broken chain $i$, and $s_*=\sum_i s_i$. This count concerns the compressed problem. Long branches attached at many internal vertices can make it large even on a graph whose original demands were one.

**Run lemma.** For these intact chains, exact optimization subject to current limits takes
$$
 B^{O(1)}\prod_{i=1}^r (s_i+1)
 \ \le\ B^{O(1)}(1+s_*/r)^r
$$
time, for $r>0$. Neither the demands at the marked vertices nor those internal to the intact chains need to equal $p$.

**Proof.** The possible values of $x_i$ are a list of prefix sums. Splitting the list at each step different from $p$ partitions it into $s_i+1$ runs of the form $z_i+p j$ with $0\le j\le n_i$ integral. A singleton has $n_i=0$. Repeated prefix sums are harmless. Enumerate a run for each broken chain.

For fixed runs start at the left endpoints $z_i$. Let $f^0$ be the resulting signed currents on *all* remaining edges, including a zero where a chain is opened. They satisfy conservation even if they violate some limits. For each broken chain use its orientation from $u$ to $v$ and use the outward orientation on the intact tree. Consider integral circulations $g$ in this graph. Require $0\le g_e\le n_i$ on each edge of broken chain $i$. Its interior vertices have degree two, so the circulation uses a constant integer $j_i$ throughout it. The current $f^0+p g$ on that chain is now
$$
 z_i+p j_i-p_{\ell-1}\quad\text{on edge }\ell ,
$$
with $p_{\ell-1}$ the corresponding demand prefix. This vanishes on at least one edge. Open one such edge on each broken chain. Conservation is preserved, the result is a spanning tree, and uniqueness of flows on the tree gives precisely its loss. Conversely increasing any run index by one changes the currents by $p$ times a signed fundamental cycle. A loop at one marked vertex uses just the chain. Thus each choice gives such an integral circulation. On any intact edge $|g_e|\le\sum n_i\le N$, since each guiding cycle uses an edge at most once.

Intersect these integer bounds with $|f^0_e+p g_e|\le C_e$ where applicable. Reject an empty interval. To minimize the separable convex cost $R_e(f^0_e+p g_e)^2$, subtract each edge's integral lower bound, account for it in the balances, and insert parallel unit-capacity arcs, one per successive increment with its marginal cost. The marginals are nondecreasing, so a cheapest solution can use the first increments first. The remaining problem is an ordinary minimum-cost flow, allowing negative costs and finite capacities. Integrality and polynomial running time follow from the classical minimum-cost flow theorem, for example [Orlin (1993)](https://doi.org/10.1287/opre.41.2.338). Clearing rational denominators has polynomial bit cost and the expanded network has polynomial size regardless of the numerical magnitude of $p$. The product bound follows by the arithmetic-geometric mean inequality. $\square$

With no leaves and one common demand there is no pruning and $s_*=0$ for every topology. This proves the exact upper bound. The same reasoning works if at most $s$ internal demands are exceptional across all compressed chains, with the extra multiplier $(1+s/r)^r$. A mere upper bound on the *size* of these deviations gives a very different answer.

## The hardness construction with unrestricted degrees

We describe the discrete constraints first. Their realization by unit loads uses leaves. A second realization eliminates every leaf while restricting all loads to two values.

We use unit resistance on every edge, and all demands here are one. Start with $h$ hubs and a collection of directed specifications, each joining distinct hubs. The directions specify accounting conventions only. A specification $e$ has an even positive size $D_e$ and an increasing list of integer choices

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

### Encoding many consistency constraints with few paths

Take an instance of Partitioned Subgraph Isomorphism, as in [Marx, §6](https://theoryofcomputing.org/articles/v006a005/) or [Kern, Firbas and Sorge, Definition 1](https://arxiv.org/abs/2611.32927). Each of $k$ pattern vertices has a nonempty class of labels. For each of $m$ pattern edges $i<j$ a relation $R_{ij}$ lists permissible label pairs. We seek one label per class respecting all relations. We restrict to patterns without isolated vertices, so $k\le2m$. This restricted problem already contains multicolored Clique by taking a complete pattern. Label the members of each class from zero up to one less than its size. Let $n$ bound the largest class size.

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

### Parameter and size consequences

There are $h=1+k+m$ hubs and $r=3m+k\le5m$ specifications. The numbers $B,G,D_e$ are bounded by fixed polynomials in $k,m,n$, as are path lengths and $L$. In particular the explicitly expanded graph is polynomial in the input size even though it uses only unit demands and resistances. The large polynomial is a worst-case proof device, not a recommendation for building network instances.

The construction is a parameter-linear reduction from the edge-parameter version of Partitioned Subgraph Isomorphism. It implies [W[1]-hardness](https://doi.org/10.1016/0304-3975(94)00097-3) by restriction to complete patterns. For the familiar reduction from ordinary Clique, give each pattern class a copy of the input vertices and allow a pair exactly when the two original vertices are adjacent. The output parameter is then $3\binom{k}{2}+k$. A repeated original vertex cannot pass a constraint in a simple loopless graph. No exponential-time hypothesis is needed for this classification.

## No leaves and any two positive load sizes

**Two-load theorem.** On graphs of minimum degree at least two with unit resistances, the loss threshold problem is W[1]-hard parameterized by $r$ for each pair of distinct permitted positive rational demands.

**Proof.** Multiply the two allowed loads by a common positive scale so that they are coprime integers $a>b\ge1$. In particular $a\ge2$. At the end divide the loss threshold by the square of that scale. These integers are constants for each classification.

Start from the preceding balanced-choice system. Every original hub is incident to a specification. Each specification of even size $D$ has a list $0=z_0<\cdots<z_j=D$. Replace it by two consecutive specifications of size $D'=abD$ each, directed through a fresh middle hub. We want both new lists to have only steps $a$ or $b$. Balance at the middle hub demands that the two chosen amounts agree. Their common values will be precisely $abz_i$.

Use every multiple of $a$ between $0$ and $D'$ for the first list. For a gap $g=z_i-z_{i-1}$ of the original list the second list takes a step of size $b$, then $b(g-1)$ steps of size $a$, then $a-1$ steps of size $b$. Their sum is $abg$. Between the endpoints all residues modulo $a$ have the form $kb$ with $1\le k<a$, so none is zero. Thus the intersection is exactly as asserted. At each old hub the new desired incident load and contributions are the old ones scaled by $ab$. Balance is equivalent, with a unique pair of choices per original choice.

For each new specification use its list increments directly as demands of successive internal vertices on a path from head to tail. Omitting an edge realizes the required split. No leaves are needed. Write $T_v$ for the new target load contributed by all specifications incident to hub $v$, and give each hub itself demand $b$. Again use an unbranched spoke of length $L$ from the source to each hub. All spokes have equal length, but we vary their internal loads.

**Equalizing the linear terms.** Put $U=\sum_e \ell_e (D'_e)^2$ over the new specification paths of lengths $\ell_e$. Take $L$ a multiple of $a-b$ larger than both $U$ and $2(\max T_v-\min T_v)+1$. The least such choice is polynomial in the expanded data. Start every internal spoke load at $b$. On spoke $v$ increase selected positions from $b$ to $a$ so their depth indices, measured in edges from the source, sum to
$$
        \frac{L(\max_w T_w-T_v)}{a-b}.
$$
This is an integer between zero and $L(L-1)/2$. The set $\{1,\ldots,L-1\}$ realizes every such sum, by successively including the largest available integer when it fits. Inductively, an unused largest integer leaves a target at most its value minus one and a used one leaves at most the sum of the rest.

Let $M_{v,j}$ be the desired current at depth $j$, namely $b+T_v$ plus all internal loads of that spoke at depths $j,\ldots,L-1$. A raised load at depth $i$ changes the sum of these $L$ currents by $(a-b)i$. Hence
$$
 \sum_{j=1}^L M_{v,j}=L(b+\max T_w)+bL(L-1)/2
$$
is independent of $v$. This replaces the padding leaves in the unit-demand reduction.

In *any* spanning tree, count a missing edge as carrying zero and sign all spoke currents away from the source. The actual current at depth $j$ is $M_{v,j}+\delta_v$ for a single integer $\delta_v$ independent of $j$. Indeed the differences of consecutive currents are exactly the same internal loads, even at an omitted edge. The total source injection is fixed, and the targets sum to the total demand internal to specification paths. Therefore $\sum_v\delta_v=0$. Expanding squares and using the equalized sums gives
$$
 \mathcal L_{\rm spokes}=\sum_{v,j}M_{v,j}^2+L\sum_v\delta_v^2 .
$$
Set the threshold to the first term plus $U$. Any nonzero deviation breaks it. A missing spoke edge has strictly positive target and zero current, so every spoke is intact in a qualifying tree. All specification paths must then have one omission apiece. Their total cost is at most $U$, and the deviations vanish precisely at balance. This proves the equivalence and preserves the number of solutions.

The graph is simple because every path has fresh internal vertices. Every internal vertex has degree two. Every hub has a spoke and at least one further incidence, and the source has multiple spokes. The feedback edge number is now $2(3m+k)$, one per new specification path. All lengths are polynomial for the fixed pair of loads. This proves the theorem. $\square$

For example, the classification applies separately to the demand pairs $\{1,2\}$ and $\{1,1.001\}$. It concerns exact comparison. After a very small perturbation the energy gap between feasible settings can be minute relative to the total cost. The approximation scheme above is insensitive to this distinction.

## A single current limit

The exact flow method for one load can report that there is no feasible switching pattern under the specified limits. For two loads the test alone is hard. This addresses line constraints separately from loss minimization.

**Theorem.** Fix any two distinct positive rational loads. Even on simple graphs of minimum degree at least two, feasibility with a single common current limit is W[1]-hard in $r$. With two resistance levels and a promise of feasibility, an FPT algorithm giving any fixed constant approximation factor for minimum loss would imply FPT for Clique.

**Proof.** Use the coprime integer normalization $a>b$ again. In the balanced instance multiply each old list entry and each size by $a-b$ **before** replacing each specification by two paths through a midpoint. All old sizes were even. Thus every new incident target $T_v$, including at a midpoint, is an integer multiple of $a-b$. Write $h$ for the number of hubs now and $T=\max_v T_v>0$. Keep load $b$ at every hub. Give each spoke $L=T+1$ edges. Among its $T$ internal vertices raise exactly $(T-T_v)/(a-b)$ of the loads from $b$ to $a$, in arbitrary positions. Use the common limit
$$
        C=bL+T .
$$
The sum of all targets is the total load on the insides of the specification paths. Hence the whole graph demands $hC$. The $h$ lines out of the source must each carry exactly $C$. Successively subtracting the internal loads forces every spoke current, down to $b+T_v$ at its last edge. None can be absent. Cutting each remaining path once must therefore realize the balance equations. Conversely each balanced choice gives a feasible tree, because currents on any specification path are bounded by its size, at most $2T\le C$. This proves the first claim with unit resistances.

For a fixed approximation factor $c\ge1$, add one direct edge from the source to each hub with resistance $R>(c+1)(N-1)C^2$, say the next integer for an integer upper bound on $c$. Keep all other resistances at one. The edges are new since $L\ge2$. The parameter grows by $h$, bounded by a function of the original pattern size. A feasible tree always exists. Take the direct edges, drop the last edge of every spoke and interrupt every specification path once. Currents on direct edges are bounded by $b+2T\le C$, and those on the truncated spokes are smaller than $C$.

Every tree using a direct edge pays at least $R$ since all non-source loads are positive integers. Any feasible tree avoiding them costs at most $(N-1)C^2$. A $c$-approximation must therefore avoid the new edges whenever the old instance was feasible, deciding the first problem. Scaling loads and current limits back multiplies all losses by the same constant. All expansions have polynomial size for fixed $a,b$. $\square$

This gap uses a second resistance that grows with the instance. A uniform capacity alone already gives the decision result, irrespective of the resistances.

## Where earlier hardness already suffices

A reduction to the unrestricted unit problem follows quickly from the anchored instances described in [Blažej, Knop, Pokorný and Schierreich, MFCS 2024, Theorem 17](https://doi.org/10.4230/LIPIcs.MFCS.2024.29), Theorem 31 in the [extended text](https://arxiv.org/abs/2404.18968). They explain why the construction of Enciso et al. for equitable connected partition with $p$ parts has small feedback edge number and one marked anchor per part.

Here is the transfer, including the case where $p$ does not divide the graph order $n$. Join one new source to the $p$ anchors by length-$L$ paths, $L=n^3$, using unit data. Write $s_i$ for the signed current on the last edge of path $i$, with a missing edge counted as zero. These integers sum to $n$. The sum of the spoke losses is $\sum_i\sum_{j=1}^L(s_i+L-j)^2$. Its minimum over *all* integer vectors of that sum occurs precisely when the coordinates differ by at most one, by transferring a unit from a larger to a smaller coordinate. A nonminimal vector costs at least $2L$ extra, since such a transfer saves at least $2L$. Take the minimum plus $L$ as the threshold. All coordinates at a minimum are positive since $n\ge p$, so all spokes must be intact. The original graph is then split into $p$ connected parts, one per anchor, of the required sizes. Conversely, spanning trees in such parts cost less than $n^3$ altogether on the old edges. The new feedback edge number is at most the old one plus $p-1$.

This argument uses the anchored form as described in the cited proof. The direct reduction above is independent of it. The reduction explains why the original hardness statement alone is a short consequence of earlier work. It does not supply the approximation scheme, the exact algorithm with limits or the two-load obstruction without leaves. Related [edge-constrained partition work of Gaikwad, Pokorný and Valla](https://arxiv.org/abs/2608.28767) counts edges inside parts without imposing the same connected supply paths.

## Verification and limits

The program `check.py` compares the number of balanced transfers with direct label enumeration for every one of the $16^3=4,096$ systems of binary relations on three two-label classes. This includes empty relations and both end choices of every specification. The counts agree in all cases, with 1,699 having no legal labeling. It also tests a false positive that would survive averaging without the second moment.

The interface tests omit the enormous graph expansion. Separate tests build literal graphs and count squared subtree sizes in every spanning tree of two small balance constructions. At 70 vertices, none of 1,539 trees qualifies. The minimum loss is 13,008 versus threshold 12,980. At 82 vertices, one of 2,184 qualifies, with loss 20,781 versus 20,801. A literal two-class singleton instance has 1,137 vertices, 1,141 edges and a qualifying loss of 30,702,744 versus 30,702,974. Lean verifies the layer identity, tag obstruction and weighted-copy implication. It also checks the cancellation for unequal spoke profiles, the step detour length, and the endpoint variance identity used in rounding. The full graph construction and complexity reduction are proved in the text.

`radial_full.py` exhausts all 626 connected simple labelled non-tree graphs on three to five vertices with fixed source, once with unit data and again with varying nonnegative integer demands and resistances. Each sweep gives 4,951 choices of intact chains and 7,990 literal trees. Every tree and cost matches the direct enumeration. We also checked 7,913 optimal integral-flow certificates across both sweeps by looking for negative residual cycles. At a 20% requested tolerance the weighted sweep missed the exact optimum on 12 graphs, all within the bound.

`radial_round.py` compares 119,517 literal cut combinations on 900 additional topologies to the compressed quadratic formula. All 2,700 error guarantees pass. Eight larger fixed topologies each have $41^4=2,825,761$ possible splits. On the first, allowing 10% relative error evaluated 12,536 distinct candidates and gave loss 650,992,643 versus 650,224,126 exactly, a gap of about 0.1182%. This is a count for one topology. It excludes the outer enumeration and gives no performance guarantee on a real grid.

The separate `loadsets.py` verifier checks 4,590 intersections of lists with coprime steps through nine. It builds two explicit networks with loads one and two on 345 and 394 vertices. A compressed traversal evaluates all 39,901 and 52,002 spanning trees respectively, finding zero and one qualifying trees. For the exact algorithm it compares the run-based solver against literal expansion on 600 random choices of intact tree and broken chains, both with and without binding current limits. All 1,200 comparisons agree, including 416 infeasible cases. The script uses a network simplex implementation for testing. The complexity claim uses polynomial minimum-cost flow.

An independent calculation in `crosscheck.py` compares the two-load construction for coprime pairs $(3,2),(5,2),(7,4)$. It solves two cut equations for the currents, then minimizes a quadratic over the second cut for every first cut. This includes the case of unequal desired hub currents. The largest compressed search represents over 16 billion trees. A separate set of 400 rounding tests used rational accuracies.

In `uniform.py` the two old split sets $\{0,2\}$ and $\{0,1,2\}$ give an infeasible and a feasible instance under one common limit. With loads 5 and 3 we checked all 14,774 and 15,044 spanning trees on 210 and 212 vertices. Exactly one met the limit in the latter case. With loads 2 and 1 and direct edges added, both tests have over a thousand feasible trees. The smallest losses are 104,201 and 729 respectively. The computation sums loads on literal trees without the compressed representation.

The lower bounds should not be read as performance estimates. The large spokes, in particular, are proof devices. The gap proof leaves open the quality of approximation on promised feasible instances with a common line limit and unit resistances. Multiple power sources would change the balance equations.
