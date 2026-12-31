## Abstract

Keep the integer grid points visible from both ends of a unit horizontal segment. In the mathematical diffraction pattern of this set, almost all noncentral intensity in a shrinking disk lies **exactly on the vertical axis**. We obtain the first two coefficients of the disk intensity and an off-axis bound smaller than both terms. Concentration of light near the origin on rational rays is not new in itself. Keraitis (28 November 2026) shows it for the $k$-free points of $\mathbb Z^2$, a set defined from one viewpoint, as $k$ grows. There every rational ray keeps a share. New here is that two viewpoints at fixed depth leave a single axis. The calculation needs a small correction to the local character in Theorem 1.1 of Kumar and Ospina, an omitted inverse that matters only at composite denominators. A $15$ by $15$ test changes an intensity factor from $(3+\sqrt5)/2$ to $(3-\sqrt5)/2$. For a Gaussian detector along the favored axis we prove an equivalence to the Riemann hypothesis. It restates that hypothesis for one smoothed sum and proves nothing about the zeta function. There is an additional term with a polynomial of degree nineteen that has to be retained in this test. The direction and disk results are unconditional.

## The pattern and its local frequencies

A point $x\in\mathbb Z^2$ is visible from $a\in\mathbb Z^2$ if the coordinates of $x-a$ have greatest common divisor one. No lattice point intervenes on the segment, and $x=a$ is excluded. Take $S=\{(0,0),(1,0)\}$ and retain points visible from every $a\in S$. For each prime $p$ this excludes two residue classes in the plane. The density is
$$
 \rho=\prod_p(1-2/p^2)>0.
$$
Use the Fourier convention $\exp(-2\pi i\,u\cdot x)$. We measure diffraction intensity in units of the central peak $\rho^2$ and always remove the central peak itself.

[Kumar and Ospina, Theorem 1.1](https://arxiv.org/abs/2606.30132v1) establish pure point diffraction for simultaneous visibility. The formula for the local frequency in that version needs a multiplier. This is an erratum-sized point and leaves the existence of pure point diffraction intact. On 31 December 2026 arXiv still listed only version 1, and we know of no published correction. We derive the intensities independently. Write a frequency in reduced form $u=a/q$, with $a=(l,k)$, $q>0$ and $\gcd(l,k,q)=1$. The nonzero candidates have squarefree $q$. For $p\mid q$ write $b_p$ for an inverse of $q/p$ modulo $p$. The normalized intensity is
$$
 I(a/q)=\prod_{p\mid q} W_p\cos^2(\pi l b_p/p),
 \qquad W_p=\frac4{(p^2-2)^2}. \tag{1}
$$
For nonsquarefree $q$ it is zero. Thus even a nonzero candidate frequency can be dark.

To see the multiplier, truncate the exclusions to $p\le Y$. This is a periodic pattern whose normalized Fourier coefficients are computed by averaging characters over its allowed residue classes. In the local coordinate $x_p\bmod p$ the character for $a/q$ is
$$
 \exp(-2\pi i\, b_p a\cdot x_p/p).
$$
Indeed $\sum_{p\mid q} b_p(q/p)\equiv1\bmod q$ by reduction at each prime. Nonzero local frequencies sum to zero over the full local plane. Removing the two forbidden residues and dividing by $p^2-2$ gives $-(1+\exp(-2\pi i b_p l/p))/(p^2-2)$. Squaring the magnitude yields (1). The same argument for general finite $S$ replaces the two terms by the character sum over the distinct forbidden residues. In the notation of [the preprint, p. 14, equation (12)](https://arxiv.org/pdf/2606.30132v1#page=14) the dual entry is $-b_p a\bmod p$, where the displayed star map and the theorem use $-a\bmod p$. Reversing the overall Fourier sign does not change (1).

Here are details on passing to the limit. In centered boxes of side $2L+1$ the fraction affected by any fixed prime $p>Y$ is $O((1/p+1/L)^2)$. Outside the two source points the primes needed have $p\le L+1$. Summation gives upper density $O(1/Y)$ for the discrepancy from the truncation. This proves the density formula and convergence of each correlation at a fixed integer displacement, since its error involves at most two such discrepancies. On the frequency torus the corresponding positive measures converge weakly by trigonometric approximation. The finite diffraction measure divided by the square of its own density is the sum of (1) over the frequencies with denominators dividing the product of primes through $Y$, including zero. Those positive sums increase on the torus and have total mass the reciprocal of the truncated density by finite Parseval. Thus the weak limit consists of precisely the stated atoms. Integer translates extend it to the plane.

**A test where the distinction matters.** At $a=(1,0)$ and $q=15$, the inverse at 5 is 2. The local numerator at 3 has squared modulus one for either choice. At 5 the squared modulus is $2+2\cos(4\pi/5)=(3-\sqrt5)/2$ rather than $2+2\cos(2\pi/5)$. The common intensity denominator is $7^2\,23^2$. Directly summing over the 161 cells modulo 15 passing just the local tests at 3 and 5 gives the smaller value in the numerator. At prime denominators the two rules agree. The one-source intensity is also unaffected.

## Concentration on a line

Let $D(X)$ be the normalized intensity with $0<|u|<1/X$, using the Euclidean norm. Let $A(X)$ count only the positive vertical half-axis in the same disk. Put
$$
 \begin{aligned}
 L_p(w)&=1-W_p+W_p p^{4-w}
        =\frac{1-4/p^2+4p^{-w}}{(1-2/p^2)^2},\\
 F(w)&=\prod_p(1-p^{-w})^4 L_p(w),\\
 J(w)&=F(w)\,\zeta(4-w)/(4-w).
 \end{aligned}
$$
The product for $F$ converges absolutely for $\Re w>1/2$ since the first powers of $p^{-w}$ cancel up to summable terms. Let $\gamma$ denote Euler's constant. Our result as $X\to\infty$ is
$$
 \begin{aligned}
 X^3 A(X)&=\frac{J(1)}6\log^3 X+
 \frac{4\gamma J(1)+J'(1)}2\log^2 X+O(\log X),\\
 0\le D(X)-2A(X)&\ll X^{-3}(\log X)^{3/2}.
 \end{aligned}\tag{2}
$$
In particular $J(1)>0$ and $2A(X)/D(X)=1-O((\log X)^{-3/2})$. Infinitely many other directions occur. Their combined share tends to zero. The same two coefficients, doubled, describe the whole disk with error $O((\log X)^{3/2})$ after rescaling.

The qualitative statement has a short reason. On the vertical axis $l=0$, so every cosine in (1) equals one. Off the axis a typical factor averages about one half, and a denominator with many prime factors is damped many times. The work is in the coefficients on the axis and in an off-axis bound that is uniform over all directions.

[Keraitis, §8](https://doi.org/10.5281/zenodo.24634041) treats a related set, the points of $\mathbb Z^2$ outside $p^k\mathbb Z^2$ for every prime $p$. As $k$ and the scale grow together, equation (32) there gives a rescaled limit near the origin carried by the union of the rational rays, and every such ray has positive weight. Section 8.2 there shows that the pattern is also anisotropic at fixed $k$. That set has one viewpoint and its phases are all trivial. With two viewpoints the phases in (1) suppress every direction but one.

### Counting along the axis

Here the phases in (1) all agree. Select each prime independently with probability $W_p$ and let $n$ be the product of the selected primes. It is finite almost surely since $\sum W_p<\infty$. Write $b_n=n^4\Pr(n)$. The expected comb on the positive multiples of $1/n$ assigns to each reduced $k/q$ precisely the probability $q\mid n$, as required by (1). Thus
$$
 A(X)=\sum_{j\ge1}\sum_{n>Xj}\frac{b_n}{n^4},\qquad
 \sum_n b_n n^{-w}=\prod_p L_p(w)=\zeta(w)^4 F(w)
 \quad(\Re w>1).
$$

Let $d_r(n)$ count ordered products of $r$ positive integers giving $n$. The elementary divisor estimate needed here is
$$
 \sum_{n\le y} d_4(n)
 =y\left(\frac{\log^3 y}{6}
             +\frac{4\gamma-1}{2}\log^2 y+O(\log(2y))\right).
$$
Indeed $T(t)=\sum_{n\le t}d_2(n)=t(\log t+2\gamma-1)+O(\sqrt t)$ by splitting pairs at $\sqrt t$. Apply the same split to
$2\sum_{a\le\sqrt y}d_2(a)T(y/a)-T(\sqrt y)^2$.
Partial summation gives $\sum_{a\le t}d_2(a)/a=\tfrac12\log^2 t+2\gamma\log t+O(1)$, and the sum with an extra $\log a$ is $\tfrac13\log^3 t+\gamma\log^2 t+O(1)$. The cumulative error from $T(y/a)$ is $O(y^{3/4}\log(2y))$. These give the displayed coefficients.

Convolving with the coefficients of $F$ changes the leading two coefficients to $c=F(1)/6$ and $d=((4\gamma-1)F(1)+F'(1))/2$. Termwise expansion and extension of the coefficient sums are justified by absolute convergence at $3/4$, which also controls the logarithmic moments at 1. Partial summation of the strict tail gives
$$
 y^3\sum_{n>y} b_n/n^4
 =\tfrac c3\log^3 y+(d/3+4c/3)\log^2 y+O(\log(2y)).
$$
Summing this at $y=Xj$ with weights $j^{-3}$ gives the first part of (2).

**The multiplier changes the limit.** If the inverses in (1) are dropped, take just the numerator $(2,1)$. It is reduced for every denominator. The ratio of its weight to $\prod_{p\mid q}W_p$ would be at least $\prod_p\cos^2(2\pi/p)>0$, since no factor vanishes and $\sum p^{-2}<\infty$. But $\prod_{p\mid q}W_p\ge b_q/q^4$ for squarefree $q$. The tail just evaluated at $y=\sqrt5 X$ would put order at least $X^{-3}\log^3 X$ off the axis. The vertical intensity would stay unchanged. Thus the uncorrected formula would preclude concentration.

### The off-axis estimate

Fix $a=(l,k)$ with $l\ne0$. We give a bound uniform in this numerator. For squarefree $q$, $q^4\prod_{p\mid q} W_p\ll 4^{\omega(q)}=d_4(q)$, where $\omega$ counts distinct prime divisors. For $Y\ge 2$ we claim
$$
 \sum_{\substack{Y<q\le 2Y\\q\ \mathrm{squarefree}\\\gcd(l,k,q)=1}}
 q^4 I(a/q)
 \ll_\epsilon |l|^\epsilon Y (\log(2Y))^{3/2}. \tag{3}
$$
The point is to save enough powers of the logarithm despite the dependence of $b_p$ on the other factors of $q$.

Split the four ordered factors dyadically into intervals $[2^i,2^{i+1})$ etc., ordering the exponents $i\le j\le k'\le t$ at cost at most 24. Fix the first factor $a_0$. The remaining three vary independently in their box, whose shortest side is $H=2^j$. We may ignore the product range once the box is chosen. For primes $p\ge11$ with $p\nmid l a_0$ assign a factor $f_p$ to each triple. It is 1 if $p\nmid q$, zero if $p^2\mid q$, and otherwise the cosine square in (1). This is a function of the triple modulo $p^2$. A product over any finite subset of these primes bounds our squarefree phase weight from above, extending the latter by zero on disallowed denominators.

On uniform residue triples let $\theta_p$ be the mean of $1-f_p$. If exactly one of the three factors has $p$-adic valuation one and the others zero, $q/p$ is uniform on nonzero residues. Inversion permutes them. Thus
$$
 \alpha_p=\frac{p-2}{2(p-1)},\qquad
 1-\theta_p=(1-1/p)^3(1+3\alpha_p/p),\qquad
 \theta_p=\frac3{2p}+O(p^{-2}).
$$
Here $\alpha_p$ averages the cosine square. For squarefree $r$ on these primes the mean of $\prod_{p\mid r}(1-f_p)$ on the box is $\theta(r)=\prod_{p\mid r}\theta_p$ up to $O(r^2/H)$ when $r^2\le H$. This follows by comparing the three residue distributions to uniform modulo $r^2$.

We include the upper-bound sieve step. Take $Z=H^{1/10}$ and use the eligible primes through $Z$. All divisor sums below are squarefree and supported on those primes. At a fixed triple, independently mark prime $p$ with probability $1-f_p$. Let $B$ be the product of the marked primes. The probability that none are marked equals $\prod f_p$ and is bounded above by
$$
 \mathbb E\left(\sum_{\substack{d\le Z\\d\mid B}}\lambda_d\right)^2
 \qquad(\lambda_1=1),
$$
where the expectation applies to the square. Averaging on the box gives the main form $\sum_{d,e}\lambda_d\lambda_e\theta([d,e])$, with brackets denoting least common multiple. Define $\nu_p=\theta_p/(1-\theta_p)$ multiplicatively and $V=\sum_{r\le Z}\nu(r)$. The form equals
$$
 \sum_{r\le Z}\frac1{\nu(r)}
 \left(\sum_{\substack{d\le Z\\r\mid d}}\lambda_d\theta(d)\right)^2
$$
by expanding the squares. Set the inner sum equal to $\mu(r)\nu(r)/V$, with $\mu$ the Möbius function. Inversion gives $\lambda_1=1$, $|\lambda_d|\le\nu(d)/\theta(d)\le d$ and value $1/V$. The box errors total $O(Z^8/H)$, since $[d,e]\le Z^2$.

For completeness $V\gg (\log(2Z))^{3/2}/M(l a_0)$, where $M(b)=\prod_{p\mid b,\,p\ge11}(1+\nu_p)$ uses the displayed formula even at excluded primes. Use just eligible primes up to $Z^\delta$ for a small fixed $\delta>0$. Their product of $1+\nu_p$ has this lower bound by Mertens' theorem. Under the corresponding normalized divisor weights the mean of $\log r$ is $\sum\theta_p\log p\le (3\delta/2)\log Z+O(1)$. Thus at least half the mass has $r\le Z$ for small enough $\delta$ and large $Z$. Bounded $Z$ is harmless.

Consequently the average phase weight in the triple box is $O(M(l)M(a_0)/(1+j)^{3/2})$. The average of $M(a_0)$ over its dyadic interval is bounded absolutely by expanding in divisors and using $\prod_p(1+O(p^{-2}))<\infty$. Also $M(l)\ll_\epsilon |l|^\epsilon$. With $L=\lfloor\log_2(2Y)\rfloor$, the sum $i+j+k'+t$ lies within a bounded distance of $L$. For each $j$ there are at most $j+1$ choices of $i$ and $O(1+L)$ choices of the last two exponents. Each box has at most $2Y$ tuples. Summation proves (3).

Finally $q>X|a|$ inside the disk. Sum (3) over dyadic denominator ranges beyond that point, including the factor $q^{-4}$. Summing the result over numerators converges since
$\sum_{a\ne0}|a|^{-3+\epsilon}\log^{3/2}(2+|a|)<\infty$
in dimension two for $0<\epsilon<1$. This proves (2).

## A smooth detector and the Riemann hypothesis

This section rewrites the Riemann hypothesis as an error estimate for one smoothed sum. It gives no information on whether the hypothesis holds, and the results above do not use it.

Consider the positive vertical ray with Gaussian weight instead of a disk cutoff,
$$
 G(X)=\sum_{j,n\ge1}\frac{b_n}{n^4}e^{-(Xj/n)^2}.
$$
Define
$$
 B(w)=\frac12\Gamma((4-w)/2)\zeta(4-w)\prod_p L_p(w)
 \quad(1<\Re w<3),
$$
and use the continuation below. Define polynomials $P_{a}$ by
$$
 P_a(t)=\operatorname*{Res}_{w=a} B(w)e^{(w-a)t},
 \qquad a=1,\ 1/3 .
$$
These polynomials have degrees 3 and 19 respectively. Then the ordinary Riemann hypothesis is **equivalent** to the following estimate for every $\epsilon>0$:
$$
 G(X)=X^{-3}P_1(\log X)+X^{-11/3}P_{1/3}(\log X)
             +O_\epsilon(X^{-15/4+\epsilon}). \tag{4}
$$
An error $o(X^{-15/4}\log^9 X)$ is impossible. This uses the classical meaning of the ordinary Riemann hypothesis (RH), included in the [proposed release](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637). The proof of the equivalence is independent of its truth.

### The extra pole

For $1<\Re w<3$ we have $\int_0^\infty G(X)X^{3-w}\,dX=B(w)$ by absolute convergence. With $x=p^{-w}$, factor
$$
 \begin{aligned}
 \prod_p L_p(w)&=
 \frac{\zeta(w)^4\zeta(3w)^{20}}{\zeta(2w)^{10}\zeta(4w)^{60}}\,H(w),\\
 H(w)&=\prod_p L_p(w)
       \frac{(1-x)^4(1-x^3)^{20}}{(1-x^2)^{10}(1-x^4)^{60}} .
 \end{aligned}
$$
The first four powers cancel after replacing $L_p$ by $1+4x$. The change is $O(p^{-2})$ on right half-planes bounded away from zero. Thus the factors of $H$ are $1+O(|x|^5+p^{-2})$ for large $p$, normally convergent for $\Re w>1/5$. On the positive real axis the local factors are positive. The two poles at $1,1/3$ have the claimed orders since the real zeta function has no zero on $(0,1)$, as follows from its alternating series. This proves the degree assertions. For example omitting the second polynomial would lose the proposed error even under RH.

Assume RH. Move the inverse Mellin integral with integrand $B(w)X^{w-4}$ from $\Re w=2$ to $1/4+\eta$ with $0<\eta<1/12$. The only poles crossed are those displayed. On this strip $H$ is bounded and the zeta factors and reciprocals in the quotient have at most polynomial growth at large height. For $1/\zeta(2w)$ this follows, for example, by bounding the analytic logarithm around $2+it$ in a zero-free disk of radius $3/2-\eta$. Its real part is $O_\eta(\log |t|)$ from polynomial growth. Borel–Carathéodory on radius $3/2-2\eta$ gives the same order for the modulus of the logarithm, normalized by the Dirichlet series at the center. Farther right absolute convergence suffices. The gamma factor decays exponentially, justifying the shift and the bound in (4).

### Why zeros cannot all cancel

Conversely subtract the two terms on the right of (4) on $X\ge1$. At the other end $G(X)=O(1/X)$, since $\sum b_n n^{-3}<\infty$ and the Gaussian sum is $O(n/X)$. The error estimate continues $B$ to $1/4<\Re w<3$ with no poles except the two real ones specified. In this strip a zero of $H$ is at most simple. Indeed the prime 2 contributes no zero. For $p\ge3$ a possible zero has
$$
 \Re w=\frac{\log(4/(1-4/p^2))}{\log p},
$$
strictly decreasing with $p$. Each such zero is simple by the local formula.

We use the classical nonvanishing of $\zeta(1+it)$ for real $t\ne0$. If RH fails choose a zeta zero $\rho$ with $1/2<\Re\rho<1$ of least positive height. At $w=\rho/2$ the denominator imposes order at least ten. The gamma factor, $\zeta(4-w)$ and $\zeta(4w)$ are regular and nonzero. A zero of $\zeta(w)$ would give a right-of-line zero $1-\overline w$ at half the height by reflection. Thus cancellation would require $\rho'=3\rho/2$ to be a zeta zero. Necessarily $3/4<\Re\rho'<1$. Apply the same test at $w'=\rho'/2$. Now $3w'$ has real part greater than one, while a zero at $w'$ would reflect to a right-of-line zero at three quarters of the original height. Neither cancellation is possible. This contradiction proves the converse.

A stronger little-oh estimate as stated after (4) would imply RH first. For any nontrivial critical-line zero $\rho$, $w=\rho/2$ has real part $1/4$. The local equation for a zero there would require $p^{1/4}=4/(1-4/p^2)$, impossible for a prime $p\ge3$. Under RH the factors $\zeta(w)$ and $\zeta(3w)$ are nonzero, and $\zeta(4w)$ is nonzero and finite at this nonreal point. Thus $B$ has a pole of order at least ten. Multiply the subtracted integral at $w+\delta$ by $\delta^{10}$ and send $\delta\downarrow0$. The assumed error makes the limit zero, since $\int_1^\infty X^{-1-\delta}\log^9 X\,dX=9!\,\delta^{-10}$. This contradicts that pole.

## Checks at finite scale

To isolate the effect at small denominators, restrict the disk to $X<q<\sqrt2 X$. Only the four axial unit numerators then occur. The vertical fraction in this **restricted** window is as follows. The last column uses the local frequency printed in the cited first version.

| $X$ | Squarefree denominators | Corrected fraction | Without multiplier |
|---:|---:|---:|---:|
| 100 | 26 | 0.972735 | 0.956209 |
| 1,000 | 256 | 0.981531 | 0.942979 |
| 10,000 | 2,512 | 0.986873 | 0.951997 |
| 100,000 | 25,182 | 0.990309 | 0.953790 |

These floating-point examples omit larger denominators. The limit in (2) includes them. The replay checks 1,189 frequencies by direct finite transforms through denominator 70, tests the random comb on all subsets of six primes, counts triple-box residue classes and checks the Euler expansion through degree four. Lean counts the 161 local cells and their cyclic pair differences. It verifies the reduction of the numerator polynomial modulo the fifteenth cyclotomic polynomial and proves that the squared difference from the printed numerator equals five. The infinite estimates and Fourier interpretation use the written argument.

## Comparisons and scope

The one-source theory includes [Baake, Moody and Pleasants](https://arxiv.org/abs/math/9906132) and [Pleasants and Huck, Theorem 8](https://arxiv.org/abs/1112.1629). [Baake and Coons](https://arxiv.org/abs/1904.00279) and [Rome and Sofos, Theorems 1.1–1.2](https://arxiv.org/abs/1907.04845) study low-frequency diffraction of power-free integers in one dimension. We use their distinction between diffraction itself and the rate of decay near zero. Keraitis (28 November 2026) studies the plane near the origin for power-free points and finds rational rays, as described after (2). The correction to Kumar and Ospina's formula can be checked in minutes by summing over residues. We record it because the angular statement would fail without it. Our geometry, local phases and second pole arise from simultaneous visibility in the plane. We rely on classical divisor summation, Euler products and upper-bound sieve weights. We do not claim a new general diffraction theorem for point sets.

The disk result takes the infinite-pattern limit before shrinking the detector. It does not assert a resolvable line in a finite sample with a particular angular blur. A mask blocking the vertical line would reject the leading signal. Equation (4) requires a Gaussian weight on that ray. The off-axis estimate in (2) cannot resolve its much smaller secondary pole.
