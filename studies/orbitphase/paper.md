## Abstract

A sensor is applied repeatedly under a normal linear evolution, with each measurement vector normalized to unit length. Which fixed eigenvalues allow stable recovery? Suppose the number of modes whose squared modulus lies between $1-2^{-k}$ and $1-2^{-k-1}$ is $O(2^k)$. We give necessary and sufficient conditions using the full complex spectrum. We also characterize every possible prescription of the total squared sensitivity to each eigenmode. The main identity recovers the logarithm of the unnormalized orbit energy, up to bounded error, from cumulative modal sensitivities. This permits a sharp interpolation test. When only the radii are fixed, a golden-angle rotation and a binary digit reversal both attain the minimum density for every sensitivity prescription at once. For equal sensitivity the threshold is exactly one, excluded. In contrast, independent uniform phases almost surely preclude a normalized frame for every sensor, even after dropping the annular count assumption.

## 1. What does angular placement control?

Let $T$ act on $\ell^2$ by $Te_j=\lambda_j e_j$, where $0<|\lambda_j|<1$ and $|\lambda_j|\to1$. For a nonzero sensor $g$ consider
$$
x_n=\frac{T^n g}{\|T^n g\|},\qquad n=0,1,\ldots .
$$
Stable recovery means the frame inequalities
$$
A\|v\|^2\le\sum_{n\ge0}|\langle v,x_n\rangle|^2\le B\|v\|^2
\tag{1}
$$
for every $v$ and some $0<A\le B<\infty$. The lower bound controls the amplification of additive measurement errors in least-squares reconstruction. The normalization assumes access to measurements at unit sensor norm. It does not model the cost of amplifying a weak raw signal.

The total squared response to mode $j$ will be called its exposure,
$$
q_j(g)=\sum_n|\langle e_j,x_n\rangle|^2 .
\tag{2}
$$
If (1) holds then $A\le q_j(g)\le B$. Matching these diagonal values does not suffice for (1). The columns can be nearly parallel.

[Krishtal and Pfander, Theorem 1](https://arxiv.org/abs/2606.20848) answered a conjecture about the very existence of normalized orbit frames by constructing one in June 2026. [Tian, Theorems 2.3 and 4.5](https://arxiv.org/abs/2609.23804) reduced the normal-operator problem to diagonal data after rescaling, and classified possible essential spectra as closed subsets of the unit circle of positive length. That paper, p. 2, also identifies the unsolved problem of characterizing the spectral measures. [Tian, second paper, Proposition 3.1 and Theorem 4.3](https://arxiv.org/abs/2610.19545) proved that prescribed radii admit some choice of phases and sensor exactly when $\sum_j(1-|\lambda_j|^2)=\infty$, obtaining nearly equal frame bounds with a sufficiently large common exposure. We use the balancing idea from that paper. See also [Yu, Theorems 3.6 and 3.8](https://arxiv.org/abs/2511.15625) on scalable iterative systems.

Here we keep *all* the complex eigenvalues fixed. We ask which sensors work, when any sensor exists, and which exposures are achievable. For spectra in the following broad count regime the answers are explicit. We then optimize the placement of the phases and compare with independent sampling of them. The latter question has a negative answer for arbitrary radii.

### Definitions

Put
$$
s_j=1-|\lambda_j|^2,\qquad t_j=1/s_j,\qquad
t_z=(1-|z|^2)^{-1},\qquad
\rho(z,w)=\frac{|z-w|}{|1-\bar w z|}.
$$
Call the eigenvalues separated if $\inf_{i\ne j}\rho(\lambda_i,\lambda_j)>0$. Write
$$
F_q(t)=\sum_{t_j\le t} q_j s_j,\qquad F(t)=\sum_{t_j\le t}s_j .
$$
A prescription $q=(q_j)$ is always assumed bounded above and bounded away from zero. Except in §7 we work under the annular count condition
$$
D=\sup_{t\ge1}\big(F(2t)-F(t)\big)<\infty.
\tag{3}
$$
This is equivalent to the order bound in the abstract, with either consistent boundary convention. It includes every separated sequence. Indeed in a shell $s_j\asymp d$ separation implies ordinary distance at least $c d$, and disjoint disks of radius a small multiple of $d$ fit in an annulus of area $O(d)$.

When $F$ is unbounded define
$$
\mathcal D_q=
\limsup_{L\to\infty}\frac1L\sup_{|z|<1}
\sum_{F_q(t_j)\le F_q(t_z)+L}\big(1-\rho(z,\lambda_j)\big).
\tag{4}
$$
Write $\mathcal D$ when $q_j=1$. For constant $q_j=Q$, $\mathcal D_q=\mathcal D/Q$. The sum in (4) measures angular crowding relative to the accumulated radial mass. Counting only the eigenvalues in each annulus loses this information.

### Results

**Theorem 1 (fixed spectrum).** Under (3), a normalized orbit frame with prescribed exposures $q_j$ exists if and only if
$$
F(\infty)=\infty,\qquad
\inf_{i\ne j}\rho(\lambda_i,\lambda_j)>0,\qquad
\mathcal D_q<\tfrac12 .
\tag{5}
$$
Here and below $F(\infty)$ denotes the limit as $t\to\infty$.

* For a given sensor $g$, (1) holds exactly when its exposures (2) are bounded above and bounded away from zero, and (5) holds for these exposures.
* Some sensor works exactly when $F$ is unbounded, the eigenvalues are separated and $\mathcal D<\infty$. The possible common exposures are then exactly $Q>2\mathcal D$.
* When (5) holds one can use the explicit sensor with squared coordinate magnitudes
$$
w_j^*=s_j e^{-F_q(t_j)} .
\tag{6}
$$
It gives a frame. Its exposures may differ from the prescription. Exact balancing is given in §3. Every exactly balanced choice has squared magnitudes comparable to (6) by positive constants independent of $j$.

For the explicit sensor in (6) the test (5) is also necessary for a frame, whether or not the resulting exposures equal $q$.

**Theorem 2 (design).** Suppose (3) holds and $F$ is unbounded. Order the radii nondecreasingly, keeping the prescribed exposures attached to their modes. For each prescription the minimum possible $\mathcal D_q$ over all choices of phases is
$$
\frac12\limsup_{L\to\infty}\frac1L\sup_{t\ge1}
\sum_{\substack{t_j>t\\F_q(t_j)\le F_q(t)+L}}s_j .
\tag{7}
$$
Either of the following rules, given in turns with $\lambda_j=|\lambda_j|\exp(2\pi i\theta_j)$, attains this minimum *simultaneously* for every prescription and gives separated eigenvalues.

1. Use $\theta_j=j(\sqrt5-1)/2$ modulo one.
2. For $j=\sum_{l\ge0} b_l2^l$ with binary digits $b_l$, use $\theta_j=\sum_{l\ge0} b_l2^{-l-1}$.

Both conclusions persist for arbitrary angular errors bounded by $c s_j$ turns for a sufficiently small fixed $c>0$ depending on (3). In particular $\mathcal D=1/2$ for these designs. Every common exposure $Q>1$ works and no choice of phases can attain $Q\le1$ under the stated assumptions. This is a threshold for existence. It supplies no claim of good conditioning as $Q$ decreases to one.

For example take $|\lambda_j|^2=j/(j+1)$, $j\ge1$. For either phase rule, sensors with $|g_j|^2=(j+1)^{-(Q+1)}$ and $Q>0$ give frames exactly for $Q>1$, since $F(t_j)=\log(j+1)+O(1)$. To use comparability here, replacing squared magnitudes by comparable ones multiplies the measurement matrix on each side by bounded invertible diagonal operators. This follows immediately by comparing the norms $\|T^ng\|$ termwise.

**Theorem 3 (random phases).** For *any* list of radii in $(0,1)$ tending to one, independent uniform phases almost surely give no normalized orbit frame for any sensor. This also holds for independent identically distributed phases of any common law, and for independent, possibly different phase laws having densities bounded by a common constant with respect to uniform measure. Thus even independent jitter of fixed positive width with bounded densities can destroy the possibility of any stable design in this infinite model.

The proofs distinguish three effects. The modal exposures force a particular moment scale. An interpolation theorem then gives the strict threshold. Finally, an independent obstruction to small angular spacings remains valid even for spectra so dense that the interpolation argument no longer applies.

## 2. Exposure determines the size of the orbit

Take $w_j=|g_j|^2$ with $\sum_j w_j=1$. Write
$$
m_n=\|T^ng\|^2=\sum_j w_j(1-s_j)^n,\qquad
p_j(n)=\frac{w_j(1-s_j)^n}{m_n},\qquad
u_n=\sum_j s_jp_j(n)=1-\frac{m_{n+1}}{m_n}.
\tag{8}
$$
The $p_j(n)$ sum to one in $j$ and to $q_j(g)$ in $n$. We use $q_j$ for these actual exposures throughout this section.

**Lemma 4 (cumulative identity).** Under (3), if $0<a\le q_j\le b<\infty$, then $F$ diverges, and uniformly for integers $N\ge1$,
$$
-\log m_N=F_q(N)+O(1),\qquad
w_j\asymp s_j e^{-F_q(t_j)} .
\tag{9}
$$
In addition $m_{2N}\gtrsim m_N$. All comparison constants here can depend on the spectrum and bounds.

**Proof.** By monotone tilting, the sum of $p_j(n)$ over any initial segment of the modes ordered by decreasing $s_j$ is nonincreasing in $n$. Indeed going to the next time multiplies by $1-s_j$ and divides by the common average. This also gives monotonicity of $u_n$, either by summing over thresholds or by log convexity of $m_n$. As $m_N\to0$ and $u_n\le u_0<1$, we have $\sum_n u_n=\infty$. By (8) this sum is $\sum_j s_j q_j$, proving divergence of $F$.

The count condition gives
$$
\#\{j:t_j\le t\}\le C t\quad(t\ge1)
\tag{10}
$$
by summing dyadic shells. At time $N$ the total mass assigned to $s_j\ge K/N$ is at most $C b/K$. In fact there are at most $C N/K$ such modes and the total exposure of this set bounds $(N+1)$ times its mass at $N$ by monotonicity. Choose $K$ large enough that the mass is below $1/2$. Then
$$
\frac{m_{2N}}{m_N}=\sum_j p_j(N)(1-s_j)^N\ge\tfrac12(1-K/N)^N
$$
for $N\ge 2K$. This gives the doubling bound, adjusting for the finitely many smaller indices. Hence
$$
\frac{m_N}{m_{N+l}}\le C(1+l/N)^C,\qquad u_N=O(1/N).
\tag{11}
$$
The first follows by iteration. For the second, sum $u_n$ from $\lfloor N/2\rfloor$ through $N-1$, bound the sum by the logarithm of the corresponding moment ratio and use monotonicity.

By (11), $\sum u_n^2<\infty$ and therefore $-\log m_N=\sum_{n<N} u_n+O(1)$. Modes with $t_j>N$ contribute at most one to this last sum. For $t_j\le N$ their missing tails satisfy
$$
s_j\sum_{n\ge N}p_j(n)
\le C p_j(N)s_j\sum_{l\ge0}e^{-ls_j}(1+l/N)^C
\le C' p_j(N),
\tag{12}
$$
since $Ns_j\ge1$. Sum in $j$ to obtain the first identity in (9). For $N=\lfloor t_j\rfloor$ one has
$$
\sum_{n\ge0}\frac{(1-s_j)^n}{m_n}\asymp \frac1{s_jm_N}.
\tag{13}
$$
Indeed the upper estimate uses monotonicity up to $N$, then (11) and $Ns_j\ge1/2$. For the lower estimate sum over $N\le n<2N$ for $t_j\ge2$, absorbing the finite remaining modes into constants. Multiplying by $w_j$ gives $q_j$. Since $F_q(t_j)-F_q(N)$ is bounded by (3), this proves (9).

**Converse estimate for (6).** Given the prescription with $0<a\le q_j\le b$, assume (3) and divergence of $F$. The numbers (6) are summable. Their moments satisfy $m_N^*\asymp e^{-F_q(N)}$ and hence $m_{2N}^*\gtrsim m_N^*$. To see this, group equal $t_j$ into a jump of $F_q$. Its size is bounded by $bD$. Thus
$$
\sum_{t_j>N}s_j e^{-F_q(t_j)}
\asymp\int_{F_q(N)}^\infty e^{-v}\,dv .
$$
This is a right-endpoint sum with bounded jump sizes and weights between the factors $1/b$ and $1/a$ times the jumps. For $N\ge2$ multiplying those terms by $(1-s_j)^N$ retains at least a quarter. For the other terms group $N/2^{l+1}<t_j\le N/2^l$. The damping is at most $e^{-2^l}$ while $F_q(N)-F_q(t_j)\le bD(l+1)$ and each group's unweighted $s_j$ sum is bounded by $D$. The desired estimates follow, with the first indices again absorbed into constants. Formula (13) now shows that the actual exposures for (6) are bounded above and away from zero.

## 3. Balancing arbitrary prescribed exposures

The finite problem is classical positive matrix scaling. See [Marshall and Olkin](https://doi.org/10.1007/BF02170999) and [Rothblum and Schneider, Theorem 2(a)–(b)](https://people.math.wisc.edu/hans/paper_archive/scanned_papers/hs097.pdf#page=7). [Tian II, Lemma 2.1 and Proposition 3.1](https://arxiv.org/abs/2610.19545) uses this scaling and a limit to give equal positive integer exposures. We adapt the rounding and infinite limit to varying real exposures. We include a direct proof of the finite step.

Suppose only that $F$ diverges and $0<a\le q_j\le b<\infty$. Order the radii nondecreasingly. In the first $J$ coordinates take $N_J=\lceil\sum_{j\le J}q_j\rceil$ rows and targets $q_j^{(J)}=q_j N_J/\sum_{i\le J}q_i$. Indeed the positive matrix with entries $q_j^{(J)}/N_J$ has the required margins and the same support as the matrix with entries $(1-s_j)^n$. Minimize
$$
\sum_{n=0}^{N_J-1}\log\!\left(\sum_{j\le J} e^{y_j}(1-s_j)^n\right)
-\sum_{j\le J}q_j^{(J)}y_j
$$
modulo common translations of all $y_j$. In the gauge $\max y_j=0$, the first sum is bounded below for fixed $J$, and the negative linear term tends to infinity if any $y_j\to-\infty$. A minimizer exists and by translation invariance it is an unconstrained minimum. Differentiation gives exactly the finite target exposures for $w_j^{(J)}=e^{y_j}/\sum_i e^{y_i}$.

Extend by zeros and take a subsequence converging at each coordinate to $w_j$. Put $a_0=1-\sum_j w_j\ge0$. For fixed $n$, the moments tend to $a_0+m_n$ with $m_n=\sum_jw_j(1-s_j)^n$, since $1-(1-s_j)^n\to0$ as $j\to\infty$. These limiting denominators are positive. Fatou's lemma gives
$$
\sum_{n\ge0}\frac{w_j(1-s_j)^n}{a_0+m_n}\le q_j .
$$
No finite prefix of $w$ can sum to one, since summing this inequality over that prefix would give infinite total exposure on the left. For any fixed $j$ choose $l\ge j$ with $|\lambda_{l+1}|>|\lambda_j|$. A positive mass of the finite weights stays beyond $l$ for all sufficiently large $J$. The finite fractions, extended by zero for $n\ge N_J$, are thus dominated by $C_j(|\lambda_j|/|\lambda_{l+1}|)^{2n}$. Dominated convergence gives equality for every $j$, in particular $w_j>0$. Finally
$$
\infty=\sum_j s_jq_j=\sum_{n\ge0}\frac{m_n-m_{n+1}}{a_0+m_n},
$$
which would be finite if $a_0>0$. Hence $a_0=0$ and the weights realize the prescription. No phase information has been used.

## 4. The strict threshold

We now prove Theorem 1. Use either weights with the prescribed actual exposures or (6). The preceding sections show that the actual exposures are bounded above and away from zero, and
$$
m_N\asymp e^{-F_q(N)},\qquad m_{2N}\gtrsim m_N
\tag{14}
$$
in either case.

We use the weighted kernel formulation of [Tian I, (2.5), (2.7)–(2.9) and Theorem 2.5](https://arxiv.org/abs/2609.23804). If any eigenvalues repeat, their proportional observation columns preclude the lower bound, so we may take the atoms distinct.

Consider the Hilbert space of analytic functions on the unit disk with squared norm $\sum_n m_n |a_n|^2$ for power series coefficients $a_n$. Evaluation at each interior point is bounded by (11), which gives polynomial growth of $1/m_n$. The reproducing kernel at $\lambda$ has coefficients $\bar\lambda^n/m_n$. In orthonormal monomial coordinates, multiplying that kernel by $\sqrt{w_j}$ at $\lambda_j$ gives exactly the corresponding column of the observation matrix up to a constant phase. Its squared norm is the actual exposure. The weighted kernels satisfy the Riesz inequalities with the same bounds as in (1). Their norms are uniformly above zero and bounded, so we may equivalently test the unit-norm kernels for the Riesz property, allowing the bounds to change. Equivalent analytic space norms preserve this condition by the corresponding equivalence on evaluation functionals in the dual spaces.

### Matching a radial Bergman norm

We use [Seip, *Interpolation and sampling in small Bergman spaces*, Theorem 2(I)](https://arxiv.org/abs/1106.3847). The relevant scale of analytic norms is given there by (1)–(3). To check the weight hypothesis directly, choose a sufficiently large integer $h_0$ and set
$$
W(x)=C_0(1+\epsilon x)\sum_j\frac{w_j}{s_j}
      \psi\!\left(\frac{1-x}{s_j}\right),\qquad
\psi(v)=\frac{v^{h_0}}{(1+v)^{h_0+2}},\qquad 0\le x<1 .
$$
Here $0<\epsilon<1$ and $C_0$ normalizes the integral to one. The series converges locally uniformly since $\psi(v)=O(v^{-2})$ for large $v$. The weight is positive, continuous and integrable, and $W(1-d)\gtrsim W(1-2d)$ for $0<d\le1/2$ since $\psi(v)\ge2^{-h_0}\psi(2v)$.

Writing $N=\lfloor1/d\rfloor$, we have
$$
\int_{1-d}^1W(x)\,dx\asymp
\sum_j w_j\min(1,(d/s_j)^{h_0+1})\asymp m_N .
\tag{15}
$$
For the second comparison the lower estimate follows from $(1-s_j)^N\le e^{-s_j/(2d)}$. For the upper estimate, the total $w_j$ mass for $s_j\le d$ is $O(m_N)$ for $d\le1/2$. On $2^l d<s_j\le2^{l+1}d$ it is $O(2^{Cl}m_N)$ by the same argument at scale $2^{l+1}d$ and doubling. The largest scales are covered by the polynomial bound on $1/m_N$ and the finite total mass. Choose $h_0+1>C$ to sum. The estimates for $d>1/2$ only affect constants.

It follows that the squared monomial norms for the Bergman area weight $W(|z|)$ are comparable to $m_n$. In fact integrate $x^{2n+1}W(x)$ first over $1-x\le1/n$ for the lower bound when $n\ge2$, and then over the successive dyadic shells for the upper bound. By (15) their masses grow at most geometrically in the shell index while the monomial decays as $e^{-2\cdot2^l}$. Thus the two analytic norms are equivalent.

### Applying the interpolation theorem

Define $R_l$ by $\int_{R_l}^1W(x)\,dx=2^{-l}$, $l\ge0$, and let $n(z)$ satisfy $R_{n(z)}\le |z|<R_{n(z)+1}$. We may avoid all ties $R_l=|\lambda_j|$ by the choice of $\epsilon$. For each strictly interior positive radius the normalized tail integral increases strictly with $\epsilon$ since the mean of $x$ on the tail exceeds its full mean. From (14)–(15),
$$
n(z)\log 2=F_q(t_z)+O(1)
\tag{16}
$$
uniformly. Indeed $(1-|z|)^{-1}$ and $t_z$ differ by a factor at most two, and rounding and such fixed factors change $F_q$ by bounded amounts under (3).

Seip's interpolation criterion is separation and
$$
\limsup_{m\to\infty}\frac1m
\sup_z\sum_{|\lambda_j|\le R_{n(z)+m}}\big(1-\rho(z,\lambda_j)\big)
<\frac{\log 2}{2}.
\tag{17}
$$
To specify the operator interpretation, a Riesz sequence of normalized kernels gives a bounded evaluation map onto $\ell^2$ after dividing each value by its kernel norm. Conversely (17) with separation gives interpolation, and finiteness of this density gives boundedness of that map by Seip's Lemma 1 and kernel estimate (6) there. The adjoint of a bounded surjection is bounded below. This proves the equivalence we use, including both frame bounds.

By (16) the sum in (17) is sandwiched between the sums of (4) with $L=m\log2\pm C$. The bounded shift has no effect on the upper density because the sums are monotone in $L$. The left side of (17) is therefore $(\log2)\mathcal D_q$. This proves (5) for the prescribed or given sensor and the explicit choice. If some sensor works then $q_j(g)\le B$ implies $\mathcal D\le B\mathcal D_q<\infty$ by comparing increments of $F$ and $F_q$. Conversely finite $\mathcal D$ allows any constant prescription $Q>2\mathcal D$. Theorem 1 follows.

### A version using arcs only

For existence of *some* sensor one can replace the finiteness test by an angular counting rule. With (3) and separation, $\mathcal D<\infty$ exactly when there is a common $C$ such that for every arc $I$ of the circle, of length $|I|$ in turns, and every $v\ge u\ge1$,
$$
\sum_{\substack{u<t_j\le v,\ \theta_j\in I\\s_j\le |I|}}s_j
\le C |I|\big(1+F(v)-F(u)\big).
\tag{18}
$$
Here angles are taken modulo one. To see necessity, first use $t_z=1/|I|$ at the center of $I$. For every term with $s_j\le|I|$ one has $1-\rho(z,\lambda_j)\gtrsim s_j/|I|$, by
$$
1-\rho(z,\lambda_j)^2=\frac{s_js_z}{|1-\bar\lambda_j z|^2},\qquad s_z=1-|z|^2 .
\tag{19}
$$
If $u\le t_z$, (4) gives (18) by taking $L$ at least $F(v)-F(u)$ and at least a sufficiently large fixed constant. If $u>t_z$, cover $I$ by $O(u|I|)$ arcs of length $1/u$ and apply the first case.

Conversely fix $z$ with $d=s_z$. For a shell $a/2<s_j\le a$ with $a\gtrsim d$ and $t_j\le t_z$, separation gives at most a constant number of modes in each angular interval of length $a$ by planar packing. Formula (19) gives a sum $O(d/a)$ over that shell by summing the angular tails $\sum_{l\ge0}(1+l^2)^{-1}$. Thus all $t_j\le t_z$ contribute $O(1)$. For the remaining modes in (4), take $u=t_z$ and $v$ the largest included $t_j$. On angular intervals of length $d$ formula (18) bounds the $s_j$ mass by $C d(1+L)$. Applying (19) and summing the same angular tails gives $O(1+L)$, as required. This argument uses the elementary uniform comparison
$$
|1-r e^{2\pi i x}|\asymp 1-r+\|x\|_{\mathbb R/\mathbb Z},\quad 0\le r\le1 .
$$

## 5. Two deterministic phase rules

The two phase lists are classical low-discrepancy sequences, the golden-ratio Kronecker sequence and the base-two van der Corput sequence. See [Clément, pp. 1–2](https://arxiv.org/abs/2406.18132) and [Spiegelhofer, p. 1](https://arxiv.org/abs/1710.01560). We spell out the grid estimates because the Poisson sums must be controlled on consecutive blocks at scales depending on the test point.

We prove Theorem 2. First fix $t=t_z$ and average the sum of (4) over the angle of $z$. Write $d=1/t$. For $s_j<d$, the angular mean of (19) equals
$$
\frac{d s_j}{d+s_j-ds_j}\ge s_j-\frac{s_j^2}{d}.
$$
This follows by integrating the two geometric series for the reciprocal squared denominator. The total of $s_j^2/d$ on $s_j<d$ is bounded uniformly by (3), by dyadic summation. Since $1-\rho\ge(1-\rho^2)/2$, averaging gives (7) as a lower bound on $\mathcal D_q$ for *any* phases.

### Angular estimates for the two rules

Write $\|\cdot\|_{\mathbb T}$ for distance to the nearest integer. Both sequences of angles in Theorem 2 satisfy
$$
\min_{1\le i<j\le N}\|\theta_i-\theta_j\|_{\mathbb T}\ge c_0/N.
\tag{20}
$$
For the binary rule the first $N$ points are distinct on a grid of size at most $2N$ by reversing their digits. For the rotation $\alpha=(\sqrt5-1)/2$ this is the elementary bound $\|n\alpha\|_{\mathbb T}\gtrsim 1/n$, obtained by evaluating $x^2+x-1$ at the nearest rational of denominator $n$ and using the other root. By (10), (20) gives separation of the complex eigenvalues when the $s$ values are comparable and small. When their ratio is at least two, radial distance alone gives separation by (19) or the formula for $\rho$. The finite inner modes do not affect this property. This reasoning also gives separation after errors of at most $c s_j$ turns, for $c$ sufficiently small depending only on the count bound and (20).

For $0\le r<1$ set
$$
P_r(x)=\frac{1-r^2}{|1-r e^{2\pi i x}|^2},\qquad d=1-r^2 .
$$
It has integral one in turns, total variation $O(1/d)$, and $P_r(x)\lesssim d/(d^2+\|x\|_{\mathbb T}^2)$. For the unperturbed angles we claim that for every block $J$ of $m$ consecutive indices and every $\theta$,
$$
\left|\sum_{j\in J} P_r(\theta_j-\theta)-m\right|
\le C\frac{1+\log(1+m d)}d.
\tag{21}
$$

For the binary points an index interval starting at a multiple of $2^a$ with length $2^a$ is a translated equally spaced grid, by separating the first $a$ digits from the others. Its point count on any arc differs from length times population by a bounded constant. The discrepancy in its Poisson sum is therefore $O(1/d)$ by integration against the variation of $P_r$. Decompose a consecutive block into aligned dyadic blocks, using at most two of each size by taking maximal contained blocks. Above size $1/d$ there are $O(1+\log(1+md))$ blocks. The shorter pieces are contained in the at most two partial boundary cells at the first dyadic size at least $1/d$. Their total contribution to the positive sum and their count are $O(1/d)$ by the grid bound.

For the rotation, a consecutive block of Fibonacci length $M$ likewise has bounded discrepancy in *count* on every arc. Indeed for consecutive Fibonacci numbers $p,M$ the elementary recurrence gives $|\alpha-p/M|\le 1/M^2$, and the points are within $1/M$ of a translated grid. Greedily subtract Fibonacci lengths from $m$ down to lengths at least $1/d$, using at most one of each and thus $O(1+\log(1+md))$ such lengths. The remaining consecutive piece has length $O(1/d)$, hence its points have spacing $\gtrsim d$ by the rotation bound applied to differences. Its Poisson sum is $O(1/d)$ by the displayed decay. This proves (21) for both rules.

### Weighted angular sums

Fix a test point $z=r e^{2\pi i\theta}$. The contribution of $t_j\le t_z$ to (4) is uniformly bounded by the inward shell estimate following (19). For $t_j>t_z$, the inclusion rule in (4) selects a consecutive range in the radial ordering. In a shell $a/2<s_j\le a\le d$, intersected with this range, there are at most $C/a$ points. In the unperturbed design, (21) and partial summation over the decreasing weights $s_j$ give
$$
\left|\sum_{\rm shell}s_j P_r(\theta_j-\theta)-\sum_{\rm shell}s_j\right|
\le C\frac a d \big(1+\log(1+C d/a)\big).
\tag{22}
$$
All constants are independent of the endpoints of the range. In particular the weighted Poisson sum on such a shell is bounded.

Replacing $r$ by $r|\lambda_j|$ in the denominator of $P_r$ changes it by a relative $O(s_j/d)$, because each denominator before squaring has modulus at least $1-r\ge d/2$ and the change is at most $s_j$. A phase error of at most $c s_j$ has the same order of effect. Thus (19) equals $s_jP_r(\theta_j-\theta)(1+O(s_j/d))$, with the Poisson kernel taken at the original angle. Moreover $1-\rho^2\le4s_j/d$ and
$$
1-\rho=\tfrac12(1-\rho^2)+\tfrac12(1-\rho)^2.
$$
The total cost of these replacements on the shell is $O(a/d)$. Apply (22) and sum over $a=d, d/2,\ldots$. The errors are summable and we obtain, uniformly in $z,L$,
$$
\sum_{F_q(t_j)\le F_q(t_z)+L}(1-\rho(z,\lambda_j))
=\tfrac12\sum_{\substack{t_j>t_z\\F_q(t_j)\le F_q(t_z)+L}}s_j+O(1).
\tag{23}
$$
This proves (7), including the perturbation statement. For unit exposures the sum on the right before multiplication by $1/2$ is between $L-D$ and $L$, because the jumps of the divergent $F$ are at most $D$. Thus $\mathcal D=1/2$ and the common-exposure assertion follows from the strict inequality in Theorem 1.

## 6. Matching both marginal descriptions can still fail

We give two operators with identical radii and full unit circle as essential spectrum. Both are separated. For one the common exposures are exactly $Q>1$. For the other no sensor works.

For $k\ge2$ take $\lfloor 2^k/k\rfloor$ modes with $s_j=2^{-k}$. The total radial mass diverges and (3) holds. For the first sequence use the golden-angle prescription. Its angles fill the circle densely in every tail, as follows for example from the Fibonacci grids, so the claim follows from Theorem 2.

For the second sequence take any sequence of centers $\gamma_m$ dense in every tail on the circle. For $2^m\le k<2^{m+1}$ place the modes at level $k$ on an equally spaced grid in the arc of length $2^{-m}$ centered at $\gamma_m$. Use the centers of equal subintervals of the arc. The angular spacing within each shell is at least $2^{-k}$ since $k\ge2^m$. Radial ratios separate different shells. The essential spectrum is again the whole circle.

Apply (18) to that arc and the range $2^{2^m-1}<t_j\le2^{2^{m+1}-1}$. Its radial mass tends to $\log 2$, by summing $1/k$ and the summable rounding errors. All these modes are inside the test arc with $s_j\le2^{-m}$. The right side of (18) tends to zero for every fixed $C$. Thus no normalized orbit frame exists. Angular crowding across multiple decay scales can matter even when pairwise gaps and both separate spectral descriptions appear favorable.

## 7. Independent angles fail, even beyond (3)

For random uniform angles, the failure of ordinary pseudohyperbolic separation in the divergent case is already implicit in Cochran's criterion, recalled in [Chalmoukis, Hartmann, Kellay and Wick, Theorem 1.3](https://arxiv.org/abs/1904.12529). Indeed if the shell counts are $M_k$, then $\sum_k2^{-k}M_k=\infty$ implies $\sum_k2^{-k}M_k^2=\infty$. Ordinary separation was necessary here *under* (3). To remove (3) we need a different gap estimate, since the normalized columns can resolve distances much smaller than the radial defect.

### A gap forced by finite exposure

Order $s_j$ nonincreasingly and suppose (1) holds. Divergence of $\sum_j s_j$ still follows by (8), without any count hypothesis. Suppose $s_i\ge s_{m+1}+d$ with $d>0$. By the monotone prefix argument of §2, at every $n\ge n_0=\lceil 2mB\rceil$ the first $m$ modes have total mass at most $1/2$. Thus
$$
\frac{m_{n+l}}{m_n}\ge\tfrac12(1-s_{m+1})^l,\qquad
p_i(n+l)\le 2e^{-dl}p_i(n)\quad(n\ge n_0).
$$
Taking $H=\lceil(\log 4)/d\rceil$ and summing over successive blocks of length $H$ gives
$$
\sum_{n\ge0}n^2p_i(n)\le C B(n_0+H)^2 .
\tag{24}
$$
Indeed the total in block $k$ after $n_0$ is at most $B2^{-k}$ and its last index is below $n_0+(k+1)H$.

For two such modes $i,j$ with moduli at least $1/2$, choose $i$ of larger modulus. Test the two columns in (1) after scaling the other coefficient to make their sensor factors agree, subtracting them with the phase matched at $n=0$. The coefficient on $i$ has modulus one, so the squared norm is at least $A$. But $|\lambda_i^n-\lambda_j^n|\le n|\lambda_i-\lambda_j||\lambda_i|^{n-1}$ gives the upper bound $4|\lambda_i-\lambda_j|^2\sum_n n^2 p_i(n)$. Consequently
$$
|\lambda_i-\lambda_j|\ge\frac{c(A,B)}{m+1/d}.
\tag{25}
$$
This lower bound is independent of the actual sensor apart from its frame bounds.

### Counting collisions in cells

We record a probability estimate. Deterministically split $J$ points into $R$ groups with $R=o(J)$. Divide the circle into $M$ equal cells. If
$$
J^2/(RM)\longrightarrow\infty,
\tag{26}
$$
then with probability tending to one there is a pair in the same group and the same angular cell, for either class of independent laws in Theorem 3.

For identical laws, a group of $l$ points has probability of all distinct angular cells at most $\prod_{i=0}^{l-1}(1-i/M)$ for $l\le M$, and zero otherwise. Indeed the probability is $l!$ times the elementary symmetric polynomial in the cell probabilities, maximized by uniform probabilities by pairwise averaging. Multiply over groups and use $\sum l(l-1)\ge J^2/R-J$ to prove the estimate.

For possibly different densities bounded by $C$, let $X$ count same-cell pairs within groups. In a group of size $l$ the expected count is at least $(l^2-Cl)/(2M)$ by summing the squares of the total cell probabilities and subtracting the individual squared probabilities. The expectation is at most $Cl^2/(2M)$. Disjoint pairs are independent, and two pairs sharing an index have joint probability at most $C^2/M^2$ by conditioning on that index. Thus
$$
\operatorname{Var}X\le\mathbb E X+C'\sum l^3/M^2 .
$$
The second term divided by $(\mathbb E X)^2$ tends to zero since $\sum l^3\le(\sum l^2)^{3/2}$ and $\sum l^2\gg J$. The expectation diverges by (26). Chebyshev's inequality proves the estimate.

### Applying the estimate

If $j(s_j-s_{2j})\ge1$ for infinitely many dyadic $j$, take those indices and use $m=2j$, $d=1/j$ in (25). For the modes with indices between $j/2$ and $j$ split the moduli into intervals of width $\epsilon/j$, for any fixed $\epsilon>0$. The number of such intervals needed is $o(j)$ since the moduli tend to one. With $M=\lceil j/\epsilon\rceil$ angular cells, (26) applies. The resulting pair has distance at most $(1+2\pi)\epsilon/j$, contradicting (25) for sufficiently small $\epsilon$.

Otherwise telescoping over dyadic indices gives $s_j=O(1/j)$, first on the dyadic sequence and then everywhere. This implies (3). Along some shells $M_k^2/2^k\to\infty$, since otherwise $\sum 2^{-k}M_k<\infty$. Split the moduli on each such shell into $O(1+1/\epsilon)$ intervals of width $\epsilon 2^{-k}$ and take $M=\lceil 2^k/\epsilon\rceil$ angular cells. The resulting pair has ordinary distance $O(\epsilon 2^{-k})$, hence pseudohyperbolic distance $O(\epsilon)$. This contradicts the separation necessary in Theorem 1.

In both cases for any fixed $\epsilon$ the indicated close pairs occur infinitely often with probability one, since the individual event probabilities tend to one along the chosen subsequence. Intersect over a countable sequence of $\epsilon$ tending to zero. The resulting obstruction is simultaneous for all sensors, even sensors chosen after seeing the angles. This proves Theorem 3.

## 8. A finite reconstruction comparison

The asymptotic density test leaves the lower frame bound at any given finite dimension undetermined. To compare actual bounds we used the first $N$ radii $|\lambda_j|^2=j/(j+1)$ and $QN$ consecutive measurements starting at zero. We balanced the squared entries by alternate row and column scaling as in the finite problem of §3, checking that each time row has squared norm one and each modal column has squared norm $Q$ to absolute error below $2\cdot10^{-12}$. Each angular design uses the *same* sensor magnitudes at each $(N,Q)$.

The table reports the smallest eigenvalue of the measurement Gram matrix divided by $Q$, so its upper possible value is one by trace. “Ordered” takes angles $j/N$ in increasing radius order. “Uniform” takes independent uniform angles. “Shuffled” randomly reassigns the equally spaced grid to the radii, which avoids unusually small angular gaps. The two random columns report the **best** of 100 draws separately in each condition. The last two designs use the formulas in Theorem 2 without search.

| $N$ | $Q$ | Ordered | Uniform | Shuffled | Binary | Golden |
|---:|---:|---:|---:|---:|---:|---:|
| 32 | 2 | .079005 | .148452 | .606506 | .599845 | .621393 |
| 32 | 4 | .209759 | .354160 | .862945 | .831409 | .864774 |
| 32 | 8 | .492642 | .729950 | .926272 | .921373 | .935037 |
| 64 | 2 | .004931 | .021730 | .500449 | .565409 | .563228 |
| 64 | 4 | .023811 | .188731 | .822079 | .827543 | .855894 |
| 64 | 8 | .119522 | .543338 | .908868 | .917593 | .932228 |
| 128 | 2 | .000055 | .003295 | .415493 | .543107 | .544319 |
| 128 | 4 | .000531 | .041663 | .692199 | .825555 | .859332 |
| 128 | 8 | .007335 | .142092 | .885100 | .915615 | .930629 |

For 128 modes and 512 observations, switching from the best shuffled trial to the golden rule lowers the worst-case least-squares amplification of an additive error vector by about 10.2 percent, since amplification is the reciprocal square root of the unscaled lower bound. The corresponding median shuffled score was .415911. At 32 modes the best shuffled trials beat the binary rule in all three cases. These are finite numerical comparisons on a model spectrum. They give no guarantee of finite optimality, superiority to an optimized phase search, or performance in a physical instrument.

A stronger comparison uses the same grid with a step chosen for each size. At $Q=4$ we tried every phase assignment $\theta_j=aj/N$ modulo one with $a$ coprime to $N$, identifying a step with its negative by complex conjugation. The best scores were $0.861337$ at step 5 for $N=32$, $0.862149$ at step 19 for $N=64$ and $0.859787$ at step 29 for $N=128$. Thus a finite search over simple permutations slightly outperforms the golden angle at the last two sizes. The advantage of Theorem 2 is an explicit infinite sequence with a sharp asymptotic density, independent of the dimension and exposure prescription.

### Reproduction and limits

Run **uv run --python 3.12 check.py**. NumPy is pinned in the script. The numerical table uses seed $20270101+100N+Q$ in each condition, drawing the independent phases first and then the permutations. For the three fixed choices the script also constructs the orbit by repeated application and renormalization, checking the Gram eigenvalues against squared singular values. The tested sizes and radii were chosen for illustration. The comparison was developed after exploratory calculations.

The script also checks 40 exact rational cutoffs in the decomposition behind (9), 200 prefix inequalities and 126 translated binary grids. It compares the two sides of (23) for 504 finite configurations, including a varying exposure prescription and angular perturbations. These are checks of finite identities and behavior. Run `uv run --python 3.12 challenge.py` for the independent Newton solution, unequal exposures and search over coprime grid steps. From the repository root `lean formal/Orbitphase.lean` formalizes the row identity, monotone tilt, cumulative split, disk identity and binary grid properties. The density and interpolation arguments remain analytic proofs.

The fixed-spectrum classification requires (3). The second Tian theorem allows the phases to be designed for denser spectra as well. Whether a similarly explicit sharp design and fixed-spectrum classification can be obtained outside (3) remains unresolved here. Theorem 3 is an obstruction for independent angles in that broader setting.
