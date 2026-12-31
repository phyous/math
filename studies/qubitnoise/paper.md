## Abstract

A proposed quantum Rényi functional takes cumulants of the difference of two matrix logarithms. Meunson and Deesuwan ask whether it obeys data processing, and conjecture that its negative at order zero decreases under channels that preserve commutation. Both statements fail for a single qubit. The same partial phase flip gives unbounded increases for every fixed order above one and, with the inputs interchanged, for the proposed measure at order zero. We classify the qubit channels for which these increases are unbounded. A nonconstant, nonunitary channel can give unbounded increases above order one exactly when some input gives a pure output. At order zero one needs in addition two outputs that do not commute. With input eigenvalues bounded below by $m$, every unbounded case has maximum increase asymptotic to $\log(1/m)$. The counterexamples use positive definite states throughout.

## What is at stake

If a score measures how well two preparations can be distinguished, discarding experimental information should never raise that score. For a measure of failure to commute, the natural test is weaker. At least a channel that sends every commuting pair to a commuting pair might be expected to decrease the measure.

Meunson and Deesuwan [1, Eq. (29) and §VIII.C] ask about the first test for a cumulant-based functional. Their Conjecture 15 [1, p. 18, Eq. (201)] proposes the second test for a related statistic. They report no violations in samples of 50,000 pairs per noise setting for the second test, and summarize earlier numerical work [2] near order one. We give a finite counterexample at order $1.2$ and at order zero using the channel in [1, Fig. 1] up to change of basis. A classification then distinguishes channels with arbitrarily large violations from those with a uniform bound.

For positive definite density matrices $A,B$, set
$$
 D_\alpha(A,B)=\frac{1}{\alpha-1}
 \log\operatorname{Tr} A\exp((\alpha-1)(\log A-\log B)),
 \qquad
 Q(A,B)=\log\operatorname{Tr} A\exp(\log B-\log A).
$$
Logs are natural. The exponential is a single matrix function. The main domain of $D_\alpha$ is $\alpha>1$. The statistic $Q=-D_0$ uses regularization as in [1, Eqs. (30), (32), (193)]. For a common input eigenvalue floor $0<m<1/2$, the admissible qubits are exactly $(1-2m)P+mI$ with $P$ a density matrix. This is their regularization with $\epsilon=2m$. The pair giving the increase need not commute. For any quantum channel $N$ the outputs have the same support, that of $N(I)$, since $mN(I)\le N(A),N(B)\le(1-m)N(I)$. We take logs there.

## A useful bound and a way to approach it

Write $L=\log((1-m)/m)$. For any allowed pair,
$$
 e^{-L} A\le B\le e^L A.
$$
These inequalities survive a channel. By monotonicity of the operator logarithm the difference of the output logs lies between $-LI$ and $LI$. For instance, the integral formula for $\log X$ integrates $(1+s)^{-1}I-(X+sI)^{-1}$ over $s>0$, and inversion reverses positive definite order. Bounding the eigenvalues of a single exponential gives $D_\alpha,Q\le L$ for $\alpha>1$. Both scores are nonnegative. For $D_\alpha$ apply scalar Jensen to the spectral measure of $\log A-\log B$ in state $A$, then use nonnegativity of relative entropy. For $Q$ apply Golden–Thompson to $\log A$ and $\log B-\log A$ as in [1, Theorem 13]. Thus no increase exceeds $L$.

Here is the elementary estimate behind both violations. Put $X=N(A), Y=N(B)$ and $H=\log Y-\log X$. Let $x$ be the smaller eigenvalue of $X$, let $y$ be that of $Y$, and use an eigenbasis of $X$ in decreasing order. Let $h$ be the top eigenvalue of $H$. Testing on the second basis vector gives
$$
 h\ge\log(y/x).
$$
In the trace defining $D_\alpha(Y,X)$ the top eigenspace has weight at least $y$. Thus
$$
 D_\alpha(Y,X)\ge\log(y/x)+\frac{\log y}{\alpha-1}.
 \tag{1}
$$
For $Q(X,Y)$ this eigenspace must have weight in $X$. Write $b=|H_{01}|$. The off-diagonal entry of $\log Y$ is that of $Y$ times the divided difference of the logarithm at $1-y,y$. The difference quotient is at least $2$ by convexity of $s\mapsto 1/s$ on that interval. Thus $b\ge2|Y_{01}|$. If $b>0$, let $v$ be a top unit eigenvector and $g$ the spectral gap of $H$. From $H=(h-g)I+gvv^*$,
$$
 b^2=g^2 |v_0|^2(1-|v_0|^2)\le(2L)^2 |v_0|^2.
$$
The resulting bound is
$$
 \exp Q(X,Y)\ge \frac{y}{x}\,\frac12\,\frac{b^2}{(2L)^2}.
 \tag{2}
$$
The spectral weight in (2) may be small. If it decays only as a power of $L$ while $y/x$ grows almost as $e^L$, its logarithmic cost is small relative to $L$.

## One laboratory noise model

Use the channel
$$
 N_k(C)=\tfrac{1+k}{2}C+\tfrac{1-k}{2}ZCZ,\qquad
 Z=\operatorname{diag}(1,-1),\qquad k=-2/5.
$$
It flips the phase with probability $0.7$. Conjugating input and output by the Hadamard exchanges this with the bit flip of [1, Fig. 1]. The channel preserves commutation. Its action on Bloch vectors is linear, hence it preserves collinearity, which characterizes commuting qubits.

Take $e_0=(1,0)^T$, $w=(\sqrt{1-u^2},u)^T$, and
$$
 A=mI+(1-2m)e_0e_0^*,\qquad B=mI+(1-2m)ww^* .
$$
The rank-one projectors differ in operator norm by $u$, so $\|\log A-\log B\|=Lu$. Each input score is at most $Lu$, in either order. For $u=1/8$ and $m=1/(1+2^{48})$, this gives a common upper bound of $64$ on the exponentiated scores.

Now $X=A$ and $Y=N_k(B)$. Directly,
$$
 y\ge\det Y=m(1-m)+(1-k^2)(1-2m)^2(1-u^2)u^2>1/100,\qquad
 |Y_{01}|=|k|(1-2m)u\sqrt{1-u^2}>1/24.
$$
Here $1-2m>99/100$. Since $2L<96$ and $1/x>2^{48}$, (1) and (2) yield
$$
 \exp D_{6/5}(Y,X)>\frac{2^{48}}{100^6}>64,\qquad
 \exp Q(X,Y)>\frac{2^{48}}{100}\frac{1}{2\cdot12^2\cdot96^2}>64 .
$$
These strict separations use rational arithmetic once the bounds on the logarithm have been applied. The input projectors have nonzero overlap and are distinct, so Conjecture 15's noncommutation condition holds. Strictness and continuity also give examples with mixed unregularized inputs and with a small amount of additional depolarizing noise.

The direct calculation shows where a numerical search can miss the violation. The table keeps $u=1/8$ and $k=-2/5$. It uses $Q(A,B)$ and $D_{1.2}(B,A)$ before the channel, with the same order after it.

| Smaller eigenvalue $m$ | $Q$ before | $Q$ after | $D_{1.2}$ before | $D_{1.2}$ after |
|---:|---:|---:|---:|---:|
| $10^{-4}$ | 0.4456 | 0.2194 | 0.2708 | 0.1482 |
| $10^{-5}$ | 0.6822 | 0.7979 | 0.3764 | 0.2764 |
| $10^{-6}$ | 0.9401 | 2.0917 | 0.4960 | 0.4718 |
| $10^{-7}$ | 1.2107 | 3.8521 | 0.6289 | 0.7641 |
| $10^{-9}$ | 1.7709 | 7.7777 | 0.9321 | 1.7984 |

A less extreme example for $Q$ has $m=1/1000$, $u=1/3$ and $k=-24/25$. We find $1.22442511252$ before and $1.28808190372$ after the channel. Replacing $k$ by $24/25$ changes the output by a common unitary, so a phase flip with probability just $2\%$ gives the same increase. The state preparation and noise settings here differ from those in the table.

The table follows a deliberately chosen family. It estimates no frequency of violations for randomly sampled states. In particular, pairs drawn independently are unlikely to have matching small eigenvalues and close eigenvectors with one aligned to a preserved direction.

## Which channels give arbitrarily large increases?

For a qubit channel $N$ and a score $S$, let $G_S(N,m)$ be the supremum of
$$
 S(N(A),N(B))-S(A,B)
$$
over qubit states with eigenvalues at least $m$. A channel has a pure output when some state maps to a rank-one projector. A constant channel prepares a fixed state. A commuting image means all outputs commute with each other. This last property is stronger than preservation of commutation.

**Theorem.** Fix a channel from one qubit to one qubit.

1. For each fixed $\alpha>1$, $G_{D_\alpha}$ is unbounded as $m\downarrow0$ exactly for channels with a pure output that are neither unitary conjugations nor constant.
2. For $Q$ the same criterion holds with the further requirement that the image contain two noncommuting states.
3. In every unbounded case above,
$$
 L-O(\log L)\le G_S(N,m)\le L,\qquad L=\log((1-m)/m).
$$
The constants may depend on the channel and the order.

**Proof.** Without a pure output, compactness gives a strictly positive lower bound on every output eigenvalue. This uniformly bounds both output scores. A unitary preserves both, and a constant channel makes both vanish. A commuting image gives $Q=0$ at the output since the exponentials then factor.

For sufficiency choose input and output bases so $N(e_0e_0^*)=e_0e_0^*$. A pure output is attained on a pure input by extremality. In any Kraus representation, each matrix sends $e_0$ into its span. The image of $e_0e_1^*$ has only its first row possibly nonzero, and trace preservation kills the diagonal entry. Thus for some complex $c,z$ and $0\le d\le1$,
$$
 N\begin{pmatrix}a&s\\\bar s&b\end{pmatrix}
 =\begin{pmatrix}a+(1-d)b&cs+zb\\
 \bar c\bar s+\bar z b&db\end{pmatrix}.
 \tag{3}
$$
The case $d=0$ forces constant preparation by positivity. We have $d>0$.

Let $P_t$ project onto $(1,t)^T/\sqrt{1+t^2}$ for real $t>0$. The polynomial
$$
 (1+t^2)^2\det N(P_t)
 =(d-|c|^2)t^2-2\operatorname{Re}(\bar c z)t^3+
       (d(1-d)-|z|^2)t^4
 \tag{4}
$$
has leading nonzero term of degree two or four with positive coefficient. Indeed positivity gives $d\ge|c|^2$. In case of equality the cubic term must vanish for inputs $(1,te^{i\theta})$ at every phase, forcing $z=0$ since $c\ne0$. The fourth-order coefficient is then positive unless $d=1$, which would give a unitary by (3). This argument includes amplitude damping, for which the fourth order is essential.

Set $t=1/L$ and use $A=mI+(1-2m)e_0e_0^*$, $B=mI+(1-2m)P_t$. Both input scores in either order are at most $Lt/\sqrt{1+t^2}\le1$. All constants below are positive and independent of $m$ for sufficiently small $m$.

For $X=N(A)$ one has $x\le dm\le m$ by testing the second basis vector. For $Y=N(B)$, (4) and positivity of $N(I)$ give
$$
 y\ge(1-2m)\lambda_{\min}(N(P_t))
 \ge (1-2m)\det N(P_t)\ge C t^4 .
$$
The two outputs have full rank because $N(I)$ does, as follows from $d>0$ and the two diagonal input projectors. Inserting these bounds in (1) proves the lower bound for $D_\alpha$, with $(B,A)$ the ordered inputs.

For the second claim, $c$ and $z$ cannot both vanish by the noncommuting image assumption. The off-diagonal of $Y$ in the original basis is
$$
 (1-2m)\frac{ct+zt^2}{1+t^2}+mz.
$$
Its magnitude is at least $C' t^2$ for small $m$. Passing to an eigenbasis of $X$ changes this entry by $O(m)$. Indeed $X$ has off-diagonal $mz$ and diagonal difference $1-2dm$, so a phase-adjusted rotation with angle of order $m$ diagonalizes it, and $\|Y\|\le1$. Since $m=o(t^2)$, in that basis $b\ge C''t^2$. Equation (2) gives $\exp Q(X,Y)\ge C'''/(mL^{10})$. Taking logs and subtracting the bounded input proves the claim. $\square$

In particular, partial phase loss with $0<|k|<1$ realizes both cases. Complete dephasing $k=0$ still has unbounded increases of $D_\alpha$ while erasing $Q$. For channels with no pure output the theorem asserts boundedness only. Strict violations can occur there as well, by the continuity argument above.

## Orders between zero and one

For completeness consider the full-rank continuation in [1, Eq. (32)] at $0<\alpha<1$. Here $D_\alpha$ itself can be arbitrarily negative. Every nonunitary qubit channel permits unbounded increases.

To see this, first suppose a pure input $P$ has full-rank output. Take $A=mI+(1-2m)P$ and a fixed positive definite $B$ not commuting with $P$. As in (2), the top eigenvalue of $\log B-\log A$ is at least $\log(\lambda_{\min}(B)/m)$ and its weight in $A$ is at least $C/L^2$, since the off-diagonal of $\log B$ is fixed and nonzero. Applying the same estimate to $(1-\alpha)(\log B-\log A)$ yields
$$
 D_\alpha(A,B)\le -\log(1/m)+O_\alpha(\log L).
$$
Both outputs stay uniformly positive definite, so the output score is bounded in absolute value. A pure constant channel gives zero at the output and the same construction works with any $P$. These exhaust nonunitary channels by (4) or the pure-output classification [3, Theorem IV.9]. This part concerns the continuation alone. The limit at $\alpha=1$ is ordinary quantum relative entropy, for which data processing holds.

## Relation to prior results and scope

The definitions, Golden–Thompson sign test and numerical motivation are due to Meunson and Deesuwan [1,2]. Pure-output geometry is classical [3, §IV.B], and Hu et al. [4, p. 2] describe the commutativity-preserving qubit channels. Those classifications alone give no growth law for a trace of a matrix exponential. The key point here is the combination of the determinant estimate (4) with spectral weight in the opposite input, especially (2). This yields a sharp leading growth rate even for a fixed channel. We have not determined the second-order term or the largest increase at a given finite cutoff. The estimates are not uniform as the order tends to one. None of these violations concerns the Petz or sandwiched Rényi divergences.

## Replication

Run `python3 check.py` with Python 3.11 or later. The program takes repeated matrix square roots and computes the matrix logarithm by an inverse hyperbolic tangent series, then evaluates the exponential by scaling and squaring. It uses 108 decimal digits. It checks the table, the strict finite inequalities and the special channels in the proof. The analytic inequalities establish the theorem independently of numerical accuracy. The companion Lean file verifies the polynomial identities for (4), the determinant of the phase example and the top projector, and the rational comparisons in the finite certificate. The matrix analysis, logarithm bounds and limits are proved above.

## References

1. A. Meunson and T. Deesuwan, [Cumulant-based quantum relative Rényi functional](https://arxiv.org/pdf/2606.31205v1), 2026. See Eqs. (29)–(32), Theorems 13–14, Conjecture 15, Fig. 1 and §VIII.C.
2. A. Meunson and T. Deesuwan, [A preliminary study on some properties of the cumulant-based quantum relative Rényi functional](https://doi.org/10.1088/1742-6596/3168/1/012014), Journal of Physics Conference Series **3168**, 012014 (2025). The earlier sampling results are described in [1, §VIII.C].
3. D. Braun, O. Giraud, I. Nechita, C. Pellegrini and M. Žnidarič, [A universal set of qubit quantum channels](https://arxiv.org/pdf/1306.0495v2), §IV.B, especially Theorem IV.9.
4. X. Hu, H. Fan, D. L. Zhou and W.-M. Liu, [Necessary and sufficient conditions for local creation of quantum correlation](https://arxiv.org/pdf/1112.3141v2), discussion after Theorem 1.
