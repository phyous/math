## Abstract

A proposed connection between entropy and fluctuations at a conformal interface led to a sharp question in classical gravity. In the symmetric single-scalar setting with a monotone profile the capacity coefficient is at most $c_{\rm eff}^2/c_{LR}$. Does this survive when a trajectory can bend in field space? In the coupled continuum replica response the answer is no. We construct smooth exact two-scalar walls whose response is more than 2.8 times that value, with a positive lower spectral gap in the reduced stability test. Varying just a transverse second derivative of the potential moves the response across the proposed ceiling at fixed geometry, fields, entropy and transmission. For a whole class of fixed geometries, including every nondegenerate massless Janus warp factor, the ceiling can be exceeded with arbitrarily small total turning angle.

There is still a universal upper bound. For symmetric walls with equal asymptotic central charge $c$, write $s=c_{\rm eff}/c$ and $B=c/c_{LR}$. We prove
$$
 \frac{c_{\rm cap}}{c s^2}<
 B+\mathcal K (B-1),\qquad
 \mathcal K=\frac{\pi\Gamma(1/4)^2}{4\Gamma(3/4)^2}-1
 =5.875185818\ldots .
 \tag{1}
$$
The constant cannot be decreased, even for smooth two-field backgrounds with a fixed lower bound on the reduced gap. The proof controls the entire angular spectrum from its lower edge. The background construction and inequalities for the linear response are unconditional mathematical statements. Identifying that response with entanglement in a dual theory requires the classical replica assumptions specified below.

## 1. Which upper bound is at issue?

For a cut ending at an interface, let $c_{\rm eff}/6$ and $c_{\rm cap}/6$ multiply the logarithm of scale separation in the mean and variance of $-\log\rho$, respectively, for the reduced state $\rho$. Energy transmission is encoded by $c_{LR}$. The [question of Kusuki, Suzuyama and Tang, Eqs. (3)–(4)](https://arxiv.org/abs/2610.02309) concerns a **lower** bound $c_{\rm cap}\ge c_{\rm eff}$. Their Eq. (12) treats pure-tension branes. [Basu and Jejjala, Eqs. (3)–(4), (8)–(13) and Supplements S3–S5](https://arxiv.org/abs/2611.29699) prove both lower and upper bounds in a class of smooth holographic interfaces with one monotone scalar. Their upper bound reads $c_{\rm cap}/(c s^2)\le B$.

Two later public analyses address the coupled response on turning trajectories. [Qian, §§1.2–1.4 and Example 2.1](https://github.com/QingyunQian/OpenProblemHunter/blob/e8cdd173f2d021fc93f2fab101a7af0d76a31c5b/problems/PC-090143-conformal-interface-capacity/proof.md) gives the radial equations, the Schur complement and its monotonicity. The example shows a numerical excess of about 11.2% over the extrapolated upper bound, with stability tested on finite grids. [Yu and Qian, Part II, Eqs. (9)–(15)](https://github.com/hmyuuu/OP/blob/3deb22ab30c6a6197b7119c3d68cf90c06e7dc1a/problems/PC-090143-interface-entropy-capacity-bounds/proof.md) give the angular energy formulation, a lower bound and conditions sufficient to retain the single-field ceiling. In particular there is a distinction between positivity of a bare normal block and positivity of the coupled stability operator. Both works concern [Physics Commons problem 90143](https://github.com/OpenRSI-Foundation/physics-commons/issues/1783).

We take their continuum equations as the starting point. Our contributions are the sharp replacement (1) under the coupled stability condition, an analytic counterexample to the **extension** of the single-scalar ceiling and a family crossing it at fixed background. We do not certify the earlier numerical example. The one-scalar theorem and the proposed lower bound are unaffected.

## 2. Wall and response conventions

Use unit AdS radius on both ends and a finite number of canonical real scalars in a flat target. With radial coordinate $r$ and a prime denoting $d/dr$, take
$$
 ds^2=dr^2+f(r)(dv^2+\cosh^2 v\,d\tau^2),\qquad
 f=e^{2A},\qquad \phi'=qT,\quad |T|=1,\quad \Phi=q^2>0 .
$$
Here $\tau$ is logarithmic scale. Assume $f$ is even, has its minimum at zero, grows as a positive multiple of $e^{2|r|}$ at either end and $A'\to\pm1$. The background equations are
$$
 \Phi=1/f-A'',\quad
 V(\phi)=-1/f-A''-2(A')^2,\quad
 \phi''+2A'\phi'=\tfrac12\nabla V .
 \tag{2}
$$
In an orthonormal frame normal to the curve with zero rotation among the normals, write $T'=\sum_i\kappa_i N_i$, $N_i'=-\kappa_i T$. Let $V_{NN}$ denote the normal Hessian. Set
$$
 s=\sqrt{f(0)},\qquad B=\int_0^\infty\frac{dr}{f},
 \qquad m=B-1=\int_0^\infty\Phi\,dr>0 .
 \tag{3}
$$
The last equality follows by integrating (2). We exclude the degenerate zero-speed case. These parameters agree with the entropy and transport conventions in Basu and Jejjala, Eq. (8), using the [thick-wall transport formula of Bachas et al., Eqs. (2)–(4)](https://arxiv.org/abs/2212.14058).

### The radial problem

Use real Hilbert spaces. Let $K$ be the scalar energy, $M$ the mass form and $\mathcal E$ the completion of compactly supported smooth scalar functions in the $K$ norm,
$$
 K[z]=\int_{\mathbb R}\frac{|z'|^2}{\Phi}\,dr,\qquad
 M[z]=\int_{\mathbb R}\frac{|z|^2}{f\Phi}\,dr .
 \tag{4}
$$
We also use $M$ for the positive self-adjoint operator in $\mathcal E$ from closing this second form on test functions. The form is closable since energy convergence implies uniform convergence, as seen below, and the density in $M$ is smooth and positive locally. Write $R_t=(1+tM)^{-1}$ in $\mathcal E$ for $t>0$, and $R_0=1$. With evaluation represented by $d_x$ in $\mathcal E$, put $d=d_0$ and
$$
 G_t(x,y)=\langle d_x,R_t d_y\rangle_{\mathcal E}.
$$
In differential notation this is the Green kernel of $-\partial_r\Phi^{-1}\partial_r+t/(f\Phi)$ with the test-function boundary convention. The variables $x,y$ here can be any labels of the two radial points. The coordinate $l(r)=\int_0^r\Phi$ identifies $\mathcal E$ with $H_0^1(-m,m)$ in derivative norm. The Dirichlet tent function therefore gives
$$
 \|d_x\|^2=\frac{m^2-l(x)^2}{2m}\le D,\qquad
 D=\|d\|^2=m/2 .
 \tag{5}
$$
In particular $0<G_t(x,y)\le D$ for finite points. The upper bound is Cauchy–Schwarz and $0<R_t\le1$. Positivity follows by testing against a negative part and then by the one-dimensional maximum principle, or by Dirichlet exhaustion.

Take the normal space $\mathcal H=L^2(dr;\mathbb R^{n-1})$ for $n$ scalars. Define
$$
 Cz=\frac{2\kappa}{q}z,\quad
 L_t=-\partial_r(f\partial_r)+(t-2)1
       +f(\tfrac12 V_{NN}-3\kappa\kappa^{\mathsf T}),\quad
 S_t=L_t+t C R_t C^* .
 \tag{6}
$$
Assume that $C:\mathcal E\to\mathcal H$ is bounded and that $L_{t_0}$ has a semibounded closed form by completion from compact supports, where $t_0=9/4$. Here $C^*$ uses the $K$ inner product on the scalar side. The hypotheses hold, for example, if $C$ is smooth of compact support and the matrix potential including $f$ is bounded. In all cases require the **coupled** condition
$$
 S_{t_0}\ge \sigma\,1,\qquad \sigma>0 .
 \tag{7}
$$
Our proof allows indefinite $L_{t_0}$. The response for an angular mode $t\ge t_0$ solves
$$
 z_t=R_t(d+t C^* u_t),\qquad L_t u_t=-Cz_t,\qquad
 \widehat G_t=z_t(0)=G_t(0,0)-t\langle C R_t d,S_t^{-1} C R_t d\rangle .
 \tag{8}
$$
The last equality uses $u_t=-S_t^{-1} C R_t d$ and is the Schur identity in Qian, Eq. (1.22). No inverse of $L_t$ occurs. Section 3 proves this system is uniquely solvable for every such $t$.

### Angular average

Let $\mathscr L=2-\partial_v^2-\tanh v\,\partial_v$ on $L^2(\cosh v\,dv)$ with the test-function energy closure. Conjugation by $\sqrt{\cosh v}$ gives
$$
 \mathscr L\simeq t_0+H,\qquad H=-\partial_v^2+\tfrac14\operatorname{sech}^2 v .
$$
Let $\nu$ be the spectral measure of $\sqrt\pi\,\mathscr L^{-1/2}\delta_0$ for $\mathscr L$, where $\delta_0$ is angular evaluation. This vector is well-defined by the trace estimate in one dimension. It has norm one. Indeed
$$
 w_0(v)=1-|\sinh v|\arctan(1/|\sinh v|)
$$
has value one at zero, belongs to the energy domain and satisfies $\mathscr Lw_0=\pi\delta_0$ by the derivative jump. The measure is supported on $t\ge t_0$ with no atom at $t_0$ since $H$ has no zero eigenvector. It corresponds to $\pi\rho(p)\,dp/t$ in Basu and Jejjala, (S43)–(S50), with $t=p^2+t_0$.

The dimensionless continuum observable we study is
$$
 \mathcal C=s^2(B-J),\qquad J=2\int \widehat G_t\,d\nu(t).
 \tag{9}
$$
In the following theorems $\mathcal C$ means precisely (9). We spell out the physical interpretation and its assumptions in §7.

## 3. An upper bound from the bottom of the spectrum

**Theorem 1.** Under (2)–(7) the response exists, is finite and satisfies (1) with $c_{\rm cap}/c$ replaced by $\mathcal C$. The constant is optimal, as proved in §6.

Put $p^2=t-t_0$, $R=R_t$, $R_b=R_{t_0}$. The scalar functional calculus gives the finite-difference identity
$$
 tR-t_0R_b=p^2 R R_b,\qquad
 S_t=S_{t_0}+p^2(1+C R R_b C^*) .
 \tag{10}
$$
It follows that $S_t\ge(\sigma+p^2)1$, giving existence and uniqueness by (8). For $p>0$, test the inverse quadratic form in (8) on $u$ in the form domain of $S_t$ in $\mathcal H$. Since
$$
 \begin{aligned}
 \langle u,C R d\rangle^2
 &\le \|(R R_b)^{1/2} C^* u\|^2
       \langle d,(1+t_0M)R d\rangle,\\
 p^2\|(R R_b)^{1/2} C^* u\|^2
 &\le\langle u,S_t u\rangle-(\sigma+p^2)\|u\|^2 ,
 \end{aligned}
$$
we obtain
$$
 t\langle C R d,S_t^{-1} C R d\rangle
 \le\frac{t}{p^2}\langle d,(1+t_0M)R d\rangle
 =G_t(0,0)+\frac{t_0}{p^2}D .
 \tag{11}
$$
The product with $1+t_0M$ is bounded. The inequality is strict by taking $u=S_t^{-1}CRd$ when this vector is nonzero. When it vanishes the right side is positive. Thus
$$
 -\frac{t_0}{p^2}D <\widehat G_t\le D .
 \tag{12}
$$
The same comparison would give no integrated bound if the angular measure put too much weight near threshold.

### The threshold integral

The special value below comes from an existing resolvent formula. The [worked example for Physics Commons 90143, §3](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/d02f54f985d7ecb33c681b95bd3dea9ec7242204/interface/example.md) and Yu and Qian's enclosure argument give
$$
 \pi(H+m^2)^{-1}(0,0)=
 \frac{\pi}{4}\left[\frac{\Gamma(1/4+m/2)}
 {\Gamma(3/4+m/2)}\right]^2
$$
for $m=\sqrt{9/4+t}$ with $t\ge0$. Both sides are real analytic for $m>0$ by the resolvent identity in the form pairing and positivity of $H$. The identity therefore continues to the threshold from above. For the underlying Ferrers values see [DLMF 14.5.1](https://dlmf.nist.gov/14.5.E1) and [14.5.2](https://dlmf.nist.gov/14.5.E2). We give a separate variational derivation to handle the limiting energy directly. The new assertion about this constant is optimality in (1).

In fact
$$
 \int\frac{t_0}{t-t_0}\,d\nu(t)
 =\pi\lim_{\alpha\downarrow0}
 \langle\delta_0,(H+\alpha^2)^{-1}\delta_0\rangle-1
 =\mathcal K .
 \tag{13}
$$
The first equality follows by monotone convergence, using $t_0/(t-t_0)=t/(t-t_0)-1$. The conjugation does not change evaluation at zero. The limit is the supremum of $|F(0)|^2/\langle F,H F\rangle$ over smooth functions of compact support, by the variational principle.

For $v\ge0$ set $b(v)=P(\tanh v)$ with
$$
 P(x)=\frac1\pi\int_0^1
  \frac{du}{\sqrt{u(1-u)(1-(1-x)u/2)}} .
$$
Then $H b=0$ and $b$ is positive, bounded and tends to one at infinity. Indeed expansion in $(1-x)/2$ has coefficients $a_0=1$, $a_{j+1}=a_j((2j+1)/(2j+2))^2$, giving $(1-x^2)P''-2xP'-P/4=0$. Completing the square on the two half lines gives, with $b$ extended evenly,
$$
 \langle F,H F\rangle
 =\int b^2|(F/b)'|^2\,dv
   -2\frac{P'(0)}{P(0)}|F(0)|^2 .
$$
Cutting $b$ off over $R<|v|<2R$ costs $O(1/R)$ in the first term, and compactly supported energy functions can be smoothed. Hence the supremum is $-P(0)/(2P'(0))$.

For $I_j=\int_0^1 z^{j-1/2}(1-z^2)^{-1/2}dz$, substitution $u=1-z$ gives $P(0)=\sqrt2 I_0/\pi$ and $-2P'(0)=\sqrt2 I_1/\pi$. In the derivative integral the multiplier $(1-z)/(1+z)$ can be replaced by $z$ since their difference times the weight of $I_0$ integrates to zero, by differentiating $2\sqrt{z(1-z)/(1+z)}$. The beta integral gives $I_0/I_1=\Gamma(1/4)^2/(4\Gamma(3/4)^2)$. This proves (13). Integrating (12) proves Theorem 1.

For unequal sides one can keep (4)–(13) and replace $2D$ by the harmonic mean of $\int_0^\infty \Phi(\pm r)\,dr$, by the same tent computation. In the asymmetric response convention of Qian, Eq. (1.16), the first term $B$ is then the harmonic mean of the two half integrals of $1/f$. The sharpness result below concerns equal sides.

## 4. Building smooth walls with a controlled transverse spectrum

The upper estimate uses only the positive remainder in (10). To approach it one needs a large response aligned with the scalar evaluation vector while keeping the full operator positive. We construct the potential as well as the background. The examples have two canonical scalars.

### A coordinate for prescribing the geometry

Use $x=\int_0^r dr/f$, $g=1/f$, $w=\Phi/g$. From here subscripts $x$ denote derivatives in this coordinate. Choose an even function $0<w<1$ on $(-B,B)$ with
$$
 \int_0^B w\,dx=B-1=m ,
$$
smooth through the two endpoints, with simple zeros there. Define $g$ by
$$
 g_{xx}=2w-2,\qquad g_x(0)=0,\qquad g(B)=0 .
 \tag{14}
$$
Then $g$ is even, strictly concave and positive inside, $g_x(B)=-2$, and
$$
 g(0)=1-m^2+2\int_0^B xw(x)\,dx,\qquad
 1-m^2-x^2\le g(x)\le B^2 .
 \tag{15}
$$
The upper bound follows from $|g_{xx}|\le2$. The distance coordinate $dr=dx/g$ covers the whole line, with $g$ decaying as positive constants times $e^{-2|r|}$. In particular $f$ has a unique minimum at the center.

Draw the field curve parametrized by arc length $\lambda$ with
$$
 \lambda_x=\sqrt{w/g},\qquad
 \phi_x=\lambda_x(\cos\theta,\sin\theta),\qquad
 T=(\cos\theta,\sin\theta),\quad N=(-\sin\theta,\cos\theta).
$$
Take $\theta$ smooth, odd, nondecreasing and constant beyond a central interval, with $|\theta|\le1$. Then the first component of $\phi$ is strictly increasing, the curve is embedded and the entire closed arc is regular even at the endpoints since $w/g$ extends smoothly and positively. We have $q=\sqrt{gw}$, $\kappa=g\theta_x$ and $C=2\theta_x\sqrt{g/w}\ge0$.

Prescribe the potential in tubular coordinates by
$$
 V(\phi(x)+nN(x))
 =V_0(x)+2q(x)\kappa(x)n+U(x)n^2,\qquad
 V_0=gw-2g-\tfrac12 g_x^2 .
 \tag{16}
$$
Here $n$ is signed normal distance. The background satisfies (2) for any smooth $U$, since $A'=-g_x/2$, $(V_0)_x=g w_x-wg_x$ and $(V_0)_x/\lambda_x=2(q'+2A'q)$. The normal gradient is $2q\kappa$. Near either endpoint $V_0=-2+O((B-|x|)^3)$ because $w$ and $g$ vanish linearly. The turn is zero there. Our $U$ will vanish at both ends, so the two asymptotic vacua have zero Hessian and $q$ has the standard massless decay $e^{-2|r|}$. The formulas extend smoothly past the two ends for the constructions below. A cutoff around a slightly extended arc continues $V$ globally without changing the indicated derivatives. The reflection $x\mapsto-x$ can be accompanied by reflection of the first field around its central value. All our prescribed coefficients respect this symmetry.

### Fixing the lowest normal eigenvalue

Write $G_b=G_{t_0}$. Let $F>0$ in the interior be even and smooth, equal to $g$ on the support of $C$ and a positive constant times $g$ near each end. Choose $\sigma\ge1$ and set
$$
 U=3\kappa^2+g(\sigma-1/4)
 +\frac{g}{F}\left(
 g F_{xx}-t_0 C(x)\int_{-B}^B G_b(x,y)C(y)\,dy\right) .
 \tag{17}
$$
This uses only the uncoupled scalar Green function for the chosen geometry. It is a smooth local potential coefficient once specified. Indeed the integral is a smooth interior ODE solution with smooth forcing and its multiplier vanishes off the turn. The endpoint assertions following (16) hold. With $V_{NN}/2=U$, the matrix potential in (6) is bounded for each fixed example.

The positive function $F$, regarded as a normal mode, satisfies
$$
 S_{t_0}F=\sigma F,\qquad
 \|F\|_{\mathcal H}^2=\int_{-B}^B F^2/g\,dx=:A_0 .
 \tag{18}
$$
To check this use $-(f F')'=-g F_{xx}$ and $C F\,dr=C\,dx$. The angular shift in $L_{t_0}$ is $1/4$. The integral in (17) cancels the nonlocal term of $S_{t_0}F$ exactly. Near either end $F$ is linear to leading order in distance to that end in $x$. It lies in the closed form domain by cutoff, since the derivative energy becomes $\int|F_x|^2 dx$ and the mass is $\int F^2/g\,dx$. Thus the weak eigenvalue identity follows by density.

A positive eigenfunction of this nonlocal operator need not minimize its form. For a compactly supported test $u=Fa$ direct integration by parts gives
$$
 \begin{aligned}
 \langle u,(S_{t_0}-\sigma)u\rangle
 &=\int_{-B}^B F^2 |a_x|^2\,dx\\
 &\quad-\frac{t_0}{2}
    \iint C(x)G_b(x,y)C(y)|a(x)-a(y)|^2\,dx\,dy .
 \end{aligned}
 \tag{19}
$$
The negative sign is important. Suppose $C$ is supported in $|x|\le Bh$ and $F=g\ge g_*>0$ there. Set $L=\int C\,dx$. By (5) and Cauchy–Schwarz on that interval, the subtracted term is at most
$$
 \omega \int F^2 |a_x|^2 dx,\qquad
 \omega=\frac{t_0 D L^2 Bh}{g_*^2}.
 \tag{20}
$$
Whenever $\omega<1$, (7) holds by density and (18) gives the exact bottom of the coupled spectrum. The bare normal block may have negative eigenvalues.

## 5. What a localized turn can do at fixed geometry

**Theorem 2.** Fix any profile from (14) with the stated endpoint assumptions. It admits smooth two-field realizations with total turn tending to zero, $S_{t_0}\ge1$, and
$$
 \lim\frac{\mathcal C}{s^2}
 =B+2\int
 \frac{t_0 d_t d_b}{t d_t-t_0 d_b}\,d\nu(t)
 \ \ge\ B+2\mathcal K d_b>B,\qquad
 d_t=G_t(0,0),\quad d_b=G_{t_0}(0,0).
 \tag{21}
$$
More generally the right-hand expression with the integral bounds the upper limit for all stable realizations with the same geometry and with $C$ supported on shrinking neighborhoods of the center. The Hessian and turn rate need not stay bounded in this result.

For an example take the Janus geometry $f=(1+\beta\cosh 2r)/2$ with any $0<\beta<1$. Then $\Phi=(1-\beta^2)/(2f^2)$, so $w=(1-\beta^2)g/2$ has the required simple zeros and maximum $1-\beta<1$. Here we retain the warp factor of Janus and choose a new two-field trajectory and potential.

**Proof.** Take $h\downarrow0$ with $B$ fixed. Choose a smooth nonnegative even bump $\chi$ supported in $(-1,1)$ of integral one and put
$$
 C(x)=\frac{L}{Bh}\chi\left(\frac{x}{Bh}\right),\qquad
 \theta_x=\tfrac12 C\sqrt{w/g},\qquad \theta(0)=0 .
 \tag{22}
$$
Use $L=h^{1/4}$, so the total angle is $O(h^{1/4})$. Take $F=g$ on $|x|\le Bh$, $F=hg$ on $|x|\ge2Bh$, and a smooth even interpolation of the multiplier between $h$ and $1$. Equations (16)–(20) with $\sigma=1$ apply since $\omega=O(h^{3/2})$. We have $A_0=O(h)$, so $A_0/L^2\to0$. Moreover
$$
 j=C^*F/L\ \longrightarrow d\quad\text{in }\mathcal E,\qquad
 \|j-d\|\le\sqrt{Bh}.
 \tag{23}
$$
Indeed $j$ averages the vectors $d_x$ over the support with positive weights. In (5) the evaluation difference has norm at most $\sqrt{|l(x)|}=\sqrt{|\int_0^x w|}\le\sqrt{|x|}$.

Fix $t>t_0$. Test the inverse form in (8) on $F/L$ using the exact increment in (10). The numerator $\langle F/L,C R_t d\rangle^2$ tends to $d_t^2$. Its denominator tends to
$$
 \Delta_t=p^2\langle d,R_t R_b d\rangle=t d_t-t_0 d_b>0
$$
by (18) and (23). Therefore the liminf of the subtracted term in (8) is at least $t d_t^2/\Delta_t$.

For the converse, $M$ is bounded on $\mathcal E$ in this fixed geometry. Indeed $|z(x)|^2\le\|z\|_{\mathcal E}^2\int_{|x|}^B w$, while $\int_{|x|}^B w=O((B-|x|)^2)$ at the ends, so division by $gw$ gives a bounded coefficient in the mass integral. Thus $R_t R_b$ has a positive lower bound at fixed $t$.

For any sequence of turns supported in shrinking intervals, take normal trials $u$ with $\langle u,S_t u\rangle=1$. Then $j=C^*u$ is bounded in $\mathcal E$ by (10). Every weak subsequential limit annihilates all tests supported away from zero in the $\mathcal E$ pairing. These tests are dense in the subspace of functions vanishing at zero, by the two Dirichlet half intervals in the $l$ coordinate. The limit is therefore $a d$ for a real $a$. Weak lower semicontinuity gives $a^2\Delta_t\le1$, so the limiting squared numerator $\langle j,R_t d\rangle^2$ is at most $d_t^2/\Delta_t$. Applying this to near-maximizers proves the reverse bound on the subtracted term. This argument only uses the support condition and positivity of $S_{t_0}$, and applies with any finite number of fields.

Consequently the construction has $\widehat G_t\to d_t-t d_t^2/\Delta_t=-t_0 d_t d_b/\Delta_t$ and every such sequence has at least this lower limit. Equations (12) and (13) allow integration. Finally $d_t\le d_b$ gives $\Delta_t\le p^2 d_t$, proving (21). The small total angle controls the background tangent but gives no uniform smallness in the coefficients of the perturbation equations.

### Crossing at unchanged background

Keep any violating example fixed and increase $\sigma$ in (17). Only a normal second derivative changes along the trajectory. The geometry, scalar profiles, potential value and gradient there are identical. Each $S_t$ shifts by $(\sigma-1)1$ from its value at $\sigma=1$. The response $\mathcal C$ decreases continuously and strictly to its uncoupled value $s^2(B-2\int G_t(0,0)\,d\nu)<s^2B$, by (8), (12), (13) and $CR_t d\ne0$. It crosses the single-scalar ceiling at exactly one finite $\sigma$. This compares different bulk potentials. No instability crossing or change in the background wall is needed.

## 6. Optimality and a finite violation

**Theorem 3.** The supremum of $(\mathcal C/s^2-B)/(B-1)$ is exactly $\mathcal K$ even for smooth two-field walls with $\sigma=1$. There are such walls satisfying
$$
 \mathcal C>2.8\,s^2 B .
 \tag{24}
$$

### Nearly constant interior geometry

For $0<z<1$ and small $\epsilon>0$, prescribe $w(x)=W(|x|/B)$ with
$$
 W(\xi)=1-\epsilon\quad(0\le\xi\le z),\qquad
 W(\xi)=\epsilon(1-\xi)\quad(z+\epsilon\le\xi\le1).
$$
Join by a smooth convex combination of the two formulas, using the normalized integral of $\exp[-1/(y(1-y))]$ on $0<y<1$ rescaled to the gap as weight of the right formula. Set $B=(1-\int_0^1 W)^{-1}$ to meet (14). On $|x|\le T=Bz$ we have
$$
 g\ge g_*:=1-m^2+(1-2\epsilon)T^2 .
$$
This follows from (15) and $g(x)=g(0)-\epsilon x^2$ there. Whenever $g_*>0$, a test supported on this interval gives
$$
 d_b\ge\frac{(1-\epsilon)\sqrt{g_*}}{3}
       \tanh\left(\frac{3T}{2\sqrt{g_*}}\right).
 \tag{25}
$$
Indeed the scalar energy in $x$ is $\int (u_x^2/w+t_0u^2/(gw))\,dx$. For $u(0)=1$ supported on the interval, bound it above using $g_*$. With $c_0=3/(2\sqrt{g_*})$ take $u=\sinh(c_0(T-|x|))/\sinh(c_0 T)$ there. Its comparison energy is $2c_0\coth(c_0T)/(1-\epsilon)$. The inverse energy gives (25).

Set $\epsilon=z^3$ and let $z\downarrow0$. Then $m\sim T\sim z$, $g_*\to1$, so $d_b/D\to1$ by (5), (25). First apply (21) for each fixed geometry and then take this limit. This proves optimality of the coefficient in (1), using $2D=m$. It is sharp near $B=1$. No claim of pointwise optimality at each $B$ is required.

### Finite-width test

We make (21) quantitative. Use (22) with $L$ any positive value respecting $|\theta|\le1$, take the same $F$ and suppose (20) gives stability at $\sigma=1$. Set
$$
 a=A_0/L^2,\qquad e=\sqrt{Bh},\qquad
 \delta=a+4\sqrt D\,e+e^2 .
$$
Choose $\alpha>0$ with $a\le\alpha^2d_b$ and $\delta<d_b$. Write $X=p^2+\alpha^2$. In the inverse formula
$$
 \langle y,S_t^{-1} y\rangle
 =\sup_u(2\langle y,u\rangle-\langle u,S_tu\rangle)
$$
use $y=CR_t d$ and $u=F/(LX)$. Equation (23) gives
$$
 \langle y,F/L\rangle\ge d_t-\sqrt D\,e,\qquad
 \langle F/L,S_t F/L\rangle\le
 \Delta_t+a+p^2(a+2\sqrt D\,e+e^2).
$$
Here (10) and $\|R_tR_b\|\le1$ bound the second error. The leading terms in (8) become
$$
 d_t-\frac{2t}{X}d_t+\frac{t}{X^2}\Delta_t
 =\left(1-\frac tX\right)^2 d_t-\frac{t t_0}{X^2}d_b
 \le \left(1-\frac tX-\frac{t\alpha^2}{X^2}\right)d_b .
$$
The last negative term absorbs $t a/X^2$. Since $p^2\le X$, we obtain
$$
 \widehat G_t\le d_b-\frac tX(d_b-\delta).
 \tag{26}
$$
The angular integral of $t/X$ is $\pi\langle\delta_0,(H+\alpha^2)^{-1}\delta_0\rangle$. To bound it below use the function $b(v)e^{-\alpha|v|}/b(0)$ in the square completion from §3, with the same even extension of $b$. Since $0<b(v)\le b(0)$, the weighted derivative cost and the new mass term together cost at most $\alpha$. Thus
$$
 \frac{\mathcal C}{s^2 B}-1\ \ge\
 \frac2B\left[(d_b-\delta)
  \frac{\pi}{\pi/(1+\mathcal K)+\alpha}-d_b\right].
 \tag{27}
$$
This estimate includes every angular frequency.

### Explicit parameters

Choose
$$
 z=4/9,\quad \epsilon=10^{-5},\quad h=10^{-10},\quad
 L=1,\quad \alpha=10^{-4},\quad \sigma=1 .
$$
For (22) the bump may be the normalization of $\exp[-1/(1-y^2)]$ on $|y|<1$. In $F/g$ use the smooth step from the profile construction. The following coarse bounds suffice.

* The integral of $W$ lies between $z(1-\epsilon)$ and $z(1-\epsilon)+2\epsilon$. Hence $1.79998<B<1.80006$, $T>0.79999$ and $g_*>0.9998$ by substitution. Equation (25) gives $d_b>0.2777$, using $g_*\le1$ (as $T\le m/(1-\epsilon)$) and $\tanh(1.19998)>0.8336$.
* Equation (22) gives $|\theta|\le\sqrt{1/g_*}/4<1$ by evenness. In (20), $\omega<2\cdot10^{-10}$. Since $F/g\le1$ on $|x|\le2Bh$ and equals $h$ beyond, $a\le2B^3(2h+h^2)<2.34\cdot10^{-9}$. In particular $a<\alpha^2 d_b$ and $\delta<0.000035$.
* The series in §3 gives $\mathcal K>5.87518$, so the angular factor in (27) exceeds $6.873$. These bounds give $\mathcal C/(s^2B)>2.81$.

All inequalities have rational certificates in the reproduction code. The very narrow turn is a device for proving existence. The potentials have large derivatives and we do not assume uniform bounds on them. The example does not predict such amplification for a natural small-parameter deformation of a fixed bulk theory.

## 7. What the response represents

The connection to entanglement uses earlier physical input. Here are the assumptions and a normalization check. In this section $n$ denotes replica index. Assume a dominant, replica-symmetric real-index saddle differentiable at $n=1$, with scale-independent quotient fields in the interior of the long cylinder. Assume the [refined entropy area prescription, Dong, Eq. (4)](https://arxiv.org/abs/1601.06788), applied to the selected central curve, with endpoint errors subleading after one derivative as well as in value. Thus if $\log\operatorname{Tr}\rho^n=F_{\rm rep}(n)$ and $\ell$ is the logarithmic length,
$$
 F_{\rm rep}-n F_{\rm rep}'=\ell N_*(n)/(4G_{\rm N})+o(\ell),
 \qquad N_*(1)=s .
$$
Here $N_*$ is the lapse on the curve and $c=3/(2G_{\rm N})$. Differentiation gives $c_{\rm cap}/c=-N_*'(1)$. A first-order displacement of the tip contributes zero since the background lapse is stationary there.

Assume the diagonal gauge with no tangential field variation exists, with fixed scalar sources, fixed physical boundary arcs, a continuous fractional lapse change at the tip, no localized scalar charge and the source-preserving energy conditions in Yu and Qian, Part II. Use their bounded angular endpoint behavior for the metric changes and their first angular derivatives. In particular, requiring a fixed boundary arc does not set the lapse change to zero pointwise in this gauge.

To check (9), denote the fractional first changes of the three metric scale factors in directions $r,v,\tau$ by $E,b,a$. Denote the normal scalar change by $u$, and define
$$
 Z=f\Phi E+2fq\kappa^{\mathsf T}u,\quad
 P=(a+b)'-2A'E,\quad
 I(r)=\int_{\mathbb R}(b-a)\operatorname{sech}v\,dv .
$$
Use the distributional linearized equations of Yu and Qian (11)–(12) and Qian (1.11)–(1.12), with their conical source $\mathfrak d=2\pi s\,\delta_0(r)\delta_0(v)$. In the present notation their radial identities give
$$
 (fP)'=\mathscr L E-\mathfrak d,\quad Z'=f\Phi P,\quad
 (f(b-a)')'=-(\partial_v^2-\tanh v\,\partial_v)E-\mathfrak d .
$$
In particular $-(Z'/\Phi)'+\mathscr L E=\mathfrak d$ and $E=Z/(f\Phi)-C^{\mathsf T}u$. The normal scalar equation before this substitution is
$$
 -(fu')'+(\mathscr L-2)u+
 f(\tfrac12 V_{NN}+\kappa\kappa^{\mathsf T})u=-2fq\kappa E .
$$
The turn-square coefficient therefore changes from $+1$ to $-3$, while the remaining term on the right is $-CZ$. Resolving $\mathscr L$ spectrally gives (8) per unit scalar radial source. This also explains why positivity of the original normal derivative energy alone would not settle the sign question.

The third radial identity gives $(fI')'=-2\pi s\,\delta_0(r)$ because the integrated angular derivative is a boundary term. In $x$ this is a tent with zero endpoint values by the fixed arcs, hence $I(0)=\pi s B$. The remaining constraint is
$$
 \mathscr L a=(2+y\partial_y)(a-b)+Z+A' Z'/\Phi ,
 \qquad y=\sinh v .
$$
Pair with $w_0$ in $dy$. Since $w_0-y\partial_y w_0=1/(1+y^2)$, this yields
$$
 \pi a(r,0)+I(r)=\langle w_0,Z\rangle+A'\langle w_0,Z'\rangle/\Phi .
$$
The prescribed endpoint behavior justifies angular integration by parts. Average across $r=0$ to remove the last term by $A'=O(r)$ and local square integrability of the paired derivative. The latter and continuity of the paired value follow from the scalar energy with angular weight $\mathscr L^{-1}$ and $\|\mathscr L^{1/2}w_0\|^2=\pi$. Equivalently, the solutions of (8) have $\|u_t\|=O(1/t)$ and bounded $\|z_t\|_{\mathcal E}$ by (10), so the angular average has finite radial energy.

Finally $w_0=\pi\mathscr L^{-1}\delta_0$. Pairing the angular point source with $w_0$ thus gives exactly $d\nu$, whence $\langle w_0,Z(0,\cdot)\rangle=2\pi s\int\widehat G_t\,d\nu$. Therefore $-s a(0,0)=s^2(B-J)$ as claimed.

These deductions use the stated physical branch and boundary conditions. We have built exact backgrounds and solved the indicated reduced linear system. We have not constructed the nonlinear saddles for $n\ne1$, proved their dominance, shown stability in every gravitational sector or established a dual unitary CFT for the potentials. In particular the inequalities concern the specified classical response. They do not answer the general finite-central-charge lower-bound conjecture.

## 8. Reproduction and checks

Run `python3 check.py`. The script bounds $\pi$ using alternating arctangent sums and encloses the threshold coefficient using the series for $P$. For terms through $j=N$, the omitted tails in $P(0)$ and $-P'(0)$ are at most $2^{-N}$ and $(N+2)2^{-N}$ by $a_j\le1$. The checks enclose $\mathcal K$ between $5.8751858180203$ and $5.8751858180204$. In (25)–(27) the script uses rational square-root bounds and a lower exponential series inside $\tanh$. It gives a ratio exceeding $2.8131$ for the specified parameters.

A second family illustrates convergence to the sharp coefficient. Use $\epsilon=z^2/10^5$, $h=z^4/10^{10}$, $\alpha=z/10^4$ and $L=\sigma=1$ throughout. Here are certified lower bounds for $(\mathcal C/s^2-B)/(B-1)$ rounded down.

| Plateau fraction $z$ | Lower bound from (27) |
|---|---:|
| $1/3$ | 4.97492 |
| $1/10$ | 5.82120 |
| $1/50$ | 5.87331 |
| $1/200$ | 5.87506 |
| $1/10000$ | 5.8751856 |

The remaining tests solve 180 finite coupled systems directly by rational elimination, including noncommuting matrices, and compare with (8), (10) and (12). The corrected scalar value is negative in 32 tests and positive in 148. This tests signs and ordering independently of the continuum construction.

From the repository root run `lean formal/Turning.lean` with Lean 4.37.1. Seven lemmas cover algebra of the resolvent increment, threshold inequality, nonlocal term, concentrated limit, the finite-width test and the final rounded comparison. The analytic arguments, gravity reduction and existence of the backgrounds rely on the text.
