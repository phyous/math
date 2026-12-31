## Abstract

How much does a liquid's response to pressure reveal about the surface tension of a curved drop? We construct smooth, isotropic free energies for a single density field with identical homogeneous equations of state, identical energetics in neighborhoods of both bulk phases, and identical energies for **every planar profile**. In three dimensions their spherical critical droplets can have any prescribed leading Tolman length, of either sign. The construction preserves the planar interface as a global minimizer with fixed end phases. We prove existence of the droplet branches and compute both the shift of dividing surfaces and the curvature coefficient directly.

This distinguishes a choice of closure in a recent fluctuation formula from a consequence of chemical and mechanical balance. Even when the retained mixed balance is correct to second order, it need not identify the coefficient. We give the sharp range of coefficients compatible with a prescribed smallness tolerance in the proposed hierarchy diagnostic. With the 300 K water inputs, a ten-percent tolerance in the limiting diagnostic allows about $-1.064$ to $-0.425$ Å. These endpoints measure the information in that test, not the physical uncertainty of water.

## Where an extra coefficient enters

Fix the temperature, put the coexistence chemical potential at zero and denote the liquid and vapor branches by $l,v$. Use pressure increments $p_i(\mu)$ from the common coexistence pressure. Write $\rho_i(\mu)=p_i'(\mu)$, $\rho_i=\rho_i(0)$ and $\kappa_i=(\partial\log\rho_i/\partial p_i)_T$ at coexistence. Put $D=\rho_l-\rho_v>0$, $\Gamma=\gamma_\infty$ for the planar surface tension and $P=p_l-p_v$. For a sphere use the curvature $H=2/R_s$ at the surface of tension, with outward normal from liquid to vapor. We seek the first coefficient $\delta$ in
$$
 P=H\gamma_s,\qquad
 \gamma_s=\Gamma(1-H\delta+o(H)).
 \tag{1}
$$
Equivalently, $\delta$ is the limiting difference $R_e-R_s$ with the equimolar radius. We verify both definitions in the construction below.

[Burian et al., J. Chem. Phys. 164, 214704 (2026)](https://doi.org/10.1063/5.0336709), [open version, §§II and V, Appendices E and F](https://arxiv.org/abs/2605.13244v2), derive the estimate
$$
 \delta_{\rm cl}=\frac{\Gamma}{2}
       \left(\kappa_l+\frac{\kappa_l'}{\kappa_l}\right)
 \tag{2}
$$
from a particular asymmetric ordering, with prime here denoting a pressure derivative. Their Eq. (12) is attractive experimentally. Apart from the planar tension, the right side can be estimated in a homogeneous liquid, even from second and third volume moments. They explain the choice of local variables and compare several different truncations. They also say in §V that the coefficient follows from the two equilibrium conditions. We examine what those conditions, their retained equation and their separate diagnostic each imply.

The chemical potential expansion at the surface of tension is
$$
 \mu=\frac{\Gamma}{D}H+bH^2+o(H^2),\quad
 Db=-\Gamma\delta
   -\frac{\rho_l^2\kappa_l-\rho_v^2\kappa_v}{2}
       \left(\frac{\Gamma}{D}\right)^2 .
 \tag{3}
$$
Indeed $p_i(\mu)=\rho_i\mu+\rho_i^2\kappa_i\mu^2/2+o(\mu^2)$. For *every* proposed smooth law (1) one can solve the two balances locally for $\mu(H)$ since $P'(0)=D$. The missing information is the second-order shift $b$. An independent measurement of this shift, with curvature defined at the stated surface, would suffice.

This basic obstruction is old. [Blokhuis and Kuipers (2006), Eqs. (2.10)–(2.14) and (3.4)](https://doi.org/10.1063/1.2167642), explicitly retained an undetermined second chemical-potential coefficient, using inverse **equimolar** radius. Their coefficient in powers of $1/R_e$ is $4b+2\Gamma\delta/D$, in agreement with (3). The change of radius matters at this order. The questions here are whether the new ordering or its diagnostic closes the problem and how much can vary in actual free-energy models when the bulk and planar data remain fixed.

## The retained mixed balance

Use the dimensionless variables of Appendix E of Burian et al. with shorter names
$$
 r=\rho_v/\rho_l,\quad h=\Gamma\kappa_l H,\quad
 q=\kappa_l p_v,\quad L=\kappa_l p_l,\quad
 d=\delta/(\Gamma\kappa_l),\quad
 A=1+\kappa_l'/\kappa_l^2,\quad B=r\kappa_v/\kappa_l-1 .
$$
Their (E19) is $S_1+S_2=0$, where the splitting is exactly that of (F5)–(F6),
$$
 \begin{aligned}
 S_1&=q[-2+2r+rAq]+2hr(1+Aq),\\
 S_2&=rh^2(A-2d-2Aqd).
 \end{aligned}                                                   \tag{4}
$$
If $d$ denotes a finite-curvature continuation, the following limiting statements use its limit. The auxiliary equation (E20) sets $S_1=0$. Setting the other sector to zero separately as in (E25) then gives $d=A/[2(1+Aq)]$ and (2) in the limit. That algebra is correct. The independent requirement on the two sectors selects a closure. The derivative of the *whole* left side with respect to $q$ at zero is $-2(1-r)\ne0$. Thus the whole retained equation admits a branch for every fixed $d$. The leading Kelvin term $q=rh/(1-r)+O(h^2)$ does not fix the second-order part of $S_1$ along that branch.

There is a stronger check that uses the full chemical equilibrium rather than the retained equation. Expand both chemical potentials in pressure increments through second order. With $L=q+h-dh^2+o(h^2)$ one obtains
$$
 q=rL-\tfrac12 rL^2+\tfrac12(\kappa_v/\kappa_l)q^2+o(h^2),
 \qquad
 q=\frac{r}{1-r}\left[h+
 \left(-d+\frac{B}{2(1-r)^2}\right)h^2\right]+o(h^2).
 \tag{5}
$$
Hence, putting $C=(A-B)/(1-r)^2$ and $Z=A-2d$,
$$
 \frac{S_1}{rh^2}\longrightarrow C-Z,\qquad
 \frac{S_2}{rh^2}\longrightarrow Z,\qquad
 \frac{S_1+S_2}{rh^2}\longrightarrow C .
 \tag{6}
$$
This evaluation along the physical path preserves both terms of (4), including its $h^2q$ term. It makes no change in the ordering adopted before imposing the path.

* If $A=B$, the retained equation agrees with exact equilibrium through order $h^2$ **for every** $\delta$. A second-order accurate balance can leave the very coefficient of interest free.
* If $A\ne B$, the error of the mixed balance is of the same order in $h$ as the sector used for the extraction. Choosing another $\delta$ cannot remove it. The ratio used as a separately motivated check has a precise interpretation in this case.

**Sharp diagnostic interval.** Suppose $C\ne0$. For $0\le\tau<1$ the condition $\limsup_{h\downarrow0}|S_2/S_1|\le\tau$ on an exact equilibrium path is equivalent to
$$
 \delta\in\left\{\frac{\Gamma\kappa_l}{2}(A-Ct):
        -\frac{\tau}{1-\tau}\le t\le\frac{\tau}{1+\tau}\right\}.
 \tag{7}
$$
Indeed the limit is $Z/(C-Z)$ unless the denominator vanishes, in which case the test fails. Solve $|t|\le\tau|1-t|$ for $t=Z/C$. In particular, a true little-$o$ requirement on the ratio would already specify (2). A small fixed tolerance has a different effect. When $C=0$ and $Z\ne0$ the ratio tends to $-1$. When both vanish a higher-order analysis would be needed. We keep this case separate.

These are identities about the stated balance and diagnostic. To show sharpness as a statement about interfaces, we next construct equilibrium models realizing every choice in (7), with the same bulk data. We will also be able to arrange $A=B$.

## A curvature term that vanishes on every planar profile

Use a smooth monotone parameter $u$ for density $\rho=\rho(u)$, with $\rho'>0$. All terms below are functions of a **single** scalar field and its derivatives. Work in scaled units. The bulk grand potential density at coexistence is a smooth function $W$ with two equal zero minima $u_v<u_l$ and $W>0$ between them. Assume that near each endpoint $W$ is strictly quadratic and $\rho$ is at most quadratic. These conditions give explicit bulk tails for the proof. Let $\chi\ge0$ be a smooth, nonzero function supported in a compact subinterval of $(u_v,u_l)$.

For $p=\nabla u$, $J=\nabla^2u$ define
$$
 S=|p|^2 I-pp^T,\qquad
 Y=\operatorname{div}S=(J-\operatorname{tr}(J)I)p .
$$
The identity follows from the product rule. For real $\lambda$ and $M>\lambda^2$ take the local energy
$$
 \mathcal E_\lambda =
 W(u)+\tfrac12|p|^2-\lambda\chi(u)\,p\cdot Y
             +\tfrac M2\,\chi(u)^2|Y|^2 .
 \tag{8}
$$
The grand potential at chemical potential $\mu$ has integrand $\mathcal E_\lambda-\mu\rho(u)$. For any finite range of $\lambda$, one $M$ can be used throughout. The derivative terms are a positive definite quadratic form in $p,\chi Y$. The density is isotropic and smooth, including where the gradient vanishes.

**Theorem.** Every single-coordinate profile $u(x)=q(e\cdot x)$ has the same energy for every $\lambda$. The planar tension is the minimum per unit transverse area, even allowing transversely periodic, nonplanar competitors with fixed phases at the ends. Each functional has a smooth branch of large stationary spherical drops in metastable vapor. Its limiting Tolman length is
$$
 \delta_\lambda=z_e-z_0+
 \frac{\lambda}{\Gamma}
 \int_{u_v}^{u_l} 2W(u)\chi(u)\,du ,
 \qquad
 \Gamma=\int_{u_v}^{u_l}\sqrt{2W(u)}\,du .
 \tag{9}
$$
The two positions $z_e,z_0$ here are defined by the common planar profile $q'=-\sqrt{2W(q)}$ with $q(-\infty)=u_l$ and $q(+\infty)=u_v$,
$$
 \begin{aligned}
 Dz_e &= \int_{\mathbb R}
 [\rho(q(z))-\rho_l\,\mathbf 1_{z<0}-\rho_v\,\mathbf 1_{z>0}]\,dz ,\\
 \Gamma z_0&=\int_{\mathbb R} z\,q'(z)^2\,dz .
 \end{aligned}                                                    \tag{10}
$$
Only their difference enters (9). In particular the slope in $\lambda$ is strictly positive. All homogeneous equations of state coincide across the family. In neighborhoods of both phases even the functionals on inhomogeneous fields coincide, since $\chi$ vanishes there.

### The planar minimization

For every single-coordinate field $Y=0$. It remains to exclude a cheaper corrugated interface. Take the vertical unit vector $e$ pointing from liquid to vapor. Write $a(u)=\sqrt{2W(u)}$ and impose fixed phases at the ends of a periodic transverse cell, or take limits with the boundary terms below vanishing. One may extend $W$ nonnegatively outside the wells. Since $Sp=0$,
$$
 \operatorname{div}(a\chi S)=a\chi Y,\qquad
 \int a\chi\, e\cdot Y\,dx=0 .
$$
The coefficient $a\chi$ is smooth and zero near the ends. Also $\int -a p\cdot e\,dx$ is $\Gamma$ times the transverse area, by the fundamental theorem of calculus. Subtract that quantity from the integrated energy. The remainder is exactly
$$
 \frac12\int\big[
 |p+ae-\lambda\chi Y|^2+(M-\lambda^2)\chi^2|Y|^2\big]\,dx .
 \tag{11}
$$
This is nonnegative and vanishes on the planar connecting solution. For finite cells with exactly constant end phases one can truncate its exponentially small tails to approach the same value.

### Existence of spherical critical profiles

Let $u_i(\mu)$ be the shifted bulk minima of $W-\mu\rho$ near $u_i$, so $p_i(\mu)=\mu\rho(u_i(\mu))-W(u_i(\mu))$. Write $s$ for radial distance and $v=du/ds$. For a radial field $Y=-2v^2 e_s/s$, where $e_s$ is the outward unit vector. The excess grand potential $\Omega$ relative to vapor, divided by $4\pi$, is the integral from zero to infinity of
$$
 s^2[W-\mu\rho+p_v(\mu)+v^2/2]
       +2\lambda s\chi v^3+2M\chi^2 v^4 .
 \tag{12}
$$
Thus even though (8) uses a Hessian, the spherical equation is second order. A stationary radial solution is stationary under all compactly supported variations. At a rotation-invariant field the first variation on a test function equals its value on the rotation average.

Choose levels $u_b<u_a$ in the vapor and liquid quadratic neighborhoods respectively, strictly between the wells and enclosing the support of $\chi$. For the decreasing branch set $u(R)=u_a$, $u(T)=u_b$. Write $k_i(\mu)^2>0$ for the second derivative of $W-\mu\rho$ in the corresponding neighborhood. The regular inner solution and decaying outer solution there have deviations from $u_i(\mu)$ proportional respectively to
$$
 \frac{\sinh(k_l s)}{s},\qquad \frac{e^{-k_v s}}{s}.
$$
Their slopes at $R$ and $T$ are
$$
 (u_a-u_l(\mu))(k_l\coth(k_l R)-1/R),
 \quad
 (u_b-u_v(\mu))(-k_v-1/T).
 \tag{13}
$$

Set $\epsilon=1/R$ and integrate the Euler equation of (12) from $u_a$ at $s=R$ with the first slope. In $z=s-R$ coordinates its coefficients on a bounded layer depend smoothly on $\epsilon$ near zero, since $1/s=\epsilon/(1+\epsilon z)$ and the coefficient of $v'$ after division by $s^2$ is
$$
 1+12\lambda\chi v/s+24M\chi^2 v^2/s^2 .
$$
It tends to one. The hyperbolic cotangent in (13) extends smoothly by one for $\epsilon\le0$. At $(\epsilon,\mu)=(0,0)$ the solution is exactly $q$ with $q(0)=u_a$. It reaches $u_b$ transversely at finite $z$. Hence the hitting time $T-R$ and slope vary smoothly. Use as matching error one half the difference of the squares of the integrated and required outer slopes. They are both negative nearby. At $\epsilon=0$ the first integral $v^2/2-W+\mu\rho$ is constant, so this error is exactly $P(\mu)$. Its $\mu$ derivative at zero is $D>0$. The implicit function theorem supplies $\mu(\epsilon)$ and the matched smooth profiles. The regular tails solve the equations all the way to the center and infinity. We show below that $\mu>0$ for small positive $\epsilon$.

### Curvature and the dividing surfaces

Define the equimolar radius and the surface excess at the chosen level $R$ by
$$
 \frac{P'(\mu)R_e^3}{3}
   =\int_0^\infty [\rho(u)-\rho_v(\mu)]s^2\,ds,\qquad
 I=\frac{\Omega}{4\pi R^2}+\frac{PR}{3}.
 \tag{14}
$$
Thus $I$ subtracts the homogeneous liquid inside $R$ and the homogeneous vapor outside. Both $I$ and the similarly subtracted adsorption divided by $R^2$ are smooth at $\epsilon=0$ along the branch. To verify the tail step, put $w=u-u_i(\mu)$ in either quadratic tail. The energy integral after subtraction is an endpoint difference of $s^2 w w'/2$. The density difference is a linear combination of $w,w^2$. The integral of $s^2 w$ is the endpoint difference of $s^2 w'/k_i^2$. The two integrals of $s^2 w^2$, inner and outer, are respectively
$$
 R^2 w(R)^2
 \frac{\sinh(2k_lR)/(4k_l)-R/2}{\sinh^2(k_l R)},\qquad
 \frac{T^2 w(T)^2}{2k_v}.
$$
After division by $R^2$ all these expressions extend smoothly, since a negative exponential in $R$ times any polynomial is flat in $\epsilon$. The central integration interval in $z$ is bounded and smooth. At zero the subtracted integrals reduce to (10) and the planar tension, giving
$$
 R_e=R+z_e+O(R^{-1}),\qquad I=\Gamma+O(R^{-1}).
 \tag{15}
$$

Stationarity gives the exact differential along the branch
$$
 \frac{d}{dR}\frac{\Omega}{4\pi}=-\frac{R_e^3}{3}\frac{dP}{dR}.
 \tag{16}
$$
Indeed the explicit chemical-potential derivative in (12) is minus the excess density times $s^2$. The profile term integrates to zero by the Euler equation, regularity at zero and exponential decay of the radial derivative at infinity. If $P=p_1/R+O(R^{-2})$, comparison of the coefficients of $R$ in (16) gives $2(\Gamma-p_1/3)=p_1/3$, hence $p_1=2\Gamma$. Thus $\mu=2\Gamma\epsilon/D+O(\epsilon^2)$ and $\Omega>0$ on the branch for sufficiently large $R$.

Expand the subtracted energy one order further. The planar integrand at zeroth order is $q'^2$. Differentiating its geometric weight $(1+\epsilon z)^2$ gives $2\Gamma z_0$ after integration. The derivative through the profile in the planar action vanishes. In detail it integrates to an endpoint term $q'\partial_\epsilon u$ at fixed $z$ by $q''=W'(q)$. Interior endpoints cancel by continuity at the match, and the outer limits vanish. The tail formulas above justify the same differentiation on the unbounded intervals. Equivalently their first variations at zero have at most polynomial times exponentially decaying deviations from the shifted bulk limits. The explicit $\mu$ derivative of the subtracted action gives $-Dz_e\cdot 2\Gamma/D$. Finally the linear curvature term contributes $2\lambda\int \chi(q)q'^3\,dz=-2\lambda\int_{u_v}^{u_l} 2W\chi\,du$, and the last term of (12) starts at second order. Thus
$$
 I=\Gamma+\frac{2\Gamma(z_0-z_e)-2\lambda\int_{u_v}^{u_l}2W\chi\,du}{R}
     +O(R^{-2}).
 \tag{17}
$$

At fixed $\mu$ and profile, the surface of tension is the stationary point of the excess per area as the dividing radius varies. Equivalently
$$
 R_s^3=\frac{6}{P}\frac{\Omega}{4\pi},\qquad
 \gamma_s=\frac{P R_s}{2}.
 \tag{18}
$$
The preceding leading terms give $R_s=R+O(1)$. Changing a dividing radius by a bounded amount changes the stationary excess per area by $O(R^{-2})$. Indeed
$$
 R^2(I-\gamma_s)=\frac{P}{6}(R-R_s)^2(2R+R_s).
$$
Equations (17) and (18) give (1) with (9). To check the independent radius definition, differentiate $\Omega/(4\pi)=R_s^2\gamma_s-PR_s^3/3$ along the branch using (16) and $2\gamma_s=PR_s$. This yields
$$
 \frac{d\gamma_s}{dP}= -\frac{R_e^3-R_s^3}{3R_s^2}.
$$
The left side tends to $-\delta_\lambda$ by the smooth expansions and $p_1=2\Gamma$. The right side differs from $-(R_e-R_s)$ by $O(1/R)$. This proves the theorem for both definitions.

### Matching prescribed response data

The quadratic-tail condition does not constrain the needed derivatives. Near a well take
$$
 W=\tfrac12 K_i (u-u_i)^2,\qquad
 \rho=\rho_i+c_i(u-u_i)+\tfrac12 d_i(u-u_i)^2,\quad c_i>0 .
$$
Direct minimization of $W-\mu\rho$ gives
$$
 p_i(\mu)=\mu\rho_i+\frac{\mu^2c_i^2}{2(K_i-\mu d_i)},\qquad
 \kappa_i=\frac{c_i^2}{K_i\rho_i^2},\qquad
 \frac{\kappa_i'}{\kappa_i^2}=-2+\frac{3\rho_i d_i}{c_i^2}.
 \tag{19}
$$
Thus any two positive unequal ordered densities, positive compressibilities and finite pressure derivatives can be matched. Choose $c_i>0$, solve for $K_i,d_i$ and take sufficiently small endpoint neighborhoods. Join the densities smoothly by prescribing a positive derivative with the required integral. For example, taper the endpoint derivatives to a small positive constant, then add a nonnegative interior bump. Join the two functions $\sqrt{2W}$ inside the interval by the same positive interpolation with integral $\Gamma$. The linear forms near the wells on the interval give smooth quadratic extensions for $W$ across them. This constructs the desired bulk data and planar tension. All members at different $\lambda$ then share the entire resulting bulk equation of state. Matching a few prescribed derivatives of a particular material is a weaker statement than modeling that material in detail.

One may arrange $A=B$ by choosing $\kappa_l'$ accordingly. Then the entire family obeys the retained equation to second order, including members with opposite signs of $\delta$. For a different test choose $r=1/50$, $A=2$, $B=10^4$ and $d=\pm2$. In both cases $|Z/(C-Z)|<10^{-3}$. The liquid compressibility can be made arbitrarily small, and both relative density changes vanish as $H\downarrow0$. The agreement test and the small-ratio test are distinct. In the latter example the retained equation itself misses a large coefficient. For fixed bulk data with $C\ne0$, (9) realizes every member of (7), proving sharpness within the stated class.

## A check in ordinary square-gradient theory

A second example requires only a first gradient, at the cost of changing the planar profile. We use the standard density-gradient curvature formulas of [Rehner, Aasen and Wilhelmsen, §II.C, Eqs. (49), (51)–(52)](https://arxiv.org/abs/1911.06179). In one component these give the tension as the integral of the gradient stress, and $\delta$ as the equimolar position minus the stress centroid. This is also the $\lambda=0$ calculation above after transforming the gradient coefficient to one. Here we use their planar formulas for smooth wells, without the quadratic-tail specialization made for the branch proof.

Take the scaled density $y=(\rho-\rho_v)/D$. The energy is $W(y)+K(y)|\nabla y|^2/2$ with, for $0\le y\le1$,
$$
 W=U y^2(1-y)^2[1+a y(1-y)],\qquad
 K=2U\ell^2[1+a y(1-y)][1+c(2y-1)]^2 ,
 \tag{20}
$$
where $U,\ell>0$, $a>0$, $|c|<1$. Use smooth positive extensions away from the wells. The density profile in inverse form and its tension are
$$
 \frac{z(y)}{\ell}=\log\frac{1-y}{y}+c\log[y(1-y)],\qquad
 \Gamma=2U\ell(1/6+a/30).
$$
Indeed $dz/dy=-\sqrt{K/(2W)}$ and the stress measure in $y$ is $\sqrt{2WK}\,dy$, taken in increasing order. The equimolar position is $\int_0^1 z(y)\,dy=-2c\ell$. The stress centroid is $c\ell$ times the weighted mean of $-13/6$ and $-19/10$ with weights $5,a$. To verify this, under a symmetric beta law of parameters $(k,k)$ the means of $\log[y(1-y)]$ and $(2y-1)\log[(1-y)/y]$ are $-2\sum_{j=k}^{2k-1}1/j$ and $-1/k$ by differentiating the beta integral. Use $k=2,3$. Thus
$$
 \delta/\ell=c\,\frac{25-3a}{30(5+a)}.
$$
The two endpoint second derivatives of $W$ in density are $2U/D^2$ and the liquid third derivative divided by the second is $3(2-a)/D$. Hence $B=1/r-1$ and $A=-1+3(a-2)/(1-r)$. At $r=1/10$ and $a=5$ we have $A=B=9$. The whole retained balance is correct to second order. The gradient prediction is $\delta=c\ell/30$, whereas (2) is $1.215\ell$ for every $c$. This check uses conventional square-gradient thermodynamics. The global planar calibration and exact branch result for unchanged planar profiles come from (8)–(19).

## How discriminating is the water check?

For a numerical test use [IAPWS-IF97](https://iapws.org/technical-guidance/release/IF97-Rev), liquid and vapor at saturation at $300$ K, and the [IAPWS planar tension](https://iapws.org/technical-guidance/release/Surf-H2O). The replay uses the public Python implementation and differentiates the Region 1 Gibbs polynomial at fixed temperature. If $g_i$ now denotes the $i$th pressure derivative of the liquid specific Gibbs energy, then $\kappa_l=-g_2/g_1$ and $A=(g_3/g_2-2g_2/g_1)/\kappa_l$. This gives
$$
 \begin{aligned}
 r&=2.5676691\times10^{-5},&
 \kappa_l&=0.4496514\ {\rm GPa}^{-1},&
 \kappa_v&=283.28468\ {\rm MPa}^{-1},\\
 A&=-4.421296,& B&=15.176561,&
 \Gamma\kappa_l&=0.3223369\ \text{Å}.
 \end{aligned}
$$
The value from (2) is $-0.7125735$ Å, reproducing the central estimate in Burian et al., Table II. Their [Supplementary Note S3](https://doi.org/10.60893/figshare.jcp.32301540.v1) states that the quoted $\pm0.004$ Å propagates input accuracy. We address a separate source of uncertainty, the relation of the computed statistic to the interfacial coefficient.

The scale $C$ in (6) is $-19.59886$. At $\tau=0.10$, (7) gives $[-1.06354,-0.42542]$ Å to the digits shown. At $\tau=0.01$ it still gives $[-0.74448,-0.68130]$ Å. To force the limiting coefficient to lie within $0.004$ Å of the central value by this diagnostic alone would require
$$
 \tau\le \frac{0.004\ \text{Å}}
 {0.004\ \text{Å}+\Gamma\kappa_l|C|/2}
 \simeq 0.001265.
$$
These tolerances are tests we chose. The authors describe a hierarchy and use their Appendix F as an a posteriori diagnostic, without proposing an error bound in angstroms.

As a finite-radius check, prescribe a trial $\delta$ and set $P=H\Gamma(1-H\delta)$ exactly for the test. Solve chemical balance for $p_v$ by equating Gibbs **increments** of liquid and vapor from their respective coexistence values. We use the Region 1 and 2 functions locally, continuing the vapor function slightly above saturation. Separate anchoring avoids applying a small nominal phase mismatch in the industrial formulation to these tiny differences. The table shows $S_2/S_1$ from (4).

| Trial $\delta$ (Å) | $R_s=19.5$ nm | $R_s=47.25$ nm | $R_s=75$ nm | Planar limit |
|---|---:|---:|---:|---:|
| $-0.90$ | $-0.05461$ | $-0.05543$ | $-0.05565$ | $-0.05601$ |
| $-0.55$ | $+0.05306$ | $+0.05376$ | $+0.05395$ | $+0.05426$ |

Both trials give $|\kappa_l p_l|<0.0034$ at all five tested radii between $19.5$ and $75$ nm. Thus two values separated by $0.35$ Å both show the small hierarchy characteristic of the motivating example. This is an independent calculation of the diagnostic under stated continuations. It does not replicate an undocumented solver, estimate a new physical value for water, or demonstrate that either trial describes a water force field.

## Comparison and scope

The possibility of changing curvature physics while largely preserving a flat interface has strong precedents. Rehner et al. compared gradient and nonlocal theories at a common equation of state with the gradient tension matched to the nonlocal value. Their §III finds distinct curvature corrections. [Lulli and Ching, §V.C and (47)](https://arxiv.org/abs/2505.23647) used higher stencil moments in lattice Boltzmann models to tune the Tolman length with high numerical precision at nearly unchanged planar properties. They report a sign change in one dimension and a narrower stable range for closed interfaces. The present result is an exact three-dimensional equilibrium construction. A single local free energy generates both the profile and the grand potential. It preserves the whole one-dimensional functional and its global planar minimum, permits arbitrary signed slopes for spherical drops, and realizes the diagnostic interval. This gives a separate mathematical explanation of the information missing from the 2026 inference.

The construction concerns smooth continuum free energies and stationary critical droplets. Such droplets need not minimize at fixed chemical potential. No stability spectrum, microscopic pair potential representation or finite-temperature fluctuation theory of the continuum fields is assumed. Equality of the bulk functionals in neighborhoods of the phases gives identical local thermodynamic response. It makes no assertion about unrestricted finite-box sampling that may visit interfacial states. The added derivative term is one way to vary curvature sensitivity, with a free material parameter. If other microscopic constraints fix it, those constraints carry additional information. The volume-moment identities for the bulk statistic and its possible usefulness as an empirical estimator remain separate questions.

## Replication

The main replay in `check.py` tests (6) exactly on rational data, recomputes the water table and integrates (12) directly. For the latter it uses $\rho(u)=2+u$ and wells at $\pm1$. Put $t=u+1/2$ and, on $0<t<1$, $b=e^{-1/t}/(e^{-1/t}+e^{-1/(1-t)})$, extended by zero and one respectively. Use
$$
 W=(1-b)(1+u)^2/2+b(1-u)^2/2,\qquad
 \chi=4b(1-b),\qquad M=2 .
$$
Symmetry gives $z_e=z_0$ and (9) gives $\Gamma\simeq1.03103714$ and $\delta_\lambda\simeq0.32367712\lambda$. For $\lambda=-1,0,1$ the replay matches the tails at $u=\pm1/2$, integrates the middle layer, and computes $R_e-R_s$ and $R_s(1-\gamma_s/\Gamma)/2$ from independently accumulated integrals. Both approach the corresponding slopes. At $R=1600$ the two estimates for $\lambda=1$ are $0.325004$ and $0.324242$. The extrapolated convergence check is numerical.

An independent calculation in `challenge.py` verifies the first-gradient example with 61 exact moment tests, five independent quadratures and 30 chemical-equilibrium solves at both curvature signs. Run either script with `uv run --python 3.12` followed by its file name. The Lean file proves algebraic parts of the stress divergence, planar lower bound, radial reduction, sector comparison, dividing-surface identity and tolerance interval. The existence and asymptotic arguments are analytic.
