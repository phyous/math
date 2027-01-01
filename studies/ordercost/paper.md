## Abstract

Suppose a Gaussian mixture has at most $K$ components. Can one estimate its mixing measure as well as if the true count were given, at every minimum separation? We answer the question of Nguyen, Le, Rinaldo and Ho for fixed dimension and compact parameter classes with a fixed positive weight floor. For unknown shared covariance the optimal worst ratio to the count-informed minimax rate is $\Theta(\sqrt{\log n})$. For component-specific covariances it is $\Theta(1)$. This holds for the joint mixing measure and both marginals in expected Wasserstein distance of order one. The distinction comes from testing consecutive component counts. We obtain sharp exponents for count error in both models. A construction using the backward heat operator produces adjacent shared-covariance models that match through moment $2k-1$, even with all weights required to exceed any fixed floor below $1/k$.

## Two forms of uncertainty

In a Gaussian mixture, broad peaks can masquerade as several nearby narrow ones. We ask how the cost of learning the number of peaks compares to the cost of estimating the mixture parameters. Throughout, the count means the number of distinct mixture components. It need not equal the number of modes of the observed density.

The observations are $n$ independent draws from
$$
P_F=\sum_{i=1}^j w_i\,N(\mu_i,\Sigma_i),\qquad
F=\sum_{i=1}^j w_i\delta_{(\mu_i,\Sigma_i)} .
$$
The dimension $p$ and a count budget $K\ge2$ are fixed. Assume $1\le j\le K$, $\|\mu_i\|_2\le M$, and $v_- I\preceq\Sigma_i\preceq v_+ I$, where $M>0$ and $0<v_-<v_+<\infty$ are fixed. The distinct atoms have weights summing to one with $w_i\ge w_*$, for fixed $0<w_*<1/K$. We study two models separately.

* In the **shared** model every component has the same unknown covariance.
* In the **unshared** model each covariance may be different.

Let
$$
 \rho((\mu,\Sigma),(\nu,\Lambda))
 =\|\mu-\nu\|_2+\sqrt{\|\Sigma-\Lambda\|_F}.
$$
Write $\Delta(F)$ for the smallest $\rho$ distance between distinct atoms, capped at one, and set it to one for a single atom. With shared covariance this is ordinary mean separation capped at one. Denote the order-$j$ class with $\Delta(F)\ge\delta$ by $\mathcal F_j(\delta)$ in the model under discussion.

Our loss is the Wasserstein distance $W_1$ between two mixing measures, using the ordinary cost $\|\mu-\nu\|_2+\|\Sigma-\Lambda\|_F$. Thus one minimizes the expected cost over couplings of the two measures. We also consider $W_1$ for the mean marginal alone and for the covariance marginal alone, with their respective costs. Use $b=1$ for the joint and mean losses, $b=2$ for the covariance loss, and denote any chosen loss by $\ell$. The different exponent for covariance reflects that displacements of size $t$ in $\rho$ change covariance by at most $t^2$.

[Nguyen, Le, Rinaldo and Ho, §8](https://arxiv.org/abs/2612.46005v1) ask whether one estimator given the component budget can attain the minimax rates at every true count. Their Theorems 7.9(ii) and 7.12(ii) give the following benchmarks for known $j$ in these unstructured classes. For $j\ge2$ set
$$
r_j=
\begin{cases}
 2j &\text{shared},\\
 4j-2 &\text{unshared},
\end{cases}
\qquad
B_{j,b}(n,\delta)=
 \min\{ n^{-b/(2r_j)},\, n^{-1/2}\delta^{b-r_j}\}.
$$
Set $B_{1,b}=n^{-1/2}$. The known-count minimax expected loss is comparable to $B_{j,b}$, uniformly for sufficiently small $\delta>0$. One need not know $\delta$ to attain this benchmark. Constants below may depend on the fixed class parameters.

**Theorem 1 (price of adaptation).** Fix a sufficiently small constant $\delta_0>0$. In each model and for each loss,
$$
\inf_{\widehat F}
\max_{1\le j\le K}\ \sup_{0<\delta\le\delta_0}
\frac{\sup_{F\in\mathcal F_j(\delta)}
             \mathbb E_F \ell(\widehat F,F)}
     {B_{j,b}(n,\delta)}
\asymp
\begin{cases}
 \sqrt{\log n} &\text{shared},\\
 1 &\text{unshared}.
\end{cases}                                                     \tag{1}
$$
The estimators for the upper bounds need neither $j$ nor $\delta$, and one joint fit in each model works for all three losses. The shared lower bound already holds with the maximum restricted to any adjacent pair $k-1,k$ with $2\le k\le K$. For shared covariance the upper bound improves to a constant ratio at order $j\ge2$ when $\delta\ge C(\log n/n)^{1/(4j)}$.

**Theorem 2 (order estimation).** Suppose the separation lower bound $\delta$ is available for estimating the count. Let
$$
s_K=\begin{cases} 2K &\text{shared},\\4K-4 &\text{unshared}.\end{cases}
$$
For sufficiently small $\delta>0$ and all $n\ge1$ there are positive constants $c,C$ such that
$$
 c e^{-C n\delta^{2s_K}}\ \le\
 \inf_{\widehat j}\max_{1\le j\le K}\sup_{F\in\mathcal F_j(\delta)}
       \Pr_F(\widehat j\ne j)
 \ \le\ C e^{-c n\delta^{2s_K}} .                                 \tag{2}
$$

For example, with three components the shared model requires $n\delta^{12}$ large to distinguish the count, the same scale as the transition in the known-count estimation risk. In the unshared model the detection exponent is 16 while the transition exponent for estimation is 20. The gap between these exponents pays for reliable count selection. The unshared estimation benchmark itself is slower.

## What is already available

The fixed-order inverse inequalities are the key recent input. For a fixed degree $D=4K-2$, write $m(F)$ for the vector of raw moments of $P_F$ through degree $D$, including all mixed moments, and $z=\|m(F)-m(H)\|_\infty$. On the compact sets above the following estimates hold.

1. For a true order $j\ge2$ with weights at least $w_*$ and any fit $H$ with at most $j$ atoms in the same model,
$$
\ell(H,F)\le C\min\{z^{b/r_j}, z\,\Delta(F)^{b-r_j}\}.             \tag{3}
$$
These are the moment versions of [Nguyen et al., Theorems 3.3 and 4.5](https://arxiv.org/abs/2612.46005v1). For the shared joint law, add the mean and covariance bounds and use $\Delta\le1$ and bounded moment discrepancies. For two one-atom laws all three losses are $O(z)$ by the first two moments.
2. For an order $j$ compared with order $i<j$, there is a coupling with
$$
  \mathbb E_{\rm coupling}\rho^s\le C z,\qquad
 s=\begin{cases}2j&\text{shared},\\2(i+j)-2&\text{unshared}.\end{cases} \tag{4}
$$
Under sharing use Nguyen et al., Lemma G.15, which bounds the $2j$-th power of the order-$2j$ mean transport distance and the $j$-th power of the covariance difference. In the unshared case use their Eq. (G.20) and Lemma G.12 on the signed difference with at most $i+j$ support points, or [Haocheng Zhang, Theorem 2](https://arxiv.org/abs/2612.49006v1). No fitted weight floor is required.

In particular if the larger order is the truth and its separation is $\Delta$, some true atom has no fitted atom within $\Delta/2$. Otherwise the smaller support would have to meet $j$ disjoint open balls. The mass of that true atom gives
$$
 z\ge c\Delta^s,\qquad \ell(H,F)\le C z^{b/s}.                    \tag{5}
$$
The loss bound uses Jensen's inequality in (4), with the ordinary joint cost bounded by a constant times $\rho$ on the box.

Zhang's Theorem 7 already gives adaptation for unshared covariance in global $W_1$ risk, without a weight floor. We use the same principle of selecting the smallest acceptable moment fit. The extra point for (1) is that an underfit in that model can only occur well below the transition in the separated risk. Under sharing the exponent in (5) equals $r_j$, so this margin disappears. [Wu and Yang, Theorem 2](https://arxiv.org/abs/1807.07237) study adaptation to clustering of a mixture with a given budget. [Gassiat and Naulet, Theorems 3 and 5](https://arxiv.org/abs/2612.04129) study count recovery for known identity covariance. Here the unknown covariances change the indistinguishable pairs.

## Upper bounds

We give details of moment estimation to distinguish the high-confidence threshold used in selection from the mean error used in refitting. For any odd number $J\le n/2$ of blocks, use coordinatewise medians of the means over $J$ disjoint blocks of size $\lfloor n/J\rfloor$. The coordinate variances are uniformly bounded by some $V$ on the box. By Chebyshev's inequality each block has error above $4\sqrt{VJ/n}$ in a specified coordinate with probability at most $1/8$. By independence, the median fails in this coordinate with probability at most $2^J(1/8)^{J/2}$. A union bound over the fixed number of coordinates gives failure probability $O(e^{-cJ})$.

For (2), distinct counts have moment distance at least $c_0\delta^{s_K}$ by (5). Take an odd $J$ of order $c_1 n\delta^{2s_K}$ with $c_1$ sufficiently small and choose a closest moment vector among the admissible classes. On the good event the true vector is within one third of the separation in moment space, forcing the correct count. When $n\delta^{2s_K}$ is bounded, enlarge $C$ and use the trivial probability bound. The classes are compact with separation and weight floors fixed.

For (1), take $J$ of order $\log n$ large enough for failure probability $O(n^{-2})$. Denote the median vector by $Z^*$ and its tolerance by $\tau=C\sqrt{\log n/n}$. Select the smallest $i\le K$ whose model with at most $i$ atoms contains a moment vector at distance at most $\tau$ from $Z^*$. Use $K$ if none qualifies. In the selected model refit by minimizing distance to the ordinary empirical moment vector $Z$ from the whole sample. Allow vanishing weights in both fits. The parameter boxes with zero-weight slots are compact, and measurable minimizing choices exist by the measurable maximum theorem. Alternatively one can take the first fit within $1/n$ of the infimum in a fixed countable dense set for refitting. For the finitely many small sample sizes use a fixed fit.

Write $E=\|Z-m(F)\|_\infty$, with $\mathbb E E\le C/\sqrt n$ by the variance bound. On the good event, $i\le j$. If $i=j$, then $z\le 2E+1/n$ for the returned fit. By (3) and Jensen's inequality this part of the risk is $O(B_{j,b})$, also for $j=1$ using the linear bound. These are bounds on expectations with indicators, using unconditional moments of $E$.

If $i<j$, the selector has a witness with discrepancy at most $2\tau$ from the truth. Thus (5) gives $\Delta(F)\le C\tau^{1/s}$. Comparing the refit with that witness gives $z\le 2E+2\tau+1/n$, so the contribution to risk is at most $C\tau^{b/s}$. In the unshared model $s\le4j-4<r_j$. Hence
$$
 \tau^{1/s}=o(n^{-1/(2r_j)}).
$$
The class lower bound $\delta$ then lies below the known-count transition, and the risk is within its benchmark. Under sharing $s=r_j$. For $\delta\le C\tau^{1/r_j}$,
$$
 \tau^{b/r_j}\le C'\sqrt{\log n}\,B_{j,b}(n,\delta).
$$
For larger $\delta$ the underfit is impossible on the good event. The complement contributes only $O(n^{-2})$ by boundedness. This proves the upper bounds and the separated refinement. A one-component mean perturbation of order $n^{-1/2}$, or a variance perturbation of that order for covariance loss, already gives a constant lower ratio by the elementary two-point method. It also follows from the known-count minimax benchmarks.

## Adjacent orders with a shared covariance

The lower bound requires indistinguishable pairs with positive, nearly uniform weights even when the lower count is prescribed. A single Gaussian and its $k$-node Gauss–Hermite approximation would compare the wrong orders for $k>2$. Its smallest quadrature weight can also be far below $1/k$.

**Moment lemma.** For each integer $k\ge2$ and each $w_*<1/k$ there exist symmetric discrete laws $D_k,D_{k-1}$ on the line with exactly the indicated counts and a number $v>0$ such that
$$
 D_k\quad\text{and}\quad D_{k-1}*N(0,v)
$$
agree through degree $2k-1$. All weights exceed $w_*$, and $D_k$ has equal weights. Their moments of degree $2k$ differ.

**Proof.** For $k=2$ take the uniform law on $\{-1,1\}$ and a point mass at zero with $v=1$. For $k=3$ take the uniform law on $\{-1,0,1\}$ and the equal pair at $\pm\sqrt u$, where $u=\sqrt3/3$ and $v=(2-\sqrt3)/3$. The smaller law after convolution has second moment $u+v=2/3$ and fourth moment $u^2+6uv+3v^2=2/3$. All required odd moments vanish.

For $k\ge4$, start with $D_k$ uniform on the pairs
$$
 \pm\sqrt t,\quad\pm\sqrt{a_1},\ldots,\pm\sqrt{a_l},
 \qquad l=\lfloor k/2\rfloor-1 ,
$$
adding zero for odd $k$. The $a_i$ are distinct fixed positive numbers and $t>0$ will be sufficiently small. In the folded variable $y=x^2$ consider the polynomial functional
$$
 L_{t,v}(P)=\mathbb E_{X\sim D_k}
      \left[\left(e^{-(v/2)\partial_x^2}P(x^2)\right)_{x=X}\right].
$$
The exponential is a finite series on any polynomial. Each moment is a polynomial in $(t,v)$, so we can also use an open neighborhood of $(0,0)$ for the implicit function theorem. Convolution by a Gaussian of variance $v$ acts on polynomials by $e^{(v/2)\partial_x^2}$, by the Gaussian moment formula. Thus it suffices to realize $L_{t,v}$ on polynomials of degree through $k-1$ by a folded version of the smaller law. At $(0,0)$ the nodes are $0,a_1,\ldots,a_l$, with masses $2/k$ at every positive node and the remaining mass at zero.

First match degrees $0,\ldots,k-2$. When $k$ is even, keep the folded zero node fixed and vary all other nodes and all masses. When $k$ is odd, vary all nodes and masses, including the node starting at zero. In either case there are $k-1$ free variables. The derivative of the moment map is invertible. A linear relation among its rows would give a polynomial of degree at most $k-2$ that vanishes at each node and has derivative zero at each moving node, since the weights there are positive. Counting multiplicities requires at least $k-1$ zeros. Hence the polynomial must be zero.

The implicit function theorem gives analytic masses and real nodes near the starting configuration. Call the resulting law $Q_{t,v}$, allowing a folded node to be temporarily negative. Matching degree zero ensures normalization and all masses remain positive. Let $a_i(t,v)$ denote the nodes starting at $a_i$, and let $a_0(t,v)$ be the node starting at zero. Define the monic polynomial of degree $k-1$
$$
 A_{t,v}(y)=
 \begin{cases}
 y\prod_{i=1}^l(y-a_i(t,v))^2 & k\ \text{even},\\
 \prod_{i=0}^l(y-a_i(t,v))^2 & k\ \text{odd}.
 \end{cases}
$$
The remaining moment error equals $D(t,v)=L_{t,v}(A_{t,v})$, since the smaller law integrates this polynomial to zero and all lower moments agree. At $(0,0)$ the error is zero. For small $t>0$,
$$
 D(t,0)>0.
$$
Indeed $A_{t,0}$ is nonnegative on $[0,\infty)$. For even $k$ the $l+1$ distinct positive target nodes cannot all be among the $l$ positive roots. For odd $k$ the $l+2$ target nodes cannot all lie among the $l+1$ roots.

At the origin the derivative of $A_{t,v}$ in either parameter vanishes at every starting node, by its squared factors and the fixed factor $y$ when present. Therefore
$$
 D_v(0,0)=-\tfrac12\,
 \mathbb E_{D_k|_{t=0}}
 \left[\left.\partial_x^2 A_{0,0}(x^2)\right|_{x=X}\right]<0.
$$
At the real support points $A_{0,0}(x^2)$ has a local minimum zero. Its second derivative is strictly positive at each nonzero support point by its double root, and $l\ge1$. The implicit function theorem now supplies $v(t)$ with $D(t,v(t))=0$. It is positive for small $t>0$ because $D(t,0)>0$ and $D_v$ is strictly negative nearby.

For odd $k$ we must check that the moving node at zero becomes positive. Here $A_{0,0}$ has a double root at zero, so $D_t(0,0)=(2/k)A'_{0,0}(0)=0$. Hence $v'(0)=0$. Differentiating the lower moment equations along the solution at zero gives the functional $(2/k)P'(0)$. It is realized by moving only the folded zero node, of mass $3/k$, at speed $2/3$. By uniqueness for the linearized equations,
$$
 a_0(t,v(t))=\tfrac23t+O(t^2)>0 .
$$
All other nodes remain distinct and positive.

Split each positive folded node into a symmetric pair with half its mass at each square root. A fixed zero node stays single. This gives exactly $k-1$ atoms. The weights at the outer pairs tend to $1/k$. The inner weights tend to $2/k$ at the fixed zero in the even case or $3/(2k)$ per point in the odd case. Thus any required strict floor below $1/k$ holds by choosing $t$ small enough. The folded moments and the vanishing odd moments prove the claimed agreement. Finally the degree-$2k$ polynomial $\prod_{x_i\in\operatorname{supp}D_k}(x-x_i)^2$ has zero integral against $D_k$ and strictly positive integral against the smoothed smaller law. $\square$

## How close the observations can be

We record a standard scaling calculation to track the information in these moment identities. For fixed bounded lists $(u_i,B_i)$ with positive weights, form a scalar density by mixing
$$
 N(h u_i,v_0+h^2 B_i)
$$
at an interior variance $v_0$. The $B_i$ may have either sign. Write $\phi_{v_0}$ for the centered density of variance $v_0$. Its translation and variance derivatives, or the identity $\partial_v\phi_v=\partial_x^2\phi_v/2$, give the coefficient of $h^a$ in each component density as
$$
 \frac{(-1)^a}{a!}\phi_{v_0}^{(a)}(x)
 \sum_{b'=0}^{\lfloor a/2\rfloor}
 \frac{a!\,u_i^{a-2b'} B_i^{b'}}{(a-2b')!\,2^{b'} b'!}.
$$
For $B_i\ge0$ the sum is the $a$-th moment at mean $u_i$ and variance $B_i$. If the weighted sums agree for two lists through $a=s-1$, their densities $p_h,q_h$ satisfy
$$
 \chi^2(p_h,q_h)=\int\frac{(p_h-q_h)^2}{q_h}\le C h^{2s}.           \tag{6}
$$
Indeed choose $0<c_-<v_0<c_+<2c_-$. For small enough $|h|$ all component variances lie strictly inside this interval with fixed margins. Taylor's remainder is bounded by $C |h|^s(1+|x|^{2s})e^{-x^2/(2c_+)}$ because differentiation gives a Gaussian times a polynomial of degree at most $2s$ with bounded coefficients. The denominator is at least $c e^{-x^2/(2c_-)}$ by using one component. The margins absorb the bounded translations and the square is integrable after division. In higher dimension adjoin identical independent centered Gaussian coordinates with variance $v_0$.

For the shared model use $D_k$ with $B_i=0$ as the first list and $D_{k-1}$ with $B_i=v$ as the second. Equation (6) holds with $s=2k$. For $h>0$ small, the two true counts are $k$ and $k-1$ and both separations are at least $c_0 h$. The targets differ by at least $c_1 h^b$ under each loss. For the means this follows from scaling two different fixed discrete laws. For covariance it is the difference $v h^2$. The joint loss dominates the mean loss.

For the unshared count lower bound use $u_i=0$ throughout. For a list of length $j$ use uniform weights and
$$
 B_i=\cos\!\left(\frac{(2i-1)\pi}{2j}\right),\qquad 1\le i\le j .
$$
The $j=k$ and $j=k-1$ lists match ordinary moments of $B$ through degree $2k-3$. Indeed the average of $\cos(a\theta)$ on the $j$ midpoint angles is zero for $1\le a<2j$ by a geometric sum. Expand powers of cosine in these harmonics. These are the classical Gauss–Chebyshev nodes, used here in the variance coordinate. The density coefficients of odd order vanish and those of order $2a$ depend only on the $a$-th variance moment. Thus (6) holds with $s=4k-4$. The $\rho$ separations are again at least $c_0 h$, now from square roots of variance differences. All weights are at least $1/k$.

Take $k=K$ and $h=\delta/c_0$ for (2). Write $P,Q$ for the data laws at the larger and smaller counts. By independence and (6),
$$
 \mathbb E_{Q^n}\left(\frac{dP^n}{dQ^n}\right)^2
 \le \exp(C n h^{2s}).                                             \tag{7}
$$
If the chance of reporting $K$ under $P^n$ is less than $1/2$, the maximal error is already at least $1/2$. Otherwise Cauchy–Schwarz using (7) gives probability at least $\tfrac14 e^{-C n h^{2s}}$ of reporting $K$ under $Q^n$. This proves the other side of (2).

## The unavoidable loss at the transition

Fix $2\le k\le K$ in the shared model. Use the two adjacent-order laws above at
$$
 h=(\eta\log n/n)^{1/(4k)},\qquad \delta=c_0 h
$$
with $\eta>0$ sufficiently small. Suppose an estimator has ratio at most $\sqrt{\log n}$ on the smaller order for the loss under consideration. Otherwise the desired lower bound on the maximum is immediate. Its risk there is bounded by $C\sqrt{\log n}\,n^{-a}$ where $a=b/(4(k-1))$ for $k>2$ and $a=1/2$ for $k=2$. In both cases $a>b/(4k)$.

Let $E$ be the event that the estimated target is at least $c_1 h^b/2$ from the smaller-order target. Markov's inequality implies $Q^n(E)\le C n^{-\xi}$ for some $\xi>0$ independent of $\eta$ and all sufficiently large $n$. Equation (7) now gives
$$
 P^n(E)\le \left(n^{C\eta}Q^n(E)\right)^{1/2}=o(1)
$$
by choosing $C\eta<\xi$. Off $E$ the triangle inequality forces error at least $c_1h^b/2$ at order $k$. The ratio to its known-order rate is at least a constant times
$$
 \frac{h^b}{n^{-1/2}(c_0 h)^{b-2k}}
 =c_0^{2k-b}\sqrt{\eta\log n}.
$$
This proves the lower bound in (1), including the adjacent-order assertion. The argument is a constrained-risk comparison as in Zhang's Theorem 7. Here neither of the models needs a small contaminating mass.

The same proof yields a more local statement. If the risk at order $k-1$ is bounded uniformly by $O(n^{-a'})$ for some $a'>b/(4k)$, the worst risk at order $k$ is at least a constant times $(\log n/n)^{b/(4k)}$ for $\delta$ below a small constant times $(\log n/n)^{1/(4k)}$. The constructed pair lies in every such separated class. The upper argument attains this risk there. The logarithmic loss concerns adaptation to order when the common variance is unknown. The estimator is still told which covariance model is being used.

## Checks and scope

Run `python3 check.py`. The program locates the adjacent-order shared pairs through $k=12$ by searching for a singular Hankel moment matrix after backward variance adjustment. It checks variance brackets by exact rational determinant signs and recovers nodes and weights numerically at 100-digit precision. At $k=12$, changing the squared inner node from $10^{-5}$ to $10^{-4}$ lowers $k$ times the smallest recovered weight from about $0.99869$ to $0.98694$. The second choice fails a floor of $0.99/k$, illustrating why the existence proof lets this node approach zero. The program checks the cosine moment cancellations exactly through $k=100$ and confirms the risk-ratio calculation. These finite checks do not give the uniform inverse inequalities.

`formal/Ordercost.lean` checks the rational polynomial zero and sign tests behind the moment residual, the three-component fourth-moment identity, and a finite likelihood-ratio inequality. The analytic implicit function theorem, Gaussian estimates and statistical rates remain written arguments.

The constants may deteriorate with dimension, budget and weight floor. We do not assert growing-dimensional rates or polynomial computational complexity in the budget. Nor does (1) decide whether a particular unpenalized fit at the full budget adapts. It concerns the existence and limits of any estimator given that budget.
