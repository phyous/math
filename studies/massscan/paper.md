## Abstract

Consider a coherent neutrino in one known mass state crossing a bounded stack of constant-density layers. We observe one flavor probability as a function of inverse energy. For any fixed maximum number of layers we prove a global two-sided $L^2$ estimate between the density profile and its full positive inverse-energy spectrum. The estimate needs no minimum width, density contrast, separation of spectral lines or small total matter effect. It applies to two states, and to more states only under two conditions: the active mass gaps are distinct and a detector coefficient does not cancel to zero. It uses arbitrarily large inverse energy, which means arbitrarily low neutrino energy, and its constants are not computed. The proof recovers jumps recursively, then rules out loss of stability on profiles concentrating in vanishing layers. On every bounded spectral interval exact uniqueness still holds, but for at most $N$ layers the inverse cannot have a uniform Hölder exponent greater than $1/(4\lceil N/2\rceil)$. For 17 layers this ceiling is $1/36$. For two states at maximal mixing the ceiling is lower, $1/(4(N-1))$, or $1/64$ for 17 layers.

## Physical question and prior work

Can a single path through the Earth reveal where the density changes? Solar and supernova neutrinos motivate the idealization of a known incoming mass state and flavor detection. Akhmedov, Tórtola and Valle [1, §§3–5] distinguish it from flavor incidence, develop a linear inversion and identify the nonlinear inverse problem as more difficult. Ioannisian and Smirnov [2] explain the attenuation of remote structures after energy averaging. Bakhti and Smirnov [3, discussion after equation (14)] describe the interference pattern due to individual density jumps at low order in the matter effect.

Two close recent contributions need to be distinguished. Zhang and Cui [4] study **flavor incidence** with two states, prove finite-layer uniqueness up to reversal and construct small finite-band differences as layer count grows. In [5] they treat the **mass incidence** geometry for smooth profiles, including an exact ambiguity near a threshold at maximal mixing. Soga [6] proves a near-maximal-mixing bound for that smooth problem and gives a two-state endpoint expansion. We study a **bounded number of constant layers** at any fixed strengths. Our full-spectrum estimate for this class cannot be extrapolated to arbitrary smooth profiles. We adapt the Borsuk–Ulam idea of [4] in the finite-band obstruction below, with fixed layer count and a shrinking region of matter.

## Model and results

Measure distance $x$ **backward from the detector** over $[0,L]$. The forward evolution variable is $t=L-x$. The mass basis Hamiltonian is
$$
i\partial_t U=(kD+V(L-t)qq^{\mathsf T})U,\qquad U(0)=I .
$$
Here $D=\operatorname{diag}(d_1,\ldots,d_n)$ has distinct real entries, $n\ge2$, and $q$ is a real unit vector with strictly positive entries. Rephasing the mass coordinates makes one mixing row real. We take the matter potential and detection projector to use the same row, as for the electron flavor. The known incident state is the mass vector $e_i$. The measurement is
$$
P_V(k)=|q^{\mathsf T}U(L,k)e_i|^2,\qquad k>0.
$$
The coordinate $k$ is proportional to inverse energy. We use measure $dk$ throughout, without a source flux or response weight. In particular, arbitrarily large $k$ means arbitrarily **low** energy.

For $j\ne i$ define
$$
\begin{aligned}
\sigma_j&=\operatorname{sgn}(d_j-d_i),\qquad
\lambda_j=|d_j-d_i|,\qquad \gamma_j=\sigma_j(q_j^2-q_i^2),\\
b_j&=-2q_i^2 q_j^2\sigma_j,\qquad A_j=b_j/\lambda_j,\qquad
C_0=\sum_{j\ne i} A_j .
\end{aligned}
$$
Assume the $\lambda_j$ are pairwise distinct and $C_0\ne0$. For two states both hold automatically. For an extreme incident mass the signs in $C_0$ coincide. An intermediate mass with distinct gaps can also satisfy both conditions.

Let $\mathcal S_N$ consist of step profiles in $[0,M]$ with at most $N$ constant intervals, identified almost everywhere, for fixed $M,L>0$. Layers of zero density are allowed. No bound away from zero is placed on any layer width.

**Theorem 1.** There are constants $0<c\le C<\infty$ depending on $D,q,i,N,M,L$ such that for all $V,W\in\mathcal S_N$,
$$
c\|V-W\|_{L^2(0,L)}
\le \|P_V-P_W\|_{L^2(0,\infty)}
\le C\|V-W\|_{L^2(0,L)}.
\tag{1}
$$
Equality of probabilities on any nontrivial open interval implies $V=W$. No smallness condition is placed on $ML$.

**Theorem 2.** Fix $K>0$, $N\ge2$, and put $r_0=2\lceil N/2\rceil$. For every sufficiently small $\epsilon>0$ there exist profiles in $\mathcal S_N$ with
$$
\|V-W\|_2=M\sqrt\epsilon,\qquad
0<\sup_{0\le k\le K}|P_V(k)-P_W(k)|\le C_K\epsilon^{r_0}.
\tag{2}
$$
Consequently a uniform inverse estimate using a bounded band, whether with supremum or $L^2$ error, must have Hölder exponent at most $1/(2r_0)$. This is an upper bound on a possible exponent, with no matching positive estimate claimed.

**Corollary.** For two states at maximal mixing, $q=(1,1)/\sqrt2$, the bound (2) holds with $2N-2$ in place of $r_0$. The Hölder exponent of a uniform inverse estimate on a bounded band is then at most $1/(4(N-1))$.

The two exponents agree for $N=2,3$. The corollary is stronger for every $N\ge4$. It was added in the revision of 31 December 2026.

## Recovering the ordered layers

Set $J_V(x)=\int_0^x V(u)\,du$ and $\psi_j(x)=\lambda_j kx+\gamma_j J_V(x)$. Extend $V$ by zero beyond $L$. At $x>0$ write $[V]_x=V(x+)-V(x-)$, including the possible final jump at $L$. The large-$k$ expansion is
$$
k(P_V(k)-q_i^2)=
 C_0 V(0+)+\sum_{x>0}[V]_x\sum_{j\ne i} A_j\cos\psi_j(x)+O(k^{-1}).
\tag{3}
$$
The sum is over jumps. Its frequencies can coincide between different pairs $(x,j)$.

### Derivation

For one layer of value $v$ and width $\ell$, use the spectral projections of $D+(v/k)qq^{\mathsf T}$. At parameter zero the eigenvalue $d_a$ has derivative $q_a^2$ and normalized eigenvector derivative $\sum_{j\ne a} q_jq_a e_j/(d_a-d_j)$, by differentiating the eigenvalue equation. The eigenvalues after multiplication by $k$ are $k d_a+v q_a^2+O(k^{-1})$. The diagonal propagator entry is the phase for the exact perturbed eigenvalue up to $O(k^{-2})$. The $ji$ entry for $j\ne i$ is
$$
\frac{v q_iq_j}{k(d_i-d_j)}
  \left(e^{-i(kd_i+v q_i^2)\ell}-e^{-i(kd_j+v q_j^2)\ell}\right)
  +O(k^{-2}).
$$
These estimates are uniform in $v\in[0,M]$, $0\le\ell\le L$, since the unperturbed gaps are fixed. They can be differentiated once in layer heights with the same remainder orders, by analytic perturbation in $v/k$ and bounded layer widths.

In a product of a bounded number of such matrices only one off-diagonal insertion contributes at first order. Relative to remaining in state $i$, a change to $j$ in the layer occupying $[a,b]$ gives the difference of the phases at $a,b$ accumulated toward the detector. The pure diagonal phase does not change the probability. Twice the real part of the interference with it contributes $A_jv(\cos\psi_j(a)-\cos\psi_j(b))/k$. Telescoping the layers yields (3). This is an asymptotic expansion of the exact unitary dynamics, including the integrated matter phase in each oscillation.

### Exact inversion despite frequency collisions

The right side of (3) is a finite trigonometric polynomial plus a vanishing error. Averages against $e^{-i\omega k}$ over $[1,T]$ divided by $T$ as $T\to\infty$ recover each coefficient in the polynomial. The constant coefficient gives $V(0+)$. Write $\lambda_*$ for the smallest active gap and use a star for its other parameters. Among remaining nonzero jumps the closest one at $x$ contributes the smallest positive frequency $\lambda_* x$, with no other remaining contribution at that frequency. Its complex coefficient is
$$
\tfrac12 A_* [V]_x e^{i\gamma_* J_V(x)}.
$$
The profile up to $x$ is already known, so the phase is known and the signed jump follows. Subtract its contributions at **all** its frequencies before proceeding. Thus even exact collisions with other interfaces are resolved. If no terms remain, there can be no further nonzero jump. When only a finite band is known exactly, analytic continuation gives the same uniqueness. Each finite matrix product is entire in $k$, and the probability extends through the product of the amplitude with its reflected conjugate.

The derivative $T_V f$ of $P_V$ in a step direction $f$ also has **trivial step kernel**. Use the common refinement of the two partitions and differentiate (3). If the derivative vanishes, its constant term gives $f(0+)=0$. At the first jump of $f$, all closer terms have zero derivative, and $J_f$ at that jump is zero. Thus its smallest-gap coefficient has derivative $\tfrac12 A_* [f]_x e^{i\gamma_*J_V(x)}\ne0$, a contradiction. Profiles need not stay nonnegative for this formal derivative. The expansion is valid for bounded real heights of either sign.

## Why colliding interfaces do not destroy full-band stability

An inverse matrix for separated spectral lines would give no control as interfaces merge. Instead we work directly with the derivative on $L^2(0,L)$.

### The principal operator

Duhamel differentiation at a fixed profile gives a real integral kernel for $T_V$. It splits as
$$
\begin{aligned}
T_V f &= S_V f + R_V f,\\
S_V f(k)&=\sum_{j\ne i} b_j\int_0^L f(x)\sin(\lambda_j k x+\gamma_jJ_V(x))\,dx .
\end{aligned}
\tag{4}
$$
The remainder kernel is bounded by $C/(1+k)$ uniformly for a bounded layer count and height. Indeed the differentiated amplitude inserts $-iqq^{\mathsf T}$ at $x$ between the two exact partial propagators. At large $k$ both partial propagators are, up to $O(1/k)$ in operator norm, diagonal with phases from $kD+V\operatorname{diag}(q_a^2)$. Inserting these phases and interfering with the unperturbed detector amplitude gives (4), with the diagonal insertion purely imaginary relative to the leading amplitude. The finite-$k$ bound follows from unitarity. This derivation permits insertions inside any layer.

Thus $R_V$ is Hilbert–Schmidt. Each summand of $S_V$ is bounded by Plancherel after decomposing the sine into exponentials, multiplying $f$ by a unit-modulus phase and scaling the frequency. The operator norm of $T_V$ is uniformly bounded. It is continuous in $V$ under $L^2$ convergence with a common bound on the number and heights of layers. Indeed the phases converge uniformly by the $L^1$ bound on profile differences, giving operator norm convergence of $S_V$. Exact partial propagators converge by Duhamel’s formula, so the remainder kernels converge by dominated convergence in the Hilbert–Schmidt norm.

Integrate these derivatives along $W+s(V-W)$ for $0\le s\le1$. The common refinement uses at most $2N$ layers. This gives the upper bound in (1).

### Reduction to weakly vanishing steps

Suppose the lower bound fails for a sequence of distinct pairs. The bounded step class is compact in $L^2$, by taking convergent subsequences of endpoints and heights and allowing zero widths in the limit. By the upper bound and exact uniqueness, the two profiles must tend along a subsequence to the same $V_0$. Set
$$
f_\nu=(V_\nu-W_\nu)/\|V_\nu-W_\nu\|_2 .
$$
Operator continuity along the segments gives $\|T_{V_0} f_\nu\|_2\to0$. A weak limit of these unit vectors is still a step function with bounded layer count. To see this, pass to convergent endpoints. Pieces of positive limiting length have bounded heights, and pieces shrinking to zero have weak limit zero by Cauchy–Schwarz and absolute continuity of the test function’s squared integral. The trivial step kernel forces this weak limit to vanish. Compactness of $R_{V_0}$ now gives
$$
\|S_{V_0} f_\nu\|_2\longrightarrow0 .
\tag{5}
$$

### Excluding concentration by rescaling

We prove (5) impossible, including when several layers shrink at very different rates. Pass to a common number of pieces and limiting squared $L^2$ masses for each. Ignore the pieces of vanishing mass, which change (5) by $o(1)$. Every remaining piece has width tending to zero. Let $a_\nu$ and $\epsilon_\nu$ be the left endpoint and width of the **leftmost** remaining piece, i.e. the one nearest the detector. Take a subsequence with $a_\nu/\epsilon_\nu$ either bounded or tending to infinity. Extend the functions by zero off the physical interval.

The following observation will be used in both cases. In a rescaling by $\epsilon_\nu$ with amplitude factor $\sqrt{\epsilon_\nu}$, the selected interval has unit length and amplitude tending along a subsequence to a nonzero number. For any of the finitely many other pieces pass to limiting rescaled lengths and positions, allowing infinity. A shrinking rescaled piece vanishes weakly. A piece of diverging length has amplitude tending to zero and vanishes weakly by testing on bounded intervals first. Pieces escaping every compact set vanish weakly as well. The remaining pieces converge to finite, disjoint intervals up to endpoints. Thus when the selected interval stays bounded, the weak limit is a **nonzero compact step function**. Multiplication by a unit phase preserves the weakly vanishing conclusions and changes the surviving pieces only by their limiting phase, since $J_{V_0}$ is Lipschitz.

**Near the detector.** If $a_\nu/\epsilon_\nu$ stays bounded, use
$$
g_\nu(y)=\sqrt{\epsilon_\nu} f_\nu(\epsilon_\nu y)
$$
with weak limit $g\ne0$. Rescale the output by $\epsilon_\nu^{-1/2}(S_{V_0}f_\nu)(t/\epsilon_\nu)$, preserving its norm. By Plancherel and weak continuity of bounded linear maps, its weak limit on $t>0$ is
$$
\sum_j b_j\int_0^\infty g(y)\sin(\lambda_j t y)\,dy .
$$
The phases tend to zero on every bounded rescaled interval. If the displayed limit were zero, sine-transform uniqueness would give $\sum_j b_jg(x/\lambda_j)/\lambda_j=0$ on $x>0$. The summand of largest gap alone extends to the largest endpoint of support, making this impossible.

**Away from the detector on the rescaled length scale.** If $a_\nu/\epsilon_\nu\to\infty$, instead use $g_\nu(y)=\sqrt{\epsilon_\nu}f_\nu(a_\nu+\epsilon_\nu y)$, again with a nonzero compact step limit $g$. All retained pieces now lie at $y\ge0$. Rescale the output as above, then multiply by $e^{-i\lambda_* a_\nu t/\epsilon_\nu}$. Expand each sine into its two exponentials. The positive exponential for gap $\lambda_j$ is a Fourier integral with spatial coordinate
$$
z=\lambda_j y+(\lambda_j-\lambda_*)a_\nu/\epsilon_\nu .
$$
For every larger gap its entire input support escapes to the right. Each negative exponential has coordinate $z=-\lambda_j y-(\lambda_j+\lambda_*)a_\nu/\epsilon_\nu$ escaping to the left. These terms vanish weakly by Plancherel on the line, then restriction to $t>0$. The only survivor is
$$
\frac{b_*}{2i}\,e^{i\gamma_* J_{V_0}(a)}
 \int_0^\infty g(y)e^{i\lambda_* t y}\,dy,\qquad a=\lim a_\nu .
$$
This cannot vanish on $t>0$ because $g$ is compactly supported and nonzero. The weak limits in both cases contradict the strong convergence in (5). This completes Theorem 1.

### An explicit concentrating limit

For a single detector-side layer $V_\epsilon=M\mathbf1_{[0,\epsilon]}$ against vacuum the preceding argument gives
$$
\lim_{\epsilon\downarrow0}
\frac{\|P_{V_\epsilon}-P_0\|_2^2}{M^2\epsilon}
=\frac\pi2\sum_{j,l}\frac{b_j b_l}{\max(\lambda_j,\lambda_l)}.
\tag{6}
$$
Indeed derivative continuity reduces the normalized difference to $T_0$ on $\mathbf1_{[0,\epsilon]}/\sqrt\epsilon$. The compact part vanishes in norm. The sine transform in (4) after rescaling is exactly that of $\sum_j b_j\mathbf1_{[0,\lambda_j]}/\lambda_j$. Apply its Plancherel identity. The spectral mass needed for this limit moves out to inverse energies of order $1/\epsilon$.

## Why a finite window is different

We prove Theorem 2. Place all nonzero matter in $0\le x\le\epsilon<L$, with vacuum from there to the source. The incident state is an eigenstate in vacuum, so its extra phase drops out. Put $n_0=N-2$. On the sphere $\sum_{j=0}^{n_0}|z_j|=1$ in $\mathbb R^{n_0+1}$, subdivide the short region into lengths $\epsilon|z_j|$. Assign value $M$ to positive coordinates and zero to negative coordinates. Zero lengths are ignored. The resulting profile $V_z$ depends continuously in $L^1$ on $z$, and $V_{-z}$ is complementary on the short region. There are at most $N-1$ pieces there and a final vacuum piece. The profile distance is $M\sqrt\epsilon$.

Use Borsuk–Ulam on the vector of the first $n_0$ derivatives of $P_{V_z}$ at $k=0$, a continuous function of $z$ by the ordered integral series. Some antipodal pair matches all these derivatives. For $N=2$ take the two complementary constant choices directly. The zeroth-order value is already fixed by $q_i^2$, because the detector projector commutes with the pure matter Hamiltonian.

Rescale the short evolution to unit length, with Hamiltonian $\epsilon(kD+V qq^{\mathsf T})$. At order $r$ in $\epsilon$ the probability is a polynomial in $k$ of degree at most $r$. Its degree-$r$ coefficient for $r>0$ vanishes, since it would contain only vacuum insertions, and the incident state is a vacuum eigenstate. Odd $r$ vanish entirely, because conjugating the real-generator evolution changes $\epsilon$ to $-\epsilon$ without changing probabilities. For $0\le k\le K$ the sum of absolute monomial contributions at order $r$ is at most
$$
\frac{[2\epsilon(K\|D\|+M)]^r}{r!}.
$$
This follows from the ordered integral series for the density matrix, with each commutator bounded by twice the operator norm in the trace norm.

The matched low-degree powers $k^j$ for $j\le N-2$ can be dropped from the **full** difference series by absolute convergence. Any remaining monomial needs $r\ge j+1\ge N$ and $r$ even. Thus $r\ge r_0$. Twice the exponential tail gives (2), with strict positivity by Theorem 1. This fixed-count construction uses a shrinking detector region in addition to the antipodal matching method. It explains why uniqueness from a finite window, which depends on analytic continuation, gives little protection against measurement error.

For the corollary let $X$ exchange the two mass states. At maximal mixing $Xq=q$ and $XDX=(d_1+d_2)I-D$, so $X(kD+Vqq^{\mathsf T})X=-kD+Vqq^{\mathsf T}+k(d_1+d_2)I$. Hence $U(L,-k)$ equals $XU(L,k)X$ up to a scalar phase. The two detection probabilities from the two incident states add to one by unitarity, which gives
$$
P_V(-k)=1-P_V(k).
$$
Every difference $P_V-P_W$ is therefore odd in $k$. Its even derivatives at zero vanish without any matching. Apply Borsuk–Ulam to the $n_0=N-2$ **odd** derivatives of orders $1,3,\ldots,2N-5$ instead. The first power of $k$ that can remain is $k^{2N-3}$. A monomial of that degree or higher needs $r\ge2N-2$, and the exponential tail gives the stated order. For $N=2$ no matching is needed. In a separate high-precision calculation, explicit profile pairs for $N=4,5$ lost signal at measured orders 6.00 and 8.00 in $\epsilon$. That calculation is not part of `check.py`.

## Numerical controls and limitations

The replay diagonalizes each real symmetric Hamiltonian directly with Jacobi rotations. A test case uses $D=\operatorname{diag}(0,1,3)$, incident middle state and $q=(2,2,1)/3$. The two gaps are 1 and 2. Layer widths $1,1,2$ from the detector and heights $2,0.5,1.5$ produce collisions at frequencies 2 and 4. Using 48 samples over one cycle starting at $k=2\pi\cdot12000$ gives heights within $2\times10^{-5}$ and a maximum coefficient consistency error below $7\times10^{-5}$. These very large inverse energies test the asymptotic identity. No experimental reach is implied. Reversal changes this signal.

For complementary pulses on $[0,\epsilon/\sqrt2]$ and $[\epsilon/\sqrt2,\epsilon]$, the first moments match. The measured finite-window error at five frequencies scales with exponent about 4, consistent with the three-layer bound. For the concentrating single pulse the right side of (6) is $400\pi/6561$. Numerical integration to scaled frequency 250 differs by less than $0.001$.

The full-band constants in (1) are nonconstructive and can depend on layer count and mixing. The estimate needs the whole axis of inverse energy. An experiment with a lowest usable energy is in the setting of Theorem 2, where only the weak control stated there can be hoped for. With three or more states Theorem 1 says nothing when two active gaps coincide or when $C_0=0$. Unknown incident mixtures, electron fraction, coherence loss, energy resolution, backgrounds and finite statistics are outside the theorem. The practical warning comes from (2). Exact model identifiability alone does not make narrow geological structures observable.

## References

1. E. Kh. Akhmedov, M. A. Tórtola and J. W. F. Valle, [Geotomography with solar and supernova neutrinos](https://arxiv.org/abs/hep-ph/0502154), §§3–5.
2. A. N. Ioannisian and A. Yu. Smirnov, [Attenuation effect and neutrino oscillation tomography](https://arxiv.org/abs/1705.04252), especially §§IV–V.
3. P. Bakhti and A. Yu. Smirnov, [Oscillation tomography of the Earth with solar neutrinos and future experiments](https://arxiv.org/abs/2001.08030), discussion following equation (14).
4. X. Zhang and Z. Cui, [Is reversal the only ambiguity in two-flavor matter tomography?](https://github.com/DelicateNorman/two-flavor-profiles/blob/7712f072ae1785c58886f95e32b0c264b1db5487/proof.tex), public working paper, 26 December 2026, especially the finite-layer theorem and p. 8.
5. X. Zhang and Z. Cui, [Neutrino tomography near maximal mixing](https://github.com/DelicateNorman/neutrino-matter-ambiguity/blob/31f0ff2330e13a5419d71ecfe5d34b3502d1742b/proof.tex), public working paper, 26 December 2026.
6. Y. Soga, [No bounded ambiguity near maximal mixing in mass-to-flavor tomography](https://github.com/gawakkyu0603-bit/physics/blob/45d8049d06cdaa5d3c3a410281b73fd03e710cf7/OpenRSI-Physics/physics-commons-pc91110/solution.md), public working paper, especially §1 and its two-state endpoint expansion.
