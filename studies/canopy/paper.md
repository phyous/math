## Abstract

We give a deterministic online Steiner tree algorithm for insertions in a known finite metric. Its cost after every arrival is at most $1.9998$ times the current optimum and its worst-case edge recourse is bounded by an absolute constant. No parameter tending to zero occurs in the recourse bound. The constant is very large.

A tree using only the arriving points has a barrier at two. Our algorithm augments such a tree with connections through other metric points, each spanning at most four terminals. The central issue is keeping enough useful connections without repeatedly rebuilding them. We measure the savings as graphic ranks on overlapping intervals of lengths. Processing nine groups of intervals in order allows a uniform bound on how long an improvement can wait. A second threshold separates the progress needed to cover competing connections from the progress needed to pay for the ones retained.

## 1. Model and scope

Let $V$ be a finite metric space, available before the first request. Initially $A=\varnothing$. At each step an adversary adds one point of $V\setminus A$ to $A$. A solution is a tree on some subset of $V$ containing $A$, with cost the sum of its metric edge lengths. A point used before it is requested can remain in use when requested. Write $M$ for the least possible current cost. Recourse counts edges in the symmetric difference of consecutive reported trees, including the edge used to serve a new request.

**Theorem 1.** There is a deterministic algorithm maintaining a tree of cost at most
$$
\frac{9999}{5000}M
$$
after every arrival, with worst-case recourse bounded by an absolute constant independent of $V$, its spread and the arrival history. The computation can be done in polynomial time for rational metric data. A batch of $r$ insertions takes $O(r)$ edits by serialization.

This is an existence result. The budget in the proof is far too large for an implementation. We do not give a sublinear update algorithm. We use the ability to examine unrequested points of $V$. For the terminal-only restriction, unit spokes from a single unrequested hub to $n$ terminals with all interterminal distances two force ratio $2-2/n$.

### The benchmark that changes

[Gu, Gupta and Kumar](https://arxiv.org/abs/1307.3757v2), Theorem 1.1, give constant competitiveness with a single swap after each insertion. [Maharjan, Bhattarai, Sharma and Kulkarni](https://arxiv.org/abs/2612.42804v2), Sections 2 and 4, reach $2+\varepsilon$ with $O(1/\varepsilon)$ swaps in the terminal-only insertion algorithm. Their Theorem 4.2 gives a lower bound of $3/2$ for three edits even when extra vertices are allowed. Their Section 3 and a [graph follow-up](https://arxiv.org/abs/2612.47091) cover more general updates. Our result concerns terminal insertions. [Raikwar and Karmakar](https://doi.org/10.1109/CANDAR60563.2023.00030), abstract, study an incremental problem where updates insert edges into the input graph. The guarantee here concerns changes of the reported tree under additions to the terminal set in a fixed metric.

One must distinguish the insertion budget for approaching two against the Steiner optimum from that for approaching one against the minimum spanning tree. The model of [Megow, Skutella, Verschae and Wiese](https://doi.org/10.1137/130917703), abstract, has the vertices of an unknown metric graph arriving successively. Gu, Gupta and Kumar describe the spanning-tree comparison on p. 2. The recourse lower bound cited in Section 1 of Maharjan et al., p. 4, is for online MST. Such a bound cannot force a diverging budget for $2+\varepsilon$ against the Steiner optimum in the known metric with arbitrary extra vertices, by Theorem 1.

We use the terminal-tree algorithm and tour counting argument of Maharjan et al., Theorem 4.1. We include their counting argument in a form that can be applied when a second procedure has its own update schedule. The static ingredient belongs to the theory of small Steiner components, notably [Borchers and Du](https://doi.org/10.1137/S0097539795281086). We prove the version we need, including control of the number of appearances of a terminal. Neither static savings alone nor the bound on the weight of the terminal tree suffices for our analysis. The procedure must keep working when the tree whose edges it is trying to save is itself changing.

## 2. Four-terminal comparisons

A *component* $D$ on a set of two to four terminals is a cheapest tree connecting those terminals, using any extra points of $V$. We always pick a fixed minimizer of minimum size, then break remaining ties by a fixed order. Write $c(D)$ for its cost. Such a tree has at most five edges. Any extra leaf can be deleted, and a degree-two extra point can be shortcut. There are at most two remaining extra points by degree counting. Thus all components can be found by bounded enumeration. Let $L(D)$ be any fixed abstract tree of links between the specified terminals, used to express that the component joins them.

**Lemma 2.** There is a list $\mathcal D$ of components such that the union of their links connects $A$, each terminal appears in at most two specified sets, and
$$
\sum_{D\in\mathcal D}c(D)\le 3M/2.
$$

**Proof.** Assume at least two terminals. Start with an optimum of minimum size. Represent it as a rooted full binary tree with one leaf for each terminal, by subdividing an edge to make a root, giving internal terminals their own zero-length leaves and resolving multiple branches with zero-length edges. Subdivision can put the root at an existing endpoint, so every tree location used as a vertex is in $V$. The total remains $M$.

For each parity choose the internal vertices at positive depths of that parity as cuts. For one such choice, send one unit from each cut down to descendant leaves, always splitting equally. Each leaf receives at most $\sum_{j\ge1}2^{-j}=1$. For a given edge the contribution from a cut at its parent is one half, because it goes to only one child. A cut $j$ generations above the parent contributes $2^{-1-j}$. Across both parity choices combined, the bound on that edge is therefore one, so for one parity the total is at most $M/2$. By integrality of bipartite assignment we can give each cut a distinct representative descendant leaf at total path cost at most $M/2$. Indeed this fractional assignment has row sums one and column sums at most one. Complete with dummy rows of zero cost and decompose the doubly stochastic matrix into permutations.

Cut the tree into pieces rooted at the root or at cut vertices. Each piece stops at actual leaves and at the next cuts, at depth at most two below its own top. It has at most four bottom vertices. Extend the bottom cuts to their representative leaves by the assigned paths, paying each extension only once. The bottom vertices, after replacement, give the specified terminals of a component. If there is only one terminal there is no link to add. A terminal appears once as itself and at most once as a representative. The links connect the terminals by induction from the lowest pieces upward. The representative of each bottom cut belongs to the already connected terminal set of the entire subtree below that cut, whether or not the representative appears in the immediately adjacent piece. Summing original edge costs and extensions proves the claim. $\square$

## 3. The base tree and its accounting

Put $u=10^{-5}$, $K=1+u$ and $r_0=10^6$. A *slot* is a chance to perform one move, with a zero-score idle slot if none is eligible. Maintain a tree $T$ on just the terminals. Attach each arrival to a nearest old terminal, leaving the first arrival alone. Then spend $r_0$ base slots. An exchange replaces a tree edge of length $D$ by a crossing edge of length $F<D/K$. Its score is $D$. Always choose a maximum score, with deterministic ties. The removed edge is a maximum on the old path between the endpoints of the new edge, since a larger one would be eligible with larger score. Thus the partition into components of edges shorter than $t$ changes only when $F<t\le D$, and there it changes by a single merger.

Fix any prefix ending with at least two terminals. Unless a time is indicated, quantities refer to its end. Write $b=w(T)$ and let $P$ be a cyclic tour on the terminals obtained by doubling and shortcutting an optimum, so $w(P)\le 2M$. For a tree or tour $Q$, let $N_Q(t)$ count edges of length at least $t$, with repetitions for a tour. Define
$$
G_x(T)=\sum_{j\ge0}N_T(K^j x),\qquad
A_x=\sum_{j\ge0}N_P(K^{j-1}x),\qquad x>0.
$$
Each exchange reduces $G_x$ by the number $e_x$ of levels $z=K^j x$, $j\ge0$, in $(F,D]$. For an exchange of score at least $x$ this is at least one, by considering the largest level at most $D$.

**Lemma 3 (tour accounting).** Start a suffix at initialization or just before **any** base slot of score below $x$. Let $L$ count arrivals in the suffix and let $B_x$ be the initial value of $G_x$ plus all its increments from attaching those arrivals. With $C=300000$,
$$
B_x=G_x(T)+\sum_{\text{suffix exchanges}}e_x
\ \le\ A_x+C L. \tag{1}
$$
In particular
$$
b\le 2KM,\qquad \int_0^\infty A_x\,dx\le 300000 M. \tag{2}
$$

**Proof.** For a level $z=K^j x$, label the starting vertices by their components under edges shorter than $z$. Differently labeled terminals have distance at least $z/K$, since otherwise some edge on their path of length at least $z$ would admit an exchange, contrary to the slot score. Give a fresh label to each suffix arrival attached at length at least $z$ and to the first arrival if starting empty. The separation persists among marked vertices by nearest attachment. The number of labels minus one equals the starting tail count at $z$ plus its attachment increments.

Between consecutive marked vertices around $P$, at least this many gaps have unlike labels. Each such gap either contains a tour edge of length at least $z/K$ or has total length at least $z/K$ entirely in shorter edges. In the latter case there is an unmarked vertex in the interior and all edges of the gap touch a suffix arrival. Give an edge of length $\ell$ in this gap charge $K\ell/z$. The gap pays at least one. Gaps are edge-disjoint at a fixed level and over levels with $z>K\ell$ the charge per occurrence sums to at most $K/(K-1)$. There are at most $2L$ such occurrences. This proves (1), including the equality by telescoping.

If the suffix begins just before the **last** subthreshold base slot, or at initialization if none exists, the $r_0 L$ later base slots following suffix arrivals each pay at least one. Since $r_0>C$, this yields $G_x(T)\le A_x$. Integration gives
$$
\frac K{K-1}b\le\int_0^\infty A_x\,dx=\frac{K^2}{K-1}w(P),
$$
as required. $\square$

## 4. Choosing extra connections

### Measuring their value

At length $t>0$, contract all edges of $T$ shorter than $t$. For a set of links $Z$, let $\rho_t(Z)$ be the number of mergers of contracted vertices caused by adding $Z$. Write
$$
\rho_t(Z\mid Y)=\rho_t(Z\cup Y)-\rho_t(Y).
$$
This is the rank of $Z$ after also contracting $Y$. As a function of $Z$ it is monotone and submodular. Indeed a single link contributes one if it joins different classes and zero otherwise, so further contractions can only decrease the contribution. In particular the marginal of any collection decreases under enlargement of $Y$, and a change by one link in $Y$ changes the marginal by at most one. These facts also hold with sets of components as arguments, meaning the unions of their link sets.

For integers $i$, let
$$
s_i=2^i,\qquad \lambda=1/512,\qquad I_i=(\lambda s_i,s_i],\qquad
c_i=1+(i\bmod 9).
$$
Call $i$ a tier and $c_i$ its color. Tiers of one color have disjoint intervals. We need only the tiers from $\min_{v\ne w} d(v,w)\le s_i\le 512\max_{v,w}d(v,w)$, together with the first dyadic value above that range if needed. Smaller tiers have zero rank and larger tiers start at or above the longest possible tree edge. The singleton metric needs no algorithm.

Each tier stores a set $S_i$ of selected components. Start with all sets empty. Put $n_i=|S_i|$, $d_i=\sum_{D\in S_i} c(D)$ and
$$
Y_i(t)=\bigcup_{\substack{c_j<c_i\\ t\in I_j}} L(S_j),\qquad
g_i=\int_{I_i}\rho_t(L(S_i)\mid Y_i(t))\,dt.
$$
For each $t$, summing over the colors counts the rank of the union of the links present at $t$ exactly once. In particular
$$
\sum_i g_i\le \int_0^\infty \rho_t\!\left(\bigcup_i L(S_i)\right)dt.
$$

The reported tree is a minimum spanning tree of the graph consisting of $T$ and the actual trees for all selected components. All these edges belong to one connected component, and we discard isolated unused points. Its cost $W$ satisfies
$$
W\le b-H,\qquad H=\sum_i(g_i-d_i). \tag{3}
$$
To see this, add the conceptual links for free to $T$. Kruskal's algorithm saves the displayed integrated rank, by counting the reduction in the number of connected components below each length threshold. Each free link connection can be realized by including its selected component once, costing at most $\sum_i d_i$ in all. Taking a minimum tree in the resulting graph gives the bound.

### How the algorithm changes the sets

Put $a=1/128$. The quantity used for local decisions is
$$
P_i=g_i-d_i-4a s_i n_i.
$$
After the base slots of every arrival process colors $c=1,\ldots,9$ in increasing order. Give color $c$ exactly $r_c$ slots, with
$$
R_c=1+r_0+\sum_{1\le j<c}r_j,\qquad r_c=10^{22}R_c. \tag{4}
$$
A move toggles one component in one tier of that color. Use only components whose specified terminals have already arrived. If the increase in $P_i$ is at least $2a s_i$ the move scores $\lambda s_i$. If the increase is at least $a s_i$ but less than $2a s_i$, it scores $\lambda s_i/2$. Below that the move is ineligible. Perform a maximum-score move across all tiers of that color, using a fixed order for ties, or idle with score zero.

Moves of one color in distinct tiers leave one another's quantities unchanged. A move can reduce the value in a later color, which is why we process the colors in order. We will bound the total effect of these changes.

The desired recourse bound already follows for the reported trees. Impose a fixed total tie order on metric edges for Kruskal's algorithm on all of $V$, so intermediate graphs can be disconnected. Adding or removing one edge changes at most two edges of the minimum spanning forest. For insertion the only possible replacement drops the last edge in the order on the old path when the endpoints were connected. Deletion follows by reversal. Counting duplicated graph edges only on the first addition and last removal gives the recourse bound
$$
2\left(1+2r_0+5\sum_{c=1}^9 r_c\right).
$$
For rational lengths all tier endpoints and ranks can be handled exactly by sorting breakpoints and using graph components. The number of tiers is polynomial in the bit length of the input, all choices of at most four specified terminals and at most two extra vertices can be enumerated, and the slot counts are constants.

## 5. Bounding the delay

Fix color $c$ and $x>0$. Start its suffix just before the last slot **of that color** scoring below $x$, or at initialization if none exists. Let $L_c(x)$ count the arrivals in the suffix and $m_c(x)$ its slots of this color scoring at least $x$. Then $L_c(x)$ is nonincreasing in $x$ and
$$
r_c L_c(x)\le m_c(x).
$$
The definition includes the possible subthreshold slot at the boundary. In this suffix, for every arrival all base and earlier-color work may affect color $c$. There are no such slots after the boundary in its own arrival, since the boundary comes in the color-$c$ block.

**Lemma 4.** The total delay of the tiers satisfies
$$
E=\sum_i R_{c_i}s_i L_{c_i}(\lambda s_i/2)\le 10^{-8} M. \tag{5}
$$

**Proof.** We first control the base exchanges in the color suffix. Its beginning need not be quiet for the base. Go back to just before the last base slot of score below $x$ preceding the beginning of the color suffix, or to initialization if there is no such slot. Apply Lemma 3 to this longer suffix. If there are $L'$ extra arrivals, their $r_0 L'$ base slots scored at least $x$, since they lie after that earlier boundary and before the color suffix. These slots contribute at least $r_0 L'$ to $B_x$. Hence
$$
B_x\le A_x+C L_c(x)+(C/r_0)B_x
\quad\Longrightarrow\quad B_x\le 2(A_x+C L_c(x)). \tag{6}
$$
This bounds $G_x$ at every time in the color suffix, as well as the total of $e_x$ over its base exchanges.

Consider the normalized sum of $P_i/s_i$ over the tiers in this color with $\lambda s_i\ge x$. At the beginning of its suffix no such tier has a move gaining at least $2a s_i$, except that the initialization case needs only the empty sets. For each selected component its individual last marginal in $g_i$ must be at least its cost plus $2a s_i$, or its removal would be eligible at the higher score. By submodularity the sum of the last marginals is at most $g_i$. Thus
$$
g_i\ge d_i+2a s_i n_i,\qquad P_i\ge-2a s_i n_i\ge -g_i.
$$
At the end we have $P_i\le g_i$. At either time $g_i/s_i\le N_T(\lambda s_i)$ for the tree at that time. Rounding each $\lambda s_i$ down to a level $K^j x$ uses distinct levels since successive endpoints of one color differ by a factor $512$. Consequently the normalized sum starts at least $-B_x$ and ends at most $B_x$.

Each of the $m_c(x)$ scored slots raises the sum by at least $a$. Any remaining slot of this color has nonnegative effect. The birth of a leaf cannot change the rank on the old vertices. An earlier-color move changes at most three links, and its interval meets at most two of the disjoint intervals of this color, so its effect has absolute value at most six. For a base exchange the only changes occur at $t\in(F,D]$, where the rank can change by at most one. If $D<x$ there is no effect on our tiers. Otherwise it affects at most $2+e_x\le 3e_x$ intervals of our color. Apart from the two possible partial intervals at the ends, each affected interval lies entirely in $(F,D]$ and has ratio $512$, so it contains its own level $K^j x$.

It follows that
$$
a m_c(x)\le 5B_x+6R_c L_c(x),\qquad
r_c L_c(x)\le 1280 A_x+(1280 C+768R_c)L_c(x).
$$
By (4) the coefficient of $L_c(x)$ on the right is at most $r_c/2$. By (2),
$$
\int_0^\infty L_c(x)\,dx\le 2560\cdot 300000 M/r_c.
$$
For $x_i=\lambda s_i/2$ the intervals $(x_i/2,x_i]$ are disjoint. Monotonicity gives
$$
\sum_{i:c_i=c}s_i L_c(x_i)\le (4/\lambda)\int_0^\infty L_c(x)\,dx.
$$
Multiplying by $R_c$ and summing over the nine colors proves (5). $\square$

## 6. Two thresholds per tier

Use $L_i=L_{c_i}(\lambda s_i/2)$, and abbreviate $s=s_i$. Define two suffixes of color $c_i$ by the lower threshold $\lambda s/2$ and the higher threshold $\lambda s$. The higher-threshold suffix starts no earlier than the lower one. In the lower suffix let $\ell_i$ count the moves of tier $i$. In the higher suffix let $m_i$ count only its tier-$i$ moves of score $\lambda s$. These $m_i$ are among the $\ell_i$ and each pays at least $2a s$.

Write
$$
X=\sum_i s_i n_i,\qquad Y=\sum_i s_i m_i.
$$
The scale-weighted numbers of selected components and of recent high-score moves are both controlled by the actual saving.

**Lemma 5.** One has
$$
H\ge 3a X+aY-3E. \tag{7}
$$
Moreover, at the start of the higher-threshold suffix of tier $i$, the number selected there is at most
$$
n_i+m_i+L_i. \tag{8}
$$

**Proof.** At the beginning of the lower suffix no eligible move of this tier exists, or we are at initialization. As in Lemma 4, summing last marginals now gives $P_i^{\rm start}\ge -a s n_i^{\rm start}$. This bound uses the fact that even the lower score is unavailable. The moves in this suffix increase $P_i$ by at least $a s(\ell_i+m_i)$ in total. Each external change costs at most $3s$ and only births, base slots and earlier-color moves can contribute. There are at most $R_{c_i}L_i$ of them. Since $n_i^{\rm start}\le n_i+\ell_i$,
$$
P_i\ge -a s n_i+a s m_i-3R_{c_i}s L_i.
$$
Adding $4a s n_i$ and summing yields (7).

For (8), all removals after the higher boundary are included in $m_i$. The boundary slot itself could remove one component at the lower score. If $L_i\ge1$ the last term covers it. If $L_i=0$ there are no external changes in the entire lower suffix. When that suffix starts at a subthreshold slot there is no eligible tier-$i$ move, so none can subsequently become eligible. When it starts at initialization with no later arrival the tier remains empty. This proves (8). $\square$

## 7. Recovering the static savings

**Lemma 6.** The base weight obeys
$$
\frac{229}{256}b\le\frac32 M+27X+3Y+15E. \tag{9}
$$

**Proof.** Order the list from Lemma 2 arbitrarily. For each component $D$ of that list let $v_D(t)$ be its marginal rank at length $t$ in the final tree, conditioning on the links of all preceding components of the list. The function is nonincreasing, takes integer values from zero to three and has integral $w_D$. Telescoping over the list gives
$$
\sum_D w_D=\int_0^\infty N_T(t)\,dt=b.
$$
Indeed the whole list connects the terminals. If $w_D>0$ assign the component to the tier with $w_D\le s_i<2w_D$. A positive marginal is at least one wherever it is nonzero, so $v_D$ vanishes above $s_i$ and we lose at most $3\lambda s_i$ by integrating only on $I_i$. Also $w_D$ is at least the minimum positive metric distance when positive and is at most three times the diameter. Thus every assigned tier is in our range. Write $\mathcal D_i$ for the list assigned to $i$.

Fix $i$. On $I_i$ the sum of the assigned marginals is at most $\rho_t(L(\mathcal D_i))$, since we may omit preceding components from other tiers in the conditioning. Compare this joint rank to the state just before the higher boundary of Section 6, denoted by the superscript $o$. First drop from the comparison list any component using a specified terminal that was then absent. There are at most $2L_i$ by Lemma 2, and their rank is at most $6L_i$. Merely attaching new leaves cannot change the rank on the old vertices. The base exchanges between these times change joint rank by at most $r_0 L_i$, since each merges at most two classes at a given length. Thus the total rank change to be covered is at most $6R_{c_i}L_i$ at each $t$.

Now condition the remaining comparison components jointly on the selected links $L(S_i^o)$ and the earlier colors $Y_i^o(t)$. We can pay once for the rank of these conditioning links and then use subadditivity of conditional rank. For a comparison component already selected, the conditional contribution is zero. Otherwise its integral is at most
$$
c(D)+6a s_i.
$$
In fact, if it exceeded this, adding the component would raise $P_i$ by more than $2a s_i$, impossible at the higher boundary. At initialization no comparison component with all its specified terminals present needs to be tested.

The rank cost of $L(S_i^o)$ is at most $3(n_i+m_i+L_i)$ by (8). For $Y_i^o(t)$ we may count the links in the final earlier selections at $t$, allowing an extra $3R_{c_i}L_i$ for intervening changes. When integrated over all $I_i$, each earlier selected component occurs on its own interval in at most eight later colors, with disjoint intervals inside each color. Its total charge is at most $24s_j$ for a component of tier $j$.

Combining the estimates gives
$$
b\le \frac32 M+(3\lambda+6a)\sum_i s_i|\mathcal D_i|
       +27X+3Y+15E.
$$
The list's scale sum is at most $2\sum_D w_D=2b$. Since $2(3\lambda+6a)=27/256$, this proves (9). $\square$

**Proof of Theorem 1.** Equations (7) and (9) imply
$$
\frac{229}{256}b\le \frac32 M+1152(H+3E)+15E,
$$
because $a=1/128$. Substituting in (3),
$$
W\le \left(1-\frac{229}{256\cdot1152}\right)b
        +\frac{3M}{2\cdot1152}
        +\left(3+\frac{15}{1152}\right)E.
$$
Using (2) and (5), the right side is less than $1.99977 M$ when $M>0$. For zero or one terminal the output has no edges. The recourse and computation bounds were proved in Section 4. $\square$

## 8. Interpretation and limits

For example, take $n$ terminals at pairwise distance two with one unrequested hub at distance one from every terminal. The base tree costs $2(n-1)$. Replacing the connections among four distinct terminals by their hub tree costs four and can release three edges of cost two. Further replacements can lose value if they join the same classes. The rank calculation measures exactly this overlap at each length. The general bound allows for overlaps, for several lengths in one component and for changes in the base tree before an available move gets a slot.

The bound improves the ratio only slightly and uses very large constants. It gives no analogous guarantee for deletions. A single deleted point might be specified by components in many tiers, and reclassifying it as unavailable need not have the bounded effect used in Lemma 4. Giving the algorithm only distances among points already requested would remove the extra locations essential even in the hub example.

## 9. Replication

Run `python3 check.py` for integer metric tests. The script checks both cut parities on all ordered full binary tree shapes with two through nine leaves under one positive integer weighting per shape, using exact subset assignment. It replays the selection algorithm with idle slots skipped and separately stresses much smaller budgets. It recomputes the available saving by a contracted minimum spanning tree, compares it with the integrated ranks, and tests the reported cost and edge changes. The smaller budgets are diagnostic only. On the unit-spoke example with two through nine arriving leaves the specified tie order gives base costs $2,4,6,8,10,12,14,16$ and reported costs $2,3,5,5,7,7,9,9$.

The accompanying Lean 4 file verifies seven arithmetic parts after expressing rational values in common integer units, including summing the quiet-state marginal estimates, extending the base suffix, combining the two progress thresholds and recovering the numerical ratio. It assumes the graph and scheduling inequalities as given in the paper. The finite checks and the formal arithmetic do not certify the full algorithm.
