## Abstract

We analyze the 2015 preprint only. The journal equations have not been compared. A short-circuited network of passive components should not grow an oscillation on its own. We test the turn-by-turn pickup equations in Kotiuga's preprint arXiv:1508.01246v1. Taken literally, the voltage pencil in Eq. (17) necessarily has an exponentially growing solution for **every** connected interturn capacitance graph. We prove a sharp trace bound by counting leaves of weighted spanning trees. The opposite sign in Eq. (34) also permits growth on every sufficiently well-connected winding in a precise sense, including a center and six neighbors in hexagonal packing. We give an energy-consistent incidence formulation and two exact spectral checks for it. The diagnosis concerns equations in the specified preprint. It does not assert instability of a real pickup.

## Which equations are tested

[Kotiuga, Eqs. (7)–(8), (11)–(12), (17), (19)](https://arxiv.org/pdf/1508.01246v1) models turns of wire indexed cyclically, with one matrix for the order of winding and another for capacitances between nearby turns. We checked those equations in the preprint. The [journal record](https://doi.org/10.1109/TMAG.2014.2364041) identifies related published work. We have not verified whether the typeset journal equations differ.

Let $S$ shift cyclically on $n\ge3$ turns, $D=S-I$, and let $C$ be the graph Laplacian of any connected undirected graph with positive edge capacitances $c_e$. Write $R\ge0$ for the per-turn resistance and $\mathcal L=\ell I+M\mathbf1\mathbf1^t$, $\ell>0$ for the inductance matrix, with $M\ge0$. For a mode proportional to $\exp(st)$, substitute $s$ for $j\omega$. With voltages $V$ and currents $u$, the printed first-order equations are
$$
 D V=-(RI+s\mathcal L)u,\qquad Du=-sCV .
$$
On the subspace orthogonal to constants, $\mathcal L$ acts by $\ell$. The voltage equation is
$$
 A V=s(R+s\ell)CV,\qquad A=D^2. \tag{1}
$$
This is Eq. (17) directly. The direction chosen for the cyclic shift only transposes $A$ and leaves the generalized characteristic polynomial unchanged. The constant-voltage gauge is omitted throughout. Growing solutions of (1) also solve the first-order equations by taking $u=-DV/(R+s\ell)$.

Two later discrepancies merit separate checks. For a shift eigenvalue $z=e^{i\theta}$, $(z-1)^2=2z(\cos\theta-1)$. Eqs. (27) and (30) use half this value. Also the sign changes between Eqs. (33) and (34). Using those diagonal values literally therefore tests a positive or negative multiple of the same $A$ relative to $C$. We cover both signs below.

## A universal growing mode

Write $\lambda_1,\ldots,\lambda_{n-1}$ for the eigenvalues of $C^{-1}A$ on the zero-sum space, including algebraic multiplicities. Put $\Delta=\max_i\sum_{e\ni i}c_e$.

**Theorem 1.** The trace is real and obeys the sharp bound
$$
 \sum_j\lambda_j\ \ge\ \frac{2}{\Delta}.
$$
Consequently (1) has a solution with $\operatorname{Re}s>0$ for every finite $R\ge0$. This remains true for any positive multiple of $A$.

Let $P=C^+$ be the inverse on the zero-sum space, extended by zero on constants. For two vertices let $r_{ab}=P_{aa}+P_{bb}-2P_{ab}$. Expanding $A=I-2S+S^2$ gives
$$
 \operatorname{tr}(PA)
 =\frac12\sum_i \left(r_{i-1,i}+r_{i,i+1}-r_{i-1,i+1}\right), \tag{2}
$$
with indices taken modulo $n$ in winding order.

We recall the elementary two-forest interpretation. Give each forest weight equal to the product of its edge capacitances and let $\tau$ be the total spanning tree weight. Grounding any vertex gives a reduced Laplacian with determinant $\tau$. This follows by expanding its weighted incidence factorization by Cauchy–Binet, since an incidence minor for a spanning tree has determinant $\pm1$ by stripping leaves and other minors vanish. Adding an edge of weight $h$ between $a,b$ multiplies the reduced determinant by $1+h r_{ab}$ by the rank-one determinant identity. Grounding and choosing zero mean give the same potential difference for unit current from $a$ to $b$, since the solutions differ by a constant. In the tree expansion the coefficient of $h$ is the total weight of spanning two-forests separating $a,b$. This proves the interpretation of $r_{ab}$.

Thus each summand of (2), including the factor $1/2$, counts exactly those two-forests where $i$ is on one side and its two winding neighbors are together on the other, divided by $\tau$. In particular it includes all forests isolating $i$ alone. Write $F_i$ for their total weight and $d_i$ for its weighted degree. Adding one edge incident to $i$ gives all spanning trees in which $i$ is a leaf, with total weight $d_i F_i$. Every tree has at least two leaves, so
$$
 \Delta\tau\operatorname{tr}(PA)\ge\Delta\sum_i F_i
 \ge\sum_i d_i F_i\ge2\tau .
$$
For equal weights $c$ on the winding cycle, $C=cD^tD$ and $A=-S D^tD$. Hence the trace is $1/c=2/\Delta$, giving equality.

Some $\lambda$ has real part at least $2/((n-1)\Delta)$. Of the roots of $s(R+s\ell)=\lambda$ take the one of larger real part $x$, with imaginary part $y$. Since their sum is $-R/\ell$, $R+\ell x\ge0$. Therefore
$$
 0<\operatorname{Re}\lambda=x(R+\ell x)-\ell y^2
$$
forces $x>0$. Taking a real part of a complex mode supplies a real growing solution.

## Why a change of sign can also fail

Let $G=D^tD$ be the unit winding-cycle Laplacian. Write $k_e\in[1,n-1]$ for the index gap of the two ends of edge $e$ in cyclic order. Either choice of orientation gives the same product $k_e(n-k_e)$.

**Theorem 2.** The reciprocal sum is
$$
 \sum_j\lambda_j^{-1}
 =\sum_e c_e\left(1-\frac{k_e(n-k_e)}{n}\right). \tag{3}
$$
If it is negative, every **negative** multiple of $A$ also gives a growing solution. For $n\ge5$ a sufficient condition is that the total capacitance on nonconsecutive pairs exceed the total on consecutive pairs divided by $n-4$.

Indeed $A=-SG$, so on the zero-sum space the symmetric part of $A^{-1}$ is
$$
 -G^{-1}(S+S^t)/2=I/2-G^{-1}.
$$
Only this part contributes to $\operatorname{tr}(A^{-1}C)$. The term from $I/2$ is $\sum_e c_e$. The term $\operatorname{tr}(G^+ C)$ is the sum of capacitances times effective resistances on the unit cycle. Its two arcs give parallel resistances $k_e$ and $n-k_e$. This proves (3). A negative sum forces one eigenvalue to have negative real part, because $\operatorname{Re}(1/\lambda)=\operatorname{Re}\lambda/|\lambda|^2$. Changing its sign gives the growth argument of Theorem 1. Finally $k(n-k)\ge2(n-2)$ at nonconsecutive pairs, giving the sufficient test.

For example a hexagonal ring of six turns and a center has twelve unit contact edges. At most seven are consecutive for **any** ordering. Hence the negative-sign test holds for every ordering. With the center first and the ring next in cyclic order we obtain
$$
 \sum\lambda_j=57/40,\qquad \sum1/\lambda_j=-12/7.
$$
The second conclusion is not universal from this test. An equal-weight cycle has positive reciprocal sum even though the direct trace bound is sharp.

## An energy-consistent alternative

In a lumped network the current-summing operator is the adjoint of the voltage-difference operator. This standard incidence pairing is reviewed in [van der Schaft and Maschke, §§2.1–2.3](https://arxiv.org/abs/1107.2006). Keeping the first printed equation and using the power-conserving pairing gives
$$
 \mathcal L\dot u=-Ru-DV,\qquad C\dot V=D^t u.
$$
Now the rate of change of $(u^t\mathcal L u+V^tCV)/2$ is $-R\,u^tu$. Elimination on the zero-sum space yields $GV=-s(R+s\ell)CV$. The generalized eigenvalues $\mu_j$ of $(G,C)$ are real and positive. With positive resistance all these modes decay. With zero resistance their squared angular frequencies are $\mu_j/\ell$.

Two checks follow without calculating any eigenvectors.
$$
 \sum_j\mu_j^{-1}=\sum_e c_e\frac{k_e(n-k_e)}{n},
 \qquad \prod_j\mu_j=\frac n\tau .
$$
The first is the cycle-resistance calculation above. The second follows from the ratio of the two reduced determinants, since a cycle has $n$ spanning trees. Thus permuting the turns of a fixed contact graph preserves the product while the reciprocal sum records winding separations. For the seven-turn example these checks give $96/7$ and $7/320$.

## Verification and limits

The replay computes both traces by differentiating reduced determinants through row replacement. Common left and right null vectors make each reduced determinant the zero-sum determinant divided by $n$, which cancels in ratios. It independently enumerates forests for all connected labeled graphs on three through five vertices with unit weights and a second deterministic weighting. All 1,540 runs satisfy the inequalities. Reversing the sign is detected by (3) in 871 cases. The code also checks uniform cycles and hexagonal patches of 7, 19 and 37 turns. Lean verifies the forest separation identity, the weighted trace implication, the growing-root argument and the nonconsecutive-gap estimate.

The passive replacement uses a specific lumped incidence convention. A distributed transmission model, staggered variables or different boundary conditions must be derived on their own terms. A consistent relabeling of all variables preserves the spectrum, so it cannot remove the growth in (1). Our tests cover the stated short-circuit equations, with no claim about physical measurements, audible differences, fitted component values or the accuracy of the proposed alternative for a particular coil.
