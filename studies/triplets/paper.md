## Abstract

For the spin-one antiferromagnetic Heisenberg ring at $J=1$, we give a computer-assisted proof of a simple ground state and a gap strictly greater than $49/125=0.392$ at every integer length $L\ge2304$ and for every proper rotation across the seam. This improves the $0.37$ bound of skudo492 on that range. The main calculation in §14 uses trial states with two marked bonds. Occupation forced into disjoint spin and momentum sectors leaves less thermal weight available to the lowest excitations. Variance bounds couple the first and second levels within a sector. A sequence of pressure comparisons then reaches arbitrarily low temperatures. A separate calculation gives $0.32$ for every ordinary periodic ring from length two and $0.340$ with any seam rotation from length 128. We include integer contractions, outward interval bounds, and procedures for regenerating the new numerical inputs.

## 1. Result and comparison

On $(\mathbb C^3)^{\otimes L}$ put
$$
 H_L=\sum_{j=0}^{L-1}\mathbf S_j\cdot\mathbf S_{j+1},
 \qquad \mathbf S_L=\mathbf S_0 .
$$
We use the spin-one matrices. In the orthonormal weight basis indexed by $s=-1,0,1$, $S^z$ has diagonal $s$, $S^+$ has entries $\sqrt2$ for raising by one, and $S^-=(S^+)^*$. The distinct-site bond is $S^z\otimes S^z+(S^+\otimes S^-+S^-\otimes S^+)/2$. There is no factor of two in the coupling. Write $E_0(L)\le E_1(L)\le\cdots$ in nondecreasing order with multiplicity.

**Main result (Theorem 11, §14).** For every $L\ge2304$ the spectral gap exceeds $0.392$, uniformly over proper seam rotations. The proof uses the earlier energy estimates in this paper and the inputs credited in §14A. For the shorter ranges see Theorems 8–10. We first develop the underlying method with less demanding numerical constants.

**Theorem 1.** For every integer $L\ge140$,
$$
 \gamma_L=E_1(L)-E_0(L)>\frac{127}{500}.
 \tag{1}
$$
In particular this applies to every even $L\ge2304$. The ground eigenvalue is simple. The bound also holds for every proper rotation across the closing bond, with the uniform estimates on twist response in Theorem 6. Theorem 7 in §10 gives the sharper gap of $0.266$ for all such twists from length 132. Theorem 8 in §11 gives a gap above $0.32$ for ordinary periodic rings from length two through 131. The energy response estimates retain their original threshold of 140. For lengths at least 2,240 the proof needs only the invariant established from the fourth doubling in §7.


[OpenAI, *The periodic spin-one Haldane gap*](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf) supplies the spatial representation, coupled purity method, a variational matrix triple and integer methods for the thermal traces. [Lu, Supplement (S36)](https://arxiv.org/abs/2611.11049) gives a lower bound above $0.0729$ for even $L\ge36$. The [amachino refinement, v1.7](https://github.com/amachino/haldane-gap-refinement/tree/15909bdc15e947795b6fba946008dd8530bb3477) uses four twists and finer sector control to reach $0.1515$ for integer $L\ge24$. [Awasthi](https://github.com/priyam-awasthi/haldane-gap-01543337/tree/dc681fd1bd01a0c51fee8a2404c35871949365a4) reports $0.1543337$ for the same lengths, using a new table at inverse temperature 13. We use the four twists and Awasthi's integer thermal engine. None of those numerical gap bounds enters our proof. The [Big O Speedrun race](https://bigospeedrun.com/other/haldane-gap) compares the even $L\ge2304$ range and lists these later refinements as public claims. Our proof is also computer-assisted and has no end-to-end formal verification.

The numerical estimate for the infinite-chain gap is near $0.41048$, see [Haegeman et al., p. 4](https://arxiv.org/abs/1103.2286). One calculation below gives $0.410437$ after an extensive energy shift on a specific finite ring. This quantity bounds a shifted trial energy from above. Interpreting it as a certified gap of that size would be incorrect.


One consequence needs no convergence estimate. For every local observable $B$ and any weak local limit $\omega$ of the ring ground states, the local test for a gap gives
$$
 \omega(B^*[H,B])\ \ge\ 0.392\,\big(\omega(B^*B)-|\omega(B)|^2\big).
$$
Indeed the commutator is a fixed finite sum once the support stays away from the seam, and the finite-ring inequality follows by projection off the ground state. Taking the limit with Theorem 11 gives this display. With the separate conclusions of [Teufel, Corollary 2.4, p. 9](https://arxiv.org/abs/2612.37712), the unique infinite-chain ground state has GNS gap at least $0.392$, and that corollary's local determination estimates apply to all fixed energy cutoffs below $0.392$. The uniqueness and stability results there are separate inputs for this interpretation.

## 2. How excitation trials control the cold distribution

Set
$$
 a=700741/500000,\qquad
 Z_L(b)=\operatorname{Tr}\exp[-b(H_L+aL)],\qquad
 \beta=21/2 .
$$
For now fix one ring and write $z_i=\exp[-\beta(E_i+aL)]$. We will bound $\sum z_i^3$ at inverse temperature $3\beta$ using information at $\beta$.

**Lemma 2.** Suppose $\sum z_i\le M$. Mark disjoint triples of equal weights. In triple $k$ each weight is at least $y_k\ge0$. Put
$$
 S=3\sum_k y_k,\quad C=3\sum_k y_k^3,\quad y_*=\max_k y_k,\qquad
 B(x)=\max\{x^3,\ 3[(y_*+x/3)^3-y_*^3]\}.
$$
Then
$$
 \sum_i z_i^3\le C+B(M-S). \tag{2}
$$
If a further distinguished weight is at least one and disjoint from the triples, the sum of the cubes of **all other** weights is at most $C+B(M-1-S)$.


*Proof.* Remove the specified floors. Allocate the remaining mass among the marked triples and the individual unmarked weights. Each unit of additional mass assigned to a triple increases its three entries equally. The sum of cubes is convex in the total increments, so the maximum over the simplex with a prescribed upper bound on total mass occurs at zero or at a vertex putting all available mass into one group. Among triples the largest increment of cubes occurs at the largest floor. This proves (2). The second statement follows by first removing the distinguished weight. $\square$

There is no assumption on the spin or momentum of the lowest excitation. In particular the unmarked case in $B$ allows an unknown singlet to carry the entire residual. At length 140 the certified $S$ exceeds $0.195$, while the total available after reserving one leading weight is at most $0.23126$. Cubing that full amount would give over $0.012$, compared with a bound below $0.000067$ after using the triplets. This is the gain that permits starting the iteration at a colder temperature.

## 3. Physical witnesses

The finite calculation uses OpenAI's Appendix C and the Bloch ansatz in [Östlund and Rommer, p. 7 before (9)](https://arxiv.org/abs/cond-mat/9503107) and [Rommer and Östlund, §V and Appendix A](https://arxiv.org/abs/cond-mat/9606213). These authors already inserted a matrix on a virtual bond of a periodic matrix product and summed its translates with momentum phases. Our purpose is to certify lower weights in Lemma 2.

Use the real integer matrices $A_{-1},A_0,A_1$ from OpenAI's paper, specified also in `trial.py`. To fix the conventions, the 26 virtual labels $(i,d)$ are ordered first by $i=1,\ldots,8$, then by $d=-l_i,-l_i+2,\ldots,l_i$ where $(l_i)=(1,1,1,1,3,3,3,5)$. The diagonal parameters are
$$
 (-289,-84,-9,33,-22,27,71,-11).
$$


For the ordered pairs $(i,j)$ with $l_j=l_i+2$, put in lexicographic order
$$
 p_{ij}=(-11,-35,-28,-23,16,-49,-6,-25,-20,-34,9,-32,1,2,-16)
$$
as successive entries, set $p_{ji}=-p_{ij}$ and use the given diagonal. All other $p_{ij}$ vanish. In row $(i,d)$, column $(j,e)$ an entry of $A_s$ is zero unless $e=d+2s$. In the latter case multiply $p_{ij}$ by the component indexed by $s=-1,0,1$ in
$$
 \begin{cases}
 (2(l+1-h)(l+2-h),\ 2(h+1)(l+1-h),\ (h+1)(h+2)), & l_j>l,\\
 (2(l+1-h),d,-h-1), & l_j=l,\\
 (2,-2,1), & l_j<l,
 \end{cases}
$$
where $l=l_i$ and $h=(d+l)/2$.

Let $\psi$ have amplitudes $\operatorname{Tr}(A_{s_0}\cdots A_{s_{L-1}})$. Let $\phi_j$ have the same amplitudes with $X$ inserted just before $A_{s_j}$, where $X$ is the integer matrix in `defect.json`. It has entries only where $e=d+2$. Closing a trace therefore forces $\sum_i s_i=-1$ for $\phi_j$. Define
$$
 \Phi_k=\sum_{j=0}^{L-1}\exp(i p_k j)\phi_j,\qquad p_k=\pi+2\pi k/L .
 \tag{3}
$$
Here $L$ is even. We use $|k|\le3$ at $L=38$ and $|k|\le10$ at $L=140$. These are distinct nonzero momenta, with a common sign convention for the direction of translation.


**Lemma 3.** Every vector in (3) on the specified lists is nonzero. Its Rayleigh quotient for $H_L+aL$ lies strictly between $(u_{Lk}-1)10^{-6}$ and $u_{Lk}10^{-6}$, where the rows give $u_{Lk}$ in order of increasing $|k|$.

| $L$ | $u_{Lk}$ |
|---|---|
| 38 | 410584, 578750, 911597, 1307468 |
| 140 | 410437, 425140, 466451, 528065, 603666, 688560, 779703, 875302, 974520, 1077411, 1185169 |

The unmarked vector $\psi$ at $L=140$ has strictly negative shifted Rayleigh quotient.

Here is the exact finite verification of the lemma. Write $h_{ij,uv}$ for the real matrix of one bond in the weight basis and set
$$
 T=\sum_s A_s\otimes A_s,\qquad
 \mathcal L(Y)=\sum_{i,j,u,v} h_{ij,uv}(A_i\otimes A_u)Y(A_j\otimes A_v),\qquad O=\mathcal L(I).
$$
Put $A=X\otimes I$, $B=I\otimes X$, $U=\mathcal L(A)$, $V=\mathcal L(B)$, $C_0=\mathcal L(AB)$. Let $F_0=F_1=0$ and
$$
 F_j=T F_{j-1}+O T^{j-2}\quad (j\ge2).
$$
Thus $F_j$ sums the terms inserting one physical bond strictly within a segment of $j$ sites. The unmarked norm squared and one-bond numerator are $\operatorname{Tr}(T^L)$ and $\operatorname{Tr}(OT^{L-2})$.


Denote $\langle\phi_0,\phi_j\rangle$ by $G_j$ and $\langle\phi_0,H_L\phi_j\rangle$ by $D_j$. For $1\le j<L$ set $d=L-j$. We compute
$$
\begin{aligned}
 G_0&=\operatorname{Tr}(ABT^L),&
 D_0&=\operatorname{Tr}(ABF_L+C_0 T^{L-2}),\\
 G_j&=\operatorname{Tr}(AT^j BT^d),\\
 D_j&=\operatorname{Tr}\big(AF_jBT^d+AT^j BF_d\\
    &\hspace{43mm}{}+UT^{j-1}BT^{d-1}+AT^{j-1}VT^{d-1}\big).
\end{aligned}
\tag{4}
$$
Indeed in the product of the amplitude and its conjugate, summing an unchanged physical index gives $T$. The physical Hamiltonian can act inside either of the two runs, giving the terms with $F$, or across either of the two marked cuts, giving $U$ and $V$. For coincident marks only one bond crosses the cut, giving $C_0$. This accounts also for $j=1,L-1$, where one run has no internal bond.

The integer calculation in `trial.py` evaluates (4) in blocks of the difference of the two virtual charges. In particular a row-to-column step through $A$ increases that difference by two and one through $B$ decreases it by two. The code uses FLINT integer matrices in its default mode. Real translation invariance and symmetry imply $G_{L-j}=G_j$ and $D_{L-j}=D_j$, so only $0\le j\le L/2$ are stored in `contractions.json`. The norm squared divided by $L$ is
$$
 g_k=G_0+(-1)^{L/2+k}G_{L/2}
    +2\sum_{j=1}^{L/2-1}\cos(p_kj)G_j.
$$


Use the same expression with $D$ in place of $G$ for $d_k$. The checker verifies $g_k>0$ and tests $10^6(d_k+aLg_k)-u g_k$ at the two consecutive integers bounding the quotient. The trigonometric enclosures reduce to $[0,\pi]$, bound $\pi$ by Machin's formula with alternating arctangent sums, approximate the angle downwards on a $10^{-28}$ grid, and use 30 cosine terms. The degree-59 Taylor error is at most $x^{60}/60!$, and the angle error enters with coefficient one. Finally, at 140 the estimates
$$
 \operatorname{Tr}(T^{140})>0,\qquad
 500000\operatorname{Tr}(OT^{138})+700741\operatorname{Tr}(T^{140})<0
$$
finish Lemma 3.

The witness was found by minimizing the Rayleigh quotient at length 96 and momentum $\pi$ over the 136 charge-compatible entries of $X$, solving a generalized eigenvalue problem numerically. We multiplied one trial by 1000 and rounded to integers. Optimality and numerical accuracy of the search play no role in (4).

To pass to physical weights, $H_L$ commutes with translation and the three total spin operators. In a trial's joint translation and magnetic sector the smallest shifted energy is at most its Rayleigh quotient. For a chosen eigenstate of magnetic number $-1$, total-spin raising gives a nonzero state of magnetic number zero since $[S^+,S^-]=2S^z$ also holds for the total operators. Raising once more gives a nonzero state. For instance the lowered middle state is nonzero by its inner product with the initial state, and the two ladder norms agree at magnetic number zero. All three are orthogonal and have the same energy and translation eigenvalue. The unmarked trial is translation-invariant, giving a distinct eigenstate of weight above one at 140. Thus the trials provide the triples in Lemma 2 with any floors
$$
 0\le y_k\le\exp[-\beta u_{Lk}/10^6].
$$


## 4. Spatial moments and rotations

We recall the transfer argument of OpenAI, Proposition 3.1, allowing every proper rotation. Write $H_L(g)$ for the Hamiltonian with the spin on site 0 in the last bond rotated so that the last bond is $\sum_{\alpha,\delta}g_{\delta\alpha}S_{L-1}^\alpha S_0^\delta$, $g\in SO(3)$. Only this bond changes. Write $Z_L(b,g)$ for its shifted Gibbs trace and suppress $g$ at identity.

**Lemma 4.** At each $b>0$ there is a real symmetric Hilbert–Schmidt operator $X_b$ commuting with a strongly continuous real orthogonal representation $U_g$ of $SO(3)$ such that
$$
 Z_L(b,g)=\operatorname{Tr}(X_b^L U_g)\qquad(L\ge4).
 \tag{5}
$$
In particular, if a nonzero eigenvalue is simple, its real line is fixed pointwise under all rotations.

*Proof.* Use Cartesian spin matrices $S^\alpha=iG_\alpha$, $G_\alpha v=e_\alpha\times v$, unitarily equivalent to the weight matrices. A bond history is a strictly ordered list of times in $(0,b)$, each colored by one of three labels. Use Lebesgue measure on each time simplex, counting measure on colorings, and mass one on the empty history. Total mass is $e^{3b}$. On the corresponding real $L^2$ space take the kernel $e^{-ab}$ times the trace of the product of the $G$ matrices in the time-ordered merge of the two histories. Simultaneous nonempty times can be discarded as a null set. Swapping the histories leaves the product unchanged. Since $\|G_\alpha\|=1$, this is a bounded symmetric Hilbert–Schmidt kernel.


On the fiber of color labels for $m$ times use $U_g=g^{\otimes m}$. This is strongly continuous by approximation by finite sums of these spaces. The identity $gG_\alpha g^{-1}=\sum_\delta g_{\delta\alpha}G_\delta$ and multilinearity give $U_g^* X_b U_g=X_b$. Connectedness forces a continuous real one-dimensional orthogonal representation to be trivial.

Expand $e^{-bH_L(g)}$ by ordered time, choosing a bond and the Cartesian generators at each time. The two factors of $i$ cancel the minus sign. Absolute convergence follows, for instance, by bounding degree $m$ after tracing by $3^L(9Lb)^m/m!$. Group the terms by bond histories. Each chronological ordering consistent with the bond histories occurs exactly once off the time coincidences. The trace at each site is the kernel trace just defined, and the seam contracts the color labels with $g^{\otimes m}$. This gives the cycle integral in (5), choosing the direction around the cycle to put the rotated labels on site 0. Equivalently reversing the enumeration transposes the seam, leaving the trace unchanged by symmetry of $X_b$. The product trace identity for two Hilbert–Schmidt kernels, applied to $X_b^{L-1}$ and $X_bU_g$, justifies the cycle integral. The factors $e^{-ab}$ supply the shift. $\square$

For initialization only, use the four-twist decomposition of [amachino, § on octahedral sectors](https://github.com/amachino/haldane-gap-refinement/blob/15909bdc15e947795b6fba946008dd8530bb3477/paper/quarter.tex). Denote the three twists through angles $\pi,2\pi/3,\pi/2$ by $P,C,Q$. On restricting to the 24 proper signed permutations, the group acts faithfully as $S_4$ on the four unoriented body diagonals. In the order identity, face half-turn, edge half-turn, third-turn, quarter-turn, its irreducible characters are


$$
 \begin{array}{c|rrrrr}
 A&1&1&1&1&1\\
 B&1&1&-1&1&-1\\
 E&2&2&0&-1&0\\
 T&3&-1&1&0&-1\\
 V&3&-1&-1&0&1
 \end{array}
$$
from the trivial and sign representations, the standard representation on the three pairings, the standard one on the four diagonals and its sign twist. In each finite-dimensional nonzero eigenspace form the multiplicities of these representations. Use the row label with a subscript $j$ for the $j$th moment of the corresponding list of eigenvalues with those multiplicities. All sums converge absolutely for $j\ge4$.

The half-turns are conjugate in $SO(3)$, giving $T_j=B_j+E_j$. The character table now gives $Z_j=A_j+4B_j+5E_j+3V_j$ and
$$
 \begin{pmatrix} A_j\\ B_j\\ E_j\\ V_j\end{pmatrix}
 =\frac1{24}\begin{pmatrix}
 1&9&8&6\\
 1&-3&8&-6\\
 2&6&-8&0\\
 3&-9&0&6
 \end{pmatrix}
 \begin{pmatrix}Z_j\\ Z_j(P)\\ Z_j(C)\\ Z_j(Q)\end{pmatrix}.
 \tag{6}
$$
For these formulas all traces have the same $b$. The spectral lists in (6) can have negative entries. Their multiplicities concern the spatial operator only.

## 5. The two thermal upper bounds

**Lemma 5.** At $\beta=21/2$ we have
$$
 Z_{38}(\beta)<1.06746,\qquad Z_{140}(\beta)<1.23126.
 \tag{7}
$$

Here are details of the integer computation and error control. The method follows OpenAI's Appendices A and B, the four-twist refinement and Awasthi's engine.


At each $j=4,\ldots,12$ and each of the four twists, choose coordinates with the twist around the $z$ axis. Write
$$
 K=I-(H_j(g)+3j/2)/16,\qquad Q_0=2^{55}.
$$
The norm of $K$ is at most one. Indeed a pair of adjacent bonds is unitarily equivalent to the untwisted pair by rotating spin coordinates. Its lower bound is $-3$ by coupling the two outer spin ones to total $t=0,1,2$ and then coupling the middle spin. The energy in total spin $u$ is $[u(u+1)-t(t+1)-2]/2$. Summing around the ring gives $H_j(g)\ge-3j/2$, and the one-bond upper bound gives $H_j(g)\le j$. The lower bound $1-5j/32$ on $K$ exceeds $-1$ here.

Compute the squared Hilbert–Schmidt norm of
$$
 Q_0 \exp[84(K-I)]=Q_0\exp[-\beta(H_j(g)+3j/2)/2].
$$
After division by $Q_0^2$ and multiplication by $\exp(\beta j(3/2-a))$ this is the desired trace. Approximate the operator by the Horner recursion on each basis column $e$, starting from zero and updating in descending order $l=280,\ldots,0$ by
$$
 x\ \gets\ \lfloor K x\rfloor+c_l e,\qquad
 c_l=\left\lfloor\frac{Q_0\,84^l/l!}{\sum_{r=0}^{280}84^r/r!}\right\rfloor .
 \tag{8}
$$
Leading zero coefficients can be skipped. On a fixed total-magnetization block of dimension $d$ use ordinary integer coordinates for the first two twists, coordinates in $1,\omega$ with $\omega=e^{2\pi i/3}$ for $C$, and $1,i$ for $Q$.


For $Y$ Poisson of mean 84, $\Pr(Y>280)\le 3^{84}/2^{280}$ by the moment of $2^Y$. Twice this bound times $Q_0$ is below one, covering the change in a column caused by truncating and renormalizing the coefficients. Rounding a vector in the third-turn basis costs at most $\sqrt d$, since the squared modulus $u^2-uv+v^2$ is at most one on the unit square. For the quarter-turn it costs at most $\sqrt{2d}$. A coefficient floor costs at most one. Use $\nu=2$ for quarter-turn and $\nu=1$ otherwise, and allow the error
$$
 e_d=281\big(\lfloor\sqrt{\nu d}\rfloor+2\big)+1,\qquad
 E=\left\lfloor\sqrt{\sum_{\text{blocks}}d\,e_d^2}\right\rfloor+1 .
$$
Contraction of $K$ makes $e_d$ valid at every step and $E$ valid in the final Hilbert–Schmidt norm.

The engine supplied by Awasthi uses the spin words as basis. The diagonal of $32K$ equals $32-3j-2\sum_i s_i s_{i+1}$. Every allowed hop between an adjacent pair contributes $-2$ off diagonal, with the seam multiplier $e^{\pm i\theta}$ determined by hop direction. The integer coordinate floor is taken after summing the row. It suffices to compute one representative for cyclic shifts, reflection and spin reversal. Moving the seam is unitary conjugation by diagonal on-site rotations. Reflection and spin reversal can each be followed by complex conjugation to preserve the twist. These operations permute the basis up to phases, so equivalent columns of the **exact** operator have equal norms. The integer recursion need not share these symmetries. Using a representative's approximate norm for all its copies still incurs at most $e_d$ error per column, and the Euclidean norm of the vector of column norms consequently incurs at most $E$.


In (8) exact partial sums with the floored coefficients have norm at most $Q_0$. The corresponding computed vectors have norm at most $Q_0+e_d$. A single integer coordinate in any basis is bounded by twice this. The engine also computes a bound of 80 on absolute coordinate row sums of $32K$. The checker tests $160(Q_0+e_d)<2^{63}$, $4j(Q_0+e_d)^2<2^{127}$ and $3^j(Q_0+e_d)^2<2^{256}$, covering the row arithmetic, individual squared norms with multiplicities, and the final accumulator respectively. An individual squared-modulus calculation in 128-bit signed arithmetic is safe by the coordinate bound and $j\ge4$.

If $z$ is the recorded multiplicity-weighted sum of squared norms, enclose the exact scaled Hilbert–Schmidt norm between $\lfloor\sqrt z\rfloor-E$ and $\lfloor\sqrt z\rfloor+1+E$. The lower endpoint is positive in all 36 cases. The checker squares, rescales and applies (6) by interval arithmetic.

To bound the spectra from these nine moment intervals per list, use the following radii in order $A,B,E,V$,
$$
 1.00148704,\qquad 0.509,\qquad 0.684,\qquad 0.858231 .
$$
For each list $\lambda_i$ and each sign $\sigma$, `FILTERS` in `check.py` gives an integer quartic $P$. For the proposed radius $u$ the checker verifies
$$
 \sum_i\lambda_i^4P(\lambda_i)^2 < u^4P(\sigma u)^2
 \quad\text{and all coefficients of }P(\sigma(u+x))\text{ positive}.
$$
Thus no eigenvalue lies on that exterior ray. The polynomial test uses only moments 4 through 12.


Let $m$ be the upper endpoint of the twelfth-moment interval. In each case $u^{12}<m<2u^{12}$. At every integer $L\ge12$ an upper bound on the absolute moment of that list is
$$
 u^L+(m-u^{12})^{L/12}. \tag{9}
$$
Indeed the nonnegative numbers $|\lambda_i|^{12}$ cost total at most $m$ and each is capped by $u^{12}$. A convex power has maximum by filling one entry to the cap and assigning the balance to one other entry. This applies first to every finite partial sum and hence to the series. At 38 and 140, summing (9) with the effective multiplicities $1,4,5,3$ gives upper bounds below $1.06745806$ and $1.23125130$ respectively, proving Lemma 5.

## 6. Combining the witnesses

For even $n$ and inverse temperature $b$ use OpenAI's spatial and physical purities
$$
 P(n,b)=\frac{Z_{2n}(b)}{Z_n(b)^2},\qquad
 T(n,b)=\frac{Z_n(2b)}{Z_n(b)^2}.
$$
They are sums of squares of normalized nonnegative lists by (5) and by the physical spectral decomposition, respectively. Initialize at $n=70$, $b=3\beta=31.5$.

At 38 and 140 use Lemmas 2, 3 and 5 with $M$ the corresponding bound from (7). The checker rounds the floors $y_k$ downwards using reciprocal exponential upper bounds. The following values show the scales, rounded for display.

| $L$ | $S$ | $C$ | $M-1-S$ |
|---|---:|---:|---:|
| 38 | 0.054451639008 | 0.000007320570 | 0.013008360992 |
| 140 | 0.195190297118 | 0.000019334474 | 0.036069702882 |


At 38 formula (2) gives
$$
 Z_{38}(b)\le D=C+B(M-S)<1.039543 .
$$
Here $3y_*\le M-S$, so the singleton term in $B$ wins. At 140 we have a further weight above one in the zero momentum sector $p=0$. Since $M<2$ this is the unique largest weight. All other weights at inverse temperature $b$ sum to at most
$$
 W=C+B(M-1-S)<0.000066263.
$$
Hence
$$
 1-T(140,b)\le 1-(1+W)^{-2}<0.000133.
 \tag{10}
$$

Now $Z_{140}(b)>1$ also. Put $v=0.999998$. The checker verifies $D/2<v<1<D$ and
$$
 v^{140/38}+(D-v)^{140/38}<1.
$$
If every $38$th spatial power at $b$ were at most $v$, the convex filling argument of (9) would contradict $Z_{140}(b)>1$. Thus one power exceeds $v$ and all others together have sum below $D-v$. At length 70 their total relative to the largest is at most $r=((D-v)/v)^{70/38}$. Consequently
$$
 1-P(70,b)\le1-(1+r)^{-2}<0.00520.
 \tag{11}
$$
Only upward bounds on the two initial defects are used below.

## 7. Double the length and inverse temperature

We include the coupled update of OpenAI, §4, for clarity. For nonnegative probabilities $w_i$ of purity $s=\sum w_i^2$, the purity defect after squaring and renormalizing is
$$
 \frac{2\sum_{i<j}w_i^2w_j^2}{s^2}
 \le\frac{2(\sum_{i<j}w_iw_j)^2}{s^2}=f(1-s),
 \quad f(x)=\frac{x^2}{2(1-x)^2}.
$$


If $1-P(n,b)\le p$ and $1-T(2n,b)\le q$, then
$$
 P(n,2b)=P(n,b)^2T(2n,b)/T(n,b)^2,\qquad
 T(4n,b)=T(2n,b)^2P(2n,2b)/P(2n,b)^2.
$$
The denominators are at most one. First square spatially at $2b$, then physically at $4n$. The new defects at the doubled pair $(2n,2b)$ can therefore be bounded by
$$
 p'=f(1-(1-p)^2(1-q)),\qquad q'=f(1-(1-q)^2(1-p')).
 \tag{12}
$$
The bounds may be rounded upwards within $[0,1)$.

**Transfer to arbitrary twists.** At $2b$ the spatial weights proportional to $\lambda_i(2b)^{2n}$ have purity at least $1-p'$. If $p'<1/2$ the largest has mass at least $1-p'$, so the corresponding eigenvalue is simple and alone at maximal modulus. It must be positive, since a negative one would dominate the untwisted odd moments with negative sign. Lemma 4 gives weight one for its twist factor in the trace. Every unitary twist contributes at most the dimension in absolute character value on every other eigenspace.

For any integer $2n\le L\le4n$, put $\alpha=L/(2n)$. By (5), triangle inequalities and monotonicity of sequence norms,
$$
\begin{aligned}
 Z_L(b,g)&\le Z_{2n}(b)^\alpha,\\
 Z_L(2b,g)&\ge Z_{2n}(2b)^\alpha
    \big[(1-p')^\alpha-(p')^\alpha\big].
\end{aligned}
$$
These are powers of untwisted even moments. For the purity $T(L,b,g)=Z_L(2b,g)/Z_L(b,g)^2$ of the twisted Hamiltonian we obtain
$$
 T(L,b,g)\ge(1-q)^\alpha[(1-p')^\alpha-(p')^\alpha]
 \ge1-2q-3p'. \tag{13}
$$


After four updates of (12) from (10)–(11), rounded up on the $10^{-90}$ grid, the checker gives
$$
 n=1120,\quad b=504,\quad p<1.31\cdot10^{-32},\qquad q<1.13\cdot10^{-56}.
$$
Initialize $t=2.5\cdot10^{-56}< e^{-0.254 b}$. We maintain
$$
 0<t<10^{-6},\qquad p\le0.01\sqrt t,\qquad q\le0.46t,
 \qquad t<e^{-0.254 b}.
 \tag{14}
$$
Indeed the two arguments of $f$ in (12) are at most $0.021\sqrt t$ and $0.9203t$ in succession. Hence $p'\le0.0003t$ and $q'\le0.43t^2$, giving (14) with $t$ replaced by $t^2$. By (13), $T(L,b,g)>1-0.93t$. The largest normalized Gibbs weight is at least the purity, so every other weight divided by it is less than $0.93t/(1-0.93t)<e^{-0.254 b}$. This proves the gap claim uniformly over all $L\ge2240$ by consecutive dyadic intervals.

For completeness, the four earlier intervals use $h=2q+3p'$ and the slightly sharper implication of purity at least $1-h>1/2$. If $w_0,w_1$ are the largest two normalized weights, then $w_0\ge1-h$ and $2w_0w_1\le h$, so $w_1/w_0\le h/[2(1-h)^2]$. The following upper bounds on $h$ each give a ratio strictly below $e^{-0.254 b}$.


| Lengths | $b$ | Upper bound on $h$ |
|---|---:|---:|
| 140 through 280 | 31.5 | $4.36\cdot10^{-4}$ |
| 280 through 560 | 63 | $1.24\cdot10^{-7}$ |
| 560 through 1120 | 126 | $1.25\cdot10^{-14}$ |
| 1120 through 2240 | 252 | $1.51\cdot10^{-28}$ |

These four checks are in `windows.py`. For all exponential comparisons the scripts use the positive Taylor series on $[0,16]$ through degree 160 with one final term added to cover the remaining geometric tail, applying range reduction when needed. Nonintegral powers of nonnegative rationals are bounded by integer powering and exact root comparisons. This completes the proof of Theorem 1, including its twisted form. $\square$


## 8. Quantitative insensitivity to the seam

Gauge equivalence permits a proper rotation on **every** bond. Conjugating the sites successively removes all rotations except their ordered product across one seam. Thus Theorem 1 holds uniformly over all such couplings, including ones that vary with $L$. For comparison [Goel, §1.2 and Theorem 3.1](https://hexagonmath.org/pdf/2612.05411) obtains uniform convergence of the spin-twisted gaps under his infinite-chain hypotheses, giving limiting lower bound $(\log20)/784$ from the earlier even-ring input. Our argument gives a finite threshold and also bounds the sensitivity of the bottom energy. We do not need an infinite-chain stability theorem.

**Theorem 6.** Write $E(g)$ for the bottom energy at length $L$ and $E(\theta)$ when the twist is a rotation through $\theta$ about a fixed unit axis. For $L\ge140$,
$$
 \sup_{g,g'\in SO(3)} |E(g)-E(g')|
 \le \frac{4}{L}e^{-0.063L},\qquad
 \sup_\theta |E'(\theta)|\le25 e^{-0.063L}. \tag{15}
$$
The derivative is the ground-state expectation of the derivative of the seam interaction, by simplicity. The coupling strength is fixed throughout.

*Proof.* Use the same dyadic pair $(n,b)$ as in (13). Along the iteration we have $q\le0.49 e^{-0.254 b}$, from (14) and for the first four values from (12), which give respectively
$$
 q\le 0.000133,\quad 5.20\cdot10^{-8},\quad
 6.09\cdot10^{-15},\quad7.51\cdot10^{-29}.
$$
Also $p\le0.45 e^{-0.14 b}$. Indeed this holds initially. Assuming it, $2p+q\le0.914 e^{-0.14 b}$ since $e^{-0.114 b}<0.028$.


As $e^{-0.14 b}<0.0122$, (12) gives $p'\le0.43 e^{-0.28 b}$, proving the induction. During the first four updates the upward rounding error is below $10^{-89}$ and absorbed by the same inequality. In particular
$$
 1-P(2n,4b)\le 2p'+q'\le0.87 e^{-0.28b}=:d .
$$
At inverse temperature $4b$ the dominant spatial eigenvalue is again simple, positive and fixed under all twists. Relative to its $L$th power, the absolute sum over the rest is at most
$$
 \left(\frac{d}{1-d}\right)^\alpha\le0.88 e^{-0.063 L}=:u
$$
since $b\alpha=0.225L$. Therefore the logarithms of $Z_L(4b,g)$ have oscillation at most $\log((1+u)/(1-u))$.

On the physical side (13) gives $h=2q+3p'\le1.6 e^{-0.254 b}<0.001$. The total excited weight relative to the ground weight at $4b$ is at most $(h/(1-h))^4$, using the fourth power of the sum at $b$. Thus
$$
 4b\,|E(g)-E(g')|
 \le \log\frac{1+u}{1-u}
       +\left(\frac h{1-h}\right)^4
 \le 1.8e^{-0.063L}.
$$
Indeed the logarithm is at most $2u/(1-u)$ and the fourth power at most $7e^{-1.016 b}$, with $0.063L\le0.56 b$ and $b\ge31.5$. Since $4b\ge0.45L$, the first inequality in (15) follows.


For any real $\theta$ the energy branch extends analytically to the disk $|z|\le0.05$ centered there. Indeed by taking the axis along $z$ in spin coordinates, the two ladder terms have coefficients of modulus one after including their operator norms. Complex continuation thus changes the Hamiltonian in operator norm by at most $2(e^{0.05}-1)<0.12$. The circle of radius $0.12$ about $E(\theta)$ remains in the resolvent set, by Theorem 1 and a Neumann series from the real Hamiltonian. Its spectral projection retains rank one, and the associated eigenvalue changes by at most $0.12$. On the real diameter the branch is the ground energy.

Let $m=\lceil L/8\rceil$. The Taylor polynomial of degree $m$ for $E(\theta+z)-E(\theta)$ has error on $[-0.025,0.025]$ at most $0.12\cdot2^{-m}$ by Cauchy's bounds. This is less than $0.7e^{-0.063L}/L$ since $0.12L\exp[-(\log(2)/8-0.063)L]$ decreases from a value below $0.62$ for $L\ge140$. Bernstein's inequality for a polynomial of degree $m$ on this interval bounds its derivative at zero by 40 times $m$ times its supremum norm. Therefore
$$
 |E'(\theta)|\le40m\cdot4.7 e^{-0.063 L}/L<25e^{-0.063L}.
$$
This proves (15). $\square$


## 9. Verification

The proof uses two finite tables. The table in `traces84.json` stores the outputs of the thermal engine with the coefficient sequence fixed in §5. The table in `contractions.json` stores integer contractions for the ordinary tensor in `trial.py` and the insertion in `defect.json`. A fast replay given those two tables is

```sh
python3 check.py
python3 windows.py
```

The first command checks the numerical inputs and propagation to all lengths from 2,240, the second the four preceding overlapping windows. The decimal strings printed from floating point are informational. The comparisons proving the bounds use integers and exact fractions.

For full regeneration, also run

```sh
python3 thermal.py --threads 2 --width 8
uv run --python 3.12 trial.py
```

This uses a C++20 compiler with signed 128-bit arithmetic and standard threads for the thermal computation, and Python with the pinned FLINT binding for the trials. The commands compare every table entry. Allow several gigabytes of memory. The source of `quarter_engine.cpp` is the unmodified Awasthi engine cited in §1. The trial tensor prescription comes from OpenAI, Appendix C. All excitation and thermal tables here were generated for this proof.

A separate check, `uv run --python 3.12 independent.py`, fixes the physical bond and sums over both insertion positions by extracting a mixed coefficient of a transfer product. It compares the resulting norms and energies at 15 momenta modulo 761 or 701 with the Fourier sums in §3. This checks the handling of separations by another route. A congruence test alone would not justify the real energy inequalities.

In `formal/Triplets.lean`, `StudyTriplets.cubeCap` proves (2) over a linearly ordered commutative ring, clearing denominators by multiplying by nine. It charges each individual increment at the larger of the two slopes computed at the full budget. `StudyTriplets.dominant` proves that the unmarked cubic bound suffices when that budget is at least $3y_*$. The spectral arguments and table generation remain outside this formalization.

The independent short-ring check `uv run --python 3.12 challenge.py` enumerates the physical spin words at lengths 4 and 6. It also builds characteristic polynomials in fixed magnetization blocks for all four twists at lengths 4 through 6. Newton sums bound one full exponential of mean 168. All twelve intervals lie inside the thermal intervals used here. This check uses the same trial tensors but neither the large transfer contractions nor the rounded thermal columns. Extending the final call to `thermals(7)` adds four more tests.

See the included `LICENSE.txt` and `NOTICE.txt` for upstream credits.

## 10. A stronger lower bound using the half-turn

This section uses the notation of §§1–9. It is independent of the numerical seed in §6. It reuses the representation (5), the four filters for each sign in §5, and the propagation inequalities in §7.

**Theorem 7.** For every integer $L\ge132$ and every $g\in SO(3)$ in (5), the gap at coupling one satisfies
$$
 E_1(L,g)-E_0(L,g)>\frac{133}{500}=0.266.
$$
We use inverse temperatures $\beta=21/2$ and $b=t\beta=168/5$ with $t=16/5$. The new numerical ingredient is a second set of excitation trials for a ring twisted by a half-turn $P$ about the spin $z$ axis. Half-turns serve two purposes. The physical trial sectors change and the spatial transfer weights separate into a list of unrestricted entries and a list of equal triples.

### A. Trials for the half-turn ring

Keep the tensor $A_s$, insertion $X$ and virtual integer labels $d_i$ from §3. Set
$$
 J_{ii}=(-1)^{(d_i+1)/2},\qquad J_{ij}=0\ (i\ne j).
$$
Thus $JA_s=(-1)^s A_s J$. Define a second insertion $Y=WX-XW$ with $W$ given separately on each virtual spin block of dimension $\ell+1$ by
$$
 W_{r,r-1}=r-1-\ell\quad (1\le r\le\ell)
$$
in zero-based local indices, the remaining entries zero. This particular choice is only a trial. If the insertion $B$ is $X$ or $Y$, respectively, write $\nu=1$ or $0$. A nonzero entry $B_{ij}$ requires $d_j-d_i=2\nu$. Hence $BJ=(-1)^\nu JB$.


At $m=34$ let
$$
 \Phi_j(s)=\operatorname{Tr}(J A_{s_0}\cdots A_{s_{j-1}}
               B A_{s_j}\cdots A_{s_{m-1}}),
 \quad 0\le j<m.
$$
The vector is supported on total magnetization $-\nu$. Define
$$
 (U\psi)(s)=(-1)^{s_0}\psi(s_1,\ldots,s_{m-1},s_0).
$$
Then $U$ commutes with the Hamiltonian for $P$. Indeed shifting moves the single negative hop sign from the closing bond to the next bond and the phase on site 0 reverses both signs. By cyclicity $U\Phi_j=\Phi_{j+1}$ up to the final step, where $U\Phi_{m-1}=(-1)^\nu\Phi_0$. Thus $\sum_j e^{-ipj}\Phi_j$ is an eigenvector of $U$ with eigenvalue $e^{ip}$ if it is nonzero, for
$$
 p=\pi+\frac{2\pi}{m}(k+\nu/2).
$$
The unmarked trial, with $B=I$, has eigenvalue one. None of the marked trials used below has that eigenvalue.

The formulas of §3 apply with the chosen $B$ in both copies of the tensor network and $J\otimes J$ in front of each doubled trace. For an internal physical bond this follows directly. Across the closing bond the matrix elements are multiplied by $(-1)^{s'_0-s_0}$. Moving the two $J$ factors leftward across site $m-1$, without crossing any insertion, supplies precisely the cancelling sign $(-1)^{s'_{m-1}+s_{m-1}}$ by conservation of the two-site spin sum. This gives the same untwisted bond tensor even in the two terms where a mark lies inside that bond.


On the block $c=d_i-d_j$ the sign from $J\otimes J$ equals $(-1)^{c/2}$. A single insertion changes the block index by $2\nu$ in magnitude. The arrays of overlaps obey $G_{m-j}=(-1)^\nu G_j$, $D_{m-j}=(-1)^\nu D_j$ for $1\le j<m$, by $U$-invariance, reality and $U^m=(-1)^\nu$ on the sector. In the cosine sums the two signs cancel. At $j=m/2$ both entries vanish when $\nu=1$.

Complex conjugation gives equal energies at opposite momenta. In the charged case a spin rotation by $\pi$ about the $x$ axis interchanges the magnetizations $-1,+1$ and preserves both $U$ and the Hamiltonian. Thus at $k\ge0$ the charged trial forces four orthogonal eigenstates with the energy bound, the neutral one forces two for $k>0$ and one for $k=0$. We use the minimum energy in each joint sector. Orthogonality also holds between different displayed indices. No assignment of total spin is required on the twisted ring.

### B. Finite inputs

The arrays in `sharp_data.json` come from `sharp_trial.py`. Using (4) and its variant just proved, `sharp.py` verifies positive denominators and shifted energies strictly between $(u-1)/10^6$ and $u/10^6$. The lists of $u$ start at $k=0$.

| Trial | Upper endpoints in millionths |
|---|---|
| Ordinary 34 | 410738, 613544, 998652, 1484465 |
| Twisted 34 neutral | 410615, 613387, 998455, 1484230 |
| Twisted 34 charged | 469368, 796104, 1218070, 1974757 |
| Ordinary 132 | 410438, 426941, 472975, 540934, 623534, 715623, 814015, 916972, 1023907, 1135446, 1254046, 1385810 |


In each of the three experiments, ordinary 34, twisted 34 and ordinary 132, write $M$ for the partition upper bound at $\beta$. For the two ordinary cases use (9). For the twisted case use $Z_{34}(\beta,P)=A_{34}+E_{34}-V_{34}$ and drop the last nonpositive term before applying the first and third sector bounds of (9). The resulting values of $M$ in this order are below
$$
 1.069368,\qquad 1.051824,\qquad 1.216702.
$$
The code uses the unrounded bounds with a final upward rounding on the $10^{-28}$ grid.

Give each marked state a weight floor $y_i$ by rounding down a lower bound for $\exp(-\beta u/10^6)$ on the same grid. The ordinary trials use multiplicity three at $k=0$ and six at $k>0$. The twisted trials have the counts in part A. For each experiment put $S=\sum_i y_i$, $C=\sum_i y_i^t$. The unmarked shifted trial energy is negative at both ordinary lengths. At twisted 34 the unmarked trial gives weight strictly above $0.9$. These distinguished weights are disjoint from the marked ones and exceed half the total in every case.

Write $D$ and $D_P$ for upper bounds on the two partitions at $m=34$ and temperature parameter $b$. In both cases
$$
 Z_{34}(b,g)\le C+(M-S)^t.
$$
Indeed replacing every other weight by its floor, zero for an unmarked competitor, and transferring the difference to the largest weight can only increase a convex power sum. The code takes the right side rounded upward for $D,D_P$. For ordinary length 132 the total weight excluding the distinguished eigenstate at $b$ is bounded by
$$
 W=C+\max\{R^t,3[(y_*+R/3)^t-y_*^t]\},\qquad R=M-1-S,
$$
by the proof of Lemma 2 with power $t$.


Upper bounds for powers $x^t$ use the grid point strictly above the value, subtracting one grid step where a lower bound is required. We get
$$
 D<1.063590,\qquad D_P<1.016934,\qquad W<0.000025013.
$$

### C. Splitting the spatial remainder

At $b$ use the order-four rotation group consisting of the identity and half-turns about the three Cartesian axes. Its trivial character contributes the invariant part to the trace at length 34. Its other three real characters contribute identical spectral lists, since rotations permute the axes and commute with the spatial operator. Consequently the positive list of nonzero eigenvalues of $X_b^{34}$ has a part of mass at most
$$
 J_0=\frac{D+3D_P}{4}
$$
and the rest consists of equal triples. Here the mass of the first part is the trace against the group average, and $Z_{34}(b,P)$ is the same for any of the three axes.

Write $v=0.99999$. We have $D/2<v<1$ and
$$
 v^{132/34}+(D-v)^{132/34}<1.
$$
Thus the largest entry is greater than $v$, since otherwise the left side bounds $Z_{132}(b)$ by convexity, whereas the ordinary trial makes this trace exceed one. This entry is simple and belongs to the first part. Let $w$ be the remaining mass of that part. Then $0\le w\le J_0-v$ and the other part has mass at most $D-v-w$.


For $u=66/34$, the spatial remainder at length 66 divided by its leading weight is bounded above by
$$
 r=\max_{w\in\{0,J_0-v\}}
 \left\{(w/v)^u+3[(D-v-w)/(3v)]^u\right\}.
$$
Indeed merging weights increases a power sum, and the resulting function is convex in $w$. Rounding $J_0$ upward is safe since it extends the interval over which the maximum is taken, with $J_0<D$. Therefore
$$
 1-P(66,b)\le1-(1+r)^{-2}<0.00338,\qquad
 1-T(132,b)\le1-(1+W)^{-2}<0.0000501 .
$$
These are the only new inputs to §7.

### D. Propagation and check

Starting at these two decimal upper bounds, round (12) upward on a $10^{-110}$ grid. In order, four windows from 132 through 2,112 have $2q+3p'$ bounded above by
$$
 0.000171,\quad 1.86\cdot10^{-8},\quad
 2.76\cdot10^{-16},\quad 7.34\cdot10^{-32}.
$$
Each such upper bound $z$ satisfies $z\exp(0.266b_j)<2(1-z)^2$ at $b_j=2^j b$, for $j=0,1,2,3$. After four updates we have $p<1.17\cdot10^{-35}$, $q<2.70\cdot10^{-63}$. The invariant (14) with rate $0.266$ starts at $6\cdot10^{-63}$ with $b_4=537.6$. The rest of §7 now proves Theorem 7.


All these files are included in the study directory. Run `python3 sharp.py` for the rational inequalities. To regenerate the finite data, run the same thermal command as in §9 and `uv run --python 3.12 sharp_trial.py` instead of the original trial command. The supplementary check `uv run --python 3.12 sharp_independent.py` verifies 48 residues by the separate fixed-bond calculation, including all charged and neutral half-turn trials. The additional Lean lemma `StudyTriplets.convexBudget` assumes the two elementary convexity inequalities for the power function and proves the budget bound used for the 132-site estimate. In its notation $3u=R$ and $k$ bounds both candidate increments in the maximum. If $s$ is the total excess weight and $c$ is the increase in the power sum, the conclusion is $3uc\le ks$. This implies $c\le k$ since $0<R$ and $s\le R$. The two input inequalities follow for $f(x)=x^{16/5}$ from the nondecreasing derivative and convexity on the nonnegative axis. The spatial splitting argument is a written proof.

For the twisted trials, run `uv run --python 3.12 pi_words.py`. This uses the full spin basis at lengths 4 and 6. The test applies the Hamiltonian with a negative seam hopping sign and checks all signed translations, including the charged sector after one full turn. Replacing $J$ by $-J$ in the test has no effect on the quadratic quantities.

## 11. Closing the short periodic lengths

**Theorem 8.** For the untwisted periodic Hamiltonian of §1 with $2\le L\le131$ the gap exceeds $0.32$. Consequently Theorem 7 gives the single lower bound $0.266$ for **every** periodic length $L\ge2$ at unit coupling.

For $L=2$ the two bonds in the displayed sum of §1 give twice the single-bond Hamiltonian, so the gap is two. For $L=3$ the Hamiltonian equals $(\mathbf S_{\rm tot}^2-6)/2$. Spin addition gives one singlet and a triplet sector at energy one above it. It remains to treat $4\le L\le131$. We use $\beta=21/2$ and the same shift as in §3.

### An upper estimate retaining cancellation

Use the direct partition upper bounds of §5 for $4\le L\le12$. At larger lengths take (9) in each of the four lists from (6), improving the bound for $V_L$ as follows. For its positive ray, use §5 again with endpoint $r=0.695$ and polynomial coefficients in increasing order
$$
 (5725235,-133738476,-258625222,699640456,1000000000).
$$
The shifted coefficients are positive and the test against moments 4 through 12 passes. Thus $-0.858231\le x\le r$ for each entry $x$ of the $V$ list.

For odd $L$, take the remainder $P$ of $x^{L-4}$ modulo
$$
 (x-r)(x+0.8033)^2(x+0.3912)^2
 (x-0.04)^2(x-0.4548)^2 .
$$

The remainder polynomial interpolates values and, at the double roots, first derivatives. The Hermite error $x^{L-4}-P(x)$ equals the displayed product times the ninth derivative of the power function at an intermediate point divided by $9!$ away from these nodes, and vanishes at the nodes. The derivative is nonnegative on the real line since $L-13$ is even. The product is nonpositive on the required interval. We obtain
$$
 V_L=\sum x^L\le \sum x^4 P(x),
$$
where the right side requires only the known signed moments through order 12.

For even $L$ put $s=x^2$, $R_0=0.858231^2$. Use the remainder $Q$ of $s^{(L-4)/2}$ modulo
$$
 (s-R_0)(s-0.044)^2(s-0.404)^2.
$$
The fifth derivative of this power is nonnegative on $[0,R_0]$. Thus $V_L\le\sum x^4 Q(x^2)$, again using only available moments. In each parity take the better of this new upper bound and (9). This is an application of classical Hermite interpolation to earlier four-twist moment estimates. Signed-moment refinements for this problem are already in the work of amachino and Awasthi cited in §1. In the odd case, replacing all moments by absolute bounds would lose the benefit of a large negative contribution.

### Upper bound on every excited weight

Write $M$ for the resulting upper bound for $Z_L(\beta)$. Let $g$ be the lower bound on one weight provided by the unmarked trial as in §3. In the excitation trials use the positive frequency indices $k=\lfloor L/2\rfloor,\lfloor L/2\rfloor-1,\ldots$ down to one, stopping after at most 12 indices. The phases now have momentum $2\pi k/L$. Include each reflected momentum once, counting a self-reflection once in all. The formulas (4) work without the parity assumption. In the cosine sums a separation $j$ with $0<2j<L$ occurs twice, and the endpoints $j=0$ and, when present, $j=L/2$ occur once.

The trial table stores each integer from (4), the unmarked norm squared and its bond numerator after dividing by $2^{\max(0,18L-108)}$ and flooring. Each scaled number therefore belongs to the interval from its stored value to that value plus one. The checker uses these intervals, combines each with a cosine interval by all four endpoint products, proves positive denominators, and rounds the upper bounds on shifted excitation energies up to the next millionth. Entries for which $\beta$ times that bound would exceed 16 are omitted. The other entries give floors $y_i$ as in Lemma 2. The program checks that $g>0$, $M<2g$ and $R=M-g-3\sum_i y_i\ge0$. Thus the eigenstate in the zero-momentum sector furnishing $g$ is the unique ground state. Each other weight is either at most $R$, or belongs to one of the disjoint triples and is at most $y_i+R/3$. Hence
$$
 e^{-\beta\gamma_L}\le z_L=
 \frac{\max\{R,\max_i y_i+R/3\}}{g}
$$
with maximum over no floors taken as zero. The largest of these computed bounds is at length 13, strictly between $0.0336799941$ and $0.0336799942$, and its product with $e^{0.32\beta}$ is less than one. This proves Theorem 8.

For replay put `finite.py`, `finite_data.json` and `finite_trial.py` alongside the main certificate and run `python3 finite.py`. Full regeneration also uses the thermal command in §9 and `uv run --python 3.12 finite_trial.py`, the latter for all 128 rows of the scaled trial data. No rotation is included in the short-length conclusion.

## 12. Tracking spin through the iteration

**Theorem 9.** At every integer length $L\ge128$, with any spin rotation across the seam, the spin-one gap at unit exchange exceeds $0.340$.

We now split the excited thermal mass into two parts. Only one part can concentrate on a single state. A second transfer operator controls precisely that part when the length grows. Along the way we can reuse excited-state trials on several successively longer rings. For a separate input we compute variances in a larger matrix-product state. Temple's inequality then places a lower bound on the energy to within about two millionths of a trial on a ring of length 64. This precision matters in comparing Gibbs weights at different lengths.

### A. The two masses

Keep $a,\beta$ as before. Write $E_n$ for the ground energy, $G_n(b)=e^{-b(E_n+an)}$ and $r_n=Z_n(b)/G_n(b)-1$ for untwisted even lengths. In the iteration $r_n<1$, so the ground state is unique and invariant under $SO(3)$. Let $s_n$ be the part of $r_n$ in the invariant subspace of the four rotations of §10C. In particular $s_n$ need not consist just of singlets. The remaining three sectors have identical lists of energies. For the half-turn $P$ about $z$, put
$$
 Y_n(b)=\operatorname{Tr}\big[P^{\otimes n}e^{-b(H_n+an)}\big].
$$
Conjugacy and the group average give
$$
 Y_n/G_n=1+(4s_n-r_n)/3.
 \tag{16}
$$

For integer $m\ge n$ and $\alpha=m/n$,
$$
 |Y_m(b,g)|\le Y_n(b)^\alpha
 \tag{17}
$$
when the seam is a rotation $g$ about $z$. Indeed put $P$ before the product inside each local trace in the kernel proof of Lemma 4. The kernel is again bounded, real and symmetric. It commutes with the subgroup rotating about $z$ since this subgroup commutes with $P$. Its $m$th moment with the seam gives the Gibbs trace with both insertions. Absolute values and the sequence norm inequality give (17), as $n$ is even. The analogous bound on $Z$ is already in §7.

Suppose $0\le s_n\le s\le r<1$, $r_n\le r$ and $n\le m\le2n$ with $m$ even. Given an upper bound $v$ for $G_n(b)^\alpha/G_m(b)$, we may take
$$
 R=v(1+r)^\alpha-1,\qquad
 S=\frac v4\left[(1+r)^\alpha+3(1+(4s-r)/3)^\alpha\right]-1
 \tag{18}
$$
as upper bounds on $r_m,s_m$ provided $R<1$. The first bound ensures uniqueness. For the second add the $Z$ bound to three times (17) and use (16). The bracket is increasing in $s$. Its derivative in $r$ is nonnegative for $s\le r$, so increasing $r$ first and then $s$ is valid.

### B. Changing the temperature

On length $m$ suppose the relative weights in some disjoint triples of nontrivial sectors have respective per-entry floors $z_i$. A triple is made of one entry from each of the three nontrivial sectors. We may use each trial of §11 to reserve one such triple.

Indeed in that momentum space the eigenvalue occurs in a spin-$j$ representation with $j\ge1$ because magnetic number $-1$ occurs. The axial half-turn acts nontrivially, hence all three nontrivial characters occur by permuting axes. Neither the trial nor the first excitation needs to have total spin one.

For $q>1$ put
$$
 C=3\sum_i z_i^q,\quad F=R-3\sum_i z_i,\quad
 U=\min(S,F),\quad z_*=\max_i z_i .
$$
The new upper bounds at $qb$ are
$$
 s'=U^q,\qquad
 r'=C+\max_{u\in\{0,U\}}
 \left\{u^q+3[(z_*+(F-u)/3)^q-z_*^q]\right\}.
 \tag{19}
$$
With no marks take $z_*=0$. To prove this, fix $u=s_m$. Its contribution after raising to $q$ is at most $u^q$. There is mass at most $F-u$ for increments of triples, including unmarked triples of floor zero. Lemma 2 with exponent $q$ places it all at the largest floor for an upper bound. Convexity in $u$ gives the two endpoints. Keeping $U$ small is essential for the gain from the factor three in this estimate.

### C. Spatial control

Let $e$ bound the sum of the other spatial weights relative to the largest at **length $n$ and inverse temperature $2b$**. Here the weights are $|\lambda|^n$ from $X_{2b}$. We use $e<1$. The leading eigenvalue is simple, positive and fixed under rotations as in §7. For even $m$ we have $Z_m(2b)\ge Z_n(2b)^\alpha/(1+e)^\alpha$. Thus in (18) we can take
$$
 w=(1+e)^{\alpha/2},\qquad
 d=w^2(1+r)^{2\alpha}-1,\qquad
 v=w(1+d^2/2).
 \tag{20}
$$

Indeed $Z_m(2b)\ge G_n(b)^{2\alpha}/w^2$, so the physical purity at $(m,b)$ is at least $1/(1+d)$. The largest normalized weight is at least the purity. This gives $r_m\le d$, hence $Z_m(2b)\le G_m(b)^2(1+d^2)$, proving (20).

In a full doubling $m=2n,\ q=2$, we update $e$ as well. Once $r'$ in (19) is available, take
$$
 I=(1+e)^4(1+r')^2,\qquad e'=\left(\frac{(I-1)I}{2}\right)^2 .
 \tag{21}
$$
Indeed §7 gives
$$
 P(n,4b)\ge P(n,2b)^2 T(2n,2b)\ge1/I .
$$
For normalized spatial weights at $(n,4b)$ the largest $x$ is at least $1/I$ and $2x(1-x)\le1-1/I$. The relative tail after doubling the length is at most $((1-x)/x)^2$, proving (21).

### D. New ground-state enclosures

Our additional trial has virtual dimension 114. For length $m$ use the amplitudes $\operatorname{Tr}(J A_{s_0}\cdots A_{s_{m-1}})$, with $J=1$ untwisted and $J_{i,h}=(-1)^{h-(l_i-1)/2}$ diagonal for the half-turn. The odd virtual spin labels $l_i$ have multiplicities $9,8,5,3,1$ at $1,3,5,7,9$. Here $h=(d+l_i)/2$ as in §3. Use the tensors of §3 with the symmetric table `params114.json`, negating the parameter for $l_i>l_j$. Entries within each equal-label block may be nondiagonal. These integers were chosen by numerical minimization of a trial energy density. No optimization claim enters the proof.

Write $W(F)=\sum_{u,v}F_{uv}A_{u_1}\cdots A_{u_d}\otimes A_{v_1}\cdots A_{v_d}$ for an operator on $d$ sites. With $h$ now denoting one physical bond, set
$$
 T=W(I_3),\quad O=W(h),\quad B=W(h^2),\quad
 C=W(h_{12}h_{23}+h_{23}h_{12}).
$$
For these calculations only let $[X]=\operatorname{Tr}((J\otimes J)X)$. With $D_j=\sum_{i=0}^{j-1}T^i O T^{j-1-i}$ the norm squared, energy numerator and second moment numerator are respectively
$$
 [T^m],\qquad m[O T^{m-2}],\qquad
 m[B T^{m-2}+ C T^{m-3}+ O D_{m-3}].
 \tag{22}
$$
The square sums coincident bonds, overlapping neighboring bonds in both orders and disjoint ordered bonds with $m-3$ possible separations. These formulas hold with the twist since $J A_s J^{-1}=(-1)^s A_s$. Moving $J$ around the trace rotates the crossed sites, moving the seam to any desired cut. Simultaneous rotation on both sites fixes the bond. Every summand of the second moment leaves an unused cut, so the seam can always be kept away from the inserted operator.

Here are details enabling small matrices to certify (22). On the virtual labels $(i,h)$ define raising $R|i,h\rangle=2(l_i-h)|i,h+1\rangle$, lowering $D|i,h\rangle=h|i,h-1\rangle$ and weight $H|i,h\rangle=(h-l_i/2)|i,h\rangle$. The checker verifies
$$
 [R,A_s]=-2A_{s-1},\qquad [D,A_s]=-2A_{s+1}
$$
using zero beyond the three labels. The charge rule gives $[H,A_s]=-s A_s$.

Thus each of $T,O,B,C$ commutes with
$$
 R\otimes1-1\otimes D,\qquad D\otimes1-1\otimes R,\qquad
 H\otimes1-1\otimes H .
$$
Indeed commuting the first operator through $W(F)$ inserts, up to a common scalar, the commutator of total physical lowering with $F$. The same holds for raising and weight, and all four $F$ are rotation invariant. These generators are the usual spin algebra with the first two rescaled by $\sqrt2$, acting on the tensor product of spins $l_i/2,l_j/2$ in each pair. For the second spin the raising and lowering generators are interchanged and negated and weight is negated.

At integer highest weight $K$ there is one copy for each pair $x=l_i,y=l_j$ with $|x-y|\le2K\le x+y$. With $d=K+(x-y)/2$, a vector at the top of the copy is
$$
 \sum_{t=0}^{x-d}2^t\binom{x-d}{t}\,
 |i,d+t\rangle\otimes|j,t\rangle .
$$
Its weight and annihilation by the first generator follow directly. The copies exhaust the product by spin addition. In each row the coordinate at $t=0$ reads off the coefficient of this vector. Thus one can form and multiply just the matrices on highest vectors. In taking the trace each such block has multiplicity $2K+1$ without twist and factor $(-1)^K$ with twist, the sum of $(-1)^M$ over weights $-K\le M\le K$. The latter sign on each weight equals the action of $J\otimes J$.

Using 224-bit real balls for the compressed matrix products, `variance.py` verifies the following entries of `means.json`. The columns are the floors of $10^{12}$ times the unshifted expectation $\mu$ and variance $V$, respectively.

| $m$ | Seam | Mean | Variance |
|---|---|---:|---:|
| 56 | identity | $-78483121727706$ | 367600 |
| 56 | half-turn | $-78483100919518$ | 364831 |
| 64 | identity | $-89694982277116$ | 422151 |
| 512 | identity | $-717559827401231$ | — |

At 56 and 64 let $M$ be the upper bound of §11 at $\beta$. It applies to the half-turn as well by (5) and the even length. Write $\mu^+$ for the upper trial endpoint and $g$ for a lower bound on $\exp[-\beta(\mu^++am)]$. The checker verifies
$$
 (M-g)e^{0.22\beta}<g.
$$
The second eigenvalue therefore exceeds $\mu+0.22$, counting multiplicity. Temple's inequality gives $E_m\ge\mu-V/0.22$ with the corresponding seam. Indeed $(H-E_m)(H-E_1)$ is positive semidefinite for the first two spectral values $E_m,E_1$. For untwisted even lengths $64\le m\le512$ we get
$$
 -A\le E_m/m\le-c,\qquad A=1.40148413,\quad c=1.401484037 .
 \tag{23}
$$
The endpoints follow at 64 and 512 respectively. Between them, $E_m/m$ increases weakly with even length by $Z_m(b)^{1/m}\le Z_n(b)^{1/n}$ for $m\ge n$ even, taking $b$ to infinity.

### E. Initialization and numerical verification

At length 64, inverse temperature $\beta$, start with $R=S=M/g-1$, using the 64-site trial of §12D. We use (19) four times. The pairs after each such update, listed as length and inverse temperature in units of $\beta$, are
$$
 (64,1.4),\qquad (92,2.25),\qquad (128,3.9),\qquad (256,7.8).
$$
Between updates use (18) first with $v=e^{bm(A-c)}$ by (23), then with (20). At each length use the shifted floors $y_i$ of §11, allowing up to 22 positive frequency indices instead of 12. At incoming inverse temperature $b=t\beta$ take lower bounds on
$$
 z_i=y_i^t \exp[-b m(A-a)]
$$
by (23). These still bound the weights relative to ground from below. The length-256 row uses exactly the same defect, formula (4) and integer scaling as the earlier rows. There is no change of tensor in the excitation trials.

At lengths $n=92,128$ obtain $e$ independently using the following bound, switching just here to the energy shift $c$ from (23). With $b$ the inverse temperature after (19), at length 56 and inverse temperature $2b$ an upper bound for the shifted thermal trace is
$$
 e^{-2b(\mu^--V^+/0.22+56c)}+(M-g)^{2b/\beta}.
$$
Here minus and plus indicate the respective lower and upper endpoints. The first term bounds the ground weight. The other weights at $\beta$ sum to at most $M-g$ before the increase of the shift. Call the resulting bounds, with upward rounding, $D$ untwisted and $D_P$ at a half-turn.

The 512-site ordinary trace exceeds one by the strict variational bound with shift $c$. As in §10C, the checker shows
$$
 v_0^{512/56}+(D-v_0)^{512/56}<1,\qquad
 v_0=0.99999999999,\qquad D/2<v_0<D.
$$
Hence a leading spatial weight at length 56 exceeds $v_0$. Put $w_0=(D+3D_P)/4-v_0$. The checker verifies $0\le w_0<D-v_0$. Exactly the splitting of §10C gives the valid bound
$$
 e=\max_{x\in\{0,w_0\}}\left\{
 (x/v_0)^{n/56}+3[(D-v_0-x)/(3v_0)]^{n/56}\right\}.
 \tag{24}
$$
The relative tail is unaffected by changing the energy shift back. We obtain $e<4.327\cdot10^{-6}$ and $e<7.544\cdot10^{-8}$ respectively.

For the transition from 128 to 256 update $e$ by (21). From 256 onward double length and inverse temperature together by (18)–(21) with no further marks. The following bounds give the scale of the finite calculation.

| Length | $b/\beta$ | $r$ below | $s$ below |
|---|---:|---:|---:|
| 64 | 1.4 | 0.015574 | 0.001424 |
| 92 | 2.25 | 0.000549 | 0.000054 |
| 128 | 3.9 | $8.263\cdot10^{-7}$ | $7.646\cdot10^{-8}$ |
| 256 | 7.8 | $6\cdot10^{-13}$ | $6\cdot10^{-14}$ |
| 512 | 15.6 | $5\cdot10^{-25}$ | $2\cdot10^{-26}$ |
| 1024 | 31.2 | $2.8\cdot10^{-49}$ | $2\cdot10^{-51}$ |

The rational replay uses `sector.py`. It bounds powers with the integer root test of §7 and rounds the updates at 256 and beyond upward on a $10^{-210}$ grid. It verifies at 1024 that
$$
 t=\max\{10r/7,\ 20s,\ 100e\}<10^{-6},
 \qquad t e^{0.340 b}<1.
 \tag{25}
$$
In particular the following assumptions hold, and we maintain them by replacing $t$ by $t^2$ at each doubling,
$$
 r\le 0.70t,\qquad s\le 0.05t,\qquad e\le0.01t .
 \tag{26}
$$
Indeed in (20) we get $d\le2.83t$ and $v\le1+0.0101t$. Therefore (18) gives $R\le1.42t$ and $S\le0.12t$. By (19) with no marks,
$$
 r'\le R^2/3+S^2<0.70t^2,\qquad s'\le S^2<0.05t^2 .
$$
In (21), $I\le1+0.041t$ suffices to finish the step.

### F. All lengths and all rotations

Now allow any integer $n\le m\le2n$ and any seam $g$, choosing its axis as $z$. Write $G_m(b,g)$ for the new ground weight. By the leading spatial character argument of §7, now in relative weights,
$$
 Z_m(2b,g)\ge Z_n(2b)^\alpha\frac{1-e}{(1+e)^\alpha}.
$$
Indeed the leading contribution has coefficient one and the rest in absolute value relative to it is at most $e^\alpha\le e$. Thus $G_n(b)^\alpha/G_m(b,g)$ is bounded by the same (20) with $w=(1+e)^{\alpha/2}/\sqrt{1-e}$. Consequently $d\le2.84t$, $v\le1+0.016t$, and the excited weight relative to ground is at most
$$
 v(1+r)^2-1<1.43t.
$$
In particular the ground state is unique. Axial magnetic number is conserved and time reversal takes it to its negative, since in the Cartesian basis conjugation negates each spin matrix while preserving every real bilinear coupling. The ground state thus has magnetic number zero. Every eigenstate of odd magnetic number has an orthogonal partner at the same energy, so its relative weight is below $0.715t$.

For the subspace of even magnetic number use the trace $(Z_m+Y_m)/2$ with the seam. Subtracting the ground term, (17) bounds its remaining relative weight by
$$
 \frac v2[(1+r)^2+(1+(4s-r)/3)^2]-1<0.56t .
$$
Indeed the power mean with exponent $1\le\alpha\le2$ is bounded by that with exponent two, the latter being at least one. Monotonicity in the two bounds follows as in (18). Thus every individual excited weight ratio is below $e^{-0.340 b}$ by (25). These intervals cover every integer $m\ge1024$.

For the three preceding windows starting at $n=128,256,512$, the checker verifies
$$
 t=\max\{1000r/921,\ 1000s/86,\ 1000e/85\}<10^{-6},\qquad
 t e^{0.340 b}<1 .
$$
With these bounds, $w\le1+0.128t$, $d\le3.95t$ and $v\le1+0.129t$. The two displays for excited weights give respectively less than $1.972t$ for all and $0.86t$ for even magnetic number. Pairing the odd terms as above gives the same gap conclusion down to 128 sites. $\square$

Combined with Theorem 8, this gives a single gap bound above $0.32$ for the ordinary periodic chain at **every length from two**. The large-ring estimate also suffices for the version of the local gap inequality in §1 with $0.340$ by the same limit. It leaves a substantial interval up to the numerical gap estimate.

### G. Replay

Run `python3 sector.py` alongside the files for §§5 and 11. The comparison in (25) is below $0.725$, and the largest of the three earlier-window products is below $0.999$. For full regeneration, in addition to the §11 commands run `uv run --python 3.12 variance.py` and `uv run --python 3.12 long.py`. The former checks the intervals in `means.json` using Arb with the parameters in `params114.json`. The latter verifies the length-256 floors in `reserve256.json` using Arb and the tensors in §3. Both precision and rounding are tested by requiring a unique integer floor for every enclosure. The rigorous real-ball operations rely on python-flint and FLINT. As an independent check on (22), `three-moments.py` uses direct spin configurations at lengths four and five with both seam signs, testing the norm and the first two moment numerators against the compressed calculation.

## 13. A finer mesh of lengths and temperatures

**Theorem 10.** For every integer length $L\ge1040$ and every seam rotation, the spin-one gap at unit exchange exceeds $0.347$.

We can take a smaller step in length and change inverse temperature by a different factor. In (19) the term $3(R/3)^q$ benefits from the division by three. A large length jump increases $R$ before we can apply this saving. The following argument makes a finer mesh possible without requiring the length to stay divisible by high powers of an integer.

### A. Spatial update for arbitrary steps

At an even length $n$ and inverse temperature $b$ retain the bounds $r,s,e$ of §12, with $e$ at $2b$. Move to any even $m=\alpha n$ with $1<\alpha\le2$ and inverse temperature $qb$, $q>1$. Use (18)–(20) as before. Independently obtain $R_2$ by using (18) and (20) at $2n$ and $b$. Then at length $m$ and inverse temperature $2qb$ a valid spatial bound is
$$
 I=(1+e)^{2q}(1+R_2^2)^q,\qquad
 e'=\left((I-1)I/2\right)^\alpha .
 \tag{27}
$$
Indeed the largest physical weight at $(2n,2b)$ takes at least a fraction $1/(1+R_2^2)$ of the sum, by squaring the relative weights at $b$. Thus
$$
 \begin{aligned}
 P(n,2qb)&=\frac{Z_{2n}(2qb)}{Z_n(2qb)^2}
 \ge\frac{Z_{2n}(2b)^q}{(1+R_2^2)^q Z_n(2b)^{2q}}\\
 &\ge(1+e)^{-2q}(1+R_2^2)^{-q}.
 \end{aligned}
$$
For the first inequality use the contribution of the leading physical state in the numerator and the sequence norm inequality in the denominator. For the second use the largest spatial weight at $(n,2b)$. At $(n,2qb)$ the argument of (21) bounds the sum relative to the leading spatial weight, excluding it, by $(I-1)I/2$. Raising to the power $\alpha$ bounds that sum at length $m$, proving (27).

### B. Calculation to length 1040

Start again at 64 as in §12. Apply (18) and (19) with the same trial and floor rules. The first six updates have the following length and inverse temperature *after* raising the weights, in units of $\beta$,
$$
 (64,1.4),\ (92,2.30),\ (128,3.45),\
 (192,5.4),\ (224,6.6),\ (272,8.4).
$$
As before, for the move to 92 use (23) instead of (20). Use (24) at 92 and 128 with the new temperatures and (27) from the move to 192 onward. Thus the three last rows replace the single 256-site row of §12. The additional excitations at 192, 224 and 272 use the same tensors and integer scaling. The relative floor totals $3\sum z_i$ in these rows exceed $3.49\cdot10^{-6}$, $7.14\cdot10^{-10}$ and $4.38\cdot10^{-12}$ respectively.

Continue by (18)–(20) and (27) without further marks. In every step the length factor is the ratio of successive lengths. The following table gives upper bounds at 272 and the subsequent lengths, with $q$ the factor on the preceding inverse temperature.

| $m$ | $q$ | Bound on $r'$ | Bound on $s'$ | Bound on $e'$ |
|---|---|---|---|---|
| 272 | $14/11$ | $4.97\cdot10^{-14}$ | $2.86\cdot10^{-15}$ | $1.87\cdot10^{-15}$ |
| 320 | 1.16 | $3.83\cdot10^{-16}$ | $2.26\cdot10^{-17}$ | $5.60\cdot10^{-18}$ |
| 384 | 1.21 | $2.21\cdot10^{-19}$ | $1.04\cdot10^{-20}$ | $2.50\cdot10^{-21}$ |
| 456 | 1.20 | $4.08\cdot10^{-23}$ | $1.47\cdot10^{-24}$ | $4.25\cdot10^{-25}$ |
| 544 | 1.20 | $1.36\cdot10^{-27}$ | $3.64\cdot10^{-29}$ | $1.05\cdot10^{-29}$ |
| 648 | 1.20 | $5.70\cdot10^{-33}$ | $1.09\cdot10^{-34}$ | $3.74\cdot10^{-35}$ |
| 768 | 1.19 | $4.25\cdot10^{-39}$ | $5.64\cdot10^{-41}$ | $1.94\cdot10^{-41}$ |
| 896 | 1.17 | $1.27\cdot10^{-45}$ | $1.17\cdot10^{-47}$ | $3.81\cdot10^{-48}$ |
| 1040 | 1.17 | $2.93\cdot10^{-53}$ | $1.75\cdot10^{-55}$ | $1.10\cdot10^{-55}$ |

Run `python3 mesh.py` alongside the §12 files. The program uses rational bounds with the same rules for reserving floors and integer root tests on a $10^{-94}$ grid for the mesh. At length 1040 it verifies
$$
 t=\max(r,25s,250e)<10^{-6},\qquad t\exp(0.347 b)<0.958 .
 \tag{28}
$$
Run `uv run --python 3.12 marks.py` to regenerate `marks.json`. This checks the scaled floors from (4) for all three new lengths. The option `--integers` selects full integer products in place of Arb enclosures.

### C. An infinite mesh

Maintain
$$
 r\le t,\quad s\le0.04t,\quad e\le0.004t,\qquad
 0<t<10^{-6},\qquad t\exp(0.347 b)<1 .
$$
Take $q=1.1$ and $m=2\lceil0.55 n\rceil$ so $1.1\le\alpha\le1.102$. The successor parameter is $t^q$. We give details for the decimal comparisons. For $1\le c\le2$ and $u\ge0$, $(1+u)^c\le1+cu+u^2$ by the second derivative. The same estimate holds for $-10^{-6}\le u<0$ and $1\le c\le1.102$.

In (20), $w\le1+0.00221t$, $d\le2.22t$, $v\le1+0.00222t$. Using the simultaneous upper bounds for $r,s$ in (18), where the term linear in $r$ cancels in the bound on $S$, we may take
$$
 R=1.1044t,\qquad S=0.047t.
$$
In (19) with no marks the objective $u^q+3((R-u)/3)^q$ decreases through $R/4>S$. Hence $r'\le3(1.1044/3)^q t^q<t^q$ and $s'\le0.047^q t^q<0.04t^q$. For the separate doubling in (27), $R_2\le2.01t$. This gives $I\le1+0.00881t$ and $e'\le(0.0045t)^\alpha<0.004t^q$. These comparisons can all be made with rational coefficients by bounding the positive higher terms after division by $t$ at $t=10^{-6}$.

Finally for every length in $[n,m]$ and any seam, the correction to $w$ in §12F gives $v\le1+0.0043t$, using $(1-e)^{-1/2}\le1+e/2+e^2$. The full excited weight relative to ground is at most $1.11t$. Each odd magnetic state contributes at most half this by the time-reversal pairing. For the even magnetic states the corrected half-sum of traces is at most
$$
 (1+0.0043t)(1+1.102\cdot0.36t+t^2)-1<0.41t,
$$
where the linear term before multiplying by $v$ has coefficient at most $1.102(r+2s)/(3t)$. Every individual excited weight relative to ground is therefore below $t$. The consecutive intervals cover all integers from 1040 on. This proves Theorem 10. $\square$

## 14. Counting pairs before changing temperature

**Theorem 11.** For every integer $L\ge2304$, including odd lengths, and any proper rotation on the closing bond, the ground state is simple and the gap at unit exchange is strictly greater than $49/125=0.392$.

The numerical target in the [Big O comparison](https://bigospeedrun.com/other/haldane-gap) is the infimum on even periodic rings from 2304 on. For scale, the excess over $0.37$ removes about 54 percent of the distance from that bound to the numerical estimate $0.41048$. We do not obtain $0.392$ for all short rings.

### A. Dependencies and idea of the argument

Use [skudo492, base proof and addendum](https://github.com/skudo492/spin-one-haldane-gap/tree/287420798d863638ce243ad21aa7180af0aa4bbe), abbreviated [S]. The addendum obtains $0.37$ for even periodic rings from two on and for all rotations from 2304 on. [M. Lutz's method](https://github.com/lm1909/CertifiedGaps/blob/08935cd3bd39d3cc4d74002d900c43e3477cee7e/code/models/spin1_all_lengths/METHOD.md) gives $0.35$ on all ordinary rings. In particular we use the multiplicity theorem in [S, addendum, §2], following Lutz and the [spin-two project](https://github.com/yuand17/Computer-Assisted-Proof-of-Spin-2-Haldane-Conjecture/blob/060ed850fb1cf0687dbc50a6eb8571140ea6b46d/paper/spin2-en.tex). For the ordinary even ring the first excited energy occurs at least three times. This is much stronger than exhibiting trial vectors in three magnetic sectors.

We also use the thermal trace estimate of [S, base, §4], the length-112 moments of its variance appendix and the pressure method of the two papers. The uniform calculation below starts afresh at 112. Our changes are to reserve *pairs* of excitations there, couple a continuum of possible first energies to forced second levels, then use a long series of momentum-resolved lower bounds on populations. The proof in §§12–13 is separate. Its ground-energy estimates are used again here.

### B. The pair spaces

Set $n=112$. The pair trial uses the 26-dimensional matrices $A$ of §3. Number bonds $1,\ldots,n$, with insertion $a$ just after site $a$. Put two virtual matrices $U,V$ on distinct bonds $a<b$ in the cyclic trace. For a fixed ordered pair of matrices, sum these physical vectors with coefficients
$$
 (-1)^{a+b}\exp(i\pi j(a+b)/n)\sin(\pi r(b-a)/n).
 \tag{29}
$$
Let $j=0,\ldots,6$. A row below gives a combination of ordered pairs. Use $r=1+((j+s)\bmod 2)$ and the next integer of that parity. For $s=2$ and $j\le3$ include a third such integer. Omit $j=0$ for $s=0$.

| $s$ | Insertion | Magnetic number | Multiplicity used at one momentum |
|---|---|---:|---:|
| 2 | $X\otimes X$ from §3 | $-2$ | 5 |
| 1 | $D\otimes B-B\otimes D$ | $-1$ | 3 |
| 0 | $D\otimes C-B\otimes B+C\otimes D$ | 0 | 1 |

Here the tensor sign just indicates the two insertions. To define $D$ use virtual matrices $L,R$ with entries $L_{h,h-1}=l+1-h$ and $R_{h,h+1}=h+1$ within a multiplet of size $l+1$, $0\le h\le l$, omitting out-of-range entries. Use the following integer projection of $256X$. For each pair of multiplets of labels $l,l'$ differing by at most two, take the allowed entries $h,k=h+1+(l'-l)/2$. Write $v_h=1,h+1,(h+1)(h+2)/2$ according as $l'<l$, $l'=l$, $l'>l$. In this rectangle put
$$
 D_{hk}=v_h\left\lfloor\frac{256\sum_u X_{u,k(u)}v_u}{\sum_u v_u^2}+\frac12\right\rfloor ,
 \qquad B=[L,D],\qquad C=[L,B].
$$
Other entries of $D$ are zero. There is no covariance requirement on $X$ in the first row.

To check spins, extend $A$ by zero outside its physical range. Direct integer products give
$$
 [L,A_i]=-A_{i-1},\quad [R,A_i]=-2A_{i+1},\quad
 [R,D]=[L,C]=0,\quad [R,B]=2D,\quad [R,C]=2B .
$$
Commuting around the trace shows that total $S^+/\sqrt2$ acts by $[L,\cdot]$ on the insertions, summed over them, and $S^-/\sqrt2$ by $[R,\cdot]/2$. Thus $D,B,C$ carry the spin-one representation, in order from weight $-1$ to $1$. The last two combinations in the table are killed by the lowering operator, so consist entirely of the indicated spins. The first has only spins at least two.

Ordinary translations multiply the terms by a common phase, up to the choice of translation direction. Crossing the cut incurs $(-1)^{j+r+1}=(-1)^s$ from the sum and difference coordinates, canceled by exchange of the two insertions. The momentum label is therefore $j$ up to sign, and for $j>0$ complex conjugation gives another orthogonal space. None of the momenta are near $\pi$. In particular these spaces are disjoint from both energy levels used in each of the sectors of §14D. At the same momentum the three rows are separated by total spin. The SU(2) copies are counted by restricting the Hamiltonian to a fixed magnetic number in each allowed spin representation and restoring its copies. An eigenvalue in magnetic number $-2$ gives at least five copies even if the spin exceeds two. The unique ground state is invariant under rotations and translations up to phase. The included singlets have nonzero, non-self-conjugate momenta, hence miss the unique real ground state. Uniqueness on this ring also follows from the trace and ground bounds below.

### C. Matrices, normalization and independent tests

Let $G$ and $H$ denote the Gram matrix and the matrix of one fixed physical bond in a trial list at fixed $s,j$, indexed by $r$. Translation gives $nH$ for the total energy matrix. We can contract the last two rows against just the **first** ordered summand on the other side. Both $G,H$ then acquire the same factor $1/(3-s)$. Indeed for each pair of bonds the map from the abstract tensor product of the two spin-one spaces to the physical chain intertwines rotations by the commutator identities. Its projection to spin $s$ equals the image of the corresponding spin projection. In the weight $-s$ subspace, the spin-$s$ copy has a unit vector proportional to the displayed combination, with squared norm $3-s$ before normalization. The first summand has coefficient one in this combination. Every individual bond commutes with the spin projection. This argument does not assign a definite momentum to the single ordered summand.

For reproduction use the following transfer rule. In the two layers expand (29) and its complex conjugate. Take a site transfer $\sum_i A_i\otimes A_i$ and a bond insertion on each layer with a mark, an identity otherwise. In the two-site energy transfer replace the two site transfers and their intervening insertion by
$$
 \sum_{i,j,k,l} h_{ij,kl}
       (A_i U A_j)\otimes(A_k V A_l),
$$
where $U,V$ here denote the intervening mark or identity in each layer. The cost need only be linear in the length for each choice of $j,r$ and the other mode. Keep four states per layer. Initially no mark is present. At the first mark $a$, store the phase $(-1)^a\exp(i\pi ja/n)$ times each of $\cos(\pi ra/n)$ and $\sin(\pi ra/n)$. At the second mark $b$ combine with the analogous phase times $\sin(\pi rb/n)$ and $-\cos(\pi rb/n)$ respectively. This gives a completed state by sine subtraction. Keep only two completed layers in the trace. Charge difference between the layers determines the small blocks to multiply. Divide each site matrix by $2^9$, $X$ by $2^{12}$ and each of $D,B,C$ by $2^{20}$, a common vector scaling within each list.

The file `pairdata.json` records 33 unprojected entries and 96 ordered components. Each real and imaginary part of each contraction differs from its recorded integer times $10^{-20}$ by at most $10^{-20}$. Diagonals are real after projection, as are the $j=0$ data. Use the Hermitian transpose for reverse entries. To certify a strict upper bound $u\,10^{-6}$ on the $k$th shifted energy, take the first $k$ modes and check
$$
 (u-1401482n)G-10^6 n H>0.
 \tag{30}
$$
Also check positive definiteness of the full $G$. For either combination $pG-qH$, form the real symmetric matrix of size $2k$ from its real and imaginary parts in integer units. Subtract $2k(3-s)(|p|+|q|)$ on the diagonal to cover the maximum absolute row sum of errors. Positive leading minors are certified by integer elimination. The min-max principle applied to (30) gives one upper bound at each index, so we may count all these weights simultaneously.

In total the 44 bounds account for 267 energy slots. At $b_0=25/2$ their combined contribution to the shifted trace exceeds $0.00152737$. Replacing the pairs by zero loses some of the accuracy even though none of these states are candidates for first excitation.

### D. Reserve mass for a second level

All energies here include the shift $an$, $a=1.401482$. We detail the finite inputs from [S]. The thermal estimate is
$$
 Z_{112}(b_0)\le 1.00060246^{112}+.738^{112}+4(.544)^{112}
 +5(.714)^{112}+3(.855^{112}+.812^{112})=:Z^+ .
$$
By (23) the weight of the ground state is at least $g=\exp[b_0 n(c-a)]$ and $Z^+<2g$. In magnetic number one and momentum $2\pi(56+i)/112$, take a normalized single-site trial as in [S, variance appendix, `moments112.json`]. These are the upper endpoints $10^9\mu_i^+$ of the trial means, in order $i=0,\ldots,10$.
$$
 \begin{array}{rrrr}
 410299402&432983170&494657440&582615028\\
 686179679&798529220&915573739&1034802705\\
 1154584696&1273787417&1391573687&
 \end{array}
$$
For $i=0,1,2$ the mean is at least $\mu_i^-=\mu_i^+-10^{-9}$ and the respective variance bounds $V_i$ in units of $10^{-9}$ are $282356,287229,309182$. All the mean ceilings give lower bounds $\ell_i=\exp(-b_0\mu_i^+)$ for the leading weight in the indicated sector. Count $c_0=3$ copies at the first momentum, $c_i=6$ at every other one by the spin and conjugate copies. The same copy count applies to the second eigenvalue within each of these sectors, counted with multiplicity. Indeed distinct magnetic-number-one eigenvectors can be taken in orthogonal copies of the spin representations.

Adjoin the pair floors to this list of groups $(\ell,c)$ with their own multiplicities. Let $W=Z^+-g-\sum c\ell$ be the remaining budget. The numerical interval is $0.00286163<W<0.00286164$. Write $\lambda_{i,1},\lambda_{i,2}$ for the two least energies of the indicated sector. In each of the first three groups set
$$
 y_i=c_i(\exp(-b_0\lambda_{i,1})-\ell_i),\qquad
 d_i(y)=-b_0^{-1}\log(\ell_i+y/c_i).
$$
A rise in this first weight forces **another** group to be present at substantial weight. In fact positivity of $(H-\lambda_{i,1})(H-\lambda_{i,2})$ within the sector gives
$$
 (\mu_i-\lambda_{i,1})(\lambda_{i,2}-\mu_i)\le V_i.
$$
Here $H$ includes the shift. Thus for $y_i\ge y$ with $d_i(y)<\mu_i^-$, a floor on each of the $c_i$ copies of the second level is
$$
 b_i(y)=\exp\left[-b_0\left(\mu_i^++\frac{V_i}{\mu_i^--d_i(y)}\right)\right].
 \tag{31}
$$
Use zero otherwise. This increasing lower bound avoids selecting a single separation threshold throughout the calculation.

First restrict $y_i$ to $[0,v_i]$. The following absolute caps use the same test as [S, §7].

| $i$ | $v_i$ | $L_i$ | $U_i$ |
|---:|---:|---:|---:|
| 0 | .00055 | .40788 | .5322 |
| 1 | .00066 | .43106 | .5900 |
| 2 | .00058 | .49105 | .5883 |

Indeed $d_i(v_i)<L_i$, $(\mu_i^--L_i)(U_i-\mu_i^+)>V_i$ with both factors positive, and $W-v_i<c_i e^{-b_0U_i}$. So $y_i\ge v_i$ would force $\lambda_{i,2}<U_i$ and exceed the budget.

Take $q=28.5/b_0$. To bound the sum of the $q$th powers of all excited weights, divide the three cap intervals into 128 equal pieces each. In a box with lower endpoints $u_i$, reserve $c_i$ second levels at the floor $b_i(u_i)$. Discard the box if even the lower endpoint costs more than $W$. For the remaining boxes use
$$
 h(y)=\max\left(0,W-\sum_{i=0}^2(c_i b_i(u_i)+y_i)\right).
$$
Start with the sum $\sum c\ell^q$ for all the original groups and add
$$
 \begin{aligned}
 &\sum_{i=0}^2 c_i\{(\ell_i+y_i/c_i)^q-\ell_i^q+b_i(u_i)^q\}\\
 &\qquad+\max\left\{h(y)^q,\quad
       \max_{(z,k)} k\big[(z+h(y)/k)^q-z^q\big]\right\}.
 \end{aligned}
 \tag{32}
$$
Here $(z,k)$ ranges over every group other than the first three, including the reserved second levels. For fixed $k$ only the largest $z$ matters. The unused weight can all go to an unrestricted single slot or to one equal-weight group, by convexity on the simplex of allocations. Each such group really has equal weights because we count separate spin copies of an eigenvalue, even when only a lower bound on it is known. We never assume that the two Ritz values of a pair trial are equal. They supply separate groups.

Expression (32) is convex in the three variables throughout the box, including its extension by the positive part to infeasible corners. It suffices to take the largest of eight vertex bounds. The checker can use a coarser box with the same rule to skip descendants whenever its bound is already covered. This affects only the speed. Divide the resulting upper bound by $g^q$ to bound the total excited weight *relative* to the ground at inverse temperature $28.5$.

### E. Pressure and longer rings

For a possibly twisted ring let $M_b(n)$ be the sum of excited-to-ground weight ratios and $F_b(n)=2\log Z_n(b)-\log Z_n(2b)$, with the same seam in all traces. Let $R_b$ be the spatial spectral radius in (5). Set
$$
 d_b=2\log R_b-\log R_{2b},\qquad
 P_b(n)\ \ge\sum_{i\ne *}|\lambda_i(b)/R_b|^n,
$$
where $\lambda_i(b)$ are the spatial eigenvalues and $*$ is the simple positive leading eigenvalue. Simplicity follows at each temperature used below by showing the right side is less than one for some even length, first selecting any one eigenvalue of maximum absolute value. Positivity follows from positivity of odd-length traces at arbitrarily large lengths. This one-dimensional eigenspace carries the trivial representation of $SO(3)$. Consequently the normalized rotated trace differs from one by at most $P_b(n)$. On even unrotated rings its difference is nonnegative. The even-ring limit of $F_b(n)/n$ is $d_b$. At finite length $F_b$ is nonnegative and decreasing in $b$ since the mean energy decreases, so $d_b$ has the same properties.

On even ordinary rings the elementary pressure comparisons of [S] are
$$
 F_b(n)\le n d_b+2P_b(n),\qquad
 n d_b\le 2M_b(n)+P_{2b}(n).
 \tag{33}
$$
They follow by separating the leading terms in the logarithms and using $F_b(n)\le2\log(1+M_b(n))$. For any seam and any parity, add $P_{2b}(n)/(1-P_{2b}(n))$ to the first right side. If $F_b(n)\le x\le0.005$, we use
$$
 M_b(n)\le s(x):=\frac{x}{2(1-x)^2}.
$$
Indeed the largest normalized Gibbs weight $p$ is at least the purity, at least $e^{-x}>1/2$. Also $p^2+(1-p)^2\ge e^{-x}$. Solving for $(1-p)/p$ and using $\sqrt{2e^{-x}-1}\ge1-2x$ gives the claim. In particular the ground state is simple.

Use §12E to obtain $P_b(n)$ for every required $25\le b\le200$. In its last two displays put $b$ in place of $2b$, repeating the tests at that argument. For larger inverse temperatures, proceed as follows. Having proved $d_b\le D$, use $d_{2b}\le D$ to bound the spatial residual throughout $[2b,4b]$ at even length $m$ by
$$
 p=\exp(mD)(1+P_{2b}(m))^2-1.
$$
Indeed for $1\le v\le2$, put $z_i=\exp[-2b(E_i+am)]/R_{4b}^{m/2}$. Then $R_{2bv}\ge R_{4b}^{v/2}$ by the power norm inequality and the even-length limit. The normalized thermal trace is at most $\sum_i z_i^v\le(2-v)\sum z_i+(v-1)\sum z_i^2$. The first sum is at most $\exp(mD/2)(1+P_{2b}(m))$ and its square bounds the second. Thus $p<1$ gives a simple leading term and $P_{2bv}(n)=p^{n/m}$ is valid for $n\ge m$ by power norms. We round $p$ upward to a convenient exponential.

In each row of the following array set $b=100\cdot2^k$, $m=276\cdot2^k$. We use the relaxed $D=\exp(-0.37b)/10$ only after verifying this cap. The entries are ceilings for $10^6\log(p)/m$ at $k=0,\ldots,6$.
$$
 -113854,\ -112597,\ -111969,\ -111655,\ -111498,\ -111419,\ -111379.
$$
They provide the spatial bounds in order, always using a previously certified row or the direct method at the left endpoint.

To move a pressure bound $D_b$ to $b'=qb$ choose an even $n$ from the schedule. Set $x=nD_b+2P_b(n)$, $s=s(x)$. When $b'\le300$ take lower bounds $z_i$ on triples of individual excited ratios at $b$. Use a single replacement trial, as defined next, at up to 22 consecutive momenta beginning at $\pi$, with conjugate copies away from $\pi$. If the shifted energy ceiling is $u_i$, use $z_i=\exp[-b(u_i+n(A-a))]$. The **lower** energy-density bound of (23) holds at all even $n\ge64$, by its monotonicity argument. Only the upper bound there required $n\le512$.

The checker uses one marked site per layer, with the dimension-30 pair $A_i,B_i$ from [S, variance appendix]. These are different matrices from §14B. The only input to this contraction is the pinned set of dyadic numbers [tensors30.json](https://github.com/skudo492/spin-one-haldane-gap/blob/287420798d863638ce243ad21aa7180af0aa4bbe/certificate/tensors30.json). An entry $[i+1,u,v,z]$ means $2^{-28}z$ at physical spin $i$ and virtual indices $u,v$. The charge difference is $2i$ for $A$ and $2(i-1)$ for $B$. Replacing one $A$ by $B$ before summing with momentum phases therefore gives magnetic number one. Its spin copies are counted as in §14D. All computed momenta are distinct after including the opposite momentum just once, and no mark needs momentum zero. Uniqueness of the ground state in each step follows before using the marks.

Here are precise contraction conventions for the new longer trials, following the single-site construction in [S, trial appendix]. Let $T,X,Y,Q$ denote respectively the layer choices $(A,A),(A,B),(B,A),(B,B)$. The same letters denote their one-site transfer $\sum_i M_i\otimes N_i$. Write $O(U,V)$ for two successive layers with the bond inserted, i.e. for $U=(M,N),V=(M',N')$ use
$$
 O(U,V)=\sum_{i,j,k,l} h_{ij,kl} M_i M'_j\otimes N_k N'_l .
$$
On a run of length $j$ put $P_j=T^j$, $Q_j=\sum_{h=0}^{j-2}P_h O(T,T)P_{j-2-h}$, using zero for the empty sum. In this paragraph $P_j$ is a matrix. For $1\le d\le n/2$ define $i=d-1$, $j=n-d-1$, so $j\ge1$. The overlap at displacement $d$ is $\operatorname{Tr}(X P_i Y P_j)$. For the energy numerator use
$$
 \operatorname{Tr}\!\left[
 X P_i Y Q_j + (X Q_i Y+B_i') P_j+
 (O(T,X)P_i Y+X P_i O(Y,T))P_{j-1}
 \right],
$$
where $B_0'=O(X,Y)$ and $B_i'=O(X,T)P_{i-1}Y+X P_{i-1}O(T,Y)$ for $i>0$. These are the internal bonds of the two runs and the bonds incident to the marks. For $d=0$ the overlap and energy are
$$
 \operatorname{Tr}(Q P_{n-1}),\quad
 \operatorname{Tr}[Q Q_{n-1}+(O(T,Q)+O(Q,T))P_{n-2}].
$$
Reverse displacements give the same real numbers by translation and symmetry. Thus the cosine rule of §11 computes the trial quotient at each momentum, with the common factor $n$ canceled. We check the denominator is positive, add the shift and round up to the next millionth as before.

For `sweep.json`, `sweep.py` computes each trace in eleven charge-difference blocks. After scaling by $10^{23}$ it encloses each block contribution between an integer and that integer plus two, using 192-bit Arb arithmetic. The stored sum has a one-sided width of at most 22 in these units. Only tables regenerated by this new calculation enter (34). The check at length 112 also reproduces all eleven cited means in §14D to the recorded precision. As an independent test at length six, direct spin vectors recover every overlap and energy numerator.

Sort with $z_1$ largest. The update is
$$
 D_{b'}=\frac1n\left\{
 6\left[\left(s/3-\sum_{i>1}z_i\right)^q+
          \sum_{i>1}z_i^q\right]+P_{2b'}(n)\right\}.
 \tag{34}
$$
With no marks, take both sums zero. This is the triplet allocation of [S, addendum, §3]. In the decreasing list of actual weights, the largest three agree. After removing them the ordered tail still dominates the ordered floors after removing their largest triple. Filling those first three slots equally with the entire remaining budget therefore dominates every partial sum. Taking powers preserves this upper bound on the total by convexity. Use (33) to conclude. The argument identifies no trial state with the actual gap eigenvector.


### F. The uniform conclusion

Begin with the second inequality of (33) at $n=112$, $b=28.5$, and the output of §14D. In `ladder.json` the field `plan` gives $1000b'$ and $n$ in order for (34). The 476 steps give the following upper bounds.

| $b$ | $d_b$ less than |
|---:|---:|
| 28.5 | $1.035158\cdot10^{-6}$ |
| 100 | $1.259646\cdot10^{-19}$ |
| 200 | $3.143254\cdot10^{-37}$ |
| 400 | $1.068536\cdot10^{-71}$ |
| 800 | $3.820934\cdot10^{-140}$ |
| 1600 | $9.581061\cdot10^{-277}$ |
| 3200 | $1.192071\cdot10^{-549}$ |
| 6400 | $3.669499\cdot10^{-1095}$ |
| 12800 | $6.932698\cdot10^{-2186}$ |

These rows summarize the calculation. Each step uses the unrounded enclosure from the preceding step. To check successive length intervals $[l,h]$ from 2304 through 45599, the field `windows` specifies $l,h,1000b$. For $\Delta=0.392$ set
$$
 x=hD_b+2P_b(l)+P_{2b}(l)/(1-P_{2b}(l)).
$$
The largest $e^{b\Delta}s(x)$ in 167 intervals is below $0.915$. Thus every excited weight relative to ground is below $e^{-b\Delta}$ even with any seam rotation.

For the remaining lengths put $N=45600$, $b=12800$, $x=\max(ND_b,8P_b(N))$. The tests give $0<x<10^{-4}$ and $16xe^{b\Delta}<0.661$. Apply [S, base, Lemma 5 and the rotation argument]. To see the induction explicitly, the same spatial power estimate as in §14E bounds the remainders at $N$ for $2b,4b$ by $1.26x,3.6x$ respectively, using $d_{2b}\le d_b$ in the second step. For any seam and $N\le L<2N$, (33) gives $F_b(L)<3.6x$, hence $M_b(L)<2x$. At the ordinary length $2N$ we have $F_b(2N)\le 2x+2(x/8)^2$ and $M_b(2N)\le1.02x$. Squaring relative weights and using (33) gives
$$
 2N d_{2b}\le(2\cdot1.02^2+3.6^2)x^2<16x^2,\qquad
 P_{2b}(2N)\le(1.26x)^2<16x^2/8
$$
with these choices of envelopes. Thus $(2N,2b,16x^2)$ satisfies the same tests. The exponential test quantity is squared. This proves Theorem 11 and permits $0.392$ in the local inequality of §1.

### G. Verification limits

`cold.py` checks the bounds (30)–(34) on the stored contractions and schedule. It uses `multiplet.py` for the integer minor tests, and 320-bit Arb balls for the transcendental estimates. Rounding to printed decimals plays no part in acceptance. Run `uv run --python 3.12 cold.py` with assertions enabled. Full regeneration of the new pair and longer trial inputs is separate. The independent checks include direct spin matrices at length six and an alternative calculation of the pair inequalities. As with [S], the numerical verifier relies on the proofs of the spectral comparisons, the correct construction of trial sectors and the cited finite data. It does not verify the infinite-chain argument in Lean.

The independent numerical comparisons use `cold-compare.py` and `cold-bonds.py`. These are diagnostics. The rigorous calculation uses outward intervals. To compare against explicit spin configurations and check the integer minors by permutations, run `uv run --python 3.12 tinywaves.py` and `python3 determinants.py`.

To rebuild the two sets of §14 contractions, set `P` to the absolute path to the scripts and `T` to the absolute path of [S]'s `certificate/tensors30.json` at the revision in §14A. The script checks its digest. The data file is an external input. In a fresh scratch directory run

```sh
uv run --python 3.12 --with python-flint==0.9.0 python "$P/batch.py" 4
uv run --python 3.12 --with python-flint==0.9.0 python "$P/polar.py" pool 4
python3 "$P/paircheck.py"
uv run --python 3.12 "$P/sweep.py" "$T" 4
uv run --python 3.12 "$P/sweep.py" join
```

The last argument 4 in the three parallel commands is the worker count. The spin projection and the two types of marked bonds are computed separately. The pair check compares every integer with the stored tables. The join sums the charge-difference sectors and checks the results at all 45 lengths. The earlier finite estimates invoked from [S] remain inputs to this verification.

## Competition record

We submitted the [pinned proof and code](https://github.com/phyous/haldane-gap-triplets/tree/4cdb9c5e3194833e495377e68bb32827bf29d87c) for the [Big O Speedrun Haldane table](https://bigospeedrun.com/other/haldane-gap) on January 1, 2027 at 16:56 UTC. [Issue 44](https://github.com/bigospeedrun/site/issues/44) was closed after the claimed bound was listed. The competition compares even lengths from 2,304. Theorems 7 and 8 give 0.266 on a larger domain. Only that earlier bound was submitted in issue 44. The revised result is Theorem 11. Neither has an end-to-end formal verification.

On January 1, 2027 at 20:50 UTC we submitted [Theorem 11, proof and code](https://github.com/phyous/haldane-gap-triplets/tree/fe2a724df91bbe8d6970b173e4f1834546aba65b) as [issue 49](https://github.com/bigospeedrun/site/issues/49) for the [Haldane comparison](https://bigospeedrun.com/other/haldane-gap). The organizers [listed it as Claimed](https://github.com/bigospeedrun/site/issues/49#issuecomment-8290969562) at 21:08 UTC. They read the statement and did not check the proof or execute the programs. A fresh download passed the checks on supplied tables, the auxiliary Lean results and all 44 deliberately altered cases. These tests do not certify the full theorem.
