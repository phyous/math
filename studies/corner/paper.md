## Abstract

How far can positive spherical integration rules go if every point has only one exceptional coordinate magnitude among its nonzero coordinates? For ambient dimension $n$ and strictly positive weights the exact maximum degree is 17 at $n=3$, 13 at $n=4$, 11 at $5\le n\le27$, 9 at $28\le n\le52$, and 7 thereafter. Part of this table was known. Heo and Xu (2001) proved the ceiling 17 at $n=3$ and list a positive rule that attains it. Tanino, Tamaru, Hirao and Sawa (2025) gave positive rules of degree 13 at $n=4$ and the bound 15 for every $n\ge4$. Sawa and Xu (2014) built positive rules of degree 11 for $4\le n\le24$ and of degree 9 in dimensions up to 45. Bajnok (2007) built positive rules of degree 7 for every $n\ge3$. New here are the four upper bounds for $n\ge4$, valid for any number of orbits, and the positive rules of degree 11 for $25\le n\le27$ and degree 9 for $46\le n\le52$. The bound at $n=4$ gives a negative answer to Tanino, Tamaru, Hirao and Sawa's Problem 6.1 for any number of proper orbits. Positivity is essential, since they cite signed rules of degree 15. We give four short separating polynomials and four constructive sets of orbits. The finite certificates use integer arithmetic. Projection transfers them between dimensions. For averaging over three-dimensional rotations using this family of unit quaternions, the maximum degree in the rotation matrix entries is six.

## Question and conventions

On $S^{n-1}$ use normalized surface measure. A positive rule of degree $t$ is a finite weighted sum of point evaluations, with strictly positive weights, exact for every polynomial in the coordinates of degree at most $t$. We allow any number of orbits of signed permutations of
$$
 v(s,x)=\frac{(\sqrt{x},\,1,\ldots,1,\,0,\ldots,0)}{\sqrt{s+x}},
 \qquad 0\le s<n,\qquad x>0,
$$
with $s$ ones. Each orbit has one mass distributed equally among its distinct points. The ordinary corners occur at $x=1$. We use the square of the exceptional magnitude parameter in [Tanino, Tamaru, Hirao and Sawa, Eq. (1)](https://doi.org/10.5802/alco.441). Their Definition 2.2 requires positive weights. They prove the uniform bound 15 for $n\ge4$ in Theorem 3.1. Their [Problem 6.1, p. 1408](https://alco.centre-mersenne.org/item/10.5802/alco.441.pdf) asks whether a weighted 15-design of this form on $S^3$ exists with more than five proper orbits. That paper also gives 13-design examples on $S^3$ and describes the known 17-design on $S^2$. It notes on the same page, citing Keast, that 15-designs with some negative weights do exist on $S^3$. Our exclusions concern positive weights only.

**Theorem.** The exact maximum strength of a positive rule in this family is as follows. Here $n$ counts coordinates, one more than the dimension of the sphere.

| Ambient dimension $n$ | Maximum degree |
|:---|---:|
| 3 | 17 |
| 4 | 13 |
| 5 through 27 | 11 |
| 28 through 52 | 9 |
| 53 and higher | 7 |

In dimension two the degree is unbounded by regular polygons with a multiple of four vertices, aligned with the axes. Every point of the circle then has an allowed shape. In dimension one the two endpoints with equal weights integrate every polynomial.

[Sawa and Xu, Theorem 3.6 and §§5–6](https://arxiv.org/abs/1108.3385) studied rules with one exceptional orbit and ordinary corners. Their examples include positive degree-nine rules on $S^{44}$ and degree-eleven rules on $S^{23}$. Their bound for the single exceptional orbit does not decide the general problem. We use their symmetric moment framework. The bounds below hold for arbitrary mixtures and the endpoint constructions use several exceptional orbits. We make no minimum-node assertion.

**What was known, row by row.**

* **Dimension 3.** The whole row is due to others. [Heo and Xu, Theorem 2.1](https://doi.org/10.1090/S0025-5718-00-01198-4) prove that such rules have degree at most 17, and Tanino et al. state the bound in Remark 3.2. Heo and Xu's Table 2.1 lists a positive rule of degree 17 with 110 points of the allowed shapes, which they attribute to Lebedev. We reprove both facts.

* **Dimension 4.** Tanino et al., §6, give two positive rules of degree 13 with five orbits, in decimals. Their upper bound is 15. The bound 13 is new, and it settles Problem 6.1. Our rule is a second construction with exact rational data.

* **Dimensions 5 through 27.** Sawa and Xu, §6, give positive rules of degree 11 on $S^3$ through $S^{23}$, that is for $4\le n\le24$, each with one exceptional orbit. They prove that one exceptional orbit cannot exceed degree 11. The bound 11 for any number of orbits is new, and so are the rules for $n=25,26,27$.

* **Dimensions 28 through 52.** Sawa and Xu, §5, give positive rules of degree 9 in a list of dimensions that ends at $n=45$. The projection lemma below fills the gaps in that list. The bound 9 is new, and so are the rules for $46\le n\le52$.

* **Dimensions 53 and higher.** [Bajnok, Proposition 19](https://arxiv.org/abs/2406.04023) already gives positive rules of degree 7 from ordinary corners in every dimension $n\ge3$, and proves that ordinary corners alone never exceed degree 7. The bound 7 for exceptional orbits is new.

A different question about symmetric rules was studied at the same time. [Hoegfeldt (revision 6, 27 December 2026)](https://doi.org/10.5281/zenodo.25694383) finds the least number of symmetry orbits for fully symmetric rules on the sphere in degrees 14 through 39, with weights of either sign. The deposited file is restricted and we have read only its public abstract. By that abstract it does not treat positive weights or the restriction to one exceptional coordinate.

## Why just a few dimensions suffice

By sign symmetry odd powers in any coordinate integrate to zero. For degree $2k+1$ it suffices to integrate homogeneous polynomials of degree $2k$ exactly, since every lower even degree can be raised by multiplying by a power of $\sum u_i^2=1$. Symmetrizing gives precisely the symmetric homogeneous polynomials of degree $k$ in the variables $y_i=u_i^2$.

**Projection lemma.** Let $k\ge1$. If the family attains degree $2k+1$ in dimension $N$, it attains that degree in every $1\le n<N$. (For degree one take an antipodal pair on an axis.) Keep the first $n$ coordinates $v$ of each point, delete zero projections and map $v$ to $v/\|v\|$. Multiply its original weight by $\|v\|^{2k}$ and normalize all new weights by their sum. Testing a homogeneous polynomial of degree $2k$ before normalization gives the high-dimensional average of that polynomial of $v$. Under uniform surface measure the projected direction is uniform and independent of radius by rotational symmetry. The same test with $\|v\|^{2k}$ shows the normalizing factor is its positive spherical expectation. Projection preserves the allowed shapes, including ordinary corners when the exceptional coordinate is lost. Permutation and sign symmetry in the retained coordinates is preserved.

In detail, let $G$ be a standard Gaussian in $\mathbb R^N$, write $\pi$ for coordinate projection and put $U=G/\|G\|$. The direction of $\pi G$ is independent of both lengths $\|\pi G\|$ and $\|(I-\pi^\ast\pi)G\|$, hence of $\|\pi U\|$. Since $\|G\|$ is independent of $U$, comparison of $2k$-th moments gives the exact multiplier
$$
 Z=\mathbb E\|\pi U\|^{2k}
  =\frac{\mathbb E\|\pi G\|^{2k}}{\mathbb E\|G\|^{2k}}
  =\prod_{j=0}^{k-1}\frac{n+2j}{N+2j}.
$$
The original rule integrates this radial polynomial exactly. For each homogeneous $F$ of degree $2k$, a discarded point contributes $F(0)=0$, while a surviving point contributes its original weight times $F(v)$. The weighted sum before division by $Z$ is therefore $Z$ times the sphere average in dimension $n$. Identical projected points can be merged by adding their weights. This proves normalization, positivity and exactness, including all lower degrees by the symmetry argument above.

Thus an upper bound in a given dimension propagates upwards and a construction propagates downwards. In particular the upper bounds also preclude rules with unequal weights *within* an orbit or only a subset of its points, since symmetrization would give an orbit rule.

## The moment formulas

Use partitions $\lambda$ of $k$ into $r\le n$ positive parts. Put $m_j=\#\{i:\lambda_i=j\}$, $M=\prod_j m_j!$, $(a)_b=a(a-1)\cdots(a-b+1)$ and $D_{n,k}=\prod_{j=0}^{k-1}(n+2j)$. Write $m_\lambda(y)$ for the sum of all **distinct** monomials of this type. Then
$$
 B_\lambda=D_{n,k}\,\mathbb E\,m_\lambda(y)
 =\frac{(n)_r}{M}\prod_{i=1}^r(2\lambda_i-1)!! .
$$
Indeed the direction and length of a standard Gaussian vector are independent, with even coordinate moments $(2j-1)!!$ and radial moment $D_{n,k}$ in degree $2k$. Counting distinct monomials gives $(n)_r/M$. At an allowed point the value equals $T_{\lambda,s}(x)/(s+x)^k$, where
$$
 T_{\lambda,s}(x)=\frac{(s)_r}{M}+
        \frac{(s)_{r-1}}{M}\sum_{i=1}^r x^{\lambda_i}.
$$
The two terms distinguish whether the special coordinate is used. In the second term every occurrence of a repeated exponent is counted. These identities specify the entire calculation.

## Four obstructions

Take $P(y)=\sum_\lambda c_\lambda m_\lambda(y)$. The following lists give every coefficient, in the indicated order. For example $1123$ denotes the four parts $(1,1,2,3)$.

* At $(n,k)=(4,7)$ the partitions are $7,16,25,34,115,124,133,223,1114,1123,1222$. Use
$$
 c=(0,1,-7,12,-15,59,-218,143,208,-592,1851).
$$

* At $(5,6)$ the partitions are $6,15,24,33,114,123,222,1113,1122,11112$. Use
$$
 c=(1,-8,19,-7,55,-120,583,-95,56,132).
$$

* At $(28,5)$ the partitions are $5,14,23,113,122,1112,11111$. Use
$$
 c=(0,640,-640,-622,744,-122,273).
$$

* At $(53,4)$ the partitions are $4,13,22,112,1111$. Use
$$
 c=(479,-138,222,-7,6).
$$

In each case the uniform mean is negative but the polynomial is nonnegative at every allowed point. The table reports the integer numerator of the mean and sizes of the following exact sign check, with leaves counted over $1\le s<n$. The axis $s=0$ gives $c_{(k)}x^k\ge0$ directly.

| $n$ | Excluded degree $2k$ | $\sum c_\lambda B_\lambda$ | Maximum depth | Terminal lists |
|---:|---:|---:|---:|---:|
|4|14|$-12$|6|27|
|5|12|$-15$|7|32|
|28|10|$-1512$|10|170|
|53|8|$-4929$|13|340|

For clarity, here is a full finite certificate procedure. Start with $a_0,\ldots,a_k$ the coefficients in increasing order of $\sum c_\lambda T_{\lambda,s}(x)$, retaining zeros. Interpret the list as $H(X,Y)=\sum a_i X^iY^{k-i}$. If every entry is nonnegative, accept. Otherwise replace this list by two lists
$$
 L(a),\quad L(\operatorname{reverse}(a)),\qquad
 L(a)_i=\sum_{j=0}^i \binom{k-j}{i-j} a_j .
$$
Test both children by the same procedure up to the displayed maximum depth, marking a failure if a negative entry remains there. These are exactly the coefficients of $H(X,X+Y)$ and $H(X+Y,X)$. For $X,Y\ge0$ these substitutions cover the whole quadrant, so acceptance proves nonnegativity on the continuum, including all endpoints. Each list in the table passes. The accompanying Lean calculation checks these integer inequalities directly from the partition coefficients. A separate rational Sturm calculation in the replay also verifies that after removing endpoint zeros and any double zeros at one there are no remaining positive roots in the nonzero restrictions.

In the four-coordinate case the three starting lists are
$$
\begin{aligned}
 &(0,1,-7,12,12,-7,1,0),\\
 &(12,-128,390,-269,142,-29,2,0),\\
 &(120,-1464,4968,-2619,598,-66,3,0).
\end{aligned}
$$
Here the continuous sign test can also be done entirely by hand. Write $P_s=\sum c_\lambda T_{\lambda,s}$, so $P_0=0$. Expanding the following squares recovers the three rows above.
$$
\begin{aligned}
 P_1={}&x(x+1)\big((x^2-4x+1)^2+2x^2\big),\\
24P_2={}&8(6-32x+11x^2-x^3)^2+7(4x-13x^2+2x^3)^2\\
 &+3(-13x^2+2x^3)^2+126x^4,\\
 2P_3={}&6(-4+25x-11x^2+x^3)^2+(12-72x+13x^2)^2\\
 &+(-9x+x^2)^2+81x^2 .
\end{aligned}
$$
Delete the zero coefficient of $m_{(7)}$. In the remaining order the required moment numerators are
$$
 (124740,34020,18900,11340,7560,2700,1620,420,540,108).
$$
Their scalar product with the remaining coefficients is $-12$. Any finite positive rule of degree 14 would give nonnegative multipliers $D_{4,7} w_j/(s_j+x_j)^7$ whose weighted sum of the $P_{s_j}(x_j)$ equals $-12$. This is impossible. The Lean theorem `obstruction` proves the incompatibility of these ten equations over any linearly ordered commutative ring. The geometric reduction and the Gaussian moment formula are written arguments.

Even allowing infinitely many choices of $x$ with a positive probability distribution cannot change the sign of their average. This excludes degree 14 and hence 15 on $S^3$, answering Problem 6.1 in the negative.

For $n=3$ the elementary obstruction is
$$
 y_1y_2y_3\prod_{i<j}(y_i-y_j)^2.
$$
This is the polynomial in Heo and Xu's proof of [Theorem 2.1](https://doi.org/10.1090/S0025-5718-00-01198-4), written there on a triangle. It vanishes at every allowed shape and is positive almost everywhere on the sphere, excluding degree 18. Together with projection the upper bounds are complete.

## Matching constructions

The following are **orbit parameters** $(s,x)$ in the above convention. All weights are specified by the exact linear system below. Small decimal values are included only to show the scale of the smallest mass.

* At $(3,8)$ take
$$
 (0,1),(1,2),(1,3),(1,19),(2,1/7),(2,1),(2,5),(2,6),(2,22),(2,23).
$$

* At $(4,6)$ take
$$
 (0,1),(1,1),(1,7),(2,1/4),(2,1/3),(2,6),(2,7),(3,3),(3,4).
$$

* At $(27,5)$ take
$$
 (0,1),(1,1),(7,1/2),(12,7/2),(13,4),(24,8),(26,9).
$$

* At $(52,4)$ take
$$
 (14,2),(15,2),(49,10),(51,21/2),(51,11).
$$

Let $A_{\lambda j}=T_{\lambda,s_j}(x_j)$ for this list. Solve $Au=B$ by rational elimination and give orbit $j$ the mass
$$
 w_j=(s_j+x_j)^k u_j/D_{n,k}.
$$
By the moment equations these masses sum to one, testing $(\sum y_i)^k$. Each square system has full rank and its solution is strictly positive. The smallest masses in list order by dimension are approximately $0.002133,0.008041,0.00004141,0.02263$. The largest system has ten rows. For an alternative to solving, the Lean file stores integers $a_j,b_j,p_j$ with $x_j=a_j/b_j$ and $u_j=p_j b_j^k/d$ for one common denominator $d$ per rule. Its four equality tests verify positivity and $Au=B$ after clearing these denominators. The replay solves for the masses directly using individual monomials and also checks all lower moments.

The second replay reconstructs the masses using products of power sums $\prod_{a\in\lambda}\sum_i y_i^a$. Expanding by which factors use the same index gives a triangular change of basis ordered by number of distinct coordinates, with nonzero diagonal. It then checks all 74 projections of the last three rules down to ambient dimension three. In a uniform choice of $n$ positions, keeping $r$ ones and $e\in\{0,1\}$ exceptional coordinates has probability
$$
 \binom{s}{r}\binom{N-s-1}{n-r-e}\big/\binom Nn.
$$
Multiply this by $((r+ex)/(s+x))^k$ and divide by $Z$. With $e=0$ and $r>0$ the result has shape $(r-1,1)$. As a negative control, using exponent five in place of six for the projection from four to three, even after renormalization, loses degree twelve.

If specifically *unequal* weights are wanted, the listed rules are nonuniform. For projected rules one can perturb the exceptional coordinate of the last full-support orbit slightly while solving the same invertible system. Strict positivity persists by continuity. Choosing the perturbation to give a new projected shape and mixing the old and new projected rules with a sufficiently small positive mixing weight ensures nonuniformity.

For $n\ge53$ it suffices to use ordinary corners. This is Bajnok's construction [Proposition 19, parts 2(a) and 2(b)](https://arxiv.org/abs/2406.04023), with supports $1,k,n$ for $(n+4)/6<k<(n+4)/3$ and two supports in the boundary case. We include a short proof to keep the paper self-contained. Choose $r=\lceil(n+4)/6\rceil$. Use points supported on $1,r,n$ equal-magnitude nonzero coordinates. Let $Z$ be the reciprocal of the support size. Then $\sum y_i^2=Z$ and $\sum y_i^3=Z^2$. Since $\sum y_i=1$, matching the expectations of these two quantities suffices for every symmetric polynomial of degree at most three in $y$. The targets are
$$
 \mu=\frac{3}{n+2},\qquad \nu=\frac{15}{(n+2)(n+4)} .
$$
For $x$ one of $1,1/r,1/n$ and $a,b$ the other two, use the mass
$$
 \frac{\nu-(a+b)\mu+ab}{(x-a)(x-b)}.
$$
This is quadratic interpolation at the three points applied to the specified moments. For $x=1$ positivity or zero requires $6r\ge n+4$, for $x=1/n$ it requires $3r\le n+4$, and for $x=1/r$ it follows from $(n-1)(n-2)\ge0$ after clearing denominators. The choice of $r$ meets all conditions. Omit any zero masses. This proves the remaining lower bound.

## Consequence for rotations and limits

A unit quaternion $u=(u_0,u_1,u_2,u_3)$ maps to a rotation $R$. The uniform sphere maps to the uniform rotation measure by invariance under quaternion multiplication. Entries of $R$ are quadratic, so the degree-13 rule integrates any polynomial of degree at most six in those entries. Conversely all the products $u_i u_j$ are affine in the entries of $R$. For instance $4u_0^2=1+\mathrm{tr}(R)$, $4u_i^2=1+2R_{ii}-\mathrm{tr}(R)$ for $i>0$, and the off-diagonal sums and differences give $4u_i u_j$ or $\pm4u_0u_k$. Exact degree seven in rotation entries would integrate our obstruction of degree 14 in $u$, which is impossible. Combining antipodal copies changes none of the averages.

This is a restriction on the shape of the input quaternions. Other shapes, different sign conventions for weights, and rules exact only on particular polynomial subspaces are separate questions. The classification addresses possible accuracy without optimizing sample count. Large signed-permutation orbits can be expensive even when the list of representatives is short.
