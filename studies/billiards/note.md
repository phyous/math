# Two exits in a circular billiard

**Where should the second exit go?** Imagine particles bouncing around a perfectly round room, with mirror-like walls and two equally small openings. We want as few particles as possible still inside very late. Exactly opposite is a tempting choice. We find that the best separation approaches opposite with a small offset that matters even as the exits shrink.

Our proposed rule is to move the second opening away from the opposite point by a fraction

$$a_*=\frac{3-\sqrt5}{2}=0.381966\ldots$$

of the width of one opening. At late times and small widths, the surviving fraction is then about **12.73% lower** than with opposite openings. The percentage concerns the particles still inside, which by then are rare. If you care about the first few bounces, the same move can make things worse.

The placement rule has a direct argument. We also found a simpler way to connect this experiment to the Riemann hypothesis. Fix the shift at three eighths of an opening width and count how many particles remain after a specified number of bounces. Our proposed equivalence concerns how quickly the predictions for that count improve as the openings shrink. A wider family of fixed placements tests its generalization for even Dirichlet characters. None of these equivalences establishes the hypotheses.

## What we checked

In this table each exit spans 1/64 of the circumference. We used an offset of 3/8 of an exit width and began at the wall with the invariant distribution of outgoing trajectories. Entries give the percentage still inside. We integrated the actual finite sequence of bounces over all initial angles and positions.

| Wall collisions | Opposite | Offset | Relative change in survivors |
|---:|---:|---:|---:|
| 16 | 57.496% | 57.888% | 0.68% more |
| 64 | 11.779% | 11.751% | 0.24% fewer |
| 128 | 5.378% | 4.863% | 9.58% fewer |
| 256 | 2.591% | 2.298% | 11.31% fewer |

A separate simulation followed 16,777,216 paired trajectories. Independent arithmetic with interval bounds checked the best position against **all** separations at five widths. For exits spanning 1/1,024 of the circumference, all four conventions for launching and timing particles gave offsets between 0.3818 and 0.3819 exit widths.

We used the first known zero of the zeta function to predict when the error should point up or down. After combining four sizes of openings to remove a background trend, all 22 predicted signs matched. A separate test using one size at a time matched just 11 out of 22. The two predictions use different, preselected sizes. See the single-setting criterion and finite sign certificates below.

The small-exit condition matters. For widths of 1/20 of a turn, both mixed timing conventions put the best separation at about 0.06484 of a turn, much closer together. That conclusion comes from an exact comparison of every quadratic piece in the angle variable.

## Relation to prior work

[Bunimovich and Dettmann, *A billiard in an open circle and the Riemann zeta function*](https://people.maths.bris.ac.uk/~macpd/corr/circ2.pdf) give the four measures and clocks, the periodic-orbit formula, Mellin transforms and residues. See the [journal version](https://doi.org/10.1080/10586458.2024.2423180), particularly Theorems 2, 3 and 5 and the questions following equations (19)–(23). Their earlier [preprint, section 8](https://arxiv.org/abs/math/0603373) raises the even-character question. They already identify an extra constant for certain angles, including a fifth of a circle. [Sergaev](https://doi.org/10.5281/zenodo.24465052) gives an explicit uniform finite-time bound for the map start with the time clock, the antipodal cusp for the long-time coefficient, angular and time extrapolation, grouped endpoint integration and seven sign certificates for a one-hole versus two-hole contrast. Our finite-time calculations build on the endpoint approach of these works. We use one two-exit arrangement at a fixed fraction of the exit width from opposition and vary the size.

Our proposed contributions are a global design rule for angles allowed to change with opening size, a common treatment of the order of limits for all four clocks and measures, a finite-time correction and alignment profile, and criteria that avoid assuming an absolutely convergent expansion over zeros. We address the published paper’s questions using its formulas. We leave its stronger Conjecture 1 about the whole residue series open.

The [standard Riemann claim in the release](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637), interpreted in the classical degree-one case over the rationals, would supply the hypotheses needed for the fine error bounds below. These hypotheses predate the release. This note has undergone internal checks only. Neither this proof nor the interpretation of the release has been independently certified.

## Setup and normalization

A particle moves at unit speed inside a unit circle. At a reflection, the angle of incidence equals the angle of reflection. Put $w=\Delta/(2\pi)$ for the width of either opening in turns, and $r=\theta/(2\pi)$ for their separation. In the placement problem take $w\le r\le1/2$, using reflection symmetry. Use $r=0$ for a single opening.

The collision point advances by a constant fraction $f$ of a turn at each bounce. Its starting phase is uniform. Write $d(f)$ for the density of $f$ and $l(f)$ for the time per step in the chosen units. Put $u=\sin(\pi f)$. For the map we start at the wall, and for the flow we use a uniform point and direction in the disk, projecting to the preceding collision as needed. The paper’s four conventions are

| Label | Start | Clock | Density $d$ | Step $l$ | Mean $c=\int_0^1 d l$ |
|---|---|---|---|---|---|
| 1 | Map | Bounces | $\pi u/2$ | 1 | 1 |
| $2'$ | Map | Time | $\pi u/2$ | $2u$ | $\pi/2$ |
| $2''$ | Flow | Bounces | $2u^2$ | 1 | 1 |
| 3 | Flow | Time | $2u^2$ | $2u$ | $16/(3\pi)$ |

Write $\rho=d l$, suppressing the label. Let $p_T(r,w)$ be the surviving fraction and $P(r,w)$ the limit of $T p_T(r,w)$ as $T$ tends to infinity. Define

$$G(y,x)=(x-y)_+^2+(1-x-y)_+^2,\qquad t_+=\max(0,t),$$

$$A(n)=\sum_{\substack{1\le b\le n\\(b,n)=1}}\rho(b/n),\qquad C(n)=\sum_{b=1}^n\rho(b/n).$$

In particular $A(1)=C(1)=0$. By Möbius inversion $A=\mu*C$ under Dirichlet convolution. The trapezoid bound on $[0,1]$ gives

$$C(n)=cn+e(n),\qquad |e(n)|\le 30/n,$$

since the endpoint values vanish and $|\rho''|\le36\pi^2$. With fractional part denoted by braces, the published orbit formula becomes

$$P(r,w)=\sum_{n\ge1}\frac{A(n)}{n}G(nw,\{nr\}).\tag{1}$$

Only $n<1/w$ contributes. For $2''$, $A(n)=\varphi(n)-\mu(n)$, and $2'$ multiplies this by $\pi/2$. The periodic gaps in the formula explain why very nearly repeating trajectories dominate late survival.

## A bound valid at finite times

For $w<1/4$ and $Tw\ge32$, set $\eta=12/(Tw)$. We obtain, uniformly in the relative angle,

$$\frac{1-\eta}{1+\eta}P(r,w)\le T p_T(r,w)
\le\frac{1+\eta}{1-\eta}P(r,w)+\frac{180}{T}.\tag{2}$$

Here is a derivation, also fixing the normalization in (1). Conditional on $f$ there are $R$ collision checks with $|R-T/l(f)|\le2$. The possible fractional first flight has no effect on that inequality or on uniformity of the starting phase. Ignore the measure-zero grazing endpoints.

By Dirichlet approximation take a reduced $b/n$ with $1\le n\le R$ and $n|\delta|\le1/R$, where $\delta=f-b/n$. If $n\ge R/2$, the first $n$ points differ from the regular grid by shifts in an interval of length at most $1/R$. Their gaps are at most $3/R<w$ and no one survives. For smaller $n$, each residue class of collisions modulo $n$ sweeps a connected interval because $n|\delta|<w$. Up to a common translation this interval contains a stretch of length $w+(R-2n)|\delta|$ and is contained in one of length $w+R|\delta|$. The same holds for the second opening. The ideal grid leaves gaps with lengths $\{nr\}/n$ and $(1-\{nr\})/n$, each repeated $n$ times.

It follows that a survivor is possible only for $n<1/w$ and $|\delta|\le3/(nT)$. These neighborhoods are disjoint by the separation of reduced fractions. Throughout each such neighborhood the same interval argument applies, since $n|\delta|<w$ and $R>2n$. More explicitly the surviving phase length lies between

$$\big(x-nw-nB|\delta|\big)_+ +\big(1-x-nw-nB|\delta|\big)_+,$$

evaluated at $B=R$ for the lower bound and $B=R-2n$ for the upper, with $x=\{nr\}$. For $n\ge2$ we have $\sin(\pi b/n)\ge2/n$. Thus the relative change of the sine is at most $5/T$. The density differs from its center value by at most a fraction $\eta$, and both slopes $B$ are within relative error $\eta$ of $T/l(b/n)$. For the latter, the absolute clock tolerance of two and the loss of $2n$ cost at most $(4+4n)/T$ in relative units, besides the reciprocal length error of at most $6/T$.

The lower triangular profiles after substitution fit inside the respective neighborhoods. Extending the upper ones gives an upper bound. Integration of each triangle yields its squared height divided by the slope. At the two endpoints $n=1$, the density is at most $2\pi^2$ times distance to the nearer endpoint. Their total contribution after multiplying by $T$ is at most $18\pi^2/T$. This gives (2).

For example with $w=1/64$ and an offset of $3/8$ width, the lower and upper bounds applied in opposite directions certify a relative reduction greater than 10% for **each** convention whenever $T\ge160{,}000$. This is a conservative sufficient time. The direct finite-bounce calculation above gives an earlier comparison for case 1.

## All possible ways the angle can vary

Define the normalized score

$$Q(r,w)=\frac{\pi^2 w}{2c}P(r,w).$$

Consider any sequence with $w\to0$ and $r\to r_0$. There are two kinds of limits, after taking a subsequence if necessary.

1. If $r_0$ is irrational or $|r-r_0|/w\to\infty$, the limit is $1/2$.
2. Otherwise write $r_0$ in lowest terms with denominator $b$ and suppose $|r-r_0|/w\to a<\infty$. Choose a pair of residues $U,V$ uniformly modulo $b$ subject to $\gcd(U,V,b)=1$. Set $X=U/b$. Then the limit is

$$F_b(a)=3\int_0^1\mathbb{E}\,G(y,\{X+ay\})\,dy.\tag{3}$$

To prove this, first replace $A(n)$ by $c\varphi(n)$. The error in the normalized sum is at most a constant times

$$w\sum_{n\le1/w}\frac{1}{n}\sum_{k\mid n}\frac1k=O(w\log(1/w)).$$

Use $\varphi(n)/n=\sum_{d\mid n}\mu(d)/d$ and put $n=dm$. The discarded $d>D$ tail is bounded uniformly by a constant times $\sum_{d>D}d^{-2}$. At each fixed $d$ the variable $y=dmw$ produces Riemann sums. In case 1 the nonzero Fourier modes of $\{dmr\}$ average to zero. For each fixed mode $k\ne0$, geometric sums give an error controlled by $w/\|kdr\|$ where the norm denotes distance to an integer. This tends to zero, even at a limiting rational resonance if $|r-r_0|/w$ diverges. One can first approximate the continuous periodic gap function by finite trigonometric sums with coefficients continuous in $y$, then approximate those coefficients by step functions. The mean gap function integrates to $1/6$. The prefactor is 3 from $\zeta(2)=\pi^2/6$.

In case 2 separate $m$ into residues modulo $b$. The normalized Möbius average of the residue $dm$ is exactly the law of $U$ above. Indeed the primes outside $b$ cancel against the normalizing Euler product. Each prime dividing $b$ excludes the simultaneous zero of the two coordinates modulo that prime. Multiplication by a numerator coprime to $b$ preserves the law, as does negation. The drift is therefore $ay$ in (3), with either sign giving the same answer.

## Why the half-turn wins

Let $c_b(k)=\mathbb{E}\cos(2\pi k X)$. The Chinese remainder theorem gives one factor per prime power $p^e$ exactly dividing $b$. The factor is 1 when $p^e$ divides $k$, $-1/(p^2-1)$ when $p^{e-1}$ divides $k$ but $p^e$ does not, and 0 otherwise. This follows by removing the pairs simultaneously divisible by $p$.

For $a>0$, $a\ne1$, expand the periodic gap function. Its nonzero Fourier coefficient at $k$ is

$$4\left(\frac{1-y}{(2\pi k)^2}+\frac{\sin(2\pi k y)}{(2\pi k)^3}\right).$$

Termwise integration, justified by uniform absolute convergence, gives

$$F_b(a)=\frac12+\frac{3}{2\pi^4 a^2(1-a^2)}\sum_{k\ge1}\frac{c_b(k)(1-\cos(2\pi k a))}{k^4}.\tag{4}$$

We use the Fourier identity

$$\sum_{k\ge1}\frac{1-\cos(2\pi k a)}{k^4}
=\frac{\pi^4}{3}\{a\}^2(1-\{a\})^2.$$

At $a=1$ this gives $F_b=1/2$ by continuity. At $a=0$, equation (3) gives $F_b=1/2$ for $b>1$ and 1 for $b=1$. For example, the mean of the second Bernoulli polynomial at $X$ vanishes for $b>1$ by the same primitive-pair average, since at any prime dividing $b$ the multiplier is proportional to $1-p^2/p^2$.

For $a>1$, use $c_b(k)\le1$ and the negative denominator in (4). The largest possible loss from $1/2$ is at most

$$\frac{\{a\}^2(1-\{a\})^2}{2a^2(a^2-1)}\le\frac1{27}.$$

For $1<a<2$ put $z=a-1$ and bound by $z(1-z)^2/4$. For $a\ge2$ the bound is smaller.

Now take $0<a<1$. For $b=1$ the correction is positive. For odd $b>1$ each coefficient is at least $-1/8$, giving $F_b\ge 7/16$. The same lower bound holds for all $b>2$ as follows.

- Restricting the positive sum in the Fourier identity to multiples of $d$ leaves at most a fraction $1/d^2$. Indeed $\{da\}(1-\{da\})\le d a(1-a)$ by subadditivity of the periodic function $x\mapsto\{x\}(1-\{x\})$. For two summands in $[0,1]$ the difference is twice their product or twice the product of their complements.
- If $4\mid b$, only even indices contribute and their coefficients are at least $-1/3$. The weighted negative part is therefore at most $1/12$ of the positive sum.
- For $b$ even with an odd prime divisor $p$, the negative part of a coefficient is at most

$$\frac1{576}+\frac18\mathbf{1}_{2\mid k}+\frac13\mathbf{1}_{p\mid k}.$$

Indeed if neither divides $k$, a negative product requires at least three negative factors, hence the first bound using primes 2, 3 and 5. When $p$ does not divide $k$, its factor alone bounds the magnitude by $1/8$. The weighted fraction is at most $1/576+1/32+1/27<1/8$. This proves the claimed lower bound.

For $b=2$ and $1/2\le a<1$, the coefficient bound $-1/3$ gives $F_2(a)\ge4/9$. On the remaining interval $0\le a\le1/2$ the residue $X$ takes values 0 and $1/2$ with probabilities $1/3$ and $2/3$. Direct integration in (3) gives

$$F_2(a)=\frac{1/2-a/3}{1-a^2}.$$

The unique minimum is at $a_*$, where the value is $(3+\sqrt5)/12$, strictly below $7/16$. Compactness and the subsequence classification show that every minimizing separation approaches the half-turn with this scaled offset. In particular

$$r_w=\frac12-a_*w+o(w),\qquad
\frac{P(r_w,w)}{P(1/2,w)}\longrightarrow\frac{3+\sqrt5}{6}.$$

The same leading result holds for the actual finite-time optimal score as $w\to0$ and $Tw\to\infty$, since (2) is uniform and $wP$ is bounded. The statement about scaled offsets also holds for any sequence within $o(1)$ of the best normalized score.

## Why the order of limits agrees

For each fixed distinct separation the leading score is $1/2$. With one opening it is 1. By (2) this holds jointly as $w\to0$ and $Tw\to\infty$. In the notation of the published paper the two-hole limit of $\Delta T p_T$ is $2c/\pi$, half the one-hole value.

For completeness, the inner limit for fixed $S=\Delta T$ as $\Delta\to0$ exists. This point matters for the iterated limits in their equations (19)–(20). Here is one way to obtain it from [Marklof and Strömbergsson, Theorems 5.3 and 5.8](https://arxiv.org/abs/0706.4395). A related hitting-time framework is [Dettmann, Marklof and Strömbergsson](https://arxiv.org/abs/1606.04068).

Use row lattices with matrix

$$M_w(f)=\begin{pmatrix}1&f\\0&1\end{pmatrix}
\begin{pmatrix}w&0\\0&1/w\end{pmatrix}.$$

Take the lattice and its translate marked by $(0,-r)M_w(f)$. The probability of avoiding both openings for $R$ checks is the probability that the union of these two sets, after a common uniform torus translation, avoids the rectangle $[0,Rw)\times[0,1)$. In fact a uniform shift $(u,v)$ before multiplication selects precisely indices 0 through $R-1$ horizontally. Vertically, $v+uf$ is still uniform modulo one. A change of one check changes the averaged probability by at most $2w$.

On compact subintervals of $0<f<1$ we can replace $Rw$ by $S/(2\pi l(f))$ with a vanishing error. The change in the uniform translation average is at most twice the area difference. This latter averaged test is bounded and continuous in the lattice, marking and $f$, since the rectangle boundary has zero probability under the translation. For irrational $r$ the affine-lattice theorem 5.3 applies to the marking vector $(0,-r)$ and the underlying linear lattice is recovered by forgetting the mark. For rational $r$ of denominator $b$, theorem 5.8 applies on the principal congruence quotient at level $b$, where that mark is well defined. An endpoint cutoff can then be removed by absolute continuity. This proves existence. The joint bound now gives the same limit in either order.

## A sharper prediction equivalent to RH

We first consider the **infinite-time coefficient** $P$. Put $a_w=(1/2-r_w)/w$. For any one of the four conventions, our proposed criterion is that the following two statements together, for every $\epsilon>0$, are equivalent to ordinary RH.

$$a_w=a_*+O_\epsilon(w^{3/2-\epsilon}),$$

$$Q(r_w,w)=F_2(a_*)+O_\epsilon(w^{3/2-\epsilon}).\tag{5}$$

The argument also gives both implications for the one-hole rate in equation (22) of the paper, and for the one-versus-opposite rate in equation (23). The forward implication holds for all four angles in (23), and the converse for that collection needs just the opposite case. These are also equivalent to the paper’s little-oh statements by using $\epsilon$ smaller than its $\delta$. We do not require the paper’s Conjecture 1.

For one hole, write $E(w)$ and $O(w)$ for the even and odd $n$ sums of $A(n)(1-nw)_+^2/n$. When $0<a<1/2$ we have the exact formula

$$P(1/2-aw,w)=E((1+a)w)+\tfrac14 O(2(1-a)w)+\tfrac14 O(2(1+a)w).\tag{6}$$

Indeed even $n$ give one surviving square and odd $n$ can give two. Terms with $nw\ge1$ vanish on both sides. Near $a_*$ the right side is continuously differentiable in $a$. The derivative of the normalized score is uniformly Lipschitz in $a$ since $A(n)/n$ is bounded and $w\sum_{n<1/w}(nw)^2$ stays bounded. The even $n=2$ square is strictly convex for small $w$. Together with the global result this implies uniqueness of the optimizer in the reflected half-circle for all sufficiently small widths.

### A contour shift that stays away from zeros

Use the Mellin transform with measure $w^{s-1}dw$, put $z=s+1$ and let $h_s(t)=\{t\}^{s+2}+(1-\{t\})^{s+2}$. Equation (1) transforms initially for $\Re s>1$ to $2D_r(s)/(s(s+1)(s+2))$ where

$$D_r(s)=\sum_{n\ge1}\frac{A(n)h_s(nr)}{n^z}
=\sum_{d\ge1}\frac{\mu(d)}{d^z}\sum_{k\ge1}\frac{C(k)h_s(kdr)}{k^z}.\tag{7}$$

The same calculation holds when the multiplier is an even or odd **index** indicator instead of $h_s$. For a fixed rational $r$ of denominator $m$, write $d=e u$ with $e=\gcd(d,m)$. Nonzero Möbius terms require squarefree $e$ and $(u,m)=1$. Expand the dependence on $u$ in characters of the units modulo $m$. Since $h_s$ is even, only even characters occur. Summing $\mu(u)\chi(u)u^{-z}$ gives $1/L(z,\chi)$. The $e(k)$ part of the inner sum converges absolutely for $\Re z>0$. Its $ck$ part gives finite combinations of Hurwitz zetas at $s$ by periodicity, with multipliers bounded in fixed closed strips here.

Under RH for the relevant characters, shift to $\Re s=-1/2+\eta$ for any small positive $\eta$. At this fixed distance to the right of the critical line in $z$, the usual Littlewood bound for $1/L(z,\chi)$ gives growth $O((1+|\Im s|)^{\eta/2})$ for fixed modulus. The periodic zeta sums at the new edge grow as $O((1+|\Im s|)^{1-\eta})$ by the functional equation, with the corresponding strip bound by convexity. The denominator is cubic. Even one extra factor of $s$ from differentiating the scaled arguments in (6) leaves absolute integrability at infinity. The horizontal edges vanish. This uses no assertion on simplicity of zeros.

The pole at 1 gives the leading term already computed. The possible pole at zero is canceled whenever there are only principal even characters, by the reciprocal zeta zero there in the shifted variable. In particular this covers denominators 1, 2, 3, 4 and 6, and both parity sums. For the latter only ordinary RH is required. Thus the normalized score in (6) and its derivative differ from $F_2$ and its derivative by $O_\epsilon(w^{3/2-\epsilon})$ uniformly near $a_*$. The first-order condition at the optimum and $F_2''(a_*)>0$ give (5).

### Recovering the zero condition

Conversely (5) and the uniform Lipschitz estimate give the same accuracy for the value and the derivative at **fixed** $a=a_*$, since the derivative vanishes at the true optimum. Remove the leading term at zero in the Mellin integral. These rates give analytic continuation of both transforms through $-1/2<\Re s<0$. Here the transforms are taken in $w$ on the right side of (6), continued as a definition at larger widths, where they vanish beyond a finite cutoff. The first row of the two-by-two matrix acting on the parity transforms is

$$U=(1+a)^{-s},\qquad
V=\frac{(2(1-a))^{-s}+(2(1+a))^{-s}}4.$$

The other row is their $a$ derivatives. The determinant is

$$U V'-U' V=\frac{s\,U(2(1-a))^{-s}}{2(1-a^2)},$$

which never vanishes in the open strip. It follows that the sum of the parity transforms, the one-hole transform, is holomorphic there.

For a single opening the factor in (7) is

$$D_0(s)=\frac{c\zeta(s)+\sum_{k\ge1}e(k)k^{-z}}{\zeta(z)}.$$

At the opposite position the numerator becomes the sum of $C(k)k^{-z}$ over even $k$, by separating the factor at 2 in the convolution. The contrast $D_0-2D_{1/2}$ therefore has numerator $c(1-2^{1-s})\zeta(s)$ plus the analogous alternating error sum. Either error has magnitude less than 90 in this strip, and $|1-2^{1-s}|\ge1$.

At a hypothetical off-line zero of $\zeta(z)$ on the right, $t=|\Im z|>3\cdot10^{12}$ by [Platt and Trudgian, Theorem 1](https://arxiv.org/abs/2004.09765). By [Leong, Corollary 4](https://arxiv.org/abs/2405.04869) and the functional equation,

$$|\zeta(s)|\ge\frac{\sqrt{t/(4\pi)}}{30.812\log t}>500.$$

For detail, the modulus of the functional equation factor $2^s\pi^{s-1}\sin(\pi s/2)\Gamma(1-s)$ decreases as $\Re s$ increases from $-1/2$ to 0 at those heights. Its logarithmic derivative in that direction is $\log(2\pi)$ plus the nonpositive real part of $(\pi/2)\cot(\pi s/2)$ minus the real part of the digamma function at $1-s$. The latter is at least $\log\lfloor t\rfloor-2$ by retaining the first $\lfloor t\rfloor$ terms of its defining series, with nonnegative remaining terms. At real part zero the modulus is $\sqrt{t\tanh(\pi t/2)/(2\pi)}$. The reciprocal zeta bound applies to $1-s$.

Since $c\ge1$, neither numerator can cancel that zero. This proves the converse in (5) and the converse from either the one-hole rate or the opposite contrast. Symmetry of zeros then gives RH.

## The whole family of rational placements

For a fixed convention let $B_r$ denote the residue at zero in (7) including its Mellin prefactor. For rational $r$ this is well defined unconditionally by the finite character decomposition. It can be nonzero. For example in case $2'$ the positions $1/5$ and $2/5$ give opposite constants of magnitude about 0.292, consistent with the published table. The following assertion for all rational $r$, including zero, and every $\epsilon>0$ is equivalent to GRH for **all even Dirichlet characters**.

$$P(r,w)=\frac{c(1+\mathbf{1}_{r=0})}{\pi^2 w}+B_r+O_{r,\epsilon}(w^{1/2-\epsilon}),\qquad 0\le r<1.\tag{8}$$

The forward direction is the contour shift above. For the reverse, the one-hole test covers the principal character. We must still rule out cancellation for a nonprincipal primitive even character $\chi$ of conductor $q$ at a possible zero $z$ with $1/2<\Re z<1$. Take $s=z-1$.

For a prime $\ell$ not dividing $q$, project (7) over **all** angles $r=b/(q\ell)$ using weights $\overline{\chi}(b)$ for $b$ modulo $q\ell$. Define

$$K_m=\sum_{b\bmod qm}\overline{\chi}(b)h_s(b/(qm)).$$

The projected multiplier of $A(n)$ is zero if $n$ shares a factor with $q$, by primitivity and summation over fibers. Otherwise it equals $\chi(n)K_\ell$ when $\ell\nmid n$, and $\ell\chi(n/\ell)K_1$ when $\ell\mid n$. Write

$$C_\chi=\sum_{k\ge1}\frac{\chi(k)C(k)}{k^z},\qquad C_{\chi,\ell}=\sum_{k\ge1}\frac{\chi(k)C(\ell k)}{k^z},\qquad b_\ell=\chi(\ell)\ell^{-z}.$$

These sums use continuation via $C(k)=ck+e(k)$. Removing the Euler factor at $\ell$ in the Möbius convolution, the projected $D$ is

$$\frac{K_\ell(C_\chi-b_\ell C_{\chi,\ell})+\ell^{1-z}K_1(C_{\chi,\ell}-C_\chi)}
{(1-b_\ell)L(z,\chi)}.\tag{9}$$

In detail, the terms with $\ell\nmid n$ before multiplication by $K_\ell$ give the first parenthesis over the common denominator. Subtract this series from $C_\chi/L(z,\chi)$ and divide by $b_\ell$ to get the series with $A(\ell n)$ in place of $A(n)$.

As $\ell$ grows, $C_{\chi,\ell}=\ell c L(s,\chi)+O(1/\ell)$, whose leading coefficient is nonzero by the functional equation. Also

$$K_\ell\sim\frac{\tau(\overline{\chi})(s+2)L(2,\chi)}{\pi^2\ell}.$$

Indeed two integrations by parts give Fourier coefficient $2(s+2)/(2\pi k)^2+o(k^{-2})$ for $h_s$ as $|k|\to\infty$. The second derivative inside the period is integrable. Summing the Fourier series against the repeated character retains multiples of $\ell$. The ordinary primitive Gauss sum gives the displayed nonzero constant, with the remainder controlled by the convergent inverse squares.

If $K_1\ne0$ the second term of the numerator of (9) dominates as $\ell$ tends to infinity. If $K_1=0$ the first term is nonzero for all sufficiently large $\ell$, since $|b_\ell C_{\chi,\ell}|$ grows without bound. Thus at least one rational placement would have a pole there. But (8), after removal of the two elementary terms at zero, makes all such transforms holomorphic in this strip. This excludes the zero. Primitive functions suffice because imprimitive finite factors have their extra zeros on real part zero in $z$. This completes the criterion.

## A single survival probability is enough

We can dispense with the location of the optimum in (5). We can also prescribe the time and angle in advance.

**Single-setting criterion.** Take an integer $N$, two exits each of width $1/N$ of a turn, and shift one exit from the opposite point by $3/(8N)$ turns. Start at the wall with the invariant collision measure, case 1. Let $p_N$ now denote the probability of missing both exits in the first $N^2$ successive collision checks. The following estimate for every $\epsilon>0$ is equivalent to ordinary RH.

$$\frac{\pi^2 N}{2}p_N=\frac{24}{55}+\frac{692}{9075 N}+O_\epsilon(N^{-3/2+\epsilon}).\tag{10}$$

Either one-sided version suffices. For example, it is enough that for each positive $\epsilon$ the left side is eventually no greater than the two explicit terms plus a constant times $N^{-3/2+\epsilon}$. The quantifier over all large $N$ is essential. A finite sample of these experiments cannot decide RH.

We give the proof in steps. The first deals with cancellation in the infinite-time formula and the second with the cost of stopping at a finite time.

### One value instead of a value and a derivative

Fix any $0\le a<1/2$ and put $Q_a(w)=Q(1/2-aw,w)$ for small $w$, extending by (6) for all positive $w$. For **each** of the four conventions, the estimate

$$Q_a(w)=F_2(a)+O_\epsilon(w^{3/2-\epsilon})\tag{11}$$

is equivalent to RH. The contour shift above proves sufficiency of RH. To prove necessity we need to exclude cancellation at a hypothetical zero $z$ with $1/2<\Re z<1$. Keep $s=z-1$, $U=(1+a)^{-s}$ and set

$$t=2^{-z},\qquad H=\left(\frac{1-a}{1+a}\right)^{-s},\qquad V=\frac{tU}{2}(1+H).$$

Write $e_E,e_O$ for the even and odd parts of the absolutely convergent error sum $\sum e(k)k^{-z}$. The full series for $C$ is $c\zeta(s)+e_E+e_O$. Its odd part is $(1-2t)c\zeta(s)+e_O$. The odd part for $A$ is this last expression divided by $(1-t)\zeta(z)$, by convolution restricted to odd factors. Multiply the full series for $A$ by $U$ and add $V-U$ times its odd part. Thus the Dirichlet factor in (7) for (6) is

$$D_a^*(s)=\frac{U}{(1-t)\zeta(z)}
\left[c\zeta(s)W+(1-t)e_E+\frac{t}{2}(H-1)e_O\right],$$

$$W=\frac{t}{2}\left[(3-2t)+(1-2t)H\right].\tag{12}$$

Here $|H|\le1$ and $1/2<|t|<1/\sqrt2$. If $B=|1-2t|$, then

$$|3-2t|^2=3B^2+6-8|t|^2\ge 3B^2+2>(B+1)^2.$$

Consequently $|W|>1/4$. The error in the square brackets has modulus at most

$$|e_E|+|t|(|e_E|+|e_O|)\le30\zeta(3/2)(2^{-3/2}+2^{-1/2})<96.$$

The earlier lower bound on $|\zeta(s)|$ makes the first term larger than 125 in modulus. No such zero can disappear from the transform. This proves the two-sided converse.

For the one-sided converse put $X=1/w$ and $q(X)=Q_a(1/X)-F_2(a)$. Its Mellin integral from one to infinity with kernel $X^{-u-1}$ has, up to terms holomorphic in the open strip below, the same poles as

$$\frac{\pi^2 D_a^*(s)}{c\,s(s+1)(s+2)},\qquad s=u+1.$$

The leading pole at $u=0$ is removed by centering. There are no real singularities for $u>-3/2$. At $s=0$ the factor $1/\zeta(s+1)$ cancels the possible pole. For either choice of sign, a one-sided bound makes $C_\epsilon X^{-3/2+\epsilon}\pm q(X)$ eventually nonnegative. By Landau's argument its transform converges in $\Re u>-3/2+\epsilon$. Indeed, setting $X=e^v$ gives a Laplace transform of a nonnegative tail. Analytic continuation through a real abscissa of convergence would give a Taylor series centered just to its right that converges past it. Its coefficients in the direction of decreasing argument are nonnegative integral moments. Monotone convergence would give a convergent integral past the abscissa, a contradiction. Letting $\epsilon$ decrease now gives the same exclusion of poles as before.

### Passing to integer widths and optimized values

The partial sums of $A(n)/n$ through $X$ over even and odd indices, respectively, are

$$\frac{6cX}{\pi^2}\left(\frac13,\frac23\right)+O(\log(2X)).$$

To see this, replacing $A$ by $c\varphi$ costs $O(\log(2X))$ by the estimate used for (3). Sum $\varphi(n)/n=\sum_{d\mid n}\mu(d)/d$ first over all indices and then over odd indices, counting odd multiples of odd $d$ with an error of at most one. The odd-index product omits the factor $1-2^{-2}$ and has density $1/2$ before that omission. This yields the displayed constants.

In each parity sum the weight in (6) has the form $K_a(n/X)$, where

$$K_{a,E}(y)=(1-(1+a)y)_+^2,$$

$$K_{a,O}(y)=(1/2-(1-a)y)_+^2+(1/2-(1+a)y)_+^2.$$

The functions and their first derivatives have bounded variation uniformly on compact $a$ intervals in $[0,1/2)$. Partial summation gives errors $O(\log(2X)/X)$ for the normalized score and its $a$ derivative compared with $F_2,F_2'$, using a right derivative at zero. Differentiating in $X$ instead gives weights $-(K_a+yK_a')/X^2$ of zero continuum integral. Hence $q'(X)=O(\log(2X)/X^2)$. Thus values at integer $X=N$ suffice for (11) in either direction.

The global placement result now gives unconditionally $a_w-a_*=O(w\log(2/w))$ by the first-order condition and positive limiting curvature. The uniform derivative Lipschitz bound then shows that replacing the true minimum by the value at $a_*$ costs $O(w^2\log^2(2/w))$. Consequently the **minimum value alone** at the rate in (5) also suffices for RH.

## The finite-time correction

For compact subintervals of $0<a<1/2$, let

$$Q_{T,a}(w)=\frac{\pi^2 wT}{2c}p_T(1/2-aw,w),\quad c_2=\int_0^1d(f)l(f)^2\,df.$$

As $w\to0$ and $Tw\to\infty$, our refinement for the four conventions is

$$Q_{T,a}(w)=Q_a(w)+\frac{c_2}{cTw}K(a)
+O\left(\frac{1}{(Tw)^2}+\frac{\log(2/w)}{T}\right),$$

$$K(a)=\frac1{96}\left(\frac9{(1+a)^2}+\frac1{(1-a)^2}\right).\tag{13}$$

The ratios $c_2/c$ in table order are $1,16/(3\pi),1,9\pi/16$. For case 1 put $a=3/8$, $w=1/N$ and $T=N^2$. Then $F_2(a)=24/55$, $K(a)=692/9075$, and the remainder in (13) is smaller than $N^{-3/2}$. This proves (10) from (11) and conversely.

**Proof.** Use the rational windows of the finite-time bound (2). At a reduced $b/n$, $n\ge2$, put $l_0=l(b/n)$ and $d_0=d(b/n)$. The phase intervals are translates of the openings by successive multiples of the step. The sign of that translation may be chosen by reversing their order. For a fixed number $R$ of checks and positive detuning $x=f-b/n$, the first and last indices of the class $i$ modulo $n$ are

$$i,\qquad J_i=R-1-((R-1-i)\bmod n),\qquad 0\le i<n.$$

Each class gives one connected interval, since $nx<w$. At zero detuning the starts of the two grids are separated from their neighbors by at least $\min(a,1/2-a)w$. This is much larger than $nx$ in the contributing windows. Both the start and end orders are therefore stable. For neighboring starts of spacing $g$ with classes $i,j$ the uncovered length is

$$(g-w-(J_i-j)x)_+.$$

For negative detuning exchange the roles of the first and last ends. This exact endpoint construction follows the method in [Sergaev, sections 2 and 6](https://doi.org/10.5281/zenodo.24465052). We need a consequence of averaging the slopes.

For either gap type, each of the two lists $i,j$ runs through every residue once. In particular the slopes $D=J_i-j$ average **exactly** $R-n$ on either side of the rational. More explicitly, $j=i+h$ modulo $n$ for a fixed shift $h$. With $k=(R-1+h)\bmod n$, the two possible slopes are $R-1-k$ and $R-1-k-n$ with multiplicities $k+1$ and $n-k-1$. This is because $((R-1-i)\bmod n)+j$ is either $k$ or $k+n$.

For a time clock, the localization in (2) and the relative length bounds first sharpen the contributing window to $|x|\le C l_0/(nT)$. Indeed, $R-2n$ is bounded below by a constant times $T/l_0$ on the original window. Thus the variation of $T/l(f)$ is $O(1/(n l_0))=O(1)$ and $d(f)=d_0(1+O(1/T))$. The same statements hold trivially for the bounce clock with the density estimate from (2). Bound survival above and below using constant integer counts $R=T/l_0+O(1)$ enclosing every possible count. The ramps for these counts are supported in the enlarged window of the same order. For a start inside a chord the initial fractional flight changes the count within those bounds, and conditional on it the first phase remains uniform.

The integral of a ramp on one side is $(g-w)_+^2/(2D)$. Expanding each reciprocal and averaging over each type of gap gives

$$\frac1n\sum_i\frac{T}{D_i}=l_0+\frac{n l_0^2}{T}+O\left(l_0\left[\frac1T+\frac{n^2}{T^2}\right]\right).$$

The two sides together remove the factor of two. The endpoints at $n=1$ cost $O(w/T)$ in normalized units by (2). Thus after normalization, the next term is

$$\frac{\pi^2 w}{2cT}\sum_n A_2(n)K_{a,\mathrm{parity}(n)}(nw),$$

where $A_2$ uses $d l^2$ in place of $d l$. The remaining error is $O(1/T+(Tw)^{-2})$, since the leading sum stays bounded in normalized units. Apply the same parity summation with $c_2$ in place of $c$ and an extra weight $y$. It gives

$$K(a)=\int_0^1 y\left(K_{a,E}(y)+2K_{a,O}(y)\right)dy$$

and contributes the logarithmic error of (13). Integrating each square gives the stated expression. The formula also explains why twice the normalized reading at $2T$ minus the reading at $T$ removes the leading finite-time bias, a comparison used numerically by Sergaev.

For $T=N^2$ the minimum of the finite-time score has the same expansion at $a_*$ up to $O(N^{-2}\log^2 N)$. Indeed all minimizers eventually lie near $a_*$ by (2). There the finite score differs uniformly from $Q_a(1/N)+(c_2/c)K(a)/N$ by $O(N^{-2}\log N)$. The derivative estimate above puts the minimum of this last smooth approximation within $O((\log N)/N)$ of $a_*$. Its value there changes by at most $O(N^{-2}\log^2 N)$. Thus a finite optimized value with the correction in (13) also gives a criterion.

## The narrow region near opposite exits

The value $a=0$ was excluded from (13) for a reason. At even denominators the two grids then coincide. In the preceding calculation, their merged copies now run modulo $n/2$ because the numerator is odd. The mean slope becomes $R-n/2$ in place of $R-n$. In the correction, the even part is halved. Thus $K(0+)=5/48$ is replaced at exact opposition by $1/16$.

In the bounce clock, move the exit from opposite by $\lambda/T$ turns with $\lambda\ge0$ fixed. Denote the associated finite normalized score by $Q_{T,\lambda/(Tw)}(w)$. For either bounce convention we obtain

$$Tw\left[Q_{T,0}(w)-Q_{T,\lambda/(Tw)}(w)\right]
=J(\lambda)+O\left(\frac1{Tw}+w\log(2/w)\right),$$

$$J(\lambda)=
\begin{cases}
\lambda^2-4\lambda^3/3+2\lambda^4/3,&0\le\lambda\le1/2,\\
\lambda/3-1/24,&\lambda\ge1/2.
\end{cases}\tag{14}$$

The leading change is quadratic near alignment. The linear dependence associated with the infinite-time cusp appears beyond this narrow region.

Here is a derivation, uniform for $\lambda$ in a bounded interval. At each even denominator, pair the indices $i$ and $i+n/2$ modulo $n$. For a positive detuning $x$ and shift $b_0=\lambda/T$, the first ends in a cluster have relative coordinates $ix$ and $jx+b_0$. Their minimum averaged over clusters is

$$\frac{n-1}{2}x-\frac12(nx/2-b_0)_+.$$

The last indices differ by $n/2$ in either direction equally often as well. The mean of their maximum with the same shift is the mean of $J_i x$ plus $b_0+(nx/2-b_0)_+/2$. The apertures in a cluster overlap since the displacement and $nx$ are $O(1/T)$, much smaller than $w$. Different clusters retain their endpoint order. The mean extension of a cluster is therefore $(T-n)x+\max(b_0,nx/2)$, compared with $(T-n/2)x$ at exact opposition. The negative side has the same mean.

We can integrate the difference of the unclipped gaps up to $x=(1-nw)/(nT)$ before clipping. To justify the error, each gap before clipping differs from $1/n-w-Tx$ by at most $C/T$ on the contributing interval. A different clipping decision can therefore occur only on an interval of length $O(T^{-2})$ and costs $O(T^{-3})$ in the integral per gap. This works even at a threshold. At odd denominators the two initial spacings change by opposite amounts and the mean slopes stay the same, so the first-order changes cancel. The same clipping estimate applies there with $1/(2n)$ as the initial spacing. The summed error after the scaling in (14) is $O(1/(Tw))$, using at most $O(w^{-3})$ gaps and the normalization factor of order $T^2w^2$. The relative density error and the endpoint terms cost $O(w)$ or less on that scale.

For even $n$ put $v=nTx$. The leading loss after this change of variable, with both signs of detuning and after multiplying by $T$, is the density at the rational times

$$\frac2T\int_0^{1-nw}(\lambda-v/2)_+\,dv.$$

The even-index summation above therefore yields

$$J(\lambda)=2\int_0^1 y\int_0^{1-y}(\lambda-v/2)_+\,dv\,dy.$$

Elementary integration gives (14). This calculation is separate from the sign tests below.

## A check using the first zeta zero

**Prediction.** Let $q_N$ be the left side of (10) minus its two explicit terms. Set

$$L_N=N^{3/2}\left(64q_{8N}-48q_{4N}+12q_{2N}-q_N\right).\tag{15}$$

The combination applies the operator $f(N)\mapsto4f(2N)-f(N)$ three times. It annihilates $N^{-2}$ times any quadratic in $\log N$, even with coefficients periodic of period one in $\log_2 N$. This targets the lower-order terms associated with $s=-1$ and the parity denominator. We do not assume a convergent sum of residues.

For the first nontrivial zero $\rho=1/2+i\gamma$ with positive imaginary part let $s_0=\rho-1$. Define the normalized residue at $a=3/8$ by

$$R=\frac{\pi^2}{s_0(s_0+1)(s_0+2)\zeta'(\rho)}
\left[\zeta(s+1)D_a^*(s)\right]_{s=s_0}.$$

The product in brackets denotes the numerator after cancellation of the denominator in (12). We are using case 1, so $c=1$. The prediction from this one conjugate pair for the uncombined statistic $N^{3/2}q_N$ is $2\Re(RN^{i\gamma})$. For (15) replace $R$ by $R_*=R(2^\rho-1)^3$. Their respective amplitudes are about 0.012996 and 0.173805.

**What is guaranteed.** Both statistics take both signs infinitely often. For either sign,

$$\limsup_{N\to\infty}\ \pm N^{3/2}q_N\ge |R|>0.00649,\qquad
\limsup_{N\to\infty}\ \pm L_N\ge |R_*|>0.08690.\tag{16}$$

Indeed, on the continuous variable $X$, the transform of $q(X)$ has a simple pole of residue $R$ at $u=\rho-2$. The three differences multiply the residue by $(4\cdot 2^u-1)^3$, which there is $(2^\rho-1)^3$. If $q(X)$ or its negative were eventually bounded above by $bX^{-3/2}$ with $0<b<|R|$, the nonnegative tail after subtraction from that envelope would have a transform converging in $\Re u>-3/2$ by the Landau argument above. Its modulus at $\sigma+i\gamma$ cannot exceed its value at $\sigma$. Multiply by $\sigma+3/2$ and let $\sigma$ decrease to $-3/2$. This gives $|R|\le b$, a contradiction. The same holds for the differenced function. The derivative bound and (13) transfer the statements to integer arguments and the finite-time statistics. No assertion about the signs at any *particular* sizes follows from this proof.

**Computing the residue.** In case 1, $C(k)=(\pi/2)\cot(\pi/(2k))$. For $k\ge2$ the error in $C(k)=k+e(k)$ is

$$e(k)=-2\sum_{j\ge1}\frac{\zeta(2j)}{4^j k^{2j-1}}.$$

Treat $k=1$ separately. In the Dirichlet sum each power then uses $\zeta(s+2j)-1$, with even part $2^{-s-2j}\zeta(s+2j)$. This lets `poles.py` evaluate (12) by interval arithmetic. It includes the mixed and flow conventions as checks, using $C(k)=k$ for the normalized mixed case and $3\cot(\pi/(2k))-\cot(3\pi/(2k))$ for case 3 when $k\ge2$. The last case has coefficients $4(3^{2j-1}-3)\zeta(2j)/(\pi 4^j)$. For all cases the tail after index 115 has modulus at most $12\sum_{j>115}(9/16)^j$, since $\sum_{k\ge2} k^{1/2-2j}\le3\cdot4^{-j}$ there.

### Finite sign certificates

We selected the sizes before evaluating the large examples, after a pilot at $N\le1024$. For each statistic use its own complex coefficient $Z=R$ or $R_*$. Take the nearest integer to

$$\exp((j\pi-\arg Z)/\gamma)$$

for every integer $j$ yielding $2048\le N\le262144$. Our archived internal plan includes all 22 predictions in each series. The expected signs alternate. Both tests use the same range of sizes, with different points because the phases differ.

| Statistic | Matched | Missed | Unresolved |
|:---|---:|---:|---:|
| Four sizes combined | 22 | 0 | 0 |
| One size | 11 | 11 | 0 |

All 22 single-size values were positive. For the combined series the smallest certified magnitude exceeds 0.0836. This is a deterministic test of the signs on specifically chosen inputs. There is no independence assumption, statistical confidence level, or new measurement of a zeta zero.

Here are details of the certificates. Let $S_j$ be $Q_a(1/N)$ with the extra weight $(n/N)^j$ in (1) for $j=0,1,2$. Set $T=N^2$, $a=3/8$ and

$$B_N=\frac{\pi^4 T(1+\log N)}{12N(T-2N)^2}.$$

The following bounds for the normalized finite reading use case 1 and $N>10$.

$$S_0+\frac{S_1}{N}+\frac{S_2}{T}-B_N\ \le\ 
Q_{T,a}(1/N)\ \le\ S_0+\frac{S_1}{N}+\frac{5S_2}{4(T-2N)}+B_N.\tag{17}$$

To check the range, use Dirichlet approximation with denominator at most $T$ as in (2), now with exactly $R=T$. For $n\ge T/2$ the largest gap is at most $3/T<w$. For smaller $n$ a survivor needs $n<N$ and $n|x|\le 1/(T-2N)$. The neighborhoods are disjoint. This last bound is below $1/(8N)$, the lower bound on distinct start spacings at these rationals. So the exact slopes apply.

With $b=T-D$, the mean of $b$ is $n$, its variance is at most $n^2/4$ since the two values differ by $n$, and $0<b<2n$. Average the identity

$$T/D=1+b/T+b^2/(T(T-b)).$$

This gives both ends of (17) for the constant density in each window. To bound the remaining error use the density derivative bound $\pi^2/2$, including the one-sided endpoint at zero. The integral of $x(h-Dx)_+$ over $x>0$ is $(h_+)^3/(6D^2)$. Per rational there are $n$ copies of each gap, and the sum of their two cubed positive heights is at most $1/n^3$ before replication. Account for both sides, at most $n$ numerators and the normalizing factor. Summing $1/n$ gives $B_N$.

The main implementation used interval cotangents, integer divisor inversion and polynomial prefix sums. The second used only rational arithmetic, bounding $\pi$ by the alternating series in Machin's formula, bounding the cotangent series via Bernoulli numbers, removing prime factors in reverse order and adding the terms directly. It replaced the upper second-moment multiplier $5/4$ by the weaker 2. Both gave all 44 signs with overlapping enclosures.

**Sensitivity.** These comparisons require very high accuracy. A simultaneous relative error of at most $2.9\cdot10^{-11}$ on each input probability preserves all 22 combined signs. At $N=249008$, signed perturbations of $3\cdot10^{-11}$ suffice to reverse the result. For the check, multiply the tolerance by $N^{3/2}$ times the sum of the four finite scores weighted by $1,12,48,64$, and compare with each margin. Independent adversarial signs can attain this whole shift. This is a numerical benchmark. Finite counting noise and geometric imperfections are serious obstacles to a physical experiment.

## Verification and limits

- The exact rational calculation for the mixed conventions enumerated the quadratic pieces for 62 different widths. For denominator 1,024 it compared 476,910 pieces, yielding the offset $42392167/111008547$ in exit widths.
- The independent interval calculation builds the coefficients directly from sines of coprime angles. In scaled offset, each summand has an upper curvature bound and only downward derivative jumps at wraps. On a grid cell of length $h$, an upper curvature bound $M$ puts the function above its endpoint chord minus $Mh^2/8$. This rules out the entire exterior of the half-width region. Inside, convexity and interval signs of the derivative bracket the minimum. Both mixed conventions agree with the exact calculation.
- The finite map check split the frequency range at all possible changes in the ordering of interval endpoints. The uncovered length is linear between such changes, so integration against the sine density uses only elementary antiderivatives. There were 220,210 endpoint knots across the two layouts at 256 bounces. The independent particle calculation uses a common sequence of initial conditions for both layouts.
- For the finite correction we evaluated 11 sizes through 1,048,576 bounces. At the last size, the scaled correction was 0.076275, compared to the limiting 0.076253. Two methods for the exact finite probability agreed to within $10^{-39}$ on 25 smaller tests covering 678,854 endpoint knots. We also tested (14) at nine offsets per size. At $N=1024$ all nine scaled results lay within 0.00186 of their predictions.
- We checked 1,152 integrals of (3) by exact rational piecewise integration against the Fourier expression. Character tests included 5,472 coefficient comparisons at conductors 5, 7, 8, 9 and 12, including nonreal characters. These check the mechanism, without settling any statement about unknown zeros.
- The analysis is for ideal point particles, perfectly circular boundaries, elastic reflection, and the stated distributions. Roughness, diffraction, finite particles, nonuniform sources or a different objective such as median escape time call for new models. Priority and the proofs require outside review.
