## Abstract

The Nagaoka–Hayashi matrix bound on single-copy quantum estimation can be arbitrarily optimistic. We give smooth full-rank models in dimension $d$ with $d$ parameters for which the Holevo bound equals $d$, the Nagaoka–Hayashi bound has order $d^{3/2}$ and the best single-copy cost has order $d^2$. Thus the gap between the latter two quantities grows at least as $\sqrt d$. Earlier examples established a bounded separation. A recent unrefereed question of Eriksson asks specifically about growth with dimension. The construction uses concentration of correlated Gaussian matrices to control a partial transpose. An independent family built from Pauli observables gives exact ratios $(\sqrt5/2)^m$ with $5^m$ parameters. In the other direction we bound the Nagaoka–Hayashi to Holevo ratio for every full-rank model by $(d+2)(1+\lambda)/(1+2\lambda)$, where $\lambda$ is the smallest state eigenvalue.

## How much precision does a bound promise?

Suppose a sensor produces independent copies of a quantum state encoding several unknown parameters. One can measure each copy individually or perform collective measurements on many copies. The Holevo bound $C_{\rm H}$ gives the usual asymptotic collective benchmark. Optimizing the measurements on individual copies gives a cost $C_{\rm MI}$, where MI stands for most informative. A more tractable semidefinite relaxation, the Nagaoka–Hayashi bound $C_{\rm NH}$, obeys

$$
 C_{\rm H}\le C_{\rm NH}\le C_{\rm MI}.
$$

All are variance costs, so smaller is better. When assessing the benefit of collective measurements, the distinction between the last two costs can matter.

[Das et al., Quantum 9, 1867, pp. 3–5 and 12–13](https://arxiv.org/abs/2405.09622) distinguish these ratios. They bound $C_{\rm NH}/C_{\rm H}$ by the number of parameters and conjecture a universal upper bound of $d+1$ in dimension $d$. [Yamagata and Ikeura](https://arxiv.org/abs/2611.19814) certify examples where the single-copy cost exceeds the relaxation by more than 14%. The AI-assisted preprint by [Eriksson, Theorem 4 and §8, question 2](https://doi.org/10.5281/zenodo.25477592) obtains a limiting factor $4-2\sqrt2\approx1.172$ in a two-block family and asks whether one can exceed this value or even rule out every dimension-independent upper bound.

**Theorem 1.** For every sufficiently large $d$ there is a smooth local model with $d$ independent parameters at the maximally mixed state in dimension $d$, with identity weight, for which

$$
 C_{\rm H}=d,\qquad C_{\rm NH}\asymp d^{3/2},\qquad
 C_{\rm MI}\asymp d^2.
\tag{1}
$$

All implicit constants are absolute. The ratio $C_{\rm NH}/C_{\rm H}$ can understate the true enhancement $C_{\rm MI}/C_{\rm H}$ by an unbounded factor, even at the state of maximum entropy.

**Theorem 2.** For each $m\ge1$ there is an explicit Pauli model with $p=5^m$ independent parameters for which

$$
 C_{\rm H}=p,\qquad
 C_{\rm NH}=p\,(\sqrt5)^m,\qquad
 C_{\rm MI}=p^2/2^m .
\tag{2}
$$

For $m=2$ the costs are $25,125,156.25$, so the single-copy cost exceeds the relaxation by 25%. The elementary implementation below uses one qubit per parameter. Its advantage is exact calculation, whereas (1) keeps the Hilbert space dimension equal to the parameter count.

**Theorem 3.** For any smooth local model at a full-rank state $\rho$ in dimension $d$ with $p$ independent parameters and a positive definite weight, write $\lambda=\lambda_{\min}(\rho)$. Then

$$
 \frac{C_{\rm NH}}{C_{\rm H}}\le
 \min\left\{p,(d+2)\frac{1+\lambda}{1+2\lambda}\right\}.
\tag{3}
$$

This recovers $d+1$ at the maximally mixed state and is below $d+2$ at every full-rank state. For context, [Das et al., Theorems 3 and 5](https://arxiv.org/abs/2405.09622) already give $d+2$ bounds for orthonormal-basis tomography, for the relaxation and also for the true relative cost in that model. Our bound for the relaxation extends to general full-rank local models and uses the minimum eigenvalue. The unbounded gap above compares the true cost to the relaxation. It does not contradict their upper bounds relative to Holevo. For general models our upper estimate improves the dimension term $2d-1$ implied by [Eriksson, Theorem 2](https://doi.org/10.5281/zenodo.25477592) for $d\ge3$. That result applies also to the true single-copy cost against the smaller symmetric logarithmic derivative bound. Our estimate applies to the relaxation against Holevo. It leaves the conjectured $d+1$ for arbitrary states unresolved.

## The three optimization problems

Work at parameter zero with state $\rho>0$, trace one, and linearly independent traceless Hermitian derivatives $D_i$ for $1\le i\le p$. Any such derivatives define a smooth physical model $\rho+\sum_i\theta_i D_i$ in a neighborhood of zero. We use identity weight. A positive weight $W$ is equivalent to applying this formulation to the new parameters $W^{1/2}\theta$, transforming estimators and derivatives inversely.

A measurement is a family $E_s$ of positive semidefinite effects summing to $I$. Its Fisher matrix at zero is

$$
 F_{ij}=\sum_s\frac{\operatorname{tr}(D_i E_s)\operatorname{tr}(D_j E_s)}
                              {\operatorname{tr}(\rho E_s)}.
$$

Omit zero effects. The single-copy optimum is the infimum of $\operatorname{Tr}F^{-1}$, with infinite cost when singular. Randomizing measurements with the choice recorded takes convex combinations of their Fisher matrices. For continuous outcomes the same formulas use integration against a dominating scalar measure. All optimality lower bounds below apply there as well.

A tuple of Hermitian operators $X_i$ is locally unbiased if $\operatorname{tr}\rho X_i=0$ and $\operatorname{tr}D_jX_i=\delta_{ij}$. Put $Z_{ij}=\operatorname{tr}\rho X_i X_j$. Write $\operatorname{tr}$ for the system trace and $\operatorname{Tr}$ for the parameter or full trace as appropriate. The Holevo cost is

$$
 C_{\rm H}=\min_X \left[\operatorname{Tr}Z+\|\operatorname{Im}Z\|_1\right]
$$

with the imaginary part taken entrywise and the trace norm summing singular values. Stack $X_i$ into a block column $X$. The Nagaoka–Hayashi cost is

$$
 C_{\rm NH}=\min_{X,L}\sum_i\operatorname{tr}\rho L_{ii},
 \qquad L\succeq XX^\dagger,\qquad L_{ij}=L_{ji}=L_{ij}^\dagger .
\tag{4}
$$

These are the local definitions of [Das et al., Eqs. (3)–(6)](https://arxiv.org/abs/2405.09622), with the matrix formulation of [Conlon et al.](https://arxiv.org/abs/2008.02612).

We use a block matrix $S\succeq0$ with $S_{ii}=I$, $S_{ij}=-S_{ji}$ off the diagonal. For any such matrix and any feasible pair in (4),

$$
 \sum_i\operatorname{tr}\rho L_{ii}\ge \operatorname{Tr}SAA^\dagger,
 \qquad A_i=\sqrt\rho X_i .
\tag{5}
$$

Indeed conjugate $L\succeq XX^\dagger$ by $\operatorname{diag}(\sqrt\rho,\ldots,\sqrt\rho)$ and take the trace against $S$. The off-diagonal blocks cancel on the left. For fixed $X$ the maximum over $S$ equals the minimum over $L$. This follows by semidefinite duality, since the primal admits a strictly feasible large multiple of the identity. The dual variable before conjugation is positive with diagonal $\rho$ and skew off-diagonal blocks, exactly the conditions obtained by testing all Hermitian symmetric block variations of $L$. Invertibility of $\rho$ gives the stated form. See also [Yamagata, §2](https://arxiv.org/abs/2612.19789) on normalized couplings and [Yu, §1, Lemma 1](https://github.com/hmyuuu/OP/blob/af841449586110358247d9633f7ab43743b7f39f/problems/pc-091205-qutrit-nh-holevo/proof.md) for the same duality in the four-parameter qutrit case.

## A pair of certificates for the matrix relaxation

In Theorems 1 and 2 take $\rho=I/d$, $D_i=P_i/d$ for traceless Hermitian matrices satisfying $\operatorname{tr}P_iP_j=d\delta_{ij}$. In the normalized Hilbert–Schmidt inner product, any unbiased $X_i$ projects onto $P_i$ in the span of these matrices. Thus $\operatorname{Tr}Z\ge p$. Equality with real $Z$ holds for $X_i=P_i$, proving $C_{\rm H}=p$.

Define

$$
 B=[P_j P_i]_{ij},\qquad b=\|B\|,\qquad
 K=\sup_{\|a\|_2=1,\,a\in\mathbb R^p}\left\|\sum_i a_iP_i\right\|,
$$

where an unmarked matrix norm is spectral. The matrix $B$ is the block transpose of $PP^\dagger$, with $P$ the stacked column. It can have either sign. We claim

$$
 \frac{p^2}{b}\le C_{\rm NH}\le p(2+b),\qquad
 \frac{p^2}{K^2}\le C_{\rm MI}\le p^2 .
\tag{6}
$$

For the first upper bound set $X=P$ and $L=PP^\dagger+B+bI$. Its blocks are symmetric and Hermitian and the last two terms sum to a positive matrix. Conversely

$$
 S=I+(PP^\dagger-B)/b
$$

is admissible in (5) and dominates $PP^\dagger/b$. Here $b>0$ by the diagonal traces. For every unbiased tuple,

$$
 \operatorname{Tr} SAA^\dagger
 \ge \frac{1}{db}\left\|\sum_i P_i X_i\right\|_F^2
 \ge \frac{1}{d^2 b}\left|\sum_i\operatorname{tr}P_i X_i\right|^2=p^2/b.
$$

For each effect $E_s$, the vector with entries $\operatorname{tr}(P_i E_s)/\operatorname{tr}E_s$ has Euclidean norm at most $K$, by maximizing its inner product with $a$. Since the outcome probabilities sum to one, $\operatorname{Tr}F\le K^2$. The arithmetic-harmonic mean inequality gives the lower bound for $C_{\rm MI}$. For the upper bound choose a uniformly random $i$ and measure $P_i$ spectrally. For a parameter direction $v$, the derivative of the mean outcome is $v_i$ and the variance is one. By scalar Cauchy–Schwarz the directional Fisher information is at least $v_i^2$. The randomized matrix therefore dominates $I/p$.

It remains to make $K$ bounded and $b$ of order at most $\sqrt p$ simultaneously. The upper and lower certificates force $b$ to be at least $\sqrt{p+1}-1$ in every such construction.

## A random model with a square-root gap

Take $p=d$. Let $G_i$ be independent traceless Gaussian Hermitian matrices. In any trace-orthonormal real basis of traceless Hermitian matrices take the coefficients independent $N(0,1/d)$. Put $H_{ij}=d^{-1}\operatorname{tr}G_iG_j$. With probability tending to one,

$$
 \tfrac12 I\preceq H\preceq 2I,\qquad
 \sup_{\|a\|_2=1,\ a\ {\rm real}}\left\|\sum_i a_i G_i\right\|\le C.
\tag{7}
$$

For fixed unit $a$, $d^2a^\top H a$ is chi-square with $d^2-1$ degrees of freedom. Its probability of a fixed fractional deviation from the mean is exponentially small in $d^2$ by the chi-square moment generating function. For fixed unit $a$ and complex unit $v$, $v^\dagger(\sum a_i G_i)v$ is centered normal with variance at most $1/d$. A $1/8$-net in the real sphere and one in the complex sphere have sizes at most $17^d$ and $17^{2d}$ by ball packing. The two estimates follow by union bounds, taking a large constant in the normal tail. For the extension from the nets, the error in a quadratic form is at most twice the mesh times its norm. In the second estimate the linear variable adds one more mesh times the supremum. For the first apply this to $H-I$.

Let $\mathcal E$ denote (7). Our key estimate is

$$
 \mathbb E\left[\mathbf 1_{\mathcal E}\|[G_jG_i]_{ij}\|\right]\le C\sqrt d.
\tag{8}
$$

The diagonal blocks are bounded on $\mathcal E$. Partition the indices independently and fairly between sets $I,J$. Keep only rows in $I$ and columns in $J$ of the block matrix and pad the rest by zero. Call this $Q$. Each off-diagonal block is retained with probability $1/4$. By convexity, the full off-diagonal matrix norm is at most four times the partition average of $\|Q\|$.

For a fixed partition condition on the $G_i$ in $I$. The matrix $Q$ is now a centered Gaussian matrix. Assume the two bounds (7) on the restricted tuple in $I$, which are necessary for $\mathcal E$. For the conditional expectation $\mathbb E_J$ define

$$
 \sigma^2=\max(\|\mathbb E_J QQ^\dagger\|,\|\mathbb E_J Q^\dagger Q\|),\qquad
 v^2=\sup_{\|D\|_F\le1}\mathbb E_J|\operatorname{Tr}D^\dagger Q|^2 .
$$

We have $\sigma^2\le Cd$ and $v^2\le C$. In fact for a fresh traceless Gaussian $G$ and any complex matrix $Y$,

$$
 \mathbb E GYG=\tfrac1d\operatorname{tr}(Y)I-Y/d^2 .
$$

This follows from the complete Hermitian basis identity $\sum_a E_a Y E_a=\operatorname{tr}(Y)I$, which one can check on matrix units using real and imaginary off-diagonal basis pairs, then removing $I/\sqrt d$. Accordingly, on retained rows,

$$
 \mathbb E_J QQ^\dagger
 =|J|\left[H_{ii'}I-G_iG_{i'}/d^2\right]_{i,i'\in I}
 \preceq 2|J| I_{\rm block}.
$$

On retained columns $\mathbb E_J Q^\dagger Q$ is block diagonal with blocks $(1-d^{-2})\sum_{i\in I}G_i^2$, bounded by $C|I|$. For the other parameter consider the deterministic complex-linear map

$$
 (Y_j)_{j\in J}\longmapsto [Y_jG_i]_{i\in I,j\in J}.
$$

In Frobenius norm its squared operator norm is at most $\|\sum_{i\in I}G_i^2\|$, by summing squared block norms. The independent Gaussian inputs have covariance norm at most $1/d$ after vectorization, since the Hermitian basis is also orthonormal over the complex numbers. Applying the map gives $v^2\le C$.

Use [Bandeira, Boedihardjo and van Handel, Corollary 2.2 and Lemma 2.5](https://arxiv.org/abs/2108.06312). For a centered, possibly non-Hermitian Gaussian matrix of size $N$ their bound gives

$$
 \mathbb E_J\|Q\|\le 2\sigma+C\sqrt{\sigma v}\,(\log N)^{3/4}.
$$

Here $N=d^2$, so the right-hand side is $O(\sqrt d)$, including the second term. Restricting to $\mathcal E$ only decreases the conditional expectation of the nonnegative norm, and if the necessary bounds on $I$ fail the restricted expectation is zero. Averaging over the partition proves (8).

Since $\mathbb P(\mathcal E)\to1$, there exists a realization satisfying (7) with $\|[G_jG_i]\|\le C'\sqrt d$. Orthonormalize by $P_i=\sum_j(H^{-1/2})_{ij}G_j$. This is a real transformation of norm at most $\sqrt2$. It changes the block transpose by a congruence with $H^{-1/2}\otimes I$, so $b\le 2C'\sqrt d$. The second bound in (7) gives $K\le\sqrt2 C$. Now (6) proves (1). $\square$

## Exact ratios from Pauli measurements

We first derive a graph formula. For a simple graph $G$ on $p$ vertices label $p$ qubits by its vertices and let $P_i$ flip bit $i$ after multiplying by the parity sign of the occupied neighbors with labels less than $i$. These are real Hermitian Pauli strings. They square to the identity and anticommute exactly along the edges of $G$. They are traceless and pairwise trace-orthogonal, by their different bit flips.

Let $\beta$ denote the largest squared length of the expectation vector of the $P_i$ over all states. It equals $K^2$ from (6), by maximizing first in a real unit direction. Suppose the automorphisms of $G$ act transitively on the vertices. Then

$$
 C_{\rm MI}=p^2/\beta,\qquad C_{\rm NH}=p\,\vartheta(\bar G),
\tag{9}
$$

where $\bar G$ is the complement. Here the Lovász number uses the real semidefinite formulation

$$
 \vartheta(\bar G)=\max\{\mathbf 1^\top D\mathbf 1:
 D\succeq0,\ \operatorname{Tr}D=1,\ D_{ij}=0\text{ on edges of }\bar G\}.
$$

To prove the first identity take a maximizing state for $\beta$. Average its orbit under all Pauli conjugations and graph permutations. The latter are implemented by unitaries. Indeed the vectors $\prod_{i=1}^p P_i^{a_i}|0\cdots0\rangle$ in the indicated order form a basis indexed by bit strings. Sending each product to the product of the permuted generators in the same order defines a unitary intertwiner since the commutation signs are preserved. The Pauli average alone yields $I/d$, so the uniformly weighted orbit states multiplied by $d$ form measurement effects when each includes its averaging probability. At the center each outcome has precisely that probability and its score is the corresponding expectation vector. Pauli conjugations preserve component magnitudes and include every independent sign flip by diagonal one-qubit phase operators. Averaging over them removes all cross terms. Averaging permutations equalizes the diagonal. Hence $F=(\beta/p)I$, attaining (6).

For the second identity average a maximizing $D$ under automorphisms, giving diagonal $1/p$ and constant row sum $\vartheta(\bar G)/p$. Use

$$
 S_{ij}=pD_{ij}P_iP_j .
$$

This is a positive block matrix by congruence with $\operatorname{diag}(P_i)$, and it is skew off the diagonal because only anticommuting pairs occur there. In (5) the value at $X=P$ is $p\vartheta(\bar G)$. For any $X$ put $Y_i=P_iX_i$. The value is $\frac pd\sum_{ij}D_{ij}\operatorname{tr}(Y_i^\dagger Y_j)$ at the center. Since $\operatorname{tr}Y_i=d$ by unbiasedness, splitting off the identity in each $Y_i$ can only lower the value by positivity of $D$. This proves the lower bound.

The dual of the displayed graph program supplies a real symmetric matrix $M\succeq\mathbf 1\mathbf 1^\top$ with diagonal $\vartheta(\bar G)$ and off-diagonal entries supported on edges of $\bar G$. The primal is strictly feasible at $I/p$. Use $X=P$ and $L_{ij}=M_{ij}P_iP_j$. The nonzero blocks involve commuting pairs, so the required symmetry and Hermiticity hold. Conjugating $L-PP^\dagger$ by $\operatorname{diag}(P_i)$ proves positivity. The cost of $L$ is $p\vartheta(\bar G)$, completing (9).

### Powers of the pentagon

Take words of length $m$ over the five-cycle. Two different words are adjacent when the first coordinate at which they differ contains adjacent letters. This is the lexicographic power. The graph is transitive by rotations in each coordinate.

[Xu, Schwonnek and Winter, Corollary 14 and Theorem 18](https://arxiv.org/abs/2308.00753) give the pentagon value of $\beta$ and the lexicographic multiplication rule. [Stempin, Llorens and Huber](https://arxiv.org/abs/2608.20113) use such powers to amplify a different separation in shadow tomography. We give the calculation here to show exactly which uncertainty bound is needed.

For five Hermitian involutions $T_i$ with this commutation rule and real $\sum_i a_i^2=1$, their linear combination squares to

$$
 I+2\sum_{i\bmod5} a_i a_{i+2} T_i T_{i+2}.
$$

The five products are Hermitian involutions that anticommute pairwise, since crossing one pair past another encounters an odd number of anticommutations. Thus the second term squares to $4\sum_i a_i^2 a_{i+2}^2 I\preceq I$. To see the scalar bound, maximize the edge sum of products of nonnegative weights totaling one on the complementary five-cycle. In a maximizer of smallest support, two nonadjacent positive entries could be combined at one of the two sites without loss. The support must therefore be a clique of size at most two and the maximum is $1/4$.

For longer words group a linear combination into five sums by first letter. These sums obey the same intergroup signs and their squares commute with all five sums. On each joint eigenspace divide the nonzero sums by the square roots of their squared eigenvalues, obtaining involutions. A zero sum contributes nothing and the same five-cycle bound applies with its coefficient zero. Induction bounds the squared norm by $2^m$ times the sum of coefficient squares. Conversely the $2^m$ generators labeled by words using only two fixed nonadjacent letters commute, so a common eigenstate attains at least $2^m$ in squared expectation length.

Write $s=\sqrt5$, $t=(s-1)/2$ and let $A$ be the adjacency matrix of the five-cycle. The matrix $D_0=I+tA$ is positive semidefinite with row sum $s$. This follows from the eigenvalues $2, (s-1)/2, -(s+1)/2$ of $A$, the latter two each twice. The same holds with complementary adjacency, giving $D_1$. The tensor power $D_0^{\otimes m}/p$ is feasible in the graph maximization for $\vartheta(\bar G)$ and has value $s^m$. The matrix $s^m D_1^{\otimes m}$ is feasible for its dual. Its row sum is $5^m=p$, so subtracting $\mathbf 1\mathbf 1^\top$ preserves positivity. For both tensor products the zero pattern follows by considering just the first differing coordinate. Equations (9) give (2). $\square$

## A dimension bound on the relaxation

We finish by proving (3). This comparison clarifies what can be inferred if an experiment is assessed using the matrix relaxation. It requires no assumption of Pauli directions or a uniform state.

For any unbiased $X$ and any $S$ from (5), write $S_{ij}=U_i^\dagger U_j$ with isometries $U_i$ of the system space into a common space. Define
$$
 V=\sum_i U_i A_i,\qquad Q=\|V\|_F^2,\qquad T=\operatorname{Tr}Z,
 \qquad M=AA^\dagger,\qquad M^\Gamma_{ij}=A_j A_i^\dagger.
$$

We have $Q=\operatorname{Tr}SM\le pT$ by Cauchy–Schwarz, the parameter bound. Because $S^\Gamma=2I-S$,
$$
 Q=2T+\operatorname{Tr}S(\overline Z\otimes I)-B_*,
 \qquad
 B_*=\operatorname{Tr}S(M^\Gamma+\overline Z\otimes I).
\tag{10}
$$

The scalar matrix $[\operatorname{tr}S_{ij}]/d$ is positive with unit diagonal and purely imaginary off-diagonal entries. It is $I+iK_0$ for real skew $K_0$ with $\|K_0\|\le1$, by conjugating its positivity inequality. Hence the middle term of (10) is at most $d(T+\|\operatorname{Im}Z\|_1)$.

The subtraction in (10) carries more information than its sign. Use an eigenbasis $e_a$ of $\rho$ with eigenvalues $r_a$. Define

$$
 R_{abt}=\sum_i\left(\overline{(A_i)_{at}}\,U_i e_b+
                     \overline{(A_i)_{bt}}\,U_i e_a\right).
$$

Expansion of the squares gives
$$
 B_*=\tfrac12\sum_{a,b,t}\|R_{abt}\|^2.
$$
The cross terms give $\operatorname{Tr}SM^\Gamma$ and the pure squares give the scalar-matrix term. Now use the centering $\operatorname{tr}\rho X_i=0$ and Hermiticity to contract two indices,
$$
 \sum_b\sqrt{r_b}\,R_{abb}=\sqrt{r_a}\,V e_a .
$$
Indeed the first term uses $\overline{(A_i)_{ab}}=\sqrt{r_a}(X_i)_{ba}$ and the second contributes the trace, which vanishes. In the sum of squares $R_{abb}$ occurs twice for $a\ne b$ by symmetry and only once for $a=b$. Weighted Cauchy–Schwarz therefore gives
$$
 B_*\ge \sum_a\left[\sum_{b\ne a}\|R_{abb}\|^2+\tfrac12\|R_{aaa}\|^2\right]
 \ge\sum_a \frac{r_a}{1+r_a}\|V e_a\|^2\ge\frac{\lambda}{1+\lambda}Q.
$$
Substituting in (10) and moving the last term to the left proves
$$
 Q\le\frac{1+\lambda}{1+2\lambda}
 \left[(d+2)T+d\|\operatorname{Im}Z\|_1\right].
$$
Maximize over $S$ at fixed $X$ by the duality following (5), then choose a Holevo minimizer. This proves (3). $\square$

## Replication and limits

The accompanying numerical replay checks both semidefinite certificates on normalized Gaussian tuples, including direct conditional covariance sums over a complete projected Hermitian basis. For the five-generator model it constructs the actual Pauli operators, checks the two block matrices and shows that exchanging their support patterns destroys the required symmetry. It checks the graph certificates and commuting measurement coverage through 125 parameters without constructing the high-dimensional operators. It tests (10) and the centering contraction in 140 complex, nonuniform examples. Run the script with the pinned NumPy dependency using `uv run --python 3.12 check.py`.

The file `formal/Precisiongap.lean` covers a finite weighted contraction inequality including the exceptional diagonal index, the pentagon edge inequality and polynomial identities for the five-cycle certificates. The Gaussian concentration theorem, semidefinite arguments, graph correspondence and estimator interpretation are on paper.

All results are local at the specified state. The dimension-dependent construction is an existence theorem and gives no optimal upper bound on the growing discrepancy. The Pauli family uses many qubits to make every cost explicit. Neither construction claims to describe typical physical probes or a finite-sample precision gain. In particular the relaxation can remain useful as a lower bound. Its ratio to the collective benchmark alone cannot predict how much is lost by measuring copies individually to within any universal factor.
