## Abstract

An excitation of an infinite spin chain can be isolated at a given momentum even when a continuum fills the same energy range at other momenta. We show how accurately large periodic rings reproduce such an excitation. For a finite-range chain with a simple uniformly gapped periodic ground state, take a positive joint spectral point outside the set of two-excitation sums. On a neighborhood of that momentum the ring has exactly the right number of levels in an isolating interval. At each allowed momentum their energies, including multiplicities, agree with the bulk branches to exponential accuracy in the circumference. The same estimate holds for local spectral weights of the cluster. Crossings are allowed. The proof excludes extra levels by cutting a putative undetected state into two excitations. A Gaussian approximation to the spectral projector then compares two finite matrices, avoiding any division by a spacing within the cluster.

## 1. Why count levels?

Suppose a calculation on a periodic chain finds two nearly coincident levels at a fixed momentum. The limiting energy set alone cannot say whether the line carries one excitation or two there. Even a small error in momentum can conceal a splitting. We give a criterion that fixes the number of levels as well as their energies and the combined intensities seen by a local observable.

Use a translation-invariant finite-range Hermitian interaction on identical finite-dimensional spins on the integers. Periodize by translating the interaction around a ring of $L$ sites. Assume that on **every sufficiently large ring** the ground vector $\Omega_L$ is unique up to phase and the gap is at least $\gamma>0$. Subtract the ground energy, writing $D_L$ for the resulting operator. Write $U_L$ for the shift by one, normalized to fix $\Omega_L$. A momentum $p\in 2\pi\mathbb Z/L$ modulo $2\pi$ means shift eigenvalue $e^{ip}$. Let $\Pi_{p,L}$ denote its projection.

On the line let $H$ be the positive excitation Hamiltonian in the limiting ground representation, with the vacuum removed. Use the analytic inverse fibers $R(p)=H(p)^{-1}$ of the companion study [*Dispersion*](https://phyous.github.io/math/#dispersion). If each interaction has a common onsite $\mathrm{SO}(3)$ symmetry, one can work at fixed spin $j$. Then count all $2j+1$ components with their multiplicities and include the spin projection in $\Pi_{p,L}$. Alternatively omit spin everywhere. Denote by $\Sigma$ the joint support of positive energy, momentum and optional spin. Write $\mathcal C$ for sums of two such points, adding energy and momentum and allowing output spins $|j_1-j_2|,\ldots,j_1+j_2$.

For a fixed local operator $B$, let $b(p)$ be the Fourier vector of $(B-\omega(B))\Omega$ from Proposition 4 of *Dispersion*, with normalized measure $dp/(2\pi)$. Here $\omega$ and $\Omega$ denote the limiting state and vacuum. Apply any chosen spin projection to $b(p)$. Denote by $\mathbf1_I$ the indicator of an interval.

**Theorem 1.** Fix $(e_0,p_0,j)\in\Sigma\setminus\mathcal C$ and let $d$ be its fiber multiplicity. There are a closed momentum arc $J$ about $p_0$ with nonempty interior, an open interval $I$ about $e_0$ with positive lower endpoint, and constants $C,c>0$ such that for all sufficiently large $L$ and every grid momentum $p\in J$ the following hold.

1. Both the ring at $p$ and the line fiber at $p$ have exactly $d$ eigenvalues in $I$, counting multiplicity. In increasing order,
$$
 \max_{1\le i\le d}|e_{i,L}(p)-e_i(p)|\le C e^{-cL}.
 \tag{1}
$$
2. For any two fixed local probes $B,C_0$ and $k=0,1$,
$$
 \begin{aligned}
 &L\langle B\Omega_L,\Pi_{p,L}\mathbf1_I(D_L)D_L^k C_0\Omega_L\rangle\\
 &\quad=\langle b(p),\mathbf1_I(H(p))H(p)^k c_0(p)\rangle+O_{B,C_0}(e^{-cL}).
 \end{aligned}\tag{2}
$$
The exponent may be decreased for the probes. In particular, the weight estimate concerns the **whole cluster**. At a degeneracy there is no preferred assignment of its weight to individual eigenvectors.

The conclusions also hold for a fixed magnetic weight inside a selected spin by rotation symmetry. The energies are measured from the ground state at each size. The constants are not given numerically. No claim is made at a two-excitation threshold.

### Inputs and previous results

For specific weakly interacting chains the exponential scale has substantial precedent. [Datta and Kennedy, Theorem 2 and its proof](https://arxiv.org/abs/cond-mat/0104199) construct the lowest one-particle dispersion in a spin-half model by convergent expansions. [Yarotsky, Theorem 4](https://arxiv.org/abs/math-ph/0411042) obtains a real analytic particle band under weak perturbation. [Haegeman and collaborators, Theorem 1](https://arxiv.org/abs/1305.2176) approximate a nondegenerate isolated finite-volume eigenstate exponentially well by a momentum superposition of local operators, assuming a uniform lower bound on a probe overlap. We will derive visibility of an entire cluster, including the exclusion of extra states that might have arbitrarily small probe overlaps.

For periodic chains [Teufel, Corollary 7.1](https://arxiv.org/abs/2612.37712) gives convergence of the first gap under bulk assumptions. His subsequent [open-chain Theorem 2.1](https://arxiv.org/abs/2612.48330) proves exponential level accuracy with multiplicity for edge spectra strictly below the bulk gap. Here the levels are bulk excitations on periodic rings, possibly above a threshold at a different momentum.

We use three recent inputs as written theorems.

* [Li and Zou](https://arxiv.org/abs/2611.06528), Supplement IV–VI, supply exponential local convergence of periodic ground states, an exponentially local change of variables on a doubled ring and the energy estimate in §3 below.
* [*Splice*, Theorem 1](https://phyous.github.io/math/#splice) gives convergence of joint spectral **sets** with momentum and optional spin in both directions on bounded energy windows. We use only the qualitative implication that limits of ring points lie in the line support and the uniform bound on spin there.
* [*Dispersion*, Theorem 1 and Proposition 4](https://phyous.github.io/math/#dispersion) identify the essential spectrum at fixed momentum with $\mathcal C$, give analytic bounded inverses, and show pointwise density of local probes and convergence of their matrices for fixed smooth filters. The half-chain exchange argument of that paper inspires the finite-ring cut in §4.

The key additional issue on a ring is that a sequence can be invisible to every fixed probe after projection to **one exact momentum**. The normalization in (2) is critical. We first exclude such vectors in an isolated cluster, then improve the quantitative comparison by allowing the filter to depend on length.

## 2. Choosing an interval and some probes

At the stated point the fiber eigenvalue is isolated with finite positive multiplicity $d$. Choose $r>0$ with $6r<e_0$ so the central eigenvalue is the only spectral value in $[e_0-5r,e_0+5r]$ at $p_0$ in the chosen sector. By norm continuity of $R(p)$ and closedness of the sum set, shrink $r$ and then $J$ so that throughout $J$ the strip $|e-e_0|\le4r$ misses $\mathcal C$ and the only line levels in it are a rank-$d$ cluster with $|e-e_0|<r/2$. The spectral projection varies continuously by contour integration of the bounded inverse. Put
$$
 I=(e_0-2r,e_0+2r).
$$
By *Splice* and compactness, for all sufficiently large rings no level at a grid momentum in $J$ has $r\le |e-e_0|\le 3r$. This leaves fixed buffers on both sides. All assertions refer to the chosen sector.

Select $d$ local probes whose projected line vectors form a basis at $p_0$, using density from *Dispersion*. Here and below project onto $I$ in addition to momentum and any spin restriction. Shrink $J$ once more so their Gram matrices are uniformly positive definite. On the ring project the corresponding vectors and multiply by $\sqrt L$. Their Gram matrices converge uniformly to the line matrices by Proposition 4 in *Dispersion*, using a fixed smooth function equal to one on $|e-e_0|\le r$ and zero for $|e-e_0|\ge 3r$. Hence the ring has at least $d$ levels.

If there are extra levels along a sequence, take a subsequence with momenta $p_L\to p$ and choose unit vectors $\psi_L$ in the ring cluster perpendicular to all $d$ projected probes. For every fixed local $B$,
$$
 \sqrt L\,\langle B\Omega_L,\psi_L\rangle\longrightarrow0.
 \tag{3}
$$
Indeed subtract from the projected, scaled $B$ vector the linear combination of the basis probes given by its limiting projection at $p$. The squared norm of the remainder tends to zero by the same Gram convergence. This works for every fixed probe on the same sequence. The vectors $\psi_L$ have bounded energy but need not be energy eigenvectors.

## 3. A state missed by all probes has large diameter

Double each ring with its complex conjugate in its ground state. Work in the coordinates of the preparing unitary $T_L$ from [Li and Zou, (28), (88), (156)](https://arxiv.org/abs/2611.06528), so the joint vacuum is a product vector $\mathbf0$. Set
$$
 K_L=T_L(D_L\otimes1+A\,1\otimes\overline{D_L})T_L^*,
 \qquad A\ge1,\quad A\gamma>e_0+5r .
$$
The conjugate Hamiltonian uses entrywise conjugation in the chosen onsite basis. The excitation vector in these coordinates is
$$
 \xi_L=T_L(\psi_L\otimes\bar\Omega_L).
$$
Take simultaneous translations of the two systems and, when recording spin, rotations of the first system alone, all transported by $T_L$. The vacuum is fixed. We denote the transported translation by $V_L$.

At each product site write $Q_i$ for the projection off the local vacuum, and $N=\sum_i Q_i$. An occupation pattern specifies the active sites and a basis label in their local complements. The energy inequality at $A=1$ remains true on increasing $A$. Thus
$$
 K_L\ge\kappa N,\qquad
 \langle\xi_L,N\xi_L\rangle\le (e_0+r)/\kappa .
 \tag{4}
$$
Also, both conjugations by $T_L$ admit approximations on radius-$a$ enlargements of a support $D$ to norm error $C |D|e^{-c a}$ times the original norm.

We claim that for each fixed $h$, the projection of $\xi_L$ onto patterns contained in **some** arc of $h$ sites tends to zero in norm. First note a uniform bound for a physical local operator $B$ on $m$ consecutive sites,
$$
 \sqrt L\,|\langle B\Omega_L,\psi_L\rangle|
 \le C\sqrt{1+m}\,\|B\| .
 \tag{5}
$$
Center the operator and use the momentum projection. Squaring the resulting bound gives a sum over translations of absolute connected two-point functions. Overlapping supports cost $O(m)\|B\|^2$. For disjoint supports use the dimension-independent trace-norm estimate [Li and Zou, (86)](https://arxiv.org/abs/2611.06528), which decays exponentially in the distance of the intervals. There are at most two shifts for each positive distance. If the support fills most of the ring, the trivial $L$ bound on the squared prefactor suffices. Centering is permitted even at momentum zero because the sector is excited.

Any unit vector in the span of patterns supported in a particular arc is $B'\mathbf0$ for a contraction $B'$ on that arc. Its overlap with $\xi_L$ is the overlap in (5) for a physical operator obtained by conjugating $B'$ back and evaluating the second copy in its vacuum. This operation has norm at most one. Expand into shells of radius $a$ about the arc by subtracting successive local approximants, ending with the full operator. The shell norms are at most $C_h e^{-ca}$. By (5) the scaled overlap of the tail after radius $s$ is at most
$$
 C_h\sum_{a>s}\sqrt{1+h+2a}\,e^{-ca}.
$$
For fixed $s$ translate the whole truncated physical operator to the origin. This changes only the phase of the overlap. On that fixed interval (3) is uniform over norm-bounded operators by finite dimensionality. Hence the scaled overlap tends to zero uniformly over the original arcs and contractions, by first fixing and then increasing $s$. The projection onto each such span has norm $o(L^{-1/2})$ on $\xi_L$. Sum the **squares** over $L$ arcs, using that they are diagonal projections in the same basis. This proves the claim.

## 4. Two cuts on a ring

We now turn a vector satisfying §3 into a state of two separate excited rings with the same limiting spectral restrictions. We give the estimates because a cut fixed in advance might meet an excitation, and counting one exact momentum requires errors that vanish in norm.

Let $G$ be a simultaneous translation by any fixed integer on the physical double, a fixed real-time evolution $e^{itK_L}$, an allowed rotation, or a product of these, always in the prepared coordinates. It fixes $\mathbf0$. Conjugating a single-site unitary in either direction by $G$ gives an operator on the radius-$s$ neighborhood up to $C_G e^{-c_Gs}$ in norm, uniformly in $L$. This follows by using the two preparation bounds with the finite-range Lieb–Robinson estimate in between, allocating a third of the radius to each step. Constants absorb a fixed shift and polynomial support factors and are uniform over rotations. The same bound applies to single-site projections.

### A safe origin

Let $w=\lfloor L^{1/3}\rfloor$. Choose a bond as seam so the expectation of the number of active sites within $4w$ sites of it is $O(w/L)$, possible by averaging (4). Label the sites $0,\ldots,L-1$ starting just after the seam, retaining the same preparation. Let $F$ project onto nonempty patterns supported in $[2w,L-1-2w]$. Write $\zeta_L=F\xi_L$. Its distance to $\xi_L$ is $o(1)$ and its number expectation stays bounded. These estimates require no translation symmetry of $T_L$.

Let $X$ be the leftmost active coordinate in this ordering, $P_i=\mathbf1_{\{i\}}(X)$ on nonempty patterns. For any $G$ as above,
$$
 \|(1-F')G F\|\le C_G L e^{-c_G w},\qquad
 \|P_j G P_i\|\le C_G e^{-c_G|i-j|}
    +C_G e^{-c_G w}\quad (i,j\in[w,L-1-w]),
 \tag{6}
$$
where $F'$ uses a margin $w$ in place of $2w$. For the first estimate test each excluded site $j$ by $Q_j$. The operator $G^*Q_jG$ kills the vacuum. Its approximation on a ball of radius $\lfloor w/2\rfloor$ is therefore small on any vector locally in the vacuum. For the second estimate with $j<i$, use a radius less than both $w$ and $i-j$, so the ball lies entirely before $i$ without wrapping around the seam. Use the adjoint for $i<j$. This proves (6), increasing constants for adjacent sites. The vacuum never mixes with the nonempty sector.

### Localization and exchange

Take integers $R=R_L\to\infty$ sufficiently slowly that $R<w/2$ and the norm in §3 for arcs of $R$ sites goes to zero. Write $s=\lfloor\sqrt R\rfloor$. For a cut after $a$, $0\le a<L-1$, let $S_a$ exchange all sites $a+1,\ldots,L-1$ of two identical prepared doubles. Put
$$
 M_a=R^{-1/2}\mathbf1_{\{X\le a<X+R\}},\qquad
 (\mathcal J\eta)_a=S_a(M_a\eta\otimes\mathbf0).
 \tag{7}
$$
This is a contraction into a direct sum indexed by $a$ and isometric on $F'$: each allowed pattern there uses exactly $R$ cuts. For $\zeta_L$, all but a vanishing squared norm lands in the sector with **both doubles excited**. Indeed a pattern with last occupied site at least $X+R$ is split by every cut it uses. The other patterns fit into an arc of $R$ sites.

We verify the approximation
$$
 \|(\bigoplus_a G\otimes G)\mathcal J\xi_L
       -\mathcal J G\xi_L\|\longrightarrow0 .
 \tag{8}
$$
It is enough to use $\zeta_L$ in place of $\xi_L$. For the column of commutators with the $M_a$, work first inside the $F'$ position range on input and output. For the block from $i$ to $j$ the column of scalar differences has norm
$$
 \sqrt{2\min(R,|i-j|)/R}
$$
by counting the symmetric difference of the cut ranges. Multiply by the block estimate (6). Absolute block row and column sums bound the operator norm by $O_G(R^{-1/2}+L e^{-c_G w})$. The omitted output costs at most twice the first bound in (6) since the input, also after localization, belongs to $F$.

For the exchange part let $\Pi_a$ test any activity in either double within distance $s$ of the cut or the seam. For $\eta$ on the pair of doubles,
$$
 \|[G\otimes G,S_a]\eta\|
 \le 2\|\Pi_a\eta\|+C_G e^{-c_Gs}\|\eta\|.
 \tag{9}
$$
Indeed $(G\otimes G)^* S_a (G\otimes G) S_a$ fixes the vacuum pair. Its commutator with a single-site unitary at distance $u$ from both boundaries costs at most $C_G e^{-c_Gu}$ by approximating its evolved version on the same side of the cuts and using identical evolutions on the two copies. Average over every exterior single-site unitary. The summed norm error is $O_G(e^{-c_Gs})$, with a bounded number of sites at each distance. The result acts only within the boundary region. Its difference from identity on the local vacuum is at most that error. Since $S_a$ preserves boundary activity, this proves (9).

There is no seam activity in the inputs $M_a\zeta_L\otimes\mathbf0$. An occupied site can be near at most $2s+2$ cuts, hence
$$
 \sum_a\|\Pi_a(M_a\zeta_L\otimes\mathbf0)\|^2
 \le\frac{2s+2}{R}\langle\zeta_L,N\zeta_L\rangle=o(1).
$$
Summing (9) in squared norm and combining with the column estimate proves (8).

### Contradiction

Let $\mathcal E$ be the projection onto both doubles excited, applied in each summand. It commutes with the simultaneous actions. Then $\mathcal E\mathcal J\xi_L$ has norm tending to one. Its shift residual at $e^{ip}$ tends to zero by (8), and the spin error tends to zero by Haar averaging against the conjugate character times the dimension. For the time action choose a smooth function $f$ equal to one on $|e-e_0|\le r$ and zero outside $I$. Integrate (8) against its integrable Fourier transform, using dominated convergence. Since $f(K_L)\xi_L=\xi_L$, the images concentrate in $I$ for the **sum** of the two doubled generators. This step does not require $\psi_L$ to be an eigenvector.

All the spectral tests commute. Consequently there are pairs of excited ring points whose momenta sum to a quantity tending to $p$, with allowed spin coupling to $j$ and energies summing into $I$. Indeed at these energies the conjugate systems must both be in their vacua by the choice of $A$. The sum energies bound the individual energies, so pass to convergent subsequences with fixed spin labels and apply *Splice*. Both limiting summands have energy at least $\gamma$. Their sum belongs to $\mathcal C$ at $p$ with energy in $\overline I$, contrary to §2. Thus the ring multiplicity is exactly $d$ uniformly as claimed.

## 5. Exponential accuracy

We now compare the sharp spectral projections and their first moments. The multiplicity argument used smooth functions of fixed bandwidth. Here their tails must be controlled on the scale of the circumference.

### A Gaussian window

For $k=0,1$ put
$$
 h_L(x)=x^k\int_I\sqrt{L/(2\pi)}\,e^{-L(x-u)^2/2}\,du
       =\int_{\mathbb R} f_L(t)e^{itx}\,dt .
$$
On $|x-e_0|\le r$ or $|x-e_0|\ge3r$ one has
$$
 |h_L(x)-x^k\mathbf1_I(x)|\le C e^{-cL}.
 \tag{10}
$$
For the first moment this is uniform even on an unbounded half-line. Beyond the outer buffer the factor $|x|$ is at most a constant plus the distance to $I$, absorbed by half the Gaussian exponent. In particular on **all** nonpositive frequencies $|h_L|$ is exponentially small. Fourier transformation of the Gaussian, and one differentiation when $k=1$, give
$$
 |f_L(t)|\le C(1+|t|/L)e^{-t^2/(2L)} .
 \tag{11}
$$
The powers of $L$ in integral norms can be absorbed by reducing the exponential rate.

Replace the probes by their selected spin components if relevant, using the onsite action and character projection on the operators. For notational simplicity keep their names. Write $\tau_t$ for the line dynamics, $C_n$ for $C_0$ shifted by $n$, and use the corresponding ring versions. Consider the commutator coefficients
$$
 m_n=\int f_L(t)\,\omega([B^\dagger,\tau_t(C_n)])\,dt,
 \qquad m_{n,L}\ \text{on the ring}.
$$
The first coefficient depends on $L$ through the window. The finite-range Lieb–Robinson bound and (11) imply
$$
 \sum_{|n|>L/100}|m_n|
 +\sum_{L/100<|n|\le L/2}|m_{n,L}|
 \le C e^{-cL}.
$$
For each such $n$ the portion $|t|\le a|n|$ has the factor $e^{-c'|n|}$ from the commutator for small $a>0$. The rest is at most a polynomial in $L$ times $e^{-a^2n^2/(4L)}$. Both tails are summable at the displayed rate.

For $|n|\le L/100$, first truncate to $|t|\le a' L$ for small $a'>0$. On this interval approximate both evolutions by the same dynamics on an open interval of radius $\lfloor L/40\rfloor$ about the origin. The error is exponentially small, by integrating the commutator bound against interaction terms at the ends. The local expectations agree up to exponential error by [Li and Zou, (87)](https://arxiv.org/abs/2611.06528), since the whole interval uses fewer than $L/12$ sites for large $L$. Use (11) for both the retained integral and the discarded times. Thus $m_n-m_{n,L}=O(e^{-cL})$ uniformly here. It follows at every grid momentum that
$$
 \sum_{n\in\mathbb Z} e^{-inp}m_n
 =
 \sum_{n\bmod L} e^{-inp}m_{n,L}+O(e^{-cL}).
 \tag{12}
$$

### The reflected term

Center both probes in their respective vacua, leaving the commutators unchanged. In the line sum the first product in the commutator gives
$\langle b(p),h_L(H(p))c_0(p)\rangle$.
The opposite order gives
$$
 \langle c_0^\dagger(-p),h_L(-H(-p))b^\dagger(-p)\rangle ,
$$
where a dagger on a Fourier vector denotes the centered vector from the adjoint **operator**. Indeed moving the second operator to the bra reverses time and the translation exponent. One may first identify the difference of the two Fourier densities almost everywhere by the spectral theorem. Equality with the absolutely convergent series holds everywhere by continuity: the probe vectors are analytic and the functions of $H(p)$ used here are continuous functions of $R(p)$ vanishing at inverse energy zero. The adjoint term is therefore exponentially small by (10) and boundedness of the probe vectors on the circle. This reasoning estimates the unwanted frequencies **after** Fourier summation, avoiding a sum of infinitely many uniform errors.

On the ring the same identity follows directly from the momentum projection formula, with both terms multiplied by $L$. The reflected term is bounded by $CL e^{-cL}$. Centering does not affect the desired positive spectral window. Applying (10) on its buffered spectrum and reducing $c$ gives (2).

### Reading the energies

Use the $d$ probes of §2 and denote the matrices in (2) for $k=0,1$ by $G_L,T_L'$ on the ring and $G,T$ on the line. Both Gram matrices have a common strictly positive lower bound. The Rayleigh quotients for a nonzero complex coefficient vector $x$ satisfy
$$
 \left|\frac{x^*T_L'x}{x^*G_Lx}-
        \frac{x^*T x}{x^*Gx}\right|\le C e^{-cL}.
$$
This follows by taking $\|x\|=1$ and subtracting the fractions. The probes span the *entire* cluster on both sides by §4. Apply the min-max principle to the same coefficient subspaces, proving (1) without separating individual branches. This completes the theorem.

## 6. Sampling an isolated minimum

**Corollary 2.** Suppose in the selected sector, with vacuum removed, the bottom $e_*$ is attained at just one momentum $p_*$. Suppose the point is outside $\mathcal C$, and the lowest eigenvalue near $p_*$ is a single analytic branch $\lambda$ with $\lambda''(p_*)>0$, allowing a fixed multiplicity. Let $g_L$ be the first positive energy in this sector and $\delta_L$ the circular distance from $p_*$ to the momentum grid. Then
$$
 g_L=e_*+\tfrac12\lambda''(p_*)\delta_L^2+
       O(\delta_L^3)+O(e^{-cL}). \tag{13}
$$
In particular, along any sizes at which the minimum lies on the grid the convergence is exponential. If $p_*=\pi$, even sizes give this case. Odd sizes have leading correction $\pi^2\lambda''(\pi)/(2L^2)$.

**Proof.** By Theorem 1 the nearest grid point gives an upper bound tending to $e_*$. Compactness, uniqueness and *Splice* force every minimizing ring point into the cluster neighborhood for large $L$. Minimize the approximating branch over the local grid with the uniform exponential error in (1). The branch is strictly monotone on either side of $p_*$ in a small interval. Equivalently, its positive quadratic lower bound forces any minimizer of the sampled branch to be at distance $O(\delta_L)$ by comparison with a nearest point. Taylor expansion and the lower bound $\delta_L$ on this distance prove (13). $\square$

For an elementary example take hard-core sites with number operators $n_i$ and hopping amplitude $1/2$,
$$
 H_L=\sum_i 4n_i+\tfrac12\sum_i
 (a_i^\dagger a_{i+1}+a_{i+1}^\dagger a_i).
$$
On each bond the hopping term is bounded below by $-(n_i+n_{i+1})/2$ by diagonalizing the one-particle block. Thus the vacuum is unique and two or more particles cost at least six. The one-particle energies $4+\cos p$ sample an isolated band exactly. Even rings have gap three. Odd rings have gap $4-\cos(\pi/L)$, so the quadratic sampling error cannot generally be removed.

## 7. An interacting example with a visible finite-size error

Change the hard-core chain to chemical potential ten, hopping $-1/2$ and nearest-neighbor attraction $-3n_i n_{i+1}$. The vacuum is again unique. The energy in particle number $m$ is at least $6m$, since at most $m$ bonds can be occupied at both ends. In the one-particle sector it is at least nine. Thus every two-excitation sum costs at least 18. All these bounds hold also on the line by the finite-particle core.

For two particles choose their separation $a\ge1$ on the line. Fourier transform the center coordinate, with the phase of the pair centered halfway between the particles. Either particle can move to increase the separation, with opposite half-step phases. The resulting hopping on the half-line is $-u$ with $u=\cos(p/2)$, and the diagonal is 20 except for 17 at separation one. The vector with entries $(u/3)^{a-1}$ has energy
$$
 \lambda(p)=17-u^2/3 .
$$
It is the only level below 18 in the two-particle fiber, since on vectors vanishing at the first site the energy is at least $20-2|u|$. Its weight for the probe creating one adjacent pair is $1-u^2/9$. The fiber formulas are valid for this elementary chain directly by Fourier transformation of the finite-particle sectors, with continuous local spectral matrices. They agree with the representation of Theorem 1 through the local probes.

On an odd ring $L=2m+1$ at momentum zero use one normalized orbit per separation $1,\ldots,m$. At $m$ the two outward moves return to the same orbit, giving last diagonal 19. The remaining matrix is the truncation of the half-line matrix with $u=1$. Thus the line energy $50/3$ is perturbed. For example exact rational bisection of the first eigenvalue on rings of lengths 9 through 61 gives a nonzero exponentially decreasing error. The test bounds the weight by taking the reciprocal squared norm of the eigenvector normalized to have first component one. This comparison samples both (1) and (2).

In fact the exponential scale in this example is sharp. Set $d_L=3^{-L}$. The finite level $E_L$ and its weight $W_L$ satisfy
$$
 \begin{aligned}
 E_L &= 50/3-(64/3)d_L+O(Ld_L^2),\\
 W_L &= (8/9)\left[1+(28-8L)d_L+O(L^2d_L^2)\right].
 \end{aligned}\tag{14}
$$
To see this put $v_a=z^{a-1}+z^{2m-a}$. The end condition $v_{m+1}=v_m$ holds, and the other condition $v_0=3v_1$ gives
$$
 1-3z=(3-z)z^{L-1}.
$$
The two sides are strictly decreasing and increasing respectively on $(0,1/3)$ and cross once. The resulting vector is positive, so gives the lowest level. First $z=1/3+O(d_L)$, then by substitution $z=1/3-(8/3)d_L+O(Ld_L^2)$. The energy is $20-z-1/z$. Summing the squares gives
$$
 W_L=\frac{(1+z^{L-2})^2}
 {(1-z^{2L-2})/(1-z^2)+(L-1)z^{L-2}} .
$$
The numerator is $1+18d_L+O(Ld_L^2)$ and the denominator is $(9/8)[1+(8L-10)d_L+O(L^2d_L^2)]$. These give (14). In this case the weight error even has an extra factor of length relative to the energy error.

## Reproduction and scope

The [finite calculations](https://github.com/phyous/math/blob/main/studies/isolated/check.py) include exact multiplicity and momentum weights, an explicit example of the sampling correction, and tests of the cut and localization estimates. The [separate calculation](https://github.com/phyous/math/blob/main/studies/isolated/challenge.py) examines an interacting chain with a bound pair. These are component checks. The infinite-volume argument relies on the written proofs cited above.
