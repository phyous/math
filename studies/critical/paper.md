## Abstract

Let an unknown point lie in the Euclidean unit ball in $m$ dimensions. We may query arbitrary 1-Lipschitz functions with values in $[-1,1]$. An adversary perturbs each reply by at most $\delta$. At target Euclidean error $0<r<1$ and critical noise $\delta=r/\sqrt2$, a fixed list of queries needs $\exp(\tfrac12 m\log m+O(\log m))$ readings by Wang's Theorem 5. We prove that adaptive queries need only $2^m\operatorname{poly}(m/r)$ readings, even if only the sign of each perturbed reading is returned. A separate argument using trimmed means gives strict improvement in the exponential rate for every fixed $0<\delta<r/\sqrt2$. For vanishing noise with $m(\delta/r)^2/\log m\to\infty$, the optimal log budget drops by a factor of two. The proof finds two sufficiently heavy groups of inputs separated by more than twice the noise. It uses a Yao–Yao partition and a distribution on small sets that witness excessive reconstruction error.

## The question and the answer

A query $f$ on the closed unit ball $B^m$ is 1-Lipschitz in Euclidean distance and takes values in $[-1,1]$. Given $x\in B^m$ the reply is $f(x)+e$ with $|e|\le\delta$. In the sign version only the sign is available, allowing either sign at zero. A deterministic adaptive procedure may choose its next query as any function of the previous replies. A fixed procedure chooses the entire list before observing anything. The error is the supremum of Euclidean distance between the estimate and $x$ over inputs and allowed errors. Computation is unrestricted.

Let $N_{\rm fix}$ and $N_{\rm ad}$ be the smallest budgets for which the respective infimum errors with real replies are at most $r$. Use $N_{\rm sign}$ for the adaptive sign version. All logarithms below are natural. [Wang, Theorem 5 and §9](https://doi.org/10.5281/zenodo.25249810) asks if adapting the queries improves the exponential rate, especially at the critical noise. Write $\psi(t)=-\tfrac12\log(1-t^2)$. For fixed $0<\delta<r/\sqrt2$, Wang proves
$$
 \lim_{m\to\infty}m^{-1}\log N_{\rm fix}=\psi(\sqrt2\,\delta/r),\qquad
 \liminf_{m\to\infty}m^{-1}\log N_{\rm ad}\ge\psi(\delta/r).
$$
The second bound continues to the critical value by Wang's Eq. (25). At that value the first rate becomes infinite, with the more precise asymptotic in the abstract. Above it a regular simplex prevents recovery at the target for large $m$, even with unlimited queries [Wang, Theorem 4].

**Theorem 1.** For $m\ge2$, $0<r<1$ and $0\le\delta\le r/\sqrt2$, put $d=\max(1,\lceil 2m\delta^2/r^2\rceil)$. Then
$$
               N_{\rm ad}\le N_{\rm sign}\le 2^d\operatorname{poly}(m/r).
$$
There is a finite sign tree attaining error at most $r$ with this budget.

In particular let $v=2\delta^2/r^2$. The first construction bounds the adaptive upper rate by $v\log 2$. The fixed rate $-\tfrac12\log(1-v)$ is strictly larger for $1/2<v<1$, equivalently $1/2<\delta/r<1/\sqrt 2$. Indeed the two expressions agree at $v=1/2$, and from there the derivative of the fixed rate is at least one. At equality $\delta/r=1/\sqrt2$ the adaptive rate is between $\tfrac12\log2$ and $\log 2$ in the sense of lower and upper limits. We leave its sharp value open.

### Why pairs alone are insufficient

A simple strategy would try to separate all pairs of distant candidate inputs. At the critical noise a regular simplex on the sphere of radius $r$ has edge lengths only a factor $\sqrt{1+1/m}$ above $2\delta$. Even a large number of fixed readings can fail to separate any edge of a rotated copy. Conversely many pairs a little farther apart than $2\delta$ can lie in a single ball of radius $r$. Insisting on separating them all would spend measurements where no further distinction is needed.

Our procedure instead keeps track of small sets that cannot fit in a ball of the target radius. Each such set carries a probability measure of large variance. We mix the measures of the surviving sets and choose a query that invalidates a definite fraction of them whichever sign is returned. This is where adaptation enters.

## Two sets separated in Euclidean distance

Write $\operatorname{Var}\nu=\mathbb E\|X-\mathbb E X\|^2$ for a probability measure $\nu$ with $X\sim\nu$. Define
$$
 g=\frac{r^4}{32m^2},\qquad
 \eta=\frac{g}{128},\qquad p=\frac{g}{8\cdot2^{d+1}}.
$$
Constants are chosen for convenience. The margins are inverse polynomial in $m/r$.

**Separation lemma.** Suppose $\nu$ is a probability measure on a finite subset of $B^m$ with $\operatorname{Var}\nu\ge(r-\eta)^2$. There are two subsets $A,B$ of its support with
$$
 \nu(A),\nu(B)\ge p,\qquad
 \|x-y\|^2\ge 2r^2d/m+g\quad(x\in A,\ y\in B).                 \tag{1}
$$

**Partition tool.** For any probability measure supported on finitely many points of $\mathbb R^n$ there exists a point $c$ in their convex hull and a list of $2^n$ subsets of the support, each of probability at least $2^{-n}$, such that every closed halfspace through $c$ contains some member of the list in its entirety.

Indeed, for an absolutely continuous probability measure use a Yao–Yao equipartition, in the form of [Lehec, Theorem 3 and Propositions 4–5](https://arxiv.org/abs/1011.2123). Each closed halfspace containing the center contains a whole cell, and the center belongs to every closed convex set of full measure. To pass to atoms, replace each by a uniform ball of radius $1/j$ of the same mass and let $j$ tend to infinity. Label the cells arbitrarily. For each cell list the atoms whose balls contribute positive mass to it. Each list has original mass at least $2^{-n}$. Pass to a subsequence along which all these lists are fixed and the centers converge to $c$ in the original convex hull. For a fixed normal vector one of the finitely many cells lies in the closed halfspace with that normal through the corresponding center for infinitely many terms. The listed atoms are within $1/j$ of the halfspace along these terms. Thus they all lie in the limiting closed halfspace. This works separately for every normal with the same finite lists. Disjointness of the limiting lists is unnecessary. The step from cells to large groups of points on one side of many hyperplanes is related to the separation problem in [Roldán-Pensado and Soberón, §2](https://arxiv.org/abs/1112.5737). Here we must force a prescribed side with a positive margin.

**Proof of the lemma.** Project onto the leading $d$ eigenvectors of the covariance matrix of $\nu$. The image measure in $B^d$ has variance at least $(d/m)(r-\eta)^2$. Write $q=r\sqrt{d/m}$. This variance is at least $(q-\eta)^2$ and $q^4/d^2=32g$. We work in the projected ball for the rest of the proof, writing $\mu$ for this image measure.

Let $\mu$ have mean $a$, covariance $\Sigma$ and variance $R=\operatorname{tr}\Sigma$. Choose a unit eigenvector $u$ for the largest eigenvalue, at least $R/d$. Form the probability measures
$$
               d\mu_\pm(x)=\big[1\pm u\cdot(x-a)/2\big]\,d\mu(x).
$$
Both densities lie in $[0,2]$ and integrate to one. For independent $X\sim\mu_+$ and $Y\sim\mu_-$, their means are $a\pm\Sigma u/2$ and the sum of their second moments is unchanged. Thus
$$
       \mathbb E\|X-Y\|^2=2R+\tfrac12\|\Sigma u\|^2
                       \ge 2q^2+3g .                              \tag{2}
$$
Indeed $R\ge q^2-2\eta\ge q^2/2$, so the gain is at least $q^4/(8d^2)=4g$. Opposite changes in the weights give the strict margin needed even when $2\delta=\sqrt2 r$ and projection would otherwise leave essentially no margin.

Since squared distances are at most four, the set $D$ of $y$ with $\mathbb E_X\|X-y\|^2\ge 2q^2+2g$ has $\mu_-$-mass at least $g/4$. For each $y$ put $z(y)=(y,\|y\|^2)$ and define the affine function
$$
              H_x(v,b)=\|x\|^2-2x\cdot v+b.
$$
Then $H_x(z(y))=\|x-y\|^2$. Apply the partition tool in dimension $d+1$ to the lift of $\mu_-$ conditioned on $D$. The center $c$ is in the convex hull of the lifted points, so
$$
       0\le H_x(c)\le4,\qquad \mathbb E_X H_X(c)\ge2q^2+2g.
$$
Consequently $H_x(c)\ge2q^2+g$ on a set of $\mu_+$-mass at least $g/4$. To each such $x$ assign a listed subset contained in the halfspace $H_x\ge H_x(c)$. One member works simultaneously for a set of $x$ of $\mu_+$-mass at least $g/(4\cdot2^{d+1})$. The corresponding $y$ have $\mu_-$-mass at least the same amount. Every cross distance squared is at least $2q^2+g$. Passing to $\mu$ costs at most a factor of two in the probabilities, and taking the full preimages under orthogonal projection cannot decrease distances. This proves (1). $\square$

## A procedure with a finite query budget

Take an $\eta$-net $G$ in the input ball of size at most $(1+2/\eta)^m$, for example a maximal $\eta$-separated subset. The size bound follows by packing disjoint open balls of radius $\eta/2$. It suffices to recover a net point within $r-\eta$ under noise $\delta+\eta$. In fact if $\|g-x\|\le\eta$, every sign history obtained from $x$ is possible at $g$ with this inflated error. At each step the preceding history selects the same query, whose values differ by at most $\eta$.

Start with $H=G$. Keep as witnesses all subsets of $H$ of size at most $m+1$ whose smallest enclosing ball has radius greater than $r-\eta$. We use two elementary facts about a finite nonempty set.

1. The center of its smallest enclosing ball lies in the convex hull of the points on the boundary. Otherwise a small displacement towards all of those points decreases the largest distance, by strict separation and finiteness.
2. By Carathéodory's theorem at most $m+1$ of the boundary points suffice to express that center as a convex combination. For a random boundary point $Y$ distributed with these coefficients, the mean is the center and the variance is the squared radius. No smaller ball contains the selected points since $\mathbb E\|Y-v\|^2=\operatorname{Var}Y+\|\mathbb E Y-v\|^2$ for every $v$.

If witnesses remain, choose one uniformly and then choose a point with the corresponding boundary distribution. This defines a finite distribution $\nu$ on $H$. The variance decomposition by conditioning on the witness gives $\operatorname{Var}\nu>(r-\eta)^2$. This use of probabilities defines weights for choosing a deterministic query. The procedure needs no random observations.

Take $A,B$ from the lemma. The separation exceeds $2(\delta+\eta)$ since
$$
       4(\delta+\eta)^2\le2r^2d/m+8\eta+4\eta^2<2r^2d/m+g.
$$
Use the query
$$
         f(v)=\tfrac12\big(\operatorname{dist}(v,A)-
                                \operatorname{dist}(v,B)\big).
$$
It is 1-Lipschitz and belongs to $[-1,1]$ on the unit ball. All points of $A$ must return negative signs and all of $B$ positive signs, even with the inflated noise. On a positive answer delete $A$ from $H$, otherwise delete $B$. The fraction of witnesses removed is at least the mass assigned to the deleted set. Indeed the probability that a sampled witness meets that set dominates the probability that its sampled point lies there. Thus either answer removes at least a fraction $p$. Deleting points never creates a new witness. Every net point within $\eta$ of the actual input remains in $H$.

The initial number of witnesses is bounded by $(1+|G|)^{m+1}$. After at most
$$
          1+\left\lceil p^{-1}(m+1)\log(1+|G|)\right\rceil
$$
queries the number left is below one since $1-p\le e^{-p}$. Output the center of the smallest enclosing ball of $H$. Its radius is at most $r-\eta$ by the two facts above. The net transfer gives error at most $r$. All choices can be fixed in advance at each node of a finite binary tree. In particular the separated sets can be found by exhaustive search over subsets, without a numerical routine for a continuous partition. This proves the theorem. $\square$

## A second construction for smaller noise

The projection argument already separates the rates near criticality. The next bound extends the improvement to all smaller positive ratios.

**Theorem 2.** Fix $0<r<1$ and $t=\delta/r$ in $(0,1/\sqrt2)$. Then
$$
 \limsup_{m\to\infty}\frac{\log N_{\rm sign}}{m}
 \le \min\{2t^2\log2,\ \psi(\sqrt2\,t)-\psi(t)\}.                \tag{3}
$$
The second entry is strictly less than the fixed-query rate. We change only how the two heavy sets are found, keeping the net and witness argument above.

Let $\nu$ again have finite support in $B^m$ and variance $R\ge(r-\eta)^2$. For $0<\alpha\le1$ let $K_\alpha$ consist of all means of probability measures bounded above by $\nu/\alpha$ on every set. This is the zonoid trimmed region of [Koshevoy and Mosler](https://doi.org/10.1214/aos/1069362382). Here it is a compact convex polytope because the possible weights form a polytope. Its support function $H(v)=\max_{z\in K_\alpha}v\cdot z$ is 1-Lipschitz. For every $v$,
$$
                    \nu\{x:v\cdot x>H(v)\}\le\alpha .             \tag{4}
$$
Otherwise conditioning on that event would give a mean in the polytope with strictly larger projection.

If the diameter of $K_\alpha$ exceeds $2D$ with $D=\delta+2\eta$, take the direction between two such means. Under the two associated probability measures the projected inputs lie in $[-1,1]$. Under the higher-mean law, mass at least $\eta/3$ has projection at least its mean minus $\eta$. Otherwise the expectation, using the upper bound one on this set, would be too small. The analogous lower tail under the other law has projection at most its mean plus $\eta$ with at least the same mass. Under $\nu$ both masses are at least $\alpha\eta/3$ and the projections are separated by more than $2\delta+2\eta$. We can thus use $p=\alpha\eta/3$ for the witness count.

### A bound using opposite directions

Suppose the diameter is at most $2D$. Fix a number $s$ and define $c$ by
$$
             \frac{t}{\sqrt{1-t^2}}<s<1,\qquad c=\sqrt{1-s^2}.
$$
Let $a$ be the mean under $\nu$. To sample $X$, weight each atom $x$ of $\nu$ by $\|x-a\|$, then normalize. For $\xi=(X-a)/\|X-a\|$ we have
$$
 \mathbb E\xi=0,\qquad \mathbb E\|X-a\|=
 \frac{R}{\mathbb E_\nu\|x-a\|}\ge\sqrt R\ge r-\eta.
$$
The weight vanishes at $a$. The density of this law relative to $\nu$ is bounded by $4/R$, since $\|x-a\|\le2$.

Draw $W$ independently and uniformly on $S^{m-1}$. For fixed $\xi$ choose a maximizer $z_\xi(W)$ of $H(s\xi+cW)$, breaking ties by a fixed ordering of vertices. Write
$$
        A_\xi=\mathbb E_W z_\xi(W),\qquad
        B_\xi=\mathbb E_W\, W\cdot z_\xi(W).
$$
For any pair $\xi,\xi'$,
$$
\begin{aligned}
4D^2&\ge \mathbb E_W\|z_\xi(W)-z_{\xi'}(-W)\|^2\\
    &\ge \|A_\xi-A_{\xi'}\|^2+(B_\xi+B_{\xi'})^2 .
\end{aligned}
$$
For the second line subtract the mean of the difference, then apply Cauchy–Schwarz to its scalar product with $W$. Symmetry of $W$ gives the plus sign in the last term. Averaging over independent copies $\xi,\xi'$ gives $2\operatorname{Var}A_\xi+4(\mathbb E B_\xi)^2\le4D^2$. Hence
$$
\begin{aligned}
 \mathbb E H(s\xi+cW)
 &\le s\sqrt{\operatorname{Var}A_\xi}+c\,\mathbb E B_\xi\\
 &\le D\sqrt{2s^2+c^2}=D\sqrt{1+s^2}.
\end{aligned}
$$
We used $\mathbb E\xi=0$ to center $A_\xi$ in the first line. By contrast $\mathbb E[(s\xi+cW)\cdot X]\ge s(r-\eta)$. Their gap is at least
$$
                 L=s(r-\eta)-D\sqrt{1+s^2}.
$$
For fixed $r,t,s$ as above this is bounded below by a positive constant when $m$ is large.

### Charging a band of directions

Given $X$, project $W$ onto $\xi^\perp$ and normalize the result to a unit vector $V$. The zero projection has probability zero. Conditional on $X$ this is a uniform longitude. Since $\mathbb E(W\cdot\xi)^2=1/m$, we have $\mathbb E\|W-V\|\le\sqrt{2/m}$. Replacing $W$ by $V$ in the gap therefore costs at most $2\sqrt{2/m}$. For every $b\in[s,s+1/m]$, replacing $s\xi+cV$ by $U_b=b\xi+\sqrt{1-b^2}V$ costs at most $C_s/m$ in the gap, with $C_s$ bounded when $s$ is bounded away from one. For all sufficiently large $m$,
$$
      \Pr(U_b\cdot X>H(U_b))\ge L/4 ,
$$
since the expectation of the difference is at least $L/2$ and the difference is at most two.

An independent uniform direction $U$ has projection on $\xi$ in this band with probability at least
$$
             \beta_m=\frac1{2m}(1-(s+1/m)^2)^{(m-3)/2}
$$
for $m\ge3$ large enough. This follows from the spherical coordinate density proportional to $(1-b^2)^{(m-3)/2}$ with normalizing factor at least $1/2$. The probability of the band does not depend on $X$. Its conditional longitude has exactly the law used above. Integrate over the band and undo the bias on $X$ to get from (4)
$$
             \alpha\ge\mathbb E_U\nu\{x:U\cdot x>H(U)\}
                      \ge R L\beta_m/16 .
$$
Taking $\alpha=(r-\eta)^2L\beta_m/32$ contradicts the diameter assumption. Therefore the heavy separated sets exist with $p=\alpha\eta/3$. The witness count gives $\log N_{\rm sign}\le m\psi(s)+O_{s,r,t}(\log m)$. Letting $s$ decrease to $t/\sqrt{1-t^2}$ proves (3).

### A regime with a matching rate

Let $r$ stay fixed and $t=t_m$ decrease to zero with $mt^2/\log m\to\infty$. Then
$$
  \log N_{\rm ad}\sim\log N_{\rm sign}\sim \tfrac12 mt^2,
    \qquad \log N_{\rm fix}\sim mt^2.
$$
Indeed take $s=(1+1/\sqrt{\log m})t/\sqrt{1-t^2}$. The derivative of $s-t\sqrt{1+s^2}$ in $s$ is at least $1-t$. Hence $L$ is at least a constant times $rt/\sqrt{\log m}$, much larger than $m^{-1/2}$. All losses in the band argument still hold and the factors outside the exponential cost at most $O_r(\log m)$ on the log scale. Since $\psi(s)\sim t^2/2$ this proves the sign upper bound. The matching adaptive lower bound and the fixed rate follow from Wang's finite-dimensional Eqs. (24) and (25), with $J_m=\sqrt{2m/(m+1)}$ in (24). The polynomial factors there have log size $O(\log m)$ here. The factor of two concerns the logarithm of the number of measurements.

## Scope and checks

The argument compares costs as the dimension grows for a fixed target and noise ratio. [Krieg, Novak, Plaskota and Ullrich](https://arxiv.org/abs/2510.23213) give general results on noisy nonlinear information, including a separation between continuous and bounded-sensitivity queries. Wang's Theorem 4 characterizes what is possible with arbitrarily many 1-Lipschitz queries. Our upper bound uses the same difficulty posed by sets of large enclosing radius, together with the quantitative separation lemma to control the number of queries. An answer that removes a heavy group of points under the uniform distribution on $H$ alone need not remove any of the remaining witnesses.

At zero noise, [Krieg, Novak and Ullrich, as presented in Theorem 10.6 of the survey on optimal sampling](https://arxiv.org/abs/2602.02066) already obtain arbitrary accuracy with at most $\lceil\log_2(m+1)\rceil+1$ adaptive Lipschitz measurements with real replies. Rescaling to the unit ball gives the required Lipschitz and range restrictions. A real reply carries more information than one sign. We make no improvement claim for noiseless real replies. For positive noise, Theorem 7 of Krieg, Novak, Plaskota and Ullrich has an additive term growing with the number of measurements. The critical-noise comparison here concerns bounded errors on every reply.

The finite replay in `check.py` constructs adaptive sign trees for 109 two-dimensional clouds of three or eight candidate points using exact rational arithmetic. It tracks the true contact weights, searches over all choices of one separated set and takes every eligible partner for the other. Every possible answer is retained using an upper bound on the squared inflated noise. The test visits 461 nodes and checks 1,014 input and final history pairs. Three clouds have triples that need separating even though all pairs already fit. This checks the procedure for these finite inputs. They are much coarser than the proof net.

A second program, `supports.py`, checks the tilt identity on 576 asymmetric probability measures and enumerates the extreme weights of 432 small trimmed regions. The support comparison uses a finite symmetric distribution in place of the uniform direction, valid for that step. The formal checks cover algebra in the tilt identity, the affine lift, the separation margins, the query step and the support-function estimate. They do not prove the partition, probability or limiting arguments. A separate sign-cube test uses exact rational probabilities in dimensions 512, 1,024 and 2,048. It also evaluates the shrinking-noise band estimate in logarithms.

The computation here is extremely expensive. The theorem allows arbitrary distance functions and searches through subsets of a very fine net. Nothing in the query count bounds the size of an implementation. The noise is bounded on every reading. There is no result here for an average noise constraint or a restriction to linear measurements.
