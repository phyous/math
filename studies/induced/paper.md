## Abstract

We prove an endpoint theorem for weighted convolutions. Take two or three complex integrable factors whose supports start at zero and a weight that is real analytic and nonzero at the origin. Then the support of the weighted convolution also starts at zero. Titchmarsh's theorem is the unweighted case. The theorem answers part of a question that Gerth et al. left open in 2013 for the measurement of ultrashort laser pulses. Suppose the response of the apparatus is known, symmetric and analytic, and that no two of its zeros are ordered strictly in both coordinates. Then the full complex signal determines the pulse up to its sign, also for responses that do not factor. A polynomial response shows that being nonzero almost everywhere is not enough. The result needs the complex signal, amplitude and phase. It says nothing about measurements of intensity alone. As a second application we prove an edge identity for gravitational waves induced by Gaussian scalar fluctuations during radiation domination. If the inputs reach up to $b$ and differ up to $a$, the outputs differ up to exactly $a+b$, so the upper octave determines the input. Balfagon [9] announced uniqueness from one octave, checked the same edge law numerically and warned about weak stability on 28 December 2026, before this draft. We claim only the proof given here and an explicit family of smooth inputs that stay apart while their upper-octave outputs approach one another faster than every inverse power of the oscillation count.

## What is known and what is new

For ordinary convolution, Titchmarsh's theorem says that the first point of the support of $f*h$ is the sum of the first points of the supports of $f$ and $h$. It gives uniqueness up to sign when a function is recovered from its autoconvolution, because two solutions $X,Y$ satisfy $(X-Y)*(X+Y)=0$. With a weight inside the integral the Laplace transform no longer factors and the argument breaks down.

We use a weight in two places. The first is the measurement of an ultrashort laser pulse, where the weight is the response of the apparatus. Gerth et al. [7, after Theorem 4.2] write that it “seems to be an open problem” under which conditions on a nonconstant kernel the twofold solution survives. Our corollary gives a sufficient condition and the example after it shows that a natural weaker condition fails. A full characterization remains open.

The second is the production of gravitational waves by early density fluctuations, where the weight is the radiation-era transfer function. Here the headline is not ours. Balfagon [9] deposited the code for a manuscript titled “One-octave uniqueness and edge-dependent stability for scalar-induced gravitational waves” on 28 December 2026. It uses the same radiation-era kernel for Gaussian fluctuations. Its script verify.py takes inputs with upper edges 0.6 and 1 and finds a gap that closes as the fourth power of the distance to 1.6. Our edge control below uses the same edges and gives the same constant once the normalizations are matched. His archive also plots several stability rates, one of them only logarithmic, and reconstructs spectra from noisy synthetic data. A search of arXiv and Zenodo on 31 December 2026 found no public copy of the manuscript, so we cannot compare theorems or proofs. We claim no priority for one-octave uniqueness or for the instability warning. What we add on this side is a written proof of the edge identity for bounded measurable inputs and the explicit family in the last section.

## A convolution endpoint lemma with analytic weight

The unweighted Titchmarsh convolution theorem [5] and unweighted autoconvolution results [6] are important precedents. We prove the following form for **complex** factors.

**Lemma.** Let $m=2$ or $3$. Each $f_i$ is complex integrable on a bounded nonnegative interval, with zero in its essential support. Let $W$ be real analytic in the $m$ variables near the origin, possibly complex-valued, with $W(0)\ne0$. The density obtained by pushing forward
$W(x)\prod_i f_i(x_i)\,dx$
under $x\mapsto\sum_i x_i$ has zero in its support.

**Proof.** Suppose the output vanishes on an initial interval. Write $W(x)=\sum_\alpha w_\alpha x^\alpha$. Choose $L>0$ so small that the series is absolutely convergent at radius $eL$, where $e$ denotes the base of the natural logarithm, and
$\sum_{|\alpha|>0}|w_\alpha|L^{|\alpha|}<|w_0|/4$.
Restrict the factors to $[0,L]$, then normalize their $L^1$ norms to one. This preserves vanishing below some $\delta>0$, since only small coordinates contribute to small sums.

For $F_i(z)=\int_0^L e^{-zx} f_i(x)dx$ we need common complex points with sufficiently slow relative variation of **every** transform. Fix
$0<\eta<\min(L/12000,\delta/2000)$.
There are arbitrarily large integers $R$ for which
$$
\left|\prod_i F_i(R)\right|\ge e^{-\eta R}.
$$
Indeed the product is the transform of the unweighted convolution, whose support starts at zero by [5]. If this lower bound failed eventually, transporting that convolution by $x\mapsto e^{-x}$ would give a measure $\rho$ with moments bounded eventually by $e^{-\eta n}$. Its Cauchy transform $\int(z-u)^{-1}d\rho(u)$ would extend by its Laurent series through $(e^{-\eta},\infty)$. The identity theorem identifies the same Laurent continuation on both half-planes in the region $|z|>e^{-\eta}$. Testing locally on $(e^{-\eta},\infty)$ forces $\rho$ to vanish there, since the difference of the transforms at heights $-\epsilon$ and $+\epsilon$ divided by $2\pi i$ is convolution with the Poisson kernel and tends weakly to $\rho$. This contradicts support at one. As $|F_i|\le1$ in the right half-plane, each factor separately meets the lower bound at these $R$.

Put $A_i(w)=F_i(R(1+w))$ on the unit disk. For each zero $a$ with $|a|\le3/4$, counting multiplicities, divide out the Blaschke factor $(w-a)/(1-\bar a w)$. The quotient $B_i$ has modulus at most one by the maximum principle and has no zeros in $|w|<3/4$. The number of removed zeros per factor is at most $\eta R/\log(4/3)<4\eta R$ by evaluation at zero. Let $N\le12\eta R$ count all removed zeros. On $|w|\le1/2$ the nonnegative harmonic function $-\log|B_i|$ is at most $5\eta R$ by Harnack's inequality. Its gradient has magnitude at most $200\eta R$, for instance by the Poisson formula on disks of radius $1/8$ about such points, which bounds the gradient by twice the center value divided by the radius.

Choose $|w_*|\le1/4$ with
$$
\sum_a |w_*-a|^{-1}\le32N .
$$
This follows by averaging on the disk, since the integral of inverse distance to each removed zero there is at most $2\pi$. Write $Z=R(1+w_*)$. The negative log modulus of each removed factor at $w_*$ is at most $2/|w_*-a|$. Including the quotients gives
$$
\left|\prod_i F_i(Z)\right|\ge e^{-1000\eta R}.
$$

For $|w-w_*|\le1/4$ the ratio of a removed factor's modulus to its modulus at $w_*$ is bounded above by
$\exp((|w_*-a|^{-1}+2)|w-w_*|)$,
using the triangle inequality on the numerator and the log derivative of the denominator. Combining all such estimates and the harmonic gradient bound yields

$$
|F_i(z)|\le |F_i(Z)|e^{1000\eta |z-Z|}\qquad (|z-Z|\le R/4).
$$

For $1\le j\le\lfloor2000\eta R\rfloor$ apply Cauchy's derivative estimate on the circle of radius $j/(10000\eta)$. Since $j!\le j^j$ we obtain
$$
|F_i^{(j)}(Z)|\le(12000\eta)^j |F_i(Z)| .
$$

In the weighted transform at $Z$, integrate the Taylor polynomial through total degree $\lfloor2000\eta R\rfloor$. Its nonconstant terms together have magnitude at most
$|w_0|\,|\prod_i F_i(Z)|/4$
by the derivative estimate and choice of $L,\eta$. The tail contributes $O(e^{-2000\eta R})$ by absolute convergence at radius $eL$ and normalization. Thus the constant term survives, giving magnitude at least $|w_0|e^{-1000\eta R}/2$ for large $R$. Initial vanishing below $\delta$ would give $O(e^{-3R\delta/4})$ since $\operatorname{Re} Z\ge 3R/4$. This is impossible. $\square$

## A nonconstant kernel in laser pulse measurement

Gerth et al. [7, after Theorem 4.2] ask which nonconstant kernels still allow only the global sign ambiguity for complex autoconvolution. Anzengruber et al. [8, Proposition 5] settle product kernels $W(x,y)=\kappa(x)\kappa(y)$ generated by a continuous function $\kappa$ with full support. The lemma supplies a condition allowing nonseparable kernels.

For an unknown complex pulse spectrum $X\in L^2[0,1]$ extended by zero, observe the full complex output
$$
A_W(X)(t)=\int W(x,t-x)X(x)X(t-x)\,dx,\quad 0\le t\le2 ,
$$
with $W$ symmetric and real analytic on a neighborhood of $[0,1]^2$. In [8] the kernel notation is $k(t,x)=W(x,t-x)$.

**Corollary.** If the zero set of $W$ contains no two points $(a,b),(c,d)$ with $a<c$ and $b<d$, then $A_W(X)=A_W(Y)$ implies $Y=X$ or $Y=-X$.

Indeed the output difference uses factors $X-Y$ and $X+Y$ by symmetry. If both are nonzero their support intervals have strictly distinct lower and upper endpoints in each coordinate. By the condition, $W$ is nonzero at either the pair of lower endpoints or the pair of upper endpoints. Translating, and reflecting both variables for upper endpoints, the lemma prohibits an identically zero difference. This applies for example to $W=e^{i\lambda xy}\sin(\lambda xy)/(\lambda xy)$ with $0<\lambda<2\pi$, filling in the value at zero. Even a zero curve $xy=\pi/\lambda$ is allowed.

Merely requiring a nonzero analytic kernel almost everywhere fails. Let
$$
J=(x-y)x(1-x)y(1-y),\quad
W=(\partial_x-\partial_y)J,\quad X(x)=1+ix,\quad Y(x)=1-ix .
$$
This $W$ is a nonzero symmetric polynomial. Along each line $x+y=t$, $W$ is the derivative of $J(x,t-x)$ and the latter vanishes at both segment ends. The two input products differ by the constant $2it$ on that segment. Their outputs coincide, and even the input magnitudes coincide. The common output in $0<t<2$ is strictly negative, since integration by parts gives
$-\int(x-y)^2 x(1-x)y(1-y)\,dx$ along the segment. Both the corollary and this example concern complex data. The amplitude and the phase of $A_W(X)$ must be known at every $t$. If only the magnitude or intensity of the output is recorded, neither statement applies. This is a real restriction. In the experiments behind [8, §1.1] the amplitude of the output was not measured reliably enough to be used.

## Gravitational waves from scalar fluctuations

Fluctuations in the density of the early universe can generate gravitational waves at second order. The rest of the paper applies the lemma to this process. Recent work uses a measured or simulated gravitational-wave background to reconstruct the fluctuations that produced it [1–3]. Appendix B of the LISA study [2] demonstrates why power can move between adjacent bins when only the low-frequency tail is observable. That result concerns limited frequency coverage and sensitivity. Here we study the complementary regime of exact access to the upper end, with the radiation history fixed.

Take bounded, measurable, nonnegative spectra $P,Q$ with support in a compact subinterval of $(0,\infty)$. Equality and support are understood up to measure zero. A sharp cutoff is allowed, but no finite-order edge behavior is assumed. We use the radiation-era, Gaussian, oscillation-averaged kernel of [1, equations 2.5–2.7] at sound speed $1/\sqrt3$, also expressed through the transfer function of [4, equation 26]. Suppress known common redshift and normalization factors. With $u=p/k$, $v=q/k$, set

$$
Y=\frac{u^2+v^2-3}{2uv},\qquad
G=\frac{4v^2-(1+v^2-u^2)^2}{4u^2v^2},
$$
$$
K(k,p,q)=\frac{3Y^2G^2}{k^2}
\left[
\left(1-\frac{Y}{2}\log\left|\frac{1+Y}{1-Y}\right|\right)^2+
\frac{\pi^2Y^2}{4}\mathbf{1}_{u+v>\sqrt3}
\right].
$$

The output is
$$
\Omega_P(k)=\iint_{|p-q|<k<p+q} K(k,p,q)P(p)P(q)\,dp\,dq.
$$

The logarithmic resonance is locally integrable in this setting. Our support proof works entirely in a corner away from resonance.

## The edge identity

For a nonzero integrable function let $b(f)$ be the essential upper endpoint of its support. Put $a=b(P-Q)$ and $b=b(P+Q)$.

**Theorem.** If $P\ne Q$ then
$$
b(\Omega_P-\Omega_Q)=a+b.
$$
The consequence that the upper octave fixes the input was announced by Balfagon [9]. In particular, comparison with zero gives $b(\Omega_P)=2b(P)$. If $b$ is known, equality of the outputs on $(b+t,2b)$ is equivalent to equality of the inputs above $t$, for $0\le t<b$. A nonzero spectrum therefore fixes its own cutoff through the output edge if the latter is observed.

The geometric factor is symmetric because
$$
4v^2-(1+v^2-u^2)^2=((u+v)^2-1)(1-(u-v)^2).
$$
By symmetry, $\Omega_P-\Omega_Q$ equals the same integral with product $f(p)h(q)$, where $f=P-Q$ and $h=P+Q$. This immediately gives the upper bound. For $k$ approaching $a+b$ from below, only $p$ near $a$ and $q$ near $b$ contribute. The lower triangle inequality is automatic there. At this corner $u+v=1$ with $u,v>0$, so $Y=-(1+uv)/(uv)<-1$. Writing $r=-1/Y$, the log bracket before squaring is $1-\operatorname{arctanh}(r)/r<0$. It follows that

$$
K(k,p,q)=(p+q-k)^2 H(k,p,q)
$$

near the corner with $H$ real analytic and strictly positive there. Set
$x=a-p$, $y=b-q$, $t=a+b-k$ and $w=t-x-y$. The local difference is the density at $t=x+y+w$ of the product

$$
f(a-x)\,dx\,h(b-y)\,dy\,w^2\,dw
$$

weighted by $W(x,y,w)=H(a+b-x-y-w,a-x,b-y)$, on the nonnegative octant. Each unweighted factor starts at zero in support. Only the first may change sign. The lemma with $m=3$ shows that cancellation cannot remove any initial interval of output. This proves the theorem.

## Instability, validation and limits

Uniqueness on the upper octave can coexist with arbitrarily poor resolution. A warning about stability is already in [9], in its title and in the rates plotted by rates.py. The following smooth family makes it concrete. Normalize $b=1$. Let $S$ be a smooth positive bump on $(0.1,1)$ vanishing to infinite order at the endpoints and zero elsewhere. Let $d$ be a similar bump on $(0.24,0.55)$ bounded by one and put

$$
P_n^\pm(p)=S(p)\left[1\pm0.8\,d(p)
\sin(2\pi n(p-0.24)/0.31)\right].
$$

The integrated absolute input difference tends to $(3.2/\pi)\int S d>0$ by periodic averaging. On the upper octave $1\le k\le2$, the difference of outputs pairs that oscillatory term with $2S(q)$. The relevant $p+q\le1.55$ avoids the logarithmic resonance. For fixed $p$ in the perturbation band integrate over $q$ from $k-p$ upward with $S$ extended by zero. The inner integral is smooth in $p$ with derivatives of each fixed order bounded uniformly in $k$. To see this, set $q=k-p+w$ and integrate over fixed $0\le w\le0.55$. Throughout this range $q\ge0.45$, $u+v\le1.55$, and smooth continuation through the triangle edge is allowed. Repeated integration by parts in $p$ now gives
$\|\Omega_{P_n^+}-\Omega_{P_n^-}\|_{\infty,[1,2]}=O_j(n^{-j})$
for every integer $j>0$. Thus even measurements at every frequency in the band with arbitrarily small but nonzero amplitude uncertainty cannot uniformly recover the input in integrated absolute error.

The replay checks this construction at 11 wavenumbers and two quadrature resolutions. The integrated input differences at 2, 8 and 96 oscillations were 0.1092, 0.1074 and 0.1072. The corresponding largest sampled output gaps were $1.58\times10^{-4}$, $2.12\times10^{-5}$ and $4.16\times10^{-10}$. Amplitudes are dimensionless test normalizations.

For an edge control with the same edges as the test in [9], take $Q=1$ on $[0.1,1]$ and zero outside, and set $P=Q+\mathbf{1}_{[0.35,0.6]}$. The output difference ends at 1.6. Writing $k=1.6-t$, the two factors at the corner are one and two. Since the integral of $(t-x-y)^2$ on the positive triangle $x+y\le t$ is $t^4/12$, the gap is asymptotic to $H(1.6,0.6,1)t^4/6$. Direct subtraction of two separately integrated spectra and integration of the clipped corner agree to within $2\times10^{-13}$ in five checks. At $t=10^{-4}$ the ratio to the leading approximation is 1.000169. The leading constant is $H(1.6,0.6,1)/6=0.0232535$. The archive [9] prints 0.2790422 for twelve times the same quantity. The optical test separately verifies 39 identical output slices for the polynomial counterexample and a nonzero difference for the sinc kernel at $\lambda=1.5\pi$.

Lean checks the kernel factorization, endpoint substitutions, product cancellation and optical symmetries. The complex-analysis lemma is a paper proof. The result assumes a compactly supported input, a fixed transfer function and ideal upper-end data. It does not resolve foregrounds, unknown expansion history, non-Gaussian additional terms, or the infrared-only observational ambiguity in [2].

## References

1. A. Ghaleb, A. Malhotra, G. Tasinato and I. Zavala, [Bayesian reconstruction of primordial perturbations from induced gravitational waves](https://arxiv.org/abs/2505.22534), section 2.
2. J. El Gammal et al. for the LISA Cosmology Working Group, [Reconstructing Primordial Curvature Perturbations via Scalar-Induced Gravitational Waves with LISA](https://arxiv.org/abs/2501.11320), sections 4.2 and 4.4, Appendix B and Figure 29.
3. Z. Yi, Z.-Q. You and Y. Wu, [Model-independent reconstruction of the primordial curvature power spectrum from PTA data](https://arxiv.org/abs/2308.05632).
4. K. Kohri and T. Terada, [Semianalytic Calculation of Gravitational Wave Spectrum Nonlinearly Induced from Primordial Curvature Perturbations](https://arxiv.org/abs/1804.08577), equation 26 and the monochromatic cutoff.
5. T. Ransford, [A short complex-variable proof of the Titchmarsh convolution theorem](https://arxiv.org/abs/2011.05420), Theorem 1.1.
6. B. Hofmann, F. Werner and Y. Deng, [On uniqueness and ill-posedness for the deautoconvolution problem in the multi-dimensional case](https://arxiv.org/abs/2212.06534).
7. D. Gerth et al., [Regularization of an autoconvolution problem in ultrashort laser pulse characterization](https://arxiv.org/abs/1301.6061), section 4.
8. S. W. Anzengruber et al., [Variational regularization of complex deautoconvolution and phase retrieval in ultrashort laser pulse characterization](https://arxiv.org/abs/1508.00701), equations 6–9 and Proposition 5.
9. C. Balfagon, [Reproducibility code for “One-octave uniqueness and edge-dependent stability for scalar-induced gravitational waves”](https://doi.org/10.5281/zenodo.25728658), Zenodo, 28 December 2026, README.md, verify.py and rates.py.
