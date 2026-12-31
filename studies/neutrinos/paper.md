## Abstract

Neutrino transport calculations often save number densities and fluxes instead of the full angular distributions. Can those numbers force a large crossing of the electron lepton number distribution? We extend the known equal-mass, equal-flux-length calculation of Matsumoto [7, §8.3] to unequal inputs. We give a closed formula for the least possible integrated crossing depth consistent with the two species’ densities and three-dimensional fluxes. It gives the familiar first-order sign test and a sharper quantitative constraint when both fluxes point almost the same way. A finite-dimensional extension uses independently known pressure tensors. In a finite-width beam example both species have identical densities, fluxes and all moments along their common axis. Adding just the full pressures forces at least $87.762\%$ of each species’ mass to remain unmatched in angle. The depth is a diagnostic of the angular distribution. No growth rate or nonlinear flavor outcome is inferred.

## Setting and prior diagnostics

Let $A,B$ be nonnegative finite angular measures on the unit sphere $S^2$, with masses $a,b$ and fluxes $f=\int n\,dA$, $g=\int n\,dB$. Set the speed to one. We use the electron-neutrino and electron-antineutrino angular number distributions with identical heavy-lepton contributions canceled as in Richers [1, equation (3)]. Additional species or energy constraints would require the corresponding input model.

For densities the common mass is $h=\int\min(A(n),B(n))\,d\Omega$. For arbitrary measures use the same definition with densities relative to $A+B$. The positive and negative parts of $A-B$ have masses $a-h$ and $b-h$. A crossing in the integrated sense means that both are positive. Following the scale in [1, equations (21)–(22)], use the dimensionless depth index

$$
D=\frac{\sqrt{(a-h)(b-h)}}{a+b},\qquad a+b>0 .
$$

This is the geometric mean of the two **absolute** signed masses divided by total number. A small or large value alone cannot determine the growth of a mode. Angular information discarded by a closure can radically affect predictions [2, 3]. We minimize $D$ over *all* distributions with the supplied moments. Hence a positive lower bound holds for every compatible distribution, while zero means that the supplied moments permit at least one noncrossing realization.

## A closed form from density and flux

Write $h_*$ for the largest possible common mass, so the least depth is obtained by substituting $h_*$ for $h$. Assume $|f|\le a, |g|\le b$ and put $d=|f-g|$.

**Theorem 1.** Use the following cases in order.

1. If $d\le |a-b|$, then $h_*=\min(a,b)$.
2. If $|f|=a$ and the previous case fails, then
   $h_*=(b^2-|g|^2)/[2(b-g\cdot f/a)]$. Interchange the labels if only $|g|=b$.
3. Otherwise define
   $$
   h_0=\frac{a+b-d}{2},\qquad
   v_0=f-\frac{a-h_0}{d}(f-g).
   $$
   If $|v_0|\le h_0$, then $h_*=h_0$.
4. In the remaining case put
   $$
   \begin{aligned}
   A_0&=(a^2-|f|^2)/2, & B_0&=(b^2-|g|^2)/2,\\
   U&=f/A_0, & V&=g/B_0,\\
   N&=|U-V|, & e&=(U-V)/N,\\
   s&=(a/A_0-b/B_0)/N, & r&=U\cdot e .
   \end{aligned}
   $$
   Then
   $$
   h_*=\left[\frac a{A_0}-sr
     -\sqrt{1-s^2}\,|U-r e|\right]^{-1}.
   $$

This uses the fluxes separately. Signed moments alone give $h_*\le h_0$ in the crossing regime. The sign threshold $d>|a-b|$ agrees with the first-order polynomial check of [1, equation (33)]. We ask for the least **amount** of crossing. For interior inputs the improvement over the triangle bound is strict precisely when the crossing test holds and $|v_0|>h_0$.

### Proof by three balls

A measure of mass $u$ and flux $v$ exists exactly when $|v|\le u$. Two opposite beams along $v$ with appropriately chosen masses suffice, with any axis for zero flux. A proposed shared component of mass $h$ and flux $w$ is therefore possible exactly when

$$
|w|\le h,\qquad |f-w|\le a-h,\qquad |g-w|\le b-h. \tag{1}
$$

Necessity follows by removing that component from each species. For sufficiency construct the shared and two residual measures separately. At the maximum there cannot be additional overlap between the residuals since it could be moved to the common component. Compactness gives a maximum.

Case 1 follows by taking the smaller measure entirely shared and realizing the difference by the same ball criterion. In case 2 all of $A$ sits in direction $f/a$, hence $w=hf/a$. Squaring the third constraint gives the displayed answer. Its denominator is positive since the parallel, fully streaming equality is already covered by case 1. The result is at most $b$, and full overlap of the smaller species is excluded by $d>|a-b|$.

For the interior cases the triangle inequality on the last two balls gives $h\le h_0$. At equality those balls touch at $v_0$. This proves case 3. If $|v_0|>h_0$ the maximum lies strictly below $h_0$. It is positive since both species have strictly interior fluxes and $w=0$ works for sufficiently small $h$.

All three constraints must now be equalities. If the first were slack, moving a short way along the segment from $(h,w)$ to $(h_0,v_0)$ would preserve the other constraints by convexity and increase $h$. If the second were slack, transfer a sufficiently small fraction of the residual $B$ into the common component. This increases $h$, preserves the first and third conditions and keeps the second feasible by continuity. The third case is symmetric.

Thus $w=h u$ for some unit vector $u$. The remaining equations become

$$
h^{-1}=a/A_0-U\cdot u=b/B_0-V\cdot u .
$$

The intersection circle has equation $e\cdot u=s$, with $|s|<1$ because

$$
N^2-(a/A_0-b/B_0)^2
 =\frac{d^2-(a-b)^2}{A_0B_0}>0 .
$$

Conversely each point of this circle yields a feasible $h$. In particular $A_0/(a-f\cdot u)\le(a+|f|)/2<a$, so squaring has introduced no infeasible branch. Maximize $U\cdot u$ on the circle by projecting onto the plane normal to $e$. This gives case 4.

For strictly interior fluxes the same infimum of $D$ holds over smooth densities. Smooth each extremizing component with the same narrow rotational kernel. Its flux is multiplied by a factor $\alpha$ tending to one from below. Give the smoothed distributions weight $1-\eta$ with $\eta=\sqrt{1-\alpha}$. Restore each prescribed flux with the remaining weight $\eta$ using the original species mass and flux $[1-(1-\eta)\alpha] f/\eta$ or its counterpart for $g$. These fluxes tend to the original interior ones, and smooth distributions realize all strict interior values, for example by mixing smooth narrow opposite caps. The retained common mass is at least $(1-\eta)h_*$.

## How much difference can the full flux vectors make?

Take $a=b=1$, $f=(s,t,0)$, $g=(s,-t,0)$ with $s,t\ge0$ and $s^2+t^2<1$. Then

$$
1-h_*=
\begin{cases}
t,&s+t\le1,\\[2pt]
(1-s)/2+t^2/[2(1-s)],&s+t>1 .
\end{cases}
$$

This symmetric formula is already contained in Matsumoto [7, §8.3, p. 27]. In his two matrices put the diagonal entries $(1+s)/2,(1-s)/2$ and the absolute off-diagonal entry $t/2$. Maximizing the trace of the common part gives exactly $h_*$. The following 0.74 calculation illustrates that earlier result.

Write $u$ for the common flux factor and $\theta$ for the angle between the fluxes. Then $s=u\cos(\theta/2)$ and $t=u\sin(\theta/2)$. A strict improvement over the triangle bound requires and is equivalent to
$$
      u>\frac{1}{\cos(\theta/2)+\sin(\theta/2)} .
$$
The threshold is about 0.9535 at 0.1 radians and 0.8786 at 0.3 radians. At right angles it drops to $1/\sqrt2$. A single empirical threshold near 0.9 would miss this angle dependence.

The second case exceeds the signed-only lower bound $t$ by $(s+t-1)^2/[2(1-s)]$. At $s=0.96,t=0.24$, the least unmatched mass is 0.74 on each side rather than the 0.24 implied by the flux difference alone. Nishiyama’s general multivariate bound [4, Proposition 1] gives $t^2/(1-s^2)\simeq0.73469$ here, since the total variance on the unit sphere is fixed by the mean. The symmetric calculation is sharp under spherical support. The unequal-input case is the extension considered here.

A second synthetic example uses masses $1.8$ and $1$, flux factors $0.98$ and $0.97$, and angle cosine $24/25$. These individual mass-ratio and flux-factor values lie in the neutron-star merger ranges reported in [5, §III]. We label the more abundant species first. We do not claim this joint example was measured. The smaller species must have at least $0.10987$ unmatched mass. The bound from $d$ alone is $0.03798$.

There is a related optimization outside neutrino physics. When $a=b=1$, the matrices $(I+f\cdot\sigma)/2$ and $(I+g\cdot\sigma)/2$ use the Pauli matrices $\sigma$. The three balls are the positivity conditions on the common matrix $(hI+w\cdot\sigma)/2$ and the two residuals. Thus the formula also evaluates the two-dimensional state-compatibility program in Brun et al. [6, equations (13)–(14)]. This is a pre-existing formulation. Matsumoto also identifies the region of equality with the simpler bound for two normalized inputs.

## Exact use of a pressure tensor

Suppose the physical second moments $Q_A=\int nn^T dA$ and $Q_B$ are known independently. Introduce

$$
M_A=\begin{pmatrix}a&f^T\\ f&Q_A\end{pmatrix},
\qquad J=\operatorname{diag}(1,-1,-1,-1),
$$

and similarly $M_B$. Here $\succeq0$ means positive semidefinite.

**Theorem 2.** With these moments the maximum common mass is

$$
\max_C C_{00}\quad\text{subject to}\quad
0\preceq C\preceq M_A,\quad C\preceq M_B,\quad
\operatorname{tr}(JC)=0. \tag{2}
$$

The trace constraint enforces unit length. To see exactness, every angular moment matrix is a sum or integral of rank-one terms proportional to $(1,n)(1,n)^T$. Conversely write a positive semidefinite matrix of zero $J$-trace as $LL^T$. The symmetric matrix $L^TJL$ has ordinary trace zero. It has an orthonormal basis of vectors on which its quadratic form vanishes. To construct one, take a unit zero by continuity between eigenvectors of opposite signs, or any unit vector if the matrix vanishes. Restrict to its orthogonal complement, whose trace is again zero, and iterate. Multiplying this basis by $L$ gives a decomposition into rank-one factors $v$ with $v^TJv=0$. Each nonzero factor satisfies $v_0\ne0$ and represents a beam of weight $v_0^2$ and unit direction $v_{\rm spatial}/v_0$. Apply this to the shared component and both residuals as in (1).

Estimator-supplied pressures may fail to match the real radiation field. In that situation (2) certifies only what the estimated tensors imply. It should not be labeled a bound on the true crossing without an error set.

## A finite-width example hidden by every axial moment

Set $s=4/5$, $t=3/5$. Let $P$ be an equal mixture of unit-sphere caps centered at $(s,\pm t,0)$ and $R$ the analogous mixture at $(s,0,\pm t)$. Each cap is uniform over directions with dot product at least $c=999/1000$ with its center. The caps are disjoint since $s^2<2c^2-1$. For $\delta=1/20$, take

$$
A=(1-\delta)P+\delta R,\qquad B=\delta P+(1-\delta)R .
$$

Both have mass one. Every statistic depending only on the axial coordinate $n_x$ agrees, so even knowing the *full axial marginal* permits zero crossing. The actual unmatched mass in each is $1-2\delta=0.90$.

The second moments break this ambiguity. Put $\beta=c(1+c)/2$, $w=(1-\beta)/3$. Uniformity in the cap's axial cosine on $[c,1]$ gives flux $m e_x$ for both distributions and pressure diagonals $(z,u,v)$ and $(z,v,u)$, where

$$
\begin{aligned}
m&=s(1+c)/2,\qquad z=w+\beta s^2,\\
u&=w+\beta(1-\delta)t^2,\qquad
v=w+\beta\delta t^2 .
\end{aligned}
$$

All off-diagonal pressure entries vanish. Average a feasible $C$ over the two transverse sign flips and their interchange, which can also interchange the two species constraints. Its axial block is $\left(\begin{smallmatrix}h&k\\k&y\end{smallmatrix}\right)$ and the transverse entries are both $(h-y)/2\in[0,v]$. Thus $y\ge h-2v$ and $h\le z+2v$. The two axial positivity constraints on $k$ are simultaneously feasible exactly when

$$
m\le\sqrt{h y}+\sqrt{(1-h)(z-y)} .
$$

For $h\ge h_0=2v/(1-z)$ the best permitted $y$ is $h-2v$: the displayed right side decreases for $y\ge hz$, and $h-2v\ge hz$. Consequently the sharp endpoint solves

$$
m=\sqrt{h(h-2v)}+\sqrt{(1-h)(z-h+2v)}. \tag{3}
$$

Over $[h_0,z+2v]$ the right side decreases from $\sqrt z$ to $\sqrt{z(z+2v)}$. We can write it as

$$
\sqrt z\cos\left(\arcsin\sqrt{(h-2v)/z}-\arcsin\sqrt h\right).
$$

The difference of angles increases from zero because $(h-2v)(z-h+2v)<h(1-h)$ in the interior. Here $m$ lies strictly between the endpoint values. Squaring with the correct sign establishes the rational bracket

$$
0.12237972<h_*<0.12237973 .
$$

Thus every realization of the pressure data has more than 0.87762 unmatched mass on each side and $D>0.43881$. The check constructs a matching extremal realization using four common beams and two residual beams per species. A two-moment angular reconstruction that sees identical inputs for the two species and returns identical shapes would give zero in this example.

## Checks and interpretation

For 420 seeded flux pairs, a separate algorithm intersects three planar disks and bisects on the proposed common mass. Projection onto the plane of the two fluxes preserves feasibility. The disk algorithm tests centers and pairwise circle intersections inside all three disks. All branches with strict flux inputs were exercised and agreed with the formula to absolute error below $10^{-8}$. The pressure example uses exact rational arithmetic for the bracket, followed by explicit sums over beams for an independent realization check.

For selected cells, keeping the pressure in transverse directions would let us check the inferred depth against a rigorous minimum. These tests use synthetic distributions and moments. The index omits the evolution of flavor coherence, matter effects, collisions and nonlinear saturation.

## References

1. Richers, [Evaluating Approximate Flavor Instability Metrics in Neutron Star Mergers](https://arxiv.org/abs/2206.08444), equations (3), (21)–(25) and (33).
2. Johns & Nagakura, [Fast flavor instabilities and the search for neutrino angular crossings](https://arxiv.org/abs/2104.04106), §§II–V.
3. Cornelius et al., [Diagnosing electron-neutrino lepton number crossings in core-collapse supernovae](https://arxiv.org/abs/2506.20723), model comparison.
4. Nishiyama, [Lower Bounds for the Total Variation Distance Given Means and Variances of Distributions](https://arxiv.org/abs/2212.05820), Proposition 1.
5. Chakraborty et al., [Machine Learning Detection of Non-Axisymmetric Fast Flavor Instabilities in Compact Objects](https://arxiv.org/abs/2607.12558), §§II–III.
6. Brun, Hsieh & Perry, [Compatibility of state assignments and pooling of information](https://arxiv.org/abs/1310.5325), equations (13)–(20).
7. K. Matsumoto, [A new quantum version of f-divergence](https://arxiv.org/abs/1311.4722v4), §§8.1–8.3 (2018 version).
