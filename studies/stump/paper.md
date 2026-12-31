## Abstract

Split a data set into two clusters using one threshold on one feature, then refit the centers. We determine the worst relative cost of this explanation for sums of $p$th powers of coordinate errors, that is, cost $\sum_j|x_j-c_j|^p$ per point with no outer $p$th root. That convention is what makes the random-coordinate argument work, and it is the convention of the prior work we build on. We give an exact dimension-free optimization in three scalar variables for each side of a tied threshold. For $1\le p\le2$ the worst factor is $1+2^{p-1}$. For every $p>2$ it is strictly larger, and it grows as $(2^{4/3}/18)3^p$ as $p$ increases. We certify the fourth-power factor between $13.4802$ and $13.4803$. A five-feature construction already forces a factor above $13.47999$ with refitted centers.

## Setting and precedents

Take finite weighted data in arbitrary dimension, with nonnegative coordinate-additive cost $\sum_j |x_j-c_j|^p$, $p\ge1$. A single question $x_j\le s$ splits the points into two leaves. Each leaf may choose the best constant center vector. Write $P_p$ for the supremum, over data with positive unrestricted two-center cost, of the best threshold cost divided by the unrestricted cost. The costs are powers, with no outer $p$th root. Rational point weights can equally be implemented by repetitions.

[Dasgupta et al., §4](https://arxiv.org/abs/2002.12538) established the sharp factor two for absolute deviations and the squared error gap from three to four. Their tied-coordinate example underlies our lower constructions. [Esfandiari, Mirrokni and Narayanan, §4](https://arxiv.org/abs/2107.00774) closed the squared error gap at three with a random coordinate and threshold. [Gupta et al.](https://arxiv.org/abs/2304.09743) treat general numbers of leaves. The nearest prior work for general powers is [Gamlath, Jia, Polak and Svensson](https://arxiv.org/abs/2106.16147), 30 June 2021, who use the same cost $\sum_j|x_j-c_j|^p$ with no outer root. For $k$ clusters and every $p\ge1$ they prove an upper bound $O(k^{p-1}\log^2k)$ (Theorem 3) and a lower bound $\Omega(k^{p-1})$ (§5) on the price of explainability. At $k=2$ and fixed $p$ these bounds only say that the price is some constant. We compute that constant. We build on the two-center random cut argument. Our main interest is a sharp law for general powers, especially what changes beyond squared error.

## An exact reduction

For $0\le t\le1$, set $h(t)=(1-t)^p-t^p$ and $g(y)=(1+y)^p-y^p$ for $y\ge0$. Define
$$
 B(t)=\inf_{r,y\ge0,\ h(t)+rg(y)>0}
 \frac{(1+r)(t^p+r y^p)}{h(t)+r g(y)} . \tag{1}
$$
**Theorem.**
$$
 P_p=1+C,\qquad C=\left(\inf_{0\le t\le1}
             [B(t)+B(1-t)]\right)^{-1}. \tag{2}
$$

The parameters have a direct interpretation. In coordinates normalized so that the two centers are zero and one, a point occupies position $t$ on a fraction $1/(1+r)$ of the coordinates and lies a distance $y$ beyond zero on the rest.

The function $B$ is nondecreasing because the numerator increases with $t$ while the denominator decreases. Also
$$
 2^{1-p}t^p\le B(t)\le t^p.
$$
The lower bound uses $g(y)\le2^{p-1}(1+y^p)$ and $(1+r)(t^p+r y^p)\ge t^p(1+r+r y^p)$. For the upper bound take $y=0$ and $r\to\infty$. In particular $C$ is finite and at least $2^{p-1}$.

### Upper bound by a random feature

Use the unrestricted centers $a,b$. Choose a coordinate of positive separation with probability proportional to $|a_j-b_j|^p$. Orient and scale it from $a_j=0$ to $b_j=1$ in normalized units. Use a random threshold with cumulative probabilities
$$
 F(t)=\frac{B(t)}{B(t)+B(1-t)}
$$
on $[0,1]$, extended by zero to the left and one to the right. We only need these values at the finitely many data coordinates and their reflections. Symmetric piecewise-linear interpolation on that finite list gives a continuous distribution avoiding all data ties. This works because $F$ is nondecreasing and $F(1-t)=1-F(t)$.

Consider a point assigned to $a$, and let $Z$ be its normalized coordinate on the random feature. Its chance of switching to $b$ is $f=\mathbb E F(Z)$. Write
$$
 v=\mathbb E |Z|^p,\qquad H=\mathbb E\left(|1-Z|^p-|Z|^p\right).
$$
Its expected excess cost divided by the total powered center separation is $fH$. Its original cost in the same units is at least $v$, since coordinates of zero separation could contribute extra. We show
$$
 fH\le C v. \tag{3}
$$
Coordinates above one may be reduced to one for this inequality, since doing so leaves $f$ unchanged, increases $H$ weakly and reduces $v$.

Hold $f$ fixed and maximize $fH-Cv$ over distributions on this finite list of coordinate values. This is linear with two equality constraints, total mass and mean $F$. An optimum has support at most two. Indeed, with three positive masses there is a nonzero perturbation preserving both constraints, and one can choose a nondecreasing direction for the objective until some mass vanishes.

For nonpositive values $f=0$. For nonnegative values $H\le1$ and $F(t)\le C B(t)\le C t^p$, proving (3). In the mixed case let $t,-y$ have relative masses $1,r$. If $H>0$ then (3) is precisely
$$
 F(t)\le C\frac{(1+r)(t^p+r y^p)}{h(t)+r g(y)},
$$
which follows from (1). The case $H\le0$ is automatic. Reflection gives the same estimate on the other side. Summing and refitting the centers only improves the expected bound. If a sampled cut gives an empty leaf, one can split the whole data set nontrivially with a different feature and use the previous occupied center in both leaves.

### Matching examples for every threshold distribution

Fix $t$ and choose near-minimizers in (1) separately at $t_A=t$ and $t_B=1-t$. Approximate the proportions $\alpha_i=1/(1+r_i)$ by rational numbers, preserving strictly positive
$$
 H_i=\alpha_i h(t_i)+(1-\alpha_i)g(y_i),\qquad
 v_i=\alpha_i t_i^p+(1-\alpha_i)y_i^p .
$$
Choose a common dimension $d$ with all $d\alpha_i$ integral. Type A points have $d\alpha_A$ coordinates equal to $t$ and the others equal to $-y_A$. Type B points have $d\alpha_B$ coordinates also equal to $t$, with the rest $1+y_B$. Use cyclic permutations to make those proportions exact at **every** coordinate. Give each type total weight $1/(\alpha_i H_i)$.

Add two anchors, the all-zero and all-one vectors, with equal weights tending to infinity. Using these centers the reference total cost is
$$
 d\sum_{i=A,B}\frac{v_i}{\alpha_i H_i}.
$$
Every cut separating the anchors places the tied points at $t$ together on one side. The opposite type therefore pays excess at least $d$ with the anchored centers. The points outside the center interval belong on the corresponding anchor side. A cut grouping both anchors has divergent cost. With separate anchors any bounded-cost fit has centers tending to their anchors, so refitting cannot remove the gap in the limit. There are only finitely many induced partitions for these fixed points. The unrestricted optimum is at most the reference cost. Since $v_i/(\alpha_i H_i)$ is the quotient in (1), taking the approximations to their infima gives the reverse inequality in (2). Rounding point weights arbitrarily closely preserves these finite-instance cost comparisons.

## The transition at power two

For $1\le p\le2$ we claim $B(t)=t^p$. In fact $g(y)\le1+2y^{p/2}$. For $0\le y\le1$ the derivative of $g$ is at most $p$ by concavity of $x^{p-1}$, giving $g(y)-1\le p y\le2 y^{p/2}$. The case $p=1$ is immediate. For $y>1$ use $g(y)-1=y^p(g(1/y)-1)$. Also $1-h(t)\ge t^p$. Subtracting $t^p[h(t)+r g(y)]$ from the numerator of (1) now gives at least
$$
 (t^p-r y^{p/2})^2+r y^p\ge0.
$$
Thus (2) gives $1+2^{p-1}$, recovering both known endpoints.

At $t=1/2$ the term $h(t)$ vanishes. Optimizing over $r$ gives
$$
 \frac1{B(1/2)}
  =\sup_{y\ge0}\frac{(1+y)^p-y^p}{(2^{-p/2}+y^{p/2})^2}. \tag{4}
$$
For $y>0$ equality in the inner optimization uses $r=(1/(2y))^{p/2}$. When $p>2$, the numerator rises linearly at zero while the denominator has zero right derivative. The right side is strictly larger than $2^p$. Hence $P_p>1+2^{p-1}$ for every such power.

## Growth at high powers

For $p>2$ put $q=p/(p-2)$ and $S(t)=(1+t^{-q})^{p-2}$ for $t>0$. Hölder's inequality, with equality for the maximizing ratio of the two coordinates, gives
$$
 \sup_{y\ge0}\frac{(1+y)^p}{(t^{p/2}+y^{p/2})^2}=S(t).
$$
Indeed this is the dual norm of $(1/t,1)$ on pairs $(t,y)$ raised to power $p$. Subtracting $y^p$ from the numerator changes the supremum by at most one. Thus (4) gives $C\ge(S(1/2)-1)/2$.

Conversely (1), optimizing its reciprocal separately for the two numerator terms, yields
$$
 1/B(t)\le S(t)+((1-t)/t)^p .
$$
On $1/4\le t\le3/4$ the second term is $o(S(t))$ uniformly since $S(t)\ge t^{-p}$. For $p\ge4$, $1/S(t)$ is convex on $(0,1]$. Differentiating twice gives the sign of $p-1-(q+1)t^q$, which is nonnegative. Hence $B(t)+B(1-t)\ge(2-o(1))/S(1/2)$ in the middle interval. Outside it, one argument is at least $3/4$. From $t(1+y)\le(1+t)\max(t,y)$, or from the preceding supremum, $S(t)\le(1+1/t)^p$. Thus $1/B(t)\le 2(7/3)^p$ on that side, exponentially smaller than $S(1/2)$. It follows that
$$
 P_p\sim \tfrac12(1+2^{p/(p-2)})^{p-2}
       \sim \frac{2^{4/3}}{18}\,3^p .
$$
The second equivalence is the first-order expansion of $\log(1+2^{1+2/(p-2)})$ around exponent one.

## A fourth-power certificate

For $p=4$ take $t=1/2$, $y=31/125$ and $r=65/16$ on both sides. This gives the lower bound
$$
 P_4\ge\frac{33212276369}{2463772869}>13.4802.
$$ We verify the upper bound $13.4803$ by rational inequalities. To certify $W\le B(t)$ it suffices to have $a-W h(t)\ge0$, where $a=t^4$, and
$$
 y^4-4W y^3+c y^2-4W y+a-W\ge0
$$
for all $y\ge0$, with $c\le2\sqrt{a-W h(t)}-6W$. Indeed after cross-multiplication in (1) the constant and quadratic terms in $r$ dominate $2r y^2\sqrt{a-W h(t)}$ by arithmetic-geometric mean. The displayed polynomial bounds the remaining coefficient from below.

Write this quartic as $Q$. For $m=c-6W^2>0$ it has $Q''\ge2m$ everywhere. Thus a single rational $x$ with $4m Q(x)\ge Q'(x)^2$ certifies nonnegativity. The replay uses integer square roots rounded down and exact scaled polynomial arithmetic. On a cell $[u,v]$ of $[0,1/2]$, monotonicity gives the lower bound $B(u)+B(1-v)$ on the sum in (2). The replay checks 1,053 terminal cells against $1/12.4803$, covering the rest by symmetry. Lean verifies the quartic tangency certificate on rational inputs. The real-valued reduction and asymptotic proof are written arguments.

A separate small test uses five coordinates, anchors zero and four in every coordinate, and five permutations of $(2,-1,-1,-1,-1)$ with their reflections about two. It enumerates the cuts. Each anchor has weight $10^{42}$, forcing any competitive refitted center within $10^{-9}$ per coordinate of its anchor. Bounding the remaining cost change by the derivative gives a ratio above $13.47999$ even here.

These are worst-case ratios over dimensions and data sets. They do not predict typical losses in a particular data set or prices for deeper trees. The large weights isolate an obstruction to a single feature threshold.
