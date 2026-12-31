## Abstract

Imagine observing the same stellar image with every rotation and scale of a single telescope triangle. For a compact brightness distribution, exact pair correlations and the real part of the triple product suffice to identify the image up to translation and central inversion **if and only if the triangle is not equilateral**, in the sense of uniqueness for every image. An open set of scale and orientation already suffices. For almost every triangle shape this follows from a known kind of expansion, in which closure phase is written through the moments of the image. What we add is the complete classification of shapes, including those where that expansion loses terms, and an explicit counterexample for equilateral triangles. We give two proofs. The first tracks complex zeros along Fourier rays. When two sides tie for longest, a possible alternating zero imbalance at one radius would force unbounded growth at the next radius. The second, added in revision, uses the logarithm of the Laplace transform and takes one paragraph. For the exceptional geometry we exhibit two positive eight-point skies with identical pair powers and even identical complex equilateral triple products everywhere. One unequal triangle separates their real triple products by exactly $5/162$. The theorem addresses information content and does not assume that a finite, noisy observation provides a continuum.

## Question and measurement model

Optical intensity interferometry measures correlated intensity fluctuations at separated telescopes. For ideal thermal light in the usual single-polarization normalization, the second-order excess over one is the squared visibility. After subtracting the pair terms and the constant, the third-order correlation gives twice the real part of a triple product [1]. The imaginary part is not measured. Astronomical simulations and observation campaigns motivate determining which information the triangle geometry can lose [1, 2].

Let $\mu$ be a compactly supported probability measure on the sky plane. It can represent either a normalized extended image or unresolved spots. Write

$$
V_\mu(k)=\int e^{i k\cdot x}\,d\mu(x).
$$

Choose three nonzero directed edges $a,b,c$ with $a+b+c=0$. For a positive scale $\rho$ and plane rotation $R_\theta$, put $T=\rho R_\theta$ and

$$
P_\mu(k)=|V_\mu(k)|^2,\qquad
B_\mu(T)=V_\mu(Ta)V_\mu(Tb)V_\mu(Tc).
$$

The data are the three pair powers and $\operatorname{Re} B_\mu(T)$ for $T$ in a nonempty open range of scales and angles. Knowing just one of the three pair powers throughout this range also suffices with the real triple term already isolated. Positions and orientation labels are known. Measurements from different scales and angles must describe **the same image**. A finite list of telescopes at fixed wavelength need not sample this set.

**Theorem.** If the three side lengths are not all equal, two such images agree in the stated data exactly when one is a translate of the other or of its central inversion $x\mapsto-x$. If all lengths are equal, this universal uniqueness fails. The result includes nonzero collinear edges with zero sum, although the main application here is a triangle in a plane.

Translation drops out of the triple product since the edges sum to zero. Inversion conjugates it. The rest of the paper proves that these exhaust the ambiguities outside the exceptional shape and gives explicit counterexamples inside it.

## One global choice of conjugation

The transform of a compact image is real analytic on the real plane. The functions of $(\rho,\theta)$ above are therefore real analytic too. Agreement on the open set extends to all positive scales and orientations. This also fixes the pair power on the whole plane.

Use subscripts 1 and 2 for two images. The magnitudes of $B_1,B_2$ are fixed by the pair powers. Their real parts agree. Therefore

$$
(B_2-B_1)(B_2-\overline{B_1})=0 .
$$

There is a single choice of factor that vanishes everywhere. If the first is nonzero anywhere, the second is zero on an open neighborhood, hence identically zero by analytic continuation. This step precludes independent sign choices at different angles. Invert the second image if needed. We can henceforth assume $B_1=B_2$ as complex products for every $T$.

## Zero orders on directional slices

Reorder the edges and rescale so that $a$ has length one and is a longest side. Write $e_\theta=(\cos\theta,\sin\theta)$, $a=e_0$, $b=r e_\alpha$ and $c=s e_\beta$ with $1\ge r\ge s>0$. In the nonequilateral case $s<1$. The functions $F_j(z,\theta)=V_j(z e_\theta)$ are entire in the complex variable $z$, with $F_j(0,\theta)=1$. Product agreement on the positive real axis continues to all complex $z$.

At each $z$ let $m_z(\theta)$ denote the multiplicity of the zero of $F_2$ minus that of $F_1$ at $z$ on this slice, using order zero for nonzeros. Equality of the triple products gives

$$
m_z(\theta)+m_{rz}(\theta+\alpha)+m_{sz}(\theta+\beta)=0. \tag{1}
$$

The functions $m_z$ vanish for all sufficiently small $|z|$ uniformly in $\theta$ by compactness and normalization. At a fixed complex $z$, their values are bounded over angles. Otherwise, for one image there is a convergent sequence of directions with multiplicities tending to infinity. Each derivative in $z$ is continuous in direction, so all derivatives at the limit direction vanish. The whole slice would be zero, contrary to its value at the origin.

**Unique longest side.** If $r<1$, equation (1) propagates a disk of zero imbalance of radius $R$ to one of radius $R/r$. Iteration covers the plane.

**Two equally long sides.** If $r=1$ and $m_{sz}=0$ in every direction, equation (1) makes $m_z$ alternate sign under rotation by $\alpha$. This alone does not exclude a nonzero imbalance. Use (1) again, at $z/s$. For fixed $\theta$ and integers $j\ge0$ set

$$
D_j=m_z(\theta+\beta+j\alpha),\qquad E_j=m_{z/s}(\theta+j\alpha).
$$

Then $D_{j+1}=-D_j$ and $E_{j+1}+E_j=-D_j$. Consequently $E_{2j}=E_0+2jD_0$. The boundedness just proved forces $D_0=0$. As $\theta$ was arbitrary, the disk propagates by a factor $1/s$ at each step. This argument requires no irrationality condition on the triangle angles.

## Removing the remaining phase freedom

Fix any direction. The entire slice transforms have identical zeros with multiplicities. Their ratio extends to a zero-free entire function, hence is $e^{h(z)}$ with entire $h$ normalized by $h(0)=0$. Here is a direct growth argument that $h$ is linear.

Choose $M$ containing both supports in the disk of radius $M$. On $|z|=R$, $\log|F_j|\le MR$. Choose arbitrarily large radii avoiding zeros. The angular mean of $\log|F_j|$ is nonnegative by Jensen’s formula and $F_j(0)=1$. Its mean absolute value is thus at most $2MR$. The mean absolute value of $\operatorname{Re} h$ is at most $4MR$. For $n>0$ the $n$th positive Fourier coefficient of $\operatorname{Re} h(Re^{i t})$ equals $h_nR^n/2$, where $h_n$ is the Taylor coefficient of $h$. Thus $|h_n|\le8MR^{1-n}$ and $h_n=0$ for $n\ge2$.

Differentiating the normalized ratio at zero gives $h_1=i e_\theta\cdot(\bar x_2-\bar x_1)$, where $\bar x_j$ is the image centroid. The same translation therefore works in every direction. Uniqueness of Fourier transforms of finite measures proves the claim after accounting for the optional earlier inversion.

## A shorter proof, and what a typical shape needs

This section was added after a second review. It gives a shorter route from $B_1=B_2$ to the conclusion for every unequal shape, and it separates the easy part of the theorem from the rest.

Let the edges have lengths $r_\ell$ and directions $\alpha_\ell$, $\ell=1,2,3$. For real $t$ put
$$
 L_j(t,\theta)=\log\int e^{t\,e_\theta\cdot x}\,d\mu_j(x),\qquad D=L_2-L_1 .
$$
The integrals are positive, so these functions are real analytic in $(t,\theta)$. The product identity continues to imaginary radius $\rho=-it$ and gives
$$
 \sum_{\ell=1}^3 D(r_\ell t,\theta+\alpha_\ell)=0 \tag{2}
$$
for all real $t,\theta$. Let $D_m(t)$ be the $m$th Fourier coefficient of $D(t,\theta)$ in $\theta$. It is real analytic in $t$. By (2) its Taylor coefficient of order $n$ at $t=0$ vanishes unless
$$
 S_{nm}=\sum_{\ell=1}^3 r_\ell^{\,n}e^{im\alpha_\ell}=0 . \tag{3}
$$

**Second proof of the uniqueness.** Fix $m$. If the lengths are not all equal, at least one of them occurs exactly once. Group (3) by distinct lengths. The coefficient of the single length has modulus one. Divide by the $n$th power of the largest length whose grouped coefficient is nonzero. The result tends to that coefficient as $n\to\infty$, so (3) holds for only finitely many $n$. Hence $D_m$ is a polynomial near zero and, by analyticity, on the whole real line. Both images lie in a disk of radius $M$, so $|D(t,\theta)|\le2M|t|$ and $|D_m(t)|\le2M|t|$. A polynomial with this bound is a multiple of $t$. As this holds for every $m$, $D(t,\theta)=t\,D(1,\theta)$, and differentiating at zero gives $D(t,\theta)=t\,e_\theta\cdot(\bar x_2-\bar x_1)$. The two Laplace transforms therefore differ by one translation. A compactly supported measure is determined by its Laplace transform. This covers two equal longest sides without a separate argument about zeros.

**Typical shapes.** The Taylor coefficients of $L_j$ in $t$ are the cumulants of the image in each direction. If $S_{nm}\ne0$ whenever $n\ge2$, $|m|\le n$ and $n-m$ is even, then each order of the expansion for short baselines fixes the cumulants of that order, one order at a time. Almost every shape has this property. Indeed $S_{nm}$ is a real analytic function of the edges, and it is not identically zero for $n\ge2$, since it equals $2+(-1)^m2^n$ for collinear edges $1,1,-2$. Each zero set thus has measure zero, and there are countably many.

Expansions of this kind are known. [Lachaume (2003), Eq. (10)](https://arxiv.org/abs/astro-ph/0304259) shows that the closure phase of a barely resolved source starts at third order, with the third central moment contracted against the three baselines. [Faraji and Broderick (24 August 2026), §§3.4–3.5](https://arxiv.org/abs/2608.23690) order the response of closure phase by image moments, with separate factors for the triangle. Neither paper states a uniqueness theorem or singles out the equilateral triangle.

**Why the classification needs more.** Some unequal shapes do lose terms. For sides $1,1,x$ one has $S_{99}=0$ exactly when $3x^6-9x^4+10x^2-3=0$, which has a root $x=0.6807604831$ to ten decimals. At that triangle one ninth-order term drops out of the expansion, and the growth bound above is what excludes it. The equilateral triangle loses terms from second order on, starting with $(n,m)=(2,2)$ and $(3,1)$. The content of the theorem is that these losses are harmless for every unequal shape and fatal for the equilateral one.

## An exceptional pair of eight-spot skies

Let $R$ rotate by $120^\circ$, $p=(1,0)$, $q=R^{-1}p$ and $w=2p+3q$. Define

$$
D(k)=2+e^{i k\cdot p},\quad H(k)=3+e^{i k\cdot w},
\quad G(k)=D(k)\overline{D(Rk)} .
$$

Take the two visibilities

$$
V_+(k)=G(k)H(k)/36,\qquad V_-(k)=\overline{G(k)}H(k)/36.
$$

These are the transforms of positive point distributions. For each $i,j,h\in\{0,1\}$ put the mass $(2-i)(2-j)(3-2h)/36$ at $\pm(i p-j q)+h w$. Each sky has eight distinct spots. Their pair powers agree identically. On the equilateral cycle $k,Rk,R^2k$,

$$
G(k)G(Rk)G(R^2k)=|D(k)D(Rk)D(R^2k)|^2 .
$$

This is real. Conjugating only the $G$ component leaves the complex triple product unchanged, even though $H$ is unchanged.

For a direct separation test express an edge $k$ in dual coordinates $(2k\cdot p/\pi,2k\cdot q/\pi)$. Use the three edges $(-2,1),(1,-1),(1,0)$. Their squared lengths are proportional to $3,1,1$. All phasors are fourth roots of unity, and the two triple products are

$$
B_+=(1440+420i)/36^3,\qquad B_-=-1500i/36^3 .
$$

Their real parts differ by $5/162$. This rules out translation and central inversion. Convolving both skies with the same compact smooth radial probability density preserves the equilateral ambiguity and keeps this separation nonzero for a sufficiently narrow density. The obstruction thus includes continuous images.

## What the conclusion cannot guarantee

**Near-equilateral geometry.** On any bounded set of spatial frequencies the same two images remain hard to separate when the triangle is perturbed slightly. For supports in a disk of radius $M$, $|V(k)-V(k')|\le M|k-k'|$. A telescoping bound on the triple product gives a discrepancy between these images of at most $2M\sum_j|\delta k_j|$ when starting from equilateral edges and perturbing them by $\delta k_j$. Exact uniqueness can therefore coexist with poor conditioning.

**Only finitely many scales.** Even complete rotation coverage at finitely many radial frequencies cannot determine an arbitrary compact image. For the finite set of measured radii $r_j$, take a smooth nonzero radial bump $g$ supported strictly inside a disk and put

$$
h=\Delta\prod_j(-\Delta-r_j^2)g.
$$

Its Fourier transform vanishes on every measured circle and at the origin. It is nonzero elsewhere for some frequencies, since the multiplier is a nonzero polynomial and the transform of $g$ cannot vanish on a whole open set. Add a sufficiently small multiple to a radial probability density positive throughout the support of $h$. This preserves nonnegativity, flux and even the full complex measurements. Both images are centered and radial, so they cannot be related by the admitted symmetries. Finite sampling requires additional image assumptions.

**Relation to earlier methods.** Closure-sign ambiguities and redundant pixel configurations appear in Bojer et al. [3]. One-dimensional system identification from complex bispectral slices has earlier precedents [4, 5]. Our claim concerns a two-dimensional compact image, only the real triple term and pair powers, and the classification of triangle shapes, including the case of two longest equal sides. Moment expansions of closure phase in the style of Lachaume [6] and of Faraji and Broderick [7], carried to all orders and combined with the pair powers, give the conclusion for almost every shape, as shown above. The proof neither supplies a stable reconstruction algorithm nor establishes priority. In particular, Zmija et al. [1] report insufficient sensitivity to extract the stellar closure term in their data. A useful instrument check would compare the explicit pair after integrating over a real array’s baselines, exposure times and spectral channels.

## References

1. Zmija et al., [Towards measuring astrophysical third order correlation functions with the H.E.S.S. optical intensity interferometer](https://arxiv.org/abs/2512.13485), equations (4)–(7) and §4.2.
2. Núñez & Domiciano de Souza, [Capabilities of future intensity interferometers for observing fast-rotating stars](https://arxiv.org/abs/1507.07635), simulated two- and three-telescope imaging.
3. Bojer et al., [Phase Retrieval in Incoherent Diffractive Imaging using higher-order photon correlation functions](https://arxiv.org/abs/2312.12168), discussion of closure-phase signs and equations (32)–(42).
4. Petropulu & Pozidis, [Phase reconstruction from bispectrum slices](https://doi.org/10.1109/78.655441), abstract on two consecutive slices.
5. Abeyratne, [Blind reconstruction of non-minimum-phase systems from 1-D oblique slices of bispectrum](https://doi.org/10.1049/ip-vis:19990643), abstract on single oblique slices.
6. Lachaume, [On marginally resolved objects in optical interferometry](https://arxiv.org/abs/astro-ph/0304259), Astronomy & Astrophysics 400, 795 (2003), equations (9)–(10).
7. Faraji & Broderick, [A General Response Theory for Closure Phases through Visibility Nulls and Image Structure](https://arxiv.org/abs/2608.23690), 24 August 2026, §§3.4–3.5.
