## Abstract

We study exact gravity measurements on known noncircular Kepler arcs. For a body fixed in inertial space, every exterior multipole field through degree $L$ that is invisible to a full derivative tensor of order $k$ can be written explicitly. One arc first misses a field at degree $4k+1$. At degree ten, acceleration alone leaves 27 independent directions invisible and the gravity gradient leaves three. Any known nonzero uniform spin about any axis restores exact uniqueness in every finite degree on a single open arc. We prove this discontinuous change by algebraic inversion of the static orbit and analytic continuation of the spinning one. Real asteroids spin, so the static count is a limiting case. We give exact rank checks and a slow-spin example where the response can be far below practical resolution.

## Why a flyby can miss gravity

An asteroid's gravity depends on where its mass sits. Along a short encounter many different mass patterns may be hard to tell apart. Is that solely a matter of precision? We give an exact null space even with all three acceleration components measured continuously and the trajectory known. Rotation can remove that null space while leaving some signals extremely small.

Takahashi, Broschart and Lantoine [1] studied flyby geometry for low-degree harmonics. The NASA Swarm Flyby Gravimetry report [2] used simulated probe tracking to assess recoverability of the mass term and $J_2$. Current small-body work also asks how to complete higher degrees using interior priors [3]. We isolate a geometric issue before noise, priors or tracking-model errors enter.

### Model

Let $U$ be a real exterior harmonic field decaying at infinity with multipoles of degrees $0$ through $L$. It is fixed in body coordinates. Use a prescribed reference arc in an inertial plane with the body's center as focus. Choose coordinates in that plane so
$$
 n=(\cos\theta,\sin\theta,0),\qquad
 g=1/r=(1+e\cos\theta)/p,\qquad
 dt/d\theta=1/(h g^2).
$$
Here $p,h>0$, $e>0$, and we observe any open interval with $g>0$ outside the body. This covers eccentric ellipses, parabolas and hyperbolas. A known rotation maps the arc into body coordinates. Measure the entire spatial derivative tensor of order $k\ge1$ of the gravitational potential on the arc, transforming components to body coordinates. Acceleration corresponds to $k=1$ up to sign and gradiometry to $k=2$. We do not require measurements of the lower orders.

These are ideal field samples along a known trajectory. Actual tracking estimates unknowns jointly and the path itself can depart from a Kepler arc because of multipoles. The result is a statement about the reference sensing operator, with the prescribed path held fixed.

## Exact static null space

Kelvin inversion writes every admissible difference field as
$$
 U(X)=|X|^{-1}H(X/|X|^2)
$$
for a harmonic polynomial $H$ of degree at most $L$. Indeed each homogeneous piece $H_j$ gives the standard decaying degree-$j$ harmonic $r^{-j-1}H_j(n)$.

For $a$ distinct coplanar arcs at rest relative to the body, let $P_i$ be their inverted curve polynomials in common plane coordinates and $P=\prod_{i=1}^a P_i$. Count different portions of the same algebraic curve only once. In periapsis coordinates the polynomial of a single arc is
$$
 P_i(x,y)=[p_i(x^2+y^2)-e_i x]^2-(x^2+y^2).
$$
Put $D=4a$ and $T(j)=(j+1)(j+2)/2$ for $j\ge0$, $T(j)=0$ otherwise.

**Theorem 1.** All invisible fields and no others arise from prescribing on the plane
$$
 H(x,y,0)=P^{k+1}A_0(x,y),\qquad
 H_z(x,y,0)=P^k B_0(x,y),
$$
with the first polynomial of degree at most $L$ and the second of degree at most $L-1$. In particular the dimension lost is
$$
 T(L-D(k+1))+T(L-1-Dk).
$$
The first invisible multipole combination occurs at $L=Dk+1$. Every difference in this kernel has zero degrees zero, one and two.

### Proof

**Dropping to lower derivatives.** If all order-$k$ derivatives vanish on an arc, differentiating each order-$(k-1)$ derivative along the arc shows it is constant. A derivative of order $j$ of each degree-$l$ exterior harmonic is $g^{l+1+j}$ times a polynomial in $n$, by homogeneity and differentiation. Upon setting $\zeta=\exp(i\theta)$ this is Laurent polynomial data. Equality to a constant on the interval is an identity. The Laurent polynomial $g$ has a nonzero complex root since $e>0$, so the constant must vanish there. Descending in order proves that the full $k$-jet, including $U$, vanishes. The invertible coordinate change and nonzero Kelvin prefactor preserve jet vanishing.

**The inverted curve.** In plane coordinates $x=g\cos\theta$, $y=g\sin\theta$ we have $p_i(x^2+y^2)-e_i x=g$. To verify irreducibility over the complex numbers use
$$
 x+iy=\frac{e_i\zeta^2+2\zeta+e_i}{2p_i},\qquad
 x-iy=\frac{e_i+2\zeta^{-1}+e_i\zeta^{-2}}{2p_i}.
$$
This rational parametrization has the generic inverse $\zeta=(x+iy)/(p_i(x^2+y^2)-e_i x)$. The closure is irreducible, since a product vanishing identically as a rational function must have one identically vanishing factor. A generic linear equation in $x,y$ pulls back to a degree-four polynomial after clearing $\zeta^2$, with nonzero constant and four distinct roots. Indeed the generic linear combination has poles of order two at both ends and its critical values form a finite exceptional set. The inverse makes the four points distinct generically. No polynomial of lower degree vanishes on the image, by intersecting with that line. The displayed quartic therefore defines the irreducible curve. Vanishing along even a short open arc implies vanishing on it by the rational parametrization, hence divisibility by the quartic.

**Harmonic extension.** Let $A=H|_{z=0}$, $B=H_z|_{z=0}$ and $\Delta_2$ denote the plane Laplacian. The unique harmonic polynomial with these Cauchy data is the finite sum
$$
 H=\sum_{j\ge0}(-1)^j\left(
 \frac{z^{2j}\Delta_2^j A}{(2j)!}+
 \frac{z^{2j+1}\Delta_2^j B}{(2j+1)!}\right).
$$
The series is forced by $H_{zz}=-\Delta_2H$. It preserves the degree limits. Vanishing of all tangential derivatives of $A$ through order $k$ requires divisibility by $P_i^{k+1}$, since at a smooth generic point $P_i$ is a transverse local coordinate. Equivalently if $A=P_i^j A_1$ with $P_i\nmid A_1$ then a transverse derivative of order $j$ is nonzero at generic points. Similarly $B$ must be divisible by $P_i^k$. Distinct irreducibles are coprime. Conversely these divisibilities make every derivative through order $k$ vanish by the extension formula, as each normal derivative uses the same total derivative order in the data.

Counting coefficients of $A_0,B_0$ proves the formula. Each $P_i$ has no terms below degree two. Harmonic extension preserves homogeneous degree in $A$ and raises it by one in $B$, so no term below degree three occurs. $\square$

For a single arc of unit $p$, the first acceleration ambiguity is particularly simple. Put $s=x^2+y^2$ and $P=(s-ex)^2-s$. Then
$$
 H=zP-\frac{z^3}{6}(16s-16ex+2e^2-4)+\frac{64z^5}{120}
$$
is harmonic and has zero value and gradient on the inverted arc. This is a genuine difference of exterior fields.

### Positive masses

Each difference can be realized, after scaling, between nonnegative smooth mass distributions of the same mass, center and inertia tensor. Take a common radial density positive on a shell strictly inside the closest approach. Add a perturbation supported inside that shell with one spherical harmonic density for each nonzero coefficient, multiplied by a smooth radial bump. The Newton multipole expansion multiplies the degree-$j$ harmonic by a nonzero constant times the radial integral $\int b(r)r^{j+2}\,dr$. A positive bump makes this nonzero, so all desired coefficients can be set. Orthogonality gives no other degrees. Taking a sufficiently small multiple preserves positivity. Since degrees through two are absent, the mass, first moments and all quadratic moments remain fixed.

## Why a spinning target is different

**Theorem 2.** Suppose the body spins at a known constant speed $\omega\ne0$ about any fixed axis through its center. On a single noncircular open Kepler arc the order-$k$ data determine all coefficients for every finite $L$.

*Proof.* Use $\zeta$ as before and let $w=\exp(i\omega t)$. Every measured body-frame derivative is a Laurent polynomial in $w$ with coefficients rational in $\zeta$. Indeed the body-frame direction is a rotation of $n$ whose entries are linear combinations of $1,w,w^{-1}$, and $g$ is unchanged. We claim that $w$ satisfies no polynomial relation over the rational functions of $\zeta$.

On the arc its logarithmic derivative is rational,
$$
 \frac{w'}w=\frac{\omega}{h\zeta g(\zeta)^2}.
$$
At a nonzero root of $g$ the right side has a pole of order at least two, including for a parabola. Continue the solution from the open arc to a small sector at that root, avoiding the other singularities. Integration gives an exponential of a nonconstant principal part times a power and a nonvanishing analytic factor. Along a suitable ray its magnitude grows faster than every inverse power of distance to the root. This contradicts the ordinary polynomial root bound applied to any putative relation with rational coefficients, whose ratios grow at most polynomially. Thus the claim holds.

If the data vanish, every coefficient of every power of $w$ must vanish. They therefore vanish on the entire surface swept out by rotating the arc through all spin phases, independently of time. This surface has a regular analytic patch. The derivative in spin angle is tangent to the sphere and nonzero away from the spin axis. The derivative along the arc has nonzero radial component wherever $r'(\theta)\ne0$. Such points exist on every open interval because $e>0$.

Each derivative of order $k-1$ is harmonic and has zero gradient on the patch. Subtract its constant value there. Both its new value and normal derivative vanish. Uniqueness of analytic harmonic Cauchy data on a regular analytic surface now gives local vanishing. Explicitly, flatten the surface in analytic coordinates. The Laplace equation determines the second normal derivative from lower normal orders and tangential derivatives, since the normal principal coefficient is positive. Iterating recovers a zero Taylor series. Analytic continuation in the exterior and decay at infinity show that the original derivative is zero too. Descending to $U$ proves the theorem. $\square$

The proof relies on finite multipole bandwidth. A circular orbit does not meet the argument. For example an aligned spin keeps its body-frame track on a fixed circle, which admits polynomial ambiguities.

## Near invisibility at slow spin

Exact uniqueness is compatible with extreme instability. For unit $p$, take $A=0$, $B=P^m$ and spin about the plane normal. The acceleration difference on the plane has only a normal component with magnitude $g^3|P|^m$. At body angle $\phi=\theta-\psi$ one has
$$
 P=g^2\big([1+e(\cos\theta-\cos\phi)]^2-1\big).
$$
On $|\theta|\le\pi/2$ we have $g\ge1$. Compare to the same field evaluated at that radius at body longitude $\pi$ where $|P|=g^2[(g+e)^2-1]$. If the accrued spin angle satisfies $|\psi|\le b$, the magnitude ratio is bounded throughout the arc by
$$
 \left(\frac{b(2+eb)}{2+e}\right)^m .
$$
For $e=3/2$, $b=0.01$ radians and $m=5$ this is below $6.4\times10^{-12}$ at degree 21. This is a relative suppression compared to a different longitude at equal radius. Actual instrument noise is outside the model.

## Verification

The replay evaluates acceleration and a traceless Hessian directly by the chain rule in the Kelvin representation. Rational positions allow exact ranks from below by modular elimination. Comparing to the analytic upper bounds gives equality. The two-arc examples use a parabola and hyperbola. For spinning tests the parabolic variable $u=\tan(\theta/2)=j/N$ makes time proportional to $u+u^3/3$. We choose a uniform spin yielding phase $(3N^2j+j^3)\arccos(3/5)$ at those samples. Its direction cosines are rational. This synthetic choice checks full rank independently of the continuation argument.

| $L$ | Measured order | Arcs | Spin | Recovered rank | Total |
|---:|---:|---:|:---|---:|---:|
| 4 | 1 | 1 | no | 25 | 25 |
| 5 | 1 | 1 | no | 35 | 36 |
| 10 | 1 | 1 | no | 94 | 121 |
| 10 | 2 | 1 | no | 118 | 121 |
| 10 | 1 | 2 | no | 118 | 121 |
| 10 | 1 or 2 | 1 | yes | 121 | 121 |

Lean checks the inverted curve identity, rotated residual, a degree-five harmonic witness via the exact fourth-order centered second-derivative stencil, and the slow-spin arithmetic. The rank proof and analytic continuation remain mathematical arguments. Unknown attitude, sparse line-of-sight tracking, variable spin and self-consistent orbit estimation require different analyses.

## References

1. Y. Takahashi, S. B. Broschart and G. Lantoine, [Flyby Characterization of Lower-Degree Spherical Harmonics Around Small Bodies](https://ntrs.nasa.gov/citations/20160008255), NASA record and [conference abstract](https://doi.org/10.2514/6.2014-4358).
2. J. Atchison, R. Mitch and A. Rivkin, [Swarm Flyby Gravimetry](https://ntrs.nasa.gov/citations/20190001188), NASA NIAC Phase I report, 2015, §§1,5 and Figs. 6–8.
3. B. Haser and T. Andert, [Machine Learning priors for Phobos gravity inversion and higher-degree spherical-harmonic completion](https://doi.org/10.1093/rasti/rzag112), abstract and study scope.
