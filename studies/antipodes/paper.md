## Abstract

How many adaptive continuous measurements first improve on estimating a vector in the Euclidean unit ball by zero? With batches of $b_1,\ldots,b_s$ parallel measurements the exact condition in dimension $m$ is
$$
                  m < \prod_{j=1}^s (1+b_j).
$$
Necessity allows exact real responses. Sufficiency needs only the signs of responses, even with adversarial additive error strictly below one on the scale $[-1,1]$. We prove a more general criterion in terms of the Krasnoselskii genus for distinguishing antipodes. The case of one measurement per round was settled by Wang. For queries constrained to be 1-Lipschitz and returning signs, at the minimum count $s=\lceil\log_2(m+1)\rceil$ we determine the noise scale for strict improvement. It is of order $\sqrt{2^s-m}/m$.

## What information does a batch return?

A deterministic instrument chooses a continuous map to $[-1,1]^{b_j}$ in round $j$. Every coordinate in a round uses the same earlier history. No continuity is required in the history. We study two observation models.

* In the exact model all real coordinates are returned.
* In the sign model a reading $v$ returns the sign of $v+e$, where $|e|\le\delta<1$ can be chosen separately and adversarially. At zero allow either sign. There are just two answers per coordinate.

The widths $b_j$ are positive integers specified in advance. Let $P=\prod_j(1+b_j)$. With one round of ten measurements $P=11$. With two batches of five it is 36. Ten successive scalar measurements give 1,024. These differences already matter at the modest target of making worst-case Euclidean error strictly less than one on the unit ball. The distinction between that target and arbitrarily accurate reconstruction is essential.

[Krieg, Novak and Ullrich](https://arxiv.org/abs/2412.06468) obtain arbitrary accuracy with $\lceil\log_2 m\rceil+1$ exact sequential measurements in dimension $m$. [Ullrich, Theorem 1 and Remark 6](https://arxiv.org/abs/2610.33781) forces antipodal coincidence for $s$ scalar queries when $2^s\le m$ and asks what happens at $s=\lceil\log_2 m\rceil$ for $m$ not a power of two. In this latter case antipodes can be separated. [Wang, Corollaries 1 and 5](https://doi.org/10.5281/zenodo.25249810) answers the scalar question for the ball and for general compact symmetric sets. On the ball the entropy construction of [Krieg, Novak, Plaskota and Ullrich, Theorem 3](https://arxiv.org/abs/2510.23213) already implies this by covering the Euclidean ball by $m+1$ smaller balls. Radial transfer gives antipodal separation on any norm sphere. We address the tradeoff between parallel and sequential measurements, then the cost of limiting query sensitivity. We do not claim a new scalar entropy theorem.

## The product threshold

Let $K$ be a nonempty compact symmetric subset of Euclidean space avoiding zero. Define its genus $\gamma(K)$ to be the least $d$ admitting a continuous odd map $K\to\mathbb R^d\setminus\{0\}$. Give the empty set genus zero. Distinguishing antipodes means that for every $x\in K$ there is no history admissible both for $x$ and for $-x$.

**Theorem 1.** For either model, antipodes on $K$ can be distinguished if and only if $\gamma(K)<P$. For the Euclidean unit ball of dimension $m$, a worst-case error strictly below one is possible if and only if $m<P$.

### Necessity

We extend the argument of [Ullrich, Proposition 4](https://arxiv.org/abs/2610.33781) from scalar levels to vector levels. Here are the genus facts used below. Closed symmetric subsets have no larger genus. A map witnessing a genus bound on a closed symmetric subset extends coordinate by coordinate to the compact ambient set by the Tietze theorem. Subtracting its reflected value and dividing by two gives an odd extension, still nonzero on a closed symmetric neighborhood of the subset. A finite union has genus at most the sum by concatenating extended maps. For pairwise disjoint compact symmetric sets the maximum suffices by padding to common dimension and defining maps separately.

Let $Z$ be compact symmetric and let $\mu:Z\to\mathbb R^b$ be even and continuous. If all fibers have genus at most $h$, then
$$
                         \gamma(Z)\le(b+1)h.                    \tag{1}
$$
For a nonempty fiber take a neighborhood with the same genus bound. Compactness gives a neighborhood of the corresponding value whose whole preimage lies there. Indeed the image of the compact complement of the interior misses the value. Choose a finite such open cover of $\mu(Z)$ with a Lebesgue number.

Triangulate a box containing the image with arbitrarily small mesh, then take the barycentric subdivision. Color a new vertex by the dimension of its original face, giving $b+1$ colors. Cover the box by the closed regions of maximal barycentric coordinate, one for each new vertex. Equivalently, take the continuous piecewise affine vertex functions on the subdivision and retain the region where the indicated function is maximal. The maximum is positive. Two regions meeting must therefore come from vertices of one simplex, hence from different colors. Every region is within one original mesh diameter of its vertex. With sufficiently small mesh each preimage has genus at most $h$. Use the disjoint-union bound within a color and subadditivity across colors to get (1).

Suppose exact histories distinguish antipodes. We prove $\gamma(K)\le P-1$ inductively. With no measurements only the empty set permits separation. Let the first map be $F$ of width $b$. The coincidence set $Z=\{x:F(x)=F(-x)\}$ is compact symmetric, and $F|_Z$ is even. On each fiber the remaining strategy is fixed up to later answers, and must distinguish antipodes there. Write $P'$ for the product for the remaining rounds. By induction and (1),
$$
             \gamma(Z)\le(b+1)(P'-1).
$$
Extend an odd witness from $Z$ and concatenate it with $F(x)-F(-x)$, nonzero off $Z$. This costs only $b$ more coordinates. Thus $\gamma(K)\le (b+1)P'-1$ as required. An exact strategy can simulate sign queries by fixing zero errors and a tie convention. Thus the obstruction also applies with noisy signs.

The sphere $S^{m-1}$ has genus $m$ by Borsuk–Ulam and the identity map. A common history at $x,-x$ on that sphere forces error at least one for any reconstruction by the triangle inequality.

### Sufficiency

Here is a batch version of selecting a covering ball. Given $P$ continuous scores $f_i(x)$, arrange the indices in a rooted tree with branching $b_j+1$ at level $j$. At the current node of width $b$, let $M_i$ be the maximum score in child $i$ for $1\le i\le b+1$, and $M$ the maximum at the node. Fix any tolerance $\epsilon>0$. Measure in parallel
$$
         F_i(x)=\max\{-1,\ 1-2(M-M_i)/\epsilon\},\qquad 1\le i\le b .
$$
Follow any positive answer, using a fixed tie rule. If none is positive, follow the unqueried child $b+1$. A queried maximizer must answer positive and a loss of at least $\epsilon$ must answer negative. Thus the selected child loses at most $\epsilon$, including for arbitrary allowed errors. The leaf score is within $s\epsilon$ of the original maximum. Only continuity of the scores was used.

Take $m+1$ unit regular simplex vertices $v_i$ in dimension $m$ and scores $f_i(x)=v_i\cdot x$. Pad by duplicates to $P$ if necessary. The simplex contains the ball of radius $1/m$ since each opposite facet has equation $v_i\cdot x=-1/m$. The selected score is at least $\|x\|/m-s\epsilon$. On the sphere it is positive for sufficiently small $\epsilon$, so no history can serve two antipodes. For any $K$ of genus $m$ compose with the normalization of a witnessing odd map. This proves the first assertion.

On the whole ball reconstruct by $v_i/m$ for the selected index. At norm $r\in[0,1]$ the squared error is at most
$$
                r^2+(1-2r)/m^2+2s\epsilon/m .
$$
The maximum occurs at an endpoint. For $m\ge2$ the infimum worst error is therefore at most $\sqrt{1-1/m^2}$. In dimension one a single sign of $x$ with steep continuous clipping and output $\pm1/2$ gives error at most $1/2+\epsilon$. This proves Theorem 1. $\square$

With given total count and number of batches, the product is largest when the widths differ by at most one. Moving one measurement from $b$ to $a$ with $b\ge a+2$ increases $(a+1)(b+1)$.

## What changes with 1-Lipschitz queries?

First assume $s$ sequential signs and $m=2^s-1$. Each query now has Lipschitz constant at most one in Euclidean distance for each fixed preceding history. Its output before contamination is still in $[-1,1]$. We ask for the noise radius at which strict improvement becomes impossible.

**Theorem 2.** For $m=2^s-1\ge3$, strict improvement is possible whenever
$$
          \delta<\frac{1-1/\sqrt{2}}{(m+1)(1-1/\sqrt{m+1})}.        \tag{2}
$$
It is impossible for $\delta\ge1/m$. Without a Lipschitz bound the optimal error as an infimum in the sign model is $\sqrt{1-1/m^2}$ for all $\delta<1$.

### Too few directions at the leaves

We use an elementary spherical covering bound. For at most $m+1$ unit vectors $u_i$ there is a unit $x$ such that $\max_i u_i\cdot x\le1/m$. If zero is not interior to their convex hull, use a separating hyperplane. Otherwise they form a simplex with zero a positive convex combination of the vertices. Choose a vertex with coefficient $a\le1/(m+1)$ and take the outward unit normal to its opposite facet. The common facet value $b$ satisfies $(1-a)b\le a$, giving the bound.

There are at most $m+1$ possible reconstruction vectors. Apply the bound to their nonzero directions. At the resulting $x$ every output has squared error at least $1-1/m^2$, by minimizing over its length. This proves the assertion without a Lipschitz bound together with Theorem 1.

For Lipschitz queries take the exact signs along the path of the interior point $z=\sqrt{1-\delta^2}\,x$. The same path is possible at every point $y$ of the ball with $\|y-z\|\le\delta$. At each step add the difference between the values of the chosen query at $z$ and $y$. It has magnitude at most $\delta$ and preserves the history. If the path outputs zero it fails already at $x$. Otherwise let $u$ be its direction and $a=u\cdot x$. If $a\le0$ use $y=x$. If $0<a\le1/m\le\delta$, take a unit vector $w$ perpendicular to $x$ opposite to the transverse part of $u$. Then
$$
          y=\sqrt{1-\delta^2}\,x+\delta w,\qquad
          u\cdot y=a\sqrt{1-\delta^2}-\delta\sqrt{1-a^2}\le0 .
$$
This $y$ has norm one and forces error at least one.

### A stable binary selection rule

Write $N=m+1$, $t_i=v_i\cdot x$ for regular simplex vertices and $t_i^+=\max(t_i,0)$. We have
$$
      \sum_i t_i=0,\qquad \sum_i t_i^2=(N/m)\|x\|^2,\qquad
      \|t^+\|_2\ge\|x\|/\sqrt m .
$$
Indeed the simplex Gram matrix is $(N/m)$ times the orthogonal projection off the constant vector. The squared norm of the negative part is at most the square of the sum of the positive part, in turn bounded by $m\|t^+\|_2^2$.

Split the current list into equal halves at each step. Let $A,B$ denote the Euclidean norms of the positive scores on the halves. Measure
$$
                      (A-B)/\sqrt{2N/m}
$$
and keep the half indicated by the observed sign. The two-norm vector $(A,B)$ is $\sqrt{N/m}$-Lipschitz, by contraction of positive parts and the reverse triangle inequality on disjoint blocks. The query is thus 1-Lipschitz and vanishes at zero, giving the required range.

If the chosen half has norm $U$, the other norm is at most $U+\delta\sqrt{2N/m}$. The triangle inequality in two dimensions gives
$$
              U\ge\sqrt{A^2+B^2}/\sqrt2-\delta\sqrt{N/m}.
$$
Iterating down the tree leaves one score whose positive part is at least
$$
              a\|x\|-b,\quad
              a=\frac1{\sqrt{mN}},\qquad
              b=\delta\sqrt{N/m}\frac{1-1/\sqrt N}{1-1/\sqrt2}.
$$
In (2) we have $a>b$. On every outer annulus $\|x\|\ge r_0$ with $b/a<r_0<1$, the selected score itself is at least $c=a r_0-b>0$. Output the chosen vertex multiplied by $\min\{c,(1-r_0)/2\}$. On the annulus the squared error is at most one minus the square of that multiplier. Inside it the triangle inequality gives at most $(1+r_0)/2$ in norm. This proves strict improvement. $\square$

The annulus is important. A lower bound of zero on the positive part would give no lower bound of zero on a negative score. The two noise thresholds differ by a factor $(1-1/\sqrt N)/(1-1/\sqrt 2)\cdot N/(N-1)<4$. The theorem gives the scale, leaving the exact constant open.

## One more dimension can change the noise scale

Now take the smallest possible number $s=\lceil\log_2(m+1)\rceil$ of sequential signs for strict improvement. Write $N=2^s=m+k$, so $1\le k\le m$. With 1-Lipschitz queries let $\Delta_m$ be the supremum of the noise levels allowing strict improvement.

**Theorem 3.** For every $m\ge2$,
$$
 \frac{1-1/\sqrt2}{\sqrt{2N\lceil m/k\rceil}}
          \le \Delta_m\le\frac{\sqrt k}{m}.                        \tag{3}
$$
In particular $\Delta_m$ has order $\sqrt k/m$ with universal constants.

For the upper bound use the covering theorem of [Schejter, Corollary 3](https://hexagonmath.org/abs/2612.02491) and [Liu, Lemma 4.1](https://hexagonmath.org/abs/2612.04835). For any $m+k$ unit vectors in dimension $m$ there is a unit $x$ for which every scalar product is at most $\sqrt k/m$. If every output is zero then improvement is already impossible. Otherwise use the possible nonzero output directions, repeating some if necessary. The interior point argument from Theorem 2 now rules out improvement whenever $\delta\ge\sqrt k/m$. This step uses only the number of possible final answers and the Lipschitz constraint.

For a design meeting the same order, split the space orthogonally into $k$ summands of dimensions $m_j$ differing by at most one. Put a unit regular simplex in each, giving $N$ vectors altogether. This construction is classical in sphere covering and direct search, see [Hare, Jarry-Bolduc and Planiden](https://arxiv.org/abs/2112.08212). We will compare sums of squares, without first selecting the winning subspace.

Again take the positive scores on these vectors. Within block $j$ their squared sum is at least $\|x_j\|^2/m_j$ by the preceding calculation, where $x_j$ is the orthogonal component. Thus their combined norm is at least $\|x\|/\sqrt{\lceil m/k\rceil}$. The full analysis map $x\mapsto t$ has operator norm at most $\sqrt{2}$ because each block does. Use any binary bisection of this list, measuring $(A-B)/2$ in each round. These queries are 1-Lipschitz. After $s$ rounds the positive part selected is at least
$$
       \frac{\|x\|}{\sqrt{N\lceil m/k\rceil}}
       -\delta\sqrt2\,\frac{1-1/\sqrt N}{1-1/\sqrt2}.
$$
For $\delta$ below the left side of (3), this is uniformly positive near the unit sphere. The same short output vector as in the previous proof, with the new values of $a,b$, gives strict improvement. Finally $N\le2m$ and $\lceil m/k\rceil\le2m/k$. $\square$

For example, $m=2^s-1$ gives order $1/m$, but increasing the dimension by one allows an additional query under the minimum-count convention. The new budget gives order $1/\sqrt m$ in the new dimension. At 4,095 dimensions Theorem 2 requires $\delta<1/4095$. At 4,096 dimensions Theorem 3 guarantees success at $\delta=0.002$ with thirteen signs. These statements concern normalized absolute noise and an arbitrarily small improvement in worst error. They are not accuracy guarantees for a sensor.

## Checks, comparisons and limits

The entropy comparison in [Krieg et al., Theorems 3 and 7](https://arxiv.org/abs/2510.23213) distinguishes continuous and bounded-sensitivity queries. Directly adding an error per level to the covering radius would miss the order in (3). The positive-score norm loses a geometrically discounted amount per level, and only the final sign history needs to specify a useful direction. [Gao and Gao, Lemma 3.1](https://arxiv.org/abs/2612.22873) halve a list of colors in their recovery result for noisy real measurements. Here the product obstruction permits arbitrary within-batch vectors, and the sharp-order Lipschitz statement limits the observation to the sign of each noisy value.

[Wang, §5, Eq. (7)](https://doi.org/10.5281/zenodo.25249810) obtains strict improvement with $s$ minimum signs for $\delta<1/(4ms)$ using comparisons of maximal simplex scores. The interior perturbation argument is related to Eq. (8) there. Wang's Theorem 3 also separates antipodes for noise up to $1/(3\sqrt m)$ at this same query count. That proof already uses norms of blocks, splitting one coordinate by sign. Antipodal separation alone does not imply strict improvement for the ball. Our construction tracks positive projection energy on a union of simplices and produces an actual output close enough to every consistent point. The covering obstruction shows that at $m=2^s-1$ the two tasks tolerate noise of different orders, since strict improvement is impossible at $1/m$. The leaf bound cannot simply be applied to an unquantized history.

The accompanying finite checks enumerate the noisy sign paths on small, deliberately tied examples and check the simplex and block formulas without sampling any noise law. They also compare the predicted thresholds at adjacent dimensions. A second test works backwards from every leaf with a nonpositive score on a five-level grid in dimensions two through seven. The largest adverse margin along each path is the least noise needed for that leaf. None of the 1,097,331 such paths fell below the sufficient noise bound. Lean checks the batch budget recursion and the real inequalities over rational inputs underlying the tournament, the geometry of the exclusion argument and the reconstruction step. The topological and sphere-covering arguments are on paper.
