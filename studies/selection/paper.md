## Abstract

For squared loss with the minimum-norm least-squares learner, let a selector choose up to $n$ original examples and give them new positive weights. We show that the sharp worst-case ratio of the resulting full-data loss to the optimum is $3-n/d$ whenever $\lceil4d/3\rceil\le n\le2d$. The result holds also for nonuniform evaluation weights. This extends the range $\lceil3d/2\rceil\le n\le2d$ of Liu and Wang and answers another part of the weighted selection question of Hanneke et al. The key steps are a decomposition of systems with no positive circuits larger than triangles, and a rounding argument that pays for simultaneous choices of triangles with a hard budget. On exceptional four-dimensional pieces we use a direct five-row construction following Zhang’s sign criterion.

## 1. The selection problem

Take finitely many examples $(x_i,y_i)$ with $x_i\in\mathbb R^d$, $y_i\in\mathbb R$ and positive evaluation weights $p_i$ summing to one. Set
$$
 L(w)=\sum_i p_i(x_i^Tw-y_i)^2,\qquad L_*=\min_w L(w).
$$
For any probability vector $q$ on the examples let $\widehat w(q)$ minimize the analogous loss with weights $q$, using the least Euclidean norm to break ties. Define
$$
 F(d,n)=\sup_{D:\,L_*>0}\ \inf_{|\operatorname{supp}q|\le n}
 \frac{L(\widehat w(q))}{L_*}.
$$
The selector knows all data and labels. The objective concerns evaluation on those same data.

**Theorem 1.** For $d\ge1$ and integer $\lceil4d/3\rceil\le n\le2d$,
$$
 F(d,n)=3-\frac nd. \tag{1}
$$
The same formula holds when evaluation is uniform. The upper bound can be approached by selections spanning the entire observed feature space.

For example, in six dimensions eight reweighted examples suffice in the infimum to keep loss within a factor $5/3$ of the optimum. For twelve dimensions and sixteen examples the same guarantee holds. We do not address efficient computation of an optimal selection or the remaining smaller budgets.

### Relation to previous work

Hanneke, Moran, Shlimovich and Yehudayoff [1, §3.1, Question 2] ask for the ratio at $d<n<2d$. Zhang [2] proves sharp small cases, gives a general simplex-block lower bound and proposes the general frontier. Liu and Wang [3, Theorems 1–2] prove the formula above when $n\ge\lceil3d/2\rceil$ and the separate result $F(5,6)=11/5$. We use the normalization, anchoring and projected-circuit variance methods of these papers. Zhang’s small cases already include $(d,n)=(3,4)$. We treat the entire additional range
$$
 \lceil4d/3\rceil\le n<\lceil3d/2\rceil .
$$
The working paper [4, §§3–4] treats one extra example when maximal circuit spans are coordinate subspaces in some basis. We build on its rank formulation and logarithmic allocation argument. Our choice must accommodate many simultaneous anchors and arbitrary arrangements of the original circuit planes. Its Fano example is a useful warning that a multi-anchor rank argument can fail in general. Our reduction removes all circuits of rank three and above before the graph argument. Even at rank two we will need a noncoordinate exception.

### Lower bound

Use the shifted coordinate pairs from [3], one example each of $(e_j,1),(e_j,3)$ for $1\le j\le d$, with equal weights. Here $e_j$ is a coordinate vector, $L_*=1$ and the optimum has every coordinate two. A lone selected response on a coordinate forces squared displacement one. Leaving both out forces displacement squared four by the tie rule. Using both can give zero. The sum of squared displacements is thus at least $2d-n$, achieved by using both rows on $n-d$ coordinates and one on each of the others. Divide by $d$ and add one to obtain (1).

## 2. An isotropic formulation

We first prove the following implication for finitely many nonzero vectors $v_i$, called roots, in dimension $d$ and strictly positive masses $\lambda_i$ with
$$
 \sum_i\lambda_i\le1,\qquad \sum_i\lambda_i v_i=0,\qquad
 \sum_i\lambda_i v_i v_i^T=I_d. \tag{2}
$$
Train on selected equations $v_i^Tz=1$ by positively weighted least squares. Write $s$ for the nonnegative integer budget beyond dimension.

**Proposition 2.** If $s\ge d/3$, we can approach squared norm at most $(1-s/d)_+$ using at most $d+s$ equations with full column rank. Here $a_+=\max(0,a)$. At $s\ge d$ we can achieve zero.

We prove this by induction on dimension. The zero-dimensional conclusion is immediate. A **positive circuit** is a minimal support of a nonzero nonnegative relation among vectors. The coefficients on it are strictly positive and its relation space has dimension one. Indeed with another independent relation one can perturb the positive coefficients until a coefficient vanishes. A circuit of rank $r$ has $r+1$ members and positively spans its linear span. Every nonnegative relation splits as a sum of positive circuits, by repeated subtraction until a coefficient vanishes. In particular every vector in (2) occurs in a circuit.

### Removing a large circuit

Take a positive circuit spanning $U$ of dimension $r$. Orthogonally project all vectors to $U^\perp$ and discard zeros. These data satisfy (2) there. A full-rank fit on the quotient lifts to the same $z\in U^\perp$ on adjoining the $r+1$ circuit rows. Indeed the selected objective's gradient at $z$ lies in $U$. At this point the circuit rows have residual $-1$. Since their positive cone is $U$, their weights can cancel this gradient. Adding a multiple of their positive relation makes every weight strictly positive. The resulting fit has full rank.

This proves exact recovery at $s\ge d$ by iteration, since there are at most $d$ circuit steps and each uses just one row beyond the dimension it removes. For $s<d$, any $r$ with $rs\ge d$ can be removed, since
$$
 \frac{s-1}{d-r}\ge\frac{s}{d}
$$
when $r<d$, and a full-dimensional circuit already solves the problem. In particular we may now assume all circuits have rank at most two. If $s/d\ge1/2$ we may even assume all have rank one. We handle the case of just lines below.

### Orthogonal components

When the vectors of (2) split between two complementary subspaces $U,W$, these are orthogonal. The two partial second moments have images contained in the respective subspaces and add to the identity. By directness they are the coordinate projections. They are symmetric, so these projections are orthogonal. The separate first moments vanish too.

If all circuits have rank one, the vectors are on independent lines. Each has both orientations and a dependence between different lines would give a larger positive circuit by choosing signs on a minimal dependence. These lines therefore give orthogonal components. On any line we can achieve zero with two rows, or squared norm at most the line's mass with one row by interpolating the largest absolute coefficient. Use pairs on the $s$ heaviest lines and single rows elsewhere. The remaining mass is at most $1-s/d$. This covers the rank-one case, including the range $s/d\ge1/2$ after the preceding reductions.

Henceforth set $p=s/d$, with $1/3\le p<1/2$.

## 3. Structure when positive circuits have rank at most two

Call a rank-two positive circuit a triangle and its span a circuit plane. Directions of its three vectors are oriented rays. We permit positive rescaling when discussing relations and spans only. In actual fits we always use the original vectors.

**Lemma 3.** Under (2) with no circuit of rank greater than two, the system splits orthogonally into:

* four-dimensional components, each positively spanned by two triangles on complementary planes, and
* a remainder with a basis in which every circuit plane is spanned by two basis vectors. A basis vector shared between such planes represents a common oriented ray of their witnessing triangles. Circuit lines outside all planes are separate coordinates.

The basis in the second part need not be orthogonal.

### Intersections

We recall the common-ray argument of [3, Lemma 19]. A minimal-support positive representation of a nonzero vector has independent support, by the same coefficient perturbation as before. If two subspaces intersect in a line, minimal positive representations of opposing vectors on that line, one on either side, form a positive circuit together. The supports are independent separately and their spans meet in exactly the given line.

For any two distinct circuit planes meeting in a line, represent both orientations of the line using each chosen triangle. The two minimal support sizes within one triangle sum to at least three, since there are no opposite rays in it. Each of the two cross-pairings sums to at most three by the rank assumption. Consequently both within-triangle sums equal three. The singleton representations have the same orientation, since otherwise a cross-pairing would have size four. Thus the intersection is a shared oriented ray, in **any** witnessing triangles. There are at most three distinct intersection lines on one plane.

### A plane with three intersection lines

Suppose $P$ meets three other circuit planes $Q_1,Q_2,Q_3$ on its three different lines. Write a triangle on $P$ as $u_1+u_2+u_3=0$, and choose the corresponding triangles on $Q_i$ in the form
$$
 u_i+x_i+y_i=0 .
$$
In the quotient by $P$ the other two rays of $Q_i$ project to opposite vectors, spanning a line $D_i$.

The three lines $D_i$ are distinct and span a plane in the quotient. Here are the details.

* If one line were independent of the other two together, decompose $\sum_i(x_i+y_i)=0$ into positive circuits. A circuit using its first ray would have to use the other ray too. They cannot by themselves give zero, and a single additional off-plane ray cannot cancel the remaining vector in $P$.
* If all three lines coincide, the four planes lie in a three-space. The $Q_i$ meet pairwise along shared rays outside $P$. If they share a common ray $w$, normalize their triangles as $u_i+a_iw+b_i=0$ with $a_i>0$ and $b_i$ a scaled root. Then $b_1+b_2+b_3+(\sum a_i)w=0$ has rank three and support four, a contradiction. Otherwise the three pairwise intersections are distinct. In the one-dimensional quotient their three shared rays would have to have pairwise opposite signs, which is impossible.

These alternatives exclude both dependence on just one line and independence in three dimensions, as well as a repeated line among two distinct lines.

A positive circuit in the six-term sum must now use exactly one off-plane ray from each $Q_i$. Indeed a pair in one $Q_i$ cannot cancel by itself, and a third ray in another quotient direction cannot help such a pair. The resulting triangle spans a plane $T$ complementary to $P$ inside the four-space
$$
 W=P+Q_1+Q_2+Q_3=P\oplus T.
$$
The three intersections of $T$ with the $Q_i$ are distinct too. Every circuit plane meeting $P$ in a line lies in $W$. To see this, replace the neighbor on that line by the proposed plane in the argument above. The other two neighbors already span $W$ together with $P$ because their quotient directions are independent. The same reasoning applies to $T$.

We next show that $W$ splits off. Project all roots outside $W$ modulo $W$. For any circuit of the projections, apply its coefficients to the original roots. If the resulting vector in $W$ is nonzero, cancel it by a minimal positive combination from the two triangles on $P,T$. The union is a positive circuit since the projected relation is unique up to scale and the added roots are independent. Its support can have at most three elements. There must therefore be two outside roots and one on $P$ or $T$. This would give a plane meeting $P$ or $T$ but leaving $W$, which was just excluded.

Thus every projected circuit lifts to a zero relation. Every real relation among the projections is a difference of nonnegative relations, by adding a large multiple of the strictly positive projected relation from (2). Consequently the span of the outside roots intersects $W$ trivially. The covariance identity implies that all roots span the ambient space, so the two spans are complementary. This proves orthogonal splitting by §2. Repeat until no plane with three intersection lines remains.

### The remaining planes are coordinate planes

For every plane choose two distinct rays from one witnessing triangle, including all its intersection rays. Start with no planes and add planes which increase the current span $U$ until all are spanned. Collect the chosen ray lines, identifying shared ones.

Each newly added plane meeting $U$ only at zero contributes two independent basis directions. If it meets $U$ in a line, use the two cross-pairings from the intersection argument, now representing both orientations in $U$ by minimal supports among previously added triangles. Since the new triangle's two support sizes sum to at least three and each cross-pairing has size at most three, one of the $U$ representations is a singleton. The line thus lies in a previously added plane. It is a chosen intersection ray on both planes and exactly one new direction is added. The collected directions are a basis of $U$.

Let $Q\subset U$ be a plane that was not added. For a root $x$ of its triangle, represent $-x$ minimally using the added triangles. The support has one or two members since adjoining $x$ forms a circuit. One member puts $x$ on an intersection ray with an added plane. For two members $a,b$, call the resulting plane $R$. If $R$ was added, again $x$ is on a chosen intersection. If $R=Q$, then $a,b$ already give two chosen intersection rays in $Q$. The only other possibility would give $R$ three distinct intersection lines, through $a,b$ with added planes and through $x$ with $Q$. This is excluded. Applying this to the triangle on $Q$ shows it uses two basis directions spanning $Q$.

Finally consider positive circuit lines lying in no plane. Their directions are independent modulo $U$. Otherwise add a maximal independent subfamily modulo $U$ and represent a root of a further line by the old triangles and both signs of the added lines. A minimal representation of its negative has size one or two. One would put it on an existing line or in an old plane, and two would put it in a triangle. This completes the proof of Lemma 3.

## 4. From a graph to a simultaneous choice of anchors

On the remainder of Lemma 3 take one vertex for each basis direction and one ordinary edge for each circuit plane. Give each isolated vertex a singleton edge, representing its positive circuit line. A choice of $t$ edges gives an anchor spanning their $a$ covered coordinates, using at most $a+t$ rows. Indeed take a triangle for each ordinary edge, using a common representative root for each shared oriented ray. We may replace a root by one positively proportional to it by changing the coefficient of the relation. For each singleton edge take an opposite pair. Summing the positive relations supplies positive weights on the union.

We need a choice with high enough coverage of every possible test circuit. We allow a distribution over choices. At the end a single outcome will suffice.

**Lemma 4.** On any such graph with $D$ vertices, for $1/3\le p\le1/2$ there are random edge choices with expected number of uncovered endpoints at most $1-p$ for every edge, counting one endpoint for a singleton. The choices can be made in groups. Each group uses at most a random integer which is a floor or ceiling of its mean budget, and the sum of mean budgets is at most $pD$.

### A fractional allocation

Give each edge a nonnegative number $x_e$ and put $d_i=\sum_{e\ni i}x_e$. Maximize
$$
 \sum_i\log a_i-\frac1p\sum_e x_e
 \quad\text{subject to}\quad 0<a_i\le1,\quad a_i\le d_i .
$$
An optimizer exists since the linear cost bounds the relevant $x_e$ and no $a_i$ can approach zero along a maximizing sequence. At optimum $a_i=\min(1,d_i)$. The multiplier conditions for this concave problem give numbers $w_i\ge0$ satisfying
$$
 \sum_{i\in e} w_i\le1/p,\quad
 \text{equality if }x_e>0,\qquad
 w_i=1/a_i\ \text{if }a_i<1,\quad w_i d_i\le1 .
$$
Indeed $w_i$ is the multiplier on $a_i\le d_i$. Together with the multiplier on $a_i\le1$ it sums to $1/a_i$, and $w_i=0$ when $d_i>1$. Strict feasibility follows by taking large positive $x_e$ and all $a_i=1/2$. In particular
$$
 \sum_e x_e=p\sum_i d_iw_i\le pD .
$$
Each $a_i\ge p$. On an ordinary edge between unsaturated vertices, $1/a_i+1/a_j\le1/p$ implies $a_i+a_j\ge4p\ge1+p$. A saturated endpoint gives the same final inequality using the other endpoint's lower bound.

### Rounding the positive support

For each isolated singleton choose its edge with probability $p$, its optimum value of $x_e$. Consider the components of the positive ordinary edges.

If a component is bipartite, regard its $x_e$ as flows from left to right. Supply the left degrees from a source and collect the right degrees at a sink. Return the total flow by one arc to the source. Round this circulation randomly, preserving the expectations of all arcs and rounding each to its floor or ceiling. For completeness, fractional arcs in a circulation with integer bounds cannot have a vertex of fractional degree one. Find an undirected cycle of fractional arcs, perturb around it in the two opposite senses to the next integer endpoint, and mix those outcomes in proportions preserving the starting flow. Recurse, with fewer fractional arcs at each step. The return arc rounds the total budget, and vertex arcs ensure each vertex is covered with probability $a_i$. A repeated edge need only be taken once. Keep the rounded total with multiplicities as the group budget, even if the realized choice uses fewer edges.

In a nonbipartite component, equality $w_i+w_j=1/p$ along positive edges and an odd cycle force $w_i=1/(2p)$ throughout. For $p<1/2$ this gives $d_i=2p$. For $p=1/2$, $w_i=1$ gives $d_i=1$ as well. The symmetric adjacency matrix with weights $x_e/(2p)$ is doubly stochastic. Its support has a permutation by Hall's condition, since a set of rows of total mass $k$ uses at least $k$ columns. Decompose the permutation into cycles, allowing a two-cycle on a single undirected edge.

For each cycle of length $\ell$, budget $\ell p$ edges, rounding up or down with this mean. For a realized count $j$, take $j$ edges covering $\min(2j,\ell)$ vertices, randomly rotating the choice. This is possible by taking consecutive disjoint pairs, with one more edge covering the final vertex if needed. The mean budget equals the fractional total over the component after summing cycles. Each vertex has coverage probability at least $p+1/3$. Indeed it is $2p$ if rounding never goes past a matching. Otherwise $\ell$ is odd, and the coverage is
$$
 \frac{\ell-1+\ell p-(\ell-1)/2}{\ell}
   = p+\frac12-\frac1{2\ell}\ge p+\frac13 .
$$

This rounding still controls **all** edges, including edges with zero $x_e$. A neighbor of a vertex in a nonbipartite component has $w_j\le1/(2p)$, hence $a_j\ge2p$. Its actual coverage is at least $p+1/3$ whether or not it too was rounded on a cycle. Thus the two coverages sum to at least $2p+2/3\ge1+p$. Other edges have the original marginals. This proves Lemma 4.

## 5. Turning coverage into a fit

### The rank estimate

Here is the projected-circuit estimate of [3, §3.2], stated for our simultaneous anchors. Work in the remainder component. For a chosen anchor with span $U$, take
$$
 \mathcal P=\{z\in U^\perp:v_i^T z\le1\text{ for all roots in the component}\}.
$$
This polytope is bounded because the roots positively span the component. Zero is interior relative to $U^\perp$. Express zero as an average of vertices with nonnegative probabilities. Each vertex interpolates $\dim U^\perp$ independent rows modulo $U$. Along with the anchor's zero relation, these rows train exactly to this vertex. The selected objective has full column rank on the component. Thus the total support is at most its dimension plus the number of chosen edges.

Fix a positive circuit $C$ with normalized relation $\beta$ and let $\rho$ be the dimension of its span after projection modulo $U$. Put $T_i=v_i^T z$. Under our vertex distribution $\mathbb E T_i=0$ and $T_i\le1$. Split the projected relation of $C$ into a probability mixture of normalized positive circuits, allowing singletons for projected zeros. For one of these with weights $\alpha$, $\sum\alpha_i T_i=0$ pointwise. Thus $T_i\ge-(1-\alpha_i)/\alpha_i$. Expanding the product of the two endpoint inequalities gives
$$
 \alpha_i \mathbb E T_i^2\le1-\alpha_i .
$$
Summing over that circuit costs at most its size minus one, hence at most $\rho$. Averaging the decomposition gives
$$
 \mathbb E\sum_{i\in C}\beta_i T_i^2\le\rho .
$$

For a triangle $\rho$ is the number of uncovered endpoints of its plane edge, since the basis directions are independent. For a line in a plane, its projected dimension is bounded by that plane's. For an isolated line the singleton edge is exact. Averaging over Lemma 4 therefore costs at most $1-p$ per normalized circuit. Decompose the original masses on the component into such relations. By (2), the mean squared norm of the fitted component is at most its mass times $1-p$.

### Four-dimensional components and a hard budget

Each four-dimensional component $W$ costs just one extra row. For clarity we give a direct proof using the sign construction of [2, Lemma F.15]. In the notation of §3, **every** root in $W$ is a strictly positive combination of four independent roots in $W$.

First consider a root on one of the three oriented rays of $P$. For instance
$$
 u_1=-u_2-u_3=x_2+y_2+x_3+y_3 .
$$
The four vectors are independent. Indeed $Q_2,Q_3$ together span $W$, since their quotient directions are independent and they contain independent rays of $P$. The same applies to each triangle ray on $T$, using the distinct intersections with the $Q_i$. A root on an opposite ray to any of these would now give a rank-four positive circuit, impossible.

For any remaining root $v$ in $W$, express $-v$ by a minimal support among the triangles on $P,T$. One term would put $v$ on a forbidden opposite ray. Two terms in the same plane would give a triangle in that plane, whose three oriented rays are already forced by its three intersections. More than two terms would give a positive circuit of rank greater than two. We are left with one term from each plane. Negating each of these two terms expresses it by a positive combination of the other two rays in its triangle. Those four generators are independent by complementarity.

Let $b$ denote the total mass in $W$ and take a root $v_0$ of maximum length there. By the trace of the component second moment, $\|v_0\|^2\ge4/b$. Write $v_0=\sum_{j=1}^4 c_j v_j$ in the form just proved, with $c_j>0$. Set
$$
 z=(1+\delta)v_0/\|v_0\|^2 .
$$
For sufficiently small $0<\delta\le1/4$, $v_0^Tz>1$ and all $v_j^Tz<1$. Indeed at $\delta=0$ equality for a generator would require $v_j=v_0$ by maximality, impossible by independence and strict positivity of all four coefficients. Train with weights $1/(v_0^Tz-1)$ and $c_j/(1-v_j^Tz)$. The relation verifies stationarity, and the generators give full rank. These five rows have squared output norm at most $25b/64<(1-p)b$. The cost of one extra row is at most $4p$.

Finally couple the deterministic four-dimensional budgets with the groups from Lemma 4. If the mean costs are $t_j$ and $S_j=\sum_{i\le j}t_i$, take one uniform $H$ on $[0,1)$ and round group $j$ to
$$
 \lfloor S_j+H\rfloor-\lfloor S_{j-1}+H\rfloor .
$$
Within each group use its original conditional distribution given that rounded count. This preserves every marginal used above. The total rounded count is at most $\lceil\sum_j t_j\rceil\le pd=s$. The orthogonal squared costs add and the total mass is at most one. Some realization therefore has excess at most $1-p$. This proves Proposition 2.

## 6. Returning to the minimum-norm learner

Restrict first to the observed feature span. If its rank is zero the output is fixed. If $L_*=0$, selecting a basis of observed rows gives exact recovery. Otherwise let $w_*$ be the full minimizer in this span, $H=\sum_i p_i x_i x_i^T$ there, and put
$$
 \xi_i=H^{-1/2}x_i,\quad
 \eta_i=(y_i-x_i^Tw_*)/\sqrt{L_*},\quad
 z=H^{1/2}(w-w_*)/\sqrt{L_*}.
$$
Then $L(w)/L_*=1+\|z\|^2$ and the weighted sums of $\xi_i\xi_i^T,\eta_i\xi_i,\eta_i^2$ are respectively $I,0,1$.

Let $A$ span the $\xi_i$ with $\eta_i=0$, and reserve a basis of those rows. On $A^\perp$ take $v_i=\operatorname{proj}_{A^\perp}\xi_i/\eta_i$ and $\lambda_i=p_i\eta_i^2$ for the remaining rows. Omit zero vectors. These satisfy (2). The dimension $D$ here is at most $d$. The surplus $s=n-d$ is still available, and $s/D\ge s/d$ if $D>0$. Apply Proposition 2. A weight on a selected equation is divided by $\eta_i^2$ on returning to the original observations.

To realize the restriction, give the reserved rows a common penalty tending to infinity. For each fixed full-rank restricted fit the combined objective has full rank. Its minimizers are bounded, since their objective at penalty at least one controls the fixed coercive objective with penalty one, and the constrained minimizer gives a uniform upper bound. Limit points satisfy the zero-residual constraints and minimize the restricted fit, hence equal its unique output. For $D=0$ the reserved rows suffice alone. The support has size at most $\dim A+D+s\le n$. Normalizing the training weights does not change the output. Full observed rank ensures the least-norm rule adds zero in unobserved directions. This proves the upper bound in Theorem 1.

## 7. Checks and limitations

The replay enumerates all 32,768 labeled graphs on six vertices, using only integer masks to check the $p=1/3$ coverage claim by a separate finite search. For 60 labeled graphs the simple search for three equally likely pairs failed. A larger mixture works on all 60. It also tests cycle budgets through dimension 64 and the shifted-pair supports through dimension nine.

A nine-vector test uses three rows of vectors $u_i,v_i,-u_i-v_i$ for $i=1,2,3$, with both $u_i$ and $v_i$ triples summing to zero in complementary planes. Exact elimination recovers six triangles. For every one-plane anchor, a uniform test triangle has mean projected rank $7/6$, too large for a rank-only proof of the required one-surplus bound on that component. On this example a five-row fit with one anchor and two interpolations has excess $4/9$. The direct sign construction also works, with excess $25/64$. We tested all 80 nonzero vectors with coordinates in $\{-1,0,1\}^4$. Only the nine original vectors could be added without creating a larger circuit. Every original vector passed the four-generator sign test. For every tested vector $a$, adding the pair $(0,1),(a,-1)$ in five dimensions created a larger circuit. These are finite checks of the reason for separating four-dimensional pieces.

Lean verifies the dimension reduction inequalities, two endpoint bounds, odd-cycle rounding, four-dimensional allocation and the scalar variance estimate. The circuit decomposition, flow rounding and statistical reduction are proved on paper. Below $n=4d/3$ the large-circuit induction and the graph budgets no longer give this proof.

## References

1. S. Hanneke, S. Moran, A. Shlimovich and A. Yehudayoff, [Open Problem: Data Selection for Regression Tasks](https://proceedings.mlr.press/v291/hanneke25e.html), COLT 2025, §3.1, Question 2.
2. G. Zhang, [Exact Risk Ratios for Weighted Data Selection in Linear Regression](https://arxiv.org/abs/2608.28007v2), 2026, Theorem 2.1 and Appendices A, F.
3. Z. Liu and H. Wang, [Weighted Data Selection: Sharp Upper-Half and Five-Dimensional Laws](https://arxiv.org/abs/2610.00101v1), 2026, Theorem 1, §3.2 and Appendix B.4.
4. [Weighted Regression Selection: Structured Bounds, Exact Certificates and Attainment of Worst-Case Data](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/weighted-regression-selection-frontier/paper.en.md), working manuscript dated November 25, 2026. See the common-coordinate result and the Fano rank-game obstruction.
