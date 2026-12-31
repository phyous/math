## Abstract

We count every hypercube subgraph in the maximal single-vertex origami flip graph on $2n$ creases. For $n\ge3$ the largest dimension is $n+1$, attained by exactly $2n$ distinct subgraphs. In dimension $n$ the count is $2n(n^2-n+1)$. These are the only two dimensions possible for the complete flip graph of another single-vertex pattern that is a cube, and we give physical sector angles realizing both. We characterize which starting assignments lie on zero, two or four largest cubes by the runs of minority signs. This treats the cube case of the subgraph counting question of Hull, Morales, Nash and Ter-Saakov. The general problem remains open.

## What is being counted?

A creased sheet has a single interior vertex with $N=2n$ incident creases. A mountain-valley assignment specifies which way to fold each crease. A **face flip** reverses the two signs bordering one sector. The flip graph has valid flat-foldable assignments as vertices and a single legal flip as an edge. A copy of the $r$-dimensional cube $Q_r$ represents $r$ binary choices with all $2^r$ combinations and all transitions changing one choice present. We show below that each choice corresponds to a fixed face for $N\ge6$. This is combinatorial freedom. Whether a folded mechanism can switch between the configurations under a specific actuation protocol is a separate question.

[Hull, Morales, Nash and Ter-Saakov](https://arxiv.org/abs/2203.14173), Theorems 2.1 and 2.2, identify the equal-sector graph as containing the graph of every other flat vertex fold of the same degree. In the equal-sector case the valid assignments are exactly the binary words of weights $n-1$ and $n+1$, taking valleys as ones. Those authors count vertices and edges, give the degree sequence, and ask in Open Problem 1 how many distinct subgraphs are isomorphic to the flip graph of a specified pattern. Open Problem 2 asks for a further role for partitions of $n-1$. We address the first when the specified graph is any cube, and relate the second to the availability of simultaneous independent flips. We count **subgraphs**, with creases fixed and no marked cube origin or axis order. Rotations of the sheet are not identified. Recent work on [two-row Miura-ori](https://arxiv.org/abs/2506.19700) concerns a different graph.

## Every cube has fixed face labels

A flip adds the two-endpoint incidence vector of an edge of the crease cycle over the two-element field. The only nonempty dependency among distinct such vectors consists of all $N$ edges. Indeed, an even-degree subgraph of a single cycle is empty or full.

Assume $n\ge3$. A simple square must use each label an even number of times, since four labels cannot contain the full cycle. Consecutive equal labels would immediately backtrack. Thus opposite labels agree. In an abstract cube, parallel edges are connected through opposite edges of successive squares. The label of each axis is therefore fixed, and the labels of different axes are distinct by looking at their common starting vertex.

It follows that the cube consists of the orbit under a proper subset $S$ of the faces. Selecting all faces would map distinct corners to the same vertex. Conversely, every orbit for a proper subset has $2^{|S|}$ distinct elements. If it contains only valid assignments, its selected edges give such a cube. This gives a bijection between cubes and pairs consisting of $S$ and a valid orbit. It also covers one edge and a single vertex.

## A width constraint on consecutive blocks

Keep just the edges $S$ of the crease cycle. Each component is a path on $b$ creases, including the possibility $b=1$. Flips on this path preserve the parity $e\in\{0,1\}$ of its valley count. Conversely they attain every word of that parity, since $b-1$ independent flips yield $2^{b-1}$ words. Choices in different components are independent. Thus the possible counts increase from $e$ in steps of two up to the largest integer at most $b$ of parity $e$. Call the difference between maximum and minimum the width $w$.

The sum of widths cannot exceed two. A width-zero component is a singleton or a two-crease pair with opposite signs. There can be at most one other component, whose possibilities are exactly

| Creases $b$ | Minimum valleys $e$ | Maximum |
|---:|---:|---:|
| 2 | 0 | 2 |
| 3 | 0 | 2 |
| 3 | 1 | 3 |
| 4 | 1 | 3 |

Moreover $2(b-1)\le b+w$ for each path, since its minimum is at most one and its maximum at least $b-1$. Summing gives
$$
  2|S|\le 2n+2.
$$
Equality requires every component to have odd parity and even size, with total width two. Hence there is one block of four consecutive creases of odd parity, with all remaining creases partitioned into opposite pairs. Each of the $N$ possible block starts leaves a unique pairing of the remaining path. Each choice gives a valid orbit, since $n-2$ pairs and the block give $n-1$ or $n+1$ valleys. There are exactly $2n$ largest cubes. Each cube in our classification is even induced. At least two cycle edges are unselected since $n+1\le2n-2$, so no unselected generator lies in the selected span.

## All dimensions

Use $\binom ab=0$ unless $0\le b\le a$. For $0\le r<N$ the number of $Q_r$ subgraphs is the sum of the following terms.

1. With no width-two component the selected edges form a matching of $r$ opposite pairs. The count is
$$
   \frac{N}{N-r}\binom{N-r}{r}\,2\binom{N-2r}{n-r-1}.
$$
A cycle matching is counted by separating whether the closing edge is used, giving $\binom{N-r}{r}+\binom{N-r-1}{r-1}$ on the cycle when $r\le N/2$. Opposite pairs have just one orbit each. The remaining isolated signs must bring the total to one of the two allowed weights.

2. For each of the four rows $(b,e)$ above set $m=r-b+1$. Add
$$
 N\binom{N-b-m}{m}\binom{N-b-2m}{n-1-m-e}.
$$
There are $N$ starts for the exceptional block. Its remaining complement is a path, where a matching of $m$ edges is a choice of $m$ nonadjacent edge indices, giving the first binomial by removing the mandatory gaps. Isolated valleys must number $n-1-m-e$ to realize the correct two total weights.

At $r=n$ the first term is zero. The four rows give $N$ times $1$, $n-1$, $n-1$, and $(n-1)(n-2)$ respectively, for a total of $2n(n^2-n+1)$.

## Actual vertex patterns realizing both cases

[Hull, Theorem 3](https://arxiv.org/abs/1410.5022) gives at least $2^n$ valid assignments for any flat vertex fold. Together with the cube bound this leaves only dimensions $n,n+1$ when the whole flip graph of a specified pattern is a cube.

[Ter-Saakov, Origami Flip Graphs, 24 March 2022](https://sites.math.rutgers.edu/~zeilberg/expmath/tersaakov22.pdf), under “Smallest $C(v)$”, describes the decomposition into cube components for vertices reduced by repeated crimping. We use that mechanism for the smaller dimension and count the embeddings inside the graph with all angles equal.

Here is a construction for both. Take $a=1$ or $2$, $m=n-a$, and $0<\epsilon<\pi/n$. Mark $2a$ consecutive creases. Give their $2a-1$ internal sectors the common angle $\theta$. In the remaining arc from the last marked crease back to the first use
$$
 \lambda,\epsilon,\lambda,\epsilon,\ldots,\epsilon,\lambda,
 \qquad
 \theta=\frac{\pi-m\epsilon}{a},\quad
 \lambda=\frac{\theta+m\epsilon}{m+1}.
$$
There are $m$ small sectors. The angles sum to $2\pi$, satisfy the alternating-angle condition, and both $\lambda,\theta$ exceed $\epsilon$.

The strict-minimum crimp rule ([Hull, Theorems 4 and 5](https://arxiv.org/abs/1410.5022)) forces each small sector to have opposite signs. Either order is possible upon expanding a valid reduced assignment. Collapsing such a pair merges the two neighboring sectors with the small angle subtracted. The next minimum remains strict against its neighbors. After collapsing all $m$ pairs the last sector has angle $(m+1)\lambda-m\epsilon=\theta$, giving equal sectors on the reduced cone.

With two marked creases their signs agree. With four, their parity is odd. Within that block the original $2a-1$ adjacent flips freely generate all assignments of the required parity. Each small pair supplies another independent flip. Every crossing flip would change a single sign of a required opposite pair, so no other edges occur. The flip graph is exactly $Q_{m+2a-1}$, as claimed. Thus the two counts above apply to geometrically realizable families of all orders $n\ge3$.

## Where do the largest cubes occur?

Call the $n-1$ less frequent signs the minority. Pair all creases by alternating cycle edges, in either of the two possible phases. A phase qualifies if no pair is entirely minority. In a qualifying phase exactly one pair has two majority signs, by the count of minority signs. Merge this pair with either neighbor in the cyclic list of pairs. The resulting four-block has odd parity, hence describes a largest cube through the assignment. Conversely any such cube recovers its phase uniquely by splitting its four-block into consecutive pairs. It therefore gives one of those two mergers.

The number of largest cubes through an assignment is twice the number of qualifying phases. In terms of the partition of $n-1$ into minority run lengths we obtain the following.

- All runs of length one give four cubes. There are $2n^2$ such assignments by counting independent sets of size $n-1$ on the cycle and choosing the minority sign.
- A run of length at least three rules out both phases. With only runs of one and two, and at least one double run, there are two cubes precisely when the double runs all start at indices of the same parity. Otherwise there are none.
- Among assignments with $t\ge1$ double runs and $n-1-2t$ singles, exactly $4n\binom n{2t+1}$ assignments give two cubes. Indeed choose the minority sign, the unique qualifying phase and the unique majority pair, giving $4n$ choices. Encode the remaining $n-1$ mixed pairs in cyclic order after that pair by a one when minority comes last and zero otherwise. Double runs correspond to transitions $10$. Pad this binary word with an initial zero and final one. The $t$ downward transitions force exactly $2t+1$ transitions in its $n$ gaps. Choosing those gaps determines the word.

Thus a partition can force an answer, but in general relative positions matter too.

## Independent enumeration and boundary

We built the simple flip graphs, discarded every flip label and counted rooted cube embeddings by selecting the neighbors of a root. When extending a cube, a new side must complete squares with that cube. At each step the checker intersects neighbor lists and removes the already known corner. It checks that there is at most one remaining choice, validates all required edges and rejects repeated vertices. Increasing order of root neighbors removes axis permutations, and dividing the rooted count by $2^r$ removes the root.

| Creases | Vertices | Edges | Squares | $Q_n$ | $Q_{n+1}$ |
|---:|---:|---:|---:|---:|---:|
| 6 | 30 | 84 | 90 | 42 | 6 |
| 8 | 112 | 400 | 560 | 104 | 8 |
| 10 | 420 | 1,820 | 3,150 | 210 | 10 |
| 12 | 1,584 | 8,064 | 16,632 | 372 | 12 |

Every dimension and all local incidence counts agreed. Four creases are a real exception. The graph is $K_{4,4}$ and each perfect matching deletion gives a distinct ordinary $Q_3$, so there are $24$ instead of four. The square label argument fails at precisely this short relation.

Lean verifies the width-to-dimension bound and its necessary equality conditions for arbitrary component lists. The orbit argument, enumeration, and geometric reductions are written proofs. Counting copies for general noncubical flip graphs remains beyond this result.
