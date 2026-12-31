## Abstract

Can one receiver identify an eccentric orbit from the rate of change of distance alone? In a Kepler model with a uniformly rotating station away from the pole and equator, we prove global uniqueness from an arbitrarily short open time interval. The gravitational parameter, station spin, positive Doppler gain and an additive polynomial drift may all be unknown. The result includes exact orbital and rotational resonances and excludes circular impostors. With a constant offset, almost every schedule of 19 times separates all admissible eccentric states simultaneously. The same statement is false for 18. For a station at latitude 45 degrees, every observation interval contains an open set of 18-time schedules on which two different eccentric orbits give identical readings. Even at 19 or more, one reading per station rotation always leaves a mirror-image twin orbit, unless the orbit lies in one special plane. At a fixed state ten generic readings suffice locally, but the worst local sensitivity on a shrinking arc falls as the ninth power of duration. The proof uses Ax’s functional transcendence theorem for exponentials, followed by coefficient comparisons. Exact rational variations of Newton’s equation at a synchronous orbit check the rank independently.

## Model and main results

Take a known origin, spin axis and initial meridian, and a station
$$
s(t)=(\rho\cos\Omega t,\rho\sin\Omega t,h),\qquad
\rho>0,\quad h\ne0,\quad \Omega>0,\qquad S^2=\rho^2+h^2 .
$$
Only $\Omega$ in this formula is unknown. A body follows a Kepler ellipse
$$
\begin{aligned}
r(t)&=a[(\cos E-e)u+\sqrt{1-e^2}\sin E\,v],\\
E-e\sin E&=nt+M,\qquad n>0,\qquad \mu=n^2a^3 .
\end{aligned}
\tag{1}
$$
Here $u,v$ form an ordered orthonormal pair, $a>0$, $0<e<1$ and $M$ is a phase modulo $2\pi$. Require $a(1-e)>S$. The target’s distance $d=|r-s|$ stays strictly positive. For a fixed nonnegative integer $m$ the data are
$$
y(t)=g\,d'(t)+B(t),\qquad g>0,\qquad \deg B\le m.
\tag{2}
$$
The sign of the Doppler convention is fixed and observation times are known. We use instantaneous Euclidean range, with no propagation-time, refraction or relativistic correction. This is a structural question about a two-body model.

**Theorem 1.** Values of (2) on any nonempty open interval determine the orbit, $\mu$, $\Omega$, $g$ and $B$. Even allowing a circular competitor does not change the conclusion. No irrational period ratio is required.

**Theorem 2.** Put $D=10+m$. The $D$ first variations of the curve in any local parameter coordinates are independent at **every** admissible eccentric state. In any open observation interval the following hold, with almost every referring to Lebesgue measure on schedules.

* Almost every schedule of $19+m$ observations distinguishes all admissible eccentric states simultaneously, also against circular competitors. The sampled map is an immersion on all eccentric states for almost every such schedule.
* For a fixed eccentric state, almost every $D$ observations give an invertible local Jacobian. For fixed distinct sample offsets $\tau_j$ and $t_j=t_0+\Delta\tau_j$, the least singular value is $\Theta(\Delta^{D-1})$ as $\Delta\downarrow0$ outside a discrete set of starting epochs $t_0$. The parameters and their units stay fixed in this limit.

For known gravity, spin and calibration, only the six orbital state coordinates remain. The same arguments give 13 generic samples for simultaneous global separation and six for local rank, with short-arc exponent five. The global counts are sufficient at almost every schedule. A later section, added in this revision, shows that 19 cannot be lowered to 18 at $m=0$ and that 13 cannot be lowered to 12. It also gives an evenly spaced schedule that fails however many readings are taken.

## Background and the transcendence input

Sharma and Cutler [1, Theorem 3, Corollary 5 and following discussion] work under observability assumptions in learning orbit states from observations including Doppler. Mancini, Leykin and Christian [2, §§2 and 4.2] solve a polynomial state estimation problem using multiple receivers and discuss conditioning when the receivers are all on the ground. The Doppler-only orbit determination literature also includes Christian et al. [3]. Coyle and Pernicka [8] (2001) study a single ground station that measures range rate and nothing else. Their published abstract says that they found no algorithm for an explicit solution from range rate alone and that they improve an existing orbit estimate by differential correction. We could read only the abstracts or records of [3] and [8]. We ask about exact injectivity over time at **one** station, allowing all the nuisance parameters in (2). A uniqueness theorem gives no automatic initialization algorithm.

We use the following proven power-series form of **Ax’s theorem** [4, 5]. If $f_1,\ldots,f_k$ are complex analytic germs, linearly independent over $\mathbb Q$ modulo constants, then
$$
\operatorname{trdeg}_{\mathbb C}\mathbb C(f_1,\ldots,f_k,
               e^{f_1},\ldots,e^{f_k})\ge k+1 .
\tag{3}
$$
This follows by taking Taylor series and subtracting the constant terms. No conjectural number-theoretic form of Schanuel’s conjecture is used. Jaoui and Kirby [6, Corollary 5.13] already use functional transcendence in studying different solutions of $w-\sin w=z$. Our variables include elliptical Kepler equations with different eccentricities, phase offsets, mean motions and independent rotating-station exponentials. The reduction below is specifically for range-rate identifiability.

### Kepler anomalies as independent coordinates

Let $\beta_1,\dots,\beta_k$, $k\ge1$, be real frequencies linearly independent over $\mathbb Q$. Set $w_j=e^{i\beta_jt}$. For one or two eccentric anomalies $E_i$ write $z_i=e^{iE_i}$. If the anomalies are independent modulo constants and linear functions of $t$ over $\mathbb Q$, then
$$
t,\quad w_1,\ldots,w_k,\quad z_1,\ldots,z_l
\tag{4}
$$
are algebraically independent, for $l=1$ or $2$. Indeed apply (3) to $i\beta_j t$ and $iE_i$. Each anomaly itself belongs to the field of (4) by (1), since $\sin E_i=(z_i-z_i^{-1})/(2i)$. The number of displayed generators equals the lower bound on transcendence degree. The analytic germs exist everywhere on the real axis because $1-e_i\cos E_i>0$.

One eccentric anomaly is always nonlinear. Two fail the independence condition only if they have identical $n,e,M$ modulo the phase convention. To see this, subtract the linear parts and write $R_i=E_i-n_i t-M_i=e_i\sin E_i$. Any linear relation modulo constants and time implies that $R_1,R_2$ are proportional up to a constant, by boundedness. Each has least period $2\pi/n_i$ and a unique maximum per period. Thus $n_1=n_2$. Moreover
$$
R_i'=\frac{n_i e_i\cos E_i}{1-e_i\cos E_i}
$$
has ratio of maximum to absolute minimum equal to $(1+e_i)/(1-e_i)>1$. A negative proportionality would invert this ratio. A positive one forces equal eccentricities. The maxima of the derivatives now occur together, so the mean phases are congruent. This argument uses real parameters and the strictly elliptic regime.

## Global proof

Write $r=(X,Y,Z)$ and $w=e^{i\Omega t}$. In the coordinates just introduced the squared range is the Laurent polynomial
$$
Q=d^2=a^2(1-e\cos E)^2+S^2-2hZ
      -\rho[(X-iY)w+(X+iY)w^{-1}].
\tag{5}
$$
The coefficient of $z^2$ is $a^2e^2/4$. The coefficient of $w^{-1}$ is also a nonzero Laurent polynomial in $z$, since the orbital plane cannot project to the origin on the whole orbit.

Suppose two signals agree on the given interval. By real analyticity their formulas agree on the real line. Integration and boundedness of both ranges imply $B_1=B_2$ and
$$
d_2=\alpha d_1+C,\qquad \alpha=g_1/g_2>0
$$
for a real constant $C$. Consequently
$$
(Q_2-\alpha^2 Q_1-C^2)^2-4\alpha^2 C^2 Q_1=0 .
\tag{6}
$$

**Step 1. The eccentric anomalies must coincide.** Choose a rational basis for the span of the two spin frequencies, rescaled to make them integer combinations of the basis elements. In case body 2 is circular include its mean motion in that span too, so its coordinates are Laurent polynomials in the $w_j$. If the anomalies are distinct in the sense of (4), the identity (6) must hold as a Laurent polynomial identity in independent variables. For a circular competitor (4) applies with just the first anomaly. In either case the coefficient of $z_1^4$ is $\alpha^4 a_1^4 e_1^4/16\ne0$. This is impossible. The preceding anomaly lemma forces both bodies to be eccentric with common $n,e,M$.

**Step 2. The additive distance ambiguity vanishes.** For a single eccentric anomaly the variables $t,z,w=e^{i\Omega_1t}$ are independent by (4). If the spins differ, we must take care that $\Omega_1$ may be a multiple of a joint basis frequency. In the joint Laurent field treat $z$ as a variable and the $w_j$ as coefficients. More directly, use (6) to compare the spin exponents. If $\Omega_2>\Omega_1$, the coefficient of the largest spin frequency $2\Omega_2$ in (6) is the square of the nonzero positive-frequency coefficient of $Q_2$. If $\Omega_1>\Omega_2$, the same reasoning at $2\Omega_1$ uses $\alpha^4 Q_1^2$. No lower frequency in (6) can cancel it. The basis is rationally independent, so distinct spin frequencies are distinct Laurent monomials. Thus $\Omega_1=\Omega_2$.

Now use just this common frequency as basis. The Laurent polynomial $Q_1$ has a simple pole at $w=0$ over $\mathbb C(z)$ by (5). A rational square has even pole orders. If $C\ne0$, (6) would make $Q_1$ a rational square. Hence $C=0$ and $Q_2=k Q_1$ with $k=\alpha^2$.

**Step 3. Remove the gain and recover the orbit.** Compare the terms independent of $w$ in (5):
$$
(a_2^2-ka_1^2)(1-e\cos E)^2+(1-k)S^2-2h(Z_2-k Z_1)=0 .
\tag{7}
$$
The $\cos(2E)$ coefficient forces $a_2^2=k a_1^2$. The vertical difference is a linear combination of $\cos E-e$ and $\sin E$, so it cannot be a nonzero constant. Since $S>0$ and $h\ne0$, we obtain $k=1$ and $Z_2=Z_1$. The station harmonics in (5) yield $X_2=X_1$, $Y_2=Y_1$ since $\rho>0$. Equation (1) now gives both orbital basis vectors and $\mu$. This proves Theorem 1.

## Local rank and finite schedules

### No infinitesimal ambiguity

Use intrinsic coordinates $a,e,n,M$ and a local rotation of the orthonormal pair $(u,v)$, plus $\Omega,g$ and the $m+1$ drift coefficients. These give $D=10+m$ independent coordinates. Let a variation $\delta$ annihilate the signal. Integrating its equation gives
$$
\delta d=c d+P(t),\qquad c=-\delta g/g,\quad P'=-\delta B/g .
$$
Here $P$ is a polynomial including the integration constant. We have
$$
\delta E=\frac{\delta M+t\,\delta n+\delta e\sin E}{1-e\cos E},
\qquad
\delta w=i t w\,\delta\Omega.
$$
Thus $\delta Q$ is rational in the independent variables $t,z,w$. If $P\ne0$, the identity $\delta Q=2c Q+2P\sqrt Q$ contradicts the same simple-pole test as above. Therefore $P=0$, $\delta B=0$, and $\delta Q=k Q$ for $k=2c$.

The coefficient of $t$ independent of $w$ in $\delta Q$ is $\delta n$ times the mean-anomaly derivative of $a^2(1-e\cos E)^2-2hZ$. This function is nonconstant by its second harmonic in $E$. Thus $\delta n=0$. Now the $t w$ term gives $\delta\Omega=0$. The two station harmonics yield
$$
\delta(X,Y)=k(X,Y).
$$
Continue this last rational identity in $z$. At $E=i\operatorname{arcosh}(1/e)$ the denominator $1-e\cos E$ has a simple zero. The projected vector $\partial_E(X,Y)$ is nonzero there. In fact its imaginary and real parts are nonzero scalar multiples of the respective horizontal projections of $u$ and $v$, which cannot both vanish. All other partials at fixed $E$ are regular. Hence the real variation coefficients satisfy
$$
\delta M+i\delta e\,\sqrt{1-e^2}/e=0,
$$
so $\delta M=\delta e=0$.

The remaining constant-in-$w$ equation has a second harmonic forcing $2a\delta a=k a^2$. It reduces to $-2h(\delta Z-kZ)=k S^2$. As in (7) only the zero constant is possible. Thus $k=0$ and $\delta Z=0$. It follows that $\delta a=\delta g=0$, then $\delta u=\delta v=0$ since all component variations of $r$ vanish. This proves independence of all first variations.

### Why the sample counts hold

We use the analytic finite-experiment principle of Sontag [7, Theorem 2 and Lemma 2.1], keeping track of the reduced number of parameters in differences. Here is a direct one-dimensional version. Let $H(\lambda,t)$ be real analytic on local charts with $L$ real parameters, and consider only parameter values for which $H$ is not identically zero in $t$. The set of schedules $(t_1,\dots,t_N)$ for which some such $H$ vanishes at all the times has measure zero if $N>L$. At a root of multiplicity $k_j$, solve $\partial_t^{k_j-1}H(\lambda,t_j)=0$ for $t_j$ by the implicit function theorem. For each fixed multiplicity tuple this covers the relevant incidence set locally by graphs over the parameter charts. Second countability gives a countable cover. Smooth images in $\mathbb R^N$ of these $L$-dimensional charts have measure zero. There are only countably many multiplicity tuples.

Two geometries including station spin use $2\cdot8$ parameters. Divide a signal difference by one gain to obtain one relative gain and one difference polynomial of $m+1$ coefficients. Thus $L=18+m$. Theorem 1 guarantees that the only identically zero differences correspond to coincident physical parameters. A circular competitor has no greater dimension. Therefore almost every $19+m$ times separate all states. For immersion, divide a nonzero variation by the gain. Its dependence on the base point uses just eight geometric coordinates, and the direction of the $D$ normalized variation coefficients takes $D-1$ more. Thus $L=17+m$ is enough for this part. With all external parameters fixed and six orbital coordinates, the analogous bounds use $L=12$ and $L=11$, respectively.

At a fixed state the $D$ sensitivity functions are linearly independent and analytic. Their Wronskian is not identically zero. For example choose a basis of their germs with distinct leading Taylor orders by elimination. Its Wronskian has a nonzero leading term by the Vandermonde determinant of those orders. Hence the matrix $W$ of Taylor coefficients through order $D-1$ at $t_0$ is invertible except at discrete epochs. For distinct fixed offsets the Jacobian has the expansion
$$
J=V\,\operatorname{diag}(1,\Delta,\ldots,\Delta^{D-1})W+O(\Delta^D),
\qquad V_{jk}=\tau_j^{k},\quad 0\le k<D .
$$
The two fixed invertible factors bound each singular value above and below by fixed multiples of the corresponding power. The remainder is smaller than the smallest such power. In fact $\Delta^{D-1}J^{-1}$ tends to the nonzero matrix $W^{-1}e_D e_D^{\mathsf T}V^{-1}$, with $e_D$ the final coordinate vector. This follows by factoring $V$ and the diagonal out on the left, leaving $W+O(\Delta)$. Thus the least singular value divided by $\Delta^{D-1}$ has a positive limit. This proves the short-arc law. In particular the determinant is nonzero for some schedule in any interval. Its zero set as a real analytic function of the $D$ times has measure zero, proving the local statement.

## Schedules that fail

This section was added in the revision of 31 December 2026.

### Eighteen readings are not enough

**Proposition.** Let the offset be constant, $m=0$, and take a station with $\rho=h$, at latitude 45 degrees. In every nonempty open observation interval there is a nonempty open set of 18-time schedules for each of which two different admissible eccentric states give identical readings.

An open set has positive Lebesgue measure. The first statement of Theorem 2 is therefore false for this station with 18 readings in place of 19. Dropping readings shows that it is false with any smaller number. So 19 is the smallest count for which the statement can hold at every station the theorem allows.

To prove this, take $\rho=h=1$ and the two states
$$
\begin{array}{c|cccccc}
 & a & e & n & M & u & v\\ \hline
1 & 4 & \frac12 & 9 & \frac15 & (\frac35,0,\frac45) & (-\frac{16}{25},\frac35,\frac{12}{25})\\[2pt]
2 & 9 & \frac15 & \frac83 & -\frac13 & (0,\frac45,\frac35) & (\frac5{13},-\frac{36}{65},\frac{48}{65})
\end{array}
$$
with common $\Omega=7/10$, unit gains and zero offsets. Both have $\mu=5184$ and clear the station. The difference of the two range rates changes sign 18 times for $0<t<6.27$, close to
$$
\begin{gathered}
0.303,\ 0.682,\ 0.966,\ 1.387,\ 1.830,\ 2.092,\ 2.474,\ 2.808,\ 3.079,\\
3.508,\ 3.910,\ 4.200,\ 4.630,\ 4.895,\ 5.190,\ 5.585,\ 5.899,\ 6.265 .
\end{gathered}
$$
Let $T$ be the schedule formed by the exact coincidences. A pair of states has 18 parameters that matter for the difference of readings. They are $a,e,n,M$, three small rotations and $\Omega$ for each orbit, one relative gain and one relative offset. The $18\times18$ matrix of derivatives of the 18 differences at $T$ has determinant about $-8.43\times10^{17}$. The implicit function theorem now gives, for every schedule near $T$, two states near the displayed pair with identical readings. They are different because their sizes stay near 4 and 9.

To reach another interval put $t=t_0+c\tau$ with $c>0$, so that the interval of $t$ contains the image of $0\le\tau\le6.27$. Divide $n$ and $\Omega$ by $c$, subtract $nt_0/c$ from $M$, and rotate $u,v$ about the spin axis by the angle $\Omega t_0/c$. Do this for each state with its own $n$ and $\Omega$. Distances at corresponding times are unchanged and range rates are divided by $c$, so coincidences are preserved. Multiplying all lengths by one factor covers every station with $\rho=h$. This proves the proposition.

The same pair gives nonzero determinants for 19 readings with linear drift, about $-1.47\times10^{18}$, and for 20 readings with quadratic drift, about $2.83\times10^{20}$. The count $19+m$ is thus best possible for $m=0,1,2$. We have not checked larger $m$. With gravity, spin and calibration known, keep only the six orbital parameters of each state. The first 12 coincidences then give a $12\times12$ determinant of about $-1.48\times10^{14}$, so for this station and gravity an open set of 12-time schedules is ambiguous and 13 cannot be lowered to 12.

These determinants depend on the units and on the choice of parameters. Only the fact that they are nonzero matters. We computed them twice with separate programs, once at 50 decimal digits and once in ball arithmetic. The second run brackets every coincidence between points where the difference has opposite signs and bounds each determinant away from zero over the whole product of brackets. Neither program is part of check.py.

### One reading per station rotation

Take readings at $t_k=t_0+2\pi k/\Omega$ for any number of integers $k$. The station returns to the same position $s_0=s(t_0)$ with the same velocity $s_0'$ each time. These two vectors are nonzero and perpendicular, so they span a plane through the origin. Let $R$ be the reflection in that plane. The orbit $Rr(t)$ has the same $a,e,n,M$ and $\mu$, with frame $Ru,Rv$. Since $R$ fixes $s_0$ and $s_0'$,
$$
|Rr-s_0|=|r-s_0|,\qquad (Rr-s_0)\cdot(Rr'-s_0')=(r-s_0)\cdot(r'-s_0')
$$
at every $t_k$. The two orbits give the same readings forever. They are different unless the orbit lies in the plane of $s_0$ and $s_0'$. Knowing gravity, spin, gain and offset does not help, and neither does waiting longer.

This does not contradict Theorem 2, because such schedules have measure zero. It does show that no evenly spaced schedule separates all states in our model. Whatever the spacing, some admissible spin makes it a whole number of rotations.

## Independent checks and limitations

The replay bypasses the anomaly parameterization. It computes the Taylor coefficients of $r''=-\mu r/|r|^3$ and its Cartesian variations in rational arithmetic. Use $a=10$, $e=3/5$, $M=0$, $n=\Omega=1$, $\mu=1000$, $g=1$, $(\rho,h)=(7/5,49/20)$ and
$$
u=(3/5,0,4/5),\qquad v=(-16/25,3/5,12/25).
$$
Then $r(0)=4u$, $r'(0)=20v$, $d(0)=5/4$. The $10\times10$ jet matrix through order nine for Cartesian state, $\mu,\Omega,g$ and a constant bias has a nonzero exact determinant, as does the six-state minor through order five. For times $0,\Delta,\ldots,9\Delta$ in these units the full leading determinant is approximately $-2.45133\times10^{55}\Delta^{45}$. This resonant example tests local rank. The global theorem is analytic.

Three genuine failures delineate the assumptions. At $h=0$ reflecting an orbit across the equatorial plane preserves the data. At $\rho=0$ any rotation about the spin axis is invisible. For an equatorial circular orbit $d^2=a^2+S^2-2a\rho\cos((n-\Omega)t+M)$, so different positive mean motions symmetric about $\Omega$ with opposite phases give the same signal if $\mu$ is free. The replay reproduces the equatorial-station and circular aliases and breaks each by moving away from its boundary.

The schedule results are exact and almost everywhere. A regular cadence can fail, as shown above, and a schedule that works in exact arithmetic need not give a robust estimate from a short noisy pass. At constant bias and fixed units, halving a sufficiently short arc reduces the smallest local sensitivity asymptotically by a factor of $2^9=512$. Finite visibility, perturbing forces, clocks outside the stated model and light-time corrections require independent analysis.

## References

1. S. Sharma and J. W. Cutler, [Kernel Embedding Approaches to Orbit Determination of Spacecraft Clusters](https://arxiv.org/abs/1803.00650), Theorem 3, Corollary 5 and discussion of Doppler observability.
2. M. Mancini, A. Leykin and J. A. Christian, [State estimation of a moving frequency source from observations at multiple receivers](https://arxiv.org/abs/2308.05223), §§2 and 4.2.
3. J. Christian, C. Ertl, K. Horneman and A. Lovell, [Doppler-Only Initial Orbit Determination for an Orbiting Transmitter](https://doi.org/10.2514/6.2022-1000), AIAA SciTech (2022), also cited in [2]. Bibliographic reference only.
4. J. Ax, [On Schanuel’s conjectures](https://doi.org/10.2307/1970774), *Annals of Mathematics* **93** (1971), 252–268.
5. S. Kuhlmann, M. Matusinski and A. C. Shkop, [A Note on Schanuel’s Conjectures for Exponential Logarithmic Power Series Fields](https://arxiv.org/abs/1204.0498), pp. 1–2, Corollary B for the form of Ax’s theorem used here.
6. R. Jaoui and J. Kirby, [Integration in finite terms and exponentially algebraic functions](https://arxiv.org/abs/2510.26248), Corollary 5.13.
7. E. D. Sontag, [For differential equations with r parameters, 2r+1 experiments are enough for identification](https://arxiv.org/abs/math/0111135), Theorem 2 and Lemma 2.1.
8. D. Coyle and H. J. Pernicka, [Orbit Determination at a Single Ground Station Using Range Rate Data](https://doi.org/10.1007/BF03546325), *The Journal of the Astronautical Sciences* **49** (2001), 327–344. Abstract only.
