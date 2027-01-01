## Abstract

A compact star of mass $M$ may share its equation of state with a much heavier stable star. How small can its radius be? We prove the classical radius prescription on one connected branch of radially stable stars and determine what survives across branches. On a single branch, the extremum at every mass fraction is attained by the linear equation of state with sound speed equal to the speed of light. We prove this by a differential comparison at every pressure level, with a computer-assisted sign lemma on a two-dimensional continuum. An elementary identity already gives $d\log R/d\log M<1/3$ wherever the mass derivative is positive. If the heavier star can lie on a different branch, its existence puts **no additional lower bound** on the radius, even for smooth self-bound matter with strictly positive sound speed. In this case the ratio of the compactness of a stable star to that of the most massive star can be arbitrarily large. The model is an isotropic nonrotating perfect fluid in general relativity. Perturbations follow the equilibrium equation of state, with rapid conversion at any density jumps.

## The two questions

[Rezzolla and Ecker, §4, Eqs. (7)–(8)](https://doi.org/10.21468/SciPostPhys.20.1.014) conjecture that the most massive star is also the most compact for a given equation of state. Their sufficient condition is that compactness $C=M/R$ increases with mass. Appendix A establishes this for an assumed broken power law. More recently [Sun and Lattimer, §II.B, Fig. 1 and Appendix B](https://arxiv.org/abs/2612.43228) propose a full lower radius curve given a lower bound on maximum mass. In their self-bound case the candidate is the stiff linear sequence scaled to reach exactly that maximum mass. The last paragraph of Appendix B assumes a single stiff region above the surface discontinuity for this extremum. A switching calculation for a single configuration leaves open how to enforce a second mass constraint on the same equation of state.

The distinction matters even within the theory of perfect fluids. A measured mass tells us that some configuration can carry that mass. To use a bound derived by following the equilibrium sequence from one star to another, we need to know which configurations lie between them.

Use units $G=c=1$. Let $\mathcal M(C)$ be the mass at compactness $C$ on the stable branch of the linear equation of state $\rho=p+\rho_s$, normalized by multiplying the mass by $\sqrt{4\pi\rho_s}$. Write $C_s$ for the compactness at the end of this branch. For $0<q\le1$, define $C_q$ by

$$
\mathcal M(C_q)=q\,\mathcal M(C_s).
$$

The model and radial stability criterion are specified below. Stability includes a possible neutral radial mode.

**Theorem 1.** At any stable star whose central pressure lies inside a smooth piece, differentiation with respect to central enthalpy gives positive compactness derivative and nonnegative mass derivative. More precisely,

$$
 0\le \frac{d\log M}{d\log C}
 \le \frac{d\log\mathcal M}{d\log C}(C)<\frac32,
 \qquad C\le C_s .
 \tag{1}
$$

The middle bound is attained by the linear family at every $C$. Equality forces $\rho-p$ constant throughout the star. The strict $3/2$ bound and the signs require no computation. In particular the mean density increases, even inside each fixed pressure surface, and the claim in Eq. (8) of Rezzolla and Ecker holds with $d\log R/d\log M<1/3$ when mass is increasing.

On any continuous interval of stable configurations, ordered by central pressure, with only finitely many central pressures at jumps or corners, two masses $M_1<M_2$ satisfy

$$
 \frac{M_1}{M_2}\ \ge\
 \frac{\mathcal M(C_1)}{\mathcal M(C_2)}.
 \tag{2}
$$

Consequently if the same branch supports a mass at least $M_{\rm obs}>M$, the sharp bound is $R/M\ge 1/C_{M/M_{\rm obs}}$.

**Theorem 2.** If a star of mass at least $M_{\rm obs}$ can be anywhere on the stable sequence of the same equation of state, the sharp infimum of $R/M$ at mass $M$ is $1/C_s$, for every $M_{\rm obs}>M$. This holds even if both stars must be strictly stable and the equation of state must be smooth with positive surface density and $0<dp/d\rho\le1$. There are such equations of state for which every maximum-mass star has compactness tending to zero while another strictly stable star retains compactness tending to a positive constant. This last statement works for the maximum over stable configurations and also for the maximum over all equilibria.

Here are outward-rounded enclosures from the certificate. The entries give the smallest possible radius in units of the lighter star's gravitational length $GM/c^2$.

| $M/M_{\rm obs}$ | Same stable branch | Any stable branch, infimum |
|---:|---:|---:|
| 0.25 | $7.986\pm0.001$ | $2.82452\pm0.00001$ |
| 0.50 | $4.9691\pm0.0001$ | $2.82452\pm0.00001$ |
| 0.70 | $3.9120\pm0.0001$ | $2.82452\pm0.00001$ |
| 0.90 | $3.21532\pm0.00002$ | $2.82452\pm0.00001$ |
| 0.95 | $3.05673\pm0.00002$ | $2.82452\pm0.00001$ |

For example the distinction at $1.4$ versus $2$ solar masses is roughly $8.09$ versus $5.84$ km. These are mathematical limits when the low-density scale is free. They are not radius estimates for observed stars.

### Relation to earlier results

The radius curve in the first column is classical. [Lattimer, pp. 10–11 and Fig. 5](https://arxiv.org/pdf/1305.3510) gives the minimum-radius prescription. [Lattimer and Prakash, §2.2, Eq. (12) and Fig. 4](https://arxiv.org/pdf/1512.07820) give the two ratios used to compute it. The linear law appears in [Koranda, Stergioulas and Friedman, §3.1, Eq. (1)](https://arxiv.org/pdf/astro-ph/9608179) in the minimum-period problem. See [Haensel, Lasota and Zdunik, §3](https://arxiv.org/pdf/astro-ph/9901118) for the numerical endpoint $C_s\simeq0.35404$ and [Zhao and Lattimer, §VII](https://arxiv.org/pdf/1808.02858) for the conjectural status of extremality. Our question is where the prescription is a theorem.

Two AI-assisted research drafts address related comparisons. [Maeda, KORANDA v6, Part L and Theorem V](https://doi.org/10.5281/zenodo.25660854) proposes a computer-assisted proof of the endpoint bound in a wider class of matter and radial responses. Part E compares a surface pulsation variable for a reference response of unit sound speed. [Maeda, BUCHDAHL v2, Theorem B(i)](https://doi.org/10.5281/zenodo.24654818) compares enclosed mass to a linear solution with specified density offset and matching pressure. Neither comparison supplies the derivative in (1). We match **both** enclosed compactness and scaled pressure, let the offset vary, and compare the change in radius along a sequence with its own barotropic response. We give an independent certificate, including the endpoint for the class treated here.

The branch issue is physically familiar. [Gerlach](https://doi.org/10.1103/PhysRev.172.1325) identified a third family. [Glendenning and Kettner, p. L10 and Fig. 1](https://articles.adsabs.harvard.edu/pdf/2000A%26A...353L...9G) exhibit stars of the same mass on distinct stable branches. [Saha and Mallick, pp. 3–4, Region II](https://arxiv.org/abs/2410.21877) explicitly allow a lighter hybrid branch and define their compactness statistic at the largest stable mass. [Zhang, Pretel and Xu, pp. 5–8](https://arxiv.org/abs/2507.01371) use different branches to reconcile stellar observations numerically. Theorem 2 proves exact loss of the extra radius constraint and an unbounded compactness ratio without an interface or slow conversion. Our results neither test the statistical ensemble in Rezzolla and Ecker nor impose its crust, quantum chromodynamics or observational priors. We make no claim about Sun and Lattimer's separate optimization with a specified low-density equation of state, about a prescribed central density, or about other observables.

## Equilibrium and radial stability

Let $\rho(p)$ be the energy density, nonnegative with $\rho_p\ge1$ on smooth pieces, and allow finitely many upward jumps with increasing pressure. Take the pieces $C^2$ at positive pressure, up to each side of an interior interface, with finite derivatives there. At a central pressure equal to a jump or corner, take the lower-pressure trace for the central expansion and the one-sided tangent from below. The proof of the single-star bound $C\le C_s$ then applies without an interface at the origin, since the pressure at every positive radius is smaller. The value assigned to the density at the single point $r=0$ has no effect on the radial integrals. A vanishing surface density is allowed. Assume finite enthalpy $h=\int_0^p dp/(\rho+p)$ and consider finite regular stars. Write

$$
 x=m/r,\quad z=4\pi r^2p,\quad d=4\pi r^2\rho,\quad
 D=1-2x>0,\quad A=(x+z)/D,\quad g=A/r,\quad W=\rho+p .
$$

The Tolman–Oppenheimer–Volkoff equations and metric functions are

$$
 m'=d,\qquad h'=-g,\qquad \nu'=g,\qquad e^{2\lambda}=1/D.
$$

Primes here denote radial derivatives. We use metric factors $-e^{2\nu},e^{2\lambda}$. The free surface is at first zero pressure $R$ and $M=m(R)$. An additive constant in $\nu$ is immaterial for energy signs. For stability use the Chandrasekhar radial quadratic form

$$
 \mathcal E[\eta]=
 \int_0^R (\Pi\eta'^2-Q\eta^2)\,dr+
 \sum_i \frac{[\eta]_i^2}{\beta_i},
 \tag{3}
$$

$$
 \Pi=\frac{W e^{\lambda+3\nu}}{r^2\rho_p},
 \quad
 Q=\frac{W e^{\lambda+3\nu}}{r^2}
        \left(g^2+\frac{4g}r-\frac{8\pi p}{D}\right)>0,
$$

$$
 \beta_i=\frac{r_i^2 e^{-\lambda_i-3\nu_i}}{g_i}
             \left(\frac1{W_{i+}}-\frac1{W_{i-}}\right)>0 .
$$

Brackets denote the outer minus inner limit. The test function is the radial displacement times $r^2 e^{-\nu}$. Use nonnegativity on piecewise Lipschitz tests vanishing near zero and constant near $R$, allowing jumps only at the specified interfaces. This is the rapid-conversion form with adiabatic response $1/\rho_p$. See [Chandrasekhar, Eqs. (59)–(61)](https://doi.org/10.1086/147938) and [KORANDA, Parts R and V, Definition V.2 and Theorem V(b)](https://doi.org/10.5281/zenodo.25660854) for the convention and spectral interpretation. Factors of two in the metric exponents differ between conventions. Positivity of $Q$ follows from $4A-2z/D>0$. For the converse and compactness arguments on smooth self-bound stars we assume $\rho_p$ finite and continuous down to zero pressure. For such stars strict stability below means a positive lower bound for the quotient with denominator $\int W e^{3\lambda+\nu}\eta^2/r^2\,dr$.

### The tangent at fixed radius

Let $u=\partial m/\partial h_c$ and $y=\partial h/\partial h_c$ at fixed radius, where $h_c$ denotes central enthalpy. At a regular center $y=1+O(r^2)$ and $u=(4\pi/3)\rho_h(h_c)r^3+O(r^5)$. Existence and differentiability near the center also follow directly by substituting $m=4\pi\int_0^r\rho(h)s^2ds$ in $h=h_c-\int_0^r g\,ds$. On a small interval the substitution has Lipschitz constant $O(r^2)$ in the uniform norm and is continuously differentiable there. Away from the center one can take enthalpy as independent variable. Then the equations for $(\log r,x)$ have right sides $-1/A,-(d-x)/A$, smoothly dependent on the state at fixed enthalpy, even at a zero-density endpoint. This gives finite one-sided tangents and the usual matching at interfaces.

Direct linearization gives

$$
 u'=a y,\qquad y'=-c u-b y,\qquad
 a=4\pi r^2\rho_h,\quad b=\frac{4\pi rW}{D}=\lambda'+\nu',
 \quad c=\frac{1+2z}{r^2 D^2}.
 \tag{4}
$$

At a jump $[y]=0$ and $[u]=(d_--d_+)y/g$, by differentiating the moving boundary whose radius changes by $y/g$.

The connection of the equilibrium tangent with the zero-frequency displacement is classical. See also [Hao and Xu, Theorem 1.2(i)](https://arxiv.org/abs/2610.32138) for smooth self-bound stars. Here set

$$
 \zeta=e^{-\nu}u/W,\qquad
 J=\Pi\zeta'=e^{\lambda+2\nu}\left(4\pi W y+g u/r^2\right).
$$

Then $J'=-Q\zeta$. Indeed $g'=c(d-x)-bg+2z/(r^2D)-g/r$, and $c(x+z)=g/r+2g^2$ cancels the remaining terms in (4). At a jump $J$ is continuous and $[\zeta]=\beta J$.

Initially $J>0$. If it first reached zero in the interior, take $\zeta$ up to that point and continue constantly to the surface. Integration by parts and the jump law give zero energy up to the contact point. The outer energy is strictly negative since $\zeta$ is positive there. Cutting off at the center costs $O(r^3)$ by the center expansion. This contradicts (3). Thus $J>0$ and $u>0$ in the interior, and $J(R)\ge0$ by its finite limiting expression. This reasoning does not require $\zeta$ itself to be finite at a zero-density surface.

For later use, on a smooth self-bound profile the converse is immediate if $J>0$ inside and $J(R)\ge0$. Complete the square to obtain

$$
 \mathcal E[\eta]=\int_0^R \Pi\left(\eta'-\frac{\zeta'}{\zeta}\eta\right)^2dr
       +\frac{J(R)}{\zeta(R)}\,\eta(R)^2.
 \tag{5}
$$

If $J(R)>0$, the energy is coercive in $\int\eta'^2/r^2$. Indeed $\Pi$ is comparable to $1/r^2$ and $|Q|\le K/r^2$ for a profile-dependent constant $K$. Bounded balls of that derivative norm embed compactly in $L^2(dr/r^2)$ by interior compactness and $|\eta(r)|^2\le (r^3/3)\int_0^r\eta'^2/s^2\,ds$. A sequence with unit derivative norm and energy tending to zero would have a weak limit of nonpositive energy. Formula (5) extends by approximation and forces the limit to vanish. Compactness would now force the potential term to vanish while the derivative term stays positive. This also proves strict stability in the stated quotient.

### The identity for mean density

Form the determinant

$$
 L=A u-(3m-rd)y .
$$

It is continuous through jumps. Since $(3m-rd)'=A a$ and $A'=c(rd-m)-bA+2z/(rD)$,

$$
 L'+b L=\left(2mc+\frac{2z}{rD}\right)u>0.
 \tag{6}
$$

The initial value is zero. In variations at **fixed pressure**, write $v=\delta\log r=y/A$ and $j=\delta x=u/r+(d-x)v$. Both are continuous across jumps. The two signs just proved imply

$$
 j-2xv=\frac{L}{rA}>0,\qquad
 j+(x+z)v=\frac{r^2 e^{-\lambda-2\nu}}{A}J\ge0.
 \tag{7}
$$

Hence $j>0$, and $x/r^2$ increases with $h_c$ at every isobar. The second inequality is strict in the interior. At the surface it gives $\partial M/\partial h_c\ge0$. Defining $k=v/j$ gives

$$
 -1/(x+z)\le k< 1/(2x),\qquad
 \frac{d\log M}{d\log C}=1+Ck(R).
 \tag{8}
$$

This proves the elementary claims in Theorem 1. It also precludes a turn towards lower compactness at a neutral endpoint with zero mass derivative.

## Comparison with a stiff core at each pressure level

For the rest of this proof a dot means $d/d\log r$. The state variables obey

$$
 \dot x=d-x,\qquad \dot z=2z-A(d+z),\qquad
 w=d-z,\qquad \dot w\le2w .
 \tag{9}
$$

There are downward jumps in $w$ at interfaces. It is strictly positive for $p>0$ since $\rho=p$ down to zero pressure would give infinite enthalpy. Differentiating the equations in enthalpy coordinates at fixed enthalpy gives

$$
 \dot v=-T j-2zv/(x+z),\qquad
 \dot j=2d v-j+(d-x)\dot v,\qquad
 T=\frac{1+2z}{D(x+z)} .
$$

Thus

$$
 \dot k=f(x,z,k)+(d-x)b_1(x,z,k),
 \tag{10}
$$

$$
 f=-T+\frac{x-z}{x+z}k-2x k^2,\qquad
 b_1=T k-\frac{2x}{x+z} k^2 .
$$

The unknown $d$ enters linearly, in the direction $\mathcal D=\partial_x-A\partial_z$ for the two state coordinates. This makes a comparison possible even when the response $\rho_p$ varies rapidly.

### A chart of linear profiles

Use $\sigma=p_c/\rho_c$, $s=4\pi r^2\rho_c$ and $e=1-\sigma$ on the linear sequence. To avoid confusion with the mass variation, the radial coordinate $s$ here is named $u$ in the certificate. With $X=x/s$, $Z=z/s$ the equations are

$$
 2sX_s=e+Z-3X,\qquad 2D Z_s=-(2Z+e)(X+Z),
 \qquad X(0)=1/3,\quad Z(0)=\sigma .
 \tag{11}
$$

Use subscripts 1 and 2 for first and second derivatives in $\sigma$ at fixed $s$. Define

$$
 t=Z+e-X,\quad W_0=2Z+e,\quad \gamma=2Z-AW_0,\quad
 P=2eX_1+t,\quad H=2eZ_1+\gamma,
$$

$$
 N=AW_0 P+tH,\quad E=tZ_1-\gamma X_1,\quad
 I=N+(X+Z)H=W_0(AP+H).
 \tag{12}
$$

The Jacobian of $(x,z)$ in $(\log r,\sigma)$ with the second derivative taken at fixed $s$ has determinant $s^2 E$. At fixed physical radius and fixed $\rho_s$, the $\sigma$ derivative of $(x,z)$ is $s(P,H)/(2e)$, since $s\propto 1/e$. It follows for $s>0$, $0<\sigma<1$ that $I$ has the sign of $J$ and that the fixed-pressure slope of the regular linear profile is

$$
 k_*=\frac{K}{s},\qquad K=H/N .
$$

These identities are algebraic and apply also at a zero of $J$ when $N>0$. The starred fields are taken on a local inverse chart, so no global injectivity is assumed.

**Sign lemma.** Put

$$
 U(\sigma)=\min\{4\sigma+5/16,\ 5/8+21\sigma/8,\
                      3/2+21\sigma/16,\ 11/4\}.
$$

On $0\le\sigma\le1$, $0\le s\le U(\sigma)$, equation (11) has a regular solution with $X,D>0$. Wherever also $Z,I\ge0$,

$$
 s<U(\sigma),\qquad E,P,N,W_0>0,\qquad
 \mathcal D k_* - b_1(x,z,k_*) < 0 .
 \tag{13}
$$

The derivative inequality is stated for $s>0$. At $Z=I=0$ one has $\partial_x(xk_*)<0$ at fixed $z$. The proof by power series and interval arithmetic is given below.

### Continuing the comparison

Start near the center of the actual star. There is a unique local match in $(x,z)$ with the linear chart, tending to $\sigma=p_c/\rho_c$, $s=0$. Indeed the coordinates $(x,z/x)$ are regular there, with leading terms $(s/3,3\sigma)$. Work as long as $s>0$, $s<U(\sigma)$, $0<\sigma<1$, $Z,I>0$. On the chart write $w_*=se$ and $d_*=z+w_*$. By (9), the deviation $B=w-w_*$ satisfies

$$
 \dot B\le(2-\mathcal D w_*)B
$$

with only downward jumps. Near the center $w_*=3x-z+O(x^2)$ with coefficients smooth in $z/x$, so $2-\mathcal D w_*\to-1$. Consequently $B\le0$, by integrating from a radius tending to zero. This is a comparison at **matched** $(x,z)$.

Next subtract the derivative of $k_*$ along the actual state path from (10). With $F=f+(d-x)b_1$ and $F[k,k_*]$ its divided difference in the last argument,

$$
 (\dot k-\dot k_*)=F[k,k_*](k-k_*)+
       \big(b_1(x,z,k_*)-\mathcal D k_*\big)B .
$$

The forcing is nonpositive by (13). Near zero $d=3x+O(x^2)$ and both slopes are $1/(2x)+O(1)$ by the regular center expansions. Inserting in (10) gives $F[k,k_*]\to-3$. Integration again gives $k\le k_*$, with no jumps in either slope.

If $\rho-p$ drops anywhere in the interior, then $B$ becomes strictly negative and stays so by the same integrating factor. The forcing is then strictly negative on an open interval and $k<k_*$ persists to the surface once the lift is continued there.

The lift cannot end at an interior radius. Indeed $x,z>0$ there rule out $s=0$ and $\sigma=0$ by (11), since $Z$ decreases through zero. Also $w_*\ge w>0$ excludes $\sigma=1$. At any limiting chart point $I\ge0$, the lemma ensures $s<U$ and a regular inverse. Equality $I=0$ would force $k_*= -1/(x+z)$, contradicting $k\le k_*$ and strictness in (7). Compactness of the parameter domain and the local inverse give continuation. More explicitly, take any accumulating parameter pair. Once the path enters a smaller neighborhood of that pair with state values remaining in the inverse neighborhood, uniqueness of the local inverse keeps it on that sheet. This works on either side of a density jump. At $R$ we likewise obtain a match with $Z=0$, $I\ge0$. Here $\sigma=1$ is excluded because for $e=0$ equation (11) preserves $Z>0$ on the finite chart.

### The terminal curve

The set $Z=0,I\ge0$ is a compact curve over an interval $0\le\sigma\le\sigma_m<1$. Here are details to identify its endpoint. Every zero of $Z$ with $\sigma<1$ has $Z_s=-e X/(2D)<0$ and is unique for that $\sigma$. At $\sigma=0,s=0$ the surface starts with $I>0$. While $I>0$ it continues locally by (11) and $s<U$. For $s>0$ its compactness satisfies

$$
 \frac{dC}{d\sigma}=\frac{sE}{AW_0}>0.
$$

At any zero of $I$ on this surface the sign lemma therefore gives a strictly downward crossing of $1+xk_*=I/N$ with increasing $\sigma$. There can be no other component, since its left endpoint would require an upward crossing or a tangency. The endpoint cannot be $\sigma=1$.

Every profile on this curve has $I>0$ in the interior. Indeed $I$ starts positive and any zero before or at the surface is a strictly downward crossing in radius. At such a point the lemma gives $P>0$, hence $u>0$ in (4), so $J'=-Q\zeta<0$. Equation (5) now proves stability, strict before $\sigma_m$. The mass $\mathcal M=x\sqrt{es}$ on the curve increases strictly up to the endpoint by (8). The matching argument gives (1) at the surface. Integrating (1) in $\log C$, taking limits at any exceptional central pressures along a continuous branch, proves (2). The bound on $R/M$ follows from monotonicity of $\mathcal M$, and rescaling $\rho_s$ on the linear sequence attains it. If strict stability is required also at the heavier star, approach the endpoint from below.

## Supporting a second mass on a different branch

Start with **any** strictly stable star of a smooth self-bound equation of state $\rho_H(p)$ with $\rho_{H,p}\ge1$. Use density units with $\rho_H(0)=1$. We can smoothly cut off the nonnegative derivative of $\rho_H-p$ above the central pressure, leaving this star unchanged and ensuring $\rho_H\le2p$ above some $p_0>0$.

For $\delta\downarrow0$ set

$$
 \epsilon=\delta^5,\qquad P_0=\delta\epsilon,\qquad p_b=(1+\delta)P_0.
$$

Choose a smooth nondecreasing step $\chi$ equal to zero below 0 and one above 1. Use the equation of state

$$
 \rho(p)=p+\epsilon+
  \chi\left(\frac{p-P_0}{p_b-P_0}\right)
     \left(\rho_H(p)-p-\epsilon\right).
 \tag{14}
$$

This is smooth, $\rho_p\ge1$, with no interior density jump. Its surface density is $\epsilon$. The enthalpy below $p_b$ is at most $(1+\delta)\delta$.

### Size estimates

A local form of Buchdahl's inequality follows by differentiating

$$
 \left(\sqrt D\, (e^\nu)'/r\right)'
       =e^\nu (m/r^3)'/\sqrt D\le0 .
$$

Integrating inward from $r$ using $m(s)/s^3\ge m(r)/r^3$ gives

$$
 e^{\nu(r)}-e^{\nu(0)}
 \ \ge\ e^{\nu(r)}
 \frac{x+z}{2x\sqrt D}(1-\sqrt D).
$$

Hence $\sqrt D>1/3$. For (14) every finite central pressure produces a finite star. The inequality excludes a horizon, and $\rho\ge\epsilon$ bounds the radius. Pressure crosses zero transversally and mass and radius depend continuously on positive central pressure.

At $p_c=P_0$ the density lies between $\epsilon$ and $(1+\delta)\epsilon$. Call the mass, radius and compactness $M_L,R_L,C_L$. The central enthalpy is $\frac12\log(1+2\delta)$. Since $g\ge(4\pi/3)\epsilon r$, we first obtain $\epsilon R_L^2=O(\delta)$. Then uniformly $g=(4\pi/3)\epsilon r(1+O(\delta))$, so

$$
 R_L^2=\frac{3\delta}{2\pi\epsilon}(1+O(\delta)),\qquad
 C_L=2\delta(1+O(\delta)),
$$

$$
 M_L=\sqrt{\frac3{4\pi\epsilon}}(2\delta)^{3/2}(1+O(\delta))
       \longrightarrow\infty.
 \tag{15}
$$

This star is strictly stable. Normalize $\nu(0)=0$. Then $\Pi\ge c_0\epsilon/r^2$ and $Q\le K\epsilon^2/r^2$ with fixed positive constants. The center trace estimate after (5) gives $\int\eta^2/r^2\le (R_L^2/6)\int\eta'^2/r^2$. The negative term therefore costs only an $O(\delta)$ fraction of the positive term.

### The original star survives

Keep the original central pressure fixed. Its solution is unchanged down to $p_b$ at radius $r_b$ and mass $m_b$, tending to the original radius and mass. Set $\nu(0)=0$ as before. The remaining layer has thickness $O(\delta)$. In fact $\int_{r_b}^R g\,dr\le (1+\delta)\delta$ and $g\ge m_b/r^2$ first force $R<2r_b$, then give the estimate. The added mass is $O(p_b)$ by changing variables to pressure. Both $g$ and $1/g$ stay bounded on the layer.

By strict stability and the compactness argument after (5), the original profile controls $\int\eta'^2/r^2$. Extending a core test constantly to the old surface adds only a nonpositive term. Thus the core energy still controls that derivative norm there, including the squared trace $|\eta(r_b)|^2$. On the new layer

$$
 \int_{r_b}^R Q\,dr\le K p_b,\qquad
 \int_{r_b}^R \frac{dr}{\Pi}
 \le K\int_0^{p_b}\frac{\rho_p\,dp}{(\rho+p)^2}
 \le K/\epsilon .
$$

The last bound uses $(\rho+p)_p=\rho_p+1$. Cauchy–Schwarz bounds the negative layer term by

$$
 K' p_b |\eta(r_b)|^2+
 K'\frac{p_b}{\epsilon}\int_{r_b}^R\Pi\eta'^2\,dr.
$$

Both coefficients tend to zero. This is the step needed when the sound speed becomes extremely small in the transition. It proves coercivity for each sufficiently small $\delta$, since $\Pi r^2$ has a positive minimum for each fixed smooth self-bound profile. The continued star is strictly stable and its mass and compactness tend to their original values.

To achieve the specified lighter mass $M$, replace $\rho(p)$ by $a\rho(p/a)$, multiplying all lengths and masses by $a^{-1/2}$. This preserves compactness and the sign of the radial energy. The necessary scaling tends to a finite positive constant. By (15) the low-pressure branch can still support any prescribed larger mass. In fact it contains all masses between zero and its value in (15), by continuity and the same small-enthalpy stability estimate. Apply this construction to linear reference stars tending to the neutral endpoint from below. The infimum in Theorem 2 follows from (1).

### The maximum mass exists and lies at low compactness

If $p_c\le p_b$ set $r_b=0$. Otherwise $m_b\ge4\pi r_b^3/3$ gives $r_b^2<3/(8\pi)$. The mean-density ordering implies

$$
 (1+\delta)\delta\ \ge\ \int_{r_b}^R g\,dr
 \ \ge\ \frac C2\left(1-\frac{r_b^2}{R^2}\right).
 \tag{16}
$$

Indeed $g(r)\ge m(r)/r^2\ge Mr/R^3$. If $M\ge M_L$, then $R>2M_L\to\infty$ so uniformly $C\le(2+o(1))\delta$. Conversely $M\ge4\pi\epsilon R^3/3$ gives $M\le\sqrt{3/(4\pi\epsilon)} C^{3/2}$. Together with (15) this proves $C\sim 2\delta$ and $M\sim M_L$ for every such star.

To rule out a supremum reached only as $p_c\to\infty$, we show that $p_c\ge2p_0$ implies uniformly bounded mass for small $\delta$. In the region $p\ge p_0$ we have $\rho\le2p$, $z\le d\le3x$ and $x<4/9$, hence $-d\log p/d\log r\le48$. For any $0<\tau<1$,

$$
 x(r)\le \frac{\tau}{2}+\frac23\tau^{-48}z(r).
$$

This follows by splitting the mass integral at $\tau r$ and bounding $p(\tau r)$ by $\tau^{-48}p(r)$. Choose $\tau=1/32$ and then $\eta_0>0$ so small that $z\le\eta_0$ implies $x\le1/32$ and $d\log z/d\log r\ge1$. If $z$ at $p_0$ is below $\eta_0$, it is smaller still at all preceding radii, and $z(s)\le z(r)s/r$ there. Consequently $x(r)\le r^{-1}\int_0^r 2z(s)\,ds\le z(r)$. This gives $-d\log p/d\log r\le 7 z$ and $\log(p_c/p_0)\le7\eta_0$, impossible for sufficiently small $\eta_0$. Hence $r_b$ is bounded below by the positive radius bound at $p_0$. With $m_b\ge4\pi r_b^3/3$ the layer enthalpy estimate again forces $R\le2r_b$, proving the uniform mass bound.

For fixed $\delta$ the mass tends to zero as $p_c\downarrow0$ by the central enthalpy estimate used in (15). Every mass at least $M_L$ therefore occurs in a compact interval of central pressures when $\delta$ is small. Stability including neutrality is closed there, since each test in (3) on a rescaled unit-radius interval gives a continuous inequality. Both maxima exist and (16) applies to every maximizer. Thus the claim in Eq. (7) of Rezzolla and Ecker fails across branches even with smooth matter, while (7) of this paper implies that the most compact member of a closed stable interval has maximum mass on that interval. No uniqueness of a mass maximizer on a general branch is needed.

### A finite separation exceeding a factor of 31

The asymptotic construction also admits a concrete test. Take $\rho_H=1+p$, $\delta=1/200$ and any smooth step as in (14). The certificate brackets the low-pressure solution at $\sigma=1/201$ on the strict part of the linear branch, giving $M_L>266$ after rescaling by $1/\sqrt{4\pi\epsilon}$. By (16), every star heavier than or equal to that star has $C<0.0101$.

A maximum over stable stars exists here without using a smallness threshold on $\delta$. The interval check below also verifies $\sigma<0.8$ or $Z>0.001$ whenever $0\le s\le U(\sigma)$ and $Z,I\ge0$. A stable star with $p_c\ge4$ would have a linear core with $\sigma\ge0.8$. Inside the core $I>0$, so the interval check excludes passage through $s=U(\sigma)$. At the edge of the core $Z=p_b/(1+p_c)<0.001$, impossible. Thus all stable stars have $p_c<4$ and the preceding closedness argument applies.

Now take $p_c=1$. The linear core has $\sigma=1/2$, on the strict stable branch. At $p_b$ the code encloses $s$ in $[1.53501,1.53503]$ by opposite signs of $Z-p_b/2$ and verifies

$$
 0.328<x<0.331,\qquad |k|<0.2,\qquad 4\pi r_b^2<0.8.
$$

Continue to the surface using (9) and (10). While $0.30\le x\le0.35$ and $|k|\le1/2$ we have $A\ge0.75$, so the remaining enthalpy budget permits a log-radius change below $0.007$. Consequently $4\pi r^2<0.82$, $0\le z<0.001$, $d<1$ and $|d-x|\le0.7$. Equations (9) and (10) give $|\dot x|\le0.7$ and $|\dot k|<17$, using $T\le1.002/(0.30)^2$. These bounds prevent exit through any indicated endpoint. The linear equation for $j$ after setting $v=kj$ keeps $j>0$, so $j+(x+z)v>0$ and (5) gives strict stability. The final compactness exceeds $0.32$. Thus a strictly stable star is more than 31 times as compact as any most massive stable star of its equation of state.

The density ratio in this example is deliberately extreme. The theorem is a test of what follows from causality and radial stability alone.

## Proof of the sign lemma

The companion program supplies part of this proof. We give its inequalities in detail to distinguish an interval covering from a grid of sample stars.

### Derivatives to check

In the notation of (11)–(13) put

$$
 U_0=\frac{1+2s Z}{X+Z},\qquad
 B_0=\frac{U_0 K}{D}-\frac{2XK^2}{X+Z},\qquad
 F_0=-\frac{U_0}{D}+\frac{X-Z}{X+Z}K-2XK^2 .
$$

These are $s^2 b_1$ and $s f$ for $B_0,F_0$ at the comparator. Along a linear orbit (10) gives $s\dot k_*=F_0+t B_0$. Differentiating in $\sigma$ at fixed $s$ gives $s\,\partial_\sigma k_*=K_1$. Solve these two directional equations using the Jacobian in (12). The two tests become

$$
 -s^2 E(\mathcal D k_*-b_1)
 =(\gamma+At)(K_1-B_0 X_1)-(Z_1+A X_1)F_0>0 ,
 \tag{17}
$$

$$
 s\,\partial_x(x k_*)
 = K-X\frac{\gamma K_1-Z_1(F_0+t B_0)}{E}<0
 \quad\text{if } Z=I=0.
 \tag{18}
$$

For example $s^2\partial_x k_*=[Z_1(F_0+tB_0)-\gamma K_1]/E$. In the code the symbols $H,I$ of (12) are called $qq,J$. The routine evaluating (17) differentiates $K=H/N$ explicitly up to second derivatives of $X,Z$. The formulas in the linear family use $e>0$. Their algebraic expressions in (17) extend to $e=0$ at regular points, which is enough for the enclosure.

### Power series with a proved remainder

To distinguish the series coordinate from the earlier variable $t$, write $\xi=s/(1+\kappa s)$, $\kappa=1/2$. Equations (11) become

$$
 2\xi(1-\kappa\xi)X_\xi=e+Z-3X,\qquad
 -2(1-\kappa\xi)\left(1-\xi(\kappa+2X)\right)Z_\xi
      =(X+Z)(e+2Z).
 \tag{19}
$$

Compute $X_0,Z_0$, the formal series truncated through degree $n=146$ in $\xi$, with coefficients polynomial in $\sigma-1/2$. Here the zero subscripts denote truncated polynomials. For example, writing $[X]_j$ for a coefficient,

$$
 [X]_j=\frac{[Z]_j+2\kappa(j-1)[X]_{j-1}}{2j+3}
 \qquad(j\ge1).
$$

For $Z$ divide the product on the right of (19) by $1-\xi(\kappa+2X)$ by coefficient recursion, then solve for the next coefficient. Also compute the truncated inverse $I_0$ of $D_0=1-\xi(\kappa+2X_0)$ through degree $n$.

Use 32 intervals with midpoint $\sigma_0=(i+1/2)/32$, $0\le i<32$. Put $h_0=1/32$, $q=(\sigma-\sigma_0)/h_0$ and $T=S/(1+\kappa S)$ with $S=U(\sigma_0+h_0/2)$. The whole required rectangle lies in $|\xi|\le T$, $|q|\le1/2$. Bound power series on the larger disk $|q|\le1$ by the submultiplicative norm

$$
 \|F\|=\sum_{a,b}|[\xi^a q^b]F|\,T^a.
$$

The coefficient recursion gives $\|1-D_0 I_0\|<1$ on each interval as verified below. Hence $\|D_0^{-1}\|\le A_0=\|I_0\|/(1-\|1-D_0 I_0\|)$. Define

$$
 S_0=X_0+Z_0,\quad H_0=e+2Z_0,\quad
 V_0=-2(1-\kappa\xi)(Z_0)_\xi,\qquad
 R_0=\|S_0 H_0-D_0 V_0\|.
$$

The first inverse residual has no terms through degree $n$, and the second has none below degree $n$. The program takes absolute coefficient bounds on **only those degrees that remain**. In detail, for any two polynomials use their lists of norms by $\xi$ degree. The function named tail sums products of entries whose indices add to at least its third argument. With $U_1=T(\kappa+2X_0)$ use the tail of $U_1 I_0$ starting at $n$ for the inverse residual. For $R_0$ add the tails of $S_0 H_0$ starting at $n$ and $U_1 V_0$ starting at $n-1$, and the norm of degree $n$ of $V_0$. Multiplying by $T$ accounts for the one power of $\xi$ removed from the index test.

Put $L_0=1/((2n+5)(1-\kappa T))$ and $\alpha=10^{-11}$. Define
$$
 G_0=2\|S_0\|+\|H_0\|+(\|H_0\|+2T\|V_0\|)L_0+2(1+L_0)\alpha.
$$
The program verifies $L_0<1$, $2T L_0\alpha A_0<1$ and

$$
 \frac{T A_0}{2(n+1)(1-\kappa T)(1-2T L_0\alpha A_0)}
 (R_0+\alpha G_0)
 <\alpha .
 \tag{20}
$$

To see why this certifies the entire tail, write $\Delta X=X-X_0$, $\Delta Z=Z-Z_0$. Inductively assume the tail of $Z$ through degree $m-1$ has norm at most $\alpha$, starting at $m=n+1$. The first recurrence in (19) bounds the corresponding $X$ tail by $L_0\alpha$. The equation for $-2(1-\kappa\xi)(\Delta Z)_\xi$ has denominator $D_0-2\xi\Delta X$ and numerator

$$
 S_0 H_0-D_0 V_0+(2S_0+H_0)\Delta Z+
 (H_0+2\xi V_0)\Delta X+2\Delta Z(\Delta X+\Delta Z).
$$

Only coefficients through $m-1$ on the right are needed. A geometric series for the perturbed inverse gives the second denominator factor involving $A_0$ in (20). Integration of a series starting at degree $n$ gains $T/(n+1)$. This is (20), proving the induction through degree $m$. The resulting series converge absolutely, satisfy (19) in the interior and agree with the regular solution by uniqueness. Their limits apply at the closed edges by continuity, with $D>0$ checked there as well.

On $|q|\le1/2$ the discarded tail contributes at most $\alpha$, $\alpha/h_0$, $3\alpha/h_0^2$ to a value and its first two $\sigma$ derivatives. These constants bound the maxima of $j(j-1)\cdots(j-b+1)2^{b-j}$ for $b=0,1,2$ and $j\ge b$. For efficiency we also drop the powers $q^j$ with $j\ge19$ from the retained polynomials. Their full norm times $19^b 2^{b-19}/h_0^b$ bounds the additional error for derivative $b$.

### Interval covering and replay

The program uses Arb ball arithmetic via python-flint 0.9.0. It builds the formal coefficients at 512-bit precision and recursively bisects the real rectangles in $(q,s)$, using 72-bit precision for the signs. On each cell it checks $X,D>0$. If it cannot prove $Z<0$ or $I<0$, it checks all of (13) using (17). If also neither $Z>0$ nor $I>0$ can be proved, it checks (18). The same pass checks the auxiliary cut $\sigma<0.8$ or $Z>0.001$ used for the finite example. An inconclusive comparison forces subdivision, with a hard failure at the depth limit. The replay succeeded with 31,997 terminal boxes. Changing the arithmetic implementation can change the subdivision count.

The surface routine brackets the root of $Z=0$ by opposite strict signs. It brackets $\sigma_m$ within $0.000000025$ of $0.669868649$ by testing $I$ on the surface, then encloses $C_s$ and $\mathcal M(C_s)$ across that entire interval. For each mass fraction a pair of stable surface points with certified masses bracketing the target bounds $C_q$ by monotonicity. No interpolation between table entries is used.

## Reproduction and limits

Run `uv run --python 3.12 check.py` with its pinned dependency. First it verifies the interval results and the mass-ratio table. A separate numerical diagnostic integrates the linear core in ordinary radius, compares the central derivatives with finite differences, and integrates the transition region in pressure. It uses
$\chi(t)=f(t)/(f(t)+f(1-t))$ with $f(t)=\exp(-1/t)$ for $t>0$ and zero otherwise. For $\delta=1/200$ it finds about $0.32766$ for the compactness of the star with $p_c=1$ and $0.00977$ for the low-pressure configuration in (15). This calculation tests the interpretation of the inequalities. Only the interval part and the estimates in the proofs justify the rigorous bounds.

The Lean file checks algebra behind the pulsation reduction, continuity and growth of the determinant, positivity of the compactness derivative, the slope equation, the sign comparison and the chart derivative. The differential-equation arguments, spectral interpretation and interval certificate are outside Lean.

The results assume a single perfect fluid in equilibrium and that the same barotrope governs radial perturbations. A slow phase conversion or a sound speed for perturbations different from the equilibrium derivative breaks the tangent argument. Rotation, pressure anisotropy and a prescribed crust require separate treatment. A more realistic lower density scale or an observed radius for the other star could rule out the second branch in (14). Mass information alone does not.
