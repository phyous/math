## Abstract

Can one map matter by preparing and detecting just the electron flavor of a coherent neutrino? We study a ball, with known vacuum mixing and no prescribed outer layer. For arbitrary bounded radial potentials, all incidence angles at one surface detector suffice with finitely many energy channels in **any** band of positive width. The channels can be point measurements or positive averages on disjoint subintervals. We prove a two-sided stability estimate with the precise geometric weight lost at the surface. For radial profiles of bounded variation with jumps, the optimal worst-case $L^2$ reconstruction error is of order $\delta^{2/9}$ under $L^2$ data error $\delta$ in uniform detector solid angle.

For general three-dimensional potentials with all boundary chords, a continuum energy band determines every $L^2$ potential. On sufficiently smooth bounded classes we again prove finite-channel stability up to the boundary and sharp noise exponents. The hypotheses include asymmetry of the electron fractions of the extreme mass states. These are information bounds for coherent survival probabilities with continuous angular coverage, known geometry and no angular blur. We do not estimate the counts or exposures needed in an experiment.

## 1. Question and results

[Ilmavirta, Problem 2.1 and the end of §3.1](https://arxiv.org/abs/1507.00558) asks what one can infer from moduli of selected entries of quantum propagators, including neutrino data at several energies. Theorem 5.4 there assumes a set of preparations and measurements sufficient to identify a whole unitary matrix up to an overall phase. The last paragraph of §3.1 points out that flavor measurements lack this property. [Paternain, Salo, Uhlmann and Zhou, §8.1](https://arxiv.org/abs/1605.07894) also assume access to the evolution operator. We ask for just one probability. The price is that we use several energies and specialize the Hamiltonian to a known vacuum matrix plus a scalar matter term on one flavor.

The [DENSITY 2026 workshop report, pp. 3–4 and Fig. 1](https://arxiv.org/abs/2608.15231) highlights the single-detector geometry and the importance of electron density in complementing seismic data. [Zhuridov and Porwol, Eqs. (7), (14) and (18)](https://arxiv.org/abs/2607.09591) develop a perturbative forward calculation for varying matter and multiple shells. [Jesús-Valls, Petcov and Xia](https://arxiv.org/abs/2411.12344) study sensitivities of a particular detector to layer averages with a reference Earth model. Here the forward equation is used without a perturbative truncation. We do not assume a finite number of shells, a reference density, or fixed mass and inertia.

### Model

Use the unit ball $\Omega\subset\mathbb R^3$. Let $e$ be the unit electron state in a finite-dimensional complex Hilbert space, $P=ee^*$ and $D$ a known Hermitian matrix. On a straight chord with arclength $r$ the equation is
$$
 i\psi'=(\lambda D+h(\lambda)V(x(r))P)\psi .
 \tag{1}
$$
The real function $V$ is the only unknown. For the usual matter term take $h=1$, with $V$ proportional to electron density and $\lambda$ proportional to inverse energy. We also treat $h=1/\lambda$ to cover the energy factor multiplying density in the displayed Hamiltonian at the end of Ilmavirta §3.1. Constants and length units can be absorbed in $D,\lambda,V$. A scalar multiple of the identity in the Hamiltonian has no effect on our measurement.

List the distinct eigenvalues $d_j$ of $D$ with nonzero electron fractions $w_j=\|\Pi_j e\|^2$, using spectral projections $\Pi_j$. Only the span of the vectors $\Pi_j e$ matters. Use the smallest and largest listed eigenvalues as the extremes, denoted by $-$ and $+$. Assume at least two and
$$
 w_+\ne w_- .
 \tag{2}
$$
We translate and rescale so that $d_\pm=\pm1/2$, adjusting $\lambda$ and, for the second convention, $V$. For the finite-channel results assume also
$$
 \mu=e^*D e,\qquad M_j=e^*(D-\mu 1)^j e,\qquad M_3\ne0 .
 \tag{3}
$$
The extra skewness condition holds for unequal two-state weights and for generic three-state mixing. It is separate from (2). We make no claim for arbitrary sterile sectors or unknown mixing. In the two-state case with equal weights, interchanging the eigenstates after a sign change of the Hamiltonian gives an ambiguity between $V$ and $-V$ for real profiles.

Write an oriented line as $x=y+r\theta$, $\theta\in S^2$, $y\in\theta^\perp$, $|y|<1$, with
$$
 s=1-|y|^2,\qquad -\sqrt s\le r\le\sqrt s,\quad
 L=2\sqrt s,\qquad t=t(x)=1-|x|^2=s-r^2 .
$$
Let $U_V(b,a)$ propagate from $a$ to $b$ along this line, $A_V(a,b)=e^*U_V(b,a)e$ and
$$
 p_V(\lambda,\theta,y)=|A_V(-\sqrt s,\sqrt s)|^2 .
$$
An energy channel is the average of $p_V$ against a known probability measure in $\lambda$ supported on a closed subinterval of $J=[\lambda_0,\lambda_1]\subset(0,\infty)$, $\lambda_0<\lambda_1$. Intervals can be singletons. We require them to be pairwise disjoint and the measures to be the same on all lines. Write $P_j(V)$ for the resulting data. For $0\le\gamma\le1$ define
$$
 d_\gamma(V,U)^2=\sum_j\int_{S^2}\int_{\theta^\perp,\ |y|<1}
 L^{-2\gamma}|P_j(V)-P_j(U)|^2\,dy\,d\theta .
 \tag{4}
$$
These are deterministic noise norms. For radial profiles each probability depends on the line only through $s$. Line measure reduces to a constant times $ds$. At one surface detector $\sqrt s$ is the cosine of the nadir angle, so uniform incoming solid angle gives $ds/(2\sqrt s)$ up to azimuth. Thus $\gamma=1/2$ is exactly that convention up to a constant. We assume known incident flavor and measure probabilities on chords starting and ending at the surface.

### Theorems

**Theorem 1, continuum uniqueness.** Under (2), equality of $p_V$ and $p_U$ almost everywhere on the whole set of lines and on $J$ implies $V=U$ a.e. in the ball for real $L^2$ potentials.

**Theorem 2, finite energies.** Assume (2)–(3). Consider either of the following classes, with a fixed finite bound on the indicated norm.

* Radial $V$ with bounded $L^\infty$ norm, using one detector and all incidence angles.
* Arbitrary $V$ with bounded $H^{24}(\Omega)$ norm, using all boundary chords.

There is a finite $N$ depending on the class, $D,e,h$ and $J$ such that **any** fixed choice of at least $N$ channels as above gives
$$
 d_1(V,U)\asymp \|t(V-U)\|_{H^{-1/2}(\mathbb R^3)} .
 \tag{5}
$$
On the right extend by zero outside the ball. Constants in (5) can depend on the channels. They are not asserted to stay bounded as channels coalesce. Section 3 gives an explicit, conservative sufficient count in the radial case with $h=1$. In particular the result does not require analytic continuation of noisy data as a reconstruction step.

**Theorem 3, sharp stability in physical space.** Use such channels. Set a positive norm budget, keep the $L^\infty$ bound in the radial case, and consider the classes below. The largest possible $L^2(\Omega)$ distance at $d_\gamma(V,U)\le\delta$ has order
$$
 \delta^{\,m/(m+2-\gamma/2)}\quad(\delta\downarrow0).
 \tag{6}
$$

| Class | Parameter $m$ | Solid angle exponent for radial data |
|---|---:|---:|
| Radial with bounded variation as a function of radius | $1/2$ | $2/9$ |
| Radial with bounded $H^m(\Omega)$ norm | integer $m\ge1$ | $4m/(4m+7)$ |
| General with bounded $H^m(\Omega)$ norm | integer $m\ge24$ | all chords required |

The bounds hold also with nonnegative potentials. The lower examples are radial and apply even when the data include the whole band, with a uniform bound on the angular error norm at each energy. Order (6) also gives the deterministic minimax reconstruction rate. Two admissible profiles with data distance $2\delta$ or less are indistinguishable at their data midpoint, and any feasible reconstruction is within the modulus at $2\delta$ of the truth.

We use the high regularity in the general case for a direct proof, with no optimality claim about the required number of derivatives. Equation (6) reflects both the vanishing response to a matter kick at an endpoint and the small length of rays grazing a surface layer.

### Related inverse questions

In [Akhmedov, Tórtola and Valle, §§3–5 and 7](https://arxiv.org/abs/hep-ph/0502154), the input can be a mass state, and the authors describe the challenge of nonlinear inversion and smoothing in energy. On **one** trajectory in a two-state model, reversal of an arbitrary density profile leaves the flavor survival probability unchanged. [Qian, §§1 and 4–5](https://github.com/QingyunQian/OpenProblemHunter/blob/35324578713932fb813b30403dfc6182c717df06/problems/PC-090964/proof.md) derives a large-parameter formula and uniqueness against a symmetric competitor in the bounded-variation class posed there. [Xie](https://github.com/zqxie77/physics-commons/tree/9e74f9cb451c251d2895cc50944304d6cf7751cb/solutions/zqxie77/PC-90964) gives a logarithmic-type inverse modulus on symmetric profiles using one line and a continuum of energies. Our estimates use the consistency of a common spatial field across chords. They do not give a better rate for that single-line problem or settle uniqueness up to reversal there.

## 2. A frequency that sees the full line integral

In the basis $\Pi_j e/\sqrt{w_j}$ the vacuum matrix is diagonal and $e$ has real entries $\sqrt{w_j}$. For real parameters the Hamiltonian is real symmetric. Reversing the profile transposes the propagator, as seen by reversing the product for step functions and passing in $L^1$. This proves the reversal assertion. Along every integrable profile, amplitudes are holomorphic in $\lambda$ off zero by the ordered integral series, entire for $h=1$. For probability expressions replace conjugation by $a^\#(\lambda)=\overline{a(\bar\lambda)}$ to obtain their holomorphic continuations.

For every fixed integrable profile on a line and real $\lambda\to+\infty$,
$$
 A_V(a,b)=
 \sum_j w_j e^{-i\lambda d_j(b-a)-ih w_j\int_a^b V}
 +o(h)
 \tag{7}
$$
uniformly in subintervals. To see this, remove the diagonal evolution. Each off-diagonal generator is $h$ times an $L^1$ function multiplied by a nonzero-frequency exponential $e^{i\lambda(d_j-d_k)r}$ and a factor $e^{ih(w_j-w_k)\int^r V}$. This last factor is fixed or tends uniformly to one. The primitive on any subinterval is $o(h)$ by step approximation. Integrate by parts against the interaction propagator, which has norm one and total variation $O(h\|V\|_1)$. This proves (7).

Write $XV$ for the ordinary chord integral and $\Delta w=w_+-w_-$. Equality on a band continues to all positive $\lambda$ on almost every chord. For $h=1$ the coefficient of the largest positive frequency $L$ in the leading probability sum is
$$
 w_+ w_- \exp(i\Delta w XV) .
 \tag{8}
$$
Only the two extreme states contribute there. One can extract the coefficient by multiplying by $e^{-i\lambda L}$ and averaging from $R$ to $2R$ as $R\to\infty$. For $h=1/\lambda$ do the same to the difference of probabilities divided by $h$ and expand the exponentials. The corresponding coefficient is $i w_+ w_-\Delta w X(V-U)$. Thus either $X(V-U)=0$ or, in the first convention, $\Delta w X(V-U)/(2\pi)$ is integer-valued a.e.

### Removing the integer ambiguity for rough media

For $f\in L^2$ supported in the closed ball, the Fourier transform of $Xf(\theta,\cdot)$ is the restriction of $\widehat f$ to $\theta^\perp$. Integrating in polar coordinates in each plane and over directions gives
$$
 \int_{S^2}\|Xf(\theta,\cdot)\|_{\dot H^{1/2}(\theta^\perp)}^2\,d\theta
 =c\|f\|_2^2,\qquad
 \|Xf\|_2^2=c'\int_{\mathbb R^3}|\widehat f(\xi)|^2|\xi|^{-1}d\xi .
 \tag{9}
$$
Only positivity of the Fourier normalization constants matters. In particular almost every parallel projection is an $H^{1/2}$ function of compact support. Such a function taking integer values must vanish. In the difference-quotient formula for the half derivative, almost every unit direction $v$ in the projection plane has
$$
 \int_0^1\|g(\cdot+rv)-g\|_2^2\,\frac{dr}{r^2}<\infty.
$$
Along a sequence $r\downarrow0$, the squared norm divided by $r$ tends to zero. By integrality, the $L^1$ norm of the same difference is at most the squared $L^2$ norm. Thus the distributional derivative along $v$ is zero. Two independent such directions and compact support give $g=0$. Apply this argument after zero extension to each relevant projection, then use (9). This proves Theorem 1 even when the phases can wrap many times.

### Pointwise and integrated sensitivity

The derivative in a real perturbation $f$ is the line integral of $W_V(r)f(x(r))$, where, for endpoints $a,b$,
$$
 W_V(r)=2h\,\operatorname{Im}
 \big[A_V(a,r) A_V(r,b) \overline{A_V(a,b)}\big].
 \tag{10}
$$
This follows by differentiating the evolution with one insertion of $-ihP$. For an exact difference replace $W_V$ by its average on $U+\tau(V-U)$, $0\le\tau\le1$. We call this the secant weight. Two properties will be used.

1. At any strictly interior point of the chord the function $W_V(r)$ is not identically zero on $J$. Indeed (7) shows that the largest-frequency coefficient of $W_V/h$ is $i w_+w_- \Delta w$ times the phase in (8) without its prefactor, or simply $i w_+w_-\Delta w$ if $h\to0$. Both sublengths are positive, so producing this frequency requires the lowest state on both subsegments and the highest in the conjugated amplitude, or the swapped assignment in the conjugate term.
2. If the derivative vanishes throughout the band on a.e. chord, then $f=0$ for $f\in L^2(\Omega)$. The same averaging applied to the integrated derivative divided by $h$ multiplies that coefficient by $Xf$. Indeed frequencies strictly inside the extremes give zero after averaging for every interior point, and boundedness allows dominated convergence against $|f|$ on each line. Now use (9).

## 3. A single surface detector for bounded radial media

We first derive precise endpoint control. Subtract the scalar part $\lambda\mu+h V$ from (1), which leaves both the probability and the product in (10) unchanged. For the centered Hamiltonian $H$, $He=\lambda(D-\mu1)e$ is constant in space. On a segment of length $l=b-a$ the centered amplitude has expansion
$$
 A(a,b)=1-\tfrac12\lambda^2 M_2 l^2+
 i\lambda^2\int_a^b(u-a)(b-u)
           (\lambda M_3-h V(u)M_2)\,du+\mathcal R .
 \tag{11}
$$
For $\lambda\in J$ and uniformly bounded potentials, $\mathcal R$ and its first two derivatives in either moving endpoint separately are bounded by $C l^{4-j}$ at derivative order $j=0,1,2$. Derivatives of order two can be interpreted almost everywhere. The ordered series has constant outer row and column in each term of degree at least two. Differentiating at one end removes the extreme integration and then the next, so no derivative of $V$ occurs. The remaining simplex bounds sum to the stated estimate. The second and third terms follow by multiplying the centered matrices.

Write $\rho$ for the position along a chord measured from its midpoint, $|\rho|\le\sqrt s$. From (10)–(11), using $L^3-(\sqrt s+\rho)^3-(\sqrt s-\rho)^3=3Lt$,
$$
 W_V(\rho)=-h\lambda^3 M_3 L t+
            h^2\lambda^2 Q_V(s,\rho)+R_V(s,\rho) ,
 \tag{12}
$$
where $Q_V$ is independent of energy. It collects the three integrals of $V$ in (11), including their known multipliers after removing $h^2\lambda^2$. The bounds for the $j$th $\rho$ derivatives, $0\le j\le2$, are $C L^{3-j}$ for $Q_V$ and $C L^{4-j}$ for $R_V$. Both functions vanish at the endpoints. For radial potentials they are even in $\rho$ by reversal. The bounds and parity hold also for secant weights.

Write $v(t)=V(\sqrt{1-t})$ and $u(t)=U(\sqrt{1-t})$ using radial notation. With $g(t)=t(v-u)(t)$, put
$$
 \mathcal A g(s)=\int_0^s \frac{g(t)}{\sqrt{s-t}}\,dt,\qquad
 D_j(s)=\frac{P_j(V)-P_j(U)}{L}
       =\int_0^s K_j(s,t)\frac{g(t)}{\sqrt{s-t}}\,dt .
 \tag{13}
$$
Here $K_j$ is the secant weight averaged over the channel and divided by $Lt$, evaluated at $\rho=\sqrt{s-t}$. The two half rays supply the full Jacobian in (13). Uniformly,
$$
 |K_j|\le C,\qquad |\partial_t K_j|\le C/s.
 \tag{14}
$$
To check the division, rescale $\rho=\sqrt s\,z$. For an even function $F$ on $[-1,1]$ vanishing at its ends and bounded in $W^{2,\infty}$, $F(z)/(1-z^2)$ is uniformly Lipschitz as a function of $1-z^2$. Near $z=0$ use $F'(0)=0$, and near $1$ write $F(z)/(1-z)$ as an average of $-F'$ and divide by $1+z$. Apply this observation to (12).

Using any two disjoint ordered channels, take a fixed linear combination canceling the $Q_V$ term and normalizing the coefficient of $Lt$ to one. This is possible since the ratio of channel averages of $h\lambda^3$ and $h^2\lambda^2$ is a positive weighted mean of the strictly increasing $\lambda/h$. The resulting kernel satisfies
$$
 K_*(s,t)=1+O(\sqrt s),\qquad
 |\partial_t K_*|\le C/\sqrt s .
 \tag{15}
$$
Only the remainder in (12) contributes to these errors. The resulting improvement at short chords is what permits an inversion beginning at the surface even with jumps.

### Nonzero midpoint response in finitely many channels

Fix $s_0>0$. A bounded radial profile is identified here with an element of a ball in $L^\infty(0,1)$ of functions of $t$, with its weak star topology. This ball is compact and metrizable. On $s_0\le s\le1$, the midpoint weight $K_V(s,s;\lambda)$ for the derivative at a single profile is jointly continuous in the profile, $s$ and $\lambda$, locally uniformly also for complex $\lambda\ne0$ using the sharp conjugation defined in §2.

Indeed, rescaling the chord to $-1\le z\le1$ pulls the profile back to $v(s(1-z^2))$. Pairing on the chord against any $L^1$ function of $z$ gives a weak star test on the profile. Its density in $t$ is an $L^1$ dilation of a fixed integrable function by $s$, continuous in $L^1$ as $s$ varies away from zero. Thus the pulled-back coefficients converge weak star under joint convergence. Propagators are equicontinuous and bounded in the chord parameter by the evolution equation, also locally uniformly in spectral parameter. Every uniform subsequential limit solves the limiting integral equation by weak star convergence against fixed functions, so uniqueness proves continuity. The same argument and integration over $\tau$ apply to secants.

The family of midpoint derivative weights on this compact set has a uniform finite bound on the number of real zeros in $J$. Otherwise a locally uniformly convergent subsequence would have a limit identically zero by the isolated-zero theorem and the argument principle on small disks, contradicting §2. A vanishing positive channel average gives a zero somewhere in its own closed interval. With more disjoint channels than the zero bound, at least one midpoint average is nonzero for each profile and depth, with the maximum magnitude bounded away from zero for the fixed channels.

To avoid choosing $s_0$ after the channels, one can obtain a zero count uniform even as $s\downarrow0$. By (12) the midpoint weight equals $-h\lambda^3 M_3+h^2\lambda^2 c+O(\sqrt s)$ with $c$ real and uniformly bounded. This expansion holds on complex compact sets using the same ordered series and the holomorphic version of (10). Every sequence with $s\downarrow0$ has a subsequence converging to a function of that displayed form without the remainder, which cannot vanish identically by (3). The same zero-count argument applies.

### An explicit sufficient count for $h=1$

Let $\|V\|_\infty\le M$, $c=w_+w_-|\Delta w|$, and let $\beta>0$ be the smaller of the two gaps from an extreme $d_j$ to its nearest other listed eigenvalue. It suffices to take at least two channels and more than
$$
 \frac{2r_*+\log(4/c)}{\log 2},\qquad
 R=\frac{24(1+2M)^2}{\beta c},\qquad r_*=R+2\lambda_1 .
 \tag{16}
$$
This deliberately loose estimate is not a suggested detector design.

Rescale a chord to length one and use complex parameter $z=\lambda L$. The matter profile has size at most $2M$. For the uncentered amplitude at $z=iR$, factor out $e^{Rl/2}$ on any interval of rescaled length $l$. The resulting evolution is contractive since the added matter generator is skew-Hermitian. Its component off the highest eigendirection has norm bounded by $e^{-R\beta l}+2M/(R\beta)$ by variation of constants. In the highest component remove its diagonal matter phase. The deviation from its initial value is at most $2M$ times the integral of that complementary bound. Thus, for $1/2\le l\le1$,
$$
 \left|e^{-Rl/2}A(iR)-w_+e^{-i w_+\int V\,dr}\right|
 \le 2(1+2M)^2/(R\beta).
$$
For $A^\#(iR)$ the lowest state and opposite matter phase apply. The midpoint weight is the difference of two triple products divided by $i$, with the amplitude on each half and the sharp conjugate on the full line in the first product. The normalized leading terms have a common phase and difference of modulus $c$. Since all normalized factors have modulus at most one, the total error is at most six times the last bound, so $|W(iR)|\ge c e^R/2$. For general $z$ the same norm estimate gives $|W(z)|\le2e^{|\operatorname{Im}z|}$. Jensen's formula centered at $iR$ with outer radius $2r_*$ bounds the zero count on the inner radius $r_*$ by (16). The entire measured interval in $z$ lies inside. Dividing by $Lt$ at the midpoint changes no zeros.

### Abel inversion with strongly varying layers

Write $F(t)=\int_0^t g$ and $Z=\mathcal A g$. The beta integral gives $\mathcal A^2 g=\pi F$. For a kernel in (13) satisfying $|\partial_t K|\le b(s)$, subtract its diagonal value. Integrating by parts in $t$ gives
$$
 \begin{aligned}
 |D(s)-K(s,s)Z(s)|
 &\le \tfrac32 b(s)\,\mathcal A |F|(s)\\
 &\le \tfrac32 b(s)\int_0^s |Z(u)|\,du .
 \end{aligned}
 \tag{17}
$$
The boundary term vanishes since $F(0)=0$ and the kernel difference is $O(s-t)$. For the second line use $|F|\le\mathcal A|Z|/\pi$. No derivative with respect to the ray parameter $s$ is needed. Equations (14), (17) and Hardy's $L^2$ inequality for $s^{-1}\int_0^s |Z|$ give $\|D_j\|_2\le C\|Z\|_2$.

For a lower estimate, (15) supplies $|K_*(s,s)|\ge1/2$ on $0<s\le s_0$ for some fixed $s_0>0$. Wherever on $[s_0,1]$ the maximum of the secant diagonals is bounded below by a positive constant, (14) suffices. Thus on any initial interval where these tests hold,
$$
 |Z(s)|\le C\sum_j|D_j(s)|+C s^{-1/2}\int_0^s |Z| .
 \tag{18}
$$
Gronwall applied to the integral gives $\int_0^s |Z|\le C'\sum_j\int_0^s |D_j|$, since $s^{-1/2}$ is integrable. Inserting this in (18) gives $\|Z\|_2\le C''\sum_j\|D_j\|_2$ there by Cauchy–Schwarz.

First suppose the data agree. This proves $Z=0$ and hence $g=0$ up to $s_0$. At the supremum of the depths of agreement, the secant on that chord equals a single-profile derivative, since the two profiles agree almost everywhere along it. The midpoint test above gives a nonzero channel diagonal. By continuity it remains bounded away from zero on a neighborhood. Reapplying (17)–(18) starting there, with all earlier contributions zero, extends equality unless the supremum is one.

Finally if no uniform lower estimate held, take a sequence with $\sum_j\|D_j\|_2=o(\|Z\|_2)$ and $\|Z\|_2>0$. Since $Z$ is uniformly bounded, the data differences tend to zero. Pass to weak star limits of both profiles. By continuity on every interval away from zero the limits have the same data, hence are equal. On $[s_0,1]$ the secant diagonals therefore converge uniformly to the corresponding derivative diagonals, whose maximum absolute value is uniformly positive. Equation (18) now gives a contradiction on the whole interval. This proves $\sum_j\|D_j\|_2\asymp\|Z\|_2$.

The latter is a constant times the line $L^2$ norm of $X(t(V-U))$. The second identity in (9) is equivalent to the $H^{-1/2}$ norm for inputs supported on a fixed compact set. Indeed the homogeneous norm dominates the inhomogeneous one, and the integrable low-frequency weight is harmless in the reverse direction because the Fourier transform at bounded frequencies pairs the input with a smoothly cut off plane wave of bounded $H^{1/2}$ norm. This proves the radial part of Theorem 2.

## 4. General three-dimensional fields

For a nonradial potential we use the whole family of lines. The key point is that the endpoint zeros can be divided out **before** estimating the ray transform. We give the functional estimates because simple pointwise uniqueness at each energy does not yield a uniform inverse on an infinite-dimensional class.

### The divided weight is smooth

At $x$ consider endpoints $x-a\theta,x+b\theta$ with independent signed $a,b$. Use the insertion (10) at $x$. For a smooth potential extended across the boundary this is a smooth function of $(x,\theta,a,b)$. It vanishes on $a=0$ and $b=0$ because one factor is one and the other two are conjugates. It vanishes also on $a+b=0$ by inverse propagation. Successive smooth divisions give a factor $ab(a+b)$. After each division the other vanishing identities hold by continuity from the dense part of each remaining hyperplane. Each division costs at most one derivative, by the integral formula for a divided difference.

Set $a=l/2+x\cdot\theta$, $b=l/2-x\cdot\theta$. Changing $l$ to $-l$ swaps the endpoints, conjugating the product and negating its imaginary part. The quotient is therefore even in $l$. Substituting
$$
 l^2=4(1-|x|^2+(x\cdot\theta)^2)
$$
gives a regular weight $B_V(x,\theta,\lambda)=W_V/(Lt)$ on the closed ball. An even $C^{2k}$ function of $l$ is $C^k$ in $l^2\ge0$ up to zero, including joint regularity with other parameters. For example, each application of $(2l)^{-1}\partial_l$ to an even function can be written as half the average of its second derivative along the segment from zero to $l$. By Sobolev compact embedding, any sequence from the $H^{24}$ class has a subsequence converging in $C^{22}$. Using a bounded smoothness-preserving extension from the ball, differentiating the ordered series on bounded segments, and using the preceding divisions gives continuity of $B_V$ in $C^8$ from this topology. All these estimates are uniform on compact sets of complex $\lambda$ away from zero by holomorphic extension. The same holds for secant averages.

At a boundary point and tangent direction, (11) or the cubic Taylor term of the product gives
$$
 B_V(x,\theta,\lambda)
   =-h\lambda^2\big(\lambda M_3-h V(x)M_2\big) .
 \tag{19}
$$
Indeed at degree three the profile can be frozen at $x$. This expression is not identically zero on $J$ by (3). In the interior the first property following (10) gives the same nonvanishing conclusion. Thus for every $x\in\overline\Omega$ and unit $\xi$,
$$
 \int_{\theta\cdot\xi=0}\int_J
 |B_V(x,\theta,\lambda)|^2\,d\lambda\,d\theta>0 .
 \tag{20}
$$
At the boundary there is at least one direction on this circle tangent to the sphere, and continuity gives an arc of positive integral. Compactness makes the lower bound uniform for each fixed $V$. Use a $C^8$ extension of the weight to a small open neighborhood of the closed ball where (20) still holds. A fixed linear extension operator suffices. The choice outside the physical ball will have no effect on supported inputs.

### Estimates for weighted lines

For a weight $B$ let $T_B f$ integrate $B(x,\theta,\lambda) f(x)$ along lines, with $L^2$ output in $(\theta,y,\lambda)$, $\lambda\in J$. For this subsection use full Euclidean lines, with input supported on a fixed compact set. We write $\|f\|_q$ for the $H^q(\mathbb R^3)$ norm. With smooth cutoffs on the weights in the spatial variable,
$$
 \|T_B f\|_{L^2}\le C\|B\|_{C^6}\|f\|_{-1/2}.
 \tag{21}
$$
Indeed Fourier inversion in $x$ writes the transform as a superposition of ordinary line integrals of $e^{ik\cdot x}f$, with multipliers bounded by $C\|B\|_{C^6}(1+|k|)^{-6}$. Use (9) and compact support as at the end of §3. The input modulation costs at most $C(1+|k|)^{1/2}$ in the inhomogeneous norm. The integral in $k$ converges. This estimate works uniformly for complex parameters on bounded compact subsets as well.

If (20) holds uniformly on the compact set and its neighborhood, then
$$
 \|f\|_{-1/2}
 \le C(\|T_B f\|_{L^2}+\|f\|_{-1}).
 \tag{22}
$$
First restrict the input to a ball centered at $x_0$ of radius $r$ small. With weight frozen at $x_0$, the Fourier slice calculation in (9) inserts into the integrand a positive constant times (20) at $\xi/|\xi|$. This controls the homogeneous half-negative norm from below. Scale the ball to unit size. Both the line norm and the homogeneous input norm have the same scaling, with factor $r^2$ on returning from the unit ball. On that ball the residual weight $B(x_0+r x,\theta,\lambda)-B(x_0,\theta,\lambda)$ has $C^6$ **spatial** norm $O(r)$, the only derivatives used in (21). Its contribution absorbs for sufficiently small $r$. This proves a local lower bound without the last term of (22).

Take finitely many real cutoffs $\eta_i$ in these balls with $\sum\eta_i^2=1$ on a neighborhood of the support. Multiplication by each is bounded on $H^{-1/2}$, so the sum of localized squared input norms controls the global one. We show that
$$
 \left|\sum_i\|T_B(\eta_i f)\|_{L^2}^2-\|T_B f\|_{L^2}^2\right|
 \le C\|f\|_{-1}^2 .
$$
The kernel of the difference of quadratic forms, on this neighborhood, is a sum over the two directions $\theta=\pm(x-x')/|x-x'|$ of
$$
 \frac{-\sum_i(\eta_i(x)-\eta_i(x'))^2}{2|x-x'|^2}
 \int_J \overline{B(x,\theta,\lambda)}B(x',\theta,\lambda)\,d\lambda .
$$
This follows by changing variables from direction and signed line separation to $x'-x$ in the squared line integral. Include cutoffs in both spatial variables, equal to one near the support. Through one derivative in each variable, the kernel and these weak derivatives are bounded by $C(1+|x-x'|^{-2})$ on a fixed compact set. Indeed the cutoff difference vanishes quadratically, direction derivatives cost inverse powers of distance and removing a tube of radius $\eta$ about the diagonal in the integration by parts produces errors tending to zero by its $O(\eta^2)$ transverse surface area. All these kernels are $L^2$ bounded by the Schur test. Write $f=f_0+\sum_i\partial_i f_i$ with $L^2$ norms controlled by $\|f\|_{-1}$, for instance by applying $1-\Delta$ to $(1-\Delta)^{-1}f$. This proves the displayed estimate and hence (22). Arguments with smooth inputs extend by approximation, taking a slightly larger compact support where necessary.

### No distributional kernel

Apply (22) to $B=B_V$. If $T_B f=0$ and $f\in H^{-1/2}$ is supported in the closed ball, then $f\in H^{3/2}$. Here is a difference-quotient proof. Write $D_a$ for a coordinate difference quotient and $\tau_a$ for translation in that coordinate. Translating input and weight together translates the line data in the projected coordinate. Thus differentiating the identity with both translated once gives
$$
 \|T_B D_a f\|_{L^2}\le C\|f\|_{-1/2}
$$
from the term with weight $D_a B$ acting on $\tau_a f$. The constant is independent of small $a$ by (21). Use (22) and
$$
 \|D_a f\|_{-1}
 \le\|D_a f\|_{-1/2}^{1/2}\|D_a f\|_{-3/2}^{1/2},
 \qquad \|D_a f\|_{-3/2}\le C\|f\|_{-1/2} .
$$
Absorption gives bounded first difference quotients in $H^{-1/2}$ and hence $f\in H^{1/2}$. Repeat with second differences. The extra terms have weights involving first and second differences of $B$ acting on translated first differences of $f$ or on translates of $f$ itself. Bound them by (21), using eight derivatives in total at most. Now $\|D_a^2 f\|_{-3/2}\le C\|f\|_{1/2}$, so the same argument gives $H^{3/2}$ by Fourier transformation and Fatou's lemma in each coordinate.

A supported $H^1$ function restricts to $H_0^1(\Omega)$, so $f/t\in L^2(\Omega)$ by the boundary Hardy inequality. On physical lines $L T_B f$ is the derivative data in (10) for perturbation $f/t$. The second property after (10) gives $f=0$. Finally the compact embedding into $H^{-1}$ for inputs supported on a fixed compact set removes the last term of (22). Otherwise a sequence normalized in $H^{-1/2}$ with vanishing output would have a subsequence Cauchy in $H^{-1}$ and hence by (22) Cauchy in $H^{-1/2}$, giving a nonzero kernel element.

### From the derivative to arbitrary fixed energy bins

Let $\mathcal Y$ be $L^2$ of the oriented lines through the ball and define the normalized secant for $V\ne U$ by
$$
 F(\lambda)=\frac{p_V(\lambda)-p_U(\lambda)}
 {L\|t(V-U)\|_{-1/2}}\in\mathcal Y .
$$
The secant weight identity and (21) bound these holomorphic functions locally uniformly off zero. They have a uniform positive lower bound on $\|F\|_{L^2(J;\mathcal Y)}$. Indeed if this failed take a sequence with both profiles converging in $C^{22}$, using compactness. The denominators' input norms stay bounded, so by Theorem 1 their limits must be identical. The secant weights then converge in $C^6$ to the derivative weight at the common limit. Estimate (21) contradicts the derivative lower bound just proved.

For each secant choose a real unit vector in $\mathcal Y$ whose pairing $g$ with $F$ has magnitude at least a fixed $c>0$ at some point of $J$. This is possible by the last lower bound and reality on the band. The scalar functions $g$ have compact closure for locally uniform holomorphic convergence by Montel's theorem, and every limit retains $\max_J|g|\ge c$. As in §3 there is a finite upper bound on their real zero counts on $J$, including all limits. Take more channels than this bound. For any fixed such choice, the maximum absolute channel average of $g$ has a positive uniform lower bound by compactness. Otherwise a limit has a zero in every disjoint interval. The same lower bound holds for the maximum norm of the channel averages of $F$. Together with (21) this proves (5) and finishes Theorem 2.

## 5. The cost of recovering a surface layer

We prove both bounds in Theorem 3. The endpoint loss $t$ and the angular weighting are distinct effects. In particular, weighting the data by $1/L$ does not remove the whole penalty from the surface.

### Upper estimate

Put $f=V-U$ and $F=\|f\|_{L^2(\Omega)}>0$. Choose a small length $a$ by $a^m=c_0 F$, where $c_0>0$ is a fixed sufficiently small constant. The norm budgets make $a$ uniformly small. First we prove
$$
 \|t f\|_{-1/2}\ge c a^{3/2} F .
 \tag{23}
$$

For the Sobolev classes at least a fixed fraction of the squared $L^2$ mass lies on $t\ge a$. To see this, use the inward coordinate $d=1-|x|$ at fixed direction. On $0<d<a$ express the value of $f$ as a linear combination of the values at $d+2ja$, $1\le j\le m$, and its order-$m$ difference with step $2a$. The difference has $L^2$ norm at most $C a^m$ by writing it as the integral of the $m$th derivative on a product of $m$ intervals of length $2a$. All radial volume factors in this strip and its translates are comparable to one, since $(2m+1)a<1/2$. The shifted values lie on $t\ge a$. Thus
$$
 F\le C\|f\|_{L^2(t\ge a)}+C a^m,
$$
giving the assertion by choice of $c_0$. Also $\|\nabla f\|_2\le C F^{1-1/m}\le C' F/a$ by Sobolev interpolation on the ball.

For the radial bounded variation class, $m=1/2$. The $L^\infty$ bound alone makes the mass on $t<a$ small compared with $F^2$, since $a=c_0^2 F^2$. Extend $f$ by zero. Its total variation in three dimensions is uniformly bounded since radial variation is integrated with weight $4\pi r^2$ and the outer jump is bounded. Mollifying on scale $a$ gives $f_a$ with
$$
 \|f_a-f\|_2\le C\sqrt a,\qquad
 \|f_a\|_2\le F,\qquad \|\nabla f_a\|_2\le C F/a .
$$
For the first estimate use the translation bound in $L^1$ by total variation times translation length and the $L^\infty$ bound. For the Sobolev classes simply let $f_a=f$ inside the ball.

Take a smooth cutoff $0\le\chi\le1$ equal to one on $t\ge a$ and zero on $t\le a/2$, with gradient $O(1/a)$. Then $\int_\Omega\chi f f_a\ge c F^2$ by the preceding bounds for small enough $c_0$. Test $tf$ against $\chi f_a/t$, extended by zero. Its $L^2$ and $H^1$ norms are bounded by $C F/a$ and $C F/a^2$, so its $H^{1/2}$ norm is at most $C F/a^{3/2}$. This proves (23).

By (5), $d_1\ge c a^{3/2} F$. Rays with $L\le\eta\sqrt a$ for sufficiently small fixed $\eta>0$ can be omitted at a constant cost. In fact, for each channel the bounded divided weight and Cauchy–Schwarz give
$$
 \frac{|P_j(V)-P_j(U)|^2}{L^2}\le C L\int_{\rm chord} t^2 |f|^2\,dr.
$$
On the short rays $t\le\eta^2 a/4$. At a point on such rays, $|x|\ge1/2$ and $|x\cdot\theta|\le\eta\sqrt a/2$, so their directions have surface measure at most $C\eta\sqrt a$. Integrating first in space via $dy\,dr=dx$, their total contribution to $d_1^2$ is at most $C\eta^6 a^3F^2$. On the remaining rays multiply the squared normalized data by $L^{2-2\gamma}$. Consequently
$$
 d_\gamma\ge c\,a^{(1-\gamma)/2}a^{3/2} F
            =c\,a^{2-\gamma/2} F.
 \tag{24}
$$
Eliminating $a$ gives the upper estimate in (6).

### Matching profiles

Choose a nonzero smooth function $b$ supported inside $(1,2)$ with $\int u b(u)\,du=0$. For small $a>0$, take two radial profiles with difference
$$
 f(x)=c_1 a^{m-1/2} b(t(x)/a)
 \tag{25}
$$
on a small positive constant background. With $c_1>0$ sufficiently small both are nonnegative and meet the budgets. Each derivative of order $j\le m$ in the Sobolev cases has $L^2$ norm $O(a^{m-j})$ for the perturbation, and for $m=1/2$ the radial variation is bounded. The $L^2$ distance has order $a^m$.

For any single $\lambda\in J$ use (13) with a singleton channel. The normalized difference $D(s)$ is zero on $s<a$ and bounded by $C a^{m+1}$ for $a\le s\le4a$ by (14) and integration of the Abel kernel. For $s>4a$, subtract $K(s,0)/\sqrt s$ from $K(s,t)/\sqrt{s-t}$ in (13). Its contribution vanishes by the moment condition on $b$. The remaining factor is bounded in magnitude by $C t s^{-3/2}$ by (14), so
$$
 |D(s)|\le C a^{m+5/2}s^{-3/2} .
$$
Thus $\int_0^1 s^{1-\gamma}|D(s)|^2\,ds\le C a^{2m+4-\gamma}$, uniformly in energy. This proves the lower estimate by choosing $a$ proportional to $\delta^{1/(m+2-\gamma/2)}$. In particular the hard instances can be close to a constant medium. This finishes Theorem 3.

## 6. Scope and checks

Only the ideal coherent model (1) is being inverted. An atmospheric detector sees a mixture of source flavors and energies, backgrounds, cross sections and angular errors. Some of these effects can mix the very measurements distinguished here. Neither averaging on disjoint energy intervals nor the error norm (4) models angular smearing. We do not infer practical resolution from the exponents alone. The constants can deteriorate with mixing, the potential budget and spectral coverage. Our theorem gives no uniqueness guarantee for a prescribed small number of energies. The bounded radial result allows arbitrarily many discontinuities. The corresponding finite-channel theorem for a general rough three-dimensional Earth remains open in this analysis.

### Reproduction

Run `python3 check.py` with the standard library. The first test propagates two-state amplitudes analytically through constant layers at $\lambda=1.5$, $h=1$, $w_-=0.8$ and $w_+=0.2$. Compare a constant $V=0.5$ to the same background with additions $0.125$ on $a<t<2a$ and $-0.075$ on $2a<t<3a$. Their first moment in $t$ cancels. This is a bounded-variation counterpart of (25). The two-by-two exponentials use the traceless Pauli representation. Integrate in $s$ with the change $s=s_{\rm left}+(s_{\rm right}-s_{\rm left})x^2$ separately over the layer transitions and successive dyadic ranges. For the table omit the common factor $4\pi^2$ in the **squared** data norms only.

| Shell scale $a$ | Field $L^2$ distance | $d_0/(2\pi)$ | $d_{1/2}/(2\pi)$ | $d_1/(2\pi)$ |
|---:|---:|---:|---:|---:|
| $2^{-4}$ | 0.08871 | $1.111\cdot10^{-4}$ | $1.293\cdot10^{-4}$ | $1.524\cdot10^{-4}$ |
| $2^{-9}$ | 0.01613 | $2.034\cdot10^{-8}$ | $5.608\cdot10^{-8}$ | $1.567\cdot10^{-7}$ |
| $2^{-14}$ | 0.002855 | $3.517\cdot10^{-12}$ | $2.306\cdot10^{-11}$ | $1.533\cdot10^{-10}$ |

The last halving gives observed powers $0.5000$, $2.4999$, $2.2499$ and $1.9999$. The largest relative change in the computed distances between 20 and 36 Gauss nodes per range was below $3\cdot10^{-8}$ on this run. A single energy illustrates the obstruction. It does not by itself meet the hypotheses for our recovery guarantee.

A separate three-state computation uses matrix exponentials by a power series, comparing (10) with direct insertion of a phase plate on 96 nonsymmetric paths, including both choices of $h$. The largest absolute difference with a centered finite difference was below $2\cdot10^{-10}$. It also checks reversal and the cubic coefficient after two-energy cancellation on a shrinking discontinuous path. These are numerical stress tests without rigorous rounding bounds.

`formal/Chords.lean` checks eight component lemmas concerning integer differences, the unique extreme assignment and coefficient, two-state skewness, cubic factorization, ordered-channel cancellation and a localization identity. It does not verify the analytic estimates or the tomography theorems.

### Primary sources

* [Ilmavirta, Coherent Quantum Tomography](https://doi.org/10.1137/15M1026821), Problem 2.1 and §3.1 for the question, Theorem 5.4 for the ideal-data case.
* [Paternain, Salo, Uhlmann and Zhou, The geodesic X-ray transform with matrix weights](https://arxiv.org/abs/1605.07894), §8.1 for the distinction between full evolution and probabilities. See also [Ilmavirta and Railo](https://arxiv.org/abs/1901.03525), Theorem 1.1, for linear weighted recovery of piecewise constant fields.
* [Akhmedov, Tórtola and Valle](https://arxiv.org/abs/hep-ph/0502154), §7 on flavor and mass inputs. [Zhuridov and Porwol](https://arxiv.org/abs/2607.09591), Eqs. (7), (14) and (18) for the forward comparison. The detector and one-line sources are linked in §1.
