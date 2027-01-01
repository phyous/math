## Abstract

We study infinite one-dimensional quantum spin systems with a finite-range translation-invariant interaction and a simple uniformly gapped ground state on every sufficiently large ring. At fixed momentum we construct a bounded operator on a common Hilbert space whose nonzero spectrum gives the positive excitation energies by inversion. The family is real analytic in operator norm. We prove a Hunziker–van Winter–Zhislin type theorem at **every** momentum. The essential excitation energies are precisely sums of two positive excitation energies with the prescribed total momentum. The result also holds in each total-spin sector under rotation symmetry, with the usual spin coupling rule. Outside this set there are locally only finitely many real analytic dispersion branches of finite multiplicity. Every spectral point of positive energy is a finite sum of such elementary points. This describes the spectral support. It neither establishes scattering completeness nor excludes additional bound states inside continua. The proof uses Li and Zou's preparation and energy estimate for doubled chains. A translation-covariant position on the prepared space supplies a continuous choice of fibers, and separating distant excitations identifies their essential spectral sets.

## 1. The question and the result

Can a gapped quantum magnet have an excitation spectrum which is too irregular to analyze in terms of dispersion curves, even at energies far below any proposed two-particle continuum? What determines the continuum if the low-energy excitations have not yet been identified? One difficulty is that the spectrum of a measurable direct-integral fiber is normally defined only for almost every momentum. Another is that spatial translations need not act as literal shifts in coordinates where the vacuum is a product. We give a joint answer in one dimension.

Consider identical spins $\mathbb C^d$, $2\le d<\infty$, on $\mathbb Z$. Fix a translation-invariant finite-range Hermitian interaction. For large $L$ take all translates on the periodic ring, with the original orientation. Assume a simple ground ray and gap at least $\gamma>0$ for **every sufficiently large integer** $L$. Let $\omega$ be the local limit of the ground states. This limit, the simplicity of its Gelfand–Naimark–Segal (GNS) vacuum, and the line gap at least $\gamma$ follow from the inputs recalled below.

Write $H\ge0$ for the GNS Hamiltonian, with ground vector $\Omega$ at zero. The one-step shift to the right is implemented by $U$ fixing $\Omega$. The joint spectral support on the orthogonal complement of the vacuum is
$$
 \Sigma\subset[\gamma,\infty)\times\mathbb T,\qquad
 \mathbb T=\mathbb R/(2\pi\mathbb Z).
$$
Momentum $p$ means shift eigenvalue $e^{ip}$ in a spectral resolution. Support means that every neighborhood has nonzero joint spectral projection. If each interaction is invariant under a common onsite $\mathrm{SO}(3)$ action, we may append the spin label $j=0,1,\ldots$ by using the joint support separately on each isotypic component. In this case use $U$ and rotation implementers fixing the vacuum. Otherwise omit every spin label and assertion about spin.

Let $\mathcal C$ consist of sums of pairs of points of $\Sigma$, adding energies and momenta and allowing every integer
$$
 |j_1-j_2|\le j\le j_1+j_2 .
$$
No zero-energy summand is allowed.

**Theorem 1.** On the positive-energy subspace there is a unitary representation as $L^2(\mathbb T,dp/(2\pi);\mathcal F)$, for a fixed separable fiber, with the following properties.

1. $U$ acts as multiplication by $e^{ip}$. Rotations, if present, act on $\mathcal F$ independently of $p$.
2. $H^{-1}$ acts by a periodic operator-norm real analytic family $R(p)$ on $\mathcal F$, with $0\le R(p)\le 1/\gamma$ and $\ker R(p)=0$ at every $p$. Write $R_j(p)$ for its spin restriction or simply $R(p)$ when spin is omitted.
3. For every finite $e>0$ and **every** $p$,
$$
 \begin{aligned}
 (e,p,j)\in\Sigma &\iff 1/e\in\operatorname{spec} R_j(p),\\
 (e,p,j)\in\mathcal C &\iff 1/e\in\operatorname{spec}_{\rm ess} R_j(p).
 \end{aligned} \tag{1}
$$
The essential spectrum discards precisely the isolated eigenvalues of finite multiplicity. Both joint sets are closed and there are only finitely many possible spin labels on bounded energy windows.

The analytic assertion is about bounded inverses on a fixed space. Their inverses as unbounded Hamiltonians need not have constant operator domains in these coordinates. We make no assertion about the spectral value zero of $R_j(p)$. A change on a null set in an arbitrary measurable representation would be inappropriate for (1).

**Corollary 2.** At a joint point outside $\mathcal C$, the spectrum in a neighborhood consists of finitely many real analytic branches with finite multiplicities, allowing crossings. This applies at all $0<e<2\inf\{e':(e',p',j')\in\Sigma\}$ belonging to the support. Call the points of $\Sigma\setminus\mathcal C$ elementary. Every positive joint point is a sum of at most $\lfloor e/\gamma\rfloor$ elementary points, with successive allowed spin couplings. Conversely every such sum occurs.

In particular there is a nonempty elementary spectrum. An apparent continuum below the first two-excitation threshold at **fixed** momentum necessarily resolves into isolated levels away from the threshold. These statements do not assert that the whole one-excitation region is a single band, that a band disperses rather than being flat, or that all excitations are scattering states. The distinction between support and a state decomposition is essential.

[Bachmann, Dybalski and Naaijkens](https://arxiv.org/abs/1412.2970), Definition 4.1 and Theorem 4.13, treat scattering given suitable mass shells. Their Proposition 5.3 already establishes joint additivity under its hypotheses. What we need beyond additivity is a fiber representation controlling exceptional momenta and an identification of the essential spectrum in both directions. We build it using [Li and Zou](https://arxiv.org/abs/2611.06528), especially Supplement V.1 and VI.1. Those inputs apply to generic finite-range gapped spin rings. Our argument uses no perturbative reference point and no model-specific estimates. More comparisons appear at the end.

## 2. The doubled chain in product coordinates

We list exactly the preparation inputs. In [Li and Zou](https://arxiv.org/abs/2611.06528), Supplement Proposition IV.1, Lemma IV.2 and Theorems V.1 and VI.1, take the spin case, the original ring coupled only by tensor product to its **complex conjugate** as in their (28). In particular use (87), (88) and (156).

* The periodic ground states converge locally to a translation-invariant state $\omega$. Indeed the restrictions to any fixed arc are Cauchy by (87).
* For each sufficiently long ring there is a unitary sending the doubled ground state to the same product vacuum on doubled sites. Both conjugations send an operator on a finite set $I$ into its radius-$r$ enlargement up to an error $C|I|\|A\|e^{-cr}$.
* After this preparation the centered doubled Hamiltonian is bounded below by $\kappa$ times the number of active sites, for a constant $\kappa>0$. An active site means the orthogonal complement of its local product vacuum.

The constants are uniform in length for the fixed interaction. The original gap assumption is the periodic one required for these statements. We do not need the preparations to commute with a symmetry, or even to compare different lengths using their stronger compatibility bound.

Let $\mathcal H_0$ be the infinite doubled product space with reference vector $\mathbf0$. Its basis consists of occupation patterns with only finitely many active sites, using a fixed basis extending the local vacuum at each site. Denote by $Q_x$ the projection onto activity at $x$, by $N=\sum_x Q_x$ the number operator, and by
$$
 P_D=1-\prod_{x\in D}(1-Q_x)
$$
the projection onto activity somewhere in the finite set $D$. We also use the corresponding diagonal projections on infinite sets of sites.

Pass along a subsequence of lengths to norm limits of both preparation conjugations on every local test, comparing rings by fixed windows about the origin. This is possible by the exponential approximations, diagonal extraction on local matrix units and finite-dimensional compactness. The limits extend isometrically to the norm closure of the local algebra. They are inverse by first truncating the intermediate operator. Denote the resulting preparation automorphism by $\alpha$. The error estimate of (88) passes to both directions. Expectations in $\omega\otimes\bar\omega$ are expectations after $\alpha$ in $\mathbf0$. The product representation is cyclic and irreducible, hence implements the doubled GNS representation. In particular $\omega$ is pure.

Let $H^{\rm c}$ be the Hamiltonian in the conjugate vacuum representation. Its dynamics use the entrywise conjugate interactions. For a number $A\ge1$ define in the product coordinates
$$
 K=H\otimes1+A\,1\otimes H^{\rm c}.
$$
Here and below identifications by the preparation are implicit. Each line Hamiltonian separately has a simple vacuum and gap at least $\gamma$. Indeed on local vectors the quadratic ground inequality with subtraction of the vacuum component passes directly to the limit. Local vectors are a core because, under a bounded finite-range interaction, iterated commutators of a fixed local operator have norm at order $n$ at most $C_0 C_1^n n!$. At each step the number of sites available to meet the next term grows at most linearly. Thus these vectors form a dense invariant domain of analytic vectors. This also gives the core for the enlarged generator before preparation. The conjugate line has an identical gap by the finite-ring argument.

In the product coordinates the linear span of finite patterns is an operator core for $K$. To check this, a product-coordinate observable on an interval of size $q$ pulls back by $\alpha^{-1}$ to exponentially accurate local approximations. Taking differences at successive integer radii $r$ gives terms of norms at most $Cq e^{-cr}$ times the original norm, with a change of constant for the first term. Each costs at most $C_A(q+r)$ times its norm in the graph norm on the physical vacuum by the finite-range commutator. The sum converges there, with cost at most polynomial in $q$. Thus product-coordinate local vectors are in the domain. Conversely the image under $\alpha$ of every physical local observable can be expanded in the same kind of shells. The polynomial graph bound just proved permits truncation in graph norm. This proves the core assertion. The argument applies also on finite rings uniformly in their size.

On this core
$$
 K\ge\kappa N .\tag{2}
$$
For $A=1$ pass to the limit in the prepared ring inequality. A fixed local operator acting on $\mathbf0$ has the same number expectation in all large volumes. Its energy converges by the preceding uniform graph approximation and convergence of local expectations. Increasing $A$ can only increase the form. We shall be free to raise $A$ after choosing a bounded energy window, leaving preparation, translations and spin actions unchanged.

### Exponentially local terms that kill the vacuum

We need more than locality of the total generator. It admits the expansion on finite patterns
$$
 K=\sum_{x\in\mathbb Z}\sum_{r\ge1} B_{x,r},\quad
 \|B_{x,r}\|\le C_A e^{-c_A r},\qquad
 B_{x,r}=P_D B_{x,r}P_D,\quad D=[x-r,x+r], \tag{3}
$$
with each $B_{x,r}$ Hermitian and supported in $D$. To prove this, group the original enlarged physical interactions by their starting sites. Apply $\alpha$ and expand each group by differences of Hermitian local approximants on increasing balls. Center each term in $\mathbf0$. These operators $b_{x,r}$ have the support and exponential bound in (3). Their commutators with a fixed local observable sum absolutely in norm, giving the transformed derivation with the conventional factor $i$ suppressed. For this last equality one can first sum over finitely many starting sites. On pulling the observable back, the commutator with each distant physical term is exponentially small by (88).

Write $v=b_{x,r}\mathbf0$ on $D$. It has no vacuum component. Split it by the first and last active sites $u,w$ of its patterns. For each component with these endpoints, remove the exterior vacuum factors and form the map on $[u,w]$ taking the local vacuum to the component and vanishing on its orthogonal complement. Extend by identity on all other sites. Sum the maps to get $C(v)$, of norm at most $|D|^2\|b_{x,r}\|$. Then $C(v)\mathbf0=v$ and $C(v)^*\mathbf0=0$. Put
$$
 B_{x,r}=b_{x,r}-C(v)-C(v)^* .
$$

For each fixed endpoint pair the sum of the removed maps over $x,r$ is zero. Test against any basis pattern $a$ of that component. Let $L_a$ take the pattern to the vacuum on $[u,w]$ and vanish on other basis vectors there. Since $L_a\mathbf0=0$ and the state is stationary,
$$
 0=\sum_{x,r}\langle\mathbf0,[L_a,b_{x,r}]\mathbf0\rangle
   =\sum_{x,r}\langle a,b_{x,r}\mathbf0\rangle .
$$
Here the right-hand pattern is extended by vacuum. This is exactly the desired coefficient. The recentering rule uses only the minimal interval $[u,w]$ to define each map, so the cancellation holds as operators on every factor outside that interval. Rearranging the commutators of the removed terms with any local test is legitimate by exponential decay and the polynomial count of endpoint pairs. Thus the new sum defines the same derivation. On every finite pattern, written as a local operator acting on the vacuum, the commutator identity gives (3) since all the new terms kill the vacuum separately.

### Norms and domains

On the vacuum complement $\mathcal H$, write $\mathcal H_1=D(N^{1/2})$ with norm $\|\psi\|_1=\|N^{1/2}\psi\|$ and $\mathcal H_{-1}$ for its dual using $\mathcal H$ as pivot. Then
$$
 \kappa N\le K\le C_A N\quad\text{in forms},\qquad
 D(K)=D(N),\quad c_A\|N\psi\|\le\|K\psi\|\le C_A\|N\psi\| . \tag{4}
$$

For the form upper bound sum (3) using $\sum_x P_{[x-r,x+r]}\le(2r+1)N$. For the graph upper bound let $D_m$ project onto number $m$. The block from $m$ to $n$ of the sum at radius $r$ has norm at most $C_A(2r+1)e^{-c_A r}\sqrt{mn}$ by the same estimate with Cauchy–Schwarz. It vanishes for $|n-m|>2r+1$. After division by $m\ge1$, absolute row and column sums cost at most a polynomial in $r$ times the exponential, proving the graph upper bound.

For the reverse bound, on finite patterns the double commutator with $\sqrt N$ satisfies
$$
 |\langle\psi,[\sqrt N,[\sqrt N,K]]\psi\rangle|
 \le C_A\langle\psi,N\psi\rangle.
$$
For a term on $D$, fix exterior occupations and subtract the square root of that exterior number in both commutators. The remaining operator has norm at most $\sqrt{|D|}$, and both sides of the term still require activity on $D$. Sum by (3). Consequently
$$
 \kappa\|N\psi\|^2\le \langle\sqrt N\psi,K\sqrt N\psi\rangle
 \le \|N\psi\|\|K\psi\|+C_A\|\psi\|\|N\psi\|.
$$
Use (2) on the complement and complete the common operator core to get (4), including equality of form domains. In particular the inverse of $K$ on $\mathcal H$ is bounded from $\mathcal H_{-1}$ to $\mathcal H_1$ when interpreted as the inverse of its coercive form.

## 3. A position adapted to physical translations

On $\mathcal H$ let $X$ be the diagonal operator giving the leftmost active site of each nonempty pattern, with projections $P_i=1_{\{i\}}(X)$. Write $Z$ for the rightmost site. The same letters used in the physical and prepared pictures always represent the corresponding operators under the GNS identification. In this section $U$ acts by the simultaneous right shift of both physical copies. Write $S_g$ for the optional spin action on the **first** physical copy only. Both commute with $K$. Let $P$ be the projection onto the vacuum of the conjugate copy, restricted to $\mathcal H$. Its range is the physical excitation space of interest.

For the unitary $G=U^l S_g$ one has
$$
 \|P_j G P_i\|\le C e^{-c|j-i-l|} . \tag{5}
$$
Indeed conjugating a single-site test by $G$ sends it to a test exponentially localized around the site shifted by $l$, uniformly in $l,g$. Apply (88) in both directions, truncating once on either side of the physical action. The second truncation only incurs a linear prefactor. If $j<i+l$, $G^*Q_jG$ kills the vacuum and is approximable on sites strictly left of $i$ with error $C e^{-c(i+l-j)}$. On an input in $P_i$ that approximant has norm at most the same error, since its local input is vacuum. This proves (5) there, and the inverse proves the other side. The bound holds also for $Z$.

The projection $P$ also satisfies (5) with $l=0$. For $j<i$ take a finite-pattern unit vector in $P_i$, realized as $D\mathbf0$ with $D$ a norm-one operator supported on sites $\ge i$. On such vectors
$$
 P D\mathbf0=\alpha(E(\alpha^{-1}(D)))\mathbf0 ,
$$
where $E$ evaluates the second copy in its own ground state and extends by the identity there. This follows first for products of physical operators, using the full second-copy vacuum projection before restricting to $\mathcal H$.

The operator $\alpha^{-1}(D)$ can be approximated on sites $\ge i-m$ to error $C e^{-cm}$ uniformly in the length of the right-hand support. Indeed its commutator against a single-site unitary at $x<i-m$ is bounded by $C e^{-c(i-x)}$, by applying (88) to the single-site unitary in the other direction. Average successively over those exterior sites. The norm error is at most the sum of the single-site errors by contractivity, and infinite exterior averaging follows by norm limits from the local algebra. The approximation after $E$ has the same support property. Use $m=\lfloor(i-j)/3\rfloor$ and approximate $\alpha^{-1}(Q_j)$ near $j$. The two approximants commute. Consequently $\|[Q_j,\alpha E\alpha^{-1}(D)]\|\le C e^{-c(i-j)}$, proving the claim since $Q_j\mathbf0=0$. Use adjoints for the other side.

All these block estimates hold also in $\mathcal H_1$ with possibly smaller $c$. The operators commute with $K$, so (4) bounds their norms on $D(N)$ equipped with $\|N\cdot\|$. The $P_i$ commute with $N$. Interpolate each block at exponent $1/2$, equivalently apply the three-lines inequality to $N^z P_j G P_i N^{-z}$ on finite vectors, and likewise for $P$.

### Covariant correction

We claim there is a self-adjoint $Y=X+B$ on $D(X)$ such that
$$
 U^*YU=Y+1,\qquad [Y,S_g]=[Y,P]=0,\qquad
 \|P_i B P_j\|+\|P_i B P_j\|_{\mathcal H_1\to\mathcal H_1}
                   \le C e^{-c|i-j|}. \tag{6}
$$
First form $G^*XG-X-l$. It extends to a bounded self-adjoint operator with both displayed block estimates uniformly in $l,g$. Indeed $XG-GX-lG$ multiplies the block in (5) by $j-i-l$. Multiplication on the left by $G^*$ amounts to convolution of two exponential bounds with opposite shifts. Absolute block row and column summability proves the bounded extension and invariance of $D(X)$ under each $G$ follows by closedness from the finite-position core.

Average these bounded differences over rotations with normalized Haar measure and over $l=0,\dots,m-1$. Extract a subsequential weak operator limit $B_0$. The same exponential bounds hold for the limit, including in $\mathcal H_1$ by weak lower semicontinuity on each fixed input vector there. Then $Y_0=X+B_0$ is invariant under rotations. It obeys $U^*Y_0 U=Y_0+1$, since shifting the averaging interval leaves only two uniformly bounded differences divided by $m$. These identities hold on $D(X)$ and the bounded perturbation gives self-adjointness.

Finally, $[X,P]$ has exponentially decaying blocks by the projection estimate and $P$ preserves $D(X)$. Replace $Y_0$ by
$$
 Y= P Y_0 P+(1-P)Y_0(1-P).
$$
Only bounded off-diagonal terms made from $P$ and $[Y_0,P]$ were removed. Their blocks obey the same estimates by convolution. This gives (6), including strong commutation with $P$ and the rotations.

## 4. Analytic fibers

The forms $e^{-itX}K e^{itX}$ are operator-norm analytic near $t=0$ as maps $\mathcal H_1\to\mathcal H_{-1}$. Indeed for each term in (3), fix all exterior occupations. On the sector with activity in its support interval the value of $X$ varies by at most $2r$. One can therefore subtract a scalar in that sector before conjugating the term. The complex continuation has norm at most $e^{4r|\operatorname{Im}t|}$ times the original norm and still needs activity in that interval. The form sum converges normally in a strip by (3) and the estimate with $P_D$ from §2. For a fixed radius the sum over infinitely many centers is understood weakly in forms. For each pair of form vectors it converges absolutely and locally uniformly by Cauchy–Schwarz. Uniform form bounds and Cauchy estimates then give analyticity in form norm.

We may replace $X$ by $Y$. In fact
$$
 D(t)=e^{-itX}e^{itY},\qquad D'(t)=i(e^{-itX}B e^{itX})D(t)
$$
for real $t$, as a strong equation on the common domain and then in integrated form on all of $\mathcal H$. The coefficient extends analytically near zero in operator norm on $\mathcal H$ and $\mathcal H_1$ by (6), summing the block diagonals with factors $e^{it(j-i)}$. Its solution has the same analyticity on both spaces. The two solutions agree on the smaller domain by uniqueness. Thus the form pulled back by $e^{itY}$ is analytic, using $D(\bar t)^*$ on the left in its continuation. For small real $t$ it differs from $K$ in relative form norm by $O(|t|)$, by (4).

Invert the forms near zero by the Neumann series. On $\mathcal H$, $R=K^{-1}$ is bounded and
$$
 e^{-itY}R e^{itY}
$$
has a bounded-operator analytic extension there. Moreover, for some $C$ and all sufficiently small **real** $t$,
$$
 (1-C|t|)R\ \le\ e^{-itY}R e^{itY}\ \le\ (1+C|t|)R . \tag{7}
$$
This follows by order reversal of inverses from the relative form estimate.

Let $F_0=1_{[0,1)}(Y)$ and $\mathcal D=F_0\mathcal H$. The projections $F_n=U^n F_0 U^{-n}$ are the disjoint spectral intervals $[n,n+1)$ and sum to the identity. Identify $\mathcal H$ with $\ell^2(\mathbb Z,\mathcal D)$ by sending $\delta_n\otimes v$ to $U^n v$. In these coordinates $U$ is the bilateral shift, rotations and $P$ act on $\mathcal D$ alone, and
$$
 Y=M+D_0,\qquad (M\psi)_n=n\psi_n,\qquad D_0=Y|_{\mathcal D},\quad 0\le D_0\le1,
$$
where $D_0$ acts in each cell. Since $D_0$ is bounded, $e^{-itM} R e^{itM}$ is analytic near zero as well. Take the block from 0 to $n$. It acquires a scalar $e^{-int}$ under this conjugation. Evaluating the analytic extension at small imaginary times of either sign proves exponential norm decay in $|n|$ of the blocks. Translation invariance makes all other blocks translates of these.

Fourier series with factors $e^{inp}$ now give a periodic norm analytic multiplier $R_A(p)$ on $\mathcal D$. The subscript records the choice of auxiliary weight. It is positive, bounded by $1/\gamma$ and commutes with $P$ and the spin action at every $p$ by continuity. Equation (7) reads
$$
 (1-C|t|)R_A(p)\ \le\
 e^{-itD_0} R_A(p-t)e^{itD_0}
 \ \le\ (1+C|t|)R_A(p)
$$
for every $p$ and each sufficiently small real $t$. Hence the kernels at neighboring momenta are unitarily equivalent. They vanish almost everywhere because $R$ is injective. Indeed $(1+m R_A(p))^{-1}$ converges strongly to the measurable kernel projection as $m\to\infty$ and a projection nonzero on a set of positive measure would yield a nonzero kernel vector by applying it to a fixed vector from a countable dense set. Thus the kernels vanish everywhere.

Use $\mathcal F=P\mathcal D$ and the restriction of this multiplier for the physical chain. It is independent of $A$ since the physical operator on the range of $P$ is unchanged, and a continuous representative is unique. On $(1-P)\mathcal D$ the norm is at most $1/(A\gamma)$ for every $p$. For each spin the joint support assertion in (1) follows from norm continuity. A resolvent point persists in a neighborhood. At a spectral point a continuous function of the multiplier supported in any chosen spectral neighborhood and nonzero at that point is nonzero on an open set of momenta. This gives a nonzero joint projection in every neighborhood. These arguments establish the analytic and joint support parts of Theorem 1 and their doubled counterparts.

The spin labels on bounded energy windows are bounded. To see this use the generator $J$ of rotations about a fixed axis, on the first physical copy. Before preparation its action on local vectors is given by the commutator with the sum of the onsite generators. The estimates of §2 for pulling back a local observable show that the product-pattern core lies in $D(J)$. The construction in (3) applies to these generators as well, using invariance of the state under rotations for the subtraction. The graph upper estimate in (4) gives $\|J\psi\|\le C\|N\psi\|$ on the finite patterns, hence on $D(N)$ by closure. At any bounded spectral window with a nonzero spin-$j$ projection we can choose a unit vector there with $J$ eigenvalue $j$ by the representation theory of $\mathrm{SO}(3)$. Apply (4). Open neighborhoods in energy give the same conclusion for the support. In particular the two-point sum set is closed. On bounded energy ranges its summands range over compact sets, including the discrete spin coordinates.

## 5. Detecting the essential spectrum by spatial separation

On nonempty patterns put $D=Z-X$, the diameter of the active sites. A sequence escapes in diameter if for every fixed $d$
$$
 \|1_{\{D\le d\}}\psi_n\|\longrightarrow0 .
$$
In this and the next two sections work on the full doubled excitation space $\mathcal H$ at a fixed weight $A$. Let $\Sigma_A$ be the support for $K,U$ and the optional spin. The spin projector is denoted by $P^{(j)}$.

**Lemma 3.** For $e>0$, $1/e$ belongs to the essential spectrum of $R_A(p)$ in spin $j$ if and only if there are unit vectors $\psi_n$ escaping in diameter with
$$
 \|(U-e^{ip})\psi_n\|\to0,\qquad
 \|(K-e)\psi_n\|\to0,\qquad
 \|(1-P^{(j)})\psi_n\|\to0 .\tag{8}
$$
The forward direction can use spin $j$ exactly. The converse also holds with the energy error in $\mathcal H_{-1}$ for $\psi_n\in\mathcal H_1$.

To change an energy error in $\mathcal H_{-1}$ to a bounded residual for $R$, apply $K^{-1}$ to obtain $\|(R-1/e)\psi_n\|\to0$. Conversely such a bounded residual permits projection to shrinking spectral windows about $e$ in $K$ at vanishing cost in norm. For each fixed neighborhood of $e$ the multiplier $1/s-1/e$ is bounded away from zero on the complement for $s\ge\gamma$. Shrink slowly and normalize. This preserves the other limits. Small spin errors likewise permit orthogonal projection onto the chosen isotypic space.

Here are three compactness facts about the cell decomposition of §4.

1. There is a summable bound
$$
 \|P_i F_m\|\le Ce^{-c|i-m|}.\tag{9}
$$
Writing $h$ for the site index, for real $t$ we have $P_hD(t)F_m=e^{-ith}P_h e^{itY}F_m$ with $D(t)$ from §4. Both sides have analytic continuations near zero, the right side because $Y$ is bounded on each cell. Thus
$$
 P_h F_m=e^{it(h-m)}P_hD(t)F_m e^{-it(Y-m)}F_m
$$
for complex $t$ near zero. Set $t$ to a small imaginary number of the sign giving exponential decay. The last bounded factor costs at most $e^{|t|}$.
2. For fixed $d,h$, the unit balls of
$$
 U^{-(i+h)} P_i 1_{\{D\le d\}}\mathcal H,\qquad i\in\mathbb Z,
$$
have relatively compact union. Such inputs before translation are created from $\mathbf0$ by contractions on $[i,i+d]$. Conjugating the contractions translates this window to $[-h,d-h]$ up to uniformly exponential tails by the two preparation estimates. The vacuum is fixed. Local finite dimensionality proves the assertion.
3. For a fixed finite-dimensional subspace $E\subset\mathcal D$, the unit ball of $\bigoplus_m U^m E$ has uniformly small diameter tails as $d\to\infty$. For a single shifted summand this follows from the same locality by approximating a fixed basis of $E$ by finite patterns and translating them. For the sum consider the operator $1_{\{D>d\}}$ from columns $U^m E$ to rows $P_i$. Each block tends to zero in norm uniformly in $i,m$ by the single-summand assertion. It is dominated by (9) since the diameter and $P_i$ commute. Absolute block row and column summation proves the uniform claim.

Suppose first that $1/e$ is essential in the specified fiber. Choose weakly null unit vectors $v_n$ in its spin sector with $\|(R_A(p)-1/e)v_n\|\to0$ by the singular sequence criterion. Multiply $v_n$ by a scalar wave packet of $L^2$ norm one supported near $p$, with support shrinking to $p$. Norm continuity of $R_A$ gives a vanishing bounded residual and the required momentum concentration. In cell coordinates the vectors are
$$
 \sum_m c_{n,m} U^m v_n,\qquad \sum_m |c_{n,m}|^2=1 .
$$
For fixed $d$, the matrix into rows $P_i1_{\{D\le d\}}$ from the one-dimensional columns $U^m v_n$ has the summable bound (9). On every fixed diagonal $m=i+h$ the block norms vanish uniformly in $i$, by weak convergence against the relatively compact union in fact 2. Schur summation proves escape. The energy projection at the start of the proof yields (8).

Conversely assume (8) and use the bounded residual. If $1/e$ is outside the essential set in this fiber, some neighborhood projection of $R_A(p)$ in the chosen spin has finite-dimensional range $E$, possibly zero. In momentum representation $\psi_n(q)$ concentrates at $p$ and
$$
 \int \|(R_A(p)-1/e)\psi_n(q)\|^2\,\frac{dq}{2\pi}\longrightarrow0
$$
by continuity. After the spin projection the vectors are therefore asymptotically in $L^2(\mathbb T;E)$ in norm. This contradicts escape by fact 3. The lemma follows.

## 6. Splitting a state of large diameter

We first prove the essential-spectrum identity on the enlarged chain. Use two independent copies of the entire enlarged system. Their simultaneous time, shift and spin actions are tensor products. On the sector $\mathcal H\otimes\mathcal H$ with **both** systems excited the joint support is exactly the sum set $\mathcal C_A$ formed from $\Sigma_A$. Indeed product spectral measures give summed energies and momenta, with the tensor-product rule for the isotypic components. In one direction apply the spectral theorem on each pair of components. In the other direction take arbitrarily small nonzero joint projections in each factor. Each range contains the full irreducible spin space tensored with a nonzero multiplicity space, so the chosen coupling occurs. Closedness follows as in §4. A countable direct sum with an inert label does not change that support.

For the following estimates use any fixed member $G$ of the time, shift or rotation groups on the enlarged system. It fixes $\mathbf0$, and conjugation in either direction sends a single-site contraction to an exponentially localized operator about its original site, with constants allowed to depend on $G$. They can be taken uniform over rotations. For time evolution use the finite-range Lieb–Robinson bound for the physical interaction with weight $A$ on its conjugate copy, sandwiched between the two preparation conjugations. More explicitly approximate at radius $r/3$ at each of the three stages. The physical commutator bound at any fixed time decays exponentially in distance with a prefactor at most polynomial in the input support size. Summing over exterior tests gives the local approximation. The other prefactors are polynomial by (88). For a fixed shift absorb its length in the constant.

Consequently
$$
 \|P_j G P_i\|\le C_G e^{-c_G|j-i|}
$$
by the single-site argument for (5), now including fixed times.

For an integer $t$, let $S_t$ swap the two enlarged systems at all product sites strictly to the right of $t$. This is a unitary on finite patterns and hence on the full product. Put $G_2=G\otimes G$. If $D_{t,r}=[t-r,t+r]$ and $\Pi_{t,r}$ tests activity in either system on $D_{t,r}$, then for any vector $\eta$
$$
 \|(G_2 S_t-S_t G_2)\eta\|
 \le 2\|\Pi_{t,r}\eta\|+ C_G e^{-c_G r}\|\eta\|. \tag{10}
$$
To see this, $G_2^*S_t G_2 S_t$ fixes the product vacuum. Its commutator with a single-site unitary in either copy at distance $d$ from the cut is $O_G(e^{-c_G d})$. Indeed $\operatorname{Ad} G_2$ after the swap differs from the swap after $\operatorname{Ad} G_2$ by that error on this unitary. Approximate the single-copy image on the same side of the cut and use the identical actions on both copies. By successively averaging the commutator unitary over all outside sites, it is approximated in norm on $D_{t,r}$ to the summed error. For this last assertion in the infinite representation, take a weak operator cluster point of finite exterior averages. It commutes with the whole exterior matrix algebra of local tests, so acts only on the finite interval by irreducibility of the exterior product representation. The summed norm bound persists. Subtracting identity, the result on the local vacuum is bounded by the approximation error. Since $S_t$ preserves $\Pi_{t,r}$, this gives (10).

For integer $R\ge1$ define a partition on the nonempty sector and an isometry into a direct sum indexed by the cut,
$$
 M_t=R^{-1/2}1_{\{X\le t<X+R\}},\qquad
 (\mathcal J_R\psi)_t=S_t(M_t\psi\otimes\mathbf0). \tag{11}
$$
Indeed $\sum_t M_t^2=1$. Every pattern with $D\ge R$ has activity on both sides of each cut that it uses. Thus the squared norm sent outside the sector with both copies excited is at most $\|1_{\{D<R\}}\psi\|^2$.

For each fixed $G$,
$$
 \|(\bigoplus_t G_2)\mathcal J_R\psi-\mathcal J_R G\psi\|
 \le C_G\left[
     R^{-1/2}\|\psi\|+e^{-c_G r}\|\psi\|
       +\sqrt{\frac{2r+1}R}\|\sqrt N\psi\|\right].\tag{12}
$$
First commute $G$ through the partition. The block from position $i$ to $j$ of the column of commutators $([G,M_t])_t$ has norm bounded by
$$
 C_G e^{-c_G|i-j|}\sqrt{2\min(R,|i-j|)/R}.
$$
This follows by counting the symmetric difference of two integer cut ranges. Schur summation gives the first term of (12). For the rest apply (10), observing that
$$
 \sum_t\|\Pi_{t,r}(M_t\psi\otimes\mathbf0)\|^2
 \le \frac{2r+1}R\langle\psi,N\psi\rangle .
$$
All projections here are diagonal, and each active site is counted at most $2r+1$ times. In particular the right side of (12) vanishes for uniform form bounds and $r=\lfloor\sqrt R\rfloor$ as $R\to\infty$.

Now take a sequence as in Lemma 3 for an essential point $(e,p,j)$. Its $N$ expectations are bounded by (4). Choose $R_n\to\infty$ sufficiently slowly that the norm on $D<R_n$ tends to zero. The images under $\mathcal J_{R_n}$ have norm one and asymptotically both copies are excited. By (12) their shift residuals vanish and their time evolutions at any fixed time $s$ differ in norm from multiplication by $e^{ise}$ by a quantity tending to zero. Their spin remains asymptotically $j$ by integrating (12) against the conjugate character times the dimension. All groups commute with the projection onto the sector with both copies excited, so we can apply it and normalize.

These vectors concentrate jointly at the stated energy, momentum and spin. For energy, integrate the squared time residual over $[-1,1]$ with normalized Lebesgue measure and use dominated convergence. In energy coordinates the resulting weight is
$$
 2-2\frac{\sin(\lambda-e)}{\lambda-e},
$$
bounded below by a positive number off any neighborhood of $e$. The shift residual similarly tests $|e^{ip'}-e^{ip}|^2$. The joint support of that sector must therefore contain the point. We have proved that every essential point belongs to $\mathcal C_A$.

## 7. Sending two excitations far apart

Suppose $(e,p,j)\in\mathcal C_A$. In the two-excited sector choose unit vectors $\eta_n$ with exact spin label $j$ in shrinking joint energy and momentum windows around $(e,p)$. Their residuals for the simultaneous shift and each fixed time vanish with the indicated phases. Separate the two factors in space by applying
$$
 U^{-m_n}\otimes U^{m_n}
$$
to obtain $\eta_n'$. This commutes with all the simultaneous actions. In particular the total momentum is unchanged, independent of any phase of the single-copy implementation.

Choose $m_n$ so large that $\eta_n'$ is within $1/n$ of vectors with all activity of the first factor strictly left of $-n$, and all activity of the second strictly right of $n$, with neither factor empty. Indeed for each $n$ approximate by a finite sum of products of finite, nonempty patterns before translating. Each such pattern is produced by a fixed local operator on $\mathbf0$. Its translates have norm approximations on the translated window enlarged by a fixed radius, uniformly in the shift by (88) twice. The radius can be chosen for this finite sum first, then $m_n$ chosen. Projecting the approximations off the vacuum in each factor preserves their activity restriction.

Apply $S_0$ of (10), the swap on the right half. Up to vanishing norm error the second copy becomes the vacuum and the first has diameter at least $2n$. By (10) with $r=n$, all the simultaneous shift and fixed-time residuals still vanish. The rotation comparison again gives the same asymptotic spin via Haar integration. Project the second copy onto $\mathbf0$ and the first off its vacuum, then normalize. These projections commute with all the simultaneous actions. We obtain a single-copy sequence escaping in diameter and concentrating in the required joint coordinates. As at the end of §6, concentration permits projection to a shrinking energy window at vanishing norm cost. By Lemma 3 this proves essential membership in the specified fiber.

For any requested positive $e$ now choose $A\ge1$ with $A\gamma>e$. On the conjugate-excited sector the spectrum of $R_A(p)$ is below $1/e$ by §4, at every $p$. Thus essential membership at $1/e$ is precisely essential membership on $P\mathcal D$. Every summand in an energy sum equal to $e$ is below the auxiliary threshold too. Consequently the doubled sum condition there is exactly the physical sum condition in (1). This proves Theorem 1.

To prove Corollary 2, fix a spectral point outside $\mathcal C$. The eigenvalue $1/e$ of the fiber is isolated of finite multiplicity. Use a small contour about it and the norm analyticity from §4. The Riesz projection is real analytic nearby and has constant finite rank. Project a basis at the initial momentum and apply analytic orthonormalization locally to get a finite real analytic Hermitian matrix. Rellich's one-parameter theorem gives real analytic eigenvalue branches through all its crossings. The eigenvalues remain positive, so their reciprocals are real analytic as well. Closedness of $\mathcal C$ permits the neighborhood to avoid sums. Every point inside $\mathcal C$ splits exactly into two points in $\Sigma$ by (1). Every summand costs at least $\gamma$ in energy, so repeated splitting must terminate in the asserted number of elementary points. Conversely iterate the other direction of (1). Since there is a nonvacuum vector, some positive spectral point exists, proving nonemptiness.

## 8. Reading a fiber with local operators

Exceptional momenta matter for scattering and for comparison with finite rings. We prove that the fibers just constructed are detected at **every** momentum by local measurements. Let $B$ be any local operator on the physical chain and put $b=(B-\omega(B))\Omega$. Write $b(p)$ for its Fourier vector. On a ring let $D_L=H_L-E_L$, with $E_L$ the minimum eigenvalue. Take the shift with the scalar phase that fixes the normalized ground vector $\Omega_L$, and let $\Pi_{p,L}$ project onto its eigenvalue $e^{ip}$ for $p\in(2\pi/L)\mathbb Z$ modulo $2\pi$.

**Proposition 4.** The vector $b(p)$ has a norm real analytic representative. For each $p$ the set of these vectors for local $B$ is dense in $\mathcal F$. If $g$ is smooth and compactly supported in $(0,\infty)$ and $B,C$ are fixed local probes, then for every integer $a>0$,
$$
 L\langle B\Omega_L,\Pi_{p,L}g(D_L)C\Omega_L\rangle
 =\langle b(p),g(H(p))c(p)\rangle+O_{g,B,C,a}(L^{-a}) .\tag{13}
$$
Here $H(p)=R(p)^{-1}$, and the bound is uniform on the momentum grid. A fixed spin or magnetic weight may also be selected on both sides.

Indeed the prepared vector $b$ has exponentially small tails in $X$. Outside a large interval about the origin the prepared image of $B$ can produce activity only through the exponentially small locality error. Equation (9) gives exponential decay of $\|F_m b\|$, so
$$
 b(p)=\sum_{m\in\mathbb Z} e^{imp} U^{-m} F_m b
$$
converges normally in a strip. Its sum takes values in $\mathcal F$ because the centered vector belongs to the range of $P$.

For density, equip suitable vectors with the norm $\sum_i\|P_i\psi\|$. By (9) it bounds $\sum_m\|F_m\psi\|$ up to a constant. The latter bounds every Fourier evaluation. By (5) the projection $P$ is bounded in the first norm. A given $v\in\mathcal F$ in the zeroth cell belongs to this space by (9). Approximate first by finite patterns in that norm, truncating $i$ and then truncating the patterns within those finitely many positions. A finite linear combination of nonempty patterns is a prepared local operator applied to $\mathbf0$. Pulling the operator back to the physical double gives an exponentially convergent expansion in local shells. Returning the partial sums to prepared coordinates and removing the vacuum component gives approximants also in the stated norm. To see this last convergence, a physical operator on a radius-$r$ ball of norm $u$ yields, after centering and preparation, a vector of norm at most $2u$ and position components for $|i|>r$ bounded by $C(1+r)u e^{-c(|i|-r)}$. Hence its summed norm costs at most $C'(1+r)u$. Finally project by $P$. This evaluates the second factor in its vacuum, leaving a centered local physical probe. The Fourier evaluation of $v$ itself equals $v$ at every $p$, proving pointwise density. Projecting onto a fixed spin or weight by rotation averaging preserves locality on the physical side, so the same reasoning applies within each such space.

To prove (13), for integer $n$ define
$$
 m_n=\langle B\Omega,U^n g(H) C\Omega\rangle.
$$
Writing $g(\lambda)=\int f(t)e^{it\lambda}\,dt$ with $f$ Schwartz gives
$$
 m_n=\int f(t)\omega([B^\dagger,\tau_t(C_n)])\,dt,\qquad C_n=\mathrm{shift}^n(C).
$$
The opposite order contributes zero because its frequencies are nonpositive. The same formula holds on the ring, giving $m_{n,L}$.

On the line the coefficients are rapidly decreasing in $|n|$. For $|t|\le c_0 |n|$ with $c_0$ sufficiently small, use the exponential Lieb–Robinson estimate. The remaining time integral is rapidly decreasing by $f$. The same bound holds on the rings for $|n|\le L/2$. Further, for $|n|\le L/100$ the difference $m_{n,L}-m_n$ is $O_a(L^{-a})$ for every $a$. Indeed truncate the times at $c_1L$ with $c_1$ small. The line and ring dynamics of the translated operator are then approximated up to exponentially small errors by the same open-interval dynamics on an interval of radius $\lfloor L/40\rfloor$ about zero. This follows by integrating the Lieb–Robinson commutator error against the finitely many interactions crossing the ends. The resulting commutator with $B^\dagger$ is supported on at most $L/12$ consecutive sites. Ground expectations agree up to exponential errors by Li and Zou (87).

Finally $\sum_n e^{-inp}m_n$ gives the right side of (13) without the error, first almost everywhere and then everywhere by continuity, since $g(H(p))$ is a continuous function of $R(p)$ with value zero at inverse energy zero. The sum over one period for the ring gives the left side. The comparison just proved finishes (13), taking larger decay exponents to absorb the number of terms.

In particular, these local spectral matrices determine the ranks of spectral windows at a specified momentum. For a nonnegative $g$ as above, take the supremum of matrix ranks over finite lists of local probes on the right of (13). By density this is the dimension of the range of the projection of $H(p)$ on $\{g>0\}$. This interpretation does not require choosing a basis of fiber eigenstates. Equation (13) concerns fixed smooth filters. It does not give a uniform bound as their bandwidth tends to zero.

## 9. A bound pair that reaches the continuum

Both the fixed-momentum threshold and finite multiplicity matter, even on a chain with two local states. Let $b=|0\rangle\langle1|$, $n=b^\dagger b$. Consider
$$
 H=14\sum_x n_x
 -\sum_x(b^\dagger_{x+1}b_x+b^\dagger_x b_{x+1})
 -\sum_x n_x n_{x+1}. \tag{14}
$$
The centered energy is at least eleven times the occupation number, since each hopping bond is bounded below by $-n_x-n_{x+1}$ and the attraction costs at most one per occupied site. All rings have the simple empty vacuum. The one-excitation dispersion is $14-2\cos p$. No three-occupation state can enter the spectrum below $33$. In this example take the product preparation itself and the ordinary leftmost position. The usual occupied-pattern sectors then give the fibers of §4.

For two occupations at $x,x+d$, $d\ge1$, Fourier transform in $x$. An increase in separation by one has two amplitudes, $-1$ and $-e^{-ip}$. An elementary phase change in the separation coordinate makes the hopping real, giving
$$
 H_2(p)=28I-a(T+T^\dagger)-|1\rangle\langle1|,\qquad
 a=2\cos(p/2),\quad -\pi\le p\le\pi,
$$
where $T|d\rangle=|d+1\rangle$ on the half-line. Its essential band is $[28-2a,28+2a]$, also obtained by summing the one-body energies at $q,p-q$. The free half-line statement follows by the sine transform, and the boundary term has rank one. The adjacent-pair probe creates $|1\rangle$.

If $a>0$ the only square-summable candidate outside the band is geometric, $\psi_d\propto z^{d-1}$, $|z|<1$. Matching $28-a(z+1/z)$ in the interior and $27-az$ at the first site forces $z=a$. Thus precisely for $|p|>2\pi/3$ there is an additional isolated level with
$$
 E_{\rm pair}=27-a^2,\qquad (28-2a)-E_{\rm pair}=(1-a)^2,\qquad
 |\psi_1|^2=1-a^2 .\tag{15}
$$
At $a=0$ this follows directly from the diagonal operator. Here the band collapses to the single point $28$ of infinite multiplicity. At $a=1$ the formal bound state is not square summable. Its gap has closed quadratically while its residue has vanished linearly. Continuing the algebraic energy to $a>1$ would introduce a spurious isolated branch. For instance the formula at zero momentum gives $23$ below the band starting at $24$, but the decay root would be two. This familiar half-line mechanism also shows why a composite bound pair can be elementary in Corollary 2.

## 10. Comparisons and scope

The theorem extends an established one-particle picture to a whole spectral set under a different gap hypothesis.

* [Yarotsky](https://arxiv.org/abs/math-ph/0411042), Theorems 4 and 5, proves real analytic dispersion for a separated one-site level under a weak perturbation of an independent-site model and obtains scattering under additional conditions. A nonconstant dispersion is a substantive condition even with a gap.
* [Haegeman et al.](https://arxiv.org/abs/1305.2176), Theorem 1 and Figure 2, establish and illustrate exponential approximation of isolated states by momentum superpositions under isolation and overlap hypotheses. Here the analytic representation and essential-spectrum identity determine where isolated levels are possible. Proposition 4 allows local operators of arbitrary but finite support and does not bound their required radius or overlap.

* [Bachmann, Dybalski and Naaijkens](https://arxiv.org/abs/1412.2970), Propositions 5.3–5.4 and Theorem 4.13, give general spectral restrictions and a scattering construction. In particular one direction of the set addition statement is classical under their assumptions. Their §4 identifies the difficulty of proving existence of an isolated mass shell as defined there. On any local branch here with nonzero second derivative at a point, take a sufficiently small open momentum interval, keeping its energy isolated in the full spectrum at each momentum. In this last condition, use the result without spin, so that a continuum in another spin sector is also excluded. Such a graph has nonzero spectral projection and meets their regularity condition. Hence their scattering result applies. A flat branch need not meet it. Their §7 explains why this is distinct from asymptotic completeness.

A gap on the line alone is not our input. We use uniform periodic gaps and simplicity to invoke [Li and Zou](https://arxiv.org/abs/2611.06528). In particular, the bound on the prepared number of excited sites excludes a bounded-energy sequence filling a macroscopic interval with local defects. The proof of (1) uses that bound only in combination with spatial locality and control of the physical translation. No rate or computable threshold in a given model follows from this classification.

### Reproduction

`check.py` treats the illustrative pair problem by finite exact recurrences. `challenge.py` checks the cut construction on finite configurations. These calculations cannot test a claim about the infinite-volume spectrum at all momenta. `formal/Dispersion.lean` verifies the counting and splitting step of (11)–(12) as described in the study guide. The analytic and operator arguments are written proofs.
