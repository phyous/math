## Abstract

A boundary twist can change the first excitation energy in the ground state's own charge sector by order $L^{-2}$, even in a gapped spin chain with a product vacuum and a strictly local charge-conserving probe of polynomial overlap. We give an exact counterexample to the exponential rate stated in Watanabe, arXiv:1803.06558v3, §VI.B. We then prove a matching upper bound for one-dimensional finite-range spin chains with an on-site $\mathrm U(1)$ symmetry and a unique uniformly gapped vacuum on all sufficiently long rings. The relative bound $O(L^{-2})$ holds for the sum of any initial number of levels in a charge sector, independently of that number. The $k$th ordered excitation has relative variation $O(\min\{k/L^2,1/L\})$. A separation $\delta$ above the sum, normalized as below, improves the first estimate by a factor $\exp(-cL\sqrt\delta)$. A mobile particle binding to an impurity exhibits the square-root scale explicitly. For a translation-invariant chain, exponential insensitivity of the neutral gap follows whenever it lies uniformly below the energy cost of two oppositely charged excitations. No spacing between neutral excitations is needed in this criterion. We distinguish variation of the excitation gap from sensitivity of ground-state energy and local expectations.

## 1. An excitation within the same charge sector

Let $L$ be the circumference in sites, and $\phi$ the total twist in radians, of period $2\pi$. Use two two-level systems at each site, one of charge $+1$ when occupied, the other of charge $-1$. Both empty levels have charge zero. Write $a_{x,\sigma}$ for the lowering matrix of species $\sigma=\pm1$ at $x$ and $n_{x,\sigma}=a_{x,\sigma}^\dagger a_{x,\sigma}$. They act on tensor factors, so occupation of the two species at the same site is allowed. Take
$$
 H_L(\phi)=\sum_{x,\sigma}
 \left(8 n_{x,\sigma}
   -e^{-i\sigma\phi/L}a_{x+1,\sigma}^\dagger a_{x,\sigma}
   -e^{i\sigma\phi/L}a_{x,\sigma}^\dagger a_{x+1,\sigma}\right).
 \tag{1}
$$
The global charge is $Q=\sum_{x,\sigma}\sigma n_{x,\sigma}$. This is the ordinary charge twist in uniform gauge. Rotating the creation matrices by $e^{i\sigma\phi x/L}$ puts the entire phase $e^{-i\sigma\phi}$ on the forward bond crossing from $L-1$ to $0$.

The empty product is the unique ground state, of energy and charge zero. Indeed the hopping on a bond is bounded below by minus the two occupation projections, as one sees by expanding a positive square. Thus the total energy is at least six times the particle number for all twists. In the neutral sector one excitation of each species costs at most 20, whereas every other nonvacuum configuration sector costs at least 24. The two particles are independent. Diagonalizing each one-particle ring by Fourier series gives exactly
$$
 g_{L,0}(\phi)
  =16-4\cos\!\left(\frac{\operatorname{dist}(\phi,2\pi\mathbb Z)}{L}\right)
 \tag{2}
$$
for the first excitation energy in the vacuum's charge sector. In particular
$$
 g_{L,0}(\pi/2)-g_{L,0}(0)
   =\frac{\pi^2}{2L^2}+O(L^{-4}).
 \tag{3}
$$
Both endpoint levels are simple within the neutral sector. The strictly local Hermitian operator
$$
 O_0=a^\dagger_{0,+}a^\dagger_{0,-}
            +a_{0,-}a_{0,+}
$$
commutes even with the local charge. Its action on the vacuum has squared overlap $L^{-2}$ with each normalized two-plane-wave minimizer. The first gap without imposing charge is also positive throughout, coming from a single particle. The neutral gap (2) is measured within the sector specified here.

### Which assertion is affected?

[Watanabe, arXiv:1803.06558v3, §VI.B, pp. 6–7](https://arxiv.org/abs/1803.06558v3) explicitly takes the first excitation in the same sector of the conserved charge and permits a squared overlap proportional to $L^{-\alpha}$ for $\alpha\ge0$. Following (47), the text says that the gap can depend on the twist at most by an exponentially small amount. Formula (3) disproves this rate under those conditions. The comparison concerns this version of the argument. The [published abstract](https://doi.org/10.1103/PhysRevB.98.155137) also mentions the gap among the quantities with exponentially suppressed dependence.

The difficulty is visible in (44)–(46) and Appendix C of the preprint. Excluding a change by a fixed fraction uses a fixed tolerance $\epsilon=(1-\xi)/(2\xi)$ for a proposed gap ratio $\xi<1$. The length $\xi_\epsilon$ in (C6) contains a term proportional to $1/(\epsilon\Delta)$, where $\Delta$ is a gap. At a proposed relative change of order $L^{-2}$, the filter error factor $\exp(-R/\xi_\epsilon)$ with $R=O(L)$ no longer gives exponential decay in $L$, even before accounting for the overlap. A fixed-fraction exclusion does not give the quoted rate.

The direction of (44) can also be realized from a fixed interaction. Put an extra phase $e^{-i\sigma\pi/2}$ on each forward hop of (1) and its conjugate on the reverse hop. Along $L\equiv 1\bmod 4$ the untwisted ring then has the spectrum of (1) at $\pi/2$, and applying twist $-\pi/2$ lowers its neutral gap by (3). If desired, add the identity to the charge at each site, giving nonnegative on-site charges and vacuum charge $L$ without changing the twist or the sector.

There is no conflict with a nonzero limiting gap, nor does (1) challenge the suppression of changes in the ground energy, the ground-state local observables or the static responses discussed in other sections of that paper. All vacua of (1) coincide. Also, a requirement that the first *unrestricted* excitation already belong to the ground charge sector would change the question. Section 7 below gives a positive exponential result with a low neutral threshold.

### Existing flux calculations

There is an exact antecedent for the two-particle **energies** used here. [Palmero, Dorignac, Eilbeck and Römer, §III.A, (4)–(5)](https://arxiv.org/abs/cond-mat/0505151) give the relative-coordinate lattice matrix for an electron and a hole, including the free dispersion in (2) after adding 16, taking both hoppings equal to one and minimizing over momenta. Their (10) is precisely (21) with $M=L$, $M\theta=\pm\phi$, $\gamma=u$ and $|q|=1$ in their notation. Their (11) gives the same threshold $Lu>2$ at $\pi/2$, and their (12) gives the leading term of (22) since $E_\infty=-2\cosh\kappa_*$. For two mobile particles at total momentum zero in §6 use $|q|=2$. See also [Römer and Raikh, (18)–(19)](https://arxiv.org/abs/cond-mat/9906314) for the corresponding continuum equation and the inverse decay length in the exponential. We use these solvable mechanisms as sharp examples and supply the estimates needed when the binding becomes weak.

The issue in §1 is their realization as the **first** excitation of an entire charge sector, with polynomial local weight, above a simple uniformly gapped spin vacuum. Our general laws concern arbitrary interacting chains with the hypotheses of §2. For comparison, the variational twist behind [Watanabe's lattice Bloch theorem, (9)–(11), (18)–(19)](https://arxiv.org/abs/1904.02700) compares current expectations using an operator Taylor remainder of order $L^{-1}$ for one full turn. Here it is important to control the excited energies *relative* to the moving ground energy, at the finer scale in (6).

## 2. Uniform bounds

Fix a translation-invariant finite-range Hermitian interaction on a chain of identical finite-dimensional spins. Periodize it on rings of $L$ sites. Assume that for **all sufficiently large** $L$ the unperturbed ring ground ray is simple and the gap above it is at least a fixed $\gamma>0$. Fix a common on-site integer-valued Hermitian charge $Q_x$, with $\mathrm U(1)$ symmetry generated by their sum $Q$. Use a list of terms on consecutive arcs of length at most $R$, where $R$ is fixed. Take each term invariant under the simultaneous charge rotation on its arc. This can always be arranged by averaging. Optionally add inhomogeneous symmetry-preserving Hermitian terms of the same fixed range, with
$$
 \sup_x\sum_{I\ni x}\|W_I\|\le\epsilon,
 \tag{4}
$$
where $\epsilon$ is sufficiently small depending on the fixed data. The list can depend on $L$. Increase $R$ at the outset if needed.

The uniform twist of an arc term $h_x$ starting at $x$ and of length $r$ is
$$
 h_x(t)=e^{-itD_x}h_x e^{itD_x},\qquad
 D_x=\sum_{a=0}^{r-1}a\, Q_{x+a},\qquad t=\phi/L ,
 \tag{5}
$$
with sites modulo $L$. This specifies the same sign convention as (1). Indeed resolve $h_x$ into tensor products of charge transfers $q_a$ with $\sum q_a=0$. The factor is $e^{-it\sum a q_a}$. Conjugating all sites by the positive rotations with angles $tx$ using representatives $0\le x<L$ leaves only $e^{-i\phi\sum_{a:x+a\ge L}q_a}$. Integral charges imply period $2\pi$ in the seam description. The same convention appears in [Watanabe, §III, (13)–(14)](https://arxiv.org/abs/1803.06558v3). This prescription uses one gauge field for the conserved charge even if the model has more symmetries.

For all large $L$ the full ground state remains simple and has constant charge for all $\phi$. We justify this below. Subtract its energy at the current twist. Take all strictly positive levels, or take just those in any one fixed charge sector, including the ground charge if desired. When the complete list is translation invariant, one may also restrict to any fixed momentum **within the ground charge sector**. Momentum uses the translation in the uniform gauge normalized to fix the ground state. In every case use multiplicities, writing
$$
 0< e_1(\phi)\le e_2(\phi)\le\cdots\le e_M(\phi),\qquad
 S_k(\phi)=\sum_{j=1}^k e_j(\phi).
$$
Only nonempty lists and $1\le k\le M$ are considered. These are sums of the lowest eigenvalues, sometimes called lower Ky Fan sums.

**Theorem 1.** Write $d(\phi,\psi)=\operatorname{dist}(\phi-\psi,2\pi\mathbb Z)$. Uniformly in all the lists just defined, there are constants $c,C>0$ depending only on the fixed data such that
$$
 \begin{aligned}
 |\log S_k(\phi)-\log S_k(\psi)| &\le C L^{-2}d(\phi,\psi),\\
 |\log e_k(\phi)-\log e_k(\psi)| &\le C\min\{k/L^2,1/L\}\,d(\phi,\psi).
 \end{aligned}\tag{6}
$$
In particular the variation of the first positive level is of relative order at most $L^{-2}$. For the full list and for the ground charge sector without momentum restriction the first level is uniformly bounded above whenever it exists, giving the same **absolute** rate.

With $f=\log S_k$ and $\widehat f(m)=(2\pi)^{-1}\int_0^{2\pi}f(\phi)e^{-im\phi}\,d\phi$, one has
$$
 \|f''\|_{\mathrm{TV}}\le C/L^2,\qquad
 |\widehat f(m)|\le C/(m L)^2\quad (m\ne0).
 \tag{7}
$$
Here the second derivative is a signed measure, so the first bound controls the total magnitude of the jumps of the slope as well as its continuous variation. No spacing between excited levels is assumed.

**Theorem 2.** Measure one separation at one real angle $\psi$ by
$$
 \delta=\min\left(1,
     \frac{e_{k+1}(\psi)-e_k(\psi)}{S_k(\psi)}\right),
 \tag{8}
$$
using $\delta=1$ for $k=M$. Then for every pair of angles $\phi,\phi'$,
$$
 |\log S_k(\phi)-\log S_k(\phi')|
 \le C L^{-2}e^{-cL\sqrt\delta}d(\phi,\phi').
 \tag{9}
$$
If $L\sqrt\delta$ exceeds a fixed constant, the Fourier bound improves to
$$
 |\widehat f(m)|\le\frac{C}{(m L)^2}
             e^{-c|m|L\sqrt\delta}\quad (m\ne0).
 \tag{10}
$$
The denominator in (8) is the sum itself, including for growing $k$. The estimates do not require simplicity of the individual included levels. In the special case $k=1$, a relative shift of at least $c_0/L^2$ with $c_0>0$ forces the spacing to the next level to be at most $C(c_0)e_1/L^2$ at **every** twist.

The algebraic powers in (6)–(7) are sharp, even in simple solvable chains. Section 6 also shows why the square root in (9) cannot be replaced by a smaller positive power uniformly. We make no claim of an optimal exponential constant.

A separate criterion in **Theorem 4** below uses a separation between different charge sectors instead of a gap within a list. For a translation-invariant chain, a neutral excitation lying a fixed amount below the least cost of two opposite nonzero charges has exponentially small neutral **first-level** variation. The statement there concerns the lowest such neutral excitation.

### Proof inputs

An analytic form comparison for the entire excitation space is available from [*Gapped*, Theorem 1](https://phyous.github.io/math/#gapped). It uses [Li and Zou](https://arxiv.org/abs/2611.06528), Supplement V.1 and VI.1. We first prove both theorems using that analytic comparison. Section 8 gives a separate proof of the $L^{-2}$ oscillation law for the original translation-invariant reference using only the cited preparation and number estimate of Li and Zou, with a finite-order local rotation. The elementary counterexample of §1 and the rates calculated in the examples require neither theorem.

## 3. Periodic minima of an analytic matrix family

### Reduction to a fixed space

Let $D_0$ be the unperturbed ring Hamiltonian at zero twist with its ground energy subtracted. The entire change of interaction in (4)–(5), including at complex $t$, has norm at most $C_R(\epsilon+|t|)$ on a fixed small disk in any one fixed exponential interval norm. Indeed each $D_x$ has norm at most $R^2\|Q_0\|$ with $Q_0$ the charge on a single site, and the reference has bounded norm per site. Thus *Gapped* applies uniformly, with $t$ in a complex disk of radius independent of $L$.

In particular the ground projection is simple and carried by a similarity which is unitary at real data and preserves the charge and any common translation symmetry. The ground charge and, when applicable, its shift eigenvalue are therefore unchanged in the real interval. For any real twist a multiple of
$$
 h=2\pi/L
$$
may be subtracted from $t$ by charge-preserving conjugation. This proves the ground-state assertions for arbitrary twists. On the fixed unperturbed excited space, restricted to the chosen list, let $B(t)$ be the transported Hamiltonian minus the moving ground energy. For the real interval it is Hermitian and positive. It is analytic on the disk, and (4) of *Gapped* gives
$$
 \left\|D_0^{-1/2}\big(B(t)-D_0\big)D_0^{-1/2}\right\|\le 1/2 .
 \tag{11}
$$
All matrices here are restricted to the fixed space. Shrink the disk and (4) to ensure the displayed constant. The symmetry restriction costs nothing in this estimate.

We check periodicity for the additional momentum option. Write $T$ for the right shift and $W=\exp(ih\sum_{x=0}^{L-1}x Q_x)$. The conjugation by $W$ takes the system at $t+h$ to the one at $t$. Directly
$$
 WT=e^{ih Q}TW .
$$
The wrap term is $e^{-i h L Q_{L-1}}=1$. Thus the shift eigenvalue in a fixed charge is multiplied by the same phase as the vacuum eigenvalue when that charge is the vacuum's. The momentum normalized to fix the vacuum is preserved in this sector. In particular the list has period $h$ as a function of $t$. A fixed momentum of a different charge need not have this period.

### Additive action on an exterior power

Write $A(t)$ for the restriction to $\bigwedge^k$ of the sum of $k$ operators, with $B(t)$ acting on each tensor factor in turn. In an eigenbasis at real $t$ the eigenvalues are all sums over $k$ distinct indices. The minimum is
$$
 \lambda(t)=S_k(Lt).
 \tag{12}
$$
If $e_{k+1}>e_k$ this eigenvalue is simple and its separation is $e_{k+1}-e_k$. Degeneracies fully included in the first $k$ do not change this statement, since the top exterior power of their included space is one-dimensional. For $k=M$ the entire space is one-dimensional.

Cauchy's formula applied to (11), comparability of the real forms, and addition over tensor factors give, with constants independent of $k$,
$$
 \begin{aligned}
 |\langle A'(t)\rangle_v|&\le C\langle A(t)\rangle_v,\\
 |\langle A(t+z)-A(t)-z A'(t)\rangle_v|
      &\le C |z|^2\langle A(t)\rangle_v .
 \end{aligned}\tag{13}
$$
Here $\langle F\rangle_v=\langle v,Fv\rangle$. We take $t$ in a fixed smaller real interval about zero and $z$ in a fixed smaller complex disk. Indeed the corresponding estimate on a tensor factor follows by summing the estimate for $B$ with the other indices held fixed.

### A measure bound without level spacing

For every unit vector $v$, the second derivative of $\log\langle A(\phi/L)\rangle_v$ with respect to $\phi$ is bounded above by $C/L^2$ by (13). Subtract $C\phi^2/(2L^2)$ and take the infimum. The resulting function is concave because each function under the infimum is concave. This argument works on an interval covering several periods, and hence locally everywhere by periodicity. It shows on the circle that
$$
 f''\le (C/L^2)\,d\phi
$$
in distributions. The total mass of $f''$ is zero, so it is a measure of total variation at most $4\pi C/L^2$. This proves (7), including the Fourier estimate by taking two distributional derivatives. Also the derivative of $f$ has mean zero and oscillation at most this total variation up to null sets. Integrating gives the first bound in (6).

Since $S_k\le k e_k$, subtracting the comparisons for $S_k$ and $S_{k-1}$ gives
$$
 |e_k(\phi)-e_k(\psi)|\le C(k/L^2)d(\phi,\psi)e_k(\psi).
$$
Use $S_0=0$ and choose the smaller energy as reference for the logarithm. Alternatively the first bound of (13) for $B$ compares its positive forms at nearby angles within the factors $\exp(\pm C|\phi-\psi|/L)$. Min-max gives the same comparison for each eigenvalue. Choosing representatives at minimal distance proves the second bound in (6).

### Absolute first-level estimates

By (11) it suffices to work with the clean, untwisted reference. For the full list, apply an on-site operator $O$ to the normalized vacuum $\Omega$ and subtract its vacuum component. The energy of this vector is
$$
 \langle\Omega,O^*[H,O]\Omega\rangle ,
 \tag{14}
$$
bounded uniformly for a fixed local operator. Its squared norm is the variance $\langle O^*O\rangle-|\langle O\rangle|^2$. If the site dimension is at least two, sending the most probable unit eigenvector of the one-site density matrix to an orthogonal vector by a rank-one operator gives variance at least the reciprocal of that dimension. For dimension one the list is empty.

For the ground charge list, suppose there were a sequence with nonempty lists and diverging first excitation energy. Take a subsequence on which all fixed finite marginal states converge. Every fixed local operator commuting with $Q$ has limiting variance zero by (14). In particular the one-site limit is a pure eigenstate of a **nondegenerate** on-site charge $q_*$. Indeed the charge projections select one eigenspace with probability one, and on a space of dimension at least two there is a rank-one projector of probability strictly between zero and one. By translation invariance every fixed interval converges to the corresponding product, since the marginals are pure.

If there are charges strictly on both sides of $q_*$, use sufficiently many copies of each to average exactly to $q_*$ by integrality. The rank-one operator taking that many copies of the limiting state to this new configuration has charge zero and limiting variance one, a contradiction. In the remaining case $q_*$ is extremal. Write $Q_{\rm vac}$ for the vacuum eigenvalue on the ring. The comparison at $t=0,h$ with $W$ and the unchanged vacuum momentum gives $e^{ih Q_{\rm vac}}=1$. Thus $Q_{\rm vac}/L$ is integral, and by local convergence it tends to $q_*$. Eventually it equals $q_*$, so extremality and nondegeneracy force the entire sector to be one-dimensional. This also contradicts the choice of sequence and completes Theorem 1.

## 4. A square-root scale for analyticity

Write $t=\psi/L$ with $|\psi|\le\pi$, and $S=\lambda(t)$. Theorem 1 suffices for (9) when $L\sqrt\delta$ is bounded by any fixed constant. Assume now $L\sqrt\delta\ge K$, with $K$ to be chosen sufficiently large. The special feature of a periodic spectral minimum is a quadratic lower control on all real trial values, even at real arguments many periods away. Indeed by (6) and periodicity,
$$
 A(t+y)\ge S(1-C/L^2)\,1
 \tag{15}
$$
for every real $y$ in a fixed sufficiently small interval.

Set $M_*=A(t)-S+\delta S$, suppressing identities. Then $\delta A(t)\le M_*$ and $\delta S\le M_*$. Test (15) and (13) at $y=\pm b\sqrt\delta$ for a fixed sufficiently small $b>0$. It follows that
$$
 b\sqrt\delta\,|\langle A'(t)\rangle_v|
 \le \langle A(t)-S\rangle_v+C L^{-2} S\|v\|^2
         +Cb^2\delta\langle A(t)\rangle_v
 \le C'\langle M_*\rangle_v .
$$
Polarization of (13), with this sharper linear estimate, gives
$$
 \left\|M_*^{-1/2}\big(A(t+z)-A(t)\big)M_*^{-1/2}\right\|
 \le C\left(\frac{|z|}{\sqrt\delta}+\frac{|z|^2}{\delta}\right).
 \tag{16}
$$
The estimate is uniform over the dimension of the exterior power.

For $|w-S|=\delta S/2$ the spectral theorem gives
$$
 \|M_*^{1/2}(A(t)-w)^{-1}M_*^{1/2}\|\le4
$$
by the separation in (8), including the one-dimensional case, where the only point of the spectrum is $S$. Hence for $|z|<a\sqrt\delta$, with $a$ a small fixed positive constant, this contour stays in the resolvent by a Neumann series. There is exactly one eigenvalue inside with multiplicity one by continuity of the Riesz projection. It is holomorphic, and is the minimum on the real diameter since no other level can cross the contour. Consequently
$$
 \log\big(\lambda(t+z)/S\big)
$$
on that diameter has a holomorphic extension of magnitude at most $C\delta$ on the disk, using the logarithm at 1.

Choose $K$ so large that $h\le a\sqrt\delta/8$. The real function just continued is periodic of period $h$, so copies of this disk translated by $jh$, $j\in\mathbb Z$, give identical analytic functions on overlaps by the identity theorem. This continuation uses only the scalar minimum on real arguments. The matrices themselves need not be periodic. Cauchy's estimate on a smaller strip bounds the second derivative with respect to $t$ by $C\delta/(a\sqrt\delta)^2$. In flux coordinates this gives
$$
 |f''(\phi)|\le C/L^2,\qquad |\operatorname{Im}\phi|\le c L\sqrt\delta .
 \tag{17}
$$
Moving the integration line in the Fourier coefficient of $f''$ proves (10). Absolute summation for $f'$ now gives (9), since $L\sqrt\delta\ge K$. This proves Theorem 2.

### Exact degeneracy at one angle

**Corollary 3.** Suppose $e_1(\psi)=\cdots=e_d(\psi)=E$ and put
$$
 \eta=\min\{1,(e_{d+1}(\psi)-E)/E\}
$$
with $\eta=1$ if $d$ is the list length. Uniformly for $1\le j\le d$, even for growing $d$,
$$
 \frac{|e_j(\phi)-E|}{E}\le
 \frac C{L^2}e^{-cL\sqrt\eta}\,d(\phi,\psi).
 \tag{18}
$$
In this display $d(\cdot,\cdot)$ denotes angular distance as in (6).

First let $L\sqrt\eta\ge K$. Use (15)–(16) for $A=B$, $S=E$, $\delta=\eta$, with the entire lowest eigenspace inside the Riesz circle. Let $P(z)$ be the resulting rank-$d$ projection for $B(t+z)$. For each integer $n\ge1$ form the centered moment
$$
 F_n(\psi+Lz)=d^{-1}\operatorname{Tr}
      \left[P(z)(B(t+z)-E)/E\right]^{2n},
$$
where the power is taken before the trace. The bound is $(\eta/2)^{2n}$ by summing eigenvalues with algebraic multiplicities, without estimating norms of nonorthogonal projections. Also $F_n$ vanishes to order at least $2n$ at $\psi$ because $P(0)(B(t)-E)=0$. On the real diameter the first $d$ levels are enclosed. As in (17) we obtain a periodic holomorphic continuation to a strip containing $|\operatorname{Im}\phi|\le bL\sqrt\eta$ with the same bound.

Divide by $\sin^{2n}((\phi-\psi)/2)$. All apparent poles are removable and the quotient is periodic, so its maximum on this closed cylinder is bounded by its maximum on the two rims. There the modulus of the sine is at least $\sinh(bL\sqrt\eta/2)$. Taking $2n$th roots on the real axis, then $n\to\infty$ for each ring, gives
$$
 \max_{j\le d}\frac{|e_j(\phi)-E|}{E}
 \le \frac{\eta |\sin((\phi-\psi)/2)|}{2\sinh(bL\sqrt\eta/2)} .
$$
Absorb $L^2\eta$ by decreasing the exponential constant.

For bounded $L\sqrt\eta$ the estimate (6) already supplies the lower bound. In every unit vector of the $d$-dimensional eigenspace, the two trials at $t\pm h$ have expectation at least $E$. Taylor's estimate (13) then gives $|\langle B'(t)\rangle|\le ChE$ there. The same estimate and min-max on that space at the nearer representative of $\phi$ bound $e_d(\phi)$ from above by $E(1+C d(\phi,\psi)/L^2)$. This proves (18).

In fact all $d$ functions are Lipschitz at the same rate between arbitrary pairs of angles after a possible decrease of $c$. To see this, put $u=L^{-1}\exp(-cL\sqrt\eta/2)$ with $c$ as in (18). At any real angle take a unit vector in the space of the first $j\le d$ levels, choosing representatives near zero in the uniform field. Its trial value is $E(1+O(u^2))$ and both trials at uniform-field shifts $\pm u$ are at least $E(1-O(u^2))$ by (18). Hence the derivative in uniform field is bounded by $CuE$ there by (13). Shifts of magnitude at most $u$ now obey a one-sided Lipschitz estimate by min-max on this space. Reversing the trial and subdividing the angular path gives the asserted two-angle estimate.

## 5. Sharp powers and ordered levels

In (1) take the charge $+1$ sector. Its first $L$ levels have exactly one positive particle since higher particle numbers here cost at least 18. Write $e_k$ for these ordered levels. At $\phi=0$ the absolute angular distances of the ordered Fourier modes from the dispersion minimum, before division by $L$, are $2\pi\lfloor k/2\rfloor$. At $\phi=\pi$ they are $\pi(2\lfloor(k-1)/2\rfloor+1)$. For $1\le k\le L/2$ it follows that
$$
 |e_k(\pi)-e_k(0)|
 =4\sin\frac{(2k-1)\pi}{2L}\sin\frac{\pi}{2L}
 \asymp k/L^2 .
 \tag{19}
$$
Thus the rising index factor and the $1/L$ scale are both needed. Here $\asymp$ denotes upper and lower bounds by positive constant multiples independent of the indicated parameters.

The $k$ frequencies closest to the shifted origin are consecutive, choosing either option at a tie. Summing the geometric series gives
$$
 S_k(\phi)=8k-2\frac{\sin(k\pi/L)}{\sin(\pi/L)}
                 \cos(\xi/L),\qquad
 \xi=
 \begin{cases}
 d(\phi,0)& k\text{ odd},\\
 d(\phi,\pi)& k\text{ even}.
 \end{cases}
 \tag{20}
$$
For $1\le k\le L/2$ its relative change between 0 and $\pi$ is comparable to $L^{-2}$. The logarithm is smooth off a single corner per period at $\xi=\pi$. The slope there jumps by magnitude $4\sin(k\pi/L)/(L S_k|_{\xi=\pi})\asymp L^{-2}$. The remaining part of the second derivative is integrable. Consequently, for each such $L,k$, the limit as $|m|\to\infty$ of $m^2|\widehat f(m)|$ equals the jump magnitude divided by $2\pi$, by the Riemann–Lebesgue lemma. This witnesses both powers in (7).

The same dependence on $k$ occurs even in the ground charge sector in the class (4). Start from (1) with hopping of the negative species set to zero. Add $-a n_{0,-}$ for a fixed arbitrarily small $a>0$. In the neutral sector the first $k\le c_a L$ levels have one negative particle pinned at 0 and one mobile positive particle, where $c_a>0$ can be taken sufficiently small. Indeed the spacing to using another negative site is $a$, and the kinetic cost above the band minimum of each of the first $k$ mobile levels is at most $(2\pi k/L)^2$. More particles cost at least $24-a$. Thus (19) holds unchanged there, and (20) with $8$ replaced by $16-a$.

## 6. Local binding and the square-root exponent

Keep this pinned species and add one more on-site perturbation,
$$
 -u n_{0,+},\qquad 0<u\ll\sqrt a.
$$
Choose $a$ first sufficiently small for (4), then take $u$ small enough to satisfy (4) as well. One may let $u$ depend on $L$. We compute the neutral first excitation at $\phi=0$ and $\pi/2$ when $Lu\ge20$.

Write $J_\phi$ for the free positive-particle hopping with spectrum $-2\cos((2\pi j+\phi)/L)$, omitting the on-site constant. For an energy $-2\cosh\kappa<-2$, the rank-one eigenvalue equation is
$$
 \begin{aligned}
 \frac1u
 &=\langle 0|(J_\phi+2\cosh\kappa)^{-1}|0\rangle\\
 &=\frac1{2\sinh\kappa}
    \frac{\sinh(L\kappa)}{\cosh(L\kappa)-\cos\phi} .
 \end{aligned}\tag{21}
$$
Here $|0\rangle$ is the orbital on site zero. Indeed the free diagonal resolvent is the uniform mean over the $L$ momenta. In the Poisson-kernel expansion of the summand only multiples of $L$ survive, giving the displayed geometric sum. Below the free bottom the resolvent entry is strictly increasing in energy and the root, if there, gives the unique perturbed bottom.

With $\kappa_*=\operatorname{arsinh}(u/2)$, the two roots satisfy
$$
 \begin{aligned}
 2\sinh\kappa_0 &=u\coth(L\kappa_0/2),\\
 2\sinh\kappa_{\pi/2} &=u\tanh(L\kappa_{\pi/2}).
 \end{aligned}
$$
The first root is above $\kappa_*$. The second lies between $\kappa_*/2$ and $\kappa_*$ by testing the endpoints. The elementary bounds for the hyperbolic functions now give
$$
 \kappa_0-\kappa_*\asymp u e^{-L\kappa_*},
 \qquad
 \kappa_*-\kappa_{\pi/2}=O(u e^{-2L\kappa_*}).
$$
Indeed $\coth(y/2)-1=2/(e^y-1)$ first gives the upper estimate at zero, which bounds $L(\kappa_0-\kappa_*)$ by an absolute constant. Substitution gives the lower estimate. Likewise $1-\tanh y=2/(e^{2y}+1)$ first at $\kappa_*/2$ bounds $L(\kappa_*-\kappa_{\pi/2})$, and a second substitution gives the stated exponent. Both scaled differences tend to zero if $Lu\to\infty$.

The neutral energy is $e_1(\phi)=16-a-2\cosh\kappa_\phi$ at these angles. We conclude
$$
 e_1(\pi/2)-e_1(0)\asymp u^2 e^{-L\kappa_*},
 \qquad
 \frac{e_1(\pi/2)-e_1(0)}
      {u^2 e^{-L\kappa_*}/\cosh\kappa_*}\ \longrightarrow 1
 \quad (Lu\to\infty).
 \tag{22}
$$
The limit follows by linearizing the first equation about $\kappa_*$, giving $\kappa_0-\kappa_*=(1+o(1))u e^{-L\kappa_*}/\cosh\kappa_*$.

By rank-one interlacing the second mobile eigenvalue at zero flux belongs to $[-2,-2\cos(2\pi/L)]$. The spacing of these two mobile levels is thus comparable to $u^2$ when $Lu\ge20$. All alternatives changing the negative particle cost at least $a$, and higher particle numbers remain separated. Hence $\delta$ in (8) at $\psi=0$, $k=1$, is comparable to $u^2$. For instance $u=L^{-1/2}$ in (22) rules out replacing $\sqrt\delta$ by $\delta^\beta$ for any $\beta<1/2$, even allowing any fixed polynomial prefactor in $L$.

This scale also occurs for a translation-invariant interaction in a fixed neutral momentum. Add $-u\sum_x n_{x,+} n_{x,-}$ to (1). In the one-pair sector of total momentum zero use basis vectors $L^{-1/2}\sum_y |y+r,y\rangle$, indexed by relative position $r$. A positive hop forward or negative hop backward both advance $r$ by one with phase $e^{-i\phi/L}$. Thus the matrix is
$$
 16+2J_\phi-u|0\rangle\langle0|.
$$
Higher particle counts are separated since the attraction reduces the energy by at most $u/2$ per particle. The same proof applies after replacing $u$ by $u/2$ in (21) and multiplying the hopping energy by two. The separation here refers to the specified momentum list.

### The crossover when the binding length grows

In the pinned example let $Lu\to\alpha\in(0,\infty)$. Define $x>0$ by $2x=\alpha\coth(x/2)$ and define $y$ as follows.
* If $\alpha>2$, take the positive root of $2y=\alpha\tanh y$.
* If $\alpha=2$, take $y=0$.
* If $\alpha<2$, take $y=i z$ with $0<z<\pi/2$ satisfying $2z=\alpha\tan z$.

Then
$$
 L^2\big(e_1(\pi/2)-e_1(0)\big)\ \longrightarrow\ x^2-y^2.
 \tag{23}
$$
Indeed write the first root equation as $2L\sinh(x_L/L)\tanh(x_L/2)=Lu$. Its increasing left side converges locally uniformly to $2x\tanh(x/2)$. At $\pi/2$, when $Lu>2$, solve $2L\sinh(y_L/L)\coth y_L=Lu$. This function increases from 2 by monotonicity of the resolvent, with increasing limit $2y\coth y$. For $0<Lu<2$ the bottom lies between $-2$ and the first free level $-2\cos(\pi/(2L))$. Formula (21) extends up to that pole by setting $\kappa=i z_L/L$, and the resulting equation $2L\sin(z_L/L)\cot z_L=Lu$ has left side decreasing from 2 to 0 with limit $2z\cot z$. At equality use the removable value at zero. These monotonicities and convergence give the roots including at the transition. Taylor expansion of the energies proves (23). In particular (23) tends to $\pi^2/4$ as $\alpha\downarrow0$, the one-mobile-species value.

## 7. A neutral level below the cost of two opposite charges

Assume now the fixed translation-invariant reference of §2, without (4). We give a sufficient condition for exponential sensitivity bounds that allows arbitrarily tight level spacings, including at different momenta. It uses only **finite-ring energies**.

At zero twist let $g_q$ be the first strictly positive excitation energy in the sector of charge $Q_{\rm vac}+q$. Put $g_q=\infty$ for a missing list. Set
$$
 g=g_0,\qquad
 b=\min_{q\ne0}(g_q+g_{-q}) .
$$
Write $g(\phi)$ for the neutral first excitation energy after the twist, so $g(0)=g$.

**Theorem 4.** For all sufficiently large rings with $g<\infty$,
$$
 g\le b+C/L^2.
 \tag{24}
$$
For every $\sigma>0$ there are $C_\sigma,c_\sigma>0$ such that on all sufficiently large rings with $g<\infty$ and $b\ge g+\sigma$,
$$
 \sup_\phi |g(\phi)-g|\le C_\sigma e^{-c_\sigma L}.
 \tag{25}
$$
In particular this holds if a first excitation of the entire system at zero twist is in the ground charge sector. In that case $b\ge 2g\ge g+\gamma$. It controls the neutral list even if a different charge ties at zero twist. It need not control the lower envelope over all charges after a tie.

The threshold in (25) is natural in view of (24). In (1) one has $g=b=12$. Conversely, a neutral change of order $L^{-2}$ along a sequence requires $b-g\to0$ there. No observability assumption enters either direction. The qualitative separation in (25) is sufficient. We do not assert it is necessary.

The idea of bounding rank using activity on random blocks comes from an independent derivation during review of [*Dispersion*](https://phyous.github.io/math/#dispersion). Here we use a finite-volume energy argument with the actual charge operator. We first give the locality estimates needed for the proof.

### Prepared coordinates on a ring

Let $\mathcal T$ be [Li and Zou's](https://arxiv.org/abs/2611.06528) unitary for the original ring doubled with its complex conjugate, Supplement (28), (88), (156), Theorems V.1 and VI.1. It sends $\Omega\otimes\bar\Omega$ to a product $\mathbf0$ over doubled sites. Conjugation in **either** direction sends an operator on an interval $I$ to within $C |I|e^{-cr}$ times its norm of an operator supported on the radius-$r$ enlargement of $I$. In these coordinates put
$$
 K=\mathcal T(D_0\otimes1+A\,1\otimes\bar D_0)\mathcal T^*,
 \qquad
 J=\mathcal T((Q-Q_{\rm vac})\otimes1)\mathcal T^* .
$$
Here $A\ge1$ is fixed so that $A\gamma>G+10$, where $G\ge 1$ is a uniform upper bound on finite $g$ from §3. Let $n_x$ denote the projection off the local product vacuum at $x$ in these coordinates, $N=\sum n_x$ and $P_I=1-\prod_{x\in I}(1-n_x)$. Then
$$
 K\ge\kappa N,\qquad \kappa>0 .
 \tag{26}
$$
This is the cited energy estimate at $A=1$, which is preserved on increasing $A$. Both $K$ and $J$ annihilate $\mathbf0$.

Each of $F=K,J$ has a decomposition
$$
 F=\sum_I F_I,\quad F_I=P_I F_I P_I,\quad
 \sup_x\sum_{I\ni x} e^{c |I|}\|F_I\|\le C .
 \tag{27}
$$
The Hermitian terms are supported on arcs $I$, including possibly the entire ring. The same assertion with every fixed polynomial weight in place of the exponential holds after preparation for any centered Hermitian interaction with such polynomial bounds before preparation and annihilating the vacuum. We spell out the recentering since it will also be used in §8.

First difference local approximations from the preparation estimate at successive radii and subtract each term's expectation in $\mathbf0$. This preserves the asserted bounds at a smaller exponential rate, or at each polynomial order for the polynomial version. Indeed at radius $r$ an input term of length $l$ costs at most $C l e^{-cr}$ times its norm, supported on at most $l+2r$ sites. In the incident sum its original interval must meet the radius-$r$ ball of the counted site. Now each term $f_I$ has zero expectation. Decompose $f_I\mathbf0$ by the shortest arc $D$ containing the nonempty pattern of active sites. Use a fixed rule to break ties on the ring. For $|I|< L/2$ each such $D$ lies in $I$. Remove the exterior vacuum factors of that component, giving a vector $v_D$ on $D$. Subtract from $f_I$ the creation maps $|v_D\rangle\langle\mathbf0_D|$ extended by identity and their adjoints. For each $D$ these maps sum to zero over all terms since $F\mathbf0=0$ and the rule for $D$ depends only on the pattern. There are at most $|I|^2$ endpoint pairs for short arcs. For $|I|\ge L/2$ allow the whole ring as support of the corrected term and pay at most $1+2 L^2$ in norm, which is allowed at a lower rate. The corrected terms kill the corresponding local product vacua, proving (27).

We record two consequences. For any list with the support and annihilation in (27), also for non-Hermitian terms, a bound
$$
 D_F=\sup_x\sum_{I\ni x}(1+|I|)^4\|F_I\|
$$
gives
$$
 |\langle F\rangle_v|\le D_F\langle N\rangle_v,\qquad
 \|Fv\|\le C D_F\|Nv\| .
 \tag{28}
$$
Indeed the first inequality follows by $P_I\le\sum_{x\in I}n_x$.

For terms of length $l$ the block from number $m\ge1$ to $n\ge1$ vanishes for $|m-n|>l$ and is bounded by $D_F(1+l)^{-4}\sqrt{mn}$ by Cauchy–Schwarz. Divide by $m$, use $\sqrt{n/m}\le\sqrt{1+l}$ on this band, and sum row and column bounds and then lengths. This proves the second inequality.

In the other direction
$$
 \|Nv\|\le C\|Kv\| .
 \tag{29}
$$
Apply (26) to $\sqrt N v$ and commute the square roots together. The difference between $\sqrt N K\sqrt N$ and $(NK+KN)/2$ has form bounded by $C\langle N\rangle_v$. Indeed each term of (27) gives half a double commutator with $\sqrt N$. Fixing the exterior occupations, the square root varies by at most $\sqrt{|I|}$ as the pattern in $I$ varies, so the resulting term has norm at most $2|I|\|K_I\|$ and still vanishes off $P_I$ on both sides. Consequently
$$
 \kappa\|Nv\|^2\le\|Nv\|\|Kv\|+C\langle N\rangle_v.
$$
Use (26) and the spectral gap $K^2\ge\gamma K$ to prove (29). The bounds also hold for two independent copies with the sum number and sum energy.

Let $U$ be the simultaneous right shift of the two physical layers, normalized to fix the vacuum, in the prepared coordinates. It need not literally permute the product sites. Nevertheless $U^l F_I U^{-l}$ for a local operator on $I$ has approximants on the radius-$2r$ enlargement of $I+l$ with norm error
$$
 C (|I|+2r)e^{-cr}\|F_I\|.
 \tag{30}
$$
Apply the preparation estimate twice with the exact physical shift between the two operations. Approximants can be taken by norm-one partial expectations at the cost of a factor two.

For a unit shift eigenvector with $\langle N\rangle\le B$, this implies
$$
 \langle n_x\rangle\le C B/L .
 \tag{31}
$$
Use vacuum partial expectations and their successive differences for $U^l n_x U^{-l}$. These Hermitian shells kill their local vacua, since the whole operator kills $\mathbf0$. Each shell is therefore bounded above by $C e^{-c'r}$ times the sum of the $n_y$ in its supporting ball. Averaging over $l$ gives (31).

### Joining opposite charges

We prove (24). It suffices to take $b<g$ and charges $q,-q$ attaining $b$. Use two copies of the prepared doubled ring with summed generators $K_2,J_2$ and number $N_2$. Take a product of unit eigenvectors $\Psi=\psi_1\otimes\psi_2$ with energies $g_q,g_{-q}$, charges $q,-q$ and definite shift eigenvalues, using the conjugate vacua. This is a joint eigenvector of energy $b$ and charge zero. Both copies are active, meaning orthogonal to their own vacuum. By (29), $\|N_2\Psi\|\le C G$.

We localize their active sites to disjoint regions before exchanging the regions. Choose a large fixed integer $M$ and partition the ring into $M$ successive blocks of nearly equal sizes with a uniform random cyclic offset. Color the blocks independently with two equally likely colors. For each copy the blocks of its color are allowed. Put $\rho=\lfloor L/(100M)\rfloor$, increasing the factor $100$ to a larger fixed number if necessary. Define a diagonal multiplier $W$ on product patterns as follows. For each active site in either copy take the distance to the forbidden blocks of that copy and apply a scalar cutoff equal to 0 up to distance $\rho$, 1 from $2\rho$ on, linear between. Use 1 for infinite distance. Take the minimum of these values, using 1 for the empty pattern.

Some choice gives $\|W\Psi\|^2\ge c_0>0$ uniformly. Indeed sample the two patterns independently according to the squared coefficients of $\psi_1,\psi_2$. With probability at least $3/4$ they have at most $D$ active sites in total, for a fixed large $D$. The probability of any pair from different copies being within distance $2L/M$ is $O_G(1/M)$ by (31) and the product law. Choose $M$ large so this is at most $1/8$. On the good patterns a random offset puts all active sites farther than $2\rho$ from block ends with probability at least $1/2$ by the union bound and the choice of the factor in $\rho$. No two copies occupy the same block. Compatible colors then occur with probability at least $2^{-D}$. This gives the claim by averaging.

Fix that choice. In a term of (27) acting on $I$ in either copy hold the exterior pattern fixed, including all of the other copy. On nonempty patterns of $I$ the oscillation of $W$ is at most $|I|/\rho$ since the same exterior minimum is used throughout. Therefore
$$
 \begin{aligned}
 \left|\langle W\Psi,(K_2-b) W\Psi\rangle\right|
  &=\tfrac12\left|\langle[W,[W,K_2]]\rangle_\Psi\right|
     \le C \rho^{-2}\langle N_2\rangle_\Psi,\\
 \|J_2 W\Psi\|&=\|[J_2,W]\Psi\|
     \le C \rho^{-1}\|N_2\Psi\|.
 \end{aligned}\tag{32}
$$
Indeed subtract a constant from $W$ on each of these exterior blocks when computing a commutator. This costs at most $2|I|/\rho$ per commutation in norm. Both local annihilation and the band $|n-m|\le |I|$ in total number are preserved. The proof of (28) thus applies, even though the coefficients may depend diagonally on the exterior pattern.

Swap all doubled sites of the second color between the copies. This puts all activity into the first copy, with no vacuum component. Every term pair in $K_2$ or $J_2$ supported on one color is unchanged under this conjugation. Crossing terms with support length less than $\rho$ kill the vector before and after the swap, since the boundary layers are empty. The remaining terms have total norm $O(L e^{-c\rho})$. After normalization the first copy thus has energy at most $b+C/L^2$ and $J$ norm at most $C/L$. Since charges are integers, the nonneutral squared mass is at most $C/L^2$. On the neutral excited part $K\ge g$ by the choice of $A$. This proves (24).

### Bounding the number of low neutral levels per momentum

Suppose $b\ge g+\sigma$. Set $\tau=\min\{\sigma,\gamma,1\}$. On two prepared copies with **both** excited and summed charge zero the spectrum of $K_2$ is at least $g+\tau$. Indeed two neutral excitations cost at least $2g$, unlike charges cost at least $b$, and a conjugate excitation by itself exceeds $g+\tau$. On the full nonvacuum space at summed charge zero the lower bound is $g$.

We claim there are $\epsilon_*>0$ and $D_*<\infty$, independent of length and momentum, such that at zero twist each momentum contains at most $D_*$ neutral excitations up to $g+\epsilon_*$, counted with multiplicity. To see this take a normalized neutral joint eigenvector $\psi$ with energy $E\le g+\epsilon_*$ and prescribed momentum, in prepared coordinates. Assume $\epsilon_*\le1$. Partition the ring into blocks $I$ of lengths between $R_0$ and $2R_0$, rotating the partition uniformly. The integer $R_0$ is fixed large and $L\gg R_0$.

Put $v_I=P_I\psi$ and $w_I=S_I(v_I\otimes\mathbf0)$, where $S_I$ swaps the doubled sites of $I$ with a fresh copy. Then
$$
 \sum_I\|w_I\|^2=\sum_I\|v_I\|^2\le\langle N\rangle_\psi\le (G+1)/\kappa.
$$

We have
$$
 \mathbb E\sum_I
 \left|\langle w_I,(K_2-E)w_I\rangle\right|
 +\mathbb E\sum_I\|J_2 w_I\|^2\le C/R_0 .
 \tag{33}
$$
Here are details. For either list in (27), put
$$
 u_I=\sum_{D\ {\rm crossing}\ I}\|F_D\|
                   \sum_{x\in D}\langle n_x\rangle_\psi ,
$$
where crossing means meeting both $I$ and its complement. For given $I$ the sum of the crossing norms is bounded by a constant by charging the two endpoints. Also
$\mathbb E\sum_I u_I\le (C/R_0)\langle N\rangle_\psi$
since an arc $D$ crosses at most twice as many blocks as the number of cuts meeting its interior, of expected count at most $|D|/R_0$.

First, $\langle v_I,(K-E)v_I\rangle$ is controlled by the double commutator with $P_I$. All noncrossing terms commute with $P_I$ because terms inside $I$ annihilate its vacuum on both sides. The remaining commutators still have $P_D$ on both sides, giving an absolute bound $C u_I$ with $F=K$. Also $Jv_I=[J,P_I]\psi$ has squared norm at most $C u_I$ with $F=J$, by weighted Cauchy–Schwarz over the crossing norms.

Next for the swap compare the two-copy generators with their conjugates by $S_I$. Again only crossing terms change. The two-copy difference for $D$ is supported on the event of some activity in $D$ on either copy, on both sides. That event commutes with $P_I$ on the first copy and has expectation in $v_I\otimes\mathbf0$ at most $\sum_{x\in D}\langle n_x\rangle_\psi$. This gives the same $C u_I$ bounds for energy form errors and squared charge errors, proving (33).

Each $w_I$ is off the joint vacuum and its squared mass with both copies excited is exactly $\|P_I P_{I^c}\psi\|^2$. The energy lower bounds at charge zero, losing at most $(g+\tau)\|J_2 w_I\|^2$ for other charges, imply
$$
 \tau\mathbb E\sum_I \|P_I P_{I^c}\psi\|^2
 \le C\epsilon_*+C/R_0 .
 \tag{34}
$$
Choose $\epsilon_*$ sufficiently small and then $R_0$ sufficiently large that the right side is less than $\tau/2$. A pattern not contained in some arc of length $2R_0$ occupies at least two blocks for every offset. Thus $\psi$ has squared mass at least $1/2$ on nonempty patterns confined to such an arc.

For each product basis vector $\eta$ of such a pattern the momentum projection $\Pi_p$ satisfies
$$
 \|\Pi_p\eta\|^2\le L^{-1}\sum_{l\bmod L}
                  |\langle\eta,U^l\eta\rangle|\le C_{R_0}/L .
$$
Indeed write $\eta$ as a norm-one local operator on $\mathbf0$. In (30) use $r=\lfloor |l|_L/4\rfloor$ with $|l|_L$ the circular distance, when this distance exceeds $8R_0+4$. The approximating operator has disjoint support from the original, giving zero inner product. The tail errors are summable. There are at most $C_{R_0}L$ such patterns. Summing over them bounds the trace of $\Pi_p$ on their span. Every orthonormal eigenvector being counted has at least half its squared norm there, proving the claim.

### Periodic finite groups

At each momentum choose a cut in $[g+\epsilon_*/3,g+2\epsilon_*/3]$ at distance at least $a>0$ from the whole positive neutral list at that momentum at zero twist. Such an $a$ independent of size and momentum exists by the rank bound, by removing short intervals around at most $D_*$ points. Enclose all levels below the cut in a rectangle with this right edge, left edge $\gamma/2$ and horizontal edges at imaginary parts $\pm1$.

The resolvent proof of (16) now works on a disk $|t|<r_*$ of fixed radius. Indeed on the contour
$\|B(0)^{1/2}(B(0)-w)^{-1}B(0)^{1/2}\|\le C$
by the fixed separation and bounded rectangle. Use (13) for $B$ and a Neumann series as there, just with $M_*=B(0)$. The enclosed group thus has fixed rank $d_*\le D_*$. Its monic characteristic polynomial has holomorphic coefficients, bounded uniformly by the fixed rank and rectangle. This follows for instance from traces of powers on the Riesz subspace and the elementary symmetric identities. For real $t$ the enclosed eigenvalues are the first $d_*$ levels and hence the coefficients are periodic of period $h$ where defined. The same overlapping-disk continuation as in §4 yields a bounded periodic strip of fixed width in $t$, or width of order $L$ in $\phi$. Each coefficient changes by at most $C e^{-cL}$ between real twists by shifting the Fourier contour.

For $d_*>0$ each moving real root must thus lie within $C e^{-c'L}$ of some initial root, by evaluating the initial polynomial there and taking a $d_*$th root. Each ordered root is continuous, so stays in the connected component of this union of intervals containing its own starting point. Each component has length at most $2D_* C e^{-c'L}$. Empty groups stay empty. All other levels exceed the corresponding cut on a full flux period. Minimizing over momentum now proves (25) without a spacing requirement within the groups. $\square$

### A quantitative converse

In (25) there is a fixed integer $m\ge1$ giving the uniform estimate
$$
 \sup_\phi |g(\phi)-g|
       \le C L^{-2}\exp(-cL\tau^{2m+2}),
 \qquad \tau=\min\{1,\gamma,(b-g)_+\}.
 \tag{25a}
$$
The exponent here need not be optimal. In particular if the variation is at least $c_0 L^{-2}$ for fixed $c_0>0$, (24) and (25a) imply $|b-g|\le C(c_0)L^{-1/(2m+2)}$ for large $L$.

Choose $m$ large enough that the number above $m$ has probability at most $1/4$ in every vector used in (34), by (26). Take $\epsilon_*=c_1\tau$ and $R_0=\lceil C_1/\tau\rceil$ in (34). It suffices to consider $L\tau^{2m+2}>1$, by (6). In particular $L\gg R_0$ for large $L$. At least $1/4$ of the squared mass now lies on the confined patterns with at most $m$ active sites. There are at most $C L R_0^{m-1}$ of them by anchoring one site. In their momentum projection bound one can use $C R_0/L$ by (30), summing trivially up to $8R_0+4$ and then using the exponential tail. Thus $D_*\le C \tau^{-m}$.

A cut at distance at least $c_2\tau^{m+1}$ is available. The sandwiched resolvent on the rectangle has norm at most $C\tau^{-m-1}$, so the analytic radius $r_*$ can be taken $c_3\tau^{m+1}$. Here $Lr_*\gg1$. For a nonempty group of size $d_*$ every polynomial coefficient is bounded by $C_2^{d_*}$, since the roots stay in a fixed rectangle. Thus each moving root gives an absolute value of at most $C_3^{d_*}\exp(-c_4 L\tau^{m+1})$ in the initial polynomial by the periodic Fourier estimate, absorbing the bounded root arguments and number of terms. Taking $d_*$th roots and including the component-length cost gives
$$
 C\tau^{-m}\exp(-c_5L\tau^{2m+1}).
$$
In this regime $L\tau^{2m+1}>L^{1/(2m+2)}$, so half the exponent absorbs $L^2\tau^{-m}$. This proves (25a).

## 8. A finite-order proof of the algebraic oscillation bound

For the clean translation-invariant reference we give a second proof that
$$
 \sup_\phi |S_k(\phi)-S_k(0)|\le C L^{-2} S_k(0)
 \tag{35}
$$
for all the lists in §2. It uses Li and Zou's preparation and energy estimate through (26)–(28), and elementary finite-range locality. It does not use an analytic vacuum transport theorem or any assumption about a line spectrum.

Write $H=H(0)$ for the reference, and primes for derivatives in the uniform-field variable $t$ at 0. Call an interaction rapidly decaying if the incident bound in (27) holds with every fixed polynomial weight in place of the exponential. We will use two properties, with bounds uniform in the ring length.

* Commutators of two such interactions are rapidly decaying. Expand over meeting intervals with norm cost at most twice the product. The connected union has length at most the sum, and charging each incidence to one of the two input intervals costs at most the length of that interval when summing the meeting terms.
* For Hermitian $Y$ with such a list, there is an anti-Hermitian $X(Y)$ with such a list such that
$$
 Y+[H,X(Y)]\quad\text{commutes with}\quad|\Omega\rangle\langle\Omega|.
 \tag{36}
$$
All common symmetries are preserved.

For the second property, choose a smooth real odd function $m(\omega)$ equal to $-1/\omega$ for $|\omega|\ge\gamma$ and vanishing near zero. Write $m(\omega)=\int\rho(s)e^{is\omega}ds$. The inverse transform $\rho$ is imaginary and has integrable absolute moments of all orders, by Plancherel for every derivative of $m$ followed by Cauchy–Schwarz. Use
$$
 X(Y)=\int\rho(s)e^{isH}Y e^{-isH}\,ds.
$$
In an eigenbasis this immediately gives (36) by the gap.

For locality of this familiar spectral-flow filter, the ordinary finite-range Lieb–Robinson bound approximates an evolved term on its radius-$r$ enlargement to within $C |I| e^{-cr}$ times its norm when $|s|\le c_1 r$, for fixed sufficiently small $c_1>0$. This form follows by summing the single-site commutator bound over sites outside the enlargement and averaging over their unitary groups. For larger times use the absolute moments of $\rho$ with the trivial norm bound. Successive differences give rapid decay as in the first step of (27). The argument needs no bound on the full operator norm of $Y$ independent of size.

Set
$$
 \begin{aligned}
 A_1&=X(H'),&
 C_2&=H''+2[H',A_1]+[[H,A_1],A_1],&
 A_2&=X(C_2),\\
 G_1&=H'+[H,A_1],&
 G_2&=C_2+[H,A_2].
 \end{aligned}
$$
Both $G_i$ commute with the vacuum projection by (36). For $Z(t)=e^{tA_1}e^{t^2 A_2/2}$ one has for $|t|\le h$
$$
 Z(t)^*H(t)Z(t)=H+tG_1+\tfrac12 t^2 G_2+O_{\rm op}(L|t|^3).
 \tag{37}
$$
Indeed Taylor expand $H(t)$ first, with third derivative norm $O(L)$ by (5). For each coefficient expand each successive unitary conjugation just to the needed order. Each integral remainder involves conjugates of a fixed nested commutator of norm $O(L)$ by the incident bounds, even if the conjugating generator also has extensive norm. This order of expansion avoids differentiating a product of large unitaries in operator norm estimates.

Let $\widetilde G_i=G_i-\langle G_i\rangle_\Omega$. Then
$$
 -C D_0\le\widetilde G_i\le C D_0.
 \tag{38}
$$
Tensor each centered operator with the identity on the conjugate layer. It annihilates the doubled vacuum. Use the polynomial version of (27), followed by (28) and (26) at auxiliary weight one. Restricting to vectors with the second physical layer in its vacuum proves (38).

Thus the first three terms on the right of (37) keep exactly the old ground ray with a gap at least $\gamma/2$ for large $L$. The remainder is $O(t^2)$ since $L|t|\le 2\pi$. It leaves a simple vacuum with unchanged charge and shift by continuity. Use min-max within the chosen symmetry sector, tracking the vacuum separately if included, and subtract the moving ground energy. It follows that every positive ordered level at $t$ differs from its counterpart for the affine pencil
$$
 D_0+t\widetilde G_1
$$
on the fixed excited space by at most $C t^2 e_k(0)$ for the corresponding index $k$. Here (38) controls the quadratic term relative to $D_0$, and the two operator remainder costs for the level and the vacuum are absorbed using the gap. Periodicity for the chosen lists again follows from $W$ in §3.

Write $s(t)$ for the sum of the corresponding first $k$ levels of the pencil. It is concave, being the minimum of traces on rank-$k$ projections. We have $s(0)=S_k(0)$ and
$$
 |s(t)-S_k(Lt)|\le Ct^2 S_k(0)
 \quad (|t|\le h).
$$
In particular the two endpoint values $s(\pm h)$ agree with the central value to relative accuracy $O(h^2)$. Interpolate between 0 and the nearer same-sign endpoint for a lower bound. For the upper bound express 0 as a convex combination of $t$ and the opposite endpoint and use concavity. This gives $|s(t)-s(0)|\le Ch |t| S_k(0)$ throughout and proves (35).

## 9. Checks and limits of the conclusions

The first calculation builds the complete charge $0,+1,-1$ matrices of (1) on three- to five-site rings. It compares uniform and seam gauges, diagonalizes the matrices and checks (2), (19) and (20), including nonzero flux and a shifted background. At five sites the neutral first excitation energy at $\pi/2$ is approximately $12.19577393482$, a change of $0.19577393482$ from zero flux. The local pair has squared weight $0.04$. The tolerance on these comparisons is $2\cdot10^{-11}$. This checks the claimed low levels without truncating the particle number.

A second calculation uses the one-site defect difference equation in the pinned example. For energy $E$ the free update is
$$
 P=\begin{pmatrix}-E&-1\\1&0\end{pmatrix}.
$$
At the defect replace $-E$ by $-E-u$. The trace of the product around the ring must equal $2\cos\phi$ because the determinant is one and the seam gives eigenvalue $e^{i\phi}$ or its conjugate. Bisection between the first free energy minus $u$ and that free energy selects the unique perturbed bottom. For the finite examples choose $a=0.1$ and $0<u\le 1.25$. Without invoking (4), configurations with at least four particles cost at least $24-a-u$ and the first neutral pair lies below 18, so the tested transition is still the first. At $L=16$ the calculation checks the two seam matrix energies for each of fifteen values of $Lu$ against direct diagonalization, to $4\cdot10^{-13}$. At $L=512$ the scaled shifts in (23) differ from the displayed limit by less than $1.5\cdot10^{-4}$ at those values. At $Lu=2$ the limiting scaled change is approximately $2.382097877891$.

For $u=0.1$ and $L=1200$ the computed shift is about $8.96672934\cdot10^{-29}$. Its ratio to the asymptotic term in (22) differs from 1 by about $1.05\cdot10^{-24}$. This is a high-precision arithmetic check of a model equation, with no interval certification and no assumption that the chosen value $0.1$ lies within a general perturbative neighborhood.

### Formal scope

The Lean theorem `minimumLipschitz` verifies the periodic comparison for an attained minimum of any family of trial functions with local quadratic upper supports. If each trial at $t$ has an upper support of the form $a+p z+C z^2$ for $|z|\le h$ with $a$ its value there, and the minimum $f$ has period $h>0$, it proves
$$
 |f(t+z)-f(t)|\le 2Ch z\qquad(0\le z\le h).
$$
This also gives the first bound in (6) directly with $t$ in uniform-field units and the logarithmic trials of §3. For this use take the underlying theorem `periodicLipschitz`, which needs a support for $f$ at each center. Translate the center by integer periods into the disk of (13) and choose a minimizing trial there. This constructs the support separately at each center, with no assertion that the trial functions are individually periodic. Further declarations check the scalar linear-term bound and resolvent ratio in §4 and the algebraic cost comparison in (34). The existence of the trial bounds, the quantum and analytic arguments and the asymptotic claims are written proofs.
