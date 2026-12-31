## Abstract

How far must a correlation matrix move towards the identity before it is guaranteed to be a Spearman matrix? In dimension $n$ we find that the worst-case fraction of the original off-diagonal correlations one can keep is asymptotic to $3/\log n$. For input rank at most $k\ge3$ the equivalent is $3/[k(1-n^{-1/k})]$, uniformly in $k$. Thus the transition between a rank constraint and a dimension constraint occurs at rank of order $\log n$. We also obtain sharp leading constants for other bounded symmetric marginals and for tails lighter than Gaussian of specified exponential order. The proof combines replicated directions with a randomized deletion rule for rounding low-rank quadratic objectives.

## The question and the comparison

A financial stress test may start with a positive semidefinite target for the pairwise correlations of ranks. Even with a perfect population model this does not ensure that any joint law has those rank correlations. We study a worst-case repair that multiplies every off-diagonal entry by the same number.

Write $\mathcal E_n$ for the positive semidefinite real matrices of order $n$ with unit diagonal. Fix a symmetric law $F$ centered at zero with variance one. Let $\mathcal S_n(F)$ consist of the covariance matrices of couplings of $n$ copies of $F$. For the uniform law $U$ on $[-\sqrt3,\sqrt3]$ this is the set of population Spearman matrices for continuous marginals. Indeed the probability integral transform gives uniforms and conversely one can use uniforms as the observations themselves. For $1\le k\le n$ define
$$
 a_{n,k}(F)=\max\{a\in[0,1]\mid (1-a)I+aR\in\mathcal S_n(F)
       \text{ for every } R\in\mathcal E_n,\ \operatorname{rank} R\le k\}.
$$
The rank constraint applies to the input. Mixtures make $\mathcal S_n(F)$ convex. Fixed marginals give tightness, and cross products are uniformly integrable by $2|xy|\le x^2+y^2$. Thus the set is compact. Independence gives $I$.

In [Wang and Zhang, v2, §4](https://arxiv.org/abs/2609.16278v2), $a_{n,n}(U)=1-\lambda(n)$. Their Proposition 4.1 gives a guarantee of $1/\binom n2$ and proves convergence of the best guarantee to zero. Their exact threshold for no shrinkage is nine variables. [Hofert and Koike](https://arxiv.org/abs/1810.07126v2) study the wider class of fixed marginal transforms and its relation to symmetric signs.

The closest quantitative result is [Wu and Yang, §5](https://arxiv.org/abs/2612.07169v1). For symmetric signs the reciprocal of the unrestricted fraction is the real complete-graph Grothendieck constant, asymptotic to $\log n$ by their Theorem 5.1. Mixing all signs with a common independent amplitude of law $|U|$ preserves their correlations. In the opposite direction the absolute bound $\sqrt3$ gives a factor of three in zero-diagonal quadratic scores by maximizing one coordinate at a time on a box. This already locates the Spearman answer between $(1+o(1))/\log n$ and $(3+o(1))/\log n$. We obtain the larger constant and the full rank transition. We adapt the spherical coverings and block rounding of that work. Independent random bin assignments let us handle an input whose objective need not attain the unrestricted semidefinite optimum.

## Results

All logarithms are natural. Put $L=\log n$ and $D(k,L)=k(1-e^{-L/k})$.

**Theorem 1.** For $k=1,2,3$ the uniform fraction is one. For $3\le k\le n$,
$$
 a_{n,k}(U)=\frac{3}{D(k,L)}\left(1+O\left(\frac{\log L}{L}\right)\right)
$$
as $n\to\infty$, with an absolute uniform error constant. At each fixed $k\ge3$ the limit is $3/k$. If $k/L\to c\in(0,\infty)$, then $L a_{n,k}(U)\to 3/[c(1-e^{-1/c})]$.

**Theorem 2.** For any fixed symmetric unit-variance law $F$ with finite essential bound $b=\|X\|_\infty$,
$$
 a_{n,n}(F)\sim b^2/L.
$$
If instead $\log\Pr(|X|>x)\sim-(x/s)^p$ for $s>0$ and $p>2$, then
$$
 a_{n,n}(F)\sim s^2(L/2)^{2/p}/L.
$$
In the latter formula the factor $1/2$ inside the power matters. In the obstruction there are about $\sqrt n$ different directions, each observed about $\sqrt n$ times.

## An obstruction from replicated directions

Let $V$ have $m$ unit rows spanning $\mathbb R^d$, with $\|Vz\|_\infty\ge r\|z\|_2$ for all $z$. Repeat each row $\ell$ times and take the Gram matrix, with $m\ell\le n$. Pad to $n$ by further copies if needed. If fraction $a$ is possible, average the $\ell$ observations for each original row to get $Y$. Then
$$
 \mathbb E YY^\top=aVV^\top+(1-a)I_m/\ell.
$$
With $Z=(V^\top V)^{-1}V^\top Y$ and residual $e=Y-VZ$, taking traces gives $\mathbb E\|Z\|_2^2\ge da$ and $\mathbb E\|e\|_2^2=(m-d)(1-a)/\ell$. Since $r\|Z\|_2\le\|Y\|_\infty+\|e\|_2$, the triangle inequality in mean square gives
$$
 r\sqrt{da}\le B_m+\sqrt{(m-d)(1-a)/\ell}, \qquad
 B_m=\sup\left(\mathbb E\max_{i\le m}|X_i|^2\right)^{1/2}. \tag{1}
$$
The supremum runs over couplings of $F$. Convexity of the squared maximum norm applied across the $\ell$ columns proves the stated bound for the averages even when the columns are dependent.

For $3\le d\le\lceil L^2\rceil$ choose
$$
 m=\lfloor\sqrt n/L^2\rfloor,\quad \ell=\lfloor n/m\rfloor,\quad
 r_0^2=1-\exp(-(L-24\log L)/(d-1)).
$$
For large $n$, a uniform unit row hits any fixed unit vector in absolute inner product at least $r_0$ with probability at least $(1-r_0^2)^{(d-1)/2}/(d-1)$. Indeed the squared coordinate has a beta density with parameters $1/2,(d-1)/2$. Bound the inverse square root factor below by one and the normalizing integral above by two. The expected number of hits for $m$ independent rows is at least a constant times $L^8$. A Euclidean $L^{-3}$-net of the unit sphere needs at most $(1+2L^3)^d$ points by packing disjoint half-radius balls. A union bound using the exponential probability of no hits gives existence of a simultaneous cover of the net. Hence $r=r_0-L^{-3}>0$ works on the sphere and the rows span.

Take $d=\min(k,\lceil L^2\rceil)$. Uniformly,
$$
 dr^2\ge D(k,L)(1-O(\log L/L)).
$$
Indeed $1-e^{-x}$ is increasing and concave from zero, $r_0$ is at least a constant times $L^{-1/2}$ and for $k\ge L^2$ both $D(k,L)$ and $D(d,L)$ lie between $L-O(1)$ and $L$. Now $\sqrt{m/\ell}=O(L^{-2})$. For bounded laws use $B_m\le b$ in (1). For the tail hypothesis in Theorem 2, $B_m\le(1+o(1))s(\log m)^{1/p}$ by integrating the union bound. In detail, split the second moment at $x_0=(1+\epsilon)s(\log m)^{1/p}$. Above it bound the tail by $m\exp(-(1-\delta)(x/s)^p)$ with $(1-\delta)(1+\epsilon)^p>1$. Integrating against $2x$ gives $o(x_0^2)$ by substituting $(x/s)^p$, and $\epsilon$ can tend to zero. This proves the upper bounds.

## Support functions and exact marginals

Take a nonzero symmetric zero-diagonal matrix $A$. Let $v$ be the maximum of $\operatorname{tr}(AR)$ over $\mathcal E_n$, $v_k$ its rank-constrained maximum and $h_F$ the maximum over $\mathcal S_n(F)$. All depend on $A$. Separation in the affine space of unit diagonals gives $a_{n,k}(F)=\inf_A h_F/v_k$. The infimum is at most one by taking an objective supported on a single edge. Here $v_k>0$ because a quadratic score on independent signs has mean zero and nonzero variance. Normalize $v=1$. Semidefinite duality, with the strictly feasible identity matrix, gives a diagonal matrix $D_0$ with
$$
 B=D_0-A=H^\top H\succeq0,\qquad \operatorname{tr}D_0=\operatorname{tr}B=1.
$$
In particular $(D_0)_{ii}=B_{ii}\ge0$.

We will use two comparisons.

* First, $h_F\ge 1/(2\log(2n)+2)$. Let $G$ be a centered Gaussian with an unrestricted optimizing covariance. By coordinatewise maximization, $G^\top A G\le \|G\|_\infty^2$ times the maximum over signs. Taking expectations and integrating the Gaussian union bound gives the claim, since multiplying a maximizing sign vector by a common scalar of law $F$ gives admissible marginals.
* Second, if each coordinate of a vector $Y$ is dominated in convex order by $F$, then $h_F\ge\mathbb E Y^\top A Y$. By [Strassen's martingale coupling theorem](https://doi.org/10.1214/aoms/1177700153), each coordinate can be extended to an $F$-variable with conditional mean that coordinate. Apply the kernels independently given $Y$. All cross moments are preserved. For centered symmetric variables, convex order reduces to comparing $\mathbb E(|Y_i|-x)_+$ with $\mathbb E(|X|-x)_+$ for $x\ge0$, by symmetry and the call-function criterion.

For $k\ge3$, write any feasible rank-constrained matrix as the Gram matrix of unit vectors $u_i$ in $\mathbb R^k$. Let $W_i=\langle u_i,S\rangle$ with $S$ uniform on the sphere of radius $\sqrt k$. Then $\mathbb E WW^\top=R$. The absolute coordinate of a uniform unit direction has a nonincreasing density on $[0,1]$ for $k\ge3$. Hence $|\sqrt{3/k}W_i|$ is stochastically dominated by $|U|$, identifying $U$ also with a variable of that law. The second comparison gives $a_{n,k}(U)\ge3/k$ for every $n$. Padding to dimension three proves the exact low-rank assertion. For $k\le L/(3\log L)$ the ratio $D(k,L)/k$ is at least $1-L^{-3}$, so this already suffices.

## Deleting the bins that contain an outlier

Use $R$ attaining $v_k$. We may use either $W$ just defined, or a centered Gaussian $W$ with covariance $R$. The latter will suffice for Theorem 2. Let $t>0$ be a threshold, $M=\lceil\sqrt n\rceil$, and set
$$
 T=\{i:W_i^2>t\},\quad j=|T|,\quad q=\Pr(W_1^2>t),\quad
 h=\mathbb E[W_1^2\,\mathbf1_{\{1\in T\}}].
$$
Independently assign each index uniformly to one of $M$ bins. Delete all coordinates in any bin hit by $T$, replacing them by zero. Write $E$ for the vector removed and $Z=W-E$. We claim that whenever
$$
 q\le 2 n^{-1/2}L^{-24},\qquad h=O(n^{-1/2}L^{-23}),
$$
one has
$$
 \mathbb E Z^\top A Z \ge v_k-O(L^{-6}). \tag{2}
$$
This estimate does not assume $HW=0$, which can fail at a constrained optimum.

To prove it, condition on $W$ and the assignments of $T$. Write $p$ for the fraction of bins they hit, $W_T$ for the vector restricted to $T$ with zeros elsewhere and $Q=W^\top D_0W$. Outside $T$ the deletions are now independent Bernoulli trials of probability $p$. Their conditional variance contribution and the norm of their conditional mean give
$$
\begin{split}
 \mathbb E_{\rm rest}\|HE\|^2
 &=\|pHW+(1-p)HW_T\|^2+p(1-p)\sum_{i\notin T}B_{ii}W_i^2\\
 &\le 2p\|HW\|^2+2(1-p)^2 j\sum_{i\in T}B_{ii}W_i^2+pQ .
\end{split}
$$
Here the second term uses Cauchy–Schwarz on $j$ columns of $H$. We have $\mathbb E p^2\le\mathbb E p\le nq/M$ and, conditionally on $W$, $\mathbb E(1-p)^2\le (1-1/M)^j\le e^{-j/M}$. Thus $j\mathbb E[(1-p)^2\mid W]\le M$.
The variables $Q$ and $\|HW\|^2$ are nonnegative quadratic forms in an isotropic Gaussian or a uniform sphere point, of means $1$ and $1-v_k$. Their second moments are at most three, by diagonalizing and applying Cauchy–Schwarz to products of squares, since every unit projection has fourth moment at most three. Consequently
$$
 \mathbb E\|HE\|^2\le 3\sqrt{3nq/M}+2Mh=O(L^{-12}).
$$
The loss in expected diagonal energy is at most $h+\sqrt{3nq/M}$ by the same estimate on $pQ$. The increase in expected $B$-energy is at most $\mathbb E\|HE\|^2+2\sqrt{\mathbb E\|HE\|^2}$, proving (2). This deletion rule keeps the relevant quadratic score even when separately clipping coordinates could incur a large penalty.

If $cZ_i$ is dominated in convex order by $F$ for all $i$ and $c^2\le 1$, (2) gives $h_F\ge c^2 v_k(1-O(L^{-4}))$ when $v_k\ge L^{-2}$. For smaller $v_k$ the sign comparison suffices. Thus the same lower bound on the fraction holds for all objectives.

## Finishing the lower bounds

For the remaining ranks $k>L/(3\log L)$ in Theorem 1, set
$$
 T_0=L+48\log L,\qquad t=k(1-e^{-T_0/(k-1)}),\qquad
 c=\sqrt{3/t}(1-1/L).
$$
The sphere tail at $u\in[0,k]$ satisfies $\Pr(W_i^2>u)\le 2(1-u/k)^{(k-1)/2}$. To see this, represent the direction by independent normal coordinates, condition on the sum of squares of the last $k-1$ coordinates and integrate the Gaussian tail bound for the first. This gives the required $q$. For $u\ge t$ the upper envelope decays from $2e^{-T_0/2}$ at least as fast as $\exp(-(u-t)/3)$. Since $t=O(L)$, integration gives the bound for $h$ as well.

Now $|cZ_i|\le(1-1/L)\sqrt3$. The distribution function of $|W_i|$ is concave on $[0,\sqrt k]$ and at $\sqrt t$ is at least $1-1/L$. By comparison with the chord, for $0\le x\le(1-1/L)\sqrt3$,
$$
 \Pr(|cZ_i|\le x)\ \ge\ \Pr(|W_i|\le x/c)\ \ge\ x/\sqrt3.
$$
The absolute value is dominated by that of a uniform variable and symmetry follows by reversing $W$. Finally $t/D(k,L)=1+O(\log L/L)$ uniformly here, by concavity and $1/k=O(\log L/L)$. This proves Theorem 1.

For Theorem 2 use a Gaussian $W$ and $t=T_0$. The normal tail gives both estimates in (2). For bounded $F$ take $c=(1-\epsilon)b/\sqrt t$ with fixed $0<\epsilon<1$. On $[0,(1-\epsilon)b]$ the target absolute call function is bounded below by a positive constant, while the call function for $cZ_i$ is at most $c\mathbb E|W_i|=o(1)$. Beyond that interval the latter vanishes. Let $\epsilon$ tend to zero after taking the limit in $n$.

For the lighter tails use
$$
 c=(1-\epsilon)s(t/2)^{1/p}/\sqrt t,\qquad x_* = c\sqrt t.
$$
Again $c\to0$. Up to any fixed $x_0$ the same call-function argument applies. For $x_0\le x\le x_*$,
$$
 (x/s)^p\le (1-\epsilon)^p x^2/(2c^2).
$$
Choose $\eta>0$ such that $(1+\eta)^{p+1}(1-\epsilon)^p<1$. For $x_0$ large and $n$ sufficiently large,
$$
\begin{split}
 \mathbb E(|X|-x)_+ &\ge\eta x\,\Pr(|X|>(1+\eta)x)\\
 &\ge\eta x\exp(-(1+\eta)^{p+1}(x/s)^p)\\
 &\ge c\sqrt{2/\pi}\exp(-x^2/(2c^2))
 \ge \mathbb E(|cZ_i|-x)_+ .
\end{split}
$$
The last step integrates the Gaussian absolute first moment beyond $x/c$. Above $x_*$ the last call vanishes. This proves the second equivalent after letting $\epsilon$ go to zero.

## A finite obstruction and limitations

Here is one concrete consequence without asymptotic constants. In six dimensions take one representative of each nonzero vector in $\{0,\pm1\}^6$ up to overall sign and normalize the rows. There are 364 directions. Repeat each 1,000 times. For $z$ with decreasing absolute coordinates $x_i$ and $x_7=0$ put $B=\|Vz\|_\infty$. Then $\sum_{i=1}^j x_i\le\sqrt j B$, by using a row supported on the first $j$ sorted indices with matching signs. Thus
$$
 \sum_i x_i^2\le B\sum_{j=1}^6\sqrt j(x_j-x_{j+1})
 \le B\|z\|_2\sqrt{\sum_{j=1}^6(\sqrt j-\sqrt{j-1})^2}.
$$
The sum under the radical is less than $1.446$. At $a=0.90$ the square of the left side in (1) is therefore greater than $5.4/1.446>3.73$, whereas the squared right side is less than $(1.733+0.190)^2<3.70$. Even retaining nine tenths is impossible on this input. Conversely one half works for **every** rank-six input at every size by the spherical construction. The finite example certifies a gap, without claiming to attain the asymptotic worst case.

The equations describe universal existence. They do not give a fast sampler for a specified input or an estimate of how often a random matrix fails. The equivalent $3/\log n$ should not be used as a finite-sample guarantee. Neither the exact finite-dimensional fraction above nine variables nor the optimal second-order term follows from these arguments.

## Checks

Run the accompanying Python program to verify the explicit frame and rational bounds, and to compare exhaustive small bin assignments with the conditional second-moment identity. The Lean proofs cover algebraic steps in the obstruction and deletion estimates. The separation argument, martingale coupling, sphere estimates and asymptotic limits are mathematical arguments in this paper.
