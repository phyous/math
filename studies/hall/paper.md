## Abstract

Consider the first gap of the rectangular Hofstadter model. Plot the flux fraction against the Hall label divided by the magnetic cell size, both modulo one. If cell sizes up to $Q$ are available, we obtain the largest empty Euclidean radius
$$
 R_Q=0.7749620713\ldots\,Q^{-1/2}+O(Q^{-1}).
$$
Using only cell sizes in $[Q/2,Q]$ changes the coefficient to $0.8773826753\ldots$. The scale $Q^{-1/2}$ and the shape of the holes in this point set are due to Blomer, Risager and Shparlinski (November 2024, revised August 2025). What is new here is a uniform local law and the two constants. We prove a local distribution formula at the critical area $1/Q$, uniform in the center and allowing unequal horizontal and vertical scales. The limit around a rational pair combines an atom and a density depending on a product of coordinates. Every fixed center with at least one irrational coordinate gives uniform density. We also exhibit a single smooth sampling weight for which a sharp decay estimate on the rational profile is equivalent to the Riemann hypothesis. Both covering constants are unconditional.

## A map of the gap labels

In a square lattice with nearest-neighbor hopping, a flux fraction $p/q$ in lowest terms gives a magnetic cell with $q$ sites. We take $q\ge3$. In the orientation of [Avron, Kenneth and Yehoshua, equations (1.1)–(1.3)](https://arxiv.org/abs/1308.3334), the Chern number $c$ of the lowest gap satisfies $pc\equiv1\pmod q$. This is the established gap labeling rule. Using $c/q$ modulo one removes any choice of lift. See also [Satija](https://arxiv.org/abs/2507.13418) for the role of integer matrices in the butterfly. Our plot has **normalized Hall label** on the vertical axis, whereas the familiar butterfly plots energy.

Let $\mathcal P_Q$ contain all $(p/q,c/q)$ with this rule and $3\le q\le Q$, as points on the flat unit torus. Write $\mathcal T_Q$ for the subcollection with $q\ge Q/2$. Give one point to each reduced flux. The covering radius of a set is the greatest distance of a target to its nearest point. We obtain, with $x_0=(2+\sqrt5)^{1/4}$,
$$
 \begin{aligned}
 \operatorname{rad}(\mathcal P_Q)&=
   \frac{x_0-x_0^{-3}}{\sqrt{2Q}}+O(Q^{-1}),\\
 \operatorname{rad}(\mathcal T_Q)&=
   \frac{2}{3^{3/4}\sqrt Q}+O(Q^{-1}). \end{aligned}\tag{1}
$$

The distinction matters for parameter sweeps. Counting samples alone suggests a distance of order $1/Q$. Near certain targets, achieving twice the precision instead requires about four times the maximum cell size. This is a label coverage statement. It says nothing about gap widths, preparation of a state or visibility in a noisy device.

**Prior work.** [Blomer, Risager and Shparlinski](https://arxiv.org/abs/2411.17823), version 3 of 21 August 2025, pp. 3–4 and Theorems 1.7–1.8, study this arithmetic point set. They already identify empty regions and excess mass at scale $Q^{-1/2}$ near the origin, discuss other rational centers, and give the covering exponent with a subpower loss. [Humphries, §1.4](https://arxiv.org/abs/2003.09955), studies a single denominator. His Theorem 1.7 bounds the covering exponent there by 2 and shows that the average covering exponent is 1. Our contribution is a uniform critical-window formula for varying denominators, leading to (1) including the constants. A point family negligible in the local counting measure changes the first constant. We claim neither the scale, nor the hole structure, nor the exponent.

The covering question for a single modulus is older. A. Fujii and Y. Kitaoka, [On plain lattice points whose coordinates are reciprocals modulo a prime](https://doi.org/10.1017/S0027763000006358), Nagoya Math. J. **147** (1997), 137–146, ask for the least radius $r(p)$ of disks about the points $xy\equiv1\bmod p$ that cover $[0,p]^2$. They prove $r(p)\ll p^{3/4}\log p$, which is $p^{-1/4}\log p$ after rescaling to the unit square, and call $p^{1/2+\varepsilon}$ a reasonable conjecture. Their Section 2 proves a count in boxes of the same kind as (5) below. They name as related A. Fujii, [On a problem of Dinaburg and Sinai](https://doi.org/10.3792/pjaa.68.198), Proc. Japan Acad. Ser. A **68** (1992), 198–203. We could read only the opening paragraph of that paper. It concerns the distribution of $x_0/b$, with $x_0$ the least positive solution of $ax-by=1$, as the denominator $b$ varies too. How soon the points for one prime appear in a box is Erdős problem [445](https://www.erdosproblems.com/445): for $c>1/2$ and $p$ large, does every interval of length $p^c$ contain $a,b$ with $ab\equiv1\bmod p$. Heath-Brown proved it for $c>3/4$. Our statement is for the union over $q\le Q$, which is a different question. B. Pouly, [Modular inverses with their denominators and balanced products in progressions](https://doi.org/10.5281/zenodo.25506092) (21 December 2026), counts the points $(s/t,\bar s/t,t/Y)$, which are our pairs with the denominator added as a third coordinate, and bounds the integral of the squared counting error over translates of a cube. That is a mean-square statement over positions and cannot bound the worst position, which is what a covering radius asks about.

## What an enlarged window sees

Let $U V=Q$, $U,V\ge Q^\eta$ for fixed $0<\eta\le1/2$. Choose smooth compactly supported functions $F$ on $\mathbb R^2$ and $W$ on $(0,\infty)$. Around a possibly moving center $(\alpha,\beta)$ consider
$$
 \mathcal L=\frac1Q\sum_{q\ge3} W(q/Q)
 \sum_{pc\equiv1\bmod q}
 F\big(U(p/q-\alpha),V(c/q-\beta)\big).
$$
The inner sum uses all integral lifts $(p,c)$, so a window can cross the torus seam. Choose reduced approximations $a/b,g/d$ with
$$
 b\le\sqrt U,\quad |b\alpha-a|\le 2/\sqrt U,\qquad
 d\le\sqrt V,\quad |d\beta-g|\le 2/\sqrt V.
$$
Dirichlet approximation supplies them. Write $P=bd$, $A=U(\alpha-a/b)$, $B=V(\beta-g/d)$ and, with $\varphi$ Euler's totient, define
$$
 D_W(z)=\frac1{z^2}\sum_{k\ge1}\varphi(k)W(k/z),\quad z>0,
 \qquad D_W(0)=0.
$$

**Local theorem.** For every $\delta>0$, uniformly in the center,
$$
 \begin{aligned}
 \mathcal L={}&\frac{2}{P}F(-A,-B)\int_0^\infty W(t)\,dt\\
 &+\int_{\mathbb R^2} F(x-A,y-B)D_W(P|xy|)\,dx\,dy\\
 &+O_{W,F,\eta,\delta}\big(Q^\delta(U^{-1/2}+V^{-1/2})\big).
 \end{aligned}\tag{2}
$$
The heavy concentration at the center and the empty regions just outside it can therefore coexist. For a weight positive precisely on $1/2<t<1$ the support of the density is $P|xy|\ge1$. This is the support as a closed set. The intervals $(k,2k)$ over $k\ge1$ have union dense in $[1,\infty)$ even though the density vanishes at $P|xy|=2$.

For large $z$ one has
$$
 D_W(z)=C_W+O_W(\log(2z)/z),\qquad
 C_W=\zeta(2)^{-1}\int_0^\infty t W(t)\,dt. \tag{3}
$$
This follows by summing $\varphi(k)=k\sum_{h\mid k}\mu(h)/h$ and partial summation. In particular the density is bounded, including near zero. For a fixed rational pair we take the pair itself as approximations. At any fixed center with an irrational coordinate, $P$ tends to infinity. More generally if $P+|A|+|B|\to\infty$, the main terms of (2) converge to $C_W\int F$. To see this, take subsequences on which each parameter is bounded and convergent or diverges in absolute value. After translating the integration variables, the argument of $D_W$ tends to infinity almost everywhere. The atom also vanishes. Dominated convergence proves the assertion.

## Changing coordinates near the center

Choose integers $u,v$ with $a u\equiv1\bmod b$, $g v\equiv1\bmod d$, taking zero for modulus one. Use representatives $0\le u<b$, $0\le v<d$. The determinant-minus-one matrix
$$
 M=\begin{pmatrix}q&c\\p&(pc-1)/q\end{pmatrix}
$$
parametrizes our points exactly. Change both frames by
$$
 \begin{pmatrix}l&j\\i&k\end{pmatrix}
 =
 \begin{pmatrix}(1-au)/b&u\\-a&b\end{pmatrix}
 M
 \begin{pmatrix}(1-gv)/d&v\\-g&d\end{pmatrix}^{\!T}.
$$
Both change matrices have determinant one. The new variables satisfy
$$
 \begin{gathered}
 ij-kl=1,\qquad r=bp-aq=di-vk,\qquad s=dc-gq=bj-uk,\\
 q=P l-dui-bvj+uvk,\qquad rs=P+kq. \end{gathered}\tag{4}
$$
The two window coordinates before subtracting $A,B$ are $Ur/(bq)$ and $Vs/(dq)$. If $k=0$, then $i=j=\pm1$. In each family $q$ runs through a progression of step $P$ and the window coordinates are $O(V^{-1/2})$ and $O(U^{-1/2})$ on the support of $W$. A Riemann sum gives the first term in (2) with the stated error, since $P\le\sqrt Q$.

For $k\ne0$ only $ij\equiv1\bmod |k|$ remains, and $l$ is determined. Use the real change of variables
$$
 X=\frac{k U}{b s},\qquad Y=\frac{k V}{d r},\qquad
 t'=\frac{k}{P X Y}=\frac{rs}{kQ}.
$$
Terms with $r s=0$ have $q\le P$ and disappear for large $Q$. The true $t=q/Q$ is $t'-P/(kQ)$ and the true coordinates before translation are $X t'/t,Y t'/t$. On the support of either the original or the approximating weight,
$$
 |X|\ll1+|A|,\quad |Y|\ll1+|B|,\quad
 |k|\ll P(1+|A|)(1+|B|)\ll\sqrt Q .
$$
Here $t,t'$ stay in a fixed compact subinterval of the positive axis. The errors in the three arguments are $O(Q^{-1/2})$ since $b(1+|A|)\ll\sqrt U$ and $d(1+|B|)\ll\sqrt V$. We may consequently use the weight
$$
 H_k(i,j)=F(X-A,Y-B)W(k/(PXY)).
$$
The sum of the absolute errors divided by $Q$ is $O(Q^{-1/2})$. For the count needed in this estimate apply the next argument directly with smooth nonnegative majorants in slightly enlarged fixed supports. That argument uses only $H_k$, and bounds the normalized count by a constant.

## A uniform estimate for the transformed sums

For a rectangle with real side lengths $L_1,L_2$ and $h=|k|$, we use the elementary completion estimate
$$
 \#\{(i,j)\text{ in rectangle}:ij\equiv1\bmod h\}
 =\frac{\varphi(h)}{h^2}L_1L_2+
 O_\epsilon\left(h^\epsilon\left(\sqrt h+\frac{L_1+L_2}{h}\right)\right).
 \tag{5}
$$
For $h=1$ this is direct. Otherwise separate full periods on both sides. Pairs of full periods give the exact main term. For a full period against a remainder count units on an interval by inclusion-exclusion, with error bounded by the divisor count. For two remainders complete their interval indicators modulo $h$. The constant term gives the main term up to bounded rounding errors. The other terms use the Weil bound for Kloosterman sums, [Blomer et al., equation (1.4)](https://arxiv.org/abs/2411.17823). With frequencies represented by $|m|,|n|\le h/2$ the terms are bounded by
$$
 \frac{O(\sqrt h\,\tau(h))\gcd(m,n,h)^{1/2}}
 {(1+|m|)(1+|n|)} .
$$
Sum first over multiples of each common divisor $e\mid h$, omitting $(0,0)$. At least one nonzero frequency earns $1/e$ in the harmonic sum, giving at most $O(\sqrt h\,\tau(h)^2\log^2(2h))$. This proves (5).

For $H_k$ the support in $(i,j)$ lies in a box with
$$
 |i|\ll Q/\sqrt U,\qquad |j|\ll Q/\sqrt V.
$$
Indeed $r\ll b V(1+|A|)$ and $s\ll d U(1+|B|)$, and (4) recovers $i,j$. Also
$$
 \int_{\mathbb R^2}|\partial_i\partial_j H_k|\,di\,dj
 \ll \log^2(2Q). \tag{6}
$$
To see this, work on each sign rectangle of $(r,s)$. The two separate reciprocal coordinate changes cancel the Jacobians in the mixed derivative integral. The weight is smooth and zero near the singular lines for fixed $Q,k$. In $X,Y$ the chain rule gives a bound by
$C(1+1/|X|)(1+1/|Y|)$ on a translated rectangle of bounded sides. Both absolute arguments are at least a constant times $1/Q$, since $P|XY|\gg1$ and the coordinates are $O(\sqrt Q)$. This proves (6).

Twice integrating by parts, or representing a weight by its mixed derivative against rectangle indicators, now permits replacement of the congruence sum by $\varphi(h)/h^2$ times the integral. The total absolute error divided by $Q$ is bounded by a constant times
$$
 \frac{Q^{\delta/2}}{Q}
 \sum_{1\le h\ll\sqrt Q}
 \left(\sqrt h+\frac{Q/\sqrt U+Q/\sqrt V}{h}\right)
 \ll Q^\delta (U^{-1/2}+V^{-1/2})
$$
using a sufficiently small $\epsilon$ in (5). Finally the absolute Jacobian for $(X,Y)\mapsto(i,j)$ is $Q k^2/(P^2 X^2Y^2)$. Exactly one sign of $k$ contributes at each pair of nonzero coordinates. Summing gives the density in (2). This integral is bounded by (3) for the majorants as well, justifying the earlier replacement. The local theorem follows.

## From the local measure to actual holes

Set $U=V=\sqrt Q$. A fixed positive weight on $(1/2,1)$, smooth and zero outside, suffices. Any sequence of centers staying a positive scaled distance from $\mathcal T_Q$ must, after passage to a subsequence, lie at bounded scaled distance from a **fixed rational pair**. Indeed the other possibility in (2) gives positive limiting mass in every small disk about the moving center. When $P,|A|,|B|$ stay bounded, reduced approximations modulo one take only finitely many values.

Fix such a rational pair and use coordinates enlarged by $\sqrt Q$ about it. Formula (2) shows that every neighborhood of each point in
$$
 \mathcal S_P=\{(0,0)\}\ \cup\ \{(x,y):|xy|\ge1/P\}
$$
contains a point of $\mathcal T_Q$ for all sufficiently large $Q$. Indeed either the atom or a positive part of the density contributes. In particular the limiting upper bound on any scaled hole near the rational pair is the maximum distance to this closed set.

For $P=1$ we must also account for the smaller denominators allowed in $\mathcal P_Q$. The points $(\pm1/q,\pm1/q)$ with equal signs approach every point of the diagonal $y=x$ in the enlarged coordinates. This family has zero limiting mass away from the origin in (2). To see why no further points can fill the decisive region, use the lifts $p,c$ nearest zero. Either $pc=1$ or
$$
 |xy|=Q |pc|/q^2\ge Q(q-1)/q^2\ge1-1/Q \tag{7}
$$
for $q\le Q$. For $\mathcal T_Q$ the first possibility stays within $2\sqrt2/\sqrt Q$ of the origin in enlarged coordinates. For $\mathcal P_Q$ it lies exactly on the diagonal.

### Computing the two constants

In the first quadrant the set $K=\{x,y>0:xy\ge1\}$ is closed and convex. For a target $(u,v)$ put $s=|u|+|v|$. Its distance to the four hyperbolic regions equals the distance of $(|u|,|v|)$ to $K$. Convexity of distance to $K$ and symmetry in the coordinates bound this by the distance $d(s)$ from $(s,0)$ to $K$. Distance to the origin is at most $s$. Distance to the diagonal is at most $s/\sqrt2$. All these bounds are attained on the positive horizontal axis. Thus the two maxima are those of $\min(s,d(s))$ and $\min(s/\sqrt2,d(s))$.

The nearest point is $(x,1/x)$ with $x\ge1$ determined by $s=x-x^{-3}$. Indeed the squared distance to $(z,1/z)$ minus that to $(x,1/x)$ is
$$
 (z-x)^2\left(1+\frac{2z+x}{z^2 x^3}\right)
$$
for $z>0$. Thus $d(s)^2=x^{-6}+x^{-2}$ decreases with $s$. The equality $s=d(s)$ gives $x^4=3$. The equality $s/\sqrt2=d(s)$ gives $x^8-4x^4-1=0$. These yield the constants in (1). For $P\ge2$, the maximum distance to $\mathcal S_P$ is at most $2/(3^{3/4}\sqrt2)$ by dilation. This is strictly smaller than **both** constants. Hence the only possible worst rational center is the origin modulo one.

### Controlling the error

Lower bounds follow by taking the maximizing axis targets just found. Equation (7) restricts other points to the slightly enlarged hyperbolic regions, which change the nearest distance at those targets by $O(1/Q)$ in enlarged coordinates. The exceptional points lie on the diagonal or within $O(Q^{-1/2})$ of the origin as appropriate. These estimates give the required lower bounds and work across torus seams by choosing local lifts.

By the compactness argument any maximizing target is within a fixed bounded enlarged box around the origin for all sufficiently large $Q$. Otherwise take a sequence escaping every such box. Its scaled distances are bounded below by the corresponding positive constant in the limit. Passing to a subsequence as above forces $P\ge2$ and contradicts the strict gap just proved.

On this fixed box the part of the hyperbola $|xy|=1$ needed for nearest boundary points is compact. Each such point has a sample within $O(Q^{-1/2})$ in enlarged coordinates. Round $x\sqrt Q,y\sqrt Q$ towards zero to integers $p,c$ and, if needed, decrease one magnitude by one so that $q=|pc-1|\le Q$. Then $q=Q+O(\sqrt Q)$, lies in the upper half and gives the claim. For $\mathcal P_Q$, the sampled diagonal is also $O(Q^{-1/2})$ dense on every compact segment by rounding $q=\sqrt Q/|x|$ to a nearby integer capped at $\lfloor Q\rfloor$, also using this cap at zero. For $\mathcal T_Q$ just take $q=\lfloor Q\rfloor$ for the atom.

For precision, targets outside the hyperbolic boundary on the side $|xy|>1$ must be handled as well. Any sequence of maximizing targets has only limits attaining the corresponding strictly positive maximum distance to $\mathcal S_1$ or to its union with the diagonal, by (2) and the lower bounds. Thus all such targets are eventually strictly inside $|xy|<1$. Their nearest hyperbolic points lie on the boundary. The preceding rounding bounds therefore apply. Rescaling to the original torus proves (1).

## A separate arithmetic prediction

The [ordinary Riemann hypothesis clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) in the proposed release has a precise implication for the return to uniform density away from a rational center. It concerns the limiting density, with the local scaling limit taken first. We give a converse for a single sampling weight.

Let $Z=\sum_{j\ge1}Z_j$ be a sum of independent variables uniform on $[0,a_j]$ with $a_j=2^{-j}\log 2$. Denote its density by $w$ and set $W(t)=w(-\log t)$. This is smooth and supported on $[1/2,1]$. Indeed the Fourier transform of the convolution decays faster than any power by using the first arbitrarily many interval factors. The interior density is positive by convolving finite positive densities with the remaining tail, whose support shrinks to zero. Its Mellin transform is
$$
 \widehat W(s)=\int W(t)t^{s-1}\,dt
 =\prod_{j\ge1}\frac{1-e^{-s a_j}}{s a_j}.
$$
There are no zeros for $\Re s>0$ since the factors are nonzero there and their deviations from one are absolutely summable.

**Proposition.** For this one weight the estimate
$$
 D_W(z)-C_W=O_\epsilon(z^{-3/2+\epsilon})
 \quad\text{for every }\epsilon>0,\quad z\to\infty
 \tag{8}
$$
is equivalent to the ordinary Riemann hypothesis.

For $\Re s>2$ the Mellin integral of $z^2D_W(z)$ against $z^{-s-1}\,dz$ equals
$\widehat W(s)\zeta(s-1)/\zeta(s)$ by the divisor identity in (3). Under the hypothesis move the inversion line to $1/2+\epsilon$, $0<\epsilon<1/2$. Only $s=2$ contributes a pole with residue $C_W$. The reciprocal zeta factor grows at most polynomially on this closed strip. For instance at large height $t$ take an analytic logarithm in the disk about $2+it$ of radius $3/2-\epsilon/2$, normalized by the absolutely convergent series at the center. Its real part is $O_\epsilon(\log |t|)$ from above by the polynomial growth of zeta. Borel–Carathéodory on the smaller disk of radius $3/2-\epsilon$ gives the same bound on the magnitude of the logarithm. Farther right the series suffices. Rapid decay of the weight transform justifies the shift, giving (8).

Conversely (8) continues that Mellin integral, after subtracting $C_W/(s-2)$ from the tail starting at one, analytically to $\Re s>1/2$. No zero of $\zeta(s)$ in $1/2<\Re s<1$ can cancel, since $\zeta(s-1)$ has no zeros there by the functional equation and the sampling transform does not vanish. Symmetry finishes the proof. The number-theoretic mechanism is the classical totient Dirichlet series. The reason it occurs in this problem is the derived critical profile (2).

## Numerical and formal checks

We compared the gap labels against a direct calculation from the lowest eigenvectors of the magnetic Bloch Hamiltonian. The diagonal is $2\cos(2\pi p j/q+k_y)$, adjacent entries are one, and the $(0,q-1)$ entry is $e^{ik_x}$ with the conjugate reverse. We multiplied normalized neighbor overlaps around each elementary square and summed their principal phases as in [Fukui, Hatsugai and Suzuki](https://arxiv.org/abs/cond-mat/0503172). All 40 coprime cases with $3\le q\le11$ agreed on both $31^2$ and $55^2$ meshes. This numerical check catches orientation errors and is separate from the covering proof.

We independently enumerated (4) in four local windows, including pairs $(1/3,1/2)$ and $(2/5,1/3)$. The transformed and original lists agreed exactly. For the finite covering experiment, a spatial tree suggested nearby sites in dyadic squares. We bounded the farthest possible distance throughout every terminal square using a single site and integer inequalities. Each proposed lower bound was checked against every point using integer arithmetic. Here are the resulting enclosures of $\sqrt Q$ times the covering radius.

| Maximum cell size | All sizes from three | Upper half only |
|--:|--:|--:|
| 64 | 0.795371 to 0.797232 | 0.838242 to 0.840103 |
| 256 | 0.777279 to 0.779140 | 0.846317 to 0.848178 |
| 1024 | 0.778921 to 0.780782 | 0.861275 to 0.863136 |
| Limit | 0.774962… | 0.877383… |

The all-size estimates are already nonmonotone at these cutoffs. Fitting one smooth trend could obscure the difference between the two limits. The upper-half enclosures are still about 1.7 percent below $0.877383\ldots$ at $Q=1024$, and they rise with $Q$ across the three cutoffs. The finite values are consistent with the constants but do not confirm them. The constants come from the proof and not from the table. For $Q=1024$ the 318,962 points in the full set are sufficient for this check. A second control uses only the upper half. In a square of side $1/\sqrt Q$ about the origin the count divided by $Q$ is 1.001953125, compared with 0.21875 at $(\sqrt2,\sqrt3)$ modulo one and a uniform prediction $9/(4\pi^2)\simeq0.2280$. Only the two unit diagonals contribute to the central square, as required by (7).

Lean verifies the coordinate identity, the squared-distance factorization and the two polynomial conditions for the constants. The counting, compactness, optimization and Mellin arguments are written proofs. We have not inferred any statement about zeros of zeta from finite data.
