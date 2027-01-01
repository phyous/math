## Abstract

To estimate fidelity with a known pure quantum state, suppose each fresh copy of the unknown state returns the single binary outcome of a Pauli string chosen by the experimenter. For a Haar target in dimension $D$, the optimal copy count with high probability is
$$
\Theta\!\left(\frac{D\log(1/\delta)}
{\epsilon^2\log(2+D\epsilon^2)}\right),
\qquad 0<\epsilon,\delta\le1/5 .
$$
Here $\epsilon$ is additive error and $\delta$ is failure probability. This resolves the dimensional logarithm in the Haar bounds of Fawzi, Oufkir and Salzmann. The same rate holds for a Haar unitary target and an unknown quantum channel, with $D$ the dimension of the normalized Choi state. In that case positivity reduces the worst fidelity loss per unit of small Pauli error by a factor of order $\sqrt{\log D}$ relative to the optimized linear relaxation. We prove the rates using odd powers of the target's Pauli coefficients, a fourth-moment cancellation, and a spectral correction at high precision. The matching lower bound constructs two physical alternatives. In the channel case an additional cancellation controls the marginal needed for trace preservation.

## 1. Results

We consider two experiments.

* **States.** The known target $C=|\psi\rangle\langle\psi|$ is Haar random on $\mathbb C^D$, $D$ a power of two. The unknown $\sigma$ is any density matrix on this space.
* **Channels.** Put $D=d^2$ with $d=2^n$. The target is the normalized Choi projector of a Haar unitary $U$,
  $$
  \psi=(U\otimes I)d^{-1/2}\sum_{j=1}^d|j,j\rangle.
  $$
  The unknown $\sigma$ is the normalized Choi matrix of any channel, so $\sigma\succeq0$ and $\operatorname{Tr}_1\sigma=I/d$, tracing out the first register.

The objective is $F=\operatorname{Tr}(C\sigma)$. A query measures a single Hermitian Pauli string $P$ on one copy and returns its eigenvalue $+1$ or $-1$. After seeing the earlier outcomes one may choose the next string. The cost is the number of copies. Classical preprocessing of the known target is unrestricted. In the channel case, measuring $A\otimes B^{\mathsf T}$ can also be implemented by sending a uniformly random eigenbasis element of $B$ through the channel, measuring $A$ and returning the product of the two eigenvalues. Only the product is part of our oracle.

Let $\mathcal P$ be the strings other than identity in the state case, and all $A\otimes B^{\mathsf T}$ with $A\ne I$ in the channel case. Transposition only changes known signs. Omitted expectations are known by normalization or trace preservation. For a Hermitian $W$ define the measured coefficient cost
$$
\mathcal L(W)=\frac1D\sum_{P\in\mathcal P}|\operatorname{Tr}(WP)|,\qquad
\mathcal L_\epsilon(C)=\inf_{\|C-W\|_{\rm op}\le\epsilon}\mathcal L(W).
\tag{1}
$$
Write $N_{\epsilon,\delta}(C)$ for the least worst-case number of queries needed to give an estimate within $\epsilon$ of $F$ with probability at least $1-\delta$ for every allowed $\sigma$.

**Theorem 1.** In both experiments, with probability at least $1-D^{-2}$ over the target for all sufficiently large $D$, simultaneously for $0<\epsilon,\delta\le1/5$,
$$
\mathcal L_\epsilon(C)\asymp
\sqrt{\frac D{\log(2+D\epsilon^2)}},\qquad
N_{\epsilon,\delta}(C)\asymp
\frac{D\log(1/\delta)}{\epsilon^2\log(2+D\epsilon^2)}.
\tag{2}
$$
The constants are universal. The upper bound uses nonadaptive queries and the lower bound allows adaptive randomization.

In particular, at fixed precision the query cost is of order $D/\log D$ for fixed confidence. At precision $D^{-1/2}$ or finer the entire logarithmic saving disappears. For example at $\epsilon=(\log D)/\sqrt D$ the saving is of order $\log\log D$.

There is a different question when observations agree with the target within specified tolerances. Define the confidence loss
$$
R_C(\rho)=1-\min\{\operatorname{Tr}(C\sigma):
\sigma\text{ allowed},\
|\operatorname{Tr}(P(\sigma-C))|\le\rho\text{ for all }P\in\mathcal P\}.
\tag{3}
$$
For channels this is the all-coordinate interface of [Savadatti and Zhang](https://arxiv.org/abs/2611.27724v1), equations (13)–(22). Their optimized linear slope is $s_{\rm wit}=\mathcal L(C)$, obtained by dropping positivity. Their physical slope $s_{\rm SDP}$ is the right derivative $R_C'(0+)$. Existence follows from concavity of $R_C$, by mixing feasible matrices, and the linear upper bound.

**Theorem 2.** In both experiments, with the same probability guarantee, uniformly for $\rho\ge0$,
$$
R_C(\rho)\asymp\min\left\{1,\rho\sqrt{D/\log D}\right\},
\qquad R_C'(0+)\asymp \sqrt{D/\log D}.
\tag{4}
$$
Further, $\mathcal L(C)/\sqrt D\to\sqrt{2/\pi}$ in probability. Thus in the channel setting the fraction of the original slope remaining after imposing positivity is of order $1/\sqrt{\log D}$ with high probability. The gate dimension in this statement is $\sqrt D$.

### Prior results and boundaries

For either target, $\mathcal L(C)$ is the stabilizer norm minus $1/D$. The omitted nonidentity terms in the channel case vanish by the partial trace. See [Savadatti and Zhang, Eq. (1)](https://arxiv.org/abs/2611.27724v1). For states, [Turkeshi, Dymarsky and Sierant, Eq. (9)](https://arxiv.org/abs/2312.11631) already give the complex Haar Pauli spectrum. Its nonidentity density is proportional to $(1-x^2)^{D/2-1}$, so integrating $|x|$ gives the mean of a nonidentity absolute coefficient as $2\Gamma((D+1)/2)/(D\sqrt\pi\Gamma(D/2))$. Thus the leading mean constant $\sqrt{2/\pi}$ in the state case follows from known one-coordinate statistics. Concentration, truncation in operator norm and construction of physical alternatives require further arguments.

[Fawzi, Oufkir and Salzmann](https://doi.org/10.1103/qd1c-1fk9), Proposition 4 and equation (111), give the state rate up to logarithmic factors. See also [the preprint](https://arxiv.org/abs/2409.04189v1), Theorems 5.1 and 5.3, Remark 5.4 and Proposition 5.5. Their Haar proof uses the maximum Pauli expectation for a lower bound and coefficient sampling for an upper bound. The latter step belongs to the [direct fidelity estimation](https://doi.org/10.1103/PhysRevLett.106.230501) tradition. We keep these ideas, improve the measured operator by allowing small spectral error, and construct additional alternatives for the lower bound as the requested error shrinks. The separate question after their equation (106) about explicit worst-case targets is outside our Haar result.

[Acharya, Dharmavarapu, Liu and Yu](https://arxiv.org/abs/2609.35547v2), §1 and Theorem 1, use full Pauli **basis** outcomes. They can reuse individual qubit outcomes to form many marginal products. The one-bit experiment in (2) does not provide those data. Its lower bound does not apply to that stronger interface, collective measurements, or general access to an unknown channel.

Savadatti and Zhang, Theorems 2–4, establish the linear baseline and characterize strictly positive gain. Their §VIII includes sampled Haar targets. [Chen's two-qubit result](https://github.com/OpenRSI-Foundation/physics-commons/issues/8454) addresses strict gain for every full-support two-qubit unitary. The [EDGE manuscript on Pauli certificates](https://github.com/LUOLINGc325/EDGE-Public/blob/main/papers/pauli-coordinate-certificates-20261124/paper.md) constructs large separations near product structures at matched stabilizer norm. Equation (4) concerns the size of the fully optimized physical cost for typical large targets. It makes no claim for every full-support target.

## 2. From coefficients to operators

Let $\mathcal E\subset\mathcal P$ consist of all nonidentity strings for states and the strings with both $A,B\ne I$ for channels. These are the possible nonzero measured coefficients of $C$. Set
$$
X_P=\sqrt D\,\operatorname{Tr}(CP),\qquad
M(f)=D^{-3/2}\sum_{P\in\mathcal E} f(X_P)P,\qquad
M_r=M(x^r/r!!)
\tag{5}
$$
for odd positive $r$, where $r!!=1\cdot3\cdots r$. Thus $M_1=C-I/D$. We use ordinary, unnormalized traces and Schatten norms, in particular $\|H\|_4^4=\operatorname{Tr}H^4$ for Hermitian $H$.

Raising a coefficient to an odd power emphasizes the larger signals. The transformed operator can have a large Frobenius error, but a small fourth-power sum of its error eigenvalues. This distinction allows an inexpensive extra correction at high precision.

**Lemma 3.** There are absolute $K>1$ and $a>0$ such that with probability at least $1-O(D^{-6})$ in either experiment,
$$
\max_{P\in\mathcal E}|X_P|\le 50\sqrt{\log D},\qquad
\|M_r-C\|_4\le K^rD^{-1/4}
\tag{6}
$$
simultaneously for all positive odd $r\le a\log D$. We may decrease $a$ so that $K^r\le D^{1/16}$ there.

We first prove the moment relations behind this claim. All logarithms are natural.

## 3. The four-coefficient calculation

Pauli labels disregard the overall phase. Their multiplication on labels is addition modulo two in each coordinate of a binary vector, written $\oplus$. A product has normalized trace zero unless its labels sum to zero, in which case that trace has modulus one. We keep the phases in all trace formulas.

**Lemma 4.** For sufficiently large $D$, the following estimates hold uniformly for the integer orders below up to $200\log D$ in total. Constants denoted $C_0$ may be increased by an absolute factor.

1. For a single $P\in\mathcal E$ and positive even $m$,
   $$
   \mathbb E X_P^m=(m-1)!!\left(1+O((1+m)^{40}/D)\right).
   \tag{7}
   $$
   Odd moments vanish.
2. Write $r_1,\ldots,r_4$ for odd positive integers with sum $m$, and
   $$
   J(\mathbf r)=\mathbb E\prod_{i=1}^4 X_{P_i}^{r_i}/\prod_{i=1}^4 r_i!!.
   $$
   In both experiments $|J|\le C_0^m$. If the four $P_i$ are distinct then $|J|\le C_0^m/D$.
3. Suppose the four labels sum to zero. For states require the four strings to be distinct. For channels require the four labels in **at least one register** to be distinct. Then
   $$
   J(\mathbf r)=J(1,1,1,1)+O(C_0^m/D^2).
   \tag{8}
   $$
   In the channel calculation the other register may have repetitions.

The precision of (8) is essential. The number of contributing label quadruples is large enough for an error of order $1/D$ per quadruple to matter in the final operator norm.

### Moment formulas and size of the remainders

Consider a list of $m$ factors, with repetitions grouped into blocks. For a permutation $\sigma$ of these positions let $c(\sigma)$ be its number of cycles and $\Delta_\sigma=m/2-c(\sigma)$. Let $t_\sigma$ be the product, over cycles, of normalized traces of the corresponding ordered products. Terms with fixed points vanish, so every surviving $\Delta_\sigma$ is a nonnegative integer.

For states the expectation of the product of the $m$ scaled coefficients equals
$$
\frac{D^m}{D(D+1)\cdots(D+m-1)}
\sum_\sigma D^{-\Delta_\sigma}t_\sigma .
\tag{9}
$$
Indeed represent the state by a normalized standard complex Gaussian vector. The Gaussian contractions pair each conjugated coordinate with an unconjugated coordinate by a permutation, leaving one trace per cycle. The independent squared length has gamma law with shape $D$ and unit scale. Dividing by its $m$th moment gives (9). The prefactor is $1+O(m^2/D)$.

For channels $X_{A,B}=\operatorname{Tr}(AUBU^\dagger)$. The Haar integral gives
$$
\sum_{\sigma,\tau} d^{-\Delta_\sigma-\Delta_\tau}
\,t^A_\sigma t^B_{\tau^{-1}}\,
[G^{-1}]_{\sigma,\tau},\qquad G_{\sigma,\tau}=d^{-|\sigma^{-1}\tau|},
\qquad |\pi|=m-c(\pi).
\tag{10}
$$
One way to see the formula is to average conjugation by $U^{\otimes m}$. This is orthogonal projection onto the permutation operators by Schur–Weyl duality. Their Gram matrix is $d^mG$, invertible for $m\le d$, and contractions with the tensors of $A$'s and $B$'s produce the two trace factors, with opposite cycle orders. See [Köstenberger](https://arxiv.org/abs/2101.00921v2), Theorem 41 and the Gram matrix discussion preceding Theorem 43, for the Collins–Śniady formula.

Expand $G^{-1}=\sum_{\ell\ge0}(-1)^\ell(G-I)^\ell$. A path from $\sigma$ to $\tau$ of total permutation length $w$ through nonidentity steps costs $d^{-w}$ in absolute value. There are at most $(2m^2)^w$ such paths from a given start, counting all endpoints, since each step of length $j$ is a product of $j$ transpositions and one can mark the breaks. This also proves absolute convergence here. The total exponent
$$
b=\Delta_\sigma+\Delta_\tau+w
$$
is even, since the parity of $w$ is the relative sign parity of the endpoints. A path of length zero has $\sigma=\tau$.

For completeness, a permutation without fixed points and with $\Delta_\sigma=s$ has at most $6s$ positions in cycles of length at least three, since each such length $\ell$ contributes $\ell/2-1\ge\ell/6$. Choose the exceptional positions and permute them arbitrarily, then pair all others. The number of such permutations is at most
$$
(m-1)!!\,(1+m)^{12s}.
$$
For $s=0$ this is immediate. For $s>0$ the sum of possible choices and permutations on at most $6s$ positions is bounded by $\sum_{\ell\le6s}m^\ell\le(1+m)^{12s}$. In (10) count first the start and then the path, ignoring any condition at the endpoint when bounding the number. The total count at exponent $b$ is bounded by $(m-1)!!(1+m)^{18b}$, absorbing the choices of $s,w$ with $s+w\le b$. Thus for (9) the sum starting at $s=s_0$ costs at most $2(m-1)!!((1+m)^{12}/D)^{s_0}$, and for (10) starting at $b=b_0$ at most $2(m-1)!!((1+m)^{18}/d)^{b_0}$. These geometric bounds hold uniformly at the stated logarithmic orders. In the four-block estimates $(m-1)!!/\prod r_i!!\le C_0^m$, for example by the factorial formula and the multinomial theorem. Fixed powers of $m$ are absorbed by increasing $C_0$.

The zeroth terms are pairings in (9) and common pairings in (10). They give $(m-1)!!$ for a single label, proving (7) with the remainder bounds. Flipping its sign by a Pauli conjugation preserves the Haar law, proving the odd-moment statement. For four distinct full labels with odd multiplicities the zeroth terms vanish. The same estimates give part 2.

### Why the next terms are independent of the powers

In the distinct register, four nonzero different labels summing to zero have no nonempty proper subset summing to zero. Thus in any surviving cycle the four block multiplicities are all even or all odd. Since their totals are odd, there must be a cycle of length at least four. The smallest possible $\Delta$ is one, requiring one four-cycle with one position per block and otherwise pairs within individual blocks.

For (9) these are exactly the contributing permutations at $s=1$. Each four-cycle on four blocks lifts to $\prod_i r_i!!$ permutations on the full list. Indeed choose the distinguished position from each block and pair the remaining positions within that block. All those pairs have trace factor one. The four-cycle's trace is independent of the choices. The normalization of $J$ cancels the lift count, and the prefactor correction in (9) only contributes $O(C_0^m/D^2)$.

For (10), suppose the distinct register is the second. At $b=2$ there are just two possibilities.

* $\Delta_\sigma=\Delta_\tau=1$ and $w=0$. The permutations coincide and the common four-cycle has exactly the same lift count.
* $\Delta_\sigma=0$, $\Delta_\tau=1$ and $w=1$. The single transposition must split the four-cycle of $\tau$ into two pairs to give $\sigma$. All the other pairs coincide. This time the sign of the term is negative from the inverse Gram matrix. Whether the split pairs have nonzero traces in the first register depends only on the four block labels. The same multiplicity cancels.

Indeed $\Delta_\tau=2,w=0$ would force $\Delta_\sigma=2$ as well. Reversing the two registers gives the same conclusion. Thus the entire coefficient at $d^{-2}$ is the normalized degree-one coefficient. Terms beginning at $d^{-4}$ satisfy the error bound in (8). This proves Lemma 4.

## 4. Fourth moments and concentration

Put $z_r=\operatorname{Tr}(CM_r)=D^{-2}\sum_{P\in\mathcal E} X_P^{r+1}/r!!$. By (7) and $|\mathcal E|=D^2(1+O(1/D))$,
$$
\mathbb E z_r=1+O(C_1^r/D)
\tag{11}
$$
for an absolute $C_1$. Expand $\mathbb E\operatorname{Tr}M_r^4$. Only quadruples with label sum zero enter, each with a factor of modulus $D^{-5}$ multiplying $J(r,r,r,r)$. At most $D^6$ quadruples are possible, since three labels fix the fourth. For states all but $O(D^4)$ have distinct labels, as any repetition forces two equal pairs. For channels the exceptional quadruples for (8) have paired labels separately in both registers, with at most $O(d^4)$ choices per register and hence $O(D^4)$ in total. Apply (8) on the remaining quadruples and the crude part 2 bound on the exceptions. Keeping the phases, we obtain
$$
\mathbb E\operatorname{Tr}M_r^4
=\operatorname{Tr}(C-I/D)^4+O(C_1^r/D)=1+O(C_1^r/D).
\tag{12}
$$
Here and below absolute constants can increase.

Write $M_r$ in blocks along $\psi$ and its orthogonal complement as
$$
M_r=\begin{pmatrix} z_r & v^\dagger\\ v & B\end{pmatrix}.
$$
The squared Frobenius norm of $M_r^2$ is at least $z_r^4+2\|v\|^4+\operatorname{Tr}B^4$, by retaining the diagonal blocks and using $\operatorname{Tr}(B^2vv^\dagger)\ge0$. Since $z_r\ge0$ and $(z-1)^4\le z^4-4z+3$ for $z\ge0$, (11)–(12) and the Schatten triangle inequality imply
$$
\mathbb E\|M_r-C\|_4^4\le C_2^r/D .
\tag{13}
$$

We record how to use concentration without assuming any of the Pauli coefficients independent. Let $\mathcal G$ be the maximum bound in (6). Taking an even moment near $40\log D$ in (7) and using $(m-1)!!\le m^{m/2}$ gives $\Pr(\mathcal G^c)=O(D^{-12})$ by a union bound. If $f$ is Lipschitz with constant $L$ on the resulting interval, then on $\mathcal G$ Pauli orthogonality gives
$$
\|M(f;C)-M(f;C')\|_F\le L\|C-C'\|_F .
\tag{14}
$$
Indeed $\sum_P |X_P-X'_P|^2\le D^2\|C-C'\|_F^2$.

For any scalar observable Lipschitz with constant $L$ in the Frobenius distance between projectors on $\mathcal G$, extend it with the same constant, for example by taking the infimum of its values plus $L$ times distance. The extension concentrates about its mean with two-sided tail at most $2\exp(-cDt^2/L^2)$ at deviation $t$, by [Meckes and Meckes](https://arxiv.org/abs/1210.2681), Corollary 17. In the state case write $\psi$ as the first column of a Haar unitary of size $D$. The map to $C$ is $2$-Lipschitz. In the channel case the map from $U(d)$ is $2/\sqrt d$-Lipschitz, giving the same exponent. In particular, for a nonnegative observable with mean at most $M$ before extension, it is at most
$$
4M+O\big(L\sqrt{\log D/D}\big)
\tag{15}
$$
except on a set of probability $O(D^{-10})$. Indeed at least half the extended values are at most $4M$ by Markov's inequality and the bound on $\mathcal G^c$, placing the mean of the extension at most $O(L/\sqrt D)$ above this level.

For $f(x)=x^r/r!!$, the derivative on the indicated interval is bounded by $D^{1/16}$ if $a$ in Lemma 3 is small enough. To see this, for $r=2k+1$ its maximum is at most $(2500\log D)^k/k!$, and $k!\ge(k/e)^k$. Apply (15) to $\|M_r-C\|_4$, with Lipschitz constant at most $1+D^{1/16}$ by (14) and $\|\cdot\|_4\le\|\cdot\|_F$. Equation (13) bounds its mean by $C_2^{r/4}D^{-1/4}$. A union bound proves Lemma 3.

The linear coefficient cost has a simple limit. For any fixed label the moments in (7) and the vanishing odd moments yield convergence to a standard normal, which is determined by its moments. The bound on second moments gives uniform integrability of the absolute values. All labels in $\mathcal E$ have the same law within each experiment by unitary invariance. Thus the mean of
$$
\mathcal L(C)/\sqrt D=D^{-2}\sum_{P\in\mathcal E}|X_P|
$$
tends to $\sqrt{2/\pi}$. This scalar is globally $1$-Lipschitz in the projector by Pauli orthogonality, so the same convergence holds in probability.

## 5. Upper bounds and physical robustness

On the event of Lemma 3, $|z_r-1|\le K^r D^{-1/4}$ and $0\le z_r\le2$. For odd $r\ge3$, Cauchy–Schwarz gives
$$
\mathcal L(M_r)=D^{-3/2}\sum_{P\in\mathcal E}\frac{|X_P|^r}{r!!}
\le\sqrt{D\,z_r z_{r-2}/r}.
\tag{16}
$$
For any Hermitian $H$, orthogonality also gives $\mathcal L(H)\le\sqrt D\|H\|_F$.

### Estimation at all precisions

Let $g=\sqrt D\,\epsilon$ and take $r$ the largest odd integer at most $a\log(2+g^2)$, reducing $a$ if necessary. If this leaves no $r\ge3$, the logarithm is bounded by an absolute constant and using $C$ itself suffices. Otherwise let $E=M_r-C$. Subtract from $M_r$ just the spectral part $E_{\rm large}$ of $E$ on eigenvalues of absolute value greater than $\epsilon/2$. Its cost is controlled by
$$
\|E_{\rm large}\|_F\le\frac{2\|E\|_4^2}{\epsilon}
\le\frac{2K^{2r}}{g}=O(1/\sqrt r).
\tag{17}
$$
The last bound holds for $2a\log K<1/4$. The corrected operator $W=M_r-E_{\rm large}$ has operator error at most $\epsilon/2$ and measured cost at most $O(\sqrt{D/\log(2+g^2)})$ by (16)–(17).

Write the measured part of $W$ as $\sum w_P P$ and add its known part exactly in the estimate. Draw a string with probability proportional to $|w_P|$ and multiply its binary outcome by $\mathcal L(W)\operatorname{sgn}(w_P)$. This estimates the measured part without bias, and the operator error contributes at most $\epsilon/2$ bias for the target fidelity. Hoeffding's inequality gives the upper copy bound in (2). The case of zero measured cost needs only the known term.

### Physical interval certificates

For (3), choose $r$ of order $a\log D$ and put $\Pi=I-C$, $E=M_r-C$, $h=\|E\|_{\rm op}$. The matrix
$$
S=h\Pi-\Pi E\Pi
$$
is positive semidefinite and annihilates the target. Thus $W=C-S$ satisfies $\operatorname{Tr}(WC)=1$ and $\operatorname{Tr}(W\sigma)\le\operatorname{Tr}(C\sigma)$ for all physical $\sigma$. To bound its cost observe that
$$
W-M_r=-(E-\Pi E\Pi)-h\Pi .
$$
The first term has rank at most two and Frobenius norm at most $3h$ by expanding $\Pi$. The second costs $h\mathcal L(C)$ because identity is free. Since $h\le D^{-3/16}$, (16) gives $\mathcal L(W)=O(\sqrt{D/\log D})$. Every feasible $\sigma$ in (3) therefore has fidelity at least $1-\rho\mathcal L(W)$.

For the other direction, mix $C$ with $I/D$ in proportion $\min(1,\rho/\chi)$ of the latter, where $\chi=\max_{P\in\mathcal E}|X_P|/\sqrt D$. Both states satisfy the channel marginal when required. This mixture is feasible and loses the mixing proportion times $1-1/D$ in fidelity. The maximum bound in (6) proves (4).

## 6. A bound for the channel marginal

For a lower bound at very high precision we want to suppress large Pauli expectations in the difference of two physical alternatives. An arbitrary traceless difference with small trace norm can be embedded in a difference of states. For channels there is a further constraint on both marginals obtained by tracing out the output. We prove the needed estimate before constructing the alternatives.

For an odd polynomial $f(x)=\sum_{r\ {\rm odd}}\alpha_r x^r$ of degree at most $3\log D$, define
$$
b(f)=\sum_r \alpha_r r!!,\qquad
B(f)=\sum_r|\alpha_r| r!! C_3^r
$$
where $C_3>1$ is a sufficiently large absolute constant. Equivalently $b(f)=\mathbb E[G f(G)]$ for a standard real normal $G$. Equation (7) and the triangle inequality imply
$$
\mathbb E\|M(f)\|_F^2\le B(f)^2
\tag{18}
$$
in both experiments, since the left side is $D^{-2}\sum_{P\in\mathcal E}\mathbb E f(X_P)^2$ and $\sqrt{2(2r-1)!!}\le C_3^r r!!$.

**Lemma 5.** In the channel experiment let $Y=M(f)$ and suppose $b(f)=0$. Then
$$
\mathbb E\left\|\operatorname{Tr}_1 Y^2-\frac{\|Y\|_F^2}{d}I\right\|_F^2
\le \frac{C_4 B(f)^4}{d^3}.
\tag{19}
$$

**Proof.** Use labels $a,b$ for nonidentity Paulis and write $f_{ab}=f(X_{a,b})$. With $B_b$ denoting the Pauli labeled $b$, partial tracing the squared sum in (5) leaves
$$
\operatorname{Tr}_1 Y^2-\frac{\|Y\|_F^2}{d}I
=d^{-5}\sum_{a,b\ne c} f_{ab}f_{ac}B_b^{\mathsf T}B_c^{\mathsf T},
$$
where the condition $b\ne c$ is on the two second-register labels and $a$ ranges freely. The terms $b=c$ are exactly the subtracted scalar. Expand the trace of the square, using a second row label $e$ and second-register pair $j\ne k$. Only $b\oplus c=j\oplus k$ contributes. Every term has prefactor of modulus $d^{-9}$.

* If $b,c,j,k$ are distinct, there are at most $d^{10}$ choices. By summing (8) over the polynomial powers, the leading term is multiplied by $b(f)^4=0$. The remaining expectation of the four factors has absolute value at most $C B(f)^4/d^4$.
* Otherwise $\{b,c\}=\{j,k\}$. If $a\ne e$, there are at most $2d^8$ choices. The four full labels are distinct. The part 2 estimate of Lemma 4 gives $C B(f)^4/d^2$.
* With $a=e$ in the second case there are at most $2d^6$ choices and the crude $C B(f)^4$ suffices.

Multiplying by the prefactor proves (19). In particular a calculation assuming independence of the two registers would miss the split-cycle terms required in (8).

For a Hermitian matrix $Y$ define
$$
J_*(Y)=\|\operatorname{Tr}_1 Y^2\|_{\rm op}^{1/2}
=\sup_{\|v\|=1}\|Y(I\otimes |v\rangle)\|_F .
$$
This is $1$-Lipschitz in Frobenius norm. Equations (18)–(19) and Cauchy–Schwarz give
$$
\mathbb E J_*(M(f))\le C B(f)/\sqrt d .
\tag{20}
$$
Also
$$
\|\operatorname{Tr}_1 |Y|\|_{\rm op}\le \sqrt d\,J_*(Y)
\tag{21}
$$
by applying Cauchy–Schwarz to the trace against $I\otimes |v\rangle\langle v|$. The centering $b(f)=0$ was used only for (19)–(20).

## 7. Hard alternatives at every precision

We construct allowed states $\sigma_+,\sigma_-$ such that for absolute constants,
$$
\begin{aligned}
\sigma_\pm&\succeq I/(4D),\\
\operatorname{Tr}(C(\sigma_+-\sigma_-))&\ge(5/2)\epsilon,\\
\max_{P\in\mathcal P}|\operatorname{Tr}(P(\sigma_+-\sigma_-))|
&\le C_5\epsilon\sqrt{\log(2+D\epsilon^2)/D}.
\end{aligned}
\tag{22}
$$
For $g=\epsilon\sqrt D\ge D^{1/32}$, take $I/D$ and $(1-3\epsilon)I/D+3\epsilon C$. The maximum bound in (6) suffices since $\log(2+g^2)$ is then comparable to $\log D$.

### Suppressing large coefficients

Suppose $g<D^{1/32}$. For an integer $m\ge1$ and a large fixed constant $H$ define the odd function
$$
F_m(x)=\int_0^x e^{-u^2/H}
\sum_{j=0}^{m-1}\frac{(u^2/H)^j}{j!}\,du .
$$
Its absolute value is at most $C\sqrt{Hm}$ by integrating to infinity and using $\Gamma(j+1/2)/j!\le C/\sqrt{j+1}$. Let $k_*=\lceil\log D\rceil$ and $p_m$ be the Taylor polynomial of $x-F_m(x)$ through degree $2k_*+1$. Write $p_m=\sum_{k=m}^{k_*}\alpha_{2k+1}x^{2k+1}$. Indeed the integrand of $x-F_m$ is the product of $e^{-u^2/H}$ with the exponential series tail beginning at $m$. The coefficients satisfy
$$
|\alpha_{2k+1}|\le \frac{2^k}{k!\,H^k(2k+1)},\qquad
|\alpha_{2k+1}|(2k+1)!!\le(4/H)^k .
\tag{23}
$$
On $|x|\le50\sqrt{\log D}$ the omitted tail has size at most $D^{-4}$ for all large $D$ upon choosing $H$ large. Indeed bound each omitted term by $|x|(5000e\log D/(Hk))^k$. The derivative of the polynomial has absolute value at most $\exp(2x^2/H)$ on the same interval.

Put $\beta_m=b(p_m)$ and $f_m(x)=p_m(x)-\beta_m x$, so $b(f_m)=0$. Increase $H$ once so that, for $1\le m\le k_*$,
$$
|\beta_m|+B(f_m)\le e^{-10m},\qquad
\sup_{|x|\le50\sqrt{\log D}}|f'_m(x)|\le 2D^{1/16}.
\tag{24}
$$
This follows by summing the geometric bound in (23). We use the polynomial only to analyze the tails and obtain small marginal cost.

Write $Y_m=M(f_m)$. From (14)–(15), (18) and (20), except with probability $O(D^{-6})$ the following bounds hold simultaneously for all these $m$, with $\eta_m=C_6 e^{-10m}+D^{-1/8}$:
$$
\begin{array}{ll}
\|Y_m\|_F\le\eta_m & \text{in either experiment},\\
\sqrt d\, J_*(Y_m)\le\eta_m & \text{for channels}.
\end{array}
\tag{25}
$$
In the second line the concentration error in (15) is multiplied by $\sqrt d=D^{1/4}$, still giving $O(D^{-3/16}\sqrt{\log D})$. This is why a bound on the mean of $J_*$ is sufficient. Consequently $\operatorname{Tr}|Y_m|\le\sqrt D\,\eta_m$ for states and $\operatorname{Tr}_1 |Y_m|\preceq\eta_m I$ for channels by (21).

### Embedding into physical states and channels

Choose $m=m_0+\lceil\log(2+g^2)\rceil$ with $m_0$ a sufficiently large absolute integer. This is at most $k_*$ for large $D$ in the current range. Write
$$
W=(1-\beta_m)(C-I/D)-Y_m,\qquad
Z=|1-\beta_m|(C+I/D)+|Y_m|.
$$
Then $-Z\preceq W\preceq Z$, $W$ is traceless and in the channel case $\operatorname{Tr}_1 W=0$. From (24)–(25),
$$
\operatorname{Tr}(CW)\ge (1-|\beta_m|)(1-1/D)-\eta_m\ge0.9.
$$
Since $W=M(x-p_m(x))$, its measured expectations on $\mathcal E$ are $(X_P-p_m(X_P))/\sqrt D$. Their absolute values are bounded by $C\sqrt{m/D}$ by the approximation to $F_m$. All other measured expectations of $W$ vanish.

Take $s=3\epsilon/2$. With $m_0$ large and $D$ sufficiently large we have
$$
s\left(2|1-\beta_m|+\sqrt D\,\eta_m\right)\le3/4.
\tag{26}
$$
Indeed $s\le3/10$, $g e^{-10m}\le e^{-10m_0}$ and $g D^{-1/8}<D^{-3/32}$. For states set
$$
\sigma_\pm=s(Z\pm W)+(1-s\operatorname{Tr}Z)I/D .
$$
For channels set
$$
\sigma_\pm=s(Z\pm W)+(I/d)\otimes(I/d-s\operatorname{Tr}_1 Z).
$$
The first construction gives trace one and the second gives exactly the required marginal. By (25)–(26) both include at least $I/(4D)$ from the final summand. Their difference is $2sW$, proving (22) in the remaining regime.

### From the pair to lower bounds

If $\|V-C\|_{\rm op}\le\epsilon$, its expectation difference on these alternatives is at least $\epsilon/2$ since the trace norm of their difference is at most two. Expanding in the Pauli basis, the same difference is bounded above by $\mathcal L(V)$ times the maximum in (22), since all omitted expectations agree. This proves the lower bound in (1)–(2).

The identity measurement carries no information. For any nonidentity Pauli the two probability laws give each outcome probability at least $1/8$. Their relative entropy is at most a constant times the square of the expectation difference, by the elementary chi-squared bound for Bernoulli laws. For adaptive experiments include the chosen measurements in the history. Their conditional choice kernel at a given history is the same in the two worlds. The chain rule therefore bounds relative entropy after $N$ observations by
$$
C_7N\epsilon^2\log(2+D\epsilon^2)/D.
$$
Any estimator with the required risk distinguishes the two alternatives by thresholding at their midpoint. Data processing gives a lower bound $(1-2\delta)\log((1-\delta)/\delta)\gtrsim\log(1/\delta)$. This proves the copy lower bound. The concentration events used above concern only the target and finitely many polynomial orders, hence they give simultaneous guarantees over both parameters. This completes the proof.

## 8. Reproducibility and a finite illustration

Run **python3 check.py** with Python 3.10 or newer. The standard-library tests invert the Gram series by convolution in the permutation group through order $d^{-4}$. They check 42 combinations of Pauli words and odd powers of total degree at most eight. In 18 cases the split term contributes to the $d^{-2}$ coefficient. The combined coefficient agrees with the one at degree one in every block, while the $d^{-4}$ coefficient differs in 25 cases. A deliberate repetition in both registers breaks the common-coefficient conclusion. The program also checks the analogous state leading terms, 595 exact Taylor coefficients and matrix reconstructions and partial traces for three small gates.

A separate character expansion in `challenge.py` takes a repeated first-register Pauli and four commuting, distinct second-register strings whose product is identity. For all twelve unordered quadruples of odd powers of total degree at most twelve the exact leading coefficient of $d^2 J$ in the limit is $-6$. For the same four commuting labels in the state experiment the limiting $D J$ is $+6$. The review gives the calculation. The minus sign tests the splitting term of Section 3.

The numerical experiment runs with

    export OPENBLAS_NUM_THREADS=1
    uv run --python 3.12 --with numpy==2.6.0 python check.py --gates

Here is a small-scale test of the slope bounds in (4). For each dimension use 16 seeded Haar gates and a cubic polynomial. Put $S=h\Pi-\Pi M_3\Pi$, where $h$ is the largest eigenvalue of $\Pi M_3\Pi$ plus $10^{-11}$. Minimize $\mathcal L(C-tS)$ for $t\ge0$. This is a weighted median of the ratios of measured coefficients of $C$ to the corresponding nonzero coefficients of $S$, with weights equal to the absolute denominators, restricted to the nonnegative half-line. In exact arithmetic this family gives an upper bound on the physical slope because $S$ is positive and annihilates the target. The lower bound is $(1-1/D)/\chi$ from the mixture in §5.

| Gate dimension $d$ | Linear slope | Cubic upper | Mixture lower |
|---:|---:|---:|---:|
| 4 | 2.838410 | 2.838410 | 1.284783 |
| 8 | 6.227883 | 6.204599 | 2.109089 |
| 16 | 12.696289 | 10.892033 | 3.667707 |
| 32 | 25.493133 | 18.592083 | 6.239515 |

Entries are sample means, rounded to six decimals. These floating-point results illustrate a feasible family. They give neither certified optimal slopes nor an asymptotic test. In particular, the absence of visible improvement at $d=4$ is compatible with strict improvement using a different positive matrix.

The accompanying **formal/Pauligain.lean** uses Lean 4 and its standard library. It checks the leading deficit alternatives, the distinguished cycle length budget, the double-factorial inequality, the scalar fourth-power inequality, spectral trimming on finite rational lists, the separated-pair arithmetic and the finite weighted cancellation in (19) under the leading-factor hypothesis. The Haar moment identities, analytic bounds and statistical arguments are proved in the text.
