## Abstract

Earlier work established monotonicity for limiting risks and risk estimates, and eventual strict improvement for the exact optimized risk with model-dependent thresholds. We prove a strict comparison of the exact finite-sample Gaussian ridge risks after a single additional observation, uniformly once the sample size exceeds the feature dimension by a universal constant. The optimized comparison requires nonzero signal and positive noise. The comparison at finite positive penalties allows any signal and positive noise. A scalar retuning rule works simultaneously for all signals and noise levels. The open interval is maximal. Its lower endpoint remains undecided. In addition, when the dimension is at most a fixed fraction below the sample size, keeping the penalty per observation fixed eventually suffices, uniformly over models and penalties. These are strict inequalities for adjacent finite sample sizes. They give a partial answer to Nakkiran, Venkat, Kakade and Ma's Conjecture 1. We do not determine the universal additive constant or resolve the conjecture near and below interpolation.

## 1. The question and the results

Suppose the rows of the training design are independent $N(0,\Sigma)$ vectors in $\mathbb R^d$, with $\Sigma$ positive definite. Responses equal the design times a fixed $\beta$ plus noise with conditional mean zero and conditional covariance $\sigma^2 I$, $\sigma>0$. At sample size $n$ minimize the **sum** of squared residuals plus $\lambda\|b\|^2$. Let

$$
 R_n(\lambda)=\mathbb E\|\Sigma^{1/2}(\widehat b-\beta)\|^2,
 \qquad R_n^*=\inf_{0\le\lambda\le\infty}R_n(\lambda).
$$

At zero take the minimum norm solution and at infinity the zero predictor. All penalties are deterministic. Adding independent test noise adds the same constant to both risks.

[Nakkiran et al., §6.2, Conjecture 1](https://arxiv.org/abs/2003.01897) ask whether $R_{n+1}^*\le R_n^*$ always holds, and prove it in the isotropic case (Theorem 1). Their question allows singular covariances. Restriction to the support of $\Sigma$ gives the model above with $d$ equal to the rank. Assume $d>0$.

**Theorem 1.** Fix $1/2<c<1$. There is an absolute $C_c$, depending only on $c$, such that for $n\ge d+C_c$, every $0<\lambda<\infty$ obeys

$$
 R_{n+1}\big((1+c/k_0)\lambda\big)<R_n(\lambda),
 \qquad
 k_0=n-1-d+\sum_{i=1}^d\frac{t_i}{k_0+t_i},
 \qquad t_i=\lambda/\sigma_i ,
 \tag{1}
$$

where $\sigma_i$ are the eigenvalues of $\Sigma$. The scalar equation has a unique positive solution. The comparison holds separately for the squared bias along each eigendirection and for the noise contribution. No fixed $c<1/2$ or $c\ge1$ works uniformly. We leave $c=1/2$ undecided.

Consequently there is a universal $C$ such that $R_{n+1}^*<R_n^*$ for $n\ge d+C$ and $\beta\ne0$. For zero signal both oracle risks vanish.

**Theorem 2.** Fix $0<\eta<1$. There is $n_\eta$ such that, whenever $n\ge n_\eta$ and $d\le(1-\eta)n$, for every $0<\lambda<\infty$,

$$
 R_{n+1}\big((1+1/n)\lambda\big)<R_n(\lambda).
 \tag{2}
$$

Again each bias coefficient and the noise coefficient separately decrease. Thus ordinary ridge with any fixed positive penalty on **average** squared loss has this property. Theorem 1 allows $d/n$ to tend to one.

The squared bias here always means the conditional squared bias averaged over the design. Even for highly unequal feature scales one schedule therefore beats the old predictor in expectation regardless of which coordinates carry the signal. Equation (1) depends on the population spectrum, while (2) requires no spectrum. Neither theorem concerns tuning on the observed sample.

### Earlier results

[Dusini and Patil, Theorems 3.1–3.2](https://arxiv.org/abs/2612.24121) prove eventual strict decrease for each fixed model and give a threshold involving both the precision spectrum and the limiting penalty divided by the smallest variance. Their conclusion includes a precise leading asymptotic gain in that regime. Their [Corollary 3.3](https://arxiv.org/pdf/2612.24121v1#page=8) also gives a linear-in-dimension threshold over families with bounded relative limiting penalty, with a quantitative gain. Here the dimension can grow to within a constant of the sample size and all population parameters can change arbitrarily between comparisons. The gain can be arbitrarily small.

[Patil and Du, Theorem 6](https://arxiv.org/abs/2305.18496) prove monotonicity of a limiting optimized risk in the aspect ratio. [Patil, Du and Tibshirani, Theorems 7–8](https://arxiv.org/abs/2404.01233) treat optimized and suboptimal regularization for risk equivalents. In particular, nonmonotonicity across all aspect ratios is consistent with (2), which stays strictly on the side with more samples than features. [Simon et al., Theorem 1](https://arxiv.org/abs/2311.14646) study a random-feature risk estimate. Their comparison is strict for one additional observation in the nondegenerate case of their estimate. [Wei, Proposition 5.4.7](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2024/Archive/EECS-2024-46.pdf#page=189) holds effective regularization fixed in comparing Sollich’s estimate. A vanishing error in estimating risk can dwarf the difference between two neighboring sample sizes.

The anonymous preprint [*When does one more observation help a well-tuned ridge regression?*, Theorems 2–6 and Proposition 7](https://doi.org/10.5281/zenodo.25243797) proves exact comparisons for a family of covariances and for sufficiently weak signals, and gives a finite derivative criterion for a comparison at the old stationary penalty. It also disproves both matrix inequalities in [Nakkiran et al.'s Conjecture 2](https://arxiv.org/pdf/2003.01897v2#page=16), their proposed sufficient condition for $d\ge n$. Dusini and Patil's Appendix A independently gives a failure of the first inequality. Our proof uses the idea of balancing a one-step difference against a tuning derivative, but integrates the derivative along an explicit change of penalty. There is no assertion that adding data at a fixed penalty on the sum of squared losses improves every coefficient.

## 2. Reduction to two derivatives

Work in a population eigenbasis, whitening the features to independent standard normal entries. The signal is now $\theta=\Sigma^{1/2}\beta$, and the penalty matrix is $T=\operatorname{diag}(t_i)$. At sample size $l$ denote the white design by $X_l$ and put

$$
 W_l=X_l^\top X_l,\qquad S_l=(W_l+T)^{-1},
 \qquad G_l=\mathbb E\operatorname{tr}S_l,\qquad
 V_l=\mathbb E\operatorname{tr}(W_l S_l^2).
$$

Write $\partial_i=\partial/\partial t_i$, $\mathcal E=\sum_i t_i\partial_i$, and $D=G_n-G_{n+1}$. Use $D_i=-\partial_iD$ and $V_{n,i}=-\partial_i V_n$. Sign changes of columns kill all off-diagonal terms in the mean squared bias. Since $\partial_iG_l=-\mathbb E(S_l^2)_{ii}$ and $V_l=(1+\mathcal E)G_l$, the exact risk is

$$
 R_l=\sigma^2 V_l-\sum_i\theta_i^2 t_i^2\partial_i G_l.
$$

We also write $R_l(T)$ for this function. Differentiation inside expectations at positive penalties uses the local uniform bound on $\|S_l\|$ and finite Gaussian moments.

For the proof take $T$ at the **new** penalty, with the old matrix $T/(1+\delta)$. Then

$$
 R_n(T/(1+\delta))-R_{n+1}(T)
 =\sum_i\theta_i^2 t_i^2 C_i+\sigma^2 U,
 \tag{3}
$$
$$
 C_i=D_i-\int_1^{1+\delta}\frac{V_{n,i}(T/\rho)}{\rho^3}\,d\rho ,
 \qquad
 U=D-\sum_i t_i\left(D_i-\int_1^{1+\delta}
          \frac{V_{n,i}(T/\rho)}{\rho^2}\,d\rho\right).
$$

Indeed $\mathcal E(t_i^2\partial_iG_n)=t_i^2\partial_i V_n$. The difference of powers in the integrals matters.

Our estimates will be uniform as
$$
 N=n-1,\qquad m=N-d\longrightarrow\infty .
$$
Here and below, uniformity means the estimates hold along **every** sequence of dimensions, positive diagonal matrices and coordinate choices in this limit. Thus uniform strict margins for all such sequences imply a universal finite threshold by contradiction. No limit of the spectrum is assumed.

## 3. A base sample of size $N$

Use $W=W_N$, $S=S_N$ and the random scalars

$$
 a=\operatorname{tr}S,\quad r=1+a,\quad b=\operatorname{tr}S^2,\quad
 h=\operatorname{tr}WS^2,\quad g=\operatorname{tr}WS^3,\quad
 k=N-\operatorname{tr}WS .
$$

Write $A,R,B,H,G,K$ for their respective expectations, so $R=1+A$, $G=\mathbb E g$. In particular $G$ differs from $G_l$ with a sample-size subscript. We have $h\le a$, $g\le b$ and $k\ge m$.

**Lemma 3 (trace estimates).** Each of these six variables divided by its expectation tends to one in every fixed finite $L^p$, as does its reciprocal. Moreover

$$
 K R\sim N,\qquad K B\sim R H,\qquad B/R^2=O(1/m),
 \qquad \frac{A-H}{R}\le \frac{\sqrt5-1}{2}+o(1).
 \tag{4}
$$

Here $\sim$ means that the ratio tends to one.

**Proof.** On the positive cone the Wishart density is proportional to $\det(W)^{(m-1)/2}\exp(-\operatorname{tr}W/2)$. The Brascamp–Lieb inequality gives

$$
 \operatorname{Var} f\le
 \frac{2}{m-1}\mathbb E\|W^{1/2}(\nabla f) W^{1/2}\|_F^2 .
 \tag{5}
$$

The inner product on symmetric matrices is the trace product. Indeed the inverse Hessian of the negative log density maps $Y$ to $2WYW/(m-1)$. Apply [Kolesnikov and Milman, Theorem 3.1(1) at infinite dimension parameter and Remark 1.3](https://arxiv.org/abs/1310.2526) on convex sublevel sets of $\operatorname{tr} W+\operatorname{tr} W^{-1}$, increasing to the positive cone. Levels strictly above the minimum have smooth boundary.

For each of the six functions $f$, the norm on the right before squaring is at most $4f$. To check this, use $dS=-S(dW)S$ and $0\preceq J=W^{1/2}SW^{1/2}\preceq I$. For $a,b$ the norms are at most $h,2g$. For $k$ use $\operatorname{tr}(J-J^2)\le d-\operatorname{tr}J\le k$. For $h$, the three terms are $W^{1/2}S^2W^{1/2}$ and its left and right products with $J$ up to signs. For $g$, use the analogous three terms with $S^3$ and the additional term $(W^{1/2}S^2W^{1/2})^2\preceq W^{1/2}S^3W^{1/2}$. The norm of a positive matrix is bounded by its trace, for either the operator or Frobenius norm.

The same estimate with factor $4|j|$ holds for $f^j$. All required positive and negative moments exist for $m$ sufficiently large at each fixed order. For instance $h,g$ are bounded below by $\operatorname{tr}W/(\|W\|+\|T\|)^j$ for $j=2,3$ respectively, and $\operatorname{tr}W$ is chi-squared. Applying (5) gives $\mathbb E f^{2j}\le(1+O_j(1/m))(\mathbb E f^j)^2$. Iterate for positive and negative dyadic orders. The normalized variances tend to zero, and Cauchy–Schwarz applied to $f$ and $1/f$ yields $(\mathbb E f)(\mathbb E f^{-1})=1+o(1)$. The moment bounds then imply the stated $L^p$ conclusions.

Two Gaussian integrations by parts give

$$
 \mathbb E[kr]=N+H,\qquad \mathbb E[kb]=\mathbb E[rh+2g].
 \tag{6}
$$

For each row written as a column $x$, apply $\mathbb E x^\top F(x)=\mathbb E\operatorname{div}F(x)$ to $Sx$ and $S^2x$. Their divergences are respectively

$$
 a(1-x^\top Sx)-x^\top S^2x,\qquad
 b(1-x^\top Sx)-a x^\top S^2x-2x^\top S^3x .
$$

Summing gives (6). Since $k\ge m$, $H\le A$, the first identity implies $A\le N/(m-1)$. Factoring expectations with the concentration just proved gives $KR\sim N$. Similarly $KB\sim RH$ using $G\le B$ and $K\ge m$. In particular $B/R^2=O(1/m)$.

Finally $a-h=\operatorname{tr}TS^2$ and $b-g=\operatorname{tr}TS^3$. Trace Cauchy–Schwarz gives $(a-h)^2\le(\operatorname{tr}TS)(b-g)\le kb$. Therefore if $w=(A-H)/R$, then $w^2\le H/R+o(1)\le1-w+o(1)$. This proves (4). $\square$

### One coordinate at a time

Put $p_{ji}=e_i^\top S^j e_i$. Subscript $-$ on a trace or expectation means delete column $i$ of $X_N$ and entry $i$ of $T$, keeping $N$ rows. Empty traces are zero. Put $s_0=(t_i+K_-)^{-1}$.

**Lemma 4.** Uniformly in $i$,

$$
 \begin{aligned}
 \mathbb E p_{1i}&\sim s_0,\\
 \mathbb E p_{2i}&\sim s_0^2(1+H_-),\\
 \mathbb E p_{3i}&\sim s_0^3(1+H_-)^2+s_0^2G_- .
 \end{aligned}
 \tag{7}
$$

For $1\le j\le3$, $p_{ji}/\mathbb E p_{ji}$ has bounded moments of every fixed positive order. These conclusions, on the same scales as in (7), hold when $S$ is replaced by $S_\rho=(\rho W+T)^{-1}$ for $1\le\rho\le1+o(1)$. The six trace scales in Lemma 3 are also unchanged at relative error $o(1)$ by that replacement with $\rho W$ in place of $W$.

**Proof.** Write $z$ for column $i$, $Z$ for the other columns, $L=(Z^\top Z+T_-)^{-1}$, $P=I-ZLZ^\top$, $u=LZ^\top z$, and $s=(t_i+z^\top Pz)^{-1}$. The Schur formula, moving coordinate $i$ to the front, gives

$$
 S=\operatorname{diag}(0,L)+s(1,-u)(1,-u)^\top ,
\quad p_{1i}=s,\quad p_{2i}=s^2(1+\|u\|^2),\quad
 p_{3i}=s^3(1+\|u\|^2)^2+s^2 u^\top L u.
 \tag{8}
$$

Here $(1,-u)$ denotes a column. The eigenvalues of $P$ are in $[0,1]$ and $\operatorname{tr}P=k_-\ge m$. Thus $z^\top Pz/k_-$ tends to one conditionally in $L^2$ with variance at most $2/m$. Its positive moments of each fixed order are bounded by convexity, being a weighted average of squared standard normals. For negative moments, the conditional Laplace transform of $z^\top Pz$ at $v>0$ is at most $(1+2v)^{-k_-/2}$ by concavity of $\log(1+2vt)$ on $0\le t\le1$. Integration against $v^{j-1}/\Gamma(j)$ gives the chi-squared inverse moment bound with $k_-$ degrees of freedom. Together with Lemma 3 these estimates imply $s/s_0\to1$ in every fixed $L^p$.

Conditionally on $Z$, the two quadratic forms $\|u\|^2,u^\top Lu$ have means $h_-,g_-$ and moments bounded by constants times the corresponding powers of these means. Moreover the conditional variance of $\|u\|^2$ is at most $2b_-$ since $L Z^\top Z L\preceq L$. Thus $\mathbb E(1+\|u\|^2)^2\sim(1+H_-)^2$ by (4), which gives $B_-=o((1+H_-)^2)$. Hölder's inequality now justifies replacing $s$ by $s_0$ in (8), term by term even when one term is much smaller. This proves (7) and the moment assertions.

To see uniformity in $\rho$, the absolute logarithmic derivatives of all six trace functions with respect to scaling $W$ are bounded by four. This follows from the same derivative calculation as for (5), bounding trace absolute values of the individual terms by the corresponding traces. In (8) replace $L$ by $L_\rho=(\rho Z^\top Z+T_-)^{-1}$, $P$ by $P_\rho=I-\rho ZL_\rho Z^\top$, $s$ by $(t_i+\rho z^\top P_\rho z)^{-1}$ and $u$ by $\rho L_\rho Z^\top z$. Conditional means of the two quadratic forms gain one factor $\rho$ relative to the traces for $\rho Z^\top Z$. All factors tend uniformly to one, so the proof applies. $\square$

An immediate consequence is a deterministic approximation to $K$. The deleted trace $k_-$ differs from $k$ by at most one. Indeed $I-X_N S X_N^\top=(I+X_N T^{-1}X_N^\top)^{-1}$, and adding one column decreases this contraction by a positive matrix of rank one. Hence
$$
 K=m+\sum_i t_i\mathbb E p_{1i}
    =m+(1+o(1))\sum_i \frac{t_i}{K+t_i}.
$$
Since the right side without the error decreases in $K$, $K\sim k_0(T)$. Scaling $T$ by $1+o(1)$ also changes $k_0$ by a factor $1+o(1)$ by the same comparison.

This is the standard ridge deterministic equivalent in a different normalization. In fact $u=\lambda/k_0$ obeys $N-\lambda/u=\operatorname{tr}\Sigma(\Sigma+uI)^{-1}$, the Marchenko–Pastur effective regularization equation of [Cheng and Montanari, (7)](https://arxiv.org/pdf/2210.08571v3#page=6) with average-loss penalty $\lambda/N$, or [Misiakiewicz and Saeed, (13)](https://arxiv.org/pdf/2403.08938v1#page=14) with sum penalty $\lambda$. We need control of one-step differences when $N-d$ grows arbitrarily slowly and the spectrum and penalty may vary without bounds.

## 4. Inserting one and two observations

The key is to estimate the **difference** in risk directly, with relative errors on its positive building blocks. Define

$$
 P_i=\frac{\mathbb E p_{3i}}{R},\qquad Q_i=\frac{B\,\mathbb E p_{2i}}{R^2}.
$$

Both are positive and

$$
 \sum_i t_i P_i=(B-G)/R,\qquad
 \sum_i t_i Q_i=(A-H)B/R^2.
 \tag{9}
$$

**Lemma 5.** For $\delta=O(R/n)$ set $c'=n\delta/R$. Then

$$
 \begin{aligned}
 D&\sim B/R,\\
 C_i&=2(1-c')P_i+(2c'-1)Q_i+o(P_i+Q_i),\\
 U&=B/R-\sum_i t_i\left(2(1-c')P_i+(2c'-1)Q_i\right)+o(B/R).
 \end{aligned}
 \tag{10}
$$

**Proof.** Let $Y$ consist of $p=1$ or $2$ fresh independent standard Gaussian rows, and write

$$
 M=I_p+Y S Y^\top,\quad F=Y S^2Y^\top,\quad
 u=YSe_i,\quad v=YS^2 e_i,\quad
 f_p=\mathbb E\operatorname{tr} M^{-1}F.
$$

These $u,v$ are local to the insertion calculation. By the inverse update formula $f_p=G_N-G_{N+p}$, so $D=f_2-f_1$. By symmetry among rows in the sample of size $n$, for $p=1$,

$$
 V_n/n=\mathbb E F/M^2.
$$

In fact the updated inverse times the new row transposed is $SY^\top M^{-1}$. Differentiation gives two identities,

$$
 -\partial_i f_p=
 2\mathbb E v^\top M^{-1}u-
 \mathbb E u^\top M^{-1}F M^{-1}u,
\quad
 V_{n,i}/n=2\mathbb E\!\left[vu/M^2-Fu^2/M^3\right]
 \quad(p=1\text{ in the second}).
 \tag{11}
$$

We claim $R M^{-1}\to I_p$ in every fixed finite $L^q$. First $M/R\to I_p$ in $L^2$ by (4), since conditional entry variances are at most $2b$. To control small eigenvalues, stack $X_N,Y$ into $\widetilde X$. By block inversion $M^{-1}$ is the last principal block of the orthogonally invariant matrix $(I+\widetilde X T^{-1}\widetilde X^\top)^{-1}$. This matrix has trace at most $k+p$ by inverse monotonicity on adding $Y^\top Y$ to $W$. Given its eigenvalues, a diagonal entry is a weighted sum of squares of coordinates of a uniform unit vector. Its $L^q$ norm for $q\ge1$ is bounded by a constant times the trace divided by $N+p$, by the spherical moments. Since $K R\sim N$, Lemma 3 gives bounded moments for $R\operatorname{tr}M^{-1}$. This proves the claim.

There is a pitfall in replacing $M^{-1}$ by $I_p/R$ in the mixed term of (11). A direct Cauchy–Schwarz bound on $v,u$ can lose an unbounded factor. Instead diagonalize $S$ conditionally, write $s_j$ for its eigenvalues, $y_j$ for the corresponding Gaussian columns of $Y$ and $w_j$ for coordinates of $e_i$ in this basis. For any matrix function $L$ of $M$ the mixed term inside the expectation can be replaced, by independent column sign changes, by
$$
 \sum_j w_j^2 s_j^3 y_j^\top L y_j .
 \tag{12}
$$
The sum with $L=I_p$ has conditional mean $p\,p_{3i}$ and bounded moments on that scale. Likewise $\operatorname{tr}F$ and $\|u\|^2$ have bounded conditional moments on scales $b,p_{2i}$. By Lemmas 3–4 and Hölder's inequality, replacing each $M^{-1}$ in (11) by $I_p/R$ costs $o(P_i+Q_i)$ in the first identity and $o((P_i+Q_i)/R)$ in the second. The same replacement gives $f_p\sim pB/R$.

The remaining fourth moment is exactly
$$
 \mathbb E[u^\top F u\mid S]=p\,p_{2i}b+p(p+1)p_{4i}.
$$
For distinct rows the cross moment is $p_{4i}$, and an equal row gives $p_{2i}b+2p_{4i}$. The extra term is negligible at this accuracy since $p_{4i}\le\sqrt b\,p_{3i}$ and $\sqrt B/R=o(1)$. Also $\mathbb E p_{2i} b\sim B\mathbb E p_{2i}$. Subtraction therefore gives
$$
 D_i=2P_i-Q_i+o(P_i+Q_i),\qquad
 V_{n,i}/n=2(P_i-Q_i)/R+o((P_i+Q_i)/R).
$$
For $1\le\rho\le1+\delta$ the estimates for $V_{n,i}(T/\rho)$ use the same scales by Lemma 4, since $S(T/\rho)=\rho S_\rho$ and $\delta=O(1/m)$. Substitution into (3) and summation using (9) prove (10). $\square$

## 5. The uniform retuning rule

**Proof of Theorem 1.** In (1) compute $k_0$ at the old penalty and use $\delta=c/k_0$. Since $k_0\ge m$, the final observation after Lemma 4 and $KR\sim N$ give $c'=c+o(1)$. The two leading coefficients in (10) are positive with sum one. Hence $C_i>0$ uniformly for sufficiently large $m$. For the noise coefficient use (9) and (4) to get
$$
 \frac{R}{B} U\ \ge\
 (2c-1)\left(1-\frac{\sqrt5-1}{2}\right)+o(1)>0.
$$
These bounds give (1).

For sharpness take one standard normal feature and let the old penalty $\lambda$ tend to infinity at fixed $n$. Then $k_0\to n-1$. At sample size $l$ the coefficients of signal power and noise variance are
$$
 1-2l/\lambda+O_l(\lambda^{-2}),\qquad
 l/\lambda^2+O_l(\lambda^{-3})
$$
by expanding the scalar inverse against a chi-squared variable. For fixed $c<1/2$ and sufficiently large $n$ we have $(1+c/(n-1))^2<1+1/n$, so the pure noise coefficient increases. For $c\ge1$ the factor $1+c/(n-1)>1+1/n$ makes the signal coefficient increase, dominating the noise change for fixed nonzero signal.

For $n>d+1$ the risk is continuous down to zero penalty by domination. The noise term is bounded by $\operatorname{tr}W_n^{-1}$, integrable with mean $d/(n-d-1)$, and the bias operator $S_n T$ has norm bounded by $\sqrt{\operatorname{cond}(\Sigma)}$ by conjugating to a symmetric contraction. The least-squares risk strictly decreases from $n$ to $n+1$. At infinity the limiting risk is $\|\theta\|^2$, and for $\theta\ne0$ the leading change at large finite $\lambda$ is $-2n\theta^\top\Sigma\theta/\lambda+O(\lambda^{-2})$ by the inverse expansion with finite Gaussian moments. Thus a minimizing penalty exists and is finite. Apply (1) there, or the least-squares comparison if it is zero. $\square$

## 6. Keeping the penalty per observation fixed

For (2) take $\delta=1/n$. Put
$$
 x=A/R,\qquad z=(1+H)/R,\qquad v=G/B .
$$
Here $c'=1-x$ in (10). Under $d\le(1-\eta)n$, (6) implies $R\le N/(m-1)+1$, so $x$ is bounded away from one. We consider separately subsequences where $x$ is bounded away from zero and those where $x\to0$. This suffices since any sequence of failures has a subsequence of one of those two kinds.

### 6.1. Nonvanishing $x$

Here $R$ is bounded and $A$ is bounded below. From $B\ge A^2/d$, (4) and $K\sim N/R$, we have $B$ comparable to $1/N$ and $H$ bounded below by a positive constant.

The rank-one increment $L_0=S-\operatorname{diag}(0,L)$ in (8) satisfies $\mathbb E\|L_0\|^2=O(N^{-2})$ by Lemma 4's estimates on $s,u$.

Write $L_1=S-L_0$. In $\operatorname{tr}W(S^j-L_1^j)$, telescope the difference using $L_0$. For each $F=S,L_0,L_1$, $0\preceq F\preceq S$ gives $\|W^{1/2}F\|\le\sqrt{\|F\|}$. Every term has rank at most one under the trace. Placing $W^{1/2}$ at both ends gives
$$
 |h-h_-|\le 2\|S\|^{1/2}\|L_0\|^{1/2},\qquad
 |g-g_-|\le 3\|S\|^{3/2}\|L_0\|^{1/2}.
$$
The middle term for cubes uses $\|L_0\|\le\|S\|$. Since $\mathbb E\|S\|^2\le B$, we obtain $H_-=H+o(1)$ and $G_-=G+o(B)$.

Put $q_i=K/(K+t_i)$. By (7),

$$
 \begin{aligned}
 \mathbb E p_{1i}&\sim q_i/K,\qquad
 \mathbb E p_{2i}\sim(1+H)q_i^2/K^2,\\
 \mathbb E p_{3i}&=
 (1+o(1))(1+H)^2 q_i^3/K^3
 +(G+o(B))q_i^2/K^2 .
 \end{aligned}
 \tag{13}
$$

Summing the first two and using $\sum q_i^2\ge(\sum q_i)^2/d$ gives $B\ge(1+H)A^2/d+o(1/N)$. By (4), $H\ge(1+H)x^2+o(1)$, implying $z\ge1/(1+x)+o(1)$.

The inequality $(\sum q_i^2)^2\le(\sum q_i)(\sum q_i^3)$ rearranges to
$$
 \frac{\sum(q_i^2-q_i^3)}{\sum q_i^2}
 \le \frac{\sum(q_i-q_i^2)}{\sum q_i}.
$$
Multiply (13) for $p_{3i}$ by $t_i$ and sum. The first term is at most $B(A-H)/A+o(B)$ by this inequality, using $\sum t_i\mathbb E p_{2i}=A-H$. The second term is $G(A-H)/(1+H)+o(B)$. Hence
$$
 B-G\le B(A-H)/A+G(A-H)/(1+H)+o(B),
 \qquad v\ge z\,\frac{z+x-1}{x}+o(1).
$$

Dropping the first positive term in (13) gives $P_i/Q_i\ge v/z+o(1)\ge x/(1+x)+o(1)$. Thus the leading term $2xP_i+(1-2x)Q_i$ in (10) is at least $[(1-x)/(1+x)+o(1)]Q_i$. It is bounded below by a positive constant times $P_i+Q_i$ as well, since $x$ stays away from zero and one. Finally
$$
 (R/B)U=2xv+(1-2x)z+o(1)\ge z(2z-1)+o(1)>0
$$
with a uniform margin. This proves (2) on these subsequences.

### 6.2. Vanishing $x$

Here $A\to0$. The noise term in (10) stays positive, since $2x$ and $(A-H)/R$ tend to zero. The coefficient of $P_i$ can be arbitrarily small. We need one more term in the insertion formula.

Fix $i$ and put
$$
 L=\mathbb E p_{3i},\qquad J=\mathbb E p_{4i},\qquad
 M_0=B\mathbb E p_{2i},\qquad E_0=AL+M_0 .
$$

In this subsection subscripts $\rho$ on random scalars, matrix powers or their means indicate use of $S_\rho=(\rho W+T)^{-1}$, with $1\le\rho\le1+1/n$. By (11),

$$
 \begin{aligned}
 D_i&=2L-2AL-12J-M_0+o(E_0),\\
 V_{n,i}(T/\rho)/(n\rho^3)
   &=2L_\rho-\rho(4AL+12J_\rho+2M_0)+o(E_0).
 \end{aligned}
 \tag{14}
$$

Here are details of the expansion. Put $Z_0=YSY^\top$. In the first term of (11), use $(I+Z_0)^{-1}=I-Z_0+E$ with $E$ of norm at most $\|Z_0\|^2$. The first correction uses
$$
 \mathbb E[v^\top Z_0 u\mid S]
 =p\,a p_{3i}+p(p+1)p_{4i}.
$$
This follows by pairing the four normal factors, just as for $u^\top F u$. In the second term replace $M^{-1}$ by $I$. By (12), the first remainder is $O(A^2 L)$ and the second $O(A M_0)$, since the conditional moments of $\|Z_0\|$ are bounded on scale $a$. Thus
$$
 -\partial_i f_p=2pL-2pAL-3p(p+1)J-pM_0+o(E_0).
$$
Subtracting yields the first line of (14).

For the second line, divide the scalar formula in (11) by $\rho^3$. Replace $S$ in $u,v,F,Z_0$ by $S_\rho$. The two terms become $2vu/(1+\rho Z_0)^2$ and $-2\rho F u^2/(1+\rho Z_0)^3$ inside the expectation. Use $1-2\rho Z_0$ and $1$ respectively for the inverse powers. The remainders obey the same bounds as before by Lemmas 3–4. The two fourth moments contribute $-8\rho J_\rho$ and $-4\rho J_\rho$ respectively, giving (14). In these calculations $\mathbb E a_\rho p_{3i,\rho}\sim AL$ and $\mathbb E b_\rho p_{2i,\rho}\sim M_0$, even if $A$ tends to zero arbitrarily fast.

We need the one-sided estimate $L_\rho\le L+o(E_0)$ and the estimate $J_\rho=J+o(E_0)$. For this return to the Schur variables in (8). Denote the smaller inverse there by $B_\rho^*=(\rho Z^\top Z+T_-)^{-1}$ to distinguish it from the scalar means. With derivatives in $\rho$,
$$
 -s_\rho/\rho\le s_\rho'\le0,\qquad
 (B_\rho^*)'\preceq0,\qquad
 u_\rho'=B_\rho^* Z^\top P_\rho z .
$$
The first bound follows since $(\rho P_\rho)'=P_\rho^2$. Given $Z$, the covariance of $u_\rho'$ is bounded above by $B_\rho^* Z^\top Z B_\rho^*$. Consequently the moments of $\|u_\rho'\|^2$ and $(u_\rho')^\top B_\rho^* u_\rho'$ are bounded on scales $H_-,G_-$, just as for $u_\rho$. Only differentiation of $u_\rho$ can give a positive contribution to the derivative of $p_{3i,\rho}$ in (8). Cauchy–Schwarz on the differentiated quadratic forms and Hölder on the factors give
$$
 L_\rho'\le O(s_0^3(1+H_-)H_-+s_0^2 G_-)=O(E_0).
$$
Indeed $H_-\le A$ and $G_-\le B$ by $h_-\le a_-$, $g_-\le b_-$ and the positive increment in (8).

The column $S_\rho e_i=s_\rho(1,-u_\rho)$ and its derivative both have norm with fourth moment $O((\mathbb E p_{2i})^2)$. Since $\|S_\rho'\|\le\|S_\rho\|$, differentiating $\|S_\rho^2e_i\|^2$ gives
$$
 |J_\rho'|\le 2\mathbb E\!\left[
 \|S_\rho\|^2\|S_\rho e_i\|(\|S_\rho e_i\|+\|S_\rho'e_i\|)
 \right]=O(M_0)
$$
by $\|S_\rho\|^2\le b_\rho$ and Lemma 3. Integration over length $1/n$ proves both estimates. Also $J=O(AL)$ from $p_{4i}\le a p_{3i}$.

Inserting (14) into (3), the leading $2L$ terms and both fourth moment terms cancel to the accuracy needed for a lower bound. What remains is
$$
 C_i\ge 2AL+M_0+o(E_0)>0 .
$$
This finishes the proof of Theorem 2. $\square$

## 7. Scope and replication

For any fixed excess of the sample size over the dimension as a **fraction** of sample size, (2) eventually covers every covariance and every deterministic positive penalty. Equation (1) reaches further, including arbitrarily slowly diverging **additive** excess. The arguments give no practical value of the starting sample size. They do not establish monotonicity for every $n$, address non-Gaussian counterexamples, or compare cross-validation decisions. Nor is there a uniform absolute size of the improvement. For example, at a diverging penalty both fits can approach the same zero predictor.

For a scale-free summary of (10), put $m_c=\min(2-2c,2c-1)$. The leading uniform lower margins for $C_i/(P_i+Q_i)$ and $RU/B$ are respectively $m_c$ and $(2c-1)(3-\sqrt5)/2$, each up to $o(1)$. At $c=3/4$ these are $0.5$ and about $0.191$. They refer to different normalizations. In particular neither is a percentage drop in total risk.

An additional two-dimensional quadrature check finds five reversals in 336 coefficient comparisons, all at $c=0.98$ and $n=20$ or $35$ with large penalties. Such finite failures are consistent with the theorem. Even in the one-feature limit of §5 the signal term increases at sufficiently high penalty if $c>1-1/n$. See the review for the integral and replication details.

The companion Python check uses exact ternary Gauss–Hermite cubature for the fourth moments and rational scalar counterexamples outside the tuning window. Independent matrix integrations test (3), including a deliberately wrong denominator. Paired Gaussian experiments compare coefficients directly on five spectra. The simulations illustrate the comparisons and do not establish any finite cutoff. The Lean file verifies rational forms of the moment inequality, the final scalar margin arguments and the fourth-moment cancellation. It does not formalize matrix analysis, probability or the uniform limit.
