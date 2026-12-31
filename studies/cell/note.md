> **Scope of this earlier working note.** The five sizes are optimal for one target, shape distribution, distortion limit and search window. At the square parent the winning list fails and size 418 works. The separate scaling bound is conditional and its priority remains unchecked. See the [revised paper](paper/paper.tex) and the [review](review.md).

# Five sizes suffice to fit nine out of ten model crystals

A two-dimensional crystal repeats the same small building block. A simulation groups many of these blocks into a larger repeating cell. Suppose a workflow needs a triangular array of repeat points. Which cell sizes should it support if it can tolerate at most 1% stretch and use 400 to 450 blocks?

For a specified distribution of starting shapes the best single size is **432**. The best five are **420, 424, 432, 440 and 450**. Five is the minimum to cover 90%. We tested all possible lists of up to five sizes, enclosing their performance over a continuum of shapes.

The concrete result is a finite computer-assisted calculation. The deeper question asks what happens as the size budget grows and the strain tolerance tightens. For that we give a conditional theorem using prime averaging and the Ramanujan bound. Priority and the proofs remain open to independent review.

## 1. The experiment

A parent lattice has basis $1,z=x+iy$. We identify rotations, overall scale and changes of integral basis. Represent its shape in the standard modular region $|x|\le1/2$, $x^2+y^2\ge1$. The test population has $y\le3$ and probability proportional to $dx\,dy/y^2$. Its unnormalized area is $(\pi-1)/3$. This natural geometric benchmark is **not a measured distribution of materials**. Most real materials have additional constraints and often have extra symmetry.

At size $n$ we consider every index-$n$ sublattice, including all composite indices. The triangular target $w=1/2+i\sqrt3/2$ has its area adjusted to the candidate area. Angles between the target and parent are free. We minimize the larger principal stretch minus one under an area-preserving linear deformation. If $D$ is the hyperbolic distance between the two shapes on the modular surface, the optimal stretch excess is

$$ \epsilon=e^{D/2}-1. $$

Indeed, for fixed matched bases, normalize each to determinant one. The map between them has singular values $s,1/s$ with $s\ge1$. Half the squared Frobenius norm is $(s^2+s^{-2})/2=\cosh D$ on the upper half-plane. Minimizing over basis changes gives the quotient distance. For a reduced shape the nearest triangular vertex is on the same side of the imaginary axis. This follows by reflecting into the standard half-domain chamber, bounded by $x=0$, $x=1/2$ and the unit circle. Reflections preserve the triangular vertex orbit and folding cannot increase distance to a point of the chamber.

## 2. Finite optimality certificate

| Allowed choices | Unique best list | Fraction within 1% |
|---|---|---:|
| One | 432 | 40.28814–40.28953% |
| Two | 420, 432 | 65.30723–65.31052% |
| Three | 420, 432, 450 | 79.12181–79.12494% |
| Four | 420, 432, 440, 450 | 87.26404–87.26660% |
| Five | 420, 424, 432, 440, 450 | 91.95957–91.96061% |
| All 51 | Every integer from 400 to 450 | 99.87811–99.87889% |

The best five list uses 5,683 possible sublattices across those sizes, compared with 35,989 across all 51. We optimized the **number of distinct sizes**, which may be useful when each size has separate setup costs. This is neither a timing benchmark nor a demonstration of cheaper atomistic calculations.

**Turn the search around.** Every determinant-$n$ integral matrix acts by an isometry of the upper half-plane. Its inverse has the same action as its integral adjugate, also of determinant $n$. A starting shape works exactly when it is within radius $r=2\log(1.01)$ of an index-$n$ image of the triangular shape. This allows a single computation to test every starting shape.

Take the first vector $u=a+c w$ and the second $v=b+d w$ with $ad-bc=n$. Rotate both by multiples of 60 degrees to arrange $a,c\ge0$. With $s=a^2+ac+c^2$, all centers have coordinates

$$ X=\frac{(2a+c)b+(a+2c)d}{2s},\qquad Y=\frac{\sqrt3 n}{2s}. $$

The disk is Euclidean with center $(X,Y\cosh r)$ and radius $Y\sinh r$. Any disk meeting our population has $\sqrt3 e^{-r}/2\le Y\le3 e^r$ and $|X|\le1/2+3 e^r\sinh r$. Thus it is safe to keep $n/4\le s\le1.05n$ and $|X|\le0.6$. For each first vector a solution exists iff $g=\gcd(a,c)$ divides $n$. Every other solution shifts $X$ by an integer multiple of $1/g$. This is the complete enumeration in centers.py. All disk bounds are dyadic integers rounded outwards. Here $e^r=(101/100)^2$ makes the only square roots elementary.

**Rule out inferior lists.** In coordinates $(x,t=1/y)$ the measure becomes ordinary area. grid.cpp marks every square of side $1/2048$ that might intersect a valid disk in the domain. It takes the union of these supersets by bit operations for 51 singles, 1,275 pairs, 20,825 triples, 249,900 fours and 2,349,060 fives. Even the largest four-size outer bound is below 88.39%. For efficiency each group uses a trial cutoff. We verify retrospectively that every discarded upper bound lies below an exhibited lower bound. Only 34 lists require refinement.

**Resolve the survivors.** In each vertical slab, use the nearest possible horizontal offset to enclose the entire disk slice and the farthest possible offset for an interval inside every slice. Clip both to the population, transform to $1/y$ and merge overlaps. enclose.cpp uses a scale of $2^{30}$ and integer square-root checks. We used $2^{18}$ slabs for the contenders and up to $2^{20}$ for the final bounds. Every winner's lower bound beats all its rivals' upper bounds. The upper bound for any other five is 91.87181%. certificate.py checks these strict gaps by rational arithmetic, enclosing $\pi$ by Machin's formula.

**Try to break the result.** A second implementation enumerated sublattices in the forward direction, reduced Gram matrices over integers and checked squared inequalities. It agreed for 5,100 parent-size tests. The calculator also passed 264 comparisons against complex modular reduction. A square parent needs 1.943% stretch on the five-size list but only 0.138% at 418. Thus switching the benchmark to a distribution dominated by squares would change the answer. Requiring a predetermined physical side length, angle of registry, atomic basis or a different strain tensor would also change the optimization.

## 3. How many sizes should a larger search need?

Here is the mathematical claim that depends on the release. Fix a budget multiplier $B>1$, a target shape $w$ and a compact positive-area population $K$ in the modular surface. Restrict the allowed indices to primes in $[P,BP]$. For any fixed required fraction strictly between zero and one, write $m(P,r)$ for the minimum number of distinct prime sizes that cover that fraction of $K$ within hyperbolic distance $r$. For $r=P^{-\alpha}$ with $1/2<\alpha<1$, we propose

$$ m(P,r)\asymp\frac{1}{P r^2}. $$

So, within this regime, halving a small tolerance at a fixed large budget changes the scale of the list by a factor of four. This is a scaling law with unspecified constants. It does not predict the five finite optima. If composite indices are also allowed the same exponent $2\alpha-1$ holds up to subpower factors. The prime restriction isolates the effect of the mathematics. In the finite benchmark the nine primes cover 80.59% and the five best choices are all composite.

### Input hypotheses

Use classical Ramanujan at the finite places for level-one Maass cusp forms and the critical-line assertion for their standard GL(2) L-functions and for the Riemann zeta function. See [the release's stated results](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37637), its [Hecke eigenvalue clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31040-L31049) and the [classical forms conjunction](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31131-L31132). We explicitly assume their intended classical meaning. No part of this downstream proof has been checked in Lean.

### Proof of the conditional estimate

Use probability area on the whole modular surface. The $p+1$ candidates of prime index $p$ are $pz$ and $(z+b)/p$ with $0\le b<p$. Let $A_p$ average over them. The integral of $A_p f$ is that of $f$ by the self-adjoint Hecke correspondence. Hence the covered area per prime is at most $C P r^2$, proving the lower bound by a union estimate. An arbitrary $n$ has $\sum_{d|n}d\le n^{1+o(1)}$ candidate sublattices, giving the lower exponent even without a primality requirement.

For the upper bound let $f$ be a nonnegative smooth bump in the radius-$r$ target ball with mean $\mu\asymp r^2$, norm $\|f\|_2\ll r$ and $\|\nabla f\|_2\ll1$. Such bumps also exist at the orbifold points by radial averaging. Choose a nonzero nonnegative smooth weight $W$ supported inside $(1,B)$. Draw primes independently with probabilities proportional to $(p+1)\log p\,W(p/P)$. Let $A$ be the expected averaging operator. We use the following decomposition on $K$,

$$ Af=\mu+L f+R f,\qquad |Lf|\ll_K P^{-1/2}\mu,\qquad \|Rf\|_2\ll\frac rP\log(P/r). $$

Here is why the extra term $L$ is essential. By the modular spectral expansion, on cusp forms the multiplier of $A_p$ is $\sqrt p\,\lambda_j(p)/(p+1)$, while on Eisenstein series it is $\sqrt p\,(p^{it}+p^{-it})/(p+1)$. The normalizing sum is $\asymp P^2$ by the prime number theorem. On the cuspidal spectrum the smoothed explicit formula gives

$$ \left|\sum_p W(p/P)\log p\,\sqrt p\,\lambda_j(p)\right|
 \ll_W P\log(P(2+|t_j|)). $$

In detail apply Mellin inversion to $-L'/L$ with test $u^{1/2}W(u)$ and take out $\sqrt P$. Each critical zero contributes $O_N(P(1+|\mathrm{Im}\,\rho|)^{-N})$ for every $N$. The standard unit-interval zero count is $O(\log(2+|t_j|+|\mathrm{Im}\,\rho|))$ at fixed degree and level. Trivial zeros and the shifted integral are bounded by the same estimate using the functional equation, or one can use the completed explicit formula with its gamma integrals. Removing prime powers costs $O(P)$ by Ramanujan and the elementary Chebyshev bound. A finite number of low spectral parameters only changes the constant.

For the continuous spectrum use the same formula for the two shifts of zeta. In addition to the error, the poles give the numerator terms

$$ P^{3/2+it}\widehat W(3/2+it)+P^{3/2-it}\widehat W(3/2-it), $$

where the Mellin transform is

$$ \widehat W(s)=\int_0^\infty W(u)u^{s-1}du. $$

These terms are too large for the previous operator norm argument. Instead integrate their multipliers against the Eisenstein kernel on the two compact sets containing $K$ and the bump support. Rapid decay of the Mellin transform beats the polynomial growth of the Eisenstein series there. The resulting kernel is uniformly $O_K(P^{-1/2})$, giving the claimed local estimate for $Lf$. For the remaining spectrum use Plancherel and the following inequality for real $t$.

$$ \log(2+|t|)\ll\log(2/r)+r\sqrt{1/4+t^2}. $$

Bound the low spectrum separately. This proves the estimate for $R$.

Let $A^{(m)}$ average $m$ sampled operators. On the orthogonal complement of constants, Ramanujan and the explicit Eisenstein multipliers give $\|A_p\|\le 2/\sqrt p$. Independence therefore yields

$$ \mathbb E\|(A^{(m)}-A)f\|_2^2\ll\frac{r^2}{mP}. $$

On every missed parent the sampled average is zero. For large $P$ the continuous main term is at most $\mu/2$ in absolute value there. Squaring and integrating, the expected missed fraction of $K$ is

$$ \ll_K \frac{\log^2(P/r)}{P^2r^2}+\frac1{mPr^2}. $$

The first term tends to zero for $\alpha<1$. Choose $m$ a sufficiently large constant times $1/(Pr^2)$ and remove repetitions. Some list achieves the required coverage. This proves the upper bound. A greedy version that adds the largest still-uncovered area has the same order. If a witness covers fraction $q'$ above the goal $q$, each step gains at least $(q'-q_{\rm current})/m$ until the goal is reached.

### Additional numerical stress tests

We also compared the largest eligible prime with the closest triangular shape available across the prime band $[P,1.125P]$ for seven budgets from 100 through 6,400. The same 4,096 random parents were used at each scale. At $P=400$, 708 passed the 1% test at 449 alone and 3,222 passed across the nine primes. The enclosed population fractions are 16.51% and 80.59%. We report the full series including cases where few primes were available. The asymptotic argument does not treat the candidates as independent random shapes.

For an optional physical proxy take the unit-area periodic image sum $E_s(z)=\sum' y^s/|a+bz|^{2s}$ at $s=3/2$. The prime on the sum omits zero. The triangular lattice minimizes this energy by the classical [theta minimization theorem](https://doi.org/10.1017/S0017089500007047). Its order-three stabilizer forces a zero gradient and isotropic Hessian. The hyperbolic Laplacian with geometric sign gives $s(s-1)E_s$, so the excess relative to the equal-area triangular minimum is $3D^2/16+O(D^3)$. The observed median of excess divided by squared distance at the largest band is 0.187502. The sum compares shapes at equal area. Absolute interactions also depend on area and on the material.

## 4. Prior art and remaining questions

[Stradi and colleagues](https://arxiv.org/abs/1702.00933) study strain when matching two material surfaces. [Alaei and Oganov](https://arxiv.org/abs/2410.14356) search across cell sizes for exchange calculations. [Clozel, Oh & Ullmo](https://doi.org/10.1007/s002220100126) establish Hecke equidistribution. [Jana & Kamber](https://arxiv.org/abs/2211.05106) study optimal Diophantine exponents using powers of a fixed prime and discuss covering. [Chiu's earlier covering paper](https://doi.org/10.1006/jnth.1995.1077) needs a direct comparison. We located the citation but could not inspect its full text. The exact bounded population optimization and the number of distinct prime indices needed in a moving band are the priority questions. The numerical bounds are open to independent reproduction.
