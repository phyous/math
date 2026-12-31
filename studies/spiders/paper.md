## Abstract

A spider is a tree whose branches meet at a single hub. Each round we can activate one new vertex. Active vertices automatically notify all their neighbors after their own positive integer delays. We prove that, given the number of vertices and the maximum delay, a spider always finishes by the exact deadline for a path with all delays maximal. This reproduces the exact bound already recorded by Lean4Human for the weighted spider question of Abdoli Masinan, Ataiy, Mehrabiun and Rahmani. The corresponding square-root bound fails for general trees. Our constructive proof uses a terminal packing in which every shortfall costs just one more source, with one exceptional family handled by shifting a source one step away from the hub.

This study is a **reproduction**. The public [Lean4Human theorem `spider_burn_weighted`](https://github.com/lean4human/L4H-20261218-184148-25E5-VertexWeightedSpiderBurningBound/blob/29f2e3c5e4e7bfb2aa63239654888c4c51ac5e3a/lean/proofs/proposition/Modules/VertexWeightedSpiderBurning.lean) already proves the exact path-capacity bound. We learned of it during a later search. We present our derivation and simulations for comparison and exclude this study from the count of candidate discoveries.

## The question and result

Let $G$ have $n\ge1$ vertices and maximum delay $W$. At the start of a round we may choose at most one still inactive vertex to activate. A vertex first activated in round $j$ activates all its neighbors in round $j+w(v)$, where $1\le w(v)\le W$. Write $b_w(G)$ for the least completion time.

[Abdoli Masinan et al., §5](https://arxiv.org/abs/2612.02839) ask whether every weighted spider satisfies $b_w(G)\le\lceil\sqrt{nW}\rceil$. Their Appendix B gives the exact homogeneous path capacity
$$
 C_W(t)=\sum_{j=0}^{t-1}\left(2\left\lfloor j/W\right\rfloor+1\right).
$$
[Yu, §5](https://arxiv.org/abs/2612.24508) notes that the spider case remains open after constructing trees with several branching vertices that violate the square-root bound. For $W=1$ the spider bound is due to [Bonato and Lidbetter](https://arxiv.org/abs/1707.09968), with sharper arm-dependent results in [Tan and Teh](https://arxiv.org/abs/1910.04399).

**Theorem.** If $G$ contains a spanning tree with at most one vertex of degree at least three, then
$$
 b_w(G)\le\min\{t\ge1:C_W(t)\ge n\}
          \le\lceil\sqrt{nW}\rceil . \tag{1}
$$
The first bound is sharp for this whole class at every $n,W$, attained on the all-$W$ path.

Indeed deleting edges and increasing delays can only slow activation. More explicitly, a proposed source for round $i$ covers every vertex at ordinary distance at most $\lfloor(t-i)/W\rfloor$ by round $t$. If already active, the source can be skipped, since its messages will arrive no later. This is the cover principle of [Abdoli Masinan et al., Lemma 2.5](https://arxiv.org/abs/2612.02839). On an all-$W$ path a source cannot cover more than twice its radius plus one vertices, giving necessity there. For $t=rW+s$ with $1\le s\le W$ we have
$$
 C=C_W(t)=Wr^2+s(2r+1)=t^2/W+s(1-s/W)\ge t^2/W,
$$
which gives the second inequality. The task is to prove sufficiency of $C\ge n$ on every spider.

## Peeling long arms

Regard the tree as a hub with disjoint arms whose lengths exclude the hub. Zero, one or two arms are allowed. At a deadline $t=rW+s$ the largest available radius is $r$. There are $s$ copies of it followed by $W$ copies of each smaller nonnegative radius.

When an arm contains at least $2r+1$ vertices, use the first slot at distance $r$ from that arm's tip, covering its last $2r+1$ vertices. Delete exactly that many, retaining the hub. The remaining capacity is exactly $C_W(t-1)$, with the remaining radii those of deadline $t-1$. Induct on $t$. If $r=0$, individual sources trivially cover all vertices. We may therefore assume $r\ge1$ and every arm has length at most $2r$.

## A packing argument for the remaining arms

Tentatively place the first source at the hub. The uncovered tails, in nonincreasing lengths, are
$$
 r\ge m_1\ge m_2\ge\cdots\ge m_k\ge1.
$$
Their original arms have lengths $r+m_i$. Consequently
$$
 1+(r+1)k\le n\le C\le(r+1)t,
$$
where the last inequality has slack $r(W-s)$. In particular $k\le t-1$.

Pair these tails with the remaining slots in nonincreasing order of radius. The $i$th such slot can cover a contiguous path of length in vertices
$$
 b_i=2\lfloor(t-1-i)/W\rfloor+1,\qquad 1\le i<t.
$$
If $m_i>b_i$, call this a shortfall. Any tail can be split into successive subpaths, so one spare slot can repair a shortfall of one vertex.

**Lemma 1.** All shortfalls are one vertex, and they all occur at a single slot size.

Choose the smallest slot size with a shortfall, say $2u-1$. Then $r\ge2u$. There are $L-1$ earlier slots of larger size, where $L=t-uW$. The first $L$ tails must all be at least $2u$ long. We have
$$
 L>W,\qquad C-L(r+2u)=s-(uW-s)(r-2u)\le W. \tag{2}
$$
If a shortfall at this size exceeded one vertex, all $L$ tails would need at least one extra vertex, exceeding the capacity in (2). If a larger size $2v-1$ also had a shortfall, then $r\ge2v$ and the first $t-vW>W$ tails, a subset of those $L$, would all be at least $2v$ long. This also exceeds (2). The lemma follows.

**Lemma 2.** Spare slots repair all shortfalls except possibly when $W=1$ and the remaining spider consists of exactly $r$ arms of length $r+2$.

Suppose a shortfall occurs at size $2u-1$. Put $h=\#\{i:m_i\ge2u\}$. The number of shortfalls is at most $h-L+1$, since the first $L-1$ slots are larger. If $t-1-k$ spare slots are insufficient, then
$$
 k+h\ge t+L-1,\qquad
 C\ge 1+(r+1)k+(2u-1)h.
$$
As $k\ge h$ and $r+1>2u-1$, these inequalities give
$$
 2C\ge 2+(r+2u)(t+L-1).
$$
But direct expansion gives
$$
 \begin{aligned}
 &2+(r+2u)(t+L-1)-2C\\
 &\qquad = W(u-1)(3r-2u)+(W-1)(r+2u-2)\\
 &\qquad\quad +2(W-s)(r-2u+1).
 \end{aligned}
$$
Every term on the right is nonnegative. Equality forces $u=W=s=1$, and equality in the averaging step forces $k=h=r$. There is no room for longer tails or for additional shorter arms. This proves the lemma.

In this exceptional case $r\ge2$. Place the largest-radius source one step down a chosen arm. Its uncovered tail now has one vertex and each other arm has three. The singleton slot covers the former and the remaining $r-1$ slots have radius at least one. This finishes the construction and proves (1).

## Illustrations and checks

A delay bound of six and 29 vertices give capacities $24$ and $29$ at 12 and 13 rounds. Hence every one-hub tree of this size finishes in at most 13 rounds, while the square-root expression alone gives 14. The homogeneous path really needs 13. With delay bound 12 and 71 vertices the corresponding deadlines are 29 and 30.

We generated every integer arm partition for orders 2 through 24, including paths, with every $1\le W\le n$. We constructed source schedules and then simulated propagation round by round using explicit adjacency lists. All 119,317 uniform tests finished by the claimed deadline. Thirteen used supplementary slots and four used the shifted source. We also tested 1,500 larger random instances with varying delays, plus equal-arm cases through $r=29$. The shifted source is necessary for the proposed allocation rule in its exceptional case. For example four arms of length six leave four tails of two after a centered radius-four source. The four other radii are $3,2,1,0$, so the singleton cannot cover the fourth tail alone.

As a negative control, take the [Yu, Theorem 1.2](https://arxiv.org/abs/2612.24508) example consisting of a four-vertex path with two length-two pendant paths at each vertex. At $W=5$ and $t=10$ the capacity is 20. Enumerating all five radius-one centers shows that even with the five singleton slots the number covered is at most 19. Consequently, the spanning tree condition cannot simply be discarded.

Lean verifies the capacity identity for the tail count, the margin inequality (2), and the full numerical implication forcing the exception in Lemma 2. The geometric placement and covering arguments are written proofs. The result concerns a worst-case deadline, not the optimal time for every fixed weighted tree.
