## Abstract

Consider the canonical ideal Bose gas on growing closed hyperbolic surfaces. Count the particles in the fullest mode above the ground state and the length of the longest permutation cycle carrying an excited mode. We prove a joint lattice extreme-value law. The two maxima separate by $(4/\beta)\log\log V$ up to tight errors and become asymptotically independent even in the transition window for the ground population. The separation comes from a factor in the mean cycle count that is already visible in an identity of Holzmann and Krauth (1999). Independence holds only in the limit, which is approached very slowly. In a model spectrum at a fixed temperature the two records still have correlation 0.57 at area $V=10^5$, with tens of thousands of modes, and 0.38 at $V=e^{20}$. The proof uses a shrinking window of the trace formula, an estimate for the probability of seeing both extremes in one mode and conditioning on the particle number. We give a test for exceptional eigenvalues, an unconditional family of compact arithmetic examples and a wider conditional application of Selberg's eigenvalue bound.

## The two records

An ideal gas of identical bosons can put many particles into the same one-particle state. In the permutation expansion of its partition function, particles are also grouped into cycles. A cycle in a mode cannot be longer than the occupation of that mode. We ask how far apart the largest two counts are after the ground state is excluded from both.

Let $X$ range over connected, closed, orientable surfaces of constant curvature $-1$ with area $V\to\infty$. Energies are eigenvalues of the nonnegative Laplacian, in units $\hbar^2/(2m)=1$. Count each orthogonal mode separately, including multiplicities. At fixed inverse temperature $\beta>0$ write
$$
 0=\lambda_0<\lambda_1\le\lambda_2\le\cdots,\qquad
 q_j=e^{-\beta\lambda_j},\quad L=\log V,\quad a=\beta/4 .
$$
For $N$ particles give occupations $(n_j)$ with total $N$ probabilities proportional to $\prod_j q_j^{n_j}$. Conditionally on them, take independent uniform permutations of the labels within each mode. This is the energy-marked cycle expansion. A cycle of length $l$ in mode $j$ carries weight $q_j^l/l$, with a factorial divisor for repeated cycles. There are no interactions. The cycle statistic is defined in this expansion, without asserting that a particle trajectory is observed in real time.

For $j\ge1$, put
$$
 \mu_j=q_j/(1-q_j),\quad
 M_V=\sum_{j\ge1}\mu_j,\qquad
 D_V^2=\sum_{j\ge1}\mu_j(1+\mu_j).
$$
Set $Q=\max_{j\ge1}n_j$ and $C$ equal to the largest cycle length among the modes $j\ge1$, with empty maxima zero. Let $s$ be the length of a shortest closed geodesic. Assume
$$
 s/\sqrt{L}\longrightarrow\infty,\qquad \lambda_1\ge c>0 .
 \tag{1}
$$
For the main result also assume that for every nonconstant mode with $\lambda_j=1/4-u_j^2<1/4$ we have
$$
 4u_j L\le(1-\eta)s
 \quad\text{for some fixed }0<\eta<1 .
 \tag{2}
$$
In particular (2) is automatic when $\lambda_1\ge1/4$. We discuss how to replace (2) by an exact criterion below.

### Joint law

Define
$$
 A(k)=\frac{\sqrt\pi}{8} V e^{-ak}(\beta k)^{-3/2},\qquad
 B(m)=\frac{A(m)}{m(1-e^{-a})}.
$$
**Theorem.** Suppose $(N-M_V)/D_V\to z\in\mathbb R\cup\{+\infty\}$. Uniformly for integer thresholds $k,m$ such that $A(k),B(m)$ stay in fixed compact subintervals of $(0,\infty)$,
$$
 \Pr_N(Q<k,\ C<m)=\exp[-A(k)-B(m)]+o(1).
 \tag{3}
$$
Either marginal has the analogous single exponent. The event in (3) is asymptotically independent of the standardized excited population $(N-n_0-M_V)/D_V$, which converges to a standard normal conditioned to be at most $z$. At $z=0$ the limiting distribution of $n_0/D_V$ is half-normal. In particular
$$
 \begin{aligned}
 aQ&=L-\tfrac32\log L+O_{\Pr}(1),\\
 aC&=L-\tfrac52\log L+O_{\Pr}(1),\\
 a(Q-C)&=\log L+O_{\Pr}(1).
 \end{aligned}
$$
Here $O_{\Pr}(1)$ means bounded in probability. The integer thresholds in (3) retain the genuine rounding oscillation. A continuous Gumbel limit without a lattice correction would in general be wrong.

Independence in (3) is a statement about the limit $V\to\infty$ only. The bound (9) on the overlap is only of order $(\log L)/L$ with $L=\log V$, and the correlations computed in the last section fall about that slowly. In the model spectra computed there, the two records remain strongly correlated at sizes one can simulate.

For $f(r)=(\exp(\beta(1/4+r^2))-1)^{-1}$ and
$d\nu(r)=r\tanh(\pi r)\,dr/(2\pi)$ on $[0,\infty)$, we also have
$$
 M_V/V\to\rho_c=\int f\,d\nu,\qquad
 D_V^2/V\to v_c=\int f(1+f)\,d\nu .
 \tag{4}
$$
If $s\ge(1+\xi)L$ for fixed $\xi>0$, then $M_V=\rho_c V+o(\sqrt V)$. Thus in that case the critical window can be specified without computing the spectrum of each surface.

### Relation to prior work

Lemm and Siebert [1] use a spectral gap to prove condensation in interacting hyperbolic systems in the ground state. Sun [2] studies canonical cycles on the volume scale with a general mark law. The usual independence before conditioning, and the identification of permutation cycles with a marked Poisson system, are standard ingredients. Holzmann and Krauth [10, Eq. (11)] showed for the canonical ideal gas that $k\langle m_k\rangle=\sum_i\Pr(n_i\ge k)$, where $m_k$ is the number of cycles of length $k$ and the sum runs over the one-particle states. The mean number of long cycles is thus smaller than the mean number of highly occupied states by roughly a factor of the cycle length. That factor is the source of the gap $\log L$ between $aQ$ and $aC$ above, and we claim no credit for it. Their identity concerns means. It does not give the joint law of the two maxima or their independence after the particle number is fixed. The review [3] and [4] discuss fluctuation and occupation statistics. Our target is the joint behavior of two **excited** extremes on the logarithmic scale in growing compact curvature $-1$ geometry, including the effect of conditioning in the critical window. The ground mode would obscure these statistics. The proof covers a fixed positive temperature, a unique ground mode and no particle interactions.

## A spectral window that shrinks with the area

Write $\lambda_j=1/4+r_j^2$ using $r_j\ge0$ or $r_j=iu_j$ with $0<u_j\le1/2$. Include $u_0=1/2$ temporarily. In the transform convention $\widehat h(t)=\int h(r)e^{-irt}dr$, the Selberg trace formula [5, Theorem 4 and Corollary 1] gives
$$
 \sum_j h(r_j)=V\int_0^\infty h(r)\,d\nu(r)
 \tag{5}
$$
for even admissible $h$ with transform supported strictly inside $(-s,s)$. All closed-geodesic terms vanish. We need smooth compact transforms and one elementary test with polynomial decay.

Take $h=(\sin(Rr)/(Rr))^6$ with $6R<s$. It is nonnegative on both axes, bounded below on $0\le r\le1/R$, and grows on the imaginary axis. Its transform has support in $[-6R,6R]$. Since $d\nu/dr\ll\min(r^2,r)$, we obtain
$$
 \begin{aligned}
 \#\{0\le r_j\le y,\ r_j\text{ real}\}
   &\ll V(y+s^{-1})^3 &&(0\le y\le1),\\
   &\ll Vy^2 &&(y\ge1),\\
 \sum_{r_j=iu_j}\exp((1-\epsilon)s u_j)
   &\ll_\epsilon V s^{-3} &&(0<\epsilon<1).
 \end{aligned}\tag{6}
$$
Use $R=\min(s/7,1/y)$ in the first two estimates, with the obvious interpretation at zero. For the last take $6R=(1-\epsilon/2)s$ and absorb the polynomial factor in $(\sinh(Ru)/(Ru))^6$ into the exponential margin. The constant eigenfunction also shows $s=O(\log V)$, or use the area of an embedded disk of radius $s/2$ to obtain $s\le2L+O(1)$.

Let $W\sim2\sqrt L$. For any even Schwartz test $g$ with smooth compact Fourier transform, apply (5) to $g(Wr)$. Its contribution from imaginary parameters, after multiplying by $W^3/V$, is $O((W/s)^3)$ by its exponential type and (6). On the real axis, scaling and dominated convergence give
$$
 \frac{W^3}{V}\sum_{r_j\text{ real}}g(Wr_j)
 \longrightarrow \int_0^\infty g(x)\,\frac{x^2}{2}\,dx .
 \tag{7}
$$
The scaled counting function in this formula is $O((1+x)^3)$ by (6), also for $x>W$. Thus (7) extends to every even Schwartz test by cutting off its Fourier transform smoothly and using convergence in Schwartz seminorms. The identical argument at fixed scale gives the density $d\nu$. Under the positive gap in (1) the nonconstant imaginary modes contribute $O(V/s^3)$ to either sum in (4), proving (4).

For $t\sim4L$, (7) with $W=\sqrt t$ and $g(x)=e^{-x^2}$ yields
$$
 \sum_{r_j\text{ real}}e^{-t\lambda_j}
 \sim (\sqrt\pi/8)V e^{-t/4}t^{-3/2}.
 \tag{8}
$$
For imaginary parameters excluding the constant mode, (2) gives $tu_j^2\le(1-\eta/2)s u_j$ eventually. Thus their contribution is $O_\eta(Ve^{-t/4}s^{-3})$, negligible in (8). This proves the excited heat-trace asymptotic at the extreme scales. A fixed-time spectral limit alone could miss exponentially enhanced contributions from below $1/4$.

### Locating the center more accurately

The function $f$ in (4) is analytic on $|\Im r|<1/2$ and rapidly decreasing on closed smaller strips, since $1/4+r^2$ has positive real part there. Thus $\widehat f$ and each fixed derivative decay as $O_d(e^{-d|t|})$ for every $d<1/2$. Cut off $\widehat f$ smoothly to $|t|\le s-1$, keeping $|t|\le s-2$, with uniformly bounded derivatives. Let $f_s$ be the inverse transform. On the real axis the difference is $O_d(e^{-ds}(1+|r|)^{-4})$ by integration by parts. At nonconstant imaginary parameters $u\le\sqrt{\max(1/4-c,0)}<1/2$, it costs $O_d(e^{-(d-u)s})$ for $d$ chosen larger than this upper bound. The discarded constant mode is $O_d(e^{(1/2-d)s})$ in $f_s$.

Use (5) on $f_s$ with (6) to sum the errors. For any small $\epsilon>0$ the total is
$$
 O_{d,\epsilon}\left(V e^{-(d-\epsilon/2)s}+e^{(1/2-d)s}\right)
$$
because $u\le1/2$. With $s\ge(1+\xi)L$, take $d$ close enough to $1/2$ and $\epsilon$ small, and use $s\le2L+O(1)$. Both terms are $o(\sqrt V)$. This refinement requires no assumption (2).

## The probabilistic argument

Temporarily let independent geometric variables $Z_j$ for $j\ge1$ have $\Pr(Z_j=n)=(1-q_j)q_j^n$. Attach a uniform permutation given the value. With $S=\sum Z_j$, conditioning on $S\le N$ gives exactly the desired joint law, since there is a unique zero-energy mode for the remaining $N-S$ particles. The sums are finite almost surely by (4). The gap bounds $q_j\le q_*<1$. In particular $\sum\mathbb E|Z_j-\mu_j|^3=O(\sum\mu_j)=O(V)$. The Lyapunov theorem and (4) give
$$
 (S-M_V)/D_V\ \Rightarrow\ \mathcal N(0,1).
$$
One may truncate each row of the array leaving tail variance below $1/V$ and then use the ordinary finite-array theorem.

**Occupation exceedances.** In the unconditioned law let $E_j=\{Z_j\ge k\}$. The sum of their probabilities is $\sum q_j^k=A(k)+o(1)$ by (8), since $\beta k\sim4L$. The largest individual probability tends to zero.

**Cycle exceedances.** The cycle counts in mode $j$ are independent Poisson variables with means $q_j^l/l$ for lengths $l\ge1$. Indeed the permutation count for multiplicities $b_l$ divided by $(\sum lb_l)!$ equals $\prod_l(l^{b_l}b_l!)^{-1}$, and $\exp(-\sum q_j^l/l)=1-q_j$. Write $H_j$ for the event of a cycle of length at least $m$ and put $b_j=\sum_{l\ge m}q_j^l/l$. Then
$$
 \sum_j b_j=\frac1m\sum_{d\ge0}\frac{m}{m+d}\sum_j q_j^{m+d}
 =\frac{A(m)}{m}\left(\frac1{1-e^{-a}}+o(1)\right).
$$
Use (8) for each fixed $d$ and dominate the ratio to the $d=0$ term by $q_*^d$. Since $\max_j b_j\to0$, $\sum_j\Pr(H_j)=B(m)+o(1)$.

**The overlap.** We have $k-m=a^{-1}\log L+O(1)>0$ eventually. Given $Z_j=n\ge k$, the expected number of cycles of length at least $m$ is $\sum_{l=m}^n 1/l\le (n-m+1)/m$. This follows by counting the subsets and cyclic orders for one distinguished cycle. By the memoryless law,
$$
 \sum_j \Pr(E_j\cap H_j)
 \le\frac{k-m+1+q_* /(1-q_*)}{m}\sum_j q_j^k=o(1).
 \tag{9}
$$
Mode independence and the product of the no-event probabilities now give (3) before conditioning. Equivalently, the two rare records usually come from different modes, despite the exact constraint $C\le Q$. To justify the last interpretation, move both thresholds a fixed large number of steps below their centers. Both maxima exceed their thresholds with probability as near to one as desired, while (9) still vanishes.

**Conditioning.** Put $R_j=E_j\cup H_j$. The event of avoiding all $R_j$ asymptotically factors from the normalized sum. Indeed put $w=t/D_V$ and $X_j=Z_j-\mu_j$. The error in replacing
$\mathbb E[e^{iwX_j}\mathbf1_{R_j^c}]$ by $\mathbb E e^{iwX_j}\Pr(R_j^c)$ is at most
$$
 |w|\big(\mathbb E[|X_j|\mathbf1_{R_j}]+\Pr(R_j)\mathbb E|X_j|\big).
$$
This follows by subtracting one inside the exponential. By $R_j\subseteq\{Z_j\ge m\}$ and the gap, summing this bound gives $O_t((m+1)\sum q_j^m/\sqrt V)=O_t(L^2/\sqrt V)$. Product errors are bounded by the sum because the factors have modulus at most one. The characteristic functions therefore factor in the limit along every subsequence where $A(k),B(m)$ converge. The normal limit has no atom at a finite $z$ and $\Pr(S\le N)$ has a positive limit. Conditioning proves (3) and the independence assertion. The same argument works for each single record. Compactness of the threshold ranges gives the stated uniformity. Moving either threshold by fixed integers multiplies the associated exponent asymptotically by corresponding powers of $e^{-a}$. Letting the integers grow after the limit proves tightness.

### When exceptional modes matter

There is a precise alternative to (2). Under (1) alone, (3) and both marginal assertions hold in the stated window **if and only if**
$$
 \sum_{0<\lambda_j<1/4} e^{-\beta k\lambda_j}=o(1)
 \tag{10}
$$
at one integer choice $k=(L-\frac32\log L+O(1))/a$. A bounded change in $k$ preserves the criterion. For sufficiency observe that for these exceptional modes
$$
 \sum q_j^m\le e^{a(k-m)}\sum q_j^k=o(L),
$$
where both sums here run over the exceptional modes. Thus the extra cycle intensity is $o(1)$, and the proof goes through with (8) only on the real spectrum.

For necessity, if that sum at $k$ tends to infinity along a subsequence, the unconditioned no-occupation probability there tends to zero, so the conditional probability also tends to zero. This contradicts its predicted value. Otherwise any failure admits a subsequence with a positive finite limiting contribution. In this case the factorization argument for the occupation threshold alone still works, since $\sum_j q_j^k=O(1)$. Its exponent acquires the positive extra contribution. This again contradicts the predicted marginal. In particular, a small fraction of exceptional modes cannot simply be discarded without regard to their energies.

## Arithmetic applications and the release

Consider the norm-one group of a maximal order in an indefinite quaternion division algebra over $\mathbb Q$, projected to the orientation-preserving isometries of the upper half-plane. Use torsion-free congruence subgroups. These surfaces are compact. The classical Jacquet–Langlands transfer [6] takes the nonconstant scalar spectrum to weight-zero cusp spectrum at congruence level over $\mathbb Q$, preserving the real spectral parameter. To recall the bridge, lift an eigenfunction to the adelic quotient at a sufficiently small principal finite level. A positive rational reduced norm integral and a unit at every finite prime is one, so the connected component has the norm-one stabilizer at that level. Extend by zero on other components and decompose. The positive eigenvalue rules out norm characters. The transferred cuspidal representation has the same archimedean component since the algebra splits at infinity. Its finite fixed vectors admit some principal congruence level. This argument also applies to an eigenfunction pulled back to a smaller principal subgroup.

**Established case.** The classical $3/16$ bound therefore gives $u_j\le1/4$ [6, 7]. Principal levels tending to infinity have $s\ge(4/3)\log V-O(1)$ by Katz, Schaps and Vishne [8, Theorem 6.1] and Gauss–Bonnet. They satisfy (1) and (2), including the stronger centering conclusion.

**Wider conditional case.** The [real-place clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30998-L31006) of the proposed Ramanujan–Selberg theorem gives the lower bound $1/4$ in the classical weight-zero interpretation. Its alternative needs a weight of absolute value at least two. Under that input (2) is empty for all these congruence surfaces. In particular $s/\sqrt L\to\infty$ suffices without a proportional-to-$L$ lower bound. We use only that classical interpretation and give no Lean proof of the transfer. An independent estimate proving (10) would suffice as well.

The two geometric regimes can differ. Take principal levels $p$ at large unramified primes, then at an additional prime $q$ retain the inverse image inside that level of the cyclic subgroup generated by the reduction of a shortest geodesic element. Choose $q$ with $\log q\sim(\log p)^{3/2}$ by Bertrand's postulate. By strong approximation [9] for the simply connected norm-one group, noncompact at infinity, simultaneous reduction at the two split primes surjects onto the two special linear groups. Indeed the local maximal order groups there are $\mathrm{SL}_2(\mathbb Z_p)$ and $\mathrm{SL}_2(\mathbb Z_q)$, and one imposes the open integral conditions elsewhere. Work with the norm-one lifts before projecting, changing indices at most by a factor of two. The first index is of order $p^3$. The second is between constant multiples of $q^2$ and $q^3$ by the split, nonsplit and unipotent element orders in $\mathrm{SL}_2(\mathbb F_q)$, all at most $2(q+1)$. The original shortest geodesic survives, and passing to a cover cannot shorten it. Thus $s$ is of order $\log p$ while $L$ is of order $(\log p)^{3/2}$. Here $s/\sqrt L\to\infty$ but $s/L\to0$. This separates the sufficient geometric conditions. It does not imply that the stronger hypothesis is necessary.

## Numerical checks and limits

We enumerated every permutation through seven labels and independently multiplied the cycle generating functions for all 64 pairs of thresholds in a seven-particle gas with three excited modes of weights $1/2,1/3,1/4$. At $k=5,m=3$ the joint probability is $130048668/141710965\approx0.917704$. The product of the marginals is about $0.897882$. This rejects finite-size independence.

With $\beta=4$, direct quadrature of (4) gives $\rho_c\approx0.00696774$ and $v_c\approx0.00852380$. To isolate the heat-trace approximation we integrated the **plane** density, with $V$ chosen to set $A(k)=1$ and $m$ the smallest positive integer with $B(m)\le1$. The ratios below compare the plane mean counts to $A(k)$ and $B(m)$.

| $k$ | $m$ | Occupation ratio | Cycle ratio | Bound factor in (9) for the plane |
|---:|---:|---:|---:|---:|
| 32 | 30 | 0.96413 | 0.92095 | 0.11940 |
| 256 | 251 | 0.99523 | 0.98946 | 0.02622 |
| 4096 | 4089 | 0.99970 | 0.99934 | 0.00210 |

**How slowly the correlation fades.** We added the following numbers in revision. They are not part of the replay script. Take $\beta=4$ and independent modes spread with the plane density, so that $\Pr(Q<k,C<m)=\exp\bigl(V\int\log P_r(k,m)\,d\nu(r)\bigr)$, where $P_r(k,m)$ is the probability that a mode at $r$ has fewer than $k$ particles and no cycle of length $m$ or more. We computed $P_r$ exactly from the recurrence for the longest cycle of a random permutation and summed over all thresholds.

| $\log V$ | Mean of $Q-C$ | Correlation of $Q$ and $C$ |
|---:|---:|---:|
| 11.5 | 1.01 | 0.57 |
| 20 | 1.84 | 0.38 |
| 50 | 3.11 | 0.19 |
| 100 | 3.95 | 0.11 |
| 300 | 5.17 | 0.05 |

A direct simulation with 20,000 samples of the 33,994 lowest modes at $V=10^5$ gave correlation 0.57. Conditioning on $S\le M_V$, the critical window at $z=0$, changes it by about 0.01. With the 101,983 lowest modes at $V=3\times10^5$ both values were near 0.54. The modes left out are essentially empty. This is a model spectrum and not the spectrum of an actual surface. In a run of this size the longest excited cycle still carries much of the information about the fullest excited state, and the mean gap between them is about one particle.

An integration by parts replacing $\tanh$ by $\operatorname{sech}^2$ gives a second heat integral. The computation supplies scale checks, without generating a compact surface spectrum. Lean checks the small-cycle recurrence, the exact seven-particle fraction and the algebra for the overlap and finite geometric moments. The spectral and distributional arguments remain written proofs.

## References

1. M. Lemm and O. Siebert, [Bose-Einstein condensation on hyperbolic spaces](https://arxiv.org/abs/2202.01538), §§1–2.
2. W. Sun, [Macroscopic Feynman cycles and Poisson–Kingman universality in Bose condensation](https://arxiv.org/abs/2607.04264v2), §§1–2.
3. M. B. Kruk et al., [On the fluctuations of the number of atoms in the condensate](https://arxiv.org/abs/2502.10880).
4. S. Augustynowicz et al., [Ensemble-dependent condensate statistics and correlations in an ideal Bose gas](https://arxiv.org/abs/2610.36118).
5. J. Marklof, [Selberg's trace formula, an introduction](https://arxiv.org/abs/math/0407288), Theorem 4 and Corollary 1.
6. H. Jacquet and R. P. Langlands, *Automorphic Forms on GL(2)*, Lecture Notes in Mathematics 114, 1970, global correspondence.
7. A. Selberg, *On the estimation of Fourier coefficients of modular forms*, Proc. Sympos. Pure Math. 8, 1965, pp. 1–15. See also [1, §2.2].
8. M. Katz, M. Schaps and U. Vishne, [Logarithmic growth of systole of arithmetic Riemann surfaces along congruence subgroups](https://arxiv.org/abs/math/0505007), Theorem 6.1.
9. V. Platonov and A. Rapinchuk, *Algebraic Groups and Number Theory*, 1994, Chapter 7, strong approximation.
10. M. Holzmann and W. Krauth, [Transition temperature of the homogeneous, weakly interacting Bose gas](https://arxiv.org/abs/cond-mat/9905198), Physical Review Letters 83, 2687 (1999), Eq. (11).
