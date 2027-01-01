## Abstract

The last algebraic step of a planar unit-distance argument asks for a complete grid on which transcendental edge labels cannot have constant rectangle products. A six-by-five grid is known to work. We construct field counterexamples for every smaller grid, regardless of proof method. For an arbitrary simple bipartite graph, using products around the available cycles, the exact test is whether some nonempty edge set on $v$ vertices has at least $3v-4$ edges. Thus one can omit any one pair from the six-by-five grid, but no further pair. We determine the minimum cost of surviving any prescribed number of erasures.

The underlying result computes the transcendence degree of **any subset** of labels relative to the cycle products, on each of the allowed plane and curve placements. The calculation combines the private valuations from the unit-distance proof with a matroid union familiar from satellite positioning. Only the generic plane case is needed for the lower bound. The conclusions concern the finite algebraic obstruction. They give no change in the known exponent for counting unit distances.

## 1. The finite problem

Fix a simple finite bipartite graph $G=(U,V;E)$ and an algebraically closed field $F$ of characteristic zero. A left point has coordinates $(z_i,w_i)$, a right point $(a_j,b_j)$. On $e=ij$ put
$$
 d_e=(z_i-a_j)(w_i-b_j),\qquad
 d_e=2-\lambda_e-\lambda_e^{-1}.                                  \tag{1}
$$
We take nonzero labels in $F$. These coordinates are the usual split coordinates $x+\mathrm i y,x-\mathrm i y$ for a squared distance. All field inclusions below are inside $F$.

Orient from left to right. Around a cycle take the product of labels with exponent $+1$ on forward traversals and $-1$ on backward ones. Let $C$ be the field generated over $\mathbb Q$ by these products. The challenge is to exclude a field $k$ containing the products with **each** $\lambda_e$ transcendental over $k$. If the labels are individually transcendental over $C$, we can take $k=C$. If even one is algebraic over $C$, no such $k$ works. Joint independence of all the labels over $k$ would be a much stronger requirement.

We take precisely the joint genericity conditions in the [trusted statement](https://github.com/bigospeedrun/verifier/blob/main/challenges/other-unit-distance-grid/Statement.lean), applied to the two vertex lists. Here is their mathematical content. There is a locus field $B\subset F$. A plane point supplies both coordinates as free parameters. A curve point supplies its first coordinate, and satisfies the equation for its side with coefficients in $B$. **All** free parameters on both sides together are algebraically independent over $B$. Either side may be the plane, subject to these rules.

* With a left plane and right curve, a nonzero right equation and distinct right ordinates suffice.
* With a left curve and right plane the left equation $f(z,w)$ is irreducible over $F$ of positive $w$-degree.
* For two curves both equations $f,g$ are irreducible over $F$ and have positive degrees in both coordinates. The two degrees of $f$ are equal. The right ordinates are distinct. If the curves coincide, the common curve cannot be $(z-u)(w-v)=1$ with $u,v\in B$.

There is no inclusion requirement between $B$ and $k$. In a complete grid the anchored rectangles generate $C$, since the edges touching the two base vertices form a spanning tree. In general the fundamental cycles of any spanning forest suffice, by cancelling the off-forest edges with integer exponents. On a complete grid (1) and membership of the anchored products in $k$ are exactly the equations and the relation called `Rectangular` in the statement. A label equal to zero in its totalized field convention could never be transcendental.

Call the graph **obstructing** if the exclusion holds for every allowed placement and every choice of roots in (1). Write $v(X)$ for the number of endpoints of an edge set $X$.

**Theorem 1.** The graph is obstructing if and only if
$$
             |X|\ge 3v(X)-4\quad\text{for some nonempty }X\subseteq E.   \tag{2}
$$
For every graph failing (2), one countable plane model works with any choice of roots and the corresponding cycle field. In particular the least complete grid area is **30**. The least number of pairs if the graph can be incomplete is **29**, attained only by deleting one edge of $K_{5,6}$, up to isolated vertices and isomorphism.

**Theorem 2.** Suppose that after any deletion of at most $t\ge0$ edges the remaining graph must still be obstructing, using its remaining cycles. Put
$$
                v_t=6+\lceil 2\sqrt{t+5}\rceil .
$$
The least possible initial number of pairs is $3v_t-4+t$. Equality requires exactly $v_t$ nonisolated vertices. Every simple bipartite graph of this size on that many vertices works. The first four costs, for $t=0,1,2,3$, are $29,30,34,35$.

The erasure problem is a variant. Under the [Big O Speedrun rules](https://bigospeedrun.com/other/unit-distance-grid) the score uses every cell of a complete grid. In that setting the lower bound in Theorem 1 rules out a better score. The proof here is mathematical prose, with component checks described in §7.

### Where the lower bound begins

[OpenAI, algebraic obstruction](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/build/sections/07-algebra.tex) gives the differentiation and the separate odd valuations for a generic point. [Rohan Arun](https://github.com/rohanarun/unit-distance-grid-refinement/blob/c7005415a88d4195d41fa4c7ec14665364de225f/proof.tex) combines rows in a joint system and uses a spanning tree in a determinant. He explicitly identifies $3v-4$ as the parameter count, 30 as its complete-grid floor, and nonconstant scalar motions on the $5$ by $5$ and $7$ by $4$ grids. [Max Petersen](https://github.com/bigospeedrun/verifier/issues/257) has a verified Lean proof of the upper bound 30.

A motion with a nonconstant scalar part could still have zero increment across a particular edge, making its label algebraic. A failed parameter count by itself supplies no field in which all labels are transcendental. Our lower bound will detect every such edge, choose the field, and prove that the model satisfies all the quantifiers. It makes no attempt to realize the model by the original geometric or height construction.

The matrix method has close precedents. In [conic frameworks](https://arxiv.org/abs/2207.03310) and [pseudorange rigidity](https://arxiv.org/abs/2401.05025), Cros, Prieur, Amblard and Da Rocha separate Euclidean distance constraints from clock differences. In particular Theorem 1 of the latter gives the distance–graphic matroid union by radical separation. See also [Schulze, Serocold and Theran, Theorem 4.2](https://arxiv.org/abs/1807.05376) for a different coordinated-motion union. We use the union method with the radicals of (1), additional incidence rows and a specific base field to answer a relative algebraicity question.

## 2. Independent square classes

Write $K=\mathbb Q(\text{all point coordinates})$ and $s_e=\lambda_e^{-1}-\lambda_e$. Then
$$
                   s_e^2=d_e(d_e-4)=D_e .
$$

**Lemma 3.** In each allowed placement all $D_e$ are nonzero and their square classes in $K$ are independent over $\mathbb F_2$. Consequently the squarefree products of the $s_e$, including the empty product, are linearly independent over $K$.

*Proof.* We give the details to track the precise locus assumptions. This is the private-valuation construction of OpenAI applied one left vertex at a time. Fix a row. Enlarge its coefficient field to the relative algebraic closure in $F$ of the field generated by $B$ and all coordinates outside the row point. Call the enlarged field $H$. Each second coordinate of a curve point is algebraic over $B$ and its first coordinate, since that first coordinate is transcendental over $B$. Thus the row point remains generic over $H$ on its plane or irreducible curve. For each incident edge $j$ we exhibit a valuation in that function field taking value one on $D_j$ and zero on the others in the row.

For a plane row, $(z-a_j)(w-b_j)-4$ is irreducible by primitivity and linearity in $w$. Its center distinguishes it from the other such polynomials. It divides no product of the linear factors in any $d_h$. Take its divisor.

For a curve row, first suppose the right locus differs or $\deg_w f\ge2$. The polynomial $f(a_j,w)$ has its original degree and simple roots by separability and transcendence of $a_j$. Choose a root $c$ different from $b_j$. For different loci the right point is generic off the left curve. On the same locus of degree at least two we simply take another root. At $(a_j,c)$ the function $z-a_j$ is a local parameter, and $d_j$ has a simple zero. For $h\ne j$ the right point $h$ remains generic over $B(a_j,c)$, since $c$ is algebraic over $B(a_j)$. Neither of its coordinates can match the corresponding coordinate here, by the nonconstant projections of the right locus. It cannot satisfy
$$
                    (a_h-a_j)(b_h-c)=4
$$
either. This would hold identically on its locus. The plane is impossible, and the right curve would have to equal this irreducible hyperbola. Normalizing the mixed coefficient to one would recover $a_j$ from coefficients in $B$. Thus $D_h$ is a unit at the point.

In the remaining case the common equation has bidegree $(1,1)$. Proportionality over $F$ of the two equations implies proportionality over $B$ by a coefficient ratio. Either $w=pz+q$ with $p\ne0$, or $(z-u)(w-v)=b$ with $b\ne0,1$. These parameters are in $B$ by normalizing the coefficients. On the line $d_j=p(z-a_j)^2$, so $d_j-4$ has two simple zeros. On the hyperbola use $x=z-u$ and $A_j=a_j-u$. Then
$$
 d_j=-b\frac{(x-A_j)^2}{xA_j},\qquad
 d_j-4=0\ \Longleftrightarrow\ b(y-1)^2+4y=0,\quad y=x/A_j.
$$
The discriminant is $16(1-b)$, and neither zero nor one is a root. In both cases take one simple zero of $d_j-4$. Independence of the abscissae rules out coincidences with zeros or poles for any other anchor. This also displays the exceptional common unit circle.

The constructions in each row show nonvanishing at the generic point. Terms off a chosen row are now nonzero constants over $H$. Any nonempty product would have odd valuation at the place for an edge in its support, ruling out a square even in the enlarged row field and hence in $K$. Finally, adjoining successive square roots doubles the degree each time. Indeed in the preceding multiquadratic extension a square root of a base-field element would be an eigenvector for each independent sign flip, hence a base multiple of one squarefree monomial. This would contradict square-class independence for the next root. Induction gives the stated basis. $\square$

## 3. Which labels are still free?

Fix any allowed placement. Write
$$
 \begin{split}
 r(X)&=\operatorname{trdeg}_{\mathbb Q}\mathbb Q(d_e:e\in X),\\
 g(X)&=v(X)-c(X),\\
 H(A)&=\min_{X\subseteq E}\bigl(|E\setminus X|+r(X)+g(X\cup A)\bigr),
 \end{split}                                                       \tag{3}
$$
where $c(X)$ counts connected components on the endpoints, and $v(\varnothing)=c(\varnothing)=0$. In particular the ranks of the distances can include contributions from varying locus coefficients.

**Theorem 4.** For every $A\subseteq E$ and every choice of roots,
$$
       \operatorname{trdeg}_{C} C(\lambda_e:e\in A)
                         =H(A)-H(\varnothing).                     \tag{4}
$$
Let $X_*$ be the union of the minimizing sets for $H(\varnothing)$. A label is algebraic over $C$ precisely when its two vertices lie in the same component of $X_*$. At least one label is algebraic if and only if
$$
            |X|\ge r(X)+g(X)\quad\text{for some nonempty }X.        \tag{5}
$$

*Proof.* Work in $L=K(\lambda_e:e\in E)$, a finite separable extension of $K$. Choose a basis of the space of differentials $\Omega_{K/\mathbb Q}$. Let $R$ have rows the coefficient vectors of $\mathrm d d_e$, and let $I$ be the oriented edge–vertex incidence matrix. The two row ranks on $X$ are $r(X),g(X)$ respectively. For the first, a transcendence basis selected among the distances can be extended to one for $K$, and separable algebraic dependence gives the remaining differential relations. For the second, the kernel consists of vertex functions constant on components, with isolated vertices free.

Differentiating (1) gives $\mathrm d d_e=s_e\,\mathrm d\log\lambda_e$, where $\mathrm d\log x$ denotes $\mathrm dx/x$. Consider
$$
 M=[\,R\mid \operatorname{diag}(s_e) I\,],\qquad
 M_A=\begin{bmatrix}M\\ 0\ \mid\ I_A\end{bmatrix}.                 \tag{6}
$$
In the second display the lower rows have a zero distance part. A kernel pair $(u,t)$ of $M$ describes a derivation of $L$ over $\mathbb Q$ with values on the chosen differential basis given by $u$. Its log increments on the labels are $-It$. They sum to zero around all cycles, so the derivation kills $C$. Conversely any derivation over $C$ has such increments, since one can integrate them along a spanning forest and the other edges then agree by the cycle relations. The choice of additive constants on components is immaterial.

The rank gain on passing to $M_A$ is the dimension of the image of $\ker M$ under $(u,t)\mapsto I_A t$. This is the rank of the log differentials of those labels over $C$. All labels are nonzero. By the same transcendence-basis argument in characteristic zero this gives the left side of (4).

To compute the rank, partition a selection of original rows between the distance and incidence columns. Every additional row can go only to the incidence columns. The selected rows are independent exactly when a partition exists with independent rows on both sides. Indeed a maximal-size minor for that selection expands by the column groups. Different assignments of the original rows to the incidence group carry different squarefree products of the $s_e$. Lemma 3 prevents cancellation. An independent partition permits choosing columns giving a nonzero coefficient, and conversely a nonzero determinant contains such a partition.

The [matroid union formula](https://doi.org/10.6028/jres.069B.016) in this setting gives rank
$$
 \min_{X\subseteq E,\ Y\subseteq A}
 \bigl(|E\setminus X|+|A\setminus Y|+r(X)+g(X\cup Y)\bigr).
$$
Here one takes a zero row in the first matroid and a parallel copy in the second for each extra edge. For completeness, assign each original row the two possible representative vectors $(R_e,0)$ and $(0,I_e)$ and each extra row only the second option. Among the $N$ rows let $p$ be the maximum of the size of a subfamily minus the dimension spanned by all its options. Clearly at most $N-p$ rows admit independent representatives. Add $p$ common independent dummy options in a fresh summand to each row. Now every subfamily spans at least its size. This suffices for a full independent choice by induction. If a proper nonempty subfamily is tight, solve it first and quotient by its span. All dimension inequalities persist by adjoining that subfamily before taking the quotient. Otherwise select any nonzero option in one row and quotient by its line. Strictness for every remaining nonempty subfamily gives the inequalities, and the one-row case is immediate. Removing at most $p$ dummy choices proves the formula, since the dimension of the options for $X,Y$ was $r(X)+g(X\cup Y)$.

For fixed $X$ the minimum is achieved by $Y=A$ since one new edge increases $g$ by at most one. This gives $H(A)$, proving (4).

The objective in (3) for the empty set is submodular as the sum of two ranks and a modular function. Its minimizers are closed under union and intersection. Hence $X_*$ is itself a minimizer. For a single edge $e$ the value stays unchanged on adding its copy exactly when there is a minimizer $X$ with $g(X\cup\{e\})=g(X)$. Equivalently its endpoints are already connected in $X_*$. Taking $X=\varnothing$ in the original minimization costs $|E|$. A nonempty minimizer exists exactly when some nonempty competitor costs at most this much, which is (5). $\square$

For example, on a common nonisotropic line $r(X)=g(X)$. Absorb a square root of the slope into the independent abscissae. Edge differences along a forest are independent linear forms and determine all the others, and squaring preserves transcendence degree. The first obstruction there is $K_{3,4}$ with twelve pairs, by comparing $2(v-1)$ with $\lfloor v^2/4\rfloor$ on a connected witness. That placement alone cannot determine the universal threshold.

## 4. Why the plane is decisive

For any placement the distance rank is bounded above by the rank for independent plane points. Indeed the distance Jacobian in the ambient coordinates specializes, and the chain rule maps its rows to those in $R$. Neither operation increases rank. For independent plane points equality holds. The split-to-ordinary coordinate transformation is invertible over $\mathbb Q(\mathrm i)$, and the Jacobian becomes the ordinary planar squared-distance rigidity matrix. The generic rank is unchanged by this algebraic scalar extension.

By [Laman's theorem](https://doi.org/10.1007/BF01534980) a set is independent in that matroid if and only if every nonempty edge subset on $w$ endpoints has at most $2w-3$ edges. Thus $r(X)\le2v(X)-3$ for nonempty $X$ in every allowed placement. With $g(X)\le v(X)-1$, condition (2) implies (5) throughout.

For the reverse implication suppose
$$
               |Y|\le3v(Y)-5\qquad(\varnothing\ne Y\subseteq E).   \tag{7}
$$
Work with independent plane coordinates. We prove $|X|<r(X)+g(X)$ for each nonempty $X$. It suffices to treat connected $X$, since independent coordinates make the ranks additive across disjoint vertex sets. Put $v=v(X)$ and take a maximal Laman-independent subset $J$ of $X$. Among vertex sets of size at least two take the maximal ones inducing exactly $2w-3$ edges of $J$. Write their sizes as $v_1,\ldots,v_b$.

Two such tight vertex sets intersecting in at least two vertices have tight union, by adding their counts and applying the upper bound on the intersection and union. Hence distinct maximal ones share at most one vertex. Each edge of $J$ lies in a tight pair. Each omitted edge has both endpoints in a tight set, by the sparsity violation produced when it is added. Consequently these blocks partition the edges of $X$ and
$$
                 r(X)=\sum_i(2v_i-3)\le2v-3 .
$$
Using (7) on each block gives
$$
 \begin{split}
 |X|-r(X)&\le\sum_i(v_i-2)\\
 &\le v+\tfrac32(b-1)-2b
   =v-\tfrac12(b+3)<v-1=g(X).
 \end{split}
$$
This step is needed because the distance rank of a flexible graph can be much smaller than $2v-3$.

Now take $B=\mathbb Q$, $F$ the algebraic closure of the rational function field in the two coordinates per vertex, and pick either root in (1) for each edge. Choose a square root of $-1$ in $F$. Let $k=C$. By Theorem 4 **every** label is transcendental over $k$. The selected plane coordinates have the required joint independence over $B$. All the fields can be taken countable, so the small-universe requirement is met. If desired, taking the relative algebraic closure of $C$ instead preserves every transcendence assertion. This proves the graph criterion and supplies the field countermodels.

## 5. Complete and incomplete grids

In a bipartite graph a witness with $v\ge2$ vertices requires
$$
               3v-4\le\lfloor v^2/4\rfloor .
$$
Consequently $v\ge11$ and at least 29 pairs are required. At exactly 29, the split must be five and six, and just one edge is absent. Conversely that graph meets (2) with equality. On a complete grid the prime area 29 would force a side of size one, so the minimum is 30.

More generally a complete $n$ by $m$ grid obstructs exactly when
$$
                          (n-3)(m-3)\ge5.                         \tag{8}
$$
Indeed a witness on $a,b$ vertices on the two sides has $ab\ge3(a+b)-4$, forcing both sides to be at least four. The resulting product inequality is monotone there. Conversely (8) forces both sides at least four and the whole grid is a witness. This also shows uniqueness up to transposition at area 30.

For the two near misses $K_{5,5}$ and $K_{4,7}$, the entire family of labels has relative transcendence degree exactly one in our countermodels. By (7) the empty-set minimum is $|E|$, while $H(E)=r(E)+g(E)$ by (3). The distance rank is $2v-3$, since $K_{3,3}$ is Laman-tight and each additional vertex can be attached by two edges while preserving tightness. Every label is a possible transcendence basis over the cycle field. At 29 edges in the unique witness, all labels are algebraic over that field by (3)–(5), since $r(E)+g(E)\le29$ and deleting any one pair leaves a graph satisfying (7).

## 6. Resistance to erasures

A graph survives $t$ erasures if and only if reaching (7) by deletions costs at least $t+1$. Write
$$
                   h(v)=\lfloor v^2/4\rfloor-3v+5.
$$
The smallest $v\ge2$ with $h(v)\ge t+1$ is $v_t$ in Theorem 2, by completing the square. On $v_t$ vertices split as evenly as possible there is room for $3v_t-4+t$ distinct pairs. Any graph with that many pairs on $v_t$ vertices still meets (2) after $t$ deletions, even if fewer vertices are then incident.

For the lower bound take an inclusion-maximal subset $J$ satisfying (7). Its complement has size $d\ge t+1$. Using the usual tight sets of [sparse graphs](https://arxiv.org/abs/math/0702129) as in §4, take maximal vertex sets of size at least two inducing exactly $3w-5$ edges of $J$. Tight pairs again cover $J$, and a tight set contains both ends of each omitted pair. Two maximal sets meet in at most one vertex by the same union count. Thus every deleted pair belongs to a unique block.

Keep only blocks carrying deleted pairs, with sizes $w_1,\ldots,w_b$ and numbers of deleted pairs $d_i>0$. Then
$$
 d=\sum_i d_i,\qquad d_i\le h(w_i),\qquad w_i\ge11 .
$$
No optimality of the greedy deletion procedure is needed. We use the capacity bound
$$
          h(x+y-2)\ge h(x)+h(y)\quad(x,y\ge11).
$$
Before the floors the difference is $(x-2)(y-2)/2$, and taking floors preserves the inequality. Set $w=\sum_i w_i-2(b-1)$. Iteration gives $h(w)\ge d$, hence $w\ge v_t$. Counting edges in these blocks,
$$
 \begin{split}
 |E| &\ge d+\sum_i(3w_i-5)\\
     &=d+3w-5+(b-1)\ge 3v_t-4+t .
 \end{split}
$$
Equality forces $b=1$, $w=v_t$ and no other edges. This proves Theorem 2. $\square$

The deletion cost for a particular complete grid can also be read off exactly. If (8) holds, the minimum number of deletions needed to destroy its obstruction is
$$
                       nm-3(n+m)+5.                              \tag{9}
$$
The whole-grid count forces at least this many. For sufficiency keep a spanning copy of a tight graph satisfying (7). If the smaller side is four start with $K_{4,7}$, otherwise start with $K_{5,5}$. Both satisfy (7) by (8). Add the other vertices one at a time with three incident edges to old vertices on the other side. A subset with old edges gains at most three edges per new vertex, and a star satisfies (7) directly. This attains the count.

## 7. Checks and limits

`check.py` forms the log differentials in (1) **without** the union formula. It assigns vertex potentials from a tree, takes the discrepancy on each chord, and checks the rank gained by each individual edge differential. The arithmetic is modulo $2^{31}-1$ at two choices of coordinates and roots per graph. The cases include the five maximal shapes $1\times29,2\times14,3\times9,4\times7,5\times5$ covering all smaller complete grids, every deletion of zero, one or two pairs in $K_{5,6}$, and zero or one pair in $K_{4,8}$ or the common-line $K_{3,4}$. In 1,034 instances the script makes 28,770 individual label checks.

A nonzero minor here can certify a lower rank bound in the generic model. After clearing powers of nonzero radicals, reduce each numerator to a squarefree expansion with integer polynomial coefficients. An identity in the generic model would have every coefficient zero by Lemma 3 and therefore vanish in every such specialization. A rank drop at a particular prime or choice of points cannot certify dependence. In fact an initial run at the smaller prime 10007 lost one of 28 individual increments in a two-hole example. For this reason we also check the near misses by an independent combinatorial certificate.

`challenge.py` forces the extra incidence copy of each marked edge into a spanning tree and checks Laman independence of the remaining original edges. These 168 partitions cover both near misses above, the one-hole $K_{4,8}$ and the three possible forms of a two-hole $K_{5,6}$. It also minimizes the block costs over all splits of the deletion count for $0\le t\le299$ and greedily tests (9) on small grids. Both programs use just Python's standard library.

The Lean file `formal/Gridlimit.lean` checks the rank arithmetic for tight blocks, the implication from (2) to the rank inequality given the two rank bounds, the order and area bounds, and the collapse of any list of capacitated blocks to the erasure lower bound. The field argument, the generic rigidity input and the decomposition into blocks remain written proofs. The upper-bound Lean entry on the board is a separate work.
