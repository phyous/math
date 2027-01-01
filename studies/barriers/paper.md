## Abstract

Let $Q$ be any open subset of $\mathbb R^n$, $n\ge2$, of finite inradius $r$. The unit disk cotangent bundle of $Q$ admits an exact symplectic embedding into the standard cylinder of area $C_n r$. This is one map on the whole bundle, including for unbounded $Q$ of infinite volume. Thus every normalized symplectic capacity is comparable with the inradius, with constants independent of the shape and of the capacity. We also give a uniform version for puncture sets with position errors.

As a consequence, removing finitely many parallel Lagrangian fibers from a bounded region can make all normalized capacities small at once, answering Question 1.2 of Vicente in these dimensions with one cylindrical embedding. Earlier displacement-energy estimates already handle capacities dominated by that energy. For any fixed bounded region with interior, the least number of fibers for cylinder area $\varepsilon$ has order exactly $\varepsilon^{-n}$. A construction of Opshtein and Schlenk already gives this order in dimension four. Our proof uses a single winding and a shear built from balanced ternary digits. Its cost per turn stays bounded independently of the number of overlapping sheets.

## 1. The question and the quantitative answer

Write $q,p\in\mathbb R^n$ for position and momentum, with $\omega=\sum_i dq_i\wedge dp_i$ and $\alpha=\sum_i p_i\,dq_i$. Exact means that the pullback of the target $\alpha$ differs from the source $\alpha$ by an exact one-form. A fiber is the plane over one position, with all momenta allowed. A ball or cylinder is indexed by the area of the disk factor,
$$
 Z(A)=\{(q,p):\pi(q_1^2+p_1^2)<A\},\qquad
 B(A)=\{(q,p):\pi(|q|^2+|p|^2)<A\}.
$$
Use capacities monotone under symplectic embeddings and normalized to $A$ on both of these sets. Write
$$
 D^*Q=\{(q,p):q\in Q,\ |p|<1\},\qquad
 r(Q)=\sup_{q\in Q}\operatorname{dist}(q,\mathbb R^n\setminus Q).
$$

**Theorem 1.** For each $n\ge2$ there is a finite $C_n$ such that, whenever $Q$ is nonempty and open with $r(Q)<\infty$, there is an exact symplectic embedding
$$
 D^*Q\longrightarrow Z(C_n r(Q)).
$$
In particular every normalized symplectic capacity satisfies
$$
 \pi r(Q)\le c(D^*Q)\le C_n r(Q).
 \tag{1}
$$
For momenta of norm below $M$ the two bounds are multiplied by $M$. The lower bound follows by taking a position ball of radius $s<r(Q)$ and a momentum ball of radius one. A translation and reciprocal scaling of the two coordinate groups exhibit a round ball of radius $\sqrt{s}$ inside this product. To scale the momentum bound in an exact embedding, divide momenta by $M$, perform the embedding and dilate the entire target by $\sqrt M$. The conformal factors of the two changes cancel.

[Irie, Theorem 1.1](https://arxiv.org/abs/1106.2199) gives an upper bound of the same order on displacement energy for unit disk cotangent bundles, even over noncompact Riemannian manifolds. See also [Irie, Theorem 1.6](https://arxiv.org/abs/1211.2184) on the Floer–Hofer capacity between $2r$ and $2(n+1)r$ for bounded smooth Euclidean domains. Indeed, for any capacity bounded by a fixed multiple of displacement energy on these domains, Irie's first estimate and the finite net used below already give the small-capacity conclusion after deletion. Enclose the bounded momenta in a fixed ball and make the inradius of the punctured position domain small. A fixed dilation of momenta scales both quantities by its factor. The issue left by this argument is whether the whole bundle can be embedded into a narrow cylinder. Such an embedding controls even the cylindrical capacity and requires no smoothness of the boundary. We work over Euclidean subsets.

**Corollary 2.** Let $X\subset\mathbb R^{2n}$, $n\ge2$, be bounded with nonempty interior. The minimum number $N_X(\varepsilon)$ of fibers whose deletion admits an exact symplectic embedding of the remainder into $Z(\varepsilon)$ satisfies
$$
 c_X\varepsilon^{-n}\le N_X(\varepsilon)\le C_X\varepsilon^{-n}
 \tag{2}
$$
for all sufficiently small $\varepsilon>0$. For a general subset the embedding is required on an open neighborhood of the remainder. The lower bound holds even for reducing any one normalized capacity to $\varepsilon$ and the upper bound holds without interior.

[Vicente, Question 1.2, p. 2](https://arxiv.org/abs/2507.20222) asks whether a compact domain can be made arbitrarily small in a given normalized capacity by removing finitely many fibers. His Theorems 1.5 and 1.6 compute particular capacities for a single hole or fiber. Taking $\varepsilon/2$ in (2) gives a single collection working simultaneously for all such capacities. The dimension-two analogue for removing lines fails since area is a normalized capacity and does not decrease.

**Proof of the corollary.** Enclose $X$ in a product of bounded open balls in position and momentum. Delete in the first ball a net of mesh $\delta$, consisting of $O_X(\delta^{-n})$ points. The punctured ball has inradius at most $\delta$, so a sufficiently small fixed multiple of $\varepsilon$ works for $\delta$ by (1). Conversely, put a product of open balls of radii $b,c>0$ inside $X$. Among positions in the concentric ball of radius $b/2$, some point has distance greater than $d=b/(4(N+1)^{1/n})$ from any $N$ deleted positions, by volume comparison. This leaves a product of radii $d,c$, so $\varepsilon\ge\pi dc$. This proves (2). $\square$

[Haim-Kislev, Hind and Ostrover, Theorem 1.3](https://arxiv.org/abs/2301.01822) obtain arbitrarily small capacities in all these dimensions using parallel **symplectic** hyperplanes of real codimension two. See also their [quantitative results](https://arxiv.org/abs/2404.19396). Our planes are Lagrangian of codimension $n$. Stabilizing a four-dimensional construction by taking products with free coordinates does not give these planes.

[Opshtein and Schlenk, Theorem 6 and §1.4](https://arxiv.org/abs/2407.09408) give exact embeddings after deleting products of regular planar grids in dimension four. This covers parallel chords cutting each of two padded disks into strips of area at most $\varepsilon/3$. At each endpoint the chord and boundary are transverse and can be straightened to perpendicular axes in area coordinates. Indeed first straighten both curves smoothly, then integrate the positive area density in one coordinate, preserving the two axes. There are $O(\varepsilon^{-1})$ chords per disk, giving the upper bound of (2) for $n=2$.

## 2. Opening the holes and winding

Write $q=(x,y,z)$ with $z\in\mathbb R^{n-2}$, possibly absent. The winding period is $a>0$. In scaled variables
$$
 t=x/a,\quad Y=y/a,\quad Z=z/a
$$
consider the grid
$$
 \Lambda=\tfrac12\mathbb Z\times\mathbb Z^{n-1}.
$$
We prove the embedding whenever each site of $a\Lambda$ has an omitted position at distance at most $a/1000$. This includes positions outside $Q$ itself. Taking $a=1000r(Q)$ suffices since the closed complement admits nearest points. The construction also works if arbitrary errors of that size are made in a prescribed array of deletions.

Select one omitted position per site. Their separations are at least $0.498a$. Open each puncture to a missing closed ball of radius $b=0.11a$ by a radial diffeomorphism supported within radius $3b/2$. More explicitly the inverse, from the outside of the ball to the punctured space, sends radius $s>b$ to
$$
 s-b+b\int_0^{2(s-b)/b}\zeta(v)\,dv
$$
where $\zeta$ is a nonnegative smooth bump supported in $(0,1)$ of integral one and supremum at most two. The radial derivative is between one and five, and the tangential stretch is at most one. All supports are disjoint and locally finite. The forward cotangent lift preserves $\alpha$ and multiplies momentum norms by at most five, using the transpose of the inverse derivative. In the resulting coordinates,
$$
 |p|\le5,\qquad \operatorname{dist}((t,Y,Z),\Lambda)>0.109 .
 \tag{3}
$$

Next shear the momenta by a single smooth function of position,
$$
 (q,p)\longmapsto(q,P)=(q,p+\nabla H(q)).
$$
This adds $dH$ to the primitive. Given a bound $|P_x|\le B$, replace $(x,P_x)$ by a planar pair with polar angle and half squared radius
$$
 \theta=2\pi x/a,\qquad I=a(B+1-P_x)/(2\pi).
 \tag{4}
$$
Then $dI\wedge d\theta=dx\wedge dP_x$. In the plane the primitive equals $-I\,d\theta$ up to an exact differential. Its pullback differs from $P_x\,dx$ by $-(B+1)dx$ up to an exact differential. The cylinder area is at most $a(2B+1)$.

A coincidence requires $y,z$ equal and the two $x$ coordinates equal modulo $a$. If they are distinct, write them as $x,x+ka$ with $k$ a positive integer. It suffices to have
$$
 \|\nabla H(x+ka,y,z)-\nabla H(x,y,z)\|_\infty>10.
 \tag{5}
$$
The original momenta after lifting cannot compensate for such a difference. For identical $q$ we already have injectivity, so the local symplectic map will be an embedding. Our task is to obtain (5) while bounding the $x$ derivative, with no restriction on the other derivatives or on $k$.

## 3. A shear with infinitely many turns

We first use just $(t,Y)$. We will construct a locally Lipschitz function $F$ with
$$
 |F(t+k,Y)-F(t,Y)|\le4k,\qquad
 \|\nabla(F(t+k,Y)-F(t,Y))\|_\infty\ge 1/25
 \tag{6}
$$
for every positive integer $k$. The gradient assertion and smoothness are required only at distance greater than $0.1$ from $\tfrac12\mathbb Z\times\mathbb Z$. Think of starting with $tT(Y)$, where $T$ is a triangular wave. The transverse derivative then separates the turns except at the corners. A direct smooth rounding would lose separation there. We instead round different digits of the turn number at different scales.

Choose a smooth positive function $v$ on $[0,1]$ between $1/3$ and one, equal to $1/3$ on $[0,1/5]$ and one on $[4/5,1]$. Define the continuous two-periodic $T$ with $T(0)=0$ and
$$
 T'(h+s)=(-1)^h v(s)\qquad (0<s<1,\ h\in\mathbb Z).
$$
Thus $0\le T\le1$. With $\sigma=(-1)^h$ and $0\le r\le1/5$,
$$
 T(h-r)=T(h)+\sigma r,\qquad T(h+r)=T(h)+\sigma r/3 .
 \tag{7}
$$

Let $J_0$ agree with $-u/3$ up to $u=0.10$, with $u$ from $0.18$ onward, and interpolate linearly from each endpoint to $(0.125,-0.125)$. Let $J$ be its convolution with an even nonnegative smooth probability kernel supported in $[-10^{-4},10^{-4}]$. The following properties follow from the four slopes $-1/3,-11/3,61/11,1$.
$$
 \begin{array}{ll}
 J(u)=-u/3\quad(u<0.0999),& J(u)=u\quad(u>0.1801),\\
 J'(u)\le-1/3\quad(u\le0.1249),&
 J'(u)\ge1\quad(u\ge0.1251),\\
 J(u)<-0.123\quad(|u-0.125|\le10^{-4}),&
 |J(u)|\le u\quad(u\ge0).
 \end{array}
 \tag{8}
$$
For the last two assertions use the Lipschitz bound six and $|J_0(u)|\le u$ for $u\ge0$, with exact linearity near zero. Also $|J(u)-uJ'(u)|\le1$. Each affine piece of $J_0$ has intercept of magnitude at most $9/11$, and convolution changes the averaged intercept by at most $6\cdot10^{-4}$.

Write
$$
 m=\lfloor t\rfloor,\quad \lambda=\operatorname{dist}(t,\mathbb Z),\quad
 m=\sum_{j\ge0} b_j(m)P_j,\qquad b_j(m)\in\{-1,0,1\},\quad P_j=3^j .
$$
These are finite balanced ternary expansions, including for negative $m$. They follow by repeatedly subtracting the unique signed residue and dividing by three. For $h=\lceil Y\rceil$, $\sigma=(-1)^h$ and $\lambda>0$ put
$$
 u_j=P_j(h-Y)/\lambda,\qquad
 G_j=P_jT(Y)+\sigma\lambda[J(u_j)-u_j].
$$
At $\lambda=0$ set $G_j=P_j T(Y)$. A correction is possible only within $0.09005$ to the left of an integer $h$. There the formula simplifies by (7) to
$$
 G_j=P_jT(h)+\sigma\lambda J(u_j).
$$
Set
$$
 F(t,Y)=(t-m)G_0+\sum_{j\ge0}b_j(m)G_j .
 \tag{9}
$$

This sum is locally finite. For $Y$ near a given integer and $\lambda>0$ bounded away from zero, every participating term has the same linear formula on both sides of the integer, by the slope $-1/3$ in (8) and the right slope in (7). This is why the fractional part of the turn multiplies $G_0$ as well. Near a time seam $t\in\tfrac12\mathbb Z$ outside the excluded disks the corrections vanish and $F=tT(Y)$, with $Y$ nonintegral. Thus $F$ is smooth where asserted. It is locally Lipschitz everywhere since each corrected term has bounded derivatives on either side of the seams on a compact set and (9) matches continuously at integral $t$. In more detail each $Y$ derivative costs at most $6P_j$ and the $\lambda$ derivative is bounded by one. Only one $u_j$ can be in the interval $[0.0999,0.1801]$ where the latter derivative can be nonzero. Since $|G_0|\le2$ and the combined coefficient of $G_0$ is bounded by two, $|\partial_t F|\le4$ wherever smooth. The same bound on each smooth interval along a fixed $Y$ gives the first assertion of (6) everywhere.

## 4. Separation of all the sheets

For a shift $k>0$ write $D_k=F(t+k,Y)-F(t,Y)$. The fractional terms cancel because $k$ is integral. The digit differences
$$
 d_i=b_i(m+k)-b_i(m)
$$
are in $[-2,2]\cap\mathbb Z$ and sum with weights $P_i$ to $k$. Near time seams in the allowed region, or away from the modified corners, $D_k=kT(Y)$, with $|T'(Y)|\ge1/3$. At $Y=h$ itself and off the seams the common linear extension gives $|\partial_Y D_k|=k/3$.

Now work inside a modified corner with $\lambda>0$, away from time seams. If every $u_i$ is outside $[0.0999,0.1801]$, the contribution of each digit to the transverse slope, up to a common sign, is $d_i P_i$ on higher digits and $-d_i P_i/3$ on lower ones. The higher sum is a multiple of the first higher power, while the absolute value of the lower sum before division by three is at most that power minus one. Thus the slope has magnitude at least $1/3$, including when the higher sum is zero.

It remains to handle one active index $i$. Write
$$
 P=P_i,\quad u=u_i,\quad m_+=\sum_{j>i}d_jP_j/P,\qquad
 l=\sum_{j<i}d_jP_j/P .
$$
Here $|l|\le1-1/P$, $m_+$ is a multiple of three and $k=P(m_++d_i+l)>0$. Hence either $m_+\ge3$ or $m_+=0$ and $d_i\ge0$. We have
$$
 D_k=kT(h)+\sigma\lambda E(u),\qquad
 E(u)=(m_+-l/3)u+d_i J(u).
 \tag{10}
$$
The two derivative magnitudes are
$$
 P|E'(u)|,\qquad |E(u)-uE'(u)|.
$$

If $m_+\ge3$, the bound $|J(u)|\le u$ gives $E(u)\ge(3-1/3-2)u>0.06$. Either the transverse derivative already has magnitude at least $1/25$ or the time derivative has magnitude at least $0.06-0.1801/25>1/25$. If $m_+=d_i=0$ the transverse magnitude is $k/3$. Otherwise $m_+=0$ and $d_i\ge1$. For $u\le0.1249$, (8) implies $P E'(u)\le-P(l+d_i)/3=-k/3$. For $u\ge0.1251$ we have $E'(u)\ge2/3$. In the intervening interval $E(u)\le0.1251/3-0.123<-0.06$. The same alternative between the two derivatives applies. This proves (6) for every shift on the entire line, with one common function.

## 5. Additional coordinates and completion of the embedding

We must handle the positions where two coordinates approach a singularity but another coordinate is far from a grid point. For $n=2$ just put $\mathcal F=F$. For $n>2$ set
$$
 V(Z)=\sum_{i=1}^{n-2}\sin^2(\pi Z_i),\quad
 L=40000n,\qquad
 \mathcal F=\chi(V)F(t,Y)+Lt\sum_{i=1}^{n-2}\cos(\pi Z_i).
$$
Choose a smooth cutoff $0\le\chi\le1$ that equals one up to $0.0004$, vanishes from $0.0016$ onward and satisfies $|\chi'|\le4000$. A smoothed linear transition inside the indicated interval suffices. For $V\le0.0016$ the distance from $Z$ to the integer lattice is at most $\sqrt V/2\le0.02$. Thus in (3) the pair $(t,Y)$ is farther than $0.1$ from its half-step grid. In particular $\mathcal F$ is smooth on the whole allowed region.

For $V\le0.0004$ the first two derivatives of the shifted difference have the lower bound (6) in sup norm. For larger $V$ some $|\sin(\pi Z_i)|>0.02/\sqrt{n-2}$. The corresponding derivative of the difference is
$$
 \pi\sin(\pi Z_i)\left[2\chi'(V)\cos(\pi Z_i)D_k-Lk\right].
$$
By (6) its magnitude is at least $\pi|\sin(\pi Z_i)|(L-32000)k>1/25$. This argument uses the value bound on $D_k$ even where the two-coordinate function need not be smooth. There the cutoff vanishes locally. We also have $|\partial_t\mathcal F|\le4+40000n(n-2)$.

Finally take $H(q)=1000a\mathcal F(x/a,y/a,z/a)$. The shift separation in (5) is at least 40. The constant $B=5+1000(4+40000n(n-2))$ works in (4). This proves Theorem 1 with $C_n=1000(2B+1)$. The numerical constant is deliberately loose. It is the linear dependence on the inradius that (1) shows cannot improve in order.

## 6. A second construction by alternating holes

For comparison here is a simpler independent construction for the unit box $|q|_\infty,|p|_\infty<1$, sufficient for the qualitative existence question. It uses a globally smooth trigonometric shear and opens the punctures into balls beforehand. The price is a larger number of planes. This proof is also useful for checking why the two preimages of a possible intersection must be treated together.

Write $q=(x,y)$ with $y\in\mathbb R^{n-1}$ for this section only. Choose $0<a<1/10$ and set
$$
 \beta=\frac\pi8,\qquad
 \delta=\frac{a^2}{10^5n},\qquad r=\frac{\delta a}{1000}.
$$
We will specify punctures separated by more than $3r$. Open each to a missing closed ball of radius $r$ by a radial diffeomorphism supported in the ball of radius $3r/2$. For clarity the **inverse**, from outside the missing ball to the punctured space, sends radius $s>r$ to
$$
 s-r+r\int_0^{2(s-r)/r}\chi(v)\,dv
$$
where $\chi$ is a nonnegative smooth bump supported in $(0,1)$ of integral one and supremum at most two. Its radial derivative is between one and five, and its tangential stretch is at most one. The forward cotangent lift therefore sends the unit box to $|q|_\infty<2$, $\|p\|_2\le M=5\sqrt n$, avoiding the designated closed balls. Use the new coordinates for the shear and take
$$
 H(x,y)=\sum_{j=1}^{n-1}\cos(2\pi y_j/\delta+\beta x).
$$
Equation (4) works with $B=M+(n-1)\beta$.

Consider a possible overlap at $x,x+ka$ where $k>0$ and $ka\le4$. Each transverse component of the shear difference equals
$$
 -\frac{4\pi}{\delta}\sin(\beta ka/2)
 \cos\big(2\pi y_j/\delta+\beta(x+ka/2)\big).
$$
Since $\sin(\beta ka/2)\ge ka/8$, cancellation forces every displayed cosine to have magnitude at most $4M\delta/(\pi ka)$. Distance to the nearest cosine zero is bounded by $\pi/2$ times this magnitude. Hence $y$ must be within Euclidean distance $M\sqrt n\,\delta^2/(\pi ka)<r/30$ of some
$$
 Y_{k,m}(x)=\delta\left(\tfrac14-\tfrac{x+ka/2}{16}+\tfrac{m_j}{2}\right)_{j=1}^{n-1},
 \qquad m\in\mathbb Z^{n-1}.
 \tag{11}
$$
These lines have slope norm at most $1/1000$. We include the labels $-k$ as well since $Y_{k,m}(x)=Y_{-k,m}(x+ka)$. At a common horizontal coordinate two distinct signed labels give transverse separation at least $\delta a/32$. Indeed a nonzero difference in an integer $m_j$ contributes at least $\delta/2$, of which the signed shift can cancel at most $\delta/4$.

For positive $k$ place centers along the mesh $x_i=1.6ri$ for $i\in\mathbb Z$. Use
$$
 (x_i,Y_{k,m}(x_i))\ \text{for even }i,\qquad
 (x_i+ka,Y_{k,m}(x_i))\ \text{for odd }i,
$$
keeping only centers in $[-3,3]^n$. A nearest mesh point to $x$ is within $0.8r$. By (11) the transverse discrepancy at that point is at most $r/30+0.001r$. The center lies in the padded box, and **one of the two preimages** lies within $r$ of it, even after errors of $r/20$ in the center. This is impossible after opening the holes.

On each signed line the centers are separated horizontally by at least $3.2r$. For different signed lines at horizontal distance below $3.2r$, transverse separation is at least $\delta a/32-0.0032r>3.2r$. Thus even the perturbed centers have disjoint supports for the radial maps. The finite count is $O_n(a^{-1}\delta^{1-n}r^{-1})=O_n(a^{-2n-2})$. Since $r/20=a^3/(2\cdot10^9 n)$, an arbitrary sufficiently fine net of mesh $\rho$ gives cylinder area $O_n(\rho^{1/3})$ in this construction.

## 7. The dimension of an exceptional set

[Sackel, Song, Varolgunes and Zhu, §6.1, Question 1](https://arxiv.org/abs/2105.00586) ask for the smallest Minkowski dimension of a closed set whose removal allows some ball of capacity $A>\pi$ to embed into $Z(\pi)$ in dimensions $2n>4$. Corollary 2 gives an upper bound of $n$ even for every fixed $A>\pi$. The planes can be truncated to a large closed box containing the ball. A union of finitely many such pieces has dimension at most $n$.

For large ratios the following matching obstruction follows from existing work. [Swoboda and Ziltener, Theorem 1](https://arxiv.org/abs/1203.2395) give a compact set $U$ in the closed ball of radius $\sqrt2$ that cannot be symplectically embedded into $Z(\pi)$, where embedding means on an open neighborhood. It consists of a closed smooth Lagrangian and the smooth image of a two-sphere. Thus for $n\ge2$ it is covered by finitely many Lipschitz images of bounded subsets of $\mathbb R^n$. The almost-everywhere displacement principle in [Guggisberg and Ziltener, Theorem 6](https://arxiv.org/abs/2408.17444) already lets small translations avoid any set of zero $n$-dimensional Hausdorff measure.

For a quantitative version take a ball of radius $R$ and a cylinder of disk radius $b$, with $R>\sqrt2 b$. If a relatively closed exceptional set $E$ permits such an embedding of the complement, then
$$
 \inf_{E\subset\bigcup B_i}\ \sum_i r_i^n
 \ \ge\ c_n\frac{(R-\sqrt2 b)^{2n}}{R^n},
 \tag{12}
$$
where $B_i$ are ordinary Euclidean balls of radii $r_i$ in a countable cover. Indeed, every translate of $bU$ by a vector of norm below $R-\sqrt2 b$ must hit $E$. Otherwise translation and dilation give the forbidden embedding on a neighborhood of $U$. A ball of radius $r_i\le R$ can account for at most $C_n R^n r_i^n$ in translation volume. Cover $bU$ by at most $C_n(R/r_i)^n$ balls of radius $r_i$ using its Lipschitz charts and take differences with $B_i$. Summation proves (12), with the case of a larger covering ball immediate.

This proves positivity of $n$-dimensional Hausdorff content and forces both lower and upper Minkowski dimensions to be at least $n$. In dimension four [Sackel et al., Theorem 1.4](https://arxiv.org/abs/2105.00586) already give the dimension lower bound at **every** ratio exceeding one. For $n>2$, (12) leaves the range $1<A/\pi\le2$ open in this argument.

## 8. Reproduction and limitations

The main test `check.py` integrates the slopes in (8) against an even smooth bump using midpoint quadrature. It differentiates the two sheets separately, including their fractional terms, at 12,096 pairs of sample points. The offsets include positive and negative carries with as many as 24 lower digits. The smallest measured gradient separation was above 0.33. The companion test of §6 includes 4,320 perturbations of the alternating centers. These are floating-point checks.

The separate `challenge.py` starts with the unsmoothed profile values, using a rational transverse function with the prescribed affine patches. It takes one-sided secants and minimizes the sup norm on 207,360 gradient segments, obtaining $55/651$ as the smallest gap. It checks 311,040 seam cases and tests carries through 100 digits. Two deliberate changes break the tests. Reversing the sign of the local correction gives a wrong join at the integer. Omitting the half-turn neighborhood allows four incident gradients whose convex hull contains zero. The tests of the limiting piecewise profile complement the estimates on the smoothed function in (8)–(10).

Six Lean statements cover the lower-digit estimate by induction, the active digit's possible signs, the two lower bounds on the absolute value of $E$ and the last implication from a small transverse derivative to time separation. They do not formalize the smooth map or the geometric conclusions. We have no estimate close to the optimal dimensional constant, and do not require the map or its derivatives to extend to the omitted positions.
