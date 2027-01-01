## Abstract

We prove a deterministic worst-case time bound of $O(n^{1.8145806374})$ for deciding whether three different positions of a list of polynomially bounded integers sum to zero. The improvement comes from a tensor with two exact index matches. After paying for those matches by a transfer due to luce442, the two input coefficients differ. Rounding one up to the other loses most of the saving. We retain both by choosing an auxiliary median whose weights are independent of those coefficients and supporting the three terms in a perimeter inequality separately. Two further rectangular inequalities handle medians at input sites. The resulting rational certificate changes the feasible balance between tensor evaluation and recovery. We give the constants and their connection to an end-to-end Lean proof on a fixed signed word RAM. No prediction of practical running time follows from the exponent.

## 1. Problem and comparison

**Theorem 1.** Fix a nonnegative integer $\kappa$. There exist a deterministic program, a constant $b_0$ and a time bound $T(n)=O(n^{9072903187/5000000000})$ with the following property. On every list of $n$ integers with $|x_j|\le n^\kappa$, and at every word width $W\ge b_0(\lfloor\log_2 n\rfloor+1)$ for $n\ge1$, the program halts within $T(n)$ steps and accepts exactly when

$$
  x_i+x_j+x_k=0\quad\text{for pairwise distinct }i,j,k .
$$

The program also handles the empty list with the convention $\log_2 0=0$ for integer bit length. The RAM has words of $W$ bits, signed addresses, addition, subtraction, multiplication, indirect load and store, branch on a negative word, constant one and halting instructions. Arithmetic on words is modular. The input starts with the length. All constants may depend on $\kappa$. This is the decision statement of the [Big O Speedrun 3SUM problem](https://bigospeedrun.com/3sum), formalized by Anthropic [1].

The comparison is with deterministic algorithms in this model. The table records the evidence for each bound on January 1, 2027 UTC. The links identify the public source versions.

| Work | Time exponent | Evidence at the comparison date |
|---|---:|---|
| [Chang Xu, issue 456](https://github.com/bigospeedrun/verifier/issues/456) | 1.8158 | Lean Verified |
| [Joseph Bebel, issue 457](https://github.com/bigospeedrun/verifier/issues/457) | 1.815578269229… | Lean Verified |
| [luce442, issue 468](https://github.com/bigospeedrun/verifier/issues/468) | 1.815405 | Lean Verified |
| [Ben Coverston, issue 471](https://github.com/bigospeedrun/verifier/issues/471) | 1.815378547000142534 | Claimed |
| [Priyam Awasthi, public source](https://github.com/priyam-awasthi/3sum-scalene-1814633/tree/8ec29a7f006accc378752110369f87edff382235) | 1.814633 | Repository claim |
| Theorem 1 | 1.8145806374 | This work |

We submitted the [complete Lean source](https://github.com/phyous/3sum-18145806374-lean/tree/fe58bb7e828cc63b16175df28337ac91d8c407ff) to [Big O Speedrun, issue 472](https://github.com/bigospeedrun/verifier/issues/472) on January 1, 2027 at 05:26 UTC. A local fresh kernel replay of the full import succeeded. At 09:48 UTC [virgito, issue 474](https://github.com/bigospeedrun/verifier/issues/474) submitted a [smaller exponent](https://github.com/virgito/integer-3sum-lean/tree/b282abf24c74acf3c61757fe8c5e0ee2961b4ffb) of $1.814566046703$. A [further manuscript by virgito, Appendix A, pages 43 and 91](https://github.com/virgito/integer-3sum/blob/2362fd2746a82000f27634b9adcf63910d61816e/Integer-3SUM.pdf) credits the three-direction estimate in issue 472 as motivation for keeping the three residual coefficients separate. It gives $1.81453948$ by a written argument. At 19:10 UTC on January 1, the [competition](https://bigospeedrun.com/3sum) listed our result third with a [Lean Verified receipt](https://bigospeedrun.com/receipts/direct-issue-472-53161025528-1-lean). Our [subsequent paper](https://phyous.github.io/math/#twosided) takes up the written appendix. At 19:58 UTC the [board](https://bigospeedrun.com/3sum) listed that paper first as Claimed at $1.81453865$ and this earlier Lean result fourth. The [listing decision](https://github.com/bigospeedrun/site/issues/47#issuecomment-8289608909) applies to the written submission.

The closest public predecessor we found is the separate source [7], whose bound we improve by $0.0000523626$. The decrease from the fourth line is exactly $398954800071267/500000000000000000$. Xu's paper [2] gives richer outputs including counts, signed sums and witnesses. Our theorem concerns a single decision bit. The physical representation, exact recovery mechanism and machine construction come from [3,4] and their predecessors. We keep the masks, the histogram estimates, the amount of auxiliary storage provided to the construction and the four smaller rank estimates. The changes concern the large tensor and the number of reserved suffix positions.

In parallel work Awasthi [7] also retained unequal costs, proving a scalene case by exposing the general stationary comparison behind the isosceles formalization. We found that repository after deriving our certificate independently. The difference here is an alternative proof using an isosceles median, the separately supported radial terms, and a different optimization of the rectangular charge and suffix.

The two inputs of the large tensor have almost equal dimensions but share data differently. One input has a common index with each of the other two tensor legs. The second shares an index only with the first. The dense rectangular estimate used in [4] ignores these equalities. The shared-index proof in [3] uses them but eventually increases the smaller of two remaining input costs. Our estimate preserves this difference through the last comparison. All three support directions below are explicit. Their validity requires only the isosceles case of the stationary comparison in [5], which is available in the inherited formal development.

## 2. A tensor with two index matches

Let $A,B,C$ denote the first input, second input and output. Consider any rational array of the form

$$
 (L,R)\longmapsto
 \left(\sum_{f,j,k} D_{i,o,j,k,f} L_{f,i,j} R_{f,k}\right)_{i,o}.
 \tag{1}
$$

The coefficient array $D$ is arbitrary. In the algorithm $f$ is a frequency of a finite interpolation rule and $i$ is a segment header. The test $f=f'$ between inputs and the test $i=i'$ between the first input and output hold before applying $D$. The explicit basis change is `Close.Tensor.Block.identity` in [3]. To see the role of interpolation, write the coefficient before the transform as $G_{i,o,j,k}(a+b)$. If the evaluation and decoding tables satisfy

$$
 \sum_f e_f(a)e_f(b)\,d_z(f)={\bf1}_{a+b=z},
$$

take $D_{i,o,j,k,f}=\sum_z G_{i,o,j,k}(z)d_z(f)$. The two input maps evaluate their respective arrays. The first also copies the original address into the segments using it. Expanding both finite sums gives exactly the original coefficient, with the same header test. This explains why a saving on (1) is usable at the level of the algorithm.

For a rational tensor $M$, its asymptotic rank $\widetilde R(M)$ is the infimum of $R(M^{\otimes m})^{1/m}$ over positive integers $m$, using ordinary rational tensor rank $R$. Let $D_0=10^{18}$. We use the following integer widths divided by $D_0$.

| Index | Legs | Width |
|---|---|---:|
| $f$ | $A,B$ | 0.624013709744 |
| $i$ | $A,C$ | 0.362954062001 |
| $j$ | $A$ | 0.260219104063 |
| $k$ | $B$ | 0.623173166063 |
| $o$ | $C$ | 1.315999415767000100 |

**Theorem 2.** Suppose that for some positive integer $m$ the size of each index in (1) is at most $2^{mD_0 d}$, where $d$ is its width in the table. Then

$$
 \widetilde R(M)\ \le\ 2^{mD_0\,1.684940679224999700}.
 \tag{2}
$$

All terminating decimals in the estimates are exact. A dense estimate for these widths first bounds each input by $X=1.247186875808$ and the output by $Z=1.678953477768000100$. The rectangular theorem [5, Theorem 1.2] would give $2X^2/\sqrt{4X^2-Z^2}$ in place of the last coefficient of (2). We will use the additional information in the first two rows.

## 3. Spectral facts used

The formal references below give module paths inside `Submission/`. A spectral point is a normalized monotone semiring homomorphism from the tensor semiring to the nonnegative reals. Spectral comparison bounds asymptotic rank by any common upper bound for these homomorphisms. In the placement description of the spectrum one works in a complete CAT(0) space. The three tensor legs occupy sites $A,B,C$. A fourth, auxiliary site can be placed at any $o$ in the same space. The price of one bit shared by sites of a set $S$ is the base-two logarithm of the value of its binary diagonal tensor. Write this price as $\delta(S)$. Repeated sites are allowed. We need four properties.

1. The original sites have $\delta(\{A,B,C\})\le1$. A binary label at two sites costs their distance. At three sites it costs at most half the perimeter of their metric triangle. Independent labels can be charged additively. See `Word3/Format.lean`, `charge_two`, `charge_three` and `Charged.mul`. The passage to the metric and back to rank uses `Routing.realize_atlas` and `BOne.Cap.comparison` in [2,3].

2. Write $x=d(A,B)$, $y=d(A,C)$ and $z=d(B,C)$. Every distance is at most one. For positive integers $a,b,c$ the rectangular estimate of [6] gives

$$
 ab\,y+ac\,z+bc\,x\ \le\ (a+b+c)^2/4 .
 \tag{3}
$$

Here the sites are ordered $C,A,B$. Indeed the value of a matrix multiplication tensor is the product of three pair-label values, and the corresponding linear expression in distances is bounded by the rectangular matrix exponent. For the restricted placement, the ordinary spectral logarithms may carry a common factor $\delta(\{A,B,C\})\le1$, which preserves the inequality. See `Rectangle.discrete_bound`, `Rectangle.score_le_exponent` and the argument of [3, Trial/Atlas.lean]. Thus for any positive rationals $p,q,\ell$,

$$
  p x + q y+\ell z \le M(p,q,\ell)
    :=\frac{(pq+p\ell+q\ell)^2}{4pq\ell}.
 \tag{4}
$$

Take $(a,b,c)$ proportional to $(q\ell,pq,p\ell)$ and clear denominators. Only rational substitutions are used.

3. For any $1\le H<\sqrt2$, one can choose a point $o$ minimizing
$H d(o,C)+d(o,A)+d(o,B)$ for which the following holds. Put

$$
 r=d(o,C),\qquad s=d(o,A),\qquad t=d(o,B),\qquad
 E_k(a,b)=\sqrt{a^2+b^2+kab}.
$$

If $r,s,t$ are all positive, then

$$
 E_H(r,s)+E_H(r,t)+E_{2-H^2}(s,t)\ \le\ 2 .
 \tag{5}
$$

This is the intermediate estimate behind [5, Theorem 2.2]. In the formal version `BOne.Median.marked` chooses a minimizing point whose insertion does not increase the diagonal price. Taking the tangent cone there gives unit directions stationary for $(H,1,1)$ by `Median.stationary_unit`. The comparison on these rays, `Radial.cone Verified.sharp`, bounds half the left side by the common price in the tangent cone, which is no larger than the price with the inserted mark by `Median.rooted`. The squared-distance coefficients $H,H,2-H^2$ follow by balancing vectors of lengths $H,1,1$ in the plane. Only the directions in the comparison plane have these prescribed angles. Using angles of an arbitrary CAT(0) triangle as though it were flat would not justify (5).

4. For a triangle of sites define

$$
 \Phi(u,v,w)=\min_o\big(u\,d(o,A)+v\,d(o,B)+w\,d(o,C)\big)
$$

for positive $u,v,w$. The transfer of [3, Face/Glide.lean] permits the following change of coefficients. Suppose $\ell>0$, $g,h\ge\ell+\tfrac12$, $v^2-g^2>0$, $w^2-h^2\ge0$, and

$$
 \left(\frac{v^2+w^2-u^2}{2}-gh\right)^2
      \le(v^2-g^2)(w^2-h^2).
 \tag{6}
$$

Set $V(\tau)=\sqrt{v^2-2g\tau+\tau^2}$ and $W(\tau)=\sqrt{w^2-2h\tau+\tau^2}$. Then

$$
 \Phi(u,v,w)\le\Phi(u,V(\ell),W(\ell))+\ell z .
 \tag{7}
$$

We recall a proof since the distinction between a minimum and testing a fixed center matters here.

At a minimizer for $(u,v,w)$ one has

$$
 vw(t^2+r^2)+(v^2+w^2-u^2)tr\le vw z^2.
 \tag{8}
$$

If $tr=0$ this is an equality. Otherwise put $l=v/t$ and $k=w/r$. The tangent upper bounds for square roots show that the same center minimizes $2u\,d_A+l\,d_B^2+k\,d_C^2$, where $d_A$ denotes distance to $A$ and similarly for the other sites. The CAT(0) squared-distance inequality along the segment from a minimizer to $Y$ implies that this new objective increases by at least $(l+k)d(o,Y)^2$. Indeed apply the segment inequality at fraction $\varepsilon>0$, use minimality there, divide by $\varepsilon$ and let $\varepsilon$ decrease to zero. Take $Y$ on $BC$ at fraction $k/(l+k)$ from $B$. With $d=d(o,Y)$ the triangle inequality gives

$$
 l t^2+k r^2+(l+k)d^2 \le 2u d+\frac{lk}{l+k}z^2 .
$$

Completing the square gives (8).

For $0\le\tau\le\ell$, take a minimizer at $(u,V(\tau),W(\tau))$. Write $a=t/V(\tau)$, $b=r/W(\tau)$ for its scaled radii. Existence follows from completeness and the midpoint inequality as in [3, Face/Center.lean]. By (6) the residual two-by-two Gram matrix is positive semidefinite. Using (8) with the moving coefficients therefore gives

$$
 \begin{aligned}
 ((g-\tau)a+(h-\tau)b)^2
 &\le V(\tau)^2 a^2+W(\tau)^2 b^2\\
 &\quad +(V(\tau)^2+W(\tau)^2-u^2)ab
 \le z^2 .
 \end{aligned}
$$

Keeping that center at $\tau-\varepsilon$ increases the value by at most $\varepsilon z+\varepsilon^2(a+b)/2$ for $0\le\varepsilon\le\tau$, again by the tangent bound for square roots. Both moving coefficients lie between $1/2$ and their initial values. Testing the objective at $A$ thus bounds each of $a,b$ by $4(vx+wy)$ uniformly. Summing over equal steps from $\ell$ back to zero and passing to the limit proves (7). In particular, (7) allows us to evaluate the right side at a specified center even though it does not claim a pointwise estimate at that center for the original weights.

## 4. Price of the two matches

Set

$$
 F=0.312006854872,\qquad I=0.1814770310005.
$$

These are **half** the frequency and header widths. At a test point $o$ take a common label on $\{A,B,o\}$ for each bit of $f$ and on $\{A,C,o\}$ for each bit of $i$. Private bits use the corresponding two-site links to $o$. At $o$, a linear functional indexed by all five labels places the appropriate coefficient of $D$. Padding unused labels by zero covers arbitrary index sizes. Each surviving term is exactly one term of (1). This is the six-factor restriction of [3, Trial/Array.lean and Shared.lean] with the third shared width zero.

The sum of all incident widths at $A$ is $X$. At $B$ it is $X-10^{-12}$. At $C$ it is $Z$. Write distances from the current test point as $r,s,t$ in the previous order, and divide the price by $mD_0$. The half-perimeter charges give the following upper bound for every $o$,

$$
 \begin{aligned}
 B(o)&=X(s+t)+Zr-F(s+t-x)-I(s+r-y)\\
     &=us+vt+wr+Fx+Iy,\\
 u&=X-F-I,\qquad v=X-F,\qquad w=Z-I .
 \end{aligned}
 \tag{9}
$$

In particular $B(o)\le X(s+t)+Zr$. Put $P=\inf_o B(o)$. We prove

$$
 P\le 1.684940679224999700 .
 \tag{10}
$$

The spectral facts then imply (2). A tensor of zero spectral value at the point under consideration already satisfies the bound there and needs no logarithm.

We use the following constants in the interior case.

| Parameter | Value |
|---|---:|
| $H$ | 1.354967698684 |
| $p$ | 0.100742231642305 |
| $q$ | 0.1814770310005 |
| $\ell$ | 0.177311666244484 |
| $g$ | 0.869080599110697 |
| $h$ | 1.495670057800279 |
| $\overline V$ | 0.773178401331872 |
| $\overline W$ | 1.320407374793367 |
| $J$ | 0.360002458088266 |
| $K$ | 0.662469110563410 |

Here $q=I$ and $0<p<F$. Exact squaring verifies (6), $g,h>\ell+1/2$, $g<v$ and $h<w$, and shows $V(\ell)\le\overline V$, $W(\ell)\le\overline W$. The difference between the right and left sides of (6) exceeds $3.38\cdot10^{-17}$ and is below $3.40\cdot10^{-17}$. Rounding projections without checking this inequality can invalidate the transfer. The rectangular estimate (4) has $M(p,q,\ell)\le J$, as can be checked by multiplying by $4pq\ell$.

## 5. Three separate supporting lines

Take the marked median $o$ in property 3 with the displayed $H$. Assume first $rst>0$. Apply (7) and evaluate the remaining minimum at this median. By (4) and $x\le s+t$,

$$
 \begin{aligned}
 P&\le us+\overline Vt+\overline Wr+Fx+Iy+\ell z\\
  &\le (u+F-p)s+(\overline V+F-p)t+\overline Wr+J.
 \end{aligned}
 \tag{11}
$$

The coefficients of $s,t$ here are $0.964967613165195$ and $0.984443024561567$. For context, the dense isosceles bound with both set to the second value would already lose more than the entire target improvement on this tensor. We use all of (5) before bounding their weighted sum.

For each row of the next table we have

$$
  a\alpha+b\beta\le E_k(\alpha,\beta).
 \tag{12}
$$

| $(\alpha,\beta)$ | $k$ | $a$ | $b$ |
|---|---|---:|---:|
| $(r,s)$ | $H$ | 0.996717068125965 | 0.734811408396029 |
| $(r,t)$ | $H$ | 0.996443599663720 | 0.737052615965845 |
| $(s,t)$ | $2-H^2$ | 0.721811395262080 | 0.748968405790669 |

Indeed each row satisfies $a^2<1$ and

$$
   (k/2-ab)^2\le (1-a^2)(1-b^2).
 \tag{13}
$$

Subtracting the square of the proposed linear bound from $E_k^2$ gives a quadratic form with this determinant condition and positive first diagonal. This proves (12) simultaneously for every pair of radii.

Index the rows $1,2,3$. Direct rational comparisons give

$$
 \begin{aligned}
 u+F-p&\le K(b_1+a_3),\\
 \overline V+F-p&\le K(b_2+b_3),\\
 \overline W&\le K(a_1+a_2).
 \end{aligned}
$$

Multiplying the three instances of (12) by $K$ and summing therefore bounds the residual linear form in (11) by $2K$, using (5). Thus

$$
 P\le 2K+J=1.684940679215086 ,
$$

which leaves $9.9137\cdot10^{-12}$ before the right side of (10).

**Choice of the constants.** The construction allows $H$ to differ from the ratio of either pair of residual weights. At a test ray $(\alpha,\beta)$ the gradient of $E_k$ is

$$
 \frac{(\alpha+k\beta/2,\ \beta+k\alpha/2)}{E_k(\alpha,\beta)} .
$$

We searched for costs and positive radii making the three required bounds on $K$ nearly equal. Approximate radii $(r,s,t)=(0.850228304,0.101489522,0.106005522)$ explain the three directions. The exact rows are rounded inward and tested by (13). At these same parameters, replacing both input coefficients by the larger one and using the isosceles disk formula gives about $1.6871280$ including $J$. The dense estimate on the original widths gives about $1.6864019$. The comparison illustrates the loss of symmetry rounding at these parameters. It is not an optimality claim about either method.

Our certificate uses an isosceles stationary comparison with **unequal costs on the radii**. The general stationary comparison in [5] allows all three stationarity weights to differ. Awasthi [7] pursues that route with a different set of parameters. At the residual weights in (11) a full scalene calculation suggests room for a slightly smaller price still. We make no claim of a new universal tensor exponent. The point here is to turn the shared-index geometry and an existing isosceles formalization into a strict improvement for the actual integer algorithm.

## 6. Vanishing arms

The hypotheses of (5) exclude zero radii. We now use (8) at the marked median with its defining coefficients. Every argument below permits coinciding sites.

If $s=0$ then $o=A$, so $y=r$ and $x=t$. Apply (8) to the two sites $C,B$ with weights $H,1$ and remaining weight one. This gives $z\ge E_H(r,t)$. The pair $(a,b)=(0.99827,0.71948)$ satisfies (13) with $k=H$. Also (4) with $(p,q,\ell)=(0.1614,0.1876,1)$ gives

$$
 0.1876r+0.1614t+z\le1.188,\qquad z\ge0.99827r+0.71948t .
$$

Multiplication by $1.416$ gives $P\le Zr+Xt\le1.682208$ via the dense part of (9). If $t=0$, interchange $A$ and $B$ in this argument. The dense part of (9) is symmetric in the two inputs even though their discounts differ. The rectangular inequality then uses $(0.1614,1,0.1876)$.

If $r=0$ then $o=C$. Now $x\ge E_{2-H^2}(s,t)\ge0.73(s+t)$ by (8) and (13), and $x\le1$. The frequency term of (9) remains useful. We obtain

$$
 P\le(X-F)(s+t)+Fx\le (X-F)/0.73+F < 1.594 .
$$

This proves (10) in all cases and completes the proof of Theorem 2.

## 7. From the large tensor to one program

We detail the interface with earlier work. This step is important because the number of suffix positions affects both the output width and the time used by recovery. Keeping the suffix of [4] and changing only the rank estimate would yield essentially its old time bound.

### Fixed construction

Use the fixed construction in [3]. Inside `Close`, see the file `Construction.lean` and the machine in `Submission/Machine.lean`. On a packed coordinate the two low parts have widths $0.247186875806$ and $0.129639958131$, summing to $0.376826833937$. The high part has width $0.623173166063$. The first input is copied to the required headers. The construction uses affine copies of finite masks on nine points, a common header for the selected rows, a family of nested shifts, and separate counting tests for exceptional rows, visible rows and joint expansions. We keep these objects and their count bounds. In particular the four small tensors and one large tensor are exactly the inputs of `Close.Shape.Ranks`.

For each $\kappa$ choose one sufficiently large prime $p_0$, a positive replication parameter $a$, a layer count $L$ at least the height, and a physical block from `Race.install`. All of them are fixed before $n$ is given. Here the height is $376826833937$. In powers of $p_0^{aL}$, a width $d$ means exponent $D_0d$. If the actual large tensor has asymptotic rank strictly below the core allowance and the four score tensors have ranks in the corresponding strict asymptotic range, the machine runs at the rate in the construction's integer schedule. The formal route is `Close.Shape.powers`, `Race.bound_of_powers` and `Installation.timed`.

* Strict inequality for asymptotic rank guarantees some finite positive tensor power with an exact rational rank decomposition fitting the allowance, by the definition as an infimum. This is `Close.Shape.short`. Each of the five powers can initially be different.
* The finite-table search and common stride construction in [3] turn these existential bounds into one fixed program. The search cutoff can depend on the installation. It is independent of the length and data. The flags and counting tests pay for the recovery work and preserve the single-list decision with distinct positions.
* The implementation and time conversion of [3] give the exact signed-word statement for all sufficiently wide words, with the same program and time function even at greater widths. The inherited proof under `Close/Length` and `Close/Submission` includes input handling, fixed-stride padding, the small lengths and instruction simulation.

We now check the parameters at the changed interface. This proof uses the construction theorems as prior results. The full formal source also rebuilds their proofs with the new numerical values.

### Output and rank allowance

Set the number of retained suffix positions to $b=185419362790$. It exceeds the $42608227600$ tag count and lies below the height. The alphabet of a strip is a vector space over three symbols of dimension $\lfloor\log_3 p_0^{10^6a}\rfloor$. In the single-coordinate units of `Close/Output/Parameters.lean`, the size of the $b$-strip product consequently has exponent between $10^6b-1$ and $10^6b$. For the lower bound the loss is at most $3^b$, absorbed by $p_0^a$ since $\log_2 p_0\ge10^{16}$.

Measure widths in units of $1/D_0$. The orbit budget now equals $1493534114975000000$, the two extra strips cost $2\cdot10^6$, and layer overhead costs $100$. Subtracting the full-header width $362954062000000000$ from the sum with the upper suffix exponent leaves

$$
 1493534114975000000+10^6b+2\cdot10^6+100
   -362954062000000000
 =1315999415767000100.
$$

This is the private output numerator in §2. Allowing an incomplete segment per header adds $10^6$ to the header width. The frequency numerator similarly includes $10^6$ to fit the $2p_0-1$ interpolation nodes per digit. These are the upper bounds `Close.Shape.dimensions` of [3,4] with the new boundary and private output width. The sum of full-header and private-output numerators is also strictly less than the core numerator, as required for `Design.letter_bound`.

Apply Theorem 2 with $m=aL\lceil\log_2 p_0\rceil$. The price numerator is $z_0=1684940679224999700$. The core allowance uses $C_0=1684940679225000000$. This yields

$$
 2^{m z_0}\le p_0^{aL(z_0+200)}<p_0^{aLC_0}.
$$

Indeed $2^{\lceil\log_2 p_0\rceil}\le2p_0$ and $2^{z_0}\le p_0^{200}$. This step supplies the strict margin needed for the finite decomposition. For each of the four remaining tensors the inherited dimension numerator $1376827000000000000$ and allowance $1623174696277073103$ suffice by the equal-side rank exponent $2/\sqrt3$ [5, Theorem 1.1]. In particular four times the square of the former is strictly below three times the square of the latter. The argument in `Scores.lean` proves all four comparisons using the actual dimensions.

### Recovery and total time

To show where the changed suffix enters, write $d=10^6 b-1$, $l=376826833937000000$, $f=247186875806000000$ and $t=129639958131000000$ for the integer suffix lower bound, low, front and tail numerators. The count bounds entering `Close/Flags/Fees.lean` give the following three numerators for the large evaluation and the two kinds of correction.

$$
\begin{aligned}
 T_m &= C_0+t+10^6+100\\
     &=1814580637357000100,\\
 T_f &=1870360042009000000+110+l+10^6-f-d\\
     &=1814580637351000111,\\
 T_b &=2247186875946000000+110+l+2\cdot10^6-2f-t-d\\
     &=1814580637352000111.
\end{aligned}
$$

The first term of $T_f$ covers both qualified and coincident counts. The first term of $T_b$ is the joint expansion count after screening. The subtraction of $f$ in $T_f$ and of $2f+t$ in $T_b$ comes from the selector factors. The powers of six and two respectively require an extra $10^6$ each when bounded by powers of $p_0$. The remaining holes and raw views are bounded by $920000000000000000+10^{18}+110-d$ and $1870360948910000000+110-d$, both smaller. The inputs to these inequalities are the unchanged count estimates in `Close/Screen/Reduction.lean` and `Close/Flags/Limits.lean`. In particular the larger suffix helps both recovery bounds while hurting the rank estimate.

The main term wins. The outer padding and useful width from `Close/Length/Sizes.lean` and `Rates.lean` give

$$
 \frac{T_m+9000000}{999999999996000000}
   <1.81458063739<\frac{9072903187}{5000000000}.
$$

The final strict inequality absorbs the polylogarithmic time factors of instruction simulation. The rank comparisons above discharge `Race.bound_of_main`, proving Theorem 1.

## 8. Reproduction and limitations

The full competition development exports `Race.bound` from `Submission.lean`. We check the official 3SUM decision target at the stated rational exponent with Lean 4.33.1 and [the pinned Mathlib revision](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). The statement file is unchanged.

The five files in `Submission/Support` are `Scalar.lean`, `Rectangle.lean`, `Median.lean`, `Comparison.lean` and `Tariff.lean`. The full theorem specializes the shared-tensor estimate to the coefficient array actually used. From the competition source root, with the pinned dependencies available, run

```
lake build Submission
lake env lean Submission.lean
```

The companion `formal/Threeprice.lean` is a standalone arithmetic check for the integer-scaled inequalities. It checks the Gram and support determinants, the rectangular constants, linear recombination for rational observations with a common denominator, both kinds of vanishing arms and the time schedule. Only the competition development includes the spectral and machine proofs.

Run `python3 check.py` to test all 5,184 basis coefficients in a small block using exact rational interpolation, unequal radices and repeated headers. A second test constructs a feasible sample for a relaxation using the gradient of (4). It has shifted price $1.68494067920870$ to the displayed precision, within $2\cdot10^{-11}$ of (10). The unshifted price at that sample exceeds the bound by about $0.000384$. No claim is made that the sample is a spectral point. It shows how tightly the numerical certificate uses its inequalities. A third test recomputes the older dense balance and the new time schedule. An independent verification in `challenge.py` checks the constants in rational arithmetic and perturbs four inputs to test sensitivity.

These estimates concern asymptotic existence. For example, the lower bound $10^{16}$ on the integer binary logarithm of a fixed prime is already far outside the scale of an implementation. The bound is meaningful as a comparison of possible growth rates in one explicit computational model. It does not establish the best attainable exponent or a crossover for a practical implementation.

## References

1. Anthropic. [Trusted 3SUM and APSP end statements](https://github.com/bigospeedrun/verifier/blob/main/challenges/3sum-apsp/EndStatement.lean), `Problem.SolvedInTime` and `ThreeSum`. The [verifier guide](https://github.com/bigospeedrun/verifier/blob/main/docs/targets.md) specifies the checking target. The official file originates in `anthropics/formal-math`, revision `e1a4e6508154ea59f030480661590a9fe3018011`.
2. Chang Xu. [Deterministic All-Target Integer 3SUM on the Word RAM via Rectangular Tensor Rank](https://hexagonmath.org/2612.05326v2), Theorems B1 and B2, §1.1 and the rank estimates. [Lean source for the speedrun](https://github.com/LamKappa/3sum-word-ram-speedrun/tree/58aadcbcb28a2ff72d33ae28bf82279ec9942396).

3. luce442. [3SUM in time exponent 363081/200000](https://github.com/luce442/3sum-1815405-lean/tree/987ed7abddd8d01bc0e2fe80edc537b3b5a8c904), especially the displacement in the Glide module, the fixed trial and the cost and target proofs. The shared-label array and displacement are used here with credit. This construction incorporates the work of Xu and [Joseph Bebel](https://github.com/bigospeedrun/verifier/issues/449) and credits Sam Williams, Tao He, Max Petersen and earlier contributors.
4. Ben Coverston. [Deterministic word-RAM 3SUM in time exponent 1.815378547000142534](https://github.com/bcoverston/3sum-1815378547-lean/tree/45c4735e8f78f22d349e00708c125da1e58b3743), `README.md` on integer rebalancing, `Submission.lean` on the dense rank comparison and `Close/Flags/Fees.lean` on recovery.
5. Josh Alman, Austin Conner, Mateusz Michałek and Virginia Vassilevska Williams. [The sharp universal exponent for asymptotic tensor rank](https://hexagonmath.org/abs/2612.05793), Theorems 1.1, 1.2, 2.2 and the proof of Theorem 1.2. For the specialized formalization see `BOne/ConeComparison.lean` and `BOne/Closed.lean` in [2–4].
6. OpenAI Math. [Formal mathematics source](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676), rectangular upper bound and spectral comparison. The exact Lean versions used through [2–4] are [`Rectangle.discrete_bound`](https://github.com/bcoverston/3sum-1815378547-lean/blob/45c4735e8f78f22d349e00708c125da1e58b3743/Submission/OAI/LinearAlgebra/MatrixExponent/UpperBound.lean) and the accompanying `SpectralBooks` modules.
7. Priyam Awasthi. [3SUM in time $O(n^{1.814633})$](https://github.com/priyam-awasthi/3sum-scalene-1814633/tree/8ec29a7f006accc378752110369f87edff382235), revision dated January 1, 2027 UTC. See the introduction, the ScaleneCenter module and the trial parameters. This comparison records the source claim. We have not independently replayed that build.
