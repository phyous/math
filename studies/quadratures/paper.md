## Abstract

We give a finite-dimensional variational formula for the infimum of a sum of weighted joint quadrature entropies at a prescribed covariance matrix, with any finite number of bosonic modes. Minimize the Gaussian expression over pure Gaussian covariances dominated by the prescribed matrix. The resulting number is the infimum even if the state must be pure and its covariance must be exact. For one position and one momentum we recover the correction proposed by Walborn and Cerf. As they suggested in their note added, the one-mode inequality already follows from Lian's theorem. Our proof for joint readouts, the construction with exact moments for pure states and the criterion for attainment do not require that theorem. A conditional version gives a Gaussian maximizing ensemble for multimode Gaussian measurements, including cases below the usual noise threshold. We also characterize exactly when the infimum is attained. The proof interpolates between circular complex Gaussian variables and real position variables. A positive matrix multiplier pays for the directions in which the covariance constraint is active.

## What extra uncertainty do correlations impose?

Two states can have identical position and momentum variances and quite different entropies. Even knowing the entire covariance matrix, including the correlations between position and momentum, does not force the entropies to match their values in the Gaussian state of that covariance. The issue is to determine how low the entropies can go.

Work in units with $[Q_j,P_k]=i\delta_{jk}$. For one mode let $a,b$ be the standard deviations of position and momentum and $c$ their symmetrized covariance. Put $\delta=ab-|c|$. Our answer for their differential entropies, in nats, is
$$
 \inf\big\{h(Q)+h(P)\big\}
 =\log(\pi e)+
 \begin{cases}
 \log(\delta+1/(4\delta)) & 0<\delta<1/2,\\
 0 & \delta\ge 1/2.
 \end{cases}                                                    \tag{1}
$$
For example, $\delta=1/4$ forces an extra $\log(5/4)$ nats. The answer is an infimum over all states with those three exact second moments, and also over pure states with those moments.

[Walborn and Cerf, §§II–III](https://arxiv.org/abs/2612.43831v1) obtained the expression on the right as the best possible candidate, gave the rare-displacement construction for mixed states, and conjectured the lower bound in (29). They distinguished this conjecture from a stronger, false correction. They also singled out [Lian's Theorem 1](https://hexagonmath.org/abs/2612.01035v1) on weighted single-mode entropies. In fact that theorem yields the one-mode lower bound by adding a third measurement. We give this short route below. Our main result allows a full covariance constraint in many modes, joint readouts of arbitrary commuting lists, and sharpness using pure states.

## Statement for many modes

Write $R=(Q_1,\ldots,Q_n,P_1,\ldots,P_n)^T$, $[R_j,R_k]=iJ_{jk}$, where
$$
 J=\begin{pmatrix}0&I\\-I&0\end{pmatrix}.
$$
The real covariance $V$ uses centered, symmetrized products. All states have finite second moments. Means may be fixed separately by displacement. Call a real symmetric matrix $W$ physical when $W+iJ/2\succeq0$, and call it a pure Gaussian covariance when $W=SS^T/2$ with $SJS^T=J$. The latter condition concerns a matrix. A general pure state need not have this form of covariance.

For each setting $j$, let $L_j$ have $k_j$ independent real rows with $L_jJL_j^T=0$. Write $h(L_j R)$ for the joint differential entropy of its $k_j$ simultaneous outcomes. Different settings need not commute. For given weights $w_j>0$ define
$$
 F(W)=\frac12\sum_j w_j
 \log\det\big(2\pi e\,L_j W L_j^T\big),
 \qquad
 b(V)=\min_{\substack{W+iJ/2\succeq0\\ W\preceq V}} F(W).
                                                               \tag{2}
$$

**Theorem.** A pure Gaussian covariance realizes the matrix minimum. At every physical $V$,
$$
 \inf_{\operatorname{Cov}(\rho)=V}
      \sum_j w_j h_\rho(L_j R)
 =
 \inf_{\substack{\operatorname{Cov}(\rho)=V\\\rho\ \mathrm{pure}}}
      \sum_j w_j h_\rho(L_j R)
 = b(V).                                                       \tag{3}
$$
Moreover, for any ensemble with average state of covariance $V$, the average of the entropy sum of its members is at least $b(V)$. This last bound is attained by a Gaussian distribution of displacements of one pure Gaussian state.

The distinction between the two optimizations matters. The Gaussian state at $V$ has the **largest** entropy of each readout separately. A smaller covariance, common to all readouts, controls the lower bound. When a full set of $n$ commuting variables occurs as one readout, a state attains the infimum exactly when $V$ is a pure Gaussian covariance, as proved below. Although (2) is finite-dimensional, it minimizes a concave function and the theorem gives no general fast global algorithm.

## An entropy bound at a reference vacuum

First take orthonormal row matrices $B_j$ with $B_jJB_j^T=0$. Set
$$
 T=\sum_j w_j B_j^T B_j,\qquad
 T_0=(T+J^T T J)/2.
$$
Write $D_j$ for relative entropy of the outcome law of $B_jR$ against its vacuum law $N(0,I_{k_j}/2)$. Use the **uncentered** real symmetrized second moment $M$. We prove that for any real symmetric $H$ with $H\succeq T$ and $HJ=JH$,
$$
 \sum_j w_j D_j\ \le\ \operatorname{tr}\big[H(M-I/2)\big].
                                                               \tag{4}
$$
A scalar multiple of the identity always works. The freedom to use a matrix will be essential. Since
$$
 h(B_j R)=\tfrac{k_j}{2}\log(\pi e)
       +\operatorname{tr}\big[B_j^T B_j(M-I/2)\big]-D_j,
$$
(4) gives an affine lower bound even on states far from vacuum.

For context, [Ivanisvili and Kalantzopoulos, §2.2](https://arxiv.org/abs/2407.18053v1) give the scalar complex Gaussian contraction criterion. Differentiating such a contraction between two rotated measurements suggests bounding their relative entropies by oscillator energy. [Lian](https://hexagonmath.org/abs/2612.01035v1) uses a stochastic entropy drift for one mode. [Qian, Balanced frames](https://github.com/QingyunQian/OpenProblemHunter/blob/3049b2fe683f020211df680533a0d1f6ce5e1d2e/problems/PC-015366-result/proof.md) uses conditional drift for a sum of scalar readouts in many modes without the prescribed covariance. We give a direct polynomial interpolation for (4), keeping both a matrix penalty and the entropy **within** each joint readout.

### Switching from complex to real Gaussian variables

Start with a normalized finite superposition of oscillator number states, written as a polynomial
$$
 f(z)=\sum_\alpha c_\alpha z^\alpha/\sqrt{\alpha!},\qquad
 \sum_\alpha |c_\alpha|^2=1.
$$
The norm here is Gaussian with circular complex $z$ of covariance $I$ and real and imaginary parts of variance $1/2$. The annihilators $(Q_j+iP_j)/\sqrt2$ act as $\partial_{z_j}$, as is seen on monomials. For a complex column $v$ use $[v]=(\Re v,\Im v)^T$ with the two blocks stacked, and write $q_H(v)=[v]^T H[v]$. For $HJ=JH$ this is a Hermitian quadratic form. Directly,
$$
 2\mathbb E q_H(\nabla f(z))=\operatorname{tr}[H(M-I/2)].
                                                               \tag{5}
$$
Indeed a passive unitary change of modes diagonalizes the Hermitian form. Each diagonal entry then weights twice a number expectation, equal to the corresponding expectation of $Q_j^2+P_j^2-1$.

For one setting write $B=(C,D)$. The rows of $C-iD$ are complex orthonormal by the two hypotheses on $B$. Complete them to a unitary $U$. Let $o$ denote its first $k$ rows and $c$ the remaining rows. Then $B[v]=\Re(Uv)_o$. For $0\le t\le1$ take independent Gaussian variables $z$ circular complex of covariance $(1-t)I$ and $x$ real of covariance $tI$. Define
$$
 \phi=\phi_{t,U}(z,x)
 =\exp\big(-t\Delta_x/2\big)\, f(z+U^T x),\qquad
 v=\nabla_z\phi .
$$
Here the exponential terminates on polynomials, $\nabla_z$ is the holomorphic derivative, and $\nabla_x\phi=Uv$. The transpose is ordinary, not conjugate. At $t=1$, $z=0$, the polynomial $\phi$ is the wave function divided by the vacuum wave function in coordinates $x=\sqrt2\,Q'$ after the rotation $Q'=\Re(U)Q-\Im(U)P$. To verify the conventions, the unnormalized coherent generating function $\exp(s^T z)$ goes to
$$
 \exp\big((Us)^T x-(Us)^T(Us)/2\big).
$$
These are the generating functions for the probabilists' Hermite polynomials, with the coherent amplitudes rotated by $U$. Extracting coefficients proves the assertion. In particular a momentum measurement uses the factor $-i$.

At fixed $z$ the quantities
$$
 m=\mathbb E_x|\phi|^2,\qquad
 \mu=\mathbb E_x\bar\phi v,\qquad A=\mathbb E_x vv^*
$$
are independent of $U$. In fact for any two input polynomials $f,g$,
$$
 \mathbb E_x\overline{\phi_f}\phi_g
 =\sum_\alpha\frac{t^{|\alpha|}}{\alpha!}
         \overline{\partial^\alpha f(z)}\,\partial^\alpha g(z).
                                                               \tag{6}
$$
Apply the generating-function calculation to both and use $U^*U=I$ in the cross term. The same formula is the expectation of $\overline{f(z+\xi)}g(z+\xi)$ for independent circular complex $\xi$ of covariance $tI$. Thus after averaging over $z$ the matrix $A$ has the initial gradient second moment, for every $t$.

### The derivative for a joint readout

Let $p=\mathbb E_{x_c}|\phi|^2$, $d=\mathbb E_{x_c}\bar\phi v$ and $\Psi(r)=r\log r$, with $\Psi(0)=0$. Interpolate the relative entropy by
$$
 I_U(t)=\mathbb E_{z,x_o}\Psi(p)-\mathbb E_z\Psi(m).
$$
At $t=0$ the difference vanishes. At $t=1$ it equals $D_j$, since the unobserved coordinates are integrated out against vacuum measure and $m=1$ there.

Write $\Delta_{z,\mathbb R}$ for the real Laplacian in $2n$ coordinates. Differentiation of the Gaussian expectations uses the operator
$$
 \mathcal L=\partial_t+\tfrac12\Delta_{x_o}
                         -\tfrac14\Delta_{z,\mathbb R}.
$$
Then $\mathcal L p=0$. Indeed before the $x_c$ integration, $\partial_t\phi=-\Delta_x\phi/2$. The squared modulus leaves $\|\nabla_x\phi\|^2$ after adding the real heat operator and loses $\|v\|^2$ through the complex Laplacian. These cancel. Integration in $x_c$ absorbs its heat operator. The same reasoning gives $(\partial_t-\Delta_{z,\mathbb R}/4)m=0$.

The real gradients of $p$ have squared lengths $4\|\Re(Ud)_o\|^2$ and $4\|d\|^2$ in the observed and complex variables respectively. The chain rule therefore gives, in integrated form,
$$
 I'_U(t)=
 \mathbb E_{z,x_o}\frac{2\|\Re(Ud)_o\|^2-\|d\|^2}{p}
 +\mathbb E_z\frac{\|\mu\|^2}{m}.                              \tag{7}
$$
One can first use $\Psi_\eta(r)=(r+\eta)\log(r+\eta)$ and denominators $p+\eta,m+\eta$. The ratios are dominated by a constant times the corresponding conditional second moments of $v$ by Cauchy–Schwarz. After scaling from unit Gaussians these polynomial bounds are integrable uniformly for $0\le t\le1$. This justifies integrating, passing to the endpoints and letting $\eta\downarrow0$, with zero ratios on zero sets.

The first numerator in (7) equals
$$
 \|(Ud)_o\|^2-2\|\Im(Ud)_o\|^2-\|(Ud)_c\|^2 .
$$
Bound the positive term divided by $p$ above by $\mathbb E_{x_c}\|(Uv)_o\|^2$. For the two subtracted terms apply Cauchy–Schwarz in the other direction after averaging over $x_o$, using $\mathbb E_{x_o}d=\mu$ and $\mathbb E_{x_o}p=m$. Adding the last term of (7) bounds the conditional expression at fixed $z$ by
$$
 \mathbb E_x\|(Uv)_o\|^2
 +\frac{\|\Re(U\mu)_o\|^2-\|\Im(U\mu)_o\|^2}{m}.                \tag{8}
$$
The negative contribution from unobserved directions is needed here.

The first form in (8) is the sum of squared projections by $B$ and $BJ$. It depends on $v$ after averaging only through the common Hermitian matrix $A$. Hence we can use the **same** conditional $v$ for all settings when summing (8), even though the original polynomials for different settings need not agree. The resulting bound is
$$
 2\mathbb E_x q_{T_0}(v)+2q_{T-T_0}(\mu)/m
 \ \le\ 2\mathbb E_x q_H(v).
$$
For the inequality, $H-T_0\succeq0$ follows by averaging $H-T$ and its $J$ conjugate. Replace $T-T_0$ by $H-T_0$, then use
$q_{H-T_0}(\mathbb E_x\bar\phi v)\le m\mathbb E_x q_{H-T_0}(v)$.
The commutation with $J$ makes this ordinary complex Cauchy–Schwarz. Now (6) and (5) show that the right side after averaging over $z$ is constant in $t$ and equals the right side of (4). Integration proves (4).

### Removing the polynomial cutoff

For a finite-energy pure state, truncate by total occupation and renormalize. The vectors and all the linear quadratures applied to them converge in norm, by the finite expectation of total occupation. Thus the matrices $M$ converge. Each outcome law converges in total variation. Lower semicontinuity of relative entropy proves (4) for these states. Convexity of relative entropy and spectral decomposition give (4) for mixed states since uncentered moments are linear. In particular each entropy is finite by taking $H$ a sufficiently large scalar matrix.

## Fitting the reference to the covariance

Physical matrices are positive definite. A real null vector would also annihilate the positive Hermitian matrix $W+iJ/2$, contrary to invertibility of $J$. The domain of (2) is nonempty and compact. By Williamson's normal form each physical matrix dominates a pure Gaussian covariance, obtained by reducing every symplectic eigenvalue to $1/2$. The determinant objective increases weakly in the positive matrix order, so a minimum $W_*=SS^T/2$ exists. These uses of symplectic normal form and unitary implementation are standard, for example in [Weedbrook et al., §II](https://arxiv.org/abs/1110.3234).

First suppose $V+iJ/2\succ0$. Change to canonical coordinates $S^{-1}R$ so $W_*$ becomes $I/2$ and write $V'=S^{-1}VS^{-T}$. Multiply each readout $L_j S$ on the left by $(L_j S S^T L_j^T)^{-1/2}$ to obtain $B_j$. This adds the same log Jacobian to measured and Gaussian entropies. The matrix derivative of the normalized objective at $I/2$ is exactly $T$. For every feasible $W'$ the segment from $I/2$ to $W'$ is feasible, hence
$$
 \operatorname{tr}[T(W'-I/2)]\ge0.
$$
Thus $I/2$ minimizes the **linear** objective with coefficient $T$. No sufficiency of first-order conditions for concave minimization is assumed.

This linear semidefinite program is strictly feasible at $V'-\epsilon I$ for small $\epsilon>0$. By semidefinite duality there are a real $K\succeq0$ for the upper constraint and a Hermitian $Z\succeq0$ for physicality such that
$$
 T+K=\Re Z,\qquad
 \operatorname{tr}[K(V'-I/2)]=0,\qquad Z(I+iJ)=0.
$$
Indeed stationarity uses the real part of $Z$ on real symmetric variations. The last identity follows from zero trace product of positive matrices. Its adjoint gives $(I+iJ)Z=0$, so $Z$ and its real part commute with $J$. Apply (4) with $H=T+K$. After subtracting the log Jacobians, for any input in this frame with moment $M'$ the result is
$$
 \sum_j w_j h(L_j R)
 \ \ge\ F(W_*)-\operatorname{tr}[K(M'-I/2)].                    \tag{9}
$$
Center the state, or the ensemble as a whole, so the average of $M'$ equals $V'$. Average (9). The penalty vanishes. For boundary $V$ use the upper constraint $V+\epsilon I$ in the optimization. The actual averaged moment is smaller, which only strengthens the lower bound since $K\succeq0$. Compactness and continuity give $b(V+\epsilon I)\to b(V)$ by taking convergent subsequences of minimizers.

For the conditional assertion take the Gaussian state of covariance $W_*$ and displace it by a centered classical Gaussian of covariance $V-W_*$. This leaves each member's entropies unchanged and gives the required average covariance. For a single mixed state one can instead use rare symmetric displacements, as in the one-mode construction of Walborn and Cerf. We next show that even the classical mixing can be removed.

### Certifying a matrix optimum

A feasible pure covariance and a multiplier $K$ satisfying the stated positivity, commutation and complementary slackness conditions already certify a global minimum. Indeed (9) then holds for every physical state, including the Gaussian ensemble at any competing covariance $W\preceq V$ displaced to have total covariance $V$. The same argument, or mixing optimal centered ensembles, shows $b$ is convex as a function of the prescribed covariance. A mixture of ensembles with covariances $V_1,V_2$ is feasible at their weighted mean and has the corresponding weighted mean of their costs.

There is also a useful structural fact about (2). It has no nonglobal local minima. For positive matrices use the midpoint
$$
 A\#B=A^{1/2}(A^{-1/2}BA^{-1/2})^{1/2}A^{1/2}.
$$
This is the largest symmetric $X$ for which the block matrix with diagonal $A,B$ and off-diagonal $X$ is positive semidefinite. Indeed $(A^{-1/2}XA^{-1/2})^2\preceq A^{-1/2}BA^{-1/2}$ by the Schur complement, so square-root monotonicity gives the upper bound, attained by the displayed midpoint. It follows that the midpoint is monotone, respects invertible congruences and satisfies
$L(A\#B)L^T\preceq (LAL^T)\#(LBL^T)$
for a full-row-rank compression. It also commutes with inversion by the defining equation $X A^{-1} X=B$ for the unique positive solution. Physicality is equivalent to $A\succeq JA^{-1}J^T/4$ by a real Schur complement, with equality for pure Gaussian covariances. Hence the midpoint preserves both physicality and the upper constraint, and preserves purity on the pure subclass. By the compression bound and the determinant of the midpoint,
$$
 F(A\#B)\le\big(F(A)+F(B)\big)/2 .
$$
If $B$ had lower cost than a local minimum $A$, repeated midpoints with $A$ would still have lower cost and tend to $A$, since the exponent on $A^{-1/2}BA^{-1/2}$ halves each time. This gives a contradiction, also on the pure subclass.

## Sharpness at exact moments using pure states

The quiet component of the state will approach the optimizing Gaussian. A small amplitude in distant packets carries the missing covariance. Overlaps make a direct superposition slightly inaccurate, which is why the next correction step is needed.

Stay in the frame of $W_*$ and put $E=V'-I/2\succeq0$. Remove the largest $J$-invariant subspace of $\ker E$, namely $\ker E\cap J\ker E$. This is a collection of vacuum modes after an orthogonal symplectic change of coordinates. We will tensor them back unchanged. The orthogonal complement is $J$-invariant and $E$ has no cross terms with the removed subspace. If $E=0$ there is nothing to prove. Otherwise on the remaining modes factor $E=YY^T$ with $r$ independent columns $y_\ell$.

Consider the map
$$
 (G,Z_1)\longmapsto G+Z_1 Z_1^T
$$
for pure Gaussian covariances $G$ near $I/2$ and real matrices $Z_1$ near $Y$. Its derivative at $(I/2,Y)$ is onto the real symmetric matrices. To see this, the pure covariance variations include every real symmetric $D$ with $DJ+JD=0$, using $G=\exp(2sD)/2$. A symmetric matrix $B$ orthogonal to every such variation commutes with $J$, by the two eigenspaces of $D\mapsto J^T D J$. Orthogonality to all variations of $Z_1$ also gives $BY=0$. Then the range of $B$ is a $J$-invariant subspace in $\ker E$, so $B=0$. We can consequently restrict the parameters to a local slice of the same dimension as the output on which the derivative is invertible.

For columns $z_\ell$ of $Z_1$ let $g_G$ be the centered even pure Gaussian of covariance $G$ and $D(u)$ the Weyl displacement shifting the mean by $u$. For $0<s<1$ normalize the vector
$$
 \sqrt{1-s}\,g_G+
 \sqrt{\frac{s}{2r}}\sum_{\ell=1}^r
 \big[D(\sqrt{r/s}\,z_\ell)+D(-\sqrt{r/s}\,z_\ell)\big]g_G .
                                                               \tag{10}
$$
It is even and hence centered. Ignoring cross terms gives norm squared one and moment matrix $G+Z_1 Z_1^T$. Locally all distinct packet centers, including zero, are separated by at least $c/\sqrt s$ for some $c>0$, by column independence. Each cross term in the norm and second moments, including its first parameter derivatives, is bounded uniformly by $C s^{-N}e^{-c'/s}$ for suitable $C,N,c'>0$. Indeed the Weyl overlap of two translates is a phase times
$\exp[-(u-v)^TJ G J^T(u-v)/2]$.
Inserting one or two quadratures differentiates this Gaussian characteristic function and adds at most polynomial factors. Differentiating packet centers or the local Gaussian parameters has the same effect. The bound also applies to the cross-term derivatives in $s$ after increasing $N$.

Thus the exact covariance map of the normalized vectors extends in $C^1$ to $s=0$ with the displayed limiting map, using the limiting map also for negative $s$. By the implicit function theorem on the chosen slice we can take $(G_s,Z_{1,s})\to(I/2,Y)$ giving covariance **exactly** $V'$ on the retained modes for every sufficiently small $s>0$.

The vectors converge in norm to vacuum. Restore the other modes and apply the fixed symplectic transformation back. The limiting state has covariance $W_*$ and each approximant has covariance $V$. For each readout the laws converge in total variation with bounded second moments. This implies upper semicontinuity of differential entropy. In detail use a reference density proportional to $\exp(-|x|)$. The first absolute moments converge by uniform integrability and relative entropy is lower semicontinuous. Hence the upper limit of the weighted sum is at most $F(W_*)$. Together with (9) this proves (3).

## When is there an actual minimum?

There is an exact criterion even for partial readouts. Write
$$
 V=S_0\,\operatorname{diag}(\nu_1,\ldots,\nu_n,\nu_1,\ldots,\nu_n)\,S_0^T
$$
in Williamson form. We call the coordinate pairs with $\nu_i>1/2$ mixed modes. The following are equivalent.

* Some state of covariance $V$ attains (3).
* $b(V)=F(V)$.
* For every $j$, both columns of $L_jS_0$ belonging to each mixed mode vanish.

In that case **every** state of covariance $V$ attains the bound. If any one readout has $n$ rows, this happens only at pure Gaussian covariances. Indeed a commuting list on $r$ modes has at most $r$ independent rows.

The second condition implies the third by comparing $V$ with $S_0 S_0^T/2$ in (2). A nonzero positive addition to a positive definite readout covariance strictly increases its determinant. For the converse, in the Williamson frame the modes of variance $1/2$ have zero expected occupation in every state of covariance $V$ after centering. They factor as vacuum. If the third condition holds, these modes alone determine all readouts, proving attainment. It remains to show the first condition implies the second.

### Keeping the discarded terms

For the polynomial interpolation at a given $z,t$, let $\nu$ be the probability on all real $x$ with density $|\phi|^2/m$ relative to $N(0,tI)$. For an observed coordinate $i$ set $u_i=\partial_{x_i}\phi/\phi$ where $\phi\ne0$. A nonzero polynomial vanishes only on a Gaussian null set, and the heat operator is invertible on each polynomial degree cutoff. In (8) the Cauchy–Schwarz step on the positive term loses
$m\,\mathbb E_\nu\operatorname{Var}_\nu(u_i\mid x_o)$
in this coordinate, with complex variance defined by the squared absolute deviation. The imaginary term loses
$2m\,\operatorname{Var}_\nu(\mathbb E_\nu[\Im u_i\mid x_o])$.
It follows by total variance that the sum of the losses dominates
$$
 m\,\operatorname{Var}_\nu(\Im u_i)
 +m\,\mathbb E_\nu\operatorname{Var}_\nu(\Re u_i\mid x_o).
                                                               \tag{11}
$$
Let $A_U(f)$ be the integral of (11) summed over the observed coordinates, averaged over $z$ and integrated over just $0<t<1/4$. We may add $w_j A_U(f)$ on the left of (4) for that readout. For a spectral mixture we may add the spectral average by convexity of relative entropy.

To justify this assertion beyond polynomials, evaluation in the space of entire functions with square-summable normalized monomial coefficients satisfies $|f(z)|\le\|f\|e^{|z|^2/2}$. Write
$$
 P_{t,U}(z)=\mathbb E_\xi f(z+i\sqrt t\,U^T\xi),\qquad
 \phi(z,x)=P_{t,U}(z+U^T x)
$$
with real standard normal $\xi$. For polynomials this is precisely the terminating heat operation. The formula and its holomorphic derivatives are continuous under norm convergence of the vectors and convergence of the unitary matrices. Indeed $\|U^T(x+i\sqrt t\,\xi)\|^2=|x|^2+t|\xi|^2$. After integration, $|\phi|$ and the first two derivatives are bounded by $C\exp(|x|^2/2+C|x|)$ locally in $z$ for $0\le t\le1/4$, using Cauchy derivative estimates on a slightly larger set. The squared bound is integrable in $x$ against the indicated Gaussians. This also gives continuity of $p,m$, and locally uniform convergence of $P_{t,U}$ and its derivatives to those of $f$ as $t\downarrow0$.

Use the pair formula for variance. The first term of (11) averages the squared difference of $\Im u_i$ at independent $x,x'$ with weight $|\phi(x)\phi(x')|^2/(2m)$ against the original real Gaussians. The second does the same for $\Re u_i$ at shared $x_o$ and independent $x_c,x'_c$, with weight $|\phi(x_o,x_c)\phi(x_o,x'_c)|^2/(2p(x_o))$. Use zero for an integrand at a zero of either factor. These nonnegative integrands are lower semicontinuous. Fatou's lemma with the cutoff argument after (8) proves the strengthened (4).

### What equality forces

Suppose a state attains (3). Use the upper constraints $V+\epsilon I$ as in the proof of (9). The optimizing symplectic matrices $S_\epsilon$ stay bounded since $S_\epsilon S_\epsilon^T/2\preceq V+\epsilon I$. Take a subsequence converging to a symplectic $S$. The normalized readout matrices converge. By compactness take convergent subsequences of their unitary completions as well. Pull back each spectral vector of the centered state to these frames. It converges in norm with a suitable choice of phases, by strong continuity of the metaplectic representation on a local lift. For each positive spectral weight $\lambda$ and its transformed vector $f_\epsilon$, the strengthened (9), averaged over this decomposition, gives
$$
 0\le \lambda w_j A_{U_\epsilon}(f_\epsilon)
 \le b(V)-b(V+\epsilon I).
$$
No bound on the multipliers is needed. Thus every limiting spectral vector has $A_U(f)=0$ for every readout.

On nonzero sets $\Im u_i$ must now be constant in $x$, and $\Re u_i$ independent of $x_c$, for each fixed $z$ and $0<t<1/4$. Otherwise continuity gives an open set of pairs of positive measure in the corresponding variance formula. Differentiate at $x=0$ where $P_{t,U}(z)\ne0$, then let $t$ decrease to zero. Put $D(z)=U\nabla^2\log f(z)U^T$. We obtain
$$
 \Im D_{oo}(z)=0,\qquad D_{oc}(z)=0\qquad(f(z)\ne0).
$$
On a ball avoiding zeros the observed entries are holomorphic and real, hence constant. Integrating a local logarithm in coordinates $z=U^T y$ gives
$$
 f(U^T y)=\exp\big(y_o^T A y_o/2+b^T y_o\big) g(y_c)
$$
with $A$ real symmetric. This holds everywhere by analytic continuation. To define the entire factor $g$, fix any observed value in a local product neighborhood and divide that slice by the corresponding exponential. Gaussian square integrability forces all eigenvalues of $A$ into $(-1,1)$ by real orthogonal diagonalization. Each diagonal factor solves $(\partial_y-a y)f=b f$ with $|a|<1$, hence is Gaussian in the position representation by the elementary first-order equation. The observed joint law of each spectral vector is therefore Gaussian.

Finally the relative entropy convexity gap for each readout must be zero. In any of the above frames it is the weighted sum of relative entropies of component output laws against their mixture, unchanged by invertible rescaling of the output. In (9) it too is bounded, after weighting, by $b(V)-b(V+\epsilon I)$. All positive-weight spectral vectors consequently have identical observed laws for each readout. The mixture itself has Gaussian readout laws, and so the sum equals $F(V)$. This proves the criterion.

## The one-mode formula and a second route

A reciprocal scaling of $Q,P$ equalizes the two variances at $ab$ without changing the entropy sum. The balanced covariance has eigenvalues $\delta$ and $ab+|c|$, with the small one along a diagonal. The vacuum fits if $\delta\ge1/2$. Otherwise the pure covariance with eigenvalues $\delta$ and $1/(4\delta)$ on the same axes fits by the uncertainty determinant. For any feasible pure covariance write $d$ for its variance on that small axis and $e'$ on the other. Then $d\le\delta$, $e'\ge1/(4d)$, so the absolute position–momentum covariance is
$(e'-d)/2\ge (1/(4\delta)-\delta)/2$.
The pure determinant $1/4$ now bounds the product of the marginal variances, with equality for the proposed matrix. This gives (1).

The following alternative makes the scope of Lian's result explicit. For $\delta<1/2$ include the small-axis quadrature $K$ with weight
$$
 \lambda=2\frac{1-4\delta^2}{1+4\delta^2}
$$
and keep weight one on each balanced original quadrature. All three weights are below half their total. By Lian's weighted single-mode theorem the unconstrained minimum of the three-entropy sum is Gaussian. Among pure Gaussians at fixed $K$ variance $d\le1/2$, the smallest two-entropy sum is $\log(\pi e)+\log(d+1/(4d))$ by the same determinant calculation. For $d\ge1/2$ it is at least $\log(\pi e)$. Adding $(\lambda/2)\log(2\pi e d)$, the derivative with respect to $\log d$ on the first interval is
$$
 (4d^2-1)/(4d^2+1)+\lambda/2 .
$$
This increases through zero at $\delta$. The lower bound on the second interval is increasing and matches at $1/2$. Subtracting $\lambda h(K)\le(\lambda/2)\log(2\pi e\delta)$ proves (1)'s lower bound. This reduction uses precisely the earlier result suggested by Walborn and Cerf. The proof of (4) does not depend on it.

## Gaussian measurements and ensembles

There is a consequence for the Hypothesis of Gaussian Maximizers formulated after (19) in [Holevo, §3](https://arxiv.org/abs/2101.00423v3). Holevo's Theorem 1 establishes Gaussian optimality for the **average** input in that setting. The further question is whether the individual signal states can be chosen as displaced copies of one squeezed vacuum. Earlier results include the threshold regime and the one-mode oscillator problems for [noisy homodyning](https://arxiv.org/abs/2204.10626) and [generalized heterodyning](https://arxiv.org/abs/2206.02133). For further context see [Holevo and Filippov](https://doi.org/10.1007/s11005-023-01634-6) and [Holevo's 2024 survey](https://doi.org/10.1134/S199508022460314X). We could check only the abstract of the latter, which uses broad language about Gaussian maximizers. We give the consequence at arbitrary fixed average covariance in a finite number of modes, without claiming priority for the full range of this application.

Write a Gaussian measurement's characteristic operator as
$$
 \exp(iu^TLR)\exp(-u^T\beta u/2),\qquad
 2\beta+iLJL^T\succeq0 .
$$
Ignore fixed translations and discard deterministic redundant output directions, the common kernel of $\beta$ and $L^T$. Factor $2\beta+iLJL^T=(C+iD)(C+iD)^*$ and put $B=(C,D)$. Then $BB^T/2=\beta$ and $B J_{\rm a} B^T=-LJL^T$ with the ancillary symplectic matrix $J_{\rm a}$. This realizes the outcomes as the commuting list $LR+B R_{\rm a}$ with independent vacuum ancillas. The list has independent rows after the stated reduction.

Apply the ensemble result at covariance $V\oplus I/2$ in system and ancilla order. Every physical covariance dominated by this one has vacuum ancilla block, since that block is bounded by vacuum and is itself physical. Positivity of the difference then forces zero cross block. Thus the minimum average output entropy at given total input covariance $V$ is exactly
$$
 \min_{\substack{W+iJ/2\succeq0\\W\preceq V}}
         \tfrac12\log\det\big(2\pi e(LWL^T+\beta)\big).
$$
The output entropy **of the average state** is bounded above by the same Gaussian expression evaluated at $V$. Both bounds are simultaneous for the Gaussian ensemble constructed after (9). In particular the supremum of input-label to measurement-outcome mutual information at that covariance is
$$
 \max_{\substack{W+iJ/2\succeq0\\ W\preceq V}}
 \tfrac12\log\frac{\det(LVL^T+\beta)}{\det(LWL^T+\beta)} .
$$
This proves the ensemble assertion without a threshold restriction. One may optimize over $V$ under an average positive quadratic energy budget, with zero overall mean for a centered Hamiltonian. The claim concerns a fixed Gaussian measurement. It does not optimize over arbitrary receivers or give the capacity of an unmeasured quantum output.

## Checks and limits

The companion calculations test the derivative and matrix bounds, including incomplete readouts and complex mode rotations. They also test what happens if a covariance contribution is carried by rare, displaced packets. Finite truncations and numerical integrations are diagnostics. The interpolation, matrix support argument and moment correction above supply the general proof. Efficient computation of the matrix minimum remains open.
