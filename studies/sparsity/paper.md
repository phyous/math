## Abstract

Assign a vector of dimension $d$ to every vertex of a graph and require adjacent vectors to be orthogonal. Over every field, we show that in dimension four the defining ideal is prime precisely when the graph contains none of the star $K_{1,4}$, the complete bipartite graph $K_{2,3}$ and the cube. Under maximum degree three, we also determine exactly when these equations form a complete intersection. This answers Question 9.2 of Conca and Welker affirmatively. We answer their bipartite Question 9.3 negatively by deleting a Hamiltonian cycle from a complete bipartite graph. A rank criterion explains why checking only complete bipartite subgraphs misses the obstruction. We also determine the domain, normality and divisor class behavior in terms of neighboring degree sums near the complete bipartite threshold. For forests we settle the divisor class group conjecture of Tolosa Villarreal for maximum degree at least two and give the exception for matchings.

## 1. Two tests for primality

Let $G=(V,E)$ be a finite simple graph, $d\ge1$ and $k$ any field. Write $x_v=(x_{v1},\ldots,x_{vd})$ for separate rows of indeterminates. The Lovász–Saks–Schrijver ideal and ring are

$$
 L_G(d)=(x_v\cdot x_w:vw\in E)\subset k[x_{vi}],\qquad
 R_G(d)=k[x_{vi}]/L_G(d).
$$

The dot product is the usual sum of coordinate products. Variables may vanish. Vertices not joined by an edge may also be orthogonal. A complete intersection here means that the $|E|$ edge equations form a regular sequence. They are minimal generators by their distinct vertex multidegrees. The expected dimension is
$F(G)=d|V|-|E|$.

In [1, p. 480], Conca and Welker propose two forbidden-subgraph tests. Both extend the exact criterion for a complete bipartite graph $K_{a,b}$, which has a prime ideal exactly for $d\ge a+b$ [1, Theorem 8.6]. Containment means ordinary subgraph containment throughout. Put $B_4=K_{4,4}$ minus a perfect matching, the cube graph.

**Theorem 1.** Over every field, $L_G(4)$ is prime if and only if $G$ has no $K_{1,4}$, $K_{2,3}$ or $B_4$. For graphs of maximum degree at most three, $L_G(4)$ is a complete intersection if and only if $G$ has no $K_{3,3}$ component.

The first assertion is precisely Question 9.2. The second assertion has a degree restriction. For instance, $K_{1,4}$ gives a complete intersection. The proof treats two different costs of rank loss. Collapsing a pair of nonzero vectors to one line costs at least one extra condition in the prime case. For an honest three-term dependence one has to recover two independent conditions. The exceptional diagram when this fails is the cube.

**Theorem 2.** For every $m\ge6$, remove the edges of any spanning $2m$-cycle from $K_{m,m}$ to obtain $G_m$. Then $G_m$ has no $K_{a,b}$ with $a,b\ge1$ and $a+b\ge m$. Nevertheless $L_{G_m}(m-1)$ is not prime over any field. It is not even a complete intersection for $m\ge7$.

Question 9.3 asks about bipartite subgraphs of $K_{m,n}$ for $m\le n$. The negative answer already occurs for $m=n$. For these cycle deletions the exact real threshold is $\max_{2\le r\le m}(2m-r-2m/r)$, with complete intersection at and above the threshold and primality strictly above it. Section 3 gives a replacement criterion in all bipartite dimensions using ranks of matrices supported on the edges. Rank one sees exactly the complete bipartite obstruction.

The degree-sum bounds in Section 4 give new sufficient conditions for a positive answer in arbitrary dimension. In Section 5 we use the same projections to calculate divisor class groups, including those in [3, Conjecture 1.2].

### Dimension conventions

Write $X_G$ for the affine scheme defined by the displayed equations. Dimensions of locally closed sets refer to their underlying varieties. We work over an algebraic closure for dimension, primality and normality proofs. These positive conclusions descend by field extension. The arguments for nonprimality below hold over the original field. The class groups in Section 5 are calculated over that field directly.

We recall the commutative algebra used in the proof. Every irreducible component has dimension at least $F(G)$ by the height theorem. Dimension at most $F(G)$ gives a complete intersection, since the ambient ring is polynomial and the equations are homogeneous. The resulting ring is Cohen–Macaulay, hence has no embedded associated primes. If a nonempty open part is irreducible and generically smooth and its complement has strictly smaller dimension than $F(G)$, the scheme is integral. Indeed it has just one minimal prime, is reduced there, and has no embedded primes. Disjoint unions use products on disjoint variables. Over the algebraic closure, products of integral finite-type schemes are integral, and products of reduced finite-type schemes are reduced.

We often denote vectors by the names of their vertices. Forgetting a vertex $v$ gives a projection to $X_{G-v}$. On the open set where the vectors at its neighbors are independent it is a vector bundle of rank $d-\deg v$. For $\deg v\le d$ this open is nonempty. Assign distinct standard basis vectors to the neighbors and zero elsewhere. These observations also apply in characteristic two.

## 2. Dimension four

### 2.1. Necessary obstructions

On a $K_{a,b}$ with $a+b=5$, the two sides cannot both have full rank in dimension four. This follows by taking the perpendicular space of the first side. On the other hand each side separately can have full rank, by assigning standard basis vectors to it and zero elsewhere, even in a larger graph. If the ring were a domain, both ranks would be full over its fraction field by these nonvanishing minors.

A copy of $B_4$ in a subcubic graph is a connected component. Its four left vectors form a $4\times4$ array. Over the nonempty open of invertible arrays each right vector has one parameter, giving dimension $16+4=20$. In the closed locus of left rank at most two take rank exactly two, with all triples spanning that plane. This gives $12$ parameters on the left and $8$ on the right, again $20$. A proper closed subset of an irreducible affine variety cannot have the dimension of a nonempty open subset. Both dimension calculations use locally closed sets defined over $k$, so work over finite fields as well. A $K_{3,3}$ component already fails the complete intersection test by [1, Theorem 8.6]. Equivalently left rank two costs two parameters and gains three on the right.

### 2.2. Reductions to a cubic graph

First prove the sufficient condition for complete intersection by induction on the number of vertices. Then prove sufficiency for primality by the same induction, with complete intersection available. In the first induction proper induced subgraphs stay subcubic without a $K_{3,3}$ component, since such a component would already have been saturated. In the second, all three exclusions persist. We can assume $G$ connected and nonempty.

Configurations with any zero vector have dimension at most $F(G)-1$. Indeed deletion of that vertex gives dimension $F(G)-4+\deg v$. If nonzero vectors $u,w$ are proportional, delete $u$ and reinsert it at the cost of one scalar. This gives at most $F(G)$, sufficient in the first induction. For the second, strictness only needs attention when $\deg u=3$. If $u,w$ are adjacent, the equation $w\cdot w=0$ cuts a proper subset of the irreducible base $X_{G-u}$, as seen by assigning $w=e_1$. If nonadjacent, some neighbor $j$ of $u$ is nonadjacent to $w$, since $K_{2,3}$ is excluded. Then $w\cdot j=0$ cuts a proper subset by assigning $w=j=e_1$, other vectors zero. Thus every such proportionality locus has dimension strictly below $F(G)$ in the second induction.

If $v$ has degree at most two, all failures of independence among its neighbors are now covered. On the independent locus the vector bundle of Section 1 has dimension at most $F(G)$ in the first induction. In the second it is irreducible and generically smooth by the induction hypothesis. This proves both statements for this case.

For a connected cubic graph other than $K_4$, choose an edge $vx$ on no triangle. To see that such an edge exists, suppose every edge is in a triangle. Every neighborhood of three vertices then has minimum internal degree one or more. It is a triangle, giving $K_4$, or a path. In a path, the center and the original vertex are saturated. The third edge at a path endpoint therefore belongs to no triangle, a contradiction.

### 2.3. The rank-two calculation

Let $y,z$ be the other neighbors of $v$, and $a,b$ those of $x$. These four vertices are distinct. The independent locus at $v$ is dealt with as before. After the zero and proportional cases the only remaining possibility is
$$
 y,z\ \text{independent},\qquad x=\alpha y+\beta z,\qquad \alpha\beta\ne0.
$$
On $H=G-\{v,x\}$ we have $F(H)=F(G)-3$ since five edges were removed. Two scalars and a vector $v$ perpendicular to $y,z$ would add four dimensions. To the resulting upper bound $F(G)+1$ apply the two remaining equations
$$
 M\binom{\alpha}{\beta}=0,\qquad
 M=\begin{pmatrix}a\cdot y&a\cdot z\\ b\cdot y&b\cdot z\end{pmatrix}.
 \tag{1}
$$

For complete intersection we need a saving of one. If $M\ne0$ this comes directly from (1). Otherwise at least one of the four possible cross edges between $\{a,b\}$ and $\{y,z\}$ was missing from $H$, since all four would give $K_{3,3}$ in $G$. A missing edge $e$ can be added so that $H+e$ has no $K_{3,3}$ component. If $H$ is connected, the four vertices had degree two in $H$, and two still have degree two. If disconnected, every component contains at least one of the four by connectedness of $G$. Some cross pair then joins different components, creating a bridge. In either case $H+e$ is still subcubic. Induction on $H+e$ gives the required saving on $M=0$.

For primality we need a saving of two. Each of the four vertices has a missing cross edge by exclusion of $K_{2,3}$. For example, if $a$ is joined to both $y,z$, then $a,v$ have the common neighbors $y,z,x$. Thus the missing edges contain a perfect matching. Assign each matched pair the same standard unit, different for the two pairs, and assign the other vertices zero. This witnesses $\det M\ne0$ on the irreducible base $X_H$. On rank one, the determinant condition therefore costs one and the remaining linear equation on the scalars costs another. Rank two is impossible in (1).

On rank zero, add the two missing edges of the matching to $H$. The complete intersection assertion gives the two savings unless this creates a $K_{3,3}$ component. Such a component would have to contain both added edges, because $K_{3,3}$ minus only one edge still has a $K_{2,3}$. Hence all four boundary vertices lie there, and $H$ consists of exactly these six vertices with those two edges missing. If $y,z$ are on the same side of the bipartition, restoring $v,x$ gives precisely $B_4$. If they are on opposite sides, the alternative cross matching consists of within-side pairs. These are missing edges, and adding them gives triangles through the unmatched vertex on the opposite side. The resulting six-vertex graph cannot contain $K_{3,3}$ since it is subcubic and has a triangle. This alternative gives the required saving.

### 2.4. The complete graph on four vertices

Remove $v,x$ as before. The base is the edge $y,z$ of dimension seven. In the remaining stratum $x=\alpha y+\beta z$ with both scalars nonzero, so $x\cdot y=x\cdot z=0$ forces $y\cdot y=z\cdot z=0$. Together with $y\cdot z=0$ this leaves dimension at most five. In characteristic different from two, choose the nonzero isotropic $y$ in dimension three. Its perpendicular space of dimension three cannot be totally isotropic in dimension four, so imposing isotropy on $z$ leaves dimension at most two. In characteristic two both isotropic vectors lie in the hyperplane of coordinate sum zero. Their mutual pairing is nonzero as a polynomial there, witnessed by $e_1+e_2,e_1+e_3$. Thus the same bound holds. Adding the two scalars and the two dimensions for $v$ gives at most $9<10=F(K_4)$. The dimension arguments in Section 1 now finish both inductions.

## 3. Which bipartite obstructions does rank one miss?

### 3.1. A matrix criterion

Let the left and right classes have sizes $m,n$. Write $\mathcal A_G$ for the space of $m\times n$ matrices with arbitrary entries at the edges and zero elsewhere. Let $D_r$ be the dimension of the locally closed locus of matrices in $\mathcal A_G$ of rank exactly $r$, with $D_0=0$ and empty strata assigned $-\infty$.

**Proposition 3.** For every $d$ one has
$$
 \dim X_G-F(G)=\max_{r\ge0}(D_r-dr).
 \tag{2}
$$
The ideal is a complete intersection exactly when $D_r\le dr$ for every $r\ge1$, and prime exactly when all these inequalities are strict.

Here and in the proof the dimensions can be computed after extension of the ground field. A rank-one matrix has a rectangle of nonzero entries, so for $G$ with at least one edge
$$
 D_1=\max\{a+b-1: K_{a,b}\subseteq G,\ a,b\ge1\}.
 \tag{3}
$$
In particular the test of Question 9.3 at $d=m-1$ checks precisely the strict inequality in rank one.

**Proof.** Put the left vectors in an $m\times d$ matrix $U$. Write $t(U)$ for the sum over right vertices $j$ of the ranks of the rows of $U$ indexed by $N(j)$. The fibre over $U$ has dimension $nd-t(U)$. Compare it with the fibre of
$$
 Z=\{(U,A): A\in\mathcal A_G,\ U^{\mathsf T}A=0\},
$$
which has dimension $|E|-t(U)$. Stratifying by $t$ gives $\dim X_G=\dim Z+nd-|E|$. On rank $r$ of $A$, the dimension in $Z$ is $D_r+(m-r)d$. This proves (2) and the complete intersection claim.

For a nonempty edge set, $D_1$ is at least the maximum degree by (3). If $d$ is at most this degree, the strict test fails and primality is impossible by the star obstruction of [1, Proposition 4.4]. Assume then $d$ exceeds the maximum degree. Over the nonempty open set $t(U)=|E|$, $X_G$ is a vector bundle on an open of affine space, integral of dimension $F(G)$. Each individual independence condition here is a nonempty open, so their intersection is nonempty as a scheme over any field. On the complement, $\dim Z_U\ge1$ and removing $A=0$ leaves the fibre dimension unchanged. Thus the dimension of the bad part of $X_G$ is exactly
$$
 F(G)+\max_{r\ge1}(D_r-dr).
$$
If the maximum is negative, Section 1 applies. Otherwise a proper closed subset has dimension at least that of the nonempty open, ruling out a domain over $k$. For an empty edge set the claims follow directly. $\square$

The linear-fibre argument is related to the symmetric algebra criterion [1, Theorem 4.1 and Remark 4.2]. Its use here is to put the rank tests on the *edge-supported matrices themselves*, with no dependence of that matrix space on the ambient dimension. As another form of the calculation, over an algebraically closed field of characteristic different from two let $d=2s$. Write the dot product in split coordinates as $(u,v)\cdot(u',v')=u\cdot v'+u'\cdot v$. For an arbitrary graph, put the $u$-rows into $U$. A dependence among the linear equations on all $v$-rows is exactly a symmetric zero-diagonal matrix $A$ supported on the graph with $AU=0$. Consequently (2) holds with $D_r$ now the rank dimensions for these symmetric matrices and with $dr$ replaced by $sr$. Indeed, if the linear equations have rank $t$, the two fibres have dimensions $s|V|-t$ and $|E|-t$ respectively, and a rank-$r$ matrix $A$ leaves $s(|V|-r)$ free coordinates in $U$. We need only the bipartite version below.

### 3.2. A partition test with at most two omissions per column

For each right vertex $j$ let $S_j$ be the set of left vertices *not* joined to $j$. Suppose $m\ge3$, $n\ge1$ and $|S_j|\le2$. For $2\le r\le m$, choose a subset $Z_0$ of the $m$ left labels and a partition $\pi$ of its complement into $g\ge r$ nonempty classes. Write $c_\pi(S)$ for the number of classes meeting $S$. Define
$$
 P_r=\max_{Z_0,\pi}
 \left(m-|Z_0|+(r-1)g-r^2+rn-\sum_{j=1}^n c_\pi(S_j)\right),
 \qquad
 A_G=\max\left(D_1,\max_{2\le r\le m}\frac{P_r}{r}\right).
 \tag{4}
$$

**Theorem 4.** Under these omission assumptions, $L_G(d)$ is a complete intersection exactly for $d\ge A_G$ and prime exactly for $d>A_G$. For $d\ge m-2$ the excess dimension is
$$
 \dim X_G-F(G)=\max\left(0,D_1-d,\max_{2\le r\le m}(P_r-dr)\right).
 \tag{5}
$$

**Proof.** Let $P'_r$ be the dimension of the incidence variety of pairs $(W,A)$ with $W$ an $r$-plane in $k^m$ and $\operatorname{im} A\subseteq W$, $A\in\mathcal A_G$. Work over the algebraic closure. We need not decide in advance whether any particular allowed columns can span $W$. For a rank-$t$ matrix the choice of $W$ has dimension $(r-t)(m-r)$ by the Grassmannian of extensions. Hence
$$
 P'_r=\max_{0\le t\le r}\big(D_t+(r-t)(m-r)\big).
 \tag{6}
$$

Describe $W$ by a basis matrix with $m$ rows of length $r$. Specify its zero rows $Z_0$ and the classes of proportional nonzero rows $\pi$. These choices give exactly the patterns in (4). Indeed $g$ distinct projective directions in dimension $r\ge2$ can be chosen to span whenever $g\ge r$, a nonempty open condition. Directions contribute $(r-1)g$, individual nonzero scalars contribute $m-|Z_0|$, and changes of basis remove $r^2$. A vector of $W$ supported on $N(j)$ has $r-c_\pi(S_j)$ parameters because a set of at most two rows has rank equal to its number of distinct nonzero directions. Each column can be chosen independently. This proves $P'_r=P_r$.

For $d\ge m-2$ and $r\ge2$, the expression in (6) after subtracting $dr$ is
$$
 D_t-dt+(r-t)(m-r-d)\le D_t-dt.
$$
Taking $r=t$ includes every term with $t\ge2$, giving (5). For strict tests, a potential spurious tie from $t=0$ disappears when $d>m-2$. At $d=m-2$ one has $D_1\ge m-2$ because every right vertex has at least that many neighbors. For $d<m-2$ even the rank-one complete intersection test fails. These observations and Proposition 3 give the asserted thresholds. $\square$

### 3.3. Exact thresholds after deleting a Hamiltonian cycle

Label the two parts cyclically so $S_j=\{j,j+1\}$ modulo $m$, now for $m\ge3$. A proper nonempty subset of $a$ left vertices excludes at least $a+1$ right vertices from their common neighborhood. Indeed its cyclic translate is different from itself. A single left vertex attains the bound. Thus $D_1=m-2$.

For (4), let $z=|Z_0|$ and let $e_0$ count consecutive cyclic pairs of nonzero rows in the same class. Then
$$
 \sum_j c_\pi(S_j)=2m-2z-e_0,\qquad
 g\le m-z-e_0.
$$
For the second inequality contract just the $e_0$ equal-direction edges among nonzero rows. They cannot contain the whole cycle, since $g\ge2$, and every contraction decreases the number of vertices by one. Substitution in (4) bounds the contribution by
$$
 r(2m-r)-2m-(r-2)(z+e_0).
$$
All distinct nonzero directions attain the bound with $z=e_0=0$. Since $r=2$ gives $P_2/2=m-2$, the exact threshold for both tests is
$$
 A_{G_m}=\max_{2\le r\le m}\left(2m-r-\frac{2m}{r}\right).
 \tag{7}
$$
In particular for $d=m-1$ the excess dimension is
$$
 \max\left(0,\left\lfloor\frac{(m+1)^2}{4}\right\rfloor-2m\right)
 \tag{8}
$$
by maximizing $r(m+1-r)-2m$. For $m=6$ rank three ties and the prime test fails. For $m\ge7$ the excess is positive. This proves Theorem 2. These examples are connected since any two left vertices share a neighbor for $m\ge5$ and every right vertex has neighbors.

There is a direct way to see the failure without the threshold calculation. Take the $m$ left vectors in dimension $m-1$ to have rank $m-3$, with every $m-2$ of them spanning. This costs $3\cdot2=6$ parameters and gains one free coordinate at *each* right vertex, giving a proper rank locus of dimension at least $F(G_m)$ when $m\ge6$. Even the cube padded with two isolated vertices supplies a smaller example for the literal question at $m=5$. The connected examples and (7) show the size and persistence of the failure.

## 4. Neighboring degree sums

Put $\sigma(G)=\max_{uv\in E}(\deg u+\deg v)$, with maximum zero for an edgeless graph. The conditions in this section are independent of the number of vertices.

**Theorem 5.** Assume $\sigma(G)\le d+1$. Then $L_G(d)$ is a radical complete intersection. The ring is a normal domain unless there is a component $K_{a,b}$ with $a,b\ge1$ and $a+b=d+1$, in which case it is not a domain.

In particular every graph of maximum degree $\Delta\ge1$ gives a radical complete intersection at $d=2\Delta-1$. At that dimension only a $K_{\Delta,\Delta}$ component prevents primality. The domain conclusion is automatic at $d\ge2\Delta$. The complete intersection and irreducibility bounds in terms of $\Delta$ alone already follow at $2\Delta-1$ and $2\Delta$, respectively, from Kapon's Theorem A [2, Section 3.1]. The point of Theorem 5 is the local degree hypothesis, the equality analysis, reducedness and normality. Neither the threshold here nor Kapon's general bound $\Delta+\operatorname{degeneracy}(G)-1$ for complete intersection dominates the other. For instance, a tree with adjacent maximum-degree vertices favors the latter. A strict improvement in the other direction comes from joining a large star to a $k$-clique, $k\ge4$, by a path of length at least three from the star center to a clique vertex. For center degree $\Delta\ge2k$, one has $\sigma=\Delta+2$ and degeneracy $k-1$. The local bound is then $\Delta+1$ against $\Delta+k-2$.

**Proof of complete intersection and primality.** Work over the algebraic closure. The exceptional component is covered by [1, Theorem 8.6]. For a direct verification take the left rank $a-j$. The codimension in the left matrix space is $j(d-a+j)$ by the usual rank count, and the gain in the right fibres is $bj$. Thus the codimension from expectation is $j(j-1)$. The two top strata have $j=0,1$. At $j=0$ the left vectors are independent, and at $j=1$ the right vectors are generically independent. Each of these conditions gives a smooth open by the vector bundle description. The complete intersection is therefore generically reduced, hence reduced. The two strata show failure of primality, also immediate from the minor obstruction.

For the rest induct on vertex count, reducing to a connected graph with at least one edge and no exceptional component. In any subgraph, a complete bipartite graph $K_{a,b}$ with $a+b=d+1$ would already be a full component of $G$ since every one of its edges attains the degree-sum bound. Thus the smaller induced graphs used below are prime and of expected dimension.

Fix $v$ of degree $a$. Then $a\le d$. Independence of its neighbors gives the required open bundle. At rank $r=a-k<a$, choose $r$ neighbors forming a basis for the neighbor vectors and delete the other $k$, in a set $Y$, as well as $v$. In $G-v$ each vertex of $Y$ has degree at most $d-a$. The smaller graph therefore has expected dimension at most $F(G-v)-ka$. Reinsert the $k$ vectors in the chosen span, at cost at most $kr$. Inserting $v$ gains $k$ parameters over the independent case. The codimension from expectation in $X_G$ is at least
$$
 ka-kr-k=k(k-1).
 \tag{9}
$$
Any shortfall in the number of edges removed from $G-v$ relative to $k(d-a)$ adds directly to this bound.

Equality with zero is possible only for $k=1$, $Y=\{y\}$ and $\deg y=d+1-a$. Put
$$
 I=N(v)\setminus\{y\},\qquad J=N(y)\setminus\{v\}.
$$
In the count above $y$ is a free linear combination of the vectors at $I$. To avoid any saving, the equations against $J$ must be identities on the product of the irreducible base $X_{G-\{v,y\}}$ and the coefficient space. If $i\in I$, $j\in J$ coincide or are nonadjacent, the coefficient $x_i\cdot x_j$ is a nonzero polynomial there, by assigning these vertices $e_1$ and all others zero. This test of a polynomial may use a point outside the open independence locus, since that open is dense. This gives the extra saving. Otherwise the two sets are disjoint and completely joined, giving $K_{\deg y,a}$ on them together with $v,y$. This also holds when one set is empty. The exceptional component was excluded. All rank drops thus have positive codimension, and the argument of Section 1 proves the assertion.

**Proof of normality in the domain case.** The complete intersection satisfies Serre's condition $S_2$. At a point where the differentials of the edge equations are dependent there are scalars $\lambda_{uv}=\lambda_{vu}$, not all zero, with
$$
 \sum_{w\in N(v)}\lambda_{vw}x_w=0
 \quad\text{for each }v.
$$
Choose $vy$ with $\lambda_{vy}\ne0$ and denote the endpoint degrees by $a,b$. Then $y$ lies in the span of $I$ and $v$ in the span of $J$, with $I,J$ as above. Starting with the base missing both endpoints and allowing all $a+b-2$ coefficients gives dimension at most
$$
 F(G)-2d+(a+b-1)+(a+b-2).
$$
This is at most $F(G)-3$ unless $a+b=d+1$. At equality it is $F(G)-1$. The same missing or coincident pair argument as after (9) cuts it by one more, since the graph has no exceptional component. Every point where the differentials are independent is smooth. The possible singular locus has codimension at least two by the finite union over edges. This gives $R_1$ and hence normality. $\square$

A consequence for Question 9.4 of [1] is that every graph on $N\ge2$ vertices with $\sigma(G)\le N$ has complete intersection threshold at most $N-1$ and prime threshold at most $N$. This includes triangle-free graphs, since the neighborhoods across an edge are then disjoint. It also includes graphs with triangles. For bipartite graphs the two threshold bounds already follow from [1, Theorem 1.3 and Lemma 5.4].

## 5. Divisor classes at the threshold

Write $\mathrm{Cl}$ for the Weil divisor class group of a normal domain. A trivial class group is equivalent to unique factorization.

**Theorem 6.**

1. If $\sigma(G)\le d$, then $\mathrm{Cl}(R_G(d))\cong\mathbb Z^c$, where $c$ is the number of connected components $K_{a,b}$ with $a,b\ge1$ and $a+b=d$.
2. Suppose $G$ is a forest and $d\ge\Delta+1$. The ring is a normal domain. When $d=\Delta+1$ and $\Delta\ge2$ the class group is free of rank equal to the number of vertices of degree $\Delta$. At $d=2$, $\Delta=1$ the rank is the number of edges. In all other cases the rank is zero.

The forest assertion agrees with [3, Conjecture 1.2] in its nontrivial branching range and for paths of maximum degree two. The exception for matchings matters for the literal formulation. A single edge at $d=2$ has two maximum-degree vertices and class group $\mathbb Z$. Edgeless graphs always give polynomial rings.

We record the divisor facts used in the proof. On a normal variety restriction to an open subset gives a surjection on class groups with kernel generated by the omitted prime divisors. If the only invertible functions on the open are constants, these generators have no relations. Indeed a rational function with principal divisor supported outside restricts to a unit there by normality. Removing codimension at least two preserves both class group and units. Passing to the total space of a vector bundle over a normal integral variety also preserves class group and units. For the class group, restrict a divisor to the generic fibre, an affine space, and subtract a principal divisor to leave only vertical components. By local triviality these are exactly pullbacks of base prime divisors. A rational function with only vertical divisor must be a unit on the generic affine fibre and therefore belongs to the base function field. This proves the isomorphism. For units use local trivializations. These arguments apply over $k$. A graded domain generated in positive degrees over $k$ has only constant units, by comparing highest degrees.

**Proof of part 1.** Theorem 5 gives normality. Suppose first that $G$ has a component $K_{a,b}$ with $a+b=d$. Take the open set where the $a$ left vectors have full rank. This is a vector bundle over the product of the remaining graph variety and the full-rank left array space. The excluded arrays in affine space have codimension $d-a+1=b+1\ge2$. The open thus has the class group of the remaining graph and only constant units. In the whole graph variety left rank $a-j$ has codimension
$$
 j(d-a+j)-bj=j^2.
$$
The stratum $j=1$ is irreducible since the rank stratum in the left arrays is irreducible and the right choices form a vector bundle on it. Its closure supplies exactly one prime divisor, giving a free kernel of rank one under restriction. This adds one to the rank and preserves freeness when the quotient group is free, since the exact sequence then splits. Repeat for all such components.

Otherwise delete a vertex $v$ of positive degree $a$. No saturated component with sum $d$ can appear in $G-v$, by the degree bound in $G$. In the calculation (9) we now have $d-a-1$ in place of $d-a$ for the neighboring degrees in $G-v$. Therefore the codimension of neighbor rank $a-k$ is at least $k(k+1)$ in the base and $k^2$ upstairs. To have a divisor upstairs requires $k=1$ and $\deg y=d-a$. If it exists, the missing or coincident pair test following (9) forces a complete bipartite component with degree sum $d$, excluded. Thus both omitted sets have codimension at least two, and the vector bundle on the remaining open identifies the class groups before and after deleting $v$. Isolated vertices give affine factors. Induction finishes part 1.

**Proof of part 2.** Normality for forests in this range is known [3, Theorems A and C]. It also follows by the following short induction. Remove a leaf $v$ next to $u$. Over $u\ne0$ there is a vector bundle of rank $d-1$ on an open of $X_{G-v}$. In $X_G$ the complement is $X_{G-\{u,v\}}\times\mathbb A^d$ of codimension $d-\deg_G u\ge1$ relative to expectation. This proves the domain and expected dimension assertions inductively. Where $u=0$ has codimension one, the neighbor vectors of $u$ are generically independent on it, by assigning distinct standard units. There the projection dropping $u$ is itself a vector bundle over a normal open of $X_{G-u}$. Consequently normality holds in codimension one, and $S_2$ finishes the induction. Here an empty or edgeless graph supplies the start.

In $X_{G-v}$ the locus $u=0$ has codimension $d-\deg_G u+1\ge2$. Thus the open $u\ne0$ upstairs has only constant units and class group that of $X_{G-v}$. Its complement upstairs is irreducible of codimension $d-\deg_G u$. By restriction exactly one free generator is added if $\deg_G u=d-1$, and none otherwise.

If the original maximum degree is $d-1\ge2$, every vertex of that degree is first touched as the neighbor of a removed leaf, and it contributes exactly once. No smaller degree can increase. For $d=2$, $\Delta=1$ there is one contribution per edge. If $d>\Delta+1$ or there are no edges, there is no contribution. $\square$

## 6. Relation to earlier results and checks

### 6.1. Scope and priority

Conca and Welker [1, Theorem 1.1 and Corollary 1.2] proved persistence in $d$, inheritance under subgraphs, and that primality implies complete intersection. Their Proposition 4.4 proves the complete bipartite obstruction by minors, and their Theorem 8.6 is exact on complete bipartite graphs. Their Questions 9.2 and 9.3 motivate Theorems 1 and 2. We use their notation for the cube. The matrix criterion of Proposition 3 is a dimension calculation in the same linear setting as their Section 4. The partition optimization and the non-biclique threshold (7) give more information than the minor obstruction.

Kapon [2, Theorem A as stated again in Section 3.1] gives the dimension and irreducibility bounds discussed after Theorem 5. For a cubic graph that result gives complete intersection at five and irreducibility at six. It gives neither the four-dimensional classification nor the exception at the degree-sum boundary. Tolosa Villarreal [3, Theorems A–C, Propositions 5.5 and 5.11] proves normality for forests in the needed range and computes classes for stars and paths. Liwski [4] studies the irreducible and primary decompositions for forests over the complex numbers. Casabella and Sammartano [5, Theorems 1–3 and Corollary 5] give the thresholds for complete graphs and consequences uniform in the number of vertices. A large sparse cubic graph has unbounded order but the same ambient dimension in Theorem 1. These proofs do not require a positive matching decomposition bound, and they do not prove the proposed bounds on such decompositions.

The comparison was checked on January 1, 2027. The 2009 text of Lovász cited in [1] as motivation for Question 9.2 and the 2021 Padua thesis of Casabella [7] were not accessible in this search. We do not assert that related results are absent there. The complete intersection characterization in Theorem 1 is only for subcubic graphs. Theorem 4 requires at most two omissions per column. Larger sets of omitted entries can detect dependencies among three or more directions that pairwise parallelism cannot encode.

### 6.2. Standard algebra used here

For the commutative algebra in Sections 1, 4 and 5 we use [6]. The local dimension criterion for a regular sequence is [02JN](https://stacks.math.columbia.edu/tag/02JN), applied at the homogeneous maximal ideal and extended by homogeneity. Cohen–Macaulay schemes satisfy all the depth conditions $S_k$ by [0342](https://stacks.math.columbia.edu/tag/0342). Generic reducedness plus $S_1$ and the normality criterion are [031R](https://stacks.math.columbia.edu/tag/031R) and [031S](https://stacks.math.columbia.edu/tag/031S). The Jacobian implication uses the standard smooth presentation after inverting a nonzero maximal minor, [00T6](https://stacks.math.columbia.edu/tag/00T6) and [00T7](https://stacks.math.columbia.edu/tag/00T7). Polynomial rings over normal domains and their localizations are normal by [030A](https://stacks.math.columbia.edu/tag/030A) and [00GY](https://stacks.math.columbia.edu/tag/00GY). Descent of normality here can also be seen directly. If $R\otimes_k\bar k$ is a normal domain, an element of $\operatorname{Frac}R$ integral over $R$ belongs to this extension ring. Its intersection with $\operatorname{Frac}R$ is $R$, by expanding in a basis of $\bar k$ over $k$ containing $1$.

For the divisor arguments use the definitions in [0BE0](https://stacks.math.columbia.edu/tag/0BE0) and the codimension-one description of a Noetherian normal domain as the intersection of its local discrete valuation rings, [031T](https://stacks.math.columbia.edu/tag/031T) and [00PD](https://stacks.math.columbia.edu/tag/00PD). In particular the restriction assertion follows by closing up prime divisors and lifting the same rational functions. Orders along pullbacks of base divisors under a bundle do not change, since in a local polynomial presentation the same uniformizer generates the extended height-one prime. Vanishing of the class group is equivalent to principality of all height-one primes by the intersection description, hence to unique factorization by [0AFT](https://stacks.math.columbia.edu/tag/0AFT).

### 6.3. Reproduction

Run `python3 check.py` and `python3 branches.py` with Python 3.10 or later. The first program compares Theorem 1 with a separate calculation from (2) and (6) on every $4\times4$ support. In four coordinates the possible subspace patterns are determined by support in rank one, proportionality in rank two, and support of the normal in rank three. All occur over $\mathbb F_3$ as the projective line has four directions. The calculation uses the geometric dimension of each pattern, independently of its finite multiplicity. It gives 37,799 prime masks among the 65,536 labeled masks. The program enumerates all zero and parallel-class patterns for the cycle examples through $m=9$.

It also counts affine solutions over small finite fields by enumerating the column space of the left array. A second count uses the number $a_r$ of rank-$r$ matrices supported on the edges, obtained by triangular inversion over possible containing spaces in (6). The exact finite-field identity is
$$
 |X_G(\mathbb F_q)|=\sum_r a_r q^{F(G)-dr},
$$
by the two projections in Proposition 3. This check covers the tie $m=6$ in characteristics two and three and a positive excess at seven. Finite point counts alone do not identify prime ideals.

The second program tests the matching repair on every eligible edge of connected labeled cubic graphs through eight vertices, plus a twelve-vertex example where a careless single-edge addition fails. It counts isotropic perpendicular pairs in four dimensions over four prime fields. It tests the divisor recurrence in every order of leaf removal for all 2,932 forests on six labels. This tests the recurrence, not a computation of divisor classes from equations.

`formal/Sparsity.lean` uses the Lean standard library. `StudySparsity.cycleRectangle` proves the strict cyclic rectangle inequality for arbitrary length, and `cycleBadRank` proves the parameter comparison at the counterexample. `perfectMatching`, `repair` and `crown` check combinatorial steps of the four-dimensional obstruction, assuming the specified boundary or bipartition data. Further lemmas check dimension inequalities, including the contraction cost and the exact integer maximum in (8). The geometric reductions, incidence dimensions, normality and class groups are proved in writing.

## Appendix. How many components have the largest dimension?

The finite checks led to a different projection for the graphs in §3.3. It both explains the borderline in (8) and counts the largest components. The following statement counts distinct geometric components without scheme multiplicities.

**Proposition.** For $G_m$ with $m\ge3$ and $d=m-1$, the number of irreducible components of largest dimension in $X_{G_m}$ is one for $m\le5$, three for $m=6$, and respectively one or two for odd or even $m\ge7$. For $m\ge7$ every such component consists of solutions with **all** left vectors orthogonal to **all** right vectors, including the pairs with no equation.

*Proof.* Work over an algebraic closure. Write the two vertex arrays as $m$ by $d$ matrices $U,V$. Project to $C=UV^\mathsf T$, supported on the **missing** cycle. Fix $t=\operatorname{rank}U$, and let $C$ vary on an irreducible locally closed stratum of dimension $e$ and rank $k\le t$. The inverse stratum with these data is irreducible of dimension
$$
 e+(t-k)(m-t)+td+m(d-t)
 =md+t(d-t)-k(m-t)+e .
$$
Indeed choose a $t$-space containing the image of $C$, then a surjection $U$ onto it, then the $m$ lifts of the columns of $C$. These successive choices are a Grassmann bundle, an open set in a vector bundle and an affine bundle. Local coordinates are obtained on charts with nonsingular minors of $C$ and $U$.

For any proper support, the nonzero positions form paths. Their matching number equals $k$, since a maximal-size matching gives a square submatrix with a unique determinant term and no larger nonzero minor exists. Its stratum is a torus with $e$ the number of positions, so $e\le2k$. For the full cycle, the determinant has two terms and must vanish since $t\le m-1$. This fixes one nonzero entry uniquely from the others. A path minor gives $k=m-1$, so $t=m-1$ also. This torus has dimension $e=2m-1$ and yields dimension $m^2$ in the display.

For proper support at $t=m-1$ the dimension is at most $m^2-1$. At $t=m-2$ it is at most $m^2-2$. For $t\le m-3$ the upper bound $md+t(d-t)$ is attained only at $C=0$. Its unrestricted maximum is $md+\lfloor d^2/4\rfloor$. This falls below $m^2$ for $m\le5$, equals it at six and exceeds it thereafter. For $m\ge6$ the maximizing integers $\lfloor d/2\rfloor,\lceil d/2\rceil$ are both allowed, with one value when they coincide. The top strata in this finite partition have distinct closures, since two disjoint locally closed sets cannot both be dense in the same irreducible variety. This proves the count and the last assertion by closedness of $C=0$. $\square$

### An independent finite-field calculation

The additional checker uses this projection in place of the edge-supported rank inversion. Over $\mathbb F_q$ let $a'_k$ count matrices of rank $k$ on the missing cycle, with zeros allowed there. The same choices give the exact count
$$
 \sum_{t=0}^{\min(d,m)}
 q^{m(d-t)}
 \prod_{j=0}^{t-1}(q^d-q^j)
 \sum_{k=0}^t a'_k\genfrac{[}{]}{0pt}{}{m-k}{t-k}_q ,
$$
where the bracket counts subspaces. On a nonempty proper support with $r$ runs of successive nonzero entries, $o$ of odd length, the number of entries is $2k-o$. The number of such supports is
$$
 \frac{2m}{r}\binom{r}{o}\binom{k-1}{r-1}\binom{2m-2k+o-1}{r-1}.
$$
Here $1\le r\le k\le m$, $0\le o\le r$ and $2m-2k+o\ge r$. Mark one run start, choose the odd runs, compose $k$ into their $r$ positive matching numbers and compose the number of zeros into $r$ positive gaps. Divide by the number of possible marks. Each support has $(q-1)^{2k-o}$ fillings. Add the zero matrix and the full supports, of which $(q-1)^{2m-1}$ have rank $m-1$ and the others rank $m$. Run `python3 challenge.py` to compare with elimination and the counts in §6.3.

## References

1. A. Conca and V. Welker, [Lovász–Saks–Schrijver ideals and coordinate sections of determinantal varieties](https://doi.org/10.2140/ant.2019.13.455), Algebra & Number Theory **13** (2019), 455–484. [Questions 9.2 and 9.3, p. 480](https://msp.org/ant/2019/13-2/ant-v13-n2-p06-s.pdf#page=27).
2. G. Kapon, [Singularity properties of graph varieties](https://arxiv.org/abs/1905.05847), Section 3.1, Theorem A.
3. E. Tolosa Villarreal, [Normality, factoriality and strong F-regularity of Lovász–Saks–Schrijver rings](https://doi.org/10.1216/jca.2025.17.219), Journal of Commutative Algebra **17** (2025). Numbering and Conjecture 1.2 refer to the [preprint](https://arxiv.org/abs/2405.20480).
4. E. Liwski, [Lovász–Saks–Schrijver ideals and the irreducible components of the variety of orthogonal representations of a graph](https://arxiv.org/abs/2512.22954), Sections 3–5.
5. L. Casabella and A. Sammartano, [The variety of orthogonal frames](https://arxiv.org/abs/2512.25058v2), Corollary 5 and Theorems 1–3.
6. The Stacks Project Authors, [Stacks Project](https://stacks.math.columbia.edu/), tags linked in Section 6.2.
7. L. Casabella, [On Lovász-Saks-Schrijver Ideals](https://hdl.handle.net/20.500.12608/37784), Padua, 2021. Catalog record only.
