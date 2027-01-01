## Abstract

Does a finite periodic computation predict every excitation branch of an infinite magnet? For a one-dimensional finite-range spin interaction, translation invariant with a unique uniformly gapped ground state on all large rings, we prove two-way approximation of the full joint energy and momentum spectrum on bounded energy windows. Both coordinates have error $O(1/L)$ for circumference $L$, and one can match total spin exactly under rotation symmetry. The first energy gap and both energy endpoints of every persistent internal gap converge at the faster rate $O(1/L^2)$. The second-order estimate also holds at fixed total spin and after adding any smooth function of momentum to the energies. Both orders occur already with nearest-neighbor interactions. For two-site interactions of order $r^{-\alpha}$, $\alpha>2$, the joint result survives with momentum error $O(1/L)$ and energy error $O(L^{-\min(1,\alpha-2)})$, allowing an arbitrarily small loss of exponent at $\alpha=3$. The comparison is between sets, without a quasiparticle or scattering-completeness assumption. The main step tests a reconnection of two rings for a long time and many translations using one local control spin. A separate argument for spectral edges uses slowly varying vacuum projections in doubled coordinates.

## 1. From a gap to the dispersion diagram

A rigorous lower bound on the first periodic gap, as in the [OpenAI spin-one calculation](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026), can be passed to the infinite line by testing local excitations. The converse comparison is harder. A delocalized sequence of eigenstates could locally resemble the ground state. More generally, one wants to know whether points **inside** a spectral plot can be spurious, how finely the finite momenta sample each part of the infinite spectrum, and whether a spectral edge can move appreciably even if no band appears or disappears.

For each site take a copy of $\mathbb C^d$ with fixed $2\le d<\infty$. Specify translation-invariant interactions by Hermitian terms $h$ with supports $X_h\subset[0,r_h]\cap\mathbb Z$ containing the endpoints and $|X_h|\le k$. Include onsite terms with $r_h=0$. Assume
$$
 \sum_{1+r_h\ge r}\|h\|\le C r^{-b}\qquad (r\ge1),\qquad b>1 .\tag{1}
$$
Here and below $\|\cdot\|$ on operators means operator norm. On a ring of circumference $L$ sum all translates with $r_h<L/2$, retaining the orientation. Let $H_L$ be this sum, with minimum $E_L$ and centered operator $D_L=H_L-E_L$. Assume that for **every sufficiently large integer $L$** the minimum is simple and the first positive eigenvalue of $D_L$ is at least $\gamma>0$.

Let $T_L$ implement the one-step shift, multiplied by the phase making it fix the ground vector $\Omega_L$. Write $\Sigma_L$ for the joint spectral set of $D_L,T_L$ in coordinates $(e,p)$, with shift eigenvalue $e^{ip}$, $p\in\mathbb T=\mathbb R/(2\pi\mathbb Z)$. When each $h$ is invariant under a common onsite representation of $\mathrm{SO}(3)$, we can append the **total spin** $j\in\{0,1,\ldots\}$ as a third coordinate, recording the joint spectrum separately in each isotypic subspace. The ground vector is then a singlet. We use either convention consistently on all systems.

Use the same definition for the closed support $\Sigma_\infty$ of the joint spectral resolution in the ground representation of the infinite line. Explicitly, the ground state $\omega$ is unique and pure by §2 below. In its Gelfand–Naimark–Segal (GNS) representation, local operators acting on the vacuum form a dense linear space. Dynamics, spatial shifts and the optional rotations are implemented by unitaries fixing the vacuum, acting on this dense space by transforming the local operators. The Hamiltonian $D_\infty$ generating the time unitaries $e^{itD_\infty}$ is nonnegative, with a simple vacuum and gap at least $\gamma$. Support refers to arbitrary open neighborhoods having nonzero spectral projection. Eigenvectors at individual infinite-system points need not exist.

**Theorem 1.** Put
$$
 \beta=\begin{cases}
 b-1 &1<b<2,\\
 1-\eta &b=2,\quad 0<\eta<1\text{ arbitrary},\\
 1 &b>2 .
 \end{cases} \tag{2}
$$
For any bounded energy window $[0,B]$, every point of $\Sigma_L$ or $\Sigma_\infty$ in that window admits a point of the other set with
$$
 |\Delta e|\le C_B L^{-\beta},\qquad
 |\Delta p|_{\mathbb T}\le C_B/L,\qquad
 \Delta j=0\quad\text{if recorded}. \tag{3}
$$
The partner can lie outside the window. Spin in the window is uniformly bounded. If two points occur in $\Sigma_\infty$, the sum of their energies and momenta occurs there too, with every spin from $|j_1-j_2|$ to $j_1+j_2$ when recorded.

**Theorem 2.** Suppose the interaction is finite range. Write $S_L=\operatorname{spec} D_L$ for the energy set alone and $S=\operatorname{spec} D_\infty$. For each bounded component $(u,v)$ of $(0,\infty)\setminus S$, including the first with $u=0$, the component $(u_L,v_L)$ of $(0,\infty)\setminus S_L$ containing $(u+v)/2$ is defined for all large $L$, and
$$
 |u_L-u|+|v_L-v|\le C_{u,v}L^{-2}. \tag{4}
$$
Theorem 1 alone gives $O(L^{-\beta})$ at these endpoints. Section 8 extends the extra order to fixed spin and smooth momentum penalties.

The setting includes all bounded pair interactions $O(r^{-\alpha})$, $\alpha>2$, with $b=\alpha-1$. The finite-range results apply, for example, to the antiferromagnetic spin-one Heisenberg chain given the all-length gap estimate of [*A lower bound of 0.266 for the spin-one Haldane gap from excited-state trials*](https://github.com/phyous/math/blob/main/studies/triplets/paper.md), §§8–10. The emphasis on all lengths matters. An even-size input alone does not give our hypothesis. None of the estimates needs a numerical Haldane bound in its proof.

The constants here depend on the interaction and on the fixed parameters, including the exponent loss in (2). They do not certify an error bar at a specified circumference. The theorems give neither multiplicities nor a particle interpretation of a dispersion curve. Even if a momentum happens to be on the finite grid, the conclusion in (3) allows a shift.

[Teufel](https://arxiv.org/abs/2612.37712), Corollary 7.1, proves convergence of the first periodic gap for finite range under bulk hypotheses. Section 7.2 uses two rings for a different comparison, of low-energy states of open chains. [Bachmann, Dybalski and Naaijkens](https://arxiv.org/abs/1412.2970), Propositions 5.3 and 5.4, give additivity of joint spectra under their assumptions and a general passage from uniform finite exclusions to bulk energy exclusions. We use the spectral-measure argument in that direction. The issues here are uniform rates, keeping track of momentum and obtaining the converse exclusion throughout a bounded energy window. We will use a controlled change of the connections of two rings for Theorem 1. Theorem 2 takes a different route using [Li and Zou](https://arxiv.org/abs/2611.06528), Supplement V–VI, to compare eigenstates through an averaged spatial cutoff.

## 2. The local cost of an excitation

We use the following inputs of the companion [*Power-law stability of the full excitation spectrum of uniformly gapped spin rings*](https://github.com/phyous/math/blob/main/studies/powerlaw/paper.md), denoted by [P]. To check the common hypothesis, fix $1<a<b$. By dyadic summation, $\sum_h(1+r_h)^a\|h\|<\infty$. We need the unperturbed case only.

* By [P], Lemma 2 and Theorem 6, $E_L=L e_*+o(1)$ for a constant $e_*$ and the local limits of the ring ground states are all $\omega$, the pure line ground state described in §1. Simplicity of the GNS vacuum and its gap also follow by taking limits in the local ground inequality and using the local core for the dynamics.

* The purity $\operatorname{Tr}\Omega_{L,I}^2$ of the reduced ground state on any contiguous arc $I$ is bounded below by a fixed positive constant by [P], (7). We write $\Omega_L$ also for the density matrix and use subscripts for restrictions.
* If $\rho$ is a translation-invariant state on the ring supported on one energy $e$ of $D_L$, then for an arc of length $r$
$$
 \|(\rho-\Omega_L)_I\|_1\le C e r/L .\tag{5}
$$
Indeed [P], (26) at zero perturbation bounds the **sum** over sites of the trace-norm deviations on balls of radius $r$ by $Cer$, and all summands are equal.
* There is an exact exchange on two equal rings with two corrections as in [P], Lemma 4 and (16). For $n_0\le n\le L/4$ it acts as two unitaries localized at the ends of an arc of length $n$, followed by the bare swap of the copies on that arc. Each correction uses its own auxiliary bit initialized at zero and admits an approximation at radius $R$ with norm error $C\min(n,R)R^{-a}$. On two copies of the ground state the output spins are exactly the same pair of ground states. On $\rho\otimes\Omega_L$ the probability of finding the second copy outside the ground ray at output is at most
$$
 C e n/L .\tag{6}
$$
For this choose translated corrections for the different arc positions. In (16) of [P] the sum of these probabilities is bounded by $C(ne+D(n))$, where by (5)
$$
 D(n)\le Ce\sum_{R=1,2,4,\ldots}\min(n,R)R^{1-a}\le C'en.
$$

Here are three consequences. First, if two fixed windows on the same ring become arbitrarily distant, the ground state on them approaches the product of the two marginal states in trace norm. Indeed extend the limits along a subsequence to a joint state of two infinite lines by considering successively larger fixed windows at the two centers. Its first marginal is pure, forcing factorization. For a positive contraction on the other line, conditioning without normalization gives a positive functional dominated by that pure state, hence a multiple of it. This proves the assertion for every limit. The argument works for varying tests of bounded norm on the fixed windows.

Second, if $e\le B$, total spin $j$ of a joint eigenstate is bounded by $C B$. Pick a highest-weight vector in the multiplet of given momentum and energy. Its expectations of the single-site generator of rotations around the third axis sum to $j$. In the ground state they vanish. Apply (5) at $r=1$. Also, for two basis vectors $\psi_q,\psi_{q'}$ in one such multiplet, the reductions of $|\psi_q\rangle\langle\psi_{q'}|$ on an arc differ from $\delta_{qq'}\Omega_{L,I}$ in trace norm by at most $C_B r/L$. This follows by polarization since every superposition in the multiplet is still an eigenvector of translation and energy.

Third, for two arcs $A,B'$ of radius $r$ centered opposite each other on a ring of length $2L$, for $e\le B$ and $n_0\le r\le L/100$,
$$
 \|(\rho-\Omega_{2L})_{A\cup B'}\|_1
 \le C_B\big(\sqrt{r/L}+r^{1-a}\big). \tag{7}
$$
Exchange a length-$8r$ interval centered up to rounding at $A$ with a fresh ring. Test the output on $A$ in the fresh copy and $B'$ in the original. Moving a norm-one test back through the bare exchange puts it on the two original arcs. Both corrections commute with that test up to $O(r^{1-a})$ by approximation at radius $r$. By (6), projection onto the whole fresh vacuum followed by normalization changes the output by $O_B(\sqrt{r/L})$ in trace norm, using purification and the pure-state overlap. We can assume the right side in (6) is less than $1/2$, since otherwise the claimed bound follows by enlarging its constant. This projection makes the two systems a product. Consequently the original joint state is within the claimed error of $\Omega_{2L,A}\otimes\rho_{B'}$, using also the same error for the second marginal. Apply (5), then the argument in the ground state, to obtain (7).

The square root is sufficient because we will use windows occupying a small fixed fraction of the circumference.

## 3. Joining unequal rings

Take $M\ge L$ and write
$$
 H=H_L+H_M,\qquad \Psi=\Omega_L\otimes\Omega_M.
$$
Tensor identities are implicit. Cut both directed rings before their sites numbered zero and redirect each incoming edge to the other ring. The result is a single directed cycle of length $L+M$. Let $K_x$ denote the corresponding uncentered Hamiltonian, $\Phi_x$ its ground vector and $x$ the pair of cuts. Use a graph retaining the original edges and the two new edges as undirected edges. Its balls have at most $C(1+r)$ sites at radius $r$, uniformly in both lengths. The four seam endpoints have uniformly bounded mutual distances. A neighborhood of the seam means a ball about one of them.

**Lemma 3.** Uniformly in the two lengths, for all large $L$,
$$
 \lambda=|\langle\Phi_x,\Psi\rangle|\ge c>0 .\tag{8}
$$
With one auxiliary bit at the seam there is a unitary $V$ mapping $\Psi\otimes|0\rangle$ to $\Phi_x\otimes|1\rangle$ up to phase. It can be approximated to any fixed norm accuracy in a fixed neighborhood of the seam. It commutes with the rotations when these are imposed.

The equal-length overlap argument is [P], §4. Here the first issue is the cutoff. For a term $h$ of span $r>0$, the difference $K_x-H$ uses at most $Cr$ translates, each within $Cr$ of the seam. Below $L/2$ only crossing terms change. At $L/2\le r<M/2$, there are at most $L$ starts on the short ring and only crossings change on the longer one. For $r\ge M/2$ count all terms. Thus the difference has uniformly bounded norm and the tail from spans at least $m$ is $O(m^{1-b})$.

Take any sequence with $L\to\infty$. By local convergence choose $m\to\infty$ sufficiently slowly, $m\le L/4$, that the ground marginals on the first $m$ sites of the two rings approach each other in trace norm. Swap these sites by $U$, and write $y$ for the cuts after them. Then $U K_x U=K_y$ exactly. The exchange switches the two outgoing edges at both cuts and relabels the internal edges of the swapped arcs. Both joined cycles have length $L+M$, so relabeling sends every oriented span to the corresponding one with the same cutoff even though the original lengths differ. Also
$$
 U H U-H=(K_x-H)+(K_y-H)+o(1) \tag{9}
$$
in norm. All terms of span less than $m$ agree after summation over their starts since each crosses at most one cut, and for the rest the same $Cr$ count applies to $UHU-H$. Indeed each swapped site touches at most $k$ translates per label on each original ring, and $m$ is at most the span in this tail.

For fixed compact time intervals the operator $F_x(t)=e^{itK_x}e^{-itH}$ is approximable uniformly by operators supported on the two original ring windows about $x$. Indeed
$$
 F_x'(t)=iF_x(t)e^{itH}(K_x-H)e^{-itH}.
$$
First truncate the difference to fixed spans, then approximate its evolution locally and solve the truncated equation. The evolution approximation follows from §4 below, which is independent of the overlap, or directly from the local dynamics estimates in [P], §3. With the separate ring dynamics, distances here are along the original rings. The same applies at $y$. Equation (9) therefore gives
$$
 e^{itUHU}e^{-itH}=F_x(t)F_y(t)+o(1)
$$
uniformly on compact times. Differentiating the product gives only the additional commutator of the $x$ generator with the $y$ unitary, tending uniformly to zero.

Taking expectations in $\Psi$ gives the square of the expectation of $F_x(t)$ up to $o(1)$, by §2 applied in each ring and by translation. Integrate against a real even Schwartz function with smooth Fourier transform supported in $(-\gamma/2,\gamma/2)$ and equal to one near zero. The expectations are uniformly bounded. On the left only the ground projection passes. On the right frequencies **add**, with total ground shift $2(E_{L+M}-E_L-E_M)=o(1)$. Thus only the pair of ground frequencies passes. This gives
$$
 \big(\operatorname{Tr}\Omega_{L,[0,m)}\Omega_{M,[0,m)}\big)^2
 =|\langle\Psi,U\Psi\rangle|^2=\lambda^4+o(1).
$$
By the choice of $m$ and the purity bound in §2 the left side stays bounded below. Since the sequence was arbitrary this proves (8).

From now on center $H,K=K_x$ at their respective ground energies, writing $H,K$ for the results. For the same Schwartz function $w$ put
$$
 A=\int w(t)e^{itK}e^{-itH}\,dt,\qquad
 V=\exp\left(\frac{\pi}{2\lambda}
 \begin{pmatrix}0&-A^*\\ A&0\end{pmatrix}\right).\tag{10}
$$
Choosing phases for positive overlap gives $A\Psi=\lambda\Phi_x$, $A^*\Phi_x=\lambda\Psi$. Thus $V$ effects the stated rotation. The uniform local approximation follows by time truncation and the approximation of $F_x(t)$, since (8) holds. All factors commute with simultaneous rotations. This proves Lemma 3.

## 4. A propagation estimate allowing one shared control

The time needed for the spectral comparison grows with $L$. In particular a bound with an uncontrolled power of time would lose the claimed exponent. We use the scale iteration of long-range Lieb–Robinson theory, especially [Tran et al.](https://arxiv.org/abs/2103.15828), Theorem 1 and Supplement S1, and [Kuwahara and Saito](https://arxiv.org/abs/1910.14477). We give the variant needed here. It uses norms incident to balls at their own scale. A single control bit will occur in many of the long interaction terms. The tail at that one site can then be too large for a per-site assumption of the original strength.

**Lemma 4.** Let the finite connected graphs have balls of cardinality at most $C(1+R)$ at radius $R$. Each vertex carries a finite quantum system. Write the Hamiltonian as a sum of Hermitian terms $g$ of integer scales $s_g\ge1$ and support diameters at most $C s_g$. Assume for every ball $B_R$ and $1\le r\le R$
$$
 \sum_{\operatorname{supp}g\cap B_R\ne\emptyset,\ s_g\ge r}\|g\|
 \le C R r^{-b}, \qquad b>1. \tag{11}
$$
Ignore scalar shifts. For any fixed $\delta>0$ and initial support in a fixed-radius ball, each norm-one observable evolved up to times $|t|\le c_\delta R^\beta$ has an approximation within $\delta$ on the concentric ball of radius $C_\delta R$. Take integer $R\ge1$, or use its integer part and adjust constants. The exponent is (2), uniformly in the graphs. Constants can depend on the initial radius.

### Cells and commutators

At integer scale $r$ choose maximal centers with distances greater than $r$ and assign each vertex to a nearest center. Call the cells $i$ and put $d_r(i,j)$ equal to center distance divided by $r$. Each cell has radius at most $r$ in the graph. There are at most $C(1+m)$ centers at $d_r$-distance at most $m$ from any one. Indeed the disjoint balls of radius $\lfloor r/2\rfloor$ have at least $c r$ vertices by connectivity when there is more than one center. For a conjugation $\sigma$ by a unitary define
$$
 M_r(\sigma)=\sup_{i,j,A_i,B_j} e^{d_r(i,j)}
                 \|[\sigma(A_i),B_j]\|
$$
using contractions supported on the indicated cells. For contractions on unions of cells $I,J$ this implies
$$
 \|[\sigma(A_I),B_J]\|\le 4 M_r(\sigma)
        \sum_{i\in I,j\in J} e^{-d_r(i,j)} .\tag{12}
$$
To extend from a single testing cell to $J$, average $\sigma(A_i)$ successively over all unitaries on each cell in $J$. Each averaging costs at most the single-cell commutator bound and the resulting operator commutes with $B_J$. Move $\sigma$ to the other side as $\sigma^{-1}$ and repeat for $I$. This also shows that a single-input evolved operator has a local approximation by averaging over cells outside any desired set, with error bounded by summing the corresponding commutator bounds.

For a time-dependent evolution $\rho'_t(A)=\rho_t(i[G(t),A])$, $\rho_0=1$ as a map, decompose $G=\sum_Z G_Z$ on cell sets $Z$. Then for every conjugation $\sigma$
$$
 M_r(\sigma\circ\rho_t)\le 4M_r(\sigma)e^{2J|t|},
 \qquad
 J=\sup_{u,i}\sum_{Z\ni i}|Z|e^{\operatorname{diam}_{d_r}Z}\|G_Z(u)\|.
 \tag{13}
$$
Indeed for a fixed test $B_j$ take the commutator supremum $C_t(I)$ over input contractions on $I$. In the derivative only $Z$ meeting $I$ contribute. The Jacobi identity gives a commutator evolution of the quantity being bounded, generated by the sum of those transported terms, plus terms of norm at most $2\|G_Z\| C_t(Z)$. The former evolution is isometric. The initial bound is (12), and
$$
 \sum_{Z\cap I\ne\emptyset}\|G_Z\|\sum_{z\in Z}e^{-d_r(z,j)}
 \le J\sum_{i\in I}e^{-d_r(i,j)} .
$$
Dividing by the sum on the right and applying Gronwall gives (13), in either time direction.

Write $\tau_{r,t}$ for the evolution truncated to $s_g\le r$. At $r=1$ (11) and bounded diameters give, by (13),
$$
 M_r(\tau_{r,t})\le A_r\exp(v_r|t|/r) \tag{14}
$$
with $A_1,v_1$ fixed, both at least two. We propagate (14) to larger radii.

### One change of scale

Let $R>r$ be integer radii, $K=R/r$ possibly nonintegral, and $T\ge 2$ with $K\ge 10+\log A_r+\log T$. Take
$$
 |t|\le h=T R/v_r .
$$
A contraction originally in a fixed number of $R$-cell radii of an anchor $i$ evolves by $\tau_{r,t}$ into a sum of operators on $R$-cell balls about $i$. The first radius is $m_0=\lceil T+C_0\rceil$, with norm at most one. The additional integer radii $m>m_0$ cost at most
$$
 C\exp[-K(2+(m-m_0)/2)] \tag{15}
$$
in norm per radius. Here $C_0$ depends on the fixed starting radius and the graph constants.

For details, the input meets at most $C K$ fine cells. To truncate to the coarse ball of radius $m$ we may keep only fine cells contained in it. The removed fine centers are at fine distance at least $K(m-C_1)$ from any input center by the cell radius bounds. By (12), (14), the linear cell count and averaging, the truncation costs at most
$$
 C K (1+K m) A_r \exp(K(T-m+C_1)).
$$
Take normalized partial-trace approximants and difference the successive radii. Formula (15) follows by taking $C_0$ sufficiently large, since $A_r T\le e^K$ and the remaining polynomial in $K$ and $1+(m-m_0)$ is absorbed with the indicated slack. Applying (12) at scale $R$ to each output for a one-cell input gives
$$
 M_R(\sigma\circ\tau_{r,t})
 \le \exp(T+C\log(T+1)) M_R(\sigma). \tag{16}
$$
Indeed the ball at $m$ costs at most $C(1+m)e^m$ after weighting the test at $j$ by $e^{d_R(i,j)}$. The coefficient one on $T$ here will matter.

Now $\rho_t=\tau_{R,t}\circ\tau_{r,-t}$ has the derivative in (13) with
$$
 G(t)=\tau_{r,t}\left(\sum_{r<s_g\le R}g\right).
$$
Use the same decomposition for each $g/\|g\|$, anchoring at an $R$-cell meeting its support. For a fixed $R$-cell, the sum of original norms contributing at shell $m$ to this cell is at most $C(1+m)Rr^{-b}$ by (11) on a graph ball of radius $(m+2)R$. Each shell has at most $C(1+m)$ cells and diameter at most $2m$. Thus the constant $J$ in (13) at scale $R$ satisfies
$$
 J\le C e^{CT} R r^{-b}.
$$
This follows by multiplying the shell bounds by $e^{2m}$ and the two linear factors, using $K\ge 10$ in (15).

Apply (16) with $\sigma\circ\rho_t$ and then (13). For $|t|\le h$ we obtain
$$
 M_R(\sigma\circ\tau_{R,t})
 \le \exp\!\left(T+C\log(T+1)+C e^{CT}Rr^{-b}|t|\right)M_R(\sigma). \tag{17}
$$
Break a general time interval into complete pieces of length $h$ and a possible remainder. Since $M_R(\mathrm{id})\le 2$, this proves (14) at scale $R$ with
$$
 \log A_R=C_* T,\qquad
 v_R=\left(1+C\frac{\log(T+1)}T\right)v_r+
      C e^{CT} K^2 r^{2-b}, \tag{18}
$$
for uniform constants $C,C_*$ large enough.

### Choosing the scales

For $1<b\le2$ take $T=2$ and $K$ a large fixed integer, meeting the scale condition and making the first multiplier in (18) strictly less than $K^{1-\beta}$. Iterating gives $v_r\le C r^{1-\beta}$ at the resulting scales and bounded prefactors. For arbitrary large $R$ take one last step from $r$ with $K\le R/r<K^2$, with the same conclusions up to constants. Hence $M_R(\tau_{R,t})\le C$ for $|t|\le R^\beta$.

For $b>2$ take on step $i=1,2,\ldots$
$$
 T_i=(i+i_0)^{3/2},\qquad K_i=\lceil\exp(i+i_0)\rceil,
 \qquad r_i=\prod_{j=1}^i K_j,\quad r_0=1.
$$

For large $i_0$ the scale conditions hold at every step. The product of the first multipliers in (18) is bounded and the additive costs are summable, since $\log r_{i-1}$ grows quadratically. Thus $v_{r_i}$ is bounded. The prefactors $A_{r_i}$ need not be bounded. For $r_i\le R<r_{i+1}$, take the single step (17) from $r=r_{i-1}$ to $R$, with $T=\max(2,v_r)$, $\sigma=\mathrm{id}$. Indeed the new ratio is between $K_i$ and $K_i K_{i+1}$ and exceeds $10+\log A_r+\log T$ for large $i$. The last exponent in (17) stays bounded for $|t|\le R$ since $R^2 r^{-b}\le K_i^2 K_{i+1}^2 r_{i-1}^{2-b}$. This gives the same conclusion for $M_R$ with $\beta=1$.

For either choice, averaging and differencing at scale $R$ now decompose the truncated evolution of a fixed local contraction, at any such time, into shells supported on graph balls of radius $C(1+m)R$ with norms at most $C(1+m)e^{-m}$, $m\ge0$. The sum of discarded interaction norms meeting each ball is at most $C(1+m)R^{1-b}$ by (11). Duhamel's formula therefore bounds the full versus truncated error by
$$
 C |t| R^{1-b}.
$$
Take $|t|\le c_\delta R^\beta$ for small enough $c_\delta$, and retain a fixed number of shells. Bounded initial scales are covered by enlarging constants, or by integrating the commutator of the unevolved local operator with the full Hamiltonian for a short time. This proves Lemma 4.

## 5. Testing energy and momentum through the reconnection

Write $T_H=T_L\otimes T_M$, $T_K=T_{L+M}$ with the ordering of the joined cycle. Keep the auxiliary bit of (10) inert under dynamics, shifts and rotations. For integer $l$ define
$$
 B(t,l)=V^*T_K^l e^{itK} V e^{-itH} T_H^{-l}. \tag{19}
$$
This unitary fixes $\Psi\otimes|0\rangle$. Interchanging the two systems and replacing $V$ by $V^*$ gives a reverse version fixing $\Phi_x\otimes|1\rangle$.

**Lemma 5.** Both tests in (19) can be approximated to any fixed accuracy $\delta>0$ on the auxiliary bit and the radius-$R$ seam neighborhood, uniformly for $|t|\le c_\delta R^\beta$, $|l|\le c_\delta R$, and $R\ge R_\delta$.

Add one more two-level system at the seam and use
$$
 \widehat H=H\otimes 1+(K-H)\otimes|1\rangle\langle1| .
$$
This satisfies (11) on the graph of §3. For $H$, with scales $1+r_h$, the total incident norm of terms of scale at least $r$ at one site is bounded by $C k r^{-b}$ by (1). For $K-H$ use the $Cr_h$ count and support estimate of §3. Appending the common control leaves diameter $O(1+r_h)$ and the entire tail has norm sum $O(r^{1-b})\le O(Rr^{-b})$. The centered energy difference contributes a bounded term at the control, of scale one.

Evolving $V\otimes|1\rangle\langle0|$ gives $e^{itK}Ve^{-itH}$ in that matrix entry. First approximate $V$ at a fixed radius, then apply Lemma 4, decreasing the time coefficient to allow radius $R/3$. The reverse entry follows by taking adjoints. Now
$$
 B(t,l)=V^*\big[T_K^l(e^{itK}Ve^{-itH})T_K^{-l}\big]\,
                \big[T_K^l T_H^{-l}\big].
$$
The middle factor has support enlarged in radius by at most $|l|$, up to the same error. The last factor is, apart from a scalar phase, a permutation supported within $|l|+O(1)$ of the seam. A site farther away traces identical paths in the two geometries. This proves the lemma.

Here is the resulting comparison for rings. Use coordinatewise sums in energy and momentum, and allow every coupled spin between the difference in absolute value and the sum.

**Proposition 6.** Fix an energy bound $B$. Both statements hold for sufficiently large $M\ge L$.

1. Every sum of a point of $\Sigma_L$ and a point of $\Sigma_M$, of total energy at most $B$, has a partner in $\Sigma_{L+M}$ satisfying (3).
2. Every point of $\Sigma_{2L}$ of energy at most $B$ has such a partner among sums of two points of $\Sigma_L$.

In either case the proof gives mass at least $1/2$ in the closed target rectangle for the projected trial vector specified below.

For the first assertion let $\xi$ be a tensor product of joint eigenvectors on the two rings, with bit zero. In the spin version take a normalized vector of the requested total spin in the tensor product of two corresponding irreducible multiplets. The restrictions of this input and of $\Psi\otimes|0\rangle$ to the seam neighborhood of radius $R$ differ by at most $C_B(R+1)/L$ in trace norm, for $R<L/8$. For product vectors apply (5) to each factor, since that neighborhood lies within one arc of length $O(R+1)$ on each ring. For a coupled vector expand its projector into products of multiplet matrix units. Each reduced unit is approximated by the vacuum marginal times its trace by §2. Their number and the sum of absolute coefficients are bounded in terms of $B$ by the spin bound.

For the second assertion start with a joint eigenvector on the joined ring of length $2L$, with bit one. The graph neighborhood now lies within two arcs of radius $R+O(1)$ about opposite sites, so by (7) the deviation from the corresponding vacuum input is at most
$$
 C_B\big(\sqrt{R/L}+R^{1-a}\big)
$$
for large $R$ small compared with $L$. This is the reason for reverse comparison only at equal lengths.

Take $R=\lfloor\epsilon L\rfloor$ for small fixed $\epsilon>0$. By Lemma 5 and the vacuum identity we can arrange, for a fixed $c>0$ and all large $L$,
$$
 \big|\langle\xi,B(t,l)\xi\rangle-1\big|\le 1/16,\qquad
 |t|\le c L^\beta,\quad |l|\le c L ,\tag{20}
$$
using reverse notation in the second case. Also the probability of the wrong output bit after $V$ is at most $1/16$ by the same argument with the pulled-back bit projector and Lemma 3. To see the order of choices, first choose the approximation error small compared with $1/16$, then $\epsilon$ small enough for both trace bounds, then take $L$ sufficiently large and $c$ as allowed by Lemma 5.

Project $V\xi$ onto the correct bit and remove that bit, keeping the vector unnormalized. Its joint spectral measure in the target has mass at most one and lies entirely in the requested spin when recorded. If the input has coordinates $(e,p)$ and the measure is $\nu$, then
$$
 \left|\int e^{it(e'-e)+il(p'-p)}\,d\nu(e',p')-1\right|\le 1/8 .\tag{21}
$$
Indeed before bit projection the integral is exactly the expectation in (20), and removing the wrong bit subtracts a measure of mass at most $1/16$.

Average (21) over the two ranges with uniform time and uniform integer shift, including both signs. The kernel is
$$
 \frac{\sin(cL^\beta\Delta e)}{c L^\beta\Delta e}
 \frac{\sin((2N+1)\Delta p/2)}{(2N+1)\sin(\Delta p/2)},\qquad
 N=\lfloor cL\rfloor,
$$
with continuous values at the removable singularities. Its absolute value is at most one and at most $1/3$ outside a closed rectangle of the size (3) with $C_B$ sufficiently large, using $|\sin(\Delta p/2)|\ge|\Delta p|_{\mathbb T}/\pi$. Thus the mass inside is at least $1/2$. The joint spectrum on the two-ring output consists precisely of the stated sums, by the tensor-product rule for spins. This proves the proposition.

## 6. Passing to the line

We first record how local spectral measures converge. Suppose bounded operators $A_m$ on rings of sizes $m\to\infty$ can be approximated uniformly in norm to arbitrary accuracy by operators on fixed intervals about a marked origin. After passing to a subsequence and identifying these local algebras in order, the $A_m$ converge locally in norm to a quasi-local line operator $A$. More explicitly, take a diagonal subsequence on successive local approximations of accuracy $2^{-s}$, using finite dimensionality. The limiting approximants form a norm Cauchy sequence. The same conclusion holds without passing to a subsequence if the operators are copies of a single fixed local observable.

The joint spectral measures of $A_m\Omega_m$ converge weakly to that of $A\Omega_\infty$, separately in each spin sector if desired. Indeed the characteristic functions are vacuum expectations of
$$
 A_m^*\,\tau_t^{H_m}\!\left(\operatorname{shift}^l(A_m)\right),
$$
with a rotation of the right-hand operator also included when testing the group. All ground phases cancel. The dynamics converge in local norm for fixed times. One direct argument for a fixed local input of support size $q$ expands the iterated commutators. At step $s$ each individual string touches at most $q+ks$ sites, so the absolute norm sum at order $n$ is bounded before time factors by
$$
 \|A\|\, C^n\prod_{s=0}^{n-1}(q+ks).
$$
At each fixed order, strings containing a span above a large cutoff have vanishing total contribution uniformly by (1), and the remaining terms agree on large rings and the line. This gives convergence at short times by the exponential series with radius bounded below independently of $q$. Iterate by local approximation and isometry. The ground expectations then converge by §2. For a fixed spin insert its projector by Haar integration against the conjugate character times the dimension, and use dominated convergence. Fourier convergence, including convergence of the masses at $(t,l)=(0,0)$, gives weak convergence of the finite measures. Equivalently, the real-coordinate marginal is tight by the continuity theorem and Fourier transforms determine all subsequential limits on $\mathbb R\times\mathbb T$.

Thus every open neighborhood of a point of $\Sigma_\infty$ meets every sufficiently large $\Sigma_m$. The corresponding line projection is nonzero on some local vector by cyclicity, so the neighborhood has positive mass for that vector, and eventually for the corresponding finite vectors. This also bounds the possible spins in a bounded line window, by applying the ring bound in a slightly larger window.

For the quantitative direction **from a ring to the line**, fix a sufficiently large $L$ and an input eigenvector $\psi$ of that ring. Join to a ring of length $M$ in its ground state with $M\to\infty$. With phases adjusted, the projected trial vector of §5 equals $A_{L+M}\Phi_x$ up to phase, where
$$
 A_{L+M}=\langle1|V\left(
    |\psi\rangle\langle\Omega_L|\otimes 1_M\otimes1_{\rm bit}
                          \right)V^*|1\rangle .\tag{22}
$$
This identity uses the exact action of $V$ on the vacuum. For fixed $L$ the sequence meets the uniform approximation condition on the joined ring. An approximant to $V$ at seam radius $r$ acts within the length-$L$ segment and two adjacent pieces of total length $O(r+1)$ for large $M$. By weak convergence along a subsequence, the closed rectangle of Proposition 6 retains mass at least $1/2$ in the line spectral measure. This proves (3) in this direction.

For the reverse rate use induction over windows $B=j_0\gamma/3$, $j_0=1,2,\ldots$, starting below $\gamma$, where there is only the vacuum. Fix a line point in the current window and a target circumference $L$. First approximate the point on a sufficiently large ring of size $2^k L$, within $1/L$ in energy and momentum and with the requested spin. This uses the qualitative direction just proved. Apply the reverse part of Proposition 6 down the dyadic lengths. As long as the resulting pair has at most one positive energy, follow that point, or the vacuum if both vanish. The discarded vacuum contributes zero in every coordinate. The errors accumulate geometrically, bounded by
$$
 1/L+C_{B+\gamma}\sum_{i\ge0}(2^i L)^{-\beta}
$$
in energy and by the analogous sum with exponent one for momentum. Throughout use the constants for $B+\gamma$, which are valid because the bound is less than $\gamma/6$ for all sufficiently large $L$. Without branching this proves (3).

If the first branching results in two positive energies on rings of size $m\ge L$, each is at most $B-5\gamma/6$ because the other is at least $\gamma$. Move both points to the line by (22), with errors $O_B(m^{-\beta})$ and $O_B(1/m)$. For large $L$ both are in the previous induction window. Move them by induction to rings of sizes $\lfloor L/2\rfloor$ and $\lceil L/2\rceil$ respectively. Apply the first part of Proposition 6 to join into the target ring, choosing the original coupling of the spins. Every added error has the required order and only a fixed number are added at this induction step. All size thresholds can depend on the window. This completes both directions.

Finally approximate two line points on equal large rings, join, and return to the line by (22). Closedness gives every asserted sum, including every permissible coupling. This proves Theorem 1.

## 7. Faster convergence at spectral edges

Here we assume finite range. The idea is to erase an interval that already has a high probability of looking like the vacuum. Averaging the erasure over a range of endpoints gives a double commutator of order $L^{-2}$. For this part momentum is used only in the choice of an input vector.

### Product coordinates and individual vacuum annihilators

Fix an energy ceiling $B$ higher by at least two than all the endpoints being compared. Double the physical system with its complex conjugate and give the auxiliary chain a fixed weight $A\ge1$ with $A\gamma>B+2$. The centered enlarged Hamiltonian is
$$
 D_n\otimes1+A\,1\otimes\overline{D_n}.
$$
Below $B+2$ this has precisely the original energies and every corresponding vector has the conjugate vacuum in the second copy. We use Li and Zou, [Supplement](https://arxiv.org/abs/2611.06528), (28), Theorem V.1 and Theorem VI.1. In their notation let $T_n^{\rm prep}$ be the compatible unitary sending the doubled ground vector to the same onsite product vacuum on each length. Write $K_n$ for the enlarged Hamiltonian in these product coordinates and $Q_x$ for the onsite projection off the product vacuum factor. Equations (88), (89) and (156) give the following properties.

* Conjugation by the preparation or its inverse sends an operator $B_X$ into its radius-$r$ neighborhood up to error $C |X|\|B_X\| e^{-cr}$ in norm.
* On sizes $n\le m$, identify the sites $0,\ldots,n-1$. Preparations conjugating the same operator supported in an interval $X$ there give results differing in norm by at most $C |X|\|B_X\|e^{-c d}$, where $d$ is the distance of $X$ to the ends of the common segment. The smaller operator is extended by the identity on extra sites.
* There is a uniform $\kappa>0$ for which
$$
 K_n\ge \kappa\sum_x Q_x .\tag{23}
$$

The source hypotheses are met by our fixed finite-range translation-invariant interaction and the simple uniform ring gap, restricting throughout to sufficiently large sizes. The preparation is for the original unweighted double. Raising the weight preserves (23) by positivity.

For clarity we construct a decomposition of $K_n$ into Hermitian operators $B_{n,x,r}$ supported on balls of radius $r\ge1$ about $x$, with each one annihilating the product vacuum. They obey, for every fixed $s$,
$$
 \|B_{n,x,r}\|\le C_s(1+r)^{-s},\qquad
 \|B_{n,x,r}-B_{m,x,r}\|\le C_s(1+d)^{-s}
       \quad\text{if }r\le d/3, \tag{24}
$$
where $d$ is now the distance from $x$ to the ends of the common segment. One can stop increasing the radius when the ball fills the ring.

Group the physical enlarged terms by starting site into operators $h_x$ of bounded range and norm. Average each under the enlarged dynamics against the filter $w$ of (10). Their sum is unchanged. The average at each site acts on the ground vector as its own expectation, by the gap. On conjugating by the preparation and subtracting the expectation, we get operators $B_{n,x}$ summing to $K_n$ and killing the product vacuum individually.

Before conjugation the filtered operators, without centering, have uniformly local approximations to every power of radius, identical on common neighborhoods of that radius. Indeed evolve with only the terms wholly inside the neighborhood. The finite-range estimate (13) at unit scale bounds the commutator against the bounded number of boundary terms by $C\exp(C|t|-c r)$, using this restricted evolution. Exterior terms disjoint from the neighborhood commute exactly. Duhamel's formula up to $|t|\le c' r$ for small $c'$ and rapid decay of $w$ beyond this interval give the assertion. After conjugation, use the first preparation estimate with a half-radius approximation. For comparing sizes, use the identical physical approximants at distance $\lfloor d/3\rfloor$ and the second preparation estimate. Centering costs at most another copy of the comparison error, since expectations after preparation use identical onsite product factors.

Now apply the conditional expectation evaluating exterior sites in their product vacuum and extending by the identity. This is a contraction preserving the vacuum-annihilation property, and its approximation error is bounded by twice that of any local approximation. Taking the radius-one result followed by differences at consecutive radii gives (24). For comparisons inside the common segment the expectations there use the same product factors.

### An averaged vacancy projection

Consider two sizes with minimum $N$ and difference at most $\theta N/8$, where $\theta\in(0,1/4)$ will be fixed sufficiently small. Either size can be the source $n$ and the other the target $m$. Work on the common larger space with operators on the shorter ring extended by identity factors. Vectors on that ring are extended by product vacuum factors in the product coordinates.

Choose a source energy $e\le B$ and a unit eigenvector $\psi$ of $K_n$ that before preparation has definite physical momentum. Such a vector exists by the auxiliary gap. In product coordinates let
$$
 P_X=1-\prod_{x\in X}(1-Q_x)
$$
be the test for at least one active site. On any interval $X$ of the source with $|X|\le\theta N$,
$$
 \langle\psi,P_X\psi\rangle\le C_B (\theta+(\log N)/N)+O(N^{-3}). \tag{25}
$$
Indeed inverse preparation gives a physical operator approximable in an enlargement by $C'\log N$ with error $O(N^{-3})$ by (88) of Li and Zou. Its vacuum expectation vanishes. The trace distance of the physical enlarged eigenstate from the enlarged vacuum on that enlargement is bounded by (5), since the auxiliary copy remains exactly in its own ground state.

For every integer $\theta N/8\le t\le\theta N/4$ project onto zero activity outside $[t,N-1-t]$, using the larger space. Call the average of these projections $W$. The tested exterior on the source is a single arc of length at most $\theta N$. By (25), choosing $\theta$ small and $N$ sufficiently large gives
$$
 \|W\psi\|\ge\langle\psi,W\psi\rangle\ge 3/4. \tag{26}
$$
The range lies in the embedded target space. The vacuum is fixed and a vector orthogonal to it remains orthogonal.

For any short interval $X$ contained within the common segment, an operator $B_X=P_X B_X P_X$ satisfies, as forms,
$$
 \begin{aligned}
 |\langle f,[B_X,W] g\rangle|
 &\le C |X| N^{-1}\|B_X\|\|P_X f\|\|P_X g\|,\\
 |\langle g,[W,[W,B_X]]g\rangle|
 &\le C |X|^2 N^{-2}\|B_X\|\|P_X g\|^2.
 \end{aligned} \tag{27}
$$
To see this, fix the individual occupations $Q_x$ off $X$. On nonempty occupation patterns of $X$ the values of $W$ differ by at most $C|X|/N$. Only cuts through $X$ can distinguish two nonempty patterns. Subtract a common scalar on this sector in each commutator. The zero sector is killed by $B_X$. Sum the estimates on the orthogonal exterior sectors by Cauchy–Schwarz.

### Two moments

Up to norm errors smaller than any fixed inverse power of $N$, $K_m$ and $K_n$ can be written
$$
 K_m=C_0+R_m,\qquad K_n=C_0+R_n,\qquad
 W R_i=R_i W=0 .\tag{28}
$$
Indeed discard $r>\theta N/200$ in (24). Each remaining term whose ball misses the largest of the intervals defining $W$ kills $W$ on both sides by the product vacuum property, even if its ball wraps across the seam. All balls meeting that interval lie well inside the common segment and coincide across the two sizes. Their centers are at distance $d>\theta N/10$ from the ends for large $N$. Use (24) to choose one copy of their sum for $C_0$.

For target vectors $f$ in the embedded target space,
$$
 \begin{aligned}
 |\langle f,(K_m-e)W\psi\rangle|
 &\le |\langle f,[C_0,W]\psi\rangle|+O(N^{-3})\|f\|\\
 &\le C_B N^{-1}\|(1+K_m)^{1/2} f\|. \end{aligned} \tag{29}
$$
The first line uses $K_n\psi=e\psi$. In the second line every common term on $X$ satisfies $B_X=P_X B_X P_X$ by Hermiticity and vacuum annihilation. Apply (27) and sum by Cauchy–Schwarz. For fixed radius $r$,
$$
 \sum_x\|P_{X(x,r)}g\|^2\le(2r+1)\sum_x\langle g,Q_xg\rangle
$$
on the common terms, bounded via (23) on the corresponding ring. The two factors use $g=f$ and $g=\psi$, and (24) absorbs all polynomial factors.

Likewise
$$
 \langle W\psi,(K_m-e)W\psi\rangle
 =-\tfrac12\langle\psi,[W,[W,C_0]]\psi\rangle+O(N^{-3})
 =O_B(N^{-2}).\tag{30}
$$
Use (28), the source eigen-equation on both sides and the second estimate in (27).

Let $\mu$ be the spectral probability measure of $W\psi/\|W\psi\|$ in the target. Taking the dual norm in (29), then using (26) and (30), gives
$$
 \int\frac{(s-e)^2}{1+s}\,d\mu(s)\le C_B N^{-2},\qquad
 \left|\int(s-e)\,d\mu(s)\right|\le C_B N^{-2}. \tag{31}
$$

### Converting the moments to endpoints

For the first gap apply (30) to a lowest positive excitation. Its image has no vacuum component. The target first gap is thus at most $e+O_B(N^{-2})$ by (26). Reverse the roles to bound the absolute difference. The first gaps lie in some fixed bounded window. For instance a single-site unitary with zero vacuum expectation is obtained by cycling a basis diagonalizing that site's density matrix. Acting with it gives a state of bounded excitation energy, by the bound on incident interactions.

For an internal gap $(u,v)$ let $c=(u+v)/2$. By Theorem 1, at all sufficiently large sizes the two endpoints about $c$ stay a fixed positive distance from $c$ and converge to $u,v$. Indeed a compact interior subinterval is eventually empty by comparison with the line, and the line endpoints are approached by ring points.

Take $e=u_n$, the last source energy below $c$. By the first bound in (31) the target mass above $c$, and its contribution to the signed first moment about $e$, are both $O(N^{-2})$. This uses that $|s-e|$ is bounded below there and $(1+s)/|s-e|$ is bounded above. The remaining mass is $1-O(N^{-2})$ at energies at most $u_m$, since the auxiliary excitations lie above $c$. The second bound of (31) gives $u_m\ge u_n-O(N^{-2})$. For $e=v_n$ interchange upper and lower half-lines to obtain $v_m\le v_n+O(N^{-2})$. The auxiliary gap exceeds $v_m$ as well. Reverse the lengths for the other inequalities.

Start at $L$, take successive sizes $n\mapsto n+\lfloor\theta n/8\rfloor$ and sum these absolute endpoint differences. The series is $O(L^{-2})$ and the endpoints converge by Theorem 1. This proves Theorem 2.

## 8. Momentum-dependent energies and fixed total spin

An energy edge can disappear on projecting onto the energy axis. For example, to compare energies near one momentum, one may penalize other momenta by adding a smooth real function $f$ of $p$. Write
$$
 S_{L,f}=\{e+f(p):(e,p)\in\Sigma_L,\ e>0\}
$$
and use the same convention on the line. Optionally impose any **fixed** total spin $j$, using just that part of the joint set in both definitions. The exclusion of the vacuum is deliberate. The sets are closed by compactness on bounded windows. Suppose the line set is nonempty.

**Theorem 3.** In the finite-range setting the minimum and both endpoints of every bounded gap of $S_{L,f}$ corresponding to a fixed gap of $S_{\infty,f}$ converge with error $O(L^{-2})$. Use the midpoint convention of Theorem 2 for gaps. It suffices that the real function $f$ have an absolutely convergent Fourier series with $\sum_l(1+|l|)^3|\widehat f(l)|<\infty$.

Theorem 1 already gives convergence without the second-order estimate, since $f$ is Lipschitz. We give details of two additional bounds needed to apply §7. Write $U_n$ for the simultaneous physical shift of the two rings of the enlarged system, normalized to fix the vacuum and expressed in product coordinates. The same convention applies to a simultaneous onsite rotation on the first copy and its conjugate on the second. Let $Z_n$ be either $U_n^l$ or such a rotation, taking $l=0$ in the latter case. Extend by the identity on any extra sites. Write $\|\cdot\|$ for the norm on this larger space.

**Compatibility on the vacancy subspace.** For $|l|\le \theta N/200$,
$$
 \|(Z_n-Z_m) W\|\le C e^{-c N} .\tag{32}
$$
Indeed every unit vector in the largest interval subspace in §7 is $D$ applied to the product vacuum with a norm-one operator $D$ on that interval. Take the rank-one map on those factors from their vacuum to the given interval vector. Both $Z$'s fix the vacuum. Their conjugations of $D$ agree up to an exponentially small error by Li and Zou, V.1, (88), (89) and the corresponding statements for inverse preparations following (89). First undo the preparation using (89) in reverse coordinates. Truncate to the enlargement by $\lfloor\theta N/50\rfloor$ using (88). The physical shift or rotation gives identical images on those local operators. They still have distance proportional to $N$ from both ends of the common segment. Now use (89) in the forward coordinates. Polynomial prefactors are absorbed in the exponent. This proves (32).

**Variation across the layers.** Uniformly,
$$
 \|[W,Z_n]\|\le C(1+|l|)^2/N,\qquad
 \|[W,[W,Z_n]]\|\le C(1+|l|)^3/N^2 .\tag{33}
$$
Let $\Pi_t$ be the vacancy projection for $I_t=[t,N-1-t]$, with $t$ ranging over integers $a,\ldots,b$ as in §7. Set $\Pi_{a-1}=1,\Pi_{b+1}=0$, and $D_t=\Pi_t-\Pi_{t+1}$ for $a-1\le t\le b$. These are orthogonal and sum to one. The value of $W$ on layer $D_t$ is $(t-a+1)/(b-a+1)$.

For $s<t$,
$$
 \|D_s Z_n D_t\|^2
 \le\|(1-\Pi_{s+1})Z_n\Pi_t\|^2
 \le\sum_{x\notin I_{s+1}}\|Z_n^*Q_xZ_n\Pi_t\|^2 . \tag{34}
$$
On extra sites the summands vanish. On the ring the conjugate of $Q_x$ is exponentially localized at $x-l$, uniformly in $l$ and the rotation, by (88) applied twice with the physical symmetry in between. The operator kills the vacuum. If the center is a distance $d>0$ from $I_t$, approximate on radius $d-1$. The approximant acting on any vector in $\Pi_t$ has norm bounded by the error times the vector norm, because its local input is the same vacuum as for the full system. The resulting bound on each norm in (34) is $C e^{-c d}$. The distance before shifting is at least $t-s-1$, with at most two exterior sites per distance. Thus
$$
 \|D_s Z_n D_t\|\le C\exp[-c (|s-t|-|l|)_+].
$$
Use the trivial bound for close layers and the inverse action for $s>t$. A commutator multiplies each block by the difference of the two layer values. Summing the resulting norm bounds along each block row and each block column gives (33) by the Schur test.

**Applying the two moments.** Replace $K_n$ by
$$
 K_n'=K_n+\sum_l \widehat f(l) U_n^l+1+\|f\|_\infty
$$
using $f(p)=\sum_l\widehat f(l)e^{ilp}$. Choose $A$ sufficiently large that all auxiliary excitations stay above the shifted endpoints being compared by at least two. On the auxiliary vacuum, $U_n$ has exactly the desired relative momentum convention. Both (29) and (30) hold with $K'$ and the new eigenvalue, in a fixed bounded energy interval. Indeed for the additional terms use (32) to move the target operator to the source on $W\psi$. The remaining discrepancy in (29) is the first commutator, and in (30) it is the double commutator as before. Sum (33) against $|\widehat f(l)|$. For the tail $|l|>\theta N/200$, the sum of absolute coefficients alone is $O(N^{-3})$. The original bounds still apply to the $K$ contributions since $K_n'\ge 1+K_n$ and the source vector can be chosen jointly diagonal for the original energy and momentum.

For a fixed spin $j$ let $P^{(j)}_n$ be its projection for the simultaneous rotations. By (32) and (33), integrated against the spin character with its dimension factor,
$$
 \|P^{(j)}_m W-W P^{(j)}_n\|\le C_j/N .
$$
A source vector in spin $j$ therefore gives a normalized output with $O_j(N^{-2})$ mass in other spins. This mass contributes $O_j(N^{-2})$ to the absolute first moment about the source energy. On bounded differences use the mass bound, and on differences above one use the weighted second moment as in (31).

Discard that mass. The vacuum is already absent since $W$ fixes it. The same endpoint comparisons now work on the remaining mass $1-O_j(N^{-2})$, with the energy offset canceled. This proves Theorem 3.

## 9. Sharp examples and limitations

Use two-level systems with vacuum $0$, $n=|1\rangle\langle1|$, $a=|0\rangle\langle1|$. Take
$$
 H_L=\sum_x n_x+\tfrac18\sum_x(a_x^*a_{x+1}+a_{x+1}^*a_x).
$$
On each bond the unscaled hopping term lies between $\pm(n_x+n_{x+1})$, by its two-by-two matrix on the singly occupied bond. Thus $H_L\ge \tfrac34\sum n_x$. Its vacuum is simple. The one-excitation sector has exact energies
$$
 e(p)=1+\tfrac14\cos p,\qquad p=2\pi k/L,
$$
by the ordinary circulant calculation. All other positive sectors start at $3/2$ or higher. The same statements on the infinite line follow by Fourier transform and the number-sector decomposition in the product representation, or by Theorem 1 below $3/2$.

For odd $L$ the first gap misses its infinite value by $(1-\cos(\pi/L))/4$, of exact order $L^{-2}$. In the interior, at $p=\pi/2$ and $L\equiv2\bmod 4$, even the closest energy misses $1$ by $\sin(\pi/L)/4$, of order $L^{-1}$. The momentum mesh alone also forces an error of order $L^{-1}$.

For an internal gap take a third level, using separate hoppings to the common vacancy for levels $A$ and $B$, with onsite costs $1$ and $7/5$ and hopping coefficients $-1/16$ and $+1/16$, respectively. The same bond inequalities bound all sectors with two or more excitations below by $7/4$. The first two bands are $1-\cos(p)/8$ and $7/5+\cos(p)/8$. The two edges of their intervening gap both occur at $\pi$, hence both move by exactly $(1-\cos(\pi/L))/8$ in absolute value for odd $L$.

These examples show the two finite-range orders without a many-particle or critical limit. We do not establish optimal energy rates for $1<b\le2$. A matched pair in (3) says nothing by itself about the spectral weight of any chosen probe. An isolated cluster of eigenvalues may have large or changing multiplicities. The proof of (4) and Theorem 3 uses the additional finite-range preparation and defect estimates and has no long-range counterpart here.

## 10. Comparisons and checks

These results concern periodic spectral **sets** under a simple uniform gap. They do not supersede [Teufel's open-chain description](https://arxiv.org/abs/2612.48330), especially Theorem 2.1 on levels below the bulk gap, which addresses boundary excitations with stronger information about multiplicities in its regime. The same distinction applies to the fixed-spin comparison in §7.2 of [the earlier paper](https://arxiv.org/abs/2612.37712). A match of two ground marginals does not directly transfer an extended excited state. In §§5–6 we use a long-time comparison on states whose local deviations are small on the scale of a fraction of the ring. For the sharper edge estimate the central additional inputs are the compatible preparations and excitation cost from Li and Zou. No numerical values from the spin-one benchmark enter the general theorems.

Lemma 4 connects to known information propagation scales. In one dimension Theorem 1 of [Tran et al.](https://doi.org/10.1103/PhysRevLett.127.160401) has the pair exponent $\alpha-2$ up to arbitrarily small loss for $2<\alpha<3$. Theorem 1 in the supplement of [Kuwahara and Saito](https://arxiv.org/abs/1910.14477) gives linear propagation above three under its hypotheses. We need a fixed-error statement with the incident norm (11), including many long interactions sharing a control. The polynomial time in Lemma 4 suffices. We make no claim that (11) or our estimate gives an optimal light cone on general graphs.

Run `python3 check.py` for the periodic examples at 56 sizes. For an additional test, assign the common vacancy and $A$ spin zero, replace $B$ by three equal levels transforming as a Cartesian vector and keep its hopping diagonal in the three components. The program computes the spin Casimir on the one-excitation states and checks the tilted energy with $f(p)=\sin(p)/32$ directly by a difference of opposite shifts. A separate enumeration checks the variation of nested vacancy weights on 350,208 occupation-pattern shifts, in the bare product case. Run `python3 challenge.py` to check the reconnection identities on ordered paths of arbitrary allowed span for 96 choices of lengths and cuts. These examples test signs, normalizations, cutoffs and sharpness. They do not verify general locality, transfer to the line or any mathematical inputs from the cited preprints.

A Lean calculation checks a finite atomic step converting (31) to endpoint control. For source energy $e$, atom weight $w$ and target difference $x=s-e$, let $q=w x^2/(1+e+x)$. With $0<h\le g$, any $x\ge g$ satisfies $g w(x+h)\le2(1+e+g)q$. Thus if $2(1+e+g)\sum q<g(\sum wx+h\sum w)$, some positive weight has $-h<x<g$. Take $g$ to be the clearance to the midpoint of a persistent gap from below. The bounds (31) allow $h$ of order $N^{-2}$ with sufficiently large fixed coefficient. The formal check concerns this scalar step only.
