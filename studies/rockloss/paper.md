## Abstract

In time-domain earthquake simulations each distinct relaxation mechanism can require one stored value per affected stress component at each mesh site. We derive a certificate for the **least** number of positive mechanisms needed to match a prescribed frequency-dependent loss. On the two-decade variable-quality benchmark of Blanc et al., five mechanisms cannot keep relative inverse-quality error below 0.1% across the band. The best five miss with 0.104679%, whereas six achieve 0.020157%. We also give exact counts at three other tolerances. The argument couples classical rational approximation of Stieltjes functions to an explicit synthesis of a dissipative mechanical model. The certificates optimize an attenuation law, leaving time discretization and phase-velocity errors separate.

## The design question

Use the positive generalized Zener model of Blanc et al. [1, equation 23], in dimensionless Laplace frequency $s$,

$$
M(s)=M_0+\sum_{j=1}^n w_j\frac{s}{s+b_j},\qquad M_0,w_j,b_j>0.
$$

Let $y=f/f_0>0$ and evaluate at $s=iy$. The loss is $L(y)=1/Q(y)=\operatorname{Im}M(iy)/\operatorname{Re}M(iy)$. Each rate $b_j$ gives a physical relaxation time $(2\pi f_0 b_j)^{-1}$. Absolute stiffness scales out. For a positive target $L_*$ on a fixed band $0<y_1<y_2$ minimize the worst error

$$
E_n=\inf_M \max_{y_1\le y\le y_2}|L(y)/L_*(y)-1|
$$

over at most $n$ mechanisms. Rates are free, without a solver-specific stiffness ceiling.

Blanc et al. use constrained nonlinear fitting at a frequency grid and show a nonconstant example in section 3.3 [1]. Asvadurov, Knizhnerman and Pabon [2] describe a uniformly optimal constant-$Q$ approach and a modified, nearly optimal numerical procedure for varying $Q$. This motivated us to seek sharp bounds specifically for **varying** loss over a continuum of frequencies. We make no novelty claim for constant-$Q$ rational approximation. The Markov interpolation facts behind the solution are also classical [3]. The practical step is to connect that rational class to positive physical mechanisms with no extra elements and certify the benchmark in both directions.

## Reduction and realization

Set $x=y^2$ and $F(x)=L_*(\sqrt{x})/\sqrt{x}$. Consider Stieltjes targets

$$
F(x)=\int_0^\infty\frac{d\mu(t)}{x+t},
\qquad \mu\ge0,\qquad \int_0^\infty\frac{d\mu(t)}{1+t}<\infty
$$

with infinitely many support points. They include $L_*(y)=y^\alpha/Q_0$ for $-1<\alpha<1$, since $F=x^{-p}/Q_0$ with $p=(1-\alpha)/2\in(0,1)$ and substitution $t=xu$ in the integral with density proportional to $t^{-p}$ gives this form. Positive mixtures are allowed.

**Theorem.** For these targets $E_n$ equals the unrestricted real rational minimax error for $|R/F-1|$ on $[y_1^2,y_2^2]$, with numerator degree at most $n-1$ and denominator degree at most $n$. A minimizing rational function has $n$ simple negative poles and positive residues. Every such function is realizable by exactly $n$ positive mechanisms. Consequently scaling a target loss by any positive constant leaves its minimum relative error unchanged.

First, the physical model gives

$$
\frac{L(y)}{y}=
\frac{\sum_j w_j b_j/(x+b_j^2)}
{M_0+\sum_j w_j x/(x+b_j^2)} .
$$

Clearing denominators gives the stated degrees. We prove the reverse construction first, then supply the rational approximation argument.

Suppose $R(x)=\sum_{j=1}^n r_j/(x+d_j^2)$ with distinct increasing $d_j>0$ and $r_j>0$. Put $g(s)=s R(-s^2)$. This is strictly increasing between its positive poles since each derivative is $r_j(d_j^2+s^2)/(d_j^2-s^2)^2$. The equation $g(s)=1$ has one root $a_j$ in the interval immediately left of $d_j$, starting at zero for $j=1$. The equation $g(s)=-1$ has a root $b_j$ to its right, with the last interval ending at infinity. The ordering is

$$
0<a_1<d_1<b_1<a_2<d_2<b_2<\cdots<a_n<d_n<b_n .
$$

Write $R=P/D$ and $H(s)=D(-s^2)+sP(-s^2)$. Its $2n$ zeros are $-a_j,b_j$. The modulus

$$
M(s)=\prod_j\frac{s+a_j}{s+b_j}
$$

is proportional to $H(s)/\prod_j(b_j^2-s^2)$ by the factorization, with a positive proportionality constant when $D$ is monic. At $s=iy$ the denominator is real, so the loss is $yR(y^2)$. Every residue of $M$ at $-b_j$ is strictly negative by interlacing. Thus $w_j=-\operatorname{Res}_{-b_j} M/b_j>0$ and $M_0=M(0)>0$ give the stated mechanical form by partial fractions. Fewer than $n$ terms cannot give $n$ distinct poles of $R$.

## Why the unrestricted optimum has this form

We include the argument because a rational loss fit need not advertise a physically usable set of coefficients. Beckermann, Bisch and Luce [3, section 1] recall the connection between best rational approximation and positive Markov interpolation.

A minimizing fraction exists. Normalize the joint coefficient vector of a minimizing sequence to unit norm and take a convergent subsequence. On the compact band a uniform bound on the fractions gives $|P|\le C|D|$ for limiting coefficients. The denominator cannot vanish identically. Its zeros on the band cancel from the numerator to at least the same order. Continuity after cancellation gives the limiting error bound. A sufficiently small positive constant gives error below one, so the optimum is nonzero.

For a reduced optimum $P/D$ choose $D>0$ on the band and put $h=\min(n-1-\deg P,n-\deg D)$. The error must alternate between its two extreme signs at least $2n+1-h$ times, counting points. Indeed the first variations under numerator and denominator perturbations $U,V$ of the allowed degrees have sign given by $UD-VP$. These polynomials fill the space of degree at most $2n-1-h$ since the kernel consists of multiples of $(P,D)$ by polynomials of degree at most $h$. If there were fewer alternating extreme points, one could place one simple zero in each gap separating successive sign groups on the extremal set. A polynomial of degree at most $2n-1-h$ would then have sign opposite to the error on this compact set. Taking a sufficiently small perturbation decreases the uniform error by continuity and strict separation away from the extremal set.

To justify that exact error zero and degree defects are impossible, a rational function of degrees at most $(l-1,l)$ cannot interpolate $F$ at $2l+1$ distinct points $x_i>0$. Otherwise take the divided difference of order $2l$ at these points of $D(x)^2 F(x)-P(x)D(x)$. The product $PD$ contributes zero. Polynomial division of $D(x)^2$ by $x+t$ leaves remainder $D(-t)^2$, so the same divided difference equals

$$
\int_0^\infty\frac{D(-t)^2}{\prod_i(x_i+t)}\,d\mu(t)>0,
$$

contradicting interpolation. The integral converges by the measure assumption. If $h\ge1$, the alternating errors supply $2n-h\ge2(n-h)+1$ interpolation points, impossible with $l=n-h$. Thus there are at least $2n$ interpolation points.

Choose $2n$ of them, set $A(t)=\prod_i(t+x_i)$ and $d\nu=d\mu/A$. The measure $\nu$ has finite moments through order $2n-1$. Its monic degree-$n$ polynomial orthogonal to degrees $0,\dots,n-1$ exists by positive definiteness and has $n$ distinct positive zeros $t_j$. Otherwise multiplying by the product of its positive sign-changing factors contradicts orthogonality. Interpolation at these zeros gives quadrature exact through degree $2n-1$ by division by the orthogonal polynomial. Its weights $\lambda_j$ are strictly positive by applying the rule to squares of the Lagrange basis polynomials. At each interpolation point the function $A(t)/(x_i+t)$ is a polynomial of degree $2n-1$, hence

$$
F(x_i)=\sum_j \frac{\lambda_j A(t_j)}{x_i+t_j}.
$$

This positive rational function must coincide with $P/D$ since their cross difference has degree at most $2n-1$ and $2n$ distinct zeros. This completes the proof.

## A sharp count on the varying-loss test

Take $Q_*=20(f/1.5\,\mathrm{Hz})^{-0.1}$ from [1, equation 38 and Figure 5], on $0.15$ to $15$ Hz. Thus $x\in[0.01,100]$ and $p=9/20$. We choose 0.1% as a design example. Both the target and the count are specific to this test. The following intervals are for dimensionless worst relative error, with outward rounding.

| Mechanisms | Lower | Upper |
|---:|---:|---:|
| 3 | 0.02822991637736 | 0.02822991637737 |
| 4 | 0.00543639941306 | 0.00543639941307 |
| 5 | 0.00104678879045 | 0.00104678879046 |
| 6 | 0.00020156671675 | 0.00020156671676 |
| 7 | 0.00003881393292 | 0.00003881393293 |
| 8 | 0.00000747416054 | 0.00000747416055 |

The minimum counts for 1%, 0.1%, 0.01% and 0.001% are respectively **4, 6, 7 and 8**. The published constant-$Q$ integrated errors use a different objective and a different target.

The numerical search proposed interlaced positive numbers $c_1<\dots<c_{2n-1}$ and $C>0$. The normalized ratio is

$$
B(x)=\frac{L}{L_*}
=C x^{9/20}\frac{\prod_{j\ {\rm even}}(x+c_j)}
{\prod_{j\ {\rm odd}}(x+c_j)}.
$$

One can solve the equal-ripple equations for $\log C,\log c_j$, $2n-1$ interior extrema positions and the ripple amplitude. We used continuation from exponent $1/2$ through $0.475$ to $0.45$. The script contains the proposed decimal coefficients and verifies them as exact rationals, independently of this search. Positive residues follow from interlacing. The logarithmic derivative multiplied by $20x$ is

$$
9+20\sum_j(-1)^j\frac{x}{x+c_j}.
$$

Its numerator has degree at most $2n-1$. Rational sign brackets isolate exactly that many distinct roots, exhausting possible interior extrema. On each bracket $[a,b]$ bound $B^{20}$ by using $a$ for numerator factors and $b$ for denominator factors, then vice versa. The endpoints receive the same check. The resulting errors alternate with magnitudes within the table limits. Any model strictly beating a lower endpoint would have to cross this example at least $2n$ times. Its rational cross difference has degree at most $2n-1$. This independently certifies the lower bounds without requiring convergence of a nonlinear optimizer.

For the six-term design the following rounded values use equilibrium modulus one.

| Relaxation time in seconds | Branch weight |
|---:|---:|
| 1.871009685638 | 0.04867392412291 |
| 0.4773479288954 | 0.03127496882908 |
| 0.1684403381511 | 0.03303530733993 |
| 0.06122444653449 | 0.03776679581460 |
| 0.02141769383359 | 0.04772096939469 |
| 0.004911082636633 | 0.1253040580130 |

A separate floating-point synthesis evaluates each mechanical model directly at 2,001 frequencies for $Q_0=5,20,100$ and agrees with the certified extremal magnitudes to within $10^{-10}$. The interval certificates apply to the rational designs before this rounding. Lean checks the pole monotonicity numerator, a divided-difference identity for a linear denominator and the numerical threshold comparison.

## Limits

The table determines memory counts for the stated positive continuous-time model. It places no ceiling on rates. A time integrator imposing a stiffness cap, a mesh sharing rates across many materials, or a requirement to match velocity and travel time simultaneously can demand more resources. The result gives no measured speedup or new attenuation law for rocks.

## Sources

1. E. Blanc, D. Komatitsch, E. Chaljub, B. Lombard and Z. Xie, [Highly accurate stability-preserving optimization of the Zener viscoelastic model](https://doi.org/10.1093/gji/ggw024), [open manuscript](https://hal.science/hal-01228901v2/file/Gji2.pdf), equations 23, 32–34 and 38.
2. S. Asvadurov, L. Knizhnerman and J. Pabon, [Finite-difference modeling of viscoelastic materials with quality factors of arbitrary magnitude](https://doi.org/10.1190/1.1759468), 2004, author abstract.
3. B. Beckermann, J. Bisch and R. Luce, [On the rational approximation of Markov functions, with applications to the computation of Markov functions of Toeplitz matrices](https://arxiv.org/abs/2106.05098), section 1.
