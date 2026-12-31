> **Scope of this earlier working note.** The fixed pair depends on an absolute error limit. With positive relative error allowances and unbounded temperature even the best estimator can be out by one half. The Riemann hypothesis discussion reformulates a classical criterion. See the [revised paper](paper/paper.tex) and the [review](review.md).

# How often will the light detector click?

Imagine two light sources. One gives off a steady thermal glow. The other is dark nine times out of ten and much hotter the rest of the time. They can average one photon per trial apiece. But a detector that clicks when it sees any light clicks half the time for the first source and only about 9% of the time for the second.

Suppose the instrument you already have measures average photon counts at different frequencies. **Which frequencies should you measure to predict the chances of a click?** If each average is accurate to 0.001 photon, one reading at the target frequency and one at four times that frequency suffice to get within 2.46 percentage points for every temperature mixture in our model. No other fixed pair of integer multiples does as well.

There are two important qualifications. First, with a known temperature limit four readings do as well as all integer multiples combined. Second, with no temperature limit and separate percentage errors the data can tell you almost nothing, even with all those frequencies. A separate result links the precision of a classical formula for perfect readings to the Riemann hypothesis.

## The observation model

On each trial draw a temperature $T$ and a single bosonic mode at the target frequency $\nu$. Write $X=h\nu/(k_B T)$ and $y=e^{-X}$. We allow $y=0$ as a dark component. Conditional on $y$, the photon count is geometric, with probabilities $(1-y)y^k$ for each integer $k\ge0$. A lossless detector without dark counts reports a click for $k>0$. At frequency $j\nu$ the parameter is $y^j$. Thus our target and measurements are

$$p=\mathbb{E} y,\qquad m_j=\mathbb{E} f_j(y),\qquad f_j(y)=\frac{y^j}{1-y^j},\qquad z_j=m_j+d_j.\tag{1}$$

Here $j$ is a positive integer and $m_1$ is finite. Measurements share the same distribution of temperatures and the same sampling weights. Thermal radiation with one fixed temperature is a special case. Compare two sources. The first always has $y=1/2$. In the other, $y=10/11$ with probability $1/10$ and zero otherwise. Both have $m_1=1$, yet their click probabilities are $1/2$ and $1/11$.

We minimize the worst absolute error over these laws and all simultaneous errors $|d_j|\le\delta$. The readings are calibrated means per mode. Bandwidth, loss, finite sampling and changes in the temperature law between measurements would require additional assumptions. In particular the tolerances here are hard bounds. A standard deviation would require a probabilistic analysis. Write $[z]_0^1$ for clipping to the probability interval.

**Two simple principles.** An affine estimate $b+\sum a_jz_j$ has error at most the largest absolute error at a single temperature with exact readings plus $\delta\sum |a_j|$. Average the pointwise bounds and use the triangle inequality. Clipping can only help. Conversely, two laws with $|m_j^+-m_j^-|\le 2\delta$ at every available frequency admit identical reported midpoints. Any method, including a nonlinear one, then incurs at least half the gap between their true click probabilities on one law. Randomizing the estimate cannot improve this lower bound for expected absolute loss.

## Two frequencies with no temperature ceiling

**Theorem 1.** For $0\le\delta\le0.002$, the unique optimal fixed pair is $1,4$. The worst error and an attaining estimate are

$$R_2=b+5a\delta,\qquad \widehat p=[b+a(z_1-4z_4)]_0^1.\tag{2}$$

Here $a=0.6528425691431696\ldots$ and $b=0.02131668213471375\ldots$ with exact definitions below. At $\delta=0.001$ the error is $0.02458089498043$ to the precision shown. Even with perfect readings, two measurements leave a worst error of about 2.13 percentage points. The optimum concerns a pair fixed before reading the data.

### An estimate that attains the bound

Put $D=1+y+y^2+y^3$ and $A=1+2y+3y^2$. The singular parts at the hot end cancel in the combination

$$I(y)=f_1(y)-4f_4(y)=yA(y)/D(y).$$

The maximum of $A/D$ occurs at $v=0.77115201264\ldots$, the unique positive root of

$$1+4v-2v^2-4v^3-3v^4=0.$$

This is the derivative numerator. Its coefficients change sign once and the derivative changes sign in $(0,1)$. Set $a=D(v)/A(v)$. Choose $u=0.25355380138\ldots$ in $(0.2,0.3)$ satisfying $aI'(u)=1$. The function $H(y)=y-aI(y)$ is nonnegative. Take $b=H(u)/2$. The polynomial $D(2b-H)$ vanishes to at least second order at $u$. Dividing by $(y-u)^2$ leaves a quadratic with leading coefficient $-1$. It is positive at the endpoints because $b>0$ and $2b-1+3a/2>0$. Concavity now gives $0\le H\le 2b$ throughout. The endpoint signs, root brackets and inequalities used below are certified by interval bisection in `pair.py`. Averaging gives (2) as an upper bound.

### A pair of nearly indistinguishable sources

Put mass $\lambda$ at $t$ and the rest at $u$ in one source, mass $\theta$ at $v$ and the rest at zero in another. We prescribe differences of $2\delta$ in $m_1$ and $10\delta$ in the mean of $I$. Hence the difference in $m_4$ is $-2\delta$. A solution is

$$\theta_0=\frac{I(u)-10\delta}{I(v)},\qquad c=\frac{I(t)-I(u)}{I(v)},\qquad\theta=\theta_0+c\lambda,$$

$$\lambda=\frac{2\delta+\theta_0 f_1(v)-f_1(u)}{f_1(t)-f_1(u)-c f_1(v)}.$$

Here $0<\theta_0<1$, and even replacing $10\delta$ by $0.02$ and dropping $2\delta$ leaves the numerator of $\lambda$ positive. As $t$ approaches one, $c$ stays bounded and $\lambda$ approaches zero from above. The weights are valid for all sufficiently large $t<1$. The click probabilities differ in the limit by $u-\theta_0 v=2b+10a\delta$ since $H(v)=0$. The midpoint argument proves optimality for this pair. Each individual source in this limit has finite mean.

### Excluding every other pair

For positive integers $r<s$ write

$$Z(y)=\frac{2(r f_r(y)-s f_s(y))}{s-r}.$$

This increases from zero to one. For $y=e^{-x}$ differentiate with respect to $x$ and use that $j/\sinh(jx/2)$ decreases in $j$. The limit at one follows by expanding $1/(e^{jx}-1)$ at zero.

For any $q$ strictly between zero and one, exact equalities in the two means allow a limiting click gap of $|q-Z(q)|$. To see this, repeat the preceding two-source construction with $u=q$, $v$ now tending to one, and $t=1-(1-v)^2$. Use $Z$ in place of $I$, $f_r$ in place of $f_1$ and zero tolerance. Equality of $Z$ and $f_r$ means forces equality of $f_s$ means. Here $\theta_0\to Z(q)$, $c$ stays bounded, and $f_r(v)/f_r(t)\to0$. Thus $\lambda\to0$ through positive values and $\theta\to Z(q)$.

* If $r\ge2$, take $q=1/10$. Then $Z(q)\le 2r/(10^r-1)\le4/99$.
* For $r=1$ and $s=2,3$, take $q=1/2$. The values of $Z$ are $2/3$ and $4/7$.
* For $r=1$ and $s\ge5$, take $q=1/4$. Then $Z(q)\le1/6$.

Every half-gap exceeds $0.0297$, whereas $b+0.01a<0.02785$. This proves the global claim.

## Four readings can exhaust the available information

For the rest of this section let $\delta=1/1000$ and require $y\le1/2$ at **every** temperature used. This means the conditional mean at the target frequency never exceeds one photon. A bound on the overall average alone is weaker. At a target of 5 GHz this ceiling is $T\le h\nu/(k_B\log 2)$, about 0.346 kelvin. The first four readings would be at 5, 10, 15 and 20 GHz.

**Theorem 2.** Over this smaller class, the minimax error using every positive integer harmonic is

$$R_\infty=0.003619635992026715\ldots.\tag{3}$$

The first four readings suffice. Dropping any one of them increases the error even with all remaining harmonics. An implementable rule, with error below $0.003619635993$ counting coefficient rounding and assuming exact arithmetic, clips $b+\sum_{j=1}^4 a_j z_j$ using the following values.

| Coefficient | Value |
|:---|---:|
| Constant | 0.00008534707865997 |
| First | 0.998451455537392 |
| Second | -1.015400478936117 |
| Third | -0.769415902051168 |
| Fourth | -0.751021076842072 |

### The extremal equations

Here $b$ and the $a_j$ are new constants. Write $E(y)=b+\sum a_j f_j(y)-y$. Take five support points $t_i$ in the order $0,u,v,w,1/2$ with signs $s_i$ alternating from positive. Seek $b$, four coefficients, a radius $r$, three interior points and five positive weights $l_i$. We solve fourteen equations with specified signs $\sigma=(1,-1,-1,-1)$ for the coefficients.

$$E(t_i)=s_i r,\qquad E'(u)=E'(v)=E'(w)=0,$$

$$\sum_i l_i=1,\qquad \sum_i s_i l_i=0,\qquad \sum_i s_i l_i f_j(t_i)=-\delta \sigma_j\quad(1\le j\le4).\tag{4}$$

The points are approximately $0,0.123267,0.302710,0.446441,0.5$. The existence check below locates one solution with the required signs and ordering. We need no general theorem asserting that an optimum has this form.

**Upper bound.** Multiply $r-E$ and $r+E$ by the positive common denominator $D=(1-y^4)(1+y+y^2)$. Their numerators have respective factors

$$y(1/2-y)(y-v)^2,\qquad (y-u)^2(y-w)^2$$

by (4) and the derivative constraints. Both remaining cubics have strictly positive Bernstein coefficients on $[0,1/2]$. Hence $|E|\le r$ and $r+\delta\sum |a_j|$ is an upper bound.

**Lower bound.** Place mass $2l_i$ on the positive sites for one source and $2l_i$ on the negative sites for another. Each is a probability law by (4). The first four means differ in magnitude by exactly $2\delta$. Half-differences for orders five through eight have magnitudes below $0.000868$, $0.000653$, $0.000443$ and $0.000280$, respectively. From order nine on, each mean lies in $[0,1/511]$, an interval shorter than $2\delta$.

The two laws therefore admit the very same reported means at **every** harmonic. Multiplying the residual equations by $s_i l_i$ and summing gives

$$-\sum_i s_i l_i t_i = r+\delta\sum_j |a_j|.$$

This is half the gap in their click probabilities, about 35.64989% and 36.37382%. The lower bound agrees with the upper bound. The equality of minimax errors concerns worst cases. A fifth reading can still help on individual data sets.

### Certification and challenges

The code `bounded.py` constructs a numerical approximation, then checks a contraction with 350-bit ball arithmetic. Let $F$ denote the system above, $c$ the center printed internally to 87 significant digits and $B$ an approximate inverse Jacobian. In the closed infinity-norm box of radius $10^{-48}$ about $c$, the checks give

$$\|B F(c)\|_\infty<10^{-70},\qquad \|I-B DF(x)\|_\infty<10^{-25}.$$

The map $x\mapsto x-BF(x)$ contracts this box into itself. The latter inequality implies $B$ is nonsingular, so the fixed point solves (4). The code encloses the quotient coefficients after division by the exact factors and verifies the Bernstein signs and inactive inequalities throughout that enclosure. It checks the radius, weight signs, ordering and cost as well.

A separate standard-library calculation in `quickcheck.py` uses exact rational arithmetic with the printed coefficients. It clears the full product of the four denominators and subdivides Bernstein coefficients until all pieces certify the error. For a strict lower certificate it rounds the two laws and adds a tiny dark component to both. This brackets (3) between $0.003619635992$ and $0.003619635993$ independently of the root solver. The same procedure brackets (2) for the pair $1,4$ at $\delta=0.001$ between $0.024580894980$ and $0.024580894981$.

To test necessity, we dropped one harmonic at a time. A linear program suggested alternative source pairs. Exact rational weights in `essential.csv` give half-gaps greater than $0.04255$, $0.00660$, $0.00403$ and $0.003668$ in order of the omitted frequency. All retained readings agree within twice the tolerance. The bound from order nine still applies. Every half-gap exceeds (3).

## Why percentage accuracy alone can fail

**Theorem 3.** Allow arbitrary temperatures as in Theorem 1. Replace the absolute errors by $|d_j|\le\eta m_j$ for any fixed $\eta>0$, with separate shifts allowed at every frequency. Even using all positive integer multiples, the minimax error is exactly $1/2$.

Choose a small probability $\lambda>0$, put $q=1-\lambda$ and choose $q<t<1$ sufficiently close to one. Both sources put mass $\lambda$ at $t$. The rest is dark for source A and at $q$ for B. For every $j\ge1$,

$$\frac{f_j(q)}{f_j(t)}=\frac{t^{-j}-1}{q^{-j}-1}\le\frac{t^{-1}-1}{q^{-1}-1}=\frac{f_1(q)}{f_1(t)}.$$

Indeed, the two geometric sums after factoring off $t^{-1}-1$ and $q^{-1}-1$ compare termwise. Choose $t$ so that $(1-\lambda)f_1(q)\le\eta\lambda f_1(t)$. Source A's exact readings are allowed for both sources. Their click probabilities differ by $(1-\lambda)^2$. Letting $\lambda$ tend to zero gives the lower bound. The constant estimate $1/2$ proves equality.

For example, take $\lambda=\eta=0.001$ and $t=1-1/(1+10^9)$. The click rates round to 0.1% and 99.9%. The extreme hot component is deliberate. A physical temperature or power bound can rule it out. Even for a single temperature with $y=0.99$, opposite 0.1% calibration shifts at the two frequencies can drive (2) down to 0.86409. If both gains instead share a single fractional shift $g$, the cancellation in (2) survives. Since $0\le I\le3/2$, the extra error is then at most $3a|g|/2$. This last estimate follows also from the monotonicity of $Z$ with $r=1,s=4$.

## What depends on the Riemann hypothesis

We now change the question. Suppose exact readings are available out to harmonic $N$. How quickly does a specific existing inversion formula converge? The minimax theorems above do not need a hypothesis about prime numbers.

Let $\mu$ be the Möbius function and $g(u)=1/(e^u-1)$. Let $B=\mathbb{E} X^{-4}$ be finite. At fixed $\nu$ this moment is proportional to the mean of $T^4$. It controls the average radiated power per unit area in an ideal blackbody model. Set

$$p_N=\left[\sum_{j\le N}\mu(j)m_j\right]_0^1,\qquad e_N=p_N-p.\tag{5}$$

Here $e_N$ denotes the error of (5). To see the inversion, observe that $f_j(y)=g(jX)=\sum_{k\ge1} y^{jk}$. Since $g(u)\ll u^{-4}$, we may average the full series absolutely. Grouping by $jk$ gives $p$ by the divisor sum identity for $\mu$. This is the classical modified Möbius inversion used in the blackbody literature. We only need one value of the Laplace transform of the inverse temperature law.

**Theorem 4.** Each of the following three estimates, required for every $\epsilon>0$, is equivalent to the ordinary Riemann hypothesis (RH).

1. Uniformly over laws with $B\le1$, the error satisfies $|e_N|=O_\epsilon(N^{-7/2+\epsilon})$.
2. The same rate holds on just the sequence of sources with $X=1/N$ of probability $\lambda_N=15/(16N^4-1)$ and $X=2$ otherwise.
3. For the single fixed law with density $5x^4$ on $0<x<1$, the error satisfies $|e_N|=O_\epsilon(N^{-9/2+\epsilon})$.

The estimates concern arbitrarily hot but increasingly rare trials. With a fixed positive lower bound on $X$, convergence is already exponential. These criteria say nothing about proving RH from any finite experiment.

### Upper bounds

The elementary absolute tail bound in (5) is $O(BN^{-3})$. Under RH, the [classical Littlewood estimate](https://arxiv.org/abs/0705.0723) gives

$$M(t)=\sum_{n\le t}\mu(n)=O_\epsilon(t^{1/2+\epsilon}).$$

Partial summation gives, for a fixed $x>0$,

$$\sum_{n>N}\mu(n)g(nx)=-M(N)g(Nx)-\int_N^\infty M(t)x g'(tx)\,dt.$$

Use $|g'(u)|\ll u^{-5}$ and the previous bound for $g$. Taking expectations gives the uniform estimate, since clipping does not increase error. The second family has $B=1$. Its true probability tends to $e^{-2}$, so clipping eventually has no effect by the elementary bound.

For the fixed law in part 3, $B=5$ and $p=120-325/e$. Its readings are

$$m_n=\frac{5}{n^5}\int_0^n\frac{u^4}{e^u-1}\,du=\frac{120\zeta(5)}{n^5}+O(e^{-n}/n).\tag{6}$$

This follows by expanding $g$ into exponentials and bounding the tail of the integral. Partial summation with $M$ now gives the third rate. The unconditional bound from (6) is $O(N^{-4})$.

### Recovering RH from the two-temperature family

For real $t>0$ put $R(t)=\sum_{n>t}\mu(n)g(n/t)$. On the second family, for all sufficiently large $N$,

$$e_N=-\lambda_N R(N)+O(e^{-2N}).$$

Thus the proposed error bound implies $R(N)=O_\epsilon(N^{1/2+\epsilon})$. Between successive integers the derivative is bounded for $t\ge1$, by comparison with $t^{-2}\sum_{n>t}n e^{-n/t}$. At integers the tail takes its right limit. This yields the same bound for real $t$.

For $\Re s>1$, interchange the sum and integral using absolute convergence and substitute $u=n/t$ to obtain

$$\int_0^\infty R(t)t^{-s-1}\,dt=\frac{H(s)}{\zeta(s)},\qquad H(s)=\int_1^\infty g(u)u^{s-1}\,du.\tag{7}$$

The part near zero is entire by exponential decay. Our bound on $R$ continues the integral to $\Re s>1/2$. To rule out cancellation, write $s=\sigma+i\tau$ and put $u=e^v$. The weight $e^{\sigma v}/(e^{e^v}-1)$ is strictly decreasing to zero on $[0,\infty)$ for $\sigma\le1$. For $\tau>0$ its integral against $\sin(\tau v)$ is positive by pairing each positive half-period with the following negative one. For $\tau<0$ use conjugation, and for real $s$ use positivity. Hence $H$ is nonzero on the required strip. There can be no zero of $\zeta$ to the right of the critical line. The functional equation gives RH.

### Recovering RH from a single source

Put $V(t)=t^5\sum_{n>t}\mu(n)n^{-5}$. Its derivative between successive integers is bounded since $V(t)=O(t)$. By (6) and eventual inactivity of clipping,

$$e_N=-120\zeta(5)N^{-5}V(N)+O(e^{-N}/N).$$

The proposed rate gives the same square-root bound up to $t^\epsilon$ for $V(t)$ as for $R(t)$. For $\Re s>1$ its transform is

$$\int_1^\infty V(t)t^{-s-1}\,dt=\frac{1/\zeta(5)-1/\zeta(s)}{s-5},\tag{8}$$

with a removable singularity at five. A zero in $\Re s>1/2$ would contradict holomorphy there. This proves the third equivalence.

### The exponents cannot be improved

Let $\rho=1/2+i\gamma$ be the first nontrivial zero of $\zeta$ above the real axis. Write $e_N^{(2)}$ and $e_N^{(3)}$ for the two examples. For **each** sign the following bounds hold without RH.

$$\limsup_{N\to\infty}\ \pm N^{7/2}e_N^{(2)}\ \ge\ \frac{15|H(\rho)|}{16|\zeta'(\rho)|}>0.0486856,$$

$$\limsup_{N\to\infty}\ \pm N^{9/2}e_N^{(3)}\ \ge\ \frac{120\zeta(5)}{|(\rho-5)\zeta'(\rho)|}>10.5759.\tag{9}$$

Here is the argument for both signs. Take $F$ to be either $R$ or $V$ with either sign and let $d$ be the residue at $\rho$ of its transform on $[1,\infty)$. Suppose $F(t)\le c\sqrt t$ eventually with $0<c<|d|$. The nonnegative tail of $c\sqrt t-F(t)$ has a Mellin transform with no real singularity to the right of one half by (7) or (8). We use the classical absence of real zeros of $\zeta$ in $(0,1)$, also immediate from the alternating series.

By Landau's argument this integral converges at every real $\sigma>1/2$. Indeed, after $t=e^v$ the transform is a Laplace integral of a nonnegative tail. If there were a larger real abscissa of convergence, analytic continuation through that point would allow a Taylor expansion from just to its right extending past it. The series in the direction of decreasing real argument has nonnegative integral coefficients. Monotone convergence would give a convergent integral beyond the abscissa, a contradiction.

The modulus at $\sigma+i\gamma$ is therefore at most the value at $\sigma$. Multiplying by $\sigma-1/2$ and taking the limit from the right gives $|d|\le c$, impossible. The bounded derivatives on the intervals between integers transfer both lower bounds to integer arguments. The preceding error formulas give (9). The code `inverse.py` checks the simple zero, derivative and constants with interval arithmetic. In (7) it integrates up to 120 and bounds the remaining modulus by $2e^{-120}$.

## Benchmarks, earlier work and scope

In the fixed example, the true click probability is about $0.43918161928$. The signed errors in (5) at $N=12,20,100$ are respectively about $+0.00003985$, $-0.00003726$ and $+0.00000004174$. The last sum uses 61 nonzero terms. An absolute error of 0.001 per reading can shift the unclipped sum by 0.061. More exact readings help asymptotically, while a naive extension to noisy inputs can be unstable. The archive includes interval computations to $N=200000$, independent quadrature of six individual means, the rational certificates and the calibration examples. These are model calculations.

[Chen's 1990 paper](https://doi.org/10.1103/PhysRevLett.64.1193) introduced the modified Möbius inverse formula in physics. [Konar, Bose and Paul](https://doi.org/10.1038/s41598-020-80195-3) discuss blackbody inversion for temperature distributions. [Goetz and collaborators](https://arxiv.org/abs/1609.07353) measured statistics of thermal microwave fields. [Brida and collaborators](https://arxiv.org/abs/quant-ph/0606201) used variable-efficiency click data to infer photon statistics. [Fiurášek](https://doi.org/10.1103/49wr-wgf7) studies bounds from multiplexed click measurements. Our data consist of means across harmonics, and a single ideal click probability is the target.

We propose the optimal frequency choices and error bounds for this measurement model, the impossibility result for percentage tolerances and the specific convergence tests. The fixed-law test reduces to a weighted version of a classical criterion. The two-temperature test also requires excluding zeros of the kernel in (7). An independent search for earlier formulations is still needed.

The [source statement in the release](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) contains [Mathlib's ordinary RH](https://github.com/leanprover-community/mathlib4/blob/v4.34.1/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L182-L186) as a conjunct. That is the only input we would take from it, for the improved rates. The derivations here are separate and have had internal checks only. The observation model still needs experimental testing.
