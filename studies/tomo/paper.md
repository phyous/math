## Abstract

How many copies of a low-rank quantum state are needed for tomography when every qubit is read out in a Pauli basis? We narrow the interval of possible sample-complexity exponents for every fixed rank exponent strictly between zero and one. For $N$ qubits and rank at most $r$, a nonadaptive algorithm uses $O(N^3\varepsilon^{-4}2^N r^{2.571476})$ copies at trace distance $\varepsilon$. In particular polynomial rank costs only a polynomial factor beyond pure states at fixed accuracy. We recursively learn support subspaces from compressions of Pauli shadows. Their errors are controlled by the spectrum of a four-dimensional output of an entanglement-breaking channel. In the other direction we obtain a stronger lower bound even with adaptive settings. The hard states carry coherences indexed by complementary Hamming slices. Canceling low-degree incidence sums makes the coherences difficult to detect in every product Pauli basis.

## 1. Measurement model and results

Let $\rho$ be a density matrix on $N\ge1$ qubits, with $\operatorname{rank}\rho\le r\le2^N$. Each copy is measured using a setting in $\{X,Y,Z\}^N$. Here $X,Y,Z$ are the Pauli matrices. Each setting measures every qubit separately in the specified eigenbasis and returns **all** $N$ signs. A nonadaptive protocol draws its settings before observing any outcomes. An adaptive one can use all previous settings and outcomes. Write $n_{\rm non}$ and $n_{\rm ad}$ for the respective minimum copy counts to return a density matrix $\widehat\rho$ with
$$
 \Pr\big(\|\rho-\widehat\rho\|_1/2\le\varepsilon\big)\ge2/3
$$
for every such input. Here $\|\cdot\|_q$ denotes Schatten norm, $\|\cdot\|_F=\|\cdot\|_2$, and no running time restriction is imposed.

[Physics Commons problem 90299](https://github.com/OpenRSI-Foundation/physics-commons/issues/2885) asks for the asymptotic exponents and specifies narrowing the interval at an interior exponent as a partial milestone. For fixed small $\varepsilon$ and $r=\lceil 2^{\alpha N}\rceil$, use $\underline c_{\rm ad}$ and $\overline c_{\rm non}$ for the liminf of $N^{-1}\log_2 n_{\rm ad}$ and the limsup of $N^{-1}\log_2 n_{\rm non}$. The two other limits, understood as liminf or limsup, also lie between these endpoints. All entropies and logarithms below use base two except where indicated.

Define
$$
 \nu_q=\big[2(3/2)^q+(1+1/\sqrt2)^q+(1-1/\sqrt2)^q\big]^{1/q}
$$
and let $q_*$ be the solution of $\nu_q=2$. This decreasing norm has $\nu_1=5$ and limit $1+1/\sqrt2$, so the solution is unique. Numerically $q_*\simeq4.667182$.

**Theorem 1.** For every $1\le q\le q_*$ and $0<\varepsilon\le1$,
$$
 n_{\rm non}(N,r,\varepsilon)
 \le N\left\lceil \left(\frac{256(N+1)}{\varepsilon^2}\right)^2
                  (2r)^{3-2/q}\nu_q^N\right\rceil.                 \tag{1}
$$
Consequently
$$
 \overline c_{\rm non}(\alpha)
 \le\min_{1\le q\le q_*}\big[(3-2/q)\alpha+\log_2\nu_q\big]
 \le 1+(3-2/q_*)\alpha.
$$

In particular at $r=\lceil2^{N/2}\rceil$ this upper exponent is below $2.285738$. For fixed sufficiently small accuracy and $r=2^{o(N)}$ the sample exponent is exactly one even without adaptive choices, using also the general single-copy lower bound [1, Theorem 1.1]. For polynomial $r$ and inverse-polynomial or sufficiently small fixed accuracy, (1) and that lower bound agree up to factors polynomial in $N$.

Write $H(x)=-x\log_2 x-(1-x)\log_2(1-x)$ and put
$$
 \begin{aligned}
 t&=1/40,\qquad u=1/43,\qquad \beta=H(t),\\
 f&=tH(u/t)+(1-t)H(u/(1-t))-u\log_2 3,\\
 \gamma&=\frac{2\beta+f-\beta\log_2(20/3)}{1-\beta}
             \simeq0.007770528 .
 \end{aligned}
$$

**Theorem 2.** For all sufficiently small fixed $\varepsilon>0$ and every fixed $\beta<\alpha<1$,
$$
 \underline c_{\rm ad}(\alpha)\ \ge\
 \log_2(3/2)+\alpha\log_2(20/3)+\gamma(1-\alpha).                  \tag{2}
$$

The gain in (2) is small in the exponent. It increases the required number of copies by an exponential factor relative to the corresponding previous lower bound. Neither theorem determines the optimal exponent at fixed $0<\alpha<1$ or whether feedback changes it.

### What changes relative to earlier bounds?

For a published baseline in this model, [Guță, Kahn, Kueng and Tropp, Theorem 1 and the Pauli basis variance estimate](https://arxiv.org/abs/1809.11162), give an upper exponent $\log_2(3)+2\alpha$. This comes from $3^N$ times the square of the rank, up to logarithms at fixed accuracy. It gives about $2.585$ at $\alpha=1/2$. [Acharya, Dharmavarapu, Liu and Yu, Theorems 1.1–1.2](https://arxiv.org/abs/2502.18170), give an adaptive lower bound with base $9.118$ for unrestricted rank and a rank-independent upper bound with base $10$. The latter can beat the simple $q_*$ specialization at large rank. The full minimum in Theorem 1 includes $q=1$, giving $\alpha+\log_2 5\le\log_2 10$. For compressed tomography with individual Pauli observables see [Flammia, Gross, Liu and Eisert, Theorems 1–2](https://arxiv.org/abs/1205.2300). Keeping just one product of the reported signs simulates a single such query.

For the sharper upper comparison we use two December results on exactly this model. Zhang and Cui [2, Theorem 1] bound the exponent by
$$
 U_1(\alpha)=\inf_{q\ge1}\left[(2-1/q)\alpha+
                   \log_2(3^q+2^q)/q\right].
$$
Ma [3, main result] gives
$$
 U_2(\alpha)=2\alpha+\max\{\log_2(97\cdot7/4)/5,\ \alpha+\log_2(7/4)\}.
$$
For $0<\alpha\le3/4$, both are strictly above (1). Indeed for $x=2/9$ we have $H(x)>3/4$ and
$$
 \log_2(3^q+2^q)\ge q[(1-x)\log_2 3+x]+H(x)
$$
by weighted arithmetic and geometric means. Thus $U_1(\alpha)>2\alpha+1.45$ and $U_2(\alpha)>2\alpha+1.48$, whereas our bound is at most $2\alpha+1.429$ there. At $\alpha=1/2$ the smaller of the earlier bounds is about $2.48145$, using $x=1/8$ in the same estimate. Outside this interval one can always take the minimum with earlier bounds.

For the lower comparison we use
$$
 L_1(\alpha)=1+2\alpha,\qquad
 L_2(\alpha)=\log_2(3/2)+\alpha\log_2(20/3).
$$
For nonadaptive single-copy measurements, [Lowe and Nayak, Theorem 4.11](https://arxiv.org/abs/2207.14438) already give the first bound. Its adaptive version follows from Nayak and Zhou [1, Theorem 1.1] with one copy at a time, allowing arbitrary measurements on that copy. The second comes from the hidden coherence construction for adaptive Pauli tomography and its strengthening by Qian and Yu [4]. It already exceeds $L_1$ at $\alpha=3/4$ and has larger slope. Thus (2) strictly improves the larger lower bound throughout $3/4\le\alpha<1$. Together the two theorems shrink the comparison interval at **every** fixed $0<\alpha<1$.

The proof of (1) borrows the prefix tree from pure-state tomography [5, §2.1] and the idea of estimating after learning a support from [3]. The new features are a rank-sensitive bound on the full covariance of a vectorized shadow, using [6, Theorem 1], and an additive accounting of discarded mass across the tree. For (2) we use the sign weights, block perturbations and adaptive neighbor comparison of [4]. The change is to carry many orthogonal perturbations on the qubits used to hide the signal. A single coherence between two product vectors would give the earlier exponential rate.

## 2. A covariance bound for compressed observations

Choose axes independently and uniformly on $n$ qubits. For each observed one-qubit eigenprojector $P_i$ set
$$
 S=\bigotimes_{i=1}^n(3P_i-I).
$$
This Pauli shadow has mean equal to the state $\sigma$. For one site this follows by expanding in the Pauli basis and averaging the three choices of axis. Both the expectation map and the identity then agree on all product matrices, which span the full matrix space.

**Lemma 3.** For any state $\sigma$, any fixed rank-$p$ orthogonal projector $P$ on $n$ qubits and $q\ge1$ finite,
$$
          \mathbb E_\sigma\|P S P\|_F^2\le p^{2-2/q}\nu_q^n.        \tag{3}
$$
For $p=0$ the left side vanishes.

**Proof.** Write $|A\rangle\rangle$ for vectorization in the Hilbert space of matrices with inner product $\operatorname{tr}(A^*B)$. Consider the one-site map
$$
 \Gamma(\sigma)=\mathbb E_\sigma |3P_i-I\rangle\rangle
                                      \langle\langle 3P_i-I|.
$$
Since every prepared vector has squared norm five, $\Gamma/5$ is a channel that measures and then prepares a state. It is entanglement breaking. In the orthonormal Pauli basis $(I,X,Y,Z)/\sqrt2$ on the output space, a state $\sigma$ with Bloch vector $a\in\mathbb R^3$ gives
$$
 \Gamma(\sigma)=\frac12
 \begin{pmatrix}1&a^{\mathsf T}\\a&3 I_3\end{pmatrix}.
$$
Indeed for axis $i$ and sign $s$ the vector has coordinates $(1,3s e_i)/\sqrt2$ with probability $(1+s a_i)/6$. For a pure state the eigenvalues are $3/2,3/2,1+1/\sqrt2,1-1/\sqrt2$. Hence the maximal output Schatten $q$-norm of $\Gamma/5$ on states is $\nu_q/5$ by convexity.

For the $n$-qubit experiment the uncentered second moment of $|S\rangle\rangle$ is $\Gamma^{\otimes n}(\sigma)$, using the natural tensor order for matrix coordinates. This holds also on entangled inputs by linearity of the measurement rule. King's maximal output norm theorem [6, Theorem 1], applied successively to the entanglement-breaking factors, gives
$$
 \|\Gamma^{\otimes n}(\sigma)\|_q\le\nu_q^n.
$$
Compression $A\mapsto PAP$ is itself an orthogonal projector on the matrix space and has rank $p^2$. Pair it with this second moment and apply Schatten Hölder to obtain (3). This completes the proof.

In contrast, for a bound based on $\mathbb E S^2$ the second moment acts on the qubit state space. Equation (3) uses the variance restricted to the matrix entries that will actually be estimated.

## 3. Learning the support from the leaves up

For a binary prefix $x$ of length $k$, define the unnormalized block
$$
 A_x=(\langle x|\otimes I)\rho(|x\rangle\otimes I),\qquad
 p_x=\operatorname{tr} A_x.
$$
Its rank is at most $r$. The $p_x$ at one depth sum to one. For every nonleaf, $A_{x0},A_{x1}$ are precisely the two diagonal blocks of $A_x$ in the next qubit.

Take one independent batch at each depth $k=0,\dots,N-1$. Use the batch size $b$ in the ceiling in (1). The first $k$ axes are $Z$, and all remaining axes are drawn uniformly and independently on each copy. No setting needs any earlier outcome. We process the batches from deepest to shallowest.

At each leaf put $Q_x=I$ on the one-dimensional space. Given the child projections, let
$$
 P_x=|0\rangle\langle0|\otimes Q_{x0}+|1\rangle\langle1|\otimes Q_{x1}.
$$
These projections have rank at most $2r$. In the batch at depth $k$, write $X_i$ for the observed prefix as a binary string and $S_i$ for the suffix shadow. Estimate $B_x=P_x A_xP_x$ by
$$
 Y_x=\frac1b\sum_{i=1}^b\mathbf1_{\{X_i=x\}}P_x S_i P_x .
$$
The denominator is the entire batch size. Thus even a prefix never seen in this batch has a defined estimate.

**Error at one depth.** Condition only on deeper batches. The current data are independent of them. Given a positive-probability prefix $x$, the suffix state is $A_x/p_x$. This gives conditional mean $B_x$ and, by Lemma 3,
$$
 \mathbb E\|Y_x-B_x\|_F^2
 \le \frac{p_x}{b}(2r)^{2-2/q}\nu_q^{N-k}.
$$
The same inequality holds at $p_x=0$ since both matrices vanish almost surely. We use the variance of an average of independent vectors in Hilbert space, bounding each variance by the uncentered second moment. The error is supported on $P_x$. The inequality $\|\cdot\|_1\le\sqrt{2r}\|\cdot\|_F$ on that space and Cauchy–Schwarz give
$$
 \mathbb E\sum_{|x|=k}\|Y_x-B_x\|_1
 \le\sqrt{\frac{2^k(2r)^{3-2/q}\nu_q^{N-k}}b}
 \le\frac{\varepsilon^2}{256(N+1)}=:\eta.                         \tag{4}
$$
We used $\nu_q\ge2$. This bound holds unconditionally as well. It does not require independence between distinct prefixes of the same depth.

**Choosing the projections.** At depths $1\le k<N$ choose $Q_x$ to maximize $\operatorname{tr}(Q_xY_x)$ among subprojections of $P_x$ of rank at most $r$. This just keeps up to $r$ leading positive eigenvalues. Write $Q_*$ for the support projector of $B_x$. It is an admissible competitor. Since $\operatorname{tr}((Q_*-Q_x)Y_x)\le0$ and $-I\preceq Q_*-Q_x\preceq I$, trace duality gives
$$
 \operatorname{tr}(P_x A_x)-\operatorname{tr}(Q_x A_x)
 =\operatorname{tr} B_x-\operatorname{tr}(Q_xB_x)
 \le \operatorname{tr}((Q_*-Q_x)(B_x-Y_x))\le \|Y_x-B_x\|_1 .
$$
But $\operatorname{tr}(P_x A_x)$ is the sum of $\operatorname{tr}(Q_y A_y)$ over its two children. The leaves retain total mass one. Telescoping and using (4), we get
$$
 \mathbb E\,\operatorname{tr}((I-P_\varnothing)\rho)
       \le (N-1)\eta \le 2(N-1)\eta .                                            \tag{5}
$$
The additivity in (5) is for discarded probability mass. In particular there is no repeated square root of a child's approximation error.

At the root, output a nearest density matrix in trace norm to $Y_\varnothing$. Such a matrix exists by compactness. Its half trace distance to $\rho$ is at most $\|Y_\varnothing-\rho\|_1$ by comparison with $\rho$ itself. For any projection $P$ and $\tau=\operatorname{tr}((I-P)\rho)$,
$$
 \|\rho-P\rho P\|_1\le 2\sqrt{\tau}.
$$
Indeed split the difference as $(I-P)\rho+P\rho(I-P)$, factor $\rho$ into square roots and apply Schatten Cauchy–Schwarz. By (4), (5) and Jensen's inequality, expected half trace distance is at most $\eta+2\sqrt{2(N-1)\eta}<\varepsilon/3$. Markov's inequality proves Theorem 1.

## 4. Many small coherences under every Pauli setting

We now build the lower bound. Write $N=L+m$, $D=2^m$. We use $L$ qubits for two disjoint sets of basis vectors and $m$ qubits for Pauli perturbations. We first describe the $L$-qubit part for integers $1\le h\le s<L/2$.

Choose orthonormal one-qubit vectors with respective Bloch directions $\pm(1,1,1)/\sqrt3$. Label them by bits 0 and 1, and use their product basis on the first $L$ qubits. Index strings by the subsets on which their bits are one. For $s$-subsets $a,b$ of $[L]$, take the low-weight vector $|a\rangle$ and the high-weight vector $|\bar b\rangle$ indexed by the complement of $b$. There are
$$
 K={L\choose s}
$$
of each, and the two spans are orthogonal. For any $K\times K$ matrix $M$ write
$$
 \mathcal I(M)=\sum_{a,b} M_{ab}|a\rangle\langle\bar b|
$$
for its realization as an off-diagonal block. We seek many orthogonal matrices with a small diagonal in every product Pauli basis.

**Lemma 4.** Put $H_0={s\choose h}{L-s\choose h}$. There exist real matrices $M_1,\dots,M_J$ orthonormal for the Frobenius inner product, with
$$
 J\ge K H_0/(h+1),\qquad
 \sum_j M_jM_j^*=\sum_j M_j^*M_j=(J/K)I_K.                         \tag{6}
$$
In every product Pauli basis $\{|y\rangle\}$ on the $L$ qubits, every $j$ satisfies
$$
 \sum_y |\langle y|\mathcal I(M_j)|y\rangle|^2=3^{h-L}.            \tag{7}
$$

**Proof.** Use pairs with $|a\setminus b|=|b\setminus a|=h$. Each $a$ has $H_0$ partners. Group the pairs by $E=a\triangle b$ and $C=a\cap b$. Within a group,
$$
 |E|=2h,\qquad a=C\cup A,\qquad b=C\cup(E\setminus A),\qquad
         A\subset E,\quad |A|=h.
$$
This is a matching between low and high labels. In particular the product $M M^*$ is diagonal for any matrix supported in one such group, and likewise for $M^*M$.

On the $h$-subsets of $E$, take the real space of coefficient vectors $f$ with
$$
              \sum_{A\supset T} f(A)=0
                 \quad\text{for every } |T|=h-1 .
$$
The dimension is at least $\binom{2h}h-\binom{2h}{h-1}=\binom{2h}h/(h+1)$. Summing these equations over supersets of any smaller $T$ gives the same cancellation, since each $A$ containing $T$ occurs $h-|T|$ times. Use an orthonormal basis of this space, placing each vector on its matching to form a matrix. Taking all groups gives orthonormal matrices with the required count. The sum of squared basis entries at each position of the matching is the corresponding diagonal of the orthogonal projector, constant by permutation symmetry of $E$. All groups use isomorphic spaces. Each row and each column belongs to exactly $H_0$ allowed entries. This proves the two scalar matrix identities by taking traces.

For the diagonal estimate, in a fixed Pauli axis let $p_0,p_1$ be the two outcome distributions from the two one-qubit vectors. Their squared norms equal $2/3$ and their inner product is $1/3$. The physical ket and bra in one pairing agree on $E$ and are opposite outside $E$. Outside $E$ they are fixed throughout the group. Each such coordinate contributes $1/3$ to the Gram matrix of the diagonals, since $\sum_y p_0(y)p_1(y)=1/3$. On $E$ each coordinate contributes $2/3$ for equal bits across the two pairings and $1/3$ otherwise. There are $2|A\cap A'|$ agreeing bits there. Thus the Gram entry for $A,A'$ is
$$
                       3^{-L}4^{|A\cap A'|}.
$$
For every chosen coefficient vector,
$$
 \sum_{A'}4^{|A\cap A'|} f(A')
  =\sum_{T\subseteq A}3^{|T|}\sum_{A'\supseteq T}f(A')
  =3^h f(A).
$$
Only $T=A$ survives. This proves (7). It is an equality for each setting without averaging over axes. An isolated entry in the same group would instead give $3^{-L}4^h$. This difference is why the combinations of entries matter.

## 5. A hard family of states

Put $R=KD$ and $d=2^N$. Use the following choices for fixed $\beta<\alpha<1$ and all sufficiently large $N$,
$$
 L=\left\lceil\frac{(1-\alpha)N+3}{1-\beta}\right\rceil,\qquad
 m=N-L,\qquad s=\lfloor tL\rfloor,\quad h=\lfloor uL\rfloor .
$$
Both $L,m$ grow linearly. The entropy bound $K\le 2^{\beta L}$ gives $R\le 2^{\alpha N-3}$.

For each $m$-qubit Pauli string $P\in\{I,X,Y,Z\}^m$ with $|P|$ nonidentity factors take $a_P>0$ with
$$
 a_P^2=3^{|P|}/10^m,\qquad \sum_P a_P^2=1.
$$
For independent uniform signs $\theta_{jP}$ define the $R\times R$ block
$$
 G_\theta=\sqrt{K/J}\sum_{j,P}\theta_{jP}a_P M_j\otimes P,
 \qquad w_{jP}=a_P^2/J .
$$
The weights sum to one. We use $\theta$ only when $\|G_\theta\|_{\rm op}\le B$, for a universal constant $B\ge1$. Call these sign arrays good.

**At least 99 percent are good.** To verify this use the centered Gaussian matrix result of Bandeira, Boedihardjo and van Handel [7, Corollary 2.2 and Lemma 2.5] on the same sum with real standard Gaussians in place of signs. For a Gaussian sum with coefficients $C_i$, if both $\sum C_iC_i^*$ and $\sum C_i^*C_i$ are identities of size $R$, their estimate gives
$$
 \mathbb E\left\|\sum_i g_i C_i\right\|_{\rm op}
 \le 2+C\left\|\sum_i|C_i\rangle\rangle\langle\langle C_i|\right\|_{\rm op}^{1/4}
                  (\log_2 R)^{3/4}.
$$
The two variance identities follow from (6) and unitarity of each $P$. The coefficients are Frobenius orthogonal, so the norm on the right is their maximum squared Frobenius norm, $R\max_P a_P^2/J=(K/J)(3/5)^m$. This tends to zero exponentially since $K/J\le h+1$. Conditional expectation given the signs of the Gaussian variables replaces each Gaussian by $\sqrt{2/\pi}$ times its sign. Jensen's inequality and Markov's inequality give the assertion for a sufficiently large universal $B$.

**A background of low rank.** There is a state $\omega$ of rank $O(N)$ giving every outcome in every product Pauli basis probability at least $1/(2d)$. In fact take $k=\lceil C_0N\rceil$ independent standard complex Gaussian vectors and normalize the sum of their outer products to trace one. For one fixed basis vector the numerator is a sum of $k$ mean-one exponentials. Its chance of falling below $3k/4$ is at most $\exp(-c_0 k)$ for an absolute $c_0>0$, by the exponential moment bound. Take $C_0$ large and union over $6^N$ vectors. The denominator, a sum of $kd$ exponentials, is at most $3kd/2$ with probability tending to one. This proves existence. The linear rank cost is harmless in this regime.

For $0<\delta\le1/B$ and a good $\theta$, set
$$
 \rho_\theta=\frac{\omega}{2}
       +\frac1{4R}
          \begin{pmatrix} I_R&\delta G_\theta\\
                   \delta G_\theta^*&I_R \end{pmatrix}.           \tag{8}
$$
The second term acts in the low and high spans tensored with the $m$ remaining qubits, and vanishes on the orthogonal complement. It is positive by the operator norm bound. The state has trace one and rank at most $2R+O(N)\le r$ for large $N$.

For two good arrays let $d_w(\theta,\theta')$ be the total weight of their disagreements. Orthogonality gives
$\|G_\theta-G_{\theta'}\|_F^2=4R\,d_w(\theta,\theta')$.
Each singular value of the difference is at most $2B$, so
$$
 \frac12\|\rho_\theta-\rho_{\theta'}\|_1
 =\frac\delta{4R}\|G_\theta-G_{\theta'}\|_1
 \ \ge\ \frac{\delta}{2B}d_w(\theta,\theta').                      \tag{9}
$$

## 6. Why feedback does not evade the lower bound

We spell out the weighted neighbor argument, following [4]. Use natural logs for relative entropy. Fix one product Pauli setting. For a good pair of neighbors differing only at $(j,P)$ the outcome laws agree unless the last $m$ axes match $P$ in every nonidentity position. Indeed otherwise every measurement diagonal of $P$ vanishes. In the matching case a single probability difference has absolute value at most
$$
 \frac{\delta}{R}\sqrt{K/J}\,a_P
      \left|\langle y|\mathcal I(M_j)|y\rangle\right|
$$
at any first-block outcome $y$ and any of the $D$ remaining outcomes. This uses both off-diagonal blocks of (8). Every probability is at least $1/(4d)$. Bounding relative entropy by chi-squared divergence and using (7) gives the one-copy bound
$$
 \frac{4d\delta^2}{R^2}\frac KJ a_P^2 D\,3^{h-L}
 =\frac{4\delta^2}{KJ}(2/3)^L3^h\,a_P^2.
$$
Crucially, for **each** fixed last-block setting,
$$
               \sum_{P\ \mathrm{matching}}a_P^4
            =\frac{(1+9)^m}{100^m}=10^{-m}.                      \tag{10}
$$
Each tested setting permits only one nonidentity Pauli per site.

Write $\mathbb P_\theta$ for the transcript law under $\theta$ with $n$ copies, including private randomness, and $\theta^{jP}$ for the flipped array. For fixed good $\theta$, the relative entropy chain rule and (10) give
$$
 \sum_{j,P:\ \theta^{jP}\ {\rm good}}
 w_{jP}\,{\rm KL}(\mathbb P_\theta\|\mathbb P_{\theta^{jP}})
 \le \frac{4n\delta^2}{KJ}(2/3)^L3^h\,10^{-m}.                   \tag{11}
$$
Indeed each comparison integrates over the same history law of the source $\theta$. Conditional on that history and the seed, the next setting is fixed. Its weighted sum of divergences satisfies the displayed one-round estimate, with omitted bad neighbors only decreasing the sum.

For any decoder to sign arrays, average the expected weighted disagreement over uniform $\theta$, setting loss to zero at bad sources. Across a good-good edge the two endpoint errors on its differing bit sum to at least one minus the total variation distance between their laws. At least $0.98$ of the directed edge weight has both endpoints good, since a randomly flipped uniform sign array is still uniform. Summing, then using Pinsker's inequality and Cauchy–Schwarz with (11), gives expected loss at least
$$
 \frac12\left(0.98-\sqrt{\frac{2n\delta^2}{KJ}(2/3)^L3^h\,10^{-m}}\right).
$$
On the other hand, set $\delta=100 B\varepsilon$ and take $\varepsilon\le1/(100B^2)$. Decode a successful estimator to the nearest good state in trace distance. By the triangle inequality and (9) its weighted loss on success is at most $4B\varepsilon/\delta=0.04$. Thus its average loss is at most $1/3+0.04$. The two bounds contradict each other if the square root is at most $0.2$. This proves
$$
             n_{\rm ad}\ \ge\ c_1\varepsilon^{-2}
                 KJ(3/2)^L3^{-h}10^m                              \tag{12}
$$
for an absolute $c_1>0$ in the stated regime.

Use (6) and the factorial estimate $\log_2\binom{a}{b}=aH(b/a)+O(\log_2(a+1))$, which follows from Stirling's formula. Then
$$
 \log_2(KJ3^{-h})\ge
      (2\beta+f)L-o(N).
$$
The liminf in (12) is therefore at least
$$
 \log_2 10+
 \frac{1-\alpha}{1-\beta}\big[2\beta+f-\log_2(20/3)\big],
$$
equal to (2). This completes the proof.

## 7. Scope and replication

Both improvements concern copies used for worst-case, approximate recovery in trace distance. The model allows random choices of complete bases but excludes entangled measurements, arbitrary qubit axes and protocols with quantum memory between copies. Reading a single parity of the outcome can discard information needed by the algorithm. Counting only the number of distinct settings is a different problem. The proof does not bound computation time by the copy count or optimize the accuracy dependence. The constants $t,u$ were chosen to give a positive explicit gain. They need not be optimal.

The Python replay computes rigorous brackets on $q_*$ by dyadic powers and checks the entropy comparisons by rational logarithm bounds. It constructs independent signed bases from noncrossing matchings, tests the Gram eigenvalue and projection diagonal through $h=5$, and enumerates (10) through five qubits. A separate numerical check enumerates the Born probabilities of small prefix trees and replays the mass and variance estimates on their realized compressed blocks, including zero-probability and unobserved prefixes. Alongside 56 short batches the replay simulates 14 trees at the sufficient batch ceilings using multinomial counts. It also checks 405 adaptive two-copy trees against the entropy estimates and evaluates finite group counts through $L=68{,}800$. These checks do not estimate worst-case success probabilities.

The Lean proofs cover the incidence cancellation for integer coefficients and arbitrary lists of membership tests, the arithmetic of mass loss on binary trees, and the weighted count of matching Pauli strings. The incidence constraints have integer coefficients and hence a basis over the rationals before orthonormalization. The spectral estimates, statistical reductions and limiting claims are on paper.

## References

[1] Ashwin Nayak and Xingyu Zhou, [Optimal Low-Rank Quantum State Tomography with Bounded-Sample Joint Measurements](https://arxiv.org/abs/2609.10514v2), Theorems 1.1–1.2.

[2] Xinglang Zhang and Zhiqing Cui, [Low-rank Pauli tomography via the variance spectrum](https://github.com/DelicateNorman/pc-90299/blob/ec01dd518b8f042a6e97dd9173f76691e192ebca/proof.pdf), Physics Commons 3121, Theorem 1.

[3] Yue Ma, [Learning the low-variance support before reconstructing coherences](https://github.com/yuema137/physics-commons-tasks/blob/ce2024bf032f6251156ebd1d5a6af85a363d44fa/results/pc-090299-pc-90299/pauli-variance-split.md), Physics Commons 13352, main result and three-batch construction.

[4] Qingyun Qian and Huai-Ming Yu, [A polynomial-loss-free adaptive Pauli lower bound at every sufficiently large rank](https://github.com/QingyunQian/OpenProblemHunter/blob/7a931c76a8f1f36aca6bbe597b18e3177358ca81/problems/PC-090299-advance/proof.md), Physics Commons 5379, weighted adaptive comparison and [earlier embedded coherence construction](https://github.com/OpenRSI-Foundation/physics-commons/issues/4000).

[5] Sabee Grewal, Meghal Gupta, William He, Aniruddha Sen and Mihir Singhal, [Nearly Time-Optimal Pure State Tomography with Pauli Measurements](https://arxiv.org/abs/2601.04444v2), §2.1 and Theorem 1.

[6] Christopher King, [Maximal p-norms of entanglement breaking channels](https://arxiv.org/abs/quant-ph/0212057), Theorem 1.

[7] Afonso S. Bandeira, March T. Boedihardjo and Ramon van Handel, [Matrix Concentration Inequalities and Free Probability](https://arxiv.org/abs/2108.06312), Corollary 2.2 and Lemma 2.5.
