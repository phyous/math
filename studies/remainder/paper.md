## Abstract

We give a counterexample to Feng Qi's Conjecture 12.1 on logarithmic complete monotonicity of normalized remainders. At polygamma order $k=100$, truncation $m=0$ and argument $x=100$, the 34th derivative of the negative logarithm has the wrong sign. Two integer enclosures certify the same gap. The failure extends to every fixed truncation order for all sufficiently large $k$. The proof tests a four-by-four matrix of values of the logarithmic derivative in the right half-plane. It also decides the limiting case discussed in Remark 12.5. At zero truncation an independent inverse-transform argument proves failure for every $k\ge32$. The obstruction comes from combining modes that individually pass the test.

## A shape question beyond the first few derivatives

A positive decreasing function is completely monotone if its derivatives alternate in sign at **all** orders, starting with a nonnegative function. By the Bernstein theorem this is equivalent to a Laplace transform of a positive measure. The distinction matters when replacing an error term by a positive mixture of decaying exponentials. Agreement through any short list of derivatives leaves that representation undecided.

In [Qi, §12](https://arxiv.org/abs/2612.47060v1), Conjecture 12.1 proposes complete monotonicity of $-\log T_{k,m}$ on $(0,\infty)$ for the positive normalized remainders of the logarithm of the gamma function, the digamma function and its successive derivatives. Here $k=-1,0,1,\ldots$ indexes these functions and $m\ge0$ is the number of Bernoulli correction terms taken. As in equations (1.3) and (3.3) of that paper put
$$
 a=2m+k+2,\qquad r=2m+2,\qquad p_j=\frac{j^{-r}}{\zeta(r)},\quad j\ge1.
$$
For a gamma variable $G_a$ with density $u^{a-1}e^{-u}/\Gamma(a)$ on $u>0$, the precise quantity is
$$
 T_{k,m}(x)=\sum_{j=1}^\infty p_j
    \mathbb E\frac{(2\pi j x)^2}{(2\pi j x)^2+G_a^2}. \tag{1}
$$
This also fixes the convention for the truncation. The individual terms after division by their weights have completely monotone negative logarithms by Qi's Proposition 12.4. The result below concerns their mixture. It leaves intact the proved cases $m=0$, $k=-1,0,1$, the first two derivative inequalities, and the different statement about logarithmic complete monotonicity in the variable $x^{-2}$.

**Theorem.** For every integer $m\ge0$, $-\log T_{k,m}$ fails to be completely monotone for all sufficiently large integers $k$. A sufficient, deliberately loose condition is
$$
 \sqrt a\ \ge\ 200/\epsilon^2,\qquad
 \epsilon=2^{-(r+1)}/128 .
$$
The failure also holds for the pointwise limit after scaling $x=az/(2\pi)$ with $m$ fixed. At much smaller finite indices a specific violation is
$$
 0.024<\frac{100^{34}}{33!}
   \left.\frac{d^{34}}{dx^{34}}\log T_{100,0}(x)\right|_{x=100}
 <0.025 . \tag{2}
$$
The sign required for this even derivative of $\log T$ is nonpositive. In particular (2) alone refutes the universal claim.

## Four frequencies suffice

Set $V=G_a/(aJ)$ with $J$ independent and distributed by the weights $p_j$. Then
$$
 F(z)=T_{k,m}(az/(2\pi))
      =\mathbb E\frac{z^2}{z^2+V^2}=\frac z2 H(z),\qquad
 H(z)=\mathbb E\left(\frac1{z-iV}+\frac1{z+iV}\right).
$$
On $\operatorname{Re}z>0$ both resolvents have positive real part. They and their derivatives are bounded locally uniformly in $V$. Thus $H$ has no zero here and
$$
 D(z)=F'(z)/F(z)=1/z+H'(z)/H(z)
$$
is analytic. If $-\log F$ were completely monotone then so would be $D$ on the positive real axis. By [Bernstein's theorem, Theorem 1.4](https://doi.org/10.1515/9783110269338), $D$ would be the Laplace transform of a positive measure. Analytic continuation gives the same representation throughout the open half-plane. Consequently for real frequencies $u_1,\dots,u_b$ the matrix with entries $\epsilon D(\epsilon+i(u_j-u_\ell))$ would be positive semidefinite for every $\epsilon>0$. Its quadratic forms integrate squared absolute values of exponential sums against $\epsilon e^{-\epsilon t}$ times that measure.

First replace $V$ by $1/J$ and use a subscript $\infty$. This gives the limit at fixed $m$ since $G_a/a$ has mean one and variance $1/a$. At every positive real $x$,
$$
 0\le xD(x)\le 2
$$
for both models, by differentiating the individual fractions in $F$. At $i$ and $i/2$, $H_\infty$ has isolated simple poles. Hence $\epsilon D_\infty(\epsilon+i\omega)\to-1$ for $\omega=1,1/2$. At $3i/2$ there is no pole or zero, since all denominators have positive imaginary part and the series converges locally uniformly there. The corresponding limit is zero.

Take $u=(0,1/2,1,3/2)$. The sum of all entries of the test matrix has upper limit at most $8-2(3+2)=-2$ as $\epsilon$ tends to zero. The vector of ones contradicts positive semidefiniteness. This disproves the proposed behavior of the limiting normalized Bernoulli remainder. It also proves eventual failure at each fixed truncation. Indeed first fix $\epsilon$ giving a strict negative sum in the limit. Then $H,H'$ converge at these finitely many points by bounded continuity in $V$, so the sum remains negative.

### A quantitative version

Write $w=2^{-(r+1)}$, so $p_1,p_2\ge w$ since $\zeta(r)<2$. Take $\epsilon=w/128\le1/1024$. On the vertical line at $\epsilon$,
$$
 |H-H_\infty|\le 2/(\epsilon^2\sqrt a),\qquad
 |H'-H'_\infty|\le 4/(\epsilon^3\sqrt a).
$$
Indeed $\mathbb E|V-1/J|\le1/\sqrt a$, and the bounds follow by differentiating the resolvents with respect to the displaced frequency. Under the theorem's sufficient condition these errors are at most $1/100$ and $1/(50\epsilon)$ respectively.

At $z=\epsilon+i/j$ for $j=1,2$, the other frequencies are at distance at least $1/6$. After subtracting the resonant term they contribute at most 12 to $|H_\infty|$ and 72 to $|H'_\infty|$. Therefore
$$
 |\epsilon H-p_j|\le 12.01\epsilon,\qquad
 |\epsilon^2 H'+p_j|\le72\epsilon^2+0.02\epsilon.
$$
Using $p_j\ge128\epsilon$ yields
$$
 |\epsilon D+1|\le 2\epsilon+
 \frac{12.03+72\epsilon}{128-12.01}<1/8.
$$
At $z=\epsilon+3i/2$ every imaginary denominator component of the limiting resolvents in $H_\infty$ lies between $1/2$ and $5/2$. The imaginary parts of the reciprocals have common sign and magnitude at least $0.39$. Thus $|H|\ge0.78-0.01$ and $|H'|\le 8+1/(50\epsilon)$. This gives $|\epsilon D|<1/8$. The entry sum is at most $8+10(-7/8)+2/8=-1/2$. The proof uses neither an assumed sign for the boundary phase nor an interchange of high-order derivatives and limits.

## A real derivative at finite indices

For $k\ge1$ the polygamma series and the two leading terms subtracted in Qi's (1.7) give, at $m=0$,
$$
 \frac{R_{k,0}(x)}{k!}=
 \sum_{j=0}^\infty (x+j)^{-k-1}-\frac{x^{-k}}k-\frac{x^{-k-1}}2 .
$$
The normalization in (1.8) multiplies this by a positive constant times $x^{k+2}$. The constant is immaterial for logarithmic derivatives. See also the [NIST Digital Library of Mathematical Functions, 5.15](https://dlmf.nist.gov/5.15) for the polygamma notation.

Fix $X=100$ and $k=100$. In $A(s)=X^{k+1}R_{k,0}(X(1-s))/k!$, the coefficient of $s^n$ is
$$
 A_n=\binom{k+n}{n}\left[\frac12+\sum_{j=1}^\infty
   \left(\frac X{X+j}\right)^{k+n+1}\right]
   -\frac Xk\binom{k+n-1}{n}.
$$
This uses absolute convergence near zero. For $n\ge1$ let $B_n=n[s^n]\log A(s)$. The identity $A'=A(\log A)'$ gives
$$
 B_n=\frac{n A_n-\sum_{j=1}^{n-1}B_j A_{n-j}}{A_0}.
$$
We have $A_0>0$ by (1). Incorporating $(1-s)^{k+2}$, define
$$
 d_n=B_n-(k+2)=\frac{(-X)^n}{(n-1)!}(\log T_{k,0})^{(n)}(X).
$$
Complete monotonicity of the negative logarithm requires $d_n\le0$. The first 32 scaled coefficients are negative for this input. The next two are positive. The following integer bounds come from the companion calculation.

| $n$ | Lower bound on $10^9 d_n$ | Upper bound |
|---:|---:|---:|
| 32 | $-31087328$ | $-31087327$ |
| 33 | $9532120$ | $9532121$ |
| 34 | $24256935$ | $24256936$ |

For reproducibility, truncate the inner sum at $J_0$ and round each summand down in units of $10^{-b}$. The upper endpoint adds $J_0$ such units and the decreasing-integrand tail bound
$$
 X^{k+n+1}/[(k+n)(X+J_0)^{k+n}],
$$
rounded up. Apply the coefficient recursion with interval products, outward rounding and a positive denominator. The pairs $(J_0,b)=(5000,200),(8000,230)$ give the same displayed bounds. These two runs check sensitivity to truncation and precision with the same algorithm. They prove (2) independently of the four-frequency argument.

## A uniform certificate starting at order 32

An independent derivation also brings down the threshold for $m=0$. With $F,V$ as in the four-frequency proof, $1-F(z)$ is the Laplace transform of $g(t)=\mathbb E[V\sin(tV)]$ for positive $z$. Here $|g|\le\mathbb E V\le1$. For $z>1$ expanding the logarithm shows that $-\log F(z)$ is the Laplace transform of
$$
 K(t)=\sum_{\ell\ge1}\frac{g^{*\ell}(t)}{\ell}.
$$
The convolution power has absolute value at most $t^{\ell-1}/(\ell-1)!$. Thus $K$ is continuous and of exponential order. A negative value precludes complete monotonicity, by uniqueness of Laplace transforms of finite measures after weighting by $e^{-2t}$.

Set $T=69/(4\pi)$ and $a=k+2\ge34$. We show $T K(T)<-0.001$ throughout this half-line. Put
$$
 b_i=T^{2i}\mathbb E V^{2i}
 =T^{2i}\frac{(a)_{2i}}{a^{2i}}\frac{\zeta(2+2i)}{\zeta(2)},
 \qquad
 c_i=b_i-\sum_{j=1}^{i-1}\frac ji c_j b_{i-j},
$$
where $(a)_d$ is the rising factorial. Then
$$
 T K(T)=\sum_{i\ge1}\frac{(-1)^{i+1}c_i}{(2i-1)!}.
$$
Indeed $\sin(tV)$ can be expanded under expectation on this interval since $T<a$. Convolving the functions $t^{h-1}/(h-1)!$ adds their indices $h$. The weights $1/\ell$ and signs in the resulting sum over compositions give the coefficients $c_i$ of the formal series $\log(1+\sum_{i\ge1} b_i X^i)$, with the displayed overall sign. Absolute rearrangement follows from the next bound.

For degree $i$, every composition contributes at most $T^{2i}(a)_{2i}/[a^{2i}(2i-1)!]$ in magnitude, because products of rising factorials are at most the rising factorial of the combined length. There are $2^{i-1}$ compositions. An upper bound on their sum in absolute value is
$$
 u_i=\frac{2^i(20/3)^{2i}(34)_{2i}}{34^{2i}(2i-1)!}.
$$
For $i\ge33$ the ratio of successive bounds is at most
$$
 R_0=2(20/3)^2(1+1/34)(1/66+1/34)^2<1 .
$$
The tail is bounded by $u_{33}/(1-R_0)<3\cdot10^{-9}$.

The partial sum through term 32 is a polynomial of degree at most 63 in $y=34/a$, since each factor $(a)_{2i}/a^{2i}$ is a polynomial of degree $2i-1$ in $y$. Euler's formula for even zeta values cancels the powers of $\pi$. If $p_h^*$ are its rational monomial coefficients, its coefficients in the Bernstein basis of degree 63 are
$$
 \beta_j=\sum_{h=0}^j p_h^*\binom jh/\binom{63}h .
$$
The basis functions are nonnegative and sum to one on $[0,1]$. The accompanying rational computation gives $\max_j\beta_j<-0.01789$. Including the absolute tail proves the claim. We do not assert that 32 is the first failing order or that the sufficient condition for general $m$ is close to optimal.

## Reproduction

Run the two companion programs with standard Python. The first checks the explicit derivatives, the second the inverse-transform obstruction and Bernstein certificate. The general asymptotic obstruction needs neither numerical calculation. A counterexample to the conjecture does not invalidate the monotonicity and error bounds proved in the source.
