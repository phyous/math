## Abstract

When random Lagrangian subspaces share prescribed intersections, which configurations keep those intersections from forming a direct sum? We determine the leading probability for every fixed simple graph with prescribed positive edge dimensions and any chosen nonedges required disjoint, once the Lagrangian dimension $D$ is at least the sum of the prescriptions minus one. This dimension threshold is sharp. The main terms come from stars and triangles, with two explicit ties at the threshold. If these local possibilities are excluded, the event is either impossible or pays a second factor $q^{-D}$. For the particular weighted count in OpenAI’s 35-vertex Sidorenko construction we obtain the sharp upper bound $O_D(q^{-D+5})$ for all $D\ge5$ on the 28 permitted pairs. On all 33 pairs it holds for $D\ge6$. The sum over supports is $(4+O_D(q^{-1}))q^{-D+5}$ on the full graph for $D\ge39$. The four leading supports are stars. A separate Lean proof gives the same upper exponent $-D+5$ for exact restricted profiles. These results concern one step in the construction. Its other dimension requirements remain.


## 1. The residual estimate

Fix $D$ and let $q$ tend to infinity through odd primes. Let $L_0,\ldots,L_{12}$ be independent uniform Lagrangians in a $2D$-dimensional symplectic space over $\mathbb F_q$. Thus each is a $D$-dimensional subspace on which the nondegenerate alternating form vanishes. For an edge $e=uv$, put $H_e=L_u\cap L_v$. For a simple graph $G$ with $m$ edges on these vertices define

$$
 B_D(G)=q^{2m}\Pr\left[
   \dim H_e=2\ \text{for all }e\in E(G),\
   \dim\sum_{e\in E(G)}H_e<2m
 \right].
$$

We call the second condition nondirectness. There is no restriction on nonedges in this definition.

The ambient graph $B$ consists of the 33 pairs covered by the 22 triples of Table 1 of OpenAI [1]. Its subgraph $A$ has the 28 pairs whose two incident faces differ in exactly one of the three cut bits. For precision, the following are edge lists in the deletion orders we will use. A character in a pair denotes one vertex, with $\mathrm A,\mathrm B,\mathrm C$ denoting 10, 11 and 12.

~~~
A
57 5B 7A 67 17 68 6C 6B 8C 8B 89 AB 4B 24
3B 49 34 29 23 03 09 3A 01 9C 1A 1C 19 13

B
02 24 23 29 03 09 01 34 49 48 4B 89 19 9C 13 1C 8C
17 1A 3A 3B 7C 6C 68 8B 67 6B 56 57 5B 5A 7A AB
~~~

**Theorem 1.** For $G\subseteq A$ and $D\ge5$, or $G\subseteq B$ and $D\ge6$,

$$
 B_D(G)=O_D(q^{-D+5}). \tag{1}
$$

For either host $X$, if $D\ge |E(X)|+6$, then

$$
 \sum_{G\subseteq X} B_D(G) = (4+O_D(q^{-1}))q^{-D+5}. \tag{2}
$$

Here the sum runs over edge subsets. In (2) one may also require zero-dimensional intersections on *every* omitted pair, even outside $X$. In particular the exponent in (1) cannot be improved even with that extra restriction.

In [1, Lemma 7.4 and (7.15)] the residual case has pair dimensions zero or two and a total gain at most $\tfrac23\sum_e\binom{\dim H_e+1}{2}=2m$. The proof there forces the extra cost $\sum_e(a_e-1/3)\binom{\dim H_e+1}{2}$ to vanish, where $a_e$ is the fraction of differing bits. This explains $A$. The display (7.15) alone need not impose this support restriction, so we also give the bound on $B$ for every even $D\ge6$. Exactness on omitted pairs and additional triple conditions can only reduce the upper bound. The lower bound establishes sharpness for the weighted pair-space estimate. It makes no assertion that all the local gains in the original argument can be attained simultaneously.

For comparison, [1, Lemma 7.6, pp.45–46] bounds the unweighted exponent by $-D+1575$ and adds up to $66$ for the gain, giving $-D+1641$. Arun [2] isolated the 28 permitted pairs and developed a sequential rank count, obtaining 189. Floration [3] introduced the reverse charges and obtained 33. Petersen [4] gave a new ordering and finite optimization at 28 in the formulation requiring the bound for all $D\ge C$. In his later sequential estimates the offsets become 24 at $D\ge28$ and 17 at $D\ge29$. A bound $R\le C d$ for a sequential remainder and positive defect $d$ is sufficient for the weighted exponent when $D\ge C$, but its best constant need not equal the optimum of the count. The distinction matters here.

Our companion Lean work [8], building on those arguments and Awasthi’s bridge [6], reaches the actual weighted count for $C=5$ on the restricted profiles. Section 9 specifies the exact statement and its relation to the proof here. In the written proof we use a spectral estimate **without requiring any dependence** on large supports relative to dimension. For the other supports a degree order adapted to the active graph and a symplectic orthogonality correction refine the sequential count. Theorem 3 then treats arbitrary graphs, weights and zero restrictions at larger dimension by classifying the spaces of relations. All counting arguments below are independent of the analytic transfer in [1].


## 2. Two facts about the graphs

Write $s(e)$ for the sum of the endpoint degrees. Both hosts have maximum degree six. Every nonempty subgraph of $A$ has an edge with $s\le7$, and every nonempty subgraph of $B$ has one with $s\le8$. Indeed, take the first present edge in the relevant deletion list. Here are the degree sums in the suffix starting at each edge, in order.

~~~
A   6 7 7 6 7 7 6 6 6 6 7 6 6 6 7 7 6 6 5 6 5 4 6 4 5 4 3 2
B   8 8 8 7 8 7 7 8 7 7 7 7 7 6 7 7 6 7 6 6 6 6 6 6 5 6 5 5 5 4 4 3 2
~~~

We will need a stronger observation for the two lowest dimensions. Whenever there is a leaf, remove a leaf edge. Otherwise choose any minimum-sum edge, with one tie rule. If the minimum equals the host bound, take the first present edge. This works because the suffix bound forces that first edge to have the minimum sum. Consider any sequence in which one either removes the chosen edge or deletes one endpoint and its incident edges. Along any such sequence, at most three **vertex deletions** occur at a minimum sum equal to the host bound in a graph with no leaf.

For $A$, only the edges at positions $2,5,15$ (starting at zero) have suffix sum seven without a leaf. For $B$, the relevant positions are $0,1,2,4,7$. A vertex deletion at position 0, the edge $02$, eliminates either position 4 or both 1 and 2. A vertex deletion at position 1, the edge $24$, eliminates either 2 or 7. These exclusions rule out every four-element subset. The rule selecting the first present edge at these steps ensures that their positions increase along the sequence.

## 3. Mixing for intersections

Let $\mathcal L$ be the finite set of Lagrangians, always with uniform probability. For $0\le j\le D$ define

$$
 p_j=\prod_{a=0}^{j-1}(q^{D-a}+1)^{-1}.
$$

This is the probability that a random Lagrangian contains a specified totally isotropic $j$-space. Indeed, the quotient of its orthogonal complement by that space is symplectic of dimension $2(D-j)$. Inductively the number of Lagrangians in dimension $2D$ is $\prod_{a=1}^{D}(q^a+1)$, by counting incidences with lines. Every line is isotropic, lies in as many Lagrangians as there are in dimension $2(D-1)$, and a $D$-space has $(q^D-1)/(q-1)$ lines. This also proves the formula in [1, Lemma 5.1] that we use below.

Denote by $\binom{a}{b}_q$ the number of $b$-spaces in an $a$-space. Choosing an ordered basis and dividing by the number of ordered bases of a $b$-space gives

$$
 \binom{a}{b}_q=\prod_{j=0}^{b-1}\frac{q^a-q^j}{q^b-q^j}
 = q^{b(a-b)}(1+O_a(q^{-1})).
$$

Use the kernel $K(L,M)=\binom{\dim(L\cap M)}{2}_q$, taken to be zero for intersections of dimension below two. It dominates the indicator of dimension exactly two. It is a positive semidefinite kernel, the sum of the outer products of the plane-containment indicators. Write $Tg(L)=\mathbb E_M K(L,M)g(M)$.

This is the plane-incidence matrix product of the symplectic dual polar graph. Levstein, Maldonado and Penazzi [9, Definition 5.2 and Lemma 5.3] give precisely this matrix at level two and decompose it into distance matrices. Their indicator filtration and the known distance eigenvalues, for example [10, Theorem 7.2], supply the underlying spectral method. We give a short derivation of the estimates with our probability normalization. The use of this spectrum here is in the subgraph recursion in §4.


**Lemma 2.** For $D\ge5$, the constant eigenvalue of $T$ is $\mu=\binom{D}{2}_q p_2=O_D(q^{-3})$. Its norm on mean-zero functions is $O_D(q^{-D-1})$.

**Proof.** For an isotropic $r$-space $W$ let $f_W(L)=\mathbf1_{\{W\subseteq L\}}$. The spans of these indicators for $r=0,1,2$ are nested, by summing over planes through a given line or lines through zero. The range of $T$ is in the last span. Put $j=\dim(L\cap W)$. Then

$$
 (Tf_W)(L)=g_r(j)=
 \sum_{\ell=0}^{j}\binom{j}{\ell}_q\binom{D-r}{2-\ell}_q
 q^{(2-\ell)(j-\ell)}p_{2+r-\ell}. \tag{3}
$$

In fact a plane $U\subseteq L$ can occur only inside $L\cap W^\perp$, a space of dimension $D-r+j$ because $L=L^\perp$. First choose $U\cap W$ of dimension $\ell$, then the image of $U$ in the quotient by $L\cap W$, then a linear map lifting that image modulo $U\cap W$. Finally the Lagrangian being averaged must contain $U+W$.

For $r=0$ this gives the asserted $\mu$. For $r=1$, modulo constants the action is scalar with eigenvalue $g_1(1)-g_1(0)$. In fact $g_1(0)=O_D(q^{-D-3})$ and $g_1(1)=O_D(q^{-D-1})$. For $r=2$, the functions $1,\binom{j}{1}_q,\mathbf1_{\{j=2\}}$ are the constant, the sum of $f_\ell$ over lines $\ell\subset W$, and $f_W$. Thus the last quotient has eigenvalue

$$
 g_2(2)-(q+1)g_2(1)+qg_2(0).
$$

The bounds from (3) at $j=0,1,2$ are respectively $O_D(q^{-2D-2})$, $O_D(q^{-2D})$ and $O_D(q^{-2D+2})$. The last eigenvalue is therefore $O_D(q^{-2D+2})$. Self-adjointness turns these quotient computations into norm bounds on the corresponding orthogonal differences. $\square$

## 4. The small-dimensional count

Let $P(G)$ be the probability that every edge has intersection dimension two, with no directness condition, and put $Z(G)=q^{2m}P(G)$. All suppressed constants below can depend on $D$ and the fixed host. For an edge $e=uv$, let $a,b$ be the endpoint degrees, $s=a+b$. An edge deletion leaves the vertices in place. A vertex deletion discards its incident edges. We have

$$
 Z(G)\ \ll_D\ q^{-1} Z(G-e)
   + q^{s-D-1} \sqrt{Z(G-u)Z(G-v)}. \tag{4}
$$

Indeed, condition on all Lagrangians except $L_u,L_v$. The constraints not involving these endpoints give an indicator $R$, and those involving just one give functions $F(L_u),J(L_v)$ taking values zero or one. Replace the last edge indicator by $K(L_u,L_v)$. Lemma 2 gives a mean term $\mu\,\mathbb E[R\,\mathbb E F\,\mathbb E J]=\mu P(G-e)$ and an error at most

$$
 O_D(q^{-D-1})\,\mathbb E[R\sqrt{\mathbb E F\,\mathbb E J}]
 \ \le\ O_D(q^{-D-1})\sqrt{P(G-v)P(G-u)}
$$

by Cauchy–Schwarz. Multiplication by $q^{2m}$ proves (4). A leaf edge needs just the first term, by the constant row sum of $K$.

We say that $z$ units are saved when $Z(G)\ll_D q^{-z}$. An empty graph saves zero. In either host we claim

$$
 Z(G)\ll_D q^{-\min(m,D-5)}. \tag{5}
$$

For $D\ge7$ induct on $m$. A leaf or the first term in (4) gives the required saving by induction. Otherwise, choose an edge with $s\le8$. We can assume $2\le a\le b$. Each vertex deletion leaves at least one edge. If $s\le6$ the explicit second-term saving $D+1-s$ already suffices. At $s=7$ one more unit suffices. At $s=8$ two units suffice and both deletions leave at least two edges. Indeed, $G$ has no leaf and the $b$ neighbors of the larger-degree endpoint each have degree at least two, so $2m\ge3b$ and $m-b\ge2$ since $b\ge4$. This proves (5) for $D\ge7$.

For $D=5$ use $A$ and for $D=6$ use $B$. Put $h=D-2$, equal to 3 or 4 respectively. Use the deletion rule of §2. A critical step means a vertex deletion at a minimum sum $D+2$ in the absence of leaves. For any state define $k$ as the maximum number of critical steps still possible from it. We have $k\le3$, and in each critical child $k$ drops by at least one. We prove a saving of at least

$$
 \min(m,h)-k. \tag{6}
$$

The empty case and the first term of (4) are immediate by induction. For the second term take $2\le a\le b$ and the minimum $s$. In this case

$$
 2m\ge ab+2b-a. \tag{7}
$$

The vertex of degree $b$ has $b$ neighbors each of degree at least $a$. The endpoint of degree $a$ has another neighbor of degree at least $b$. If already counted among the $b$ neighbors, its degree adds a further $b-a$ to the lower bound, and otherwise it adds at least as much.

At $s=D+2$, (7) gives $m-b\ge h$ for both dimensions, so the drop in $k$ pays the one-unit loss in (4). For $s\le D+1$ we use

$$
 D+1-s+\min(m-b,h)\ge \min(m,h).
$$

To see it, the possible $(a,b)$ in this range are $(2,2),(2,3),(2,4),(3,3)$, and also $(2,5),(3,4)$ at $D=6$. Formula (7) gives $m-b\ge1,2,3,3,4,4$ respectively. This proves (6). If $m<h$, no critical step is possible even later by (7), so $k=0$. If $m\ge h$, we have $h-k\ge D-5$. Thus (5) holds. In particular (1) holds whenever $D\le m+5$.

## 5. Counting by ranks for $D>m+5$

For this range order the active edges by *decreasing* sum of their degrees in $G$, breaking ties arbitrarily. We follow the basis count of [2–4]. Place two ordered basis vectors consecutively at each edge. Just before each vector is placed, let $W$ be the span of all preceding vectors and $V_u$ the span of preceding vectors incident to $u$. For a slot on $e=uv$ write

$$
 w=\dim W,\qquad v_i=\dim V_i,\qquad
 \pi=\dim(V_u\cap V_v).
$$

The slot is global if it increases $w$. This increases both endpoint ranks. Otherwise it is quiet, single or double according as it increases zero, one or two endpoint ranks. The table gives upper exponents $c$ for the number of candidate vectors and the corresponding net exponents $r$ after endpoint containment. In the single row the growing endpoint is $u$.

| Slot | $c$ | $r$ |
|---|---:|---:|
| Global | $2D-v_u-v_v+\pi$ | $\pi$ |
| Quiet | $\pi$ | $\pi$ |
| Single | $v_v$ | $-D+v_u+v_v$ |
| Double | $w$ | $-2D+w+v_u+v_v$ |

Indeed, a global vector is orthogonal to $V_u+V_v$ by local isotropy. A quiet vector is in the intersection, a single in the nongrowing space and a double in $W$. If the dimension at an endpoint increases from $j$ to $j+1$, the factor for its final Lagrangian to contain the resulting local span contributes $-D+j$, by the formula for $p_j$. Nonisotropic local spans are discarded.

More explicitly, sum over ordered plane bases satisfying the needed rank and isotropy conditions and impose containment in the independent Lagrangians. Other completions can only increase the upper bound. The type and integer rank histories used in this count have boundedly many possibilities at fixed $D$. One divides the total count by $|\mathrm{GL}_2(q)|^m\asymp q^{4m}$ because every realization with the specified exact planes supplies that many ordered bases across the histories. The factor $q^{2m}$ in $B_D$ leaves total exponent

$$
 -2m+\sum r. \tag{8}
$$

Write $n_1,n_2$ for the numbers of singles and doubles. Then $d=n_1+2n_2$ is the sum of the final local ranks minus twice the final global rank. Nondirectness forces $d\ge1$. Indeed, this rank difference is order independent and each vector contributes nonnegatively. Put a minimal nondirect subfamily first and an edge $e$ of that subfamily last within it. If some endpoint of $e$ sees only a proper subfamily among incident edges including $e$, its local rank grows by two there, whereas the global rank grows by at most one. The other endpoint grows at least as much as the global rank. Such an endpoint exists since a distinct edge cannot contain both endpoints of $e$. This is the strict part of [1, Lemma 7.5].

### 5.1. Paying for intersections

For any current edge $uv$, bound $\pi$ by the following charges on *preceding* slots.

* A global slot on $uv$ pays one.
* A single pays one if its growing endpoint is $u$ or $v$.
* A double pays one for each endpoint shared with $uv$.

To verify the bound, use $\pi=v_u+v_v-\dim(V_u+V_v)$. A preceding global slot incident to at least one of $u,v$ increases the dimension of this sum. The other slots can only increase it. Subtracting these guaranteed increases proves the charge rule.

Use the rule only for the global and quiet rows of the table. At most one global-to-own charge occurs per edge, and none occurs on an edge with a single or double slot. Let $j$ be the number of edges with such a defect. This leaves $-m-j$ from the initial $-2m$ and all global-to-own charges. We will spend at most $j$ on second-slot corrections.

Consider edge $uv$ at index $i$ starting at zero. Let $\delta$ be zero on its first slot and one on its second. Put $s=\deg_G u+\deg_G v$. For a double, add to $w+v_u+v_v$ all its outgoing charges. The prior global rank is at most $2i+\delta$. The prior local ranks together with the later charges are at most $2s-2$, since they count endpoint incidences of other slots. Thus the bill is at most

$$
 2i+2s-2+\delta. \tag{9}
$$

For a single growing at $u$, let $x=\deg_G u$ and let $y-1$ be the number of earlier edges incident to $v$. The prior rank at $u$ plus its outgoing charges is at most $2x-1$ and the prior rank at $v$ is at most $2(y-1)+\delta$. Its bill is at most

$$
 2x+2y-3+\delta. \tag{10}
$$

Across all defects the sum of these $\delta$ corrections is at most $j$. The negative rank terms in the table still have to be included.

### 5.2. Two order bounds

**Doubles.** Put $t=m-1-i$. After deleting the last $t$ edges, every remaining edge has endpoint sum at least $s-t$, by the ordering and simplicity. By §2 this is at most seven for at least one remaining edge on host $A$, or eight on host $B$. Hence

$$
 2i+2s-2\le
 \begin{cases}2m+10 & (A),\\ 2m+12 & (B).\end{cases} \tag{11}
$$

**Singles.** The $y$ neighbors of $v$ up through the current edge all have degree at least $x$, again by the ordering. Thus

$$
 m\ge xy-\binom y2,\qquad 2m\ge xy+y,\qquad m\ge x+y-1. \tag{12}
$$

The first bound counts edges incident to these neighbors, correcting possible double counting. The second adds up their degrees and the degree of $v$. The last counts edges incident to $u$ or $v$. Since $1\le x,y\le6$, these inequalities give

$$
 2x+2y-3\le m+5. \tag{13}
$$

For clarity, when $y=1$ this follows from $m\ge x$, and for $y=2$ from $m\ge 2x-1$. For $3\le y\le6$, the second inequality in (12) suffices, as $(y-4)x+16-3y\ge0$. Equality in (13) requires $(x,y,m)=(6,1,6)$ or $(1,6,6)$, so $G$ must be a six-edge star.

### 5.3. The large-dimensional conclusion

Write $z=D-m-5\ge1$. On $A$, (8)–(13) bound the exponent by

$$
 -m-z n_1-2z n_2\le -m-z=-D+5.
$$

There is a further unit of saving unless $G$ is a six-edge star, since either $d\ge2$ or there is a single and (13) applies. On $B$ the same argument replaces $2z$ by $2z-2$. This proves (1) for $z\ge2$, and gives the further unit for nonstars if $z\ge3$.

We detail the boundary refinement on $B$. At the first defective slot, the double bound can always be improved by **two** from $2m+12$ to $2m+10$, if the slot is a double. Earlier slots are all global, since a first nonglobal vector cannot be quiet. Indeed, prior to it the vectors are independent, so the only possible intersection is spanned by the first vector on the same edge, which the second cannot repeat.

We need only handle equality in (11), so $s-t=8$. In the prefix through the current edge $uv$, the endpoint degree sum at $uv$ is at least eight. Since maximum degree is six, both degrees are at least two. Among the at least six earlier edges incident to one of these endpoints, choose two disjoint edges, one meeting $u$ and one meeting $v$. This is possible because each endpoint has a nonempty set of other neighbors and the sum of the sizes of those sets is at least six.

Write $U=V_u+V_v$ just before the first defect. If the form restricted to $U$ is nonzero, its rank is at least two. The candidate double vector lies in $W\cap U^\perp$, so at least two powers of $q$ are saved there. If the form is zero on $U$, both vectors of each chosen earlier edge are orthogonal to both vectors of the other. When the later of these two edges was placed, these were extra equations from two preceding vectors outside its incident spans. All earlier vectors were independent, so already on the first slot of the later edge the two equations were independent of the ordinary equations. Count this branch with that extra restriction. The split is over boundedly many histories and enforces necessary conditions, without changing the basis normalization.

Consequently if a single occurs on a nonstar we save at least $z+1$ beyond $-m$ by (13). If there are only doubles among the defects, the first saves at least $2z\ge z+1$ and the others have nonnegative savings. These estimates prove (1) on $B$ in the remaining range and give the extra unit on every nonstar. This finishes the upper bound in Theorem 1, including the asserted gap off the stars when $D\ge |E(X)|+6$.

## 6. Four leading stars

Each host has exactly four degree-six vertices, namely $1,3,9,11$. Fix one full star and expose the central Lagrangian $L$. The six leaves are conditionally independent. For one leaf the expected number of planes it shares with $L$ is $\mu=q^{-3}(1+O_D(q^{-1}))$. The contribution to this number when the intersection has dimension at least three is $O_D(q^{-4})$. Indeed, each such plane is then in some shared three-space and

$$
 \binom{D}{3}_q p_3 \binom{3}{2}_q=O_D(q^{-6+2}).
$$

Thus exact dimension two has probability $q^{-3}(1+O_D(q^{-1}))$. Given this event the shared plane is uniform in $L$, since an invertible map of $L$ extends to a symplectic map acting by the inverse transpose on a complementary Lagrangian.

For $D\ge12$, step through six independent uniform planes inside $L$. Given a fixed $r$-space with $1\le r\le10$, the probability that the next plane meets it nontrivially is

$$
 q^{r+1-D}(1+O_D(q^{-1})).
$$

For example, count lines in the intersection by expectation, obtaining $\displaystyle\binom{r}{1}_q \binom{2}{1}_q/\binom{D}{1}_q$. The excess over the required probability is $q\binom{r}{2}_q/\binom{D}{2}_q$, of smaller order. At the first dependence the previous dimensions are $2,4,6,8,10$. The final choice dominates and the nondirectness probability is $q^{11-D}(1+O_D(q^{-1}))$. Multiplying by the six exact intersection probabilities and $q^{12}$ yields

$$
 B_D(G)=q^{5-D}(1+O_D(q^{-1})).
$$

The same leading term holds if all other intersections must be zero. The probability that some two selected planes meet nontrivially is $O_D(q^{3-D})$ before conditioning on nondirectness, negligible even relative to the dependence probability. For fixed disjoint selected planes $U,V$ in $L$, first condition their two leaf Lagrangians merely on containing the indicated planes. A common line in $U$ or $V$ costs at most $O_D(q^{3-D})$ by a union bound. All other common lines must be in $(U+V)^\perp$. There are $O_D(q^{2D-5})$ candidates, each costing $O_D(q^{-2D+4})$ by independence and $p_3/p_2$. Conditioning further on exact intersections with $L$ changes these bounds by at most a constant factor, since in the symplectic quotient by a selected plane the probability of an extra shared line is $O_D(q^{-1})$ by the same line count. Every pair involving an unexposed independent vertex also meets nontrivially with probability $O_D(q^{-1})$. A union bound proves the claim uniformly for the chosen disjoint planes. Adding the four stars and the upper bounds on other supports proves (2).

## 7. Arbitrary graphs and prescribed dimensions

The four stars in Theorem 1 raise a question about the geometry of the count. Does one large star always control the answer? A triangle has a different way of creating a dependence. Its three intersection spaces can all acquire the same line. For two-dimensional intersections this is more likely than a dependence at a two-edge star. The next result distinguishes these mechanisms and identifies when both disappear.

Let $G=(V,E)$ now be any fixed finite simple undirected graph with at least two edges. Fix positive integers $h_e$ on its edges, and a set $Z$ of unordered nonedges. Put
$$
 T=\sum_{e\in E}h_e,\qquad \rho=\sum_{e\in E}\binom{h_e+1}{2}.
$$
Choose independent uniform Lagrangians as in §1. Let $P$ be the probability of all three requirements

* $\dim(L_u\cap L_v)=h_{uv}$ on $E$,
* $L_u\cap L_v=0$ on $Z$,
* the sum of the edge intersection spaces is not direct.

Pairs outside $E\cup Z$ have no constraint. Use the following list of edge sets, each counted once in the labeled graph.

1. All the edges incident to any one vertex of degree at least three.
2. Both edges incident to a vertex of degree two, if the pair of its two neighbors is outside $E\cup Z$.
3. The three edges of any triangle.

The weight of a set is the sum of its prescribed dimensions. A pair *covers* $E$ if every edge of $E$ touches at least one vertex of that pair.

**Theorem 3.** Let $D\ge T-1$. For fixed $G,h,Z,D$, as $q$ tends to infinity through odd primes, the following hold.

* If the list is nonempty, let $W$ be its largest weight and $N$ the number of sets of weight $W$. Then
$$
 P=(N+\eta+O(q^{-1}))q^{-\rho-D+W-1}. \tag{14}
$$
Here $\eta=1$ if $D=T-1$, every $h_e$ equals one, and deleting isolated vertices leaves either $K_4$ or a four-cycle with neither diagonal in $Z$. In all other cases $\eta=0$.
* If the list is empty and some pair in $E\cup Z$ covers $E$, then $P=0$.
* In all remaining cases
$$
 P=(1+O(q^{-1}))q^{-\rho-2D+T-1}. \tag{15}
$$

The constants in the error terms can depend on all the fixed data. There is no assertion for graphs or labels growing with $q$. Each vertex gets its own independent Lagrangian. Edge labels are prescribed on unordered pairs, with no orientation choices and no quotient by graph automorphisms. For example a triangle with three prescribed planes has $\rho=9$ and $W=6$. Its probability is asymptotic to $q^{-D-4}$. A two-edge star of planes has probability asymptotic to $q^{-D-3}$ with its leaf pair free and probability zero when that pair must be disjoint. After multiplying by $q^{2|E|}$ the triangle contributes order $q^{2-D}$ and the unrestricted two-edge star order $q^{1-D}$.

For the isolated triangle the exponent and coefficient already follow from [1, Proposition 5.3, (5.18), (5.21)–(5.24), (5.29)–(5.31)]. Take common dimension one, use the product counts for the chosen spaces and sum over all transverse completions. The latter have probability $1-O(q^{-1})$. Larger common dimensions contribute lower powers here. The unrestricted star alone also follows by conditioning on the center as in §6. The issue in Theorem 3 is how these cases interact with other active edges, other possible dependencies and arbitrary pair exclusions.

### 7.1. The cost of a specified space of relations

Take abstract coordinate spaces $F_e$ of dimensions $h_e$ and set
$$
 F=\bigoplus_e F_e,\qquad F_v=\bigoplus_{e\ni v}F_e .
$$
For an actual family with the prescribed dimensions, choose an ordered basis in each edge intersection. This gives a map from $F$ to the ambient symplectic space by taking standard vectors to these basis vectors. Write $R$ for its kernel, $U=F/R$, $U_v$ for the image of $F_v$, $k=\dim U$ and $k_v=\dim U_v$. Define
$$
 r=\dim R,\qquad r_v=\dim(R\cap F_v),\qquad
 d=\sum_v k_v-2k=2r-\sum_v r_v .
$$
For a nondirect family $d\ge1$ by the minimal-subfamily argument of §5, which works for arbitrary edge dimensions. Call $R$ admissible if $R\cap F_e=0$ for every edge and
$$
 R\cap (F_u+F_v)=(R\cap F_u)+(R\cap F_v)
 \qquad (uv\in E\cup Z). \tag{16}
$$
These are necessary conditions. Indeed $U_u\cap U_v$ must be precisely the image of $F_{uv}$, with $F_{uv}=0$ on a nonedge. The excess over that image has dimension
$\dim(R\cap(F_u+F_v))-r_u-r_v$, by the dimension formula and injectivity on $F_{uv}$.

For a *fixed nonzero* admissible $R$ define
$$
 b=\dim\sum_{v\in V}\bigwedge\nolimits^2 U_v
 \quad\text{in }\bigwedge\nolimits^2 U.
$$
The contribution of this $R$ to the probability, counting bases and then dividing by their multiplicity, is
$$
 (1+O(q^{-1}))
 q^{-Dd+\sum_v\binom{k_v}{2}-b-\sum_e h_e^2}. \tag{17}
$$
The error is uniform over $R$ at the fixed parameters. To see this, the pullback alternating form on $U$ must vanish on every $U_v$. This allows $q^{\binom{k}{2}-b}$ forms, including degenerate ones. For any given form the number of embeddings into the ambient space that induce it is
$$
 q^{2Dk-\binom{k}{2}}(1+O(q^{-1})).
$$
After $j$ independent basis images have been placed, their pairings with the next image impose $j$ independent linear equations, leaving $q^{2D-j}$ choices. At most $q^j$ of these lie in the previous span. Here $j<k\le T-1\le D$ since $R\ne0$.

Containment of all the resulting $U_v$ by the corresponding Lagrangians costs $\prod_v p_{k_v}$ by §3. Conditional on containment, each required intersection is exact with probability $1-O(q^{-1})$. For one pair, reduce symplectically by $U_u\cap U_v$ of dimension $j$, that is, pass to its orthogonal complement modulo the intersection. We have two disjoint prescribed isotropic spaces of dimensions $a,b'$ with $a+b'\le k-j\le D'=D-j$. Their Lagrangian extensions remain conditionally independent and uniform. A common line in the first prescribed space costs at most $O(q^{a-1-D'+b'})$ by a union bound and containment of one more dimension by the second extension. The same holds with roles reversed. Other common lines lie in the orthogonal complement of the two spaces, giving at most $O(q^{2D'-a-b'-1})$ possibilities and costing $O(q^{-2D'+a+b'})$ per line. Empty classes contribute zero. Take a union bound over the fixed pairs. Finally divide by $\prod_e|\mathrm{GL}_{h_e}(q)|=q^{\sum_e h_e^2}(1+O(q^{-1}))$. This proves (17). Although different bases may give different kernels, each family has exactly that many basis choices in total.

### 7.2. A first relation at a vertex

Suppose $R$ has a nonzero vector in some $F_v$. Choose one with minimal edge support there. The support of a vector is the set of its nonzero edge coordinates. There are at least two by injectivity. If there are at least three, let $R_0$ be the line of this relation. It satisfies (16) since any pair covering its support contains the center $v$. If there are just two, say $vx,vy$, their images share a line. The pair $xy$ cannot belong to $Z$. When it is free the same choice of $R_0$ works. When $xy\in E$ the image of $F_{xy}$ must also contain the shared line by (16). In that case take $R_0$ generated by the differences of three nonzero vectors, one in each triangle coordinate space, whose images coincide on that line.

In the triangle case $R_0$ satisfies (16) for every pair. For a pair of triangle vertices the two local relations span $R_0$. Any other pair contains at most one triangle vertex, so a relation it covers belongs to a single incident space. All three local relation dimensions are one, so $d=4-3=1$. In the star case $d=2-1=1$. Thus every local dependence contains an admissible kernel of defect one. This step uses actual intersection constraints. A two-edge star with its leaves joined by an active edge gives a triangle mechanism, not an additional two-edge term.

For a fixed allowable star support or triangle $S$, the number of the corresponding kernels is
$$
 \frac{\prod_{e\in S}(q^{h_e}-1)}{q-1}. \tag{18}
$$
For a star this counts nonzero relations up to common scaling. For a triangle choose three nonzero vectors and identify their images. The kernel determines the three coordinate lines by projection. On those lines it specifies the identifications in the quotient, leaving exactly the choice of a single nonzero common image. Thus simultaneous scaling is again the only multiplicity.

For $R=R_0$ we have
$$
                 \sum_v\binom{k_v}{2}-b=\sum_e\binom{h_e}{2}. \tag{19}
$$
For a triangle choose the common line as one coordinate and keep all other coordinates distinct. The spaces $U_v$ are coordinate spaces. A wedge of two distinct basis vectors is duplicated precisely when both belong to the same edge space, and no such wedge is triplicated. This proves (19).

For a star centered at $v$, decompose $U$ into $U_v$ and the separate coordinate spaces of edges away from $v$. At $i\ne v$ the part inside $U_v$ is the image of $F_{iv}$. Its internal wedges have already been counted at $v$. Among the wedges using only edges away from $v$, only internal edge wedges are duplicated. For mixed wedges with a fixed edge $ij$ away from $v$, the only possible overlap comes from the intersection in $U_v$ of the images of $F_{iv}$ and $F_{jv}$. These are disjoint. Otherwise the relation is supported on those two edges, forbidden by $ij\in E$. Different $ij$ give separate mixed summands. This proves (19) for stars too.

Write $h(S)=\sum_{e\in S}h_e$. Substituting (18) and (19) into (17), support $S$ contributes
$$
           (1+O(q^{-1}))q^{-\rho-D+h(S)-1}.
$$
A proper substar has smaller weight than the full star whenever the latter has degree at least three. The maximizing local supports are therefore exactly the maximum-weight sets in the list. Their kernels are distinct even when the sets share edges.

### 7.3. Further relations after a local one

We bound all strict extensions of any chosen $R_0$ together, keeping the minimality above. Work with ordered bases, as in §5, counting each basis with some local relation at least once by summing over choices of $R_0$. For fixed $R_0$ make a fixed invertible coordinate change in each block so that its distinguished vector, when present, is the first slot in that block. This is a bijection on the basis tuples. Place only those distinguished slots as a prefix.

In a star the first $|S|-1$ placements are global by minimality. Each has $\pi=0$, since it meets an untouched leaf. The last vector is fixed by the relation and grows a previously untouched leaf, for a net exponent $-D$. For a triangle place the three equal vectors. The first is global with $\pi=0$, the second is fixed and grows an untouched endpoint, and the last is fixed and quiet. Again the net exponent is $-D$. The rank relations on the prefix are exactly $R_0$ on those coordinates. By (16) the earlier incident spans intersect on every edge precisely in the span of its own earlier slots. A further global vector preserves this property, so the first nonglobal placement after the prefix cannot be quiet. It must occur if $R$ strictly contains $R_0$.

For the remaining slots use the table of §5 with $\pi$ written into **every** row. The single exponent becomes $\pi+\dim(V_u+V_v)-D$ and the double becomes $\pi+w+\dim(V_u+V_v)-2D$. Pay for each $\pi$ by §5.1 starting from the exact prefix intersections. The initial contributions from slots of the prefix on their own edges, together with global-to-own charges after the prefix, sum to at most $\sum_e\binom{h_e}{2}$. These charges and the division by basis multiplicities thus cost at most $-\rho$ in total exponent.

At a slot with $i$ earlier slots, the prefix relation ensures $w\le i-1$, hence also $\dim(V_u+V_v)\le i-1$. At most $T-1-i$ slots remain after it. Including outgoing charges a single therefore adds at most
$$
              (i-1)-D+(T-1-i)=T-2-D\le-1, \tag{20}
$$
and a double at most twice this. There are boundedly many rank histories for fixed parameters. Thus the count of strict extensions, for each fixed $R_0$ and after basis division, is $O(q^{-\rho-D-1})$. Summing (18) gives at most the error in (14).

### 7.4. Relations with no local component

Now $r_v=0$ for every vertex, so $d=2r$. By (16), each nonzero $z\in R$ has support $S$ covered by no pair in $E\cup Z$. Conversely every such support gives admissible lines $\langle z\rangle$, counted by (18). For one of these lines, let $c$ be the number of connected components of the graph with vertex set $S$ in which edges of $G$ are adjacent exactly when disjoint. This graph has no isolated vertices. In fact **every** edge of $G$ has a disjoint partner in $S$, because its endpoints do not cover $S$.

Before quotienting, $\sum_v\bigwedge^2 F_v$ is spanned by the coordinate wedges of slots on equal or incident edges. Only internal edge wedges are counted twice. Quotient by $\langle z\rangle$ decreases the dimension of this wedge sum by $c-1$. Indeed its intersection with the quotient kernel on exterior squares consists of those $z\wedge w$ for which
$$
                     z_e\otimes w_f=w_e\otimes z_f
$$
on all disjoint edge pairs. A disjoint partner in $S$ forces $w$ to vanish off $S$. On $S$ the vectors $w_e$ are scalar multiples of $z_e$, with one freely chosen scalar per component. The map $w\mapsto z\wedge w$ then has a one-dimensional kernel. Since the local ranks stay unchanged, the left side of (19) increases by $c-1$. Thus the total contribution of these lines on support $S$ is
$$
 (1+O(q^{-1}))q^{-\rho-2D+h(S)-1+c-1}. \tag{21}
$$

Any extension by $t\ge1$ further dimensions while keeping all $r_v=0$ has defect $2+2t$. There are $O(q^{t(T-1-t)})$ such subspaces through each line. The dimension $b$ can decrease by at most
$\binom{T-1}{2}-\binom{T-1-t}{2}=t(T-1)-\binom{t+1}{2}$, the full kernel dimension of the new exterior quotient. Hence even counting extensions with multiplicity, the change to the exponent in (21) is at most
$$
 2t(T-1-D)-t^2-\binom{t+1}{2}\le-2 .
$$

If the list in Theorem 3 is empty, there can be no local component by §7.2. The maximum degree is at most two, there are no triangles, and the endpoints of each two-edge path form a pair in $Z$. Any two distinct incident edges in $S$ have a common disjoint partner there. Indeed the pair of their outer endpoints cannot cover $S$, and an edge avoiding those endpoints must also avoid the common endpoint since it has degree two. Therefore $c=1$. If a constrained pair covers $E$ no such line is possible. Otherwise the full support is allowed and uniquely maximizes $h(S)$, giving (15).

Finally suppose the list is nonempty. The excess of the power in (21) over that in (14) equals
$$
 h(S)-T+c-W-(D-T+1).
$$
For $c=1$ this is strictly negative since $W\ge2$. For $c>1$ choose a disjoint pair in each of two components. Every edge in either pair meets both members of the other pair. Thus the pairs are distinct perfect matchings on the same four vertices and every edge of $S$ lies on these vertices. A fifth edge of $S$ forces its complementary edge to be present since it needs a disjoint partner. Consequently $S$ is a four-cycle with $c=2$ or a complete graph on four vertices with $c=3$.

In the cycle case neither diagonal lies in $E\cup Z$ because each covers $S$. Thus $W\ge2$ from the incident stars. In the complete graph case $W\ge3$. Equality of exponents requires $S=E$, $D=T-1$ and $W=c$. Since every edge lies on one of the listed stars of size $c$, this forces all dimensions one. Conversely each stated exception gives one further unit of leading coefficient by (21). This proves Theorem 3. $\square$

The dimension range is sharp for a statement covering all graphs. Take a star with $T\ge3$ edges of dimension one and $D=T-2$, leaving other pairs free. The intersection conditions alone have probability $O(q^{-T})$ by independence given the center and the expected number of common lines. Extending (14) would instead predict order $q^{-T+1}$.


### 7.5. Consequence for other hosts

For any fixed simple host $X$ of maximum degree $\Delta\ge3$, let $a$ be the number of vertices of that degree, and let $t$ count triangles. For $D\ge2|E(X)|-1$,
$$
 \sum_{G\subseteq X}B_D(G)
   =\big(a+\mathbf1_{\{\Delta=3\}}t+O(q^{-1})\big)q^{-D+\Delta-1}. \tag{22}
$$
One may impose any zero-intersection conditions on omitted pairs. Indeed with $m$ active planes and a largest listed set of $s$ edges, the exponent from (14) after weighting is
$-D+(s-1)-(m-s)$.
Equality at $-D+\Delta-1$ requires $m=s=\Delta$. The whole support is then a full star at a maximum-degree vertex or a triangle when $\Delta=3$. Each gives coefficient one. The second branch (15) has exponent $-2D+m-1$ after weighting, strictly smaller. Supports of size below two cannot contribute. The dimension threshold here is sufficient for each *individual* support estimate. Sections 2–6 give better thresholds on the two original hosts by bounding the subleading terms together.

In a triangle-free graph of maximum degree two the choice of omitted-pair restrictions can change even the coefficient of $D$ in the exponent. For example, take a path of five edges, all prescribed dimensions two. With no additional constraints the four two-edge stars give $P\sim4q^{-D-12}$. With all other pairs transverse, no two vertices cover its five edges, so $P\sim q^{-2D-6}$. This comparison concerns the prescribed support, before applying the gain.


## 8. Scope

The number 5 is the least possible constant in the uniform residual estimate for the specified model, even when $D$ is restricted to even integers. The two branches of the proof serve different purposes. Bound (5) works for the whole intersection event but cannot supply $q^{-D+5}$ on small fixed stars as $D$ grows. The ordered vector count can fail to give decay at small $D$ without the incidence estimate. The lower bound uses neither an independence heuristic for incident pairs nor a choice of orientations of the 22 faces.

This changes the nondirect estimate in [1, §7.4]. The earlier profile reductions in [1], particularly the large-dimension hypothesis in Lemma 7.4, remain necessary for applying that proof. We have not bounded their thresholds, proved the full Sidorenko construction at $D=6$, or established the attainability of a signed gain in any individual orbit count. Smaller graphs from other constructions answer a different question.

## 9. Reproduction and verification boundaries

Run the supplied Python script with Python 3.11 or later. It reconstructs the two hosts from the original 22 face and bit rows, checks the critical-step argument by allowing arbitrary skipped edges, and checks the arithmetic of the degree inequalities. A second test constructs all 1,120 Lagrangians in $\mathbb F_3^6$ from orthogonal projective points, without using (3) to generate them. It evaluates the kernel on each zero-, one- and two-space indicator at every Lagrangian. This small example lies below the theorem's range and tests the incidence identity, taking impossible dimensions to have zero probability.

A larger-dimension test evaluates exact probabilities for the star. The exact one-leaf probability is $\displaystyle\binom{D}{2}_q q^{(D-2)(D-1)/2}/\prod_{j=1}^{D}(q^j+1)$, by passing to the quotient by the selected plane. A complementary Lagrangian there is the graph of a symmetric matrix relative to a fixed complementary pair, which gives the power of $q$. The number of planes disjoint from a given $r$-space is $q^{2r}\binom{D-r}{2}_q$, by projecting and lifting. The script computes the scaled probability by these formulas for $D$ up to 50. It also computes (8) from explicit one-relation rank functions. These include examples where omitting the orthogonality check loses the exponent in the larger host. These rank tests do not presume all the chosen relations are equally likely in the symplectic model.

The independent script `challenge.py` recomputes the kernel spectrum from distance polynomials on the dual polar graph. It also checks a bound on the average critical-step loss by recursively pruning vertices and edges that cannot be present at a critical step.

The script `stress.py` checks the sharp exponent by expanding the polynomial for the difference between independent plane choices and unrestricted choices on a star. It checks finite probabilities again by inverting containment moments and tracking the dimension of the accumulated span. For a triangle, nondirectness is equivalent to positive common intersection, since any relation among the three edge spaces lies in all three Lagrangians. Common lines are counted by passage to the quotient of dimension $2D-2$. A common plane gives $q+1$ lines and requires subtraction of $q$ extra counts by a second quotient. The remaining equilateral triangle probabilities come from the distance recurrence. Finally the script enumerates subspaces of relations over three elements, computes the quotient intersection ranks and evaluates the rank of the induced alternating-form constraints by explicit exterior products. These are independent finite tests of the proposed leading terms.

An additional independent enumeration in `mixedcensus.py` tests every nonedge prescription on twelve small graphs, computing all nonzero proper kernels and isolating the exceptional lines on the four-cycle and complete graph.

The local Lean file checks the host data, the critical steps, spectral degrees, the recursive exponent estimates and the bills. The declaration `StudyLagrangians.residual` deduces the exponent from stated recurrence or charge hypotheses. For §7, `quietTriangle`, `triangleEndpoints` and `commonPartner` check the support arguments arising from (16). The declarations `allSlotCosts` and `discardedDefects` check the strict power savings in (20) and after (21). The lemmas `fourVertices` and `ties` check the matching argument and exponent equality for the two exceptions. The other new declarations include the final host calculation. The deductions of the hypotheses, incidence estimates, embedding count, classification of linear kernels and limiting statements require the written proofs.

### The separate public proof

Our [companion submission to Big O Speedrun, issue 478](https://github.com/bigospeedrun/verifier/issues/478) first proved bounds with 26 and 8. In the [new revision, Bridge/Result.lean](https://github.com/phyous/sidorenko-residual-26-lean/blob/d3b3be4066105d44c317f28481d21a0e2ec96287/Bridge/Result.lean), `SidorenkoSpansBridge.weighted_bound_5` establishes
$$
 \frac{\#\mathrm{NonDirectPairProfile}(\omega,h)}{|\mathcal L|^{13}}\ q^{2m}
 \le 2^{28}65^{56}\big((D+1)2^D\big)^{13}q^{-D+5}
 \qquad(D\ge5).
$$
Here the field may be any finite field of odd characteristic. The 33 profile values are all zero or two. Only the 28 separation-one pairs can be active. All other distinguished pairs must have dimension zero. The theorem `weighted_zero_excess` starts directly from the original condition of zero separation excess, with the same dimension and profile restrictions. The factor $q^{2m}$ comes from the formal equality $\tfrac23\sum_e\binom{h_e+1}{2}=2m$. Both theorems use OpenAI’s definitions from [Spans.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/Combinatorics/Sidorenko/Spans.lean).

For $D\ge m+6$ the formal proof orders active pairs by endpoint degree sum. On a defective slot it deducts $\pi$ from the sum of the incident ranks and then pays $\pi$ from earlier slots as in §5.1. The difference is bounded by the number of earlier slots touching either endpoint, counting each once. This absorbs the second-slot correction. For $D\le m+5$ it uses a conditional subspace moment and a bound on large overlaps. At $D=5$ with two remaining neighbors of overlap at most four, it counts just one vector for the first neighbor and two for the second. Three slots supply six powers. One pays for repetition and one for an exceptional intersection, leaving the needed four.

A [separate proof by skudo492](https://github.com/skudo492/sidorenko-residual-c5/tree/d3b3faa9e1ede1a0b09d08043ff52a1ba33f20ec) states the same optimum for the supported count. Its [Lean statements](https://github.com/skudo492/sidorenko-residual-c5/blob/d3b3faa9e1ede1a0b09d08043ff52a1ba33f20ec/Submission.lean) also cover all 33 pairs starting at $D=5$ and include optimality. Our written bound on all 33 starts at $D=6$. Our companion Lean proof is confined to the supported upper bound. Our [original manuscript](https://github.com/phyous/math/blob/5f7bb3448a70ea35de4fd591f05637c1dde05ae2/studies/lagrangians/paper.md) was [published](https://github.com/phyous/math/actions/runs/53161327408) at 15:50 UTC on January 1, before the 16:16 UTC commit cited for their entry. Our [Lean update to the competition](https://github.com/bigospeedrun/verifier/issues/478#issuecomment-8286320867) followed theirs.

The code includes unchanged OpenAI sources, adaptations of Petersen’s rank and sequence modules, ordering and charge arguments, and an adaptation and completion of Awasthi’s count from ranks. See the bundled notices and proof outline in [8]. The exact profile imposes zeros outside its support. Its event is contained in the one defining $B_D(G)$, so the formal upper estimate covers this restriction of Theorem 1. The less restricted event, the bound on all 33 pairs, optimality and the leading terms still require the written proofs. Local compilation and kernel checks are separate from the [competition’s review](https://bigospeedrun.com/other/sidorenko).

## References

1. OpenAI. [A counterexample to Sidorenko's conjecture](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf), September 23, 2026. Table 1, Lemmas 5.1, 7.4–7.6 and Proposition 7.7.
2. Rohan Arun. [Sidorenko, finite-template minimum and a smaller residual bound](https://github.com/rohanarun/sidorenko-template-refinements/tree/5ca68cb81cfcd7f1b32102b93e186b2b51d5e2f8), especially the proposition on the residual constant 189.
3. Floration. [The reverse rank estimate and constant 33](https://github.com/floration/bigOspeedrunning/tree/981438ee549e4568d16d54d74dbd93ab057b8207/sidorenko), rank lemma and charge table.
4. Max Petersen. [Lean proof of the residual bound at 28](https://github.com/mvp593/math/blob/fff37d4c8438430a6de13741bdc2e9604f13efe2/README.md) and [refined offsets for larger dimensions](https://github.com/mvp593/math/tree/3f309eba52c836952c365f53dd500d0b35ece628/sidorenko).
5. [Big O Speedrun, Sidorenko residual constant](https://bigospeedrun.com/other/sidorenko) and [discussion of the count and the sequential bound](https://github.com/bigospeedrun/verifier/issues/442), consulted January 1, 2027.
6. Priyam Awasthi. [Sidorenko spans bridge](https://github.com/priyam-awasthi/sidorenko-spans-bridge/tree/c326ddc2c43c13a4cdb2691b86031a6d9533a29a), a formalization project relating [4] to the cardinality statement before gains. We use no verification claims from this project.
7. For a different route to a smaller graph, see [A twelve-vertex counterexample to Sidorenko's inequality](https://hexagonmath.org/2612.02907), December 2026.
8. Philip Youssef with OpenAI Codex. [Weighted profile count at 5, source and credits](https://github.com/phyous/sidorenko-residual-26-lean/tree/d3b3be4066105d44c317f28481d21a0e2ec96287), following [the revision at 8](https://github.com/phyous/sidorenko-residual-26-lean/tree/0dec8c32e9bd968a9abd656136d9015c56ec9c9c) and [the proof at 26](https://github.com/phyous/sidorenko-residual-26-lean/tree/a2dd8fc2ef5a26b6f47f947a98707753a8d28c29). See also [the specific request for an actual cardinality estimate](https://github.com/bigospeedrun/verifier/issues/442#issuecomment-8123732825).
9. F. Levstein, C. Maldonado and D. Penazzi. [Tight frames for eigenspaces of the Laplacian on dual polar graphs](https://arxiv.org/abs/0906.0116), §§4–5, especially Definition 5.2, Lemma 5.3 and Corollary 5.5. Related published version [Lattices, frames and Norton algebras of dual polar graphs](https://doi.org/10.1090/conm/544/10745).
10. F. Ihringer and K. Metsch. [Large cliques in dual polar graphs](https://arxiv.org/abs/1510.01697), §7, Theorem 7.2 and Corollary 7.3, with the symplectic parameter $e=1$.
