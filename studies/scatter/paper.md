## Abstract

In a cubic velocity model we ask how fast a fourth-order pattern can relax relative to stress if scattering probabilities must be symmetric and nonnegative. The pattern is the fourth-order signal after its constant and stress parts have been projected out. On a grid the raw fourth-order signal also contains those parts, and our rates do not describe its decay. We require the least possible error from mixing with lower degrees. For every nondegenerate shell of squared radius at most 100, we certify the entire feasible interval as the stress parameter varies. Three indices, 10, 37 and 40, can fall below the continuum interval and two, 13 and 52, can rise above it. These five indices are only three distinct shapes, since 40 and 52 are rescaled copies of 10 and 13. In contrast, along any equidistributing sequence both ends eventually lie inside the continuum interval by at least a constant times the sum of two harmonic discrepancies. We prove uniform convergence of both endpoints, including the limit of almost no scattering. A conditional cap variance estimate yields rates $O(m^{-1/5})$ uniformly and $O(m^{-2/7})$ away from that limit, with $m$ the number of directions up to sign. These are statements about a collision block, not a macroscopic transport coefficient.

## One collision and two relaxation rates

At fixed pair center and energy the relative velocity of two equal masses can change direction. An integer velocity grid permits only certain directions. We use the centered set
$$
 \{\pm x_1,\ldots,\pm x_m\}=
 \{u/\sqrt n:u\in\mathbb Z^3,\ |u|^2=n\},\quad n>0,
$$
or another finite antipodal set invariant under permutations and sign changes of coordinates. Signs within a pair are interchangeable. Let $W$ be a symmetric stochastic matrix on the $m$ directions. In particular all entries are nonnegative. For even $j$, write $H_j$ for the matrix of a real basis of degree $j$ spherical harmonics sampled at the $x_i$, orthonormal under uniform spherical probability. Its row $h_j(x)$ satisfies the addition formula
$$
 h_j(x)\cdot h_j(y)=(2j+1)P_j(x\cdot y),
$$
where $P_j$ denotes the Legendre polynomial with $P_j(1)=1$. Degree two represents the five components of the traceless stress tensor. By cubic symmetry its sample mean is zero.

Fix $0\le\tau<1$ and require $WH_2=\tau H_2$. Use $P,Q,R$ for orthogonal projections onto the constants, columns of $H_2$, and columns of $G=(I-P-Q)H_4$, respectively. Exclude $G=0$. We ask which $\lambda$ permit
$$
 WG=\lambda G. \tag{1}
$$
This choice has an error interpretation. The constant and stress parts of $WH_4$ are forced by symmetry of $W$ and the first two requirements. Hence
$$
 \|WH_4-\lambda H_4\|_F^2 =
 (1-\lambda)^2\|PH_4\|_F^2+(\tau-\lambda)^2\|QH_4\|_F^2+
 \|WG-\lambda G\|_F^2 .
$$
Equation (1) sets the last term to zero. The remaining two errors are real and can be large on coarse grids. Without positivity, $P+\tau Q+\lambda R$ would always do this.

In the generator $W-I$, the ratio of relaxation rates of $G$ to stress is
$$
 v=\frac{1-\lambda}{1-\tau}.
$$
Its feasible values form a compact interval $[v_-,v_+]$ containing 1 by convexity and $W=\tau I+(1-\tau)P$. These intervals expand with $\tau$, since mixing with $I$ preserves the ratio. On a continuous sphere take a rotationally invariant scattering law and put $Z=P_2(x\cdot y)$. Its harmonic multipliers are the expected Legendre values by the Funk–Hecke formula. Thus $\mathbb E Z=\tau$, $-1/2\le Z\le1$, and
$$
 18P_4=35Z^2-10Z-7,\qquad
 \tau^2\le\mathbb E Z^2\le(1+\tau)/2.
$$
The attainable interval in the continuum is exactly
$$
 \ell=5/12\ \le v\le\ U(\tau)=(25+35\tau)/18. \tag{2}
$$
The extremes mix the two endpoint values of $Z$ or hold $Z$ constant. The first allows forward scattering with positive probability.

## A finite boundary with many changes of slope

For each grid the endpoints are piecewise affine in $z=\tau/(1-\tau)$. The upper one is concave and the lower one convex. Both are eventually constant. Indeed, put $X=(1+z)W$. Equations for the constant, quadratic and quartic columns become
$$
 X{\bf1}=(1+z){\bf1},\qquad XH_2=zH_2,\qquad
 XH_4=PH_4+zH_4+(1-v)G. \tag{3}
$$
Projection of this finite polyhedron onto $(z,v)$ gives the assertion about affine pieces. To see the plateau, take the scalar product of a row of the second equation with $h_2(x_i)/5$ and subtract from the first. Thus
$$
 \sum_{j\ne i} X_{ij}(1-P_2(x_i\cdot x_j))=1.
$$
The off-diagonal entries are bounded, so the diagonal nonnegativity constraints eventually become redundant, and the remaining constraints on $X-zI$ are fixed.

**Exact finite result.** Among $1\le n\le100$ there are 75 nonempty indices with $G\ne0$, counting rescaled copies separately. On these the lower endpoint is constant in $\tau$. At $n=10,40$ it is $50/123$, and at $n=37$ it is $1369/3891$. These are the only lower endpoints below $5/12$. Shells 10 and 40 have the same directions, because a sum of three squares divisible by four has only even terms. The upper endpoints have 2,022 affine pieces in total, with adjacent identical formulas merged. At $n=89$ alone there are 236. Selected values below use rounded decimals. The last two columns give the first stress multiplier on the final plateau and its value.

| $n$ | Pairs | Upper pieces | $v_-$ | $v_+(0)$ | Start | Plateau |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 12 | 2 | 0.62500 | 1.16667 | 0.22581 | 1.75000 |
| 10 | 12 | 2 | 0.40650 | 1.23175 | 0.27547 | 1.76042 |
| 13 | 12 | 2 | 0.58076 | 1.27664 | 0.44853 | 2.62667 |
| 14 | 24 | 6 | 0.56914 | 1.25250 | 0.56786 | 2.05864 |
| 37 | 12 | 2 | 0.35184 | 1.22436 | 0.25547 | 1.68626 |
| 41 | 48 | 74 | 0.54688 | 1.23411 | 0.66293 | 2.31546 |
| 89 | 72 | 236 | 0.54601 | 1.30017 | 0.78546 | 2.23013 |

The simple cases already exhibit two regimes. For example,
$$
 v_+(6)=\min(7/6+2z,7/4),\qquad
 v_+(13)=\min((563+732z)/441,197/75),
$$
where the arguments in this display identify the shells. Shells 13 and 52 have the same directions. These are exactly the two indices whose upper boundaries cross above the continuum bound. The crossing occurs precisely for
$$
                 99/343<\tau<557/875 .
$$
Indeed $U=(25+60z)/(18(1+z))$ is increasing and concave in $z$, so the largest excess on every piece occurs at a knot, including the start of the plateau on a final ray. The rational check gives a largest excess of $7459/20400$ at $z=61/75$ on these two indices. In the two parts of the formula for shell 13 the signs of the excess reduce respectively to those of $(244z-99)(6z+1)$ and $557-318z$.

Shells with the same number of directions can have very different limits. The apparent violation of (2) concerns a projected fourth-order signal. It need not be an eigenvalue of the raw fourth harmonics.

**Certificate method.** Quadratic monomials span the constants and degree two on the sphere. Quartics span the constants and degrees two and four. This follows by the harmonic decomposition of homogeneous polynomials and $|x|^2=1$. Replace the second equation of (3) on a general quadratic column $u$ by $Xu=Pu+zu$ and use the last equation on every quartic column $w$ with $G$ replaced by $(I-P-Q)w$. These monomials have rational values. Projection of the quartics uses an independent column basis $B$ of the quadratics and the rational projector $B(B^TB)^{-1}B^T$.

Averaging over signed coordinate permutations preserves feasibility and the same $v$. Thus one variable per orbit of unordered index pairs suffices, including diagonal pairs. It suffices to impose each row equation at a representative of each direction orbit since the monomials are permuted up to signs. In matrix form the constraints are $Ax=b+zd$ with nonnegative orbit variables and one free last coordinate $1-v$. To minimize $c^Tx$ for either sign of this coordinate, a certificate consists of a feasible affine $x$ and a row $y$ with $yA\le c^T$, equality in the free column, and $y(b+zd)=c^Tx$. This proves optimality by multiplication.

The replay uses rational pivots. It starts with the uniform matrix at $z=0$, drives nonbasic entries to zero, then optimizes each sign. It advances along a basis until a constrained coordinate falls to zero. A dual pivot keeps the objective bound valid and finds the next interval. The checker verifies both certificates on every interval, including the full unreduced moment equations at both ends. On a final ray it checks the signs of every slope and a constant objective. The succession covers $[0,\infty)$ and checks continuity. These checks require no assumption of success or nondegeneracy of the pivot rule on other inputs.

## Why both limits eventually move inward

Let $d_j=\|\sum_i h_j(x_i)/m\|/\sqrt{2j+1}$ and $d=d_4+d_6$. Along any sequence of such sets with the signed empirical probabilities converging weakly to uniform, there is an absolute $c>0$ such that eventually, simultaneously for all $0\le\tau<1$,
$$
 v_-\ge\ell+cd,\qquad v_+\le U(\tau)-cd. \tag{4}
$$
A zero discrepancy gives a weak inequality. We give upper bounds on the same two inward shifts below.

Write $f_j(x)=m^{-1}\sum_iP_j(x\cdot x_i)$. This function has supremum at most $d_j$ in absolute value and spherical $L^2$ norm $d_j/\sqrt{2j+1}$. Set
$$
 b_i=(QH_4)_i\cdot h_4(x_i)/9,\qquad
 B_i(v)=v f_4(x_i)+(v-1)b_i.
$$
Taking a row inner product with the incoming fourth harmonic gives
$$
 \mathbb E_{W_i}P_4(x_i\cdot x_j)=1-(1-\tau)(v-B_i(v)).
$$
Since $\mathbb E_{W_i}Z=\tau$, (2) applies separately to each row with $v$ replaced by $v-B_i(v)$. This identifies the correction hidden by projecting the signal.

We have $H_2^T H_2/m=I+O(d_4)$ and $H_2^T H_4/m=O(d)$ by the same harmonic decomposition, cubic symmetry and orthogonality. Inverting the first matrix changes the leading expression for $b_i$ by $O(d^2)$ uniformly in $i$. From the addition formula,
$$
 \begin{aligned}
 b_i&=\frac5m\sum_j P_2(x_i\cdot x_j)P_4(x_i\cdot x_j)+O(d^2)\\
    &=\frac{100}{77} f_4(x_i)+\frac{25}{11} f_6(x_i)+O(d^2),
 \end{aligned}
$$
using $P_2P_4=2P_2/7+20P_4/77+5P_6/11$.

The row bounds give $0\le v\le 10/3+O((1+v)d)$, so $v$ is uniformly bounded eventually. To prove the first inequality of (4) we need consider only $v\le 1/2$, and for the second only $v\ge5/4$. The two coefficients
$$
 v+\tfrac{100}{77}(v-1),\qquad \tfrac{25}{11}(v-1)
$$
are bounded away from zero in absolute value in both ranges. The leading function in $B_i$ is a mean-zero sum of degrees four and six of norm at least a fixed multiple of $d$. On the unit sphere of this finite-dimensional function space, the minimum of the positive maximum and the magnitude of the negative minimum is uniformly positive by compactness. The same holds on sufficiently dense samples, by uniform continuity. Equidistribution gives that density. The quadratic remainder is smaller, so $\max_i B_i\ge cd$ and $\min_i B_i\le-cd$. Applying the two row bounds proves (4).

## Positive rules near both edges

For even functions let $\delta_J$ be the Euclidean norm of all nonconstant empirical harmonic means through degree $J$. Our sampling convention uses both signs, so the odd means vanish. The error integrating any polynomial on the sphere through degree $J$ is at most $\delta_J$ times its uniform $L^2$ norm. Put $h=1/D$ for a large integer $D$ and $\delta=\delta_{4D}$. We prove
$$
 \begin{aligned}
 v_- -\ell &\ll h^2+\delta h^{-1/2},\\
 U(\tau)-v_+ &\ll h^2+\delta h^{-1/2}s^{-3/2},
 \quad s=\sqrt{1-\tau}\ge C_0 h
 \end{aligned}\tag{5}
$$
for a sufficiently large absolute $C_0$. We assume the right sides small. For $s<C_0h$ use the second bound at $C_0h$ and add $35C_0^2h^2/18$ by nesting and (2). Constants are uniform. Taking $D$ large and then letting the sample equidistribute proves uniform convergence without a rate hypothesis.

### Concentration in angle

First construct continuous kernels. For the upper edge write $\alpha=\arccos\sqrt{(2\tau+1)/3}$, so $\sin\alpha=\sqrt{2/3}\,s$. For a center $\gamma$ use the nonnegative trigonometric polynomial
$$
 J(u)=\left(\frac{\sin(Du/2)}{D\sin(u/2)}\right)^8,\qquad
 J(\theta-\gamma)+J(\theta+\gamma).
$$
The sum is a polynomial in $\cos\theta$ of degree at most $4(D-1)$. Normalize it with respect to $\sin\theta\,d\theta/2$ on $[0,\pi]$, then average with its reflection across $\pi/2$ to make the scattering density even. All angle estimates before reflection apply to the reflected copy about its own center.

For $\gamma$ at least a fixed large multiple of $h$ from either endpoint, the normalizing integral is comparable to $h\sin\gamma$. For the lower bound integrate within $h$ of $\gamma$. For the upper bound $J(u)\ll(1+\operatorname{dist}(u,2\pi\mathbb Z)/h)^{-8}$, and on this interval the distance for $\theta+\gamma$ is at least $|\theta-\gamma|$. Use $\sin\theta\le\sin\gamma+|\theta-\gamma|$. The same estimate with a factor $|\theta-\gamma|^j$ gives normalized moments $O(h^j)$ through order four.

Choose centers $\gamma=\alpha\pm Ah$ for a large fixed $A$, then take $C_0$ much larger than $A$. The function $Z(\theta)=P_2(\cos\theta)$ has derivative $-3\sin\theta\cos\theta$. The displacement of its mean from $Z(\gamma)$ is $O(sh+h^2)$ by Taylor's formula. On the interval between the centers the magnitude of the derivative is comparable to $s$ with absolute constants. Thus the two means bracket $\tau$. A convex combination $k$ makes the mean exactly $\tau$, with
$$
 0\le k\ll(sh)^{-1},\qquad
 \mathbb E_k(Z-\tau)^2\ll s^2 h^2+h^4.
$$
The corresponding continuum ratio $v_D$ differs from $U(\tau)$ by $O(h^2)$, since the variance enters multiplied by $35/(18s^2)$.

For the lower edge it suffices by nesting to construct a rule at $\tau=0$. Use $\gamma=\pi/2$, so $\mathbb E Z=-1/2+O(h^2)$, and mix with a probability of holding the original direction to get mean zero. The expectation of $(1-Z)(Z+1/2)$ is $O(h^2)$ by the second moment. This gives $\ell+O(h^2)$ for the continuum ratio. The holding part transfers exactly as an identity matrix.

### Correcting the samples without losing positivity

Let $H=[{\bf1},H_2,H_4]$ and $S=I-P-Q-R$. Its Gram matrix $H^TH/m$ is $I+O(\delta)$ by fixed-degree polynomial integration. Orthonormalizing columns in that order gives $V=m^{-1/2}H(I+O(\delta))$ with $VV^T=I-S$ and the three successive blocks spanning $P,Q,R$.

Here is the correction estimate used twice below. Suppose a symmetric matrix $M$ obeys $MH=H\Lambda+O(e)$ entrywise for a bounded matrix $\Lambda$ acting by a scalar on each block, and $e\ge\delta$. Then
$$
 M'=V\Lambda V^T+SMS,\qquad |M'_{ij}-M_{ij}|\ll e/m.
$$
Indeed $MV-V\Lambda=O(e/\sqrt m)$ entrywise by the change of basis. In expanding $SMS$ the three products with $VV^T$ recover the desired block up to this error times $O(1/\sqrt m)$, since the intermediate block size is fixed and $V^T(MV-V\Lambda)=O(e)$.

For $\tau\le1/2$ use the matrix $K_{ij}=k(x_i\cdot x_j)/m$, adding or scaling the exact holding term when applicable. Each sampled convolution of a column of $H$ uses a polynomial of degree at most $4D$ with $L^2$ norm $O(h^{-1/2})$ by normalization and the height bound. Thus $KH=H\Lambda+O(e)$ for block multipliers $1,\tau,1-(1-\tau)v_D$ and $e=\delta h^{-1/2}$. After correction the entries are at least $-O(e/m)$. Mixing in $C e$ of $\tau I+(1-\tau)P$ restores nonnegativity and changes the ratio by $O(e)$. Here and below $C$ is a sufficiently large constant, with a trivial bound from $v=1$ if the indicated fraction exceeds one.

When $\tau>1/2$, applying this estimate directly would lose powers of $s$. Use instead
$$
 L=\frac{\operatorname{diag}(K{\bf1})-K}{s^2}.
$$
A column function $p$ of $H$ now appears in the sampled integral as $k(x_i\cdot y)(p(x_i)-p(y))/s^2$. Its $L^2$ norm is $O(h^{-1/2}s^{-3/2})$. Indeed the squared difference is at most a constant times $1-(x_i\cdot y)^2$ by evenness and smoothness, with expectation $2s^2/3$ under $k$. Use the height bound on the remaining kernel factor. Thus set $e=\delta h^{-1/2}s^{-3/2}$ and correct $L$ with multipliers $0,1,v_D$.

Now $I-s^2L'$ has off-diagonal entries at least $-O(s^2e/m)$. Its diagonal entries are at least $-O(se)$, since $K{\bf1}={\bf1}+O(\delta/\sqrt{sh})$ and $K$ is nonnegative. The comparison rule $\tau I+s^2P$ has diagonal at least $1/2$ and all entries at least $s^2/m$. Mixing it in at fraction $C e$ repairs both constraints and proves (5). This difference operator is what allows control up to the forward-scattering limit.

## Arithmetic rates and provenance

For represented squarefree $n$ the signed samples equidistribute by the classical sphere theorem, as reviewed in [Bourgain, Rudnick and Sarnak](https://arxiv.org/abs/1606.05880). This suffices for (4) and uniform convergence. To quantify (5) we explicitly assume the classical Grand Riemann hypotheses for standard $\mathrm{GL}(2)$ and Dirichlet functions over the rationals used in [Shubin, Theorem 1](https://arxiv.org/abs/2108.00726). These are the intended [critical-line statements](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) relevant here. The argument does not certify the proposed release.

For $N=2m$, choose $D=\lfloor N^\beta/3\rfloor$ with fixed $0<\beta<1/2$. A cap of fractional area $p=N^{-2\beta}/(4\pi)$ has empirical mass variance under rotation $O(p/N)$ by that theorem. Its degree $j$ multiplier is $\frac12\int_{1-2p}^1 P_j(t)\,dt$, at least $(1-2/\pi)p$ for $j\le 2N^\beta$ by $|P_j'|\le j^2$ on $[-1,1]$. Orthogonality gives $\delta_{4D}\ll(Np)^{-1/2}\ll D/\sqrt m$. Substitution in (5) yields
$$
 \begin{aligned}
 0\le v_--\ell&\ll m^{-2/7}\quad\text{uniformly},\\
 0\le U(\tau)-v_+&\ll_\eta m^{-2/7}\quad (0\le\tau\le 1-\eta),\\
 0\le U(\tau)-v_+&\ll m^{-1/5}\quad (0\le\tau<1)
 \end{aligned}
$$
eventually, using $\beta=1/7$ for the first two and $\beta=1/10$ for the last. In the last estimate the worst correction is $O(D^3/\sqrt m)$. We do not claim these powers are sharp.

## Related work and limitations

[Fainsilber, Kurlberg and Wennberg](https://arxiv.org/abs/math/0405171) discuss the lattice restriction in discrete velocities, especially in two dimensions. [Ahrens, equations 39–41](https://arxiv.org/abs/1405.3968) preserves scattering eigenstructure with a different interpolation rule. [Hunter and Guo](https://doi.org/10.1080/10407790.2012.709163) study moment conservation in normalization of angular scattering. Our question fixes the cubic samples and equal stationary weights and asks for the whole realizability interval with symmetry and entrywise positivity. The asymptotic result treats its two singular extremes. It does not follow simply by sampling a smooth strictly positive density.

The checker certifies a finite collection of blocks. Lean checks identities behind the angular bounds, the discrepancy correction and the affine certificates. The control of positive kernels and the limit arguments use the written proofs. Allowing other stationary weights, interpolation, a different velocity center, or unequal fourth-mode multipliers changes the optimization. The rates say nothing by themselves about the bulk viscosity of a gas or the stability of a particular time integrator.
