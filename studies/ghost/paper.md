## Abstract

A binary photon counter records the presence of light in each frame. Two overlapping shadows can therefore add to less than their separate signals. For a cyclic quadratic-residue aperture with a fixed number of point sources we determine the distribution, extreme values and spatial dependence of the resulting false peaks under linear correlation decoding. Products of compact symplectic groups give the deterministic law. With independent counting noise we obtain an explicit Gumbel centering and a sharp worst-position threshold for a faint additional source. The threshold belongs to the direct linear decoder and not to the camera. On the same frames, a decoder that first divides by the click rate of each open and closed pattern finds far fainter sources. The results are unconditional but asymptotic in the mask length, and with three or more sources the noise formula is often undefined, or badly off, at realistic lengths. A separate application of the proposed joint Sato–Tate statement gives the same one-position distribution across prime mask lengths for a density-one class of integer scenes. Symmetric scenes can violate that conclusion.

## What is recorded

Coded-aperture instruments infer a sky position from a displaced mask shadow. Quadratic-residue arrays have a long history in this subject [1, 2]. One-bit sensors and the nonlinear conversion between photon rate and click probability are also well studied [3]. We ask what a **linear** decoder sees when it is applied directly to the clicks. We keep the rate per frame fixed as we increase the number of frames. This models increasing the total exposure.

Let $p$ tend to infinity through odd primes and put $\chi(x)=(x/p)$, including $\chi(0)=0$. Use one cyclic row, with open mask cells
$$
 M(x)={\bf1}_{\chi(x)=1}, \qquad x\in\mathbb F_p.
$$
Our decoder uses $\chi$ with a zero at the origin. This choice applies for both prime classes. We do not assume a perfect delta response at finite $p$. Even in the linear case one has the small correction
$$
 \sum_x\chi(x-u)M(x-a)
 =\tfrac12(p{\bf1}_{u=a}-1-\chi(a-u)).
$$
Indeed the two-character correlation at a nonzero separation is $-1$, by a fractional linear substitution.

Take $k\ge2$ distinct source sites $a_i$ and positive rates $f_i$, fixed in number and strength, with fixed background $b\ge0$. The sites may depend on $p$. In each frame at cell $x$ take an independent Poisson count of mean
$$
 b+\sum_i f_i M(x-a_i).
$$
Only its positivity is recorded. Let $\bar Y_x$ be the average of these bits over $N$ independent frames. Put
$$
 \rho_i=\tanh(f_i/2),\qquad A=2^{-k}e^{-b}\prod_i(1+e^{-f_i}),
 \qquad D(u)=p^{-1}\sum_x\chi(x-u)\bar Y_x .
$$
Define $Z(u)=\sqrt p\,D(u)/A$ and $z(u)=\mathbb E Z(u)$. An empty position $u$ is one outside $\{a_1,\ldots,a_k\}$. The main response at a source is $z(a_i)=\rho_i\sqrt p+O(1)$.

## The laws for an image

For every subset $S$ of at least two source indices put
$$
 g_S=\lfloor |S|/2\rfloor,\quad
 \rho_S=\prod_{i\in S}\rho_i,\quad
 X=\sum_S(-1)^{|S|}\rho_S\,\operatorname{tr}U_S,\quad
 B=\sum_S 2g_S\rho_S,
$$
with independent Haar matrices $U_S\in\mathrm{USp}(2g_S)$. This compact group consists of unitary matrices preserving a fixed standard symplectic form. Its traces are real.

**Theorem 1 (empty positions).** The empirical law of $z(u)$ on empty positions tends to that of $X$. The largest and smallest values tend to $B$ and $-B$. The limiting variance is
$$
 \sum_S \rho_S^2 = \prod_i(1+\rho_i^2)-1-\sum_i\rho_i^2.
$$
At a fixed list of offsets $h$, sample $z(u+h)$ with $u$ uniform and all positions empty. Use a common independent collection of matrices now indexed by **distinct sets** $\{a_i-h:i\in S\}$. Equal sets use the very same matrix. This gives the joint law up to a weak error tending to zero, even if the coincidence pattern changes with $p$.

Thus two pixels need not have independent deterministic artifacts. For three equally bright sources at $0,1,2$, neighboring pixels share the pair $\{0,1\}$ after translation. Their limiting covariance is $\rho^4$, where $\rho$ is their common contrast. There is one such common pair.

**Theorem 2 (the brightest false peak).** Write
$$
 s^2=A^{-1}-\prod_i(1+\rho_i^2)>0,\qquad w=\sqrt N/s,\qquad
 \alpha=\sum_S d_{g_S},\qquad d_g=g(2g+1)/2.
$$
Define
$$
 C=\prod_S\left(\rho_S^{-d_{g_S}}\pi^{-g_S}
              \prod_{j=0}^{g_S-1}j!\,\Gamma(j+3/2)\right).
$$
For $1\le N\le(\log p)^K$ with any fixed $K>0$ set
$$
 v=\sqrt{2\log p-(\alpha+1)\log(2\log p)
                  +2\log C-2\alpha\log w-\log(2\pi)} .
$$
The expression is positive for all sufficiently large $p$. For every real $y$,
$$
 \Pr\left\{\max_{u\ {\rm empty}} Z(u)
          \le B+\frac{v+y/v}{w}\right\}\ \longrightarrow\ \exp(-e^{-y}).
 \tag{1}
$$
In particular the maximum is $B+s\sqrt{2\log p/N}+o_{\Pr}(1)$. The latter, less precise formula holds for arbitrary $N\ge1$.

The first term is systematic. More frames reduce the second. For two equal sources at rate $\log 3$ with zero background, $A=4/9$, $\rho_i=1/2$, $B=1/2$, $s^2=11/16$, $\alpha=3/2$ and $C=4/\sqrt\pi$. The leading terms balance at $(11/2)\log p$ frames. In the mean image the highest false peak is asymptotically $1/\sqrt p$ times a real peak. The single-position distribution is a semicircle of radius $1/2$ in $Z$ units.

**Corollary (a faint target).** Suppose $N/\log p\to c\in(0,\infty]$. Leave the original $k$ source locations out of the search, add an unknown source of rate $\beta/\sqrt p$ elsewhere and pick the brightest remaining pixel. Recovery tends to probability one uniformly in its position if
$$
 \beta>4B+2s\sqrt{2/c}.
 \tag{2}
$$
For $0<\beta$ strictly below this value there are locations where the probability of recovery tends to zero. We use $1/\infty=0$. This is a worst-position threshold for the specified decoder. It is not a limit of the camera. Estimating intensities first or fitting the known shadows by a nonlinear model changes the problem, and a simple example below recovers much fainter sources from the same frames.

## How the false peaks arise

Write $m_x$ for the click probability. Outside the $k$ exceptional cells $x=a_i$ it satisfies
$$
 1-m_x=A\prod_i(1-\rho_i\chi(x-a_i)).
$$
This follows by evaluating the two possible values of each character. The exceptional cells change $z$ by $O(p^{-1/2})$ uniformly. For empty $u$, define $T_S(u)$ to be the Frobenius trace divided by $\sqrt p$ on first cohomology of the smooth projective curve
$$
 y^2=(x-u)\prod_{i\in S}(x-a_i).
 \tag{3}
$$
The genus is $g_S$. An even-degree monic equation has two points at infinity and an odd-degree one has one. Thus the character sum of the right side is $-\sqrt p\,T_S(u)-{\bf1}_{|S|\ {\rm odd}}$. The constant term sums to zero and each singleton contributes a bounded numerator. Expansion gives
$$
 z(u)=L(u)+O(p^{-1/2}),\qquad L(u)=\sum_S(-1)^{|S|}\rho_S T_S(u).
 \tag{4}
$$
In particular $|L(u)|\le B$ by the Weil bound. At $a_i$ the singleton with that index gives the asserted main response. All other terms either retain distinct linear factors or lose a square leaving a nonempty set of factors. They contribute $O(1)$ in $Z$ units. All implied constants here can depend on the fixed rates and $k$.

## Why overlapping subsets give independent traces

Independent limits for pairs of families are known. [Grove and Saad, Theorem 1.5 and Corollary 1.6](https://arxiv.org/abs/2501.13330) prove that a generic pair of one-parameter families of elliptic curves has two independent Sato–Tate laws in the limit of large prime fields, and they remark that experts know this from the work of Katz and Sarnak. We need the same independence for all the subsets at once, for curves of every genus that occurs, and with an error that stays controlled for growing powers.

We give details because treating the correlations as independent random entries without a proof would give an unreliable extreme-value estimate. The curves share many branch points. We use the same local argument in two different fields.

For each distinct finite set $E$ of size at least two in a fixed finite list, use the curve with roots $E$ and one further point $t$. In the spatial problem the field is $\overline{\mathbb F}_p(t)$, and all elements of the sets are constants. The change of variable $x\mapsto x+h$ in a shifted score gives precisely the translated set in Theorem 1. For the arithmetic problem the roots are distinct rational integers including a fixed $t$ outside every $E$.

Assume for each element $a$ of the union there is an odd-residue-characteristic place at which $t$ and $a$ meet, with no other congruences among the points of the union and $t$. For the spatial problem use the place $t=a$. Work with the 2-adic Tate modules of the Jacobians, or dually with first cohomology.

### The local input

An isolated collision of depth $m$ supplies a nonidentity power of a symplectic transvection. Its primitive direction modulo two is the pair $\{t,a\}$ in the usual model of 2-torsion by even branch subsets modulo complement. A curve omitting $a$ has good reduction there and trivial inertia. Over number fields these facts are exactly the input of Yelton [4, Propositions 2.6 and 6.3, Theorem 4.1]. His individual open-image test already uses collisions with a common root.

For clarity, the same local calculation works over the strictly Henselian local field of the spatial family. Here $m=1$. Near the two colliding roots remove the remaining unit factor by a square root. Completing the square in $(x-t)(x-a)$ gives a node of thickness two. The normalization of the special fiber has genus one less. The resolved fiber has a single cycle in its dual graph with two edges. In the semistable Jacobian the torus therefore has rank one and the monodromy pairing on its cycle is multiplication by two. By the semistable monodromy formula, tame inertia acts by a transvection of exponent two with direction generating the toric Tate module. Modulo two, the difference of the two ramification points specializes into this torus. Both sections meet the exceptional rational component, so their divisor has degree zero on each component and is trivial on the normalization. Its class stays nonzero since the reduction kernel of the smooth Néron model has no prime-to-characteristic torsion. This proves the direction claim. These are the graph and orthogonality arguments of [4, §6], using the semistable formula over a strictly Henselian trait with 2 invertible. The calculation needs no lift of the variable $t$ to a number field.

### The simultaneous group

On a single factor the pairs $\{t,a\}$ span the full space modulo two. In odd degree one includes infinity as a branch point, and every class has a representative avoiding it. In even degree take the quotient by the full set. Two different pairs have intersection pairing one modulo two. The lifted directions therefore span in characteristic zero and pair nontrivially with one another.

Write $N_v(x)=\langle v,x\rangle v$. The Lie algebra of the Zariski closure contains $N_v$ for each of these directions, since powers of $1+cN_v$ fill a Zariski dense subset of the one-parameter group when $c\ne0$. The bracket for two directions is
$$
 [N_v,N_w]x=\langle v,w\rangle
      (\langle w,x\rangle v+\langle v,x\rangle w).
$$
Selecting a basis of directions now gives all symmetric tensors, hence the full symplectic Lie algebra.

In the arithmetic problem the multipliers on all factors agree. Consider the subgroup of multiplier one, which contains the inertia groups just used. In the spatial problem the geometric action already has multiplier one. In either case the Lie algebra projects onto each simple symplectic summand. For any two distinct sets, choose an element occurring in only one. Its collision gives a Lie algebra element nonzero on that factor and zero on the other. This excludes a graph of an isomorphism. The subdirect Lie algebra is consequently the whole direct sum. Indeed, induct on the number of factors. A zero kernel on deleting the last factor would give a surjection from the preceding direct sum to a simple algebra, factoring through one summand, which was just excluded. A nonzero kernel is the entire last summand. The ambient product is connected, so the full algebraic group at multiplier one is the product. This is the independence argument underlying the use of trace functions in [5].

### A quantitative spatial estimate

Remove the union of fixed roots from the affine parameter line and call the result $U$. Normalize each first cohomology sheaf by the constant Frobenius factor $p^{-1/2}$, choosing the positive square root for complex traces. It is pure of weight zero. A tensor product taking $r_E$ copies of each sheaf has rank $R=\prod_E(2g_E)^{r_E}$. All these sheaves are tame, including at infinity. Indeed every branch point is rational over the function field, so geometric monodromy acts trivially modulo two and its compact image on the Tate modules is pro-2. Wild inertia is pro-$p$.

Writing $T_E$ for the normalized trace and $d$ for the size of the union of the fixed sets, we have
$$
 \frac1{|U(\mathbb F_p)|}\sum_{t\in U(\mathbb F_p)}\prod_E T_E(t)^{r_E}
 =\mathbb E\prod_E(\operatorname{tr}U_E)^{r_E}+O_d(R/\sqrt p).
 \tag{5}
$$
Here the $U_E$ are independent compact symplectic matrices. To see the uniformity in the powers, use the compact-support trace formula as in [5, p. 28]. Degree zero vanishes. In degree two the coinvariants are the invariants of the product group, by semisimplicity. Normalized arithmetic Frobenius is symplectic in each factor, so it fixes all these invariants. The degree-two contribution is $p$ times their dimension, which is the Haar integral by averaging. The tame Euler characteristic is $(1-d)R$, so the dimension in degree one is at most $dR$. Deligne's weight bound [6] gives an error at most $dR\sqrt p$ before division. Replacing $p$ by $p-d$ in the main term is harmless. This also proves uniformity when the sites vary.

Equation (5) proves weak convergence by polynomial approximation on a compact box. The trace of the defining representation has mean zero and variance one by irreducibility and character orthogonality. The endpoints $\pm B$ are attained on the product of groups by choosing signed identity matrices. Every neighborhood has positive Haar probability. This proves all of Theorem 1 including the extremal values. Removing a bounded number of positions leaves both limits unchanged.

## Peak statistics with counting noise

The key estimate at a moving threshold is particularly simple. By expanding the exponential using (5),
$$
 \underset{u\ {\rm empty}}{\operatorname{avg}}\ e^{-r(B-L(u))}
 =\mathbb E e^{-r(B-X)}+O_k(p^{-1/2})\qquad(r\ge0).
 \tag{6}
$$
Indeed the absolute weighted ranks of the terms in the expansion of $e^{rL}$ sum to $e^{rB}$, canceled by the prefactor. This avoids using a fixed-order moment estimate in a shrinking tail.

For one factor the Weyl integration formula gives the density of the unordered eigenvalue pair sums $x_i=2\cos\theta_i$ on $[-2,2]^g$ as
$$
 \frac{1}{g!(2\pi)^g}
 \prod_{i<j}(x_i-x_j)^2\prod_i\sqrt{4-x_i^2}.
$$
One can normalize by integrating the squared Vandermonde determinant in the monic Chebyshev basis for the semicircle weight. Near the positive endpoint substitute $x_i=2-y_i/r$. After extracting $r^{-d_g}$ the remaining Laplace integral tends by domination to
$$
 \frac{1}{g!\pi^g}\int_{(0,\infty)^g}
 e^{-\sum y_i}\prod_{i<j}(y_i-y_j)^2\prod_i\sqrt{y_i}\,dy_i
 =\pi^{-g}\prod_{j=0}^{g-1}j!\,\Gamma(j+3/2).
$$
For the last equality expand the two determinants and integrate. Factoring $\Gamma(i+3/2)$ from row $i$ of the moment matrix, numbered from zero, leaves a Vandermonde of monic rising factorials. Negating a Haar matrix preserves its law. Multiplying the scaled endpoint estimates gives
$$
 \mathbb E e^{-r(B-X)}\sim C r^{-\alpha}\qquad (r\to\infty).
 \tag{7}
$$

### Reduction to independent normal errors

Define $\xi(u)=w(Z(u)-z(u))$. For empty $u,u'$ its covariance is
$$
 \frac1{pA^2s^2}
 \sum_x \chi(x-u)\chi(x-u')m_x(1-m_x)
 ={\bf1}_{u=u'}+O(p^{-1/2})
 \tag{8}
$$
uniformly. Expand the polynomial for $m_x$ and use $\chi^2=1$ off the exceptional points. On the diagonal the constant term of $m_x(1-m_x)$ is $A-A^2\prod_i(1+\rho_i^2)=A^2s^2$. This is positive since $0<\rho_i<1$ and $A^{-1}=e^b\prod_i(1+\rho_i)$. Off the diagonal the two trial factors survive, so every sum has a nonempty squarefree part. The Weil bound proves (8).

There are $pN$ independent bounded vector summands before normalization by $\sqrt{pN}$. Their entries are $\chi(x-u)(Y_{x,j}-m_x)/(As)$. The rectangle central limit theorem [7, Proposition 2.1] applies with bounded moment and exponential parameters by (8). Its error is $O((\log^7(p^2 N)/(pN))^{1/6})$. Thus we can replace $\xi$ in the peak event by a Gaussian vector of the same covariance, even with different thresholds at every coordinate.

Here are details of a second replacement, since the shifts in this problem matter. Add any deterministic offsets and smooth the maximum by $\lambda^{-1}\log\sum_j e^{\lambda x_j}$ with $\lambda=\log p/\eta$, $\eta=p^{-1/8}$. The error is at most $\eta$. Its gradient has 1-norm one and the sum of absolute Hessian entries is at most $2\lambda$. Compose with a smooth decreasing step of width $\eta$, whose first two derivatives are $O(\eta^{-1})$ and $O(\eta^{-2})$. Gaussian covariance interpolation, differentiating the expectation by Gaussian integration by parts as in [8, §2], bounds the difference from independent standard normals by
$$
 O\left(p^{-1/2}(\eta^{-2}+\lambda/\eta)\right)=o(1).
$$
This sandwiches the desired probability by the independent probabilities with thresholds shifted by $O(\eta)$ in noise units, up to $o(1)$. Singular covariance matrices follow by continuity.

### The independent maximum

For the threshold in (1), put $l=v+y/v$ and $R_u=B-L(u)\ge0$. The error from replacing $z$ by $L$ is $O(w/\sqrt p)=o(1/v)$ in noise units for the stated range of frames. The smoothing shift is also $o(1/v)$. With $\phi,\bar\Phi$ the standard normal density and upper tail,
$$
 \sum_{u\ {\rm empty}}\bar\Phi(l+wR_u)
 \sim p\,\frac{\phi(l)}{l}\, C(lw)^{-\alpha}.
 \tag{9}
$$
Indeed Mills' estimate supplies the factor $\phi(l)/l$ and the additional factors
$$
 e^{-lwR_u}\frac{l}{l+wR_u}e^{-(wR_u)^2/2}(1+O(l^{-2})).
$$
On $lwR_u\le\sqrt l$ the factors after the first are uniformly $1+o(1)$. Outside, the first is at most $e^{-\sqrt l}$, negligible against every fixed power of $1/\log p$. Equations (6) and (7) now give (9), since $lw$ grows at most as a power of $\log p$.

The definition of $v$ gives $v\sim\sqrt{2\log p}$. Substitution in (9) yields $e^{-y}$. The largest individual tail tends to zero, hence the probability that none exceeds tends to $\exp(-e^{-y})$. The same limit holds with the two vanishing threshold shifts. This proves (1). The simpler maximum formula follows from $v-\sqrt{2\log p}=o(1)$ and $w$ bounded below. For $N>(\log p)^2$ a union bound with Hoeffding's inequality already controls the uniform noise by $o_{\Pr}(1)$ in $Z$ units.

### A source just above the background

Continue to normalize by the original $A$. At an added site $a$, the expected increment in $Z(u)$ is
$$
 \frac{1-e^{-\beta/\sqrt p}}{A\sqrt p}
 \sum_x\chi(x-u)M(x-a)(1-m_x).
$$
At $u=a$ the constant term after expanding the summand is $A/2$. At all other empty sites it is zero. As in (4) the remaining sums are $O(\sqrt p)$. The increment is therefore $\beta/2+o(1)$ at $a$ and $o(1)$ elsewhere. Couple the extra counts independently to the old frames. Each cell changes with probability $O(p^{-1/2})$. For the centered increment, Bernstein's inequality and a union bound give a uniform error
$$
 O_{\Pr}\left(\sqrt{\frac{\log p}{N\sqrt p}}+\frac{\log p}{N\sqrt p}\right).
$$
The noise at the single specified site itself tends to zero in probability since $N\to\infty$. Deleting that site leaves the other maximum limit unchanged, uniformly in its choice, by (9) or the positive fractions near both endpoints. The new site's worst mean tends to $-B+\beta/2$, while the competing maximum tends to $B+s\sqrt{2/c}$. This proves (2) including failure by choosing an original minimizing site. Uniformity refers to the worst choice before drawing the noise.

## A second experiment across mask lengths

Fix distinct integer sites and an integer empty position $t$. Ignore the finitely many primes causing collisions. Assume that each $a_i$ meets $t$ modulo some odd prime that produces no other collision among these $k+1$ points. The preceding simultaneous-group argument applies over $\mathbb Q$ to the product of all curves (3) with $u=t$. In particular the normalized joint group has maximal compact $\prod_S\mathrm{USp}(2g_S)$.

**Conditional prediction.** Assume the classical joint Sato–Tate equidistribution for first cohomology of this product, as proposed in the [gln statement](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37664-L37670). Then $z(t)$, sampled over primes in increasing order with equal weight per prime, has limiting law $X$. Indeed first cohomology of the product is the direct sum of the spaces in (4). The weight-one normalization divides each Frobenius eigenvalue by $\sqrt p$, and each trace is constant on conjugacy classes of the product. Equidistribution in that maximal compact gives the required independent traces and the correction in (4) tends to zero. We use the intended interpretation of the [cohomology clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L24297-L24300) and the [law](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L6580-L6619). Individual Sato–Tate laws do not imply the joint one. We make no assertion here about the verification status of the release or its necessity in small examples.

The collision condition holds for a density-one set of integer scenes for any fixed $k,t$, using expanding boxes for the $k$ sites. At a large prime $q$ the specified collision with no other has probability $q^{-1}\prod_{j=1}^{k-1}(1-j/q)$ for independent uniform residues. For any finite list of primes these tests are independent in the box limit by the Chinese remainder theorem. The product of failure probabilities tends to zero since prime reciprocals have divergent sum. A union bound over $i$ suffices.

For instance $t=0$ and sources $29,31,37,41,43,47$ use each indicated prime as its own witness. All source differences are smaller than 29. The 57 factors include 35 of genus one, 21 of genus two and one of genus three. Conversely with $t=0$ and sources $-1,1$, the cubic character sum of $x(x^2-1)$ vanishes at every prime $3\bmod 4$ by pairing $x$ with $-x$. By the prime number theorem for arithmetic progressions, any weak limit across primes has an atom of mass at least $1/2$ at zero. The continuous semicircle law is impossible. Scanning a mask and holding a pixel fixed are different experiments.

## Numerical checks and limits

With rates $\log3$ and no background we formed the expected pixel numerators $3^k-3^{k-j}$ directly, where $j$ shadows transmit at that cell. At the six-source scene above we compared direct decoding with a reconstruction from all 57 curve traces, including exact corrections at the six exceptional cells and at infinity. All 1,743 empty-position comparisons agreed over five lengths from 53 to 1,009. Across the 2,247 primes between 47 and 20,000, excluding 47, the one-position variance was 1.3980 against the proposed limit $5385/4096=1.3147$ to four decimals. The largest value 4.02 is far short of the support endpoint $547/32$. The endpoint is an asymptotic statement with a very small tail. The symmetric control had a zero cubic sum at all 1,128 tested primes in its indicated class.

For two sources at $0,1$, mask length 524,287 gave maximum mean artifact 0.499947 and variance 0.062501, against limits 0.5 and 0.0625. At this same length an extra source at the least favorable position 30,513 had signed margins $-0.10375$ and $+0.09570$ over its largest competitor in the noise-free mean image at $\beta=1.8,2.2$ respectively. The predicted $\beta$ threshold at infinite $c$ is 2. With three consecutive equal sources the neighboring covariance was 0.06255 against 0.06250.

At length 8,191 the maximum mean artifact was 0.486166 and the real mean peaks were near 45.24. The table uses 1,024 independent repetitions at each exposure. The third column uses the exact means and marginal variances in a product of Gaussian distribution functions. The final column uses (1) with $y=-\log\log2$.

| Frames | Simulated median peak | Gaussian diagnostic | Limit estimate |
|---:|---:|---:|---:|
| 1 | 3.232 | 3.237 | 3.221 |
| 32 | 0.879 | 0.878 | 0.846 |
| 256 | 0.602 | 0.603 | 0.582 |

The asymptotic expression is less accurate than the finite Gaussian diagnostic in this example. We give no finite-confidence calibration for an instrument.

### Where the limit formula fails

This check and the next were added after a second review. The table above is the easy case of two sources. With three or four sources of rate $\log3$ and no background, the quantity under the root in the definition of $v$ is negative in every row of the next table, so (1) gives no number at all. For 128 frames it becomes positive only near $p\approx10^{10}$ for three sources and $p\approx10^{29}$ for four. At lower rates the root can be real and the value still wrong. For four sources of rate 0.3 at length 32,771 and 128 frames, (1) gives 0.71 where the simulated median is 0.36. The finite Gaussian diagnostic works in all these cases. The bound $B$ is also far from the maximum at these lengths. In the table, the mean column is the largest artifact in the exact mean image, the median column is the simulated median peak and the last column is the finite diagnostic.

| Sources | Length | Frames | $B$ | Mean | Median | Gaussian |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 8,191 | 256 | 1.75 | 1.33 | 1.40 | 1.39 |
| 3 | 32,771 | 128 | 1.75 | 1.47 | 1.57 | 1.57 |
| 4 | 32,771 | 128 | 4.25 | 2.54 | 2.60 | 2.61 |
| 4 | 524,287 | 128 | 4.25 | 2.88 | 2.96 | 2.97 |

The sources sit at $0,5,17$ and, for four, $40$. The medians use 200 repetitions, or 60 at the longest mask. For a real instrument use the exact mean image and a finite noise calculation, not the limit.

### A better decoder on the same frames

The systematic artifact depends only on which of the known sources reach a cell. Group the cells by their open and closed pattern for the $k$ known sources, let $\widehat m(x)$ be the average click rate over the group of cell $x$, and decode $\bar Y_x/\widehat m(x)$ in place of $\bar Y_x$. The normalized mean is then nearly flat without a new source, and $\sum_x\chi(x-u)=0$ removes it.

We compared the two decoders on identical frames at length 16,381, with known sources at 17 and 113 of rate $\log3$, background 0.12 and 59 frames. A faint source of rate $\beta/\sqrt p$ was placed at a position where the old mean score is lowest. For these values (2) asks for $\beta$ near 3.13. The table counts exact localizations in 500 trials.

| $\beta$ | Direct decoder | Pattern-normalized decoder |
|---:|---:|---:|
| 0.774 | 0 | 331 |
| 1.238 | 0 | 499 |
| 1.934 | 0 | 500 |

So (2) measures the cost of direct decoding. It says nothing about the faintest source these frames can reveal. We make no optimality or priority claim for the second decoder. It needs the positions of the known sources, as does the search in the corollary.

### What the model leaves out

Partial mask coding, scattering, read noise, dead time between frames, drifting flux and subpixel source positions require separate models. In particular, recovering intensity from the no-click probability before decoding, as in [3], can remove the systematic effect in an ideal infinite exposure. Our limits quantify the cost of direct decoding.

## References

1. E. E. Fenimore and T. M. Cannon, [Coded aperture imaging with uniformly redundant arrays](https://doi.org/10.1364/AO.17.000337), Applied Optics 17, 337–347 (1978).
2. J. Ding, M. Noshad and V. Tarokh, [Complementary Lattice Arrays for Coded Aperture Imaging](https://arxiv.org/abs/1506.02160), §III, especially (15) and the quadratic-residue construction. Our origin convention differs.
3. S. H. Chan, [What Does a One-Bit Quanta Image Sensor Offer?](https://arxiv.org/abs/2208.10350), §II, especially the zero-read-noise threshold model.
4. J. Yelton, [Boundedness results for 2-adic Galois images associated to hyperelliptic Jacobians](https://arxiv.org/abs/1703.10917v5), §§2–4 and §6.
5. É. Fouvry, E. Kowalski and P. Michel, [A study in sums of products](https://arxiv.org/abs/1405.2293), especially the simultaneous monodromy criterion and pp. 27–29 on trace estimates.
6. P. Deligne, [La conjecture de Weil II](https://doi.org/10.1007/BF02684780), Publications Mathématiques de l’IHÉS 52 (1980), Théorème 3.3.1.
7. V. Chernozhukov, D. Chetverikov and K. Kato, [Central Limit Theorems and Bootstrap in High Dimensions](https://arxiv.org/abs/1412.3661), Proposition 2.1.
8. V. Chernozhukov, D. Chetverikov and K. Kato, [Comparison and anti-concentration bounds for maxima of Gaussian random vectors](https://arxiv.org/abs/1301.4807), §2.
9. B. Grove and H. Saad, [Hypergeometric Distributions and Joint Families of Elliptic Curves](https://arxiv.org/abs/2501.13330), Theorem 1.5, Corollary 1.6 and Remark 1.10.
