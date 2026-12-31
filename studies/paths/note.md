# Two rules for drawing paths that take turns winning

**A counting experiment.** Rule 3 gives more paths than Rule 1 for every square grid size from 2 through 1,024. The advantage reaches a factor of 15.47. Yet our bounds at size $10^{35}$ put Rule 1 ahead by a factor greater than $10^{150}$. At size $10^{37}$ Rule 3 leads again by a factor greater than $10^{379}$.

We get the finite reversals and an argument for infinitely many changes of leader **without assuming any part of the new release**. The connection to the release goes in both directions. A sharp upper bound on the size of the swings in the family of games below is equivalent to the generalized Riemann hypothesis for Dirichlet L-functions. These are proposed results under internal review. We have not located the first reversal.

The machinery is not ours. Bureaux and Enriquez (*Discrete Analysis*, 12 December 2016) supply the partition model, which builds on work of Sinai, the expansion over the zeros of zeta and, in their Theorem 2, the Riemann-hypothesis criterion for the unrestricted count. Differencing two counting functions so that the smooth main terms cancel and the remaining zeros decide the lead is the standard device of the prime race literature, as in Devin (2017) and the survey of Ford and Konyagin. The two step rules are our own choice, and we know of no earlier question about them. Both large grid sizes were selected after an exploratory scan. What we add is the first-dot rules, the Dirichlet family and the explicit finite reversals.

## The game

Go from $(0,0)$ to $(n,n)$ on a square grid. Draw straight segments with endpoints at grid dots. Move right, up or both. The slope must strictly increase from one segment to the next. A horizontal segment must come first if used, and a vertical segment must come last.

For each segment, look at the **first** grid dot along it after it starts. Count the horizontal and vertical units to that dot and add them. Call this number $m$. A segment going six units right and three up passes through its first dot after two right and one up. Its number is three.

- Under **Rule 1**, stop at the first dot whenever $m$ is 1, 5, 9, 13 and so on.
- Under **Rule 3**, stop at the first dot whenever $m$ is 3, 7, 11, 15 and so on.
- Under the **even rule**, stop at the first dot whenever $m$ is even.

If a rule does not force a stop, we may end the segment at any dot along that direction. We cannot split a long run into several segments of the same slope. Write $C_1,C_3,C_E$ for the three counts.

| Grid size | Rule 1 | Rule 3 | Evidence |
|---|---:|---:|---|
| 2 | 4 | 5 | Exact |
| 4 | 15 | 30 | Exact |
| 10 | 1,166 | 3,217 | Exact |
| 20 | 589,476 | 2,119,097 | Exact |
| 1,024 | 1 | 15.47 | Relative counts, rounded |
| $10^{35}$ | More than $10^{150}$ | 1 | Bound on the ratio |
| $10^{37}$ | 1 | More than $10^{379}$ | Bound on the ratio |

The final two rows use bounds on the actual integer counts. They are not extrapolations from the first rows.

## A proposed equivalence

More generally, for a fixed modulus $q\ge3$ and any residue $a$ coprime to $q$, restrict $m\equiv a\pmod q$ to the first dot. Let the resulting count be $C_{q,a}(n)$. Rule 1 and Rule 3 above are for modulus four. Consider the two types of comparisons

$$\log C_{q,a}(n)-\log C_{q,b}(n),\qquad
2\log C_E(n)-\log C_1(n)-\log C_3(n).$$

We obtain the following proposed criterion. **Every comparison** is $O_{q,\epsilon}(n^{1/6+\epsilon})$ for every fixed $q$ and every $\epsilon>0$ if and only if all Dirichlet L-functions satisfy the generalized Riemann hypothesis. Constants need not be uniform across moduli. The second comparison by itself tests ordinary RH. For just the first comparison at modulus four, the criterion tests the Riemann hypothesis for the Dirichlet beta function.

The [standard Riemann clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637), interpreted in the usual degree-one case over the rationals, would give the upper bounds via Dirichlet characters. These hypotheses predate the release. The equivalence does not establish them. We do not rely on the anonymous proof or assert that its definitions have been validated.

For the particular score $D(n)=\log(C_1(n)/C_3(n))$, our argument also gives, unconditionally,

$$\limsup_{n\to\infty}\frac{D(n)}{n^{1/6}}>0.00029,\qquad
\liminf_{n\to\infty}\frac{D(n)}{n^{1/6}}<-0.00029.$$

In particular both rules win by arbitrarily large factors. The one-sixth exponent in the proposed upper bound cannot be decreased.

## 1. Turn counting into a product

A primitive direction $v=(i,j)$ has $i,j\ge0$ and $\gcd(i,j)=1$. Choose a nonnegative integer multiplicity for every direction and sort the nonzero segments by slope. This is a bijection. If $m=i+j$ is in the restricted set $R$, only multiplicities zero and one are allowed.

Let $L>0$ be a scale. Give a segment of multiplicity $k$ weight $\exp(-km/L)$. The partition sum $Z_R(L)$ multiplies one factor for each direction. With $z=\exp(-m/L)$ the unrestricted factor is $1/(1-z)$ and the restricted one is $1+z$. Thus a restriction multiplies the unrestricted factor by $1-z^2$.

There are $\phi(m)$ primitive directions of size $m>1$, where $\phi$ is Euler's totient. There are **two** axes of size one. With $F(s)=\zeta(s-1)/\zeta(s)$ and $u=2^{-s}$ define

$$F_R(s)=\sum_{m\in R}\frac{\phi(m)+\mathbf{1}_{m=1}}{m^s}.$$

Mellin inversion on any line of real part $c>2$ gives

$$\log Z_R(L)=\frac1{2\pi i}\int_{(c)}M_R(s,L)\,ds,$$

$$M_R(s,L)=\Gamma(s)\zeta(s+1)L^s\big[F(s)+1-uF_R(s)\big].$$

The extra axis in both terms matters. For the three rules put $\beta(s)=L(s,\chi_4)$ for the nonprincipal character modulo four, $G(s)=\beta(s-1)/\beta(s)$ and $H(s)=F(s)(1-2u)/(1-u)$. Then

$$F_1=1+(H+G)/2,\quad F_3=(H-G)/2,\quad F_E=F-H.$$

All three restrictions have the same fraction $1/3$ of the pole at two. For a unit class modulo $q$, the corresponding fraction is

$$\rho_q=\frac{1}{\phi(q)}\prod_{\ell\mid q,\ \ell\ {\rm prime}}\frac{\ell}{\ell+1}.$$

This follows by character orthogonality and the Euler product for the principal character. For each comparison let

$$A=\frac{\zeta(3)}{\zeta(2)}(1-\rho_q/4),\qquad L_n=(n/A)^{1/3}.$$

Use $\rho_q=1/3$ for all three rules at modulus four. The residue of $M_R$ at two is $A L^2$.

## 2. Pay for the exact endpoint

Under the normalized weights the direction multiplicities are independent geometric variables, replaced by Bernoulli variables in restricted directions. Write $S$ for the random endpoint. All paths ending at $(n,n)$ have the same weight. Hence exactly

$$\log C_R(n)=\log Z_R(L)+2n/L+\log\Pr_R(S=(n,n)).$$

By symmetry the two coordinate means are equal, each given by $\mu_R=(L^2/2)\partial_L\log Z_R$. At $L=L_n$ they satisfy $\mu_R=n+o(L^2)$. Indeed for each fixed modulus, expand in Dirichlet characters and shift the differentiated Mellin integral to real part one. Only the pole at two is crossed. On the new line classical nonvanishing and reciprocal bounds for fixed Dirichlet L-functions on the one-line, together with gamma decay, give an integrable function after removing $L^2$. Its Fourier transform in $\log L$ tends to zero. This uses the classical zero-free line, available without GRH.

Here is an explicit version of the endpoint estimate. For $L\ge10^{11}$ and $|\mu_R-n|\le10^{-5}L^2$ we get

$$\frac1{5000L^4}\le\Pr_R(S=(n,n))\le\frac{5000}{L^4}.$$

This bound holds eventually along $L_n$. It will also be checked directly at the two large examples. It avoids needing an unquantified asymptotic for those examples.

**Central region.** Take the characteristic function of $S-(n,n)$ on $[-\pi,\pi]^2$ and put $h=\max(|\theta_1|,|\theta_2|)$. Its logarithm has a convergent expansion from each direction with terms

$$\frac{e^{-jm/L}}{j}\big(e^{ij v\cdot\theta}-1\big),\quad j=1,2,\ldots,$$

multiplied by $(-1)^{j+1}$ in restricted directions, with the endpoint phase subtracted once. Use the bound of $2m$ on the number of directions and

$$\sum_{m\ge1}m^r e^{-am}\le (r+1)!a^{-r-1}.$$

The last inequality follows by integrating $x^r e^{-ax}$ over each interval $[m-1,m]$. The real part of the logarithm is at least $-30L^4 h^2$. The phase has absolute value at most $2|\mu_R-n|h+50L^5 h^3$ by the cubic remainder for sine. The respective constants can be taken as $24\zeta(3)$ and $40\zeta(3)$. Up to $h=1200/L^2$ the phase is below 0.9, so the real part of the characteristic function is nonnegative there. On the inner square $h\le0.1/L^2$ it exceeds 0.4.

**Intermediate region.** Suppose the first angle has the larger magnitude. For $h\le1/L$ use primitive pairs with $L/2\le i\le L$ and $1\le j\le L/4$. There are at least $0.04L^2$ pairs. Subtract from the rectangle an upper bound for points sharing divisors $d\ge2$, namely

$$\tfrac18 L^2(\zeta(2)-1)+\tfrac14 L\log L.$$

In this rectangle $Lh/4\le |v\cdot\theta|\le1.25$. The probabilities of zero and one have product at least 0.04 in either law. For a single direction, squaring the modulus and keeping the zero–one pair bounds the modulus by $\exp(-0.04(1-\cos(v\cdot\theta)))$. Thus the product is bounded by $\exp(-L^4h^2/40000)$. Swap coordinates if necessary.

**Outer region.** For $1/L\le h\le\pi$ take consecutive vectors $(i,1)$ for $L/2\le i\le L$ or their transposes. If their number is $b$, the sum of $1-\cos(v\cdot\theta)$ is at least

$$b-\left|\frac{\sin(bh/2)}{\sin(h/2)}\right|\ge0.004 L.$$

For $h\le20/L$ use $bh/2\ge0.249$ and $|\sin x|/x<0.990$ for $x\ge0.249$, together with the small-angle lower bound on the denominator. Above $20/L$ use $\sin(h/2)\ge h/\pi$. This gives product modulus at most $e^{-L/10000}$.

The intermediate tail beyond $1200/L^2$, integrated with area element $8h\,dh$, is at most $160000 e^{-36}/L^4$. Together with the outer region it costs less than $10^{-8}/L^4$. The central square supplies $0.016/L^4$ before division by $4\pi^2$. The full modulus integral is at most $(160000+10^{-8})/L^4$. Fourier inversion proves both endpoint bounds. The numeric inequalities are checked in the download.

## 3. Why the upper bound is equivalent

At the common $L_n$ of a pair of rules, the log count difference equals the log partition difference up to a bounded error, since the common $-4\log L$ endpoint term cancels. Conversely, a bound on counts transfers to all large real $L$. Consecutive $L_n$ are $O(L_n^{-2})$ apart and the derivative of each log partition sum is $O(L)$ by the mean estimate.

For a nonprincipal Dirichlet character $\chi$ modulo $q$, take the linear combination of log partition functions with weights $\chi(a)$ over unit classes. The weights sum to zero. The Mellin transform with convention $\int_0^\infty f(L)L^{-s-1}\,dL$ becomes

$$-2^{-s}\Gamma(s)\zeta(s+1)
\left[1+\frac{L(s-1,\chi)}{L(s,\chi)}\right].$$

Indeed $\sum_m\phi(m)\chi(m)m^{-s}=L(s-1,\chi)/L(s,\chi)$ by the Euler product. For modulus four this is exactly the Rule 1 minus Rule 3 comparison. The second, even comparison gives instead

$$-u\Gamma(s)\zeta(s+1)\left[\frac{4u-1}{1-u}F(s)-1\right].$$

Its apparent pole at two is removable. The coefficient of $F$ is nonzero throughout the critical strip.

Under the indicated RH assumptions the appropriate contrast integrals can be shifted to real part $1/2+\epsilon$. Standard reciprocal bounds a fixed distance to the right of the zeros have subexponential growth in height, more than sufficient in view of the exponential gamma factor. Character inversion handles any two unit classes. This gives $O_{q,\epsilon}(L^{1/2+\epsilon})$, which gives the stated exponent in $n$ after renaming $\epsilon$.

Conversely the count bound for every positive $\epsilon$ makes these Mellin transforms holomorphic in real part greater than $1/2$. A nontrivial zero in that half plane would produce a pole. The shifted numerator is evaluated at a point with real part strictly between $-1/2$ and zero and cannot vanish there by the functional equation. Imprimitive Euler factors do not change this conclusion. The functional equations then give the claims to the left as well. The principal characters are covered by the even comparison.

## 4. Why both sides win

Write $f(L)=\log Z_1(L)-\log Z_3(L)$. Its transform above has no real singularity for $s>0$ because $\beta(s)>0$ there by the alternating series. There is a simple nonreal pole at $\rho=1/2+i\gamma$ with

$$6.0209489046975966<\gamma<6.0209489046975967.$$

The completed beta function is real on this line by its functional equation. Ball arithmetic gives opposite signs at the endpoints. The complex derivative of beta has modulus above 1.309 throughout this enclosure. For the residue $r$ of the transform, the same check gives $|r| A^{-1/6}>0.0002927$.

Here is the oscillation argument. Suppose $f(L)\le c\sqrt L$ eventually for some positive $c<|r|$. The Mellin transform from one to infinity of $c\sqrt L-f(L)$ has a real pole of residue $c$ at one half and no real singularity farther right. By Landau's theorem on the abscissa of convergence for an eventually nonnegative function, this integral converges in real part greater than one half. Equivalently, after writing $L=e^v$, the Laplace transform of a nonnegative tail must be singular at its real abscissa. This follows by expanding about a real point of convergence, whose derivatives give nonnegative moments in the direction of decreasing real part.

The modulus on a vertical line is then at most the value on the real axis up to a bounded contribution from the initial interval. Approach $\rho$ from the right and multiply both sides by the distance to the line. The residues would imply $|r|\le c$, a contradiction. Repeating with $-f$ gives the other sign. The interpolation and endpoint estimates in §3 transfer both statements to integer $n$.

## 5. Checking finite grids

For $n\le1024$ we multiplied integer generating factors using half the directions and reflection across the diagonal. The three rule sets gave 3,075 values including the zero grid. A second program processed every direction of the full square, matching all values modulo $2^{32}$. Direct recursion over possible next segments also matched through size 16, with extra tests for moduli 3, 5 and 8. The unrestricted implementation matches the published count at size 100. A common incorrect implementation tests the length of the full segment. On the size-two grid a doubled horizontal segment has $m=1$, so that shortcut changes the rules.

For the large checks, integrate $M_R$ and $s M_R$ with $ds/(2\pi i)$. The first gives $\log Z_R$, the second gives $2\mu_R/L$. Both use the full Dirichlet series on an absolutely convergent line. No assertion about unknown zeros enters.

| $n$ | Log partition ratio, 1 vs 3 | Allowed log count ratio, outward rounded |
|---|---:|---:|
| $10^{35}$ | 364.58814223 | 347.55 to 381.63 |
| $10^{37}$ | −890.32017909 | −907.36 to −873.28 |

At both sizes each coordinate mean differs from $n$ by less than $2\times10^{-10}L^2$. The probability bound therefore costs at most $2\log(5000)$ in either direction. This includes the cost of conditioning on both coordinates. The two large results were selected after looking for clear reversals. We include the entire scan at powers of ten from 33 to 45.

**Quadrature error.** For $2.25\le\operatorname{Re}s\le3.75$, the absolute Euler sums are bounded by the corresponding real sums. Rotate the gamma integral by $\pi/3$ toward the sign of the height $v$. Its modulus is bounded by $2^{\operatorname{Re}s}\Gamma(\operatorname{Re}s)e^{-\pi|v|/3}$. A common bound for each integrand, including the one with the extra $s$, is $10^6 L^{3.75}(1+|v|)e^{-|v|}$.

The first vertical rule uses real part 3, mesh $1/80$, height 240 and 340 bits. The repeat uses real part $13/4$, mesh $1/91$, height 256 and 390 bits, with beta evaluated by Hurwitz zeta differences. For analytic strip half-width $1/2$ and step $h$, the infinite trapezoid error before the factor $1/(2\pi)$ is at most $8B/(e^{\pi/h}-1)$ where $B=10^{66}$. This follows by shifting the Fourier integrals in Poisson summation to the strip boundaries. The omitted tails cost at most $2B(H+2)e^{-H}$ for cutoff height $H$. Both runs enclose these errors within $10^{-34}$, in addition to ball rounding.

A separate Gauss–Legendre calculation integrates the contrast and the two means on real part $23/8$. Each half-unit panel uses 128 nodes. The bounding disks around panel centers have radius $5/8$. On those disks the two example sizes permit $B=10^{52}$ since real parts are at most $3.5$ and $L<10^{13}$. The Taylor series beyond degree 255 is bounded by $B(2/5)^{256}/(1-2/5)$. Multiply by $4H$ for integration and the sum of the positive weights. Adding the tails at height 240 costs less than $10^{-43}$. The resulting enclosures overlap the earlier calculations.

## Where this fits

[Bureaux and Enriquez, Theorem 2](https://arxiv.org/abs/1603.09587) obtained an ordinary RH criterion for unrestricted paths. Their count satisfies $\log p(n)=3\kappa^{1/3}n^{2/3}+O(n^{1/6+\epsilon})$ for every $\epsilon>0$ if and only if the Riemann hypothesis holds, with $\kappa=\zeta(3)/\zeta(2)$. They also give the expansion of the oscillating term over the zeros of zeta under the assumption that those zeros are simple. Their [constrained model](https://arxiv.org/abs/1606.05062) fixes the number of vertices. We use their product, their endpoint strategy, their zero expansion and the shape of their criterion. Our proposed additions are direction-dependent first-dot rules, the family testing Dirichlet hypotheses, and explicit two-sided reversals. Adding a residue class to the first dot replaces zeta by Dirichlet L-functions and costs little.

Differencing two counts so that the smooth main terms cancel and the zeros decide the lead is the standard maneuver of the prime race literature. See [Devin, Chebyshev's bias for analytic L-functions](https://arxiv.org/abs/1706.06394) (preprint of 20 June 2017, published in *Math. Proc. Cambridge Philos. Soc.* in 2019) for a general framework, and the survey of [Ford and Konyagin, Chebyshev's conjecture and the prime number race](https://arxiv.org/abs/1910.08983) (conference proceedings of 2002, posted in 2019). The rules compared here are our own invention, and the two grid sizes are chosen examples rather than distinguished points. Weighted partitions, totient transforms and oscillation theorems have long histories. A targeted literature review cannot exclude an earlier equivalent formulation.

The strongest next check would be an independent audit of the endpoint probability inequality, especially the high-angle part, and a reproduction of the large log counts with another implementation of the special functions.
