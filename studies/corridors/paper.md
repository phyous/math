## Abstract

Dettmann proposed that the error in a small-obstacle law for long free flights in a periodic Lorentz gas might detect the Riemann hypothesis. We prove the equivalence for the four-dimensional cubic gas, even on a prescribed discrete sequence of diameters. In dimensions two and three we prove it only for a one-parameter family of rectangular lattices, and only outside a countable set of aspect ratios that we do not identify, so the physically interesting square and cubic cells stay undecided. The proposed error is impossible for every cubic gas in dimension seven and above, regardless of the zeta zeros. The obstruction comes from the intervals between successive openings of corridors. For the eight-dimensional cubic gas we bound the unsmoothed error to within one logarithm of the optimal power and restore an exact Riemann-hypothesis criterion by averaging over two independent log-uniform changes of diameter. The averaging ranges may be arbitrarily narrow and fixed. The unaveraged cubic question in dimensions five and six stays open. The order of limits matters. We take the long-time limit at each fixed diameter and shrink the diameter only afterwards, so none of this bounds the error in a joint limit. Nothing here proves the Riemann hypothesis. A direct billiard precedent is Bunimovich and Dettmann's [Escape from a circle and Riemann hypotheses, §§7–8](https://arxiv.org/abs/math/0603373). For circular billiards they already relate a small-hole escape estimate to the Riemann hypothesis using a Mellin transform. The question here concerns a periodic array of shrinking obstacles. The dimension-dependent obstruction comes from the spacing of possible corridor widths. An equivalence of the same shape, for a Riesz mean of a different arithmetic function and likewise stated only for at least two smoothings, is due to Inaba and Inoue (16 May 2017).

## The free-flight question

Place one spherical obstacle of diameter $u$ at each point of a lattice of covolume one in dimension $d\ge2$. A particle starts uniformly in the unblocked part of a cell with a uniform direction and unit speed. Denote by $F_u(t)$ the probability it travels for time $t$ before hitting an obstacle. We first take $t\to\infty$ at each fixed, sufficiently small $u$, then let $u$ decrease. The laws below concern this order of limits.

Let $S_j$ be the surface area of the unit $j$-sphere, $V_d$ the volume of the $d$-ball, and $G_d=S_{d-2}/(2S_{d-1})$. Write $\Lambda$ for the **dual** lattice. For its primitive vectors, counting both signs, define

$$
A_\Lambda(u)=\sum_{v\ \mathrm{primitive}}
\frac{(1-u|v|)_+^2}{|v|},
\qquad
K_d=\frac{2 S_{d-1}}{d(d^2-1)\zeta(d)}.
$$

Two consecutive layers normal to $v$ have spacing $1/|v|$, so the free slab has width $(1/|v|-u)_+$. The principal-horizon formula of Dettmann [equation (27)](https://arxiv.org/abs/1103.1225v2), with the long-time asymptotic justified by Nándori, Szász and Varjú [Theorem 1](https://arxiv.org/abs/1210.2231v3), gives

$$
\lim_{t\to\infty}tF_u(t)
=\frac{G_d}{1-V_d(u/2)^d}\,A_\Lambda(u).
$$

For small enough diameters there are open principal horizons. In the formula for one such horizon, position contributes a fraction of width times $|v|$ and the admissible perpendicular velocity interval has width equal to the slab width divided by $t$. The density of this velocity component at zero is $S_{d-2}/S_{d-1}$. Identifying the two signs supplies the factor $1/2$.

Dettmann's equation (31) and its discussion suggest the estimate

$$
A_\Lambda(u)= K_d u^{1-d}+O_{\epsilon,\Lambda}(u^{1/2-\epsilon})
\quad\text{for every }\epsilon>0. \tag{1}
$$

The omitted free-volume correction to the leading term is only $O(u)$. Thus (1) is exactly the same error test for the physical tail after multiplying the leading term by $G_d$. We ask when (1) is equivalent to the ordinary Riemann hypothesis (RH).

## Results

1. For $\Lambda=\mathbb Z^4$, (1) holds if and only if RH holds. It suffices to require (1) at $u=m^{-1/2}$ for positive integers $m\to\infty$. The error cannot be $o(u^{1/2})$ even on this sequence.
2. In dimensions two and three, for dual lattices $\Lambda_T=\mathrm{diag}(T^{-(d-1)},T,\ldots,T)\mathbb Z^d$ with $T>0$, (1) is equivalent to RH except possibly at countably many values of $T$. Requiring (1) for all $T=1+1/j$, $j=1,2,\ldots$, gives an equivalence with no exception. The upper bound under RH holds for every fixed lattice in dimensions two through four. We do not identify the exceptional values of $T$, and the square and cubic cells are the single value $T=1$, so this says nothing about them. Dettmann's equation (31) is stated for the cubic lattice. For that lattice we settle dimension four and refute dimensions seven and above, and the remaining dimensions two, three, five and six are open.
3. For $\Lambda=\mathbb Z^d$ with $d\ge7$, (1) is false. On each successive shell interval, the largest absolute error is at least a constant times $u^{7-d}$. In dimension eight the error is $O(u^{-1}\log(2/u))$ unconditionally.
4. For $h>0$ let $\mathcal M_h f(u)=h^{-1}\int_0^h f(ue^v)\,dv$. For $\Lambda=\mathbb Z^8$ we have the equivalence
$$
\mathrm{RH}\quad\Longleftrightarrow\quad
\mathcal M_h^2 A_\Lambda(u)=
K_8\left(\frac{1-e^{-7h}}{7h}\right)^2 u^{-7}
+O_{\epsilon,h}(u^{1/2-\epsilon})\quad(\forall\epsilon>0).
\tag{2}
$$
The two logarithmic changes are averaged across ensembles of fixed obstacles. Obstacles do not fluctuate during an individual flight.

Equivalences of this shape, and the device of repairing one by smoothing, have a precedent in analytic number theory. Inaba and Inoue, [Riesz means of the Dedekind function II](https://arxiv.org/abs/1705.05594) (16 May 2017), Corollary 1.1, prove that RH holds if and only if the error in the $k$-th Riesz mean of $n/\psi(n)$ is $O(x^{-1/2+\epsilon})$ for **some** integer $k\ge2$. Their Dirichlet series also carries a reciprocal zeta factor, and their criterion is likewise stated only for at least two smoothings. The arithmetic function is different and there is no Epstein factor, so their result does not address the free-flight question. It is an earlier example of the approach in result 4.

## Why the raw estimate fails

For a cubic lattice the squared lengths are integers. On $[a,b]=[(m+1)^{-1/2},m^{-1/2}]$ the same terms contribute to the sum, allowing vanishing endpoint terms. Hence $A_\Lambda$ is quadratic there. With $h_m=(b-a)/3$ its third forward difference is zero. The third derivative of $u^{1-d}$ equals $-d(d^2-1)u^{-d-2}$. Integrating it over three increments of length $h_m$ yields

$$
\max_{0\le j\le3}
|A_\Lambda(a+jh_m)-K_d(a+jh_m)^{1-d}|
\ge \frac{K_d d(d^2-1)}8 h_m^3 b^{-d-2}.
$$

The factor eight is the sum of absolute coefficients in the third difference. Since $h_m\sim m^{-3/2}/6$, the right side is asymptotic to

$$\frac{K_d d(d^2-1)}{1728} m^{(d-7)/2}.$$

At seven dimensions the absolute error is already bounded away from zero along a sequence of shrinking diameters. The argument uses no hypothesis on zeta zeros. It leaves the leading asymptotic intact.

For the opposite comparison in dimension four, the second derivatives of both the quadratic and the leading term are $O(b^{-5})$ in a shell interval. For the quadratic use $2\sum_{|v|\le 1/b}|v|=O(b^{-5})$. Linear interpolation between the two ends adds $O(b^{-5}(b-a)^2)=O(b)$. Therefore (1) on the stated discrete sequence implies (1) everywhere, and the same implication holds for a little-oh error of order $u^{1/2}$.

## An almost matching eight-dimensional upper bound

Set $R=1/u$ and first include **all** nonzero lattice vectors, obtaining $B_8(R)$. Jacobi's eight-square formula in Dirichlet series form is

$$
Z_8(s)=\sum_{v\in\mathbb Z^8\setminus\{0\}}|v|^{-s}
=16(1-2^{1-s/2}+2^{4-s})\zeta(s/2)\zeta(s/2-3).
$$

The factor 16 counts both signs. Expand the two zeta series to get

$$
\begin{aligned}
B_8(R)&=16\big(\mathcal H(R)-\sqrt2\,\mathcal H(R/\sqrt2)+8\mathcal H(R/2)\big),\\
\mathcal H(R)&=\sum_{a\le R^2}a^{-1/2} H(R^2/a),\\
H(y)&=\sum_{b\le y} b^{5/2}(1-\sqrt{b/y})^2 .
\end{aligned}
$$

For $y\ge1$, $H(y)=y^{7/2}/126+O(y^{1/2})$. Indeed $f(t)=t^{5/2}(1-\sqrt t)^2$ on $[0,1]$ extended by zero has integral $1/126$, continuous first derivative and second derivative of bounded variation. The Fourier transform is $O((1+|\xi|)^{-3})$ by integration against the finite third derivative measure. Poisson summation for $y^{5/2} f(t/y)$ gives the estimate, with absolute convergence.

Consequently $\mathcal H(R)=R^7\zeta(4)/126+O(R\log(2R))$ for $R\ge1$, using $\sum_{a\le R^2}1/a=O(\log(2R))$ and extending the leading sum to infinity. Combining the three scales yields $B_8(R)=\pi^4 R^7/756+O(R\log(2R))$. Primitive vectors are selected by

$$ A_{\mathbb Z^8}(1/R)=\sum_{k\le R}\frac{\mu(k)}k B_8(R/k) .$$

The leading coefficient is $\pi^4/(756\zeta(8))=K_8$ and the summed error remains $O(R\log(2R))$. The preceding shell obstruction gives $\Omega(R)$ in absolute value along a sequence.

## Mellin transform and the implication from RH

Define $Z_\Lambda(s)=\sum_{v\in\Lambda\setminus\{0\}}|v|^{-s}$ for $\Re s>d$. Integrating the quadratic kernel and grouping multiples gives

$$
\int_0^\infty A_\Lambda(u) u^{s-2}\,du
=\frac{2 Z_\Lambda(s)}{(s-1)s(s+1)\zeta(s)} . \tag{3}
$$

This is Dettmann's equation (29) in the diameter variable and a shifted spectral coordinate. Averaging once multiplies (3) by

$$
J_h(s)=\frac{e^{h(1-s)}-1}{h(1-s)} .
$$

It has a removable singularity at one, decays as $O_h(1/|\Im s|)$ in any fixed vertical strip and is nonzero for $1/2\le\Re s<1$.

Here are the analytic bounds used to move the line in (3). With $\Lambda$ of covolume one, the ordinary theta transformation by Poisson summation gives

$$
\pi^{-s/2}\Gamma(s/2) Z_\Lambda(s)
=\pi^{-(d-s)/2}\Gamma((d-s)/2) Z_{\Lambda^*}(d-s).
$$

The only pole of $Z_\Lambda$ is at $d$ with residue $S_{d-1}$. Indeed splitting the theta integral at one gives the rational terms $2/(s-d)-2/s$ and two entire integrals of the theta functions minus one over $[1,\infty)$ with exponents $s/2-1$ and $(d-s)/2-1$. This also gives at most exponential growth in fixed strips after dividing by the gamma factor. Absolute convergence to the right of $d$ and Stirling's formula at $-\eta$ then imply, by the strip convexity principle with the pole removed,

$$
Z_\Lambda(\sigma+it)\ll_{\eta,\Lambda}(1+|t|)^{(d-\sigma)/2+\eta}
\quad(0\le\sigma\le d,\ |t|\ge1).
$$

Under RH, $1/\zeta(\sigma+it)=O_{\delta,\eta}((1+|t|)^\eta)$ for $\sigma\ge1/2+\delta$ and arbitrary $\eta>0$. To recall the argument, use the analytic logarithm centered at $2+it$ for $|t|$ large, normalized by the absolutely convergent series. On a disk of radius $3/2-\delta/4$ its real part is bounded above by $O_\delta(\log |t|)$ from polynomial growth. Borel–Carathéodory bounds its modulus at radius $3/2-\delta/2$ by the same order. Hadamard's three-circles theorem between a fixed radius $1/2$ and this larger one gives $O_\delta((\log |t|)^\alpha)$ for some $\alpha<1$ at radius $3/2-\delta$, taking $0<\delta<1/2$. Farther right the series suffices.

Invert (3) with zero or $k$ averages, moving from $\sigma>d$ to $\sigma=1/2+\delta$. The factor $\zeta(s)^{-1}$ cancels the apparent pole at one. On the new line the power bound for the integrand apart from $u^{1-s}$ is

$$ (1+|t|)^{(d-1/2-\delta)/2-3-k+2\eta}.$$

For $d\le4,k=0$ or $d=8,k=2$ this is absolutely integrable for small enough $\eta$. Horizontal segments vanish by the same strip estimates. The pole at $s=d$ contributes exactly $K_d J_h(d)^k u^{1-d}$. This proves the required estimates under RH. In fact the implication holds for any lattice in any dimension with $k\ge\max(0,\lfloor(d-3)/2\rfloor)$.

## The converse and possible cancellations

A bound of the stated order analytically continues (3), with the corresponding averaging factor, to $\Re s>1/2$ except at the leading pole. To see this, subtract the leading power on $0<u<1$ and integrate the remainder. Large diameters give finite support. Any zeta zero $\rho$ strictly to the right of the critical line must therefore satisfy $Z_\Lambda(\rho)=0$.

For $\mathbb Z^4$ the four-square identity gives

$$ Z_4(s)=8(1-2^{2-s})\zeta(s/2)\zeta(s/2-1). $$

Use this and the eight-square identity above. In $1/2<\Re s<1$ the elementary factors are nonzero. For dimension eight the roots of $1-2z+16z^2$ have modulus $1/4$, while $z=2^{-s/2}$ has larger modulus. The shifted zeta factors with negative real part are also nonzero here, by the zeta functional equation.

If RH fails, choose a right-of-line zeta zero $\rho$ of smallest positive height. Cancellation in either dimension would then require $\zeta(\rho/2)=0$. By the functional equation and conjugation, $1-\bar\rho/2$ would be a right-of-line zero at half the height. This is impossible. This proves both equivalences.

The same argument gives sharpness at the boundary. An $o(u^{1/2})$ error would first imply RH. Under RH the factor $\zeta(\rho/2)$ cannot vanish for a nontrivial critical-line zero $\rho$, so (3) has a pole there. But multiplying the subtracted Mellin integral at $s=\rho+a$ by $a>0$ and sending $a$ to zero gives zero by the little-oh bound, contradicting a pole of any positive order.

### Two and three dimensions

For a fixed right-of-line zero $\rho$, $Z_{\Lambda_T}(\rho)$ is real analytic in $T>0$ by the split theta integrals, locally uniformly convergent even for sufficiently small complex neighborhoods. It is not identically zero. To verify this, separate the first lattice coordinate, then Poisson sum that coordinate for every nonzero transverse vector. For fixed $s=\rho$ this gives as $T\to\infty$

$$
Z_{\Lambda_T}(s)=
2T^{(d-1)s}\zeta(s)
+\sqrt\pi\,T^{d-s}
\frac{\Gamma((s-1)/2)}{\Gamma(s/2)} Z_{\mathbb Z^{d-1}}(s-1)
+O_s(T^{C_s}e^{-2\pi T^d}).
$$

Indeed the nonzero transverse lengths are $T|m|$. The zero Poisson frequency integrates $(a^2+T^2|m|^2)^{-s/2}$ with density $T^{d-1}$, giving the second term. The other Fourier frequencies give modified Bessel functions $K_{(s-1)/2}(2\pi |j|\,|m| T^d)$ times powers. This follows by writing the power as a gamma integral, transforming the Gaussian and using the integral for $K$. Their exponential convergence continues the remainder from $\Re s>d$ and gives the stated estimate.

At $\rho$ the first term vanishes. The second is nonzero since by reflection the transverse zeta value is a nonzero multiple of $Z_{\mathbb Z^{d-1}}(d-\rho)$. For these transverse dimensions the series are
$$
 Z_{\mathbb Z}(w)=2\zeta(w),\qquad
 Z_{\mathbb Z^2}(w)=4\zeta(w/2)L(w/2,\chi_{-4}).
$$
Their Euler products are nonzero at $\Re w>d-1$ in their respective dimensions. Hence the exceptional parameters for that zero are isolated. Taking the union over zeros gives at most a countable set. Requiring (1) on any sequence accumulating inside the positive parameter axis would force the analytic numerator to vanish identically if RH failed. We do not rule out a hidden cancellation for one particular square or cubic three-dimensional cell.

## Numerical and formal checks

The supplied program builds exact shell counts by integer convolution, removes common divisors by triangular subtraction and compares small shells against direct coordinate enumeration. It verifies both square-sum identities through squared length 4,096. At $m=4095$ the maximum of the four sampled absolute errors divided by $m^{(d-7)/2}$ is about 0.783 for $d=7$ and 0.223 for $d=8$. The corresponding analytic lower bounds are 0.03794 and 0.03741. With $h=\log 2$ and $u=1/64$ in dimension eight the twice-averaged absolute error in (2) is about 0.125. The numerical values illustrate scales only. A second calculation reconstructs $K_d$ from the sphere area recurrence, the radial integral and Euler's series for $\zeta(d)$. It uses Machin's formula for $\pi$. We check two-sided intervals for the displayed shell values and averaged errors, and separately recompute the normalized obstruction after rationalizing the shell gap. The tests do not verify any assertion about zeros.

Lean verifies cancellation of the third difference for any finite list of contributions and positive-coefficient factorizations of the corresponding leading-power differences at dimensions seven and eight after denominators are cleared. The analytic arguments and the existing free-flight theorem are outside that check.

## Sources and scope

- C. P. Dettmann, [New horizons in multidimensional diffusion](https://arxiv.org/abs/1103.1225v2), §6, equations (27)–(31). The formal contour argument and suggested equivalence originate here. We address the proposed error term separately from the geometric conjectures.
- P. Nándori, D. Szász and T. Varjú, [Tail asymptotics of free path lengths for the periodic Lorentz process](https://arxiv.org/abs/1210.2231v3), Theorem 1. This supplies the fixed-obstacle large-time statement.
- I. Travěnec and L. Šamaj, [Generation of off-critical zeros for hypercubic Epstein zeta-functions](https://arxiv.org/abs/1909.07112v2), equations (5) and (7). Their Epstein normalization divides the full sum by two.
- W. G. Nowak, [Primitive lattice points inside an ellipse](https://arxiv.org/abs/math/0307279), on the related possible cancellation in primitive-point Mellin transforms. The unsmoothed point count there uses a different weight.
- T. Inaba and S. Inoue, [Riesz means of the Dedekind function II](https://arxiv.org/abs/1705.05594) (16 May 2017), Corollary 1.1. This is an earlier RH equivalence for a smoothed mean whose Dirichlet series carries a reciprocal zeta factor, stated for at least two smoothings. Their arithmetic function is $n/\psi(n)$ and no lattice enters, so it does not address the free-flight error.
- The ordinary Riemann hypothesis is included in the [gln challenge statement](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637). That clause is the only input from the release for the conditional bounds. We prove the equivalences independently of accepting the clause. The high-dimensional obstruction is unconditional. We leave dimensions five and six of the unaveraged cubic question open, and we prove nothing about the Riemann hypothesis itself. An equivalence turns one open problem into another.
