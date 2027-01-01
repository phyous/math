## Abstract

Suppose we observe who matches whom and who stays single in markets with different population sizes. Can we learn both the value each match creates and the distribution of private tastes, without observing transfers? We answer this for separable transferable utility with finitely many types. The same surplus matrix and taste laws apply in each market. On a connected graph of possible matches with at least two edges, varying populations alone identifies every joint law of taste differences and every systematic surplus, up to shifts and a single unit of utility. The argument allows singular laws with full support and no ties. It suffices to approach markets in which one type on one side faces its potential partners on the other. For smooth models with uniform overlap and first derivative bounds we give a sharp finite version. The optimal worst-case error for the central parts of the joint distribution functions from $N$ preselected exact tables is of order $N^{-1/D}$, where $D$ is the maximum number of partner types. A linear program attains this rate without estimating derivatives. The rate is for a designed set of population tables, with no person-level sampling noise. A local change in correlated tastes proves the lower bound even though the changed preferences can feed back through the whole market.

## 1. The question and the observation model

In a market with singles, many different taste distributions can explain the same table. One can adjust the systematic value of each match to compensate. [Fahli and Galichon](https://arxiv.org/abs/2609.06277v2), §6.2.2, pp. 29–30, ask which variation across markets can disentangle these effects. Here tastes and systematic values stay fixed as the population mix changes. We use no variation in covariates that shift the surplus of a given pair.

Let $G$ be a known finite bipartite graph of types. Vertices $v$ have populations $r_v>0$, neighbor sets $N(v)$ and degrees $d_v$. Each allowed match $vw$ generates a fixed systematic surplus $\Phi_{vw}=\Phi_{wv}$. Each person of type $v$ has a vector $Z_v$ of idiosyncratic values for the different partner types relative to staying single. The law may vary arbitrarily with $v$. Coordinates within a vector can be dependent. For the qualitative results assume

* $Z_v$ has finite first moments and full support in $\mathbb R^{d_v}$,
* each coordinate and each difference of two distinct coordinates has no atoms.

For a vector of systematic utilities $u$ write
$$
G_v(u)=\mathbb E\max(0,\max_w(u_w+Z_{v,w})),\qquad P_v(u)=\nabla G_v(u).
$$
The coordinates of $P_v$ are choice probabilities and $P_{v,0}=1-\sum_w P_{v,w}$ is the probability of staying single. Write $F_v$ for the joint distribution function and $F_{v,w},A_{v,w}=F_{v,w}^{-1}$ for a marginal distribution function and its quantile function. In particular
$$
P_{v,0}(u)=F_v(-u).
\tag{1}
$$
This convention models the taste differences directly. It cannot recover the distribution of an additive common shock including the single option.

Equilibrium in the separable transferable-utility model means
$$
u_{v,w}+u_{w,v}=\Phi_{vw},\qquad
r_vP_{v,w}(u_v)=\mu_{vw}=r_wP_{w,v}(u_w).
\tag{2}
$$
We observe the masses $\mu_{vw}$ and the singles on both sides, hence also the $r_v$. Utilities and transfers are hidden. These are population tables. Multiplying every mass by a common factor has no effect on utilities.

**Theorem 1.** Suppose $G$ is connected and has at least two edges. Two models generate identical tables for every positive population vector if and only if for some $a>0$ and vectors $b_v$,
$$
\widetilde Z_v\ \stackrel{\rm law}=\ aZ_v-b_v,\qquad
\widetilde\Phi_{vw}=a\Phi_{vw}+b_{v,w}+b_{w,v}.
\tag{3}
$$
It suffices to observe any set of positive markets whose closure, allowing a common rescaling within each market, contains the following markets for every $v$ with $d_v\ge2$. Set $r_v=1$, give its neighbors arbitrary positive masses and set all other masses to zero. These limiting markets will be called stars.

One can thus center all marginal medians at zero and fix a single interquartile range to one. The result then identifies both the normalized systematic surplus and all joint taste laws. The two sides' contributions to the systematic surplus before transfers remain unspecified. Different components have separate scales. The exception of one edge matters. In that case write $U$ for one endpoint's utility and $V=\Phi-U$ for the other's. For any increasing nonlinear homeomorphism $h$ with $h(0)=0$ and bounded derivative, take $\widetilde U=h(U)$, $\widetilde V=-h(\Phi-V)$ and $\widetilde\Phi=0$. Transform each binary shock by the negative of its utility transformation at its negative. All choice probabilities stay unchanged and the transformed shocks satisfy the assumptions. Starting from continuous full-support laws, these changes can be nonaffine even after normalization.

For a complete $m$ by $n$ market the stars require at most $\max(m,n)$ population ratios at a time. Section 4 gives a second result for strictly positive markets and establishes limitations of restricted designs. Sections 5–7 quantify the information available in a finite set of markets.

### Relation to existing identification results

Using variation in the composition of a population as identifying information has a long history in matching. See [Graham, Econometric methods for the analysis of assignment problems in the presence of complementarity and social spillovers](https://doi.org/10.1016/B978-0-444-53707-2.00002-5), *Handbook of Social Economics* (2011), for background. We do not claim that source of variation. Here the target is simultaneous recovery of both systematic match values and the joint distribution of differences in private tastes with no transfer data. The limiting design can put arbitrarily small mass on some types. The finite theorem varies the design of exact tables. Its exponent is not a statistical convergence rate in the number of individuals sampled.

[Galichon and Salanié](https://arxiv.org/abs/2106.02371), Theorems 2–4, identify utilities and surplus by inversion given the taste laws. Their Appendix E.3 explains the ambiguity in one market and discusses multimarket data with parametric restrictions. [Gualdani and Sinha](https://arxiv.org/abs/1902.05610), §§4.3–4.4, study partial identification under distributional restrictions. [Galichon, Jacquet and Salakhutdinov](https://arxiv.org/abs/2511.23116v1), §§4.2–4.4, consider estimation by simulating heterogeneity and the consequences of misspecification.

A particularly close comparison is [Sinha](https://doi.org/10.22574/jmid.2026.12.009), Propositions 4.7–4.8, pp. 348–349. She identifies coefficients up to normalization by varying covariates that enter surplus indices, and the reduced form on the support of the indices. Her coefficient result does not require unbounded covariate support. Here surplus can be an unrestricted constant per edge. We use changing type proportions to recover the underlying joint laws as well. The individual-specific matching framework of Fox, Yang and Hsu, discussed by Sinha on pp. 325–326 and by Fahli and Galichon in §6.2.2, concerns another source of heterogeneity. We retain exchangeability within observed types in the sense of (2).

The one-sided identification step after the reduction to (5) has an important smooth precedent. [Allen and Rehbeck](https://doi.org/10.3982/ECTA15867), especially [Supplement §S.5](https://www.econometricsociety.org/publications/econometrica/2019/05/01/identification-additively-separable-heterogeneity/supp/ecta200024-sup-0001-Supplement.pdf), Theorem and Corollary S.5.1, use ratios of derivatives to identify option-specific utility indices with location and scale normalizations. See also [Bhattacharya](https://arxiv.org/abs/1902.11017v4), Theorem 1, for derivative ratios in multinomial choice. We use that familiar symmetry. The new steps include generating the necessary variation from two-sided population changes, working with potentially singular tastes, calibrating across the graph, and controlling the inverse from finite, noisy tables.

## 2. What a market with one active type reveals

The choice map is continuous by absence of ties. Differentiating the expected maximum is justified by bounded difference quotients. All choices including the single option have positive probability. $G_v$ is strictly convex. If utilities differ at coordinate $j$, an open set of shocks switches the maximizer between $j$ and single while every other alternative loses at both endpoints. The maximum is then strictly below the chord at every interior point of the segment on that event. Further, $P_v$ maps onto the interior of the simplex of choice shares. For an interior target $p$ the function $G_v(u)-p\cdot u$ is coercive, since $G_v(u)$ differs from $\max(0,\max u_j)$ by a bounded amount and the latter minus $p\cdot u$ is strictly positive on the unit sphere. Strict convexity gives a continuous inverse by minimization, with coercivity uniform on compact subsets of the interior.

Equation (2) has exactly one solution. Orient the edges from one side, eliminate the other endpoints' utilities by their sums and minimize $\sum_v r_v G_v(u_v)$. This is strictly convex and coercive. If an edge variable is unbounded in magnitude, one endpoint has a utility tending to $+\infty$ along a subsequence, and all terms are nonnegative. The first order conditions are (2). The same argument gives continuity in positive masses.

In a star centered at $v$, let $c_w$ be the mass of neighbor $w$. Write
$$
\theta_w(x)=F_{w,v}(x-\Phi_{vw}),\qquad T_w(t)=\Phi_{vw}+A_{w,v}(t).
$$
These are inverse functions. The neighbors now face binary choices. Dropping the subscript $v$ on the center's probabilities, the equations are
$$
P_w(u)=c_w(1-\theta_w(u_w)).
\tag{4}
$$
Every vector $t\in(0,1)^{d_v}$ can occur. Set $u_w=T_w(t_w)$ and $c_w=P_w(u)/(1-t_w)$. The resulting table reveals both $P(u)$ and $t_w=1-\mu_{vw}/c_w$. In particular it gives the graph of
$$
p_v(t)=P_v\big((\Phi_{vw}+A_{w,v}(t_w))_{w\in N(v)}\big).
\tag{5}
$$

These reduced tables are genuine limits. If all extra types together have mass at most $h$, the probability that $w$ would choose $v$ in the binary comparison can exceed its actual probability only through a match to an extra type. Thus $|P_w(u)-c_w(1-\theta_w(u_w))|\le h$. Suppose the $c_w$ are within $h$ of target masses $c_w^*$, and $u^*$ solves the target equation. At a largest positive difference $u_j-u_j^*$, the option $j$ gains against every other option including single, so $P_j(u)\ge P_j(u^*)$. Consequently
$$
\theta_j(u_j)-\theta_j(u_j^*)\le 2h/c_j.
\tag{6}
$$
At a most negative difference the reversed inequality holds with $-2h/c_j$. Continuity of the finitely many $T_j$ at the target forces $u\to u^*$. This proves the limit after normalizing $r_v=1$. The result still holds if only a subset of neighbors is active and the remaining types have small total mass. In that case the restricted choice probability at the center and the binary mass at the partner each lie between $\mu_{vw}$ and $\mu_{vw}+h$, so their difference is again at most $h$.

Suppose two models agree on the stated markets. In (5) the two center probabilities must agree pointwise. Equivalently
$$
P_v(u)=\widetilde P_v(f(u)),\qquad
f_w(x)=\widetilde T_w(\theta_w(x)).
\tag{7}
$$
The transformations here are increasing homeomorphisms, each acting on just one coordinate. The next step shows that the interactions between alternatives determine the units in which all these coordinates must be measured.

## 3. Rigidity of the choice probabilities

**Lemma 2.** Let $P,\widetilde P$ come from the random utility model of §1 with at least two alternatives besides single. If $P(u)=\widetilde P(f(u))$ for separate increasing homeomorphisms $f_j$, then $f_j(x)=ax+b_j$ for a common $a>0$.

For smooth positive densities with rapidly decreasing derivatives, the calculation is short. The two off-diagonal derivatives $\partial_k P_j$ and $\partial_j P_k$ agree and are negative, and the same is true in the second model. Differentiation of the identity gives $f_j'(u_j)=f_k'(u_k)$ wherever both are differentiable with the chain rule applicable. For general laws it is important to exclude singular changes of scale too.

Fix two coordinates $j,k$, fix all other utilities and write $x=u_j,y=u_k$. Since $\widetilde P$ is a gradient, integrating around a rectangle in the transformed coordinates gives
$$
\int_a^b (P_j(x,c)-P_j(x,d))\,df_j(x)
=\int_c^d (P_k(a,y)-P_k(b,y))\,df_k(y).
\tag{8}
$$
These are Lebesgue–Stieltjes integrals. Put
$$
D_0=Z_j-Z_k,\qquad
H=\max(0,\max_{\ell\ne j,k}(u_\ell+Z_\ell))-Z_j
$$
with just $0$ inside the maximum if the other set is empty. Switching from $j$ to $k$ as $y$ rises occurs on the line $y=x+D_0$ provided $x>H$. Switching from $k$ to $j$ has the same condition. Thus (8) says that two locally finite measures on $(x,y)$ agree on rectangles. For the first measure, draw $(D_0,H)$ and put $df_j(x)$ on that line restricted to $x>H$, then average. For the second, do the same with $df_k(y)$. Endpoint equalities cost no mass by continuity of the homeomorphisms and absence of ties.

Use coordinates $(x,z)=(x,y-x)$. Conditional on $D_0=z$ write $K_z(x)=\Pr(H<x\mid D_0=z)$. With $\nu$ the law of $D_0$, equality becomes
$$
\nu(dz)K_z(x)\,df_j(x)=\nu(dz)K_z(x)\,df_k(x+z).
$$
Testing on a countable generating family of bounded intervals in $x$ gives equality as measures in $x$ for $\nu$-almost every $z$. Fix any real $a$. For a dense set of these good $z$, $K_z(a)>0$. Indeed every open interval of differences has positive probability together with $H<a$, by full support. On $x\ge a$ one may divide out the positive weight for each such $z$. Consequently for every $b>a$
$$
f_j(b)-f_j(a)=f_k(b+z)-f_k(a+z).
$$
Continuity extends this to every $z$. Increments depend only on length and are the same for both functions. Additivity and continuity of the increments prove the lemma.

Apply the lemma at each vertex $v$ of degree at least two. Equation (1) then shows $\widetilde Z_v\stackrel{\rm law}=a_v Z_v-b_v$. By the definition of $f_w$,
$$
\widetilde\Phi_{vw}+\widetilde A_{w,v}(t)
=a_v(\Phi_{vw}+A_{w,v}(t))+b_{v,w}.
\tag{9}
$$
For two neighboring vertices of degree at least two, comparing the quantile increments with the recovered laws gives $a_v=a_w$. These vertices form a connected subgraph, since every internal vertex on a simple path has degree at least two. For a neighbor of degree one (9) determines its entire one-dimensional law up to translation with that same scale. Every edge has a higher-degree endpoint. Substituting back gives (3). The converse follows by taking $\widetilde u_v=a u_v+b_v$ in (2). This completes Theorem 1.

## 4. Information in strictly positive markets

### Interior compatibility

Here is an alternative to taking limits, useful when only projections of the data are available. For each edge $vw$ retain the set of pairs of conditional choice vectors at $v$ and $w$ across all positive markets. We can discard the populations and the labels linking one edge's observations to another's.

**Proposition 3.** For each edge this set is exactly
$$
\{(p,q)\ \text{interior}:
(P_v^{-1}(p))_w+(P_w^{-1}(q))_v=\Phi_{vw}\}.
\tag{10}
$$
The collection of these sets determines the model up to (3).

Necessity follows from (2). For sufficiency set $\mu_{vw}=1$, $r_v=1/p_w$, $r_w=1/q_v$ and fix the desired utilities at $v,w$. This also fixes the utilities at the other ends of every edge touching them. Each remaining vertex $i$ adjacent to one of the two has exactly one such fixed option $j(i)$ by bipartiteness. Its match mass on this edge must be a prescribed $B_i>0$ given by the desired vector at the fixed endpoint.

Assign arbitrary mass one to remaining vertices with no prescribed edge. For provisional masses $r_i\in[B_i,M]$ at those with a prescription, solve on the remaining free edges by the strictly convex minimization of §2 with the fixed options present. This gives continuous positive choice shares. Apply Brouwer's theorem to the update
$$
r_i\longmapsto\min\{M,B_i/P_{i,j(i)}(u_i)\}.
$$
If there are no prescriptions there is nothing to update. Otherwise take $M$ large. A fixed point at the cap would have some $r_i=M$ with $P_{i,j(i)}\le B_i/M$. If this happened along an unbounded sequence of caps, fix the same $i$ by subselection. Its largest free utility must tend to infinity, or full support would keep the fixed option's share positive along a subsequence. Select a fixed maximizing free option $k$ along a further subsequence. Its share is bounded below by a positive constant, since there is positive probability of a favorable shock gap against all other alternatives. Yet the systematic utility at the other end of $ik$ tends to minus infinity. Its probability of choosing $i$ goes to zero and its mass is at most $M$. This contradicts clearing on $ik$. For sufficiently large $M$ all prescriptions therefore clear, proving (10).

If a second model has the same sets, hold the utility of $w$ for $v$ fixed and vary the other coordinates at $v$ freely in (10). The transformed utility $(\widetilde P_v^{-1}(P_v(u)))_w$ can depend only on $u_w$. This holds for every coordinate. Each coordinate function is continuous and onto, and strictly increasing by the strictly increasing own choice share with the others fixed. Apply Lemma 2. For an edge to a degree-one vertex the sum in (10) forces the affine transformation at the other end as well. The same sum equates all incident slopes, giving (3).

### Missing utility regions

Every market reveals a choice vector in the open simplex at each type. In a smooth nonparametric class, if these vectors are not dense at even one vertex of degree at least two, its full joint law is not identified. To see this, take a model with strictly positive smooth densities. The homeomorphism from §2 gives an open ball of utility vectors missed by that vertex. Take a nonzero smooth function $\psi$ supported compactly inside the ball. With $d$ the degree and $\partial_{\bf 1}=\sum_{j=1}^d\partial_j$, define a signed density
$$
g(z)=\partial_1\cdots\partial_d\big[\partial_{\bf 1}\psi(-z)\big].
\tag{11}
$$
Here and below the bracket means evaluate the directional derivative of $\psi$ at $-z$, then differentiate the resulting function of $z$. Its cumulative integral is $\partial_{\bf 1}\psi(-z)$ and all proper marginal densities vanish. By the tail integral formula its contribution to expected maximum is
$$
-\int_0^\infty \partial_{\bf 1}\psi(u-t{\bf 1})\,dt=-\psi(u).
$$
A small nonzero multiple can be added while retaining a positive density. All observed gradients stay unchanged and so do the equilibrium tables. The laws differ despite preserving every one-dimensional marginal. This is a necessary support test based on observable choice shares.

Even the normalized surplus can fail to be identified on any relatively compact set of strictly positive population proportions. To verify this, start with centered smooth positive laws, choose a vertex $v$ of degree at least two and normalize the scale using an opposite vertex. Raise one incident surplus by a small $b>0$ and subtract $b$ from $Z_{v,j}$ on that edge. The resulting utilities in the observed markets simply rise by $b$ at this coordinate. They are uniformly bounded by continuity. To restore median zero, move $F_{v,j}(b)-1/2$ units of probability from $Z_{v,j}\in(-1,-1/2)$ to $(1/2,1)$ in the shifted law. Use two smooth product bumps of unit mass, identical in every other coordinate, supported where one other option always wins at every observed utility vector. Such boxes exist by boundedness. Positivity persists for small $b$ since the shifted density is bounded below on these fixed compact supports. All observed choices and all other marginal laws are unchanged. The restored law now satisfies the original normalization with a different surplus.

### Analytic continuation and its boundary

If every choice map is real analytic with positive definite Jacobian, even a convergent sequence of positive population vectors can suffice. The stationary equations of §2 have a positive definite Hessian in the edge utilities, so all tables are analytic in positive populations. Fix the mass of one vertex at one. For the others take
$$
r_\ell(k)=a_\ell+p_\ell^{-k},\qquad k=1,2,\ldots,
$$
where $a_\ell>0$ and the $p_\ell$ are distinct primes. An analytic difference of tables vanishing there must vanish near $a$. In its Taylor series different multi-indices $\alpha$ yield distinct integers $\prod p_\ell^{\alpha_\ell}$ by unique factorization. If a nonzero coefficient remains, the smallest corresponding integer gives a nonzero leading term as $k\to\infty$, by absolute convergence at one sufficiently large $k$. Continuation to the connected positive domain and Theorem 1 conclude the argument.

No finite number of tables has that property, even in this analytic class. At a vertex of degree $d\ge2$ with a product centered Gaussian density, multiply the density by
$$
1+\delta\sum_{\ell=1}^{Nd+1} c_\ell\sin(\ell z_1)\prod_{j=2}^d\sin(z_j).
$$
All proper marginals stay fixed. At $N$ observed utility vectors, the $Nd$ linear conditions on the perturbations of the choice shares admit a nonzero vector $c$. The functions are independent, and sufficiently small nonzero $\delta$ ensures positivity. The choice probabilities remain analytic by integrating the translated density over fixed choice cones, with Gaussian domination on compact sets of complex shifts. The Jacobian remains positive definite because each option has positive density of first-place ties with single, while all pairwise substitution terms are nonnegative in the Hessian quadratic form. The formula for these terms appears in §6. The perturbed model reproduces the prescribed tables.

## 5. A finite design and its optimal accuracy

The infinite-data conclusion does not by itself give useful accuracy on finite markets. Even in compact analytic families continuation can be ill conditioned. We give a different finite guarantee based on markets near the stars. Write $D=\max_v d_v\ge2$ and fix $v_*$ with degree $D$ and $w_*\in N(v_*)$. Normalize all medians to zero and the interquartile range of $Z_{w_*,v_*}$ to one. Put
$$
I=[1/8,7/8],\qquad J=[1/16,15/16],\qquad b=1/8.
$$

Consider a class $\mathcal C_L$ with $L\ge8$. Each law has a strictly positive smooth density, rapidly decreasing with all derivatives. The following bounds are uniform. There is no uniform bound on the joint densities or on higher derivatives.

1. $|\Phi_{vw}|\le L$, each quantile derivative on $J$ is between $1/L$ and $L$, and each choice probability including single is $L$-Lipschitz in the supremum norm.
2. For every oriented edge $vw$, both $A_{w,v}(I)$ and $\Phi_{vw}+A_{w,v}(I)$ contain $[-b,b]$. For $t=3/8,5/8$,
   $$
   s_{vw}(t)=F_{v,w}(-\Phi_{vw}-A_{w,v}(t))\in I.
   \tag{12}
   $$
3. For every vertex $v$ of degree at least two, all the match shares in (5) on $I^{d_v}$ are at least $1/L$. For every pair of distinct options $j,k$ at $v$,
   $$
   -\partial_{u_k}P_{v,j}(u)\ge1/L
   \tag{13}
   $$
   on the two-dimensional slice of (5) with $t_j,t_k\in I$ and all other quantile levels $1/2$.

These conditions put lower bounds on support and substitution in the range used for calibration. For each fixed graph they hold strictly for sufficiently large $L$ at zero surplus and independent centered Gaussian coordinates scaled to unit interquartile range. The lower bound below uses a family of smooth perturbations of this example.

In each of $N$ markets the design specifies positive masses of total one. Entries of the matched and single tables can be in error by at most $\epsilon$ in absolute value. The populations themselves are known exactly. Measure loss by the larger of maximum absolute surplus error and
$$
\max_v\ \sup_{z\in[-b,b]^{d_v}}|\widehat F_v(z)-F_v(z)|.
$$
Take the worst case over $\mathcal C_L$ and all allowed errors. Let $R_N(\epsilon)$ be the infimum of this worst case over deterministic designs fixed before seeing any data and all recovery rules.

**Theorem 4.** For every fixed connected graph as above, for all sufficiently large fixed $L$, there are positive constants depending only on $G,L$ such that for $N\ge1$ and $0\le\epsilon\le1$,
$$
c(N^{-1/D}+\epsilon)\le R_N(\epsilon)\le C(N^{-1/D}+\epsilon).
\tag{14}
$$
The lower bound already holds for the joint distribution part alone. The upper bound holds whenever the stated conditions hold. Its design uses strictly positive populations. We first prove a bound on the diameter of the set of compatible models, then give a linear programming estimator with the same order of error.

### Reduction to uniformly accurate probabilities

Fix a mesh $h>0$ small. Temporarily use units with the center population equal to one. For each center of degree at least two, grid its neighbors' masses in $[1/L,8]$ with spacing at most $h$, independently. Give all other types together positive mass at most $h$ if any are left. Also grid the same interval for each individual edge with one endpoint of mass one and all types besides the two endpoints sharing at most $h$. Use both orientations. Normalize each population vector to total one for observation. This takes at most $C_0h^{-D}$ markets and the change of units costs at most $1+8D+h$ in entry errors.

Compare two models agreeing on each measured entry to within $\epsilon$ of the same reported data, so differences in units of the center are at most $e=2(1+8D+h)\epsilon$. We claim
$$
\|p_v-\widetilde p_v\|_\infty\le C_1(h+e)\quad\text{on }I^{d_v},
\qquad
|s_{vw}(t)-\widetilde s_{vw}(t)|\le C_1(h+e)
\quad(t=3/8,5/8).
\tag{15}
$$
For the star, fix a target $t$. Its ideal masses $c_w^*=p_{v,w}(t)/(1-t_w)$ belong to the grid range. For a single edge the corresponding center probability is $1-s_{vw}(t)$, also in the required range by (12). Use a grid point within $h$ in each mass. At the extreme coordinates in (6) the quantile-level errors are at most $2Lh$. These coordinates therefore give utility errors at most $2L^2 h$ for small $h$, since $J$ contains a neighborhood of $I$. They bound the errors of all active utilities. The actual observed match entries differ from the target probabilities by at most $(1+2L^3)h$, including the effect of inactive alternatives. The same Lipschitz bound holds for restricted menus by sending the inactive utilities to minus infinity.

In the second model the actual level $\widetilde\theta_w(\widetilde u_w)$ differs from $1-\widetilde\mu_{vw}/c_w$ by at most $Lh$. The latter differs from $t_w$ by at most $L(e+(2+2L^3)h)$, using the common grid masses. Thus the second model's actual utilities are within $O_L(e+h)$ of its own target at the original $t$, using the quantile derivative bound on $J$. Its target shares are accordingly within $O_L(e+h)$ of its actual entries. This proves (15) for small $e+h$ and boundedness covers larger errors. The target masses in this argument depend on the first model. The grid was chosen without knowing them.

## 6. An estimate that avoids differentiating the observations

Write $\eta$ for the right side in (15). We show how to propagate it to the laws. The critical step is to control quantile increments with error proportional to $\eta$. Differencing noisy observations to estimate their derivatives would lose this linear dependence.

Fix a center and a pair $j,k$ in (13). Work in the first model's utility coordinates $x=T_j(t_j), y=T_k(t_k)$ on $X=T_j(I),Y=T_k(I)$, with the other levels fixed to $1/2$. Write
$$
K(x,y)=-\partial_y P_j(x,y)=-\partial_x P_k(x,y).
$$
For density $f$ this equals
$$
\int_0^\infty\int_{z_\ell\le t-u_\ell,\ \ell\ne j,k}
 f(z_j=t-x,z_k=t-y,z_{-\{j,k\}})\,dz_{-\{j,k\}}\,dt.
\tag{16}
$$
Indeed condition on the winning score $t$ of option $j$ and differentiate its competitor's upper cutoff. This is the density of a tie for first place. The analogous portion of the own derivative from competing with single is the strictly positive density of a tie at zero against single. Equivalently the latter is the derivative of $P_j$ along the all-ones direction. Thus the Hessian quadratic form is the sum of the pairwise tie weights times squared differences and the single tie weights times squared coordinates.

Two facts will be used repeatedly. Increasing both $x$ and $y$ by the same amount weakly increases $K$, by a change of variable in (16). Also integrating $K$ in either coordinate gives at most one by the probability interpretation. With
$$
r(x)=\int_Y K(x,y)dy,\qquad c(y)=\int_X K(x,y)dx,\qquad \kappa=1/L,
$$
we have
$$
\partial_x K+\partial_y K\ge0,\qquad \kappa |Y|\le r\le1,\qquad \kappa |X|\le c\le1 .
\tag{17}
$$

Let $\lambda_j(x)=(\widetilde T_j\circ T_j^{-1})'(x)$ and similarly for $k$. Integrating the second model's gradient around any rectangle in transformed coordinates as in (8), then replacing its shares by the first model's shares, gives
$$
\left|\int_A\int_B K(x,y)(\lambda_j(x)-\lambda_k(y))\,dy\,dx\right|
\le 4L\eta
\tag{18}
$$
for all intervals $A\subset X, B\subset Y$. Indeed the four side lengths sum to at most $4L$ in the transformed coordinates. The fixed coordinates on the two sides of the comparison agree in quantile levels, which is exactly what (15) uses.

### Alternating weighted averages

We give details of a uniform estimate for (18). In particular its constant does not involve a derivative bound for $K$. Define
$$
(Sf)(y)=\frac{1}{c(y)}\int_X K(x,y)f(x)\,dx
$$
and let $T$ be the reverse average with denominator $r(x)$. A function centered under $r(x)dx$ maps to a function centered under $c(y)dy$. The oscillation decreases by a factor at most $1-\kappa |X|$ under $S$, since every averaging law contains the common measure $\kappa\,dx$. The reverse average has the interchanged bound.

For a smooth test function write $V_r(f)=\int_X r|f'|$. The second estimate is
$$
V_c(Sf)\le (1-\kappa |Y|)V_r(f)+8\|f\|_\infty .
\tag{19}
$$
To prove it, put $H=\partial_x K+\partial_y K$. Its integral on the rectangle is at most two by (17) and the boundary formula. Writing $X=[a,b']$ and differentiating the numerator of $Sf$ gives
$$
\int_X H f\,dx
-\big[(K-\kappa)f\big]_{a}^{b'}
+\int_X(K-\kappa)f'\,dx .
$$
The first two terms have combined $L^1(dy)$ norm at most $4\|f\|_\infty$. The last contributes at most $\int_X(r-\kappa |Y|)|f'|\le(1-\kappa |Y|)V_r(f)$. Taking $f=1$ also gives $\int_Y|c'|\le4$. Differentiating the denominator therefore costs at most another $4\|f\|_\infty$. This proves (19), and the reverse estimate follows by interchanging coordinates.

Take $B=Y$ in (18) and use the fundamental theorem of calculus on a test function, expressing it as its value at the left endpoint plus an integral of interval indicators. Then
$$
\left|\int_X f r\lambda_j-\int_Y (Sf)c\lambda_k\right|
\le 4L\eta\left(\|f\|_\infty+\int_X |f'|\right).
\tag{20}
$$
Start with a centered $f$ and apply $S,T$ alternately. The lengths $|X|,|Y|$ are at least $3/(4L)$, so all oscillations decay at least geometrically with factor $q=1-3/(4L^2)$. Centering bounds the suprema by the oscillations. By (19) the sum of the weighted variations is at most
$$
\frac{V_r(f)}{1-q}+\frac{8\,\operatorname{osc}(f)}{(1-q)^2}.
$$
Unweighted variations cost at most another factor $1/(1-q)$ by (17). Summing (20) and its reverse telescopes. The terminal integral goes to zero because $\int_X r\lambda_j,\int_Y c\lambda_k\le L$. Hence
$$
\left|\int_X f r\lambda_j\right|\le C_L\eta(\operatorname{osc}(f)+V_r(f)).
\tag{21}
$$

Apply (21) to smooth approximations to
$$
f(x)=\frac{{\bf 1}_A(x)}{r(x)}-\frac{|A|}{\int_X r}.
$$
For clarity, approximate the indicator by smooth functions between zero and one of variation at most two, and center each approximation after division by $r$. The variations and suprema remain bounded in terms of $L$ by (17) and $\int_X|r'|\le4$. Dominated convergence gives
$$
\left|\int_A\lambda_j(x)\,dx-\alpha |A|\right|\le C_L\eta,
\qquad \alpha=\frac{\int_X r\lambda_j}{\int_X r}.
\tag{22}
$$
The analogous statement holds on $Y$ with the same $\alpha$ to this accuracy, since (18) on the whole rectangle bounds the difference of the two weighted means by $4L\eta/\iint K$.

### Calibrating all the units

At each center $v$ of degree at least two choose a reference neighbor, using $w_*$ at $v_*$. Let $a_v$ be the ratio of the two models' interquartile ranges of the neighbor's taste for $v$, second divided by first. In particular $a_{v_*}=1$. Apply (22) pairing the reference with each other neighbor. The first interquartile width is at least $1/(2L)$, so each $\alpha$ in (22) differs from $a_v$ by at most $O_L(\eta)$. Using median zero and the intervals from $1/2$ to $t$ gives
$$
|\widetilde A_{w,v}(t)-a_v A_{w,v}(t)|\le C_L\eta,\qquad t\in I.
\tag{23}
$$

For an edge between two such centers, put $s=s_{vw}(t)$. The binary identity is
$$
\Phi_{vw}+A_{w,v}(t)+A_{v,w}(s)=0.
$$
At $t=3/8,5/8$, (12), (15) and (23) imply
$$
|\widetilde\Phi_{vw}-a_w\Phi_{vw}+(a_v-a_w)A_{w,v}(t)|\le C_L\eta .
$$
Subtracting the two equations and using the quantile derivative lower bound gives $|a_v-a_w|\le C_L\eta$. Connectivity through the vertices of degree at least two gives $|a_v-1|\le C_{G,L}\eta$ everywhere on this subgraph.

For a leaf $w$ incident to $v$, we also need the surplus. The same argument proving (15) applies at the first model's
$$
t_0=F_{w,v}(-\Phi_{vw})\in I
$$
since its binary center share is $1/2$. Consequently $|\widetilde s_{vw}(t_0)-1/2|\le C_L\eta$. For small $\eta$ this lies in the range of the quantile derivative bound, meaning $\widetilde s_{vw}(t_0)\in J$. The second binary identity then gives $|\widetilde\Phi_{vw}+\widetilde A_{w,v}(t_0)|\le C_L\eta$. Together with (23) this controls the surplus at leaves as well. All constants below may depend on $G,L$.

For every vertex of degree at least two, (5) now gives the joint distribution function on the target cube to $O(\eta)$ by (1). Indeed choose $t$ such that $T(t)=-z$ in the first model. The second model's argument differs by $O(\eta)$, so Lipschitz continuity and (15) control the difference of outside shares. For a leaf its sole quantile is already controlled by (23) at its neighbor, and $A(I)$ covers the target. Its distribution function is Lipschitz by binary choice. Boundedness handles errors above any fixed small threshold. Using any compatible model and choosing $h$ of order $N^{-1/D}$ with sufficiently large constant proves the upper bound, with an arbitrary bounded rule for small $N$.

### A linear programming estimator

The proof gives a constructive alternative to searching a class of smooth laws. The following two linear programs have polynomial size in the number of markets for fixed $G,L$. We detail why the rate survives the discretization. Write $\xi=h+\epsilon$ and first take $\xi$ small.

1. **Estimate the probability tables in quantile coordinates.** Grid $I$ with mesh at most $h$ and with the levels $1/4,3/8,1/2,5/8,3/4$ included. At any desired grid vector $t$ in a star, choose the observed market whose vector $1-\widehat\mu_{vw}/c_w$ is closest to $t$ in maximum norm, using center units. Keep its reported match shares. There exists a vector within $O(\xi)$ by the target-mass argument for (15). Any chosen vector this close also has its actual quantile levels within $O(\xi)$ by the binary shortfall bound and $c_w\ge 1/L$. The resulting shares approximate (5) to $O(\xi)$. Multilinear interpolation gives a table $\widehat p_v$ with this accuracy everywhere on the cube by the derivative bounds. For edges between centers, use the same rule on the individual edge grids to estimate $s_{vw}$ at $3/8,5/8$ by one minus the reported match share, clipped to $I$.

2. **Use linear constraints for the hidden quantiles.** Introduce an unknown piecewise linear $B_{w,v}$ on this grid for each neighbor of each center $v$, representing $A_{w,v}$. Also introduce an unknown surplus $\Psi_{vw}$ for each edge. Impose the stated bounds on slopes, medians, surplus, the one reference width, and coverage of $[-b,b]$ by the specified intervals. For coverage only the endpoint inequalities are needed. Minimize the maximum absolute residual in the following linear equalities.

   * For each ordered pair of options at a center and each grid rectangle in the slice of (13), use (8) in quantile coordinates. Integrate $\widehat p_j$ along the two horizontal sides against $dB_{j,v}$ and $\widehat p_k$ along the two vertical sides against $dB_{k,v}$ with the signs of (8). Each side integral is a sum of endpoint averages times unknown increments.
   * For an edge between centers use $\Psi_{vw}+B_{w,v}(t)+B_{v,w}(\widehat s_{vw}(t))=0$ at the two calibration levels. Linear interpolation at known arguments preserves linearity.
   * For a leaf $w$, use its individual edge grid with center $v$. Pick the market where the reported center share is closest to $1/2$. Denote the resulting $1-\widehat\mu_{vw}/c_w$, clipped to $I$, by $\widehat t_0$. Use $\Psi_{vw}+B_{w,v}(\widehat t_0)=0$. To verify the rule, the target at $t_0$ above shows that the chosen share is within $O(\xi)$ of $1/2$. The restricted binary choice probability there has the same accuracy. Hence the center's utility is $O(\xi)$ by its marginal quantile bound and median normalization. The neighbor's binary distribution is Lipschitz, so $\widehat t_0=t_0+O(\xi)$.

   The interpolated true quantiles and true surpluses have residual $O(\xi)$. In the integrals, replacing a true quantile by its interpolant costs $O(h)$ by integration by parts, since their sup difference is $O(h)$ and the true integrands have bounded variation. Replacing the integrands by their estimates costs $O(\xi)$ by bounded total quantile increments. Thus every minimizer has these residual bounds. In its rectangle equations replace $\widehat p$ by the true shares with the same error bound. They now hold on arbitrary subrectangles to $O(\xi)$ by moving endpoints at most $h$, since true shares are Lipschitz and fitted slopes are bounded. In the first model's utility coordinates this is precisely (18) with error $O(\xi)$ and $\lambda_j=(B_{j,v}\circ T_j^{-1})'$ almost everywhere. Equations (19)–(23) apply without requiring fitted quantiles to be smooth. The two binary calibration constraints then give the same estimates for all scales and surpluses, since the estimated binary arguments are within $O(\xi)$ and the fitted slopes are bounded. In particular $\|B_{w,v}-A_{w,v}\|_\infty$ on $I$ and $|\Psi_{vw}-\Phi_{vw}|$ are $O(\xi)$.

3. **Return actual distribution functions.** At a center evaluate the estimated outside share $1-\sum_j\widehat p_{v,j}$ at $t$ solving $\Psi_{vw}+B_{w,v}(t_w)=-z_w$ coordinate by coordinate. For a leaf simply invert its fitted marginal quantile. By the established bounds these estimates have error $O(\xi)$ on the target cube. To enforce a joint distribution function, grid the cube with mesh at most $h$. In each dimension use bins ending at successive grid points, including the left tail up to the first point and a final right tail above the last point. Fit nonnegative masses summing to one on product bins, minimizing the largest absolute discrepancy of the implied cumulative probabilities from the estimates at grid points. The true bin probabilities achieve error $O(\xi)$, so the optimizer's cumulative errors there are $O(\xi)$ too. Place atoms at the upper endpoints in each coordinate, using any point beyond the cube for the right tail. Lipschitz continuity of the true distribution functions gives the same error order between grid points.

The first program has $O_G(h^{-1})$ unknowns and $O_G(h^{-4})$ constraints. The second uses $O_G(h^{-D})$ masses and constraints over the types. These counts exclude storage for observations and interpolation tables. We make no claim of fast dense linear algebra. The output comprises estimated surpluses and joint distributions. It need not exactly rationalize all noisy inputs, nor produce smooth laws in $\mathcal C_L$. For errors above a fixed threshold a bounded estimate suffices.


## 7. Why a finer uniform guarantee is impossible

### A local change invisible at the chosen markets

Use independent centered Gaussian coordinates of interquartile range one and zero surplus as the base model. Fix any $N$ positive designs and let $u^q$ be the base utilities at $v_*$ for market $q$. Set $d=D$ and $\rho=b/(16N^{1/d})$. There is $z\in[-b/2,b/2]^d$ at distance at least $4\rho$ in supremum norm from every $-u^q$ by comparing volumes, since $N(8\rho)^d<b^d$.

Choose a smooth probability density $h$ supported in $[-1,1]^d$ and positive in its interior. Take a smooth function $\psi$ supported inside $(-1/2,1/2)^d$ with $\partial_{\bf 1}\psi(0)=1$. For instance use the first coordinate times a smooth cutoff equal to one near zero. With $g$ from (11), both $h_\pm=h\pm\beta g$ are densities for small fixed $\beta>0$. They have identical proper marginals. Their distribution functions differ by $2\beta$ at zero and their choice probabilities can differ only for $u$ in the half-sized cube by (11).

At $v_*$ only, mix the original Gaussian law with weight $\gamma\rho$ of the law of $z+\rho Y_\pm$, where $Y_\pm$ has density $h_\pm$ and $\gamma>0$ is a sufficiently small constant independent of $N$ and the design. Temporarily allow nonzero marginal medians and leave the surplus fixed. The two mixed laws have equal choice probabilities outside $\|u+z\|_\infty<\rho$, by rescaling the utility argument to $(u+z)/\rho$.

We have to show that equilibrium feedback cannot move a design into that region. Orient the edges from the side containing $v_*$. Compare the plus equilibrium with the base one at any of the $N$ designs. Write $u'$ for the new oriented utilities and $u$ for the base ones. At an edge with largest positive change $\Delta$, its partner's share strictly decreases. The utility for this edge there fell by $\Delta$, every competitor fell by at most $\Delta$, and the single option did not move. Strictness follows by full support. At the first endpoint its old choice probability evaluated at the new utilities strictly increases. Thus the first endpoint must be $v_*$ for clearing to hold. Moreover on that edge $j$,
$$
P^0_j(u'_{v_*})-P^0_j(u_{v_*})\le\gamma\rho
$$
where $P^0$ denotes the base choices there. But $P^0_j(u_{v_*})\le P^0_j(u'_{v_*}-\Delta{\bf 1})$, since option $j$ has the same utility on the two sides and the competitors are weakly worse on the right. If $\|u'_{v_*}+z\|_\infty<\rho$, the increase is at least $c_0\min(\Delta,1)$ for a fixed $c_0>0$. This follows by integrating the positive continuous tie density against single on a fixed compact cube. The most negative change gives the corresponding bound in the other direction using $u'_{v_*}+|\Delta|{\bf 1}$. Taking $\gamma<c_0$ bounds every change by $\rho$ whenever the new utility vector enters the indicated region. That would put a base vector within $2\rho$ of $-z$, contrary to construction. Hence at every design the plus equilibrium also clears in the minus model.

The common median vector $m$ of the two mixed laws is $O(\gamma\rho)$ since the marginal Gaussian densities are positive around zero. Center them by subtracting $m$ and increase each incident surplus by $m_j$. Equation (3) shows that all tables are preserved. The normalized interquartile range at $w_*$ is untouched. The two resulting distribution functions differ by $2\beta\gamma\rho$ at $z-m$ inside the target cube.

All these models belong to a single $\mathcal C_L$ for sufficiently large fixed $L$. Here are the uniformity details. A compactly supported smooth component before rescaling has bounded marginal densities and bounded choice derivatives, by (16) and the single tie formula. Rescaling by $\rho$ costs $1/\rho$ in each bound, canceled by the mixing weight. The Gaussian part bounds marginal densities below on compact sets and the quantiles on $J$ stay within $O(\gamma\rho)$ of the base values. Thus both quantile derivative bounds hold. The choice shares change by at most the mixing weight at fixed utilities before recentering. The overlap conditions persist for sufficiently small $\gamma$ by the strict base inequalities. The Gaussian part alone gives the required positive lower bound on pairwise ties over the compact set of target utilities. No bound on second or higher derivatives is needed. This proves the first lower bound in (14).

### Observation error

Here is a useful uniform continuity bound that includes feedback. Change the law at one vertex by total variation distance $\delta$, keeping all surpluses fixed. In any positive market of total mass one, every matched mass changes by at most $2\delta$ and every single mass by at most $2D\delta$.

Orient from the changed vertex's side. Sort all edges by their changes in oriented utility. Consider an upper set of nonnegative changes, allowing any subset of edges tied at the cutoff. Under the original law at each first endpoint the probability of choosing an edge in the set weakly increases, since the options in it gained weakly more than all other options including single. On the opposite side, with unchanged laws, this probability weakly decreases. Clearing implies that the sum of the increases on the first side, measured in masses using the old laws at both utility vectors, is at most $\delta$. Indeed the actual new total on this side can differ from that evaluation by at most $\delta$. Each first endpoint's increase therefore lies in $[0,\delta]$. For a given edge of nonnegative change, take two upper sets differing only by that edge. Subtracting the two bounds at its first endpoint shows that the change in its mass evaluated under the old law is at most $\delta$ in absolute value. Lower sets of nonpositive changes give the same result for the remaining edges. Changing the law costs at most another $\delta$. Summing over incident edges proves the single bound.

At the Gaussian base add or subtract a small multiple of $\epsilon g$ from (11) at $v_*$ with the same $\psi$ as above. This preserves all proper marginals. Choose the fixed multiple small enough to keep densities positive, retain the uniform bounds and make the total variation distance at most $\epsilon/D$. The two tables then have a common midpoint within the allowed error in every market, whereas the target cumulative probabilities differ by a constant times $\epsilon$ at the origin. Combining the two separate lower bounds gives (14).

## 8. Interpretation and scope

The decisive information comes from substitution among at least two partner types. Population shifts change the tradeoff against each partner. The fact that both cross responses come from the same expected maximum restricts how the hidden utility scale can vary. For finite markets the averaging argument uses the same symmetry in integrated form. It avoids differentiating noisy tables.

For a complete two by three graph the exponent in (14) is $1/3$. The result concerns a fixed graph, with constants depending on overlap and on the graph. It does not give an adaptive-design lower bound for exact observations. It allows narrow clusters of correlated tastes. Stronger uniform smoothness restrictions could change the optimal rate. The design specifies ideal population mixtures and observes aggregate masses with deterministic error bounds. Sampling noise from finite individuals, selection of which markets appear, and computational estimation of a compatible smooth law require additional work. If the laws or surpluses themselves change across markets, the common identities used here need not hold.

## 9. Reproduction and checks

Run `python3 check.py` for the dependency-free checks. A seven-edge graph includes leaves and cycles. Its taste laws are mixtures of three logit components with shared outside-option shocks. Solving the positive-market equilibrium directly checks scale and shift invariance, and the feedback bound, on 100 market perturbations. As the total mass outside each of nine target stars falls from $10^{-2}$ to $10^{-5}$, the maximum center-share error falls from about $0.00214$ to $0.00000221$.

The script also reconstructs two hidden marginal quantile functions from a rectangular grid of ideal star probabilities by alternating discrete averages. A separate integer test verifies localization of a signed change on 2,793 utility vectors. Its cumulative sum is the difference between indicators of adjacent diagonal unit cubes. The tail integral cancels by translation except in a bounded region. Removing one cube destroys the localization.

The replay also runs the quantile linear program on a two-option slice using the option `--lp` with NumPy 2.6.0 and SciPy 1.18.1.

This test fits positive quantile increments with one interquartile normalization, adding the most violated rectangle at each step. On grids with 6, 12 and 18 intervals per axis the largest absolute quantile errors were about $0.02477$, $0.00690$ and $0.00319$. This uses an ideal star and smooth synthetic data. It illustrates the integrated equations, without testing the full worst-case rate.

A separate test with three types starts from actual finite markets. Run `uv run --python 3.12 challenge.py`. The center has a nested logit law with scale $0.54$ and nest parameter $0.78$. The two partners have Gaussian binary tastes with interquartile range one and standard deviation $0.63$, respectively. The true surpluses are $0.047$ and $-0.073$. The script solves clearing at a fixed logarithmic grid of neighbor masses and two near-binary grids. Only the masses and measured entries go into the estimator. We use rectangles anchored at the lower corner, since any other grid rectangle is a signed sum of at most four such rectangles. The second program imposes nonnegative increments on a $17$ by $17$ grid for the central joint distribution.

At 6, 12, 24 and 36 quantile intervals per axis there are 3,963, 15,123, 59,043 and 131,763 markets, respectively. With exact tables the largest absolute errors on that distribution grid are about $0.00520$, $0.00449$, $0.00297$ and $0.00178$. On the finest design the maximum surplus error is $0.00086$. We also tested bounded simulated perturbations of at most $2\cdot10^{-6}$ in each normalized match entry. The finest grid gave distribution and surplus errors below $0.002$ and $0.001$, respectively. Individual finite-grid errors need not decrease monotonically. These results concern one numerical design with selected bounds on slopes and a fixed seed.

The Lean file checks rational versions of the common-increment implication, the clearing estimate at an extreme coordinate, the finite telescoping inequality for the alternating averages and the nested cut bound. The measure arguments, existence results and asymptotic rate proof are mathematical arguments outside Lean.
