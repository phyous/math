## Abstract

Suppose a star's angular radius is bounded but its brightness pattern is unknown, and a planet can lie anywhere on the circle of radius $2\lambda/D$. How little starlight can passive linear optics pass while transmitting at least half the planet light at every position angle? For a clear circular aperture at a single wavelength, we reduce the small-star limit to a quartic minimax problem. A three-radius lower certificate and coherent radial mode mixtures bound its dimensionless coefficient between 0.00263179 and 0.00263182. Requiring exact rejection of every pupil polynomial of degree below four costs a factor between 34.26 and 34.27 in leading worst-case stellar power. The comparison is between ideal mode filters at identical limiting planet throughput.

## The observing problem

Let the unit disk carry area measure divided by $\pi$. A point at angular separation $\alpha$ and position angle $\phi$ gives a unit-norm pupil field

$$
 \psi_{s,\phi}(r,\theta)=e^{isr\cos(\theta-\phi)},\qquad
 s=\pi D\alpha/\lambda ,
$$

where $D$ is aperture diameter and $\lambda$ wavelength. A passive linear filter followed by power detection in selected ports has response $\langle\psi,E\psi\rangle$ for a positive contraction $0\le E\le I$. The abstraction allows arbitrary coherent spatial mode mixing. It imposes no particular mask, pixel array or manufacturing tolerance.

Let $q=2\pi$ be the planet separation in these units. For every angle require planet response at least $1/2$. Let $V(\rho)$ be the infimum over such filters of the largest response at any angle and $0\le s\le\rho$. Since the star can have any incoherent brightness distribution of unit total power on this disk, its worst-case leakage is exactly this supremum. A filter may depend on the known upper radius $\rho$. The problem concerns total power in the chosen ports, without an image reconstruction requirement.

Guyon et al. [1, §4.2] use a linear optical model and a uniform stellar disk. Xin et al. [2,3] optimize resolved-star mode measurements for information and signal-to-noise objectives. Trzaska and Ashok [4] describe sorting circular-aperture Zernike modes. Here the adversary may concentrate all brightness at any point of the disk. We demand throughput at *every* planet azimuth and minimize the worst stellar power. The comparison below is to exact lower-order mode rejection under this objective. We make no performance comparison to hardware or to a filter optimized for a different objective.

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

## Finite radii and failure modes

Direct two-dimensional pupil quadrature checks the mode amplitudes through order six to within $2\times10^{-10}$ absolute. A separate finite-radius calculation retains modes through order 24, adjusts the head powers by a common factor to transmit 50%, and samples 301 source radii. Its ratios compare the two constructed filters. Only the limiting result above is a certified optimum.

| Assumed radius in $\lambda/D$ | Exact-rejection filter power divided by adapted power | Edge leakage at 20% larger radius divided by adapted design maximum |
|:--|--:|--:|
| 0.001 | 34.26 | 32.21 |
| 0.01 | 33.63 | 31.72 |
| 0.03 | 29.32 | 28.37 |
| 0.06 | 20.61 | 21.59 |

The two columns use different denominators. To compare the filters at the **same oversized edge**, take the exact-rejection filter's power at $1.2\rho$ divided by the adapted filter's power there. These ratios are 4.573, 4.559, 4.454 and 4.140 in table order. At the smallest radius the adapted filter leaks about 32 times its own design maximum at that edge. It still passes about one fifth as much as the exact-rejection filter at that same position. In a design calculation, pointing uncertainty should enlarge the assumed source disk. This ideal comparison excludes spectral bandwidth, mirror errors, detector noise, stellar coherence and constraints on the number or shape of mode mixers. The gain concerns the geometric contribution to total stellar leakage. It need not improve an image's detection significance by the same factor.

Lean checks the dual square identity, the weighted-projection residual identities and the quartic polynomial expansion. The functional reduction, numerical bounds and pupil quadrature are separate.

## References

1. O. Guyon et al., [Theoretical Limits on Extrasolar Terrestrial Planet Detection with Coronagraphs](https://arxiv.org/abs/astro-ph/0608506), §4.
2. Y. Xin et al., [Quantum-optimal coronagraphy with spatial mode sorting for direct exoplanet observations](https://arxiv.org/abs/2607.02065), resolved-star optimization and Appendix C.
3. Y. Xin, S. Y. Haffert and R. Landman, [Optimal mode-sorting coronagraphy](https://arxiv.org/abs/2607.17637), limits of single-mode measurements.
4. J. Trzaska and A. Ashok, [Zernike Mode Sorting with Vortex Phase Filters](https://arxiv.org/abs/2510.21981), circular-aperture basis and sorting.
