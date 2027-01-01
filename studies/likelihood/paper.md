## Abstract

Can ordinary maximum likelihood recover a finite Gaussian mixing distribution at the minimax rate when some weights tend to zero? We answer the question posed by Zhang for compact parameter boxes with separate unknown covariances. There are two thresholds. Let $l,u$ be the lower and upper eigenvalue limits. Below $u=2l$, maximum likelihood is rate optimal for every fixed finite Wasserstein order $p$. Starting at equality it loses a factor $(\log\log n)^{1/(2p)}$ exactly when $p\ge4k-2$ for the joint or mean distribution, or $p\ge2k-1$ for the covariance distribution, where $k\ge2$ is the component budget. In particular it remains optimal for $W_1$. We prove matching bounds for all global maximizers. The proof combines local bracketing on a spatial grid with a construction in which a spurious tail component displaces a genuine rare component. The same threshold separates bounded from order $\log\log n$ worst-case log likelihood gains.

## The question and result

A likelihood fit can assign a small Gaussian component to a group of unusual observations. If the number of components is capped, that choice can cost the fit a real signal elsewhere. We quantify the price in a setting where there is neither a lower bound on the mixing weights nor a separation assumption.

Fix the dimension $d\ge1$, the budget $k\ge2$, $L>0$ and $0<l<u$. Let $\mathcal G$ consist of probability laws $G$ on at most $k$ atoms $(\mu,\Sigma)$ with

$$
\mu\in[-L,L]^d,\qquad l I\preceq\Sigma\preceq u I.
$$

We observe $n$ independent draws from $f_G=\int\phi_{\mu,\Sigma}\,dG$, where $\phi$ denotes a Gaussian density. Write $\widehat G$ for any measurable global maximizer of $\ell(f)=\sum_{i=1}^n\log f(X_i)$ over this same class. Such choices exist by compactness, continuity and measurable selection on the labeled parameter space, allowing repeated atoms and zero weights.

The target $T$ is the joint law $J(G)=G$, the mean law $M(G)$ or the covariance law $C(G)$, with the original weights retained. For $M,C$ use Euclidean and Frobenius ground distances, respectively, and for $J$ use their sum. Write $W_p$ for the $p$-th root of the minimum expected $p$-th power of the ground distance over couplings. Define

$$
q_J=q_M=4k-2,\qquad q_C=2k-1,\qquad
B_n=1+\log(1+\log n).
$$

[Zhang, Theorem 1 and §10](https://arxiv.org/abs/2612.49006) determines the minimax rates by approximate moment matching and asks about uniform maximum likelihood performance, especially near vanishing weights.

**Theorem 1.** For every fixed $1\le p<\infty$ and $a\in\{1,p\}$,

$$
\sup_{G\in\mathcal G}E_G W_p(T(\widehat G),T(G))^a
\asymp
\begin{cases}
 n^{-a/(2\max(p,q_T))},&u<2l\ \text{or}\ p<q_T,\\
 (B_n/n)^{a/(2p)},&u\ge2l\ \text{and}\ p\ge q_T .
\end{cases}
\tag{1}
$$

Comparison constants may depend on the fixed model and loss parameters. The first line is the minimax benchmark throughout the box. An arbitrarily small positive mean range suffices for the second line.

For example, take two components in one dimension with variances between 1 and 2. The estimated mean law has optimal expected $W_1$ error of order $n^{-1/12}$. At $W_6$ its expected error has order $(B_n/n)^{1/12}$, although the optimal rate is still $n^{-1/12}$. The difference occurs exactly at the loss order where moving a little mass a fixed distance can be as expensive as moving all the mass a short distance.

**Theorem 2.** Write $H(f,g)=\|\sqrt f-\sqrt g\|_{L^2(dx)}$ and put $b_n=1$ if $u<2l$, $b_n=B_n$ otherwise. Then

$$
\sup_G E_G H(f_{\widehat G},f_G)^2\asymp b_n/n,\qquad
\sup_G E_G [\ell(f_{\widehat G})-\ell(f_G)]\asymp b_n.
\tag{2}
$$

In the wider boxes the likelihood gain is at least $c\log\log n$ with probability tending to one even at the single Gaussian $N(0,lI)$. For the lower bounds on the two estimation risks we use a sequence of truths, each with $k$ components.

### What the threshold means

[Chen and Li, §1](https://arxiv.org/abs/0908.3428) identify infinite Fisher information in the mixing weight when a second variance is large. Indeed $\int\phi_{\mu,v}^2/\phi_{0,1}$ diverges already at $v=2$. [Nguyen, Le, Rinaldo and Ho, Example F.11](https://arxiv.org/abs/2612.46005) derive the sharp matrix condition $\Sigma_1\prec 2\Sigma_0$ for a linear Hellinger response to a vanishing component. Their Proposition E.2 gives a finite-net likelihood procedure with Hellinger rate $\sqrt{\log n/n}$. [Kasahara and Shimotsu, §1](https://arxiv.org/abs/1902.02920) discuss the testing difficulties and study restricted or penalized procedures. The known information threshold by itself gives no sharp risk for a global likelihood fit. Here all variances stay bounded above and away from zero, and all means stay bounded. The likelihood on a fixed sample is finite. We show that a growing family of almost uncorrelated score directions fits inside this compact box, and prove a matching upper bound on how much the fit can gain.

[Manole and Ho](https://arxiv.org/abs/2006.00704) treat two location-scale components with fixed known proportions. [Hundrieser and Manole, Theorem 1.3](https://arxiv.org/abs/2610.30109) give a sharp squared Hellinger upper bound of order $(k+L^2)/n$ in compact univariate location mixtures of known unit variance, including small weights. Their work also uses local bracketing. Here the number of components is fixed and every component can vary its covariance. Even the dependence on $n$ changes. Diverging likelihood ratios also occur with unbounded locations, or with infinitely supported mixing truths in compact location models as in [Zhang and Volgushev, Theorem 2.1](https://arxiv.org/abs/2509.05610). Our lower bound uses two fitted components against one compactly located Gaussian and then extends to a finite truth with rare signals.

## Uniform upper bounds on the likelihood fit

We first prove (2) from above. Lowercase $f$ always denotes the true density and $g$ a candidate. A bracket consists of two nonnegative functions $A\le B$ containing $\sqrt g$ pointwise. Its size is $\|B-A\|_2$ with respect to Lebesgue measure.

### Local bracketing

For $0<h\le2$ and $0<\epsilon\le1$, the class with $H(g,f)\le h$ admits brackets of size $\epsilon h$ whose number $N$ satisfies

$$
\log N\le C\left[\log(2/\epsilon)+D(h)\right],\qquad
D(h)=
\begin{cases}
1,&u<2l,\\
1+\log(1+\log(2/h)),&u\ge2l .
\end{cases}
\tag{3}
$$

All constants are uniform in the truth. We give details because losing a full logarithm here would obscure the result.

**Spatial bounds.** Along a line a signed sum of at most $2k$ Gaussian densities has the form

$$
F(t)=\sum_{i=1}^{2k} c_i e^{a_i t^2+b_i t}.
$$

If $a_i,b_i$ are bounded, its value and any fixed finite list of derivatives at 0 are bounded by a constant times $\|F\|_{L^2[-1,1]}$, regardless of the $c_i$. To see this, apply $D_i=\partial_t-2a_i t-b_i$ successively in blocks of lengths $1,2,4,\ldots,2^{2k-1}$ for $i=1,\ldots,2k$. Each preceding step raises the polynomial degree of a remaining term by at most one. Its own block then kills it by ordinary differentiation. The resulting equation is monic of order $s=2^{2k}-1$ with coefficients continuous in the bounded parameters. The map from the initial jet of orders $0,\ldots,s-1$ to the solution is continuous on the compact parameter closure by linear ODE theory. On the unit jet sphere its $L^2$ norm has a positive minimum by uniqueness. The equation gives the higher derivatives as well.

On the cube of side $2w$ centered at $x$, $w=(1+\|x\|)^{-1}$, each Gaussian density is comparable to its value at $x$. In the rescaled cube the one-coordinate coefficients $a_i,b_i$ above are uniformly bounded, even holding the other coordinates anywhere in the cube. Applying the one-dimensional bound first to the coordinate to be differentiated and then to point evaluations in the other coordinates, integrating the squared inequalities, bounds the value of $g-f$ and its first derivatives multiplied by $w$ at $x$ by

$$
C w^{-d/2}\|g-f\|_{L^2(\text{cube})}
\le C w^{-d/2}h\sqrt{(g+f)(x)}.
$$

Indeed $(g-f)=(\sqrt g-\sqrt f)(\sqrt g+\sqrt f)$ and the second factor on the cube is at most $C\sqrt{(g+f)(x)}$. The logarithmic derivative of $\sqrt g+\sqrt f$ is bounded by $C/w$. Division therefore gives

$$
|F_*(x)|+w\|\nabla F_*(x)\|
\le C h w^{-d/2},\qquad F_*=\sqrt g-\sqrt f .
\tag{4}
$$

When $u<2l$ we can also show

$$
|F_*(x)|\le C h e^{-c\|x\|^2}.
\tag{5}
$$

For later use, let $G_*$ be any signed sum of at most $2k$ kernels from the box, of $L^2$ norm at most $A$. On a fixed ball $|G_*|\le C A$ by the same cube argument. Along every ray $t\theta$ its initial jet, including every partial block of the annihilating operator, is thus bounded by $C A$ via the one-dimensional bound. Inverting one first-order step from $s'$ to $t$ uses the propagator

$$
e^{a_i(t^2-(s')^2)+b_i(t-s')}
\le e^{-(t^2-(s')^2)/(2u)+C(t-s')},\qquad 0\le s'\le t .
$$

Iterating variation of constants from the zero final output gives

$$
|G_*(t\theta)|\le C A(1+t)^s e^{-t^2/(2u)+Ct}.
\tag{6}
$$

The exponential factors telescope and each integration increases the polynomial bound by one degree. For $g-f$ take $A=C h$ by boundedness of the densities. Since $f(x)\ge c\exp(-\|x\|^2/(2l)-C\|x\|)$ uniformly, division by $\sqrt f$ proves (5).

**Counting brackets.** On the complement of $[-R,R]^d$ bracket $F_*$ by the two signs of (5) in the narrow case and by $\pm C e^{-c\|x\|^2}$ otherwise, using the ordinary Gaussian envelope. We can make the outside size at most $\epsilon h/2$ with

$$
R=C\sqrt{\log(C/\epsilon)}\quad\text{or}\quad
R=C\sqrt{\log(C/(\epsilon h))},
$$

respectively. Take $R\ge1$. On the cube use a regular mesh $x=\Delta j$ with integer multi-index $j$. By (4), quantizing $F_*$ at the mesh points to step $\beta=c_d\epsilon h(1+R)^{-d/2}$ and then allowing one extra step on each side suffices if the mesh is fine enough. For example take $\Delta=c'\epsilon(1+R)^{-d-2}$, including one layer beyond the cube. Nearest mesh points then change the value by at most $\beta$. Choose $c_d$ small so that the inside size is at most $\epsilon h/2$. Add $\sqrt f$ back and clip both bracket functions below at zero.

Both the number of mesh points and, by (4), the number of levels per point are polynomial in $(1+R)/\epsilon$. It remains to count jointly realizable patterns. A level comparison is a fixed threshold comparison of $g(\Delta j)$ after adding $\sqrt f$ and squaring when the threshold is positive. On the lattice each candidate kernel, including its weight, takes the form

$$
A_i\prod_b U_{ib}^{j_b}\prod_{b\le c} V_{ibc}^{j_b j_c}
$$

for nonnegative amplitudes and positive bases. Treat them as free real variables in a fixed number depending on $k,d$. Clearing negative powers by positive monomials gives polynomial inequalities of degree polynomial in $(1+R)/\epsilon$. By the classical Warren polynomial sign bound, in the form of [Alon, Defant, Kravitz and Zhu, Theorem 2.1](https://arxiv.org/abs/2308.05208), $M$ such comparisons of degree at most $D$ in a fixed number of variables admit at most $(C M D)^C$ strict sign patterns. For weak comparisons add one common positive infinitesimal as an extra variable, choosing it separately for each realized pattern so nonzero signs remain unchanged. This still gives a polynomial count. Taking logarithms proves (3). The grid is for the observations, so its size depends on the truncation radius and relative accuracy. No mesh of width $h$ in parameter space is used.

### From brackets to log likelihood

Let $P$ integrate against $f$ and $Z(v)=\sum_i(v(X_i)-Pv)$. For nonnegative roots $U$ put $m(U)=\log((\sqrt f+U)/(2\sqrt f))$. Arithmetic and geometric means, followed by $\log z\le z-1$, give

$$
\ell(g)-\ell(f)\le4\sum_i m(\sqrt g)(X_i),\qquad
P m(\sqrt g)\le-H(g,f)^2/4.
\tag{7}
$$

We claim that with probability at least $1-Ce^{-t}$, for $t\ge1$,

$$
\sup_{H(g,f)\le h} Z(m(\sqrt g))
\le C\big[\sqrt n\,h\sqrt{D(h)+t}+D(h)+t\big].
\tag{8}
$$

Use the upper brackets of (3) at $\epsilon_j=2^{-j}$, $j\ge0$. For each $\sqrt g$ choose one covering bracket at each scale and take the running minimum of the upper endpoints, denoted $U_j$. Thus $U_j\ge\sqrt g$ and $\|U_j-\sqrt g\|_2\le h2^{-j}$. The transformed widths satisfy the same bound in $L^2(P)$ by the derivative bound $1/\sqrt f$. The number of possible paths through level $j$ is at most $\exp(C(j+1)(D(h)+j))$.

At the top level $v=m(U_0)\ge-\log2$ and $P(e^v-1)^2\le h^2$. For $0\le\lambda\le1$,

$$
P e^{\lambda(v-Pv)}\le e^{C\lambda^2 h^2}.
$$

In fact $v^2 e^{\max(v,0)}\le C(e^v-1)^2$ on this half-line and Taylor expansion gives the bound. Exponential Markov and a union bound give the right-hand side of (8) for the top level. At later levels $V_j=m(U_{j-1})-m(U_j)\ge0$ with $PV_j^2\le h^2 4^{1-j}$. We need only the lower tail of its sum. From $e^{-x}\le1-x+x^2/2$ for $x\ge0$,

$$
P e^{\lambda(PV_j-V_j)}\le e^{\lambda^2 PV_j^2/2}
\quad(\lambda\ge0).
$$

Consequently, except on an event of probability $Ce^{-t}$, all paths and levels simultaneously satisfy

$$
-Z(V_j)\le C \sqrt n\, h\,2^{-j}\sqrt{(j+1)(D(h)+j)+t}.
$$

Here one can allocate failure probability $e^{-t-j}$ to level $j$. The sum converges with the desired bound. At any finite level $J$, $Z(m(\sqrt g))\le Z(m(U_J))+nh2^{-J}$ by monotonicity and the transformed width. Letting $J$ increase proves (8) without pointwise convergence assumptions on any uncountable class.

Apply (7)–(8) on a ball of radius $h_0=A\sqrt{(b_n+t)/n}$ and shells with outer radii $h_j=2^j h_0$ up to $\sqrt2$, capping the last radius at 2. For $h_j\ge h_0$ we have $D(h_j)\le Cb_n$ whenever $h_j\le2$. On each shell $j\ge1$ use (8) with tail parameter $c n h_j^2$. Taking $c$ sufficiently small and $A$ sufficiently large makes the gain negative throughout $H\in[h_j/2,h_j]$ by (7). On the inner ball (8) gives gain at most $C_A(b_n+t)$, using radius 2 if $h_0>2$. Summing failure probabilities gives

$$
H(f_{\widehat G},f)^2\le C(b_n+t)/n,\qquad
\ell(f_{\widehat G})-\ell(f)\le C(b_n+t)
\tag{9}
$$

with probability at least $1-Ce^{-t}$. The first inequality holds for every candidate with nonnegative gain. Integration proves the upper bounds in (2).

## Why the smaller Wasserstein orders escape the penalty

We use two consequences of Zhang's inverse moment argument. Let $\Delta$ be the largest absolute difference of raw observation moments through degree $4k-2$ for $f_G,f_F$. For every such monomial, factoring the density difference into the sum and difference of square roots and applying Cauchy–Schwarz gives $\Delta\le C H(f_G,f_F)$ by uniform moment bounds. [Zhang, Theorem 2](https://arxiv.org/abs/2612.49006) implies

$$
W_{q_T}(T(G),T(F))^{q_T}\le C H(f_G,f_F).
\tag{10}
$$

We need a refinement that holds whenever the combined supports contain two atoms at a fixed positive distance apart. Under this condition (10) holds also with

$$
q'_J=q'_M=4k-4,\qquad q'_C=2k-2
\tag{11}
$$

in place of $q_T$. The constant may depend on the lower bound on this diameter.

Here are details of the refinement. Use the direction from Zhang's (5) preserving all pairwise mean and covariance differences up to fixed factors. Projection gives scalar means and variances with parameter distance $\rho=|\mu-\mu'|+|v-v'|^{1/2}$ and a nonvanishing combined diameter in this distance. Projected moments are bounded linear combinations of the original ones. Cancel common masses, matching these along the diagonal. If there are at most $2k-1$ surviving points, Zhang's signed measure Lemma 4 immediately gives a plan of $\rho^{4k-4}$ cost at most $C\Delta$ by boundedness of the box. An empty difference needs no work.

It remains to consider $2k$ surviving points. Suppose the ratio of the required cost to $\Delta$ diverges along a sequence. Pass to limits of the labeled positions, obtaining at least two clusters. For a cluster of size $m_j$ center the signed weights at one position of the cluster, subtracting both its mean and variance from all positions in that cluster. Write $B_j$ for the largest absolute coefficient through $d_j=2m_j-2$ of the centered signed sum of $e^{\mu z+vz^2/2}$, now allowing formal negative variances. Let $B=\max B_j$. By the same Lemma 4, on rescaling a cluster of original $\rho$ diameter $a_j$ to unit diameter, each coefficient of order $d_j<t\le4k-2$ is at most $C a_j^{t-d_j} B_j$ in absolute value. Indeed dilation multiplies the coefficient of order $h$ by the $h$-th power of the dilation factor. Singleton clusters after centering have no higher coefficients.

Normalize by $B$ and pass to a subsequence of low coefficients. At least one limit has absolute value one. By [Zhang, Lemma 3](https://arxiv.org/abs/2612.49006), multiplying the resulting polynomials of degrees at most $d_j$ by the exponential factors of the distinct limiting centers and adding cannot give zero through degree $4k-2$. Thus $B\le C\Delta$ along this subsequence. Within each cluster apply Lemma 4 to get a partial plan of cost and residual mass bounded by $C B_j$. Its distance power is at most $4k-4$, since $m_j\le2k-1$. Increasing the power to $4k-4$ on the bounded box costs at most a constant factor. Pair remaining positive and negative masses arbitrarily across clusters. This contradicts the divergence. Lift the plan using the preserved pairwise differences, proving (11) for all targets.

For $p\ge q_T$, (10), bounded diameter and (9) give the desired upper bound. For $p<q_T$ the same argument with monotonicity suffices when $u<2l$. For a wider box split the possibilities for the combined true and fitted supports.

* If two covariances differ by at least $l/4$ in operator norm, (11) applies. Writing $Q'=\max(p,q'_T)<q_T$, the contribution to expected $W_p^a$ is at most $C(B_n/n)^{a/(2Q')}$ by (9), which is $o(n^{-a/(2q_T)})$.
* Otherwise whiten by one fixed true covariance. All true and fitted covariance eigenvalues then lie in $[3/4,5/4]$ and all transformed means are uniformly bounded. For this deterministic narrow box, (9) applies to every candidate beating the true likelihood. A common change of variables preserves the Hellinger distance and likelihood differences. Thus the contribution is at most $C n^{-a/(2q_T)}$ by (10), even if the original maximization was over the wider box.

This proves every upper bound in (1). The minimax lower bound of [Zhang, Theorem 1](https://arxiv.org/abs/2612.49006) gives the matching first line. It remains to prove that the second line really is worse.

## A competing fit at almost twice the variance

Rescale by $\sqrt l$ so the baseline density $f_0$ is standard Gaussian and the allowed eigenvalues run from 1 to at least 2. Work in the first coordinate, keeping the others standard independent. The rescaled mean box has positive width.

Let $R_*$ be a uniform mixture of $k-1$ univariate Gaussians with distinct fixed negative means in the box and distinct variances strictly between 1 and $6/5$. In this section all reported likelihood differences depend on the first coordinate alone. For $n$ large put $L_n=\log n$, $b=\log\log n$ and

$$
\eta=\gamma\sqrt{b/n},\qquad f=(1-\eta)f_0+\eta R_*
\tag{12}
$$

with a fixed $\gamma\ge0$. In dimension greater than one take the product with standard normals in the remaining coordinates, also in the notation $R_*$. We show that with probability tending to one some two-component density $g$ in the allowed box satisfies

$$
\ell(g)-\ell(f_0)\ge b/128.
\tag{13}
$$

This will both prove a likelihood lower bound at $\gamma=0$ and displace a rare component when $\gamma$ is small and positive.

### A bank of score directions

Choose constants $0<a_0<a_1$ in the positive part of the mean interval and $A=8(1+a_1)$. Put

$$
\delta=A/\sqrt{L_n},\qquad v=2/(1+\delta).
$$

Use $M=\lfloor L_n^{1/8}\rfloor$ equally spaced means $m\in[a_0,a_1]$. Eventually $1<v<2$. With $\varphi$ denoting the one-dimensional standard normal, set

$$
r_m(x)=\frac{\phi_{m,v}(x)}{\varphi(x)}
=v^{-1/2}\exp\left(\frac{1-\delta}{4}x^2+\frac{1+\delta}{2}mx-\frac{1+\delta}{4}m^2\right),
\quad
g_m=\frac{r_m-1}{\sqrt{A_m-1}},\qquad A_m=E_0 r_m^2.
$$

Completing squares gives

$$
A_m=\frac{\exp((1+\delta)m^2/(2\delta))}{v\sqrt\delta},\qquad
\frac{E_0 r_m r_j}{\sqrt{A_m A_j}}
=\exp\left(-\frac{(1+\delta)^2(m-j)^2}{8\delta}\right).
\tag{14}
$$

Here $j$ is another mean, and $E_0$ uses the standard normal. The $g_m$ have mean zero and variance one there. Uniformly, $A_m\ge\exp(c\sqrt{L_n})$ and distinct scores have absolute correlations at most $C\exp(-c L_n^{1/4})$. Their large squared norms come from observations well inside the typical sample range, as we now verify.

Put $T=\sqrt{2L_n+10\log L_n}$ and $Y_m=g_m(X_1)\mathbf 1_{\{|X_1|\le T\}}$, writing $X_1$ here for a single first-coordinate observation. Uniformly over the means, for positive constants $c,C$,

$$
\begin{aligned}
|Y_m|&\le C\sqrt n\,e^{-c\sqrt{L_n}},\\
\sqrt n\,|E_fY_m|&\le C e^{-c\sqrt{L_n}},\\
|E_fY_mY_j-\mathbf 1_{\{m=j\}}|&\le C e^{-c L_n^{1/4}} .
\end{aligned}
\tag{15}
$$

For the first bound substitute $T$ into the exponent of $r_m$, using the choice of $A$. For the second, the probability density $r_m^2\varphi/A_m$ is normal with mean $(1+\delta)m/\delta$ and variance $1/\delta$. The cutoff is at least $c L_n^{1/4}$ of these standard deviations from the mean. The omitted $E_0 g_m^2$ is therefore at most $C e^{-c\sqrt{L_n}}$. Cauchy–Schwarz with $P_0(|X_1|>T)\le C/n$ controls the omitted first moment. Also $E_{R_*}r_m$ stays bounded because $1/4<1/(2\cdot6/5)$ in the quadratic exponent. Hence $E_{R_*}|Y_m|\le C e^{-c\sqrt{L_n}}$ and the perturbation of the scaled first moment in (12) is negligible. For the last bound, combine (14) and the omitted square estimate with $\eta\,\sup|Y_j| E_{R_*}|Y_m|$ for the contamination term. Finally all $n$ observed first coordinates lie within the cutoff with probability tending to one. The standard part uses $nP_0(|X_1|>T)=o(1)$ and the other part uses $n\eta\, n^{-5/6+o(1)}=o(1)$.

### A simultaneous lower bound

Set $z=\sqrt b/4$ and $S_m=n^{-1/2}\sum_i Y_{im}$ for the independent rows. Then with probability tending to one,

$$
\max_m S_m\ge z,\qquad \max_m n^{-1}\sum_i Y_{im}^2\le 2.
\tag{16}
$$

For the squares apply Chebyshev and a union bound using $E_fY_m^4\le C n e^{-c\sqrt{L_n}}$ from (15). We give a direct argument for the maximum to account for the moving scores.

Let $\pi_z=P(N(0,1)>z)$. For any one or two distinct coordinates the probability that all selected $S_m$ exceed $z$ equals $(1+o(1))\pi_z^j$ for $j=1,2$ selected coordinates, uniformly. To see this, center each row and replace rows one at a time by normals with identical covariance. For a three-times continuously differentiable test with third derivatives bounded by $D$, Taylor's formula through degree two cancels the first two moments. The total error is at most

$$
C D\, n^{-1/2}\big(1+\max_m E_f|Y_m|^3\big)
\le C D\,e^{-c\sqrt{L_n}}.
$$

In each coordinate sandwich the half-line indicator by smooth cutoffs with transition width $z^{-2}$, taking their product for a pair. A fixed smooth transition gives $D=O(z^6)$ and Lipschitz constant $O(z^2)$. After restoring the means, the Gaussian comparison sum can be coupled to independent standard normals with mean absolute difference $O(e^{-c L_n^{1/4}})$ by (15) and the positive covariance square root near identity. Both test errors are $o(\pi_z^2)$. The normal tail at $z\pm z^{-2}$ has ratio tending to one relative to $\pi_z$ by the Gaussian tail estimate $\pi_z\sim\varphi(z)/z$. This proves the assertion. Since $M\pi_z\to\infty$ by $z^2=b/16$ and $M\asymp e^{b/8}$, the number of exceedances has variance negligible relative to its squared mean. This proves (16).

Choose a successful mean and give its Gaussian weight $w=z/(4\sqrt{n(A_m-1)})$ beside the baseline. With the cutoff inactive, each likelihood ratio is $1+zY_{im}/(4\sqrt n)$ and the second term has absolute value below $1/2$. The inequality $\log(1+x)\ge x-x^2$ on this interval yields

$$
\ell(g)-\ell(f_0)\ge
\frac z4 S_m-\frac{z^2}{16n}\sum_iY_{im}^2
\ge z^2/8=b/128.
$$

This proves (13). The fitted weight in this construction is exponentially small in $\sqrt{\log n}$ relative to the weight scale of (12).

## Why the likelihood gain costs real mass

We now take $\gamma>0$ fixed and sufficiently small. Under (12),

$$
E_f[\ell(f)-\ell(f_0)]\le C n\eta^2,\qquad
\operatorname{Var}_f[\ell(f)-\ell(f_0)]\le C n\eta^2.
$$

The first bound uses the chi-square divergence, finite because every rare variance is below $6/5$. The second uses $x\log^2 x\le C(x-1)^2$ for $x\ge1/2$ at $x=f/f_0$. Fix $\gamma$ so the first bound is at most $b/512$. Chebyshev and (13) show that with probability tending to one,

$$
\ell(f_{\widehat G})-\ell(f)\ge b/256 .
\tag{17}
$$

For every fixed $\epsilon>0$ small enough that $2-\epsilon>6/5$, the maximum gain over candidates whose covariances all satisfy $\Sigma\preceq(2-\epsilon)I$ is bounded in probability by (9) in that narrower box. Meanwhile (9) in the full box and $H(f,f_0)=O(\eta)$ give $H(f_{\widehat G},f_0)\le C_0\eta$ with probability tending to one for some fixed $C_0$, taking $t=b$ in (9).

**Lemma.** Fix $C_0,c_0>0$. For all sufficiently small $\eta$, any mixture density $g$ with $H(g,f_0)\le C_0\eta$ and every positive component weight at least $c_0\eta$ has all its covariance eigenvalues at most $2-\epsilon$ for some fixed $\epsilon>0$.

*Proof.* Otherwise take a sequence with $\eta\downarrow0$ and maximum eigenvalue approaching or exceeding 2 in the limit. Pass to fixed component count and converging positions. Group as near those positions converging to $(0,I)$ and as far all others. Each far component has weight $O(\eta)$ by (10) against the single baseline in joint distance, because its limiting distance is positive. Let $g_F$ be the unnormalized far density. Then $\|g_F\|_2=O(\eta)$ and $\|g-f_0\|_2=O(\eta)$ by boundedness and the Hellinger bound. Thus $G_*=g-g_F-f_0$ has $L^2$ norm $O(\eta)$ and all its kernels are eventually in a fixed narrow box, say $[1,3/2]$. Equation (6) gives

$$
\int \frac{G_*^2}{\eta^2 f_0}\le C .
$$

On any fixed ball $g/f_0\to1$ uniformly by convergence of the near parameters and the far weight bound. Hence on that ball $\int (g-f_0)^2/(\eta^2 f_0)\le 9 C_0^2$ eventually, with the same bound for every radius. By subtraction the integrals of $g_F^2/(\eta^2 f_0)$ there are bounded independently of the radius. Positivity and the weight floor imply the same for the squared density of each far component divided by $f_0$, up to a constant. Pass to its limit on each ball and then increase the radius. A limiting Gaussian of largest eigenvalue at least 2 has infinite such integral, by diagonalization and even at equality by the integral of an exponential of a linear function over the whole line. This contradiction proves the lemma. $\square$

Use $c_0=1/(2(k-1))$. By (17) and the lemma, with probability tending to one no maximizing law has $k$ components of weights all at least $c_0\eta$. This is where a testing phenomenon becomes an estimation lower bound.

The truth (12) has $k$ fixed distinct positions in each of the three target spaces. Take disjoint balls about them of a fixed radius $d_0>0$ smaller than one third of every relevant separation. Each true atom has mass at least $2c_0\eta$ eventually. If every ball contained fitted mass at least $c_0\eta$, the fitted joint law would need exactly $k$ atoms and all would have weight at least $c_0\eta$. Thus for every target some ball is short by at least $c_0\eta$. For any fixed $p$,

$$
 W_p(T(\widehat G),T(G))^p\ge d_0^p c_0\eta
$$

with probability tending to one. This proves the second lower bound in (1). At $p=q_J$, (10) also gives $H(f_{\widehat G},f)\ge c\eta$, proving the remaining wide-box estimation bound in (2).

For completeness, in a narrow box a pair of single Gaussians with means differing by $c/\sqrt n$ has squared Hellinger separation of order $1/n$ and product total variation bounded away from one, by their Gaussian affinity. The two-point testing bound gives the first lower bound in (2). At the centered Gaussian with covariance $vI$ for any $v\in[l,u]$, fitting just the first mean by its sample average on the event it lies in the allowed interval gives an expected likelihood gain bounded below by a positive constant, using the true covariance. The expected gain from this restricted fit is $E[n\bar X_1^2\mathbf 1_{\{|\bar X_1|\le L\}}]/(2v)\to1/2$. This proves (2). $\square$

## Scope and replication

These are uniform rates for fixed dimension, fixed budget and fixed finite loss order. The constants need not be useful for moderate samples. The lower construction works by approaching the critical variance slowly and the score family grows only as a small power of $\log n$. It demonstrates why an arbitrarily broad asymptotic claim of optimality would fail. It does not predict how often a particular sample of practical size will exhibit a displaced signal. The analysis assumes global maximization. Local optimization and penalized likelihood are separate questions.

The result uses Zhang's moment comparison as a mathematical input. The two-sided likelihood bounds and the resulting failure of uniform optimality are the contributions here. The score calculation gives an explicit reason that compactness alone does not suffice. In an almost critical variance range, the data can support many competing explanations for a few large observations.

The accompanying program, `check.py`, checks the annihilating operators on signed, coalescing kernels, the overlap formula by an independent Gaussian integral, growth of the effective number of score directions and the logarithmic likelihood comparison. It includes controls at a fixed subcritical variance. The file `formal/Likelihood.lean` verifies finite algebraic steps of the decreasing-bracket argument, the score calculation and the likelihood gain. Neither replay proves the asymptotic empirical-process argument or Zhang's input. Run the Python file with the standard library.
