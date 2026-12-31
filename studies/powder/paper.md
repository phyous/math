## Abstract

Can a radial diffraction pattern separate two crystal families when the lattice spacing of each has an unknown distribution? We pose this question in our own two-dimensional scale-mixture model for square and triangular reciprocal lattices, based on the radial data of Baake, Frettlöh and Grimm [1]. We obtain a sharp finite measurement limit only for $R<5/2$. If the first squared radii lie in $[1,R]$, the least sufficient upper squared radius jumps from $2R$ to $9R/4$ at $R=2$, to $200R/81$ at $R=9/4$, and to $5R/2$ at $R=200/81$, for $R<5/2$. At every smaller cutoff even two pure samples can mimic each other. The inverse on the stated range is bounded in total variation. For arbitrary compact scale ranges, Theorem 2 applies the distinct-zero result of Bombieri and Perelli [2] to the characters modulo four and three to give full-pattern uniqueness. We also quantify the oscillatory artifacts of a wrong single-phase inversion. Only their upper growth bound invokes a Riemann hypothesis.

## Radial data with a distribution of spacings

A square array gives diffraction rings at squared radii proportional to $u^2+v^2$. A triangular array gives $u^2+uv+v^2$ after normalization. Take an incoherent, uniformly oriented population of ideal planar lattices of these two types. A phase here means one lattice family. Exclude the origin, assume a single scatterer per primitive cell and work with total intensities on rings, after correction for known response factors. Let $x$ be the first squared radius of a grain population, proportional to the inverse square of the real-space spacing with a family-dependent constant. Absorb multiplicity of the first reflection and scale-dependent overall intensity into nonnegative finite measures $A,B$ on $x$. Their masses need not be known or equal.

Write $D_a$ for pushforward by $x\mapsto ax$, so $(D_a C)(E)=C(E/a)$. The observed measure is
$$
 Y=\sum_{n\ge1}D_n\{s(n)A+h(n)B\}.
$$
Here $s(n)$ and $h(n)$ count the integer pairs at level $n$ divided by 4 and 6 respectively. This is a scale-mixture version of the powder model in [1, Eq. 5 and Theorem 1]. The measures can have densities, atoms, or both. A powder of crystallites with shape-dependent broadening or with an unknown basis need not follow this model.

## Exactly how far to measure

**Theorem 1.** For support in $[1,R]$, observing the whole measure on the **closed** interval $[1,M]$ suffices for unique recovery of both measures if and only if $M\ge M_*(R)$, where
$$
 M_*(R)=\begin{cases}
  2R & 1\le R<2,\\
  9R/4 & 2\le R<9/4,\\
  200R/81 & 9/4\le R<200/81,\\
  5R/2 & 200/81\le R<5/2 .
 \end{cases}
$$
On each range, total variation of the two errors added together is at most 7,012 times total variation of the data difference on this interval. This deliberately loose constant concerns two exact model outputs. The variable is **squared** radius. At $R=9/4$, for instance, it suffices to measure out to $\sqrt{50/9}$ times the smallest allowed first radius. No finite formula is asserted beyond the stated ranges.

### Reduction to six indices

Apply all calculations to signed differences of two possible pairs. Through $M_*$ we are below 7. Enumeration gives $(s(1),\ldots,s(6))=(1,1,0,1,2,0)$ and $(h(1),\ldots,h(6))=(1,0,1,1,0,0)$. Since $D_a D_b=D_{ab}$, up to this measurement limit we have
$$
 Z=(I-D_2-2D_5)Y=A+WB,\qquad
 W=I-D_2+D_3+D_4-2D_5-D_6 .
$$
This row operation is invertible on every initial interval because its constant term is one and all other dilations increase scale. Let $P_J$ denote restriction to $J$, $P=P_{[1,R]}$, and $\epsilon=\|Z\|_{[1,M_*]}$ in total variation. Then $\epsilon\le4\|Y\|_{[1,M_*]}$.

For $R<2$ use the interval $[2,2R]$ in $Z$. After rescaling it reads $-B+PD_{3/2} B$. The square of $PD_{3/2}$ on this support vanishes, as $(3/2)^2>R$. Hence $\|B\|\le2\epsilon$, and $A=PZ-B$. Two unit atoms at $R$, one pure sample of each type, agree until $2R$ itself.

### Reading the outer bands

Now suppose $2\le R<5/2$. Split off $C=P_{[1,R/2]}B$. Restricting $Z$ to $(R,2R]$ and rescaling gives
$$
 B=C+TB+E,\quad T=P(D_{3/2}+D_2),\quad
 E=-D_{1/2}P_{(R,2R]} Z .
$$
Indeed the two images in $T$ start strictly beyond $R/2$ and $2R<5$. We have $T^2=PD_{9/4}$ and $T^3=0$. Thus
$$
 B=B_0+H,\quad B_0=(I+T+T^2)C,\qquad
 H=(I+T+T^2)E,\quad\|H\|\le4\epsilon .
$$
Write $C_1$ for the part of $C$ at or below $4R/9$ and $C_2=C-C_1$. Explicitly,
$$
 B_0=C+D_{3/2}C+D_2C+D_{9/4} C_1.
$$
Divide the last observation band by five. Put $a=M_*/5$ and let $P_a$ restrict to $(2R/5,a]$. The remaining data are
$$
 J=D_{1/5}P_{(2R,M_*]}(Z-WH)
   =P_a(D_{9/10}C_2-2C+D_{6/5}C).
 \tag{1}
$$
Indeed, multiply $W$ by the four terms of $B_0$. The products at scales 3 and 4 cancel. The coefficients at $9/2,5,6$ are respectively $C-C_1,-2C,C$. All other products lie at or below $2R$ or start at $27/4$ or later. Thus $\|J\|\le29\epsilon$.

### How the last reading determines the missing scales

First recover $C^+=P_{(a,R/2]}C$. When $a=R/2$ it is zero. Otherwise $a$ equals $9R/20$ or $40R/81$, so for any set $E\subset(a,R/2]$ the set $0.9 E$ lies in the observed band. The factor $6/5$ cannot contribute there, since $0.45R<1.2$. Hence
$$
 C(E)=J(0.9E)+2C(0.9E).
$$
If $0.9t\le4R/9$ for a point $t\in E$, we must be in the range $R<9/4$, and $0.9t<1$. On the rest of $E$, call it $E'$, $0.81 E'$ lies in the observed band above $2R/5$ and strictly below 1 because $R<200/81$. Therefore
$$
 C(E)=J(0.9E)+2J(0.81E').
$$
The second argument is at most $0.405R$ and the first is strictly above it. This gives $\|C^+\|\le2\|J\|$.

Since $C$ is supported strictly above $2R/5$, the full reconstruction equation is
$$
 C=C^+-J/2+\tfrac12 P_a(D_{9/10}C_2+D_{6/5} C).
$$
The two positive operators inside the projection take mass from disjoint source regions. The first uses scales above $4R/9$. The second is seen only at scales of origin at most $5R/12$. Thus after the factor $1/2$ the operator norm in total variation is at most $1/2$. Iteration recovers $C$, with $\|C\|\le5\|J\|$. Consequently $\|B\|\le584\epsilon$, and $A=PZ-B+PD_2B$. Adding the two error bounds gives at most $1753\epsilon$, as claimed. The proof acts directly on measures without discretizing the support.

### Why shorter scans can fail

Write $\delta_x$ for a unit atom at $x$. For the second, third and fourth ranges respectively, take
$$
\begin{aligned}
 C &= \delta_{R/2},\\
 C &= \delta_{4R/9}+2\delta_{40R/81},\\
 C &= 16\delta_{0.5R}+8\delta_{0.45R}+4\delta_{0.405R}\\
   &\qquad +2\delta_{0.486R}+\delta_{0.4374R}.
\end{aligned}
$$
The decimals are exact. In the last case the smallest scale $0.405R$ reaches 1 precisely at the new breakpoint. Compare the **pure triangular** sample $B_0$ with the **pure square** sample $B_0-D_2C$, which is also nonnegative. They match through $2R$ by construction since $PWB_0=B_0-D_2C$ and the middle-band equation is satisfied.

For the second range the first nonzero term in (1) is at $9R/20$. For the third, the contribution from $40R/81$ cancels the negative term at $4R/9$, leaving the first discrepancy at $40R/81$. For the last, the four successive moves by factors $0.9,0.9,1.2,0.9$ link the displayed scales in order. Each weight cancels twice the next, leaving only the initial discrepancy $-32$ at $R/2$. Multiplication by five restores the original scan coordinates. Undoing the row operation preserves the first discrepancy.

For example, at $R=9/4$ the square sample has weights $1,2,1,2,1$ at $1,10/9,3/2,5/3,9/4$. The triangular sample uses those weights plus 1 at 2 and 2 at $20/9$. They agree throughout the scan until $50/9$. These are intensity weights. Extra information about the amount of each phase could rule out such pairs.

## Arbitrary compact scale ranges

**Theorem 2 (application of Bombieri and Perelli [2, Theorem 1]).** Without any fixed upper bound on $R$, the complete noiseless pattern uniquely determines both compactly supported measures in $(0,\infty)$.

For $j=4,3$ let $\chi_j$ be the primitive real nonprincipal character modulo $j$, and put $L_j=L(s,\chi_j)$. The shell counts satisfy
$$
 s(n)=\sum_{d\mid n}\chi_4(d),\qquad h(n)=\sum_{d\mid n}\chi_3(d).
$$
Indeed, in the Gaussian and Eisenstein integer rings the norms are the two quadratic forms, with a sign change of one coordinate for the latter. Both rings are norm Euclidean. Unique factorization gives $e+1$ choices above a split prime of exponent $e$, one above a ramified prime, and one or zero according to even or odd exponent at an inert prime. These are precisely the local divisor sums. Dividing out units gives the stated normalization.

Write $\widehat A(s)=\int x^{-s}\,dA(x)$ and similarly for $B,Y$. For $\Re s>1$ absolute convergence gives
$$
 \widehat Y(s)=\zeta(s)(L_4\widehat A+L_3\widehat B).
$$
If the pattern difference vanishes, $L_4\widehat A=-L_3\widehat B$ identically by analytic continuation. By Bombieri and Perelli [2, Theorem 1, pp. 272–273, including the discussion of Fujii], the sum of the **positive multiplicity excesses** of the zeros of $L_4$ over $L_3$ up to height $T$ in the critical strip is $\gg T\log T$. These are distinct primitive Dirichlet functions of the same degree. The prime orthogonality in their hypothesis B follows from the prime number theorem in the fixed progressions modulo 12. Their density hypothesis D is known for Dirichlet functions. No Riemann hypothesis is required.

Every excess must be absorbed by $\widehat B$. But a compact interval of log scales gives an entire transform of exponential type. Unless identically zero it has only $O(T)$ zeros with multiplicity in a disk of radius $T$, by Jensen's formula centered at any nonzero value and applied at twice the radius. Hence $\widehat B$, and then $\widehat A$, vanish identically. Fourier uniqueness on log scale finishes the proof.

## What fitting the wrong lattice leaves behind

Suppose we force a square-only inversion. The unique locally finite output bounded away from zero in scale is the formal solution
$$
 U=A+\sum_{n\ge1}w(n)D_n B,\qquad
 \sum_{n\ge1}w(n)n^{-s}=L_3/L_4 \quad (\Re s>1).
$$
The sum is locally finite and its coefficients follow by division in increasing index. A real fit constrained to nonnegative distributions might instead return a residual. Here we quantify the signed artifact of exact inversion. Fix any $d>0$ and put
$$
 G(X)=\int \exp\left(-\frac{\log^2(x/X)}{2d^2}\right)\,dU(x).
$$

**Theorem 3.** For any nonzero compact triangular component, $G(X)$ exceeds $c\sqrt X$ and falls below $-c\sqrt X$ along two unbounded sequences for some $c>0$. With no such component it decays faster than any power. Assuming the generalized Riemann hypothesis for $L_4$, $G(X)=O_\eta(X^{1/2+\eta})$ for every $\eta>0$. The roles can be reversed with the corresponding hypothesis for $L_3$.

Indeed $|w(n)|$ is bounded by the divisor count by multiplying the absolutely convergent Euler products. Integrating $G(X)X^{-s}\,dX/X$ over $(0,\infty)$ initially for $\Re s>1$ gives
$$
 F(s)=\sqrt{2\pi}d\,e^{d^2s^2/2}
 \left(\widehat A(s)+\frac{L_3}{L_4}\widehat B(s)\right).
$$
The integral below 1 is entire by Gaussian decay. The same excess argument as above leaves nonreal poles with real part at least $1/2$. Indeed the real characters give reflection symmetry around this line for the multiplicity excesses, and the zeros of $\widehat B$ cannot remove them all. There is no real pole for $s>0$ since the defining paired series for each $L_j$ has positive terms there.

For clarity, suppose one sign of $G$ were eventually bounded above by $c\sqrt X$. Turn the difference into a nonnegative function $c\sqrt X\mp G(X)$ on $[X_0,\infty)$. Its Mellin transform has no real singularity to the right of $1/2$, so it converges there by Landau's argument. In detail, at a finite abscissa of convergence a regular neighborhood would allow a Taylor expansion from just to its right past that abscissa. Positivity permits termwise integration of the exponential series in $\log X$ there, a contradiction. Take $X_0\ge1$. This rules out poles farther right. At a remaining pole $1/2+i\gamma$, bound the transform of this nonnegative function at $\sigma+i\gamma$ by its value at $\sigma$. Multiplication by $\sigma-1/2$ and passage down to the boundary bounds the absolute residue of a simple pole by $c$ and excludes a higher pole. Choosing $c$ smaller than the nonzero residue contradicts either eventual sign bound. If there is a pole farther right, every such bound already fails.

For the conditional upper estimate, move the Mellin inversion line to $1/2+\eta$ for $0<\eta<1/2$. Under the stated hypothesis the reciprocal $1/L_4$ has polynomial growth on this strip up to $\Re s=2$. To see this apply Borel–Carathéodory to a branch of $\log L_4$ on disks centered at $2+it$ of radius $3/2-\eta/2$, using the bounded center value from the Euler product and the polynomial bound on $L_4$ from partial summation. The inner radius $3/2-\eta$ gives an $O_\eta(\log(2+|t|))$ bound. The Gaussian makes the horizontal integrals vanish and the new vertical integral converges absolutely. This part uses the classical Dirichlet hypothesis targeted in the degree-one reading of [3]. It does not use a verification of that release. The first two theorems and the oscillation are unconditional.

## Checks and boundaries

Direct enumeration of integer pairs checks the ring counts used in 780 exact signed inversions and 156 pairs attaining the limit. A different calculation by character division agrees with direct shell inversion through 50,000 coefficients. For one unit triangular atom at 1 and $d=0.08$, the resulting $G$ at $X=40,80,160$ is approximately $-2.522,7.052,-6.235$. The script bounds the truncated tail separately from floating-point rounding. These points illustrate the signal and cannot establish its asymptotic order.

The total-variation guarantee controls intensity errors in the exact model. Moving a sharp peak a tiny distance can cost full mass in this metric. Finite binning, backgrounds, unknown corrections and instrumental broadening require different error analyses. The finite limits are benchmarks for a controlled inverse problem, with no claim that a laboratory scan at these radii resolves an arbitrary material.

## Allowing uncertain positions at a censored edge

The example with 13 matching rings is especially fragile. With a detector response that falls to zero by the final radius, even the fourteenth ring need not distinguish the samples. A small extension of the scan restores a quantitative guarantee.

We test two tasks separately. One is deciding which of two families a **pure** sample comes from. The other is estimating **two mixtures** when the intensities can move a little. The pure case below has a sharp noise threshold. The mixture bound is only sufficient. Positions throughout are normalized **squared** radii.

## Exact noise limit for the pure-sample example

Use the normalized square and triangular ring multiplicities $s(n),h(n)$. A pure sample is any nonzero positive measure $A$ of first-ring positions for the square family or $B$ for the triangular family. Both have support in $[1,9/4]$, with unknown total intensities. Let
$$
 M_0=50/9,\quad M=M_0(1+q),\qquad 0<q\le1/80 .
$$

Record the pattern on $[1,M)$. Treat the boundary $M$ as a sink. A unit of intensity can be moved a distance $d$ at cost $d$. Erasing or adding a unit at $x$ costs $M-x$, the cost of transporting it to or from the sink. Costs add and intensity can be split. For each true sample allow total cost at most $\epsilon$ times its first-ring measure's total mass. This deterministic metric models position imprecision with censoring. If two models have different first-ring masses, their absolute budgets differ. Intensities and positions are not treated as a catalogue of fixed atom labels.

**Claim.** There exists a decision rule correct for every pure sample and every permitted corruption if and only if
$$
                      \epsilon<3q/34.
$$
At $M=45/8$, a 1.25% extension of the scan, the threshold is $3/2720$. A simple sufficient condition with no intensity errors is that each recorded squared radius shift by less than $3/13600$, or about 0.000221 in these units. This uses at most five units of signal per unit of first-ring mass. For a common upper bound on pointwise shifts the latter condition need not be sharp.

### Why any classifier can fail

Put $r=1+q$. Take the following positive first-ring measures. Entries give position and weight.

| Square | Triangular |
|---|---|
| $r,1$ | $r,1$ |
| $10r/9,2$ | $10r/9,2$ |
| $3r/2,1$ | $3/2,1$ |
| $5r/3,2$ | $5r/3,2$ |
| $9/4,1$ | $9/4,1$ |
| | $2r,1$ |
| | $20r/9,2$ |

The triangular maximum $20r/9$ is at most $9/4$. Through $M\le45/8$ the square multiplicities have indices $1,2,4,5,5$ and the triangular ones $1,3,4$, before cropping. Multiplying the positions by these lists leaves exactly
$$
 Y_S-Y_T=\delta_{3r/2}-\delta_{3/2}+4\delta_M .
$$
Indeed the $3$-fold copy of the unmoved $3/2$ cancels the double copy of $9/4$, with all other matched rings shifted by the same factor. No additional index enters on this interval. The last term is unobservable. Move the unmatched units to the common position $3/2+10(3q/34)$. This costs $7(3q/34)$ on one side and $10(3q/34)$ on the other, exactly the budgets at equality. The two observations are then identical. At $q=0$ the unchanged pair is indistinguishable even at zero cost. The endpoint distinction from the original **closed** scan is intentional.

### A linear classifier attaining the limit

Set $F(t)=\sum_j c_j\mathbf1_{t\le a_j}$, with the following exact lists in matched order.

```
108 a = 108 118 120 133 153 162 177 180 183 212 243 315
        324 354 360 366 432 440 486 532 540 549 589 600
 24 c = -272 206 -204 309 -237 -408 444 -204 222 -102 -477 357
        408 -444 204 -222 -136 238 408 -444 204 -119 -103 102
```

On $80/81\le x\le9/4$ we have
$$
 F(x)+F(2x)+F(4x)+2F(5x)\ge1,\qquad
 F(x)+F(3x)+F(4x)\le-1.
$$
These are finite rational inequalities. The functions are constant on left-open, right-closed intervals. It suffices to test the endpoints of the domain and the ratios $a_j/n$ within it for the displayed indices, only 23 points and 24 points respectively. The file `powder_noise.py` checks every case by integer and rational arithmetic, independently enumerating the shell multiplicities.

Average $F(t/u)$ over $u$ uniform in $[1,1+q]$. Each step becomes a ramp, giving
$$
 f_q(t)=\sum_j c_j\,\min\{1,\max\{0,(1+q-t/a_j)/q\}\}.
$$
The inequalities persist on $[1,9/4]$ since $x/u$ lies in the checked interval. The ramps are disjoint because successive knot ratios are at least $135/133>81/80$. Hence $f_q$ has Lipschitz constant $\max_j |c_j|/(a_j q)=34/(3q)$ and vanishes for $t\ge M$. The sign of $\int f_q\,dY$ is positive on square samples and negative on triangular ones, with magnitude at least the first-ring mass. Moving intensity changes the score by at most the Lipschitz constant times cost, including at the boundary. Thus every corruption below the threshold preserves the correct sign. This proves the claim without a finite-grid assumption on the sample.

## A stability check for arbitrary mixtures

There is also a way to use the original total-variation estimate under position errors. For any $1\le R<5/2$ and $M>M_*(R)$, choose $h>0$ sufficiently small that $R'=Re^h<5/2$ and $M\ge M_*(R')$. This is possible by right continuity. Use log positions in this section. Denote by $\|\mu\|_{\mathrm{BL}}$ the supremum of the absolute integral against functions with modulus at most one and Lipschitz constant at most one. On the data side require test functions also to vanish at and beyond $\log M$, and call that seminorm $D_M$. Use $A,B,Y$ for signed differences of two model outputs and their inputs. If $T=\log R$,
$$
 \|A\|_{\mathrm{BL}}+\|B\|_{\mathrm{BL}}
 \le 7012\,(h^{-1}+\lceil T/h\rceil)\max(h,2)\ D_M(Y).
$$

To verify this, convolve each measure with the **unnormalized** indicator of $[0,h]$. This operation commutes with all the scale shifts in the pattern, and the new sources are supported through $\log R'$. Total variation of the smoothed data up to $\log M_*(R')$ is at most $\max(h,2)D_M(Y)$. Indeed the adjoint sends a bounded test, extended by zero above that point, to its moving integral on an interval of length $h$, of modulus at most $h$ and Lipschitz constant at most two, vanishing at and above the endpoint. Now apply the earlier total-variation bound to the smoothed measures.

For either input difference $\mu$, let $P(t)=\mu([0,t])$ for $t\ge0$ and zero before. Its smoothed density is $g(t)=P(t)-P(t-h)$ almost everywhere. The absolute total mass is at most $\|g\|_1/h$. Telescoping on $[0,T]$ also gives $\int_0^T|P|\le\lceil T/h\rceil\|g\|_1$, so integration by parts bounds the input norm by the claimed factor times $\|g\|_1$. No deconvolution of arbitrarily small atoms in total variation is being claimed.

A constant of order at least the reciprocal of the extra scan width can be necessary. Each of the earlier pure ambiguity examples first differs at its terminal ring. Just past that ring, and before the next one, a test vanishing at the scan edge can charge the discrepancy only in proportion to the extra log width, while the input masses stay fixed. This explains why knowing the last ring number and having a reliable detector are different scientific questions.

These checks keep the ideal radial model. No guarantee is given for unknown backgrounds, scattering form factors or a specified laboratory instrument.

## References

1. M. Baake, D. Frettlöh and U. Grimm, [Pinwheel patterns and powder diffraction](https://arxiv.org/abs/math-ph/0610012), 2007. The radial lattice model is established work.
2. E. Bombieri and A. Perelli, [Distinct zeros of L-functions](https://doi.org/10.4064/aa-83-3-271-281), Acta Arithmetica **83** (1998), 271–281. See especially Theorem 1 and references 5–6.
3. [Anonymous gln specification, lines 37634–37637](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637). We assume only the named degree-one zero statement for the conditional estimate.
