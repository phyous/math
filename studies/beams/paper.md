## Abstract

A short gravitational pulse cannot concentrate all its energy into opposite beams if its integrated shear is fixed by its own energy flux. At rest energy $m$ and duration $T$, put $\lambda=2/(1+\sqrt{1+4m/T})$. For any axis, every convex moment of projected energy is bounded sharply by a mixture of isotropic energy and two equal opposite rays of total fraction $\lambda$. We find the sharp logarithmic correction for narrow but finite caps and solve the finite-aperture optimization for every width by two scalar shooting problems. The mismatch needed for full concentration has a closed formula independent of duration. A different optimization asks how much permanent shear the pulse can leave. For $T\ge5m/3$ the largest mean squared shear in units of $8m^2$ is $\lambda^2$. For infinitely many short durations $T_j/m\sim j^{-4}$ it is instead the full time-domain ceiling $T_j/m$. The short-pulse examples have a smooth angular energy profile in the limit and need no beams. We quantify the transition near zero duration and allow a bounded mismatch in the shear constraint. These are theorems about radiation data and the balance equation. They give necessary conditions on a proposed class of vacuum spacetimes. Realization of all extremizers as global spacetimes is open.

## 1. Two uses of the same news

The Bondi news determines two angular profiles. Its time integral gives a shear change, while the integral of its squared magnitude gives an energy distribution. For some boundary conditions the energy distribution itself determines the required shear change. A pulse must then supply both profiles in the available time. What are the most directional energy distribution and the greatest integrated memory compatible with that requirement?

We use geometrized units, probability area $d\omega=d\Omega/(4\pi)$ on the round unit sphere, and smooth real symmetric trace-free tangent tensors $N(v,n)$ supported in one interval of length $T>0$ in the specified rest frame. Define
$$
 S(n)=\int N(v,n)\,dv,\qquad I(n)=\tfrac18\int|N(v,n)|^2\,dv,\qquad
 m=\int I\,d\omega>0,\qquad \int n I\,d\omega=0.                                \tag{1}
$$
The tensor norm is the full Frobenius norm. With $D$ the sphere connection and $\Delta$ the nonpositive Laplacian, let
$$
 \Delta(\Delta+2)\alpha=4(m-I),\qquad P=2(D^2\alpha)^{\rm tf},\qquad B=S-P.          \tag{2}
$$
The first two moments in (1) ensure solvability. The freedom in the monopole and dipole of $\alpha$ does not affect $P$. Equivalently $P$ is electric parity and $D^A D^B P_{AB}=4(m-I)$. Reversing the shear sign throughout gives the outgoing convention for matched constant mass aspects.

The main case is **$B=0$**. For robustness we permit $\|B\|_\infty\le 2\sqrt2\,m\beta$ with $\beta\ge0$. Put
$$
 \eta=m/T,\qquad \rho=I/m,\qquad d\mu=\rho\,d\omega,\qquad
 \lambda+\eta(\lambda-\beta)_+^2=1,\qquad a=\lambda/2.                           \tag{3}
$$
Use the unique $\lambda\in(0,1]$. All suprema below range over smooth news with exactly the indicated energy, support bound, vanishing dipole and mismatch budget. Approximating sequences may vary without a common derivative bound.

One motivation is [OpenAI, *Vacuum gravitational collapse II*](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-II-Gravitational-radiation-and-the-endpoints-of-null-infinity-December-30-2026/paper.pdf), equation (17.11), Theorem 16.2, Proposition 19.1 and Corollary 19.5. There (2) governs the leading directional term at spatial infinity for radiation prescribed in the past. The stronger falloff (1.2) on its recovered slices in its specified charts is equivalent to $B=0$. Lemma 17.4 constructs families preserving angular profiles near reference data. Here we optimize over profiles. The support restriction is imposed **after** choosing the rest frame. A Lorentz transformation of an interval can give direction-dependent cuts.

The closest optimization comparison we found is [*Law Zero II*](https://doi.org/10.5281/zenodo.25689861), December 27, 2026. We refer to that manuscript as LZ. Theorem 3 gives the sharp squared-memory ceiling for arbitrary balanced probability measures. Theorem 5 uses an integrated angular profile for the recoil problem. Theorems 6–9 optimize memory at fixed angular information deficit. Theorem 11 gives the minimum common duration for prescribed smooth positive flux and shear, and Theorem 13 treats prescribed shear and a final mass aspect. Appendix E explicitly notes the possible need for unbounded duration when approaching measure endpoints. Our constraint fixes the pulse length and energy *before* varying both the flux and its associated shear. This leads to a new envelope and, for the short pulses, a different extremal mechanism.

## 2. Main results

**Theorem 1 (directional moments).** Fix any unit vector $v$ in space. For every continuous convex $f$ on $[-1,1]$,
$$
 \int f(v\cdot n)\,d\mu(n)\ \le\
 (1-\lambda)\int_{-1}^1 f(t)\,\frac{dt}{2}+
 \frac{\lambda}{2}\big(f(1)+f(-1)\big).                                     \tag{4}
$$
One sequence of smooth pulses approaches equality for all such $f$ for a fixed $v$. In particular the largest quadrupole $\int(3(v\cdot n)^2-1)\,d\mu/2$ has supremum $\lambda$. When $B=0$, a measured positive quadrupole $q<1$ requires
$$
 T\ \ge\ \frac{m q^2}{1-q}.                                                 \tag{5}
$$
This is the infimum even for prescribing that moment exactly. With a mismatch budget the numerator becomes $m(q-\beta)_+^2$.

**Theorem 2 (narrow beams).** Write $F(c)$ for the supremum of $\mu\{|v\cdot n|\ge c\}$, $0<c<1$. If $\beta<1$, then with $\ell=4\eta(\lambda-\beta)$,
$$
 F(1-\delta)=\lambda+a\ell\,\delta\log(1/\delta)+O_{\eta,\beta}(\delta),
 \qquad \delta\downarrow0.                                                 \tag{6}
$$
For zero mismatch $a\ell=2(1-\lambda)$. Section 5 gives an exact formula by ordinary differential equations for all sufficiently small $\delta$ and an elementary upper bound for every aperture. Section 11 gives the exact rule at all apertures and the threshold for full concentration. For $\beta\ge1$ one can put all the energy in the two caps. The logarithmic term in (6) matters because cap indicators are outside the convex class in (4).

For the memory question set
$$
 Q(\eta,\beta)=\sup \int \frac{|P|^2}{8m^2}\,d\omega.                           \tag{7}
$$
At $B=0$ this uses the actual shear jump. Otherwise it uses the electric tensor required by the flux in (2). In the normalization of LZ Theorem 3 the corresponding statistic is $8Q$.

**Theorem 3 (duration and memory).**

1. For every $\eta>0$ one has $Q\ge\lambda^2$. Equality holds for $\eta(1-\beta)\le 1216/2025$, in particular whenever $T\ge 5m/3$. For these long pulses, the only maximizing energy measures in the weak closure are the mixtures in (4), on the sphere itself, up to rotation.
2. For $\beta=0$ one always has $Q(\eta,0)\le\min(1,1/\eta)$. There are strictly increasing $\eta_j\sim j^4$ tending to infinity with
$$
 Q(\eta_j,0)=1/\eta_j>\lambda(\eta_j,0)^2.                                   \tag{8}
$$
The limiting energy densities and required shears giving (8) are smooth. The supremum is approached by smooth news.
3. Uniformly as $\eta\to\infty$,
$$
 0\le 1-\eta Q(\eta,0)\le C\eta^{-5/8}.                                     \tag{9}
$$
By comparison, $1-\eta\lambda(\eta,0)^2=\lambda(\eta,0)\sim\eta^{-1/2}$. Thus the energy distributions that attain (4) in the limit are strictly suboptimal for squared memory at all sufficiently short durations. We do not determine $Q$ at every intermediate duration or claim optimality of the error exponent in (9).

As an example, $T=4m$ permits a maximal quadrupole approaching $0.82843$ and gives $Q=0.68629$ to five decimals. A quadrupole of $0.95$ requires at least $18.05m$ of support when $B=0$. No comparison with a specific binary source or stellar collapse is implicit in these statements.

## 3. Which energy measures are admissible?

We reduce the time dependence exactly in weak closure. In an orthonormal dyad write
$$
 e(n)=\frac{P_{11}(n)+i P_{12}(n)}{2m},\qquad
 |e(n)|^2=\frac{|P(n)|^2}{8m^2}.
$$
The complex coordinate depends on the dyad, while its magnitude does not. We also write $e_\mu$ to emphasize the linear operator on the energy distribution.

**Lemma 4.** The weak closure of the energy measures is precisely the balanced probabilities on the sphere satisfying the measure inequality
$$
 d\mu\ \ge\ \eta(|e_\mu|-\beta)_+^2\,d\omega.                               \tag{10}
$$
The integral of $|e_\mu|^2$ is continuous under weak convergence of balanced probabilities.

*Proof.* First specify the operator even for measures. In a dyad at $n$ write $\varphi_n(p)$ for the azimuth of $p$. At almost every $n$,
$$
 e_\mu(n)=-\int (1+n\cdot p)\exp(2i\varphi_n(p))\,d\mu(p).                    \tag{11}
$$
This is the usual transverse projection form of the memory kernel, as in LZ §5 and Appendix D, with the incoming sign. To verify constants put $z=n\cdot p$ and $k(z)=(1-z)\log(1-z)$. Then $(\Delta+2)k=1+3z+2\log(1-z)$. Since $\Delta\log(1-z)=\delta_p-1$ relative to probability area, $\Delta(\Delta+2)k=2(\delta_p-1-3z)$. The point mass follows by integrating the radial derivative on shrinking circles. Thus $\alpha=-2m\int k\,d\mu$ solves (2). Differentiating twice and taking the trace-free part, $k''=1/(1-z)$ and $|\nabla z|^2=1-z^2$ give (11). The first derivative of $k$ on the sphere tends to zero at the pole, so no extra point term occurs in its Hessian. This computation uses the same flux-to-shear relation as the supertranslation formula in [Strominger and Zhiboedov](https://arxiv.org/abs/1411.5745), §3.

At every $n$ other than atoms of the limiting measure the bounded kernel in (11) is continuous almost everywhere for that measure. The antipodal value is zero. Thus weak convergence gives pointwise convergence at almost every $n$, then convergence in every finite $L^p$ by bounded convergence. Also $|e|\le\int(1+n\cdot p)d\mu(p)=1$.

Time Cauchy–Schwarz gives $|S|^2\le8TI$. Under the mismatch bound this implies (10), which persists under weak convergence. For sufficiency, average over rotations with a smooth approximate identity on the rotation group. Equation (10) is preserved by covariance, linearity and convexity of the pointwise squared positive part of the excess norm. The mass and dipole are preserved. Mix in a small fraction $\epsilon>0$ of the uniform law. The new density is positive and (10) now has slack at least $\epsilon$, by convexity. The required tensor $P$ is smooth by the elliptic equation.

For this density a continuous choice of $S$ is obtained by removing from $P$ a vector along it of length $\min(|P|,2\sqrt2 m\beta)$, with zero output at $P=0$. This minimizes the needed norm at every point. It gives $|S|^2<8TI$. If $\beta>0$, move this tensor slightly toward $P$ and approximate smoothly with uniform error small enough to keep the strict time inequality and mismatch bound. For $\beta=0$ use $S=P$ directly.

We recall the time construction from LZ Theorem 11. Choose a smooth scalar time function $f_0$ compactly supported inside the interval with integral one and squared norm $d_0$ arbitrarily close to $1/T$ by tapering a constant. Then $8I-d_0|S|^2>0$. Choose finitely many smooth trace-free sections $A_j$ with $\sum_j |A_j|^2=1$, for instance by projecting a fixed orthonormal basis of ambient symmetric matrices onto each rank-two trace-free tangent tensor space and dividing by $\sqrt2$. Use smooth compactly supported orthonormal time functions $f_j$, each orthogonal to $1$ and $f_0$. The field
$$
 N=f_0 S+\sqrt{8I-d_0|S|^2}\sum_j f_j A_j
$$
has exactly the requested shear and flux. Removing the smoothing and mixing in the limit proves the lemma. $\square$

The argument also gives existence for any smooth positive $\rho$ satisfying (10) strictly, without the smoothing or mixing step. The allowance for weak limits in the lemma is important. For instance a smooth, compactly supported, nonzero pulse cannot saturate the time Cauchy–Schwarz inequality on every active ray, since it would be constant in time there.

## 4. The projection comparison

The admissible set (10) is convex and rotation invariant. Average about the selected axis. This leaves every projected moment unchanged. Write $x=v\cdot n$ and $p(x)=1-x^2$. For a smooth zonal density define
$$
 g(x)=\int_x^1(t-x)(\rho(t)-1)\,dt,\quad
 g''=\rho-1,\quad g(\pm1)=g'(\pm1)=0.                                      \tag{12}
$$
The conditions at the left endpoint use the mass and dipole. A zonal potential satisfies
$$
 \Delta(\Delta+2)\alpha=[p^2\alpha'']'',\qquad
 P_{\theta\theta}^{\rm orth}=p\alpha'',\qquad P_{\theta\phi}^{\rm orth}=0.
$$
Hence $p^2\alpha''=-4mg$ and $e=-2g/p$ in the meridional frame. These formulas follow by differentiation, or by the integrated angular profile of LZ §7. The time constraint becomes the nonlinear inequality
$$
 g''\ge \Phi(g/p)-1,\qquad \Phi(z)=\eta(2|z|-\beta)_+^2.                      \tag{13}
$$
The function $g_*(x)=a p(x)$ obeys equality by (3) and has the same endpoint values. If $g-g_*$ has a positive interior maximum when $\beta<1$, its second derivative there is at least $\Phi(g/p)-\Phi(a)>0$, a contradiction. For $\beta\ge1$, $g''\ge-1$ already gives $g\le p/2$. Thus $g\le g_*$ in all cases.

Integrate against $f''/2$ for a smooth convex $f$. Equation (12) gives
$$
 \int f\,d(\mu_v-dx/2)=\tfrac12\int_{-1}^1 f''g\,dx,
$$
where $\mu_v$ is the projection. Replacing $g$ by $ap$ and integrating by parts gives (4), which extends to continuous convex functions by uniform approximation.

The limiting model producing $g_*$ is
$$
 d\mu_*=(1-\lambda)d\omega+
         \tfrac{\lambda}{2}(\delta_v+\delta_{-v}).                            \tag{14}
$$
It has $|e|=\lambda$ almost everywhere by (11), and its diffuse part meets (10) exactly. Lemma 4 proves sharpness of (4) and the lower bound on $Q$ in Theorem 3. Equality for a strictly convex quadratic forces $g=g_*$, including for a limiting measure by (12) with the projected measure in place of the density. The projected energy then has the indicated endpoint atoms. In fact any measure attaining this quadratic equality is (14) itself. The meridional component of its averaged $e$ has magnitude $\lambda$ on each interior latitude. When $\beta<1$, Jensen in (10) is equality on almost every latitude, with strict convexity at this nonzero output outside the radius $\beta$. Thus the full field agrees almost everywhere with its zonal average. Its double divergence recovers the density and singular measure together via (2). For $\beta\ge1$, the two atoms already have total mass one.

Solving $q\le\lambda$ for the support bound gives (5) and its extension. For any larger positive duration choose a smooth approximation to (14) with moment above $q$, then mix the energy with the uniform law to bring the quadrupole exactly to $q$. This retains strict slack in (10) for smooth profiles and supplies smooth news by Lemma 4. This proves Theorem 1.

## 5. Finite cap concentration

For the symmetric pair of caps we may also average over reversal of the axis, obtaining an even density. Work on $0\le x\le1$ with the probability law of $|v\cdot n|$. For a smooth profile the fraction in the caps is
$$
 \int_c^1 \rho(x)\,dx=1-c-g'(c).                                            \tag{15}
$$
For measures replace the derivative by the left derivative to include any ring at $c$. More precisely for an even lift of a measure $\nu$ of $|v\cdot n|$ one has
$$
 g(x)=\int_{[0,1]}(t-x)_+\,d\nu(t)-(1-x)^2/2,\qquad 0\le x\le1.               \tag{16}
$$
The second derivative of the even extension counts positive jumps of $g'$ as energy. At the equator the mass of $\nu$ is $g'(0+)$, and at the pole it is $-g'(1-)$. Formula (16) follows also by approximation in (12).

If $\beta\ge1$, take a smooth even density supported inside the caps and use zero integrated shear. This is possible with a square of a smooth bump for the density and orthonormal zero-mean pulses as in Lemma 4. The mismatch budget suffices since $|e|\le1$.

Suppose now $\beta<1$. Set $w=ap-g\ge0$. Convexity of $\Phi$ at $a$ gives
$$
 w''\le\ell w/p,\qquad w'(0)=0,\qquad \ell=\Phi'(a).
$$
For the solution $\psi''=\ell\psi/p$, $\psi(0)=1$, $\psi'(0)=0$, the Wronskian $w'\psi-w\psi'$ is nonincreasing. The positive increasing $\psi$ satisfies $\psi'(c)/\psi(c)\le\ell\operatorname{arctanh} c$ by integration. Since $g(c)\ge-(1-c)^2/2$ by (16), (15) gives the all-aperture bound
$$
 F(c)\le 1-c+\lambda c+
 \ell\big(a p(c)+(1-c)^2/2\big)\operatorname{arctanh}c .                     \tag{17}
$$
One may take the minimum with one. Its expansion gives the upper half of (6).

### A matching construction

Solve
$$
 g''=\Phi(g/p)-1,\qquad g'(0)=0,\quad g(c)=0,\quad 0\le g\le ap             \tag{18}
$$
on $[0,c]$. For existence replace $\Phi$ temporarily by $\Phi_+(z)=\eta(2z-\beta)_+^2$ and minimize the integral of
$$
 \tfrac12 g'^2+\int_0^{g(x)}[\Phi_+(u/p(x))-1]\,du
$$
with the specified right endpoint. Coercivity follows from the fixed endpoint and the lower bound $-|g|$ on the potential. Weak compactness in $H^1$ and uniform compactness give a minimizer, and the first variation gives a classical solution with the natural left condition. Comparison with $0$ and $ap$ gives the bounds, since the nonlinearity is nondecreasing. One can reflect evenly to treat the left endpoint, or integrate the difference against its positive part. Thus the original equation holds.

Continue by zero on $[c,1]$. The jump of $g'$ at $c$ is nonnegative, and (16) gives a balanced probability satisfying (10), including a possible ring at the cap edge. For this construction $w''=\Phi(a)-\Phi(g/p)\ge0$, $w(0)\ge0$, $w'(0)=0$ and $w(c)=ap(c)$. Since $\Phi'$ is Lipschitz with constant $8\eta$,
$$
 \ell w/p-4\eta w^2/p^2\le w''\le\ell w/p.
$$
In integrating the lower bound, replacing $w(x)$ by $w(c)$ in the linear term costs at most
$$
 \ell^2 w(c) \int_0^c \operatorname{arctanh}^2 x\,dx=O(w(c)).
$$
Indeed $w'(x)\le\ell w(c)\operatorname{arctanh}x$, then integrate twice and interchange the order. The quadratic term costs $O(w(c)^2/(1-c))=O(1-c)$ since $p(x)\ge1-x$. Thus
$$
 w'(c)=a\ell p(c)\operatorname{arctanh}c+O(1-c).
$$
For a smooth lower bound use the construction at $c'=c+(1-c)^2$ and approximate the resulting law by Lemma 4. The open set $|v\cdot n|>c$ captures the full ring at $c'$ in the lower limit. In (15) evaluated at $c'$ the change in the leading expansion is $O(1-c)$. This proves (6).

### Exact optimum for sufficiently narrow caps

We give a way of evaluating the sharp fraction without an unspecified asymptotic remainder. For fixed $\eta,\beta$ as above and $c$ sufficiently near one, solve the equality in (13) backwards from $g(1)=g'(1)=0$ on $[c,1]$, obtaining $g_e$. Set $b_c=g_e(c)$. Solve the equality on $[0,c]$ with $g_i'(0)=0$, $g_i(c)=b_c$, choosing the branch described below. Then
$$
                         F(c)=1-c-g_i'(c).                                 \tag{19}
$$
In contrast with (18), the outside of the cap edge now affects the boundary value.

To justify the exterior solution let $t=1-x$. With $g(1-t)=t^2 f(t)$ the integral equation is
$$
 f(t)=\int_0^1(1-u)\left[\Phi\left(\frac{tu f(tu)}{2-tu}\right)-1\right]du.
$$
It is a contraction on the unit ball of continuous functions for small enough $1-c$, by local Lipschitz continuity. In particular $-(1-x)^2/2\le g_e(x)\le0$ and $g_e'(c)>0$, since the second derivative is negative.

Choose any $\gamma$ with $\beta/2<\gamma<a$. For the interior seek
$$
 b_c+\gamma(c^2-x^2)\le g_i(x)\le ap(x).                                    \tag{20}
$$
Use the preceding minimization with right endpoint $b_c$ and integrand derivative in the potential replaced by
$$
 \Phi_+(u/p)+\Phi_+(-\max(u,b_c)/p)-1 .
$$
The second term is uniformly $O((1-c)^2)$ since $p\ge p(c)$, and vanishes for $u\ge0$. Its primitive from zero has magnitude bounded by $C|u|$, so existence still follows by the direct method. Comparison using only the nondecreasing first term gives (20). For the lower bound use $2\gamma+\Phi(\gamma)<1$ and absorb the small second term. For the upper bound the second term has the favorable sign. This removes the truncation. At $c$ the lower comparison touches and gives $g_i'(c)\le-2\gamma c$. Thus the jump to $g_e'$ is positive. Combining the solutions gives an admissible law by (16).

For optimality let $G$ come from any smooth competitor, averaged as above. On either interval, for $d=G-g$ relative to the corresponding constructed function,
$$
 d''\ge Vd,\qquad V=\Phi'(g/p)/p.
$$
In the exterior $V\ge-4\eta$ by $|g_e|\le(1-x)^2/2$. Let $u''=Vu$, $u(c)=0$, $u'(c)=1$. It is positive through $1$ after $c$ by comparison with the constant lower potential for a short interval. Integrating $u(d''-Vd)\ge0$ gives $d(c)\ge0$ because $d(1)=d'(1)=0$.

In the interior let $u''=Vu$, $u(0)=1$, $u'(0)=0$. We claim $u>0$ through $c$ and $u'(c)>0$. By (20), $V$ is bounded below by a positive constant on a fixed short initial interval, and is nonnegative up to a terminal layer of length $O((1-c)^2)$. Indeed $g<0$ requires $\gamma(c^2-x^2)<|b_c|$. On that layer $V\ge-4\eta$ since $g\ge b_c$ and $p\ge1-c$. The logarithmic derivative $y=u'/u$ satisfies $y'=V-y^2$. It becomes uniformly positive on the initial interval and remains bounded below by a positive constant up to the terminal layer by comparison with $y'=-y^2$. Comparison with $y'=-4\eta-y^2$ keeps it positive across that layer. This proves the claim. The Wronskian inequality now gives
$$
 G'(c)-g_i'(c)\ge (G(c)-b_c)\,u'(c)/u(c)\ge0 .
$$
Equation (15) supplies the upper bound in (19).

For uniqueness within (20), the difference of two solutions obeys the homogeneous linear equation with $V$ replaced by the averaged derivative along their segment. The same positivity proof applies. A solution with Neumann condition at zero and value zero at $c$ must therefore vanish. Continuous dependence within this branch follows by compactness and uniqueness, since for $c$ varying near a fixed $c<1$ the equations have bounded right sides, and one can rescale each interval to unit length. Approximate the joined law at $c'>c$ by smooth pulses and then send $c'$ down to $c$ as in the proof of (6). This gives the reverse bound in (19).

## 6. Why the long-pulse memory bound is sharp

We now optimize over **all** angular laws with zero dipole. An axial average could decrease the quantity to be maximized. Instead we choose an angular test function by solving an adjoint equation.

Write $E$ for integration against probability area. First take $\beta<1$. Put
$$
 h=\eta(\lambda-\beta),\qquad h(1+h)=\eta(1-\beta),\qquad h\le19/45 .
$$
It suffices first to study measures with $E|e|^2=\lambda^2$. Define
$$
 w=|e|/\lambda,\qquad v=w^2-1,\qquad a(n)=1+w(n),
$$
reusing the letter $a$ locally. In particular $E v=0$. Choose a measurable unit phase $z(n)$ giving $\operatorname{Re}(\bar z e)=|e|$, with any choice where $e=0$. Let
$$
 \begin{split}
 K(n,p)&=(1+n\cdot p)\big(1+\operatorname{Re}(\bar z(n)e^{2i\varphi_n(p)})\big),\\
 \mathcal B(n,p)&=K(n,p)-1,\qquad
 (\mathcal B f)(n)=\int\mathcal B(n,p)f(p)\,d\omega(p).
 \end{split}
$$
Then $K\ge0$, and each row has mean one and variance one by azimuthal integration. In (10) use the supporting line of the convex function $u\mapsto(\sqrt u-\beta)_+^2$ at $\lambda^2$. Thus $d\mu\ge(1-\lambda+h\lambda v)d\omega$. The dipole and (11) give $1-|e(n)|=\int K(n,p)\,d\mu(p)$ almost everywhere. We obtain
$$
            w-1\le-h\mathcal B v,\qquad
            v+h a\mathcal B v\le0.                                      \tag{21}
$$

### The size of a possible deviation

The real $L^2$ operator norm obeys $\|\mathcal B\|^2\le5/18$. In fact the kernel $n\cdot p$ acts by $1/3$ on degree one and vanishes on other degrees. The spin term vanishes on degrees zero and one by azimuthal integration. On the higher harmonics the complex operator before phase and real projection is the negative of (11). Its squared norm on degree $l$ is
$$
                          \frac4{(l-1)l(l+1)(l+2)}\le\frac16 .
$$
Indeed by (2), integration by parts gives $\int |P|^2d\omega=2\int\alpha\Delta(\Delta+2)\alpha\,d\omega$. Insert a finite harmonic sum for the input and use the eigenvalues of $\Delta$. This works for signed mean-zero, dipole-free inputs by linearity. Passing to $L^2$ by density gives the estimate. Finally use Cauchy–Schwarz on the two orthogonal input spaces, giving $1/9+1/6=5/18$.

Given an upper bound $M$ for $a$, put $\theta=(5/18)h^2M^2$. Initially $M=109/45$ works since $|e|\le1$ and $1/\lambda\le1+h$. Set $V=E v^2$, $D=E v_+=E v_-$. Equation (21) gives
$$
 E v_+^2\le\theta V,\qquad (1-\theta)V\le D,\qquad
 D^2\le(1-D)\theta V .
$$
For the middle estimate use $0\le v_-\le1$. The final inequality uses Cauchy–Schwarz on the positive set, of area at most $1-D$. Thus $D\le\theta$ and $V\le\theta/(1-\theta)$. By (21) and the unit row variance, $a\le 2+h\sqrt{V}$. Substitution first with $M=109/45$ gives $a\le16/7$. Repeating with $16/7$ gives $a\le9/4$. Henceforth take $M=9/4$, so $hM\le19/20$.

### A positive adjoint test

For $0\le t\le h$ solve
$$
              F_t=1-t\mathcal B^*(a F_t).                               \tag{22}
$$
The right side is a uniform contraction on real $L^2$ by the previous bound. The solution has $E F_t=1$ since $\mathcal B1=0$. It is continuous in $t$ in $L^2$. In fact the solutions have continuous representatives varying continuously in the uniform norm, since $\mathcal B^*$ maps $L^2$ boundedly into continuous functions. For this use the bounded kernel and continuity of each column as an $L^2$ function of the row index, by dominated convergence off the two exceptional directions.

We claim $F_t>0$. Since $F_0=1$, a first zero would give $t>0$ and $p$ with $F=F_t\ge0$, $F(p)=0$. Put $x=n\cdot p$ and $y=tM$. We have $F\le1+y$ by $K\ge0$. Moreover
$$
 E[x(F+t a F/3)]=0,\qquad 1\le t E[(1+2x)a F].
$$
The first assertion follows by testing (22) against $x$, on which $\mathcal B$ acts by $1/3$. The second uses $\mathcal B(n,p)\le1+2x$. Subtract $2M/(1+y/3)$ times the first identity inside the last expectation, before the outer factor of $t$. The coefficient of $F$ becomes
$$
             M+(a-M)\left(1+\frac{2x}{1+y/3}\right).
$$
Since $1\le a\le M$, only the negative part of the parenthesis can increase the bound. Under area, $x$ is uniform on $[-1,1]$. Integrating that part with $F\le1+y$ gives
$$
             1\le y+\frac59\,\frac{y(1+y)(1-y/3)^2}{8(1+y/3)}<1.
$$
For the strict inequality, the fraction increases through $y=19/20$. For $0<y<1$ its logarithmic derivative is $1/y+1/(1+y)-2/(3-y)-1/(3+y)>0$. Substitution at $19/20$ bounds the full expression by $0.996$. This proves positivity.

Now integrate the second inequality in (21) against $F_h$. The integral of the left side equals $E v=0$ by (22). Positivity forces equality almost everywhere. The same contraction norm then gives $v=0$.

Consequently $|e|=\lambda$ almost everywhere. The same conclusion holds if $\beta\ge1$ at $E|e|^2=\lambda^2=1$ simply because $|e|\le1$. In both cases (10) leaves a residual balanced probability $\nu$ by $\mu=(1-\lambda)\omega+\lambda\nu$, with $|e_\nu|=1$ almost everywhere. Equality in the triangle inequality in (11) requires almost all source azimuths to coincide modulo $\pi$ for almost every sightline. By Fubini, almost every pair of source directions has parallel projections for almost every sightline. For a nonparallel pair this could occur only in its great circle. Thus the support lies on a single antipodal pair, with equal masses by the dipole. This recovers the unrestricted equality case of LZ Theorem 3 and proves uniqueness here.

Any measure giving strictly larger squared memory could be mixed with uniform area to give equality. This produces strict diffuse slack in (10), whereas the classified measures have none. Thus no such measure exists. The upper bounds $Q\le1$ and, at $\beta=0$, $\eta Q\le1$ follow from (11) and (10). The second can be much stronger for short pulses. We now show that it is sometimes exact.


## 7. Saturation by a smooth energy distribution

In the rest of the proof take $\beta=0$. Use the even zonal construction of §5, but aim for $\rho=4\eta (g/p)^2$ everywhere. This makes the time constraint exact. Starting at the pole put $t=1-x$, $P_0(t)=t(2-t)$ and $y(t)=-g(1-t)$. The desired initial problem on $[0,1]$ is
$$
 y''=1-4\eta y^2/P_0^2,\qquad y(0)=y'(0)=0.                              \tag{23}
$$
The condition for a smooth even continuation is $y'(1)=0$. Notice the negative sign in $g=-y$. This branch is quite different from $g=ap$ in §4.

The initial solution is smooth by the contraction in §5 with $y=t^2 f(t)$ and the sign reversed. Indeed for this quadratic right side the iteration also converges uniformly on a small closed complex disk in the space of holomorphic functions continuous on its closure. Thus $y=t^2/2+O(t^4)$ near zero. For $0<t\le1$ the energy
$$
 H=\tfrac12 y'^2+\frac{4\eta y^3}{3 P_0^2}-y,\qquad
 H'=-\frac{8\eta P_0' y^3}{3P_0^3}
$$
starts at zero and decreases strictly while $0<t<1$ and $y>0$. It prevents a first return to zero. It also gives $y/P_0\le\sqrt{3/(4\eta)}$ and $y'^2\le2y$, ensuring existence through $1$.

Let $b>0$ solve $4\eta b^2=1+2b$, and set $z=y-bP_0$. The subtracted parabola is an exact solution with the wrong initial derivative. Their difference satisfies
$$
 z''+Vz=0,\quad z(0)=0,\quad z'(0)=-2b,\quad
 V(t)=\frac{4\eta}{P_0(t)}\left(\frac{y}{P_0}+b\right)>0.                   \tag{24}
$$
Since $P_0'(1)=0$, the desired terminal condition is $z'(1)=0$. The continuous argument of $(-z',-z)$, starting at zero, increases strictly. Its derivative equals $(z'^2+Vz^2)/(z'^2+z^2)$ on $t>0$. The terminal angle depends continuously on $\eta>0$ by the local construction and ordinary continuous dependence. We claim that its asymptotic size is $\pi\eta^{1/4}$.

For this and the uniform estimate in §8 write
$$
 k=\sqrt{8\eta b}\sim2\eta^{1/4},\qquad w=z/b,\qquad
 w''+\frac{k^2}{P_0}w+\frac{k^2}{2P_0^2}w^2=0.
$$
Here $w\ge-P_0$. Set
$$
 U_2=\frac{k^2w^2}{2P_0},\quad U_3=\frac{k^2w^3}{6P_0^2},\quad
 E=\tfrac12 w'^2+U_2+U_3,\qquad
 E'=-\frac{P_0'}{P_0}(U_2+2U_3).
                                                                            \tag{25}
$$
In particular $w'^2/2+k^2 w^2/(3P_0)\le E\le E(0+)=2$. Thus $w/P_0\to0$ uniformly on any $[\epsilon,1]$, and $V/\sqrt\eta\to4/P_0$ there. By Sturm comparison the number of zeros in this interval divided by $\eta^{1/4}$ tends to
$$
                    \frac1\pi\int_\epsilon^1\frac2{\sqrt{t(2-t)}}\,dt.
$$
Indeed partition into short fixed intervals, bound the potential by its extrema there and count zeros of the constant-coefficient comparisons within an additive constant per interval. Then refine.

Near zero $V(t)\le C\sqrt\eta/t$ for large $\eta$ by the first energy bound. There are no zeros for $0<t< b$ when $b<1$, since $y\le t^2/2<bP_0$. Each dyadic interval $[r,2r]$ between $b$ and $\epsilon$ contributes at most $C(1+\eta^{1/4}\sqrt r)$ zeros by the same comparison. Their total is $O(\log\eta+\eta^{1/4}\sqrt\epsilon)$. Sending $\epsilon$ to zero gives the asserted angle asymptotic since the integral from zero equals $\pi$ before division by $\pi$ and the zero count differs from angle divided by $\pi$ by at most one.

For every sufficiently large integer $j$, take the first $\eta\ge1$ where the angle reaches $(j+1/2)\pi$. They form a strictly increasing sequence with $\eta_j\sim j^4$, without needing monotonicity of angle in the parameter. At these values $y'(1)=0$. Even continuation of $g(x)=-y(1-|x|)$ is smooth by uniqueness and even coefficients at $x=0$. At the poles $g$ vanishes quadratically, so $g/p^2$ and the recovered potential with $\alpha''=-4mg/p^2$ are smooth functions of $x$. Equation (23) gives $\rho=1+g''=4\eta(g/p)^2$. Its integral is one by the boundary derivatives, its dipole vanishes by symmetry and it satisfies (10) with equality. Lemma 4 now proves (8).

## 8. Approaching the ceiling at every short duration

The terminal derivative need not vanish at a prescribed $\eta$. We first bound it, and then correct its sign using only positive extra flux.

Write $h=P_0'/P_0$ in this section. For $E$ from (25) set $F=E-hww'/4$. Direct differentiation, using $(ww')'=2E-4U_2-5U_3$, gives
$$
 F'+\tfrac12 hF=-\tfrac34 hU_3
                 -(\tfrac14 h'+\tfrac18 h^2)ww'.                          \tag{26}
$$
For $t\ge t_0=C_{\rm start}/k^2$ with $C_{\rm start}$ a large absolute constant, $F$ is between $E/2$ and $2E$. Indeed $|ww'|\le C\sqrt t E/k$, $|h|\le C/t$, and $P_0\asymp t$. Also $|U_3|\le CE/(k\sqrt t)$ by (25) and $|h'|\le C/t^2$. Therefore
$$
 \left|\frac{d}{dt}\log\big(\sqrt{P_0}F\big)\right|
 \le C/(kt^{3/2}).
$$
The energy is strictly positive for $t>0$ by uniqueness in (24). Integrating gives a bounded factor, and $\sqrt{P_0(t_0)}F(t_0)=O(k^{-1})$. In particular on $[1/2,1]$,
$$
 |w'|\le C k^{-1/2},\qquad |w|\le C k^{-3/2},\qquad
 |y'(1)|\le C b k^{-1/2}.                                                  \tag{27}
$$

If $y'(1)\ge0$, reflect as above. Formula (16) gives an additional equatorial atom of size $y'(1)$ in the law of $|x|$. Off the atom the density is $\eta |e|^2$, so the total mass outside this compulsory density equals that atom.

If $y'(1)<0$, change $y'$ by $-J$ at $t_*=1-\pi/k$, where $J=K b/\sqrt k$ and $K$ is a fixed constant greater than twice the constant in the last inequality of (27). Continue (23) to $1$ with unchanged $y(t_*)$. The jump adds a **positive** ring of weight $J$ in (16). We show that the corrected solution $\widetilde y$ has
$$
 \widetilde y'(1)=y'(1)+J(1+o(1))>0.
$$
In the rescaled variable $s=k(t-t_*)\in[0,\pi]$ let $v=k(\widetilde y-y)/J$. It starts with $v(0)=0,v'(0)=-1$, where primes on $v$ use $s$. Subtraction of the two equations gives
$$
 v''+\left(\frac1{P_0}+\frac{w}{P_0^2}\right)v
            +\frac{J}{2kbP_0^2}v^2=0.                                    \tag{28}
$$
The linear coefficient tends uniformly to one by (27), the quadratic coefficient to zero. Ordinary continuous dependence along the bounded limiting solution gives $C^1$ convergence to $-\sin s$ on this full interval. Thus the derivative correction has the desired sign and size. The terminal reflection adds another positive atom of order $O(b/\sqrt k)$. In both cases all the remaining energy has density $4\eta (g/p)^2=\eta |e|^2$. The total energy is exactly one, since (16) recovers the normalization from $g(1)=g'(1)=0$ and accounts for the full jump at the center by the stated equatorial mass. Positivity and (10) hold. By Lemma 4,
$$
 1-\eta Q(\eta,0)\le O(b/\sqrt k)=O(\eta^{-5/8}).
$$
This proves (9) and completes Theorem 3.

## 9. Validated finite examples

The quantitative statements in this section use the accompanying Python script. It works with integer enclosures and rational series coefficients. The decimal diagnostics are rounded for display and the acceptance tests use the underlying bounds.

**Two caps covering one percent of the sky.** At $T=m$, $B=0$, $c=0.99$, the sharp energy fraction satisfies
$$
                     0.64614508<F(0.99)<0.64614509.                         \tag{29}
$$
The extremizer of the convex moments alone puts about $0.621854$ there. The elementary upper bound (17) gives $0.662416$ to six decimals. The finite cap correction can therefore be resolved without taking the angular radius all the way to zero.

We detail the hypotheses for (19) in this example. The exterior contraction holds on $t\le0.01$ since the quadratic correction has magnitude at most $4(0.01/1.99)^2$ on the stated unit ball, with twice this bound for its Lipschitz constant. We have $|b_c|\le0.00005$. Take $\gamma=0.2$ in (20), giving $2\gamma+\Phi(\gamma)=0.56$. The clipped negative correction is below $0.0001$ throughout. The lower barrier exceeds $0.14$ on $[0,0.5]$ and is positive through $0.985$. For the interior comparison the potential is at least one on $[0,0.5]$, nonnegative through $0.985$ and at least $-4$ on the rest. The exterior comparison is positive because the interval has length $0.01$ and the lower potential is $-4$. The same margins hold for all slightly larger $c$.

Two initial values for the interior equation at $x=0$ are
$$
                   0.30712916664,\qquad 0.30712916668 ,
$$
both with derivative zero. Their terminal values bracket $b_c$ by the interval checks. Their terminal slopes also bracket the desired slope. To see this, the difference between a shot $G$ and the desired solution $g_i$ solves the homogeneous equation with potential $4(G+g_i)/p^2$. The script checks $G\ge0.14$ on the first half, $G\ge0$ through $0.985$ and $G\ge-0.003$ elsewhere. Hence the same lower bounds for this potential work with $-32$ on the last interval. For a fundamental solution starting from one with zero derivative, the logarithmic derivative at $0.5$ is at least $\tanh(0.5)$ and at $0.985$ exceeds $0.36$. On the last interval the lower comparison $0.36-33(x-0.985)$ remains positive, since its derivative is at most $-32$ minus its square. Thus the sign of the endpoint difference agrees with that of the endpoint slope difference. This yields (29) via (19).

**Three short-pulse intervals.** For the solution of (23) the following pairs have opposite terminal derivative signs, so each interval contains a value attaining the ceiling in (8).

| Range of $m/T$ | Sign at left endpoint | Sign at right endpoint |
|---:|:---:|:---:|
| $[10,11]$ | $+$ | $-$ |
| $[67,68]$ | $-$ | $+$ |
| $[228,229]$ | $+$ | $-$ |

**Numerical certificate.** For (23) the analytic contraction for $y/t^2$ holds on the complex disk of radius $R=1/(4\lceil\sqrt\eta\rceil)$ for these values and $\eta=1$. Indeed the nonlinear term is bounded by $4\eta R^2/(2-R)^2$ on the unit ball before integration, and its Lipschitz bound is twice that. To start at $t\le R/2$ the script equates coefficients after multiplying by $t^2(2-t)^2$. For the degree $n$ polynomial for $y$, Cauchy's coefficient bound for $y/t^2$ bounds the two tails by $4t^2/2^n$ and $4(n+2)t/2^n$. The script uses $n=92$.

Thereafter each step uses Taylor's theorem with normalized derivatives through order 18. Write $u=y/p$ for the denominator appropriate to the step. Its Taylor coefficients follow from $pu=y$, and the differential equation gives each next coefficient of $y$ from the convolution for $u^2$. For the order 18 remainder the same recurrence is applied with the independent variable, value and first derivative enclosed on the entire step. For (23), $0\le y\le t^2/2$ and $|y'|\le t$ by the equation and energy bound. For the interior cap shots a first-exit estimate verifies $|G'|<2$ on each step by integrating the bound for $|G''|$ on the resulting value interval. The remainder for the derivative uses the same order 18 coefficient multiplied by 18. Arithmetic rounds outwards to integer multiples of a fixed small rational unit. This certifies endpoint signs and intervals, with the analytic comparison arguments above supplying the interpretation.

A separate floating-point diagnostic solves (22) with $t=19/45$ on 196 nearly uniformly spaced points for eight prescribed phase and amplitude fields. After 36 iterations the smallest entry exceeds $0.076$ and the errors in the mean and three first moments are below $0.00043$. These fields test the adjoint equation without requiring that the fields come from a radiation law.

An exact control explains why the norm and row statistics alone do not establish positivity. On the uniform product of 40 and 39 labels, write points as $(j,i)$ with $0\le j<40$ and $i$ cyclic modulo $39$. For row $(j,i)$ and column $(l,k)$ use $3$ if $l=0$ or $l-1\in\{i,i+1,i+2\}$ modulo $39$, and $-1/3$ otherwise. This artificial $\mathcal B$ has row mean zero and variance one, with $1+\mathcal B\ge0$. Its squared norm is below $5/18$. Indeed its column mean has mean square $9/39$, and after subtracting the column mean the remaining squared norm is at most $(10/3)^2\cdot9/(40\cdot39)$ by Cauchy–Schwarz on each triple. The two parts act on orthogonal inputs and have orthogonal outputs. Yet (22) with $a=2$ gives $F=1-2t\mathcal B^*1$ since the two label indices are independent. At $t=19/45$ this is negative on $l=0$. The spherical geometry in the first-zero argument rules out this behavior.

The Lean file checks fourteen auxiliary statements for §§1–9. These include a finite version of adjoint cancellation, the variance bound before division, dipole subtraction, the final polynomial inequality for positivity, the supporting-line remainder, the comparison parabola, coercivity, the energy correction identity (26) and the jump sign. The differential equations, measure arguments and interval program have not been formally verified.


## 10. Interpretation and limits

For a proposed solution with (2), observing a directional moment and the duration bounds the possible energy or forces a nonzero angular mismatch. For example, if the observed quadrupole is $q>0$, (3)–(4) imply
$$
 \frac{\|B\|_\infty}{2\sqrt2 m}
      \ \ge\ \left(q-\sqrt{\frac{T(1-q)}m}\right)_+ .
$$
The bound uses the integrated news and flux in a specified frame. Total energy alone, the unrestricted ceiling from LZ, and a measurement in a single detector direction do not supply this constraint.

The two optimizations use different information. Averaging around a chosen axis preserves each projected moment. A quadratic memory norm can shrink under that averaging, so §6 works without it and §§7–8 use axial symmetry only to construct lower bounds. At the special short durations the uniform-in-time limit uses essentially all available energy to produce the required shear. Its angular variation solves (23), explaining why a pair of beams ceases to be optimal for that objective.

The gravitational interpretation is limited to the balance law and the recovered spatial charts described in §1. In particular neither the singular measures nor their approximating smooth pulses are asserted to lie in the neighborhood of the reference geometry in *Vacuum gravitational collapse II*. We have imposed no further conditions on angular momentum, interior regularity, or existence of a regular remnant. Theorems 1–4 are unconditional within (1)–(3).

## 11. The optimal energy fraction at every aperture

The boundary calculation of §5 used a narrow cap to make two linear comparison functions positive. At a general aperture either one can lose the required sign. We now give a rule that changes the boundary data at the first such transition. It determines $F(c)$ for **all** $\eta>0$ and $0<c<1$, with just two one-parameter initial value problems. It also gives a simple sharp threshold for complete concentration.

Keep $\beta<1$, since the other case is immediate. Let $\delta=1-c$, $p(x)=1-x^2$, $P_0(t)=t(2-t)$, $a=\lambda/2$ and $\Phi(z)=\eta(2|z|-\beta)_+^2$ as before. Primes in each problem refer to its independent variable. Use the following two rules.

1. On $[0,\delta]$, starting at the pole, solve
$$
 Y''=\Phi(Y/P_0)-1,\qquad Y(0)=0,\quad Y'(0)=r,\quad w=\partial_rY .
 \tag{30}
$$
Decrease $r$ from $\lambda$ to zero, stopping first if $w(\delta)=0$. Write $b_e=Y(\delta)$ for the final shot.
2. On $[0,c]$, starting at the equator, solve
$$
 G''=\Phi(G/p)-1,\qquad G(0)=r,\quad G'(0)=0,\quad u=\partial_rG .
 \tag{31}
$$
Decrease $r$ from $a$ toward zero, stopping the first time either $G(c)=b_e$ or $u'(c)=0$.

**Theorem 4.** Both rules are well defined. With $G$ the final shot in (31), the exact supremum over smooth pulses is
$$
 F(c)=1-c-G'(c).
 \tag{32}
$$
A separate closed formula tells when this equals one, independently of duration. Namely
$$
 F(c)=1\quad\Longleftrightarrow\quad
 \beta\ge\max\left\{2c-1,\frac{c^2}{2-c^2}\right\}.
 \tag{33}
$$
For example, keeping all the energy inside the two caps covering one percent of the sky in the limit requires a mismatch budget of at least $0.98$. For an excluded equatorial band with $c=1/2$ the threshold is $1/7$.

### 11.1 The least attainable value at the cap edge

The equation at the pole is understood by integration. Put $Y(t)=t Z(t)$. Then
$$
 Z(t)=r+t\int_0^1(1-v)\{\Phi(Z(tv)/(2-tv))-1\}\,dv.
$$
On a sufficiently short initial interval this is a uniform contraction on a fixed ball containing all $0\le r\le\lambda$, with a continuously differentiable dependence on $r$ since $\Phi$ is $C^1$. Continue by the ordinary differential equation. The variation satisfies
$$
 w''=Vw,\qquad V=\Phi'(Y/P_0)/P_0,\qquad w(0)=0,\quad w'(0)=1.
$$
The possible $O(1/t)$ coefficient multiplies $w=O(t)$. At $r=\lambda$ we have $Y=aP_0$ and $w>0$ for positive $t$, since the potential is positive. Continue down the parameter as long as $w>0$ on $(0,\delta]$. Throughout that branch
$$
 rt-t^2/2\le Y(t)\le aP_0(t).
$$
The first bound follows by integration and the second by monotonicity in $r$. The quotient $Y/P_0$ stays bounded so continuation cannot fail. At a first loss of positivity $w$ cannot vanish at an interior minimum by uniqueness. It is positive uniformly near the pole in the sense $w(t)/t\to1$, uniformly in $r$. Thus the first zero must occur at $\delta$, with $w'(\delta)<0$. Otherwise we reach $r=0$.

For a smooth competitor write $d(t)=g(1-t)-Y(t)$. Convexity yields
$$
 d''\ge Vd,\qquad (wd'-w'd)'\ge0.
$$
The Wronskian starts at zero. If $w(\delta)=0$ it gives $d(\delta)\ge0$ immediately. Otherwise $r=0$, so $d(t)/w(t)$ starts at zero and is nondecreasing. In both cases $g(c)\ge b_e$. The uniform measure, with $g=0$, shows $b_e\le0$.

We will need the derivative at the join. For $\phi=-Y'$,
$$
 \phi''-V\phi=VY\,P_0'/P_0\ge0.
$$
Here $\Phi'(z)z\ge0$. The Wronskian $w\phi'-w'\phi$ has initial limit $r$ and increases weakly. When $w(\delta)=0$ this proves $\phi(\delta)\ge0$. Otherwise $r=0$ and $\phi/w$ starts at one since $Y''(0+)=-1$. The same conclusion follows. Consequently the exterior $Y(1-x)$ has **nonnegative** derivative at $c$.

### 11.2 The least attainable derivative at the cap edge

In (31) the variation solves
$$
 u''=Vu,\qquad V=\Phi'(G/p)/p,\qquad u(0)=1,\quad u'(0)=0 .
$$
Initially $G=ap$ and both $u$ and $u'(c)$ are positive. Continue while $u$ remains positive and neither stop has occurred. We have $r-x^2/2\le G(x)\le ap(x)$ as above. Since $p\ge p(c)>0$ there is no blowup. An interior first zero of $u$ is impossible by uniqueness. A first zero at $c$ would have $u'(c)<0$, forcing an earlier stop. Thus $u$ is positive even at the stop.

To see that a stop must occur by $r=0$, note that
$$
 (uG'-u'G)'=u\{\Phi(G/p)-1-(G/p)\Phi'(G/p)\}\le -u .
$$
The inequality is the tangent bound at zero. Thus $G/u$ decreases strictly on $(0,c]$. If $r=0$ we get $G<0$ there, so $V\le0$ and $u'(c)\le0$ already.

Put $b=G(c)$. For any smooth competitor the difference $d=g-G$ again has $ud'-u'd$ nondecreasing, starting at zero. Therefore
$$
 g'(c)-G'(c)\ge\frac{u'(c)}{u(c)}(g(c)-b)\ge0 .
$$
For the last step either the coefficient is zero or $b=b_e$. This proves the upper bound in (32). Applying the same inequality on the interior to $g=ap$ also gives $G'(c)\le-\lambda c$.

For sharpness, $b_e\le b\le ap(c)$. Choose a shot from (30) with $Y(\delta)=b$ between the final and initial parameter values. One exists by continuity. Its slope satisfies $Y'(\delta)\le\lambda c$. Indeed if $Y$ is nonnegative throughout, $aP_0-Y$ has nonnegative second derivative by $Y\le aP_0$ and starts with nonnegative slope. Otherwise at a downward crossing of zero we have $\phi=-Y'\ge0$. Thereafter $\phi/w$ is nondecreasing where $w>0$, by the same Wronskian calculation as in §11.1. This proves the slope bound also in that case, including a zero of $w$ at the endpoint by continuity. The shot with $r=0$ was covered directly in §11.1. Hence $Y(1-x)$ has derivative at least $-\lambda c$ at $c$. Thus joining to $G$ inserts a nonnegative ring. The exterior has nonpositive derivative at the pole. The equatorial derivative is zero. As in (16) the resulting profile defines a balanced probability satisfying (10). Indeed its absolutely continuous density is $1+g''$, with the jumps and pole mass accounted for separately. Integration back from the pole recovers (16).

For the smooth supremum there is no need to assume continuity of a shooting branch in the aperture. First mix in $\epsilon$ uniform area, leaving slack at least $\epsilon$ in (10). Move only the ring at $c$ symmetrically to latitude coordinate $c+\xi<1$, taking $\xi>0$ very small. The change of $g$ has magnitude at most $\xi$ and vanishes beyond $c+\xi$. Thus $g/p$ changes uniformly by at most $\xi/p(c+\xi)$ on the half interval. This uses (16), with the meridional formula recovered by smooth approximation off the atoms. The diffuse slack absorbs the change by continuity of $\Phi$. Approximate the modified measure by smooth news as in Lemma 4. The open caps capture the shifted ring. Letting $\epsilon$ decrease to zero proves (32).

The construction gives a maximizing measure whose only possible singular parts are an edge ring and the two poles. The diffuse part satisfies equality in (10) on both open intervals. This is an existence statement about an optimizer. Other optimizers are possible.

### 11.3 A closed test for all energy in the caps

If $F(c)=1$, weak compactness and upper semicontinuity of mass on closed sets give an admissible law putting all its mass there. Average as before. On $[0,c]$ its potential is $g=r-x^2/2$ with $r=E|v\cdot n|-1/2\ge c-1/2$. By (10), $|2r-x^2|\le\beta(1-x^2)$ throughout, including at the endpoints by continuity. At zero this implies $2c-1\le 2r\le\beta$. At $c$ we have $c^2-\beta(1-c^2)\le2r\le\beta$. This proves necessity in (33).

Conversely choose $\beta_0$ equal to the maximum on the right of (33). Use
$$
 g(x)=\begin{cases}
 (\beta_0-x^2)/2,&0\le x\le c,\\
 -k(1-x)^2/2,&c\le x\le1,
 \end{cases}
 \qquad k=\frac{c^2-\beta_0}{(1-c)^2}.
$$
The two pieces match and $0< k\le1$ since $2c-1\le\beta_0<c^2$. There is a positive ring at $c$ and density $1-k$ above it. On the interior $(\beta_0-x^2)/(1-x^2)$ decreases from $\beta_0$ to a number no smaller than $-\beta_0$. On the exterior the magnitude $k(1-x)/(1+x)$ only decreases. Thus $|e|\le\beta_0$ almost everywhere, and zero integrated shear suffices in the limit. The ring shift and smoothing argument proves sufficiency.

The boundary is sharp also for **attainment**. If $\beta>\beta_0$, increase $c$ slightly to $c'$ keeping strict slack in the budget. Use the last construction there. Apply small rotational smoothing supported inside the original caps. This preserves the dipole and the bound on $|e|$ by covariance. Approximate the square root of the resulting continuous even density uniformly by smooth even functions supported inside the caps, square and normalize. This preserves the required strict mismatch bound by (11). The time construction of Lemma 4 with the smooth factor itself in place of a square root gives smooth news with $S=0$ entirely inside the caps.

At equality smooth attainment is impossible. On the $2c-1$ branch equality forces the projected law of the absolute coordinate to be concentrated at $c$. On the other branch $2r=\beta_0$ and $2g(c)=-\beta_0 p(c)$. A smooth projected density vanishing below $c$ has $g'(c)=-c$ and vanishes to every order at $c$. But $(2g+\beta_0 p)'(c)=-2c(1+\beta_0)<0$, forcing a positive quadratic lower bound on that density immediately above $c$ by (10). This contradiction proves the claim.

### 11.4 Independent checks of the extension

Run `python3 challenge.py`. The first test reconstructs the integrated energy from the proposed ring and constant exterior density at 100 apertures, using exact fractions on both branches of (33). The second follows (30) and (31) by Runge–Kutta integration at two resolutions. It finds both kinds of stop in each problem. For the example of (29) it gives 0.646145081 at the finer resolution. The latter test is a numerical comparison. The interval proof of (29) remains the one in §9. Four further Lean proofs check the elimination leading to (33), the mass and moment of the proposed law and both mismatch inequalities. They do not assert existence of the shooting branches.
