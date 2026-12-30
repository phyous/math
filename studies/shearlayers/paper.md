## Abstract

Shear waves can split into two pulses as they traverse each anisotropic layer. We ask whether one two-component recording determines the order, delay and axes of arbitrarily many ideal layers when the source pulse is unknown. If the layers have total delay at most $N$ clock ticks on a known grid, any $N$ distinct positive frequencies below the grid Nyquist frequency suffice. For every choice of $N-1$ frequencies fixed in advance, two reduced stacks can agree at every chosen frequency and give orthogonal lines at some other frequency. We give an exact full-band misfit identity and a separate finite bound for arbitrary positive delays. These guarantees require lossless layers, known incident polarization and exact complex data. They address ordering of effective splitters, leaving physical depths, source shape and practical uncertainty open.

## Seismological question

An initially linearly polarized wave can emerge with an early fast component and a delayed slow component. Analyzing only an average fast direction can hide the order of layers [1,2]. Menke and Levin [3] proposed cross-convolving predicted and observed horizontal components to cancel unknown source shape. Their tests estimate one- and two-layer models and discuss the difficulty of establishing extra layers in real data. Hudson, Asplet and Walker [4] developed automated analysis. The direct multilayer grid-search routine in SWSPy 1.0.2 [5] specifies a two-layer implementation. Our question is narrower than a field inversion. With exact samples, what is the maximum ambiguity in an ideal, unaveraged splitting waveform?

Take a known real unit incident vector $v$, understood up to sign. Number layers in travel order. Let $P_j$ be the real orthogonal rank-one projector onto the fast line, $Q_j=I-P_j$ and $\delta_j>0$ the differential delay. Absorb common travel times into the unknown complex scalar $s(\omega)$. The model is

$$
y(\omega)=s(\omega)u(\omega),\qquad
u=J_m\cdots J_1 v,\qquad
J_j=P_j+e^{-i\omega\delta_j}Q_j .
$$

At each sampled angular frequency $s\ne0$. Because the factors are unitary for real $\omega$, $u$ has unit norm there. Only its complex line is known. The source may vary arbitrarily from one sampled frequency to the next. We exclude attenuation differences, conversion, reflections, extra multipaths and frequency-dependent axes.

We call a stack reduced when neighboring fast lines are neither parallel nor perpendicular, and $v$ is on neither axis of the first layer. The empty stack is allowed. These restrictions remove exact equivalences. A first layer aligned with $v$ changes only the common scalar. Consecutive parallel layers combine by adding delays. Crossed neighbors subtract delays up to an overall phase and a possible exchange of fast axes. Equal crossed delays cancel.

## Identification from a continuum

First suppose two reduced stacks give the same lines on an open interval. The determinant of the two model columns is entire and vanishes throughout the complex plane. The columns never vanish at a finite complex frequency since every $J_j$ is invertible there.

Evaluate the two lines at $\omega=-ir$ and let $r\to+\infty$. The vector $u(-ir)$ tends to $P_m\cdots P_1v$. For nonempty stacks this is a nonzero vector on the final fast line by reduction. Write $f,g$ for unit fast and slow vectors of that final layer and $w$ for the output before it. Then

$$
\frac{g^Tu(-ir)}{f^Tu(-ir)}
=e^{-r\delta_m}\frac{g^T w(-ir)}{f^T w(-ir)} .
$$

The fraction on the right tends to a finite nonzero constant, also for $m=1$. Thus the limit line determines the final fast line and minus the limiting log magnitude of the left-hand ratio divided by $r$ determines the final delay. A nonempty reduced stack cannot have constant line because this ratio tends to zero yet is eventually nonzero. Apply $J_m^{-1}$ to both lines and repeat. This proves uniqueness including the number of layers. The limit is a mathematical argument, not an instruction to extrapolate noisy observations.

Product factorization of known matrices of Laurent polynomials has an extensive history. In particular Haah [6, Theorem 2] gives unique primitive factors for a class of full unitary matrix functions. Here there is just one observed column modulo an arbitrary scalar. The exponential limit works for unequal, incommensurate delays.

## Exact sampling guarantees

**Grid theorem.** Suppose $\delta_j=d_j\tau$ for positive integers $d_j$, with $\sum d_j\leq N$. Any $N$ distinct frequencies in $0<\omega\tau<\pi$ identify every reduced stack.

Indeed, writing $z=e^{-i\omega\tau}$ gives real polynomial columns of degree at most $N$. The determinant $D(z)$ of two model columns has degree at most $2N$. Agreement of observed lines supplies $N$ distinct roots and their conjugates. At $z=1$ the columns equal $v$, supplying one more root. Thus $D$ vanishes identically and continuum identification applies.

This guarantee fails in general with one fewer sample. Set $v=(1,0)^T$ and compare a delay of $N\tau$ at fast angles $45^\circ$ and $-45^\circ$. The two columns are $\tfrac12(1+z^N,\pm(1-z^N))^T$. Their lines coincide at all $N-1$ frequencies $\omega\tau=j\pi/N$, $1\le j<N$. At $\omega\tau=\pi/(2N)$ the two lines are orthogonal. This illustrates the equally spaced case.

**Sharpness for every fixed design.** Even optimally chosen $N-1$ sample locations cannot rule out unit disagreement. To prove this, prescribe any $0<\theta_j<\pi$ for $1\le j<N$. Let
$$
 f(\theta)=C\sin\theta\prod_{j=1}^{N-1}(\cos\theta-\cos\theta_j)
$$
where $C$ makes $\max |f|=1$. This real odd trigonometric polynomial of degree $N$ vanishes at all designated frequencies. We show its absolute value can be the exact distance curve of two physical stacks.

With $z=e^{-i\theta}$, factor $1+f(\theta)=|p(z)|^2$ with $p$ a complex polynomial of degree $N$ and $p(1)=1$. This is the scalar Fejér–Riesz factorization. Indeed, after multiplying the Laurent polynomial by $z^N$, off-circle roots come in reciprocal conjugate pairs and circle roots have even multiplicity by nonnegativity. Choose one from each pair and half of each circle multiplicity. The resulting squared modulus has the same roots after clearing powers, and normalizing at one fixes the constant. Put $\tilde p(z)=\overline{p(\bar z)}$. Its squared modulus on the circle is $1-f(\theta)$. The real-coefficient column
$$
 u(z)=\begin{pmatrix}(p+\tilde p)/2\\(p-\tilde p)/(2i)\end{pmatrix}
$$
has unit norm there and $u(1)=(1,0)^T$. Take $u^\sharp(z)=z^N u(1/z)$. On the circle this is $z^N\overline{u(z)}$. The absolute determinant with $u$ equals half the absolute difference of the two scalar squared moduli, hence equals $|f(\theta)|$.

Both columns are realizable. For any such real polynomial column of positive degree $n$ the constant and leading coefficients are orthogonal, by the highest Fourier term of the squared norm. Project onto the leading vector by $Q$ and put $P=I-Q$. Multiplication by $P+z^{-1}Q$ produces a real polynomial column of degree at most $n-1$ with unchanged norm on the circle and unchanged value at one. This removes a physical layer of one tick. Repeat to reach the incident vector. Equivalently the reciprocal column exchanges fast and slow axes in every one-tick layer. Combining consecutive equivalent layers and removing invisible factors gives reduced stacks of total delay at most $N$ ticks. A common rotation handles a different incident vector. Each measured equality of lines permits separate nonzero unknown scalar source factors giving identical observations. Since the distance reaches one in between or outside the chosen channels, the resulting stacks are distinct. This is a worst-case statement about designs fixed before the data are seen.

A constructive version tries degree bounds in increasing order. At trial degree $d$ solve the real linear equations for a column $p(z)$ of degree at most $d$ satisfying $p(1)=v$ and $\det(p(z_j),y_j)=0$. A true reduced stack with total degree $D_0$ has a nonzero constant vector, a nonzero leading vector from $Q_m\cdots Q_1v$, and no common root of its two entries. At $z\ne0$ this follows by invertibility. Therefore a polynomial column with identically vanishing cross determinant must be a polynomial multiple of the true one, by coprimality. The same $2N+1$ root argument forces this identity for every feasible degree $d\le N$. The first feasible degree is $D_0$ and the normalization fixes the scalar to one. The constant vector gives the final fast line. The lowest power of the slow projection is exactly $d_m$, by reduction. Shifting that projection down by $d_m$ powers undoes the final layer. Iterate until the column is constant.

**Full-band prediction check.** Choose $\omega_j\tau=2\pi j/(2N+1)$ for $j=1,\ldots,N$. Let $d(\theta)$ denote $|\det(u_1,u_2)|$ at $\theta=\omega\tau$, the sine distance of the two unit complex lines. It can be computed directly from normalized observations. Then

$$
\frac1\pi\int_0^\pi d(\theta)^2\,d\theta
=\frac{2}{2N+1}\sum_{j=1}^N d(\omega_j\tau)^2,
\qquad
\sup_\theta d(\theta)\le\sqrt{2N}\max_j d(\omega_j\tau).
$$

Indeed $|D|^2$ has trigonometric degree at most $2N$, is even, and vanishes at zero. The full root-of-unity sum integrates every Fourier mode exactly. Cauchy–Schwarz applied to the $2N+1$ coefficients of $D$ and Parseval give the supremum bound. Thus for $N=7$ agreement within 0.01 at these seven channels ensures disagreement below 0.038 anywhere in the band for two eligible models. This controls predicted lines only.

**Arbitrary delays.** For at most $m$ layers of total delay at most $T$, take $3^m-1$ positive frequencies $j\Delta\omega$ starting at $j=1$ with $\Delta\omega T<\pi$. This sufficient count does not require delays on a grid. Each entry of the measured projector $yy^*/\|y\|^2=uu^*$ is a sum of exponentials with frequencies $\sum_j e_j\delta_j$ where $e_j\in\{-1,0,1\}$. Each difference of two such sums has at most $2\cdot3^m-1$ distinct frequencies including a shared possible zero. Agreement at positive samples implies agreement at their negatives by conjugacy. At zero the projectors coincide because $v$ is fixed. The resulting $2\cdot3^m-1$ consecutive equalities imply vanishing coefficients by the Vandermonde determinant. Indeed distinct frequencies in $[-T,T]$ give distinct phase factors by the step restriction. Continuum identification finishes the argument. We have no sharpness claim for this second count.

## Verification and practical limits

The replay synthesizes frequency samples with Gaussian-rational phases and unknown complex scalar gains. Independent exact rational elimination followed by polynomial stripping recovers four different stacks with one, four, five and seven layers from seven observations each. A separate trigonometric implementation verifies the six-channel alias, unit intervening disagreement and a full-band mean-square discrepancy of 0.511400128 for two test models. The latter matches a 5,000-point integration within $10^{-12}$. We also factored two irregular six-channel designs, recovered their physical projection axes and propagated both stacks directly. For $\omega\tau=0.17,0.42,0.88,1.24,1.83,2.89$ the largest sampled discrepancy was below $2\times10^{-14}$. At $\omega\tau\simeq2.351057$ the disagreement reached one. A clustered design behaved similarly. Lean verifies the layer projection and inversion identities, scalar cancellation, the mirror example's determinant and the squared-modulus identities of the general construction.

No uniform stability for physical layer parameters follows. An extra incident layer with axis within $10^{-7}$ radians of $v$ and delay 0.87 changes line distance by at most $2\cdot10^{-7}$ regardless of succeeding unitary layers. This follows by writing the incident slow coefficient as $\sin(10^{-7})$ and bounding the phase change by two. The off-grid numerical control approaches that bound. Earthquake bandwidth, source zeros, calibration and more complicated wave physics can therefore make the formal distinction unusable. The sample counts give a falsifiable test for ideal forward models and a way to verify software beyond two layers. They do not identify geological interface depths or establish performance on real stations.

## Sources

1. P. G. Silver and M. D. Long, [The non-commutivity of shear wave splitting operators at low frequencies and implications for anisotropy tomography](https://doi.org/10.1111/j.1365-246X.2010.04927.x), 2011.
2. B. Romanowicz and H. Yuan, [On the interpretation of SKS splitting measurements in the presence of several layers of anisotropy](https://doi.org/10.1111/j.1365-246X.2011.05301.x), 2012.
3. W. Menke and V. Levin, [The cross-convolution method for interpreting SKS splitting observations](https://doi.org/10.1046/j.1365-246X.2003.01937.x), 2003.
4. T. S. Hudson, J. Asplet and A. M. Walker, [Automated shear-wave splitting analysis for single- and multi-layer anisotropic media](https://doi.org/10.31223/X5R67Z), 2023 preprint.
5. [SWSPy 1.0.2](https://pypi.org/project/swspy/1.0.2/), direct multilayer grid-search docstring in `swspy/splitting/split.py`, line 444 of the wheel.
6. J. Haah, [Product decomposition of periodic functions in quantum signal processing](https://arxiv.org/abs/1806.10236), Theorem 2.
