## Abstract

For the infinite isotropic spin-one Heisenberg antiferromagnet we prove that the gap is attained by a spin-one excitation at momentum $\pi$. Among excitations of positive total spin, this minimum occurs nowhere else and comprises one triplet. Its dispersion is real analytic near $\pi$ with strictly positive quadratic curvature there. The one-site spin has a strictly positive spectral weight on that branch. Thus the spin response has a sharp line at small departures from the minimum, and the model admits regular mass shells for the lattice Haag–Ruelle construction. The proof uses the established ring-gap hypothesis for this application. In general we work with integer-spin Heisenberg chains with a sign condition on finite-range exchanges and assume simplicity and a uniform gap on all large rings. The main step upgrades positivity on finite rings to a restriction on all states approaching the magnetic threshold to second order in inverse length. We do not exclude spin-zero excitations at the same energy.

## 1. Question and result

A lower bound on a spectral gap says little about the dispersion of the first excitations. Even a sequence of simple lowest eigenvalues in one magnetic sector can converge to a degenerate level. A fixed spin operator might stop coupling to that level, or its dispersion could be flat. These possibilities matter both for a local measurement and for constructing scattering states.

Take on each site the irreducible spin $s$ with $s$ a positive integer. Let $\mathbf S$ be the conventional spin matrices with $\mathbf S^2=s(s+1)$. Consider on rings of length $L>2R$ the Hamiltonians
$$
 H_L=\sum_{x\bmod L}\sum_{r=1}^R J_r\,\mathbf S_x\cdot\mathbf S_{x+r},
 \qquad J_1=1,\qquad (-1)^{r+1}J_r\ge0. \tag{1}
$$
The choice of unit just fixes the first coupling. Our hypothesis throughout is that the lowest eigenvalue is simple and the gap is at least $\gamma>0$ on every sufficiently long ring, including odd lengths.

Use the infinite line in the representation of the limiting vacuum $\Omega$. The excitation Hamiltonian $H$ is zero on this vacuum and has positive spectral gap $\Delta$. Translation to the right fixes $\Omega$ and corresponds to multiplication by $e^{ip}$ with $p$ modulo $2\pi$. Use the continuous momentum fibers of [*Dispersion*](https://phyous.github.io/math/#dispersion), Theorem 1 and Proposition 4, briefly recalled in §2. Spin refers to the total rotation representation, with magnetic weight $M$ the eigenvalue of its third generator. We use the word magnetic for positive total spin, or equivalently for levels represented in weight one. An integer-spin multiplet of spin $j\ge1$ has exactly one such weight.

Define $A=S_0^+=S_0^x+iS_0^y$ and write $v(p)$ for the continuous Fourier vector of $A\Omega$, with momentum measure $dp/(2\pi)$. Its spectral measure
$$
 \mu_p(I)=\langle v(p),\mathbf1_I(H(p))v(p)\rangle \tag{2}
$$
is the transverse dynamical structure factor in this normalization. In particular integrating against the normalized momentum measure gives total mass $2s(s+1)/3$ when $I$ includes all energies.

**Theorem 1.** Under the hypothesis on (1), the magnetic minimum is the full gap $\Delta$, attained among magnetic excitations only at $p=\pi$. Its eigenspace in the magnetic part of that fiber consists of a single spin-one multiplet. For some $\delta,\eta>0$ the whole magnetic spectrum below $\Delta+\eta$ lies at $p=\pi+k$ with $|k|<\delta$ and belongs to one real analytic triplet branch. This branch exists for all sufficiently small $|k|$ and satisfies
$$
 E(\pi+k)=\Delta+c k^2+O(k^4),\qquad c>0. \tag{3}
$$
The measure (2) has a delta mass on this branch of strictly positive real analytic weight near the minimum. Neither $c$ nor this weight is evaluated numerically here.

For the spin-one chain with $R=1$, the hypothesis is precisely the large-ring conclusion of [Teufel, Corollary 2.4(2)](https://arxiv.org/abs/2612.37712), using [Tasaki, Theorem 2.1](https://arxiv.org/abs/2610.34330) and the [OpenAI periodic gap result](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf). Another input giving the required hypothesis is [*A lower bound of 0.266 for the spin-one Haldane gap from excited-state trials*, Theorem 7](https://github.com/phyous/math/blob/main/studies/triplets/paper.md). We use no particular numerical gap bound. We rely on the cited ring-gap results for that application, including their computer-assisted inputs. We do not prove a gap for general integer spin.

### What has to be shown

The presence of a spinful excitation at the **finite** even-ring gap is due to [Yuan, Li, Jiang and Qi](https://github.com/yuand17/Computer-Assisted-Proof-of-Spin-2-Haldane-Conjecture/blob/060ed850fb1cf0687dbc50a6eb8571140ea6b46d/paper/spin2-en.tex) and the [general spin extension, Theorem 1](https://github.com/lm1909/CertifiedGaps/blob/08935cd3bd39d3cc4d74002d900c43e3477cee7e/supplementary/general-spin/general-spin-gap.tex). We give the needed argument with attribution in §2, including the exchanges within sublattices allowed here. Positivity already singles out a unique vector of minimum energy in weight one on each even ring. Passing that assertion through an infinite-volume limit requires additional estimates.

Consider real vectors of weight one with energy within $O(L^{-2})$ of that sector minimum. We prove that their overlaps with nonnegative local probes cannot have substantial opposite signs near one another, after summing over spatial translates. If the line had another minimum, a real wave sampled at the nearest grid momentum would violate this conclusion. Independent vectors at the same minimum give another violation. We separately show that $A$ detects the threshold using positivity, and that the leading order in (3) is exactly two by an inequality for Fourier coefficients. The argument makes no assumption on the energy of an excited singlet relative to $\Delta$.

## 2. The energy of the magnetic threshold

Denote by $D=H_L-\min H_L$ the centered operator on any ring in the proof. Put $e_L=\min\operatorname{spec}(D|_{M=1})$. Let $\Omega_L$ be the normalized ground vector. By simplicity and rotation symmetry it is a singlet. We recall the finite-volume fact used below.

**Lemma 2 (finite even-ring comparison).** On all sufficiently large even rings, $e_L$ equals the first excitation energy.

We include the proof to separate out precisely this prior result. We follow the stable-polynomial proof cited in §1, as used in [Lutz, §1](https://github.com/lm1909/CertifiedGaps/blob/08935cd3bd39d3cc4d74002d900c43e3477cee7e/code/models/spin1_all_lengths/METHOD.md) and the [spin-one addendum, lemma on three equal leading excited weights](https://github.com/skudo492/spin-one-haldane-gap/blob/main/paper/addendum.tex).

Give the usual $S^z$ product basis the Marshall signs
$$
 (-1)^{\sum_{x\ \mathrm{odd}} m_x},\qquad -s\le m_x\le s .
$$
All off-diagonal entries of $D$ are nonpositive. The allowed transfers of magnetization along the nearest-neighbor bonds connect each sector of fixed $M$. In occupations $n_x=m_x+s$, think of moving single units with site capacity $2s$.

Even on a line segment, carry the nearest available unit toward the leftmost unsaturated site having any unit to its right. Repeating gives the same left-packed configuration. Perron–Frobenius thus gives a unique minimum vector in each sector, strictly positive in these coordinates. Use this choice for $\Omega_L$. The physical one-step translation $U$ in this basis is the permutation times $(-1)^M$. In particular it fixes $\Omega_L$.

Realize each spin as the symmetric part of $2s$ spin halves. The isometry $V$ sends a basis pattern to the normalized uniform vector of all corresponding strand configurations. The Marshall signs on the strands, $(-1)$ for every up strand on the odd sublattice, differ from our basis convention by one global sign. For $t>0$ the matrix $K=V e^{-tD} V^*$ has a stable symbol
$$
 \sum_{B,C} K_{BC}\, x^B u^{C^c},
$$
where $B,C$ are up-strand sets, the superscript denotes the product over a set, and stable means nonvanishing when every variable has positive imaginary part.

Here is a verification. A strand identity has symbol $x+u$. Each bond exchange is a sum over strand pairs and commutes with symmetrization at every site. On a pair of strands in opposite sublattices the signed antiferromagnetic heat matrix has, up to a positive scalar, symbol
$$
 (x+u)(y+v)+\tfrac12(e^\tau-1)(x+y)(u+v),\qquad\tau\ge0,
$$
by the singlet and triplet eigenvalues of a spin-half bond, with strength included in $\tau$. For same-sublattice ferromagnetic pairs the heat matrix is a positive scalar times a nonnegative combination of identity and interchange, since the bond is an affine function of interchange. Its symbol is a nonnegative combination of $(x+u)(y+v)$ and $(x+v)(y+u)$. The equal combination gives the pair symmetrizer.

Each quadratic is nonpositive on the real hyperplane $x+y+u+v=0$ and positive on the positive orthant. A zero at $a+ib$ with $b>0$ would give two orthogonal vectors $a,b$ for its symmetric form with equal strictly positive values, contradicting that hyperplane bound. Products on disjoint strands multiply symbols. For matrix composition identify the matched intermediate variables in the product and retain degree one in each. The complementary input exponents enforce exactly the matrix contraction. This extraction preserves stability or gives zero by differentiation and real specialization. Indeed use Gauss–Lucas in one variable, with the leading coefficient nonvanishing at interior choices of the others by the limit at $i\infty$ and Hurwitz's theorem. Specialization to zero follows by another limit. Repeated cycles of pair symmetrizers give the full symmetrizer in the limit, since each cycle is strictly contractive on the orthogonal complement of the common fixed space by finite dimensionality. The finite matrix product formula for the bond exponentials and Hurwitz's theorem now give the claim for $K$, which is nonzero.

Take two half-filled strand patterns $B=I\cup\{i\}$ and $C=I\cup\{j\}$ differing by one transfer and set $F=B\cup C$. Write $d_W=K_{WW}$, $z=K_{BC}$. Fixing the remaining occupation variables by coefficient extraction gives the stable polynomial
$$
 d_Fxy+d_Iuv+d_B xv+d_C yu+z(xu+yv).
$$
The diagonal entries are positive and $z\ge0$. For real $y,u>0$, the fractional linear function of $x$ solving for $v$ cannot map the upper half-plane into itself. Its determinant thus gives
$$
 (d_F y+zu)(zy+d_Iu)\ge d_B d_C yu .
$$
Taking $y=\sqrt{d_I}$, $u=\sqrt{d_F}$, and using positive semidefiniteness gives
$$
 0\le d_Bd_C-z^2\le2\sqrt{d_Bd_Cd_Id_F}.
$$

Let $\delta_L$ be the second energy in $M=0$ measured from the vacuum. For some such neighbors $B,C$ the embedded lowest two orthonormal vectors in that sector have a nonzero two-row minor. Otherwise their coefficient ratio to the strictly positive vacuum would be constant by connectivity. The expansion of $d_Bd_C-z^2$ by Cauchy–Binet contains the squared minor times $e^{-t\delta_L}$, with every other term nonnegative. On the right $d_B,d_C\le1$ and $d_I,d_F\le e^{-te_L}$ by spin reversal. Letting $t\to\infty$ gives $\delta_L\ge e_L$. Every spin multiplet contains weight zero, including the one attaining $e_L$. Hence equality, proving Lemma 2.

### Spectral inputs on the line

We use the following consequences of the uniform gap hypothesis. They fix our interpretation of the limiting observables.

* [*Dispersion*, Theorem 1 and Corollary 2](https://phyous.github.io/math/#dispersion) give a shift representation on the excited space with fixed fibers over $dp/(2\pi)$, rotation action independent of $p$, and analytic bounded inverse $H(p)^{-1}$. The joint support at **every** $p$ is the spectrum of $H(p)$. Below $2\Delta$ every spectral point consists locally of finitely many real analytic eigenvalue branches of finite multiplicity, since the essential spectrum starts no lower than the sum of two gaps. On bounded energy windows only finitely many spins occur.
* For fixed local probes $B,C$ write $b(p),c(p)$ for the Fourier vectors of their centered actions on the vacuum. By Proposition 4 there, these representatives are analytic and their values span a dense subspace at each momentum. Write $\Pi_{q,L}$ for the spectral projection of the vacuum-normalized shift at $e^{iq}$ on the ring. For fixed smooth $g$ compactly supported in positive energies, at grid momenta $q$,
$$
 L\langle B\Omega_L,\Pi_{q,L}g(D)C\Omega_L\rangle
 =\langle b(q),g(H(q))c(q)\rangle+O_a(L^{-a}) \tag{4}
$$

uniformly, for arbitrary fixed $a>0$. Projection to weight one preserves locality, by averaging over axial rotations.
* By [*Splice*, Theorems 1 and 2](https://phyous.github.io/math/#splice), bounded ring energy and momentum points match line points with the same spin to vanishing error, and the full first gap differs from $\Delta$ by $O(L^{-2})$. Together with Lemma 2 this gives, on even rings,
$$
 e_L=\Delta+O(L^{-2}). \tag{5}
$$
There is at least one magnetic point attaining $\Delta$. Indeed choose a spinful multiplet of energy $e_L$ and pass to a subsequence with fixed spin, using the uniform bound on spin at bounded energy and compactness in momentum.

In the proof below real means real in the signed spin basis. Reality is compatible with the weight projections. A local operator has charge $q$ if it raises the magnetic weight by $q$, and neutral means charge zero. Local nonnegative matrices of charge one span that space of local operators by the signed matrix units. Here nonnegative refers to **entries** in our basis. For a nonnegative $B$ of charge one the translate $B_x$ must be multiplied by $(-1)^x$ to remain nonnegative. Neutral matrices have no such sign.

## 3. Opposite signs near the threshold

The main estimate is the following.

**Lemma 3.** Let $\xi_L$ be any bounded sequence of real weight-one vectors on even rings with
$$
 \langle\xi_L,(D-e_L)\xi_L\rangle=O(L^{-2}).
$$
Split $\xi_L=u-v$ into nonnegative parts with disjoint supports. For every two fixed charge-one local operators $B,C$,
$$
 \sum_{x\bmod L}|\langle u,B_x\Omega_L\rangle
                  \langle C_x\Omega_L,v\rangle|\longrightarrow0 .\tag{6}
$$
They need not be single-site operators. The sum, rather than decay at one site, is central to the conclusion about momentum.

Throughout the proof constants may depend on the sequence's bounds but are uniform in $L$. On weight one put $F=D-e_L\ge0$. Off-diagonal signs and disjoint support imply $\langle u,Dv\rangle\le0$. Consequently
$$
 \langle u,Fu\rangle+\langle v,Fv\rangle\le
 \langle\xi_L,F\xi_L\rangle=O(L^{-2}).\tag{7}
$$
For complex $z$ with $\Re z\le0$,
$$
 |\langle u,e^{zD}v\rangle|\le C |z| L^{-2}.\tag{8}
$$
Subtract $e^{ze_L}$ and use $|e^{za}-1|\le |z|a$ for $a\ge0$, with Cauchy–Schwarz on the two $F^{1/2}$ norms. We next control an insertion at every possible site in (8).

### 3.1. Centered operators

For an observable localized near zero, use a decomposition $O=\sum_{h\ge0} O_h$ with $O_h$ on the radius-$h$ interval and let
$$
 b(O)=\sum_h(1+h)^6\|O_h\|.
$$
Any given decomposition providing the bound suffices. Products admit a bound by the product of such bounds, by using the larger of each two radii. Write $O^\circ=O-\langle\Omega_L,O\Omega_L\rangle$. We claim
$$
 \sum_x|\langle u,O_x^\circ e^{zD}v\rangle|\le C b(O),\qquad
 \sum_x|\langle u,O_x^\circ(e^{zD}-e^{ze_L})v\rangle|
      \le C b(O)(1+|z|)L^{-1/2} . \tag{9}
$$

Here we use [Li and Zou](https://arxiv.org/abs/2611.06528), Supplement (28), (88), (156). Tensor every vector with a second conjugate copy in its vacuum, then apply their preparation. Write $\mathbf0$ for the resulting product vacuum.

Let $N$ count the sites orthogonal to their local vacuum and $Q_I$ test that at least one site in the interval $I$ is active in this sense. In these coordinates
$$
 \langle w,Nw\rangle\le C\langle w,D w\rangle
$$
for every state vector $w$ with the specified auxiliary factor. We keep the same notation for corresponding vectors and operators.

For a local term on the radius-$h$ interval about $x$, both immediately after preparation and after applying the energy-transfer filter below and then preparing, we can use shells on the intervals of radii $h+r$, $r=0,1,\ldots$, with norm bounds
$$
 C (1+h)^2 (1+r)^{-5}\|O_h\|. \tag{10}
$$
The bounds are independent of the translate, while the shells need not be translates. Here are details. The filter on physical operators is
$$
 \mathcal T(O)=\int f(t)e^{itD}Oe^{-itD}\,dt
$$
with $f$ Schwartz, its multiplier $\int f(t)e^{it\lambda}dt$ equal to one on $|\lambda|\le\gamma/4$ and vanishing for $|\lambda|\ge\gamma/2$. Before preparation the filter admits local approximation at extra radius $a$ to error $C_k(1+h)(1+a)^{-k}\|O_h\|$, with any fixed $k$. This follows from finite-range Lieb–Robinson locality for $|t|\le c a$ and the rapid remaining time tail. One can use the normalized trace expectation outside the enlarged interval by summing single-site commutator bounds there. Now split the available radius $r$ between this approximation and (88), where the prefactor for the extra enlargement is at most $C(1+h+r)$. The resulting estimates also cover the unfiltered case by (88) alone.

After preparation take the conditional expectation with respect to the exterior product vacuum at each successive radius, extending back by the identity there. This contraction at most doubles the previous approximation error. Differencing gives (10), with the initial approximation at radius $h$ kept as the first term. Begin with the centered components $O_h^\circ$. Every shell then has zero expectation in the local vacuum, by preservation of vacuum expectation throughout. For filtered components the shell and its adjoint actually kill that vacuum, since $\mathcal T(O_h^\circ)$ and its adjoint kill the full vacuum by the spectral gap, and product-vacuum conditional expectation preserves this fact.

A centered shell $W$ on $I$ satisfies $W=Q_I W+(1-Q_I)W Q_I$. A filtered one satisfies $W=Q_I W Q_I$. For translates $I_x$ of an interval of radius $h+r$,
$$
 \sum_x\|Q_{I_x}w\|^2\le(2h+2r+1)\langle w,Nw\rangle .
$$
Thus with $d(w)=\|D^{1/2}w\|$ and using Cauchy–Schwarz, summing (10) gives
$$
 \begin{aligned}
 \sum_x|\langle w,O_x^\circ y\rangle|
 &\le C b(O)\sqrt L\,[d(w)\|y\|+\|w\|d(y)],\\
 \sum_x|\langle w,\mathcal T(O_x^\circ)y\rangle|
 &\le C b(O)d(w)d(y).
 \end{aligned} \tag{11}
$$
These are bounds on the original physical space, with the conjugate copy used only in their proof.

Split $u,v$ into low parts with $0\le F\le\gamma/4$ and the rest. Each high part has norm and $d$ both $O(L^{-1})$ by (7), since $e_L$ is bounded. These bounds persist after the contractions $e^{zD}$ and scalar factor $e^{ze_L}$. Hence terms with at least one high part in (9) cost at most $C b(O)L^{-1/2}$.

For low against low the energy differences lie inside the plateau of the filter. Inserting $\mathcal T$ does not change the matrix elements, so the second line of (11) applies. The low part of $(e^{zD}-e^{ze_L})v$ has norm and $d$ at most $C|z|/L$, by (7) and $F^2\le (\gamma/4)F$ there. This proves (9).

### 3.2. Local neutral insertions

We now prove
$$
 \sum_x|\langle u,O_x v\rangle|\longrightarrow0
 \quad\text{for every fixed local neutral }O .\tag{12}
$$
We may assume $O$ is a word in diagonal pattern projections and directed nearest-neighbor hops in the Marshall coordinates. Indeed every local neutral matrix unit on an interval projects first onto its input pattern and moves to the output pattern along the connected graph at fixed total magnetization. A directed hop $V$ is the matrix unit for one specified change of the two neighboring occupations, with identity elsewhere. On this transition $D$ has entry at most $-1$, since each of the two nonzero spin ladder coefficients is at least $\sqrt{2s}$ and the product carries a factor $1/2$.

The matrix $D+V$ has nonpositive off-diagonal entries though it need not be symmetric. Its heat semigroup is entrywise nonnegative, by the exponential series after a diagonal shift. With $a>0$ set
$$
 W_a(V)=a^{-1}(e^{-aD}-e^{-a(D+V)})
 =a^{-1}\int_0^a e^{-(a-b)(D+V)}V e^{-bD}\,db.
$$
Thus $0\le W_a(V)\le a^{-1}e^{-aD}$ **entrywise**. Let $Y_a$ replace every hop in $O$ by $W_a$ while leaving the diagonal masks unchanged, and let $m$ count the hops. By entrywise multiplication bounds and (8),
$$
 \sum_x|\langle u,(Y_a)_x v\rangle|
 \le La^{-m}\langle u,e^{-maD}v\rangle=o(1) \tag{13}
$$
for every fixed $a>0$.

A fixed per-site error in approximating $O$ would be amplified by $L$. Instead use the following factorization for all sufficiently small $a$, uniformly in $L$,
$$
 Y_a=Z_a e^{-maD},\qquad b(Z_a-O)\le C_O a . \tag{14}
$$
To justify it, for any single fixed local factor $T$ the operators $\Theta_t(T)=e^{-tD}T e^{tD}$ have expansions with $b(\Theta_t(T)-T)\le C_T |t|$ near zero. The $j$th nested commutator is supported on the initial interval enlarged by $jR$ at both ends. Its norm is at most $C_T c_T^j j!$, since the number of possible interaction terms at the next step is at most linear in the current length and the scalar shift in $D$ disappears. The power series therefore converges with the extra polynomial weights in $b$, uniformly for all rings.

Write $G(a)=e^{-a(D+V)}e^{aD}$. Then $G(0)=1$ and
$$
 G'(a)=-G(a)\Theta_a(V),\qquad W_a(V)=\frac{1-G(a)}a\,e^{-aD}.
$$
The iterated integral series for $G$ uses products of $\Theta_t(V)$ at $0\le t\le a$. Applying $\Theta_{ja}$ with $0\le j\le m$ just replaces these times by $t+ja$. By the preceding bound all factors have bounded $b$, and terms with $k$ factors cost at most $(Ca)^k/k!$. Hence
$$
 b\left(\Theta_{ja}\left(\frac{1-G(a)}a\right)-V\right)=O(a).
$$
Move every terminal heat factor through the rest of the word to the right. Each later factor undergoes just one such time displacement, including the analogous displacement of each diagonal mask. The product bound for $b$ proves (14). These series estimates use actual sums of local pieces and do not require bounding $e^{aD}$ in norm uniformly in length.

By (9) the summed cost of replacing $Z_a$ by $O$ in (14) is at most $C_O a+o(1)$, since the scalar expectation term is controlled by (8). Replacing $e^{-maD}v$ by $e^{-ma e_L}v$ then costs $o(1)$ for fixed $a$ by (8)–(9). Use (13), take the upper limit in $L$ and then let $a\downarrow0$, noting that $e_L$ is bounded. This proves (12).

### 3.3. Recovering the vacuum projection

For fixed real $t$ take
$$
 O(t)=B e^{itD} C^\dagger e^{-itD}.
$$
It is neutral. Its local expansion can be chosen with $b(O(t))$ bounded by a polynomial in $1+|t|$, uniformly on all rings. Indeed truncate dynamics to intervals of radii $r$ by open boundaries. The error for $r\ge C(1+|t|)$ is exponentially small in $r$ by finite-range locality. When such a radius reaches the full ring, use the actual dynamics as the last term, with the same error to the previous truncation whenever the latter radius exceeds $C(1+|t|)$. The initial local approximation costs a polynomial, and successive differences have exponentially summable tails. At each fixed $t$ and truncation radius, on all sufficiently large rings the approximant is the same local operator.

Thus (12) also applies to $O(t)$, by fixing the radius, applying (12) and removing the tail using (9) at $z=0$ and $\langle u,v\rangle=0$. Now
$$
 \langle u,B_x e^{itD} C_x^\dagger v\rangle
 =\langle u,O(t)_x e^{itD}v\rangle .
$$
Equations (8)–(9) allow the last evolution to be replaced by $e^{ite_L}$ at vanishing summed cost. The absolute sum is dominated by a polynomial in $1+|t|$. Integrate against a Schwartz function whose energy multiplier equals one at zero and vanishes for $|E|\ge\gamma$. This selects exactly the ground projection, proving (6) by dominated convergence.

## 4. The magnetic minimum is simple at weight one and occurs only at π

For a nonnegative local matrix unit $B$ of charge one define
$$
 f_B(x)=\langle (-1)^x B_x\Omega_L,\xi_L\rangle
$$
on real vectors as in Lemma 3. Since the test vector is entrywise nonnegative, (6) implies
$$
 \sum_x (f_B(x))_+\,(-f_C(x))_+\longrightarrow0 \tag{15}
$$
for any two such probes. Positive multiples of matrix units also work. Here $a_+=\max(a,0)$.

Suppose that weight one attains the gap at momentum $p$. The eigenspace there, denoted $\mathcal E$, has positive finite dimension. In this weight choose a smooth real cutoff $g$ supported in a small positive-energy interval about $\Delta$ and equal to one on a smaller neighborhood. Make the support so small that the only levels within it for momenta near $p$ are the cluster through $\Delta$, all in the plateau. Each branch is analytic and has a minimum at $p$, so is at most $\Delta+O(|q-p|^2)$ at nearby $q$. This uses *Dispersion* below the two-excitation threshold, including at crossings.

For even $L$ choose $p_L$ on the grid nearest $p$. For a fixed local charge-one probe $T$ set
$$
 \zeta_L=\sqrt L\,\Pi_{p_L,L} g(D) T\Omega_L .
$$
By (4) for $g^2$ and $(\lambda-\Delta)g(\lambda)^2$, and by (5), these vectors are bounded and satisfy
$$
 \langle\zeta_L,(D-e_L)\zeta_L\rangle=O(L^{-2}).
$$
For each fixed local charge-one $B$, (4) also gives
$$
 \sqrt L\,\langle B\Omega_L,\zeta_L\rangle
 \longrightarrow \langle b(p),P_{\mathcal E} t(p)\rangle , \tag{16}
$$
where $t(p)$ denotes the Fourier vector of $T\Omega$.

Assume first $p\ne\pi$. Pointwise density gives a nonnegative matrix unit $B$ with nonzero projection on $\mathcal E$. Take $T=B$. The numbers
$$
 d_L=\sqrt L\,\langle B\Omega_L,\zeta_L\rangle
$$
are real and tend to a strictly positive limit. For an arbitrary phase $\theta$ take $\xi_L=\operatorname{Re}(e^{i\theta}\zeta_L)$. The energy cost cannot increase under taking real parts, by reality and positivity of $D-e_L$ within this sector. For all $x$,
$$
 f_B(x)=L^{-1/2} d_L\cos(\theta-(p_L-\pi)x).
$$
Choose a fixed integer $h$ so that $h(p-\pi)$ modulo $2\pi$ belongs to $[2\pi/3,4\pi/3]$. For example, if the circular distance to $\pi$ is less than $2\pi/3$, take the first positive multiple of this distance reaching $2\pi/3$. Put $C=(-1)^h B_h$, so $f_C(x)=f_B(x+h)$. Averaging the left side of (15) over $\theta$ gives at least a fixed positive constant for all large $L$. Indeed on a small fixed interval around zero the first cosine is uniformly positive and the cosine shifted by $h(p_L-\pi)$ uniformly negative, and the phase average is unchanged by the term depending on $x$. Choose one such favorable phase per ring. This contradicts (15).

At $p=\pi$ take $p_L=\pi$. The projection is real. For any finite set of nonnegative matrix-unit tests the Gram matrix of their projected vectors in $\mathcal E$ is real by (16). If the dimension is at least two, select two such probes $B,C$ with independent projections, by density. A real linear combination $T$ of them can prescribe the limits in (16) to be $1$ for $B$ and $-1$ for $C$. Now $\xi_L=\zeta_L$ is real. The staggered overlaps are constant in $x$ and equal respectively to $(1+o(1))/\sqrt L$ and $(-1+o(1))/\sqrt L$. Again (15) fails.

Thus the magnetic minimum occurs at $\pi$ with just one weight-one vector up to scale. Compactness in momentum, closedness of spectral support and isolation there imply that the magnetic spectrum sufficiently close to $\Delta$ lies on the single continuing branch. Reality sends $p$ to $-p$ without changing weight or energy, as follows also by conjugating the local spectral matrices in (4). Hence the branch is even about $\pi$.

## 5. A one-site probe detects the minimum

Although some local probe must detect the eigenvalue at $\pi$, it might appear necessary to measure many sites together. We show that $A=S_0^+$ itself works.

For a nonnegative local probe $B$ of charge one in the signed basis let $b_*(B)$ be the infimum of the support of its spectral measure for $H$ in $B\Omega$ on the **whole line**, integrating over momentum. Assign $+\infty$ to the zero vector. For a directed hop or diagonal mask $V$ of §3,
$$
 b_*(VB)\ge b_*(B),\qquad b_*(BV)\ge b_*(B). \tag{17}
$$
To see this take $W_a(V)$ as before for a hop and $W_a(V)=V$ for a mask. For a fixed local operator $C$ one has
$$
 \|(W_a(V)-V)C\Omega_L\|\le C' a,\qquad 0<a\le1,
$$
by the integral formula. The terms $D C\Omega_L$ and $D V C\Omega_L$ have bounded norm by local commutation. Also $\|e^{-t(D+V)}\|\le e^t$ by bounded perturbation, since $\|V\|=1$.

Take $w_a=W_a(V)B\Omega_L$ or $B W_a(V)\Omega_L$. Entrywise $0\le w_a\le a^{-1}e^{-hD}B\Omega_L$, where $h=a$ for a left hop and $h=0$ otherwise. For $0<r<b_*(B)$ and $t>0$, positivity of the heat entries and the spectral theorem imply

$$
 \|\mathbf1_{[0,r]}(D)w_a\|^2
 \le e^{tr}\langle w_a,e^{-tD}w_a\rangle
 \le a^{-2} e^{tr}\langle B\Omega_L,e^{-tD}B\Omega_L\rangle .
$$
For fixed local probes the spectral measures converge weakly to those on the line. Indeed their real-time characteristic functions are vacuum expectations of local operators paired with their time evolutions. These converge by finite-time locality and convergence of the vacuum. Take the upper limit in $L$ at fixed $a,t$, then $t\to\infty$. The upper bound tends to zero. Thus for the vectors $VB\Omega_L$ and $BV\Omega_L$ the upper limit of the projected norm is at most $C'a$. Take $a\downarrow0$ and use the open interval $(-\infty,r)$ under weak convergence to get (17).

On a finite interval containing site zero every nonnegative matrix unit of charge one is a positive multiple of a word $O_1 A O_2$, with $O_i$ products of neutral masks and hops. Project onto the input pattern. A vacancy exists since the target has one additional unit. By connectivity arrange a vacancy at zero, use $A$ to add a unit, then move to the target. The spin ladder coefficients of $A$ are positive on allowed inputs, also in the signed convention since the site is even. This proves the factorization. Applying (17) successively, and using density of these local matrix-unit vectors in the weight-one sector by cyclicity and weight projection, gives
$$
 b_*(A)=\Delta. \tag{18}
$$

For $t>0$ define
$$
 \Phi_t(p)=\int e^{-tE}\,\mu_p(dE).
$$
This is continuous since $v(p)$ is continuous and $e^{-tH(p)}$ is a continuous function of the bounded inverse extending by zero at inverse energy zero. Its $n$th Fourier coefficient, with sign convention $e^{inp}$ inside the integral, is
$$
 \langle A\Omega,U^n e^{-tH}A\Omega\rangle .
$$

Multiplication by $(-1)^n$ makes this number nonnegative. This holds first on the even rings by the signed translation, the entries of the heat kernel and those of $A\Omega_L$. The line assertion follows from weak convergence for fixed translates and polarization. Fejér summation therefore gives, for every $\epsilon>0$,
$$
 \Phi_t(\pi)\ge\int_{\mathbb T}\Phi_t(p)\,\frac{dp}{2\pi}
                \ge c_\epsilon e^{-t(\Delta+\epsilon)},\qquad c_\epsilon>0
$$
by (18). Hence the spectral measure at $\pi$ reaches $\Delta$. Isolation in weight one implies $\mu_\pi(\{\Delta\})>0$.

Since the three spin components at site zero form a vector operator and the vacuum is invariant, $A\Omega$ has spin one. By continuity its Fourier vector has that spin at every momentum. This proves that the unique magnetic multiplet at the gap is a triplet. The continuing weight-one projection is analytic near $\pi$, as is its matrix element
$$
 w(p)=\mu_p(\{E(p)\})
$$
against $v(p)$. Thus the weight stays positive nearby and the multiplet stays spin one.

## 6. Why the effective mass is finite

By §4 the minimum of the analytic branch is unique and even about $\pi$. Write $E(\pi+k)=\Delta+c k^m+O(k^{m+2})$ for its first nonconstant term. Here $m\ge2$ is even and $c>0$. At all sufficiently small $k$,
$$
 \Phi_t(\pi+k)=w(\pi+k)e^{-tE(\pi+k)}+O(e^{-t(\Delta+\eta')})
$$
with some fixed $\eta'>0$, uniformly as $t\to\infty$. This follows from spectral isolation in the magnetic sector and boundedness of the continuous probe vector.

The Fourier coefficients of $\Phi_t(\pi+k)$ as a function of $k$ are nonnegative. Thus
$$
 1-\frac{\Phi_t(\pi+2k)}{\Phi_t(\pi)}
 \le4\left(1-\frac{\Phi_t(\pi+k)}{\Phi_t(\pi)}\right). \tag{19}
$$

Indeed apply $1-\cos(2x)\le4(1-\cos x)$ termwise to the Fejér sums, taking real parts, before taking their limit. For fixed $y$ let $k=y\,t^{-1/m}$ and take $t\to\infty$. The normalized function at that argument tends to $\exp(-c y^m)$, since $w(\pi)>0$. Divide the resulting inequality by $c y^m$ and let $y\to0$ to get $2^m\le4$. This gives $m=2$, proving Theorem 1.

### A local correlation prediction

There is a direct consequence in imaginary time. Uniformly for all integers $n$,
$$
 (-1)^n\langle A\Omega,U^n e^{-tH}A\Omega\rangle
 = \frac{e^{-t\Delta}}{\sqrt{4\pi c t}}\left[
 w(\pi)e^{-n^2/(4ct)}+O(t^{-1})\right] .\tag{20}
$$
This is an additive error inside the brackets. By the spectral theorem and compactness, outside a fixed small neighborhood of $\pi$ the heat density decays exponentially faster than $e^{-t\Delta}$. Inside it use the expansion above, with $w(\pi+k)=w(\pi)+O(k^2)$ by reality and evenness. After $k=y/\sqrt t$, replacing the scaled integrand by $w(\pi)e^{-cy^2}$ costs $O(t^{-1})$ in $L^1(dy)$. This follows from the bounds $C(y^2+y^4)e^{-c y^2/2}/t$ on the retained interval and the Gaussian tail on its complement. The oscillating factor has modulus one. Fourier transformation gives (20). In particular the local signal at $n=0$ has an inverse-square-root prefactor in addition to the gap exponential. Equivalently one can identify $c$ as a spreading coefficient for the nonnegative staggered correlations.

### A regular mass shell

By [Bachmann, Dybalski and Naaijkens](https://arxiv.org/abs/1412.2970), Definition 4.1, a mass shell requires nonzero joint spectral projection, a smooth dispersion on an open momentum domain and a nonzero Hessian almost everywhere. Isolation at each of its momenta is a condition on the full energy spectrum there. These properties now hold on a nonempty open interval near $\pi$.

Indeed the branch lies strictly below $2\Delta$ after restriction to a sufficiently small interval. Thus all sectors together have only finitely many analytic branches locally near this point. Even if a singlet shares the threshold, every other branch agrees identically or separates on a small open interval to one side of $\pi$, by analyticity. Choose a smaller interval with strictly positive second derivative by (3). The spectral projection is nonzero by positive weight integrated over that interval. This proves isolation and regularity. The remaining hypotheses at the start of §4 of the cited paper hold for a translation-invariant finite-range interaction in a gapped representation with simple vacuum. Hence their Theorem 4.13 gives incoming and outgoing wave operators on the symmetric Fock space of this spectral subspace. This application gives neither a nontrivial scattering amplitude nor asymptotic completeness.

### Even and odd circumferences

**Corollary 4.** For the lowest magnetic excitation $e_L$ on the ring there is a constant $a>0$ such that
$$
 e_L=\begin{cases}
 \Delta+O(e^{-aL}),& L\ \text{even},\\
 \Delta+c\pi^2/L^2+O(L^{-4}),& L\ \text{odd}.
 \end{cases}\tag{21}
$$
On even rings this is also the full first gap by Lemma 2. On odd rings (21) concerns the magnetic minimum only.

Indeed [*Isolated*, Theorem 1](https://phyous.github.io/math/#isolated) compares the spin-one cluster at each nearby grid momentum with the analytic branch, including multiplicities, up to exponential error. It applies since the gap is below the two-excitation threshold. Sampling the nearest grid point gives an upper bound approaching $\Delta$. Every minimizing magnetic point eventually belongs to this neighborhood and has spin one. Otherwise *Splice*, Theorem 1, gives a subsequential gap point at another momentum or of another positive spin, using boundedness of spin and compactness. Minimize the analytic branch on the nearby grid before adding the uniform exponential error. By (3) the branch is even and strictly increasing in the absolute displacement near the minimum. The least displacement is zero for even $L$ and $\pi/L$ for odd $L$. This gives (21).

## 7. Comparison and scope

The finite even-ring weight-one minimum being simple at momentum $\pi$ follows already from the Marshall basis and Perron–Frobenius. The identification of a magnetic excitation at the full even-ring gap uses the additional stable-symbol argument credited in §2. The local and thermodynamic conclusions require more. In particular, a coefficient in a positive finite-volume eigenvector need not have a visible limiting spectral weight merely by being positive at every length.

The physical picture is longstanding. [Rommer and Östlund, pp. 21–22 and Figure 3](https://arxiv.org/abs/cond-mat/9606213), report an infinite-size matrix product ansatz giving a low triplet at $\pi$, a trial gap $0.4094$, and a spin-wave velocity estimate. [Golinelli, Jolicoeur and Sørensen](https://arxiv.org/abs/cond-mat/9812296) study by numerical methods the possible loss of curvature and motion of the minimum when a biquadratic term is included. That change of interaction lies outside (1). [Binder and Barthel](https://arxiv.org/abs/2005.03643) compute dynamic structure factors across related spin-one chains. We claim no new numerical dispersion prediction. The point is to prove uniqueness of the magnetic minimum, strict curvature and visibility from the given microscopic and gap conditions.

The momentum-superposition approximation of [Haegeman et al., Theorem 1](https://arxiv.org/abs/1305.2176) assumes an isolated eigenvalue and probe overlap. Here we derive the low-energy statement for the infinite magnet, including a particular one-site probe, without an assumed infinite-volume residue. The gapped spin-system scattering theory of [Bachmann, Dybalski and Naaijkens](https://arxiv.org/abs/1412.2970) uses preexisting mass shells. Establishing the requisite shell near the threshold of (1) is the application here.

The proof has no quantitative lower bound on the momentum interval, the curvature or the residue. It does not give a magnon separated from all spectral weight throughout the Brillouin zone. We make no exclusion of a singlet at the gap. The possibility of such a degeneracy has no effect on the transverse single-spin response because that probe creates a pure spin-one vector.

### Finite checks

Run `uv run --python 3.12 check.py` and `python3 challenge.py`. The first uses a ternary product basis in standard spin coordinates and diagonalizes momentum sectors on spin-one rings of length four through twelve. As checks it tests the spin norm, eigenvalue and right-shift residuals, even-ring signs and the identification of the lowest magnetic energy. For example the nearest-neighbor model gives a first magnetic gap about $0.70446789$ at length eleven and $0.48419647$ at length twelve. The corresponding weights $L|\langle \psi_p,A\Omega_L\rangle|^2$ for normalized lowest states at the closest sampled momentum to $\pi$ on the left are about $4.28067$ and $6.49560$. The calculation also tests a ferromagnetic second-neighbor exchange $J_2=-1/4$ at length eight. These are floating-point examples, too small for reliable inference about the limits.

The second check uses integer matrices on open intervals of four spins of size one and three spins of size two. On each interval it deletes part of a directed hopping term from the heat generator in a nonorthogonal basis. After a common scalar shift it verifies the entrywise heat order coefficient by coefficient through degree ten. It also compares the direct Taylor expansion of the relative heat operator with the differential recurrence in which the common scalar cancels. The Lean file verifies the finite sign obstruction for weighted overlap products, the polynomial inequality for finite cosine sums used in (19), and the integer conclusion from $2^m\le4$. None of these checks verifies the thermodynamic-limit argument or the cited ring-gap theorem.
