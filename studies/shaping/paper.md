## Abstract

A positive input shaper splits a command into delayed nonnegative portions to prevent ringing. We derive a minimum-duration theorem for mode frequencies paired around a common center. Partners have equal exponential decay rates and equal orders of cancellation. Different pairs may have different rates, orders and gaps. For total order $D$ and common frequency sum $F$ in radians per second, every such shaper lasts at least $2\pi D/F$. Equality holds exactly when an explicit polynomial has nonnegative coefficients. Then its normalized coefficients give the unique fastest design up to a shift. The lower bound covers arbitrary positive distributions of delays. A four-harmonic example with first-order sensitivity cancellation requires 23.2% less time than convolution of the four separate designs.

## The control question

An oscillatory mode with time dependence $e^{(-a+i\omega)t}$ responds to a delayed step with an extra factor $e^{(a-i\omega)\tau}$ in its final free oscillation. Here $a\ge0$ and $\omega>0$ is the damped angular frequency. Splitting the command into fractions at times $\tau$ therefore suppresses residual motion if their weighted factors sum to zero. Real weights let us conjugate the condition.

Model the shaper as a probability measure $\mu$ on $[0,T]$. For mode $j$ require
$$
\int t^h e^{(a_j+i\omega_j)t}\,d\mu(t)=0,
\qquad h=0,\ldots,m_j-1 .
$$
An order $m_j=1$ cancels the specified mode. An order $m_j=2$ cancels the first derivative too, so the residual complex amplitude is quadratic in small errors of the complex exponent. Higher orders have the analogous Taylor interpretation. The assumptions concern a linear system, an exact modal model, and nonnegative replicas. Delay measures include ordinary discrete impulses and continuous averages.

Positive pulses, simultaneous cancellation, and derivative constraints have a substantial history [1–3]. The half-period restriction on a positive single-mode shaper is familiar [2]. On the mathematical side, Kozma and Oravecz [4, Theorems 2–3] give sharp zero-gap lengths for trigonometric polynomials with arithmetic-progression spectra. That result has the same scale as our undamped, order-one arithmetic special case. Our object is a positive measure with prescribed complex zeros and multiplicities. We allow nonuniform complementary spacings and damping, and characterize attainability by a coefficient test.

## A duration bound and its exact equality test

Assume all $0<\omega_j<F$, with distinct pairs $(a_j,\omega_j)$. For each triple $(a,\omega,m)$ the list also contains $(a,F-\omega,m)$, counting a self-pair once. Define
$$
\Delta=2\pi/F,\qquad D=\sum_j m_j,\qquad
q_j=\exp((a_j+i\omega_j)\Delta),\qquad
W(z)=\prod_j(z-q_j)^{m_j}.
$$
The $q_j$ are distinct. Conjugate pairing and negative real roots at the central frequency give real coefficients and $W(u)>0$ for $u\ge0$.

**Theorem.** Every feasible shaper has $T\ge D\Delta$. The bound is attainable exactly when all coefficients of $W$ are nonnegative. At equality the only possible measure has mass $[z^\ell]W(z)/W(1)$ at time $\ell\Delta$ for $\ell=0,\ldots,D$.

### A nonnegative function made of the required modes

Write $x=t/\Delta$, $\lambda_j=-q_j$ and $B(z)=\prod_j(z-\lambda_j)^{m_j}$. Use the principal complex logarithm with cut along the negative real axis. The arguments of $\lambda_j$ are exactly $(\omega_j-F/2)\Delta$, strictly between $-\pi$ and $\pi$. Define
$$
g(x)=\sum_j\operatorname{Res}_{z=\lambda_j}
\frac{z^{x-1}}{B(z)},\qquad
f(x)=(-1)^{D+1}\sin(\pi x)\,g(x).
$$
The residues occur in conjugate pairs or are real. A pole of order $m_j$ contributes a polynomial in $x$ of degree at most $m_j-1$ times $\lambda_j^x$, by the derivative formula for a residue. Multiplying by the sine shifts the angular frequencies to $\omega_j$ and $\omega_j-F$ in physical time. The latter is the negative of the partner's frequency. Its exponential rate and available orders match. Consequently every feasible measure integrates $f(t/\Delta)$ to zero.

For $0<x<D$ integrate $z^{x-1}/B(z)$ around a cut annulus with inner radius tending to zero and outer radius tending to infinity. The circular arc integrals are bounded by constants times the inner radius to power $x$ and the outer radius to power $x-D$, respectively. Along the cut the upper bank runs toward the origin. The upper minus lower values of the numerator are $-2i\sin(\pi x)u^{x-1}$ at $z=-u$. Since $B(-u)=(-1)^D W(u)$, the residue theorem gives
$$
f(x)=\frac{\sin^2(\pi x)}{\pi}\int_0^\infty
\frac{u^{x-1}}{W(u)}\,du .
$$
The integral is finite and strictly positive. Thus $f$ is positive between the integers and zero at each interior integer. At $0,D$ the finite residue expression and sine show $f=0$ as well.

### What the zero set forces

Suppose $T\le D\Delta$. The nonnegative function just constructed integrates to zero, so every feasible measure is supported on the integer grid in units of $\Delta$. Write its masses as coefficients of $H(z)=\sum_{\ell=0}^D h_\ell z^\ell$. The moment equations become
$$
(z\,d/dz)^kH(q_j)=0\qquad (0\le k<m_j).
$$
Since $q_j\ne0$, these are equivalent by triangular elimination to ordinary zeros of multiplicity at least $m_j$. Hence $W$ divides $H$. Normalization gives $H=W/W(1)$, which has both endpoint coefficients positive. This proves the duration bound, the necessity of nonnegative coefficients and uniqueness. Conversely those coefficients satisfy every equation when nonnegative.

If a coefficient is negative, the infimum is strictly larger. Otherwise, feasible probability measures on durations decreasing to $D\Delta$ have a weakly converging subsequence on a common compact interval. The limit is supported on $[0,D\Delta]$ and preserves the continuous moments, contradicting the coefficient test. Feasibility at some longer duration follows by convolving the individual mode shapers.

## A family with an exact transition

Take frequencies $N+jb$, $j=0,\ldots,K$, where $K\ge1$, $N,b>0$, all with the same damping exponent and order $m$. Then $F=2N+Kb$ and $\theta=\pi b/F$. The common positive root scale $e^{a\Delta}$ does not affect coefficient signs. Before taking the $m$th power and rescaling roots, the polynomial is
$$
V(z)=\prod_{j=0}^{K}\left(z+e^{i(2j-K)\theta}\right).
$$
Write $c_h=[z^{K+1-h}]V$. From $c_0=1$ one obtains, for $1\le h\le K$,
$$
c_h\sin(h\theta)=c_{h-1}\sin((K+2-h)\theta).
$$
Indeed compare coefficients after shifting the indices in
$$
(z+e^{iK\theta})V(e^{2i\theta}z)
=e^{2i(K+1)\theta}(z+e^{-i(K+2)\theta})V(z).
$$
The last coefficient is one by symmetry. The denominators $\sin(h\theta)$ are positive. For $b<2N$ every numerator is positive, at $b=2N$ all interior coefficients vanish, and for $b>2N$ the first interior coefficient is negative. Its sign persists after taking the $m$th power. Thus the bound is sharp exactly when $b\le2N$. This does not give the optimal longer duration beyond the threshold.

## Examples and tests

* **Four harmonics.** For frequencies $1,2,3,4$ in units of a common fundamental, zero damping and $m=2$, the polynomial is $(1+z+z^2+z^3+z^4)^2$. Use weights
$$
(1,2,3,4,5,4,3,2,1)/25
$$
at one-fifth-period spacing. Duration is $8/5$ fundamental periods. Convolving the four separate second-order designs takes $1+1/2+1/3+1/4=25/12$ periods. The relative reduction is $29/125$. The comparison is against that specific baseline.
* **Uneven spacing.** For frequencies $3,7,10,13,17$ and $F=20$, order one and zero damping, the coefficients before normalization are $1,1,(\sqrt5-1)/2,(\sqrt5-1)/2,1,1$. Although one complementary pair alone gives negative interior weights at this spacing, the full set gives a positive optimal shaper.
* **Different decay rates.** For frequencies $1,2,3$, rates $0.06,0.03,0.06$ and orders $2,1,2$, use $F=4$. The polynomial $(z^2+e^{0.12\Delta})^2(z+e^{0.03\Delta})$ has only positive coefficients.
* **Failure.** The undamped order-one frequencies $3,4,16,17$ with $F=20$ give a negative coefficient of $z^3$. No positive shaper attains the lower bound even though it exceeds the half-period bound of the slowest individual mode.

The replay checks all four examples plus the two-frequency boundary case. Independent residue evaluations and numerical quadrature agree at 72 off-grid points to within $2\times10^{-10}$. A further 810 progression tests check signs. Lean proves the four-harmonic factorization, cancellation of both complex moments under the root relation, uniqueness given the folded linear equations, and a rational positivity lemma. The contour and support arguments are on paper.

The theorem does not cover arbitrary signed commands, mismatched partner decay rates, nonlinear responses or finite pulse-width restrictions. The bound concerns shaper duration, not total motion time.

## References

1. W. Singhose, E. Crain and W. Seering, [Convolved and simultaneous two-mode input shapers](https://doi.org/10.1049/ip-cta:19971439), IEE Proceedings, Control Theory and Applications (1997).
2. B. B. Kang, [Specified-duration shapers for suppressing residual vibrations](https://doi.org/10.1371/journal.pone.0276669), PLOS ONE (2022).
3. R. C. Manning, [Improving the control of two-mode flexible systems with input shaping](https://hdl.handle.net/1853/22566), Georgia Institute of Technology (2008), Chapters 1 and 3.
4. G. Kozma and F. Oravecz, [On the gaps between zeros of trigonometric polynomials](https://arxiv.org/abs/math/0601021), Real Analysis Exchange 28 (2002–03), 447–454.
