## Abstract

What happens to an excitation spectrum when one changes both the momentum and the interaction in a quantum spin chain? We construct the whole family of positive-energy Hamiltonians on a common fiber with a fixed dense operator domain. The dependence on both variables is analytic, in the sense of Kato's type A, on the momentum cover. This includes continuum energies, with a common domain also for each fixed positive integer power. We assume a translation-invariant finite-range reference with a simple uniformly gapped vacuum on all large rings. The changes of interaction may have exponential tails.

A momentum-resolved Green function off the spectrum and all its fixed derivatives can be recovered with exponentially small errors from large periodic rings. At an isolated level, energies and local intensities can be described by analytic finite matrices through crossings. In the spin-one Heisenberg antiferromagnet the magnetic minimum and its residue survive small changes of couplings that can violate the exchange sign condition. A uniform Dzyaloshinskii–Moriya term gives an explicit sequence of discrete momentum changes on the rings. For that coupling we give their exact locations and the leading jumps in the derivative of the gap.

## 1. Spectra in a changing magnet

Even if the ground state varies regularly with the couplings, a first excitation can encounter higher states or merge into a continuum. Working at a *fixed momentum* sometimes separates it from that continuum. One then needs control of the operators within that momentum, including at momenta exceptional for a direct integral. There is an additional domain problem. Analyticity of the inverse of a positive Hamiltonian need not imply any constancy of its range, which is the domain of the Hamiltonian itself.

Take a chain on $\mathbb Z$ with one spin space $\mathbb C^d$ per site, $2\le d<\infty$. Let $\Phi_0$ be a translation-invariant finite-range Hermitian interaction with a simple ground ray and gap at least $\gamma>0$ on every sufficiently long periodic ring. Write
$$
 \Phi=\Phi_0+V,\qquad
 \|V\|_\mu=\sum_{\ell\ge1}\ell e^{\mu\ell}\|V_\ell\| ,
 \qquad \mu>0 . \tag{1}
$$
Here $V_\ell$ acts on $[0,\ell-1]$ and the interaction includes all its translates. Periodize on a ring of length $L$ by including lengths $\ell\le L$ once per starting site. Fix, optionally, any common compact group of on-site unitary symmetries of the interactions. Take the real space of Hermitian perturbations preserving these symmetries with finite (1), with its complexification for analytic extensions. All smallness requirements below hold after choosing one sufficiently small ball about zero for the conclusion in question. Constants can depend on the reference and $\mu$.

Use the unique line ground state $\omega_V$ and its cyclic vector $\Omega_V$ for real $V$ in this ball. Their existence and the uniform gap follow from [*Gapped*, Theorems 1 and 2](https://phyous.github.io/math/#gapped). The positive-energy space is the orthogonal complement of the vacuum in the ground representation. Use the shift to the right and the symmetry implementers fixing the vacuum. Momentum $p$ denotes shift eigenvalue $e^{ip}$ in the spectral representation, with measure $dp/(2\pi)$.

**Theorem 1 (common operator domains).** There is one Hilbert space $\mathcal F$ and for each real $V$ as above a representation of the positive-energy space over momentum with that fiber. The compact group acts on $\mathcal F$ independently of $p,V$. The excitation Hamiltonians in the fibers can be chosen as positive self-adjoint operators $H(p,V)$ for all real $p$ and small real $V$, satisfying the following.

1. For each positive integer $s$, the domains of $H(p,V)^s$ are one and the same space $\mathcal D_s$ for all these $p,V$. With the graph norm at one base point on $\mathcal D_s$, the map
$$
 (p,V)\longmapsto H(p,V)^s\in\mathcal B(\mathcal D_s,\mathcal F)
 \tag{2}
$$
is real analytic, with a jointly holomorphic extension near every real point. Momentum here is lifted to $\mathbb R$. Increasing $p$ by $2\pi$ conjugates the operators by one fixed unitary preserving these domains.
2. The Fourier vectors $b(p,V)$ of $(B-\omega_V(B))\Omega_V$ for fixed local operators $B$ can be chosen jointly real analytic, with the same unitary transition in momentum. At every $p,V$ they are dense in $\mathcal F$. Thus the spectrum at each $p$ describes the joint energy and momentum support at that momentum. This applies also in each fixed symmetry component.
3. At any $p,V$ and nearby $p',V'$, every spectral energy $e$ has distance at most
$$
 C e\big(|p-p'|+\|V-V'\|_\mu\big) \tag{3}
$$
from the second spectrum, also within a fixed symmetry component. The same estimate holds between essential spectra, where one discards isolated eigenvalues of finite multiplicity. Constants for (3) are uniform in the energy, the component and the base point on the circle in a smaller ball.

No separation from other energies is required in this theorem. At continuous spectrum the assertion concerns operators and spectral sets. At a crossing of levels there is no general claim of joint analyticity of the ordered energies.

### Recovering responses from finite rings

Write $D_L(V)$ for the ring Hamiltonian minus its vacuum energy, $\Omega_{L,V}$ for the unit ground vector and $\Pi_{p,L}$ for the projection onto shift eigenvalue $e^{ip}$ with the shift normalized to fix the vacuum. Allowed $p$ are $2\pi j/L$ modulo $2\pi$. In this section one can either use the whole positive-energy space or restrict to a fixed total spin $j$ if all interactions have a common $\mathrm{SO}(3)$ symmetry. Include that projection in the notation. Center the probes by subtracting their respective vacuum expectations, and restrict inverses to the positive-energy space. For local $B,C$ use
$$
 \begin{aligned}
 G(p,V,z)&=\langle b(p,V),(H(p,V)-z)^{-1}c(p,V)\rangle ,\\
 G_L(p,V,z)&=L\langle B\Omega_{L,V},\Pi_{p,L}
                   (D_L(V)-z)^{-1}C\Omega_{L,V}\rangle .
 \end{aligned}\tag{4}
$$
The second inverse needs to exist only in the projected space. The notation for the centered operators in (4) suppresses the dependence of centering on $V,L$.

**Theorem 2 (Green functions).** Suppose $z_0$ is in the resolvent set of $H(p_0,0)$, in the chosen space. For real grid momenta near $p_0$, $z$ near $z_0$ and small $V$, the two Green functions satisfy
$$
 |G_L(p,V,z)-G(p,V,z)|\le C e^{-cL}. \tag{5}
$$
The estimate holds in complex neighborhoods of $z_0,0$ for $z,V$ using holomorphic continuation from real interactions. It holds for all fixed derivatives in $z,V$ on smaller neighborhoods, in multilinear norm for derivatives with respect to (1).

There is a local reconstruction using only genuine grid values of (4). Polynomial interpolation at $k=\lfloor bL\rfloor$ consecutive momenta centered within one mesh spacing of $p_0$, for $b>0$ sufficiently small, gives exponential accuracy on a smaller neighborhood of $p_0$, including all fixed mixed derivatives in momentum, interaction and $z$. This is an assertion about exact data. The interpolation can amplify errors in measured values.

**Corollary 3 (finite matrices).** Suppose $e_0>0$ is an isolated eigenvalue of multiplicity $d_*$ in the fiber at $p_0,0$ in the chosen space. For a fixed open interval $I$ about $e_0$, sufficiently small, there are $d_*$ levels in $I$ for nearby $p$ and small real $V$, including multiplicities. The same is true on every sufficiently large ring at its grid momenta there. There is a jointly real analytic Hermitian $d_*\times d_*$ matrix representing this group of line levels, with analytic coordinates of the projected local probe vectors. The analogous ring matrices and probe coordinates approximate them to exponential accuracy, also for every fixed derivative in $V$. The interpolation in Theorem 2 allows all fixed mixed momentum and coupling derivatives as well. Ordered levels themselves agree to exponential accuracy in value. At a simple level this includes all derivatives and the weight of each fixed local probe.

One can follow a symmetry component within such an isolated group even under perturbations preserving only that symmetry. In particular a cluster isolated in the full space at $V=0$ can be split by conserved axial charge. This does not require a spin decomposition for the perturbed Hamiltonian. The proof does not require an isolated level at one momentum to miss the spectrum at other momenta.

Our application in §§7–8 gives analytic persistence of the spin-one chain's charge-one minimum with positive curvature and nonzero pole weight under arbitrary small translation-invariant perturbations preserving axial rotations. This includes exchange interactions with frustration. We give a quantitative consequence for periodic chains when a chiral coupling moves the minimum across the grid.

### Earlier results and inputs

[Datta and Kennedy, Theorem 2 and its proof](https://arxiv.org/abs/cond-mat/0104199) obtain convergent dispersion expansions and exponential control of Fourier coefficients in a weakly interacting spin model. [Yarotsky, Theorem 4](https://arxiv.org/abs/math-ph/0411042), constructs a one-particle band with analytic momentum dependence under weak perturbations of a noninteracting system. [Teufel, Corollary 2.6](https://arxiv.org/abs/2612.37712), controls shifts of levels below the bulk gap in open chains. These results address important instances of response or dispersion. Here the reference can already be strongly interacting. Our proof controls the unbounded bulk generators throughout the excitation spectrum, jointly with momentum and interaction, and recovers derivatives from the ring for a momentum-resolved probe.

We rely on the following written results.

* The preparation of the infinite-line reference with an energy cost per excited site is [Teufel, Proposition 3.1 and Lemma 4.1](https://arxiv.org/abs/2612.37712), using the cited work there of De Roeck, Fraas and de O. Carvalho. [*Gapped*](https://phyous.github.io/math/#gapped) uses [Li and Zou](https://arxiv.org/abs/2611.06528) for the ring hypothesis. We use *Gapped* for the analytic symmetry-preserving finite-volume transport, relative form bound and uniform boundary estimate.
* [*Dispersion*, §§3–4](https://phyous.github.io/math/#dispersion), constructs an analytic **bounded inverse** at fixed coupling. Its choice of position is useful here. We will strengthen the estimates on that position to hold in each graph norm, then compare products of unbounded and inverse powers. This is the step giving (2).
* For the unperturbed interaction only, [*Splice*, Theorem 1](https://phyous.github.io/math/#splice), gives convergence of joint spectral sets, and [*Isolated*, Theorem 1](https://phyous.github.io/math/#isolated), gives multiplicity on rings off the two-excitation spectrum. We use *Dispersion*, Theorem 1, to identify this exception precisely as the fiber essential spectrum. The analytic variation and uniform mixed derivative estimates below require additional arguments.

## 2. One vacuum representation for all perturbations

We begin with a local comparison used both here and in the proof of (5). Throughout the paper $c,C$ in estimates are positive constants allowed to change between uses. For real small $V$ and any $A$ supported in a centered arc of length at most $L/12$,
$$
 |\omega_{L,V}(A)-\omega_V(A)|\le C e^{-c L}\|A\| . \tag{6}
$$
Indeed cut the ring opposite the arc, keeping all internal terms, and temporarily omit only wrapping terms of length $>L/4$. Their total norm is $O(Le^{-cL})$ by (1). By *Gapped*, Theorem 1, the ring gap is uniformly positive. The change of the simple vacuum projection is consequently exponentially small in norm by the contour formula, and also in trace norm since the difference has rank at most two. What remains is the restriction of the line interaction to the cut interval plus an operator supported within $L/4$ of its ends. Now apply (6) of *Gapped* with the window reduced to the vacuum and with the central half as the interior. The factor from summing over the support is absorbed in the exponential. The proof gives (6) uniformly on a real ball in (1).

### Equivariant change of the interaction

We require a common set of coordinates that keeps the shift and the symmetry implementers fixed. Use (3) of *Gapped* on each ring, averaging the generator over translations and the given compact group. This averaging concerns the physical action on local tests. All terms of length $L$ may be grouped on the full ring. The ring norm there is bounded by (1) since at most $\ell$ translates of an interval of length $\ell$ meet a given site.

Conjugation by the resulting similarity $U_L(V)$ in the direction
$$
 A\longmapsto U_L(V)^{-1}A U_L(V)
$$
has, on a subsequence of lengths, a limit $\beta_V$ on local tests with the following properties.

* For real $V$ this limit extends to an automorphism of the quasi-local algebra. It commutes with shifts and on-site symmetries, and $\omega_V=\omega_0\circ\beta_V$.
* On a fixed local test the limit depends holomorphically on $V$ on a common complex ball, with exponential localization. For real $V$ the same localization holds for the inverse. The conjugated interaction is represented by a list $\widehat\Phi(V)$ on intervals, holomorphic in a fixed exponential interaction norm, with
$$
 \widehat\Phi(0)=\Phi_0,\qquad
 \|\widehat\Phi(V)-\Phi_0\|_a\le C\|V\|_\mu
 \tag{7}
$$
for some $a>0$. Here and below the interval norm is $\sup_x\sum_{J\ni x}e^{a|J|}\|\Psi_J\|$ when the list need not be translation invariant.

For clarity we justify the choice of a single subsequence and these analyticity claims. In the radial generator $G_L(s,V)$ the variable $s$ can run in a disk of radius greater than one after shrinking the perturbation ball. This follows from its construction by the radial logarithmic derivative and Cauchy estimates in *Gapped*, §§5–6, or by radial reparametrization and the bound for $G_L(1,sV)/s$ at zero. The interaction bounds are uniform. For each fixed interval the generator values are matrices in a fixed finite-dimensional space. On finite-dimensional parameter slices consisting of the first $m$ lengths, take a diagonal normal-family subsequence, including $s$. The union of these slices is dense in (1). Uniform first derivative bounds on smaller balls extend the convergence to all parameters, uniformly on compact subsets. They also give convergence of each limiting term along complex lines. The limiting interval list inherits the uniform exponential norm bound by finite sums. Cauchy's formula along lines, with the sum of weighted norms estimated under the integral, gives holomorphy in the interaction norm. Equivalently the formula bounds the homogeneous Taylor polynomials geometrically on smaller balls, and polarization gives continuous multilinear coefficients.

Apply the ordered commutator expansion of *Gapped*, §5, at a fixed loss of exponent. At order $n$ the interaction commutators cost at most $(Cn)^n$ times the product of the norms, with $1/n!$ from ordered times. The generator norm is $O(\|V\|_\mu)$, so the sum converges normally on a smaller ball. For one local test put it in a one-term list. Every output support contains that test's support if one always labels commutators by the union of the meeting intervals. Hence the sum of the norms of output terms extending distance $r$ beyond the input is $O_A(e^{-ar})$, uniformly in $L$. Inside a fixed interval only local coefficients occur, proving the subsequential convergence. The inverse series has the same estimate. For real parameters the maps preserve norms, products and adjoints. Truncating the intermediate images proves the two limits are inverse. Equation (6) and the ring projection transport give the asserted relation of states.

The same series on the list $\Phi_0+V$ gives (7). For real $V$ it implements the conjugated derivation. Indeed a fixed local test can first be pulled back and truncated, then the physical commutator applied, and the result taken forward. Each truncation error from an exponential shell remains summable after paying for the length in the commutator estimate. Passing from the finite rings, where the identity is exact, proves the derivation identity. This construction concerns local images in the complex domain. We need no bounded automorphism of the full observable algebra at complex parameters.

### Product coordinates

Fix the product preparation $\sigma_0$ of [Teufel, §4.1](https://arxiv.org/abs/2612.37712), applied to the reference only. Its hypotheses follow from the assumption on the rings by *Gapped*, §7.1. Both directions are exponentially local, as in (19) of *Gapped*. Write $\mathbf0$ for the product vacuum. A physical local probe $B$ is now represented by $\sigma_0\beta_V(B)$. Since $\beta_V$ commutes with the physical symmetries, in the product coordinates the shift $U$ and all vacuum-fixing symmetry implementers $S_g$ are independent of real $V$. Denote by $\mathcal H$ the orthogonal complement of $\mathbf0$. The basis in these coordinates consists of finite patterns of occupied sites, using a local orthonormal basis extending each site's vacuum vector. Let $q_i$ project off the vacuum at site $i$ and $N=\sum_i q_i$. On $\mathcal H$, $N\ge1$.

Use [Teufel, Lemma 4.1](https://arxiv.org/abs/2612.37712) at exponent one for the fixed automorphism $\sigma_0$. This gives the exponential interval interaction $\Psi(V)=\mathcal S_{\sigma_0}\widehat\Phi(V)$ by a bounded linear map with fixed decrease of exponential rate. In particular (7) holds for its change too. In the product representation the centered generator $K(V)$ is given on finite patterns by
$$
 K(V)=\sum_J\Psi_J(V),\qquad
 \Psi_J(V)=P_J\Psi_J(V)P_J,\qquad
 P_J=1-\prod_{i\in J}(1-q_i).
 \tag{8}
$$
For real $V$ the local annihilation follows from the product vacuum being a ground state, by the cited lemma. The identities of local matrices extend holomorphically to complex $V$. For real $V$ a prepared local operator has physical preimage given by exponentially small local shells under $\beta_V^{-1}\sigma_0^{-1}$. Each shell costs at most its length times a fixed constant in the commutator, so the preimage belongs to the physical derivation domain by closure. This puts every finite pattern in the physical generator domain. The sum on that pattern agrees with the generator by the derivation identity, since every term kills the vacuum. By Teufel, Proposition 3.1,
$$
 K_0=K(0)\ \ge\ \kappa N \quad (\kappa>0). \tag{9}
$$
This is a bound per occupied site. A positive gap independent of occupation would not give the graph estimates we need.

## 3. Graph estimates at every integer order

Write $\mathcal H_s=D(N^s)$ on $\mathcal H$ with norm $\|N^s\cdot\|$, for nonnegative integers $s$. Let $E_n$ project to occupation number $n$. For a fixed length $\ell$, the corresponding part $K_\ell$ of (8) satisfies
$$
 E_nK_\ell E_m=0\quad (|n-m|>\ell),\qquad
 \|E_nK_\ell E_m\|\le C e^{-a\ell}\sqrt{nm}.
 \tag{10}
$$
Indeed a local term can change only the sites of its interval. For the second bound apply Cauchy–Schwarz to the two occupied projections in (8), using $\sum_{|J|=\ell}\|\Psi_J\|P_J\le C e^{-a\ell}N$. The sum at fixed number is absolutely convergent on matrix elements. The same estimates for changes have an extra factor $\|V\|_\mu$.

For each $s$ the block row and column sums give bounded maps
$$
 K(V):\mathcal H_{s+1}\to\mathcal H_s,\qquad
 [K(V),N^s]:\mathcal H_s\to\mathcal H .
 \tag{11}
$$
For the first estimate multiply (10) by $n^s/m^{s+1}$. For the second multiply it by $|n^s-m^s|/m^s$. Both cost at most a polynomial in $\ell$, since $m,n\ge1$ and $|n-m|\le\ell$. The commutator estimate holds with the same bound for $\min(N,R)^s$ in place of $N^s$, uniformly in $R$. These computations define bounded linear maps from the interaction norm for lists satisfying the local annihilation in (8), so the first map is holomorphic in $V$.

We verify domains before passing to momentum. For real $V$ sufficiently small, (9) and the occupied-projection estimate give $K(V)\ge \kappa N/2$ on finite patterns. Denote this operator temporarily by $K$. The double commutator satisfies
$$
 |\langle\psi,[\sqrt N,[\sqrt N,K]]\psi\rangle|
 \le C\langle\psi,N\psi\rangle .
$$
For each term fix the exterior occupations and subtract the square root of their number from $\sqrt N$ in both commutators. The local norm of the remainder is at most $\sqrt{\ell}$, and the active projections survive. This proves the estimate by summation. Apply the lower bound to $\sqrt N\psi$ and expand the commutator. One obtains
$$
 (\kappa/2)\|N\psi\|^2
 \le\|N\psi\|\,\|K\psi\|+C\|N\psi\|\,\|\psi\|,
 \qquad \|N\psi\|\le C'\|K\psi\| .
 \tag{12}
$$
The last step uses the lower bound on the vacuum complement. Together with (11) this gives the closed symmetric extension on $\mathcal H_1$ by completing the finite patterns.

Here is a direct core check. Put $f_R(n)=\max(0,\min(1,2-n/R))$, $R\ge1$. By (10), $[K,f_R(N)]$ is bounded on $\mathcal H$ independently of $R$. Indeed the extra factor is at most $\ell/R$, and both $m,n$ on a nonzero block are at most $2R+\ell$. The commutators converge strongly to zero, first on finite patterns and then everywhere. If $\xi$ is orthogonal to the range of $K+1$, testing against $f_R(N)\psi$ for $\psi\in\mathcal H_1$ gives
$$
 \|f_R(N)\xi\|\le\|(K+1) f_R(N)\xi\|
 \le\|[K,f_R(N)]^*\xi\|\longrightarrow0 ,
$$
where the commutator is skew-adjoint. The closed operator $K+1$ has closed range by positivity. Hence it is onto and $K$ is self-adjoint, agreeing with the physical excitation generator. In particular $\mathcal H_1=D(K)$.

For all integers $s\ge1$,
$$
 D(K^s)=\mathcal H_s,\qquad
 c_s\|N^s\psi\|\le\|K^s\psi\|\le C_s\|N^s\psi\|. \tag{13}
$$
The forward construction from $\mathcal H_s$ follows by (11). For the reverse induct on $s$. If $\psi\in D(K^{s+1})$ then $\psi,K\psi\in\mathcal H_s$. Put $M_R=\min(N,R)^s$, which preserves $\mathcal H_1$. By (12) and (11),
$$
 \|NM_R\psi\|\le C\|K M_R\psi\|
 \le C_s(\|N^sK\psi\|+\|N^s\psi\|).
$$
Take $R\to\infty$ and use induction and the gap. Constants in (13) are uniform over the real ball, with allowed dependence on $s$.

Thus $K(V)^s$ is a holomorphic bounded map $\mathcal H_s\to\mathcal H$ near the real ball by composing (11). It is invertible with holomorphic inverse near each real point by (13) and a Neumann series. Complex neighborhoods may decrease with $s$.

## 4. Position and momentum on the fixed domains

### A covariant position

In the product basis let $X$ be the position of the leftmost occupied site on the vacuum complement. Write $P_i^X$ for its projection at $i$. For each $s\ge0$ there are exponential bounds
$$
 \|P_j^X U^l S_g P_i^X\|_{\mathcal H_s\to\mathcal H_s}
 \le C_s e^{-a_s|j-i-l|}
 \qquad(l\in\mathbb Z).
 \tag{14}
$$
First take $s=0$. The operator $G=U^l S_g$ fixes the vacuum and $G^*q_jG$ is exponentially localized around $j-l$ uniformly in $g,l$. Apply both directions of the preparation $\sigma_0$ to a single-site test before and after a physical symmetry and shift, truncating first at half the desired distance. Polynomial factors can be absorbed by decreasing the exponent. If $j-l<i$, approximate this operator on sites strictly left of $i$. Its action there on the local vacuum has norm at most the approximation error, since the operator itself kills the global vacuum. This gives (14) using $P_j^X\le q_j$. The other direction follows by adjoints.

For general $s$ the operator $G$ is bounded on $\mathcal H_{2s}$ uniformly by (13), since it commutes with $K_0$. The same holds for each block because $N$ commutes with $P_j^X$. Interpolation from $\mathcal H$ to $\mathcal H_{2s}$ gives (14). Explicitly apply the three-lines inequality to the block conjugated by $N^{2sz}$ for $0\le\operatorname{Re}z\le1$, testing on finite patterns.

There is a self-adjoint operator
$$
 Y=X+B,\quad D(Y)=D(X),\qquad U^*YU=Y+1,\qquad [Y,S_g]=0 ,
 \tag{15}
$$
where the bounded $B$ has estimates (14) with shift zero for all $s$. We include the construction to check the simultaneous graph bounds. By (14) the operator $G^*XG-X-l$ extends to a bounded operator with those estimates. Indeed $XG-GX-lG$ multiplies each block by $j-i-l$, and left multiplication by $G^*$ convolves exponential bounds with opposite shifts. This also proves $G D(X)=D(X)$ by closedness and the finite-position core. Average the bounded differences over the compact group with Haar probability and over $0\le l<n$. Take a weak operator limit along a subsequence in $\mathcal H$. The averaged block bounds on each $\mathcal H_s$ pass to the same limit by testing against finite patterns in the graph norm. Haar invariance gives commutation of $Y$ with the symmetries. Conjugation by $U$ shifts the averaging interval, giving the extra one and two bounded endpoint terms divided by $n$. This proves (15).

### Translation of the unbounded generator

For each fixed $s$, the map
$$
 e^{-itY} K(V) e^{itY}:\mathcal H_{s+1}\to\mathcal H_s
 \tag{16}
$$
is jointly analytic near $t=0$ and every real $V$ in the small ball. First use $X$ instead of $Y$. In a term on $J$, fix exterior occupancies as in (12). Between configurations active in $J$, the value of $X$ varies by at most $|J|$. If there is an occupied site further left the variation is zero. Subtract a common scalar on that block. The modulated term has a complex continuation bounded by $e^{2|J||\operatorname{Im}t|}\|\Psi_J(V)\|$. Though it can now depend on exterior occupancies, it still requires activity in $J$ on both sides and changes the number by at most $|J|$. This suffices for (10)–(11) in a strip. At fixed length the sums over positions are absolutely convergent on matrix elements between finite patterns. Uniform graph bounds and Cauchy estimates give analyticity in the operator norm in (16), first on finite test vectors and then by density.

To replace $X$ by $Y$ solve
$$
 A(t)=e^{-itX}e^{itY},\qquad
 A'(t)=i(e^{-itX}B e^{itX})A(t),\qquad A(0)=1 .
$$
The coefficient extends analytically by the block bounds on $B$, summing diagonals in each $\mathcal H_s$. The bounded evolution and inverse are analytic there. On $\mathcal H$ they agree at real times with the displayed product and its inverse by differentiating on $D(X)$ and using the integrated equation. Solutions on the smaller spaces agree by uniqueness. This proves (16) by multiplication with $A(t)^{-1}$ and $A(t)$. In particular the analogous conjugation of $K(V)^s$ is analytic $\mathcal H_s\to\mathcal H$ by composition. Its inverse is analytic in the opposite direction by (13).

### Transfer to every fiber

Let $F_m=\mathbf1_{[m,m+1)}(Y)$ and $\mathcal F=F_0\mathcal H$. Use the unitary identification
$$
 \ell^2(\mathbb Z,\mathcal F)\to\mathcal H,\qquad
 \delta_m\otimes v\longmapsto U^m v .
$$
Indeed $F_m=U^m F_0 U^{-m}$. Here $U$ is the bilateral right shift, $S_g$ acts on each copy of $\mathcal F$ identically, and $Y=M+D$ with $M$ multiplication by $m$ and $D=Y|_{\mathcal F}$ the same bounded operator on each cell. Use Fourier factors $e^{imp}$.

We use the following observation from *Dispersion*, §4. A bounded translation-invariant operator $R$ such that $e^{-iuY}R e^{iuY}$ is norm analytic near zero has an analytic multiplier in $p$. Indeed removing the bounded $D$ gives analyticity for $M$ in place of $Y$. The block from 0 to $m$ acquires the factor $e^{-imu}$. Taking small imaginary $u$ of the appropriate sign gives exponential block decay and hence a convergent Fourier series in a strip. Joint analyticity with other parameters follows by the same locally uniform bounds.

Apply this observation to $R(V)=K(V)^{-1}$, obtaining $R(V,p)$, and to
$$
 T_s(t,V)=\big(e^{-itY}K(V)^s e^{itY}\big)K_0^{-s},
 \tag{17}
$$
obtaining $T_s(t,V,p)$. Indeed for real $t$ the operators in (17) commute with translations by (15) and physical translation invariance. A further conjugation by $e^{-iuY}$ replaces $t$ by $t+u$ and the last inverse power by the inverse of the corresponding conjugated power at $u,0$. Thus (16) and (13) give bounded analytic products. The inverse products satisfy the same property. Commutation for the complex extensions follows by uniqueness. At real arguments the identities of continuous multipliers hold at **every** $p$, since they hold almost everywhere. In particular
$$
 e^{-itD}R(V,p-t)^s e^{itD}=R(0,p)^s T_s(t,V,p)^{-1} .
 \tag{18}
$$
The sign of $t$ follows from the Fourier factors used above.

The positive multipliers $R(V,p)$ are injective everywhere. They are injective almost everywhere since the global inverse is injective. For example, the kernel projection is the strong limit of $(1+nR(V,p))^{-1}$, and one can test it on a countable dense set. By (18) at $s=1$, the dimension of the kernel at $V,p-t$ is the same as at $0,p$ for every small $t$, since the right multiplier is invertible. This precludes an exceptional kernel. Similarly the gap bound passes from almost everywhere to everywhere by continuity of $R(V,p)$.

Define
$$
 H(p,V)=e^{ipD}R(V,p)^{-1}e^{-ipD}.
$$
This changes only the local fiber basis relative to the Fourier transform. Equation (18) shows equality of the ranges of the inverse powers in this basis at $(p-t,V)$ and $(p,0)$. More explicitly,
$$
 H(p-t,V)^s =
 \big(e^{ipD}T_s(t,V,p)e^{-ipD}\big) H(p,0)^s .
 \tag{19}
$$
This is an identity on the entire common domain, by inversion of (18). Stepping in $p$ gives one domain for every real $p$ and all small real $V$. The bounded factor in (19) is locally analytic and invertible. This proves (2) and the unitary transition is $e^{2\pi iD}$. The symmetry commutes with this transition. We do not need the fractional cell operator $D$ itself to preserve the graph domains.

### Local probes and spectral motion

One has
$$
 \|P_i^X F_m\|\le Ce^{-c|i-m|}.
 \tag{20}
$$
Indeed $P_i^X A(t) F_m=e^{-iti}P_i^X e^{itY}F_m$ for real $t$ with $A(t)$ from (16). Both sides are analytic near zero since $Y$ is bounded on each cell. Solve for $P_i^X F_m$ by right multiplication by $e^{-it(Y-m)}F_m$ and the scalar $e^{it(i-m)}$. A fixed small imaginary $t$ of the appropriate sign proves (20).

For a local test $B$, let $\xi(V)$ be $\sigma_0\beta_V(B)\mathbf0$ with its vacuum component removed. The norms $\|P_i^X\xi(V)\|$ decay exponentially with distance from the support uniformly in the small complex ball by §2. To see this also for complex parameters, truncate the ordered expansion of $\beta_V(B)$ to half the distance, then use the fixed localization bound on $\sigma_0$. By (20) the vectors
$$
 b(p,V)=e^{ipD}\sum_{m\in\mathbb Z}e^{imp} U^{-m}F_m\xi(V)
 \tag{21}
$$
are analytic in both variables. At fixed real parameters they are dense in the fiber as $B$ varies. Indeed the norm $\sum_i\|P_i^X\psi\|$ bounds every Fourier evaluation up to a fixed factor by (20). A vector in the zeroth cell has finite such norm and can be approximated in it by finite patterns, first truncating the leftmost position. A finite combination of patterns is produced by a local operator in product coordinates. Its physical counterpart is a sum of local shells with exponentially small norms by the two inverse automorphisms. A centered physical test on $[-r,r]$ of norm $u$ costs at most $C(1+r)^2u$ in the position sum by the real-parameter Lieb–Robinson bounds of §5 applied to the transport, followed by the fixed preparation. Here a polynomial in the support length suffices because both real transformations are isometric. Thus truncating those shells gives the desired approximation. A zeroth-cell vector at momentum $p$ evaluates to itself rotated by $e^{ipD}$, proving density.

These continuous fibers represent the joint support at every $p$ since continuous spectral tests compactly supported in positive energies are continuous functions of the bounded inverse, with value zero at inverse energy zero. Thus an occurrence at one momentum gives nonzero spectral projections in every neighborhood, and absence from a closed window persists locally for smaller windows. This construction agrees at $V=0$ with *Dispersion* at **all** momenta up to fiber unitaries. Pairings of local probes with these spectral tests, and the plain Gram pairings, agree almost everywhere by the common physical representation, hence everywhere by continuity. Density in both representations makes the resulting isometry onto, and local symmetry averaging gives the same identification on symmetry components.

Finally (19) at $s=1$ and Cauchy estimates imply
$$
 \|(H(p',V')-H(p,V))H(p,V)^{-1}\|
 \le C(|p-p'|+\|V-V'\|_\mu).
 \tag{22}
$$
The estimates are uniform after decreasing the real ball by the uniform bounds of §§2–4 and compactness of one momentum period. Use normalized approximate eigenvectors at $e$ for $H(p,V)$, which have $\|H(p,V)\psi\|\to e$. Their residuals for the second are at most the right side times $e$ in the limit superior. This proves (3). For an essential point take a weakly null sequence. If the second essential spectrum were strictly further away, the projection of the second operator on a closed neighborhood with slightly larger radius would have finite rank. The vectors have vanishing projection there, contradicting the residual bound. The argument commutes with each symmetry restriction. This finishes Theorem 1. $\square$

## 5. Green functions and finite rings

We prove (5) without differentiating eigenvectors, and without assuming a separate finite-size comparison at each perturbed interaction.

### Resolvent neighborhoods

Choose a real arc about $p_0$ and a complex disk about $z_0$ such that the unperturbed inverse $(H(p,0)-z)^{-1}$ exists and is uniformly bounded, shrinking both so this is true on their closures. On the unperturbed rings the same statement holds at grid momenta for all sufficiently large lengths. Otherwise a sequence would give a limiting spectral point in the excluded neighborhood by *Splice*, Theorem 1. All exclusions are within the chosen component. This is the only spectral-set convergence needed for Theorem 2.

For the line, (19) gives a bounded analytic resolvent on smaller complex neighborhoods of the momentum, interaction and spectral parameter. To interpret bra vectors holomorphically take the adjoint of the vector at the conjugate parameters. On the ring use the transport of *Gapped* and work on the initial excited subspace, in the given momentum and spin. The transfer preserves these subspaces in normalized coordinates. Indeed the physical transport commutes with the shift and symmetry group, and the characters on the simple ground ray stay fixed. If $D_0$ denotes the original positive excitation matrix in this space, the transported operator has the form
$$
 D_0+D_0^{1/2}A_L(V)D_0^{1/2},\qquad
 \|A_L(V)\|\le C\|V\|_\mu .
$$
This is (4) of *Gapped*. The norm of $(1-zD_0^{-1})^{-1}$ is bounded by $1+|z|/\operatorname{dist}(z,\operatorname{spec} D_0)$ on this space. A Neumann series gives a common complex ball of invertibility with a uniform norm bound on the actual resolvent, since $D_0\ge\gamma$. Empty subspaces contribute zero.

Conjugate the two physical test operators $B^\dagger,C$ separately by the ring similarity before pairing with the reference vacuum, using its orthogonal complement for the centering. These conjugates are holomorphic and bounded uniformly for the fixed probes by the local expansion in §2. For real $V$ this is exactly (4). Thus on the complex product neighborhood,
$$
 |G_L|\le C L,\qquad |G|\le C .
 \tag{23}
$$
An estimate on the norm of a complex similarity on the entire Hilbert space could instead grow exponentially with the volume. Its action on these local tests is what matters here.

### Comparison off the real axis

Take real $V$. If selecting spin, first project each local test using the physical character integral for that spin. This preserves locality and implements the required projection on vacuum vectors. Use the centered correlation
$$
 a_n(t)=\omega_V(B^\dagger \tau_{-t}(C_n))
             -\omega_V(B^\dagger)\omega_V(C_n)
$$
for the translate $C_n$ by $n$ sites, with $\tau_t$ the positive-sign Heisenberg evolution. Write $a_{n,L}$ on the ring using $-L/2<n\le L/2$. We will use
$$
 \begin{array}{ll}
 |a_n(t)|,\ |a_{n,L}(t)|\le C e^{-c|n|} & (|t|\le b_1|n|),\\[2mm]
 |a_n(t)-a_{n,L}(t)|\le C e^{-cL} &
             (|n|\le L/100,\ |t|\le b_2 L)
 \end{array} \tag{24}
$$
for fixed small $b_1,b_2>0$, uniformly in the perturbations. The ring bounds always use the representative indicated.

Here are details of locality in (24). We use the exponential Lieb–Robinson commutator bound, for example [Nachtergaele, Sims and Young, Corollary 3.6](https://arxiv.org/abs/1810.02428). The exponential interval norm controls its interaction norm with a distance weight $e^{-a d}(1+d)^{-2}$ at a decreased $a$. The convolution constants are uniform on the line and the rings by splitting at half the endpoint distance and summing the polynomial weight. A fixed-time evolution can therefore be approximated on a radius-$r$ enlargement of a finite support $X$ to norm error at most $C |X|\|A\|\exp(v|t|-cr)$ for a test $A$ there. For localization by partial traces this follows by averaging over exterior unitaries one site at a time. For evolution under the open restriction to an interval containing the enlargement, integrate the commutator with the omitted crossing terms. Terms reaching within $r/2$ of $X$ have length at least $r/2$ and an exponentially small norm sum since they meet an endpoint. The others are handled by the commutator bound and uniform sums over terms through each endpoint. Polynomial factors can be absorbed in the constants and exponents.

We also have exponential clustering for static tests with at most a polynomial prefactor in their support lengths. On the line this follows by representing both tests in the product vacuum via $\sigma_0\beta_V$, then truncating to disjoint enlargements. The maps are uniformly exponentially local on real parameters by the same bound for the transport and the fixed preparation estimate. On the rings first transport back to the unperturbed vacuum, then prepare the unperturbed double with the second copy left unmeasured, using [Li and Zou, (88)](https://arxiv.org/abs/2611.06528). The truncations in the product vacuum work identically. This proves the first line of (24) by localizing the evolved probe to radius $\lfloor|n|/4\rfloor$ for small enough $b_1$. For the second, use on both systems the same open evolution in an interval of radius $\lfloor L/40\rfloor$ about zero. The fixed probes satisfy the necessary interior margins at all large lengths. Take $b_2$ small and apply (6) to the common localized expression and to the means.

For fixed time,
$$
 \langle b(p,V),e^{-itH(p,V)}c(p,V)\rangle
       =\sum_{n\in\mathbb Z} e^{-inp}a_n(t).
 \tag{25}
$$
The coefficients agree by the spectral representation. The sum converges absolutely by (24), and the left side is continuous because (19) gives norm-resolvent continuity and hence strong continuity of the unitary group in the parameters for fixed time. Thus equality holds everywhere. The corresponding sum over the $L$ translates on the ring gives the normalized ring matrix element with factor $L$ in (4). For $|t|\le b_3L$ with $b_3$ sufficiently small, the series differ by $O(e^{-cL})$ by (24), using its first line for $|n|>L/100$.

For $\operatorname{Im} z\ge\eta>0$ use
$$
 (H-z)^{-1}=i\int_0^\infty e^{itz}e^{-itH}\,dt .
$$
The times $t>b_3L$ cost $O((1+L)e^{-\eta b_3L}/\eta)$ by unitarity and the uniform probe bounds. The other times give exponential agreement by (25). The lower half-plane uses the reversed times. This proves (5) for real $V$ with any fixed positive lower bound on $|\operatorname{Im}z|$.

### Crossing a spectral gap and differentiating

If $z_0$ is real, take a closed disk of radius $r$ about it with the bounds (23). In the disk centered at $z_0+ir/4$ of radius $r/16$, (5) holds for real $V$ by the preceding argument. On the concentric circle of radius $r/2$ use (23). Hadamard's three-circles theorem at radius $3r/8$ gives exponential agreement on $|z-z_0|\le r/8$ for the same real $V$. If $z_0$ is nonreal, choose the initial disk off the real axis.

For $V=X+iY$ in a smaller complex ball, take $X,Y$ in the real interaction space and apply the two-constants theorem to
$$
 w\longmapsto G_L(p,X+wY,z)-G(p,X+wY,z)
$$
in the upper half-disk of radius two, evaluated at $w=i$. The real diameter has fixed positive harmonic measure there and gives an exponentially small bound. The remaining boundary has the polynomial bound (23). Thus (5) continues with a smaller positive exponent to this whole complex ball. Cauchy estimates and polarization give the derivative assertions.

### Momentum between grid points

Fix a complex momentum disk of radius $R>0$ about $p_0$ where the line function is bounded and holomorphic uniformly for $z,V$ in the smaller neighborhoods. Take $k=\lfloor bL\rfloor$ successive real nodes centered as stated, with spacing $h=2\pi/L$, and set $a=kh$. At large $L$ all nodes are within $a$ of $p_0$. Choose $b$ so small that $a<R/5$ and that all nodes satisfy (5) uniformly. In $|p-p_0|\le a$ the exact line function has interpolation error at most
$$
 C\left(\frac{2a}{R-a}\right)^k .
$$
This is the Cauchy integral remainder with the product of nodal factors on the circle of radius $R$. For the error caused by substituting ring data, the sum of the absolute Lagrange weights is bounded by
$$
 (2a)^{k-1}
 \sum_{j=0}^{k-1}\frac{h^{1-k}}{j!(k-1-j)!}
 =\frac{(4k)^{k-1}}{(k-1)!}\le(8e)^{k-1}
 \quad(k\ge2).
 \tag{26}
$$
Taking $b$ smaller if necessary makes this exponential cost less than half the exponent of decay in (5). The interval of recovery still contains a fixed complex disk for all large $L$. The estimates on that disk now give all fixed mixed derivatives by Cauchy's formula. This proves Theorem 2. $\square$

## 6. Following a cluster through internal crossings

Choose a small circle $\Gamma$ about $e_0$ with positive real endpoints on the diameter, meeting no spectrum at $p_0,0$ in the chosen space. Let $I$ be the real open diameter. Shrink the momentum arc and the coupling ball using compactness of $\Gamma$ and the neighborhoods in §5. At $V=0$ and grid momenta on that arc the ring count in $I$ is $d_*$ by *Isolated*, Theorem 1. Indeed by *Dispersion*, Theorem 1, the isolated finite-multiplicity condition precisely excludes a sum of two excitations at the chosen momentum and spin, if spin is specified. The circle can be reduced using *Splice*, since the closed gaps between the reduced cluster and the old endpoints stay empty on shrinking the arc. The count stays fixed with the perturbation by the contour bounds. The line count is constant by (19).

Choose $d_*$ fixed local probes forming a basis after projection to $I$ at $p_0,0$ by (21). Form two matrices $M_0,M_1$ by integrating their pairings (4) entrywise with
$$
 -\frac{1}{2\pi i}\oint_\Gamma z^k G(p,V,z)\,dz\qquad(k=0,1)
 \tag{27}
$$
using the positive orientation. These are the Gram and energy matrices of the projected probes. For ring probes the vectors include the normalization $\sqrt L$. By Theorem 2 the ring matrices agree to exponential accuracy on the smaller complex neighborhoods at grid momenta. The line Gram matrix stays uniformly positive for real parameters after shrinking the neighborhoods, hence so does the ring Gram matrix. The count shows that the probes span each full cluster. A Hermitian matrix representing the projected Hamiltonian is
$$
 M_0^{-1/2}M_1 M_0^{-1/2}.
 \tag{28}
$$
The coordinates of another projected probe are its column of overlaps with the basis probes multiplied on the left by $M_0^{-1/2}$. The same formulas apply on the ring. The inverse square root is analytic on a neighborhood of the fixed positive matrix by its contour formula. Thus all estimates carry over to (28) and the probe coordinates. One may interpolate the entries of (27) before these operations or use (26) on the resulting matrices. Eigenvalue stability for finite Hermitian matrices gives the ordered-value assertion. When $d_*=1$ both energy and weight are analytic scalar functions.

For a fixed component of a smaller common symmetry group in an isolated full cluster, apply the corresponding character projection to the local tests. The projected rank of a continuous finite-rank spectral projection commuting with a fixed symmetry projection is locally constant. At the unperturbed point the ring has the same subcounts for large $L$ because one can take a basis of the full cluster adapted to the group and project the probes accordingly. Indeed choose probes spanning each represented isotypic component. Applying its normalized character projector on the physical **operators** preserves support and realizes the required vector projection since all symmetry implementers fix the vacuum. The full Gram matrix stays invertible. These probes exhaust the full rank, so there cannot be an extra component. This proves Corollary 3. $\square$

For a smooth family of couplings in the ball, composition gives smooth matrices and derivative estimates on compact parameter subsets. The finite-size estimates require bounded derivatives of the parametrization through the requested order. Analyticity in that new parameter would require an additional assumption.

### Recovering momentum derivatives with one controlled twist

Here is an alternative to (26) if an axial twist can be varied. Assume a fixed finite range, an on-site integer-valued charge generating a common $\mathrm U(1)$ symmetry, and a probe pair with the same nonzero charge $q$. This means that rotations act on the probe operators by $e^{iq\alpha}$. Use a point of the full resolvent, or a charged component of a cluster isolated in the full space as in Corollary 3. These assumptions suffice even if the rotation changes other symmetries.

Resolve each local term into charge transfers $q_a$ on the individual sites $a=0,\ldots,\ell-1$ of its support, with $\sum_a q_a=0$. For instance expand in matrix units in a basis diagonalizing the charge. We may take terms invariant under the charge by averaging. Give this component of every translate the factor
$$
 \exp\left(-i t\sum_a a q_a\right).
$$
This defines a small analytic translation-invariant interaction change for $|t|$ small. We have imposed finite range here because $\sum_a a q_a$ could grow quadratically with the length for general interactions in (1). On the ring use $t=\phi/L$. Conjugating the modified Hamiltonian by the positive rotations with angles $tx$ at sites $0\le x<L$ cancels the phase on every term except those crossing the seam. A term starting at $x$ acquires precisely
$$
 \exp\left(-i\phi\sum_{a:x+a\ge L}q_a\right).
$$
Thus this prescription amounts to a seam twist of total angle $\phi$. Measurements at grid momentum $p$ use the shift of the uniform problem, conjugated by the same unitary when working in the seam description.

On the line the positive rotations with angles $tx$ define an automorphism taking the modified interaction back to the original one. This identifies the vacuum representations by uniqueness. On a charge-$q$ probe, rotation after right translation gives the extra scalar $e^{iqt}$ compared with translation after rotation. Thus the Green function of the modified system at $p$ is the original Green function at $p-qt$, provided each extended probe in the modified system is first rotated by the **negative** site angles on its original line support. A probe at site zero needs no change. The equality holds at every momentum by the Fourier matrix elements and continuity. The same applies to the cluster energies and probe weights.

Write $G_{L,\phi}$ for the resulting normalized measurement on the ring. For any fixed order $r$ and bounded real $\phi$,
$$
 (-L/q)^r\,\partial_\phi^r G_{L,\phi}(p,z)
 =\partial_p^r G(p-q\phi/L,0,z)+O(e^{-c L}).
$$
Indeed the left side is $(-1/q)^r$ times the derivative with respect to $t$ of the uniform measurement. Apply Theorem 2 to the common analytic path in $t$. The analytic variations of the fixed probes only require finite linear combinations of local matrix elements. The same identity holds for a simple charged level and its probe weight by Corollary 3. Choose a nearest grid point $p$ to a desired momentum $p'$ and $\phi=L(p-p')/q$. Then $|\phi|\le\pi/|q|$. The measurement and its twist derivatives at this single twist recover the value and momentum derivatives at $p'$ with exponential accuracy. The factors $L^r$ still matter for errors in input derivatives.

Boundary twists and momentum shifts have a long history. For example [Schütz, Kollar and Kopietz, (10)–(13)](https://arxiv.org/abs/cond-mat/0308230) use twisted momenta in a modified spin-wave treatment of mesoscopic rings. The argument here concerns exact finite-ring matrix elements in the gauged momentum sector. It makes no claim that the lowest excitation in an entire charge sector has exponentially small sensitivity to the twist.

## 7. A stable magnetic minimum without a sign assumption on the perturbation

Take the spin-one chain with
$$
 \Phi_0:\quad \sum_x \mathbf S_x\cdot\mathbf S_{x+1}.
$$
Take arbitrary small $V$ as in (1) preserving only rotations about the third axis, or preserving a larger group. Charge is the integer magnetic weight under these rotations. The ring vacuum at the reference is a singlet, and by continuity it remains neutral. We use the excitation momentum relative to the ground state throughout.

**Theorem 4.** For this family the infinite-line spectrum of charge $+1$ has a unique minimizing momentum $p_*(V)$ near $\pi$. Its minimum lies on a locally simple analytic branch $E(p,V)$ with positive quadratic coefficient. At the minimum and in a neighborhood the single-site probe $A=S^+_0$ has a strictly positive analytic weight on the branch. The three numbers
$$
 \Delta_+(V)=E(p_*(V),V),\qquad
 c_+(V)=\tfrac12\partial_p^2 E(p_*(V),V),\qquad
 p_*(V)
 \tag{29}
$$
are real analytic, taking the lift near $\pi$. If reflection is preserved then $p_*(V)=\pi$. In particular small positive second-neighbor Heisenberg exchanges are allowed. For rotation-invariant perturbations the minimum is a single spin-one multiplet among magnetic excitations.

For the magnetic gap in charge $+1$ on a large ring, write
$$
 \delta_L(V)=L^{-1}\operatorname{dist}(L p_*(V),2\pi\mathbb Z).
$$
Then
$$
 g_{L,+}(V)=\Delta_+(V)+c_+(V)\delta_L(V)^2+
 O(\delta_L(V)^3)+O(e^{-aL}) .
 \tag{30}
$$
The constants are uniform in a small real ball. For the branch and local weight and their derivatives the results of §6 apply. This theorem makes no exclusion of a singlet at the unperturbed gap or of a lower neutral level after perturbation.

**Proof.** We use the periodic gap for the reference as in [Teufel, Corollary 2.4(2)](https://arxiv.org/abs/2612.37712), with [Tasaki](https://arxiv.org/abs/2610.34330) and the cited [computer-assisted periodic result](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf). The [companion estimate via excited-state trials](https://github.com/phyous/math/blob/main/studies/triplets/paper.md) is another sufficient input. We do not reproduce those gap computations.

By [*Magnon*, Theorem 1](https://phyous.github.io/math/#magnon), at $V=0$ the line magnetic minimum equals the full gap $\Delta$, and is at $\pi$ only. Near that point its charge-one part is a single branch with strictly positive curvature and positive weight for the probe $A$. The point is below $2\Delta$, so belongs to an isolated finite-multiplicity group even in the **full** fiber by *Dispersion*. Apply Corollary 3 first to the full group, then to charge one. This gives $E(p,V)$ and its weight with the asserted local analyticity. Strict curvature holds on a fixed small arc about $\pi$, with a uniform positive lower bound, and positivity of the weight persists there. On shrinking the ball the stationary point is given by the analytic implicit function theorem. Reflection sends charge one to itself and $p$ to $-p$ about zero modulo $2\pi$, proving the pinning assertion.

To exclude other minima, choose a smaller open arc about $\pi$ inside this neighborhood. At $V=0$, outside it the whole charge-one spectrum is bounded away from $\Delta$ by compactness on bounded spectral windows and *Magnon*. The same is true on large rings. Indeed a contrary sequence of reference ring levels of charge one has spins $j\ge1$ which stay bounded on that window by *Splice*, §8. A subsequence at one spin would have a limiting joint point of that spin by the same result. Within the arc the full isolating interval has exactly one charge-one level, and the lower endpoint is strictly below $\Delta$. No other level can enter this low window. On the line this persists by (3). On rings the relative form estimate of *Gapped* and min-max at each fixed momentum and charge bound the movement of each positive ordered level by a factor $1\pm C\|V\|_\mu$. These comparisons are uniform, so the exclusion persists after a single decrease in the radius. If all rotations are preserved, the spin projections in the isolated group also have constant rank. Every positive integer spin has charge one among its weights. This proves the magnetic statement in that case.

By Corollary 3 it remains to minimize the exact line branch on the momentum grid in the arc up to error $O(e^{-aL})$. Taylor's theorem gives upper and lower bounds for its excess of the form $c_+ d^2\pm C d^3$ with $d=|p-p_*|$. On a sufficiently small neighborhood the lower bound is increasing in $d$. Use this bound at $\delta_L$ and the upper bound at a nearest grid point. The remaining part of the arc is separated by strict convexity. This proves (30). $\square$

For the unperturbed spin-one nearest-neighbor chain this recovers the charge-one instance at large lengths of the shift rule of [Bärwinkel, Hage, Schmidt and Schnack, (1)](https://arxiv.org/abs/cond-mat/0303386). In their notation $a=L-1$ and $k\equiv\pm a\lceil L/2\rceil\bmod L$, giving $L/2$ on even rings and $(L\pm1)/2$ on odd rings. The vacuum has shift one. For odd lengths this follows from reflection and simplicity. For even lengths the Marshall signs in the weight-zero sector are unchanged under a one-site shift, giving the same conclusion by positivity. We claim no priority for the shift rule itself. Their §IV.E compares the variational cost in (52), bounded by $O(1/L)$, with a gap in the specified magnetization sector in (45). For the charge-one sector the spacing to the next distinct level tends to zero even though the vacuum gap is positive. Indeed the next grid point away from the minimizing grid set already gives a level higher by order $L^{-2}$ by (29) and Corollary 3. A direct comparison of that cost bound with a positive vacuum gap would not prove the sector claim.

At zero perturbation the parity effect in (30) is already described by *Magnon* and *Isolated*. In particular we claim no new calculation of the unperturbed gap, curvature or pole strength. The point is the survival and recoverability of these properties after changing the interaction, including changes for which the sign proof of *Magnon* no longer applies.

## 8. Predicting the discrete changes of momentum

Consider a real analytic one-parameter family $V(s)$ in Theorem 4. On an open parameter interval suppose $p_*'(s)>0$, reversing the path when necessary. We use compact subintervals of this interval for uniform statements. Write $h=2\pi/L$, $p_j=jh$ and $m=(j+\tfrac12)h$ on the lift near $\pi$. Write $s_0(m)$ for the solution of $p_*(s_0)=m$.

**Corollary 5 (crossing locations).** For each midpoint reached on such a compact subinterval and every sufficiently large $L$, the two ring levels at $p_j$ and $p_{j+1}$ cross exactly once near $s_0(m)$ as the charge-one minimum switches between them. There are no other changes of the minimizing momentum in the interior, with crossings at endpoints understood using a slightly larger compact subinterval. The crossing parameter has the form
$$
 s_{L,j}=S(m,h)+O(e^{-aL}),
 \qquad
 S(m,h)=s_0(m)+
 \frac{E_{ppp}(m,s_0)}{24 E_{pp}(m,s_0)p_*'(s_0)}h^2+O(h^4).
 \tag{31}
$$
Here $E(p,s)=E(p,V(s))$ and $S$ is real analytic and even in $h$. The left derivative of the charge-one gap exceeds the right derivative by
$$
 h E_{pp}(m,s_0)p_*'(s_0)+O(h^3).
 \tag{32}
$$
At the crossing there are exactly two minimizing charge-one states counted with multiplicity. No level mixing between the different momenta is assumed.

**Proof.** The line difference divided by $h$ has analytic extension
$$
 F(m,s,h)=\frac{E(m+h/2,s)-E(m-h/2,s)}h
          =E_p(m,s)+\tfrac1{24}h^2 E_{ppp}(m,s)+O(h^4).
$$
At $s=s_0,h=0$, its derivative in $s$ is $-E_{pp}(m,s_0)p_*'(s_0)<0$ by differentiating the stationarity equation. It stays uniformly negative nearby. The analytic implicit solution of $F=0$ gives precisely $S$ in (31). The corresponding ring difference divided by $h$ differs, together with its first derivative, by $O(e^{-aL})$ for some $a>0$ by Corollary 3, decreasing the exponent to absorb $1/h$. This proves unique crossing in the given neighborhood and (31)–(32).

To check that these are actual changes of the minimum, compare all distances on the grid to $p_*$. If $|p_*-m|\le h/4$, the two points bracketing $m$ are at distances at most $3h/4$, and all other grid points have distances at least $5h/4$. Outside every such strip there is one point within $h/4$, and the next nearest is at least $3h/4$ away. By the two Taylor bounds used in (30) and the fixed separation outside the arc, the relevant comparison has a uniform margin of order $h^2$ against the excluded points. This dominates the exponential error. The root in (31) is inside its strip, whose endpoints have opposite signs of the difference. This proves the assertions. $\square$

### Uniform axial chirality

Add to the spin-one Heisenberg Hamiltonian the interaction
$$
 d\sum_x(S_x^x S_{x+1}^y-S_x^y S_{x+1}^x)
 \tag{33}
$$
with small real $d$ and with superscripts denoting Cartesian components. The letter $d$ in (33) and below is the coupling. Removing such a uniform Dzyaloshinskii–Moriya term by local rotations and shifting the transverse momentum are known operations, as in [Karimi and Affleck, (1.5)–(1.8)](https://arxiv.org/abs/1106.5541). [Tschirhart et al., (1)–(3)](https://arxiv.org/abs/1811.08368) used a related rotation on a spin-one chain with a helical field. Their parametrization also changes the symmetric exchanges. We use the rotation to evaluate the new crossing and residue conclusions.

On the infinite line set $\theta=\arctan d$ and $\mathcal G_\theta(S_x^\pm)=e^{\pm ix\theta} S_x^\pm$, fixing $S_x^z$. This is an automorphism, defined on all local tests by on-site rotations. The coefficient of $S_x^+S_{x+1}^-$ is $(1+id)/2$ before the change and $\sqrt{1+d^2}/2$ after. The resulting XXZ chain has transverse coupling $\sqrt{1+d^2}$ and longitudinal coupling one. Its charge-one minimum is at $\pi$ by Theorem 4 and reflection.

The automorphism identifies the ground representations by uniqueness and intertwines the dynamics. For a charge-one operator $C$ and the right translation $\alpha$,
$$
 \mathcal G_\theta\alpha(C)=e^{i\theta}\alpha\mathcal G_\theta(C).
$$
Thus the momentum in the original system is that in the XXZ system plus $\theta$. This identity of supports is pointwise, and the weight for $S^+_0$ is carried to the corresponding shifted weight since the probe at site zero is unchanged. Indeed its scalar spectral measure translates, and the isolated pole weights are continuous. Consequently
$$
 p_*(d)=\pi+\arctan d,\qquad
 E(p_*(d)+u,d)=E(p_*(d)-u,d).
 \tag{34}
$$
The same evenness holds for the pole weight. In particular the minimum, curvature and pole weight at the minimum are analytic functions of $d^2$. This calculation on the line does not remove a seam on a periodic ring.

At the midpoint $m$ the line comparison is now an exact tie whenever $d_0=\tan(m-\pi)$, so $S(m,h)=d_0$ for every sufficiently small $h$. In fact the tie on the ring is exact too. At this parameter $\theta=m-\pi$ and
$$
 2\theta L=2\pi(2j+1-L).
$$
Thus $\mathcal G_{2\theta}$ is well defined periodically across every bond, even when $\mathcal G_\theta$ would leave a sign at the seam. Both $\mathcal G_{2\theta}$ and reflection about site zero send $d_0$ to $-d_0$. Their composition, first the rotation then reflection, preserves the Hamiltonian and charge and can be implemented with the vacuum fixed. On charge-one vectors it intertwines $U$ with $e^{2i\theta}U^{-1}$, as follows by acting on charged operators applied to the vacuum. Consequently the spectra at $p$ and $2\theta-p$ agree. In particular the two momenta bracketing $m$ are paired. Corollary 5 rules out any earlier switch or competing level locally and gives the slope jump. Hence, for large rings and midpoints in the stated small interval,
$$
 \begin{aligned}
 d_{L,j}&=\tan(m-\pi),\\
 g_{L,+}'(d_{L,j}-)-g_{L,+}'(d_{L,j}+)
 &=\frac{4\pi c_+(d_0)}{L(1+d_0^2)}+O(L^{-3}).
 \end{aligned}\tag{35}
$$
Thus for every sufficiently large ring and all sufficiently small $|d|$, the actual charge-one minimum is attained at **precisely the nearest grid momentum or momenta** to $\pi+\arctan d$. Indeed the strict ordering on either side of each exact tie has been proved in Corollary 5, and its strips cover all near ties. There are order $L$ switches in a fixed nontrivial small interval of couplings. The symmetry calculation by itself pairs levels at a tie but does not identify the lowest sectors or prove a nonzero derivative jump.

Finally (34) makes (30) more precise. The line branch is increasing with absolute distance from $p_*$ near the minimum, so nearest-grid sampling is exact for that branch. Put $y_L=\operatorname{dist}(L(\pi+\arctan d),2\pi\mathbb Z)$. Then
$$
 g_{L,+}(d)=\Delta_+(d)+\frac{c_+(d)y_L^2}{L^2}
              +O(y_L^4/L^4)+O(e^{-aL}).
 \tag{36}
$$
For fixed $d$ with $(\pi+\arctan d)/(2\pi)$ irrational the limit points of $L^2(g_{L,+}-\Delta_+)$ fill $[0,\pi^2 c_+(d)]$ by density of irrational rotations. At rational values the leading correction is periodic in $L$, with exponential accuracy of the uncorrected gap on multiples of the denominator. This concerns the charge-one gap and uses no assumption about the lowest energy of other charges.

## 9. Finite checks and limitations

Two programs accompany the proofs. Run `uv run --python 3.12 check.py` and `uv run --python 3.12 challenge.py`. The first uses numerical arithmetic with 78 decimal digits. The second uses ordinary complex floating point. Neither provides interval bounds.

### A mixed response measured off the grid

For a check with an exactly soluble line limit put two two-level systems $A,B$ at every site. Each species hops to neighboring sites with a negative real matrix element, of magnitude one and $b=0.61$ respectively. Give their occupations on-site energies $7,8$ and add $\lambda n_A n_B$ at each site, $\lambda=0.79$. Both occupations separately are conserved in total. The empty state is a uniformly gapped product vacuum by bounding the hopping below by minus twice each occupation times its hopping amplitude.

Take the local operator creating one of each species on the same site. In total momentum $p$ its free resolvent is
$$
 f_L(p,z)=\frac1L\sum_{q\text{ on grid}}
 \frac1{15-z-2\cos q-2b\cos(p-q)}.
$$
Indeed the normalized momentum sum of the probe creates an equal-amplitude superposition over the free pairs with momenta $q,p-q$. The same-site perturbation has rank one in this block, so its measured resolvent is $f_L/(1+\lambda f_L)$. The code first compares two values with direct solves on all $L^2$ ordered pairs. On the line the sum becomes a normalized integral. Combining the two cosines and integrating gives
$$
 G(p,\lambda,z)=
 \frac{1}{\lambda+\sqrt{(15-z)^2-4(1+b^2+2b\cos p)}} ,
$$
with the root positive at large negative real $z$ and continued to the test point.

At $p=1.372451$, $z=12.5+0.33i$, the program reconstructs $G$ and $\partial_p\partial_\lambda\partial_z G$ using interpolation with $L/10$ consecutive nodes for $L=40,60,\ldots,300$. It uses the coupling and spectral derivatives of the finite formula, differentiates the interpolation weights for momentum, and compares with numerical differentiation of the line formula. At $L=300$ the absolute discrepancies were approximately $2.6430\times10^{-18}$ and $6.1978\times10^{-15}$ respectively. As a separate check give both particles unit charge and use the single twist in §6 with $q=2$. Each cosine argument in the free pair sum decreases by $\phi/L$. The code differentiates this expression, including the contact correction, and compares $-(L/2)\partial_\phi$ with $\partial_p$ of the line function. The discrepancy at $L=300$ is about $1.09\times 10^{-43}$. These are sampled errors in a particular model. They give no constants or admissible interpolation fraction for a general chain.

### Spin-one rings

The second program constructs (33) in the ordinary spin basis on rings of lengths six through ten. It checks the symmetry and translation identities on the entire charge-one basis at the first nonnegative midpoint parameter in (35), including the bond crossing the seam. A separate numerical ground-state computation on all $3^L$ states checks the neutral charge and shift of its candidate vacuum. The code uses translation orbits in charge one to compare the lowest eigenvalues across all momenta, then compares the difference in Hellmann–Feynman slopes at the tie with a centered numerical difference. The common vacuum energy cancels in these comparisons. At $L=8$ the crossing tested is $d=\sqrt2-1$, and the observed slope difference is about $4.82027576$. These small rings need not lie in the asymptotic regime. We have no numerical lower bound on the required lengths or the allowed coupling radius.

The Lean file checks two finite ingredients. For the number estimates it proves the scalar bound
$$
 \max(m,n)\left|\min(n,R)^s-\min(m,R)^s\right|
 \le s\ell(\ell+1)^s m^s
$$
for integers $m,n\ge1$ with $|m-n|\le\ell$. For the periodic twist it verifies that the exponent $\sum_{j=0}^{L-1} j m_j$ of a spin word under a right shift changes by the total charge modulo $L$. The move raising site $i$ and lowering its successor changes the exponent by $-1$ internally and $L-1$ on the seam. The formal checks do not cover the operator theory, analytic continuation or asymptotic crossing claims.

The estimates throughout require a fixed interaction neighborhood, and the bounds on the resolvent measurement are local to a point off the spectrum. They give no pointwise accuracy for a spectral density inside a continuum, no differentiability assertion for a disappearing pole and no uniform stability of the interpolation in measurement noise.
