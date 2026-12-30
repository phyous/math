## Abstract

Can the cross correlations of a finite pulsar timing array determine the total gravitational-wave power if the sky can be arbitrarily anisotropic? In the unpolarized Earth-term model we classify every exactly observable finite combination of spherical harmonics. Only pairs on opposite sides of the sky can contribute. With no such pair even the monopole admits distinct, strictly positive polynomial skies with identical data. We give an explicit example with total powers in the ratio $8/7$. We also construct a six-direction geometry in which a one-degree miss from opposite alignment in each pair produces less than 0.052% geometric error in total power for every nonnegative sky. The result concerns expected cross correlations at one frequency. It excludes statistical error, autocorrelations and coherent pulsar terms.

## What information is in the pair maps?

Let $n$ denote the propagation direction, $d\sigma=d\Omega/(4\pi)$ and $P(n)$ the angular intensity at a fixed frequency. Use distinct pulsar directions $p_1,\dots,p_N$. For an observed pair $a,b$ write $u=a\cdot n$, $v=b\cdot n$, $k=a\cdot b$. Absorb the common known timing factor into the data. Equations (37)–(41) of Ali-Haïmoud, Smith and Mingarelli [1] give

$$
 R_{ab}=\int\gamma_{ab}P\,d\sigma,\qquad
 \gamma_{ab}=\frac{2(k-uv)^2-(1-u^2)(1-v^2)}{(1+u)(1+v)}.
$$

We omit autocorrelations throughout. Tangent-plane Cauchy–Schwarz gives $(k-uv)^2\le (1-u^2)(1-v^2)$, so each kernel is bounded almost everywhere. Values at the two poles do not affect integrals against densities.

Reference [2], following Eq. (33), identifies the subspace invisible to the array as the orthogonal complement of the pair responses. Equation (34) there also gives a polynomial *auto* response. This leaves a question about the *cross* responses. Could their high harmonics cancel exactly in a combination measuring low harmonics? A dimension count alone cannot decide this. Even a one-dimensional span could in principle contain the constant function.

## The exact classification

**Theorem.** Let $H$ be any polynomial restricted to the real unit sphere, equivalently a finite harmonic sum. The data determine $\int HP\,d\sigma$ for every smooth nonnegative $P$ exactly when

$$
 H(n)=\sum_{a:\,(a,-a)\ {\rm observed}} w_a\,[1-(a\cdot n)^2],
$$

counting each opposite pair once, with real weights. If this fails, ambiguity already occurs for strictly positive polynomial skies of degree at most $N+\max(2,\deg H)$.

**Proof.** First decide whether $H$ is in the linear span of the observed responses. Let

$$
 W(n)=\prod_{j=1}^N(1+p_j\cdot n).
$$

This weight is positive almost everywhere. If $H$ is outside the span, take its orthogonal projection $G$ onto that span in $L^2(W\,d\sigma)$. The function $h=W(H-G)$ is a polynomial on the sphere after cancelling the factors in each denominator. Its degree has the stated bound. We have

$$
 \int h\gamma_{ab}\,d\sigma=0,\qquad
 \int hH\,d\sigma=\int W(H-G)^2\,d\sigma>0 .
$$

The skies $1\pm\epsilon h$ are strictly positive for small enough $\epsilon$ and indistinguishable by all the pairs. This rules out exact recovery even by a nonlinear procedure. Membership in the span suffices by linearity.

Suppose now that $H=\sum c_{ab}\gamma_{ab}$ almost everywhere. Multiply by $W$. The resulting polynomial identity holds everywhere on the real sphere by continuity and hence on the complex quadric $n\cdot n=1$ with the **bilinear** dot product. To see this last step, divide the difference by $z^2+x^2+y^2-1$ as a polynomial in $z$. Its remainder $A(x,y)z+B(x,y)$ vanishes at both real roots for $x^2+y^2<1$, forcing the two coefficients to be identically zero.

Fix a pair with $-1<k<1$. At the complex point

$$
 n_*=\frac{-(a+b)+i(a\times b)}{1+k},
$$

we have $n_*\cdot n_*=1$ and $u=v=-1$. No third real direction $p$ in the array satisfies $n_*\cdot p=-1$. Its imaginary part would force $p$ into the plane of $a,b$. Its real part would then put $p$ on the line $(a+b)\cdot p=1+k$ in that plane, which intersects the unit circle only at $a,b$. In the cleared identity, the term for $a,b$ is therefore the only one that can survive. Its numerator is $2(k-1)^2\ne0$, so $c_{ab}=0$. Apply this argument to each such pair. For $b=-a$ direct cancellation yields $\gamma_{a,-a}=1-(a\cdot n)^2$. This proves the theorem.

### Which geometries recover total power?

Put $M=\int P\,d\sigma$ and $T=\int nn^\top P\,d\sigma$. Opposite pairs measure $M-a^\top Ta$. The constant $H=1$ is obtainable exactly if

$$
 \sum_a w_a aa^\top = I/2.
$$

Indeed the left matrix must equal $(\sum_a w_a-1)I$ and the trace then fixes $\sum_a w_a=3/2$. At least three opposite pairs are necessary by rank. Three suffice along mutually perpendicular axes, with $M$ equal to half the sum of those three correlations. To recover all of $T$, the axis projectors must span the six-dimensional space of symmetric matrices, since the map $A\mapsto (\operatorname{tr}A)I-A$ is invertible. Six opposite pairs along the three coordinate axes and their three normalized pairwise sums attain this. No finite arrangement recovers a nonzero dipole functional in this model.

### A finite positive witness

Take just the three positive coordinate directions as pulsars. Write $S=x+y+z$, $W=(1+x)(1+y)(1+z)$ and $h=W(5-7S)$. For $S\le0$, the arithmetic-geometric mean inequality gives $W\le1$. For $S\ge0$, $W\le(1+\sqrt3/3)^3<4$ and $|5-7S|<7.25$. Thus $|h|<30$ on both halves. The two skies $P_\pm=1\pm h/30$ have means $14/15$ and $16/15$. To verify the data, write

$$
 g=W\gamma_{xy}=(1+z)(x^2y^2+x^2+y^2-1).
$$

Spherical symmetry gives $\int g=-4/15$ and $\int gS=-4/21$ using normalized measure, so $\int \gamma_{xy}h=0$. Permutations establish the other two equalities. The difference is visible to an auto response. This example quantifies ambiguity in one small array. It sets no lower bound on the error of a large real array.

## How close to opposite is useful?

The theorem concerns exact recovery. A useful approximation can survive very small positional offsets. Let $w,d$ be orthonormal and set $a=cw+sd$, $b=-cw+sd$ with $s=\sin(\delta/2)$, $c=\cos(\delta/2)$, where $\delta$ is the angular miss from opposition. Write $X,Y,Z$ for the coordinates of $n$ in the frame $w,d,w\times d$. The identities

$$
 \begin{aligned}
 (1-u^2)(1-v^2)-(k-uv)^2&=4c^2s^2 Z^2,\\
 (1+u)(1+v)&=(Y+s)^2+c^2Z^2
 \end{aligned}
$$

give

$$
 \gamma_{ab}=1-X^2-2sY+s^2 E,\qquad
 E=1-Z^2-\frac{8c^2Z^2}{(Y+s)^2+c^2Z^2}\in[-8,1]
$$

almost everywhere. This bound stays uniform near the poles where a pointwise Taylor expansion could cause trouble.

Choose three pairs with $w_i=e_i$ along coordinate axes and $d_i=(e_{i+1}-e_{i+2})/\sqrt2$ with cyclic indices and equal $s$. The terms linear in $s$ cancel because $\sum d_i=0$. The sum of the three responses lies between $2-24s^2$ and $2+3s^2$. Normalizing by the midpoint gives, for $M>0$ and $21s^2<4$,

$$
 \widehat M=\frac{\sum_i R_i}{2-10.5s^2},\qquad
 \left|\frac{\widehat M}{M}-1\right|
 \le \frac{27s^2}{4-21s^2}.
$$

The bound follows by integrating a pointwise interval against a nonnegative density. It applies equally to skies tightly concentrated near a pulsar. No claim of optimality is needed. To assess geometries without that symmetry, the uncancelled term in the sum for equal choices of scale $s$ is bounded in magnitude by $2s\,|\sum_i d_i|$.

## Checks and practical interpretation

The accompanying program integrates the polynomial witness using exact rational sphere moments. It independently contracts the two transverse tensor polarizations at 8,192 directions, then compares the responses with the dot-product formula. The maximum sampled pointwise relative errors for the estimator above are

| Miss per pair | Balanced offsets | Proven upper bound, rounded up | Reverse one offset |
|:--|--:|--:|--:|
| $0.2^\circ$ | 0.00191% | 0.00206% | 0.350% |
| $1^\circ$ | 0.0476% | 0.0515% | 1.76% |
| $5^\circ$ | 1.19% | 1.298% | 9.22% |

The reversed control preserves every pair separation. Its first-order error shows why a selection rule based only on near-opposition angles can be misleading. Lean checks the polynomial identities at the complex intersection and for the opposite and displaced kernels, plus the witness moment arithmetic. The extension to complex directions, projection argument and integral bounds are proved here.

In an actual array there are few opportunities to choose pulsar directions. These statements distinguish inference with a harmonic truncation or a prior from geometric recovery valid for arbitrary smooth skies. They motivate checking the vector sum of offsets when screening approximately opposite pairs. Statistical precision, correlated noise, geometry of available pulsars and finite distances can dominate any geometric advantage. The coherent response in [3] contains extra directional factors, so the polynomial classification does not automatically extend to that setting.

## References

1. Y. Ali-Haïmoud, T. L. Smith and C. M. F. Mingarelli, [Fisher formalism for anisotropic gravitational-wave background searches with pulsar timing arrays](https://arxiv.org/abs/2006.14570), Eqs. (37)–(41).
2. Y. Ali-Haïmoud, T. L. Smith and C. M. F. Mingarelli, [Insights into searches for anisotropies in the nanohertz gravitational-wave background](https://arxiv.org/abs/2010.13958), Eqs. (33)–(37) and adjoining discussion.
3. S. A. Andrianov and S. M. Kopeikin, [Gravitational-Wave Sky Mapping with Pulsar Timing Arrays](https://arxiv.org/abs/2607.19329), full Earth–pulsar response.
