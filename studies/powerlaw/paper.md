## Abstract

Can interactions that decay only as a power of distance destabilize an otherwise arbitrary gapped one-dimensional magnet? We answer a long-range version of Li and Zou's question for spin chains, taking all large periodic volumes and retaining oriented spans shorter than half the circumference. For two-site interactions decaying as $r^{-\alpha}$, the threshold for a general stability theorem with this convention is $\alpha>2$. Above it, a simple uniform gap of a translation-invariant reference implies linear relative stability of **every sorted excitation energy** under sufficiently weak, possibly size-dependent and nonperiodic disorder. Both the reference and perturbation can have tails. More generally a bounded-body interaction norm with a moment of order $a>1$ suffices. For $1<\alpha\le2$ a single fixed, arbitrarily small field can close the limiting gap. The positive result uses an exact exchange of two copies corrected at both ends of an interval. The single-cut intermediate ground state has a nonvanishing overlap, proved from a two-cut identity, the area law and a finite-size energy estimate. The resulting bound on sums of local trace distances also gives a quadratic form comparison after spectral transport. On the infinite line it implies uniqueness of the perturbed ground state and Hausdorff stability of the entire positive spectrum on a logarithmic energy scale.

## 1. The reference, the errors and the claim

Use spins of fixed dimension $d\ge2$, the same at each site. A translation-invariant interaction is specified by a list of Hermitian operators $h$ supported on sets $X_h\subset[0,r_h]\cap\mathbb Z$ containing both endpoints, including possible onsite terms at $r_h=0$. Each has at most $k$ sites. Write
$$
 J_a=\sum_h(1+r_h)^a\|h\|,\qquad J_a<\infty\quad\text{for some }a>1. \tag{1}
$$
Norms of operators without subscripts are operator norms. On a circumference $L$ let $H_L$ sum all translates of all entries with $r_h<L/2$, preserving orientation. Assume for **every** $L\ge L_0$ a unique ground ray with energy $E_L$ and gap at least $\gamma>0$.

On a given ring let $V=\sum_X V_X$ be Hermitian terms on at most $k$ sites each, increasing $k$ in advance to cover both lists. Set
$$
 \varepsilon=\sup_x\sum_{X\ni x}(1+\operatorname{diam}X)^a\|V_X\|, \tag{2}
$$
with shortest-path distance. Discard empty supports. No consistency between volumes or across sites is required.

**Theorem 1.** There are $C,\varepsilon_0>0$ for the reference and these parameters such that if $\varepsilon\le\varepsilon_0$, the ground ray stays simple along $H_L+sV$, $0\le s\le1$, for all $L\ge L_0$. Order eigenvalues increasingly with multiplicities, subtracting the new minimum at each $s$, and call the positive entries $g_j(s)$. Then
$$
 e^{-Cs\varepsilon}g_j(0)\ \le\ g_j(s)\ \le\
 e^{Cs\varepsilon}g_j(0)\qquad (1\le j<d^L). \tag{3}
$$
No product, symmetry of the spins, commutativity or frustration-free condition is assumed. The proof is nonconstructive in the smallness threshold. In particular the theorem gives no system-independent permitted field strength.

For pairs with a uniform pointwise envelope $C_0(1+r)^{-\alpha}$ take $1<a<\alpha-1$. There are at most two possible partners per distance. Thus $\alpha>2$ suffices for the reference and for arbitrarily placed pair errors with a small coefficient, together with small onsite errors. For a reference meeting (1), faster, finite-range or vanishing perturbations are all included. At $\alpha\le2$ within the summable range the class of references itself allows instability, even with a product ground state (§10). The cutoff convention matters at that endpoint. We do not settle whether an arbitrary **finite-range** gapped reference tolerates every small pair perturbation with $1<\alpha\le2$.

[Li and Zou, *Stability of energy gap of macroscopic quantum matter*](https://arxiv.org/abs/2611.06528) prove the short-range stability theorem, including spin and fermionic versions, and call for a long-range extension in the discussion on p. 5. We address the spin problem with simple periodic ground states. Ingredients we use from recent work are their exact marginal repair estimate (302), [Kuwahara and Saito's area law](https://arxiv.org/abs/1908.11547) and [Teufel's lossless propagation bounds](https://arxiv.org/abs/2611.03441). More comparisons appear at the end. The argument below starts with the energy cost of making a ring. Losing even an unknown constant at this stage could spoil a later ground-space projection.

## 2. Closing intervals with vanishing excess energy

For this section only $J_1<\infty$ is needed. A line state is a consistent family of finite density matrices. Write $e(\rho)=\sum_h\rho(h)$ for translation-invariant states and $e_*=\min e$. The minimum exists by compactness and uniform convergence. All limits on fixed local systems can be read in trace norm.

**Lemma 2.** Under the periodic gap hypothesis,
$$
 E_L=Le_*+o(1).
 \tag{4}
$$
There is exactly one translation-invariant minimizer $\mu$. It is pure among all states and is the local limit of the ring ground states.

Here are some preliminaries. The open Hamiltonian on an interval keeps all translates whose entire span is in the interval. Cutting or joining intervals costs bounded norm per cut since at most $r_h$ translates per label cross it. Ring terms dropped by the cutoff cost at most $L\sum_{r_h\ge L/2}\|h\|=o(1)$ when comparing with open or periodic line sums. Testing restrictions of translation-invariant states on the ring gives $\limsup E_L/L\le e_*$. Conversely the unique ground projectors are translation invariant. Every local limit gives the limiting density along its subsequence by summability, so $E_L/L\to e_*$.

Every such limit $\mu$ is pure. We give the detail since we use purity at widely separated cuts. Write $\tau_t(A)=e^{itH}Ae^{-itH}$ in finite systems. On a fixed local operator these evolutions converge locally in norm, uniformly for $t$ in compact sets, to line dynamics. Indeed for support size $b$, the sum of norms in the $m$-fold commutator is bounded by
$$
 \|A\|(2kJ_0)^m\prod_{j=0}^{m-1}(b+jk).
$$
The time series converges on a common short interval. Each fixed coefficient is approximated uniformly by bounding the range at each step, using the summable incidence tail. Iterate the short-time result by local approximation and isometry. The same argument works along locally convergent bounded-body interactions with uniform summable incidence tails.

With $\widehat f(u)=\int f(t)e^{itu}dt$, all coefficients $\mu(A^*\tau_t(B))$ have frequencies in $\{0\}\cup[\gamma,\infty)$, with vacuum part $\mu(A^*)\mu(B)$. Precisely, integrating against Schwartz functions with Fourier support avoiding that closed set gives zero, and for support in $(-\gamma,\gamma)$ gives $\widehat f(0)\mu(A^*)\mu(B)$. Both statements pass directly from the finite spectra. For any positive functional $\nu\le\mu$, Cauchy–Schwarz makes $\nu$ continuous in the seminorm $\mu(B^*B)^{1/2}$. Represent it by a vector on the Hilbert completion modulo nulls, then approximate by local vectors. Thus $\nu(\tau_t(B))$ is uniformly approximated by the above coefficients, since $\mu$ is invariant. For self-adjoint $B$ this function is real, hence by frequency symmetry has only frequency zero. The low-frequency identity now gives $\nu(B)=\nu(1)\mu(B)$, also for general $B$ by linearity. This proves purity.

Consequently joint marginals of any two fixed windows diverging in separation factor along that subsequence, also on the line in $\mu$. In a subsequential joint limit enlarge the first window to any fixed size by a diagonal subsequence. Testing the second with a positive contraction gives a functional dominated by the pure first marginal on the full line. Thus it is proportional to that marginal, as claimed.

### Repair estimate and bookkeeping

Let $C$ be an interval to fill, $B$ the two adjacent buffers of $b$ sites each and $E$ the next two collars of width $R$. These are temporary region labels. Given target $\omega_{EBC}$ and input marginal $\sigma_{EB}$, a channel on $B$ producing $BC$ can arrange
$$
 \zeta_{BC}=\omega_{BC},\qquad
 \|\zeta_{EBC}-\omega_{EBC}\|_1
 \le 2\sqrt{I(E:C\mid B)_\omega}+\sqrt{2\delta}+3\delta/2,\quad
 \delta=\|\sigma_{EB}-\omega_{EB}\|_1. \tag{5}
$$
Every exterior marginal, including one extending $E$, stays untouched. This is Li–Zou (302), discarding any initial $C$. Their Lemma XI.9 first adjusts the input on $B$ exactly and their (300) applies the recovery channel. All entropies use natural logs. For a target from any translation-invariant line state let $S(b)$ be interval entropy and $h_\infty$ the decreasing limit of its increments, by strong subadditivity. The chain rule and conditioning give
$$
 I(E:C\mid B)\le2[S(b+R)-S(b)-Rh_\infty]. \tag{6}
$$
Indeed $S(E\mid B)$ is at most the sum with the two sides conditioned separately, and $S(E\mid BC)$ is an increment on a contiguous block. This bound is uniform in the filling length. It holds also for a direct sum of such targets with a classical length label inside $C$, since the last conditional entropy averages.

Let the repaired region be $BC$, with exterior containing both collars. To compare total energy per cell with a prescribed local mean, open terms entirely inside or entirely outside are computed from their respective exact marginals. For range $r_h\le R$, at most $2r_h$ crossing terms depend on the accuracy of (5), giving total error bounded by $2J_1$ times its right side. For $r_h>R$ crossing terms cost at most $4\sum_{r_h>R}r_h\|h\|$ in the comparison, even if a translate crosses more than once. When comparing sums with different cutoffs, lengths $r_h\ge L/2$ cost at most a constant times the same tail provided $L>2R$, since the number per label per cell is bounded by $L\le2r_h$. These counts apply to spans, so gaps within a support do not create extra cuts.

### Lower and upper absolute errors

Choose any subsequence with local ground limit $\mu$. For a given tolerance choose $R$ large for the tail, then $b$ large for (6), then a fixed filling length $c$ large enough that the pair of $EB$ windows in the target interval marginal of $\mu$ nearly factors. For large subsequence members use instead the same fixed marginal of the ring ground state as target. Both its conditional mutual information and product approximation are close by finite-dimensional continuity.

Place independent copies of the ground marginal on intervals of length $L-c$ along the line, leaving $c$-site holes. Apply (5) at each hole. The two input windows come from different copies and have exactly the desired one-sided marginals. The channels act on disjoint buffers, well separated even after including collars. Thus each repaired $BC$ has exact target marginal, as does each remaining contiguous exterior piece between successive repairs. Average over shifts modulo $L$. By the counts above the line energy per cell differs from $E_L$ by arbitrarily little. In particular $Le_*\le E_L+o(1)$ along the subsequence. Compactness gives this lower bound on the full sequence.

For the converse take a single interval of $\mu$ of length $L-c$ and fill the remaining $c$ sites around a ring using the fixed target from $\mu$. The two input windows also nearly factor when $L$ is large, by purity. The identical comparison with the line gives a trial energy at most $Le_*+$ an arbitrarily small error for every sufficiently large $L$. This proves (4). The trial has the exact $\mu$ marginal on any fixed window placed well inside the untouched part. A state at energy excess $u$ has trace distance at most $2\sqrt{u/\gamma}$ from the ground projector, by the gap and the pure-state fidelity bound. Sending the tolerances to zero proves full local convergence.

### Excluding a second minimizing state

It suffices to handle extreme translation-invariant minimizers $\nu$, since minimizers form a compact face. Such a state is ergodic under translation. In particular two fixed blocks factor in the Cesàro mean of their separations. To see this, test the second by translates of any positive contraction. Any subsequential limit of their averages tested against the first local algebra defines a positive functional dominated by $\nu$ since distant supports commute. It is invariant by telescoping and hence proportional to $\nu$ by extremality, with constant fixed by the identity. Finite dimensionality on fixed blocks gives the trace-norm assertion for the averaged density matrices.

Take $E^\pm,B^\pm$ of widths $R,b$ as before. Choose lengths $i,j$ each uniform in $\{J,\ldots,J+M-1\}$, with $J>4R+L_0$ also exceeding a desired test length. Form the input and target as separate length mixtures of contiguous $\nu$ marginals, in orders
$$
 B^- E^- D_i E^+ B^+,\qquad
 E^+ B^+ C_j B^- E^- .
$$
The labels reside in direct sums in $D$ and $C$ respectively. For fixed $R,b,J$ and large $M$ both averaged $EB$ inputs to the comparison in (5) are close to the same product by the preceding Cesàro property. The one-sided ordering agrees. Bound (6) still applies.

Apply (5), then dephase the output length label, preserving all the bounds. Read the result as an ensemble of rings with concatenation $E^+B^+C_j B^-E^-D_i$ and $L=2R+2b+i+j$. The lengths can now be correlated. The $BC$ and $ED$ marginals, including their own length registers, are exactly the desired mixtures. In using the energy counts, first include **all** open terms in these two regions so each sum depends on just its own length. The difference from the ring cutoff is bounded uniformly by the tail already estimated. Short crossing terms are a block-diagonal observable on $EBC$ depending only on $j$. The long crossing count is uniform in both lengths. Consequently the mean energy differs from the mean of $Le_*$ by arbitrarily little on choosing $R,b,J,M$ successively large. By (4), uniformly over $L\ge2J$, the mean excess over the true ring minimum is then arbitrarily small. The gap and Jensen's inequality force the mean of the first fixed test window in $D_i$ to approach the ring ground prediction. Its marginal is exactly from $\nu$, whereas the ground predictions converge uniformly to $\mu$ as $J$ grows. Thus $\nu=\mu$. This finishes Lemma 2.

## 3. Two analytic inputs at power-law decay

From here assume (1). Constants can depend on the fixed bounds, the reference, $a,d,k,L_0,\gamma$, and fixed filter choices. They are uniform in $L$ and choices of errors in a fixed bounded ball in (2).

**Area law for any arc.** For a family with a uniform simple gap and bounded (2) for its Hamiltonians, the entropies of all contiguous ring arcs are uniformly bounded. Fold a ring by distance from the midpoint of the desired arc, grouping equal distances as sites of a line. The desired partition is now a single cut. Successive distances differ by one and each fiber has size one or two, including odd rings. Singletons may be padded with an independent pinned spin of gap one. Distances only decrease under projection, the body bound remains bounded and the weighted incidence per new site is uniformly bounded.

In the notation of Kuwahara–Saito, Supplementary Note 1, (S.3) holds with exponent $a$ by bounding the single shell of folded diameter $r$, and (S.4) holds for the combined onsite terms. For disjoint ordered intervals at distance $R$, a term meeting both and hitting a site $t$ steps inside the first from its facing end has diameter at least $R+t$. Its incidence sum there is at most $C(R+t)^{-a}$. Summation over $t\ge0$ gives $CR^{1-a}$ even with arbitrary further restrictions on the terms. This verifies (S.15) with $\bar\alpha=a-1>0$. Their supplementary Theorem 1, (S.20), gives the assertion after a constant energy normalization. In particular every ground marginal $\rho_I$ on an arc satisfies
$$
 \operatorname{Tr}\rho_I^2\ \ge\ \exp[-S(\rho_I)]\ \ge\ c>0. \tag{7}
$$

**Locality.** We state the estimates used from Teufel, [arXiv:2611.03441](https://arxiv.org/abs/2611.03441), including the spin transfer in §6.3, Remark 6.6. The metric is a ring, with a bounded number of spins per site allowed. Balls have volume $O(1+R)$ and are doubling uniformly, so (4) there has volume dimension one and Hypothesis 2.1 holds by Remark 2.3. The body bound absorbs all fixed exponential support-size weights. Scalars in Hamiltonians can always be omitted for conjugation. Write $P(t)$ for a positive polynomial bound in $1+|t|$ allowed to change from line to line.

* Corollary 2.8 allows $\tau_t(A_X)$ to be approximated on the $R$-neighborhood of $X$ with error at most $P(t)|X|\|A_X\|(1+R)^{-a}$. We can take the normalized partial trace outside, extended by identity.
* For $|X|$ bounded, Corollary 4.4 and (21) give a decomposition into terms $A_Y(t)$ on $Y\supset X$ such that for $p=0,a$,
$$
 \sum_{Y\supset X}|Y|(1+\operatorname{diam}Y)^p\|A_Y(t)\|
 \le P(t)(1+\operatorname{diam}X)^p\|A_X\|. \tag{8}
$$
* Corollary 6.1(i), in particular (108)–(109), applies to the flow in $s$ generated by integrating $\tau_t^{H_L+sV}(V)$ against a fixed real integrable kernel with all absolute moments finite. On a parameter interval of length at most one, either direction of this flow has the first approximation bound with a constant in place of $P(t)$. The interaction path is componentwise continuous and the generator has the required integrated, support-size weighted bound. We use here the finite-volume total-operator representation, Theorem 2.7(iv).

These estimates compose. For a bounded operator initially in an interval of radius $l\ge1$, after a fixed number of these conjugations or time integrals with Schwartz kernels the approximation on a concentric ball of radius $R\ge c_0 l$ costs at most $ClR^{-a}$ times the initial norm, with polynomial time factors for unintegrated times. To verify this, decompose after the first operation into a term on radius $2l$ and differences of partial traces at doubling radii $r\ge2l$ of norm $O(lr^{-a})$ for unit input. For $R\ge8l$ discard radii above $R/2$, and propagate the rest at cost bounded by
$$
 C R^{-a}\left(l+\sum_{r\ge2l} r\,l r^{-a}\right)\le C' l R^{-a}.
$$

Here and below sums over doubling radii are dyadic. For a fixed number of compositions it suffices to allow a fixed enlargement of the final ball. In the next step start the decomposition at the previous multiple of $l$ and increase that multiple by a factor of four. We use the bound on radius $R$ only when $R\ge c_0l$ for a suitable fixed $c_0$. The proof works also for an input supported on a bounded number of sites of diameter $l$, with a first local approximation on their joint neighborhood.

## 4. A single cut has a positive overlap

Put two copies $A,B$ on the same ring of length $L$ and use the doubled-site metric. Write
$$
 H=H_A+H_B,\qquad \Psi=\Omega\otimes\Omega,
$$
where $\Omega$ denotes the normalized ground vector of $H_L$, also its projector in expectations. Cut both rings between columns at $x$ and connect the incoming ends to the opposite outgoing ends. Denote by $K_x$ the Hamiltonian of the resulting single ring of length $2L$, using the full cutoff for that length, and by $\Phi_x$ its ground vector. For any arc $I$ between cuts $x,y$ let $U_I$ exchange the copies over $I$. Then
$$
 U_I K_x U_I=K_y,\qquad K_{xy}=U_I H U_I.
$$
Indeed swapping labels at all vertices of the arc toggles the two crossing connections and leaves every other connection unchanged. Every span of a given oriented length follows the corresponding cycle, including spans through a seam.

**Lemma 3.** For all sufficiently large $L$,
$$
 \lambda_L=|\langle\Phi_x,\Psi\rangle|\ge c_1>0.
 \tag{9}
$$

Take $|I|=\lfloor L/2\rfloor$. For $r_h<L/2$ no span crosses both cuts and the two changes simply add. Extra terms with $L/2\le r_h<L$ have total norm $O(L^{1-a})$. Thus
$$
 K_{xy}-H=(K_x-H)+(K_y-H)+o(1)
$$
in norm.

The difference $D_x=K_x-H$ has bounded norm and a uniformly local approximation at $x$ with error $O(R^{1-a})$ by retaining the spans of length at most $R$, since only $O(r_h)$ terms per label can contribute. This count includes the extra terms. In the interaction picture,
$$
 F_x(t)=e^{itK_x}e^{-itH},\qquad F_x'(t)=i F_x(t)\tau_t^H(D_x).
$$
For bounded times the generator, and hence $F_x(t)$, are uniformly approximable near $x$. First truncate $D_x$, then use §3, then solve the truncated unitary equation with error at most the integrated generator error. The same holds at $y$. Therefore $e^{itK_{xy}}e^{-itH}=F_x(t)F_y(t)+o(1)$ uniformly on compact time intervals. The differential equation of the product has only an additional commutator of one generator with the distant unitary, uniformly vanishing by these approximations.

In $\Psi$ the expectations of the two factors also factorize up to $o(1)$, uniformly there. For fixed approximation windows this follows in trace norm from the pure local limit in Lemma 2 for each copy. It applies to volume- and time-dependent tests of bounded norm on those windows. By translation the single expectations coincide.

Integrate the expectation identity against a real even Schwartz function with smooth Fourier transform supported in $(-\gamma/2,\gamma/2)$ and equal to one near zero. The left side selects the $K_{xy}$ ground ray. On the right one integrates the **square** of the single expectation. It has frequencies given by sums of two excitation energies of $K_x$, shifted by $2(E_{2L}-2E_L)=o(1)$ by (4). Exactly the pair of ground energies passes the filter for large $L$. Uniform boundedness handles the tails of the time integral. Consequently
$$
 (\operatorname{Tr}\Omega_I^2)^2
 =|\langle\Psi,U_I\Psi\rangle|^2
 =\lambda_L^4+o(1).
$$
The first equality is the two-copy formula for purity. Equation (7) proves (9).

## 5. Exchange with localized corrections

For an arc $I$ of length $n_0\le n\le L/4$, let $K'_x$ be obtained from $H$ by making the changes at $x$ only for $r_h\le n$. Then
$$
 \|K'_x-K_x\|\le C n^{1-a}.
$$
By choosing $n_0$ large, the intermediate ground ray is simple, has gap $\ge\gamma/2$, and has overlap in modulus bounded below with both end rays in
$$
 H\longrightarrow K'_x\longrightarrow K_{xy}. \tag{10}
$$
Indeed ground projectors converge under these norm bounds by the fixed gap, and the second untruncated overlap is (9) by $U_I K_x U_I=K_y$.

We shall implement each move on the ground vector exactly, using a fresh two-state ancilla at its cut. A size-dependent tail will be essential. For $R\ge1$ put
$$
 f_n(R)=\min(n,R)R^{-a}.
$$

**Lemma 4.** There are unitaries $V_x,V_y$, each using just its own ancilla and the two rings, such that
$$
 S_I=U_I V_y V_x,\qquad S_I|\Psi,00\rangle=|\Psi,11\rangle \tag{11}
$$
up to phase. For $z=x,y$, both $V_z$ and $[Q,V_z]$ have bounded norm and approximation error $Cf_n(R)$ on radius $R$ about $z$, where $Q=U_I H_B U_I$. One can also use any $Q$ with uniformly bounded weighted incidence (2) and body size.

For either move write $D,F$ for its initial and final Hamiltonians centered at their ground energies and $\lambda$ for the modulus of the ground overlap. Let $w$ be real even Schwartz with smooth Fourier transform supported in $(-\gamma/2,\gamma/2)$ and $\widehat w(0)=1$. Set
$$
 A=\int w(t)e^{itF}e^{-itD}\,dt.
$$

With phases chosen for positive overlap, $A$ sends the initial ground vector to $\lambda$ times the final one and $A^*$ does the reverse. Thus
$$
 V_z=\exp\left[\frac{\pi}{2\lambda}
  \begin{pmatrix}0&-A^*\\ A&0\end{pmatrix}\right]
 \tag{12}
$$
does the required rotation from ancilla zero to one. This proves (11).

For the spatial estimates all three Hamiltonians in (10) have bounded incidence (2) on the doubled sites. The projection from a two-sheet cycle to the base ring does not increase distances. The difference $F-D$, apart from a bounded scalar, has for each $h$ at most $C\min(n,r_h)$ signed terms, each supported within distance $C(1+r_h)$ of the current cut and of diameter at most $r_h$. For the first move this follows immediately. For the second move and $r_h\le n$ the remaining changes are at $y$. For $r_h>n$ the only changes from $H$ involve terms touching $I$ and its complement, with at most $2kn$ choices of translates over the two sheets. Their distance to $y$ is at most $n+r_h$. The scalar is bounded by the norm bound on the uncentered changes.

Consider $G(t)=\tau_t^F(F-D)$. Its conjugation estimate and that for $[Q,G(t)]$ follow directly from (8). Here are the details. For one initial term of label $h$, use the expansion over $Y$ in (8). Commuting its output with $Q=\sum_Z Q_Z$ requires only $Z$ meeting $Y$, and
$$
 \sum_{Z: Z\cap Y\ne\varnothing}
 (1+\operatorname{diam}Z)^a\|Q_Z\|\le C|Y|.
$$
For a norm bound use (8) at $p=0$. For localization, discard initial spans $r_h>cR$ for a small fixed $c$, at cost at most
$$
 C P(t)\sum_{r_h>cR}\min(n,r_h)\|h\|\le C' P(t) f_n(R).
$$

For the rest it suffices to discard $\operatorname{diam}Y$ or $\operatorname{diam}Z$ greater than $R/4$, adjusting constants for small $R$. By (8) at $p=a,0$ respectively the cost is bounded by
$$
 C P(t) R^{-a}\sum_{r_h\le cR}\min(n,r_h)(1+r_h)^a\|h\|
 \le C' P(t) f_n(R).
$$
Thus both generators have norm at most $P(t)$ and approximation errors $P(t)f_n(R)$.

The unitary $B(t)=e^{itF}e^{-itD}$ solves $B'=iG(t)B$. Its localized approximation obtained by truncating $G$ costs only the time integral of its error. For the commutator use
$$
 [Q,B(t)]=iB(t)\int_0^t B(u)^*[Q,G(u)] B(u)\,du.
$$
Approximating each factor gives the same polynomial-times-tail bound. After integration against $w$ the estimates hold for $A,[Q,A]$ and their adjoints. Finally (12) has a bounded coefficient and one applies the same unitary differential argument on a bounded parameter interval. This proves Lemma 4.

## 6. The local cost of an excitation

The next proposition is the quantitative part of the argument. Write
$$
 \Delta_\rho(l)=\sum_{z=1}^L\|(\rho-\Omega)_{B_l(z)}\|_1,\qquad
 N_\rho=\sup_{l\ge1}\frac{\Delta_\rho(l)}l,\qquad
 E_\rho=\operatorname{Tr}\rho(H_L-E_L). \tag{13}
$$
Here $B_l(z)$ is the closed metric ball of integer radius $l$. For noninteger arguments round up. Density matrices may be mixed.

**Proposition 5.** Suppose $\rho$ is supported off the ground ray and has the following property with fixed constants $C_0,c_0\ge1$. For each $z,l$ there is a Hermitian $W_z$ (depending also on $l,\rho$) such that
$$
 \begin{split}
 W_z\Omega&=0,\qquad \|W_z\|\le C_0,\\
 \rho(W_z)&=\|(\rho-\Omega)_{B_l(z)}\|_1,\\
 \operatorname{dist}(W_z,\mathcal A_{B_R(z)})
 &\le C_0 l R^{-a}\quad(R\ge c_0 l).
 \end{split} \tag{14}
$$
Here $\mathcal A$ denotes the local matrix algebra, and in the first equality $\Omega$ is a vector. Then
$$
 N_\rho\le C E_\rho, \tag{15}
$$
with $C$ uniform for this class. The result extends by homogeneity to mixtures with the ground state.

We prove this using interval exchanges. Below write $\Delta,N,E$ for (13) and set
$$
 D(n)=\sum_{R=1,2,4,\ldots} f_n(R)\Delta(cR),
$$
with $c$ a sufficiently large fixed constant. Each invocation below is valid with any sufficiently large $c$, and the displayed estimates use one constant covering the finitely many requirements.

For each arc $I$ of size $n_0\le n\le L/4$, let $\eta_I$ be the state of the second copy after applying $S_I$ to $\rho\otimes\Omega$ with ancillas zero. Set $F_I=\eta_I(H_L-E_L)$ and $q_I=1-\eta_I(|\Omega\rangle\langle\Omega|)$. We claim
$$
 \gamma\sum_I q_I\le\sum_I F_I\le n E + C D(n).
 \tag{16}
$$
All sums over $I$ here have $L$ terms.

To see how local errors are counted, take expectations against $(\rho-\Omega)\otimes\Omega$ with ancillas zero. An operator of norm $u$ supported in radius $r$ about a given cut costs at most $u$ times the first-copy trace distance there. Summing over translations of the cut costs at most $u\Delta(r+1)$, even if the operator depends on the location. A bounded family with approximation error $Cf_n(R)$ therefore costs $CD(n)$ by differencing local approximants on dyadic balls. The same argument starting at scale $b$ uses the sum over $R\gtrsim b$ if the norm at that starting scale is itself $O(f_n(b))$.

By (11) the difference of expectations of the pulled-back second Hamiltonian is exactly $F_I$. Without the corrections it is the difference for $Q$. For a label of span $r$, each translate is internal on its full span for $(n-r)_+$ intervals. These terms are ordinary first-copy terms. Intervals wholly missing the support give zero difference. All remaining intervals involving this translate number at most $C_k\min(n,r)$ for $r>0$. Indeed for $r\le n$ they must cross a cut, and for $r>n$ some support site belongs to $I$. On summing we may replace the internal multiplicity by $n$ at the same cost. Thus the discrepancy from $nE$ is bounded by
$$
 C\sum_h\min(n,r_h)\|h\|\Delta(1+r_h)\le C'D(n)
$$
by (1), grouping spans dyadically. Onsite terms need no error.

The correction to $Q$ consists of
$$
 V_x^*[Q,V_x]+V_x^* V_y^*[Q,V_y]V_x.
$$
The first and the undressed $y$ term cost $CD(n)$ by Lemma 4. The additional change due to conjugation at $x$ has norm $O(f_n(n))$ by approximating at radii below $n/3$, where the two supports commute. On scales $R\ge n$ its approximation on radius $3R$ about $y$ costs $Cf_n(R)$ by products. This proves the upper bound in (16). The lower is the gap.

Fix an offset $z$ in the middle third of each arc, translated with it. For $n\ge C_1 l$ with $C_1$ sufficiently large, we have
$$
 \sum_I|\eta_I(W_z)-\rho(W_z)|
 \le C\!\!\sum_{R\ge n,\ \mathrm{dyadic}}\! n R^{-a}\Delta(cR).
 \tag{17}
$$
Indeed pull $W_z$ on the second copy back by $S_I$ and subtract $W_z$ on the first. This operator has zero expectation in the vacuum pair by (11), so the previous local-error count applies. Its norm is $O(n^{1-a})$ by approximating $W_z$ and both corrections at radius $\lfloor n/10\rfloor$. The local exchange is then exact. On scales $R\ge n$, using a fixed enlargement of the radius to include both cuts, its tail is $O(nR^{-a})$ by (14) and Lemma 4. Start the dyadic count at the next power of two above $n$ to get (17).

On the other hand $|\eta_I(W_z)|\le C_0 q_I$ since $W_z$ kills the vacuum on both sides. Using $n=n_0+\lceil C_1 l\rceil$ now gives
$$
 \Delta(l)\le C(lE+D(l)).
 \tag{18}
$$
Here $D(n)\le C D(l)$ at comparable arguments. When this $n$ exceeds $L/4$ use $\Delta\le2L$ and $E\ge\gamma$, increasing the constant to include bounded volumes.

We first improve the scale dependence in (18). For $0\le p\le1$,
$$
 \sum_{R\ \mathrm{dyadic}} f_l(R)(cR)^p
 \le C_p\big(1+l^{\max(0,p-(a-1)/2)}\big).
 \tag{19}
$$
Split at $l$. Below it the power is $1-a+p$, with a possible logarithm absorbed by the displayed slack. Above, the sum is $O(l^{1-a+p})$.

Substitute $\Delta(r)\le Nr$ in (18), then iterate the improved estimate. Terms $Er$ keep the bound $O(El)$ by (19), while the exponent on the terms with $N$ drops to zero after finitely many steps. Hence
$$
 \Delta(l)\le C(l E+N). \tag{20}
$$

### No state of bounded energy can sustain the resulting local bias

Assume by contradiction that $N/E\to\infty$ along a sequence. Since $N\le2L$ and $E\ge\gamma$, (20) implies after passage to a subsequence that a **fixed** $l$ has $\Delta(l)\ge c_2N$ for some $c_2>0$. Indeed take a radius attaining at least half the supremum in (13) and divide (20) by that radius. Choose $n\to\infty$ with $n E/N\to0$ and $n\le L/4$. Then (19)–(20) give $D(n)\le C(nE+N)$ while the right side of (17) is
$$
 O(E n^{2-a}+N n^{1-a})=o(N).
$$
Summing (17) over the middle-third offsets and applying (16) yields
$$
 \sum_I\sum_{z\ \mathrm{central\ in}\ I}\eta_I(W_z)
 \ge c_3 nN,\qquad
 \sum_I F_I\le C N. \tag{21}
$$
Writing $P^\perp=1-|\Omega\rangle\langle\Omega|$, replace each $\eta_I$ of positive $q_I$ by
$\sigma_I=P^\perp\eta_I P^\perp/q_I$ with weight $q_I$. Zero weights contribute nothing. Both expectations in (21) are reproduced with these weights. The total weight is comparable to $N$, by (16), (21) and boundedness. Markov's inequality for the weighted energies and the uniform bound on the middle average therefore select an arc with normalized state $\sigma_I$ of bounded energy excess and with middle average bounded below by a positive constant. For clarity, first discard energies above a fixed large cutoff so the discarded contribution to the weighted middle average is below half the lower bound, then choose a surviving state.

This is impossible. Any interval of length $m$ has open energy at least $me_*-C$ in any state. Repeat independent copies of that state on the line and average shifts, paying the first-moment cut cost. For an interval in the ring one can compare its open Hamiltonian plus the complementary open Hamiltonian to the ring Hamiltonian at norm cost $O(1)$ by the same counts as in §2. Thus the middle interval in the selected state has open energy $me_*+O(1)$, by (4). Since $m\to\infty$, any local limit obtained by averaging over its sites is translation invariant and minimizes energy. Indeed the fixed-range boundary fractions vanish and the remaining tail per site is uniformly small.

By Lemma 2 this average tends to $\mu$. Moreover the **mean trace distances** of fixed-window states to $\mu$ tend to zero. To see this, center the ring states at each chosen site and extend them to line states, for example by cutting on the opposite side and extending by a fixed product state. Take a weak limit of their empirical probability measures on the compact metrizable state space. Its barycenter is $\mu$. Every probability measure with this barycenter is concentrated on $\mu$ by purity, as one sees by splitting it on any separating local expectation. Apply this to the continuous fixed-window trace norm. The ring vacuum also converges to $\mu$. Truncate every $W_z$ to a fixed sufficiently large ball by (14), using that $l$ is fixed. The average difference between its expectation in $\sigma_I$ and in the vacuum then tends to zero, with arbitrarily small truncation error, even for varying $W_z$. This contradicts the selected bias and proves Proposition 5.

## 7. Filtered states and spectral transport

We detail how (14) arises. A density matrix has energy bandwidth $\delta$ for a Hamiltonian if its matrix elements between spectral spaces with energy difference greater than $\delta$ in modulus vanish. This allows mixtures across the entire spectrum. In particular it includes eigenstates.

Use $H_s=H_L+sV$ and initially take any segment from zero on which the ground gap is at least $\gamma/2$. Write its minimum as $e_s$ and its normalized ground vector as $\Omega_s$.

Take a real even Schwartz function $w$ with $\widehat w=1$ on $[-\gamma/8,\gamma/8]$ and supported inside $(-\gamma/4,\gamma/4)$. Define
$$
 \mathcal F_s(A)=\int w(t)\tau_t^{H_s}(A)\,dt,\qquad
 G_s=\int W(t)\tau_t^{H_s}(V)\,dt,
$$
where $W(t)=\int_t^\infty w(u)\,du$ for $t>0$ and is extended oddly. It has all absolute moments finite and $W'=\delta_0-w$ distributionally. For $U'_s=iG_sU_s$, $U_0=1$, direct differentiation gives
$$
 \frac{d}{ds}(U_s^* H_s U_s)
 =U_s^*(V+i[H_s,G_s])U_s=U_s^*\mathcal F_s(V)U_s .
 \tag{22}
$$
The right side commutes with the instantaneous ground projector in the pulled-back frame by the spectral support. Thus the projector is constant there by differentiating the isolated spectral projection, and $U_s\Omega=\Omega_s$ up to phase. Also $e'_s=\Omega_s(V)$ in expectation notation.

If $\sigma$ has bandwidth $\gamma/8$ for $H_s$, its pullback $\rho=U_s^*\sigma U_s$ satisfies (14). For a norm-one Hermitian witness $B$ on $B_l(z)$ attaining the trace norm for $\rho-\Omega$, use
$$
 W_z= U_s^*\mathcal F_s(U_s B U_s^*)U_s-\Omega(B)1.
$$
The operator kills $\Omega$, has the right expectation and satisfies the spatial estimate by §3. Any vacuum component splits off incoherently by the gap. The same witnesses then work on the normalized remaining part by scaling, so (15) applies.

For **any** state $\rho$ in the reference frame, and any allowed $u$, the local cost controls the derivative and the bare perturbation:
$$
 \left|(\rho-\Omega)(U_u^* A U_u)\right|\le C\varepsilon N_\rho,
 \qquad A=\mathcal F_u(V)\ \text{or}\ V .
 \tag{23}
$$
To verify this, assign each term of $V$ to one site in its support. At a given anchor the total norm is bounded by $\varepsilon$. After the maps in (23), the sum at that anchor admits a radius-$R$ approximation with error $C\varepsilon R^{-a}$. Terms originally of diameter larger than $R/(2c_0)$ satisfy this bound by (2) and boundedness. For the rest apply §3 with $l=\max(1,\operatorname{diam}X)$ and sum, using $\sum_{X\text{ assigned}}l\|V_X\|\le\varepsilon$. Dyadic differences now cost at most
$C\varepsilon\sum_R R^{-a}\Delta_\rho(cR)\le C'\varepsilon N_\rho$.
The same proof at the level of local tests gives
$$
 \sum_z\|(\sigma-\Omega_s)_{B_l(z)}\|_1\le C l N_\rho
 \quad\text{if }\sigma=U_s\rho U_s^* .
 \tag{24}
$$
Indeed the leading approximation at scale $c_0l$ costs $C l N_\rho$ and the shells cost at most $C N_\rho\sum_{R\ge l}l R^{1-a}$ with dyadic radii.

## 8. Relative stability

Let $\rho$ be any state satisfying Proposition 5, including a pullback from a fixed parameter on the segment. Integrating (22) **with this same state throughout** and using (23) proves
$$
 \left|\rho\big(U_u^*(H_u-e_u)U_u\big)-E_\rho\right|
 \le C u\varepsilon E_\rho.
 \tag{25}
$$
No bandwidth condition at intermediate times is used for this integration.

For a normalized excited eigenvector at $s$, use its pullback in (25) and choose $C\varepsilon_0\le1/4$. Every positive eigenvalue above the minimum is at least $3\gamma/4$, so continuity excludes a first contact with $\gamma/2$. All constants were uniform on such segments, using for example $\varepsilon\le1$ in §3. This continues the gap to $s=1$.

At almost every parameter each sorted eigenvalue has derivative given by the expectation of $V$ in some normalized eigenvector at that eigenvalue. This follows from finite-dimensional Hermitian perturbation theory, diagonalizing the compressed derivative at a multiple eigenvalue. The ordered functions are Lipschitz for each $L$. Subtracting $e'_s$ and applying (23), (15), (25) at $u=s$ gives
$$
 |g'_j(s)|\le C\varepsilon E_\rho\le C'\varepsilon g_j(s).
$$
Integrating proves (3), including crossings.

For later use we record another consequence of (15), (24), (25). Whenever $\sigma$ has bandwidth $\gamma/8$ at $s$,
$$
 \sum_z\|(\sigma-\Omega_s)_{B_l(z)}\|_1
 \le C l\,\sigma(H_s-e_s). \tag{26}
$$
In particular this bounds the **sum** of changes of local states for a bounded-energy excitation. The bandwidth restriction is important. Coherent superpositions of the vacuum and a distant energy level can have linear local changes at quadratic energy cost.

## 9. Quadratic forms and the whole bulk spectrum

We give a stronger version of the estimate, first on the rings. The distinction from (25) is that now the transported trial vector can be arbitrary.

**Theorem 6.** Under the hypotheses of Theorem 1 there is a spectral transport $\widetilde U_s$ on each ring with the approximation bounds of §3 for conjugation in both directions such that, in quadratic form order,
$$
 e^{-Cs\varepsilon}(H_L-E_L)
 \ \le\ \widetilde U_s^*(H_s-e_s)\widetilde U_s\
 \le\ e^{Cs\varepsilon}(H_L-E_L). \tag{27}
$$
For a fixed interaction $V$ on the line satisfying (2) with line distances and $\varepsilon\le\varepsilon_0$, the perturbed interaction has exactly one algebraic ground state. It is pure, and its positive-energy spectrum $\Sigma_s$ in the ground-state representation satisfies
$$
 d_{\rm H}\big(\log\Sigma_s,\log\Sigma_0\big)\le Cs\varepsilon. \tag{28}
$$
Here take the spectrum above the simple vacuum at zero, possibly including continuous spectrum, and use ordinary Hausdorff distance on the real line. In particular every internal gap retains its subinterval obtained by moving both log endpoints inward by more than this distance, provided that subinterval is nonempty. No periodicity is required of $V$.

### A narrower flow filter

Choose a real nonnegative Schwartz probability density $\chi$ with $\widehat\chi$ smooth, supported in $[-\gamma/8,\gamma/8]$ and strictly positive on $[-\gamma/16,\gamma/16]$. For example square a real inverse Fourier transform of an even bump positive on $(-\gamma/16,\gamma/16)$ and zero outside, then normalize. For $\widetilde U_s$ repeat (22) with a narrower function $\widetilde w$ whose transform equals one near zero and is supported in $(-\gamma/16,\gamma/16)$. This still tracks the ground ray.

For any vector state $\sigma$ at parameter $s$ let $\sigma^\circ(A)=\int\chi(t)\sigma(\tau_t^{H_s}(A))\,dt$. This is a state with bandwidth $\gamma/8$ and the same energy. With $\widehat f=\widehat{\widetilde w}/\widehat\chi$ on the indicated open interval and zero elsewhere, $f$ is Schwartz. The expectation of the narrower filtered perturbation in $\sigma$ is exactly the expectation of the $f$-filtered perturbation in $\sigma^\circ$. By (26) and the anchored-shell estimate in (23), now in the physical frame without any $U$,
$$
 \left|\int f(t)(\sigma^\circ-\Omega_s)(\tau_t^{H_s}(V))\,dt\right|
 \le C\varepsilon\,\sigma(H_s-e_s).
$$
Taking $\sigma$ to be the transport of a fixed vector, this bounds the absolute derivative of its excitation energy by $C\varepsilon$ times that energy. Integration proves (27).

### The line ground state and time averaging

Use the local ground-state condition
$$
 \operatorname{Re}\nu(A^*\delta(A))\ge0,\qquad
 \delta(A)=\sum_X[h_X+sV_X,A]
$$
for every local $A$, incorporating all translates of the reference list in $h_X$. This is the usual algebraic condition. The state is invariant under the dynamics. Indeed testing $1+tA$ and $1+itA$ first gives $\nu(\delta(A))=0$. Local observables form a core for the dynamical generator $i\delta$, and local vectors a core for the positive GNS Hamiltonian. We use the standard results as in [Teufel, arXiv:2612.37712, §2.1](https://arxiv.org/abs/2612.37712), applicable since $\sup_x\sum_{X\ni x}|X|\|h_X+sV_X\|<\infty$. In the present bounded-body case the short-time series in §2 also gives the core by analytic vectors. In particular a trace-preserving channel supported in a finite region cannot lower the total energy change, by summing the condition over its Kraus operators.

Use centered intervals of length $L$ as coordinates on the rings, retaining $V_X$ only for $X$ contained in the interval, without wrapping $V$. This satisfies (2). Take any local limit $\omega$ of the ring ground projectors at fixed $s$. The local ground-state condition passes to the limit by summable tails. It is pure and has GNS gap at least $\gamma/2$ over a simple zero by the coefficient proof in §2. More explicitly, the spectral measures of local vectors pass the same Schwartz tests there, so the vacuum projection accounts for the full atom at zero, and the interval $(0,\gamma/2)$ has no spectrum by density. The same conclusions, for the corresponding limiting interaction, apply to simultaneous local limits after translating the observation center. The onsite dimension and body bound are fixed, so we may extract convergent subsequences of coefficients on bounded supports and bound all omitted tails uniformly. For translations of $\omega$ with diverging centers we can approximate each growing window by a ring from the defining subsequence and apply the same argument. All arc entropies in $\omega$ are uniformly bounded by §3.

Let $\nu$ be any other line ground state. Restrict it to the centered interval. Its ring energy excess is $O(1)$. Indeed the difference from the line open Hamiltonian is bounded in norm by §2. Resetting the interval to the finite ground state cannot lower the line energy, and every crossing term on the line costs at most twice its norm. Their sum at the two cuts is bounded by the weighted incidence, summing $C(1+t)^{-a}$ over distances $t$ to the cuts. Apply the time average with $\chi$ in this finite system to the restriction. By (26) its local distances to the finite ground state sum to $O(l)$ for balls of radius $l$. For each **fixed** window the averaged marginal tends to $\nu$ by finite-time convergence, invariance and dominated convergence. We use no uniform limit for tests approaching the ends. Passing first on finite sets of centers gives
$$
 \sum_{x\in\mathbb Z}\|(\nu-\omega)_{B_l(x)}\|_1\le C l
 \qquad(l\ge1).
 \tag{29}
$$

### Ruling out a localized discrepancy

Estimate (29) gives agreement in every fixed-width window as its center tends to either infinity. Joint agreement in two such windows going to opposite infinities follows too. Otherwise extract a joint local limit about the two centers. Each marginal is a translated limit of $\omega$ and hence pure, so both joint limits factor. This controls boundary errors, but a discrepancy at the origin would still be possible from (29) alone.

Write $d(A)$ for the difference $\nu-\omega$ in the full line open energy on an interval $A$. For fixed $b$, changing either endpoint of a large centered interval by at most $b$ changes $d$ by $o(1)$ as both endpoints diverge. Only interactions incident to the changed sites enter, and one first truncates their diameters at a fixed large value. At endpoints the terms with diameter $>R$ crossing the boundary of any interval have norm sum $O(R^{1-a})$, by summing the incidence tails $C(1+\max(R,t))^{-a}$ over distances to a cut. The same estimate holds on rings with (2) for the Hamiltonian.

Take a large central interval $C$ and successive pairs of adjacent outer collars $E_0,\ldots,E_{J-1}$, each collar of width $R$ on each side. Put $B_j=E_0\cup\cdots\cup E_{j-1}$. By the mutual information chain rule,
$$
 \sum_{j<J} I(E_j:C\mid B_j)_\omega\le 2 S_\omega(C)\le C_*.
$$
Choose a term at most $C_*/J$. Apply (5) to $\nu$ on $A=C\cup B_j$ with target $\omega$ and exterior collars $E_j$. For fixed $R,J$ the input error on $E_j B_j$ tends to zero by the distant-window comparison, uniformly over the finite choices. The open energy inside $A$ becomes exactly the target value. The exterior is unchanged. Crossing terms of diameter at most $R$ were close to target before and are now within the error in (5) times a bounded total norm. The other crossing terms have the stated tail.

Ground variation and the bounded change of endpoints therefore give
$$
 \limsup_{C\uparrow\mathbb Z} d(C)\le C'\big(J^{-1/2}+R^{1-a}\big)
$$
along centered intervals, with $C'$ independent of $J,R$.

Now place the state of $\nu$ on the same $C$ inside a much larger ring of the converging subsequence. Fill the complementary arc, using $J$ successive pairs of width-$R$ collars **inside** $C$ to choose the buffers. The target is the finite ring ground state. The same entropy argument applies to the complementary arc by the uniform area law. In (5) the input error again tends to zero, first as the ring grows at fixed $C$, then as $C$ grows for fixed $R,J$. The filled region plus its buffers has the exact target marginal. The remaining interval $C'$ differs from $C$ by at most $JR$ sites per side. Its open-energy excess tends for fixed $C$ to $d(C')$ up to a vanishing error, uniformly over the finitely many buffer choices, since eventually the ring contains each prescribed internal term with no wrapping. As before the crossing cost is bounded by a constant times $J^{-1/2}+R^{1-a}$ in the iterated limit. Hence the entire trial has arbitrarily small excess. Its central test marginal is exactly that of $\nu$. The ring gap and convergence to $\omega$, followed by $R,J\to\infty$, force equality on every fixed test. This proves uniqueness.

### Transporting the forms on the line

Write $K_0,K_s$ for the nonnegative GNS Hamiltonians of the unperturbed and perturbed line states with vacuum energies zero. Finite conjugations $\beta_L(A)=\widetilde U_s^* A\widetilde U_s$ and their inverses have subsequential limits on local observables in norm, using the centered intervals. Indeed a fixed test has a uniform $O_A(R^{-a})$ approximation on each sufficiently large fixed ball, and the finite-dimensional approximants are precompact.

A common diagonal subsequence and isometry give inverse automorphisms $\beta,\beta^{-1}$, since in composing them one may first take fixed local approximants. The ground identity reads $\omega(A)=\mu(\beta(A))$. Thus the correspondence on cyclic vectors
$$
 \pi_s(A)\Omega_s\longmapsto\pi_0(\beta(A))\Omega_0
$$
extends to a unitary identification.

The energy expectation of a local vector $A\Omega_s$ is $\omega(A^*\delta(A))$. This formula passes to the limit also on its transported image. For a norm-bounded operator supported on radius $r$ the commutator costs $C(1+r)$ by incidence. A tail $O_A(r^{-a})$ therefore gives a summable commutator tail on dyadic shells. One may use fixed ball conditional expectations for the approximants, whose norm limits agree with the corresponding line approximants. Commutators on each fixed ball converge by the interaction tails. Closedness of the generator gives the formula for the limiting operator. The same holds on inverse images of local vectors.

Apply (27) on local vectors from either side under these identifications and pass to the limit. Since each set of local vectors is a form core for its own Hamiltonian, the two bounds and closedness imply equality of form domains and
$$
 e^{-r} K_0\le K_s\le e^r K_0,\qquad r=Cs\varepsilon.
 \tag{30}
$$
On the common vacuum complement $K_0^{-1}$ is bounded. In form notation write $K_s=K_0^{1/2} T K_0^{1/2}$, where the bounded self-adjoint $T$ lies between $e^{-r}$ and $e^r$. If $\lambda>0$ has $\log\lambda$ at distance greater than $r$ from $\log\Sigma_0$, then
$$
 \operatorname{dist}(0,\operatorname{spec}(\cosh r-\lambda K_0^{-1}))>\sinh r.
$$
Indeed for all $u\in\Sigma_0$ the ratio $\lambda/u$ is uniformly outside $[e^{-r},e^r]$, and zero in the closure of the inverse spectrum causes no problem.

Since $\|T-\cosh r\|\le\sinh r$, the operator $T-\lambda K_0^{-1}$ is invertible. Sandwiching its inverse by $K_0^{-1/2}$ gives a bounded inverse of $K_s-\lambda$ on the complement, as seen by testing the form against every form-domain vector. Interchange the two Hamiltonians in (30) for the reverse inclusion. This proves (28).

## 10. Why summability alone does not suffice

Use three colors $0,1,2$ and diagonal projections $n^i$ onto colors $i=1,2$. Let $1<\alpha\le2$ and take
$$
 j_{1,r}=r^{-\alpha},\quad j_{2,r}=r^{-\alpha}+r^{-3},\qquad
 c_i=\sum_{r=1}^\infty j_{i,r}.
$$
The onsite term is $\sum_i c_i n^i$, and the pair at distance $r$ is $-\sum_i j_{i,r}n^i\otimes n^i$. Write $N_i=\sum_x n_x^i$, $\lambda_{i,L}=\sum_{r\ge L/2}j_{i,r}$. On the ring the total energy is
$$
 \sum_{i,x,\,1\le r<L/2} j_{i,r} n_x^i(1-n_{x+r}^i)
 +\sum_i\lambda_{i,L}N_i .
$$
The all-zero word is the unique vacuum. A nonconstant word costs at least one at a nearest-neighbor boundary for $L\ge3$. A constant nonzero word costs $L\lambda_{i,L}$, bounded below uniformly by comparison with the $r^{-2}$ tail.

Add the fixed field $-\varepsilon(n^1+n^2)$ at every site, for any $\varepsilon>0$. Eventually $\lambda_{1,L}<\varepsilon$ and the unique ground word is all ones. Subtracting its energy leaves the nonnegative boundary sum, a positive penalty $\varepsilon-\lambda_{1,L}$ per zero, and a positive penalty $\lambda_{2,L}-\lambda_{1,L}$ per two.

The all-twos word therefore gives the exact first gap for all sufficiently large $L$,
$$
 L\sum_{r\ge L/2}r^{-3}\ \sim\ 2/L. \tag{31}
$$
The obstruction comes from a surface-energy bias created by the omitted tail. Full-image periodization that restored this bias would change the example. The line model already has multiple minimizing states at zero field, so this is not a counterexample to a theorem assuming an independently unique infinite-volume ground state. It shows why the finite-ring hypothesis above ceases to suffice.

## 11. Scope and comparison

* In [Li–Zou](https://arxiv.org/abs/2611.06528), Supplementary Theorem I.1 and Corollary I.2 fix the perturbation range, with finite-range reference (6). Their Theorems V.1 and VI.1 give compatible doubled preparation and energy control by defects in product coordinates. Their Lemma III.4 and Theorem III.5 use a transported relative bound with stretched-exponential localization. Thus relative spectral comparisons in those coordinates already have a short-range mechanism. Our argument takes inspiration from their interval compression and exact repair, particularly the exact marginals around (194). We establish the input controlling defects at polynomial decay directly on physical observables. In particular, no global disentangling unitary with polynomial tails is hypothesized.
* [Teufel's bulk stability paper](https://arxiv.org/abs/2610.40299), Theorem 3.9(b) and the spin extension after (41), already use the same power-law threshold for two-site interactions in one dimension when there is a product ground state with a quantitative excitation-number lower bound. The free-fermion results there have their own hypotheses. [Local determination in spin chains](https://arxiv.org/abs/2612.37712), Theorem 2.2 and Corollary 7.1, starts from a finite-range periodic bulk interaction with a unique periodic ground state and GNS gap and allows exponentially decaying perturbations. It controls low-energy states even under large distant modifications. Neither that boundary theorem nor its converse follows merely by identifying a single uniform gap. Here the hypotheses are on all large periodic volumes and allow entangled reference interactions with polynomial tails.
* [Capel, Möbus and Schmidt-Brauns](https://arxiv.org/abs/2612.06286), Theorem I and Table 1, study local responses, including in frustration-free systems under local energy and boundary assumptions. They can treat strong distant changes without assuming gap preservation. We address small changes throughout the system and the spectrum itself.

The proof depends on the cited locality, entropy and repair results. The polynomial propagation estimates in [Teufel, Theorems 2.6–2.9](https://arxiv.org/abs/2611.03441) are particularly important for passing through (8) without an additional diameter power. These recent preprint results are used as mathematical inputs. They are not verified by the computations below. The methods do not give a theorem for a degenerate reference ground space, an arbitrary subsequence of circumferences, or an open chain with unrestricted boundary operators.

## 12. Reproducing the finite checks

Run `python3 check.py` and `python3 challenge.py` with the standard library.

The first program uses two binary subsystems per column in each copy. The reference is a product over **bonds** of the entangled vector $(3|00\rangle+4|11\rangle)/5$, with local Hamiltonian one minus the bond projector. At a cut the old and reconnected projectors do not commute. On the four active subsystems the program checks both directions of the filtered map before (12) by exact matrix multiplication, obtaining overlap $337/625$. It independently compares the zero-frequency weight from the **sum** of two excitation frequencies to squared arc purity. It also enumerates all 85,293 colorings at lengths 8, 9 and 10 in §10 at $\alpha=2,\varepsilon=1/2$, with the onsite sums enclosed by integral bounds. Four larger odd and even samples put $L$ times the splitting between $1.998$ and $2.004$.

The second program uses a five-phase periodic word, mixing over five consecutive lengths. The required register marginals agree although only five of 25 pairs close the ring, testing the distinction in §2. It also compares an explicit channel built from overlapping five-level energy windows with the narrow-filter factorization on every matrix unit of an eight-level example. These examples and the selected false variants test ingredients only.

`formal/Powerlaw.lean` checks extraction of a bounded-energy biased component from the weighted inequalities after (21), and the finite atomic squared separation estimate corresponding to the argument after (30). The operator constructions, uniformity, closure and infinite-volume passage remain written proofs.
