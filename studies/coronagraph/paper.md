## Abstract

Suppose a star's angular radius is bounded but its brightness pattern is unknown, and a planet can lie anywhere on the circle of radius $2\lambda/D$. How little starlight can passive linear optics pass while transmitting at least half the planet light at every position angle? For a clear circular aperture at a single wavelength, we reduce the small-star limit to a quartic minimax problem. A three-radius lower certificate and coherent radial mode mixtures bound its dimensionless coefficient between 0.00263179 and 0.00263182. Requiring exact rejection of every pupil polynomial of degree below four costs a factor between 34.26 and 34.27 in leading worst-case stellar power. The gain over a design optimized for a uniform disk is only a factor of 2.23. The comparison is between ideal mode filters at identical limiting planet throughput. At a stellar radius of $0.06\lambda/D$ the optimal worst-case leaks with and without exact rejection are both less than $2\times10^{-13}$ of the starlight.

## The observing problem

Let the unit disk carry area measure divided by $\pi$. A point at angular separation $\alpha$ and position angle $\phi$ gives a unit-norm pupil field

$$
 \psi_{s,\phi}(r,\theta)=e^{isr\cos(\theta-\phi)},\qquad
 s=\pi D\alpha/\lambda ,
$$

where $D$ is aperture diameter and $\lambda$ wavelength. A passive linear filter followed by power detection in selected ports has response $\langle\psi,E\psi\rangle$ for a positive contraction $0\le E\le I$. The abstraction allows arbitrary coherent spatial mode mixing. It imposes no particular mask, pixel array or manufacturing tolerance.

Let $q=2\pi$ be the planet separation in these units. For every angle require planet response at least $1/2$. Let $V(\rho)$ be the infimum over such filters of the largest response at any angle and $0\le s\le\rho$. Since the star can have any incoherent brightness distribution of unit total power on this disk, its worst-case leakage is exactly this supremum. A filter may depend on the known upper radius $\rho$. The problem concerns total power in the chosen ports, without an image reconstruction requirement.

Guyon et al. [1, §4.2] use a linear optical model and a uniform stellar disk. Xin et al. [2,3] optimize resolved-star mode measurements for information and signal-to-noise objectives. Trzaska and Ashok [4] describe sorting circular-aperture Zernike modes. Here the adversary may concentrate all brightness at any point of the disk. We demand throughput at *every* planet azimuth and minimize the worst stellar power. The comparison below is to exact lower-order mode rejection under this objective. We also evaluate a design optimized for mean leakage from a uniform stellar disk under the same throughput constraint. None of these comparisons measures hardware performance.

## Circular harmonics

Average $E$ over pupil rotations. This cannot worsen either constraint and makes the operator block diagonal in angular order $m\in\mathbb Z$. The usual complex Zernike basis, with a convenient phase convention, is

$$
 e_{n,m}=i^n\sqrt{n+1}\,R_n^{|m|}(r)e^{im\theta},\qquad
 n=|m|,|m|+2,\ldots
$$

with radial polynomial

$$
 R_n^j(r)=\sum_{k=0}^{(n-j)/2}
 \frac{(-1)^k(n-k)!\,r^{n-2k}}
 {k!((n+j)/2-k)!((n-j)/2-k)!}.
$$

The point-source coefficient along this basis is $a_n(s)e^{-im\phi}$, with

$$
 a_n(s)=2\sqrt{n+1}\,J_{n+1}(s)/s
       =c_ns^n+O(s^{n+2}),\qquad
 c_n=\frac{\sqrt{n+1}}{2^n(n+1)!}.
$$

For completeness, the angular Fourier integral gives $i^{|m|}J_{|m|}(sr)$. To evaluate the radial part write $j=|m|$, $k=(n-j)/2$, $x=r^2$. The Rodrigues identity

$$
 R_n^j(\sqrt{x})=\frac{x^{-j/2}}{k!}
 \frac{d^k}{dx^k}[x^{j+k}(x-1)^k]
$$

follows by expansion. Integrating by parts $k$ times against a monomial gives
$\int_0^1 R_n^j(r)r^{j+2l+1}dr=0$ for $l<k$ and

$$
 \frac{l!(j+l)!}{2(l-k)!(j+l+k+1)!}
$$

otherwise. This proves radial orthogonality, gives squared radial norm $1/[2(n+1)]$ by the leading coefficient and yields the claimed Bessel expression by summing its series. Completeness follows from polynomial density.

Define the following nonnegative quantities at the planet radius,

$$
 a=a_4(q),\quad b^2=\sum_{j\ge1}a_{4+2j}(q)^2,\quad
 B=1-\sum_{n=0}^4(n+1)a_n(q)^2 .
$$

Numerically $a=0.26536263$, $b=0.13558425$, $B=0.44742906$. Passing all orders above four gives too little power. Adding degree four in full would give $B+5a^2>1/2$.

## Sharp reduction

Write $u_*=a^2/(a^2+b^2)$ and

$$
 F(u)=(a\sqrt u+b\sqrt{1-u})^2-b^2,\qquad 0\le u\le u_* .
$$

Let the five active indices be $m=0,\pm2,\pm4$. For each choose $u_m\in[0,u_*]$ and a real monic quadratic $P_m(t)$ of the following form,

$$
 P_0=t^2+A t+B_0,\qquad
 P_{\pm2}=t^2+C_{\pm}t,\qquad P_{\pm4}=t^2 .
$$

**Theorem.** The limit of $V(\rho)/(c_4^2\rho^8)$ as $\rho\downarrow0$ equals

$$
 \inf \max_{0\le t\le1}\sum_m u_m P_m(t)^2,\qquad
 B+\sum_m F(u_m)\ge1/2 .
$$

If the filter must annihilate all pupil polynomials of total degree below four, every $P_m$ must be $t^2$.

**Proof of the lower bound.** Put $T_m=\sqrt{E_m}$ in each angular block. Consider any sequence with leakage $O(\rho^8)$, since the exact lower-order rejection filter already gives this order. In each block the norm of the output for $s=\rho x$ is $O(\rho^4)$ uniformly on $[0,1]$. Terms above order four have total norm $O(\rho^5)$ uniformly, by the exponential Taylor remainder and projection away from polynomials up to degree four. Hence for each admissible $n\le4$,

$$
 \|T_m e_{n,m}\|=O(\rho^{4-n}).
$$

Indeed evaluate the finite sum at distinct positive $x$ values, as many as there are admissible orders. The coefficient matrix after division of column $n$ by $\rho^n$ converges to $c_n x^n$, an invertible scaled Vandermonde in $x^2$. Its inverse stays bounded. In particular lower-degree outputs make a vanishing contribution to the planet signal.

In an active block write $u=\|T_m e_{4,m}\|^2$. Ignoring the vanishing lower orders, the planet vector is $a e_{4,m}+b v_m$ for a unit tail vector $v_m$ made of higher orders in that block. Its output norm is at most

$$
 \max_{0\le y\le\sqrt u}\{a y+b\sqrt{1-y^2}\}.
$$

To see this, pull a unit vector in the output direction back through the adjoint contraction. The resulting vector has norm at most one and degree-four coefficient of magnitude at most $\sqrt u$. Increasing $u$ beyond $u_*$ cannot improve the bound. Taking limits along a subsequence and clipping at $u_*$ gives the stated throughput inequality, with $B$ accounting for all unattenuated higher orders.

For each block with a positive limiting $u$, project the stellar output onto the unit direction of $T_m e_{4,m}$. Divide by $c_4\rho^4$ and put $t=x^2$. The degree-four term tends to $\sqrt u\,t^2$. The scaled lower outputs are bounded by the Vandermonde argument. A further subsequence gives lower powers $t,1$ exactly where the angular order permits. Taking real parts and discarding orthogonal output components only reduces the power. This yields the lower-bound polynomials. A block whose limiting head power is zero can be discarded in this bound. Clipping a larger head power to $u_*$ can only decrease its polynomial cost.

**Construction.** For each active block detect one normalized vector proportional to

$$
 \sqrt{u_m}\left[e_{4,m}+
 \sum_{n<4}d_{n,m}\frac{c_4}{c_n}\rho^{4-n} e_{n,m}\right]
 +\sqrt{1-u_m}\,v_m ,
$$

where $d_{n,m}$ is the coefficient of $t^{n/2}$ in $P_m$, and the sum uses only allowed orders. Pass all orders at least five in the other blocks. The normalization tends to one. The stellar response divided by $c_4^2\rho^8$ tends uniformly to the polynomial cost, and the planet response tends to $B+\sum F(u_m)$. If the limiting throughput is exactly half, increase an unsaturated $u_m$ by an arbitrarily small amount, taking the small-radius limit first. Such an index exists since $B+5a^2>1/2$. This gives the matching upper bound. With exact lower-order rejection the lower coefficients vanish in both arguments.

## A three-radius certificate

The numerical search suggested active squared radii $t=0,T,1$. We certify the answer without assuming where the optimizer touches the maximum. Take

$$
 T=0.4768556012,\qquad
 p=(0.1737859080,\ 0.5510215924,\ 0.2751924996)
$$

as probabilities at those radii. Let $\lambda_j$ be the minimum weighted square norm of a permitted monic quadratic in angular class $j=0,2,4$. Ordinary weighted projection gives approximate values $(0.01476129,0.02356299,0.30368406)$. For example if $m_l=\sum p_i t_i^l$, then

$$
 A=\frac{m_1m_2-m_3}{m_2-m_1^2},\quad
 B_0=-m_2-Am_1,\quad C=-m_3/m_2.
$$

Any worst-case cost is at least $\sum_m\lambda_{|m|}u_m$. For $\kappa=10.89634708$ and $d_j=a^2-b^2-\kappa\lambda_j$,

$$
 F(u)-\kappa\lambda_j u
 \le H_j=\tfrac12(d_j+\sqrt{d_j^2+4a^2b^2})
$$

by the largest eigenvalue of a two-by-two matrix. Thus a lower bound on the normalized leakage is $(1/2-B-H_0-2H_2-2H_4)/\kappa$.

For an upper bound use the projected polynomials just given and head powers

$$
 u_0=0.0829482,\qquad u_{\pm2}=0.02829201,\qquad
 u_{\pm4}=0.000121984 .
$$

The limiting throughput strictly exceeds half. To bound the quartic cost $G(t)$ throughout $[0,1]$, let $g_4$ be its leading coefficient. Subtract $g_4 t(t-1)(t-T)^2$, which is nonpositive on the interval. The sum of positive coefficients of the remainder bounds $G$ above. The rational program encloses the answer between **0.00263179 and 0.00263182**. It bounds the Bessel series by alternating tails, encloses $\pi$ by the Machin formula, and rounds square roots outward. The uncomputed squared-coefficient tail is bounded by twice the first omitted series majorant since its consecutive ratio is $\pi^2/[(n+1)(n+2)]$.

With exact lower-order rejection the maximum is $\sum_m u_m$ at $t=1$. Concavity of $F$ makes equal powers optimal. Solving $5F(u)=1/2-B$ gives $0.090169<5u<0.090172$. The ratio of limiting coefficients lies between 34.26 and 34.27. Small admixtures of normally rejected pupil modes let the residual stellar amplitudes cancel across the disk and distribute the leak over several radii.

## A stronger comparison with a uniform disk

Exact rejection of ten modes is restrictive. What if we instead design for a star of uniform surface brightness on the known disk, then test against the worst brightness pattern? In the limit this amounts to minimizing the **mean** cost under $dt$ on $[0,1]$, since $t$ is squared radius relative to the disk. The reduction above applies with this mean. In the lower bound the scaled output is now bounded in mean square. After the same Taylor remainder estimate the five radial powers up to order four have a positive definite Gram matrix for this measure, so their vector coefficients are bounded by the mean-square norm times a fixed constant. This gives the same compactness step. The upper construction already converges uniformly.

Least squares gives the monic polynomials $t^2-t+1/6$, $t^2-3t/4$ and $t^2$ for $|m|=0,2,4$. Their integrated squares are $\lambda_j=1/180,1/80,1/5$. In each block maximize $F(u)-\kappa\lambda_j u$. The solution is
$$
    u_j=\frac12\left(1+\frac{d_j}{\sqrt{d_j^2+4a^2b^2}}\right),
    \qquad d_j=a^2-b^2-\kappa\lambda_j .
$$
Increase $\kappa$ from zero until $B+F(u_0)+2F(u_2)+2F(u_4)=1/2$. Strict monotonicity gives uniqueness. The maximizing inequalities, summed over the five blocks, show that no feasible choice has smaller mean. Every squared polynomial is largest at the disk edge, allowing a tie for the first. Therefore the worst-case coefficient for this design is
$$
    \frac{u_0}{36}+\frac{u_2}{8}+2u_4 \in (0.00586842,0.00586843).
$$
The rational bounds in `flat.py` bracket the multiplier between 24.38883 and 24.38884. Thus minimizing worst-case leakage improves the limiting worst case by a factor of about **2.23** against this alternative. The larger 34.26 comparison uses exact rejection. Both factors concern the same idealized optical contribution.


## Finite radii and failure modes

Direct two-dimensional pupil quadrature checks the mode amplitudes through order six to within $2\times10^{-10}$ absolute. A separate finite-radius calculation retains modes through order 24, adjusts the head powers by a common factor to transmit 50%, and samples 301 source radii. Its ratios compare the two constructed filters. These examples need not be optimal at finite radii. We enclose the true optima separately below.

| Assumed radius in $\lambda/D$ | Exact-rejection filter power divided by adapted power | Edge leakage at 20% larger radius divided by adapted design maximum |
|:--|--:|--:|
| 0.001 | 34.26 | 32.21 |
| 0.01 | 33.63 | 31.72 |
| 0.03 | 29.32 | 28.37 |
| 0.06 | 20.61 | 21.59 |

The two columns use different denominators. To compare the filters at the **same oversized edge**, take the exact-rejection filter's power at $1.2\rho$ divided by the adapted filter's power there. These ratios are 4.573, 4.559, 4.454 and 4.140 in table order. At the smallest radius the adapted filter leaks about 32 times its own design maximum at that edge. It still passes about one fifth as much as the exact-rejection filter at that same position. In a design calculation, pointing uncertainty should enlarge the assumed source disk. This ideal comparison excludes spectral bandwidth, mirror errors, detector noise, stellar coherence and constraints on the number or shape of mode mixers. The gain concerns the geometric contribution to total stellar leakage. It need not improve an image's detection significance by the same factor.

Lean checks the dual square identity, the weighted-projection residual identities and the quartic polynomial expansion. The functional reduction, numerical bounds and pupil quadrature are separate.

## Enclosures at four nonzero radii

For these four radii we can bound the two optima over the full model, rather than comparing only the two constructed devices. With a stellar radius of $0.06\lambda/D$, the optimum in the exact class passes about $1.99\times10^{-13}$ of the starlight and the adapted optimum passes about $6.11\times10^{-15}$. For context, an illustrative planet with a contrast of $10^{-10}$ would contribute at least $5\times10^{-11}$ in these ports. This one source of leakage is already well below that level in either case.

| Radius in $\lambda_{\mathrm{light}}/D$ | Adapted minimum | Exact rejection minimum | Ratio of optima | Earlier example |
|---:|---:|---:|---:|---:|
| 0.001 | 0.00263185236–37 | 0.09017115258–59 | 34.2614783–84 | 34.26 |
| 0.01 | 0.00263702937–38 | 0.09021737794–95 | 34.2117455–56 | 33.63 |
| 0.03 | 0.00267922079–80 | 0.09059068060–61 | 33.8123236–37 | 29.32 |
| 0.06 | 0.00282640670–71 | 0.09184748548–49 | 32.4962027–28 | 20.61 |

Ranges abbreviate the repeated leading digits. Full outward bounds are in the program output. The two minimum powers are divided by $d^2=5\rho^8/1920^2$ with $\rho=\pi$ times the first column. At the largest radius the ideal adapted filter passes at most about $6.11\times10^{-15}$ of the star's light. Real instruments have many other sources of stray light. The comparison is of one contribution to the power budget at one wavelength with perfect knowledge of a disk containing the star. It does not predict a change in planet yield, exposure time or total image quality.

### Lower bound in the full pupil space

Use the Zernike expansion above. At planet radius $q=2\pi$ write $a_n=a_n(q)$ and for stellar rings $s_i=\rho\sqrt{t_i}$ set $S_{ni}=a_n(s_i)/d$, where $a_n(s)=2\sqrt{n+1}J_{n+1}(s)/s$. Use the continuous limit at zero. Indices in a block are $n=|m|,|m|+2,\ldots$. In the exact rejection class discard $n<4$ everywhere, since contraction positivity and rejection force all corresponding matrix elements to vanish. Each power averaged over angle is a sum over angular blocks, even if the optical system lacks rotational symmetry.

Take positive weights $w_i$ that sum to one, $W=\operatorname{diag}(w)$ and a positive penalty $\ell$. Worst normalized stellar power dominates the weighted ring average. Planet power averaged around the circle must be at least one half. Therefore a lower bound for any optical contraction is

$$
\ell/2-\sum_{m\in\mathbb Z}{\mathrm{tr}}\,(\ell aa^*-SWS^*)_+.
$$

Here the trace is the sum of positive eigenvalues. The inequality follows by maximizing the trace pairing in each block over $0\le E_m\le I$. This only needs weak duality. For any real vector $z$ with $h=1-\ell z^TW^{-1}z>0$, weighted Cauchy–Schwarz on $a=Sz+(a-Sz)$ gives

$$
\ell aa^*-SWS^*\ \le\ \ell (a-Sz)(a-Sz)^*/h .
$$

In detail, apply the scalar inequality to the inner product with an arbitrary pupil vector, with coefficient vector $(\sqrt\ell W^{-1/2}z,\sqrt h)$ of norm one. Thus the cost of this block is at most $\ell\|a-Sz\|^2/h$. This control includes cross terms between the computed modes and the radial tail.

For $|m|<8$ evaluate the residual through order $N=24$. For $n>N$, the alternating Bessel series gives $|a_n(s)|\le c_ns^n$, with $c_n=\sqrt{n+1}/(2^n(n+1)!)$ for every radius in use. The consecutive ratio of these majorants is at most $q/(2\sqrt{(n+1)(n+2)})<1/2$. Hence the omitted squared residual is at most

$$
2 c_{N+1}^2 \left(q^{N+1}+\rho^{N+1}\|z\|_1/d\right)^2.
$$

For all remaining angular orders discard the subtracted positive stellar covariance and charge full planet power times $\ell$. To be conservative include the entire uncomputed planet norm $1-\sum_{n\le N}(n+1)a_n^2$ here as well. Double charging a tail only lowers the bound.

### A matching feasible device

Use a single vector projection in each block with $|m|<8$, pass all computed orders in the remaining blocks and block all $n>N$. Respect the same low-order restrictions in the exact class. This device has angle-independent power. Compute the planet power with ball arithmetic and require a strict excess over one half, here less than $10^{-15}$. The scaled stellar amplitude for each basis element equals

$$
\frac{c_n\rho^n}{d} t^{n/2}
\sum_{j\ge0}\frac{(-\rho^2t/4)^j (n+1)!}{j!(n+1+j)!}.
$$

Keep $j\le14$. The first omitted term at one bounds each residual uniformly. In a given block every term has the same parity in $\sqrt t$. Removing a common factor $1$ or $\sqrt t$ leaves a polynomial. For a projection vector take the corresponding weighted sum of amplitudes. If the sum of absolute polynomial coefficients is $b$ and the residual bound is $\delta$, enlarging the squared polynomial by $\delta(2b+\delta)$ suffices before division by squared vector norm. Sum these bounds over all projections, restoring the factor $t$ for odd blocks.

For a power polynomial $\sum_{k=0}^D p_k t^k$ the Bernstein coefficients of degree $D$ are $\sum_{k\le j}p_k\binom jk/\binom Dk$. The basis is nonnegative and sums to one. Midpoint subdivision with de Casteljau's rule until every coefficient is below the target proves a uniform upper bound including the space between samples. The device and adversarial rings are explicit numerical witnesses. Optimality of the rings or convergence of a numerical optimizer is unnecessary.

### Reproduction and limitations

Run `finite.py` with a normal assertion-enabled Python, mpmath and python-flint. The solver proposes the witnesses using one endpoint ring for exact rejection, and two endpoints and one interior ring otherwise. The check takes rounded parameters as arbitrary decimal inputs, sets the final weight by subtraction, uses 324-bit Arb balls, and checks all inequalities anew. The target upper bound is within $10^{-13}$ normalized power of each computed lower bound. The calculations depend on the stated modal model, program correctness and Arb. These enclosures are separate from the limited Lean identities above. Independent optical review remains important.

## References

1. O. Guyon et al., [Theoretical Limits on Extrasolar Terrestrial Planet Detection with Coronagraphs](https://arxiv.org/abs/astro-ph/0608506), §4.
2. Y. Xin et al., [Quantum-optimal coronagraphy with spatial mode sorting for direct exoplanet observations](https://arxiv.org/abs/2607.02065), resolved-star optimization and Appendix C.
3. Y. Xin, S. Y. Haffert and R. Landman, [Optimal mode-sorting coronagraphy](https://arxiv.org/abs/2607.17637), limits of single-mode measurements.
4. J. Trzaska and A. Ashok, [Zernike Mode Sorting with Vortex Phase Filters](https://arxiv.org/abs/2510.21981), circular-aperture basis and sorting.
