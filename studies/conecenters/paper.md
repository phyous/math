## Abstract

A spherical scan records averages over spheres centered at prescribed points. A harmonic cone of centers misses some compactly supported objects. We classify exactly which extra centers remove this ambiguity for a generic harmonic quadratic cone in three dimensions, using Greilhuber’s two-mode theorem. For the explicit cone $x^2+e y^2-(1+e)z^2=0$, the points $(1,0,0)$ and $(1,1,2)$ together suffice, although each alone fails without a support bound. This gives a counterexample to the sufficient direction of Agranovsky’s published Conjecture 3.3 as written. The distinct one-way Conjecture 3.2 holds for every set containing such a cone. If the unknown lies in a known ball, a single suitably oriented center suffices as soon as it reaches the radius of the ball. We prove this sharp threshold for square-integrable objects, give a quantitative estimate on the residual invisible space and exhibit different endpoint behavior for distributions.

## Which measurements suffice?

For a compactly supported function $f$ on $\mathbb R^3$ take data
$$
Rf(p,s)=\frac{1}{4\pi}\int_{S^2} f(p+s\theta)\,d\theta,\qquad s>0,
$$
at each center $p$ under consideration. Take equality for almost every radius at each fixed center for $L^2$ objects. We call a set of centers injective if zero data imply $f=0$. By Kirchhoff’s formula, the solution to the three-dimensional unit-speed wave equation with initial displacement $f$ and zero initial velocity at a receiver $p$ is $\partial_s(s Rf(p,s))$ for smooth data. Thus the question also concerns ideal receiver geometry for scalar waves.

Use coordinates along the principal axes and put
$$
Q(x)=a_1 x_1^2+a_2 x_2^2+a_3 x_3^2,\qquad
a_1+a_2+a_3=0,\quad a_1a_2a_3\ne0,\qquad P(x)=x_1x_2x_3.
$$
Write $C=\{Q=0\}$ and assume that the only homogeneous harmonic polynomials vanishing on $C$ are scalar multiples of $H_2=Q$ or $H_5=PQ$, apart from zero. This is the **two-mode hypothesis**. Greilhuber [2, Theorem 1] proves it for a full-measure residual set of such coefficients. Below we give an explicit choice. Throughout, $E$ is an arbitrary set of additional centers **outside** $C$, possibly empty.

**Theorem 1.** On the class of compactly supported $L^2$ objects with no radius prescribed, $C\cup E$ fails to be injective exactly in the following cases.

1. Every $p\in E$ satisfies $P(p)=0$.
2. There exist $r>0$ and $h\ne0$ such that $|p|=r$ and $P(p)=h$ for every $p\in E$.

In both cases there are nonzero real smooth compactly supported examples. With the restriction $\operatorname{supp} f\subseteq\overline B_R(0)$, $R>0$, the second case for nonempty $E$ requires **$r<R$**. For compact distributions using the spectral data below, the borderline $r=R$ is also noninjective.

So one extra receiver outside all three coordinate planes and the cone suffices if it reaches the support radius. With an unknown radius, a second receiver at a different radius is enough if both avoid the cone and at least one has nonzero coordinate product. The exact orientation of the axes matters. Simply placing many receivers at positions of equal radius and equal product need not help.

### Consequence for the nodal-set conjectures

Agranovsky [1, Conjecture 3.2, p. 1046] proposes that every noninjectivity set is contained in a translated homogeneous harmonic zero set plus an algebraic variety of dimension at most $d-2$. The next conjecture [1, Conjecture 3.3, p. 1047] states an **if and only if** in odd dimension for common nodal sets of Paley–Wiener families of Laplace eigenfunctions. This adds a converse to the one-way containment. The equivalence between noninjectivity and existence of a nontrivial family is discussed in [1, Proposition 2.11]. We will also check the counterexample directly on eigenfunctions.

**Corollary 1.** In dimension three the sufficient direction of Conjecture 3.3 as printed is false. Take
$$
Q=x_1^2+e x_2^2-(1+e)x_3^2,\qquad
p=(1,0,0),\quad q=(1,1,2),
$$
where $e$ is Euler’s number. The set $C\cup\{p,q\}$ has exactly the prescribed containment with a zero-dimensional extra variety. Yet it admits no nontrivial common Paley–Wiener family. Indeed $Q(p)=1$, $Q(q)=-3(1+e)$ and the products are $0$ and $2$. One can even take the connected algebraic set formed by the cone and the entire line $(1,t,2t)$, which intersects the cone at $t=\pm(4+3e)^{-1/2}$. The two extra points already force injectivity.

Conversely, the **necessary** containment in Conjecture 3.2 follows for every center set containing a cone that satisfies our hypothesis. In case 1 the whole set lies in $\{H_5=0\}$. In case 2 it lies in $C$ together with $\{|p|^2=r^2,\ P(p)=h\}$, of dimension at most one since the sphere is irreducible and $P$ is nonconstant there. This argument allows arbitrary compact distributions. In particular no second distinct nonplanar irreducible quadratic cone can be added to $C$ without restoring injectivity. Such a surface cannot lie in the union of $C$ and the coordinate planes or a lower-dimensional variety. The general one-way conjecture for other geometries remains outside our result.

### Why the displayed cone is eligible

Greilhuber uses reciprocal coefficients in [2]. In our convention the standard chamber, after a nonzero scale change and permutation, is $(1,a,-1-a)$ with $a>0$. For each degree $\ell$, a homogeneous polynomial vanishing on this cone is divisible by $Q$. Divide in $x_3$ and evaluate the linear remainder at both nonzero real roots for each $(x_1,x_2)\ne(0,0)$. Both remainder coefficients vanish identically. For $\ell\ge2$ the dimension in question is therefore the nullity of the linear map
$$
D_{\ell,a}\colon V_{\ell-2}\longrightarrow V_{\ell-2},\qquad
F\longmapsto \Delta(Q F),
$$
where $V_j$ is the space of homogeneous polynomials of degree $j$. Its monomial matrix has integer-polynomial entries in $a$. Greilhuber’s theorem supplies at least one $a>0$ with the minimal nullities zero except for one dimension in degrees 2 and 5. These latter two modes exist for every $a$ by differentiation. The nonzero minors witnessing the required ranks cannot vanish at transcendental $a=e$. Degrees 0 and 1 are excluded by divisibility. This proves the hypothesis for the explicit counterexample.

## Proof of the classification

### What a cone misses

Write $\widehat f(\xi)=\int f(x)e^{-i\xi\cdot x}\,dx$. The equivalent spectral measurement at $p$ is
$$
G_p(\lambda)=\frac{1}{4\pi}\int_{S^2}\widehat f(\lambda n)
 e^{i\lambda p\cdot n}\,dn
 =\int f(x)j_0(\lambda|p-x|)\,dx ,
$$
where $j_\ell$ is the spherical Bessel function and $j_0(t)=\sin(t)/t$. The second equality follows by integrating the plane wave in polar angle. In the last integral, polar coordinates about $p$ give the radial Fourier transform of $Rf(p,\cdot)$ with weight $4\pi s^2$. Fourier uniqueness proves the equivalence. For compact distributions use the last pairing against the smooth kernel.

At fixed $\lambda>0$ expand the angular function $\widehat f(\lambda n)$ into spherical harmonics $F_\ell(n)$ of degree $\ell$. The plane-wave identity gives
$$
G_{s d}(\lambda)=\sum_{\ell\ge0} i^\ell j_\ell(\lambda s) F_\ell(d),\qquad d\in S^2 .
$$
Indeed the zonal multiplier is $\tfrac12\int_{-1}^1 e^{itu}P_\ell(u)\,du=i^\ell j_\ell(t)$ for the Legendre polynomial $P_\ell$, by Rodrigues’ formula and integration by parts. The angular function is smooth, and derivatives of order $k$ at $s=0$ use only degrees $\ell\le k$. Since
$$
j_\ell(t)=\frac{t^\ell}{(2\ell+1)!!}
\left(1-\frac{t^2}{2(2\ell+3)}+O(t^4)\right),
$$
successive Taylor coefficients force each $F_\ell$ to vanish on $C\cap S^2$ if $G$ vanishes at all cone centers. Apply the two-mode hypothesis to the solid harmonics. Thus exactly the following form is possible:
$$
\widehat f(\lambda n)=-A(\lambda)H_2(n)-i B(\lambda)H_5(n).
\tag{1}
$$
The scalar functions are entire by angular projection, even and odd respectively, vanishing to orders at least 2 and 5 at zero by Taylor expansion. For $p=r d\notin C$ we have
$$
G_p(\lambda)=H_2(d)\left[A(\lambda) j_2(\lambda r)
                 +P(d) B(\lambda)j_5(\lambda r)\right].
\tag{2}
$$

The same restriction holds directly for any regular entire-space Helmholtz solution at a fixed $\lambda>0$. Project in the angular variable at spatial radius $s$. Separation of variables gives the radial equation
$$
u''+2u'/s+(\lambda^2-\ell(\ell+1)/s^2)u=0 .
$$
Regularity at zero selects a multiple of $j_\ell(\lambda s)$. The Taylor argument on cone rays again leaves just degrees 2 and 5. In Corollary 1 the first added point forces the degree-2 coefficient to vanish for all sufficiently small positive frequencies, then the second kills degree 5. For each spatial point the Paley–Wiener family is entire in frequency, so it vanishes identically. This proves the counterexample independently of any distributional convention at radius zero.

### How extra centers remove the modes

For two extra centers the determinant of the two rows in (2) vanishes identically only if their ratios agree near zero. We have
$$
P(d)\frac{j_5(\lambda r)}{j_2(\lambda r)}
=\frac{P(p)}{693}\lambda^3\left(1+\frac{3}{91}r^2\lambda^2+O(\lambda^4)\right).
$$
Equality of these series requires equal products, and for a nonzero product it requires equal radii. Conversely those conditions make the rows proportional. If the determinant is not identically zero, (2) forces $A=B=0$ on an open interval, hence everywhere. If a whole set $E$ admits no such pair it satisfies case 1 or case 2.

### Examples proving failure

Take $\chi(\lambda)$ to be the transform of a nonzero real smooth radial bump of arbitrarily small support radius. In case 1, use $A=0$ and $B=\lambda^5\chi$. Equation (1) is then a constant times the polynomial $H_5(\xi)$ times the bump transform. It gives a real smooth function of the same support bound. In case 2 put $c=h/r^3$ and use
$$
A=c\lambda^3j_5(\lambda r)\chi,\qquad
B=-\lambda^3j_2(\lambda r)\chi .
\tag{3}
$$
These are nontrivial and annihilate all rows (2).

For the spatial support, $j_\ell(\lambda r)/\lambda^\ell$ for $\ell\ge1$ is a nonzero constant times the three-dimensional Fourier transform of $(r^2-|x|^2)_+^{\ell-1}$. In fact its planar slices at coordinate $s$ have integral $\pi(r^2-s^2)^\ell/\ell$ for $|s|<r$, and the one-dimensional transform follows from the same Rodrigues identity. The two terms of (1) are thus
$$
-c|\xi|^6 H_2(\xi)\frac{j_5(\lambda r)}{\lambda^5}\chi(\lambda),
\qquad iH_5(\xi)\frac{j_2(\lambda r)}{\lambda^2}\chi(\lambda),
\quad \lambda=|\xi|.
$$
They are polynomial multiples of transforms of convolutions of compact functions. Differentiation preserves support, and the convolution radius is at most $r$ plus the bump radius. The Hermitian symmetry yields real objects. This proves existence at any bound $R>r$. Taking $\chi=1$ instead gives a nonzero compact distribution supported in the closed ball of radius $r$.

## A sharp support threshold with a residual norm estimate

Assume now that $f$ is square-integrable, supported in $\overline B_R(0)$ and invisible on $C$. Take one point $p=r d$ with $r\ge R$ and $H_5(d)\ne0$. For real $t$ define
$$
u(t)=t H_2(d)A(t/r),\qquad v(t)=t H_5(d)B(t/r),\qquad
Y(t)=t^2 G_p(t/r).
$$
Use unweighted $L^2(\mathbb R,dt)$ norms.

**Theorem 2.** For this residual two-mode space,
$$
\|Y\|_2^2\ \ge\ \frac{\|u\|_2^2+\|v\|_2^2}{131072}.
\tag{4}
$$
The factors $H_2(d),H_5(d)$ exhibit angular deterioration near the blind sets. This controls an object norm by **frequency-weighted** measurements once the cone data are exactly zero. It gives no uniform bound for recovering all the other harmonics from noisy cone data.

**Proof.** By (1), angular orthogonality and three-dimensional Plancherel, $tA(t/r)$ and $tB(t/r)$ belong to $L^2$. Their one-dimensional inverse Fourier transforms are supported in $[-R/r,R/r]$. Indeed the angular projections defining $A,B$ superpose exponentials with frequencies $x\cdot n/r$ in that interval, and multiplication by $t$ only differentiates. Dividing $u$ by $t^j$, $0\le j\le2$, and $v$ by $t^j$, $0\le j\le5$, preserves that support and square integrability. The zeros at zero remove the poles. In the dual variable division corresponds to taking primitives, and the vanishing moments permit each primitive to vanish beyond the support interval.

Using the recurrence for $j_\ell$ in (2), write
$$
Y(t)=\sin(t) U(t)+\cos(t) V(t),\qquad
\begin{pmatrix}U\\V\end{pmatrix}
=M(t)\begin{pmatrix}u\\v\end{pmatrix},\quad
M(t)=\begin{pmatrix}
3/t^2-1 & 945/t^5-420/t^3+15/t\\
-3/t & -945/t^4+105/t^2-1
\end{pmatrix}.
$$
Both $U,V$ still have inverse transforms supported in $[-1,1]$. Expanding in $e^{it},e^{-it}$ puts the two pieces on frequency intervals with disjoint interiors. Endpoints have measure zero, which is important at $r=R$. Plancherel and the parallelogram identity give
$$
\|Y\|_2^2=\tfrac12(\|U\|_2^2+\|V\|_2^2).
$$

There is a genuine singularity of the inverse matrix at $|t|=\sqrt{63}$. Direct multiplication gives
$$
\begin{aligned}
\det M &=1-63/t^2,\\
\|M\|_F^2&=2+18/t^2+324/t^4+6300/t^6+99225/t^8+893025/t^{10}.
\end{aligned}
$$
Remove $|t|<1$ and $63/8<|t|<8$. For $1\le|t|\le2$ the Frobenius norm is below 1000 and the absolute determinant at least $59/4$. For $2\le|t|\le6$ the corresponding bounds are 40 and $3/4$. On the remaining $|t|\ge6$ they are 2 and $1/64$. Hence the least singular value on the retained set is at least $1/128$, using $|\det M|/\|M\|_F$.

An $L^2$ function $w$ with Fourier support in $[-1,1]$ satisfies $\|w\|_\infty^2\le\|w\|_2^2/\pi$ by Fourier inversion and Cauchy–Schwarz. The removed set has length $9/4$, so at least one quarter of the combined squared norms of $u,v$ survives. This proves (4). In particular $Y=0$ forces $A=B=0$.

For compact distributions and $r>R$, convolve with smooth radial approximate identities of support radius less than $r-R$. This preserves zero data at every center because the multipliers in (1) are radial, and the smoothed objects are zero by (4). Taking the limit forces the distribution to vanish. Together with (3), this proves all boundary statements of Theorem 1.

## Checks and limits

The replay forms the integer matrix of $\Delta(QF)$ at $a=7$ and takes ranks modulo $1000003$. Through degree 16 the only deficiencies have size one in degrees 2 and 5. These ranks certify the corresponding minor tests at $e$ for that finite range. The all-degree assertion depends on [2].

Direct spherical quadrature of (1) for (3) with $\chi=1$ uses 28 polar nodes and 56 azimuths. It gives residuals below $5\times10^{-14}$ at the cone and two equal-product, equal-radius points. Changing just the product or just the radius breaks the cancellation. For a separate threshold check take $u=j_4(t)/t$, $v=j_7(t)/t$, each with dual support in $[-1,1]$. The quadrature through $2048\pi$ reproduces the separation identity to relative error below $10^{-9}$ with $\|Y\|_2^2/(\|u\|_2^2+\|v\|_2^2)$ about $0.53816$. The conservative constant in (4) is not claimed optimal.

Our centers include the full ideal cone and all measurement radii. A relatively open angular arc and a radial interval on the cone would suffice by real analyticity of $G$ and continuation along rays and the connected spherical section on one sheet, followed by continuation through the vertex. This reasoning gives no finite-sampling or limited-band guarantee. Cones with additional harmonic divisors, including highly symmetric geometries, require separate analysis.

## References

1. M. Agranovsky, [Ruled nodal surfaces of Laplace eigenfunctions and injectivity sets for the spherical mean Radon transform in $\mathbb R^3$](https://doi.org/10.4171/JST/185), *Journal of Spectral Theory* **7** (2017), 1039–1099, [published text](https://content.ems.press/assets/public/full-texts/serials/jst/7/4/15151/online/10.4171-jst-185.pdf), Proposition 2.11 and Conjectures 3.2–3.3. The [preprint](https://arxiv.org/abs/1504.01250) numbers the conjectures 4.2–4.3.
2. J. E. Greilhuber, [Quadratic Cones on Which Few Harmonic Functions Vanish](https://doi.org/10.1093/imrn/rnaf246), *International Mathematics Research Notices* (2025), [preprint](https://arxiv.org/abs/2407.07039), Theorem 1 and Remarks 1–2.
