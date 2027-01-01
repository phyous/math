## Abstract

Cut a spin-one Heisenberg antiferromagnet on a ring into arcs of lengths $k,m\ge66$. The two cuts are expected to produce a fourfold entanglement spectrum at large separation. We obtain an explicit finite-size version. One probability list with four identical symmetry blocks approximates the entire ordered squared Schmidt spectrum, with sum of absolute errors at most $e^{-0.074\min(k,m)}$. At $66+66$ sites this is less than $0.00757$. The result covers odd and even rings and arbitrary spin rotations on the closing bond. A half-turn about a coordinate axis gives exact pairs at equal cuts.

The input consists of two untwisted thermal purity inequalities, verified for this chain in a companion computer-assisted paper. We first prove a bound with rate $0.063$ from a smaller calculation, then use a second set of data in §10 to obtain the stated result. The proof works for a class of real transfer operators. We propagate the ground-state symmetry character from odd to even lengths using a temporal twist and a projected moment inequality. Reflecting a whole observable in a second copy gives a transfer bound independent of its Hilbert-space dimension. We also prove stability over an explicit ball of single-ion anisotropies, including terms that break all continuous spin rotations.

## 1. What is being bounded?

Let $S^a$ be the spin-one matrices with $S^z$ eigenvalues $-1,0,1$ and consecutive raising entries $\sqrt2$. In Cartesian coordinates $S^a=iG_a$ with $G_a v=e_a\times v$. Let $g\in SO(3)$. On sites $0,\ldots,L-1$ consider
$$
 H_L(g)=\sum_{j=0}^{L-2}\mathbf S_j\cdot\mathbf S_{j+1}
       +\sum_{a,c}g_{ca} S_{L-1}^a S_0^c .
 \tag{1}
$$
The exchange strength is one. The modified bond is the seam. A product of on-site rotations moves it to either cut between two complementary arcs without changing their Schmidt coefficients.

Write $P_a$ for rotation by $\pi$ about $a=x,y,z$ and $\Gamma=\{1,P_x,P_y,P_z\}$. This is the order-four group often called $D_2$. For $g\in\Gamma$, the Hamiltonian commutes with $h^{\otimes L}$ for every $h\in\Gamma$. A simple ground state transforms under a character, a homomorphism to $\{1,-1\}$. On either arc the reduced density matrix respects the four characters, specified by the signs for $P_x$ and $P_z$. We take its decreasing eigenvalue list in each block, without separately normalizing the blocks. These are squared Schmidt coefficients. Pad each list with zeros, keeping the four labels. Their total mass is one. For general $g$ use just the single decreasing list with zero padding.

For a Hamiltonian with any fixed on-site term, define
$$
 Z_L(b,g)=\operatorname{Tr} e^{-bH_L(g)},\quad Z_L(b)=Z_L(b,1),\qquad
 P(n,b)=\frac{Z_{2n}(b)}{Z_n(b)^2},\qquad
 T(L,b,g)=\frac{Z_L(2b,g)}{Z_L(b,g)^2}.
 \tag{2}
$$
Here $b>0$ is inverse temperature. For $g=1$ omit the last argument. A constant shift per site cancels from both ratios.

**Numerical input.** For the application to (1) we use
$$
 1-P(70,31.5)\le0.00520,\qquad 1-T(140,31.5)\le0.000133 .
 \tag{3}
$$
These are equations (10)–(11) in the companion study [*A lower bound of 0.266 for the spin-one Haldane gap from excited-state trials*, §§1–9](https://github.com/phyous/math/blob/main/studies/triplets/paper.md), whose proof uses integer computations of thermal and trial quantities. We do not need the gap value itself. A lower bound on the energy gap alone does not give (3). Here we give a full implication from (3) and a general criterion with no external numerical input.

**Theorem 1.** Under (3), for every $L\ge140$ the ground state of (1) is simple. There is one probability list $\Pi$ with four equal blocks, independent of $L,k,m,g$, such that for a cut $L=k+m$ with $s=\min(k,m)\ge70$,
$$
 \|\lambda_{L,k}(g)-\Pi\|_1\le e^{-0.063 s}.
 \tag{4}
$$
Here $\lambda_{L,k}(g)$ denotes the list on the $k$-site arc. Use the four labels for $g\in\Gamma$, including the untwisted case. For general $g$, merge and sort both lists. The limit of untwisted ground states on growing rings exists on local observables, and its $k$-site list is within $\tfrac12 e^{-0.063 k}$ of $\Pi$ for $k\ge70$.

With the seam $P_a$, the ground character is $+1$ on $P_a$ and $-1$ on the other two nonidentity elements. At equal cuts the sectors exchanged by that character agree exactly. For the untwisted Hamiltonian the ground character is trivial. A $2\pi$ turn of the seam gives Berry phase $\pi$ for every $L\ge140$.

**Theorem 2.** In (1) add the same traceless real symmetric matrix $V$ in Cartesian coordinates at every site. Assume
$$
 \|V\|_{\rm op}\le0.0014 .
 \tag{5}
$$
Use principal axes of $V$ and restrict $g$ to rotations preserving $V$. For every $L\ge140$ the ground state is simple with gap greater than $0.045$. Both character statements and exact pairing at equal cuts still hold. For each $V$ there is a list $\Pi_V$ as above with (4) valid for $s\ge560$ with exponent $0.012$ in place of $0.063$. The analogous infinite-chain estimate holds for $k\ge560$. This too uses only (3) from the companion calculation. The Berry statement here applies to loops within the preserved rotations induced by turning about a symmetry axis.

For example, $D(S^z)^2+E((S^x)^2-(S^y)^2)$ qualifies after subtracting its scalar part if
$$
 \max\{|D/3-E|,\ |D/3+E|,\ |2D/3|\}\le0.0014.
$$
Our range is a sufficient ball for general anisotropy. Much wider intervals have been reported for ordinary rings with $E=0$.

**Reading the estimate.** Total variation distance in (4) is at most half the displayed error. Each one of the four sector probabilities is within that amount of $1/4$. Any bounded statistic of the sector and the rank within the sector can be compared directly. For instance, at $s=70$ in Theorem 1 the largest squared Schmidt coefficient is at most $0.25608$, since the reference maximum is at most $1/4$. Hence the entanglement entropy is at least $-\log_2(0.25608)>1.96$ bits. The metric gives no uniform relative bound on tiny eigenvalues or on their logarithms.

## 2. A criterion with two finite inputs

The proof has two distinct ingredients. Symmetry determines which four lists must agree in the limit. A reflection estimate establishes the rate and makes it effective already for a finite arc comparable in size to the whole system.

Here is the more general formulation. Write a translation-invariant nearest-neighbor interaction in a real basis as
$$
 H=\sum_j B_j-\sum_{j,a}(A_a)_j(A_a)_{j+1}.
 \tag{6}
$$
Here $B=B^\mathsf{T}$ and the finite list of real matrices $A_a$ are each symmetric or skew-symmetric. A group $K$ acts by real orthogonal matrices $R_g$ on sites and $u_g$ on the label space. Assume $R_g B R_g^{-1}=B$ and $R_g A_a R_g^{-1}=\sum_c (u_g)_{ca} A_c$. Rotating site 0 by $R_g$ in the last interaction defines the seam. Assume $K$ contains a subgroup $\Gamma$ isomorphic to the one in §1. This description includes (1) with $A_a=G_a$ and the rotations of Theorem 2. It also allows other spin sizes.

Choose an even $N\ge4$ and $B_*>0,\kappa>0$ with
$$
 \kappa N\ge4.41,\qquad
 1-P(N,B_*)\le 0.45e^{-\kappa N},\qquad
 1-T(2N,B_*)\le0.30e^{-12\kappa N/7}.
 \tag{7}
$$
All traces here have ordinary periodic bonds.

**Theorem 3.** For (6) satisfying (7), every integer $L\ge2N$ and every seam $g\in K$ have simple ground energy with gap greater than $12\kappa N/(7B_*)$. For $g\in\Gamma$, the ratio
$$
 \chi(g)=\frac{\text{ground character at seam }g}
                  {\text{ground character at seam }1}
 \tag{8}
$$
is independent of $L$ on this entire range. If the four ratios exhaust the characters of $\Gamma$ at any one such length, then (4) holds with $\kappa$ in place of $0.063$ for $s\ge N$, including the infinite-limit assertion with factor $1/2$. At equal cuts the $\Gamma$-labeled lists for seam $g\in\Gamma$ are invariant under the permutation $c\mapsto c\chi(g)$.

For the gap alone no subgroup is needed. The argument for (8) applies verbatim to any finite subgroup of commuting involutions, with exhaustion understood relative to its character group. The numerical choice in (7) allows an uncomplicated common error bound. We make no optimality claim for it.

### Spatial and temporal twists

We recall the ordered-history construction of [OpenAI, Proposition 3.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf), including the on-site evolution as in [Tasaki, §3.1](https://arxiv.org/abs/2610.34330). At inverse temperature $b$ a history $x$ is an ordered list of times in $(0,b)$ with a color $a$ at each time, measured by Lebesgue measure on each simplex and counting measure on colors. The empty history has mass one. Merge two histories $x,y$ to get a list $(t_j,a_j)$ in increasing time. Ties can be discarded as a null set. Write
$$
 D(x,y)=e^{-(b-t_m)B}A_{a_m}e^{-(t_m-t_{m-1})B}
       \cdots A_{a_1}e^{-t_1 B},
$$
using $e^{-bB}$ on the empty list. In particular $D(x,y)=D(y,x)$. Let $C$ be the integral operator on histories with kernel $\operatorname{Tr}D(x,y)$. For $h\in\Gamma$ let $Y_h$ have kernel $\operatorname{Tr}(R_hD(x,y))$. These operators are real symmetric Hilbert–Schmidt. Indeed, a product with $m$ letters has norm at most $e^{b\|B\|}\max(1,\max_a\|A_a\|)^m$ and the squared bound is integrable by the exponential series.

Let $U_g$ act on each $j$-color fiber by $u_g^{\otimes j}$. Then $U_g$ commutes with $C$ for $g\in K$ and with $Y_h$ for $g,h\in\Gamma$. On each ring of length $L\ge4$,
$$
 \begin{aligned}
 Z_L(b,g)&=\operatorname{Tr}(C^L U_g),\\
 \operatorname{Tr}\big(R_h^{\otimes L} e^{-bH_L(g)}\big)
   &=\operatorname{Tr}(Y_h^L U_g),\qquad g,h\in\Gamma .
 \end{aligned}
 \tag{9}
$$
To see this, expand the exponential in bond events, propagating under $\sum B_j$ between events. The minus sign of the interaction in (6) cancels the sign in the expansion. Grouping the ordered integrals by bond histories gives $D$ at each site and the rotation $u_g$ for each seam event. The orientation of the cycle can be chosen to give the displayed convention. A temporal insertion replaces the site trace by the trace with $R_h$ on its left. The exponential bounds justify regrouping absolutely, and the trace identity for products of two Hilbert–Schmidt kernels justifies the cycle integral. Covariance of the letters under $R_g$ proves commutation by multilinearity.

If $C$ has a simple eigenvalue $\Lambda$ strictly largest in modulus, that eigenvalue is positive. Otherwise large untwisted odd powers would have negative trace. Each $U_g$ fixes its eigenvector, since it acts on this real line by a sign and the negative sign would eventually contradict positivity of the twisted trace. This argument works even when the symmetry group is disconnected.

## 3. Two scales for each ring

We give the quantitative details to specify exactly what the imported data must establish. For a probability list of purity $1-d$, its largest entry $w_0$ is at least $1-d$. Since $2w_0(1-w_0)\le d$, the ratio of the remaining mass to this entry is at most
$$
 r(d)=\frac{d}{2(1-d)^2}.
$$
The purity defect after squaring and renormalizing is at most
$$
 f(d)=\frac{d^2}{2(1-d)^2},
$$
by bounding $\sum_{i<j} w_i^2w_j^2$ by $(\sum_{i<j}w_i w_j)^2$. At even $n$, $P(n,b)$ is the purity of the normalized $n$th powers of eigenvalues of $C$ by (9). The ratio $T$ is always a physical Gibbs purity.

Take $n=N2^j$, $b=B_*2^j$ and $z=e^{-\kappa n}$, $w=z^{12/7}$. If $p,q$ bound $1-P(n,b)$ and $1-T(2n,b)$ from above, respective bounds for $2n,2b$ are
$$
 p'=f(1-(1-p)^2(1-q)),\qquad
 q'=f(1-(1-q)^2(1-p')).
 \tag{10}
$$
This is the coupled update of OpenAI, §4. Indeed
$P(n,2b)=P(n,b)^2T(2n,b)/T(n,b)^2$
and
$T(4n,b)=T(2n,b)^2P(2n,2b)/P(2n,b)^2$.
Drop the denominators, then square spatially at $2b$ in the first formula and physically at $4n$ in the second.

By (7), uniformly over $j$,
$$
 p\le0.45z,\qquad q\le0.30w,\qquad
 p'\le0.43 z^2,\qquad q'\le0.30w^2.
 \tag{11}
$$
In fact $z<0.0122$, $w<0.000521$, $z^{5/7}<0.043$, $z^{2/7}<0.284$. Thus $2p+q\le0.913z$ and then $2q+p'\le0.723w$. Substitution into $f$ gives (11).

For the rest of this section let $C$ be at inverse temperature $2b$. Write $\Lambda$ for its largest eigenvalue in modulus, positive and simple by $p'<1/2$ and (9). Write $Q$ for the rank-one eigenprojection. The sum of the other absolute $2n$th powers divided by $\Lambda^{2n}$ is bounded by $r(p')\le0.2152 z^2$. Hence for integers $t\ge n$, by monotonicity of sequence norms,
$$
 \big\|(C/\Lambda)^t-Q\big\|_{\rm HS}
 \le (0.2152 z^2)^{t/(2n)} \le0.464 e^{-\kappa t}.
 \tag{12}
$$
For any integer $L\ge2n$ this gives
$$
 \left|Z_L(2b,g)/\Lambda^L-1\right|\le
 (0.2152 z^2)^{L/(2n)}\le0.2152 e^{-\kappa L}.
 \tag{13}
$$
Here we used the absolute sum for power $L$, and orthogonality and commutation for the twist.

At physical inverse temperature $b$, write $\alpha=L/(2n)\ge1$. The absolute power bound at $b$ gives $Z_L(b,g)\le Z_{2n}(b)^\alpha$. At $2b$, separating the leading power gives
$Z_L(2b,g)\ge Z_{2n}(2b)^\alpha[(1-p')^\alpha-(p')^\alpha]$.
Thus, as in the companion study's twisted interpolation,
$$
 T(L,b,g)\ge(1-q)^\alpha[(1-p')^\alpha-(p')^\alpha]\ge1-h,\qquad
 h=\alpha q+(\alpha+1)p'.
 \tag{14}
$$
For $\alpha\le2$, $h\le0.967w$. The top normalized thermal weight is at least $1-h>1/2$, forcing simplicity, and every other weight divided by it is at most $r(h)<w$. This gives the asserted gap. The intervals $[2n,4n]$ cover every length from $2N$ on.

We need longer intervals for comparison. For $\alpha\le6$ we have $h\le2.655w<0.0014$. Denote the normalized Gibbs density at $2b$ by $\rho_{L,2b,g}$ and the rank-one ground projection by $\rho_{L,g}$. Squaring the physical weights bounds the new total relative excited weight by $r(h)^2$. Throughout, trace norm has no factor $1/2$. Thus
$$
 \|\rho_{L,2b,g}-\rho_{L,g}\|_1\le 2r(h)^2\le a_\alpha z^2,\qquad
 a_\alpha=
 \begin{cases}
 0.002 & 1\le\alpha\le3,\\
 0.0033 & 3<\alpha\le4,\\
 0.007 & 4<\alpha\le6 .
 \end{cases}
 \tag{15}
$$
Indeed $h/w\le0.30\alpha+0.43(\alpha+1)\cdot0.284$ and $w^2/z^2=z^{10/7}\le0.043^2$.

## 4. A finite test for the seam charge

Fix $g,h_0\in\Gamma$. At the shared inverse temperature $2b$ consider
$$
 W_l=\operatorname{Tr}(Y_{h_0}^l),\qquad V_l=\operatorname{Tr}(Y_{h_0}^l U_g)
$$
for integer $2n\le l\le4n$. In (9) these are the two thermal traces with the same temporal insertion. By (13) and (15), both, after division by $\Lambda^l$, have magnitudes between $u=0.99$ and $v=1.01$. Their signs are the corresponding ground characters evaluated at $h_0$. For even $l$, $W_l>0$ since $Y_{h_0}$ is real symmetric.

Take an odd $j$ in the interval and let $\sigma$ be the sign of $V_j/W_j$. Then
$$
 B_l=\frac{W_l+\sigma V_l}{2}
     =\operatorname{Tr}\left(Y_{h_0}^l\frac{I+\sigma U_g}{2}\right)
$$
is a moment on an orthogonally projected subspace. In particular $B_l\ge0$ for even $l$ and
$$
 B_j^2\le B_{j-1}B_{j+1}
 \tag{16}
$$
by Cauchy–Schwarz on the eigenvalues to powers $(j-1)/2,(j+1)/2$. We have $|B_j|\ge u\Lambda^j$. If the sign ratio disagreed at one even neighbor $l$, then $B_l\le(v-u)\Lambda^l/2$. The other neighbor has $B_{2j-l}\le v\Lambda^{2j-l}$. This would imply $u^2\le v(v-u)/2$, impossible whenever $u>v/2$. Both neighbors therefore have the same ratio sign as $j$. This proves (8) on the interval and then on their union, since adjacent dyadic intervals meet at an even length. The argument does not require positivity of the odd powers or control of the eigenvalues of $Y_{h_0}$.

For (1), the untwisted simple ground state is invariant by $SO(3)$ since the group has no nontrivial one-dimensional representations. At seam $P_z$ the ground vector has weight zero under uniform rotations about $z$, since $P_x$ reverses that weight and preserves its eigenline. Thus $P_z$ has charge $+1$.

At odd $L$, rotate every odd-numbered site by $P_z$. In the weight basis all ordinary transverse exchange terms now have negative sign, and the closing term already has negative sign because neither endpoint changed. Taking coordinatewise absolute values cannot raise the energy of this real matrix with nonpositive off-diagonal entries. Choose a nonnegative ground vector. On one site $P_x=e^{-i\pi S^x}$ is minus the permutation reversing the three weights. It commutes with the sublattice rotation, so $P_x^{\otimes L}$ has eigenvalue $(-1)^L=-1$ on this line. The same is true of $P_y$ by multiplication. This input from one odd length suffices by (16). Cyclic relabeling of axes exhausts the characters. More generally, for isotropic integer spin $S$ satisfying (7), $P_x$ is $(-1)^S$ times reversal, by writing the spin as the symmetric power of $2S$ spin halves. Thus (8) distinguishes the even and odd spin cases in any such application.

For an even ring cut into equal arcs and seam $g\in\Gamma$ on one cut, reflection through both cuts preserves the Hamiltonian since $g=g^{-1}$. Reflection identifies the two reduced spectra within each character. On the other hand, a pure state of character $\chi$ has amplitudes only between sector $c$ on the first arc and sector $c\chi$ on the second arc, by the character multiplication rule. The nonzero spectra of those two blocks agree by Schmidt decomposition. As the untwisted even charge is trivial, this proves the equal-cut conclusion of Theorem 3. Moving a $\Gamma$ seam by products of $\Gamma$ rotations preserves the labels.

## 5. A bound for an entire arc

Let $O$ be an arbitrary operator on $\ell$ consecutive sites, $\|O\|_{\rm op}\le1$. For this section $D,C,\Lambda,Q$ are all at inverse temperature $2b$. Use [Tasaki's insertion kernel (3.11)](https://arxiv.org/abs/2610.34330)
$$
 F_O(x_0,x_\ell)=\int \operatorname{Tr}\left[
 O\bigotimes_{j=1}^{\ell}D(x_{j-1},x_j)\right]
 \prod_{j=1}^{\ell-1}d\mu(x_j).
 \tag{17}
$$
Here $\mu$ is the history measure. We also use $F_O$ for the resulting Hilbert–Schmidt operator. We require an estimate uniform over operators entangling all $\ell$ sites.

**Reflection bound.** For $\ell\ge2$,
$$
 \|F_O\|_{\rm HS}^2\le Z_{2\ell}(2b).
 \tag{18}
$$
To prove this, let $\mathcal R$ reverse the order of $\ell$ sites in the tensor product. The adjoint kernel is exactly $F_{\mathcal R\overline O\mathcal R^{-1}}$, since the words $D$ are real and exchanging the two histories does not reverse the chronological order within a word. Multiply the two kernels and take the trace. The result by (9)'s expansion is the physical trace on a $2\ell$-site untwisted ring at $2b$ with insertion $O\otimes\mathcal R\overline O\mathcal R^{-1}$. The operator norm of this insertion is at most one, which proves (18). In particular, an entrywise bound with a cost exponential in $\ell b$ is unnecessary.

Define the state $\omega_n(O)=\operatorname{Tr}(F_O Q)/\Lambda^\ell$. It is the limit of the periodic Gibbs expectations at this fixed temperature as ring length tends to infinity, by (12) with the complementary arc growing. This proves positivity, normalization and consistency under padding by identity sites. The state is invariant under translations and $K$.

Place the seam on the cut just after this arc. For a ring of length $L=\ell+m$,
$$
 \operatorname{Tr}(\rho_{L,2b,g} O)=
 \frac{\operatorname{Tr}(F_O U_g C^m)}{Z_L(2b,g)}.
 \tag{19}
$$
We have suppressed tensoring $O$ with the identity. With the opposite convention for ordering the ring, the seam in this formula is $U_{g^{-1}}$ and all subsequent bounds agree. In particular one may start with either arc by a cyclic relabeling and a rotation of one whole arc. As $\omega_n$ is invariant, this preserves the bounds for each marginal.

For $\ell,m\ge n$ let $z_t=e^{-\kappa t}$, so $z_n=z$. Put $\alpha=L/(2n)$. Equations (12)–(13) and (18) bound the absolute difference of (19) and $\omega_n(O)$ by
$$
 \frac{\sqrt{1+0.2152 z_\ell^2}\,0.464 z_m+0.2152 z_{\ell+m}}
      {1-0.2152 z_{\ell+m}}
 \le 0.467 z_m .
 \tag{20}
$$
Indeed, subtract $Q$ from $(C/\Lambda)^m$ and use Hilbert–Schmidt Cauchy–Schwarz for the numerator error. Moving the denominator contributes the second term on top, since $|\omega_n(O)|\le1$.

Write $[t]$ for restriction to a $t$-site interval, identifying its state with its density matrix. Taking the supremum over $O$ and using (15) yields the central comparison
$$
 \|\rho_{L,g}[\ell]-\omega_n[\ell]\|_1
 \le 0.467 z_m+a_\alpha z_n^2,\qquad
 \ell,m\ge n,\quad \ell+m=L\le12n .
 \tag{21}
$$

## 6. Growing arcs and the four equal blocks

Take $k\ge N$ and choose $n=N2^j$ with $n\le k<2n$. Compare $\omega_n$ to $\omega_{2n}$ on $2k$ sites. Use the **same ground state** on an untwisted ring of length $6k$ between them. In (21) the complement has size $4k$ and the two values of $\alpha$ are less than $6$ and $3$. Hence
$$
 \|\omega_n[2k]-\omega_{2n}[2k]\|_1
 \le 0.934 z_k^4+0.007z_k+0.002z_k^2
 \le 0.0071z_k.
$$
Now double $k,n$ repeatedly and restrict to the original block. Restriction contracts trace distance. As $\sum_{j\ge0}z_k^{2^j}\le z_k/(1-z_k)$, the states $\omega_n$ converge on all finite intervals to a common state $\omega$ with
$$
 \|\omega_n[2k]-\omega[2k]\|_1\le0.0073z_k .
 \tag{22}
$$
Indeed the dyadic temperatures form one sequence and every fixed finite interval fits into the compared blocks eventually.

For any $L\ge2k$, choose $k'=2^r k$ with $2k'\le L<4k'$, and $n'=2^r n$. Apply (21) to the $k'$-site arc and (22) at $k',n'$. Here $\alpha<4$ and $m\ge k'$. Restrict to the original $k$ sites to obtain
$$
 \|\rho_{L,g}[k]-\omega[k]\|_1
 \le (0.467+0.0033+0.0073)z_{k'}<0.48z_{k'}.
 \tag{23}
$$
The seam lies outside the arc or on its boundary. If it initially lies inside the arc, (23) compares the marginal after the seam has been moved out by on-site rotations. These rotations preserve the eigenvalues and, for $g\in\Gamma$, the sector labels. In particular the right side tends to zero for fixed $k$ as $L$ grows. Shorter fixed intervals are covered by restriction. This identifies $\omega$ as the local limit and gives translation and $K$ invariance.

Let $p_k$ be the ordered, padded lists of $\omega[k]$ in the four character blocks. The sum of absolute differences of ordered Hermitian eigenvalues is bounded by the trace norm of the difference. This is the trace-norm case of the eigenvalue perturbation inequality. One proof is to separate the difference into positive and negative parts and compare both matrices to the common larger matrix obtained by adding the respective parts. Min–max gives the ordering and each sum of increases equals the corresponding trace. Apply this within blocks and sum.

For any character $\chi$ write $S_\chi$ for the permutation $c\mapsto c\chi$. On a ring of length $3k$, take a seam from $\Gamma$ giving total ground character $\chi$. Every choice of $\chi$ is available, by (8) and exhaustion, even if the untwisted character on this ring is nontrivial. The two finite lists on arcs of sizes $k,2k$ are related exactly by $S_\chi$. Use (21) with the same $n$ for both arcs and then (22), with $\alpha<3$. This gives

$$
 \|p_k-S_\chi p_{2k}\|_1
 \le 0.467(z_k+z_k^2)+2(0.002+0.0073)z_k
 <0.492 z_k .
 \tag{24}
$$
First take the trivial character and double repeatedly. The list has a limit in $\ell^1$ along these doublings, with total error at most
$0.492 z_k/(1-z_k)<0.5 z_k$. The limit is independent of the starting length. For $k\le k''\le2k$, use length $k+k''$ and trivial total character instead of $3k$. Both arcs are covered by (22), their complements have length at least $k$, and the right side is now at most $(0.934+0.0186)z_k$. Doubling both lengths shows equality of the two limits. This covers arbitrary starting lengths by first doubling the smaller until the ratio is at most two.

Call the limit $\Pi$. It has total mass one. Taking the same limit in (24) for every $\chi$ gives $S_\chi\Pi=\Pi$, proving equality of the four blocks. By (23) on the shorter arc, the finite list differs from $\Pi$ by less than $(0.48+0.50)z_s$. The longer arc only permutes the labels for $g\in\Gamma$. For a general seam, use the eigenvalue comparison without blocks in (23). Sorting after merging does not increase $\ell^1$ distance, as is seen by uncrossing any two mismatched values or by the same comparison on diagonal matrices. This proves Theorem 3.

Only the two inequalities (3) are needed to apply (7) at $N=70$, $B_*=31.5$, $\kappa=0.063$ for (1). The character computation of §4 therefore gives (4).

## 7. Finite orientation signs and the Berry phase

Here first take (1) without anisotropy. Let $\mathcal I$ reverse the order of the sites, exchanging the endpoints of the seam. Along the path $g=R_z(\theta)$, $0\le\theta\le\pi$, both $\mathcal I$ and $P_x^{\otimes L}$ invert the seam. Their product preserves it, with constant ground eigenvalue by simplicity. At $0$ and $\pi$ the individual signs are defined. The change of sign of $P_x^{\otimes L}$ proved in §4 forces opposite inversion parities.

For even $L$ the untwisted inversion parity is positive. Apply the sublattice gauge of §4 at seam $1$, giving a nonnegative ground vector. Inversion exchanges sublattices, so the conjugated inversion only acquires a uniform $P_z$ which fixes this vector. The positive parity follows because inversion itself is a permutation. At odd $L$ apply the same reasoning at seam $P_z$, where the sublattices are preserved. Thus the inversion signs in order at $0,\pi$ are $(+,-)$ for even $L$ and $(-,+)$ for odd $L$. At equal cuts, the negative sign means that in reflected bases the coefficient matrix is skew-symmetric. Its paired singular values give the degeneracy mechanism described in [Miyakoshi, Nishimoto and Ohta, §IV.C, (33)–(38)](https://arxiv.org/abs/1612.04686). The character comparison also identifies the paired sectors.

Along a $2\pi$ twist loop choose a real normalized continuous ground vector $v(\theta)$ on $[0,\pi]$ in Cartesian coordinates. It can be taken smooth because the matrices are real symmetric and the eigenvalue stays simple. Extend by
$$
 v(2\pi-\theta)=-P_x^{\otimes L}v(\theta),\qquad 0\le\theta\le\pi.
$$
This matches at $\pi$ by the ground character and gives $v(2\pi)=-v(0)$. A real normalized vector has zero Berry connection on each piece, so the Berry phase is $\pi$ modulo $2\pi$. The real ground line over $SO(3)$ is therefore nontrivial. The local Berry phase as an indicator of valence bonds was introduced by [Hatsugai](https://arxiv.org/abs/cond-mat/0607024). See [Hirano, Katsura and Hatsugai, §§II–III, Fig. 1(a)](https://arxiv.org/abs/0710.4198) for numerical results on the spin-one ring.

## 8. Stability under single-ion anisotropy

We derive a perturbation rule that preserves both inputs using a single scale. It also works for (6) whenever the unperturbed periodic Gibbs states have zero expectation of the one-site perturbation at all temperatures and even lengths. Here this follows by rotation invariance and tracelessness. Write $a=\|V\|_{\rm op}$. At the scale $n,b$ of (3) use the original upper bounds $p=0.00520$ and $q=0.000133$, and set
$$
 s_0=r(p),\qquad t_0=r(q).
$$
These bound, respectively, the relative spatial and physical tails of §3, at $(n,b)$ and $(2n,b)$.

### Spatial tail

Let $C,C_V$ be the untwisted spatial operators at $b$, with on-site terms $B,B+V$. For even $n$ their difference satisfies a Schatten norm estimate
$$
 \|C_V-C\|_{\mathcal S_n}\le(e^{ba}-1)Z_n(b)^{1/n}.
 \tag{25}
$$
In fact the $n$th power on the left is $\operatorname{Tr}(C_V-C)^n$. Expand this expression as a sum over subsets of the sites of the $n$-ring. Each product trace is the physical partition function with the perturbation present just on that subset, by the same history expansion as (9). The alternating sum selects exactly those terms in the Duhamel series around the unperturbed Hamiltonian that insert $V$ at least once at **every** site. Indeed a term supported on a proper subset has opposite coefficients with and without any one unused site. For a term with $j$ insertions the physical trace is bounded in modulus by $a^j Z_n(b)$. Apply Schatten Hölder with exponent infinity on the insertions and exponent $b/t$ on each $e^{-tH_n(1)}$ in the product, where the intervals $t$ sum to $b$. For given positive site counts $j_i$ the sum of the time simplex volumes is $\prod_i b^{j_i}/j_i!$. Summing the absolute bounds gives $(e^{ba}-1)^n Z_n(b)$, proving (25).

Write $\Lambda_0=\|C\|_{\rm op}$. Convexity of the physical partition function in a common coupling $u$ multiplying $V$, with derivative zero at $u=0$, shows that the perturbed partition function is at least the unperturbed one on every even ring. Taking even roots along growing lengths proves $\|C_V\|_{\rm op}\ge\Lambda_0$.

The relative sum of the $n$th powers of singular values of $C_V$ after the first, divided by the first to power $n$, is thus at most $s$ where
$$
 s^{1/n}=s_0^{1/n}+(e^{ba}-1)(1+s_0)^{1/n}.
 \tag{26}
$$
Indeed, let $D$ be the leading rank-one part of $C$. The singular values of $C_V$ after the first are termwise bounded by the singular values of $C_V-D$ by min–max. Use $\|C-D\|_{\mathcal S_n}\le\Lambda_0 s_0^{1/n}$, (25) and the triangle inequality. Consequently the new spatial purity defect at $n,b$ is at most $1-(1+s)^{-2}$.

### Physical tail

On the $2n$-ring set $H=H_{2n}(1)$ before the perturbation, $W=\sum_i V_i$ and let $Q_0$ project away from the original simple ground level. Its original ground energy is a trial upper bound on the perturbed ground energy by zero mean. Compress to $Q_0$ and let $H',W'$ be the compressions of $H,W$. The perturbed excited levels, after deleting the first level, are bounded below termwise by the levels of $H'+W'$ in increasing order, by interlacing. Thus their total Gibbs weight before normalization is at most
$$
 \operatorname{Tr}e^{-b(H'+W')}
 \le\operatorname{Tr}(e^{-bH'}e^{-bW'})
 \le\cosh(2nba)\operatorname{Tr}e^{-bH'}.
 \tag{27}
$$

The first inequality between traces is Golden–Thompson. For the second, use the chord majorant of $e^{-bx}$ on $[-2na,2na]$, whose linear term contributes zero since $\operatorname{Tr}(e^{-bH'}W')=0$. This follows by subtracting the original ground contribution from the full Gibbs trace with one insertion. At $a=0$ the assertion is immediate. Thus $t=t_0\cosh(2nba)$ bounds the new relative physical tail, and $1-(1+t)^{-2}$ bounds its purity defect.

### Returning to the criterion

For $n=70,b=31.5,a\le0.0014$ the bounds give $s<0.07520$, $t<0.01597$. We may restart (10) with $p=0.135,q=0.032$. For each of the first three steps we use $h=2q+3p'$ in (14). If $h<1/2$, the ratio of every excited weight to the largest weight is at most
$$
 R(h)=\frac{h}{1-h+\sqrt{1-2h}},
 \tag{28}
$$
because the leading weight exceeds $1/2$ and satisfies $2w_0(1-w_0)\le h$. Thus the gap is at least $-\log R(h)/b$ throughout that doubling window.

| $n$ | $b$ | upper bound on $h$ | gap exceeds |
|---:|---:|---:|---:|
| 70 | 31.5 | 0.28138 | 0.0504 |
| 140 | 63 | 0.06897 | 0.0522 |
| 280 | 126 | 0.003102 | 0.0513 |

After these steps $p<0.000525,q<0.00000212$. These imply (7) with $N=560,B_*=252,\kappa=0.012$, giving gap greater than $0.045$ at all lengths from 1120 onward. The lower bounds on the gap apply along $uV$ for $0\le u\le1$ at every fixed seam preserving $V$. All four ground characters persist by continuity in $u$, as do the two inversion signs at seams $1,P_z$ and the Berry argument about an axis of continuous rotational symmetry. The equal-cut pairing follows as at the end of §4. Theorem 3 now gives the estimates on the reduced spectra, completing Theorem 2.

## 9. A local twist on a finite ring

Here take the isotropic model and (3). The seam character also controls a local measurement on the untwisted state. A slowly varying spin rotation has been used for this purpose since [Nakamura and Todo](https://arxiv.org/abs/cond-mat/0112377). Prior rigorous results include the finite even-ring comparison in [Huang et al., Appendix K, Theorem 8](https://arxiv.org/abs/2106.12627) and the explicit infinite-chain index estimate in [Tasaki, Theorem 2.2](https://arxiv.org/abs/2609.34119). We give a direct finite bound with the sign fixed using the **half** rotation and the charge of a different Hamiltonian.

For $L\ge140$ let $\Psi$ be a normalized ground vector of $H_L(1)$. Choose real angles $\theta_0,\ldots,\theta_L$ with $\theta_L-\theta_0=2\pi w$, $w$ an integer. Set $d_j=\theta_{j+1}-\theta_j$ and put
$$
 W=\prod_{j=0}^{L-1} e^{-i\theta_j S_j^z/2},\qquad
 U=W^2,\qquad X=P_x^{\otimes L}.
$$
Then
$$
 1-(-1)^w\langle\Psi,U\Psi\rangle
 \le\frac{\tfrac14\sum_j d_j^2+0.00058/L}{0.24}.
 \tag{29}
$$
In particular for a $2\pi$ twist uniformly spread over $m$ consecutive bonds, with all other increments zero, one has
$$
 \langle\Psi,U\Psi\rangle\le-1+41.13/m .
$$
The sign is negative for $m\ge42$ and the expectation is below $-1/2$ for $m\ge83$, irrespective of the remaining ring length.

To prove (29), let $P=P_z^w$ and write $E_P,E_1$ for the seam and untwisted ground energies. The Hamiltonian $\widetilde H=W H_L(P) W^{-1}$ rotates each bond by $d_j/2$, including the seam since $R_z(\pi w)=P$. On $\Psi$, the sine terms vanish and the transverse exchange on each bond has expectation $2E_1/(3L)$ by rotation and translation symmetry. This is at least $-1$. Indeed on three spins the sum of the two bonds has minimum $-3$, by coupling the middle spin to total outer spin $0,1,2$. Sum on all translates and divide by two. Consequently
$$
 \langle\Psi,\widetilde H\Psi\rangle-E_P
 \le E_1-E_P+\sum_j(1-\cos(d_j/2))
 \le E_1-E_P+\tfrac18\sum_j d_j^2.
$$
The Hermitian involution $WXW^{-1}=UX$ has sign $(-1)^w$ on the ground line of $\widetilde H$ by §4. Since $X\Psi=\Psi$, its expectation on $\Psi$ is $\langle\Psi,U\Psi\rangle$, necessarily real. The probability of the opposite sign is at most the weight outside that ground line. Theorem 3 gives gap greater than $0.24$, so this weight is bounded above by the last energy excess divided by $0.24$.

To bound $E_1-E_P$, choose $n$ as in §3 with $2n\le L\le4n$. At inverse temperature $2b$, (13) bounds each partition function relative to $\Lambda^L$ within $0.2152 z^2$. By (15) the total relative excited weight at this temperature for each seam is at most $r(h)^2\le0.001z^2$. Taking logarithms,
$$
 2L|E_1-E_P|\le
 \frac Lb\left(\frac{2\cdot0.2152}{1-0.2152z^2}+0.002\right)z^2<0.00058,
$$
using $L/b\le280/31.5$ and $z<0.0122$. This proves (29). Taking $\theta_0=0$ with the ramp starting there and passing to the local limit also gives the same upper bound $-1+41.13/m$ on $\omega(U)$ for that ramp, whose support is finite. The sign of the infinite twist index in this model was already obtained in [Tasaki, Corollary 2.5](https://arxiv.org/abs/2609.34119).

## 10. A stronger numerical input

For separate reproduction, [the companion paper, §10.A–C](https://github.com/phyous/math/blob/main/studies/triplets/paper.md) gives an alternative to (3). This second calculation uses additional variational trials, including excitations on a 34-site ring with a half-turn seam. Its two inputs are
$$
 1-P(66,33.6)\le0.00338,\qquad 1-T(132,33.6)\le0.0000501 .
 \tag{30}
$$
By (7) with $N=66,B_*=33.6,\kappa=0.074$, the isotropic conclusions of Theorem 1 hold for $L\ge132$, $s\ge66$ with exponent $0.074$. At the shortest such separation the error is below $0.00757$ and the entropy exceeds $1.978$ bits. The common limiting list is the same by uniqueness of limits.

The same estimates of §8 give two further sets of parameters for Theorem 2, both starting at $L=132$. The first column bounds the operator norm after scalar subtraction.

| $a$ | restart $p$ | restart $q$ | $N$ | $\kappa$ | gap exceeds |
|---:|---:|---:|---:|---:|---:|
| 0.0014 | 0.096 | 0.013 | 264 | 0.0206 | 0.069 |
| 0.00155 | 0.134 | 0.024 | 528 | 0.0135 | 0.045 |

Indeed (26)–(27) give $s<0.05158,t<0.00623$ and $s<0.07428,t<0.01212$, respectively. Use (10) from the restart values at $66,33.6$. In the first row the two values of $h$ are below $0.11225$ and $0.00897$, and then $p<0.001910,q<0.00001334$. In the second row the three bounds on $h$ are $0.24916,0.05313,0.001828$, and then $p<0.000335,q<0.000000673$. Use (28) on those windows and (7) at $N,B_*=33.6N/66$ from then on. The proof of signs and pairing goes through identically. Neither the short-ring periodic result of the companion §11 nor its sharper spectral-gap propagation is required.

### A 35-bond test of the sign

For the ordinary isotropic ground state with $L\ge132$, distribute the $2\pi$ twist over $m\le L$ consecutive bonds as in §9. Using the stronger input, we get
$$
 \langle\Psi,U\Psi\rangle \le -1+34.70/m .
$$
This is strictly negative at $m\ge35$ and below $-1/2$ at $m\ge70$.

In fact the proof of (29) now has $z<0.00757$ and $L/b\le264/33.6$, giving $2L|E_1-E_P|<0.00020$. For the energy density, let $\widehat Z_L$ denote the ordinary partition function with the shift $a=700741/500000$ per site as in the companion paper. Its §10 gives $\widehat Z_{132}(10.5)\le1.216702$. Bounding absolute spatial powers by the even moment of order 132 yields
$$
 e^{-10.5(E_1+aL)}\le\widehat Z_L(10.5)
 \le1.216702^{L/132}.
$$
Since $\log x\le x-1$, we obtain $E_1/L>-1.402$, giving transverse expectation at least $-0.935$. Theorem 7 of the companion paper permits the gap $0.266$ also at the half-turn. Inserting these bounds into the argument for (29) proves the assertion, since $(0.935\pi^2+0.00020)/0.266<34.70$. This is a sufficient length. We do not know the smallest one.

## 11. Relation to previous work

**Why four?** The fourfold pattern and the symmetry interpretation have substantial precedent. [Azses and Sela, §§II–IV and Appendix D](https://arxiv.org/abs/2008.09332) show equidecomposition of entanglement spectra for nontrivial fixed-point wave functions, including the order-four example. [Gong, Kura, Sato and Ueda, §IV, Lemma 5](https://arxiv.org/abs/1904.12464) derive fourfold degeneracy in the limit of long segments in a symmetry-protected injective matrix product state and study finite-size corrections. The Haldane and AKLT chains are expected to be in the same phase. [Xu, December 29, 2026](https://doi.org/10.5281/zenodo.25748800) reports an explicit uniformly gapped symmetric path on even rings of at least 128 sites and equality of rotation, time-reversal and reflection indices. We checked that record's abstract only.

**Qualitative exponential convergence also follows by combining prior results.** For (1), [Teufel, Corollaries 2.3–2.4, (7)–(8)](https://arxiv.org/abs/2612.37712) gives exponential agreement of a ring marginal with the unique gapped infinite state, with arbitrary distant boundary terms. Put the seam in the middle of the complementary arc and sum the exponential tail from each end. This estimate is uniform in the observed arc length. For the infinite state, [De Roeck, Fraas and de O. Carvalho, Theorem 4.6 and §5.1, (32)](https://arxiv.org/abs/2511.14699) give exponentially small norm distance on two rays separated by a long interval from the product of their marginals. In the split representation this is trace norm, and the spectrum on the intervening interval is the spectrum on the two rays by purity. Hence even the limiting list, without symmetry labels, can be identified with the decreasing rearrangement of the product of the two half-chain lists.

For the labels one uses the index $-1$ in [Tasaki, (2.7)–(2.9), Corollary 2.5](https://arxiv.org/abs/2609.34119) and Teufel's identification of the unique bulk state. The two generators on each ray are implemented by anticommuting unitaries. Rephase them to square to one. The products across both rays are then commuting involutions and label the complementary Schmidt spaces up to an overall character. Indeed the paired implementers act on the same ray algebras as the bulk symmetry after stripping off the finite interval, so they agree up to phases by irreducibility. Conjugating on just one ray by either generator commutes with the product density and flips precisely the other generator's sign.

Thus all four labels have the same product list, and trace-norm comparison again applies within the blocks. This route explains why the useful target here is a **numerical** error on a specified finite ring. It gives no ready value for (4). The finite criterion also avoids invoking purity or uniqueness of an infinite state as an input.

**Which transfer steps are new here?** Ordered histories, spatial purity and doubling are from the OpenAI paper linked in §2. The companion trial paper supplies the finite purity calculations. For qualitative convergence of twisted gaps see [Goel, §1.2 and Theorem 3.1](https://hexagonmath.org/pdf/2612.05411). Projected temporal traces and sums over twists enter [Grover, §IV.A, (16)–(18)](https://arxiv.org/abs/2611.07400) for nearly degenerate levels. We use a projected moment across three adjacent lengths to transport the **ratio of characters** in (16). [Tasaki, (3.11)–(3.15), (4.29)–(4.30) and Theorem 2.2](https://arxiv.org/abs/2610.34330) already gives the whole-block insertion and its limiting linear functional. His estimate (3.13) includes $3^\ell e^{3b\ell}$ in the isotropic case at inverse temperature $b$. The key change is (18). It lets us compare arbitrary operators on a macroscopic block at inverse temperature of order its length. The comparisons (21)–(24) then give explicit control of all the ordered eigenvalues together.

**Anisotropy.** We do not claim priority for gap stability or for a large uniaxial interval. Besides the qualitative results of Teufel, see [Lu, Supplemental Material, (S36)](https://arxiv.org/abs/2611.11049) and [CertifiedGaps](https://github.com/LionSR/CertifiedGaps) for computable certificates, [Tasaki, Appendix A](https://arxiv.org/abs/2610.34330) for small uniaxial anisotropy, and [Richards-Smith, Theorem 5.2](https://arxiv.org/abs/2611.39275) for intervals around $D=1/4$. [Richards-Smith's separate Lean record](https://doi.org/10.5281/zenodo.24793405) reports a proof conditional on thermal enclosures giving gap greater than $(\log20)/352$ on ordinary even rings from 896 sites throughout $-3/20\le D\le1/4$. We used the record's abstract for this comparison. That interval is much wider than our sufficient range. Our argument transports one isotropic calculation to a ball including general real single-ion terms, with simultaneous bounds on character, gap and Schmidt spectra.

## 12. What the verification covers

Run `python3 check.py` to verify the rational inequalities from (3) and (30) through both separation thresholds, the coefficients in (11)–(24), the anisotropy windows and the rounded bounds in §§9–10. For the isotropic rows the exponential bounds evaluated at the first allowed separation are respectively $0.01215518$ and $0.00756669$ to eight decimal places. Only output formatting uses machine floats. The calculations start from the quoted thermal inputs. Their separate generation and verification are described in the [trial paper, §§9–10](https://github.com/phyous/math/blob/main/studies/triplets/paper.md).

A different check, `uv run --python 3.12 challenge.py`, compares (18)'s reflection identity and (25)'s all-site insertion identity on four sites. It uses an entangling complex two-site observable and a real on-site perturbation. The direct calculation constructs the physical matrix by permutations and diagonal contractions. The history calculation propagates local signed words and tracks which sites have received an insertion. All Taylor derivatives from order zero through five at zero inverse temperature agree by integer arithmetic. The perturbation is chosen to test the identities and is outside the small-ball estimate.

`formal/Spinflux.lean` gives the finite Gram sum, the adjacent-moment Cauchy inequality from positivity of a quadratic form, and the scalar contradiction that propagates a ratio sign in (16). It also verifies the finite telescoping budget for dyadic list comparisons after (24). The operator identities, convergence, physical trial inputs and passage to infinite limits remain outside that file.
