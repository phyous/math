## Abstract

Pick $k$ vertices of a connected network and reach each chosen vertex and all its immediate neighbors. We determine exactly how many vertices a planner can always reach using the best such choice, when only the number of vertices is known. For $k<\lfloor n/2\rfloor$ the answer is the least of $3k$, $2k+\lceil n/5\rceil$, and $k+\lfloor n/2\rfloor$. This extends a partial formula of BarisLabs for $k\le 4n/15$. The new regime has a structural restriction. When at least a third of the vertices can be chosen and full coverage is not yet guaranteed, every worst-case network has a matching missing at most four vertices.

## The extremal problem

For a finite simple undirected graph $G$ let $N[S]$ contain $S$ together with the neighbors of $S$. Define
$$
 d(k,G)=\max_{|S|\le k}|N[S]|,\qquad
 D(n,k)=\min_{G\text{ connected},\ |V(G)|=n}d(k,G).
$$
The choice of $S$ can use the topology. The guarantee $D$ depends only on $n,k$.

**Theorem 1.** For all integers $n\ge2$ and $k\ge0$,
$$
 D(n,k)=
 \begin{cases}
 \min\{3k,\ 2k+\lceil n/5\rceil,\ k+\lfloor n/2\rfloor\},
    & k<\lfloor n/2\rfloor,\\
 n,& k\ge\lfloor n/2\rfloor .
 \end{cases} \tag{1}
$$
For example with 100 vertices and 35 choices one can always reach at least 85 vertices. There is a tree where reaching 86 is impossible. At 39 choices the guarantee is 89. These guarantees concern a single transmission step.

**Theorem 2.** Let $\nu$ be the maximum number of pairwise vertex-disjoint edges of $G$ and $\delta=n-2\nu$. For $n/3\le k<n/2$ we have
$$
 d(k,G)\ge
 \min\left\{n,\ k+
 \left\lfloor\frac n2+\left(\frac{2k}n-\frac12\right)\delta\right\rfloor
 \right\}. \tag{2}
$$
Thus if $n/3\le k<\lfloor n/2\rfloor$ and $G$ attains (1), then $\delta\le4$ for even $n$, and $\delta=1$ for odd $n$. At $k\ge3n/8$ the even-order bound improves to two. This is a necessary condition, not a characterization.

## Earlier work

[Blair et al., §1](https://people.computing.clemson.edu/~goddard/papers/reinforcement.pdf) define the same coverage function for individual graphs and give a dynamic program on trees. [Case, Hedetniemi, Laskar and Lipman, Theorem 3.4](https://arxiv.org/abs/1705.03096) and [Das, §3](https://arxiv.org/abs/1707.04898) give bounds for the inverse problem of reaching a prescribed fraction.

[Yu, Theorem 1.2 and Question 5.1](https://arxiv.org/abs/2612.24508) connects this minimax problem to delayed graph burning. [Stone's one-step analysis](https://github.com/blakestone-x/math/blob/e49ef154a44c61368dc5b9ac2582349d3edf37af/Weighted-Graph-Burning/exact-constant-1505/proof-notes/weighted-burning-exact-one-hop-sector-1333.md) gives fractional bounds for a related rooted covering problem. Most directly, [Ari and BarisLabs](https://github.com/barislabs/math-research/blob/f368e9c2a6c63aa0e56a27eac7cef3423cf5390b/weighted-burning/NOTE.md) prove the first two branches of (1) for $n\ge\lceil15k/4\rceil$ and settle the two-delay burning threshold. We use the same type of tree blocks and replacement strategy. Their threshold and sparse range are prior results. Our contribution is the all-budget formula, including the additional extremal family, and the matching refinement. We give the proof throughout so the transition and rounding can be checked.

## Three upper examples

It suffices to give an example for each expression, since the minimizing graph may depend on $k$.

- A path permits at most three covered vertices per choice.
- Use Yu's construction with $\lceil n/5\rceil$ hubs linked in a path. Put two disjoint arms of length two on each hub, truncating the arms at the last hub as needed to obtain exactly $n$ vertices. Each choice covers at most two nonhubs, giving the second expression.
- Use one hub with $\lfloor(n-1)/2\rfloor$ arms of length two and one additional leaf if $n$ is even. Choosing the hub reaches $\lfloor n/2\rfloor+1$ vertices, and further choices can reach at most one new vertex each. Without the hub, at most $2k+1$ vertices can be covered. For $k<\lfloor n/2\rfloor$ this is at most $k+\lfloor n/2\rfloor$.

## The simultaneous lower bound

Delete edges down to a spanning tree. Additional edges only help. Choosing the smaller side of the tree's bipartition gives full coverage when $k\ge\lfloor n/2\rfloor$. We may assume $n\ge3$ in what follows.

Split along any edge leaving at least three vertices on each side, recursively, until no such edge remains. Each final block has a center whose deletion leaves components of at most two vertices. Indeed, a tree has a vertex whose deletion leaves components of at most half its order, found by walking towards a component larger than half until none exists. Any component there having at least three vertices would permit another split. Thus a block consists of a center with $m$ two-edge arms and $l$ one-edge arms. Root any three-vertex path at its middle. Each center covers at least three vertices.

Call a block **pure** when $l=0$, so $m\ge2$. Let $M$ be the total number of blocks and $B$ the number of pure blocks. Define
$$
 a=\sum(m+l),\qquad L=\sum_{l>0}(l-1).
$$
Counting vertices gives $2a=n-B+L$. If $k<M$, selecting $k$ centers covers at least $3k$. Otherwise start with every center, covering $M+a$ vertices inside the blocks.

In a pure block replace the center with all $m$ middle vertices at an extra cost of $d=m-1$ choices. This covers the whole block, reaching $m=d+1$ additional vertices. The replacement gives a bonus of one beyond the ordinary one additional vertex per choice. List the prices $d_1\le\cdots\le d_B$ and buy the longest prefix affordable from $k-M$, say $b$ replacements. Use all remaining choices on currently uncovered vertices until the budget is spent or the graph is covered. Hence
$$
 d(k,G)\ge \min(n,k+a+b). \tag{3}
$$

If $a+b\ge\lfloor n/2\rfloor$ we are done. Otherwise $2(a+b+1)\le n$, which implies
$$
 B\ge 2b+2+L .
$$
There is an unaffordable next price. Put $x=d_{b+1}-1$, $P=\sum_{i\le b}(d_i-1)$, $S=\sum_{i\le B}(d_i-1)$. By integrality and price order,
$$
 k-M-b\le P+x,\qquad P\le bx,\qquad S\ge P+(B-b)x .
$$
It follows that
$$
 3S-5(P+x)\ge -2P+(3B-3b-5)x\ge0.
$$
Finally
$$
 5(a-M)\ge n+3S.
$$
This is equality on every pure block. On a block with short arms the surplus is $3m+4l-6\ge0$ since $m\ge1$ or $l\ge2$. Combining the bounds gives
$$
 5(a+b-k)\ge n .
$$
This yields $k+a+b\ge 2k+\lceil n/5\rceil$ in the remaining case and proves (1). In particular the ceiling survives the unaffordable replacement without fractional choices.

## Why nearly worst networks must admit large matchings

For $k\ge n/3$ we always have $k\ge M$. In each block match the ends of every two-edge arm to its middle vertex, and where possible match one short arm to the center. This leaves $B+L$ unmatched vertices. Thus $\delta\le B+L$.

Let $c=\sum_i d_i$. Each pure block has order $2d_i+3$, and every other block has at least three vertices, so $2c\le n-3M$. We claim
$$
 b\ge\left\lfloor\frac{2kB}{n}\right\rfloor .
$$
It is immediate if all replacements fit. Otherwise the cheapest $b+1$ prices have average at most $c/B$, so
$$
 (k-M)B<(b+1)c.
$$
Since $2kc\le k(n-3M)\le n(k-M)$, the claim follows. Substituting this into (3) gives
$$
 \begin{aligned}
 a+b &\ge \left\lfloor
      \frac n2+\left(\frac{2k}n-\frac12\right)B+\frac L2
       \right\rfloor\\
 &\ge\left\lfloor
      \frac n2+\left(\frac{2k}n-\frac12\right)\delta
      \right\rfloor,
 \end{aligned}
$$
because the coefficient of $B$ lies between $1/6$ and $1/2$. This proves (2). If equality in (1) holds in the stated range, the added term inside the floor must be less than one for even $n$ and less than one half for odd $n$. The asserted matching restrictions follow by parity.

## Checks and scope

We generated all unlabeled trees of orders 4 through 13 by repeated leaf addition with a canonical rooted encoding minimized over roots. For each tree we checked all subsets, took the maximum coverage at every size and then the minimum over trees. Every value agrees with (1). We computed a maximum matching independently and checked (2) as well, including all 26,704 connected labeled six-vertex graphs. A separate implementation of the construction checks the stronger block-level bound on 1,840 larger instances.

Lean certifies the key integer dichotomy, the affordable-prefix estimate and the final matching implication. The block decomposition and extremal constructions are written proofs. The regime restriction matters. At $n=100,k=39$ using just the first two expressions would predict a guarantee of 98, nine above the actual minimum. Conversely $n=9,k=4$ requires the full-coverage branch, since all nine vertices can be reached even though $k+\lfloor n/2\rfloor=8$. The results concern one-hop coverage on undirected networks with all choices available.
