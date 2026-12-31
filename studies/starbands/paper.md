## Abstract

A star rotating at different rates at different latitudes turns one rotational frequency into a band. We determine exactly what this adds to unresolved photometry for a finite spherical-harmonic map transported by latitude-squared shear. With linear limb darkening a single filter first misses a longitude-dependent pattern at degree six. For cutoff $L$ the real dimension lost among longitude-dependent modes is $(n-1)(n-2)$ for $n=\lfloor L/2\rfloor\ge2$, and zero below. The count belongs to the linear law. With a standard quadratic law nothing longitude-dependent is hidden through degree eight, and the first hidden pair appears at degree nine. Two distinct known linear limb laws recover all these modes even if the frequency bands overlap. Harmon and Crews (2000) showed that using several filters improves spot maps. We make the gain exact in this model. A single four-coefficient Claret law also suffices when either half-integer intensity term is present. A visibility transition gives the extra information through a logarithmic singularity in a latitude kernel. We give a conditional recovery of inclination, shear and cutoff from the top spectral edge, and quantify how poorly conditioned some formally visible modes become.

## Geometry and question

A spot at one latitude and a spot at another can have different rotation periods. Can a perfect record of the total light distinguish arbitrary brightness patterns carried by this motion? Luger et al. [1] analyze the large null space for static rotating maps and the influence of limb darkening. Santos et al. [2] examine spot signatures under differential rotation, including the law used here in their equation (8). The astrometric analysis of Taaki et al. [3] explicitly sets aside differential rotation. The recent multiband papers [4, 5] study photometry and astrometric shifts with a common rotation period. We consider **photometry alone** at one inclination under a specified nonzero shear. The key distinction is that the initial pattern is fixed in material coordinates while its different latitude circles slide past each other.

Two earlier lines of work come closest. Harmon and Crews [7] showed in 2000, with synthetic light curves, that inverting several filters together improves the recovered spot map compared with a single filter. Roettenbacher et al. [8, §§1–2] used the different limb darkening in the B and V filters in this way to follow differential rotation on II Pegasi. That a second filter adds latitude information was known from this work. We add an exact count of what one filter misses under shear, and a proof that two known linear laws miss nothing in this model. Suto et al. [9, §2 and Appendix] give the Fourier coefficients of the light curve of one small spot on a differentially rotating star with quadratic limb darkening, and study what periodograms recover. They do not count invisible patterns.

Let $z$ be the sine of latitude and $\phi$ longitude. Inclination $i$ is measured from the spin axis, with
$$
0<i<\pi/2,\quad s=\sin i,\quad c=\cos i,\qquad
\mu=a\cos\phi+b,\quad a=s\sqrt{1-z^2},\quad b=cz .
$$
Here $\mu$ is the cosine of the viewing angle to the surface normal. Let
$$
\Omega(z)=\Omega_e-\Delta z^2,\qquad 0<\Delta<\Omega_e .
$$
A real map band limited to spherical-harmonic degree $L$ can be written
$$
I(z,\phi)=p_0(z)+2\operatorname{Re}\sum_{m=1}^L
  f_m(z)e^{im\phi},\qquad
f_m(z)=(1-z^2)^{m/2} p_m(z),\qquad \deg p_m\le L-m .
\tag{1}
$$
Indeed the associated Legendre functions of orders $m$ and degrees $m,\ldots,L$ span the prefactor times this polynomial space. The $p_m$, $m>0$, have complex coefficients. Only the **initial** map has this degree bound. We take the signal in one filter to be
$$
F_W(t)=\int_{-1}^1\int_0^{2\pi}
 I(z,\phi-\Omega(z)t)\, W(\mu)\,d\phi\,dz .
$$
For a linear limb law including projected area,
$$
W_u(\mu)=(1-u)\mu_++u\mu_+^2,\qquad
\mu_+=\max(0,\mu),\qquad 0<u<1 .
\tag{2}
$$
We assume known laws and a common surface map in calibrated units when using more than one filter. We ignore the time-independent component $p_0$, which can supply only a constant per filter. Our results concern all $p_m$ for $m>0$.

## Results

**Theorem 1.** For given geometry and shear, one exact light curve with (2) has no invisible longitude-dependent modes at orders $m=1,2$. At each order $3\le m\le L$ its complex nullity is
$$
\max(0,\lfloor L/2\rfloor-m+1).
\tag{3}
$$
The real nullity is the sum of twice these dimensions. It is zero through $L=5$, then 2 at $L=6$, 20 at $L=12$ and 90 at $L=22$. Two distinct values of $u$ remove this null space completely.

**Theorem 2.** One filter suffices if its intensity follows the Claret law [6, equation (2)]
$$
W(\mu)=\mu_+\left[1-\sum_{j=1}^4 d_j(1-\mu_+^{j/2})\right]
\tag{4}
$$
and $d_1$ or $d_3$ is nonzero. This includes arbitrary signs of the other coefficients. The algebraic statement does not require all coefficient choices to be physically realistic. The remaining case $d_1=d_3=0$ is the quadratic law, or the linear law if also $d_4=0$. The quadratic law has invisible patterns too, but a different count, given below.

**Theorem 3.** In the linear-law setting, suppose $L\ge4$ and $p_L\ne0$. Even if $L,i,\Omega_e,\Delta$ are unknown, they are determined by one light curve within this class. An exact record on any open time interval suffices in all three theorems.

The results are for a sphere, one fixed viewing inclination and a finite map carried by a persistent differential rotation. Spot evolution and unknown passband-dependent contrasts could give different signals. We give no practical angular resolution claim.

## Separating overlapping temporal bands

Define real longitude kernels
$$
K_{r,m}(z)=\int_0^{2\pi} \mu_+^r\cos(m\phi)\,d\phi ,
$$
and $K_{W,m}$ by the same integral with $W$. Evenness removes the longitude sine. The positive-frequency term with time factor $e^{-i\nu t}$ from order $m$ is supported in $[m(\Omega_e-\Delta),m\Omega_e]$. Writing $z=\sqrt{(m\Omega_e-\nu)/(m\Delta)}$, its density for $0<z<1$ is
$$
G_m(\nu)=\frac{f_m(z)K_{W,m}(z)+f_m(-z)K_{W,m}(-z)}{2m\Delta z}.
\tag{5}
$$
This follows by changing variables separately on the two hemispheres. Each frequency measure is finite and compactly supported, so the time signal extends to an entire function. Exact agreement on an open time interval implies equality of the frequency measures.

For $0<z<s$ each latitude circle crosses the limb, and both kernels in (5) are real analytic in $z$. For example, put $t=b/a$ and substitute $x=\cos\phi$ to get
$$
K_{r,m}(z)=2a^r\int_{-t}^1
 \frac{(x+t)^r T_m(x)}{\sqrt{1-x^2}}\,dx ,
\tag{6}
$$
where $T_m$ is the Chebyshev polynomial. Mapping the interval to $[0,1]$ leaves fixed integrable endpoint powers times an analytic integrand for $|t|<1$.

Suppose a light curve is zero up to its constant term. Start at the largest possible order $m=L$. Just below $m\Omega_e$ no lower order contributes. The numerator in (5) must vanish on an open latitude interval next to the equator and thus on all $0<z<s$. Below we show in each case that this forces the **entire** order to give zero, including latitudes $z\ge s$. Descending through the remaining orders then works without a nonoverlap condition on the bands.

## Linear limb darkening

### The two low orders

For $z\uparrow s$ set $d=1-b/a$. Then $d$ is an analytic coordinate with a simple zero at $z=s$. On the less visible hemisphere, substituting $x=1-dy$ in (6) for $-z$ gives
$$
K_{r,m}(-z)=2a^r d^{r+1/2}\int_0^1
 \frac{(1-y)^r T_m(1-dy)}{\sqrt{y(2-dy)}}\,dy .
\tag{7}
$$
The integral is analytic at zero. For integer $r$ the full-circle coefficient $J_{r,m}=\int_0^{2\pi}\mu^r\cos(m\phi)\,d\phi$ satisfies
$$
K_{r,m}(z)=J_{r,m}(z)-(-1)^{r+m}K_{r,m}(-z).
\tag{8}
$$
Indeed shifting longitude by $\pi$ exchanges negative and positive parts with reversed latitude.

For $m=1,2$, the analytic part of the numerator in (5) is $f_m(z)$ times the full-circle coefficient of (2). These coefficients are, respectively,
$$
\pi a(1-u+2ub),\qquad \tfrac12\pi u a^2 .
$$
Both are nonzero near $s$. The remaining terms are $\sqrt d$ times functions analytic in $d$. They cannot cancel a nonzero analytic function on an interval, by the distinct parities of powers of $\sqrt d$. Hence $p_m=0$. This also disposes of the fully visible polar cap.

### Exact polynomial reduction at higher orders

For $m\ge3$ both full-circle coefficients vanish. At $z\ge s$ one circle is fully visible and the other is hidden, so the paired contribution is zero there. By (8), $K_{1,m}(-z)=(-1)^m K_{1,m}(z)$ and $K_{2,m}(-z)=(-1)^{m+1}K_{2,m}(z)$.

For $r=1,2$ define $j=m-r-1$ and the degree-$j$ polynomial
$$
P_{r,m}(x)=(1-x^2)^{-r-1/2}
  \left(\frac{d}{dx}\right)^j(1-x^2)^{m-1/2}.
$$
The Chebyshev Rodrigues formula
$$
\frac{T_m(x)}{\sqrt{1-x^2}}
 =\frac{(-1)^m}{(2m-1)!!}\left(\frac{d}{dx}\right)^m(1-x^2)^{m-1/2}
$$
inserted in (6) gives, by $r$ integrations by parts and one boundary evaluation,
$$
K_{r,m}(z)=\frac{2(-1)^{m+r+1}r!}{(2m-1)!!}\,
 a^r(1-t^2)^{r+1/2}P_{r,m}(-t).
\tag{9}
$$
All terms at $x=1$ vanish because the highest derivative there is of order $m-1$. At the lower endpoint the factor $(x+t)^r$ kills each term until its $r$th derivative is reached.

Set
$$
\begin{aligned}
D_{r,m}(z)&=(1-z^2)^{j/2}P_{r,m}\left(\frac{-cz}{s\sqrt{1-z^2}}\right),\\
A(z)&=D_{1,m}(z),\qquad
B(z)=-\frac{2}{s}(s^2-z^2)D_{2,m}(z).
\end{aligned}
$$
Parity makes $D_{r,m}$ a polynomial. Denote the part of $p_m$ with parity $m$ by $p_+$, and its opposite parity part by $p_-$. Since $1-t^2=(s^2-z^2)/(s^2(1-z^2))$, after removing a common nonzero constant and the factor $(s^2-z^2)^{3/2}$, the numerator in (5) reduces to
$$
(1-u)A(z)p_+(z)+uB(z)p_-(z).
\tag{10}
$$

The degrees of $A,B$ are $m-2,m-1$ and they have no common root. Here are the details. Rodrigues differentiation shows $P_{r,m}$ has degree at most $j$. Its inner products with all lower powers under the positive weight $(1-x^2)^{r+1/2}$ vanish by integration by parts. Its inner product with $x^j$ is nonzero by the same calculation. Thus it has exactly $j$ simple roots in $(-1,1)$, since otherwise a lower-degree polynomial formed from its sign changes would have nonzero inner product with it. The variable $-cz/(s\sqrt{1-z^2})$ maps $(-s,s)$ monotonically onto $(-1,1)$ with reversed orientation. Therefore all the roots remain simple and interior, attaining the polynomial degree bound for $D_{r,m}$. Finally,
$$
P_{1,m}(x)=(1-x^2)P_{2,m}'(x)-5xP_{2,m}(x)
$$
precludes a common root. The two extra roots of $B$ at $\pm s$ are outside the root set of $A$.

By coprimality the solutions of (10) equal to zero are exactly
$$
p_+=uB\,h,\qquad p_-=-(1-u)A\,h ,
$$
where $h$ is an odd polynomial of degree at most $L-2m+1$. Odd parity follows because $B$ has parity opposite to $m$. This proves (3). Summing twice the complex count gives $(\lfloor L/2\rfloor-1)(\lfloor L/2\rfloor-2)$ for $L\ge4$. With two different slopes $u$, (10) forces $A p_+=B p_-=0$ separately, so both parts vanish. This finishes Theorem 1.

### A pattern hidden by one filter

For $m=3$, take
$$
p_3(z)=2u z(s^2-z^2)+5(1-u)c z^2 .
\tag{11}
$$
It gives a degree-six map through (1). In this order (10) is proportional to the sum with masks $-5cz$ and $2(s^2-z^2)$, respectively. The two terms from (11) cancel identically. Replacing $u$ in the observation by $v$ leaves a multiple of $(v-u)z^2(s^2-z^2)$. Adding and subtracting a small multiple of the real pattern from a positive constant gives two strictly positive maps indistinguishable in the first filter.

### The count depends on the limb law

This subsection was added in the revision of 31 December 2026. The count (3) is special to the linear law. Consider the quadratic intensity law $1-u_1(1-\mu)-u_2(1-\mu)^2$. Including projected area it is
$$
W(\mu)=\alpha_1\mu_++\alpha_2\mu_+^2-u_2\mu_+^3,\qquad
\alpha_1=1-u_1-u_2,\quad \alpha_2=u_1+2u_2 .
$$
We assume $\alpha_1,\alpha_2,u_2>0$.

**Proposition.** For this quadratic law one exact light curve has no invisible longitude-dependent mode through degree eight. Invisible modes first appear at degree nine, in order four.

*Proof.* Relation (8) covers $r=3$. The full-circle coefficients of $W$ at orders $m=1,2,3$ are respectively
$$
\pi a\left[\alpha_1+2\alpha_2b-u_2\left(3b^2+\tfrac34a^2\right)\right],\qquad
\tfrac{\pi}{2}a^2(\alpha_2-3u_2b),\qquad
-\tfrac{\pi}{4}u_2a^3 .
$$
None vanishes identically, so the argument for the two low orders now gives $p_1=p_2=p_3=0$. For $m\ge4$ all full-circle coefficients vanish and (9) also holds for $r=3$. With the normalization of (10), the reduced numerator becomes $Ep_++Op_-$, where
$$
E=\alpha_1A-\frac{6u_2}{s^2}(s^2-z^2)^2D_{3,m},\qquad O=\alpha_2B .
$$
The root count above applies to $P_{3,m}$ as well, so $D_{3,m}$ has degree exactly $m-4$. Hence $E$ has degree $m$ and the parity of $m$. The polynomial $O$ has degree $m-1$ and the opposite parity. Since $E(\pm s)=\alpha_1A(\pm s)\ne0$, the greatest common divisor $g$ of $E$ and $O$ divides $D_{2,m}$, whose degree is $m-3$. The null vectors are $p_-=(E/g)h$, $p_+=-(O/g)h$ for polynomials $h$ of the right parity. A nonzero one needs $\deg p_-\ge3$, so $m\le L-3$. For $L\le8$ this leaves $m=4,5$.

At $m=5$ the bound $\deg p_-\le3$ forces $g$ to have degree two and $E/g$ to be odd of degree three. But $p_-$ is even, so $h$ is odd and the degree is at least four. At $m=4$ the only possible common root is $z=0$. The longitude integrals of $\mu_+$ and $\mu_+^3$ against $\cos4\phi$ on the equator are $-2s/15$ and $4s^3/35$. Hence $E(0)$ is a nonzero multiple of $-2\alpha_1s/15-4u_2s^3/35<0$, and $g=1$. Then $p_-$ is odd and $E$ even, so $h$ is odd and $\deg p_-\ge5$, which exceeds $L-4$. At $L=9$ the choice $h=z$ gives $p_-=zE$ and $p_+=-zO$, of degrees five and four. This is an invisible order-four pattern. $\square$

For any $m\ge4$ every odd $h$ of degree at most $L-2m$ gives an invisible pattern $p_-=Eh$, $p_+=-Oh$. With $M=\lfloor(L+1)/2\rfloor\ge4$ the real loss is therefore at least $(M-3)(M-4)$. We computed exact rational ranks at $s=4/5$ for five pairs $(u_1,u_2)$, including the solar pair $(0.47,0.23)$ quoted in [9]. The loss equaled this bound at every degree through 16. That calculation is separate from `check.py`. We have not proved equality for all coefficients, and we have not treated two different quadratic laws.

## Fractional limb terms remove the ambiguity

We prove Theorem 2. In (4) the powers of projected cosine are $1,3/2,2,5/2,3$. By (7), every term from the less visible circle is analytic in $\sqrt d$ near $d=0$. By (8) the same holds for the integer powers from the more visible circle.

For $r=3/2$ or $5/2$ the more visible circle behaves differently. Set $N=r+1/2$, an integer. The $N$th derivative with respect to $d$ of $K_{r,m}(z)/a^r$ has a **nonzero logarithmic divergence** as $d\downarrow0$, with all lower derivatives bounded. To see it, put $w=x+t$ in (6). Near $w=0$ the integral has the form
$$
\int_0^\eta w^r (w+d)^{-1/2} H(w+d)\,dw,\qquad
H(v)=\frac{2T_m(v-1)}{\sqrt{2-v}},\quad H(0)=\sqrt2\,(-1)^m .
$$
Take a fixed small $\eta>0$. The remaining integral up to $2-d$ is analytic, as seen by fixing the upper square-root singularity with a change of variable. The most singular differentiated term is
$$
(-1)^N(1/2)_N H(0)\int_0^\eta w^r(w+d)^{-1/2-N}\,dw
=(-1)^N(1/2)_N H(0)\log(1/d)+O(1),
$$
where $(1/2)_N$ is a rising factorial. The last estimate follows by scaling $w=dv$ and comparing the integrand at infinity with $1/v$. All terms differentiating $H$ or using $H(w+d)-H(0)$ stay bounded, as do all lower derivatives.

Choose the smaller half-integer exponent present. Its logarithm cannot be canceled by the larger one, which still has bounded derivatives at this order. Multiplication by $a^r$, analytic and nonzero near $s$, preserves the leading logarithm. If (5) vanished on $0<z<s$ with $p_m\ne0$, division by $f_m(z)$ would express this sum of half-integer kernels as a meromorphic function of $\sqrt d$. It is bounded at zero, so the pole would be removable. A convergent series in $\sqrt d$ cannot have a derivative with leading logarithmic divergence. This contradiction works for every $m\ge1$, including the low orders. The descending argument after (5) now proves injectivity.

There is a quantitative caution. Let $T_0$ be the operator for a fixed linear law with a nonzero null space, and add $\eta T_1$ from a fixed combination of the five powers with at least one nonzero half-integer coefficient. Restrict to the finite longitude-dependent map space with any fixed Euclidean norm and use an $L^2$ signal norm on a fixed open bounded observation interval. The same logarithm argument applied to $T_0 f+T_1 g=0$ first forces $g_m=0$ at the highest remaining order. The linear-law argument then removes that order from $T_0 f$. Descending yields $g=0$. Consequently the two finite-dimensional ranges intersect only at zero and $T_1$ is injective. Orthogonal projection away from the range of $T_0$ gives a lower singular-value bound $c_1|\eta|$ for $T_0+\eta T_1$, with $c_1>0$. Testing a unit null vector of $T_0$ gives an upper bound $c_2|\eta|$. The former null modes can therefore be arbitrarily hard to measure even when their exact ambiguity disappears.

## Recovering geometry from the high-frequency edge

Suppose the linear-law assumptions of Theorem 3 hold. The highest order $m=L$ has $p_L$ a nonzero constant. Near its upper frequency endpoint only this order contributes. In (10) only $A$ appears for even $L$, and only $B$ for odd $L$. Put $r=1$ in the even case and $r=2$ in the odd case. In either case $j=L-r-1$ is even. The corresponding $P_{r,L}$ is nonzero at zero by its parity and simple roots. Thus the observed upper endpoint is exactly $\nu_{\max}=L\Omega_e$.

Write $x=\nu_{\max}-\nu$ and $b_*=L\Delta s^2$. Locally at $x=0^+$, (5) and (9) show that
$$
x|G(\nu_{\max}-x)|^2
=\text{constant}\,(b_*-x)^{2r+1}
   D_{r,L}\left(\sqrt{x/(L\Delta)}\right)^2 .
\tag{12}
$$
Here $G$ is the full positive-frequency density. The right side is a nonzero polynomial, uniquely determined by its values on that small interval. It need not equal the full density expression farther into overlapping bands. Its unique odd-multiplicity root is $b_*$, of multiplicity $2r+1$. All its other roots are double and lie in $(0,b_*)$. Their number is $j/2$. This determines $r,j$ and $L=j+r+1$, then $\Omega_e$.

There is at least one double root for $L\ge4$. Let $x_1$ be the smallest and $\tau$ the smallest positive root of $P_{r,L}$. The monotone substitution defining $D_{r,L}$ gives
$$
y=\frac{x_1}{b_*}=\frac{\tau^2}{c^2+(1-c^2)\tau^2},
\qquad
c^2=\frac{\tau^2(1-y)}{y(1-\tau^2)} .
$$
Finally $\Delta=b_*/(L s^2)$. This proves Theorem 3. The nonzero highest longitude order is essential to this calibration argument. We have not proved the same inference when the largest degree appears only in lower longitude orders.

## Checks, conditioning and scope

The replay builds the differentiated polynomials with rational arithmetic and computes ranks through degree 22 at $s=4/5$, $c=3/5$, $u=2/5,4/5$. A separate longitude quadrature integrates the visibility law directly. For (11) it gives maximum paired residual below $3\times10^{-15}$ over 36 sampled positive latitudes. Changing the slope gives residual above 0.03. Moving 0.2 of the coefficient of $\mu_+$ to $\mu_+^{3/2}$ gives residual above 0.009. The logarithmic coefficient for $m=3$, $r=3/2$ is $-3\sqrt 2/4$, compared with a finite-difference estimate of $-1.06152$ from the directly integrated second derivative. At degrees 4 and 5, bisection of the angular kernels and the exact edge widths recover $c=0.6$ and $\Delta=0.72$ when $\Omega_e=1$, even though the widths exceed the separation of adjacent upper endpoints.

A second conditioning issue is the shear itself. For example at $m=3$ and $L\ge4$ the visible polynomial in (10) ranges over **all** polynomials in $z^2$ of degree at most $d-1$ with $d=\lceil L/2\rceil$. This follows from its degree bound and the dimension in (3). On this visible quotient, with a fixed complex order and a fixed observation interval, the smallest singular value scales as $\Theta(\Delta^{d-1})$ as $\Delta\downarrow0$. Indeed after removing the common carrier and setting $x=z^2$, the measurement integrates the polynomial against
$$
x^{-1/2}(s^2-x)^{3/2} e^{3i\Delta tx},\qquad 0<x<s^2 .
$$
The first $d$ moments give an invertible matrix by positivity of the weight. The Taylor expansion through order $d-1$ factors through this matrix, powers $1,\Delta,\ldots,\Delta^{d-1}$ and the independent time monomials through degree $d-1$, with operator remainder $O(\Delta^d)$. This gives the asserted order. At zero shear the frequency band collapses, and the exact uniqueness conclusions no longer apply.

Pole-on viewing gives only constants. For equator-on viewing, $K(z)=K(-z)$ and every north–south antisymmetric pattern remains invisible. Both endpoints are excluded. The model also depends on a strict finite initial bandwidth. Extending a pattern from a visible latitude interval by polynomial identities may be very unstable. We have not tested real stellar photometry or estimated how long an actual spot distribution would preserve the required phase coherence.

## References

1. R. Luger, D. Foreman-Mackey, C. Hedges and D. W. Hogg, [Mapping stellar surfaces I. Degeneracies in the rotational light curve problem](https://arxiv.org/abs/2102.00007), §§2 and 4 and the discussion of static surfaces on pp. 28–29.
2. A. R. G. Santos et al., [Starspot signature on the light curve. Learning about the latitudinal distribution of spots](https://arxiv.org/abs/1611.07461), especially equation (8).
3. J. S. Taaki, L. Corrales and A. O. Hero III, [Using Astrometry to Break Degeneracies in Stellar Surface Mapping](https://arxiv.org/abs/2601.11737), model scope and discussion.
4. EDGE-Public, [Exact orbital identifiability from multiband stellar photometry and astrometry](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/multiband-stellar-orbit-identifiability/paper.md), §§6.1 and 9, public manuscript.
5. EDGE-Public, [Flat photometry and resonant astrometric motion](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/stellar-jitter-positive-realization/paper.md), §§7–8, public manuscript.
6. F. A. Chishtie, M. I. Saeed and S. N. Goderya, [Analytical transit light curves for arbitrary power-law limb darkening](https://doi.org/10.1093/mnras/stag830), [open version](https://arxiv.org/abs/2506.18860), equation (2) for the Claret intensity law.
7. R. O. Harmon and L. J. Crews, [Imaging Stellar Surfaces via Matrix Light-Curve Inversion](https://doi.org/10.1086/316882), Astronomical Journal 120, 3274 (2000). We read the abstract and the account of its method in [8].
8. R. M. Roettenbacher, R. O. Harmon, N. Vutisalchavakul and G. W. Henry, [A Study of Differential Rotation on II Pegasi via Photometric Starspot Imaging](https://arxiv.org/abs/1009.2308), §§1–2.
9. Y. Suto, S. Sasaki, Y. Nakagawa and O. Benomar, [Analytic model for photometric variation due to starspots on a differentially rotating star](https://arxiv.org/abs/2205.04836), equations (2) and (13), §2 and Appendix.
