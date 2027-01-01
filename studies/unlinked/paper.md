## Abstract

If the predictors and responses in a linear regression are observed separately, how many regression vectors can give exactly the same population data? For independent unit-variance predictors with at most one Gaussian, we obtain a sharp distinction between two and three dimensions and between every fixed moment cutoff and all moments. Two predictors allow at most eight vectors with only second moments. In every dimension $d\ge3$, smooth positive non-Gaussian densities having any prescribed finite number of moments can give a continuum of solutions, all requiring every predictor. With all moments, if $K$ predictors are non-Gaussian, the sharp bound is $2^d K!$. Even when all $d$ predictors have different, strongly log-concave densities, the maximum can be attained with $d!$ distinct answers after ignoring signs and permutations. The continuum uses Linnik's 1953 characteristic functions. We prove a matching dimension bound under the stated Gaussian restriction. These results resolve the closing conjecture of Balabdaoui, Slawski and Steffani. The factorial bound comes from showing that each row of a family of equivalent solutions must attain some coordinate maximum. Otherwise a contraction forces the active predictors to be Gaussian.

## 1. Population regression with no observation links

Let $X=(X_1,\ldots,X_d)$ have independent real coordinates, each of variance one. We know the law of $X$ and, separately, the response law. For fixed additive noise $\epsilon$ independent of $X$, define

$$
 \mathcal B=\left\{\beta\in\mathbb R^d:
     \mathcal L(\beta^\top X+\epsilon)=\mathcal L(Y)\right\}.
 \tag{1}
$$

The noise may be zero. We compare parameter values using the same noise law. No independence between two candidate predictions on the same $X$ is assumed. A noiseless response law is **minimal** if no choice of coefficients on a proper subvector can represent it in distribution.

[Balabdaoui, Slawski and Steffani, §2 and pp. 11–12](https://arxiv.org/pdf/2507.14986v1#page=11) call a finite $\mathcal B$ weak identifiability. Their closing conjecture suggests that minimality, independence, unit variances and at most one Gaussian imply identification up to signs and permutations. They review the classical result of Marcinkiewicz for identically distributed predictors with all moments, and in Theorem 6 prove a two-variable bound under fourth-moment restrictions. The distinction between a finite list and a single list of absolute values up to order is central here.

### Theorem 1

Suppose at most one predictor is Gaussian. Write $K$ for the number of non-Gaussian predictors.

1. If all absolute moments of the predictors exist, there are at most $K!$ different **ordered** vectors $(|\beta_1|,\ldots,|\beta_d|)$ in (1). Thus $|\mathcal B|\le 2^d K!$. Both bounds are sharp, even with minimal responses. The $K!$ vectors can all remain different after sorting, with pairwise distinct smooth, positive and strongly log-concave predictor densities.

2. If $d=2$, finite variances alone give at most two ordered absolute vectors and at most eight signed vectors. With one Gaussian the bounds drop to one and four. These bounds are sharp.

3. For $d\ge3$ and finite variance, $\mathcal B$ is contained in a countable union of $C^1$ manifolds of dimensions at most $d-2$, including points. In particular its Hausdorff dimension is at most $d-2$. For every $d\ge3$ and every finite $M>0$, there are independent predictors of variance one with symmetric, pairwise distinct, everywhere positive smooth densities, all with finite $M$th absolute moment, for which a minimal noiseless response has a $(d-2)$-dimensional continuum of solutions with positive coefficients. The predictor characteristic functions never vanish. There are uncountably many inequivalent solutions after allowing signs and permutations.

All upper bounds hold for arbitrary common independent noise, with no moment or nonvanishing assumptions on that noise. The constructions giving equality or nonidentifiability already work before adding noise. For $d=1$ the variance fixes the absolute coefficient. Section 4 also settles the Laplace versus Student example in §4.5 of the source.

In particular, the conjecture fails in every dimension above one. Having all moments recovers finiteness and the familiar worst-case factorial count, but the solutions can reflect genuinely different weights on the observed coordinates. A law learned perfectly from unlinked samples may still leave the regression vector unresolved.

## 2. Why each solution must attain a maximum

Write $\varphi_W$ for a characteristic function. Equality in (1) implies equality of the noiseless characteristic functions near zero, since $\varphi_\epsilon$ is continuous and equals one at zero. This local implication suffices for both positive results. For an independent copy $X'$ put

$$
 Z_i=(X_i-X_i')/\sqrt2 .
$$

The $Z_i$ are symmetric, independent, and of variance one. Taking squared moduli after rescaling shows that all the sums $\sum_i|\beta_i|Z_i$ for $\beta\in\mathcal B$ have identical characteristic functions near zero. In the all-moment setting they therefore have identical moments. They need not be assumed moment determinate.

### Two elementary facts about Gaussianity

We give details to isolate the analytic input, which follows the classical reasoning of [Marcinkiewicz](https://doi.org/10.1007/BF01210677) and [Cramér](https://doi.org/10.1007/BF01180430).

If the moment generating function $P$ of a symmetric random variable is entire, zero-free, and satisfies $|P(z)|\le\exp(C(1+|z|^A))$ for finite $A,C$, the variable is Gaussian, possibly degenerate. Indeed take the entire logarithm $p$ with $p(0)=0$. On a circle of radius $r$, $\Re p$ has mean zero and upper bound $C(1+r^A)$, so its mean absolute value is at most twice this bound. The $k$th positive Fourier coefficient of $\Re p$ is half the $k$th Taylor coefficient of $p$ times $r^k$. Letting $r\to\infty$ shows that $p$ is a polynomial. It is real and even on the real axis, and nonnegative there. If its degree were $m>2$ with positive leading coefficient, $\Re p(z)\le p(\Re z)$ at $z=r e^{2\pi i/m}$ would contradict $1>|\cos(2\pi/m)|^m$ for large $r$. This proves the claim.

Also, $Z_i$ is Gaussian only if $X_i$ is. For centered $X_i$, Gaussianity of $Z_i$ implies
$M(t)M(-t)=e^{t^2}$ on the real axis for the moment generating function of $X_i$. Both factors are finite by independence and each is at least one by Jensen's inequality. Thus $M$ is entire with $|M(z)|\le e^{|z|^2}$, and the same identity extends to complex arguments. It has no zeros. The polynomial argument just given with $A=2$ shows Gaussianity, without requiring symmetry in this case. Centering changes neither conclusion.

### Lemma 2. The maximum property

Let $\mathcal A$ be any nonempty **finite** family of nonnegative rows $a=(a_1,\ldots,a_d)$ with all moments of $\sum_i a_i Z_i$ equal across the family. Assume the $Z_i$ have all absolute moments. Delete coordinates identically zero in $\mathcal A$. If a non-Gaussian coordinate remains, each row attains $M_i=\max_{a\in\mathcal A}a_i$ at some remaining non-Gaussian index $i$.

**Proof.** Suppose a row $b$ is strictly below every such maximum. Let $I$ be the remaining non-Gaussian indices, $k=|I|>0$. For each $i\in I$ choose one row $a^{(i)}$ attaining its maximum. Compare the sum of independent copies of the $k$ forms indexed by these chosen rows with the sum of $k$ independent copies for $b$. All summands are taken independently, even if rows repeat. The moments of the two sums agree, by expanding products.

For $i\in I$ write $P_i(t)$ for the formal exponential moment series of $M_i Z_i$. These series have only nonnegative even coefficients. If $\preceq$ denotes coefficientwise inequality, then

$$
 \prod_{i\in I}P_i(t)
 \preceq e^{\sigma^2 t^2/2}\prod_{i\in I} P_i(b_i t/M_i)^k ,
 \tag{2}
$$

where $\sigma^2$ is the total Gaussian variance on the repeated-row side. Indeed each maximal factor occurs on the chosen-row side. All extra factors have nonnegative coefficients and constant one. Choose $\rho\in(0,1)$ strictly larger than every $b_i/M_i$. Put

$$
 F(t)=e^{t^2/2}\prod_{i\in I}P_i(t)=\sum_{m\ge0} u_m t^{2m}.
$$

For an integer $N\ge k$ with $N\rho^2\ge1+\sigma^2$, (2) gives

$$
 F(t)\preceq F(\rho t)^N .
 \tag{3}
$$

This formal inequality gives actual exponential moments. Choose $m_0\ge1$ so that
$\rho^{2m}\binom{m+N-1}{N-1}<1$ for every $m\ge m_0$. Choose $B\ge1$ with $u_m\le B^m$ for $1\le m<m_0$. For $m\ge m_0$ the coefficient on the right side of (3) is a sum over weak compositions into $N$ parts, multiplied by $\rho^{2m}$. Exactly $N$ compositions contain an index $m$, giving $u_m$ each. All other products are bounded by $B^m$ by induction. If $u_m>B^m$, the total bound is strictly less than $u_m$, impossible. Hence the series has positive radius.

For real $t\ge0$, (3) and nonnegativity now extend convergence to every $t$ by repeated dilation. Iteration to a fixed bounded interval gives $\log F(t)=O(1+t^A)$ for some finite $A$, since the number of steps is at most a constant plus $\log(1+t)/\log(1/\rho)$. The constituent series are genuine entire moment generating functions by monotone convergence of the hyperbolic cosine series and symmetry. Their absolute values are bounded by $F(|z|)$.

Return to the **equality** of the two full products, valid as an entire identity. If any $P_i$ has a zero, choose a zero $z$ of smallest modulus among those of the finitely many $P_i$. The chosen-row side vanishes there. The repeated-row side has only Gaussian factors and terms $P_i(b_i z/M_i)$ at strictly smaller moduli. None vanishes. This contradiction shows that all $P_i$ are zero-free. The preceding Gaussianity argument contradicts $i\in I$, proving the lemma.

### Counting the rows

Induct on the number of non-Gaussian coordinates. With at most one Gaussian and no other coordinates, variance alone determines the only possible magnitude. Delete identically zero coordinates. If $k$ non-Gaussian coordinates remain, Lemma 2 covers the rows by $k$ classes, each fixing one of these coordinates at its maximum. Within a class remove that common coordinate. The remaining sums still have equal moments, since a common formal moment factor with constant term one can be canceled. By induction there are at most $(k-1)!$ distinct remaining rows in each class. This proves the $K!$ bound for every finite subfamily and hence for the entire set.

The proof also shows that for fixed all-moment predictors a finite, possibly distribution-dependent list of noiseless moments suffices for the same bound. Indeed differences of two candidate moments at each order are polynomials in a pair of coefficient vectors. The ideal they generate is generated by finitely many of them by the Hilbert basis theorem. Equality of these finitely many moments thus gives equality at every order. There is no universal cutoff even among strongly log-concave densities. For any prescribed order $m\ge2$, add to the standard Gaussian density a sufficiently small nonzero multiple of the $(m+1)$st derivative of a smooth nonzero compactly supported bump. Positivity and strictly negative log curvature persist uniformly, and integration by parts keeps the first $m$ moments exactly Gaussian. Independent copies then yield the same moments up to $m$ on the entire unit coefficient sphere.

## 3. Sharpness with different smooth predictors

Choose $t=1/4$. Let $Z=(2G+E)/\sqrt5$ where $G$ is standard Gaussian and $E$ an independent uniform sign. Take distinct positive integers $m_1,\ldots,m_K$. With all $Z_{ij}$ independent copies of $Z$, put

$$
 c_i^2=\sum_{j=0}^{m_i-1}t^{2j},\qquad
 X_i=\frac1{c_i}\sum_{j=0}^{m_i-1}t^j Z_{ij}.
 \tag{4}
$$

Each $X_i$ is symmetric and has variance one. These are finite mixtures of Gaussians of common variance $s^2=4/5$, with centers bounded in absolute value by $A=1/(\sqrt5(1-t))<s$. The second derivative of the log density is $-1/s^2$ plus the posterior variance of the center divided by $s^4$, as follows by differentiating the mixture. It is at most $-(s^2-A^2)/s^4<0$. Their characteristic functions have first positive zero $\pi\sqrt5\,c_i/2$, so the laws are non-Gaussian and pairwise distinct.

Set $m=\sum_i m_i$ and take as target the law of $\sum_{j=0}^{m-1}t^j Z_j$ with independent copies. In any permutation of the $K$ blocks let $L_i$ be the total length preceding block $i$. Then

$$
 |\beta_i|=t^{L_i} c_i
 \tag{5}
$$

gives the target, by concatenating the blocks. The unordered magnitudes determine the permutation. Each value lies in $[t^{L_i},2t^{L_i})$, disjoint for different integer offsets. The residual factor $c_i$ identifies its block. There are $K!$ such answers even up to signs and permutations. Each permits every choice of signs.

Minimality can be checked without assuming a unique factorization theorem. A sum of independent scaled copies of $Z$ has characteristic function equal to a nonzero Gaussian factor times a product of cosines. Its first positive zero determines the largest absolute scale and its multiplicity. Removing those cosine factors by cancellation near zero and analytic continuation, then iterating, recovers all nonzero scales with multiplicities. A proper subset of the blocks cannot produce the $m$ scales of the target. If there is also a Gaussian predictor, append a standard Gaussian with coefficient magnitude two to the target. The same zeros still force every block and determine the variance contributed by the blocks, so the Gaussian must be used too. Its magnitude two is outside all the block ranges that occur. This proves sharpness and minimality, including the trivial case of just one Gaussian.

## 4. Why two predictors are special

All moments are unnecessary when $d=2$. The key fact is a sign near zero for a logarithmic derivative, even if the fourth moment is infinite.

### Lemma 3

For a symmetric, unit-variance non-Gaussian $Z$, define for sufficiently small $s\ge0$

$$
 A(s)=\mathbb E\cos(\sqrt s\, Z),\qquad
 f(s)=\log A(s)+s/2.
$$

Then $f'$ is continuous at zero with $f'(0)=0$ and has constant strict sign on some interval $(0,s_0)$.

**Proof.** Write $A_0(s)=e^{-s/2}$. Let $2m\ge4$ be the first even moment at which $Z$ differs from a standard Gaussian $G$, including an infinite moment as a difference. Such an $m$ exists, since equality of all even moments would give the Gaussian hyperbolic cosine series and hence, by symmetry, Gaussianity. The moments up to $2m-2$ imply $A(s)-A_0(s)=o(s^{m-1})$ by Taylor expansion at zero.

Differentiation using the finite variance gives

$$
 A'(s)=-\tfrac12\mathbb E[Z^2\operatorname{sinc}(\sqrt s\, Z)],
 \qquad \operatorname{sinc}(z)=\int_0^1\cos(uz)\,du.
$$

This formula includes $s=0$. After subtracting terms through degree $2m-4$ from the sinc series, the remainder has sign $(-1)^{m-1}$ for real arguments, allowing equality, and absolute value bounded by $|z|^{2m-2}/(2m-1)!$. Indeed the successive cosine Taylor polynomials alternate as global upper and lower bounds, by repeatedly integrating $1-\cos z\ge0$ twice from zero, and then averaging gives the sinc bounds. If the $2m$th moment is finite, dominated convergence gives

$$
 \lim_{s\downarrow0}\frac{A'(s)-A_0'(s)}{s^{m-1}}=
 \frac{(-1)^m}{2(2m-1)!}
   (\mathbb E Z^{2m}-\mathbb E G^{2m}).
$$

If it is infinite, Fatou's lemma applied to the signed remainder gives the same formula in the extended sense. Since
$A f'= A'-A_0'+(A-A_0)/2$,
the leading sign is fixed and nonzero. This proves the lemma.

### Three distinct squared magnitudes are impossible

The sums in §2 agree near zero, so their variances fix $\beta_1^2+\beta_2^2$. If this is positive normalize the common variance to one. Write $x=\beta_1^2$, $1-x=\beta_2^2$ after normalization. With $f_1,f_2$ from Lemma 3 (zero for a Gaussian), we have

$$
 f_1(xs)+f_2((1-x)s)
 \quad\text{independent of the chosen solution } x
 \tag{6}
$$

for sufficiently small $s$. Relabel to make $Z_1$ non-Gaussian. If $Z_2$ is Gaussian, strict monotonicity of $f_1$ near zero gives just one possible $x$.

Suppose three solutions satisfy $0\le u<v<w\le1$. Let $D_{a,b}$ average dilations over a uniform $U$ on $[a,b]$, so $(D_{a,b}F)(s)=\mathbb E F(sU)$. Differences in (6), divided by $s$ times the interval length, give

$$
 \begin{aligned}
 D_{v,w} f_1' &= D_{1-w,1-v}f_2',\\
 D_{u,v} f_1' &= D_{1-v,1-u}f_2'.
 \end{aligned}
$$

Dilations commute. Apply $D_{1-v,1-u}$ to the first equation and $D_{1-w,1-v}$ to the second. This eliminates $f_2'$ and yields $\mathbb E f_1'(sH)=\mathbb E f_1'(sL)$ with independent uniform factors

$$
 H=U_{v,w} U_{1-v,1-u},\qquad
 L=U_{u,v} U_{1-w,1-v}.
$$

Almost surely $0<L<v(1-v)<H\le1$, and $\mathbb E\log(H/L)<\infty$ even when $u=0$ or $w=1$. Integrate the identity against $ds/s$ between $\delta$ and a sufficiently small $R>0$. By substitution,

$$
 \mathbb E\int_{RL}^{RH} f_1'(t)\frac{dt}{t}
 =\mathbb E\int_{\delta L}^{\delta H} f_1'(t)\frac{dt}{t}.
$$

As $\delta\downarrow0$, the right side vanishes by continuity at zero and the logarithmic bound. The left side has a strict sign by Lemma 3. This contradiction proves part 2.

### Laplace and Student predictors

The source's [§4.5, example 3](https://arxiv.org/pdf/2507.14986v1#page=10) asks whether the standardized Laplace and $t_5$ laws identify both magnitudes for every angle. They do. Their characteristic functions at $t>0$ are

$$
 (1+t^2/2)^{-1}, \qquad
 e^{-\sqrt3 t}(1+\sqrt3 t+t^2),
$$

respectively. The second formula follows by differentiating the Fourier transform $\pi e^{-ct}/c$ of $(x^2+c^2)^{-1}$ twice in $c^2$ and normalizing at $c=\sqrt3$. The product at scaled arguments is real analytic for $t>0$, so equality near zero extends to the whole positive axis. Its log divided by $t$ tends to $-\sqrt3|\beta_2|$. This fixes the Student magnitude and variance fixes the other.

### Dimension in the finite-variance model

Here is the upper bound in part 3 of Theorem 1. As in (6), after fixing positive total variance and normalizing, set $x_i=\beta_i^2$ on the unit simplex. There is a **common** small interval $0<s<s_0$ on which

$$
 \sum_i f_i(x_i s)
 \quad\text{is fixed across all solutions}.
$$

Indeed the noise is nonvanishing near zero, there are finitely many functions, and $0\le x_i\le1$. Work on the relative interior of a fixed support face $I$, with $|I|\ge2$. If for some $s$ the values $f_i'(x_i s)$ are not all equal on $I$, the level equation has nonzero differential in a tangent direction to the face. The implicit function theorem then places the entire nearby solution set in a $C^1$ manifold of dimension $|I|-2$.

There is at most one point on this face at which all these derivatives agree for every sufficiently small $s$. If a Gaussian coordinate is present, its derivative vanishes, so Lemma 3 rules out agreement with the non-Gaussian coordinate. Otherwise suppose that $x$ and $y$ both have this property. For any $i,j\in I$, comparing the equalities at $s$ for $x$ and at $(x_i/y_i)s$ for $y$ yields

$$
 f_j'(x_j s)=f_j'((y_j x_i/y_i)s)
$$

near zero. Distinct scales would force this function to vanish there by iteration toward zero and continuity, contradicting Lemma 3. Thus every coordinate ratio agrees, so $x=y$ by normalization.

Second countability gives a countable cover by the regular patches, with at most one additional point for each face. Singleton faces contribute only points, and variance zero permits only the zero vector. Restoring signs and magnitudes by square roots is smooth on each relative interior. This proves the claimed dimension bound, including when the observed law itself has no finite variance due to additive noise. The example below attains it with every point having full support.

## 5. A continuum of minimal representations in three dimensions and above

### A family of characteristic functions

The family in (7) is classical. [Linnik (1953), Part II, §54, p. 281, case I](https://umj.imath.kiev.ua/index.php/umj/article/download/7733/9430#page=35) uses $\exp(-Au^2-|u|^\gamma)$ to make two linear forms of independent identically distributed variables equal in law. The $m=0$ branch of his Lemma XV, pp. 274–278, applies when $\gamma>2$ is not an even integer and $\lfloor\gamma/2\rfloor$ is even. Substituting $u=t/\sqrt{2A}$ gives (7) for all sufficiently small $\lambda=(2A)^{-p/2}$ when $\gamma=p=4k+1$. See also [Belomestny, Lemma 2.8 and the discussion after (36)](https://www.numdam.org/item/PS_2003__7__313_0.pdf#page=6) on related exponents. We reproduce the special case with a direct Fourier bound to verify moments and give an explicit admissible numerical range at $p=5$.

Let $p=4k+1$ with $k\ge1$. For all sufficiently small $\lambda>0$,

$$
 \varphi_\lambda(t)=\exp(-t^2/2-\lambda |t|^p)
 \tag{7}
$$

is a characteristic function with a strictly positive smooth density of variance one. All absolute moments of orders below $p$ exist. To prove this, subtract $e^{-t^2/2}$, divide by $\lambda$ and on $t\ge0$ write the result as

$$
 g_\lambda(t)=-t^p\int_0^1 e^{-t^2/2-u\lambda t^p}\,du.
$$

Its derivatives through order $p+2$ are integrable with uniform bounds for $0<\lambda\le1$, by domination by fixed polynomials times a Gaussian. On the positive half-line $g_\lambda^{(p)}(0)=-p!$, with all lower derivatives zero. Repeated integration by parts on this half-line gives

$$
 \int_0^\infty g_\lambda(t)\cos(tx)\,dt
   =\frac{p!}{|x|^{p+1}}+O(|x|^{-p-2}),
 \tag{8}
$$

uniformly. The sign follows because the coefficient of the derivative of order $2j+1$ is $(-1)^{j+1}$, and $p=4k+1$. Thus the inverse Fourier transform of (7) is the standard Gaussian density plus a perturbation of size $O(\lambda)$ everywhere and strictly positive perturbation outside a fixed compact interval. Choosing $\lambda$ small ensures positivity also inside. Fourier inversion gives mass one, all asserted moments follow from the tail, and the second derivative at zero fixes the variance. Smoothness follows from integrability of all polynomial frequency weights. The laws are non-Gaussian and their characteristic functions are positive everywhere.

### Minimality by a strict boundary gap

Choose $p>M$ as above and distinct admissible $\lambda_i$. Give $X_i$ characteristic function (7) with $\lambda=\lambda_i$. On the coefficient sphere $\sum\beta_i^2=1$ the entire response law depends only on

$$
 U(x)=\sum_{i=1}^d \lambda_i x_i^{p/2},\qquad
 x_i=\beta_i^2,\quad x_i\ge0,\quad\sum_i x_i=1 .
 \tag{9}
$$

Indeed its characteristic function is exactly $\exp(-t^2/2-U(x)|t|^p)$. Equality of response laws forces the variance and this value of $U$. Put $r=p/2>1$. On a face with nonempty allowed index set $I$ the minimum is

$$
 \mu_I=\left(\sum_{i\in I}\lambda_i^{-1/(r-1)}\right)^{1-r},
$$

by strict convexity and the Lagrange equation $x_i\propto\lambda_i^{-1/(r-1)}$. Thus the full minimum is strictly below every proper face minimum. Choose $c$ strictly in the gap. The level $U=c$ is nonempty, compact and interior. The only constrained critical point in the interior is the minimum, so this level is a smooth manifold of dimension $d-2$. Equivalently each ray in the simplex from the minimizer hits the level once before the boundary. Taking positive square roots gives a continuum of equivalent regression coefficients when $d\ge3$. No component can be dropped, since that would reach a proper face. This proves part 3. Distinct $\lambda_i$ make the predictor laws different, although the argument also works with a single common $\lambda$.

For an explicit example take $d=3$, $p=5$, $\lambda_i=10^{-10} i$, $i=1,2,3$, and $c=(2/5)10^{-10}$. In common units $10^{-10}$ the equal-weight point gives $6/3^{5/2}<2/5$, while the smallest face minimum $(1+2^{-2/3})^{-3/2}$ exceeds $2/5$. The bound below verifies the admissibility of all three laws.

### Explicit positivity check at $p=5$

We show $0<\lambda\le10^{-9}$ suffices. On $|x|\le6$ the absolute density perturbation is at most $8\lambda/\pi$ by direct integration of $t^5 e^{-t^2/2}$, less than the Gaussian density at six. For $x\ge6$ write

$$
 g_\lambda(t)=-t^5e^{-t^2/2}
 +\lambda\int_0^1(1-u)t^{10}e^{-t^2/2-u\lambda t^5}\,du .
$$

In the cosine integral of the first term integrate by parts twenty times. All boundary terms are nonnegative by the Taylor series, starting at $120/x^6$. The integral remainder is bounded by

$$
 x^{-20}\sqrt{(\pi/2)(25!+100\cdot23!+225\cdot21!)}
 < 80/x^6 .
$$

Indeed $t^5=\mathrm{He}_5+10\mathrm{He}_3+15\mathrm{He}_1$ in probabilists' Hermite polynomials, differentiation of each polynomial times the Gaussian raises its order up to sign, and Cauchy–Schwarz and orthogonality give the bound on the half-line.

For the second term integrate by parts six times. There are no boundary terms. Bound the absolute sixth derivative of $t^{10}e^{-t^2/2-u\lambda t^5}$ by $P_6(t)e^{-t^2/2}$ on $t\ge0$, where

$$
 P_0=t^{10},\qquad
 P_{j+1}=P_j'+(t+5\cdot10^{-9}t^4)P_j.
$$

This follows by coefficientwise absolute values. Bounding the integral of each $t^j e^{-t^2/2}$ by $b_j$ with $b_0=2$, $b_1=1$, $b_j=(j-1)b_{j-2}$ gives $\sum_j [t^j]P_6\,b_j<145000000$. Multiplication by $\lambda$ therefore costs less than $1/x^6$ in the cosine integral. This proves positivity, with both elementary factorial bounds replayed using rational arithmetic.

## 6. Comparison and limits

The [2025 identifiability paper](https://arxiv.org/abs/2507.14986v1) gives the conjecture, definitions, fourth-moment test and prior examples. Its Lemma 1 concerns full recovery of the noiseless law by cancellation. Our upper bounds use only local cancellation. Its Theorems 1–3 and [Ghurye and Olkin's survey](https://doi.org/10.2307/1425968) place the problem in the classical literature on equal linear forms, including Linnik's conditions on a prescribed pair of coefficient vectors. Theorem 2 of the 2025 paper concerns a prescribed pair of coefficient rows. It gives no moment or minimality guarantee for a non-Gaussian witness. Linnik's explicit construction works simultaneously for all the required rows. The strict gap to all boundary faces in (9) makes the resulting ambiguity minimal in the regression sense. The maximum property in Lemma 2 treats many candidate rows at once with different summand laws. This allows a sharp count even when the ambiguity is larger than relabeling. The later [deconvolution study of Balabdaoui, Di Noia and Durot, §2](https://arxiv.org/abs/2512.19929v2) studies estimation of the linear predictor law while allowing ambiguity of its coefficients.

This is a population result with a fixed predictor law. It concerns neither errors in estimating the response distribution from data nor the conditioning of a numerical inversion. In particular, finiteness does not supply separation between different fitted laws, and a finite moment cutoff depending on the predictor distribution is not an effective uniform algorithm.
