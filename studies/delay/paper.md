## Abstract

How much does the answer to a time-delay measurement depend on knowing which stellar energies a lens galaxy populates? We give a sharp result for a single nonspherical Newtonian lens, with exact extended-image correspondences and the delays of one variable source component. For isotropic tracers with energy law $E_+^p\chi(E)$, $p>3/2$, the Hubble constant is identifiable from ideal velocity profiles at eight sky positions if the shape $\chi$ is known and the stars extend to escape. The luminosity normalization can be unknown. For density tails comparable to $r^{-3-\delta}$, $0<\delta<1$, the sharp worst-case uncertainty scales as

$$
 \alpha+b^{2+\delta}+\epsilon^{(2+\delta)/(p+2+\delta)},
$$

where $\alpha$ measures smooth shape error, $b$ is the known binding cutoff and $\epsilon$ bounds absolute profile error. For the pure quadratic law the upper bound needs only four velocity values at each of the eight positions at any positive resolution. We construct a five-image lens where **one unknown scalar in the energy law** leaves a continuous interval of Hubble constants consistent with exactly the same full spectra on all five open apertures. The stars can be isotropic all the way to escape and the entire low-binding law can remain fixed. This identifies a limit of stellar spectroscopy in a specified inverse problem. The calculation assumes no distribution function for the remaining gravitating matter.

## What a spectrum has to determine

A variable quasar seen in several directions gives time delays in seconds. The conversion to a distance requires the gravitational potential differences between those directions. Extended images constrain derivatives of the potential very well, but two separated patches can still carry different additive constants. Stellar motions are used to supply the missing information. For the observational motivation see Sheu et al. [1, §§2, 7–8] and Forés-Toribio, Kochanek and Muñoz [2, §1]. The exact question studied here concerns ideal intrinsic line profiles with absolute brightness. A fitted dispersion, even a very precise one, generally contains less information.

Two recent comparisons delimit the question. For a spherical system with known orbits, Goel [3, §4] obtains a direct delay formula from the radial light and dispersion profiles. His §5 varies the orbits to obtain ambiguities, and §7 tests the spherical prescription on flattened models. Cao and Xiao [4, §7] give two **single** luminous lenses agreeing in full Newtonian spectra over the whole sky, point images, local relative distortions and delays at different Hubble constants. Their example allows a stellar law depending on angular momentum and has residuals on extended arcs. Their separate spherical construction [5, Theorem 1 and §4.6] matches finitely many moments and readings, and discusses recovery of the spherical force from an occupied escape edge. They explicitly distinguish that limiting experiment from uniqueness with unknown symmetry.

We ask about the intermediate case of **open** resolved image patches, without spherical or axial symmetry, but with isotropic stars. Their velocity endpoint at a given direction sees the deepest location on that ray. Lensing needs a column integral. A full line profile can recover the required combinations of column integrals if the energy law is calibrated. With one additional degree of freedom in that law even agreement on all the open patches can be exact.

## Model and statement

Fix redshifts, the dimensionless expansion history and units for angles and speeds. Write $H=H_0$. Use three coordinates $x=(\theta,z)$ in angular units with physical displacement $D_l x$. For Newton's constant $G_N$ put $\rho=G_N D_l^2\rho_{\rm phys}$ and define

$$
 U(x)=\int_{\mathbb R^3}\frac{\rho(y)}{|x-y|}\,dy,\qquad
 -\Delta_3 U=4\pi\rho.
$$

The total density is $C^2$, with fixed positive bounds

$$
 m(1+|x|)^{-3-\delta}\le\rho(x)\le M_0(1+|x|)^{-3-\delta},
 \qquad 0<\delta<1. \tag{1}
$$

In the weak-field, single-plane, geometric thin-lens model let

$$
 \psi(\theta)=-k\int_{\mathbb R}\big[U(\theta,z)-U(0,z)\big]\,dz,
 \qquad q(\theta)=|\theta|^2/2.
$$

Here $k=2D_{ls}/(c_{\rm light}^2 D_s)$ in radian and physical speed units, with the corresponding conversion in scaled units. The sign uses the positive relative potential $U$. Thus $\Delta_\theta\psi=4\pi k\int\rho\,dz$. This holds distributionally by integrating the Poisson equation with vanishing end flux. Assume $\psi$ is $C^2$ on the apertures. The source map, arrival potential and measured delays are

$$
 y=\theta-\nabla\psi(\theta),\qquad
 \tau(\theta,y)=q(\theta-y)-\psi(\theta),\qquad
 \Delta t_{ij}=K\,\frac{\tau_i-\tau_j}{H}. \tag{2}
$$

The factors $k,K$ are known since the angular diameter distances scale as $1/H$. A change in $H$ correspondingly changes the physical length and mass represented by the same angular model.

The data in (2) consist of the following.

* A finite set of at least three bounded disjoint regular image patches map diffeomorphically onto one connected open source patch. The data give the pairings of corresponding points, **without** the source coordinates.
* At each source point the symmetric matrices $I-D^2\psi(\theta_i)$ span the symmetric two-by-two matrices. The Laplacian $\Delta_\theta\psi$ takes at least two values on the union of patches.
* The relative delays for one variable knot in this patch are known, with at least one nonzero. These data and the pairings are exact.

For spectroscopy fix $p>3/2$, $n=\lceil p\rceil$, and a common cutoff $b\ge0$. Write $F(E)=E^p\chi(E)$ for $E>0$ and $F(E)=0$ otherwise. The stationary phase luminosity is proportional to

$$
 F\big(U(x)-|v|^2/2-b\big).
$$

This is an isotropic equilibrium because energy is conserved. Take a fixed $B$ larger than the common upper bound on $U$ supplied by (1). The positive function $\chi$ on $[0,B]$ has $\chi(0)=1$ and satisfies

$$
 \|\chi-\chi_*\|_{C^{n+1}[0,B]}\le\alpha
$$

for a fixed positive $C^{n+1}$ template $\chi_*$ with $\chi_*(0)=1$. The integral over transverse velocities gives the intrinsic luminosity density **per line-of-sight speed**, displayed as a function of $t=v_{\rm los}^2/2$,

$$
 G(\theta,t)=C\int_{\mathbb R} J(U(\theta,z)-b-t)\,dz,\qquad
 J(u)=(p+1)\int_0^{u_+}F(E)\,dE. \tag{3}
$$

In particular $J(u)=u_+^{p+1}$ for $\chi=1$. The unknown common $C$ lies in a fixed compact subinterval of $(0,\infty)$ and includes the line-of-sight distance factor. The data retain absolute surface brightness, with no independent normalization at each position. Error is measured by the supremum of the absolute difference of (3) on the apertures for $t\ge0$. The model does not separately impose a noiseless brightness integral when profiles are noisy.

The stars are tracers in the total field. Their luminosity is finite even at $b=0$, since their spatial density is $O(U^{p+3/2})$ at large radius. For $p\ge 3/2+\delta$ they can also have a small positive common mass-to-light ratio with nonnegative mass left over, by (1) and the uniform potential bounds. There is no assertion that the residual density has a stationary or stable collisionless distribution function.

**Theorem 1 (sharp uncertainty).** Fix a lens and imaging data as above, a template tracer and its normalization. For candidates giving the same image correspondences and delays and differing in (3) by at most $\epsilon$, one has, as $\alpha,b,\epsilon\downarrow0$,

$$
 \left|\frac{H'}H-1\right|
 \le C_1\left[\alpha+b^{2+\delta}+
 \epsilon^{(2+\delta)/(p+2+\delta)}\right]. \tag{4}
$$

The constant can depend on the fixed lens, geometry, nonzero delay, template and model bounds. It is independent of $\alpha,b,\epsilon$ and of the candidate. A measurement error bound for each model separately gives the same order by doubling $\epsilon$.

Eight fixed sky locations suffice for the upper bound. For integer $p$ and template $\chi_*=1$, if $s=\max(b,\epsilon^{1/(p+2+\delta)})>0$, the $p+2$ velocities specified by $t=js-b$, $1\le j\le p+2$, suffice at each location. At $s=0$ the statement uses continuous profiles or a sequence of stencils approaching zero.

If the density has uniform slack in (1) and the patches have disjoint compact closures, both the $b$ and $\epsilon$ terms are necessary even with the correct stellar law and profiles available over the whole sky. For each $p,\delta$ there is a **single** five-image example with $\chi_*=1$ for which the supremum of the relative discrepancy is at least a positive constant times the entire bracket in (4). Its $\alpha$ term persists with exact profiles at every point of all five image patches. One smooth scalar perturbation of the energy law suffices, supported away from zero binding. The lens, apertures and perturbation direction can be fixed as all three error parameters decrease.

Thus the upper and lower bounds compare the same observations on the apertures. The stronger whole-sky lower bounds apply only to the cutoff and noise terms. No constants uniform across nearly singular imaging configurations are claimed.

## What the images leave free

A change of source coordinates is called a source-position transformation. [Schneider and Sluse, Eq. (8) and §4](https://arxiv.org/abs/1306.4675) recognized that symmetry of the transformed lens Jacobians generally forces a scalar Jacobian for this transformation. See also [Unruh, Schneider and Sluse, §2](https://arxiv.org/abs/1606.04321). We use a precise spanning condition, allow a source translation and track the constants on separate image patches.

Take any regular reference potential $\psi_0$ fitting the image correspondences, for example the true one in the comparison proof. Another solution defines a single differentiable relabeling $f$ of the reference source coordinates. At a source point put $A_i=I-D^2\psi_0(\theta_i)$. Since $Df\, A_i$ is symmetric for all images, the spanning condition makes $Df\, A$ symmetric for every symmetric $A$. Testing the two coordinate projections and then the swap matrix gives $Df=\lambda I$. On any small rectangle the first component of $f$ depends only on the first coordinate, the second only on the second. Equality of their derivatives forces a constant slope there and hence on the connected patch. Thus $f(y)=\lambda y+a$, $\lambda\ne0$, and

$$
 \psi'(\theta)=\lambda\psi_0(\theta)+(1-\lambda)q(\theta)
          -a\cdot\theta+c_i
 \quad\text{on image }i. \tag{5}
$$

In particular the span and Laplacian conditions are invariant between such references. This argument uses the same relative magnification information studied by Tessore [6, §§3–4]. The integration constants $c_i$ matter. Substitution in (2) gives

$$
 \Delta\tau'_{ij}=\lambda\Delta\tau_{0,ij}-(c_i-c_j). \tag{6}
$$

With equal offsets, the scaling and its effect on delays are the classical mass-sheet transformation of [Falco, Gorenstein and Shapiro, §IIb](https://articles.adsabs.harvard.edu/pdf/1985ApJ...289L...1F). The separate offsets survive even when the common scale is fixed.

Local changes of projected potential, including their influence on delays, are established lensing freedoms [4, §§1–2, 7], [7, §6], [8, §II]. We have to estimate both the common scaling and the offsets.

Choose a pair $i,j$ with nonzero measured delay and nonconstant $\Delta\psi_0$ across their union. Such a pair exists. The graph linking images with different arrival times is connected, so constancy on every such pair would imply constancy everywhere. This includes the case of a different constant Laplacian on each image.

On this pair consider the eight functions, with $\theta=(x_1,x_2)$,

$$
 1,\quad x_1,\quad x_2,\quad x_1^2-x_2^2,\quad x_1x_2,\quad
 \psi_0,\quad q,\quad {\bf1}_i. \tag{7}
$$

They are independent. Taking the Laplacian in a linear relation forces the coefficients of $\psi_0,q$ to vanish by the two distinct values. A polynomial vanishing on image $j$ vanishes identically, leaving the indicator coefficient zero as well. The evaluation vectors therefore span dimension eight. Choose eight points giving an invertible matrix. Its last three inverse rows define signed sums $W$ over points, all annihilating every harmonic polynomial through degree two. By (5) the three values $W(C'\psi')$ are

$$
 C'\lambda,\qquad C'(1-\lambda),\qquad C'(c_i-c_j). \tag{8}
$$

The sum of the first two recovers the common $C'$. The point selection can use any imaging-compatible reference, since (5) leaves the column span unchanged and multiplies the determinant by a nonzero constant. We take the imaging inverse problem as exact and impose no stability assumption for finding that reference from perturbed correspondences.

## A column estimate with no logarithmic loss

For this section let $\psi,U,\rho$ describe any admissible candidate. Write $M=\int\rho$, bounded above and away from zero by (1). Suppose $W$ is a compactly supported finite signed measure in the sky plane annihilating the first five functions of (7). Write its second moment matrix as $\int\theta\theta^T\,dW=\beta I$. We claim that, uniformly as $u\downarrow0$,

$$
 L_W(u):=\int W(d\theta)\int_{\mathbb R}(U(\theta,z)-u)_+\,dz
 =-\frac{W\psi}{k}+\frac{\beta}{M}u^2+O(u^{2+\delta}). \tag{9}
$$

The uniformity uses only (1) for the mass, with the test fixed. In particular no uniform bound on derivatives of density is needed.

For $R=|x|\to\infty$, the monopole estimates are

$$
 U(x)=M/R+O(R^{-1-\delta}),\qquad
 \nabla U(x)=-Mx/R^3+O(R^{-2-\delta}). \tag{10}
$$

Indeed within $|y|\le R/2$ first-order bounds on the kernel and its gradient use a truncated first moment $O(R^{1-\delta})$. Outside, the remaining mass is $O(R^{-\delta})$. Where $|x-y|<R/2$ integrate the two locally integrable kernels against the bound $O(R^{-3-\delta})$. These estimates also justify the subtracted projection defining $\psi$.

On any fixed bounded sky disk the small-$u$ superlevel set on a ray is a single interval with endpoints

$$
 z_\pm(\theta,u)=\pm M/u+O(u^{\delta-1}),\qquad
 |\nabla_\theta z_\pm|=O(u^\delta).
$$

A fixed compact core is uniformly positive by (1), and beyond a fixed height (10) gives strict outward decrease. Implicit differentiation gives the slope estimate since $|\nabla_\theta U|=O(u^{2+\delta})$ but $|U_z|\asymp u^2$ at the ends.

First assume $\beta=0$, so $W$ kills **all** quadratics. The reflected Newton kernel averaged against $W$ is

$$
 P(y)=\int |y-(\theta,0)|^{-1}\,W(d\theta).
$$

It is locally integrable in three dimensions even with point masses in $W$, by integrating the absolute kernels first. At infinity second-order Taylor expansion gives $P(y)=O(|y|^{-4})$, so $P\in L^1$. Consequently

$$
 \left|\int U(\theta,z)\,W(d\theta)\right|=O(|z|^{-3-\delta}).
$$

In the convolution with $P$ split at distance $|z|/2$ from $(0,0,z)$. On the near part use the density decay and $\|P\|_1$, on the far part the kernel decay and total mass. In $L_W$ replace the endpoints on every ray by $z_\pm(0,u)$. The displaced portions have length $O(u^\delta)$ and $|U-u|=O(u^{2+\delta})$ there by (10), for a total error $O(u^{2+2\delta})$. The subtracted $u$ now cancels and the common omitted tails cost $O(u^{2+\delta})$ by the convolution estimate. This proves (9) for $\beta=0$.

To handle the trace, choose a smooth compactly supported bump $f$ of integral one on the sky. The measure $\Delta_\theta f\,d\theta$ has zero mass and first moments and second moment matrix $2I$. Apply Green's identity to the superlevel region on a cylinder containing the support of $f$, extended constantly in $z$. With the outer normal pointing toward smaller $U$,

$$
 L_{\Delta f}(u)
 =-4\pi\int_{U>u} f\rho\,d^3x
   +\int_{U=u} f|\nabla U|\,dS.
$$

The omitted density costs $O(u^{2+\delta})$. Each of the two level sheets contributes $u^2/M+O(u^{2+\delta})$ by (10) and the slope bound. The full density term is $-(\Delta f)\psi/k$, by the projected Poisson equation with the indicated pairing. Subtracting $(\beta/2)\Delta f\,d\theta$ from $W$ now proves (9). In particular we only needed transverse harmonic cancellations and a computable trace structure. Taking two transverse derivatives of the far Newton kernel and estimating their absolute values directly could introduce a logarithm.

## From velocity samples to calibrated columns

First take integer $p$ and $\chi_*=1$. For $t+b>0$ the $p$th derivative in (3) for this template is

$$
 G^{(p)}(\theta,t)=(-1)^p(p+1)!\, C\int (U-b-t)_+\,dz.
$$

For an allowed $\chi$ the discrepancy from that formula with the **same** $U,C$ is $O(\alpha)$. Indeed $J^{(p)}(x)$ differs from $(p+1)!\,x_+$ by at most a constant times $\alpha x_+^2$ since $\chi(0)=1$, and $\int U^2\,dz$ is uniformly bounded. For $s\ge b$, $s>0$, define

$$
 D_\ell=s^{-p}\sum_{j=0}^p(-1)^{p-j}{p\choose j}
 G(\theta,(\ell+j)s-b),\qquad
 A_\ell=(\ell+p/2)^2+p/12,\qquad \ell=1,2 .
$$

Repeated integration over the step intervals averages the derivative at $b+t=s(\ell+V_1+\cdots+V_p)$ for independent uniforms on $[0,1]$. The second moment of this energy is $s^2 A_\ell$. Hence the combination

$$
 Z(\theta)=\frac{-k}{(-1)^p(p+1)!}
       \frac{A_2D_1-A_1D_2}{A_2-A_1}
$$

removes the unknown $u^2$ term in (9). With profile errors at most $\epsilon$,

$$
 W Z=C\,W\psi +O(\alpha+s^{2+\delta}+\epsilon s^{-p}). \tag{11}
$$

For $p=2$ use weights $-k(11,-27,21,-5)/(36s^2)$ in order of increasing $t$. Each observation is a value of the line density. Finite-width spectral bins require an additional error analysis.

### Real powers and a general template

Here the same bound uses integrations of continuous profiles. For functions of nonnegative energy let $*$ denote convolution from zero and put

$$
 I^\nu h(x)=\frac{1}{\Gamma(\nu)}
       \int_0^x(x-y)^{\nu-1}h(y)\,dy\quad(\nu>0),
 \qquad I^0 h=h .
$$

The beta integral gives $I^a I^b=I^{a+b}$. Let $\nu=n-p\in[0,1)$ and $A=\Gamma(p+2)$. Then

$$
 J(x)=x^{p+1}+I^{p+2}r_\chi(x),\qquad
 r_\chi=(p+1) I^\nu\left[\frac{d^{n+1}}{dx^{n+1}}
                   \big(x^p(\chi(x)-1)\big)\right]\quad(x>0).
$$

Indeed the differentiated function has vanishing jets through order $n$ at zero before differentiation, and the displayed derivative is $O(x^{-\nu})$, integrable at zero. Integrating back $n+2$ times yields the formula. In particular $r_\chi$ is bounded and $\|r_\chi-r_*\|_\infty=O(\alpha)$, where $r_*=r_{\chi_*}$. Equivalently, convolution by $J$ is $I^{p+2}(A\,{\rm Id}+r_\chi*)$.

Choose a signed smooth function $g$ compactly supported in $(1,2)$ with $\int g=1$, $\int u^2 g(u)\,du=0$, by combining two bumps at different energies. Set $g_s(u)=s^{-1}g(u/s)$ and solve on $[0,B]$

$$
 (A\,{\rm Id}+r_* *)D_s= I^\nu g_s^{(n)}. \tag{12}
$$

The inverse is a multiple of the identity plus convolution by a bounded kernel. Its series converges since the $j$th convolution power of a bounded kernel has magnitude at most $\|r_*\|_\infty^j x^{j-1}/(j-1)!$ for $j\ge1$. Thus $D_s$ vanishes below $s$ and $\|D_s\|_1=O(s^{-p})$. For the latter bound scale the right side to $s=1$. If $\nu>0$, its tail is $O(x^{\nu-1-n})$ by $n$ integrations by parts, and for $\nu=0$ it is compactly supported.

For the template, $J_* *D_s=I^2 g_s$ because $I^{p+2}I^\nu g_s^{(n)}=I^2g_s$. For an alternative shape,

$$
 J*D_s-I^2g_s=(r_\chi-r_*)*
            (A\,{\rm Id}+r_* *)^{-1} I^2g_s .
$$

The right side has magnitude at most a constant times $\alpha x^2$ at energy $x\in[0,B]$, since $|I^2g_s(x)|\le x\|g\|_1$. Thus the smooth shape error remains bounded independently of the large norm of the differentiating kernel. Take

$$
 Z(\theta)=-k\int_s^B D_s(t)\,G(\theta,t-b)\,dt .
$$

Interchanging integrations is legitimate for fixed $s>0$ by bounded energies, bounded support in $z$ above threshold and integrability of the weights. The resulting column integrand before the factor $-kC$ is $\int g_s(u)(U-u)_+\,du+O(\alpha U^2)$. Formula (9) and the two moments of $g$ prove (11).

### Estimating the distance scale

Use (11) for the last three rows of the inverse evaluation matrix. Call the results $X,Y,Z_3$. By (8) and (6),

$$
 \widehat H=\frac{K}{\Delta t_{ij}}\,
       \frac{X\Delta\tau_{0,ij}-Z_3}{X+Y}.
$$

The ideal denominator is bounded away from zero. To see uniformity in the candidate, take the baseline as reference and use the same profiles in this formula for both fits, with discrepancy at most $\epsilon$. The three ideal coordinates for a candidate differ from those of the baseline by at most the error in (11), so the ideal numerator is bounded as well. This gives (4) with the stated choice of $s$. For $b=\epsilon=0$ take $s$ down to zero. No noiseless finite stencil at a single fixed spacing is asserted to give exact identification.

## An outer redistribution invisible to the tracers

We first prove necessity of the cutoff and noise terms with **no** variation of the stellar law. Suppose both inequalities in (1) have uniform slack relative to $(1+|x|)^{-3-\delta}$. Take a smooth compact sky function $P$ equal to $\tau_i/k$ near each image closure for the one knot. Take a smooth function $h$ of integral one supported inside $(1,2)$. For large $R$ add

$$
 V(\theta,z)=\gamma R^{-3-\delta}P(\theta)h(z/R)
$$

to $U$. The density change $-\Delta_3 V/(4\pi)$ has magnitude $O(|\gamma| R^{-3-\delta})$ where $|x|\asymp R$. A fixed small $\gamma\ne0$ preserves (1). It is a signed redistribution with zero total mass and with actual Newton potential $V$, by Poisson's equation and uniqueness of the decaying solution. Both total densities remain positive.

The projected potential changes by $-\gamma R^{-2-\delta}\tau_i$ on patch $i$ up to one common constant. All image gradients and magnifications there are intact. All delays of the knot in seconds agree on choosing $H'/H=1+\gamma R^{-2-\delta}$. When the patches contain all images of a smaller closed source region in their interiors, the construction also preserves completeness on that region. Outside the patch neighborhoods the original source map on the compact perturbation support stays a positive distance from the region, and the perturbation tends to zero in first derivatives. We may always work with such a smaller region in the example below.

On the support $U+|V|=O(1/R)$. The absolute profile difference at every sky location and velocity is therefore

$$
 O\!\left(R\cdot R^{-p}\cdot R^{-3-\delta}\right)
       =O(R^{-p-2-\delta})
$$

by (3). Taking $R$ a sufficiently large constant times $\epsilon^{-1/(p+2+\delta)}$ proves the noise lower bound. Alternatively take $R$ a sufficiently large constant times $1/b$. The perturbed slab then emits no light in either model and the profiles coincide exactly. These scalings concern an unbounded, finite-mass Newtonian halo in the ideal thin-lens equations. Extrapolating the rates to a physically truncated or cosmologically deep halo would require different equations or priors.

## A single uncalibrated parameter can conceal the delay

We next construct the $\alpha$ lower bound. The mechanism is an exact exchange between a small change of the stellar energy law and a small change of how much of each potential level lies along the line of sight.

### A nonspherical starting lens

Use scaled units with $k=1$. Write $\theta=(x,y)$, $s=x^2+y^2$, $w=s+z^2$, and set

$$
 m_1=(1+\delta)/2,\quad l=1/\max(1,2\delta),\quad
 a=1/20,\quad d=1/1000,
$$

$$
 C_j=\int_{\mathbb R}(1+t^2)^{-j}dt,\qquad
 C_*=\tfrac12\,{\rm B}(1/2,6).
$$

Start with

$$
 \begin{aligned}
 U={}&(1+w)^{-1/2}-\frac{l}{C_{m_1}}(1+w)^{-m_1}\\
    &-\frac{a}{C_{5/2}}(x^2-y^2)(1+w)^{-5/2}
      -\frac{d}{C_*}xy(1-4w)_+^5.
 \end{aligned} \tag{13}
$$

Its projected potential up to a constant is

$$
 \psi=\log(1+s)+l(1+s)^{-\delta/2}
           +a(x^2-y^2)(1+s)^{-2}+dxy(1-4s)_+^{11/2}. \tag{14}
$$

Here $C_{5/2}=4/3$, $C_*>1/3$ and $l/C_{m_1}\le1/4$. To check the last inequality, integrate $(1+t^2)^{-m_1}\ge1-m_1 t^2$ up to 1 and use $t^{-2m_1}(1-m_1/t^2)$ beyond 1. This gives $C_{m_1}\ge2/\delta$.

The negative Laplacian of $(1+w)^{-j}$ is $2j[3+(1-2j)w](1+w)^{-j-2}$. Thus the first line of (13) supplies at least

$$
 \tfrac32(1+w)^{-5/2}
       +\frac{2m_1 l\delta}{C_{m_1}} w(1+w)^{-m_1-2}
$$

to $-\Delta_3 U$. For either harmonic quadratic $P$ in (13), $\Delta_3(P f(w))=P(4w f''+14f')$. Relative to $(1+w)^{-5/2}$ the shear term costs at most $35a/(4C_{5/2})<0.33$, using $w/(1+w)^2\le1/4$. The compact term costs less than $0.4$ since $|xy|\le1/8$ there and $|4wf''+14f'|\le600$ for $f=(1-4w)^5$ on $[0,1/4]$. Hence (1) holds with slack for suitable bounds, and (13) is the Newton potential of its positive $C^2$ density.

The field is even in $z$ and strictly decreasing in $|z|$ for $|z|>0$. At fixed $\theta$, the leading $w$ derivative is $-\tfrac12(1+w)^{-3/2}$ and the remaining terms in absolute value cost less than $0.30(1+w)^{-3/2}$ in total. Also $U\le1$, since $1-(1+w)^{-1/2}\ge w/[2(1+w)^{3/2}]$ dominates the two angular corrections. These bounds leave a common high-energy band for the construction.

For a centered source the only image in $s\le1/4$ is the origin. Indeed the radial part of $\nabla\psi$ there is $F_s(s)\theta$ with

$$
 F_s(s)=\frac{2}{1+s}-\frac{\delta l}{(1+s)^{1+\delta/2}},
 \qquad E_s(s)=\frac{2a(1-s)}{(1+s)^3}.
$$

Here $F_s\ge1.2$ and the angular perturbation to the gradient has norm below $0.11|\theta|$ away from the origin. Outside this core the angular derivative forces an axis. On the two axes respectively solve $F_s+E_s=1$ and $F_s-E_s=1$. Both left sides decrease strictly, since $F_s'\le-1.25/(1+s)^2$ and $|E_s'|\le0.4/(1+s)^2$. Each crosses one in $(1/4,1)$. This gives four further images. Their radial eigenvalues of $I-D^2\psi$ are positive, and their transverse eigenvalues are $4a/(1+s)^2$ on the $x$ axis and $-4a/(1+s)^2$ on the $y$ axis. The two diagonal matrices thus span the diagonal subspace. At the center the matrix is negative definite with off-diagonal entry $-d$, giving the third direction. The traces differ and the arrival potential decreases strictly from the center to the first positive root along either axis. All five images are regular, with nonzero delay contrasts. The source map is proper by (14), so every sufficiently small source patch around zero has exactly five regular inverse patches with the required properties.

At each of these five image centers $\theta_i$,

$$
 U(\theta_i,0)\ \ge\ \frac{3}{4\sqrt2}-\frac{a}{4C_{5/2}}>0.52.
$$

Also $U>0.6$ on $w\le1/4$. In particular levels in $(0.501,0.515)$ have smooth crossings off the compact term's boundary and are above half the maximum potential.

### Preparing independent column changes

Write the depth of a level as

$$
 D(\theta,u)=\big|\{z: U(\theta,z)>u\}\big|,\qquad u>0 .
$$

For the even decreasing fields here, the positive crossing is $z=D/2$. We may therefore modify $D$ smoothly inside a compact band of regular levels and invert it back to $U$, provided strict decrease in $u$ is preserved. Compact $C^2$ changes sufficiently small in this construction preserve positivity of density, by the inverse function theorem and the positive minimum on the compact region. We use $C^4$ or smoother modifications so that density stays $C^2$.

Choose five distinct energies $v_j$ in $(0.501,0.515)$. Near each $(\theta_i,v_j)$ replace $D$ by its second Taylor polynomial in the three variables $(\theta,u)$ plus $e_{ij}(u-v_j)^2$. Use smooth cutoffs equal to one in a product neighborhood of radii $r/2$ and zero outside radii $r$, with disjoint supports and derivatives of order $k$ bounded by constants times $r^{-k}$. Choose arbitrarily small $e_{ij}$ so that the matrix $Q$ of coefficients of $u^2$ in these polynomials is invertible. Adding a small scalar to its diagonal suffices since the determinant is monic in that scalar.

For $0\le k\le2$ the depth change in $C^k$ is $O(r^{2-k}(r+\max|e_{ij}|))$. First choose the coefficients sufficiently small, then $r$ sufficiently small. The modified potential has the required regularity and density bounds and remains strictly decreasing on the altered segments. Its sky potential changes, up to a constant, by minus the integral of the depth change in $u$ by the layer-cake formula. Its derivatives of orders one and two therefore change by $O(r^2)$ and $O(r)$ respectively. The five regular images move by $O(r^2)$ and remain inside the polynomial cores. For detail, in fixed small convex neighborhoods of the original roots the perturbed source derivative stays uniformly close to each invertible derivative at the root. Solving with that fixed inverse is a contraction, and the residual at the old root is $O(r^2)$. A compact gap and properness exclude extra images. The spanning, delay and trace conditions persist.

Fix the resulting lens as the baseline. Shrink the source patch once so each image closure stays strictly inside the corresponding core. Use $D,U,\tau_i$ from now on for this baseline, with $\tau_i$ evaluated for its centered variable knot. For every $\theta$ in each core the depth is exactly quadratic in $u$ on the five chosen subintervals, with coefficients $Q_{ij}$ of $u^2$ independent of $\theta$. The lower coefficients may depend on $\theta$.

### A hidden change in an entire continuous spectrum

In each subinterval choose a signed smooth kernel $r_j$ supported strictly inside it, satisfying

$$
 \int v^k r_j(v)\,dv=0\ (k=0,1,2),\qquad \int v^3r_j(v)\,dv=-3 .
$$

For instance take half the third derivative of a compact bump of integral one. Another choice is four translates of a common normalized bump at offsets $0,h,2h,3h$ with weights $(1,-3,3,-1)/(2h^3)$ and $h$ small. For a kernel $R$ put

$$
 T_R D(\theta,u)=\int_0^\infty R(v)D(\theta,u+v)\,dv.
$$

In a core, $T_{r_j}D$ vanishes for all sufficiently small $u\ge0$ by the quadratic identity. It also vanishes near the top of the column by support. Nevertheless for $\theta$ in core $i$,

$$
 \int_0^\infty T_{r_j}D(\theta,u)\,du
   =\int r_j(v)\int_v^\infty D(\theta,t)\,dt\,dv=Q_{ij}. \tag{15}
$$

The inner primitive has cubic coefficient $-Q_{ij}/3$ on the support. All these integrals converge since $v$ stays away from zero.

Choose weights solving $Qw=(\tau_i)_i$ and put $R=\sum_j w_j r_j$. Take a smooth sky cutoff $\xi$ equal to one on all image closures and supported inside their cores. Form

$$
 D_\eta=D+\eta\,\xi\,T_R D,\qquad
 F_\eta=F_0-\eta(F_0*R),\qquad F_0(E)=E_+^p. \tag{16}
$$

The depth change is smooth enough even when $u+v$ passes the top. Indeed $T_R D$ equals the $z$ integral of the smooth primitive of $R$ up to $U(\theta,z)-u$, extended by zero for negative upper endpoint. On the sky support the affected $z$ are uniformly bounded. Together with the two end cancellations this gives a compact $C^4$ change away from the equator $z=0$ and infinity after inversion. For small $|\eta|$ we again have a positive density satisfying (1). Formula (15) changes $\psi$ by $-\eta\tau_i$ up to a common constant on every patch. The source map and its derivatives there are fixed. The same gap argument as before excludes additional images over a smaller closed source region. All relative delays agree in seconds with $H_\eta=(1+\eta)H$.

The new law agrees with $E^p$ throughout a fixed neighborhood of zero. Differentiation of $R$ gives smoothness of the convolution correction. Dividing the correction by $E^p$ gives a fixed smooth shape direction on $[0,B]$. For small $|\eta|$ the law remains positive and strictly increasing on accessible positive energies. For $p=2$ and $r_j=h_j'''/2$, the change is simply $-\eta\sum_j w_j h_j(E)$, confined to the selected bands.

Finally (3) can be written by integration over energy as

$$
 G(\theta,t)=C(p+1)\int_0^\infty F(v)D(\theta,t+b+v)\,dv .
$$

On every aperture $\xi=1$. The two first-order terms from (16) cancel by associativity of these integrals. The quadratic term contains $R*R$, supported above $1$, whereas the baseline potential never exceeds $1$ and its top was unchanged. That term is identically zero. All profiles agree **exactly**, including their brightness, for every $b\ge0$, with the very same $C$. The calculation needs no subtraction of divergent depth integrals at $u=0$.

Taking $|\eta|$ a sufficiently small constant times $\alpha$ gives the third lower bound. The maximum of the three lower bounds is at least one third their sum. The fixed baseline works for each construction. This completes the proof of Theorem 1.


## Numerical and algebraic checks

Run `uv run --python 3.12 check.py`. The synthetic experiment sets $\delta=1/2$, $p=2$, $b=0$, $\chi=1$, $C=1.7$ in (13) **before** the depth modifications. The five images have a central member and opposite pairs at radii $0.7554951036$ and $0.7282931715$. The arrival potentials of the two outer pairs relative to the center are $-0.07099514$ and $-0.04808696$. We take four slightly displaced or central rays on each of the center and positive $x$ branches. Root solves from all five starting images at each sampled source and derivatives of (14) check regularity and spanning there.

The reference for (7) is deliberately distorted to $0.8\psi+0.2q+0.013\,{\bf1}_{\rm center}$ on the sampled pair. We integrate the actual line profiles in (3) in the coordinate $z=\sinh w$ to the moving boundary, then infer the delay and the normalization from the resulting values. The comparison uses the same measurements and just $D_1$ in place of the trace-corrected combination.

| Energy step $s$ | Absolute relative error in $H$ using $D_1$ | With both differences |
|---:|---:|---:|
| $1/32$ | $4.274\times10^{-3}$ | $9.998\times10^{-5}$ |
| $1/128$ | $2.596\times10^{-4}$ | $2.104\times10^{-6}$ |
| $1/512$ | $1.605\times10^{-5}$ | $6.059\times10^{-8}$ |
| $1/2048$ | $9.984\times10^{-7}$ | $1.850\times10^{-9}$ |

This is a bias check with high precision quadrature and no measurement noise. The matrix in this choice of coordinates has infinity-norm condition number about $3.02\times10^6$. This conditioning alone limits the observational conclusions one can draw. For $p=2,\delta=1/2$ the worst-case profile-error exponent in (4) is only $5/9$.

Two further checks separate the lower-bound mechanisms.

* On a ray with a unit plateau multiplier we integrate the added profile from a normalized slab kernel proportional to $(w-1)^6(2-w)^6$ on $1\le w\le2$. The column perturbation is $R^{-5/2}$. The central profile perturbation times $R^{9/2}$ rises from $1.31074$ at $R=64$ to $1.36062$ at $16384$, approaching the monopole limit $1.36397$. The test isolates one column and its scaling. Positivity for the full spatial perturbation uses the small multiplier in the proof.
* For an independent exact transport test, take depth $(1-u)(2-u)$ on $[0,1]$, zero above it. A normalized polynomial beta bump $h$ on $[3/5,4/5]$ gives $T_{h'''/2}D=h(1-u)+h'(1-u)/2$ by integration by parts. Its column integral is one. Rational polynomial integration verifies equality of the two exchanged profile contributions at $101$ values of $t$, including $40$ nonzero exchanges. This checks the cancellation separately from the physical realization by local surgery.

A separate numerical check of (12) uses a noninteger power $p=7/4$ and a linear template shape. All 18 forward integrals agreed within absolute error $10^{-23}$ with the calibrated response or its predicted shape change. The review gives details.

With Lean 4.37.1, `lean formal/Delay.lean` from the repository root verifies the scalar relabeling from three spanning matrices, the Fermat difference, the quadratic-law stencil with residuals, elimination of the luminosity normalization and the two translated-weight identities in (15). The analytic estimates, potential construction and asymptotic optimality are proved in the text.

## Scope and relation to other reconstructions

The joint inference of a potential and an orbit distribution from line profiles has a long history. In spherical systems [Dejonghe and Merritt, pp. 531–534](https://articles.adsabs.harvard.edu/pdf/1992ApJ...391..531D) discuss inversion in a given potential and the strong restrictions imposed by a nonnegative distribution. See also [Merritt, §2](https://articles.adsabs.harvard.edu/pdf/1993ApJ...413...79M). Our ambiguity requires constructing an admissible isotropic law and a compatible mass distribution for each member of a family while also matching lensing and delays.

The positive result uses a specified isotropic energy law. Knowing that the orbits are isotropic is a weaker assertion, as the exact example demonstrates. It matters that spectroscopy is limited to the monitored apertures. In (16) the energy law changes everywhere while the depth is adjusted only in the selected sky regions. Additional spectra away from them can expose the difference. The construction also exploits separate potential constants for a single variable knot. Multiple knots with independent delay differences across the same patches can cancel such constants [4]. Even ideal intrinsic spectra require that templates, foreground contamination and the instrumental response be controlled before the assumed profile error applies. The theorem treats none of the errors in imaging, redshifts or delay estimation.

Earlier methods already target the projected potential from kinematics. Sarli et al. [9, §2] deproject velocity dispersions, assume spherical symmetry, prescribed anisotropy and a polytropic pressure relation, then reproject the gravitational potential. Jung [10, Theorems 3–4 and Proposition 5] uses spherical exterior shell continuation and particular aperture records, and [11, §§2–3] gives common-interior spherical witnesses with nonluminous outer shells and exact point-image data. These are important distinctions. The claim here is the **sharp joint error law** for full line densities and the **isotropic shape ambiguity** at zero cutoff on open image patches under the stated assumptions. The general possibility of stellar or potential degeneracies, the use of finite differences, and the inversion of a power kernel separately are established ideas. Priority screening through 1 January 2027 is summarized in the review.

## Sources

1. Sheu et al., [TDCOSMO XXV. Measuring $H_0$ to 6.5% precision with quasar strong lensing and maximally flexible mass-sheet dynamics](https://arxiv.org/abs/2604.14145v4), §§2, 7–8.
2. Forés-Toribio, Kochanek and Muñoz, [Dynamical Systematics for Time Delay Lenses and the Impact on the Hubble Constant](https://arxiv.org/abs/2602.03934v2), §1.
3. Goel, [Even Perfect Lens Images and Velocity Dispersions Cannot Fix the Hubble Constant Without the Stellar Orbits](https://doi.org/10.5281/zenodo.25783076), v1, §§4–5, 7.
4. Cao and Xiao, [Which time delays identify the Hubble constant?](https://doi.org/10.5281/zenodo.25665360), §§1–2 and 7, especially (P1)–(P3) and the discussion of point and extended images.
5. Cao and Xiao, [Does Spatially Resolved Stellar Spectroscopy Break the Mass-Sheet Degeneracy?](https://doi.org/10.5281/zenodo.25721006), Theorem 1 and §4.6.
6. Tessore, [Observable properties of strong gravitational lenses](https://arxiv.org/abs/1611.05452v2), §§3–4.
7. Liesenborgs, Perera and Williams, [Extrapolating the projected potential of gravitational lens models. Property-preserving degeneracies](https://arxiv.org/abs/2402.17591v1), §6.
8. Meena et al., [How much can shape degeneracies affect the Hubble constant measurement?](https://arxiv.org/abs/2610.15999v2), §II.
9. Sarli et al., [Reconstructing the projected gravitational potential of galaxy clusters from galaxy kinematics](https://arxiv.org/abs/1304.7681v1), §2.
10. Jung, [Free-Exterior Analytic Deprojection for Spherical Mass-Sheet and Force Identifiability](https://doi.org/10.5281/zenodo.25708433), v1.0.5, equations (1), (8), Theorems 3–4, Proposition 5.
11. Jung, [Galaxy-Halo Mass Witnesses with Finite Time Delays and Identical Stellar Spectra](https://doi.org/10.5281/zenodo.25727334), v1.0.1, §§2–3.
