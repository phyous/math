## Abstract

Can one return a fluid exactly to its initial configuration and still rotate different species of fibers independently? We answer this in the deterministic Jeffery model for an affine incompressible flow, using a bound $\delta$ on the largest departure of the fluid map from identity. For any finite list of distinct prolate shapes, arbitrary determinant-one orientation maps are exactly reachable even by irrotational motion. The accumulated strain required for any fixed nonidentity target has order $\delta^{-2}$ in three dimensions. In the plane the cost acquires a logarithmic factor precisely when the target separates a pair with equal $\lambda(1-\lambda^2)$, where $\lambda$ is Jeffery's shape parameter.

We also determine how allowing local fluid rotation changes the cost. In the plane the answer for rotation targets depends on the distance to a one-parameter orbit on a torus, including when the desired point lies in the closure but outside the orbit. For two shapes we quantify the cost uniformly even as their responses approach coincidence. All control estimates concern the kinematic model. A separate, conditional application of an exterior-flow theorem gives a way to prescribe the irrotational histories on several disjoint regions.

## 1. One strain program for a mixture of shapes

Consider a small, axisymmetric rigid particle in a prescribed velocity field. In the absence of inertia, diffusion and interaction with other particles, the Jeffery equation for the unit vector $p$ along its axis is

$$
 \dot p=\Omega p+\lambda(Sp-(p^TSp)p),\qquad
 \lambda=\frac{r^2-1}{r^2+1},
 \tag{1}
$$

where $r>1$ is the aspect ratio. The velocity gradient has symmetric trace-free part $S$ and skew part $\Omega$. For example, see [Aulnette et al., §3.2, Eq. (3.1)](https://arxiv.org/abs/2607.14298v3). We use a common affine flow in $d=2$ or $3$. The planar case also describes three-dimensional flow with zero third row and column of the velocity gradient, for axes confined to the plane.

Let $F,G_\lambda$ start at the identity and solve

$$
 \dot F=(\Omega+S)F,\qquad
 \dot G_\lambda=(\Omega+\lambda S)G_\lambda .
 \tag{2}
$$

Both matrices have determinant one. A fluid particle starting at $x$ moves to $F(t)x$, while (1) sends $p_0$ to $G_\lambda(t)p_0/|G_\lambda(t)p_0|$. Prescribing $G_\lambda(1)$ specifies the orientation rule for **every** incoming direction of that shape.

Fix finitely many distinct $\lambda_i\in(0,1)$ and targets $M_i\in SL(d,\mathbb R)$. We seek smooth controls with

$$
 F(1)=I,\quad \max_{0\le t\le1}\|F(t)-I\|\le\delta,\quad G_{\lambda_i}(1)=M_i
 \quad\text{for all }i .
 \tag{3}
$$

The cost is the infimum of the accumulated strain $A=\int_0^1\|S(t)\|\,dt$. We use Euclidean operator norms. In (3) a fluid point at unit radius never moves farther than $\delta$. The path need not retrace itself. Exact time reversal would undo all responses in (2). Our controls can be flat at the endpoints. Time changes allow finitely many smooth pieces to fit in a unit interval and preserve the cost. We impose no peak rate limit.

### 1.1. Results

Define three functions of shape,

$$
 b=1-\lambda^2,\qquad a=\lambda b,\qquad e=\lambda^2 b,
$$

and write $b_i,a_i,e_i$ for their evaluations. In all cost estimates the shapes and targets are fixed, $\delta\downarrow0$, and comparison constants can depend on this finite instance. Exclude the all-identity target, which costs zero.

**Theorem 1.** With $\Omega=0$, every target is attainable. In dimension three its cost is $\asymp\delta^{-2}$. In dimension two its cost is

$$
 \begin{cases}
 \asymp\delta^{-2}\log(1/\delta)&
 \text{if some }a_i=a_j\text{ have }M_i\ne M_j,\\
 \asymp\delta^{-2}&\text{otherwise}.
 \end{cases}
 \tag{4}
$$

For example the two aspect ratios $\sqrt{5/2}$ and $\sqrt6$ give $\lambda=3/7,5/7$, with $a=120/343$ in both cases. Keeping one species unchanged and turning every axis of the other by a quarter turn costs an extra logarithmic factor in the plane. Allowing all three dimensions removes it even if the requested final maps are planar rotations extended by identity on the third coordinate.

**Theorem 2.** With $\Omega$ free, if some $M_i$ is nonorthogonal the cost is $\asymp\delta^{-2}$. If all are rotations, the cost in dimension three is $\asymp\delta^{-1}$. For planar rotations of angles $\theta=(\theta_i)$ it is comparable to

$$
 \inf_{t\in\mathbb R}
 \left(\frac{|t|}{\delta}+
 \frac{\sqrt{\operatorname{dist}(\theta,t b)}}{\delta^2}\right),
 \qquad
 \operatorname{dist}(\theta,t b)=\max_i\min_{j\in\mathbb Z}
 |\theta_i-t b_i-2\pi j|.
 \tag{5}
$$

Thus a nontrivial planar rotation tuple on the orbit $t b$ costs order $\delta^{-1}$. Outside its closure the cost is order $\delta^{-2}$. In the closure but outside the orbit it grows faster than $\delta^{-1}$ and is $o(\delta^{-2})$. Indeed bounded cost times $\delta$ along any sequence would give bounded $t$ and vanishing discrepancy, hence an actual orbit point. In the closure one can first take the discrepancy arbitrarily small and then let $\delta$ tend to zero for that fixed $t$.

Theorem 3 in §7 gives uniform constants for two unequal targets as the shape parameters approach one another or the two branches of a planar tie.

For unoriented axes one may minimize over matrix lifts of a prescribed projective action. Two invertible real matrices acting alike on every line differ by a scalar, by testing a basis and pairwise sums. With unit determinant the only extra possibility is the negative in the plane. The cost conclusions apply after taking the minimum over these finitely many choices. The quarter-turn example still separates the two shapes.

### 1.2. Earlier work and physical scope

[Kumar et al.](https://arxiv.org/abs/1907.08567v1) study positioning and orientation in microfluidics, including feedback on individual particles and extensional flow. The [abstract of Leahy, Koch and Cohen](https://doi.org/10.1122/1.4996009) describes controlling alignment and rheology by rapid periodic simple shear in a suspension with rotary diffusion. Equation (1) is an established idealization. We ask for a common open-loop map on all axes at several aspect ratios, with exact return and uniformly small motion of the carrier fluid.
Ensemble controllability by Lie brackets is a standard method. See [Zhang and Li, Theorems 1–3](https://arxiv.org/abs/2008.03243v1), including their generator hypotheses. Without the path constraint on $F$, finite-ensemble reachability here follows readily by adjoining the shape $\lambda=1$ for the fluid. Odd-length brackets of symmetric generators span symmetric trace-free matrices times odd powers of $\lambda$, and these powers separate distinct positive parameters. This argument gives no control on excursions. The new issue is the strain price when the fluid map is kept uniformly close to the identity. Its first useful shape coefficient can then fail to separate parameters.

The motivation for studying pure strain comes in part from the December 31 release of [OpenAI, *Robust blowup in unforced 3D Navier–Stokes II*, Theorem 1.1 and p. 2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-II-Harmonic-fields-generated-by-vortex-layers-December-28-2026/paper.pdf). It proposes exact local histories of potential flow using exterior vorticity and arbitrarily small exterior forcing. Section 8 states the additional implication conditional on that result. Theorems 1 and 2 use just (1)–(3). A prescribed Jeffery law and a prescribed affine flow do not model the stresses of actual particles on the fluid.

## 2. What escapes a small closed excursion?

### 2.1. A rotating frame

Use the polar decomposition $F=R\exp P$, with $R\in SO(d)$ and $P$ symmetric trace-free. Put

$$
 W=\left(\tfrac{d}{dt}\exp P\right)\exp(-P)=p+k
$$

with $p$ symmetric and $k$ skew. In this section $p$ denotes a matrix. Differentiating the polar decomposition gives $S=R p R^T$ and $\Omega=\dot R R^T+RkR^T$. Write $\operatorname{ad}_P X=[P,X]=PX-XP$. Then

$$
 W=\sum_{j\ge0}\frac{\operatorname{ad}_P^j\dot P}{(j+1)!}.
$$

The even terms give $p$, the odd terms $k$. Hence $\|\dot P\|\le C\|S\|$ for small $\delta$ since $p=\dot P+O(\delta^2\|\dot P\|)$. Also $\|P\|+\|\log R\|\le C\delta$ by smoothness of the polar decomposition near identity.

For each shape use

$$
 Y=\exp(-\lambda P)R^T G_\lambda .
$$

This has the same endpoint values as $G_\lambda$. Its left coefficient is

$$
\begin{aligned}
 \dot Y Y^{-1}
 &=\exp(-\lambda\operatorname{ad}_P)
   \left(\lambda p+k-\left(\tfrac{d}{dt}\exp(\lambda P)\right)\exp(-\lambda P)\right)\\
 &= b k-\frac a3\operatorname{ad}_P^2\dot P
              +\frac e8\operatorname{ad}_P^3\dot P
              +O(\|P\|^4\|\dot P\|).
\end{aligned}
 \tag{6}
$$

For clarity, before multiplication by the exponential, the coefficients of $\operatorname{ad}_P^j\dot P$ for $j=1,2,3$ are $b/2,a/6,(1-\lambda^4)/24$. Afterwards the third is $b/24+e/8$, of which $b/24$ belongs to $b k$. The series converge absolutely on bounded sets.

### 2.2. Lower bounds

The coefficient in (6) has norm at most $C\delta\|S\|$. Any fixed nontrivial tuple needs $A\ge c/\delta$ by Gronwall. Its symmetric part has norm at most $C\delta^2\|S\|$, so every singular value of $Y$ lies in $[\exp(-C\delta^2A),\exp(C\delta^2 A)]$. A nonorthogonal endpoint therefore needs $A\ge c/\delta^2$.

If all targets are planar rotations, remove the rotation $U$ solving $\dot U=bk U$, $U(0)=I$. Since the skew matrices commute in the plane, the endpoint angles of $U$ have the form $t b$ for a common $t$ with $|t|\le C\delta A$. By (6), $Z=U^{-1}Y$ has coefficient of size $O(\delta^2\|S\|)$ with skew part $O(\delta^3\|S\|)$. When $\delta^2 A$ is small, the first term of the integral expansion of $Z(1)-I$ has skew part at most $C\delta^3 A$, and the terms of order two and higher have norm at most $C\delta^4 A^2$. Since $Z(1)$ is a rotation near identity, its angle is bounded by a constant times the norm of its skew part. Thus

$$
 \operatorname{dist}(\theta,t b)\le C(\delta^3 A+\delta^4 A^2)\le C'\delta^4 A^2 .
$$

The last step uses $A\ge c/\delta$. When $\delta^2 A$ is larger, boundedness of torus distance gives the same final estimate with a larger constant. This proves the lower bound in (5).

Now assume $\Omega=0$. Then $\dot R=-R k$ and $K=\log R$ satisfies $\dot K=-k+O(\delta\|k\|)$ by the differential of the exponential near identity. Since $\|k\|\le C\delta\|S\|$, the transformation $H=\exp(bK)Y$ cancels the first term of (6) up to $O(\delta^2\|S\|)$. Again $H$ has the same endpoints as $G_\lambda$. This forces $A\ge c/\delta^2$ even for rotations.

In the plane $\dot K=-k$ exactly. The cancellation leaves

$$
 \dot H H^{-1}=-\tfrac a3\operatorname{ad}_P^2\dot P +O(\delta^3\|S\|),
$$

since conjugating the leading symmetric term by $\exp(bK)$ changes it by this error order. Two shapes with equal $a$ therefore satisfy

$$
 \|M_i-M_j\|\le C\delta^3 A\exp(C\delta^2 A)
 \tag{7}
$$

by variation of constants. If the left side is fixed and positive, $\delta^2 A\ge c\log(1/\delta)$ for sufficiently small $\delta$. For example a bound $\delta^2 A\le\log(1/\delta)/(2C)$ would make the right side tend to zero. This proves all required lower estimates.

## 3. Small motions and their products

### 3.1. Two facts about finite products

Use $\mathfrak p$ for symmetric trace-free matrices, $\mathfrak k$ for skew matrices. Their brackets span $[\mathfrak p,\mathfrak p]=\mathfrak k$ and $[\mathfrak k,\mathfrak p]=\mathfrak p$. These identities follow in each pair of coordinate directions by bracketing a diagonal difference with a symmetric off-diagonal matrix and then with the resulting skew matrix. For $d=3$, also $[\mathfrak k,\mathfrak k]=\mathfrak k$. We use expressions such as $aB$ for a tuple with entries $a_iB$.
A word is a finite product of available endpoint matrices. When the fluid closes at each endpoint, words are realized by concatenating motions in the appropriate order. The inverse of an achieved word is achieved **exactly** by traversing its fluid motion backwards. A cap on excursions is preserved under both operations. We use the following facts.

1. Suppose that for each $X$ in a generating family we can achieve closed-fluid words converging in $C^1$ to $\exp(tX)$ for $t$ in bounded intervals. Suppose each costs at most $C/h^s$ for small $h$, or more generally $C L(h)$, with $C$ allowed to depend on the interval and generator. If the family generates the Lie algebra of a connected target group by linear combinations and brackets, every fixed target in that group can be achieved exactly for small $h$ at cost $O(L(h))$, provided the achieved words belong to that group.
2. For a leading group of responses with some entries identified, one can always form bounded products approximating targets in that group, even if the individual achieved words do not preserve those identifications exactly. If the generator errors are $O(h^j)$ in $C^1$, so are the errors in any such fixed smooth word family with bounded parameters.

To prove the first assertion for exact limiting generators, take the span of all $\operatorname{Ad}_W X=W X W^{-1}$ over products of their exponentials. It is invariant under conjugation by each such exponential, hence under brackets with the generators by differentiation. Thus it is the full algebra. Choose a basis among those vectors. Products of the corresponding conjugated one-parameter subgroups give local coordinates near identity by the inverse function theorem. The generated subgroup is open, hence the entire connected group. Adjoining this coordinate word to any fixed target word gives a locally invertible family at that target. Such families persist under $C^1$ perturbations. In local coordinates, apply the inverse of the limiting derivative to the residual and subtract from the parameter. On a sufficiently small fixed ball the resulting map has derivative norm below $1/2$ and moves the center by less than half the radius. It has a fixed point. This proves exactness for the achieved words, and also uniform local inversion for a whole neighborhood. The second assertion follows by multiplication and inversion of finitely many matrices. Convergence for parameters in a neighborhood of zero suffices, since a bounded parameter can be divided into a fixed finite number of smaller ones. We use connectedness of $SO(d)$ and $SL(d,\mathbb R)$, the latter immediate by polar decomposition.

### 3.2. A radial and angular excursion

Put $h=c\delta$ with a fixed sufficiently small $c>0$. In a coordinate plane use

$$
 D=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 B=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 D_\theta=\cos\theta\,D+\sin\theta\,B,
$$

extended by zero on the unused coordinate if necessary. We prescribe $P$ starting at zero, going radially to $hD_{\theta_0}$, changing angle to $\theta_1$ at that radius and returning radially to zero. Each part uses a fixed smooth increasing time parametrization flat at its endpoints. All angle parameters in an elementary excursion stay bounded. It costs $O(h)$ since $S$ is an orthogonal conjugate of $p$. For zero spin take $\dot R=-R k$, while for free spin we may set $R=I$ and determine $\Omega$ from §2.1. The equation for $Y$ is identical in either case.
Hereafter spin refers to the imposed skew part $\Omega$. Along radial segments (6)'s exact coefficient vanishes, as does $k$. Along the angular segment,

$$
 k=-\sinh^2(h)\dot\theta\,J,\quad
 \operatorname{ad}_P^2\dot P=4h^3\dot D_\theta,\quad
 \operatorname{ad}_P^3\dot P=-8h^4\dot\theta\,J .
 \tag{8}
$$

For the first identity differentiate $\cosh(h)I+\sinh(h)D_\theta$ in the plane and multiply by its inverse. The other identities follow from $[D_\theta,D_\theta']=-2J$. Thus the zero-spin endpoint of $R$ is right multiplication by $\exp(\sinh^2(h)(\theta_1-\theta_0) J)$.

Write $C$ for the left transfer matrix of $Y$ along the excursion. By (6)–(8),

$$
 \log C=-b\sinh^2(h)(\theta_1-\theta_0)J
 -\tfrac43 a h^3(D_{\theta_1}-D_{\theta_0})
 -e h^4(\theta_1-\theta_0)J+O(h^5).
 \tag{9}
$$

Indeed the leading coefficients are commuting multiples of $J$, so the first commutator error in passing from the integrated coefficient to the logarithm is of order five. Equivalently, in the second iterated integral their product cancels with the quadratic term of the logarithm, and higher iterated integrals are $O(h^6)$. All estimates here and below for smooth bounded choices of angular parameters hold also for one parameter derivative, denoted $O_{C^1}$. This follows by differentiating the absolutely convergent exponential and time-ordered integral series on a slightly larger bounded set.

Changing the sign of the whole $P$ path leaves $k$ fixed and negates $p$. The corresponding $Y$ transfer is exactly $C^{-T}$ by (6)'s first line and transposition. Reversing any $P$ path inverts its transfer, since the coefficient is linear in $\dot P$ at fixed $P$. In zero spin, $R$ accumulates factors on the right while $Y$ accumulates factors on the left. These order conventions matter below.

### 3.3. A closed symmetric response

Use the positive excursion, followed by the reverse of the sign-changed excursion. The carrier ends at identity, including in zero spin. The response $C^T C$ is positive definite, with

$$
 \log(C^T C)=-\tfrac83 a h^3(D_{\theta_1}-D_{\theta_0})+O_{C^1}(h^5).
 \tag{10}
$$

The skew terms in (9) cancel, and the commutator between the leading skew and symmetric terms starts at order five. Taking $\theta_1=-\theta_0$ makes the difference a scalar multiple of $B$, with nonzero derivative at zero. A smooth parameter change therefore gives an elementary coefficient $h^3 t\,a B$ for $|t|$ small. By conjugating the entire design with constant orthogonal changes of axes one obtains a basis of $\mathfrak p$.
More precisely, for $h\le r\le1$, bounded $t$ and a basis element $X$, repeating the same elementary design gives

$$
 \exp\big(r t\,a X+O_{C^1}(r h^2)\big)
 \quad\text{at cost }O(r/h^2).
 \tag{11}
$$

Take $\lceil C r/h^3\rceil$ repetitions with $C$ fixed sufficiently large for the desired parameter interval. Divide the requested coefficient by the repetition count and $h^3$ when choosing the elementary parameter. The count does not depend on $t$, so the derivative estimate is uniform, including as $r$ varies. The error vanishes at $t=0$ by the construction.

### 3.4. Calibrated angular response

Use the positive excursion followed by the sign-changed one in its forward direction. With $\ell=2\sinh^2(h)(\theta_1-\theta_0)$ the zero-spin $R$ factor is exactly $\exp(\ell J)$, and by (9) the $Y$ transfer is

$$
 \exp(-b\ell J+O_{C^1}(h^4)).
 \tag{12}
$$

The derivative in this estimate is with respect to the bounded turn angle. For a desired angle $\ell$ of order $h^2$, choose that angle by the exact formula. For a desired total angle $h t$, $t$ bounded, use $\lceil C/h\rceil$ identical repetitions, dividing the desired angle by their number. This gives a right $R$ factor $\exp(h tJ)$ under zero spin, and a left $Y$ transfer $\exp(-b h tJ)+O_{C^1}(h^3)$ at cost $O(1)$. These estimates include derivatives in $t$. The fluid map during any such arc starting from identity stays $O(h)$ from identity.

When spin is free we take $R=I$. For any bounded $t$, (12) with $\lceil C/h^2\rceil$ repetitions produces $\exp(t b J)+O_{C^1}(h^2)$ at cost $O(h^{-1})$, reversing the angle sign as necessary. For $|t|\le C_0/h$ use $O((1+|t|)/h^2)$ repetitions to obtain

$$
 \exp(t b J)+O((1+|t|)h^2)
 \quad\text{at cost }O((1+|t|)/h).
 \tag{13}
$$

The bound for this longer interval is on values only. The leading transfers are rotations, so a telescoping product or the exponential integral formula bounds accumulation by a constant times the sum of the errors when that sum is small. There is no exponential loss in $|t|$.

## 4. Zero spin in three dimensions

### 4.1. A second shape coefficient without a large carrier rotation

Fix two coordinate rotation generators $J_1,J_2$. Use the four calibrated zero-spin arcs of §3.4 giving the right product

$$
 R=\exp(h t J_1)\exp(h J_2)\exp(-h t J_1)\exp(-h J_2)
   =I+h^2 t[J_1,J_2]+O_{C^1}(h^3).
$$

Their left response is in reverse order with angles multiplied by $-b$. Consequently

$$
 Y=I-b^2 h^2 t[J_1,J_2]+O_{C^1}(h^3).
$$
Close $R$ exactly. The product of rotations about three independent axes is a local coordinate system at identity, by its derivative. Factor $R^{-1}$ in these coordinates with three angles $O_{C^1}(h^2)$. Their linear combination with the generators is $-h^2 t[J_1,J_2]+O_{C^1}(h^3)$. Each can be applied by (12) with bounded turn parameters. The extra response is $I+b h^2 t[J_1,J_2]+O_{C^1}(h^3)$. Now $F=I$ exactly, so the total endpoint of $G_\lambda$ is

$$
 I+e h^2 t[J_1,J_2]+O_{C^1}(h^3)
 \tag{14}
$$

since $b-b^2=e$. The whole operation costs $O(1)$ and keeps $\|F-I\|\le C h$ throughout. In particular no macroscopic rotation has accumulated in the carrier. Repetition $\lceil h^{-2}\rceil$ times produces $\exp(t e[J_1,J_2])+O_{C^1}(h)$ at cost $O(h^{-2})$.

### 4.2. Independent directions

By (11) and (14) our limiting generators include $a\mathfrak p$ and $e\mathfrak k$. Bracketing with $e\mathfrak k$ multiplies available symmetric coefficients by $e$. Two successive brackets with $a\mathfrak p$ multiply them by $a^2$. Thus we obtain $a$ times all polynomials in $(a^2,e)$ times every symmetric direction. The pairs are distinct, since $a^2/e=b$ recovers the shape. On finitely many distinct points ordinary polynomial interpolation prescribes all values independently. For instance project to a line by a linear functional that separates the points and use univariate interpolation. Since all $a_i>0$, the resulting symmetric directions are independent at every species. Their brackets give all skew directions there.

The first product fact in §3.1 now gives the desired exact tuple at cost $O(h^{-2})$. All products use a fixed finite set of bounded parameter intervals depending on the targets. Choose $c$ in $h=c\delta$ small enough for the excursion estimates in these intervals. This proves Theorem 1 for dimension three.

## 5. Zero spin in two dimensions

### 5.1. The common response and a weak separating motion

Group species by equal $a_i$. On $(0,1)$ the function $\lambda-\lambda^3$ increases then decreases, so each group has one or two members. The limiting generators $a\mathfrak p$ from (11) generate a copy of $SL(2,\mathbb R)$ for every group, acting identically within the group. Indeed the odd powers of $a$ span all functions of its distinct positive values by interpolation, and the bracket relations supply all directions. Call this product of diagonal copies the common group. Every fixed common word, or smooth local family of such words, is approximated with $O_{C^1}(h^2)$ error for cost $O(h^{-2})$.

The next motion separates the two members of a pair, weakly. Take two successive angular excursions, at radii $h$ and $h/2$, with respective turn angles $t$ and

$$
 t'=-\frac{\sinh^2 h}{\sinh^2(h/2)}t=-4\cosh^2(h/2)t .
$$

The fluid rotates back exactly. Append the same two excursions with $P$ negated. The cubic terms in (9) cancel, while the leading skew terms proportional to $b$ cancel within each pair of excursions. The fourth-order term in the logarithm of the whole response is

$$
 -2e h^4(t+t'/16)J=-\tfrac32 e h^4 t J+O_{C^1}(h^6).
$$
Again the commutators of order-two terms vanish. The total remainder in the logarithm is $O_{C^1}(h^5)$. With a constant change of parameter and $\lceil h^{-3}\rceil$ repetitions we obtain a family

$$
 W_h(t)=I+h t\, e J+O_{C^1}(h^2)
 \tag{15}
$$

at cost $O(h^{-2})$, with $W_h(0)=I$. Within any tied pair $e_i=a_i\lambda_i$ takes two distinct values.

### 5.2. Exact closure for a common target

An approximate common word is insufficient to enforce equality of two endpoints. We show that its $O(h^2)$ error can be corrected for $O(h^{-2})$ cost, including the discrepancy within each pair.

Near identity take logarithms of the responses. Use as coordinates the log of the first member in each group, together with the differences of logs within pairs **divided by $h$**. We work in these coordinates on the error relative to a fixed common target, multiplying the achieved response on the right by the inverse target.

Start with a common word having a locally invertible parameterization at the target, approximated by (11). Add factors (15) conjugated by achieved approximations of fixed common words and their exact inverses. For a common product $Q$ the leading coefficient of such a factor is $t(e_i\operatorname{Ad}_{Q_i}J)_i$. The differences of these coefficient vectors span the full list of pair differences. In fact one may vary $Q$ in one group only and subtract two coefficient vectors. In that group the differences of conjugates of $J$ span the full algebra. Differentiating at identity gives $[\mathfrak p,J]=\mathfrak p$, and a second derivative $[D,[D,J]]$ gives a nonzero multiple of $J$. Multiply by the nonzero difference of the two $e_i$. Derivatives here are limits inside a finite-dimensional linear space.

Choose finitely many factors giving a basis of the differences. In the divided coordinates the product maps converge in $C^1$ on a fixed parameter neighborhood. Indeed the approximate common family differs from its exact common limit by $O_{C^1}(h^2)$, the added factors admit the expansion $I+h X(t)+O_{C^1}(h^2)$, and the matrix logarithm is smooth near identity. The constant term of every difference vanishes throughout that neighborhood. At the central parameters, with all added turns zero, the limit is zero. Its derivative is invertible. The common coordinates have the original invertible derivative and zero dependence in the limit on the added turns, and the differences have the basis just chosen. The local inversion argument of §3.1 gives exact attainment. This proves the lower-cost case of (4).

### 5.3. Amplification within a tied pair

For pairs needing different targets, we use the sensitivity of the response to an intermediate stretch. Fix one double group. We can approximate the common matrix $\exp(sD)$ there, with identity elsewhere, for $s$ near one, with uniform $O(h^2)$ error at cost $O(h^{-2})$. This follows by the local common word construction. Let $L_h=\log(1/h)/2$, take $m=\lceil L_h\rceil$ and use $m$ copies of the word with $s=L_h/m$. This stays within that fixed parameter interval for small $h$ and accounts for nonintegral $L_h$. Denote the resulting tuple by $Q_h$.
On the selected pair, both $Q_h$ and its inverse differ from $\exp(\pm L_h D)$, respectively, by at most $C m h^2\exp L_h$. This follows by telescoping, since the norms of the step and inverse are at most $\exp s+C h^2$. On the other factors the errors from identity are $O(mh^2)$. Use the **exact inverse** of the achieved $Q_h$ in

$$
 Q_h W_h(t) Q_h^{-1}.
$$

On the selected group, $h\operatorname{Ad}_{\exp(L_h D)}J$ has upper entry $-1$ and lower entry $h^2$. The errors just estimated contribute $O_{C^1}(mh^2)$ to the conjugated linear term in (15), and the remainder becomes $O_{C^1}(h)$. Hence the limit on that group is $I-t e E_{12}=\exp(-t e E_{12})$, where $E_{12}$ has its only nonzero entry, one, at position $(1,2)$. All other groups tend to identity. The convergence is $C^1$ in $t$, and the cost is $O(h^{-2}\log(1/h))$.

Together with common generators this gives both independent copies of the algebra on the pair. Bracket the weighted $E_{12}$ with common matrices to generate all three directions with the same two weights. Linear combinations with equal weights then separate the two entries. Do this for each pair. Section 3.1 gives all exact targets at the asserted logarithmic cost. The large intermediate stretch occurs in the orientation matrices, while each carrier motion separately closes and stays at distance $O(h)$ from identity. This completes Theorem 1.

## 6. Allowing local fluid rotation

### 6.1. A uniform local correction

We first show that for fixed $c_2,r_0>0$ sufficiently small, for every sufficiently small $h$ and $h\le r\le r_0$, we can realize every tuple near identity with

$$
 \|\operatorname{sym}\log M_i\|\le c_2 r,\qquad
 \|\operatorname{skew}\log M_i\|\le c_2 r^2
 \tag{16}
$$

at cost $O(r/h^2)$ and excursion $O(h)$. The constants are uniform on these ranges.

In dimension three the bounded rotations of §3.4 have limiting generators $b\mathfrak k$. Since $[\mathfrak k,\mathfrak k]=\mathfrak k$ here, powers of $b$ separate all the distinct positive $b_i$. Thus any fixed tuple of rotations can be approximated to $O(h^2)$ at cost $O(h^{-1})$ by §3.1, using products within the **limiting** rotation group. In the plane we only use rotations with angles $t b$ at finitely many fixed $t$, with the same bounds.

Conjugate (11) by these rotation words and their exact inverses. The limiting symmetric directions $\operatorname{Ad}_Q(aX)$ so obtained span the independent symmetric spaces. In three dimensions, vary one rotation alone and subtract. The differences span $\mathfrak p$ there since their span contains all brackets $[\mathfrak k,\mathfrak p]$ and $a_i>0$. In the plane, conjugation rotates the $(D,B)$ coefficients through angle $2t b_i$. A functional annihilating the orbit of $aD$ for every $t$ gives a linear relation among sines and cosines with distinct positive frequencies. Differentiating the exponential version through all orders up to one less than the number of exponentials gives a Vandermonde system, so the functional vanishes.
Choose finitely many such directions $X_j$ giving a basis. For each we have a word $V_j(t)$, identity at zero, with

$$
 \log V_j(t)=r t X_j+O_{C^1}(r h^2)
$$

for $t$ in a fixed bounded interval containing zero and one. Each costs $O(r/h^2)$ since $r\ge h$. Choose a basis of the skew space among the brackets $[X_j,X_l]$. This is possible by $[\mathfrak p,\mathfrak p]=\mathfrak k$ independently in each factor. Use the extra words
$V_j(1)V_l(t)V_j(1)^{-1}V_l(t)^{-1}$
whose logarithms are
$r^2 t[X_j,X_l]+O_{C^1}(r^3+r^2 h^2)$
by expansion of the group commutator. Form the product of the basis words with independent small parameters, and take the logarithm, dividing the symmetric part by $r$ and skew part by $r^2$. The derivative at the origin approaches the two basis matrices in their respective blocks. More precisely, the resulting map equals in $C^1$ the linear basis map plus the skew quadratic terms from multiplying the first words, with error $O(r+h^2/r)$. This follows by expanding $\log(\prod_j\exp Z_j)$ through the pairwise half-commutators. The quadratic terms have zero derivative at zero. The error is uniformly small for small $r_0$ and small $h\le r$. Applying local inversion on a fixed small parameter ball proves (16).

### 6.2. Completing the bounds

At fixed $r=r_0$ this gives an entire fixed neighborhood and thus all fixed targets at cost $O(h^{-2})$ by finite products in the connected group. For rotation targets in dimension three use the bounded rotation words of §6.1. Their $O(h^2)$ error can be removed by (16) with $r=C h$ for large fixed $C$. This gives cost $O(h^{-1})$.

For planar rotations take a minimizing $t$ in (5), which exists by continuity and growth of the first term. Comparison with $t=0$ bounds $|t|\le\sqrt\pi/\delta$. Write $d_t=\operatorname{dist}(\theta,t b)$. Use (13), whose discrepancy from the target is at most $C(d_t+(1+|t|)h^2)$. Take

$$
 r=C_1\big(h(1+|t|)+\sqrt{d_t}\big).
$$

When $r\le r_0$ the logarithm of the required correction is bounded in norm by $c_2 r^2$ for sufficiently large fixed $C_1$, so (16) applies. If $r>r_0$ use the general $O(h^{-2})$ construction, which costs at most a constant times $r/h^2$ in this case. The total in either case is at most a constant times $(1+|t|)/h+\sqrt{d_t}/h^2$. Since $\theta$ is fixed and not the all-zero angle tuple modulo $2\pi$, either $|t|$ or $d_t$ is bounded below by a positive constant. Thus the extra $1/h$ is absorbed, proving (5) and Theorem 2.

### 6.3. A quarter-turn example with an intermediate power

Put $\alpha=(\sqrt5-1)/2$ and choose the two shapes by $b_1=1/2$, $b_2=\alpha/2$. Prescribe the identity on one and a quarter turn on the other, with free spin in the plane. Then the minimum cost up to constant factors is
$$
 \delta^{-5/3}.
$$
The power is unchanged for unoriented axes. This example lies strictly between the two rotation costs of Theorem 2.

For a lower bound allow arbitrary signs on the target matrices, so measure distances modulo $\pi$. If the angular error is $d_t$, there are integers $n,m$ with
$$
 |t/2-\pi n|\le d_t,\qquad
 |\alpha t/2-\pi(m+1/2)|\le d_t .
$$
In particular $|2n\alpha-(2m+1)|\le 2(1+\alpha)d_t/\pi$. The polynomial $X^2+X-1$ has no rational root. Evaluating it at a rational $p/q$ within one of $\alpha$ gives absolute value at least $1/q^2$, whereas the distance to the other root is bounded there. Thus $|q\alpha-p|\ge c/|q|$ for nonzero integer $q$, with the same type of bound immediate outside that neighborhood. This gives $d_t\ge c'/(1+|t|)$, including $n=0$ directly. In (5) split at $|t|=\delta^{-2/3}$. On one side the first term gives the required lower bound and on the other the second does.

For the upper bound enforce the signs exactly. Among $0\le n<N$ there is a point $n\alpha$ within $C/N$ of $1/4$ modulo one. Indeed use the largest Fibonacci number $q\le N$ and its predecessor $p$. The recurrence gives coprimality, $q>N/2$ for $N\ge2$ and $|\alpha-p/q|\le1/q^2$ by the identity $|q\alpha-p|=\alpha^j$ for $q$ the $j$th Fibonacci number, starting with $F_1=1$. Thus the first $q$ multiples are each within $1/q$ of the corresponding points on a complete uniform grid. Choose $t=4\pi n$ and $N=\lceil\delta^{-2/3}\rceil$ in (5). Both terms have the stated upper bound.

## 7. Resolution of two nearby shapes

A logarithm at an exact coincidence of $a_i$ might seem sensitive to the precise aspect ratios. We give a uniform estimate that treats nearly coincident responses as well.

**Theorem 3.** Fix two unequal target matrices and a compact interval $I\subset(0,1)$. For any distinct $\lambda_1,\lambda_2\in I$ put $\Delta=|\lambda_2-\lambda_1|$ and $D_a=|a_2-a_1|$. Define

$$
 R_\delta=
 \begin{cases}
 D_a+\delta\Delta& d=2,\\
 \Delta&d=3 .
 \end{cases}
$$

For $\Omega=0$ the cost in (3) is comparable to

$$
 \delta^{-2}\big(1+\log(1/R_\delta)\big)
 \tag{17}
$$

uniformly over those two shapes for all sufficiently small $\delta$. In particular there is no assumed lower bound on $\Delta$ in terms of $\delta$.

For two shapes near $1/\sqrt3$, where $a$ has its maximum, $D_a$ can be much smaller than $\Delta$. Close to an exact planar tie with distinct limiting shapes, the effective separation in (17) stops decreasing when $D_a$ falls below the order of $\delta\Delta$.

### 7.1. The lower bound and the needed accuracy

The coefficients in §2 after passing to $H$ are smooth functions of shape. Differentiating the series and conjugations in $\lambda$ on $I$ gives the same order estimates for the remainders, since $P,K$ are independent of shape. In the plane the leading term differs by at most $C D_a\delta^2\|S\|$ and the remainder by $C\Delta\delta^3\|S\|$. In space the whole difference is at most $C\Delta\delta^2\|S\|$. Thus

$$
 \|M_2-M_1\|\le C R_\delta\,\delta^2 A\exp(C\delta^2 A).
$$

This gives the logarithm as $R_\delta\to0$. The uniform bound $A\ge c/\delta^2$ follows from §2 as some target is nontrivial.

We prove the upper bound with $h$ in place of $\delta$ and excursion at most $C h$ for a uniform $C$. This suffices by taking $h=\delta/C$ and enlarging $C$ to be at least one. Put $R_*=R_h$. All word expansions used below hold with any fixed finite number of derivatives in $\lambda$ and bounded word parameters. For the elementary pulses this follows from the analytic matrix series in §3. For repetitions, the expansions use bounded smooth parameters in the exact exponent of one matrix repeated an integer number of times independent of those parameters. The local inversions in bounded products have uniform derivative bounds by differentiation of the inverse equations. Only the later hyperbolic repetition has an unbounded total exponent. We estimate it separately.

We may work along a sequence $h\to0$, passing to subsequences with both shapes convergent. If a simultaneous uniform bound on the two cost and excursion constants failed, there would be such a sequence for which no bound by the sequence index on both constants sufficed. A construction with fixed constants on a subsequence excludes this. For $R_*$ bounded below, the limiting shapes are separated also in $a$ in the planar case. The regular word proof using (11) in the plane or (11), (14) in space works uniformly on a neighborhood of this limiting pair. We therefore suppose $R_*\to0$.

### 7.2. Controlling the value and the derivative of a limiting word

We use a first jet, the value and first derivative of a matrix path at a parameter $u_0$. Under multiplication it has coordinates $(M,X)$ with $X=M'M^{-1}$ and law
$(M,X)(N,Y)=(MN,X+\operatorname{Ad}_M Y)$.
This is a connected finite-dimensional group on $SL(d,\mathbb R)\times\mathfrak{sl}(d,\mathbb R)$. Its algebra consists of values and derivatives of algebra paths, with brackets given by the product rule. This follows by representing a jet by the block matrix with diagonals $M$, upper block $M'$ and lower block zero.

In the plane use scalar variable $u=a$. The limiting symmetric generators $u X$ yield arbitrary first jets at the limiting positive $u_0$ by the bracket argument of §5.1. More explicitly the two functions $u,u^3$ have independent value and derivative there, as do $u^2,u^4$ for skew directions. In three dimensions take $u=\lambda$. Section 4 produces $a$ times every polynomial in $(a^2,e)$ in symmetric directions. At least one of $a^2,e$ has nonzero derivative at $u_0$, since $a>0$ and $e=\lambda a$. Thus one can prescribe value and derivative independently. Brackets then give independent jets of every skew direction.

Applying §3.1 to this group gives a finite limiting word with parameters providing local coordinates on jets near the identity jet. Its evaluation at $u_1$ instead of $u_0$ stays a local coordinate map for $u_1$ close to $u_0$. Call the ideal word $V(u)$ and its achieved version $\widehat V(\lambda)$. In the planar case $\widehat V(\lambda)-V(a(\lambda))$ is $O(h^2)$ with derivatives in $\lambda$ and word parameters, by (11). In three dimensions $\widehat V(\lambda)-V(\lambda)$ is $O(h)$ with these derivatives by (11) and (14).

We can replace the value coordinate $V(u_1)$ of the jet by the **actual** value $\widehat V(\lambda_1)$ while keeping the derivative coordinate $V'(u_1)V(u_1)^{-1}$ of the ideal word. The map from word parameters is still a small $C^1$ perturbation of an invertible chart. Consequently we may prescribe, for small bounded $t$,

$$
 \widehat V(\lambda_1)=I,\qquad V'(u_1)V(u_1)^{-1}=tB,
 \tag{18}
$$

using the $B$ of §3.2 in the first two coordinates. These choices depend smoothly on $t$ with uniform bounds.

In dimension three Taylor expansion gives

$$
 \widehat V(\lambda_2)=I+(\lambda_2-\lambda_1)t B+O_{C^1}(\Delta^2+h\Delta).
 \tag{19}
$$

The error of the implemented family enters **through its difference** between the two shapes, costing $O(h\Delta)$ because of the derivative estimate. Also $V(u_1)=I+O(h)$. In dimension two the corresponding formula is

$$
 \widehat V(\lambda_2)=I+(a_2-a_1)t B+O_{C^1}(D_a^2+h^2\Delta).
 \tag{20}
$$

All $C^1$ bounds in (19)–(20) refer to $t$. If $D_a\ge h\Delta$, (20) has a nonzero leading coefficient of order $R_*$ and error $o(R_*)$.

### 7.3. When the leading planar sensitivity is too small

Suppose $d=2$ and $D_a<h\Delta$. Use the weaker word (15) followed by a correction of its first value to identity. For this correction use ordinary local coordinates at the first shape from products of conjugated generators (11), as in §3.1. The center parameters give identity at every shape, since each varying factor is identity at zero and we conjugate by the exact inverse. Prescribing $W_h(t,\lambda_1)^{-1}$ takes parameters $O_{C^1}(h)$ since the value chart is uniformly invertible. In the ideal word the derivative in $a$ is therefore $O_{C^1}(h)$, by smoothness and constancy at zero parameters. The difference between the actual corrections on the two shapes is at most $O_{C^1}(hD_a+h^2\Delta)$ by (11) with derivatives. Since (15) itself has a remainder with shape derivative $O_{C^1}(h^2)$, the corrected pair has first value exactly identity and second value

$$
 I+h(e_2-e_1)tJ+O_{C^1}(hD_a+h^2\Delta).
 \tag{21}
$$

Here $e_2-e_1=\lambda_2(a_2-a_1)+a_1(\lambda_2-\lambda_1)$, so its magnitude is comparable to $\Delta$ in this regime. Again the leading size is $R_*$ and the error is $o(R_*)$.

### 7.4. Resolving arbitrarily small differences

Each of (19)–(21) gives an achieved word, costing $O(h^{-2})$, which is exactly identity at shape one. On shape two the endpoint is
$I+R_* c_h t X+o_{C^1}(R_*)$,
where $X=B$ or $J$, and $|c_h|$ is bounded above and away from zero. Pass to a subsequence with $c_h$ converging to a nonzero number and one fixed case in use.

As in §5.3 put $L_*=\log(1/R_*)/2$, $m=\lceil L_*\rceil$, $s=L_*/m$. Choose an achieved step equal to $\exp(sD)$ **exactly at the first shape**. For this, use an ordinary local coordinate word near $\exp D$ with generators (11) and invert its first value map. The ideal step depends smoothly on $a$ only in either dimension, with bounded derivatives. Its implementation error has shape derivative $O(h^2)$ when the word parameters are held fixed. The second value thus differs from $\exp(sD)$ by $O(D_a+h^2\Delta)=O(R_*)$. This calibration prevents absolute synthesis errors from overwhelming a tiny shape difference.

Conjugate the separating word by $m$ copies of this step and their exact inverse. At the second shape the powers and inverse powers differ from $\exp(\pm L_*D)$ by $O(m R_*\exp L_*)$, by the same telescoping estimate as in §5.3. Consequently the conjugated pair converges in $C^1$ to $(I,\exp(c t E_{12}))$ with $c\ne0$. Indeed only the upper off-diagonal entry in the first two coordinates receives the full factor $\exp(2L_*)=1/R_*$, and $mR_*\to0$.

We also have limiting common generators on the two factors from (11), because $a_2-a_1\to0$. They generate the diagonal copy of $SL(d,\mathbb R)$. Bracketing the second-factor $E_{12}$ with the diagonal algebra gives the full second algebra, by simplicity of $\mathfrak{sl}(d,\mathbb R)$. Thus the limiting group is the entire product. Section 3.1 gives exact attainment at cost $O(h^{-2}(1+\log(1/R_*)))$. The carrier closes after each word of the repeated step, so the excursion bound is independent of $m$. This proves (17).

## 8. Local implementation and limitations

For the pure-strain motions above the field $u(t,x)=S(t)(x-x_0)$ is the gradient of the harmonic quadratic $(x-x_0)^T S(t)(x-x_0)/2$. In three dimensions a planar trace-free strain extends by zero in the third direction. A cloud initially in radius $r_*$ about $x_0$ stays in radius $(1+\delta)r_*$. The calculations therefore need only this local velocity history.
Without a force-size requirement a smooth finite-energy realization in the forced Euler equation is elementary. For $v=S(t)y$, $y=x-x_0$, the vector potential $(v\times y)/3$ has curl $v$ by homogeneity and zero divergence of $v$. Cut off the potential in a larger ball and take its curl. Choose a pressure equal to $-y^T(\dot S+S^2)y/2$ on the inner ball, cut off in the same manner. Then $\partial_t u+u\cdot\nabla u+\nabla\pi$ vanishes on the inner ball and outside the larger ball. This local extension method already appears in the discussion in Paper II, §1.2.

**Conditional consequence.** If the exterior realization theorem of Paper II, Theorem 1.1, holds as stated, the velocity histories of Theorem 1 can be realized simultaneously in finitely many disjoint closed balls in three dimensions, with independent targets and control schedules. Choose the initial clouds with room for their excursions. For every prescribed $k$ and $\epsilon>0$ one can then arrange for both vorticity and force to be supported outside all the balls and for the force and its first $k$ time derivatives to have spatial $H^k$ norm below $\epsilon$ throughout. This follows by applying that theorem to the listed harmonic quadratics. We have not verified its proof. The statement allows the total energy and exterior support diameter to vary. A small exterior force does not imply small local strain cost.

Equation (1) is used as a passive orientation law. It omits thermal noise, wall effects, finite particle interactions and feedback, and the Euler extension only realizes the prescribed carrier velocity. There is no assertion that a viscous laboratory suspension follows an inviscid Euler solution. Some constructions use many rapid changes or strongly stretch the orientation maps before undoing those stretches. Noise sensitivity, control bandwidth and limits on peak strain could materially change the result. All constants can deteriorate for close shape parameters. Neither a continuum of independently specified shapes nor an isolated sphere is covered.

## 9. Numerical example and reproduction

Use the pair $\lambda_1=3/7$, $\lambda_2=5/7$ from §1.1. Both start on the vertical axis. One actual family of zero-spin planar protocols is as follows.

* For $W$, repeat the four excursions in §5.1 with $t=-2/3$ and all angular stages starting at angle zero. Use the nearest integer to $h^{-3}$ repetitions.
* For $Q$, repeat (10) with angles zero and $\pi$. Use the nearest integer to $\log(1/h)/(2(16/3)a_1 h^3)$ repetitions.
* Compare $W$ with $Q W Q^{-1}$, applying the rightmost operation first. Each closed part gives the fluid back exactly. Both protocols keep the excursion at most $\exp h-1+\pi\sinh^2 h$ by (8) and the polar representation.

Equation (10) gives the leading stretch $\exp((16/3)a_i h^3 D)$ per repetition. Consequently the argument in §5.3 gives a limiting difference of outgoing angles $\arctan(e_2)-\arctan(e_1)$, about $5.50^\circ$, for the conjugated protocol. The direct difference from $W$ alone tends to zero. Here the two shapes have $e_i$ equal to $360/2401$ and $600/2401$.

| $h$ | Excursion ceiling, rounded up | Separation with $W$ | With $QWQ^{-1}$ | Strain with $QWQ^{-1}$ |
|---:|---:|---:|---:|---:|
| 0.1000 | 0.137 | 0.577° | 5.660° | 2,276 |
| 0.0500 | 0.060 | 0.287° | 5.551° | 10,613 |
| 0.0250 | 0.028 | 0.143° | 5.517° | 48,538 |
| 0.0125 | 0.014 | 0.072° | 5.507° | 218,572 |

These are calculated responses, with substantial accumulated strain. One angular excursion including both radial ramps costs $2h+|\theta_1-\theta_0|\sinh h\cosh h$. The table illustrates separation of two initial directions. It does not optimize the cost for a specified final angle.

Run **check.py** in Python 3. For an angular stage starting at zero, work in the frame of $R$ followed by a rotation through $\theta/2$. The angular generator per unit angle is the constant matrix $\lambda\sinh h\cosh h\, B-(1/2+\sinh^2 h)J$. Its square is a negative multiple of identity, giving an exact propagator formula. The code evaluates it numerically, checks against a separate integration in laboratory coordinates, and tests the three-dimensional rotation closure and coefficients. It also checks the algebra on 383 rational shapes with exact fractions. Run `uv run --python 3.12 challenge.py` for the laboratory-frame series and quarter-turn checks in the review. From the repository root `lean formal/Fibers.lean` verifies eight integer identities and examples after clearing denominators, including the leading coefficients, separation identities and first-derivative minors. The formal checks do not cover the control or limiting arguments.
