## Abstract

For the periodic spin-one antiferromagnetic Heisenberg chain at $J=1$, we obtain a unique ground state and a spectral gap greater than $0.266$ at every integer length $L\ge2$. From $L=132$ the same guarantee allows arbitrary spin rotations across the seam. Sections 2–7 give a first bound of $0.254$ from length 140. Section 10 gives the stronger bound by using a half-turn in both directions of the calculation. Section 11 treats the shorter periodic rings by signed moment interpolation. This includes the original comparison range of even $L\ge2304$, where the strongest previous public claim we located was $0.1543337$. Our main step uses variational estimates for excited states in a lower-bound proof. A matrix-product trial with a virtual bond insertion gives many **upper** bounds in different momentum sectors. Spin symmetry then forces a substantial part of the thermal weight to be spread over orthogonal states. This improves both inputs of a spatial and temporal purity iteration. We give a computer-assisted proof with integer contractions, thermal trace regeneration and rational bounds on every numerical acceptance step.

## 1. Result and comparison

On $(\mathbb C^3)^{\otimes L}$ put
$$
 H_L=\sum_{j=0}^{L-1}\mathbf S_j\cdot\mathbf S_{j+1},
 \qquad \mathbf S_L=\mathbf S_0 .
$$
We use the spin-one matrices. In the orthonormal weight basis indexed by $s=-1,0,1$, $S^z$ has diagonal $s$, $S^+$ has entries $\sqrt2$ for raising by one, and $S^-=(S^+)^*$. The distinct-site bond is $S^z\otimes S^z+(S^+\otimes S^-+S^-\otimes S^+)/2$. There is no factor of two in the coupling. Write $E_0(L)\le E_1(L)\le\cdots$ in nondecreasing order with multiplicity.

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
 \omega(B^*[H,B])\ \ge\ 0.266\,\big(\omega(B^*B)-|\omega(B)|^2\big).
$$
Indeed the commutator is a fixed finite sum once the support stays away from the seam, and the finite-ring inequality follows by projection off the ground state. Taking the limit gives this display. With the separate conclusions of [Teufel, Corollary 2.4, p. 9](https://arxiv.org/abs/2612.37712), the unique infinite-chain ground state has GNS gap at least $0.266$, and that corollary's local determination estimates apply to all fixed energy cutoffs below $0.266$. The uniqueness and stability results there are separate inputs for this interpretation.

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


## Competition record

We submitted the [pinned proof and code](https://github.com/phyous/haldane-gap-triplets/tree/4cdb9c5e3194833e495377e68bb32827bf29d87c) for the [Big O Speedrun Haldane table](https://bigospeedrun.com/other/haldane-gap) on January 1, 2027 at 16:56 UTC. [Issue 44](https://github.com/bigospeedrun/site/issues/44) requests listing as a claimed bound. The competition compares even lengths from 2,304. Theorems 7 and 8 give 0.266 on a larger domain. The submission carries no external verification of the spectral argument.
