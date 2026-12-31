## Abstract

How soon can a periodic field reproduce every one of its propagating modes to within one hundredth of a cycle ($3.6^\circ$)? We allow the pitch and the observation plane to vary, require a contiguous band of orders from $-B$ to $B$, and use the scalar Helmholtz dispersion relation at normal incidence. Thomae, Sandfuchs and Brunner [4] already considered irregular near-perfect self-imaging. We ask about the global minimum at this tolerance. At $B=4,5,6$ we find short returns whose order phases make irregular numbers of turns. They beat the best design with the usual square numbers of turns by factors of 8.32, 3.39 and 1.09. At **every** $B\geq7$ the square numbers give the global minimum. The proof combines a rational elimination for $4\leq B\leq47$ with a finite-difference argument that rules out exceptional returns at all larger bandwidths. A change in phase tolerance can remove the transition at seven.

## Images, phases and what we optimize

The Talbot effect is the reappearance of a periodic pattern in free propagation. Ring et al. [1, Eq. 1] give the exact scalar propagation formula and [1, Eqs. 2–4] its quadratic and quartic approximations. The quadratic model revives with phase turns $n^2$ at the first unshifted image. Higher orders can distort the image. Prior studies include aberration compensation [2], experiments at optical wavelengths [3] and a search for nearly perfect designs with more than five orders by Thomae, Sandfuchs and Brunner [4]. Arithmetic also enters the exact revival of engineered rational paraxial spectra [5]. Our question concerns the *shortest* approximate return under a uniform phase criterion for the unmodified square-root dispersion.

Let $\lambda$ be the wavelength, $P$ the spatial period and $z>0$ the propagation distance. Use the dimensionless quantities
$$
 G=(P/\lambda)^2,\quad t=z\lambda/(2P^2),\quad
 X=4Gt=2z/\lambda,\quad Y=Xt .
$$
We prescribe the harmonics $-B,\ldots,0,\ldots,B$ with $G\ge B^2$. We allow larger $G$ where the field omits some physically available harmonics. After removing the phase of the zero order, the lag of harmonic $n$ in cycles is
$$
 q_n=f(n)=2Gt(1-\sqrt{1-n^2/G})
      =t g_n,\qquad g_n=\frac{2n^2}{1+\sqrt{1-n^2/G}}.
$$
Require integers $I_n$ with $|q_n-I_n|\le d=1/100$. This is an unshifted, phase-sensitive return. By Parseval the relative field error in the period-averaged $L^2$ norm is at most $2\sin(\pi d)$ for every choice of the incident coefficients. We exclude the immediate vicinity of $z=0$ by requiring some nonzero winding. Equivalently $m=I_1\ge1$. Indeed $q_{n+1}/q_n\le2(n+1)^2/n^2\le8$, so no phase within $d$ of zero can jump to within $d$ of a positive integer in a single step. Negative orders share the positive phases.

## Result

For $B\ge4$ the minimum of $z/\lambda$ is attained. The table gives rounded designs. The last column fixes $I_n=n^2$ and still optimizes **both** $P$ and $z$.

| $B$ | Orders | $P/\lambda$ | Minimum $z/\lambda$ | Square branch $z/\lambda$ |
|---:|---:|---:|---:|---:|
|4|9|4.533177|243.659215|2,027.518600|
|5|11|5.408442|1,566.024027|5,307.350588|
|6|13|6.078925|10,202.759449|11,099.075000|
|7|15|99.865218|19,925.659000|19,925.659000|
|8|17|132.511659|35,092.132640|35,092.132640|

The three exceptional winding vectors, in increasing positive order, are
$$
 (6,25,61,129),\quad (27,111,263,512,969),
$$
$$
 (139,568,1329,2520,4400,8564).
$$
For all $B\ge7$ the minimizing vector is $(1,4,\ldots,B^2)$. Each solution sits on the tolerance boundary. Use the exact prescription below in place of rounded table values.

### Exact construction and regular branch

The identity $q_n(X-q_n)=n^2Y$ selects the smaller quadratic root $q_n\le X/2$. On an interval with $I_n+d<X/2$ the phase test is exactly
$$
 L_n(X)=\frac{(I_n-d)(X-I_n+d)}{n^2}\ \le\
 Y\ \le\ U_n(X)=\frac{(I_n+d)(X-I_n-d)}{n^2}.
$$
For a chosen vector in the theorem set $u=I_B+d$, $v_i=I_i-d$ and take
$$
 X_*=\max_{1\le i<B}\frac{i^2 u^2-B^2 v_i^2}{i^2 u-B^2 v_i},
 \quad Y_*=U_B(X_*),\quad G_*=\frac{X_*^2}{4Y_*}.
$$
All denominators here are positive. At $B=4,5,6$ the maximizing indices are respectively $3,4,5$. Their $X_*$ are $15837849/32500$, $9411491199/3004900$ and $541238023809/26524100$. Direct substitution gives $G_*>B^2$, all strips valid and a lower and an upper equality in each design. The finite exclusion below also proves minimality against designs where the upper endpoint might cross $X/2$.

For the square vector write $X_0$ for $X_*$. In this case $U_n$ decreases with $n$ for $X>d$. The inequalities $L_i\le U_B$ give
$$
 X_0=\max_{i<B}\frac{B^2-i^2+4d+d^2/B^2-d^2/i^2}{d(1/i^2+1/B^2)} .
$$
In the maximum $i$ starts at 1. The dominant term is $(B^4/d)w(1-w)/(1+w)$ with $w=i^2/B^2$. Choosing $i=\lfloor B/2\rfloor$ gives $w\in[4/25,1/4]$ and $X_0>10 B^4$. The continuous maximum of $w(1-w)/(1+w)$ is $3-2\sqrt{2}$. The correction is at most $2B^2$, so $X_0<18B^4$. These bounds ensure $Y_*>0$ and $G_*>B^2$ since $Y_*/X_*<1+d/B^2$. Also $L_B\le U_B$, and $X_*/2>B^2+d$. This proves feasibility. Necessity holds because $g_1<1.02$ for $G\ge16$, giving $X\ge4B^2(1-d)/1.02>2(B^2+d)$ for any return.

Replacing $I_n$ by $mn^2$ for an integer $m\ge1$ preserves the validity of the strip test since $X\ge4B^2(m-d)/1.02$. The first two numerator terms $B^2-i^2+4d$ in the last maximum become $m^2(B^2-i^2)+4md$. Hence a larger multiple cannot win. The regular minimum satisfies
$$
 \lim_{B\to\infty} X_0/B^4=(3-2\sqrt{2})/d
$$
by density of the grid in $w$ and the uniform bound on the correction.

## Excluding other windings for 4 through 47

This is the computer-assisted part. All cutoff decisions in `check.py` use integers and rational numbers. Each branch stores a closed interval of possible $G$ and a prefix of winding numbers. We look for every competitor with $X\le X_*$, **including equality**.

1. Since $g_1<1.02$, loop over positive $m\le d+1.02X_*/(4B^2)$ and initialize $B^2\le G\le1.02 X_*/[4(m-d)]$.
2. For $i<n$ write $r=g_n/g_i$, $a=n^2/i^2$. The ratio decreases strictly with $G\ge n^2$. Indeed $g_j=2j^2/(1+s_j)$ with $s_j=\sqrt{1-j^2/G}$ and $d\log(1+s_j)/d\log G=(1/s_j-1)/2$ in the interior. Thus on a surviving interval $[A,C]$ only integers
$$
 (m-d)\frac{g_n(C)}{g_1(C)}-d\ \le I_n\le\
 (m+d)\frac{g_n(A)}{g_1(A)}+d
$$
can work. The code brackets each square root outwards with integer square roots at scale $10^{18}$. Extra candidates are harmless.
3. For each such $I_n$, intersect the interval with
$$
 \frac{I_n-d}{I_i+d}\ \le r\le\
 \frac{I_n+d}{I_i-d}
$$
for every earlier $i$. To perform this exactly, $r$ ranges over $(a,a+\sqrt{a^2-a}]$. The inverse in this range is
$$
 G(r)=\frac{(i^2r^2-n^2)^2}{4r(r-1)(i^2r-n^2)} .
$$
In fact $h=1-s_i$ obeys $1-s_n=rh$ and $h=2(r-a)/(r^2-a)$, so $G=i^2/[h(2-h)]$. Outside the range a bound either removes the entire interval or imposes no restriction. Comparisons with the upper endpoint use the sign of $r^2-2ar+a$ after testing $r>a$.
4. Discard only empty intersections. Recurse to $n=B$.

Across these 44 bandwidths the code tests 1,142,245 prefix extensions. For each bandwidth **one** complete vector survives and the left endpoint is $G_*$. At that endpoint some $i$ has $q_i=I_i-d$. Increasing $G$ decreases $g_i$ and hence increases the required lower bound $4G(I_i-d)/g_i$ on $X$. Thus there is no earlier return on that branch. The ratio test did not require the strip endpoint condition and includes the grazing boundary.

A second implementation for $4\le B\le12$ eliminates $Y$ using linear inequalities alone. It projects all pairs $L_i\le U_j$ onto an $X$ interval. If an upper endpoint could cross the vertex of the quadratic, its numerator gets slack $4d^2$, since $I_j+d$ can overshoot $X/2$ by at most $2d$ when $q_j\le X/2$. No valid candidate is cut. Candidate phases come from the smaller root of $q_n(X-q_n)=n^2 q_1(X-q_1)$. This root increases with $q_1$ and decreases with $X$ on its physical branch. The first-order bound $X\ge(4B^2-2)(m-d)$ follows from $\sqrt{1-u}\ge1-u$. This method independently leaves exactly the single point $X_*$ and the stated labels for each of the nine cases.

## Excluding other windings for every larger band

Take $B\ge48$ and any competitor with $X\le X_0$. Set $r=t/G$, $h=\lfloor B/16\rfloor\ge3$. Then $r\le(9/2)B^4/G^2\le9/2$. Extend $I_n$ evenly to negative indices and set $I_0=0$. For $u=x/\sqrt G$ differentiation gives
$$
 f^{(6)}(x)=\frac{90t}{G^2}
           \frac{1+12u^2+8u^4}{(1-u^2)^{11/2}} .
$$
On $[-3h,3h]$, $|u|\le3/16$, so the derivative lies between $90t/G^2$ and $0.307$ by $G\ge48^2$. A sixth difference with unit spacing is the integral of this derivative over a translated sixfold unit cube. Replacing $f$ by $I$ changes it by at most $64d=0.64$. The integer difference therefore vanishes. The labels agree with a polynomial of degree at most five on the interval by the finite-difference interpolation formula. Evenness and $I_0=0$ reduce it to $a n^2+b n^4$.

The sixth difference with stride $h$ from $-3h$ also vanishes for the labels. The derivative lower bound now gives $90r h^6/G\le64d$. Combining with the bound on $r$ and using $B/h\le64/3$ gives
$$
 r^3\le (9/2)(64d/90)^2 B^4/h^{12}< (1/5)^3.
$$
Direct rationalization gives
$$
 G(g_2-4g_1)=\frac{24}{(s_1+s_2)(1+s_1)(1+s_2)}<3.7
$$
for $G\ge16$. Hence $|I_2-4I_1|<3.7/5+5d<1$. The quartic coefficient is zero and $I_n=mn^2$ through $3h$.

For the extension to the whole band put $j=\lfloor3h/2\rfloor\ge 4h/3$. The vanishing fourth difference of the labels with stride $j$ from $-2j$ gives $6r j^4\le16d$, since
$$
 f^{(4)}(x)=6r\frac{1+4u^2}{(1-u^2)^{7/2}}\ge6r .
$$
Consequently $G\ge 6t j^4/(16d)>2B^2$, using $t\ge(1-d)/1.02>0.97$, $B/h\le64/3$ and $h\ge3$. Now $u^2\le1/2$ on the entire band and $r\le16d/(6\cdot4^4)$. The fourth derivative is below $0.022$. All unit fourth differences of the integer labels vanish since $0.022+16d<1$. The quadratic labels already fixed near the center thus extend to every order. The regular comparison proves the minimum and completes the argument.

## Limits and a countercheck

At $\lambda=500$ nm the nine-order distance is about $122$ micrometers instead of $1.014$ mm on the square branch. The pitch also changes. The result can benchmark near-field design software when the required harmonics and phase accuracy are fixed. At a fixed pitch the optimum can differ. This calculation assumes a monochromatic, transversely infinite periodic input with the specified harmonics, free scalar propagation and no lateral shift. It leaves out aperture loss, material response, vector boundary conditions, fabrication errors and any margin for misalignment.

Moving slightly off the optimum buys some wavelength margin. For nine orders choose $G_0=20.562268$, $t_0=5.9301173$ at the design wavelength. This costs $243.8734$ wavelengths rounded upwards. At fixed $P,z$ a wavelength factor $a$ changes $G$ to $G_0/a^2$ and $t$ to $a t_0$. Each phase increases continuously with $a$. Rational endpoint enclosures keep all phases within the required window for $0.999970\le a\le1.000030$. At $a=1.000040$ the fourth order already fails. This is a narrow spectral margin even before including other imperfections.

A universal crossover at seven would be false. At $d=1/40$, $B=7$, choose $G=52.7961293$ and $t=65.7106889$. The labels $(66,268,619,1146,1904,3025,5078)$ work at $X<13878$ while the regular minimum at this tolerance exceeds 15969. This counterexample is checked with the exact strips. We make no assertion that the selected phase tolerance is optimal for an experiment.

## References

1. J. D. Ring, J. Lindberg, C. J. Howls and M. R. Dennis, [Aberration-like cusped focusing in the post-paraxial Talbot effect](https://arxiv.org/abs/1204.5994), J. Opt. **14**, 075702 (2012).
2. Y. Cohen-Sabban and D. Joyeux, [Aberration-free nonparaxial self-imaging](https://doi.org/10.1364/JOSA.73.000707), JOSA **73**, 707 (1983).
3. Y. Hua, J. Y. Suh, W. Zhou, M. D. Huntington and T. W. Odom, [Talbot effect beyond the paraxial limit at optical frequencies](https://doi.org/10.1364/OE.20.014284), Optics Express **20**, 14284 (2012).
4. D. Thomae, O. Sandfuchs and R. J. Brunner, [Influence of oblique illumination on perfect Talbot imaging and nearly perfect self-imaging for gratings beyond five diffraction orders](https://doi.org/10.1364/JOSAA.32.002365), JOSA A **32**, 2365 (2015).
5. L. A. Hall, [Greatest-common-divisor arithmetic in self-imaging revivals](https://doi.org/10.1364/opticaopen.34070454), Optica Open preprint (2026).
