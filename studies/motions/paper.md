## Abstract

Given a compact set $A\subset\mathbb R^{2n}$, suppose that its Cartesian square has zero $(2n-1)$-dimensional Hausdorff measure. Every continuous motion of $A$ starting at the inclusion can be followed uniformly closely by a compactly supported Hamiltonian flow. This costs arbitrarily little Hofer length. The prescribed motion may pass through itself, collapse the set to a point or keep part of it fixed. One can keep the flow equal to the identity near that fixed part.

It follows that deleting any relatively closed set of this size from a ball leaves its full Gromov width. This proves the nonbarrier conjecture of Guggisberg and Ziltener, including the case where the deleted set reaches arbitrarily close to the boundary. The proof extends local Hamiltonian motions one cell at a time, tracking the values of the Hamiltonian as well as its derivatives. If only the final map needs to be an embedding on a neighborhood, the weaker condition of zero $2n$-dimensional measure of the Cartesian square suffices. This gives arbitrary squeezing for compact fractals of lower box dimension less than $n$, with no rectifiability assumption.

## 1. Small sets in a symplectic ball

A symplectic embedding preserves the standard form $\omega=\sum_{i=1}^n dq_i\wedge dp_i$. Write $B_R$ for the open Euclidean ball of radius $R$, $D=2n$ for the real dimension and $\mathcal H^a$ for Hausdorff measure. The Gromov width of an open set is the supremum of $\pi r^2$ over symplectic embeddings of $B_r$ into that set.

[Guggisberg and Ziltener, pp. 9–10](https://arxiv.org/abs/2408.17444) conjectured that the width of $B_1\setminus A$ is $\pi$ whenever $A$ is relatively closed in $B_1$ and satisfies either of the following conditions.

* $A$ is countably $(n-1)$-rectifiable.
* $A$ is countably $n$-rectifiable and $\mathcal H^{n-1}(A)=0$.

Here countable $m$-rectifiability means coverage by countably many Lipschitz images of subsets of $\mathbb R^m$, as in their Definition 4. They prove a different small-set statement in Theorem 14. Bounded, countably $n$-rectifiable sets of zero $\mathcal H^n$ measure can themselves be mapped injectively and symplectically into arbitrarily small balls. In the conjecture one must free space in a particular ball, even if the points that must move accumulate on its boundary.

There is an important four-dimensional precedent. [Sackel, Song, Varolgunes and Zhu, Theorem 1.4](https://arxiv.org/abs/2105.00586), also cited by Guggisberg and Ziltener, show that if removing a closed set in $\mathbb R^4$ permits embedding the remaining ball into a cylinder of strictly smaller capacity, the removed set has lower Minkowski dimension at least two. In particular, smaller lower Minkowski dimension obstructs such squeezing in that setting. Their conclusion concerns embedding a complement **out** into a cylinder. We construct embeddings of almost full balls **into** a complement under a condition on the Cartesian square, in arbitrary even dimension. These two size conditions and two embedding directions should be distinguished.

**Theorem 1 (nonbarrier).** Let $A\subset B_R$ be relatively closed and satisfy
$$
 \mathcal H^{D-1}(A\times A)=0 .
 \tag{1}
$$
For every $0<r<R$ there is a Hamiltonian diffeomorphism compactly supported in $B_R$, of arbitrarily small Hofer length along its generating path, taking the **closed** ball of radius $r$ into $B_R\setminus A$. Thus the width of the complement is $\pi R^2$.

Both cases of the conjecture satisfy (1). In the first the product is covered by Lipschitz images of dimension $2n-2$. In the second use
$$
 \mathcal H^a(E)=0\quad\Longrightarrow\quad
 \mathcal H^{a+b}(E\times[0,1]^b)=0
 \tag{2}
$$
for nonnegative integers $b$, then split the domains of the Lipschitz maps into bounded pieces. To prove (2), for each covering ball of radius $\delta\le1$ in $E$, use $O_b(\delta^{-b})$ cubes of side at most $\delta$ to cover the second factor. No measurability beyond the outer measure statement is needed.

More generally a bounded set with lower box dimension less than $n-\tfrac12$ satisfies (1). Indeed along a sequence of scales $\delta\downarrow0$ it can be covered by at most $\delta^{-d}$ balls of radius $\delta$ for some $d<n-\tfrac12$, and their pairwise products give the desired null covers. This also applies locally on a compact exhaustion if (1) is checked on each nested member. For $n=1$ the first case includes countable sets. The second with $\mathcal H^0(A)=0$ requires the empty set.

## 2. Approximation theorems

For a smooth time-dependent Hamiltonian $H_t$ use the convention $\omega(X_{H_t},\cdot)=dH_t$. The Hofer length is $\int_0^1(\max H_t-\min H_t)\,dt$. We obtain uniform control on the generating Hamiltonian, which is stronger than a length bound. The theorems permit additional parameters $u$ in the cube $P=[0,1]^b$, where $b=0$ denotes a single motion. Smoothness on cubes means smoothness up to the boundary with local smooth extensions.

**Theorem 2 (paths).** Let $A\subset\mathbb R^D$ be compact, $0\le b\le D-1$, and
$$
 \mathcal H^{D-1-b}(A\times A)=0 .
 \tag{3}
$$
Let $F(u,t,z)$ be continuous on $P\times[0,1]\times A$ with $F(u,0,z)=z$. Suppose $F(u,t,z)=z$ on a compact subset $C\subset A$ for every $u,t$. Given $\epsilon>0$ and an open neighborhood $U$ of the whole track, there are Hamiltonians $H_{u,t}$ depending smoothly on all variables, supported in a common compact subset of $U$, vanishing in a neighborhood of $C$, and with
$$
 \sup |H_{u,t}|<\epsilon,\qquad
 \sup_{u,t,\,z\in A}|\Phi_{u,t}(z)-F(u,t,z)|<\epsilon.
 \tag{4}
$$
Here $u,t$ range over $P,[0,1]$ and $\Phi_{u,t}$ is the Hamiltonian flow from time zero. The approximation concerns the positions of the specified points. There is no derivative bound or uniform displacement bound on the rest of space.

**Theorem 3 (endpoints).** Suppose instead that $0\le b\le D-1$ and
$$
 \mathcal H^{D-b}(A\times A)=0 .
 \tag{5}
$$
Any continuous $f:P\times A\to\mathbb R^D$ can be uniformly approximated by a smooth family of exact symplectic embeddings on a common neighborhood of $A$. Here exact means that for a primitive $\alpha$ of $\omega$, the difference of the pulled-back and original primitives is exact. The embeddings may be reached through exact local symplectic immersions approximating the straight-line homotopy to $f$. Injectivity throughout this homotopy is not asserted.

In particular, for $b=0$, any compact set of lower box dimension less than $n$ has (5). Taking $f$ constant gives an exact embedding into an arbitrarily small ball. Conversely [Swoboda and Ziltener, Theorem 1](https://arxiv.org/abs/1203.2395) give, for $n\ge2$, a compact nonsqueezable set of box dimension $n$, a smooth closed Lagrangian together with the smooth image of a sphere. Thus the lowest possible lower or upper box dimension of such a compact set is $n$. The same inference for Hausdorff dimension alone would require further argument, since a Hausdorff bound on a set need not double to an upper bound on its Cartesian square.

**Relation to earlier methods.** The displacement argument of [Guggisberg and Ziltener, Theorem 6](https://arxiv.org/abs/2408.17444) uses the smallness of the set of translation vectors producing intersections. In §§3–5 we use that idea with a time parameter and local translations in the *source*. Their proposed proof strategy for the conjecture in §1 uses folding. We instead work with small cells and extend the Hamiltonian on their boundaries after subtracting their bulk motion. [Buhovsky and Opshtein, Theorem 1](https://arxiv.org/abs/2102.00416) prove a quantitative $h$-principle connecting two specified subcritical isotropic disk embeddings by a Hamiltonian isotopy with control of ambient displacement. The approximation here allows arbitrary compact sets under (3) and arbitrary continuous targets, with a weaker endpoint requirement and direct control of the Hamiltonian's size. Our statement does not ask for exact interpolation between prescribed embeddings.

## 3. Local motions and their values

Write $s=(u,t)$. On an open neighborhood of a compact set $K$ use pairs $(g_s,h_s)$ where $g_s$ is a smooth family of local symplectic diffeomorphisms, $g_{u,0}$ is the identity, and $h_s$ is a real function on the **source** satisfying
$$
 d_z h_s(\xi)=\omega(\partial_t g_s,D_z g_s\,\xi).
 \tag{6}
$$
All germs below are on neighborhoods of the full compact parameter product, with equality after restriction to a smaller such neighborhood. We retain the functions themselves, including their additive constants. This matters on disconnected intersections.

The composition rule, immediate from (6), is
$$
 (g,h)\circ(k,l)=(g\circ k,l+h\circ k).
 \tag{7}
$$
The inverse of an embedding has function $-h\circ g^{-1}$ on its image. A translation by a smooth $v_s$ with $v_{u,0}=0$ has function $\omega(\partial_t v_s,z-c)$ for any chosen reference $c$. A pair satisfying (6) is exact at all times. Indeed, differentiating $g_s^*\alpha$ gives $d_z(h_s+\alpha_{g_s}(\partial_tg_s))$ by Cartan's formula.

We record two compactness facts.

1. If $g_s$ is injective on $K$ for every $s$, it is an embedding on a common neighborhood of $K$. Otherwise take pairs of distinct points with equal images at parameters tending to a limit and points converging to $K$. Distinct limits contradict injectivity. A common limit contradicts local invertibility of $(s,z)\mapsto(s,g_s(z))$. The same argument works with just the endpoint parameters when only those are required.
2. If the track of $K$ lies in an open ball $B$ and $g_s$ is injective on $K$ for all $s$, the pair extends near $K$ to an ambient Hamiltonian motion supported in $B$. On the image neighborhood define $H_s=h_s\circ g_s^{-1}$, then multiply by a smooth cutoff in the joint variables, equal to one near the compact image track and supported inside that image neighborhood and $P\times[0,1]\times B$. Extend by zero. The vector field along the prescribed germ agrees by (6), so uniqueness of the ordinary differential equation gives the same germ throughout time with the same function in (6). The global Hamiltonian can have sup norm at most $\sup_{s,\,z\in K}|h_s(z)|+\delta$ for any $\delta>0$, by shrinking the support before cutting off. Any open containing region works in place of $B$. If the pair is the identity with zero function near a fixed compact piece, the extension vanishes there, after shrinking once more.

In the second fact no small derivative is needed for the cutoff. It is the Hamiltonian's value that sets the length bound.

## 4. Removing double points without changing the fixed piece

**Lemma 4.** Suppose a pair as in §3 is given near $K$. Let $J$ consist of either all parameters or just those with $t=1$. Assume
$$
 \mathcal H^D(K\times K\times J)=0.
 \tag{8}
$$
If $g_s$ is injective on a compact $C_0\subset K$ for $s\in J$, an arbitrarily small smooth perturbation of the pair, unchanged on a neighborhood of $C_0$, makes $g_s$ injective on $K$ for every $s\in J$. The initial maps stay equal to the identity.

**Proof.** Compactness and local invertibility give a uniform lower bound on distances between any distinct points of $K$ having the same image. This persists under sufficiently small smooth perturbations. For example on small convex coordinate balls the derivative differs uniformly from an invertible linear map by less than half its least singular value, and finitely many such charts cover the parameterized compact set. Pairs at least this far apart are a compact family. Equal images are impossible for $t$ near zero, uniformly by the initial identity.

Cover the remaining pairs that could have equal images by finitely many compact products of separated small source balls intersected with $K$. The interiors of the balls suffice for the cover. In each product one ball, say the first, can be taken disjoint from $C_0$ since two points of $C_0$ have distinct images. The compact remainder, outside the union of the open products, has images separated by a positive margin at every relevant parameter. Keep all perturbations within that margin.

For one product precompose by a Hamiltonian flow equal to translation $z\mapsto z+t v$ on the first ball and the identity on the second ball and near $C_0$. Use the linear Hamiltonian $\omega(v,z)$ cut off near the first ball with enough room for small $v$. The source function in (6) changes according to (7), smoothly and by arbitrarily little. For a coincidence we now need
$$
 g_s(z+t v)=g_s(z')
$$
with $z,z'$ in the two designated compact parts and $s\in J$, $t$ bounded below. The derivative in $v$ on the left is invertible. Locally the exceptional $v$ is thus a smooth function of $(z,z',s)$ by the implicit function theorem. Countably many charts suffice, each split further into pieces on which the function is Lipschitz. By (8) the set of exceptional $v$ is Lebesgue null. Choose an arbitrarily small good $v$. The resulting positive separation on this compact product persists during sufficiently small later perturbations. Process the finitely many products in order, preserving the earlier separations. This proves the lemma. $\square$

## 5. Filling the cells

**Proof of Theorem 2.** First approximate the displacement $F(u,t,z)-z$ uniformly by a function $V_s(z)$ smooth in the parameters with continuous coefficients in $z$, zero at $t=0$ and on $C$. For example use tensor-product Bernstein polynomials in $(u,t)$ only. They preserve both stated zero conditions, and the approximation is uniform by compactness. Use the target $z+V_s(z)$ in the construction, keeping the preliminary error smaller than $\epsilon/3$ and also smaller than one third of the distance to the exterior of $U$. Fix
$$
 M\ge1+\sup|\partial_t V_s(z)|.
$$
This is finite **before** choosing the spatial mesh.

Take a finite cubical subdivision of a large box containing $A$ in its interior, fine enough that any two points of a cell have distance below $\delta$ and the variation of $V_s$ on $A$ in that cell is below $\delta$ uniformly in $s$. Mark the closed top-dimensional cells meeting $C$, together with all their faces. The union of marked cells is a subcomplex. Start with the identity and zero function on a neighborhood of $A$ in this marked subcomplex. Its position error on the specified points is at most $\delta$.

Add the unmarked cells in increasing dimension, handling each dimension simultaneously. At each stage the old compact set is $A$ intersected with the marked subcomplex together with all the cells already processed. On its neighborhood we have a pair $(g_s,h_s)$, with $g_s$ an embedding throughout the family, and with
$$
 |g_s(z)-z-V_s(z)|\le e,\qquad |h_s(z)|\le l
 \tag{9}
$$
on the old compact set. Start with $(e,l)=(\delta,0)$. For an unmarked cell $Q$ of the new dimension meeting $A$, choose $c\in A\cap Q$ and write $v_s=V_s(c)$. On $K=A\cap\partial Q$ subtract the translation by $v_s$ from the existing motion, using §3. We get a residual pair
$$
 k_s=g_s-v_s,\qquad
 l_s=h_s-\omega(\partial_t v_s,k_s-c).
 \tag{10}
$$
Its whole track on $K$ lies within $e+2\delta$ of $c$, by (9), and its source function is bounded by $l+M(e+2\delta)$.

Use the second fact of §3 in the open ball of radius $R_*=e+3\delta$ about $c$. The resulting ambient Hamiltonian for the residual pair has sup norm at most $l+M R_*+\delta$. If $K$ is empty, take the identity with zero function. The ball contains $Q$ and is invariant under this residual flow, since the Hamiltonian is supported in its interior. Add the translation back with its prescribed source function. We have extended the **pair**, including both function values and maps, across $A\cap Q$. The position error there is at most $R_*+2\delta$. The new source function has magnitude at most $l+2M R_*+\delta$ by (7). This last estimate avoids any derivative of the residual flow.


Distinct new cells intersect only in their boundaries and each unmarked cell meets the old subcomplex only in its boundary. The pairs therefore agree as germs on all intersections of the relevant compact sets. Shrink the finitely many neighborhoods so they agree on overlaps. This is possible because otherwise a sequence of conflicting points approaching both compact sets would have a limit in an intersection where the two germs agree. Gluing now gives a pair of local symplectic maps with source function, possibly with coincidences between different points.

Use Lemma 4 on the enlarged compact set with $J=P\times[0,1]$, keeping the germ fixed on the old compact set. Condition (8) follows from (3) and (2). Take the perturbation small enough that both bounds increase by at most $\delta$. By §3 the resulting maps are embeddings on a common neighborhood. The bounds for the next stage are therefore
$$
 e'=e+6\delta,\qquad
 l'=l+2M(e+3\delta)+2\delta .
 \tag{11}
$$
Only $D+1$ stages are needed, regardless of the number of cells. Both final bounds tend to zero with $\delta$ for fixed $M,D$. Take the mesh fine enough for the final track to lie in $U$, for the position error to be below the remaining tolerance and for $l'<\epsilon/2$ at every stage. The final application of the second fact of §3, with the compact set $A$ and open region $U$, gives (4) while retaining the identity germ and zero Hamiltonian near $C$. $\square$

The order of these choices is important. Approximating the target may require very high speed. Shrinking the cells only after fixing that speed is what permits the small bound on $H$.

## 6. Embeddings at the endpoint

**Proof of Theorem 3.** We use the same construction with no marked cells and with the straight path from $z$ to $f(u,z)$. Let $a=D-b\ge1$. Condition (5) allows a cubical mesh of arbitrarily small diameter such that if $K$ is $A$ intersected with the whole $(D-1)$-skeleton, then
$$
 \mathcal H^{a-1}(K\times A)=0 .
 \tag{12}
$$
For clarity, slice $A\times A$ by a coordinate of the first point. Cover the product at stage $i$ by balls of radii at most $2^{-i}$ with sum of the $a$th powers below $2^{-i}$. For a given slice, sum the $(a-1)$st powers of the radii of the balls it meets. The integral over slice positions is bounded by $2\cdot2^{-i}$ because each ball meets an interval of length at most twice its radius. The sums thus tend to zero at almost every position, proving the null slice property even for $a=1$. Almost every translation of a fixed grid works for its countably many hyperplanes, proving (12).

Up to and including dimension $D-1$, (12) and (2) give exactly the parameter estimate (8) with the full time interval. Thus the extension in (10) remains available even for the last cells. After gluing those cells use Lemma 4 just at $J=P\times\{1\}$, now justified by (5) and (2). The resulting endpoint family is injective on a common neighborhood of $A$, and exactness throughout follows from (6). The position estimates are unchanged. This proves Theorem 3. $\square$

## 7. Freeing a ball without importing new points

**Proof of Theorem 1.** Fix $r<R$ and choose $r<d<R_1<R_2<R$. Pick a point $c\notin A$ so close to the center that $d-|c|>r$ and $d+|c|<R_1$. Such points exist because (1) implies that $A$ has empty interior. Work on the compact set
$$
 K=A\cap\overline B_{R_2}.
$$
Its prescribed motion is straight-line interpolation between the inclusion and
$$
 z\longmapsto c+\max\{|z-c|,d\}\frac{z-c}{|z-c|}.
$$
This is continuous on $K$ because $c\notin K$. The part $C=K\cap\{|z-c|\ge d\}$ stays fixed. The remaining part stays in $\overline B_{d+|c|}$ and every endpoint is strictly outside $\overline B_r$ by a uniform margin.

Apply Theorem 2 to $K,C$ with $U=B_R$ and tolerance small enough to retain both the endpoint exclusion and the strict bound $|z|<R_1$ for every moving track. Now multiply the resulting Hamiltonian by a smooth cutoff equal to one on $\overline B_{R_1}$ and supported in $B_{R_2}$. This does not affect any prescribed moving track. It also leaves each stationary point fixed since the Hamiltonian vanished on a neighborhood of $C$. No point of the remaining $A$ can enter, since the motion is the identity outside $B_{R_2}$. Inverting the final flow thus takes $\overline B_r$ off $A$. The inverse path is generated by $-H_t\circ\Phi_t$ and has the same arbitrarily small Hofer length. This proves the assertion, with the upper bound on width following by volume. $\square$

The cutoff is necessary. A small displacement of a compact inner piece alone would say nothing about what happens to the rest of a relatively closed set in the boundary collar.

### A consequence for the Hofer distance between subsets

Let $N$ be closed in a symplectic manifold of dimension $D$. Suppose (1) holds locally in Darboux coordinates at every point of $N$. Then $N$ is **weightless** in the terminology of [Usher, §1](https://arxiv.org/abs/1201.2926). For any Hamiltonian image of $N$ there are Hamiltonian diffeomorphisms carrying $N$ onto that same image at arbitrarily small Hofer cost. This assertion is about exact equality of sets at the endpoint, without specifying which point goes where.

Indeed, at each point of $N$ take a small Darboux ball where (1) holds. Theorem 1 moves a fixed smaller closed ball off $N$ at arbitrarily small cost using support inside the larger one. Extend the Hamiltonian by zero. Thus the point is not rigid by [Usher, Definition 1.1 and Proposition 3.1](https://arxiv.org/abs/1912.13043). The rigid locus is empty and weightlessness follows from [Usher, Lemma 4.2(iii)](https://arxiv.org/abs/1201.2926). Usher's Theorem 1.6 already treats closed nowhere coisotropic submanifolds, including every smooth submanifold of dimension below $n$ that is closed as a subset. Here the local null condition allows singular and fractal subsets as well.

### Limitations

The two null-product hypotheses have different roles. The extra time coordinate in (8) is needed to construct an ambient motion rather than just a final local embedding. For example, in real dimension six, lower box dimension below $5/2$ suffices for full width of a ball complement, while lower box dimension below $3$ suffices for arbitrary local squeezing of the set itself. The proof does not identify a sharp box threshold for the former. In particular it does not establish that every relatively closed set of dimension strictly less than $n$ is a nonbarrier. Nor does an arbitrarily small generating Hamiltonian in this result imply uniformly small velocities or small displacements.


## 8. A direct test with a nonzero action period

A useful check is a unit circle in one complex coordinate of $\mathbb C^2$. Trying simply to shrink that circle would change its symplectic action. Instead, for any positive integer $N$, take
$$
 G_t(\theta)=\left(\cos(s)e^{i\theta},
       N^{-1/2}\sin(s)e^{iN\theta}\right),\quad s=1.42t.
 \tag{13}
$$
The first coordinate is injective on the circle, and the second stays within distance $N^{-1/2}$ of zero. For $\omega$ pairing the real and imaginary coordinates,
$$
 \omega(G_t,\partial_\theta G_t)=1,\qquad
 \omega(\partial_tG_t,\partial_\theta G_t)=0 .
$$
Thus the period for $\tfrac12\omega(z,dz)$ is always $\pi$, and the motion admits a zero Hamiltonian value on the moving circle.

Indeed, write $\theta$ for the argument of the first coordinate of a nearby point $z$. Take the Hamiltonian $\omega(\partial_tG_t(\theta),z-G_t(\theta))$ times a smooth cutoff equal to one at the circle and zero when $|z-G_t(\theta)|\ge r$ for $0<r\le0.02$. Extend by zero away from this neighborhood. The first coordinate stays away from zero there. Differentiating on the circle, the unwanted term containing $d\theta$ vanishes by the second identity. The Hamiltonian therefore realizes (13), with absolute value at most $1.42r$. The prescribed contraction can be closely tracked at arbitrarily small cost despite the unchanged period.

Run the checker with Python 3. It computes the vector field from the Hamiltonian by numerical differentiation at 816 loop points, including the angle branch cut, up to $N=113$. The largest field discrepancy was below $2\cdot10^{-8}$. It also tests 240 rational nonlinear shear and translation pairs by exact polynomial differentiation, both before and after subtracting a moving reference, and 2,650 steps of the error bounds. The Lean file verifies the dimension-dependent accumulation of (11), the scalar residual estimates and the loop compatibility algebra. Neither test formalizes the null-set perturbation or constructs the flow for an arbitrary compact input.
