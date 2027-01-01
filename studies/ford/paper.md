## Abstract

We compute how two Ford-circle observables change between nearby horizontal scans. At height $x^{-2}$ let $D$ be the centered coverage and let $G$ be Verjovsky's signed four-scale observable. For $1\le h\le\sqrt X/\log^4 X$ we give a uniformly accurate, absolutely convergent frequency series for the covariance of $x^{3/2}(D(x+h)-D(x),G(x+h)-G(x))$ on $[X,2X]$. As $h$ grows, the matrix is asymptotic to an explicit constant matrix times $\log h$. The limiting correlation is $1/6$. That number is a property of Verjovsky's four-height filter and not of Ford circles as such. Another filter with the same basic properties gives another number. We do not prove Verjovsky's Conjecture 6.1, which concerns the undifferenced mean square. Taking differences is what makes the problem tractable, because it damps the large denominators that the conjecture has to resolve. The result gives an unconditional lower bound with the entire coefficient predicted by resolving denominators through the square-root scale. At the larger separation $X/\log X$ a subpower mean-square estimate for either observable is equivalent to the Riemann hypothesis. The conjectured asymptotic for the undifferenced signal, which stays open, would also force all nontrivial zeros to be simple.

## Two scans of the same packing

Draw a disk tangent to the real axis at every reduced fraction $a/q$, with radius $1/(2q^2)$. Let $L(y)$ be the fraction of a unit horizontal interval covered at height $y$, counting disks periodically. We use the variables
$$
 \begin{aligned}
 D(x)&=L(x^{-2})-3/\pi,\\
 G(x)&=\sum_{j=0}^3 u_j D(x/2^j),
 & (u_0,u_1,u_2,u_3)&=(1/2,-7/8,7/16,-1/16).
 \end{aligned}
$$
The second measurement combines four heights so as to remove the constant and cancel the far end of the corresponding cusp. We vary the inverse square root of height by $h$. A fixed integer step in this coordinate crosses the same number of new denominator thresholds at arbitrarily fine scales.

**Background.** Athreya, Cobeli and Zaharescu [1, §2] give the chord formula and elementary error estimate. Kontorovich [2] relates the rate to the Riemann hypothesis (RH). Verjovsky [3, Theorems 1.1, 1.2 and 5.1] proves logarithmic mean-square lower bounds for $D,G$, and a small-step second-difference law, taking the step to zero after the height limit. His Conjecture 6.1 proposes a full mean-square asymptotic. He suggests using frequencies with denominator up to roughly $\sqrt X$. We track the first difference as the spacing **grows**, proving a joint asymptotic and controlling the contribution from larger denominators after differencing. The full undifferenced asymptotic stays open here. Das, Lang, Wan and Xu [4] use other smoothings of the summatory totient in a logarithmic distribution problem.

Two other recent papers tie data from Ford circles to RH, by pointwise decay of a single quantity. An [rStation paper of 15 November 2026](https://rstation.ai/problems/riemann_hypothesis/papers/161/v1) [8, Theorem 5] shows that a decay rate for a smoothed totient sum over Ford circles is equivalent to RH. Romero (26 October 2026) [9, Theorem 4.3 and Proposition 4.4] writes the total arc length of the Ford circles above a line as an explicit trend plus a sum over zeros, and shows that fast decay of the remainder implies RH. Theorem 2 below is a mean-square criterion on differences and complements these. Neither paper treats the covariance in Theorem 1.

### Results

Write $U=(D,G)^t$ and $\Delta_h U(x)=U(x+h)-U(x)$. Define
$$
 \begin{aligned}
 K&=\frac{\zeta(3)}{2\pi^2\zeta(2)^2}
   \prod_{p>2}\left(1-\frac1p\right)
     \left(1+\frac{1-p^{-3}}{p(1-p^{-2})^2}\right),\\
 B&=K\begin{pmatrix}16/9&14/9\\14/9&49\end{pmatrix}.
 \end{aligned}
$$
The product is over odd primes and converges absolutely to a positive number.

**Theorem 1.** As $X\to\infty$, uniformly for $1\le h\le\sqrt X/\log^4 X$,
$$
 \frac1X\int_X^{2X}x^3\,\Delta_h U(x)\Delta_h U(x)^t\,dx
      = S(h)+o(1),\qquad S(h)=B\log h+o(\log h)\quad(h\to\infty).
 \tag{1}
$$
Equation (5) below defines $S(h)$, including at fixed steps. Centering the two scaled changes by their empirical means leaves (1) unchanged. The limiting correlation as $h$ also tends to infinity is $1/6$. The second channel has $21/4$ times the standard deviation of the first. Both assertions concern the normalization above.

**Corollary.** For every fixed real vector $b$,
$$
 \liminf_{X\to\infty}\frac{X^2}{\log X}
      \int_X^{2X}|b^t U(x)|^2\,dx\ \ge\ \frac3{32} b^t B b .
 \tag{2}
$$
This lower bound covers every mixture, including mixtures chosen to cancel a range of frequencies. Its matrix is positive definite.

**Theorem 2.** For either scalar $F=D$ or $F=G$, take $H=X/\log X$. Then
$$
 X^2\int_X^{2X}|\Delta_H F(x)|^2\,dx\ll_\epsilon X^\epsilon
 \quad\text{for every }\epsilon>0
 \tag{3}
$$
is equivalent to RH. For this test it suffices to check $X$ running through powers of two. Even an upper bound $X^2\int_X^{2X}|F(x)|^2\,dx=O(\log X)$ for one channel implies RH and simplicity of the nontrivial zeros. In particular (3) would follow from the ordinary zeta case of the proposed Riemann statements in the gln release. Theorems about the shorter steps use no zero hypothesis.

## Frequencies from the disks

Write $V(x)=x^{3/2}U(x)$ and $e(t)=\exp(2\pi it)$. We can use $\Delta_h V$ in (1). Indeed $U(x)=O(\log x/x)$ by the elementary totient estimate [1], so the pointwise cost is $O(h\log X/\sqrt X)$. The mean of $\Delta_h V$ costs the same by integrating over the two end pieces. We justify the mean-square substitution below.

For $z=x/2^j$, and also for $(x+h)/2^j$, fix $M=\lceil 3X\rceil$. The chord sum gives
$$
 L(z^{-2})=\frac2z\sum_{n\ge1}\frac{\varphi(n)}n\sqrt{(1-(n/z)^2)_+}.
$$
Use $\varphi(n)/n=\sum_{d\mid n}\mu(d)/d$ and apply Poisson summation to the semicircle. In the $e(-t\xi)$ convention its Fourier transform is $J_1(2\pi\xi)/(2\xi)$ with value $\pi/2$ at zero. This follows by integrating over a disk, or by the Bessel integral. The transform decays as $|\xi|^{-3/2}$, so the periodization has an absolutely convergent Fourier series. Removing the lattice point zero gives
$$
 \begin{aligned}
 z^{3/2}D(z)={}&-\frac\pi2 z^{3/2}\sum_{d>M}\frac{\mu(d)}{d^2}
     -z^{1/2}\sum_{d\le M}\frac{\mu(d)}d\\
 &+z^{1/2}\sum_{d\le M}\frac{\mu(d)}d
        \sum_{a\ge1}\frac{J_1(2\pi az/d)}a .
 \end{aligned}
$$
The two elementary terms have first derivatives in $z$ of size $O(X^{-1/2}\log X)$. Using the leading asymptotic of $J_1$ in the last term leaves
$$
 \frac1\pi\sum_{d\le M}\frac{\mu(d)}{\sqrt d}
        \sum_{a\ge1}\frac{\cos(2\pi az/d-3\pi/4)}{a^{3/2}}.
 \tag{4}
$$
The derivative of the discarded remainder is $O(X^{-1/2})$. In fact the Bessel remainder and its derivative in the argument are $O(t^{-3/2})$ [5] on $t\ge c>0$, and $az/d$ is bounded below. The differentiated remainder per pair is $O(1/(X\sqrt d\,a^{3/2}))$ and can be summed. The leading cosine series need not be differentiated. For the second channel combine the four expansions with coefficients $2^{3j/2}u_j$.

### A separated-frequency estimate

For any interval $I$ and distinct real frequencies at distance at least $\delta>0$,
$$
 \int_I\bigg|\sum_\nu c_\nu e(\nu x)\bigg|^2dx
   =\left(|I|+O(\delta^{-1})\right)\sum_\nu |c_\nu|^2 .
$$
To see this, enlarge or shrink $I$ by $1/\delta$ at each end and convolve its indicator with a nonnegative smooth unit-mass bump supported on $[-1/\delta,1/\delta]$ obtained by scaling one fixed bump. These majorize and minorize the original indicator, using zero if the inner interval is empty. At nonzero frequency $\xi$ their transforms are $O(\delta/|\xi|^2)$ by one integration by parts on the bump and the elementary interval bound. The absolute off-diagonal row sums are $O(1/\delta)$ by separation. The inequality $2|c_i c_j|\le |c_i|^2+|c_j|^2$ proves the estimate. We apply this first to finite sums, then take limits.

Set $Y=\sqrt X/\log X$. In a block $Q<d\le2Q$, $Q\ge Y$, fix $a,j$. The positive frequencies $a/(2^j d)$ are separated by $\gg a/Q^2$. The normalized $L^2$ norm, with measure $dx/X$ on any subinterval of $[X,2X]$, of their contribution after differencing is
$$
 \ll a^{-3/2}(1+Q/\sqrt{aX})\min(1,ah/Q).
$$
This uses $\sum_{Q<d\le2Q}d^{-1}=O(1)$. Split the sum over $a$ at $Q/h$. Its norm bound by the triangle inequality is
$$
 \ll \sqrt{h/Q}+\frac h{\sqrt X}\big(1+\log(Q/h)\big).
$$
Summing dyadic blocks through $M$ gives $O(\sqrt{h/Y}+(h/\sqrt X)\log^2 X)=O((\log X)^{-3/2})$. This is where differencing controls the unresolved frequencies.

### Reducing the rational frequencies

For $q=2^v m$ with $m$ odd, put
$$
 W(q)=\frac{\mu(m)}{\zeta(2)}\prod_{p\mid m}(1-p^{-2})^{-1}\,w_v,
 \qquad
 \begin{array}{c|rrrrr}
 v&0&1&2&3&4\\ \hline
 w_{v,D}&1&-4/3&0&0&0\\
 w_{v,G}&0&-8/3&32/3&-40/3&16/3
 \end{array}
$$
and put $w_v=0$ beyond the table. The series is
$$
 S(h)=\frac1{\pi^2}\sum_{q=1}^\infty\frac{W(q)W(q)^t}{q}
   \sum_{\substack{a\ge1\\(a,q)=1}}\frac{1-\cos(2\pi ah/q)}{a^3}.
 \tag{5}
$$
For $q>h$ use $1-\cos(2\pi t)\ll |t|$ to bound the inner sum by $O(h/q)$. The weights are bounded, so the series converges and is $O(1+\log(2h))$ for $h\ge1$.

To derive the table, the cosine amplitude at reduced frequency $a/q$ in (4) for the first channel, if all multiples are included, is
$$
 \frac{M(q)}{\pi\sqrt q\,a^{3/2}},\qquad
 M(q)=\sum_{\ell\ge1}\frac{\mu(q\ell)}{\ell^2}
      =\frac{\mu(q)}{\zeta(2)}\prod_{p\mid q}(1-p^{-2})^{-1}.
$$
For dilation $j$ write $g=(q,2^j)$. The original reduced pair before dilation is $(2^j a/g,q/g)$, so the second row uses $\sum_j u_j g^2 M(q/g)$ in place of $M(q)$. This gives $W(q)$. The factor $g^2$ and the contribution at $v=4$ are both important.

In the sum with $d\le Y$, reduced denominators satisfy $q\le8Y$. Replacing the finite weights by the full weights in this range costs $O(q/Y)$ per weight, from the tail of $\sum\ell^{-2}$. After differencing, the sum of squares of the resulting coefficient errors is
$$
 \ll \sum_{q\le8Y}\frac1q\left(\frac qY\right)^2\frac hq=O(h/Y).
$$
All signed frequencies in this reduced range are separated by at least $(8Y)^{-2}$. Thus the normalized norm of the error is $O(\sqrt{h/Y})$. For the full weights in this range, the separated-frequency estimate gives the sum of the diagonal terms with error $O((Y^2/X)\log(2h))$. The mean square of a unit cosine difference on the diagonal is $1-\cos(2\pi ah/q)$. The omitted diagonal tail $q>8Y$ costs $O(h/Y)$.

The retained norms are $O(\sqrt{\log(2h)})$, so all preceding norm errors, including the substitution of $\Delta_h V$ for $x^{3/2}\Delta_h U$, give $o(1)$ errors in squared norms. Polarize to obtain the cross term. In fact for every subinterval $I\subset[X,2X]$ the left side of (1) restricted to $I$ is $(|I|/X)S(h)+o(1)$ uniformly. This also permits a fixed smooth weight in $x/X$ by partial summation.

## The logarithmic coefficient

In (5) the part $q>h$ is $O(1)$. For the nonoscillating term with $q\le h$ the inner sum over $a$ is $\zeta(3)\prod_{p\mid q}(1-p^{-3})$. For any bounded multiplicative weight of the form used here on the odd part, write
$$
 b(m)=\mathbf1_{2\nmid m}\mu(m)^2
        \prod_{p\mid m} b_p,\qquad b_p=1+O(p^{-2})
$$
with finitely many exceptions. It has the convolution $b=\mathbf1*c$ with $\mathbf1$ the constant one and $\sum|c(d)|/d<\infty$. Indeed at odd primes $c(p)=b_p-1$, $c(p^2)=-b_p$ and higher terms vanish. At two $c(2)=-1$ and higher terms vanish. Hence
$$
 \sum_{m\le T}\frac{b(m)}m\sim
 \frac{\log T}2\prod_{p>2}(1-p^{-1})(1+b_p/p)
$$
for the positive factors in use, by dominated convergence on the harmonic sum. Here $b_p=(1-p^{-3})(1-p^{-2})^{-2}$. The remaining two-adic matrix factor is
$$
 w_0w_0^t+\frac78\sum_{v=1}^4 2^{-v}w_vw_v^t
 =\begin{pmatrix}16/9&14/9\\14/9&49\end{pmatrix}.
$$

For clarity we justify dropping the cosine even for real $h$ varying without averaging. Fix the numerator $a$ first, since the tail $a>A$ costs $O(A^{-2}\log(2h))$. For each allowed $v$, absorb coprimality with $a$ into the odd weight, now using $b_p=\mathbf1_{p\nmid a}(1-p^{-2})^{-2}$. A forbidden pair $2\mid a,\ v>0$ is absent. Expand $b=\mathbf1*c$. Divisors $d>D_0$ cost $O(\log(2h)\sum_{d>D_0}|c(d)|/d)$, so it suffices for fixed $d$ to show
$$
 \sum_{n\le h/(2^v d)}\frac{e(ah/(2^v dn))}{n}=o(\log h).
$$
Discard $n<h^\eta$ and $n>h^{1-\eta}$ at cost $2\eta\log h+O(1)$, for arbitrary small fixed $\eta>0$. On a remaining block $N<n\le2N$ set $\tau=\log h/\log N$ and $k=\lceil\tau\rceil\ge2$, bounded in terms of $\eta$. The absolute $k$th derivative is comparable to $\lambda=hN^{-k-1}$ with fixed constants. Use the classical derivative estimate [6, (1)] after conjugation if needed. With $r=1/(2^k-2)$ the sum divided by $N$ is
$$
 \ll \lambda^r+N^{-2^{2-k}}\lambda^{-r}.
$$
The same bound with this normalization holds on subintervals, by using their length in the original bound. We have $N^{-2}\le\lambda\le N^{-1}$. For $k\ge3$, $2r<2^{2-k}$, and for $k=2$ we have $\tau\ge 1/(1-\eta)$ when $N\le h^{1-\eta}$, giving a power saving there too. Take the first block to start at $h^\eta$ and shorten the last one. Partial summation supplies the factor $1/n$. Let $\eta$ tend to zero, then remove the divisor and numerator cutoffs. This proves the second part of (1).

**How much of this depends on the filter.** Write $z=2^{-s}$. In Mellin variables the second observable carries the factor $(1-z)(2-z)(4-z)/16$. Among filters whose heights differ by powers of four, zero mean forces the factor $1-z$ and compact support forces $4-z$. The factor $2-z$ is Verjovsky's choice, which makes the sum of the rescaled chord coefficients vanish [3, §1]. With $1-cz$ in its place the same calculation gives a correlation that depends on $c$. For $c=1/2$ it is $1/6$. For $c=0$, a filter with three heights, it is $\sqrt{7/52}\approx0.367$. So $1/6$ describes this pair of observables. This remark was added in revision.

### The lower bound without differencing

Put $T=\sqrt X/\log^4 X$, $f=b^t U$ and $I=[X,2X-T]$. For independent $s,t$ uniform on $[0,T]$, twice the local mean of $|f(x+t)|^2$ dominates the mean of $|f(x+t)-f(x+s)|^2$ by the variance identity. Integrating on $I$ bounds the left side by twice the raw integral on $[X,2X]$. On the right take $h=|t-s|$, translate by $\min(t,s)$ and use the subinterval estimate weighted by $(x/X)^{-3}$. After multiplying by $X^2$, the result for $h\ge1$ is
$$
 (3/8+O(T/X))\,b^t S(h)b+o(1)
$$
since $\int_1^2 r^{-3}dr=3/8$. Discard smaller separations by positivity. The average of $\log h$ on $h\ge1$ with density $2(T-h)/T^2$ is $\log T+O(1)$. The averaged remainder in (1) is $o(\log T)$ by splitting at a fixed large lag. As $\log T\sim(\log X)/2$, this proves (2). A possible contribution from the square of the local mean is precisely why this argument stops at a lower bound.

## Long steps and zeta zeros

For $\Re s>0$ integrate the chord sum to obtain
$$
 A(s)=\int_1^\infty L(x^{-2})x^{-s}\frac{dx}x
   =\mathrm B((s+1)/2,3/2)\,\frac{\zeta(s+1)}{\zeta(s+2)} .
$$
Here $\mathrm B$ is the beta function. The substitution $t=(n/x)^2$ gives the beta integral and $\sum\varphi(n)n^{-s-2}$ gives the quotient. For $F=D$ or $G$ set $P_D(s)=1$ and
$$
 P_G(s)=\sum_j u_j 2^{-js}=(1-2^{-s})(2-2^{-s})(4-2^{-s})/16.
$$
The transform of $F$ from one to infinity is $P_F(s)A(s)-3P_F(0)/(\pi s)$, since coverage vanishes for $x\le1$. The pole at zero cancels against the main term. The apparent pole at $-1$ cancels with the reciprocal of $\zeta(s+2)$. At $s=\rho-2$ for every nontrivial zeta zero $\rho$, the beta factor and $\zeta(\rho-1)$ are finite and nonzero by the gamma and zeta functional equations. The three roots in the filter have real parts of $s$ equal to $0,-1,-2$, so neither filter cancels any of these poles.

Under RH take $0<\delta<1/4$ and shift the Mellin inversion of $P_F A$ to $\Re s=-3/2+\delta$. The residue removes exactly $3P_F(0)/\pi$. On that line Stirling's formula gives $O((1+|t|)^{-3/2})$ for the beta factor. The zeta functional equation gives $O((1+|t|)^{1-\delta})$ for the numerator, and the standard Littlewood estimate under RH gives $O_\delta((1+|t|)^{\delta/2})$ for the reciprocal denominator [7, §14]. Thus the shifted integrand without $x^s$ lies in $L^2(dt)$. To justify inversion one can pair first with smooth functions compactly supported in $1<x<\infty$. Their Mellin transforms decay faster than any power uniformly across the strip. The same reciprocal estimate away from the critical line and polynomial growth of zeta suffice for shifting. Fourier Plancherel in $\log x$ now gives
$$
 \int_1^\infty |F(x)|^2 x^{3-2\delta}\frac{dx}{x}<\infty.
$$
This yields (3) by translation and taking $\delta$ small.

Conversely assume (3) just for dyadic $X$. For $Y=2^j X$ and $Y\le y<2Y$ put $T(y)=y+Y/\log Y$. The map is increasing with upward jumps for $X$ large, and has derivative one between jumps. Its iterates on $[X,2X)$ are injective piecewise translations. Each orbit visits a given dyadic block at most $1+\lceil\log Y\rceil$ times, in consecutive steps. Since $F(y)\to0$, telescope along the orbit to bound $|F(x)|$ by the sum of the absolute differences. Within block $Y$ apply Cauchy–Schwarz to the visits. For each iterate changing variables gives the integral on its image, and any image point in that block belongs to at most $O(\log Y)$ such images. Indeed its unique backwards orbit can visit the starting block only $O(\log X)$ times. Thus the $L^2(dx)$ norm on the starting interval of the contribution from that block is at most
$$
 O(\log Y)\,\|\Delta_{Y/\log Y}F\|_{L^2[Y,2Y]}
       \ll_\epsilon (\log Y)Y^{-1+\epsilon}.
$$
Sum over $j\ge0$ to get $\|F\|_{L^2[X,2X]}\ll_\epsilon X^{-1+\epsilon}$ after adjusting $\epsilon$. Cauchy–Schwarz by blocks now continues the Mellin integral absolutely to $\Re s>-3/2$. The uncancelled poles force RH by functional symmetry.

Finally the stronger undifferenced upper bound in the theorem gives
$$
 \left|\int_1^\infty F(x)x^{3/2-\delta-it}\frac{dx}x\right|
 \ll\sum_{j\ge0}(1+j)^{1/2}2^{-j\delta}\ll\delta^{-3/2}.
$$
Take $t=\Im\rho$ and let $\delta\downarrow0$. A pole of order at least two would contradict this estimate. This proves Theorem 2. The long-step test uses a different observable from the pointwise criterion in [2]. The gln connection is to ordinary RH alone. It gives no simplicity assumption.

## Numerical checks and limits

We compared (5) to a direct scan. The table gives the mixed entry in (1). The frequency column cuts off at $q=32768,a=128$.

| Step | Direct, $X=1024$ | Convolution, $X=32768$ | Frequency sum |
|---:|---:|---:|---:|
| 1 | 0.160394 | 0.160656 | 0.160649 |
| 4 | 0.091374 | 0.096760 | 0.096840 |
| 12 | 0.060062 | 0.085206 | 0.085940 |

The larger step is a useful stress test. It has a substantial finite-window discrepancy on the shorter scan. These are fixed-step checks. A single fixed-step correlation, for example about $0.3325$ at step one, need not equal the growing-step limit.

A separate check multiplies the three linear filter factors, derives the weights from unreduced divisibility conditions at two and recovers the primitive numerator mass by odd-part decomposition. The relative masses of the numerator shells are $1,2^{-3},2^{-6},\ldots$, so retaining only odd numerators gives fraction $7/8$. A direct sum through 32,768 checks that fraction. This tests the matrix normalization separately from the fixed-step comparisons.

For integer steps all new chords begin at integer coordinates. Within each unit cell we substitute $x=n+u^2$ and use Gauss quadrature in $u$. The direct calculation uses the original totient sum. The faster one expands the remaining square root for each chord of age $t=x-m$ as
$$
 x^{3/2}\frac2{x^2}\sqrt{x^2-m^2}=2\sqrt{2t}\sqrt{1-t/(2x)}.
$$
The first 40 binomial terms give discrete convolutions at fixed $u$. The ratio is at most $1/2$, and the tail of the radical is bounded by $2^{-39}$ before summing weights. On the small window the two methods at six nodes agreed in every matrix entry within $4\cdot10^{-12}$. The code varies quadrature order and both frequency cutoffs. These are floating-point checks of the formulas. The analytic argument supplies the limits. Lean checks the local filter, its vanishing tail, matrix factors, normalized ratio, denominator separation and filter factorization.

## References

1. J. Athreya, C. Cobeli and A. Zaharescu, [Radial density in Apollonian packings](https://arxiv.org/abs/1409.6352), §2.
2. A. Kontorovich, [Letter to Jayadev Athreya about Ford circles](https://sites.math.rutgers.edu/~alexk/files/LetterToAthreya.pdf), revised November 2014.
3. A. Verjovsky, [A mean-square lower bound for the Ford-circle density](https://arxiv.org/abs/2612.09915v1), §§1–3, 5–6.
4. S. Das, H. Lang, H. Wan and N. Xu, [The distribution of error terms of smoothed summatory totient functions](https://arxiv.org/abs/2207.07722).
5. NIST DLMF, [Bessel asymptotics for large argument](https://dlmf.nist.gov/10.17), (10.17.3) and (10.17.9).
6. D. R. Heath-Brown, [A new $k$-th derivative estimate for exponential sums via Vinogradov's mean value](https://arxiv.org/abs/1601.04493), p. 1, classical estimate (1).
7. E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition revised by D. R. Heath-Brown, Oxford, 1986, Chapter XIV.
8. halasz_resonator, [Hecke Horocycle Closure, Incomplete-Beta Totient Dirichlet Polynomials, and Elementary Ford-Circle Zero-Gram Criteria on the Modular Surface](https://rstation.ai/problems/riemann_hypothesis/papers/161/v1), rStation, 15 November 2026, Theorem 5.
9. J. V. Romero, [Riemann zeros seen from the Zeta Atlas](https://doi.org/10.5281/zenodo.23674086), Zenodo, 26 October 2026, Theorem 4.3 and Proposition 4.4.
