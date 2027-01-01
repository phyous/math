## Abstract

Two entangled photon pairs each have $D$ equally weighted modes. A fixed passive optical circuit measures one photon from each pair together with exactly $d-2$ ancillary photons. How often can it leave a maximally entangled pair on any known $d$-dimensional subspaces? At $d=2$ the probability can tend to one as $D$ increases. For every fixed $d\ge3$ we prove that even with local filtering the optimum tends to a constant between $1/(d-1)$ and $(d-2)/(d-1)$. We give a variational formula and explicit finite-size bounds. For qutrits the limit is $1/2$ and the probability never exceeds $1/2$ at any $D$. Without filtering, the optimal qutrit probability instead decays as $\Theta(1/D)$. We prove the finite ceiling using an alternating matrix with conserved total squared norm. The large-dimension argument replaces the optical circuit by a random matrix on independent labels.

## 1. Question, model and results

A single photon spread coherently over $D$ orthogonal modes carries a $D$-dimensional state. Start with two independent maximally entangled pairs
$$
D^{-1/2}\sum_{i=1}^D |i\rangle_{A'}|i\rangle_A ,
\qquad D^{-1/2}\sum_{j=1}^D |j\rangle_{B'}|j\rangle_B .
$$
The primes denote the two surviving systems, called parents. We choose one passive interferometer on the two signal photons $A,B$, a normalized ancillary state of exactly $r=d-2$ photons on disjoint input modes and any additional vacuum modes. All output occupations are measured with ideal photon counting. There is no feed-forward during this measurement. Neither parent is measured in advance.

A success leaves the parents maximally entangled with exactly $d$ nonzero Schmidt coefficients, all equal. The subspaces and local bases may depend on the detection record. Throughout, $D\ge d\ge3$. Let $P_d(D)$ denote the supremum of the success probability when the parents can use local operations with classical communication after detection, counting the failure probability of any filter. Let $P_d^0(D)$ require the detected state to be maximally entangled already, up to local isometries. Pure ancillary states suffice in either case. For a mixture, even revealing the chosen pure component would give at most the supremum for pure inputs. We allow arbitrary finite numbers of modes.

[Yamazaki and Azuma](https://arxiv.org/abs/2407.10893v1), pp. 1–2, obtain success $1-1/D$ for a two-dimensional subspace without ancillary photons. In their [December 2026 manuscript](https://arxiv.org/abs/2612.43102v1), Conclusion, p. 6, Üstün and Gullans ask whether large inputs can similarly help when $d>2$. Their Theorem 1 gives $P_d(d)\le1/d$. The dimension of the input matters. A circuit that can choose among many possible output subspaces is a different experiment from padding a fixed small input with vacuum.


**Theorem 1 (large input dimension).** For every $d\ge3$ there is a constant $c_d$ satisfying
$$
\frac1{d-1}\le c_d\le\frac{d-2}{d-1},
\qquad
c_d\frac{(D-r)(D-r-1)}{D^2}
\le P_d(D)
\le\left(\sqrt{c_d}+\frac{\sqrt 2\,d(d-1)}{\sqrt D}\right)^2.
\tag{1}
$$
In particular $\lim_{D\to\infty} P_d(D)=c_d<1$. A uniform ancillary state with three-port mixing in each bin achieves the left probability with $c_d$ replaced by $1/(d-1)$. For each fixed $d$ and sufficiently large $D$ this already exceeds the upper bound at $D=d$.

**Theorem 2 (qutrits and filtering).** For all $D\ge3$,
$$
\frac{(D-1)(D-2)}{2D^2}\le P_3(D)\le\frac12,
\qquad P_3^0(D)=\Theta(1/D).
\tag{2}
$$
In contrast, for $d\ge4$,
$$
P_d^0(D)\ge 2\lfloor D/d\rfloor^2/D^2.
\tag{3}
$$
The exact limiting constant in (1) for $d\ge4$, the best finite $P_3(D)$ and the unrestricted scaling of $P_d(d)$ as $d$ grows remain undetermined here. We do not address more ancillary photons, shared auxiliary entanglement on the signals, adaptive interferometers, loss or approximate output entanglement.

### The variational formula

Let $Z_1,\dots,Z_d$ be independent with a common law on an arbitrary finite set. Take any complex symmetric function $g$ of $r$ such labels with $\mathbb E|g(Z_1,\dots,Z_r)|^2>0$. Form a symmetric $d$-by-$d$ matrix $H$ with zero diagonal by putting
$$
H_{ij}=g\big((Z_k)_{k\notin\{i,j\}}\big),\qquad i\ne j.
$$
Then
$$
c_d=\frac1{d-1}\sup_{g,\,\mathrm{law}(Z)}
\frac{\mathbb E\,s_{\min}(H)^2}{\mathbb E|g(Z_1,\dots,Z_r)|^2},
\tag{4}
$$
where $s_{\min}$ is the smallest singular value. This reduces an optimization over optical circuits with increasing dimension to a fixed number of independent draws. The alphabet can be arbitrarily large.


### Related results

The photon-count restriction has a classical antecedent. [Calsamiglia, note 22](https://arxiv.org/abs/quant-ph/0108108) observes that the Schmidt rank of a click pattern cannot exceed the number of particles involved, including auxiliaries. His Eqs. (21)–(22) also yield a one-half limit, for **two qubits** and no auxiliary photons. Our one-half result concerns a three-dimensional target with a third photon, arbitrary input dimension and filtering counted in the success probability.

Our photon budget and output rank condition follow the model of Üstün and Gullans. Using fewer than $d-2$ ancillary photons forces the rank below $d$, by the expansion in §2. Local filtering uses the pure-state conversion rule of [Vidal](https://doi.org/10.1103/PhysRevLett.83.1046) and the extra-dimensional corrections of [Üstün, Rieffel, Devitt and Saied](https://arxiv.org/abs/2505.16816v2), §IV A. Their Protocol III.3 on pp. 8–9 increases the number of modes with vacuum. In our model the extra dimensions carry fully entangled inputs. [Laha and van Loock](https://arxiv.org/abs/2606.24591v2) study a different resource, auxiliary entanglement carried by the signal photons themselves.

[Baghdasaryan, Joarder and Steinlechner](https://arxiv.org/abs/2509.02817v3), §2.2 and equations (7)–(8), swap qutrit entanglement embedded in four modes using an ancillary pair. Their inputs have Schmidt rank three and they measure four photons. Here the qutrit output uses a single ancillary photon and inputs of variable Schmidt rank. [Tanji, Shimizu and Takeoka](https://arxiv.org/abs/2507.04322v3) use photon-number encoding. [Yamazaki](https://arxiv.org/abs/2610.03408v1) considers higher-dimensional resources with two-dimensional outputs.

For $D=d$ the even-dimensional construction of probability $2/d^2$ is reviewed by Üstün et al., §III A. [Qian](https://github.com/QingyunQian/OpenProblemHunter/tree/24a719631c91966e149db3b1591248d499b6ee52/problems/PC-015936-solution) extends this value to odd $d\ge5$ using a symmetric unitary with zero diagonal. A [related analysis](https://github.com/QingyunQian/OpenProblemHunter/tree/88acf2e98ee99ebb73b04f6c58bae908d70ef1ed/problems/PC-015463-result) proves optimality in a bin-preserving class with $D=d$. We use the same unitary design in (3) and include its short verification.

## 2. Optical amplitudes

For output mode $i$ let $x_i,y_i\in\mathbb C^D$ collect the optical transfer amplitudes from the $D$ input modes of $A$ and $B$ respectively, written as column vectors. The columns of the optical unitary are orthonormal, so
$$
\sum_i x_i x_i^\dagger=\sum_i y_i y_i^\dagger=I_D .
\tag{5}
$$
With both signal inputs replaced by vacuum, let $h_T$ be the amplitude to find the ancillary state alone on $r$ distinct modes $T$, one photon each. Thus $\sum_{|T|=r}|h_T|^2\le1$. Collisions may account for missing mass.

For any detection record its unnormalized parent coefficient matrix is a sum of terms with left vector $x_i$ for occupied modes $i$. Indeed the creation operator of the first signal is a linear combination of output creation operators, each of which must add a photon to an occupied mode of the final pattern. Rank is therefore at most the number of occupied modes. Local pure-state operations cannot increase it on any branch. Since the total photon number equals $d$, only sets $S$ of $d$ distinct occupied modes matter. Expanding both signal creation operators gives the unnormalized coefficient matrix
$$
C_S=\frac1D\sum_{\substack{i,j\in S\\i\ne j}}
h_{S\setminus\{i,j\}} x_i y_j^{\mathsf T}.
\tag{6}
$$
There are no occupation factors because each selected mode was empty when its photon was added. The transpose in (6) is ordinary. The probability of this record is $\|C_S\|_F^2$.


Let $s_d$ denote the $d$th largest singular value. The optimal filtered contribution of $S$ is
$$
d\,s_d(C_S)^2.
\tag{7}
$$
Indeed attenuate every nonzero Schmidt coefficient to the smallest one, with zero success when the rank is deficient. Conversely, for a local measurement, the reduced states of the untouched party sum to the original one when left unnormalized. On its support of dimension $d$, the sum of their least eigenvalues is at most the original least eigenvalue by the minimum Rayleigh quotient. Rank-deficient branches cannot succeed. Applying this at each step bounds the total probability of all successful leaves by (7), equivalently the last tail bound in Vidal's rule. This bound also holds for limits of local protocols. An attenuating filter on a single surviving photon can be implemented by local mode rotations and coupling each Schmidt mode to vacuum, accepting no counts on the added ports.

## 3. A finite upper bound for qutrits

Suppose $d=3$, so $h_{\{i\}}=z_i$ are the components of a unit vector $z$ orthogonal to the $2D$ optical signal columns. For $S$ of size three, put signs in (6) according to the order of $i,j$ and the remaining index $k$ in $S$. More precisely, define
$$
F_S=D^{-1}\sum_{(i,j,k)\,\mathrm{ordering\ of}\ S}
\operatorname{sgn}(i,j,k)\,x_i y_j^{\mathsf T} z_k,
$$
using the increasing order of $S$ as reference. Each entry is $1/D$ times a three-row minor of three orthonormal optical columns. The Cauchy–Binet identity, summed over the $D^2$ entries, gives
$$
\sum_S \|F_S\|_F^2=1 .
\tag{8}
$$

We claim $\|F_S\|_F^2\ge6 s_3(C_S)^2$. Suppose $C_S$ has rank three. Then the three left vectors and three right vectors are separately independent and every $z_i$ in $S$ is nonzero. The last fact follows because the symmetric three-by-three coefficient matrix in (6) has determinant $2\prod_{i\in S}z_i$. Use orthonormal bases of the spans of those vectors on each side. In these coordinates form invertible $X,Y$ with columns $x_i/z_i,y_i/z_i$, and put $t=D^{-1}\prod_{i\in S}z_i$. Then
$$
C_S=t X K Y^{\mathsf T},\qquad F_S=t X L Y^{\mathsf T},
\qquad
K=\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix},
\quad
L=\begin{pmatrix}0&1&-1\\-1&0&1\\1&-1&0\end{pmatrix}.
$$
The matrix $C_S^{-1}F_S$ is similar to $K^{-1}L=-L$, with eigenvalues $0,\pm i\sqrt3$. By unitary triangularization its squared Frobenius norm is at least six. Multiplying on the left by $C_S$ proves the claim. If the rank is smaller the claim is immediate. Summing (7) using (8) gives $P_3(D)\le1/2$ for every $D$.


## 4. Replacing the optical vectors

Use the probability weights
$$
p_i=\|x_i\|^2/D,\qquad q_i=\|y_i\|^2/D .
$$
Write $u_i=x_i/\|x_i\|$ and $v_i=y_i/\|y_i\|$, assigning arbitrary unit vectors for zeros. Equation (5) yields
$$
\sum_i p_i u_i u_i^\dagger=\sum_i q_i v_i v_i^\dagger=I_D/D .
\tag{9}
$$
For each $S$ separately we replace the $u_i$, $i\in S$, by orthonormal columns $u'_i$ and similarly $v_i$ by $v'_i$. The new matrix $C'_S$ has the singular values, with additional zeros if necessary, of
$$
B_{ij}=\sqrt{p_i q_j}\, h_{S\setminus\{i,j\}}\quad(i\ne j),\qquad B_{ii}=0,\qquad i,j\in S.
\tag{10}
$$
We claim that the replacements can be made so that
$$
\sum_{|S|=d}\|C'_S-C_S\|_F^2\le\frac{2d(d-1)^2}{D}.
\tag{11}
$$
The replacements are only for analysis. There is no need for the choices on overlapping sets to agree.

Indeed let $U$ have columns $u_i$ in $S$ and let $G=U^\dagger U$. Factor $U=U'\sqrt G$ by polar decomposition, extending the partial isometry to an isometry since $D\ge d$. Then
$$
\|u_i-u'_i\|^2\le\sum_{k\in S\setminus\{i\}}|\langle u_i,u_k\rangle|^2
$$
by $(\sqrt s-1)^2\le(s-1)^2$ for $s\ge0$ and functional calculus on $G$. Also $\langle u'_i,u_i\rangle$ is real in $[0,1]$, and likewise for $v$. The squared Frobenius change of $u_i v_j^{\mathsf T}$ is therefore at most the sum of the two squared vector changes, by $1-ab\le(1-a)+(1-b)$.

Cauchy–Schwarz over the $d(d-1)$ terms in (6) bounds the squared error for $S$ by $d(d-1)$ times the sum of these squared changes weighted by $p_i q_j |h_T|^2$, $T=S\setminus\{i,j\}$. For the $u_i$ change hold $T,j$ fixed. By (9) summing over permissible $i$ gives
$$
\sum_{i\notin T\cup\{j\}}p_i
\sum_{k\in T\cup\{j\}}|\langle u_i,u_k\rangle|^2
\le (d-1)/D .
$$
Summing over $T,j$ costs at most one in the other weights. The $v_j$ argument is identical. This proves (11), including when the ancillary photons favor modes with highly correlated signal vectors.

Since each singular value changes by at most the Frobenius error, the triangle inequality gives
$$
\left(\sum_S d\,s_d(C_S)^2\right)^{1/2}
\le\left(\sum_S d\,s_{\min}(B_S)^2\right)^{1/2}
+\frac{\sqrt2\,d(d-1)}{\sqrt D},
\tag{12}
$$
where $B_S$ denotes (10).


## 5. Proof of the variational formula

### Upper bound

We may use the same probability weights on both sides of (10) when bounding its smallest singular value from above. For a symmetric complex matrix $A$ and positive diagonal matrices $P,Q$,
$$
s_{\min}(PAQ)\le s_{\min}(R A R),\qquad R=(PQ)^{1/2}.
\tag{13}
$$
For invertible $A$, apply the three-lines theorem to matrix elements between unit vectors of
$$
Q^{z-1}P^{-z} A^{-1}P^{z-1}Q^{-z}
$$
on $0\le\operatorname{Re}z\le1$. It is bounded there. The boundary operator norms equal $\|(PAQ)^{-1}\|_{\rm op}$ on both vertical lines, since imaginary powers are unitary and interchanging the two diagonals gives a transpose. At $z=1/2$ this bounds $\|(RAR)^{-1}\|_{\rm op}$ as required. If any factor is singular both smallest singular values vanish.

Take $P_{ii}=\sqrt{p_i}$, $Q_{ii}=\sqrt{q_i}$. Then $R_{ii}^2=\sqrt{p_iq_i}$, of sum at most one over all modes. Renormalizing these weights can only increase the new singular values. If their sum vanishes all original contributions are zero. Otherwise write $w_i$ for the normalized weights, discarding zero weights since any $S$ containing one contributes zero to (10).

Use these weights as the common law in (4). For distinct indices define
$$
g\big((i)_{i\in T}\big)=\frac{h_T}{\prod_{i\in T}\sqrt{w_i}},
$$
and set $g=0$ on tuples with a repeated index. Then $\mathbb E|g|^2\le r!$. For distinct draws in a set $S$, multiplying $H$ by $\prod_{i\in S}\sqrt{w_i}$ gives precisely the matrix (10) with common weights $w$. It follows by summing the $d!$ orders of each distinct set and discarding nonnegative repeated-index terms that
$$
\sum_S d\,s_{\min}(B_S)^2
\le \frac d{d!}\mathbb E\,s_{\min}(H)^2
\le \frac{d(d-1)r!}{d!}c_d=c_d .
\tag{14}
$$
The zero-function case is immediate. Here $c_d$ is defined by (4). Equations (12)–(14) prove the upper probability bound in (1).


### A circuit for the converse

Use $D$ bins, each with three input modes corresponding to $A,B$ and the ancilla. Apply a three-by-three Fourier unitary independently in each bin. Let the ancillary input be a superposition over $r$ distinct bins with amplitudes $a_T$, one photon in each chosen ancillary mode. Accept for consideration only records with $d$ different bins $S$.

For any such record its only possibly nonzero signal coordinates on each side lie in the bins $S$. The $d$-by-$d$ matrix there is, up to diagonal unitaries,
$$
D^{-1}3^{-d/2} A_S,\qquad
(A_S)_{ij}=a_{S\setminus\{i,j\}}\quad(i\ne j),\qquad (A_S)_{ii}=0.
$$
Indeed, factor out the product of all the ancillary-column entries of the selected Fourier outputs. The remaining signal-to-ancillary ratios are unit phases depending only on the row or column. All $3^d$ choices of ports give the same singular values. Their total filtered probability summed over $S$ is $dD^{-2}\sum_S s_{\min}(A_S)^2$.

Assign independent labels of the law in (4) to the $D$ bins and take $a_T$ proportional to the values of $g$ on $T$, normalized by the square root of the sum of squared magnitudes. Before normalization the expectations of the numerator $\sum_S s_{\min}(A_S)^2$ and denominator $\sum_T |a_T|^2$ are respectively $\binom Dd \mathbb E s_{\min}(H)^2$ and $\binom Dr \mathbb E |g|^2$. There exists a labeling of nonzero denominator with ratio at least the ratio of expectations, since zero denominator implies zero numerator. This deterministic circuit therefore achieves at least
$$
\frac{d\binom Dd}{D^2\binom Dr}
\frac{\mathbb E s_{\min}(H)^2}{\mathbb E |g|^2}.
$$
Taking the supremum proves the lower probability bound in (1). In particular $g=1$ makes $H$ the all-ones matrix minus identity. Its smallest singular value equals one. This gives the explicit uniform construction and the lower bound on $c_d$.


## 6. Why the limit is below one

In (4), condition on $T=(Z_3,\ldots,Z_d)$, leaving the first two labels independent. Define a vector $v(x)\in\mathbb C^r$ with components
$$
v(x)_k=g(x,T\text{ with its }k\text{th position deleted}),\qquad 1\le k\le r.
$$
The upper-left two-by-two principal submatrix of $HH^\dagger$ is $|g(T)|^2 I_2$ plus the Gram matrix of $v(Z_2),v(Z_1)$ treated as rows. The least eigenvalue of this principal submatrix bounds $s_{\min}(H)^2$ from above.

For two independent copies $v,w$ of a random vector in $\mathbb C^r$, write $a=\|v\|$, $b=\|w\|$ and $t=|\langle \hat v,\hat w\rangle|$ for the absolute inner product of their unit directions. Zero vectors get arbitrary unit directions. The least eigenvalue of their two-by-two Gram matrix is at most $ab(1-t)$. For $ab>0$ its larger eigenvalue is at least $ab(1+t)$ by the Rayleigh quotient with two equal magnitudes and phase chosen to align the cross term. Divide the determinant $a^2b^2(1-t^2)$ by this bound. The zero case follows directly.

Put $M=\mathbb E[a\hat v\hat v^\dagger]$. By independence and $t\ge t^2$,
$$
\mathbb E[abt]\ge\mathbb E[abt^2]=\operatorname{Tr}M^2
\ge(\mathbb E a)^2/r .
$$
Thus the mean smaller eigenvalue is at most $(1-1/r)(\mathbb E a)^2\le(1-1/r)\mathbb E a^2$. Apply this conditionally and then average over $T$. Each coordinate of $v(Z_2)$ has second moment $\mathbb E|g|^2$. We get
$$
\mathbb E\,s_{\min}(H)^2
\le \mathbb E|g|^2+(1-1/r)r\mathbb E|g|^2
=r\mathbb E|g|^2 .
$$
This proves $c_d\le(d-2)/(d-1)$ and completes Theorem 1. For $r=1$ the second term vanishes, independently giving the limiting qutrit ceiling of §3.


## 7. Success without a filter

### Qutrit upper bound

With $d=3$, every matrix $C'_S$ of §4 satisfies
$$
6s_3(C'_S)^2\le\|C'_S\|_F^2 .
\tag{15}
$$
Indeed the signed matrix made with the same replacements has the same Frobenius norm, since the six outer products are mutually orthogonal. The pointwise comparison in §3 applies to these vectors as well.

For an already successful record, $\|C_S\|_F=\sqrt3\,s_3(C_S)$. Write $e_S=\|C_S-C'_S\|_F$. By (15),
$$
\|C_S\|_F\le\sqrt3\, e_S+\|C'_S\|_F/\sqrt2
\le(\sqrt3+1/\sqrt2)e_S+\|C_S\|_F/\sqrt2.
$$
Thus the total probability of such records is at most $24(\sqrt6+1)^2/((\sqrt2-1)^2 D)$ by (11). This proves the required order. The constant is loose.

### A qutrit construction

We make just one of the two signal systems use correlated transfer vectors. Put $k=\lfloor D/3\rfloor$. Split $3k$ bins into three classes of size $k$. In each bin $i$ of class $a$, arrange three incoming rows, on disjoint signal and ancillary paths, as follows.

* On path $A$ use the real row with signal vector $k^{-1/2}K^{-1} e_a$ in the first three input coordinates, zero elsewhere. Here $K$ is as in §3.
* On path $B$ use the distinct standard vector $e_i$.
* On the ancillary path use one photon uniformly distributed over the $3k$ bins.

These prescriptions are feasible. On the first three $A$ inputs the sum of the designated row outer products is $K^{-2}\preceq I$, since the eigenvalues of $K$ are $2,-1,-1$. Append rows realizing the positive remainder, extend the remaining input columns on disjoint modes and complete the isometry to a unitary. This uses only vacuum beyond the specified photon. The $B$ and ancillary paths admit separate unitary completions.

In each bin mix the three paths and one vacuum mode by a real four-by-four Hadamard unitary with all entries $\pm1/2$. Consider records with one detection in each of three bins, one bin per class. Keep port choices for which the three ratios of the $A$ entry to the ancillary entry are equal. Each sign occurs on two ports, so $16$ of the $64$ choices survive.


Factor the three ancillary port entries as in §5. The common $A$ ratio supplies only a sign, and the $B$ ratios are column signs. Up to these signs and the isometric embedding on each side, the parent matrix is
$$
\frac{K^{-1}K}{8 D \sqrt{k}\sqrt{3k}} .
$$
Every selected record is successful without filtering. With $k^3$ choices of bins, the probability is
$$
16k^3\frac{3}{64D^2 k(3k)}=\frac{k}{4D^2}.
\tag{16}
$$
Together with §3 and the uniform circuit this proves both qutrit statements of Theorem 2.

### Other target dimensions

For each $d\ge4$ take a symmetric zero-diagonal unitary $V$. Use two-by-two exchange blocks for even dimensions. For odd dimensions use one five-by-five block and exchange blocks for the rest. In the five-by-five block put $1/2$ on the edges of a five-cycle and $\exp(2\pi i/3)/2$ on the remaining off-diagonal entries. Every row has norm one and two distinct rows have inner product $(1+2\cos(2\pi/3))/4=0$.

Divide $d k$ bins into $d$ classes of size $k=\lfloor D/d\rfloor$ and use the circuit of §5. Use only ancillary patterns with one bin in each of $r$ distinct classes. If the omitted classes are $a,b$, set
$$
a_T=\sqrt{2/d}\ k^{-r/2} V_{ab}.
$$
This has squared norm one because $\sum_{a<b}|V_{ab}|^2=d/2$. Every pattern selecting one bin per class gives the matrix $V$ up to a scalar, row phases and column phases. Summing over the $k^d$ bin choices and all ports gives
$$
\frac{d}{D^2} k^d\frac2d k^{-r}=\frac{2k^2}{D^2}.
$$
This proves (3). The qutrit exception is substantial. With filtering, high-dimensional inputs give limiting probability $1/2$. Without it, increasing the input dimension eventually drives the optimum to zero even though the experimenter has more subspaces to choose from.


## 8. Reproduction

Run **python3 check.py** with Python 3.10 or later. Integer calculations enumerate 62,720 triples of occupied modes across assignments of signal and ancillary columns of an eight-port Hadamard unitary. Of these, 25,088 yield full rank. The test computes the physical amplitudes as permanents and the alternating amplitudes as determinants. It checks (8) and excludes positive definiteness of $6 C_SC_S^\dagger-\|F_S\|_F^2 I$ by the leading principal minors. It separately tests all 64 port choices in §7, all 3,267 Fourier port assignments at dimensions three through seven, and the phases of the five-cycle block.

The optional numerical tests run with

    export OPENBLAS_NUM_THREADS=1
    uv run --python 3.12 --with numpy==2.6.0 python check.py --numeric
    uv run --python 3.12 challenge.py

The separate challenge program expands full three-photon outputs including repeated modes for irregular mixing and two structured circuits. The optional tests in the first program evaluate 6,602 distinct-mode records for seeded complex unitaries with all auxiliary photons starting in a single ancillary mode. They compare the original, orthogonalized and geometrically reweighted singular values and the aggregate error bounds. They also enumerate 5,440 tuples of independent labels including repetitions for complex functions in (4). The numerical checks use floating point and finite examples. They provide no assumption about which interferometer is optimal.

**formal/Fusion.lean** uses Lean 4 with its standard library. On rational data it checks the alternating identities and characteristic polynomial, the three-mode determinant, the scalar deduction from the two-row eigenvalue constraints, a finite-list trace inequality on eigenvalues and the tensor change inequality. The optical representation, polar decomposition, interpolation step and probabilistic results are established in the paper.
