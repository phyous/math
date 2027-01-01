## Abstract

A finite accuracy target for an imperfect spin chain should specify an error **per bond**. We prove that the unit spin-one Heisenberg antiferromagnet has a simple ground level and gap above $0.10$ on every periodic ring of length at least two with arbitrary Hermitian bond errors of norm at most $10^{-5}$ each. From length 132 we permit independent proper rotations on the bonds too. For traceless single-site errors alone the tolerance increases to $4\cdot10^{-5}$ per site. These worst-case bounds also give uniqueness and gap at least $0.10$ on the infinite line, with no repetition or distributional hypothesis.

A companion computer-assisted calculation supplies two thermal inequalities for the unperturbed chain. We give a criterion propagating such inequalities for arbitrary sequences of transfer operators. Reflection lets physical Gibbs purities control the singular vectors at joins. Tripling block length while doubling inverse temperature keeps the join errors small enough even when the join overlaps have no fixed positive lower bound across scales. We use a second argument with sparse local probes to treat arbitrary infinite ground states.

## 1. Error model and claim

Write $S^a=iG_a$ with $G_a v=e_a\times v$ in the Cartesian spin-one basis. In units of exchange, on a periodic ring of $L$ sites put
$$
 H=\sum_{j=0}^{L-1}\left(\sum_{a,c}(g_j)_{ca} S_j^a S_{j+1}^c+W_j\right),\qquad g_j\in SO(3).
 \tag{1}
$$
Indices are cyclic. For $L=2$ there are two directed bonds. A change of basis at each site gathers the rotations into one seam. It preserves the norms of all added errors.

**Theorem 1.** In either of the following classes, if $L\ge132$ the two lowest eigenvalues counted with multiplicity satisfy $E_1-E_0>0.10$.

* Bond errors. Each $W_j$ is any Hermitian operator on $j,j+1$ with operator norm at most $10^{-5}$.
* Site errors. Each $W_j$ acts just at site $j$, is Hermitian and traceless and has operator norm at most $4\cdot10^{-5}$.

The bounds apply unchanged to all $L\ge2$ when $g_j=1$. Scalar multiples of the identity can be subtracted before testing the norms. Neither error class requires real matrices or preservation of any spin symmetry. The bond class permits simultaneous fields and exchange errors under the indicated combined budget. A further class of interactions of up to 13 consecutive sites is described in §3.

**Theorem 2.** For (1) on $\mathbb Z$ in either class, there is just one algebraic ground state. It satisfies
$$
 \omega(A^*[H,A])\ge0.10\left(\omega(A^*A)-|\omega(A)|^2\right)
 \tag{2}
$$
for every local $A$. Here the commutator uses only terms meeting its support. A ground state means any state satisfying the inequality with right side zero. Equation (2) gives a simple ground vector and gap at least $0.10$ in its cyclic representation.

The constants are sufficient. For example, (1) with $g_j=1$ admits arbitrary relative exchange errors $|\delta J_j|\le5\cdot10^{-6}$, since $\|\mathbf S_j\cdot\mathbf S_{j+1}\|=2$. For a pure magnetic field of varying direction and magnitude the site tolerance applies directly to the Euclidean field vector. We do not infer the location of a transition or make a claim for open chains with unscreened edges.

### Inputs and relation to existing results

[OpenAI, *The periodic spin-one Haldane gap*, §§3–4](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf) introduced the coupled purity proof used for the clean chain. [Tasaki, §3.1](https://arxiv.org/abs/2610.34330) treats ordered histories with local evolution. For the unperturbed untwisted partition function $Z_L(b)=\operatorname{Tr}e^{-bH}$ define
$$
 P(n,b)=\frac{Z_{2n}(b)}{Z_n(b)^2},\qquad
 T(L,b)=\frac{Z_L(2b)}{Z_L(b)^2}.
$$
We use
$$
 1-P(66,33.6)\le0.00338,\qquad 1-T(132,33.6)\le0.0000501
 \tag{3}
$$
from [*A lower bound of 0.266 for the spin-one Haldane gap from excited-state trials*, §10.C](https://github.com/phyous/math/blob/main/studies/triplets/paper.md), called the companion calculation. That paper uses integer thermal estimates and variational trials. The recurrence below starts with these bounds. The numerical application relies on the companion verification. We also use its gap estimates for short lengths. The [Big O Speedrun comparison](https://bigospeedrun.com/other/haldane-gap) concerns a homogeneous chain. Our number $0.10$ concerns stability under independent errors.

Stability under sufficiently small independent errors is known. [Li and Zou, Supplement Theorem I.1 and Corollary I.2](https://arxiv.org/abs/2611.06528) give an existence theorem for translation-invariant finite-range reference chains with a simple uniform ring gap. [Teufel, Theorem 2.2 and Corollary 2.4](https://arxiv.org/abs/2612.37712) obtains infinite-chain uniqueness and gap stability, and local estimates, including a specific application to this model. Their smallness thresholds depend on constants beyond the unperturbed gap. Our aim is an explicit operator-norm tolerance applicable on every bond, with a simultaneous gap guarantee. Known larger numerical tolerances in special directions such as a single uniform anisotropy concern more restricted perturbations.

## 2. Operators for sequences of cells

For the bond class use cells of 12 or 13 consecutive spins. The site class will instead use single spins. Here is a common representation. A cell has an internal Hamiltonian $B$ and two lists of operators $(F^-_a),(F^+_a)$ on it. Facing lists on adjacent cells contribute
$$
 -\sum_a F^+_a\otimes F^-_a
 \tag{4}
$$
to the Hamiltonian. The first three entries on each side are the real skew matrices $G_a$ at the end spin, with an independent proper rotation of the triple on each side. Thus their contribution is exactly a rotated exchange. Additional entries will be Hermitian. Arbitrary concatenations of permitted cells are allowed. Use equal list lengths by zero padding.

At inverse temperature $b$, let $\mathcal H$ be $L^2$ of histories of ordered marked times in $(0,b)$, with Lebesgue measure on each ordered simplex and counting measure on colors $a$. Give the empty history mass one. The cell operator $M$ has kernel at histories $x,y$ formed by merging $x$ marked left and $y$ marked right, giving times $t_1<\cdots<t_k$ and operators $A_i=F^{\pm}_{a_i}$.

Take the trace over the cell of
$$
 e^{-(b-t_k)B} A_k e^{-(t_k-t_{k-1})B}\cdots A_1e^{-t_1 B}
$$
or of $e^{-bB}$ when $k=0$. This kernel is Hilbert–Schmidt, since its modulus is bounded by a constant times $c^k$ and ordered volumes have factorial denominators.

A word $A$ is a list of cells, and $M_A$ is the ordered product. The star on words reverses order, reflects each cell exchanging its two ends and conjugates matrix entries. This gives $M_{A^*}=M_A^*$, as taking the complex conjugate of the trace does not reverse its time order. On a cyclic word of at least two cells,
$$
 Z_b(A)=\operatorname{Tr}M_A>0,\qquad
 T_b(A)=Z_{2b}(A)/Z_b(A)^2\le1 .
 \tag{5}
$$
Indeed the ordered expansion in (4), with the sign canceled by that of the exponential, gives the physical Gibbs trace. Assign the times at each cut to its history and take traces over cells. Absolute convergence follows from the same exponential bound. This construction includes complex-valued kernels and no positivity assumption on their entries.

In the clean model, with one site per cell and no rotations or extra colors, write $C$ for $M$. Its kernel is real symmetric. Rotations of all colors act unitarily on histories and commute with $C$ by the spin representation and invariance of the trace. A ring with one rotated bond gives $\operatorname{Tr}(C^L U_g)$ for this unitary. A simple eigenvalue $\Lambda$ at the top in absolute value must be positive and its eigenline fixed pointwise under all rotations, by positivity of arbitrarily high odd traces and connectedness of $SO(3)$.

## 3. A class closed under reflection and joining

For the larger cells use ordinary internal exchanges, with the freedom of local rotations, plus any Hermitian internal term of norm at most $13a$ where $a=10^{-5}$. On each face the additional colors satisfy
$$
 \sum_{\ell>3}\|F^\pm_\ell\|^2\le9a .
 \tag{6}
$$
Hence any pairing, including with a reflected cell, costs at most $9a$ by Cauchy–Schwarz. For single-spin cells take $B$ to be the allowed traceless field and use no extra colors.

To represent all bond errors, use the following factorization on a cut with smaller Hilbert space of odd dimension $D$. For a computational basis indexed modulo $D$ put
$$
 U_{rs}|j\rangle=e^{2\pi i s(j-r)/D}|2r-j\rangle .
$$
They are Hermitian unitaries. Different $r$ give disjoint entries and, for fixed $r$, Fourier orthogonality gives orthogonality in the trace inner product. Thus any Hermitian $V$ across the cut expands as $\sum U_{rs}\otimes V_{rs}$ with Hermitian $V_{rs}=D^{-1}\operatorname{Tr}_1[(U_{rs}\otimes I)V]$ of norm at most $\|V\|$. Split $\|V_{rs}\|$ equally by square roots between the two factors and absorb the sign of (4). This uses at most $D^2\|V\|$ in each sum of squares. For a single bond $D=3$. Hence (6) covers every error crossing the cut. Internal errors sum to at most $13a$. The reflected cell class can be larger than the class in Theorem 1, which is why we bound all words over the enlarged class.

For a fixed $2\le r\le13$, allow one Hermitian error per translate of $r$ consecutive spins, each of norm at most
$$
 a_r=\min\left\{a,\ \frac{9a}{\sum_{i=1}^{r-1}9^{\min(i,r-i)}}\right\}.
 \tag{7}
$$
Each span crosses at most one cell cut, and for each split exactly one translate crosses a given cut. Thus (6) holds with separate colors for each split and (7) fits the internal budget too. This extends both theorems in place of the bond errors, with the finite statement for $L\ge132$.

## 4. Propagating bounds for inhomogeneous words

The following criterion uses (5), closure under star and arbitrary concatenation. Use $\|\cdot\|_p$ for Schatten norms, $\|\cdot\|$ for operator norm. For a word let $X=M_A$ and, when the largest singular value is simple, write
$$
 \frac{X}{\|X\|}=u_A v_A^*+D_A,\qquad
 D_A v_A=0,\quad D_A^*u_A=0,\qquad r_A=\|D_A\|_2
$$
with unit $u_A,v_A$. For two words put
$$
 d(A,B)=|v_A^*u_B|,\qquad
 \kappa(A,B)=\frac{\|M_A M_B\|_2}{\|M_A\|_2\|M_B\|_2}.
$$

**Proposition 3.** Choose a positive even $n_0$. For $j=0,1,\ldots$ write
$$
 t=2^j,\quad b=134.4t,\quad n=3^j n_0,\qquad
 x=0.01(10^{-6})^t,\quad d=0.88^t/0.99 .
 \tag{8}
$$

Assume at one such $j$ that all words satisfy
$$
 \begin{aligned}
  r_A&\le\sqrt x,\quad d(A,B)\ge d
       &&(n\le |A|,|B|\le3n/2),\\
  1-T_b(W)&\le x &&(2n\le |W|\le18n).
 \end{aligned}
 \tag{9}
$$
Here lengths count cells, and the first line requires simple leading singular values. Then the conditions hold strictly at every subsequent scale. Consequently every cyclic word of length at least this initial $2n$ has a simple ground level and gap above $0.10$.

### Doubling inverse temperature on old blocks

Fix $A,B$ as in the first line of (9). Singular-square purity is
$$
 P_A(b)=\frac{Z_b(AA^*AA^*)}{Z_b(AA^*)^2}
 =\frac{\operatorname{Tr}[(M_A M_A^*)^2]}{\|M_A\|_2^4}.
$$
Also $\kappa_b(A,B)^2=Z_b(ABB^*A^*)/[Z_b(AA^*)Z_b(BB^*)]$. Each trace here has length in the second line of (9). Therefore
$$
 P_A(2b)\ge P_A(b)^2(1-x),\qquad
 \kappa_{2b}(A,B)^2\ge \kappa_b(A,B)^4(1-x).
 \tag{10}
$$
For probabilities of purity at least $1-y$ with $0\le y<1/2$, the largest $w$ satisfies $w\ge1-y$ and $2w(1-w)\le y$. In particular
$$
 (1-w)/w\le R(y)=\frac{y}{2(1-y)^2}.
 \tag{11}
$$

At $b$ we have $P_A\ge(1+x)^{-2}$, hence $P_A(2b)\ge1-5x$. Applying (11) to normalized squared singular values at $2b$ gives $r_A\le2\sqrt x$. At either temperature,
$$
 |\kappa(A,B)^2-d(A,B)^2|\le r_A^2+r_B^2.
 \tag{12}
$$
Indeed $\kappa^2$ averages squared overlaps over singular vectors using the normalized squared singular values of both matrices. The nonleading pairs have total mass at most the stated right side. Thus the squared leading overlap at $2b$ is at least $(d^2-2x)^2(1-x)-8x\ge d^4-13x$. At both temperatures
$$
 r_A\le2\sqrt x,\qquad d(A,B)\ge0.999d^2.
 \tag{13}
$$
Here and below the numerical checks can use
$$
 \sqrt x/d^m\le 10^{-4}(9/8)^m\qquad(0\le m\le12)
 \tag{14}
$$
since $10^{-3}/0.88^{12}<1$.

### Products of three

Every word of length $3n$ through $9n/2$ splits into three old blocks. Work at either temperature in (13). Normalize each factor in operator norm. The leading product has norm at least $(0.999d^2)^2$ and the sum of the other terms has norm at most $(1+2\sqrt x)^3-1$. The product therefore has norm above $0.99d^4$.

For any compact operator $X$, the singular values of $\wedge^2 X$ are the pair products $\sigma_i\sigma_j$ for $i<j$, by taking the singular bases. Thus
$$
 r_X\le\frac{\|\wedge^2 X\|_2}{\|X\|^2}
 \le r_X\sqrt{1+r_X^2/2}.
 \tag{15}
$$

We may use any first singular vector before proving simplicity. Multiplying the exterior powers and using submultiplicativity of the Hilbert–Schmidt norm gives each triple $A$ the strict bound
$$
 r_A\le\frac{(2\sqrt x\sqrt{1+2x})^3}{(0.99d^4)^2}
 <s:=10x^{3/2}d^{-8}<10x .
 \tag{16}
$$
This gives simplicity. Projecting the product orthogonally off the left singular line of its first factor leaves norm at most $2\sqrt x$. Consequently the sine of the angle from the new left line to that old line is at most $2\sqrt x/(0.99d^4)$. Apply the same argument on the right with the last factor. A unit vector can be phased to have distance at most $\sqrt2$ times this sine. Thus the overlap of adjacent triples is greater than
$$
 0.999d^2-\frac{6\sqrt x}{0.99d^4}>0.99d^2.
$$
The new parameters are precisely $x'=100x^2$, $d'=0.99d^2$.

### A cyclic product from neighboring pairs

Every $W$ with $6n\le |W|\le54n$ splits into $k$ triples $A_1,\ldots,A_k$ with $2\le k\le18$. The intervals $[3kn,9kn/2]$ cover all the required integers. Write
$$
 \widehat Z_b(W)=\prod_{i=1}^k\|M_{A_i}\|_2\,\kappa(A_i,A_{i+1}),
$$
with cyclic indexing. At both temperatures (writing $b$ for either), we claim
$$
 |\log Z_b(W)-\log\widehat Z_b(W)|\le 3ks/d^4.
 \tag{17}
$$

To prove (17), normalize each triple to operator norm one. The modulus of the leading product trace equals the product of leading overlaps, each at least $D=0.99d^2$. Replacing $l$ factors by their remainders costs at most $(s/D^2)^l$ relative to this leading modulus. Indeed every unaffected adjacent pair still gives its overlap, and each run of replacements costs at most $s$ per matrix in an inner product between unit vectors. If all factors are replaced, use Hilbert–Schmidt Cauchy–Schwarz on two factors and the operator norm on the others. Thus $Z$, positive by (5), differs from the leading modulus relatively by at most $(1+s/D^2)^k-1$. This handles all complex phases.

By (14), $ks/D^2<10^{-6}$, so the log error is below $2ks/D^2$. Replacing leading singular values by Hilbert–Schmidt norms costs at most $ks^2/2$ in the logarithm. By (12), replacing overlaps by $\kappa$ costs at most $2ks^2/D^2$. This proves (17).

The advantage is an exact identity
$$
 \widehat Z_b(W)^2
 =\prod_{i=1}^k
 \frac{Z_b(A_i A_{i+1}A_{i+1}^* A_i^*)}{Z_b(A_i A_i^*)}.
 \tag{18}
$$
All the lengths on the right lie between $2n$ and $18n$. Forming the ratio of the two temperatures, every numerator word has $T_b\ge1-x$ and every denominator word $T_b\le1$. Hence
$$
 -\log T_b(W)\le-\frac k2\log(1-x)+9ks/d^4
 \le0.501kx+9ks/d^4<11x .
 \tag{19}
$$
For the last step use $s/d^4=10x\sqrt x/d^{12}$ and (14).

For any probability list with purity defect $y$, the defect after squaring and renormalizing is at most
$$
 f(y)=\frac{y^2}{2(1-y)^2}.
 \tag{20}
$$
Indeed $\sum_{i<j}w_i^2w_j^2\le(\sum_{i<j}w_i w_j)^2=y^2/4$. Now $1-T_b(W)<11x$ by (19), giving $1-T_{2b}(W)\le f(11x)<100x^2$ as required. The intervals of the second line in (9) overlap at successive scales. Equation (11) gives the ratio of second to first Gibbs weight at most $R(x)<(10^{-6})^t$. Thus the gap exceeds $(6\log10)/134.4>0.10$. This proves Proposition 3.

## 5. Quantitative bounds for the clean chain

We prepare two estimates at $b=134.4$. In the first, $C$ is the clean single-site operator there and $\Lambda$ its dominant eigenvalue. In the second, $g$ denotes the total rotation on closing the ring. We will use
$$
 \sum_{i\ne1}|\lambda_i(C)/\Lambda|^{264}<5.5\cdot10^{-10},\qquad
 1-T(L,134.4,g)<9.2\cdot10^{-16}
 \quad(264\le L\le3510).
 \tag{21}
$$

Here are details from (3) to make the precision requirements explicit. For even $n$, $P(n,b)$ is the purity of the normalized $n$th powers of the eigenvalues of $C$ at inverse temperature $b$. Starting at $n=66,b=33.6$, write $p,q$ for bounds in (3). The clean update to $2n,2b$ of OpenAI §4 is
$$
 p'=f(1-(1-p)^2(1-q)),\qquad
 q'=f(1-(1-q)^2(1-p')) .
 \tag{22}
$$

For the first use $P(n,2b)=P(n,b)^2 T(2n,b)/T(n,b)^2$ and square in space. For the second use $T(4n,b)=T(2n,b)^2 P(2n,2b)/P(2n,b)^2$ and square in temperature. Equations (11) and (20) give
$$
 \begin{array}{c|cc}
 n & p\text{ below} & q\text{ below}\\\hline
 132&0.00002343&7.6431\cdot10^{-9}\\
 264&1.099\cdot10^{-9}&1.343\cdot10^{-16}\\
 528&2.412\cdot10^{-18}&3.669\cdot10^{-32}
 \end{array}
$$
using (22) without intermediate rounding. Hence $\Lambda$ is simple and strictly largest in modulus, and (11) gives the first part of (21).

For $\alpha=L/(2n)\ge1$, at the old temperature $Z_L(b,g)\le Z_{2n}(b)^\alpha$ by absolute powers. At the new temperature $Z_L(2b,g)\ge Z_{2n}(2b)^\alpha[(1-p')^\alpha-(p')^\alpha]$ by the dominant eigenline of §2. Thus
$$
 1-T(L,b,g)\le \alpha q+(\alpha+1)p'.
$$
At $n=132$, $264\le L\le528$ the right side is below $1.86\cdot10^{-8}$, so use (20) once. At $n=264$, $528\le L\le3510$, use the displayed bound directly. This proves (21).

## 6. Starting the physical estimate

Use $j=0$ and the following two starting sizes in (8).

| Class | $n_0$ | Number of cells in the physical test | Site counts covered by that test |
|---|---:|---:|---:|
| 12 or 13 spins per cell | 14 | 28 to 252 | 336 to 3276 |
| Single spins | 162 | 324 to 2916 | 324 to 2916 |

For any of these systems the clean total excited weight relative to the ground weight is at most $R(9.2\cdot10^{-16})$. In the first class, (6) bounds the perturbation norm by $252\cdot22a$. By the eigenvalue perturbation inequality the relative excited weight increases by at most a factor $\exp(2b\cdot252\cdot22a)$.

For the second class write $a'=4\cdot10^{-5}$. In the clean system with arbitrary rotations each site's reduced ground state has trace distance in the full trace norm less than $0.004$ from $I/3$. To see this use [the companion entanglement estimate, (23) and §10](https://github.com/phyous/math/blob/main/studies/spinflux/paper.md). Under (3) the bound on a 66-site arc with the seam outside is $0.48e^{-0.074\cdot66}<0.004$ from the limiting marginal. Restriction to one site preserves the bound. The limit has full rotation symmetry, and any basis changes moving the seam preserve $I/3$. Thus the clean ground vector gives a trial increase at most $0.004La'$ by tracelessness, while excited energies decrease at most $La'$. The factor in this class is at most $\exp(1.004b\cdot2916a')$.

A bound $u$ on the relative excited weight gives purity defect at most $1-(1+u)^{-2}\le2u$. The bounds are below $2.73\cdot10^{-9}$ and $6.30\cdot10^{-9}$ respectively. This proves the second line of (9) with strict slack.

## 7. Starting the spatial estimates

In this section normalize each cell transfer of $\ell$ spins by $\Lambda^\ell$, which does not affect leading overlaps or relative singular tails. Write $M_0$ for its clean version with rotations retained and no additional terms or colors. On histories without extra colors, $M_0=(C/\Lambda)^\ell$ times a commuting unitary rotation. It is zero on other histories. This follows by moving the internal rotations to the two ends. All clean transfers have the same leading projection $Q=ee^*$, extended by zero, and $M_0 e=M_0^*e=e$.

### Larger cells and additional colors

Split histories according as there are no additional colors or at least one. In the resulting two-by-two array of operators, the Schatten 22-norms of the corners of $M-M_0$ are at most
$$
 \begin{pmatrix}
 0.018&0.113\\
 0.113&0.013
 \end{pmatrix}.
 \tag{23}
$$

For a corner $D$ compute $\operatorname{Tr}[(DD^*)^{11}]$. In the upper left this is a ring of 22 cells, alternating a cell difference and its adjoint difference, with no extra colors on the cuts. In the ordered expansion about the clean Hamiltonian, the alternating sum retains only insertions of the internal perturbation hitting **every cell**. A term missing a cell cancels between its two choices there. This is the selection rule of the [companion entanglement estimate, (25)](https://github.com/phyous/math/blob/main/studies/spinflux/paper.md), here using reflected cells.

At an off-diagonal corner we have $M$ itself there, since $M_0$ vanishes. Every other cut of the 22-cell ring requires at least one extra color event and the remaining cuts permit none. In the lower right every cut requires an extra event. To expand about the clean Hamiltonian, first sum the extra-color choices at an event to give the corresponding interaction of norm at most $9a$. Equivalently require an event on a specified cut by subtracting the trace with that cut's extra interaction absent. Thus the requirement is on physical interaction insertions, regardless of their signs. Internal errors can act freely in these corners.

Schatten Hölder with exponents $b/t$ on the clean Gibbs intervals of durations $t$ bounds each trace by the clean trace times the product of insertion norms. The time volumes summed over all interleavings give one factor $b^{m_i}/m_i!$ for the $m_i$ insertions of each type. Put $U=e^{13ab}$ and $V=e^{9ab}-1$. Relative to the normalized clean trace the bounds on the 22nd powers are
$$
 (U-1)^{22},\qquad U^{22} V^{11},\qquad U^{22} V^{22}
$$
respectively. That trace is at most $1+10^{-9}$ by (21), since $22\ell\ge264$. This gives (23).

Now $\|M_0-Q\|_{22}<0.38$ by (21). Hence
$$
 \|M\|\le1.031,\qquad
 \|M-Q\|_{22}\le0.429 .
 \tag{24}
$$
For the first, add 1 to the upper left of (23) and take the operator norm of the resulting scalar matrix. For the second add $0.38$ instead and take its Schatten 22-norm. The latter majorization follows by expanding the 22nd trace over corner indices and applying Schatten Hölder along each closed path.

### Single sites

For this class the same alternating difference on 264 sites gives
$$
 \|M-M_0\|_{264}\le(e^{ba'}-1)(1+10^{-9})^{1/264}<0.0055.
$$
Since $\|M_0-Q\|_{264}<0.9225$, the norm bounds analogous to (24) are $1.0055$ and $0.928$, now with exponent 264 in the second bound.

### Long products

Here is the remaining scalar bookkeeping. In each row write $U_0$ for the operator norm bound, and $V_0$ for the bound on the tail Schatten norm just obtained. Write $A_0$ for a lower bound on $|e^*Me|$, and $B_0$ for an upper bound on both $\|(I-Q)Me\|$ and $\|(I-Q)M^*e\|$. In the first row use (23) and $\sqrt{0.018^2+0.113^2}<0.115$.

| $n_0$ | $U_0$ | $V_0$ | $A_0$ | $B_0$ | $w$ | $\theta$ | $g$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 14 | 1.031 | 0.429 | 0.982 | 0.115 | 0.443 | 0.23 | 0.955 |
| 162 | 1.0055 | 0.928 | 0.9945 | 0.0055 | 0.9332 | 0.09 | 0.994 |

For $p=2n_0$, the singular values past the first have $\ell^p$ norm at most $V_0$ by the min–max inequality for subtraction of $Q$. Hence
$$
 \|\wedge^2 M\|_p^p\le(U_0 V_0)^p+V_0^{2p}/2<w^p .
 \tag{25}
$$

The cone $\|(I-Q)z\|\le\theta |e^*z|$ is stable for $M$ and its adjoint. Indeed $A_0-B_0\theta>g$ and $B_0+V_0\theta<\theta g$. In particular for a product $X$ of $m\ge n_0$ cells, $\|Xe\|\ge g^m$. Multiplying exterior powers, Schatten Hölder gives $\|\wedge^2 X\|_2\le w^m$ since $2m\ge p$. Therefore (15) gives
$$
 r_X\le(w/g^2)^m<
 \begin{cases}
 4.1\cdot10^{-5}&n_0=14,\\
 9.7\cdot10^{-5}&n_0=162.
 \end{cases}
$$
The sine of the angle of the left leading vector from $Xe$ is at most $\|\wedge^2 X\|_2/(\|X\|\,\|Xe\|)$ by taking the wedge of $Xe$ and the image of the right leading vector. Similarly on the other side. Thus each leading vector makes an angle of sine at most $0.231$ with $e$. Every leading overlap is at least $1-2(0.231)^2>0.89>d$. This proves the first line of (9) strictly in both classes.

The proposition covers every length at least 336 spins in the first class, since all intervals $[12m,13m]$ for $m\ge28$ overlap. In the second it covers every length from 324. For the rest, use Theorems 7–8 of the companion calculation. The clean gap is above $0.266$ for every rotation from length 132 and for untwisted rings from length two. The loss is at most $2L\cdot4\cdot10^{-5}$ by the norm bound in each stated error class, including (7) in its stated length range. This completes Theorem 1.

## 8. Testing larger regions with weak perturbations

To treat the infinite system one has to rule out other states that cannot be reached as limits of these ring ground states. For this we use slack in Proposition 3 at an arbitrarily large but fixed scale. In particular, a numerical gap bound at one physical Hamiltonian alone would be insufficient for the next argument.

Work in base cells as in §3. On the infinite line we may take all cells of length 12 for bond errors and (7), or single sites for the larger field bound. Fix the number of extra colors, finite by the construction of §3. We will close intervals into rings by using their end lists in (4). The classes of cells are compact, closed under star and allow arbitrary adjacent letters. Every end coupling has uniformly bounded norm.

**Lemma 4.** Fix $m=3^j$ with $j\ge0$. Form larger cells from $m$ consecutive base cells. For every sufficiently long ring of these larger cells one may add an arbitrary Hermitian probe of norm at most $\eta_m>0$ inside **each** larger cell and retain the simple gap above $0.10$. The tolerance may depend on $m$ and the base class.

*Proof.* The internal Hamiltonian of a larger cell includes all its interactions except the two exterior couplings. At zero probe its transfer is the product of its base transfers by grouping the history integrals on internal cuts. The larger cell has bounded dimension for fixed $m$, and adjoining a probe ball respects reflection and conjugation. In (9) test the larger cells at $b=134.4\cdot2^j$ with $x,d$ from (8) for that $j$, using $n_0$ in place of $n$. At zero probe these are among the tests at scale $j$ in base cells. All inequalities are strict including at $j=0$ by §§6–7.

There are finitely many word lengths in these tests. On each the zero-probe alphabet and its finite products are compact. Transfers are continuous in Hilbert–Schmidt norm by the exponential bound on the kernels, uniformly on bounded probe sets. Singular lines vary continuously at each tested product because the leading value is simple. The physical traces are also continuous. By compactness one radius $\eta_m>0$ suffices for all the tests. The proof of Proposition 3 now proceeds from these parameters with lengths counted in larger cells. $\square$

Let $\nu$ be any algebraic ground state on the line. Given an interval of $N$ base cells, denote its marginal by $\nu_N$ and the corresponding ring ground state by $\rho_N$. If $E_N$ denotes the ring ground energy, then
$$
 \nu_N(H_N)-E_N\le C
 \tag{26}
$$
uniformly in the location and length. Indeed resetting the full interval to $\rho_N$ leaves the exterior unchanged, and the two boundary interactions on the line and the one added ring interaction have bounded norms. Every local trace-preserving quantum channel has nonnegative total energy change in $\nu$. For Kraus operators $K_i$ this is precisely the sum of $\nu(K_i^*[H,K_i])\ge0$, since $\sum K_i^*K_i=1$.

Now $N$ is a large multiple of $m$. On any tiling by the larger cells take Hermitian norm-one tests $A_i$, one per such cell. If $|t_i|\le\eta_m$, then
$$
 E(H_N+\textstyle\sum_i t_i A_i)\ge
 E_N+\sum_i t_i\rho_N(A_i)-C_m\sum_i t_i^2
 \tag{27}
$$
with $C_m$ independent of $N$. To verify this, multiply all probes by $s\in[0,1]$. The second derivative of the simple ground energy is bounded below by $-2/0.10$ times the ground-state variance of $\sum_i t_i A_i$, by the eigenvector perturbation formula on the orthogonal complement. Lemma 4 supplies the gap along the segment. Uniform exponential clustering on these rings bounds the variance by a constant times $\sum_i t_i^2$, by summing the geometric tails in each row of the absolute covariance matrix. Here one may use [Li–Zou, Lemma IV.2, (70) and the proof of Corollary V.6](https://arxiv.org/abs/2611.06528), whose locality, gap and dimension bounds hold for these inhomogeneous finite-range rings, with $m$ fixed. Integration gives (27).

Testing the perturbed energy against $\nu_N$ and using (26), choose $t_i=-c(\nu_N(A_i)-\rho_N(A_i))$ with $c>0$ small enough depending only on $m$. We obtain a uniform bound on the sum of the squared deviations. In each cell choose a maximizing test for the trace norm. Repeating on the $m$ tilings offset by one base cell each gives
$$
 \sum_I \|(\nu_N)_I-(\rho_N)_I\|_1^2\le C'_m ,
 \tag{28}
$$
where $I$ runs over all consecutive $m$-cell windows contained in the interval. The constants are qualitative. They are used for uniqueness and do not enter the tolerance in Theorem 1.

## 9. Two repairs on complementary arcs

Take a sequence of intervals growing about the origin, with $N$ a sufficiently large multiple of $m=3^j$, and let $m$ tend to infinity slowly. In the left and right thirds choose two cuts such that on the $m$-cell windows centered there the trace errors of (28) tend to zero. The cuts can be chosen a diverging distance from the interval ends, since there are order $N$ choices on each side for each fixed $m$. We can make these choices for two candidate ground states at once by summing their two bounds.

**Joint marginals near the cuts.** For fixed widths around both cuts the joint marginal of $\nu_N$ approaches that of $\rho_N$ in trace norm. It is important that agreement on separate windows alone would not imply this for arbitrary states. Let $Y$ be the first $m$-cell window, $A$ its fixed-width center and $F$ the fixed-width center of the second window. By [Li–Zou, Lemma IV.2, (68) and the proof of Corollary V.6](https://arxiv.org/abs/2611.06528), the pure ring ground state satisfies
$$
 \|(\rho_N)_{A Y^c}-(\rho_N)_A\otimes(\rho_N)_{Y^c}\|_1=o(1)
$$
because $A$ and $Y^c$ are separated intervals. The estimate is uniform in the lengths. Use the purification theorem on $Y$ for $\nu_N$ and $\rho_N$, adding an auxiliary space as needed. There is a channel on $Y^c$ carrying the latter pure state to within trace error $2\sqrt{\|(\rho_N)_Y-(\nu_N)_Y\|_1}$ of $\nu_N$. Indeed choose purifications realizing the root fidelity by an isometry on the purifying space, then trace out the extra factors. See [Li–Zou, §XI.C](https://arxiv.org/abs/2611.06528) for the purification and fidelity estimates. Thus $(\nu_N)_{AF}$ approaches $(\rho_N)_A\otimes(\nu_N)_F$, proving joint agreement by the second window.

**Resetting either arc.** Regard $\nu_N$ on the same ring sites. For either arc between the cuts, split it as $BC$ where $B$ comprises the two buffers of width $l$ just inside its ends and $C$ is the intervening region. On the other arc let $E$ consist of the two neighboring end cells and $D$ the rest. Take $l$ fixed first. The two states agree on $EB$ up to error $\epsilon_N\to0$ in trace norm by the joint assertion. For the target state $\rho_N$, purity gives
$$
 I(E:C\mid B)=I(E:C\mid D)
 =S(E\mid D)-S(E\mid DC).
$$
This tends to zero uniformly as $l$ grows, for the lengths used here. Indeed $ED$ and $C$ are separated intervals so the trace distance on $EDC$ to the product across that split tends to zero by (68) of Li–Zou. Apply [continuity of conditional entropy, Winter, Lemma 2](https://arxiv.org/abs/1507.07775) to $S(E\mid DC)$ with fixed dimension of $E$.

By [Li–Zou, Lemma XI.9 and (300)](https://arxiv.org/abs/2611.06528), a channel on $BC$ takes $\nu_N$ to a state with the exact $\rho_N$ marginal on $BC$ and error on $EBC$ at most
$$
 \epsilon_N+\sqrt{2\epsilon_N}+\epsilon_N/2+2\sqrt{I(E:C\mid B)_{\rho_N}} .
 \tag{29}
$$
Discard $C$, adjust the $B$ marginal exactly, then use the recovery channel for $\rho_N$ from $B$ to $BC$. The estimate follows by the triangle inequality and contractivity. All operations leave the exterior marginal unchanged.

First use this channel on the central arc between the cuts in the **line** state $\nu$. Let the errors tend to zero by taking $N,m$ large for each $l$, then $l$ large. The two crossing terms are close to their ring ground expectations both before and after the change. The energy cannot decrease. Thus the internal energy of $\nu$ on the central arc is at most that of $\rho_N$ there plus $o(1)$.

Next start anew with the **original** $\nu_N$ on the ring. Reset the complementary arc by the second channel. Its internal energy, including the closing interaction, is now exactly the corresponding ground expectation. The crossing terms agree to $o(1)$, while the central arc still has the original $\nu$ marginal. The energy of the resulting ring state is at most $E_N+o(1)$. By Theorem 1 in the cell class, its trace distance to $\rho_N$ tends to zero. Hence on every fixed window about the origin any two candidate ground states agree, using the same comparison rings and cuts. This proves uniqueness.

Existence and (2) follow by taking any local subsequential limit of ring ground states on growing intervals and using the finite gap inequality for each local $A$. Local vectors form a core for the cyclic Hamiltonian, for example by the analytic vector argument using the factorial bound on repeated commutators for bounded nearest-neighbor interactions. This completes Theorem 2.

## 10. Scope of the comparison and verification

The homogeneous reflection-positive method extends to many models, including enlarged unit cells. See [Lu, §SIII](https://arxiv.org/abs/2611.11049) and [CertifiedGaps](https://github.com/LionSR/CertifiedGaps). There the real bond condition gives a positive two-cell transfer and enables iteration of a periodic moment. In (1) even the spectra of neighboring cells need not coincide. The products can be complex and nonnormal. The use of $AA^*$ in (10), together with the mixed word in (18), replaces the single periodic spatial moment. A [conditional anisotropy certificate](https://doi.org/10.5281/zenodo.24793405) reports a much larger range for the **same** uniaxial perturbation at every site on even rings from 896. At our field tolerance, a term $D_j(S_j^z)^2$ fits after trace subtraction for $|D_j|\le0.00006$ with the $D_j$ free to vary. Analyses of random exchanges using a flow of probability distributions, such as [Saguia, Boechat and Continentino](https://doi.org/10.1103/PhysRevB.62.5541), ask about particular random models. Theorem 1 is uniform over each individual sequence.

For direct comparison with a finite-dimensional perturbation inequality, the elementary estimate for bond errors is $\Delta\ge0.266-2L\cdot10^{-5}$. It gives $0.10$ at $L=8300$ and no positive guarantee at $L\ge13300$. The bound here stays above $0.10$ at arbitrarily large $L$. The tolerances are conservative, and for general probes in Lemma 4 we give no numerical radius.

The exact rational check `python3 check.py` takes (3) as input. It tests the numerical inequalities including the two scales (21), the Duhamel factors, the cone and exterior-power estimates, the logarithmic error and the gap. It uses a Taylor bound with positive remainder. In the two rows of §7 the upper expressions $(w/g^2)^{n_0}$ round to $0.000040696566$ and $0.000096098749$ respectively. The Lean file checks the log bookkeeping in (18)–(19), the final squaring implication and scalar costs behind (28) and the two repairs. Neither check verifies the history representation or the quantum-channel estimates. The full assertions are written proofs with a numerical dependency on the companion paper.
