## Abstract

Write $U(n)$ for the largest possible number of unordered pairs a unit apart among $n$ points of the Euclidean plane. We prove
$$
                         U(n)=O(n^{4/3-10^{-30}}).
$$
We give a point–circle incidence bound in which the saving improves with the imbalance of the two set sizes up to a transition near the quadratic regime. The argument follows the number-field method of OpenAI, the rich-circle strategy of Solymosi and a recent quantitative manuscript. We combine a spectral approximation of neighborhood averages with a nonnegative code for one part of the data. We bound the price of labels and the length of the scale window together. Other ingredients are a spherical test using three ordered radii, a periodic majorant for the loss in recovering orders, and a determinant using four exponents. We connect the last argument, previously proposed with an extra hypothesis, to the graph by controlling the actual potential differences. The improvement concerns an asymptotic power. The constants are too large for useful finite-scale estimates.

## 1. Results and provenance

Let $I(n,m)$ denote the maximum number of incidences between $n$ distinct points and $m$ distinct unit circles in the Euclidean plane. Centers may coincide with points. Write $H_k(N)$ for the maximum, over $N$ distinct points, of the total number of their incidences with unit circles containing at least $k$ of them. For $k\ge2$ there are only finitely many such circles since two points lie on at most two common unit circles. Use the constants
$$
 B=151/50,\qquad L=22\cdot10^{26},\qquad
 K_0=10^{10^{14}},\qquad c=10^{-30}.
$$

**Theorem 1.** If $k,N$ are integers with $k\ge K_0$ and $N\ge k^L$, then
$$
                       H_k(N)<N^2/k^{B-1}.                         \tag{1}
$$
For $1\le n\le m$ put $X=n^2/m$ and $Y=m^2/n$. Then
$$
 I(n,m)\ll m+m X^{1/B}+(nm)^{2/3}Y^{-c},\qquad
 U(n)\ll n^{4/3-c}.                                                  \tag{2}
$$
The roles of $n,m$ in the incidence bound can be interchanged.

For $m=n^\alpha$, $1\le\alpha\le2$, the saving as an exponent of $n$ over $(nm)^{2/3}$ in (2) is
$$
            \min\{(2\alpha-1)c,\ (2-\alpha)/453\}.
$$
For example, when $\alpha=3/2$, using $Y$ gives $2c$ instead of the $c/2$ obtained with $X$ in the last term. There is no saving at $\alpha=2$. Counting pairs gives the correct linear order there. For the maximum number $M_k(N)$ of rich circles, (1) directly gives $M_k(N)<N^2/k^{3.02}$ in the stated range. For $M_k(N)\ge N$ and all $k\ge2$, applying (2) gives
$$
 M_k(N)\ll \frac{N^2}{k^3}
 \left(k^{-1/50}+(N/k^2)^{-9c/(1+6c)}\right).                       \tag{3}
$$
Indeed for large $k$ absorb the linear term into $kM_k(N)$ and use the larger of the two remaining terms. For bounded $k$ use pair counting.

**Comparison.** The first power saving below $4/3$ is due to [OpenAI, September 23, 2026](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf). [Chen and Wang, Theorem 1.3](https://hexagonmath.org/pdf/2611.00452v1) gave an explicit saving $2^{-2^{664}}/514560000000$, also for unequal set sizes. Two sources are particularly close.

* [S] denotes J. Solymosi, [*Rich unit circles and planar unit distances*, arXiv:2612.46499v1, December 29, 2026](https://arxiv.org/abs/2612.46499v1). Its Theorem 1.2 and Corollaries 1.3 and 12.3 give the saving $1/(3.375\cdot10^{149})$ and the unbalanced form with $X$. The qualitative Theorem 1.1 allows any fixed power of $k$ at the cost of an unspecified range.
* [M] denotes the public [December 30 research manuscript UD-36](https://github.com/MoLinG-666/planar-unit-distances/blob/045ec28ad5db84fa210bb0e5b560fb7a64e41c4c/proof36/UD-36.md) in the MoLinG-666 archive. Its Theorems 1 and 2 claim (1) with $L=2\cdot10^{33}$ and a balanced saving $10^{-36}$. This is the closest quantitative comparison we found. The [archive](https://github.com/MoLinG-666/planar-unit-distances/tree/045ec28ad5db84fa210bb0e5b560fb7a64e41c4c) describes an unreviewed proof, with a separate formal development for a smaller saving. The [four-exponent draft](https://github.com/MoLinG-666/planar-unit-distances/blob/045ec28ad5db84fa210bb0e5b560fb7a64e41c4c/archive/four-exponents.md), denoted [D], proposes a stronger algebraic estimate. The [obstacles note, §3](https://github.com/MoLinG-666/planar-unit-distances/blob/045ec28ad5db84fa210bb0e5b560fb7a64e41c4c/OBSTACLES.md) explains the two missing steps.

The new saving in the displayed balanced estimate is a million times the one stated in [M]. Both displayed bounds round down the saving available before rounding. The factor compares powers only. We use the graph selection, specialization, two path laws, clipping and table method from these works. In particular the projected code, ordered-triple method, two-round column selection and signed-monomial construction are prior ideas. We give the arguments with the changed estimates below, including the algebraic step and its selection requirements. Our advances are the new range, the hybrid coding bound, the joint cost estimates, the sharper spherical and order comparisons, the two-sided test on label classes and the completion of the passage to [D]. The dependence on aspect ratio in (2) is a small extra observation about the partition step. It would also improve the shape for the older parameters.

### Deducing (2)

Use polynomial partitioning as in [S, §§12.2–12.5] and [M, §13]. For $m>n^2$ use $I\le m+2n^2$. Otherwise set
$$
 k=\left\lfloor\min\{X^{1/B},Y^{1/(3L-2B)}\}\right\rfloor .
$$
If $k<K_0$, then $X$ is bounded in terms of the displayed constants, since $1\le X\le Y$. Again pair counting suffices. Put $D=\lfloor (X/k^B)^{1/3}\rfloor\ge1$. Partition by a polynomial of degree $O(D)$ with $O(D^2)$ sign classes, each of at most $s=n/D^2$ points, leaving points on its zero set aside. For completeness, do $\lceil\log_2 D^2\rceil$ rounds of simultaneous polynomial bisection. At round $i$ starting from zero a polynomial of degree $O(2^{i/2})$ bisects at most $2^i$ finite classes, by the polynomial ham sandwich theorem. Take the product. For $D=1$ use the constant polynomial. A unit circle visits $O(D)$ sign classes and has $O(D)$ points on the boundary unless contained in the zero set, by restricting to a trigonometric polynomial. At most $O(D)$ circles are contained since each contributes a distinct quadratic factor.

Crucially,
$$
 s\ge Y^{1/3}k^{2B/3}\ge k^L .
$$
Pad each class to $\lfloor s\rfloor$ points before applying (1), which preserves its original rich incidences. Boundary incidences cost $O((m+n)D)$ and visits of fewer than $k$ points cost $O(kmD)$. Thus
$$
 I(n,m)\ll kmD+n^2/(D^2 k^{B-1})
 \ll (nm)^{2/3} k^{1-B/3}.
$$
This gives (2), since $(B-3)/(9L-6B)>c$, the other branch gives $mX^{1/B}$, and $2U(n)\le I(n,n)$. Symmetry follows by interchanging points and centers. The rest of the proof establishes (1).

## 2. The graph and two experiments

Here we follow [S, §2] in the total-incidence form of [M, §2]. Suppose (1) fails, with $H\ge N^2/k^{2.02}$ incidences on $m$ circles of richness at least $k$. Thus $H\ge km$. Choose subsets $P,Q$ of the points and centers maximizing
$$
     \frac{e(P,Q)-|Q|}{s_0^{1+\gamma}},\qquad
     s_0=|P|/N+|Q|/m>0,\qquad \gamma=.33 ,
$$
where $e(P,Q)$ is the number of edges retained. Write $E$ for their set and $L_0=|E|-|Q|$. Comparing with the original graph and applying Cauchy–Schwarz to the positive parts of the center degrees minus one gives
$$
 Hs_0^{1+\gamma}/8\le L_0
 \le (|Q|\sum_{q\in Q}d(q)(d(q)-1))^{1/2}
 \le N\sqrt{2m}\,s_0^{3/2}.
$$
In particular $s_0^{.17}\ge k^{-.51}/16$ and $s_0^\gamma\ge2^{-8} k^{-.99}$. By single-vertex deletion and $(1-x)^{1+\gamma}\le1-x$, the degrees on the two sides are bounded below by
$$
 d_P=L_0/(Ns_0)\ge N/k^4,\qquad
 1+d_Q=1+L_0/(ms_0)\ge1+k^{.01}/2^{11}.
$$
Also $|E|\ge N^2/k^7$. Write $\omega$ for the uniform edge law, $\mu,\kappa$ for its point and center marginals. Put $\rho=|Q|/|E|$, $\eta=1/d_Q$. Then $\rho\le\eta\le10^{-990}$. Each point has degree at most $2N$ by pair counting since every neighbor has another neighbor. Each center has degree at most $N$, so every vertex has marginal mass at most $k^8/N$.

**Cuts.** Give each point selection weight $1/(Ns_0)$ and each center weight $1/(ms_0)$. For a vertex subset of selection weight $s$, write $D$ for its sum of marginal masses and $b$ for its internal edge mass. Maximality for it and its complement gives
$$
 b\le(1-\rho)s^{1+\gamma}+\eta D,\qquad
 (1-\rho)s\le D-b,\qquad
 D-2b\ge(1-\rho)g(s),\quad
 g(s)=1-s^{1+\gamma}-(1-s)^{1+\gamma}.                             \tag{4}
$$
In the last inequality sum the two upper bounds using the actual center deletion terms, which total $\rho$. The second uses $1-D+b\le(1-\rho)(1-s)+\rho$. For any labeling, let the disagreement probability on an edge be at most $\beta$. Use a label of largest selection weight, with complementary weight $s$. Summing the internal bounds gives $1-\beta\le(1-\rho)(1-s)^\gamma+\rho$. If $I_y$ indicates missing this label at vertex $y$, write $\ell=\mathbb E_\omega(I_p+I_q)$ and $j=\mathbb E_\omega I_p I_q$. Then
$$
 \ell\le\beta+2j,\qquad j\le s^{1+\gamma}+\eta\ell,\qquad
 \ell\le8\beta,\qquad \min(1,\ell)\le5\beta.                         \tag{5}
$$
Indeed $s\le\beta/((1-\rho)\gamma)$ gives the third estimate. If $\beta<.2$, we have $s<1/2$ and $g(s)\ge2g(1/2)s>.408s$ for $s>0$. Thus $s\le\beta/(.408(1-\rho))$ and $s^\gamma<.796$, proving the last estimate. It also follows that the point-side variance of the unit basis vector for this label partition is at most $2\min(1,\ell)$.

**Two laws.** Start from an edge $pq$ of law $\omega$. In law 1 pick another point $r$ uniformly at $q$. In law 2 pick another center $q'$ uniformly at $p$ in the same class as $q$, for a partition of the centers into at most $J$ classes. Allow repeats. The partition may be random, chosen before the edge. In law 1 condition on $q$, and in law 2 condition on the group $G$ consisting of $p$ and the class, with the entire partition known. In either case the two edges are conditionally independent identically distributed draws, with unconditional marginals $\omega$. Repeats cost at most $\eta$ given the middle center in law 1, at most $J/d_P$ given the middle point in law 2, the latter after averaging over classes. We will always have $J/d_P<10^{-100}$.

Let $\mathcal A$ be averaging a function of a point over the neighbors of a center. Its adjoint averages the other way in the marginal $L^2$ spaces. Then $K=\mathcal A^*\mathcal A$ is the first-law transition on points. Its diagonal entries are at most $\eta$, and for $p\ne r$
$$
 K(p,r)\le 2/(d_P d_Q)\le\min(k^4/N,k^{1.021}/|P|).
$$
For the last bound multiply the first fraction by $|P|\le Ns_0$ and use $128N^2ms_0^{1-2\gamma}/H^2\le256k^{1.02}$.

## 3. Places, labels and window length

**Orders.** As in [S, §§3–4] and [M, §3], write the original complex coordinate of every vertex and its conjugate as a pair. Reduce the finitely generated rational algebra of these entries and all inverses of same-side nonzero coordinate differences modulo a maximal ideal. By Zariski's lemma this gives a number field. The resulting coordinates $(z_y,w_y)$ are separately injective on each side and satisfy
$$
            (z_p-z_q)(w_p-w_q)=1
$$
on every edge. We only use the retained edges. Use normalized absolute values and local weights $\alpha_v$ for the product formula, with total infinite weight one. Retain all infinite places and every finite place where a nonzero coordinate difference has nonunit modulus. For edge $e=pq$ and place $v$ use the order $a_e=-\log|z_p-z_q|_v$ and bit $Y_e=1_{\{s<a_e\}}$ at real level $s$. Write $m_v$ for a median order, $\zeta=1_{\{s<m_v\}}$ for the majority bit and $f=\Pr_\omega(Y_e\ne\zeta)$ for the minority probability. Integrals sum with weights $\alpha_v$, integrate $ds$ and average over any grids. Put
$$
 S=\int f,\qquad U=\max(1,S/101),\qquad \sigma=4\cdot10^{-43}.
$$
From here $U$ without an argument denotes this scale.

Use two sets of constants.
$$
\begin{array}{c|c|c|c|c}
\text{case} & \text{condition}&\tau & a_0 & P_0\\\hline
 1 & S\le101 &.02&100&1400\\
 2 & S>101 &.00028&600&2400
\end{array}
$$
At each place, for $\theta=\tau,\sigma$ take the closed interval from the lower to the upper $\theta$-quantile of orders. These are the smallest $a$ with $\Pr(a_e\le a)\ge\theta$ and largest $a$ with $\Pr(a_e\ge a)\ge\theta$. Orders in the unpadded $\tau$ interval are called typical. At infinity enlarge both intervals by $a_0+t$ at each end, using the same $t\in[0,600]$ at that place, fixed in §4. Let $\mathcal C$ be the smaller padded window, $\mathcal B$ the larger minus the smaller, $\mathcal R$ the complement of $\mathcal C$, and $\mathcal F=\mathcal R\setminus\mathcal B$. Write
$$
 F=\int_{\mathcal C}f,\qquad S_R=S-F,\qquad T=\int_{\mathcal C}1,\qquad
 t_0=(T-P_0)_+.
$$
Since $f\ge\theta$ on the interior of the unpadded $\theta$ interval,
$$
 0\le t_0\le F/\tau,\qquad
 \int_{\mathcal B\cup\mathcal C}1\le S/\sigma+P_0 .                  \tag{6}
$$

**Grids.** At finite places the first coordinate labels identify points at distance at most $e^{-s}$, the second at distance at most $e^s$. At infinity use independently rotated and translated square grids with side lengths $g_0e^{-s},g_0e^s$, using uniform orientations and uniform shifts modulo the square. Let $r_z,r_w$ indicate equality of the corresponding labels for a pair and $\Phi=r_z+r_w-1$. For an edge let $\xi_e$ indicate any discrepancy of $(r_z,r_w)$ from $(Y_e,1-Y_e)$ and let $\lambda_e^{\rm loss}$ indicate failure of the required equality. Write $\iota=\mathbb E_\omega\xi_e$ and $\delta_0=\mathbb E_\omega\lambda_e^{\rm loss}$, defined for each grid. The majority coordinate is the one requiring equality for the majority bit. From now on $I_y,\ell,j$ in (5) refer to this coordinate with $\beta=f+\iota$.

We give the normalization from [M, §3.3]. For $g_0=4$ and a first-coordinate distance $e^{-u}$, the same-cell probability is $\Pr(s<u+X_4)$ with
$$
 \Pr(X_4>x\mid A,B')=(1-A e^x/4)_+(1-B'e^x/4)_+,
$$
where $A\ge B'$ are the two absolute direction cosines in sorted order. This follows by projecting the difference onto the grid axes. Integrating gives the conditional mean $\log4-1+\frac12\log(1+r^2)-r/2$ for $r=B'/A$, between $0$ and $.39$. Choose $g_0=4 e^{-\mathbb E X_4}$, so $8/3<g_0\le4$. The new shift $X=X_4-\mathbb EX_4$ is centered. It is bounded above by $1.75$ and $\Pr(X<-x)\le .54e^{-x}$ for $x\ge0$. Integrating the negative tail using $\mathbb E(A+B')=4/\pi$ and $\mathbb E AB'=1/\pi$ gives
$$
 \mathbb E X^-=(4/g_0-1/(2g_0^2))/\pi<.46,\qquad
 \mathbb E|X|<.92,\qquad \mathbb E X^2<1.9 .
$$
The last estimate uses $2(.54)+1.75(.46)$. The second coordinate at distance $e^d$ agrees with probability $\Pr(s>d-X)$. Integrating the two threshold errors gives
$$
 \int \xi_e\le1.84,\quad \int\lambda_e^{\rm loss}\le .92,\quad
 \int\Phi(e)=0,\quad
 I_R:=\int_{\mathcal R}\iota\le4\tau,\quad \int_{\mathcal F}\iota\le4\sigma .  \tag{7}
$$
Indeed outside a padded window, orders inside its original interval cost at most $1.08e^{-100}$, and the remaining fraction is at most $2\theta$. In both cases $1.08e^{-100}+2(1.84)\theta<4\theta$. At finite places errors vanish off a null set.

### Joint bounds for labels and length

Use the upper bound
$$
 \int_{\mathcal C}\min(1,\ell)\le X_0
       :=a(F+1.84)-b\tau t_0,\qquad
 (a,b)=
 \begin{cases}
 (5.5,3.6)&\text{case 1},\\
 (5.1,3.8)&\text{case 2}.
 \end{cases}                                                        \tag{8}
$$
This credit for a long window will be important. On the unpadded interval write $\beta=f+\iota\ge\tau$. We show $\min(1,\ell)\le a\beta-b\tau$. For $\beta\ge.144$ in case 1 or $\beta\ge.011$ in case 2, (5) suffices. For the other values, let $s$ denote the complementary weight used in (5), so $s\le.5$ and $(1-\rho)g(s)\le\beta$. The next table gives upper bounds for $s$ and $\ell/\beta$ whenever $\beta$ is below the indicated ceiling.
$$
\begin{array}{c|c|c}
 \beta &s&\ell/\beta\\\hline
 .040 &.043&1.9\\
 .144 &.235&3.7\\
 .00056 &.00049&1.3\\
 .011 &.010&3.2
\end{array}
$$
To check a row with bound $u$ on $s$, use $(1-\rho)g(u)$ above the ceiling, monotonicity of $g$ on $[0,.5]$, and $\ell/\beta\le(1+2u^{1+\gamma}/((1-\rho)g(u)))/(1-2\eta)$ by concavity. In each pair of rows split at $2\tau$. Use (5) outside the unpadded interval and (7) to finish (8).


At each central grid choose a minimum marginal-weight vertex cover $\chi_y\in\{0,1\}$ for edges agreeing in the minority coordinate, breaking ties by a fixed order. As in [M, §6.1],
$$
          \int_{\mathcal C}\mathbb E_\omega(\chi_p+\chi_q)\le X_0+8.4 .   \tag{9}
$$
At finite places use majority misses, or mark every point, since both coordinates cannot agree on an edge except at isolated levels. At infinity mark every point within $\log64$ of the median. Else keep the minority grid and use majority misses at a level shifted $\log64$ toward the median, again allowing the cheaper choice of marking all points. The shifted majority mesh is $64$ times smaller, so simultaneous agreement is impossible since the product of the two edge distances is one and $2g_0^2/64<1$. Average over the auxiliary majority grid. The two shifted ranges in $\mathcal C$ do not overlap and the median band costs at most $2\log64<8.4$.

We need a tail bound as well. Define $c_A=\int_A j$. Then
$$
 c_{\mathcal F}\le10^{-12}U,\qquad
 c_{\mathcal R}\le .75\tau^\gamma S_R+80\tau\quad\text{in case 2}.   \tag{10}
$$
For $f\le\theta$ with $\sigma\le\theta\le.00028$, $j\le .75\theta^\gamma f+20\iota$. Indeed if $\iota>.25f$ use $j\le\ell/2$. Else $s\le\ell/(1-\rho)\le10.01\theta$ by (4), and
$$
 f+\iota\ge(1-\rho)g(s)\ge(1-\rho)s(1.33(1-s)-s^\gamma).
$$
First this gives $s\le1.07\theta$. Substitution back gives $s\le.794(f+\iota)$. Now use $j\le s^{1+\gamma}+\eta\ell$, $.794^{1.33}<.74$ and the derivative bound $2$ for $x^{1+\gamma}$ on the unit interval. For $\theta=\sigma$ or $.00028$, integrating gives (10) using (7).

## 4. Comparing the paths

We include the clipping argument of [M, §§4–5] to specify where the choice of padding matters. On a path $y,x,y'$ let $a,b$ be the two incident orders, and $u=-\log|z_y-z_{y'}|_v$, $d=\log|w_y-w_{y'}|_v$ the outer orders. For distinct ends $u+d=a+b$ by the reciprocal edge relation. Star denotes clipping to the local central interval $[l,r]$. On repeats set $u^*=r,d^*=l$. Use the loss
$$
 \mathfrak D=\sum_v\alpha_v|u^*+d^*-a^*-b^*|,\qquad
 \Delta_i=\mathbb E_i\mathfrak D,\qquad \Delta=\Delta_1+\Delta_2 .
$$
Write $b_{xy}$ for majority-label disagreement, $D_+=(b_{xy}+b_{xy'})/2-b_{yy'}$. Use score $\mathcal P=\Phi(y,y')-(\Phi(x,y)+\Phi(x,y'))/2$ on $\mathcal C$ and $2D_+$ on $\mathcal R$.

For distinct ends,
$$
 \int\mathcal P+\mathfrak D\le K(e)+K(e'),\qquad
 K(e)\ge0,\quad\mathbb E_\omega K(e)\le8.25\tau/600 .              \tag{11}
$$
Here $K(e)$ is an edge cost, separate from the transition matrix $K$. For any pair, the integral of the number of label disagreements inside plus twice the majority disagreement outside, at the given place, is
$$
 \mathbb E[r-l-i+j+\Psi(i)+\Psi(j)],\qquad
 i=u+X,\quad j=d-X,
$$
where $\Psi$ is distance to $[l,r]$ and $X=0$ at finite places. Only the two marginal shift laws enter. Use $(a,a)$ or $(b,b)$ for the incident orders. Subtract the outer cost from the average incident cost. The linear terms cancel upon summing by the product formula.

First set the shifts to zero. Let $p_1,p_2$ be the outer sums minus the incident sums of $(x-r)_+,(l-x)_+$ respectively, each applied to the two orders. The local contribution including clipping becomes $-p_1-p_2+|p_1-p_2|=-2\min(p_1,p_2)$. At fixed sum both hinge sums are increasing in the maximum, with slopes at most one. At finite places the outer maximum cannot decrease by ultrametricity. At infinity, if the two incident orders are $a_1\le a_2$, their maximum can decrease by at most $1.5e^{-(a_2-a_1)}$. For gap $\le\log2$ use half the gap. Otherwise use $-\log(1-e^{-(a_2-a_1)})$ by the triangle inequality. A decrease in a hinge sum requires its breakpoint between $a_1,a_2$. Thus the cost at edge order $a$ can be taken to include
$$
 3 e^{-(a-r)}1_{\{a>r\}}+3 e^{-(l-a)}1_{\{a<l\}} .
$$
Restoring the shifts cannot increase the outer contribution by convexity. At an incident edge add
$\frac12\sum_{b'\in\{l,r\}}\mathbb E(|X|-|a-b'|)_+$ by the centered hinge identity. Average these costs over $t$ uniform on $[0,600]$. For typical orders they are at most $.54e^{-100}$. For others the average is at most $(3+1.9/2)/600$ because the two breakpoint ranges are disjoint and the full triangle area is $X^2$. Since atypical mass is at most $2\tau$, a choice at each infinite place gives (11) simultaneously for every later partition.

**Integrated errors.** Use unit basis vectors $e_+(y),e_-(y)$ of the majority and minority labels and $e_0=\mathbb E_\mu e_+(p)$. With direct sums weighted by the level, place and grid integrals, put
$$
 A_y=((e_+(y)-e_0)|_{\mathcal C},\sqrt2(e_+(y)-e_0)|_{\mathcal B}),
 \quad B_y=e_-(y)|_{\mathcal C},\qquad W_y=(A_y,B_y).
$$
These are finite dimensional since one can combine all levels with identical equality and marking patterns. Write $M_q=\mathcal A W(q)$ for the mean of $W_p$ at $q$, and $N_G=\mathbb E[W_q\mid G]$. Denote restrictions to the two windows by subscripts and retain the factor $\sqrt2$. Write
$$
 \mathcal E=\mathbb E\|M_q-N_G\|^2,\qquad
 b_*=\mathbb E\langle M_q,N_G-W_q\rangle,\qquad
 L_s=\sum_i\int_{\mathcal C}\mathbb E_i\Phi(y,y').
$$
All expectations include any random partition. For the sum over both laws the integrated score on $\mathcal B\cup\mathcal C$ equals $\mathcal E+2b_*$. Indeed conditional independence gives the two outer squared means. The linear shifts by $e_0$ cancel since every edge has the same law. The identity applies separately on the two regions. Consequently
$$
\begin{split}
 \mathcal E+\Delta &\le .055\tau+10^{-10}U-2b_* ,\\
 L_s+\mathcal E_{\mathcal B}+\Delta &\le 8.055\tau+10^{-10}U-2b_{\mathcal B} .
\end{split}                                                        \tag{12}
$$
Here $b_{\mathcal B}$ restricts the inner product. To see the error bounds, on $\mathcal F$ replace $2D_+$ by the lower bound
$2I_x-I_y-I_{y'}-2I_x(I_y+I_{y'})$, since
$0\le I_y+I_x-b_{xy}\le2I_yI_x$. Its expectation sums to $-8c_{\mathcal F}$ after integrating both laws. Restoring repeated endpoints after this replacement costs at most
$$
  (\eta+J/d_P)(3(S/\sigma+P_0)+16(S+I_R))<10^{-45}U
$$
by (5), (6), the score bounds and $\mathfrak D\le T$ on repeats. The replacement is bounded above by $2I_x$ and the repeat estimate is conditioned only on the middle vertex. For the second line of (12) restore the incident central scores, at cost at most $2I_R$ by (7).


## 5. A hybrid code for the partition

At a central level let $D_i$ be the law-$i$ probability of different incident bits, and use
$$
 d_i=\int_{\mathcal C} D_i,\qquad d_*=\max(d_1,d_2),\qquad
 v_0=F+2.5d_*+5.52+L_s .
$$
The following bound for the minority component of $M_q$ will matter,
$$
                  \mathbb E_\kappa\|M_{q,-}\|^2\le v_0 .              \tag{13}
$$
Let $Z_1$ be the probability of both outer labels agreeing in law 1. The minority label agrees with probability at most $f+D_1/2+Z_1+2\delta_0$. Indeed the probability at least one incident bit is the minority one is $f+D_1/2$. Otherwise the majority labels agree unless an incident equality is lost. In either law double disagreement costs at most $D_i+2\delta_0$. Since $\Phi$ is double agreement minus double disagreement,
$$
                \int_{\mathcal C} Z_1\le L_s+2d_*+4(.92) .           \tag{14}
$$
The first-law minority agreement integrates to the left of (13). This proves (13), for the actual partition, even though we do not yet know $d_*$.

### Spectral compression

For the first two blocks of the code we use the following device. Given point vectors $V_p$, fix $0<\lambda\le .00002$ and a desired coefficient $b>0$. We only use the numerical choices below. Let
$$
 h=\lceil .90/(\lambda^2b^3)\rceil,\qquad
 w=\lambda^{-1}+12 .
$$
There is a random estimator $C_q$ with deterministic mean $M_q^0$ for the target $M_q^{\rm tar}=\mathcal A V(q)$, taking at most $k^{1.03h}$ values in each realization, such that
$$
 w\,\mathbb E_\kappa\|M_q^{\rm tar}-M_q^0\|^2
 +6\,\mathbb E\|M_q^0-C_q\|^2
 \le b\,\mathbb E_\mu\|V_p\|^2.                                    \tag{15}
$$
This holds on every fixed orthogonal block. The code does not require a bound on the dimension of the vectors.

To prove it, prepare the point vectors
$$
            V'=K^2(K^3+6(wh)^{-1}\mathrm{Id})^{-1} V.
$$
The spectrum of $K=\mathcal A^*\mathcal A$ lies in $[0,1]$. On an eigenvalue $s$ the multiplier minimizes $w s(1-sx)^2+6x^2/h$ over $x$. The minimum is $ws/(1+whs^3/6)$. Its supremum on the nonnegative axis has cube $4\cdot6 w^2/(27h)$. Hence
$$
 w\|\mathcal A V-\mathcal A K V'\|_\kappa^2+
          (6/h)\|V'\|_\mu^2
 \le .997 b\|V\|_\mu^2,                                             \tag{16}
$$
where the subscripted norms are root mean squares. For the constants use $4\cdot6(1+12\lambda)^2/(27\cdot .90)<.997^3$.

Deleting the diagonal $D_K$ of $K$ makes the rows $P_q$ of $\mathcal A(K-D_K)$ subprobabilities with entries at most $k^{1.021}/|P|$. Put their missing mass on a zero symbol. Estimate $\mathcal A(K-D_K)V'$ by the mean of $h$ independent draws from this distribution. Its variance averaged over centers is at most $\|V'\|_\mu^2/h$ since the full transition $\mathcal A K$ sends $\kappa$ to $\mu$.

Use one common list of $\lceil k^{1.025}\rceil$ independent trials. Each trial consists of a uniform point $p'$ and an independent uniform number in $[0,1]$. At $q$, take disjoint acceptance intervals of lengths
$$
    |P|P_q(p')/(2k^{1.021}),\qquad
    (1-\textstyle\sum P_q)/(2k^{1.021})
$$
for the vector $V'_{p'}$ and the zero symbol respectively. Conditional on the successful indices, the accepted symbols are independent with the required law. Use the first $h$ successes, outputting zero if there are too few. The expected number is at least $k^{.004}/2$, so the probability of failure is at most $8k^{-.004}$ by Chebyshev. The strings of indices or zero symbols number at most $k^{1.03h}$. In our application $h<10^{29}$, $w<10^{10}$, $b>10^{-9}$, and $\|V'\|_\mu\le10^{20}\|V\|_\mu$ by the multiplier bound. The diagonal deletion changes the deterministic mean by at most $\eta\|V'\|_\mu$ in this norm. Failure multiplies that mean by the success probability and adds at most $8k^{-.004}\|V'\|_\mu^2$ to the averaged variance. These changes cost below $10^{-100}\|V\|_\mu^2$ in (16), proving (15). Everything acts on the point indices and commutes with fixed orthogonal projections on the vector coordinates.

### A block requiring nonnegative coordinates

Use the three point vectors of [M, §6],
$$
     V_1=A_p,\qquad V_2=\chi_p B_p,\qquad V_3=(1-\chi_p)B_p .
$$
The marks multiply separately at each grid. Use (15) independently on the first two. For the third we need a nonnegative mean. We retain the convex projection device of [M, §§6.2–6.3]. We detail its code size and rounding here. Write $V=V_3$ and
$$
 t=\lceil1.55/(\lambda b)\rceil,\qquad h=\lceil18.4/b\rceil .
$$
For the choices in the table, $t<10^{12}$, $h<10^9$, $\lambda<.0005$. We obtain (15) with an extra $10^{-14}U$ on the right and at most $k^{1+1.03t^2h}$ values.

Write $V_p=r_p x_p$ with $r_p=\|V_p\|$ and $x_p$ zero or unit. Start with $y_p=0$ and let $u_p=x_p-y_p$. Keep $\|u_p\|\le1$ and $y_p$ in the nonnegative unit ball. Put $a=\mathbb E_\mu r_p^2$. As long as
$$
     \|\mathcal A(r u)\|_\kappa^2>(\eta+1.01/t)a ,
$$
there is a direction $z$ of norm at most one for which the points with $\langle u_p,z\rangle>1/t$ have total $\mu(p)r_p^2$ mass exceeding $.01a/(tk^{1.021})$. To see this expand on law 1. Repeats cost at most $\eta a$ and small inner products at most $a/t$. By symmetry and $2r_p r_{p'}\le r_p^2+r_{p'}^2$, the remaining pairs have integrated $r_p^2$ above $.01a/t$. Apply the off-diagonal atom bound in §2, averaging uniformly over $p'$ with $z=u_{p'}$.

On those points project $y_p+z/t$ to the nonnegative unit ball. Squared distance to $x_p$ drops by more than $1/t^2$ even before projection. Thus each point receives at most $t^2$ updates and there are at most $100 t^3 k^{1.021}$ directions over all updates, by the drop in the weighted squared residual. This terminates also when $a=0$. A list of $t^2$ direction indices padded with zeros recovers each $y_p$, giving a dictionary of at most $k^{1.03t^2}$ vectors including zero.

Round $\mathbb E[r_p\mid q]$ up to a multiple $g_q$ of $10^{-20}\sqrt U$. It takes at most $k$ values by (6) and $\|B_p\|=\sqrt T$. The mean $M_q^0=\mathbb E[r_p y_p\mid q]$ divided by $g_q$ is a convex combination of dictionary vectors including zero when $g_q>0$. Draw $h$ times independently with those weights, multiply the mean by $g_q$ and use zero when $g_q=0$. This is unbiased for $M_q^0$, nonnegative, with averaged variance at most $(1.02a+10^{-34}U)/h$ by Jensen and rounding. Together with the residual bound this proves the assertion since $(1+12\lambda)(1.01+\eta t)<1.03$ and $1.03/1.55+6.12/18.4<1$.


### The joint estimate

Use these $(\lambda_i,b_i)$, with all entries exact.
$$
\begin{array}{c|c|rr}
\text{case}&i&\lambda_i&b_i\\\hline
1&1&7.2\cdot10^{-6}&4.39\cdot10^{-6}\\
1&2&2.94\cdot10^{-7}&3.5\cdot10^{-5}\\
1&3&3.5\cdot10^{-5}&2.86\cdot10^{-6}\\
2&1&1.05\cdot10^{-5}&5\cdot10^{-6}\\
2&2&1.21\cdot10^{-8}&4.49\cdot10^{-4}\\
2&3&4.49\cdot10^{-4}&4.92\cdot10^{-7}
\end{array}
$$
Group by the three codes, drawn independently. In both cases the exponent $1+1.03(h_1+h_2+t_3^2h_3)$ is below $2.06\cdot10^{27}$, giving $J/d_P<10^{-100}$. Define
$$
\begin{split}
 R&=S-F+4\tau,\qquad
 V=\lambda_1(2(F+1.84)+4R)+b_1(2X_0+20R)\\
 &\qquad +\lambda_2(T+v_0)+\lambda_3(v_0+X_0+8.4)+b_3 T .
\end{split}
$$
Our bound is
$$
 \begin{split}
 (5/6)\mathcal E+\Delta&\le .055\tau+10^{-9}U+V,\\
 L_s&\le 8.055\tau+10^{-9}U+(4\lambda_1+20 b_1)R .
 \end{split}                                                        \tag{17}
$$

Let $C_q$ combine the estimators, adding the last two blocks, and $M_q^0$ combine their deterministic means in the same way. As in [M, (25)], constancy on groups and unbiasedness give
$$
 -b_*=\mathbb E\langle M_q-M_q^0,W_q-M_q\rangle
       +\mathbb E\langle M_q-C_q,M_q-N_G\rangle.
$$
Indeed first subtract $C_q$ from the first entry of $\mathbb E\langle M_q,W_q-N_G\rangle$, then split the second entry. We only average out the code in the part independent of $N_G$. Twice the last inner product costs at most $6\mathbb E\|M_q-C_q\|^2+\mathcal E/6$. The squared bias of the sum of the last two blocks is at most twice the sum of their squared biases. Their variances add by conditional independence. For twice the first inner product use weight $\lambda_i^{-1}$ on the corresponding squared bias and $\lambda_i$ on its squared partner. The partners are
$$
     A_q-M_{q,+},\qquad B_q-M_{q,-},\qquad \chi_q B_q-M_{q,-}.
$$
For the last one we dropped a nonpositive term. Indeed $V_3$ at a point and $(1-\chi_q)B_q$ at an incident center have disjoint support by the cover. The third code mean has nonnegative entries. This is why we use two different constructions.

The first squared partner costs at most $2(F+1.84)+4R$ by Jensen and majority disagreement on the two windows. The first squared point norm averages at most $2X_0+20R$ by (5), (7) and (8). For the last two squared partners use nonnegativity and (13), giving $T+v_0$ and $\int_{\mathcal C}\mathbb E\chi_q+v_0$. The squared point norms there cost $\int_{\mathcal C}\mathbb E\chi_p$ and at most $T$. Crucially $b_2=\lambda_3$, so the marks pay only once in (9). Applying (15) and then (12) proves the first estimate. Restricting the first block to $\mathcal B$ gives the second estimate by the same reasoning.

## 6. Recovering orders from the discrepancy

We strengthen the argument of [M, §8]. For the two cases respectively put
$$
       (\mathfrak a,\mathfrak b)=(1.15,54\tau+.041)
                    \quad\text{or}\quad(1.03,72\tau+.002).
$$
We claim
$$
     .35d_i\le
       \sqrt{2(.35d_i)(\mathfrak a\mathcal E_{\mathcal C}+\mathfrak b)}
               +\Delta_{3-i}+.42 .                                 \tag{18}
$$

### Grid energy on a band

At infinity write $Q_J(\nu)$ for the expected sum of squared cell masses of a signed measure, integrated in $d\ell/\ell$ for meshes $\ell$ in $J$. We use the bilinear version by polarization. If two points are at distance $r$, the probability of sharing a cell is a function $k(r/\ell)$ with $k(0)=1$, Lipschitz constant at most two and support in $[0,\sqrt2]$, by the grid formula in §3. For $r>0$,
$$
 \int_0^\infty(k(r/\ell)-k(1/\ell))\,d\ell/\ell=-\log r
$$
by scaling the endpoints of a truncated integral. In fact the integrand has constant sign by monotonicity. Thus the full-scale pairing of two zero-mass measures is the pairing by $-\log|x-y|$ whenever the latter is absolutely integrable against their total variations. We will never use the full-scale self-pairing of atoms.

For $\nu$ a difference of two finitely supported probabilities in the plane, let $F(s)=\nu\{|x|<e^{-s}\}$ temporarily. Take $J=[g_0e^{-r},g_0e^{-l}]$ and $b=9$ or $12$ in cases 1 and 2. Then
$$
 R'=\int_{l+b}^{r-b}F^2\,ds\le Q_J(\nu)+140e^{-b}.                 \tag{19}
$$
Indeed take the step function $g=F1_{[l+b,r-b]}$ and put the negative of each jump at $s$ uniformly on the circle of radius $e^{-s}$, forming $\Lambda$. Its total mass is zero, its variation at most four. The mean of $-\log|x-y|$ on that circle is $\min(-\log|x|,s)$ by the circular mean formula, valid also on the circle by integrable logarithmic singularities. Thus its potential after summing jumps is $\int_{-\infty}^{-\log|x|}g(s)\,ds$. The full-scale pairings of $\Lambda$ with $\nu$ and with itself both equal $R'$. The positive squares therefore give $Q_J(\Lambda)\le R'$. For the omitted fine scales, a disk of radius $\sqrt2\ell$ covers at most $2\ell/a$ of a radius-$a$ circle by the elementary arc estimate. This costs at most $64e^{-b}$ after integration and multiplication by the variations. For coarse scales subtract $k(|x|/\ell)$ and use the Lipschitz bound to pay at most $16e^{-b}/g_0$. Hence $R'\le\sqrt{R'Q_J(\nu)}+70e^{-b}$, proving (19).


### Comparing the two directions

Fix the first edge and the partition. At a place let $A$ be its clipped order. Draw $B$ the clipped second order in law $i$. In the other law draw the outer clipped orders $u^*,d^*$. For $t>0$ set
$$
 X=\Pr(B>A+t),\quad Y=\Pr(B<A-t),\quad
 U'=\Pr(u^*>A+t),\quad V'=\Pr(d^*<A-t).
$$
Let angle brackets include expectation over the first edge and partition, integration in $t$ and summation over places. We have
$$
 \langle(X-U')^2+(Y-V')^2\rangle
       \le\mathfrak a\mathcal E_{\mathcal C}+\mathfrak b .           \tag{20}
$$
Indeed for law 1 take $q$ as reference point. The draws compare a neighbor of $q$ with a center in $G$. For law 2 take $p$ as reference and reverse the two distributions. In both cases at $s=A+t<r$ the difference in first-coordinate disk probabilities, radius $e^{-s}$, gives $X-U'$. At $s=A-t>l$ the second-coordinate difference at radius $e^s$ gives $Y-V'$. Outside these ranges both probabilities vanish. At finite places one label tests each event. At infinity apply (19) after translation in each coordinate, with reflection of the level for the second.

For the first coordinate, levels in $(l,l+b)$ cost at most $b\tau$ since $A<l+b$ is required. At the top end $(r-b,r)$ write $X_s,U_s$ for the two disk probabilities extended throughout the window. For $s'=s-jb$, $j=1,\ldots,7$ in case 1 and $j=1,\ldots,40$ in case 2, monotonicity gives
$$
        (X_s-U_s)^2\le (X_{s'}-U_{s'})^2+2 X_{s'} .
$$
If $X_s\ge U_s$ use $X_s\le X_{s'}$, otherwise use $U_s^2\le U_{s'}^2$. The shifted intervals are disjoint in the interior and still above the original upper quantile. Thus $X_{s'}$ averages to at most $\tau$ by the edge marginal. Average over the shifts. Reflect for the second coordinate. The interior cost multiplier is at most $\mathfrak a$, and the addition is at most $6b\tau+280\mathfrak a e^{-b}\le\mathfrak b$. This proves (20).

### A periodic majorant

The reflection comparison is
$$
                    \langle|U'-V'|\rangle\le\Delta_{3-i}+.42 .      \tag{21}
$$
Take the whole path of that law. The two tests as functions of $t$ are initial intervals with lengths $(u^*-A)_+$ and $(A-d^*)_+$. On repeats the difference in lengths has absolute value exactly the clipping loss at this place. For distinct ends write the original incident orders as $a,b$. By interchanging coordinates and reflecting the window if necessary take $a\le b$, so $A=a^*$. When $u\le a$ both lengths vanish. For $z=u-a>0$ and $g=b-a$, if $z\le g$ the discrepancy costs at most $z$. If $z>g$ the discrepancy is $|u^*+d^*-2A|$, at most the clipping loss plus $g$. At finite places $z>0$ forces $g=0$. At infinity the triangle inequality gives $z\le-\log(1-e^{-g})$ for $g>0$.

Thus the extra cost at infinity is at most
$$
 q(g)=\min(g,-\log(1-e^{-g})),\qquad q(0)=0 .
$$
Pointwise the peak is $\log2$. To improve the average, set $T_a(g)=\operatorname{dist}(g/a,2\mathbb Z)$ and use
$$
 q(g)\le .0005+\sum_{j=1}^6 r_j T_{a_j}(g),\qquad
 100a=(3,14,23,51,78,83),\quad 1000r=(7,33,15,194,474,116).        \tag{22}
$$
Here are explicit finite verification steps. Up to $.694$ use $q(g)\le g$. From $.694$ to $8$ use the convex second branch. It suffices to check the endpoints $0,.694,8$ and the integer multiples of each $a_j$ in that range, checking both upper functions at $.694$. For the logarithmic bound take $z=(\sum_{i=0}^{20}g^i/i!)^{-1}$ and use
$\sum_{i=1}^{20} z^i/i+z^{21}/(21(1-z))$. Exact substitution verifies each comparison, with the logarithmic upper bound at $8$ below $.0005$, which also covers larger $g$. For two independent identically distributed real numbers, $T_a$ of their distance has mean at most $1/2$. It is the probability that they receive opposite bits under alternating intervals of width $a$ with a uniform random shift modulo $2a$. Condition on the shift first. Conditional independence of the two orders given the middle block gives (21) since $.0005+.839/2=.42$.

### Three samples from the same block

Let $R_i=\langle(X-Y)^2\rangle$. We recall the ordered-triple bound $R_i\ge.35d_i$ of [M, (32b)]. With $A,B,C$ three independent clipped orders given the block, expansion and integration give the mean of
$\operatorname{sgn}((B-A)(C-A))\min(|B-A|,|C-A|)$.
Over the three choices of first entry their sum equals the larger adjacent gap of the sorted triple, including ties. To verify the coefficient use $n=64$ independent draws sorted as $x_0,\ldots,x_{63}$. For fixed endpoints $i<j$ set
$$
 a=2i+1,\quad b=2j+1,\quad e=2n+a-b,\quad
 r_{ij}=\min(j-1,\max(i,\lfloor(4na+(a+b)e)/(8e)\rfloor)).
$$
For every intermediate $k$ lower bound the larger gap by $x_j-x_k$ if $k\le r_{ij}$, otherwise $x_k-x_i$. The coefficient of $x_h-x_{h-1}$ is
$V_h=\sum_{i<h\le j}(j-i-1-|h-1-r_{ij}|)$.
Direct integer summation gives $\min_{1\le h<n}(100V_h-35h(n-h)(n-2))=2090$. The analogous pair sum has coefficient $h(n-h)$. Taking expectations gives the stated bound since $3\binom n3=(n-2)\binom n2$ and $d_i$ is the integrated expected clipped gap.

Now expand one factor of $X-Y$ as $(X-U')-(Y-V')+(U'-V')$. Apply (20), Cauchy–Schwarz and (21), using $|X-Y|\le1$. This yields (18) first with $R_i$ in place of $.35d_i$. Dividing by $R_i>0$ makes the right side decreasing, so we may decrease $R_i$ to the claimed value. Zero is immediate.


## 7. A spherical test at the infinite places

Write $\mathcal E_\infty$ for the part of $\mathcal E_{\mathcal C}$ at infinity. This section strengthens the spherical discrepancy test of [M, §7] by using only typical centers on the tested side, a conditional tail correction and a third ordered draw. We claim that for the overall probability $p$ of a typical edge at a random infinite place,
$$
  1.029p^2-1.362p(1-p)-10^{-20}p
           \le\sqrt{18.596p\,\mathcal E_\infty}.                    \tag{23}
$$
In case 1 this implies $\mathcal E_\infty>.04497$ since $p\ge1-2\tau=.96$.

### Transfer and normalization

For a smooth real function $\phi$ on the Riemann sphere with plane Laplacian density $H=-\Delta\phi/(2\pi)$ satisfying $|H(u)|\le10^6/(1+|u|^2)^2$, put $\mathcal D(\phi)=\int|\nabla\phi|^2/(2\pi)$ with plane area measure. For $\nu$ as in (19), if $J$ includes $[e^{-90},e^{90}]$ then
$$
      \left|\int\phi\,d\nu\right|
           \le\sqrt{\mathcal D(\phi)Q_J(\nu)}+10^{-21}.             \tag{24}
$$
Indeed $H$ has integral zero by the divergence theorem since $\nabla\phi=O(|u|^{-2})$ at infinity. Its logarithmic potential equals $\phi-\phi(\infty)$ by Green's identity on a large disk with a small hole around the evaluation point, taking the two radius limits. The outer boundary tends to zero by the gradient decay and $\phi-\phi(\infty)=O(|u|^{-1})$. At the hole the logarithmic singularity times circumference tends to zero and its normal derivative supplies the evaluation. Thus the full-scale grid energy of $H$ equals $\mathcal D(\phi)$ by §6 and integration by parts. Its full pairing with $\nu$ equals the integral on the left before taking absolute values. The kernel is absolutely integrable for both calculations by the stated decay. Missing fine meshes cost at most $2\pi\ell^2\|H\|_\infty$ per atom and coarse ones at most $2\int |uH(u)|\,du/\ell$ by subtracting the kernel value at zero displacement of $u$. The first absolute moment of $H$ is below $10^7$, so integrating over the omitted log meshes and multiplying by two costs below $10^{-21}$. Cauchy–Schwarz on $J$ proves (24).

Fix a place, partition and group $G$. Translate its common point to zero in both coordinates. Write $(c,1/c)$ for a random center in the group. Conditional on that center draw a uniform neighboring point $(z,w)$, so
$$
               u=z/c,\qquad v=cw=u/(u-1).
$$
The comparison center $(c',1/c')$ is an independent draw in the group, giving $(u',v')=(c'/c,c/c')$. Use (24) with the differences between the neighbor law and the comparison law in these normalized coordinates, whenever $c$ is typical. Indeed the two grid bands in the new coordinates include the required interval by the padding and $8/3<g_0\le4$. Translations, rotations and dilations simply rescale the meshes in the grid formula. Averaging the two grid energies, before restricting to typical $c$, gives precisely $\mathcal E_\infty$, since the laws have respective cell means $M_q,N_G$ with common centering canceled.

### Functions and energy

Write $(A,B,D)=(|u|^2,1,|1-u|^2)/(|u|^2+1+|1-u|^2)$. Put $X=3A-1$, $Z=B-D$, $W=X+i\sqrt3 Z$, and $t=|W|^2$. For nonnegative integers $m,n$ define
$$
 J_{mn}(t)=\sum_{k=0}^n\binom{n-1/2}{k}\binom{n+m}{n-k}t^k(t-1)^{n-k},\qquad
 T_{mn}=W^m J_{mn}(t).
$$
Use $O=10^{-6}\sum o_{mn}\Im T_{mn}/\sqrt3$ and $V=10^{-6}\sum v_{mn}\Re T_{mn}$. All tuple lists below are exact. The tuples $(m,n,o_{mn},v_{mn})$ are


```
(1, 0, 336265, 3415598)  (1, 1, 332323, 68386)
(1, 2, 94411, 131232)  (1, 3, -5451, 100999)
(1, 4, -27049, 8080)  (1, 5, -45313, 53155)
(2, 0, 1477918, -708130)  (2, 1, -349033, -65840)
(2, 2, 291672, -72543)  (2, 3, -65540, -26120)
(2, 4, 76514, 17646)  (2, 5, -22488, 1436)
(4, 0, -337062, -118421)  (4, 1, 147476, -37418)
(4, 2, -120392, 22953)  (4, 3, 38340, 31511)
(4, 4, -57315, -4126)  (5, 0, -87687, 120284)
(5, 1, -25313, -67832)  (5, 2, 31701, 30955)
(5, 3, 27819, -12388)  (7, 0, 28679, 44391)
(7, 1, 32028, -32980)  (7, 2, -6800, 14928)
(8, 0, 83002, -2848)  (8, 1, -82844, 714)
(8, 2, 33093, 18507)  (10, 0, -78628, 18835)
(10, 1, 26028, 3101)  (11, 0, 12022, 32098)
```

The variable $y=(2u-1)/\sqrt3$ gives stereographic coordinates $(2\Re y,2\Im y,|y|^2-1)/(1+|y|^2)$. The functions $X,\sqrt3Z$ are two orthogonal unit coordinates on this sphere. Use test functions $\phi_z=O+eV$ and $\phi_w=-O+eV$ for $e=1-2s$, with $s$ uniform on $[0,1]$. Then
$$
  \mathbb E_s(\mathcal D(\phi_z)+\mathcal D(\phi_w))<18.596 .
$$
To check this, let $l=m+2n$. On the sphere
$$
  \Delta(W^m t^k)= W^m\big(4k(k+m)t^{k-1}-
                              (m+2k)(m+2k+1)t^k\big)
$$
by removing radial derivatives from the Euclidean Laplacian on homogeneous polynomials. Direct substitution gives $\Delta T_{mn}=-l(l+1)T_{mn}$. Orthogonality in the argument of $W$ separates different $m$ and real and imaginary parts. Integration by parts separates distinct $l$. By conformal invariance of two-dimensional Dirichlet energy, the desired mean is
$$
  \frac{2}{3\cdot10^{12}}\sum l(l+1)(o_{mn}^2+v_{mn}^2)
                      \mathbb E_{\rm sphere}\big[t^mJ_{mn}(t)^2\big],
 \qquad
 \mathbb E_{\rm sphere}t^k=\frac{4^k}{(2k+1)\binom{2k}k}.
$$
Indeed the third orthogonal coordinate is uniform on $[-1,1]$ and $t$ is one minus its square. These rational evaluations give a mean in $(18.59524,18.59525)$. Summing $l(l+1)(|o_{mn}|+|v_{mn}|)10^{-6}$ times the absolute coefficient sum of $J_{mn}$ gives less than $120000$, which bounds both spherical Laplacians in absolute value uniformly for $|e|\le1$. The conformal factor squared in $u$ is $12/(|u|^2+1+|1-u|^2)^2$. Thus (24) applies, and error $10^{-21}$ per coordinate is more than sufficient.

### Two inequalities on the sphere

Set
$$
 F=O(A,B,D)-O(B,D,A),\qquad
 R=V(A,B,D)-V(B,D,A).
$$
Under $A\leftrightarrow B$, $F$ is symmetric and $R$ antisymmetric. Use the ordered values
$$
 (A,B,D)=\frac{(1+x,1-x,2-2h\cos\theta)}{2(2-h\cos\theta)},\qquad
                  0\le x\le1,\quad h=\sqrt{1-x^2}.
$$
For every $0\le\delta\le1$,
$$
\begin{aligned}
F+\delta R\ge{}&1.029+10^{-6}\sum_{j,r}a_{jr}h^r\cos(j\theta)\\
 &+10^{-6}\sum_k b_k
  \big(\min(\delta,k/4)-k/4+(k/4)^2-(k/4)^3/3\big)(2x-x^2)\\
 &+6.543228\big((\delta-1/2)x+x^3/6\big),\\
 F\pm R\ge{}&-1.362\pm 6.856430 x.
\end{aligned}
$$
The nonzero $(j,r,a_{jr})$ are $(2,20,446466)$, $(3,12,559855)$, $(4,3,264638)$, $(5,1,799)$, $(8,1,1149)$, $(8,20,71106)$, $(9,20,66746)$, $(10,20,25431)$. The two weights are $b_1=59482$ and $b_2=338549$.

Here is a finite rational verification specification. Set $x=2a/H$, $H=1+a^2$, $h=(1-a^2)/H$, $\cos\theta=2b-1$, $L=2(2H-(1-a^2)(2b-1))$. Thus $A=(1+a)^2/L$ and $B=(1-a)^2/L$ for $a,b$ in the unit square. For $4\delta=0,1,2,4$, take the first difference of the two sides times $H^{20}L^{12}$. These four polynomials have bidegree at most $(64,22)$. Linearity between these values suffices. For the last two differences multiply by $HL^{12}$, giving bidegrees at most $(26,13)$. For each such polynomial $P$ with bounds $m,n$, recover the bivariate Bernstein ordinates on the unit square. One exact procedure is to interpolate
$$
 (1+i)^m(1+j)^n P\left(\frac{i}{1+i},\frac{j}{1+j}\right)
$$
at the integers $0\le i\le m$, $0\le j\le n$. The coefficient of $i^a j^b$ divided by $\binom ma\binom nb$ is the corresponding Bernstein ordinate. Positive common integer factors can be retained. If all ordinates are nonnegative, stop on that rectangle. Otherwise bisect the second variable, interchange the variables and recurse. A row $v_0,\ldots,v_n$ of ordinates in the split direction has left ordinates $2^{-k}\sum_{j=0}^k\binom kjv_j$, with right by reversing the row before and after this operation. These formulas follow from the binomial theorem. The leaf counts are $15,14,24,19,7,8$ and maximum depths $7,7,8,11,5,6$. The supplied code reproduces the arithmetic.

### Averaging over ordered draws

For the actual neighbor variables $v=u/(u-1)$ exchanges $B,D$, so $\phi_z(u)=\phi_w(v)$. For the comparison variables $u=c'/c$, $v=c/c'$ exchange $A,B$. The difference of the two tests on that comparison is $F+eR$.

At a place and group of positive typical mass $p_g$, use $s$ the quantile of the typical $c$ in the **conditional typical law**, ordered by radius, ties split to give uniform quantiles. First condition the comparison draw $c'$ to be typical too. With $\delta=|s-s'|$ and $\theta=\arg(c'/c)$ set
$$
 x=\frac{\big||c'|^2-|c|^2\big|}{|c'|^2+|c|^2}.
$$
Averaging the two orders gives $F+\delta R$ at the displayed ordered values of $(A,B,D)$. For the angular terms, $h=2|c||c'|/(|c|^2+|c'|^2)$ is a positive semidefinite kernel, by writing it as the inner product of $\sqrt2|c|\exp(-|c|^2 v)$ and the corresponding function for $c'$ on $v>0$. Its powers times $\cos(j\theta)$ are positive semidefinite by tensoring. Their expectations are nonnegative. Given $\delta$, the two ordered quantiles have the law $((1-\delta)t,\delta+(1-\delta)t)$ for uniform $t$. The interval between them expands as $\delta$ increases, so the conditional mean of $2x-x^2$ is nondecreasing. The radial terms with $b_k$ have nonnegative mean by covariance, since $\mathbb E\min(\delta,r)=r-r^2+r^3/3$.

For the last term introduce a third independent typical quantile. For three sorted radii let $a,b$ denote the two successive $x$ values, $c_*=(a+b)/(1+ab)$ the extreme one. The latter equality uses $x=\tanh|\log|c|-\log|c'||$. Then $3\mathbb E(\delta x)=\mathbb E c_*$ by asking whether the third quantile falls between the other two. For $f(x)=x/2-x^3/6$,
$$
 c_*-f(a)-f(b)-f(c_*)=
 \frac{(a+b)(2+ab)\big((a-b)^2(1+ab+a^2b^2)+ab(1-ab)^2\big)}
 {6(1+ab)^3}\ge0 .
$$
Hence $\mathbb E(\delta x)\ge\mathbb E f(x)$. We have proved the lower bound $1.029$ for two typical draws.

Now fix an atypical comparison draw $c'$. Its radius lies either above every typical radius or below every typical radius, because typicality is an interval condition on $-\log|c|$. In the first case the second pointwise bound and linear interpolation give $F+eR\ge-1.362+6.856430 e x$ in the original order. Both $e$ and $x$ are nonincreasing in $s$, and $\mathbb E_s e=0$, so the expectation is at least $-1.362$. In the second case swapping the order changes the sign in front of $e x$, while $x$ is now nondecreasing. The same lower bound follows.

Weight by the probability $p_g$ of testing and average over all places and groups. The comparison expectation is at least
$$
 \mathbb E_g[1.029p_g^2-1.362p_g(1-p_g)]\ge
                  1.029p^2-1.362p(1-p).
$$
A group with no typical draw contributes zero. The upper bound follows from the two grid estimates for typical centers and Cauchy–Schwarz with integrated Dirichlet energy at most $18.596p$. This proves (23).


## 8. Paired cuts force mass into the tail

On each central grid we claim
$$
                      f\le 4 Z_1+5.01(D_1+\delta_0).                \tag{25}
$$
The single cut in [M, §9] gives coefficients $7,12$. The two complementary cuts can be counted together. We also randomize the prediction of the bit.

First fix any prediction, one bit per center. Say an edge is bad if its bit is predicted wrongly or the required equality is lost. Write $e$ for the bad mass and $y$ for the smaller mass of the two prediction classes. We prove
$$
                         y\le3.96 Z_1+5e.                           \tag{26}
$$
Assume $y>5e$. Use each class in turn as the opposing class, of mass $q=y$ or $1-y$. Take the coordinate for which good edges in the other class require equality. For each label $j$ in that coordinate combine all points with that label and all nonopposing centers with that label into a vertex set of selection weight $s_j$. Let $p_j$ be the mass of good edges from opposing centers into its point set, and put $P_q=\|(p_j)\|_2$. If the masses are equal the subscripts still refer to different choices.

For each opposing center two good draws entering the same point set have both point labels equal. By Cauchy–Schwarz over centers, the contribution of those centers to $Z_1$ is at least $P_q^2/q$. The two contributions are disjoint, so
$$
                 Z_1\ge P_y^2/y+P_{1-y}^2/(1-y)
                          \ge(P_y+P_{1-y})^2.                       \tag{27}
$$
Good edges crossing set $j$ have mass exactly $p_j$. Therefore if $e_j$ is the bad crossing mass, (4) gives $p_j+e_j\ge(1-\rho)g(s_j)$.

If some $s_j>1/2$, put $a=1-s_j$. Edges at centers outside this set either cross or are internal to its complement. Applying the internal bound in (4) with the actual center count error, at most $\eta$ times the exterior center mass, gives
$$
                P_q\ge\max((1-\rho)g(a),(1-\eta)q-a^{1.33})-e.     \tag{28}
$$
If all $s_j\le1/2$, let $r$ be the bad mass of the nonopposing class. Its crossing-error vector has norm at most $\sqrt2 r$ since it sums to at most $2r$ with entries at most $r$. The other class costs at most $e-r$, since each of its edges crosses only one set. Internal good edges total $1-q-r$, so $\sum s_j^{1.33}\ge1-q-r-\rho$. For $q\le.7$ it follows that
$$
      P_q\ge \sqrt{(.859-q-r)/9}-e-.415 r.                         \tag{29}
$$
Indeed use $9g(s)^2\ge s^{1.33}-.14s$ for $0\le s\le1/2$ and $\sum s_j\le1$. The factor $(1-\rho)^2$ and the subtraction of $\rho$ fit into the $.001$ rounding in (29).


For clarity, the polynomial verification of that inequality from [M, (36)] goes as follows. Write $x=s^\gamma\le.8$, so $g(s)\ge s(1.2-x)$ by concavity of $1-(1-s)^{1+\gamma}$. When $x\ge.14$, $s\ge.94 x^3$ by $.94^{33}<.14$. The Bernstein coefficients of $8.46x^3(1.2-x)^2-x+.14$ on $[.14,.22]$ and $[.22,.8]$, multiplied by $1000$ and rounded down, are respectively $(26,18,12,8,6,6)$ and $(6,6,109,283,249,33)$. Positivity follows. The remaining $x$ need no check.

If $y\le.3$, take $q=y$. In (28) split at $a=.235y/.3$. Both thresholds exceed or equal $.51 y$ before subtracting $e$, by concavity in $y$ and the two endpoint evaluations. Equation (29) is stronger in this range. Thus $P_y\ge.51 y-e$. By (27) using just its first term we get (26), since $3.96(.51)^2>1$ and $2(3.96)(.51)<5$.

For $.3\le y\le.5$ use (28) with split $a=.235+.855(y-.3)$ in direction $q=y$, or $a=.406$ in the opposite direction. The resulting lower bounds, again by concavity and endpoint evaluation, are respectively
$$
                    .153+.224(y-.3)-e,\qquad .1978-e .
$$
Take the minimum of each with its bound (29), which uses $r$ in direction $q=y$ and $e-r$ in the other direction. Their sum is concave on $.3\le y\le.5$, $0\le e\le y/5$, $0\le r\le e$. It is at least $.112+.565(y-5e)$ at the six vertices. At $e=0$ and $y=.3,.5$ the sum is at least $.2859,.3956$ respectively. At the other four vertices it exceeds $.1129$. This proves (26) by (27) and $4(.112)(.565)(3.96)>1$.

Finally choose predictions independently at the centers with the conditional law of their incident bit. Then $\mathbb E e\le D_1+\delta_0$ by the definition of law 1. If $Y$ is the mass predicting the true minority bit then $\mathbb EY=f$ and $\operatorname{Var}(Y)\le f\max\kappa(q)\le10^{-12}f$. Consequently $\mathbb E y=f-\mathbb E(2Y-1)_+\ge.999 f$. For $f\le1/4$ bound the positive part by $8(Y-f)^2$, and otherwise its expectation by $2\sqrt{\operatorname{Var}(Y)}$. Now average (26) to obtain (25).


## 9. Closing the estimates

Use the following constants.
$$
\begin{array}{c|cccc}
\text{case}&z&d&l&F_0\\\hline
1&.0449&9&.21&101\\
2&.265&3.7&.04&67.65
\end{array}
$$
There is no circular assumption in the use of the unknown bit probabilities in (13). Take
$$
   A=\max\{U,(\mathcal E+\Delta)/z,d_*/d,L_s/l,F/F_0\}.
$$
All terms are finite. We show $A=U$.

Divide (17) by $A$. Put $f'=F/A$, $t'=t_0/A$. In the right sides replace $S/A$ by $101$, $U/A$ by one, $d_*/A$ by $d$, $L_s/A$ by $l$, $T/A$ by $P_0+t'$ and constant positive terms divided by $A$ by the original terms. These are affine upper bounds on the triangle
$0\le f'\le F_0$, $0\le t'\le f'/\tau$. In vertex order $(0,0),(F_0,0),(F_0,F_0/\tau)$ the first upper bounds rounded upward are
$$
  (.019062,.036624,.036634),\qquad (.030335,.210887,.214686).
$$
They are strictly below $5z/6$. The second upper bounds are below $.173,.017$ respectively. Thus $\mathcal E+\Delta<z A$, $L_s<l A$.

If $d_i=dA$ set $R=.35d$ and $x=\mathcal E_{\mathcal C}/A\in[0,z]$. By (18),
$$
        R\le\sqrt{2R(\mathfrak a x+\mathfrak b)}+z-x+.42.
$$
The right side is increasing in $x$ since $\mathfrak a^2 R\ge2(\mathfrak a z+\mathfrak b)$. Yet $R>.42$ and $(R-.42)^2>2R(\mathfrak a z+\mathfrak b)$ in both cases. Therefore $d_*<d A$. In case 1, $F\le101U$ already. In case 2, integrating (25) and using (14) gives
$$
          F/A\le4(2d+l+4(.92))+5.01(d+.92)=67.6262<F_0 .
$$
It follows that $A=U$. Case 1 is impossible by (23), since $U=1$ there. In case 2,
$$
             S=101U,\quad S_R\ge33.35U,\quad d_*<3.7U.             \tag{30}
$$


## 10. Endpoint potentials and a bounded interval of actual differences

We adapt [M, §10]. The determinant in [D] requires sufficiently uniform **actual** differences, not just lower bounds from clipping. We obtain this while lowering the coefficient of the error from $1.05$ to $.51$.

Use
$$
 H_y=\int_{\mathcal R} I_y,\quad C_e=\int_{\mathcal R}I_p I_q,\quad
 F_e=\int_{\mathcal R}\xi_e,\qquad
 A_P=\mathbb E_\mu H_p,\quad A_Q=\mathbb E_\kappa H_q .
$$
Since $b_{pq}$ differs from $|Y_e-\zeta|$ by at most $\xi_e$, the label inequalities before (12) give
$$
 S_R-I_R\le A_P+A_Q\le S_R+2c_{\mathcal R}+I_R<2S.                 \tag{31}
$$
On each point define potentials
$$
               U_{p,v}=-\int_{\mathcal R,v}(1-2\zeta) I_p ,
$$
where the integral includes the grids and levels at $v$, without $\alpha_v$. Set unlisted potentials to zero. On a law-1 path $p,q,r$ with edges $e,e'$ set
$$
 \lambda=\frac{z_p-z_q}{z_r-z_q},\qquad
 T_{pr}=\tfrac12\sum_v\alpha_v |U_{p,v}-U_{r,v}|,\quad
 E_{pr}=\sum_v\alpha_v\left|\log|\lambda|_v-U_{p,v}+U_{r,v}\right| .
$$
Only the error and rotation may depend on the witness $q$. The log ratio is minus the integral of $Y_e-Y_{e'}$ at each place. On $\mathcal R$ approximate $Y_e-\zeta$ by $(1-2\zeta)(I_p+I_q)$ with pointwise error at most $2I_p I_q+\xi_e$. Subtraction cancels the center term. At each place the difference of the two step functions has one sign, so taking the absolute value commutes with integrating on the tail. We obtain
$$
 \begin{split}
 \mathbb E_1 E_{pr}&\le d_*+4c_{\mathcal R}+2I_R,\\
 T_{pr}&\ge\tfrac12\int_{\mathcal R}|Y_e-Y_{e'}|-C_e-C_{e'}-(F_e+F_{e'})/2 .
 \end{split}                                                        \tag{32}
$$

For a path of either law define the nonnegative cost
$$
 B_0=\tfrac12\left(K(e)+K(e')+\tfrac12(F_e+F_{e'})
    +\int_{\mathcal C}(|Y_e-Y_{e'}|+\lambda_e^{\rm loss}+
                                      \lambda_{e'}^{\rm loss})\right).
$$
Here $\lambda^{\rm loss}$ is the equality loss in §3. For distinct ends $\int_{\mathcal R}D_+\le B_0$ by (11). Indeed the outer central score can be negative only on a bit change or loss. The incident central scores have whole integrals zero by (7). We have
$$
   \mathbb E_i B_0\le 8.25\tau/600+I_R/2+d_*/2+.92\le2.771U .         \tag{33}
$$
In law 2, replace $B_0$ on repeats by $H_p$ for the middle point $p$. The result is always at least
$\int_{\mathcal R}(b_{pq}+b_{pq'})/2-H_q-H_{q'}$
by $b_{xy}\le I_x+I_y$. Thus
$$
         2A_Q\ge S_R-I_R-2.771 U-(J/d_P)A_P .                        \tag{34}
$$

In law 1, the inequality
$$
        \max(b_{pq},b_{rq})\ge b_{pr}+I_q-I_pI_q-I_rI_q
$$
holds because the correction can be positive only when $q$ alone misses the chosen label. Writing twice the maximum as sum plus absolute difference gives
$$
    2I_q\le |b_{pq}-b_{rq}|+2I_pI_q+2I_rI_q+2D_+ .
$$
Bound the first term by $|Y_e-Y_{e'}|+\xi_e+\xi_{e'}$. For distinct ends put
$$
    Y_0=H_q-C_e-C_{e'}-(F_e+F_{e'})/2-B_0,\qquad
    Y_1=Y_0-C_e-C_{e'}-(F_e+F_{e'})/2 .
$$
Put both equal to zero on repeats. Then
$$
   Y_0\le\min\left(\tfrac12\int_{\mathcal R}|Y_e-Y_{e'}|,
                         H_q,(H_p+H_r)/2\right),\qquad T_{pr}\ge Y_1.
$$
For the third entry in the minimum use $D_+\ge I_q-(I_p+I_r)/2-I_pI_q-I_rI_q$. For $T_{pr}$ use (32). In particular
$$
     \mathbb E_1Y_1\ge A_Q-4c_{\mathcal R}-2I_R-2.771U-\eta A_Q .
$$

### Recovering true differences

Set $M=10^{16}S$ and $T_c=\min(T_{pr},M)$. For $t\ge M/2$ take the set of both types of vertices with $H_y>t$. Its sum of marginal masses $D(t)$ is at most $4\cdot10^{-16}$ by (31). By (4) its selection weight is at most $D(t)/(1-\rho)$, so its internal mass is at most $10^{-5}D(t)$. Since
$Y_0\le \min(H_q,H_p)+\min(H_q,H_r)$, subtract $M/2$ from each minimum and integrate the excess to get
$$
 \mathbb E_1(Y_0-M)_+\le 2\cdot10^{-5}
                \int_{M/2}^{\infty}D(t)\,dt<.00004 S .
$$
With $T_c\ge Y_1-(Y_0-M)_+$ we conclude by (30)–(34) that
$$
\begin{split}
 \mathbb E_1(T_c-.51 E_{pr})\ \ge\
 &.5 S_R-6.04c_{\mathcal R}-3.52 I_R\\
 &-(1.5\cdot2.771+.51\cdot3.7)U-.00004 S\\
 &-(J/d_P)A_P/2-\eta A_Q >.33 U .
\end{split}                                                        \tag{35}
$$
Here $c_{\mathcal R}\le.75\tau^{.33} S_R+80\tau$ and $I_R\le4\tau$. The coefficient of $S_R$ after substitution exceeds $.19544$ and the repeat terms cost below $10^{-95}U$.

Now $\mathbb E_1 T_{pr}\le A_P<2S$ by the triangle inequality. Discard all paths with $T_{pr}>10^{22}S$. The lost contribution to (35) is at most $2\cdot10^{-22}M$. The retained paths satisfying $T_c-.51E_{pr}\ge.2U$ thus have probability at least $10^{-20}$, by the upper bound $M=1.01\cdot10^{18}U$. Bin their **unclipped** $T_{pr}$ into intervals of width $.01U$. There are fewer than $2\cdot10^{26}$ bins. Some bin $[bU,(b+.01)U]$ has successful paths of mass at least $u_0=10^{-50}$. On all of them
$$
 b\ge .19,\quad E_{pr}\le E_0=(b-.19)U/.51,\quad
 bU\le T_{pr}\le1.1bU,\quad bU>.01+.51E_0.                         \tag{36}
$$
In particular their endpoints are distinct.


## 11. Selecting and testing a table of rotations

We prove the algebraic contradiction, using the larger parameters required by [D],
$$
                 r=10^{11},\qquad D=202r\,2^r<10^{4\cdot10^{10}} .
$$
Here $r$ now counts columns. Fix an embedding of the number field into $\mathbb C$. We first need a table whose rows detect polynomial identities. We give the two-round selection from [M, §11] with the changed constants.

### Two rounds of selection

Mark a pair of points if some successful path in (36) runs from the first to the second. Row and column sets both come from the point side. Start with rows at which the conditional probability of success is at least $u_0/2$. They have total marginal mass at least $u_0/2$, so number at least $N/k^9$.

We use two elementary facts about zero sets. Coprime plane polynomials of degrees $a,b>0$ have at most $2ab$ common points, by Bézout, or by the resultant after a generic linear change of coordinates. A nonzero polynomial of degree $a$ contains at most $a$ entire center curves
$$
                   (z-z_q)(w-w_q)=1 .
$$
Indeed their defining polynomials are irreducible and pairwise nonassociate. On any remaining center curve there are at most $2a$ zeros by substitution of $w=w_q+1/(z-z_q)$ and clearing denominators. Thus the probability conditional on any row that a law-1 endpoint lies in this zero set is at most $a/d_P+2a/d_Q$.

In the first round successively choose $r$ distinct columns, at each step retaining only rows marked with that column. In the second round if needed there will be additional restrictions. At each step we can retain at least a $k^{-5}$ fraction of the current rows. Indeed the restrictions below cost less than $u_0/4$ in successful conditional probability for each row. The successful endpoint masses at distinct points are bounded by $k^4/N$ in §2, and repeats cannot succeed. Thus each row has at least $N/k^5$ allowed marked columns, giving the assertion by averaging.

After round one, if no nonzero polynomial of degree at most $D$ vanishes on all retained rows, keep the table. Use the base field $\mathbb C(z,w)$. Otherwise keep at least a $1/D$ fraction of the retained rows on a single irreducible component $C=0$ of such a polynomial. It has degree $a\le D$ and depends on both variables since the two coordinates are separately injective. Discard the columns and choose $r$ new columns from scratch. Now the base field is the function field of $C$. For the column $(b_j,b'_j)$ put
$$
 L_j=2-(z-b_j)(w-b'_j),\qquad F_j=L_j^2-4 .
$$
Exclude columns on $C=0$. Also exclude first coordinates where $C(b_j,w)$ drops in degree or has a multiple root. There are at most $a+2a^2$ of these by the leading coefficient and intersection with $C_w=0$. Finally exclude all earlier first coordinates and all first coordinates of the intersections $C=F_i=0$ with $i<j$. These cost at most $(1+8a)(j-1)$, by the induction just below.

At a root $C(b_j,w_0)=0$ we have $w_0\ne b'_j$ and $C_w\ne0$. On the local analytic branch through this point the function
$$
       F_j=(z-b_j)(w-b'_j)((z-b_j)(w-b'_j)-4)
$$
has order one in $z-b_j$, while all earlier $F_i$ have order zero. The substitution embeds the function field into Laurent series, since a polynomial coprime to $C$ cannot vanish identically on the branch by the intersection bound. In particular $F_j$ does not contain $C$, proving the induction. Taking the largest index in any nonempty product of distinct $F_j$ shows the product is not a square. The same conclusion in the first-round case uses the order at the line $z=b_j$.

The promised bounds for both rounds hold since
$$
 \frac D{d_P}+\frac{2D}{d_Q}
      +(D+2D^2+(1+8D)r+r)\frac{k^4}{N}<u_0/4,\qquad
                 N/k^{9+10r}>4D^3 .
$$
Indeed $d_Q>10^{10^{11}}$, $d_P\ge N/k^4$ and $N\ge k^L$. Thus in round two we end with more than $2D^2$ rows, so a polynomial of degree at most $D$ vanishing there must vanish in the function field, by the same intersection bound. This verifies the required detection property in both cases.

For each retained pair choose a successful witness. Write $U_{i,v},V_{j,v}$ for row and column potentials and $\lambda_{ij}$ for its rotation. The reciprocal edge relation gives
$$
 \lambda_{ij}+\lambda_{ij}^{-1}=L_j(z_i,w_i),\quad
 \ell_{ijv}:=\log|\lambda_{ij}|_v=U_{i,v}-V_{j,v}+\epsilon_{ijv},
 \qquad\sum_v\alpha_v|\epsilon_{ijv}|\le E_0.                        \tag{37}
$$
Indeed the product of the two differences between the points equals $2-\lambda_{ij}-\lambda_{ij}^{-1}$. Write $T_{\min},T_{\max}$ for the smallest and largest of the differences $T_{ij}$ in (36). We have $T_{\max}\le1.1 T_{\min}$.

### Four exponents and independent signs

The following determinant method with exponents $\{-101,-100,100,101\}$ is from [D]. We include the argument since the source labels it a candidate and since the two prerequisites for applying it were missing from [M].

Adjoin $s_j^2=F_j$ to the chosen base field, and put $X_j=(L_j+s_j)/2$, so $X_j^{-1}=(L_j-s_j)/2$. All squarefree products of the $s_j$ form a basis and each sign can be independently reversed. Indeed when adjoining a root, if a remaining nonempty product $P$ becomes $(a+bs_j)^2$, then $ab=0$, so either $P$ or $PF_j$ was previously a square. Induction gives the assertion using the nonsquare property above.

Set $t=100$, $h=101$, $\mathcal L=\{-h,-t,t,h\}$. Linear relations among $X^a=\prod X_j^{a_j}$ for $a\in\mathcal L^r$ are equivalent to relations among their evaluations on the selected rows with $s_j=\lambda_{ij}-\lambda_{ij}^{-1}$. In fact write all negative powers using the polynomial for $X_j^{-1}$, and multiply a vanishing combination over all $2^r$ sign changes, including the identity. Substituting $s_j^2=F_j$ gives a polynomial of degree at most $202r2^r=D$ by assigning weight two to $s_j$ and one to each variable. If the combination vanishes on the rows this product vanishes in the base field. A field has no zero divisors and the sign changes are automorphisms. Conversely a field relation holds on the rows by reduction in the squarefree basis. The polynomial coefficients are zero in the plane or multiples of $C$ in the curve case. This argument includes singular row points and zero evaluations of $s_j$.

Use the balanced set
$$
 \mathcal A=\{a\in\mathcal L^r:\sum a_j=0\},\qquad
 n_* =|\mathcal A|\ge 4^r/(hr+1).
$$
Indeed split into two equal halves and use symmetry and Cauchy–Schwarz for the multiplicities of the at most $hr+1$ possible half-sums. For a row $i$, subset $I$ and specified exponents $\nu\in\mathcal L^I$ use the vectors
$$
               Z(i,I,\nu)_a=
           \prod_{j\in I}1_{\{a_j=\nu_j\}}\prod_{j\notin I}\lambda_{ij}^{a_j}
                \qquad(a\in\mathcal A).
$$
Let $W_m$ be the span of those with $|I|\le m$, from $W_{-1}=0$ to $W_r=\mathbb C^{n_*}$.

Fix $m=|I|>0$ and $j\in I$. Write $x=\lambda_{ij}$, $Z_b$ for the vector with $\nu_j=b$ and other specifications fixed. Put $S_b(x)=x^{b-1}+x^{b-3}+\cdots+x^{1-b}$ for positive $b$ and $S_{-b}=-S_b$. Modulo $W_{m-1}$ we have
$$
                 \sum_{b\in\mathcal L}x^b Z_b\equiv
                 \sum_{b\in\mathcal L}S_b(x)Z_b\equiv0.              \tag{38}
$$
The first sum drops the specification at $j$. Test against a column annihilating $W_{m-1}$. The resulting zero identity holds at every row point. Multiply back the other specified powers to use the field relation above, then divide these units back out. The field identity now has form $\sum_b X_j^b A_b=0$ with $A_b$ independent of $s_j$. Subtract its sign reversal and divide in the field by $s_j=X_j-X_j^{-1}\ne0$. The result $\sum_b S_b(X_j)A_b=0$ is again polynomial after replacing inverse powers. It can be evaluated at every row including those with $x=\pm1$. This proves the second congruence by duality.


Use matrices
$$
 A_+=\begin{pmatrix}x^t&x^h\\ S_t&S_h\end{pmatrix},\qquad
 A_-=\begin{pmatrix}x^{-t}&x^{-h}\\ -S_t&-S_h\end{pmatrix},\qquad
 R=-A_+^{-1} A_- .
$$
Since $h=t+1$, cancellation in the sums gives $\det A_+=1,\det A_-=-1$. Thus $\det R=-1$ and
$$
                 (Z_t,Z_h)^\top\equiv R(Z_{-t},Z_{-h})^\top
                           \pmod{W_{m-1}}.                           \tag{39}
$$
All inclusions involving these vectors hold over the number field, hence at every place, since they are rank conditions on matrices with entries in that field.

### A basis with controlled imbalance

By (39) we need only positive specifications at each new layer. For fixed $I$ it suffices to scan at most $(hr+1)^2 2^{r-m}$ row points, using all $2^m$ positive specifications per point. Indeed take a basis from the rows of the monomials on the unspecified coordinates over the full alphabet before balancing. Their rank is at most the stated bound by expansion into the $2^{r-m}$ squarefree products with coefficients of degree at most $hr$ in **each** variable. Restricting to balanced exponents and imposing a fixed specification preserves the spanning property.

Scan in order of increasing $m$, then by groups $(i,I)$ from these row points in any fixed order, then lexicographically on positive specifications with $t$ first. Retain a row if independent of those retained so far. We obtain a nonsingular $n_*$ by $n_*$ matrix. Let $M$ be the sum of $|I|$ over retained rows. In each group and at each $j\in I$ let $b_{iIj}$ be the number retained with $\nu_j=t$ minus that with $\nu_j=h$. Put $B_*=\sum_{i,I,j}|b_{iIj}|$. Then
$$
            M\ge.49995 r n_*,\qquad B_*\le .0001 r n_* .             \tag{40}
$$
To see this, take a uniform retained row and consider
$$
 J_1=r-2|I|,\qquad J_2=\sum_{j\in I}\operatorname{sgn}(b_{iIj})
                      (1_{\nu_j=t}-1_{\nu_j=h})
$$
with any fixed sign at zero. For both, and $\theta>0$,
$$
 \mathbb E e^{\theta J_a}\le(hr+1)^3(\cosh\theta)^r
                       \le(hr+1)^3 e^{r\theta^2/2}.
$$
Bound the numerator by summing over all scanned rows. For $J_1$ sum over $I$ with at most $(hr+1)^2 2^r$ rows per subset. For $J_2$ freeze the signs obtained after selection and average over all $2^m$ positive specifications in a group, giving $(\cosh\theta)^m$. Use the lower bound for $n_*$ in both cases. Now $\log((hr+1)^3)<100$, so Jensen with $\theta=.00005$ gives $\mathbb E J_a/r\le100/(r\theta)+\theta/2<.0001$. These means before division by $r$ are $r-2M/n_*$ and $B_*/n_*$.

### Local sign changes and global cancellation

Denote the determinant by $\mathfrak d\ne0$. At place $v$ choose for each group and specified $j$ the sign of $U_{i,v}-V_{j,v}$, choosing positive at zero. For a positive sign keep the two positive indicators at that coordinate and set $r_{iIjv}=1$. For a negative sign use the two negative indicators multiplied as a column by $R$ in (39). Then subtract a multiple of the first resulting function from the second. At infinity orthogonalize the two rows of $R$. At a finite place eliminate the entry in the second row in a position where the first row has maximum modulus. Let $r_{iIjv}$ be the original first row norm, Euclidean at infinity and maximum at finite places. By $|\det R|_v=1$ the entries in the two resulting rows have absolute values at most $r_{iIjv},r_{iIjv}^{-1}$ respectively.

Use the new functions in each specified position of the retained rows. This leaves the determinant unchanged. Indeed (39) holds with arbitrary other exponents specified. By multilinearity the new row modulo $W_{m-1}$ equals the old row plus combinations from the same group earlier in lexicographic order. Even a discarded earlier row lies in the span retained before the current row, as does $W_{m-1}$. The entire change is triangular with diagonal one. At infinity one may use complex scalars.

Each entry of $R$ is a sum of at most $202$ signed Laurent monomials with absolute exponents at most $202$. Bounding both row norms and using the determinant once more gives
$$
     |\log r_{iIjv}|\le202|\ell_{ijv}|+7\,1_{\{v\mid\infty\}} ,
$$
since $\sqrt2\cdot202<e^7$. Now scale the modulus of column $a$ by $\exp(\sum_j a_j V_{j,v})$. These factors multiply to one by sign symmetry of the balanced set. At infinity scale the actual columns, and at finite places insert the factors only in the absolute values of permutation products. By (37) and balance, the log modulus of a scaled nonzero entry in row $(i,I,\nu)$ is at most
$$
  -t\sum_{j\in I}|U_{i,v}-V_{j,v}|+
        h\sum_{j\notin I}|\epsilon_{ijv}|+
        \sum_{j\in I}(1_{\nu_j=t}-1_{\nu_j=h})\log r_{iIjv}.
$$
Indeed the support on specified coordinates forces precisely the chosen signs. Sum over rows. At infinity use Hadamard's determinant bound, costing an extra $n_*\log n_*/2$. At finite places use the largest permutation product. The last terms combine with coefficients $b_{iIj}$. Applying the product formula to $\mathfrak d$ now gives
$$
 2t M T_{\min}\le n_*\log n_*/2+h(rn_*-M) E_0
                       +B_*(202(2T_{\max}+E_0)+7)
$$
because $\sum_v\alpha_v|\ell_{ijv}|\le2T_{\max}+E_0$. By (40), $\log n_*<1.4r$ and $T_{\max}\le1.1T_{\min}$, this implies
$$
   99.99 T_{\min}\le .7+101(.50005) E_0+
                             .0001(202(2.2 T_{\min}+E_0)+7).
$$
Rearranging gives $T_{\min}\le .01+.51 E_0$, contradicting (36). This proves (1) and hence Theorem 1.


## 12. Scope, comparisons and replication

The improved exponent still falls far short of $5/4$, the target discussed in the archive accompanying [M]. For the balanced case the two branches of this partition formula give savings $(B-3)/(3B)$ and $(B-3)/(9L-6B)$ before rounding, in the regime $3L>2B$. Attaining $5/4$ would require both $B\ge4$ and $L\le2B-4$. At the current $B$ the first condition already fails, and the second would require $L\le2.04$. The code budget alone is many orders of magnitude larger. The range in (1) also starts at a much larger minimum richness than is needed for many previous asymptotic bounds. Neither a small-instance comparison nor a uniform gain in numerical constants is intended. For the complementary regime $m\ge n(n-1)$, Chen and Wang's Proposition 1.4 gives the exact answer $m+n(n-1)$.

The closest comparisons in §1 use the stated versions, checked January 1, 2027 UTC. A search of mathematical and public research archives included arXiv, HexagonMath, rStation, Zenodo and public code repositories in English and Chinese. An earlier version of our estimate improved [S] but gave only $10^{-65}$, superseded as a target by the public claim in [M]. The present proof was developed with [M] and [D] in hand. No claim of exhaustive priority or peer review of these manuscripts is made. The [HexagonMath paper on a lower bound](https://hexagonmath.org/pdf/2612.04184v1) addresses the other side of the problem.

Run `python3 check.py` with Python 3.10 or later, standard library and assertions enabled. The finite proof calculations in §§3, 6–9 include rational power bounds, all 334 breakpoints including endpoints in (22), the 63 ordered-gap bounds, the six spherical polynomials and their subdivisions, and the six paired-cut vertices. The script also checks the code sizes, affine bounds, normalized energy, tail margin and final determinant constants. No floating-point comparisons are used to decide the proof inequalities. As separate challenges it evaluates the spherical tests directly at 100 rational inputs, checks 15,354 clipping cases and 90 exact risks on small irregular bipartite graphs, and tests determinant preservation on two 36-row matrices using complete sign orbits and adjacent powers one and two. The latter test includes an instance with 173 earlier discarded rows. It also checks the local change of basis at the actual exponents and at $x=\pm1$.

The accompanying Lean 4.37.1 file uses `Std` and verifies twelve integer or cleared-denominator lemmas. These cover square completion and the sharp scalar multiplier, three clipping steps, the alternating-partition pair count, factorization and positivity for the third ordered radius, the adjacent-power determinant identities, both paired-cut arithmetic steps and the actual-bin implication. The number-field argument, spherical certificate and main incidence theorem are outside its scope.
