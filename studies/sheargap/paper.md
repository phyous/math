## Abstract

A foreground galaxy can produce the same three images, fluxes, time delays and stellar spectra for two values of the Hubble constant. How far inward must a weak lensing measurement reach to exclude that ambiguity? For the spherical benchmark in Jung [1, Case II], including the specified local image transformations, the answer is **14.8313582232 times the stellar radius**. Exact reduced shear from any smaller radius to infinity rules out the pair. For every larger radius, smooth examples exist even with matter in the measured region. In an explicit example the shear agrees from radius 16 outward with over 27 percent of the projected mass still outside 16. A mass lower bound explains the price of approaching this threshold. We certify a square-root law there, sharp masses at ten intervening radii and the global mass infimum with its large-radius correction. Without imposing any magnification or source-rescaling condition we can still exclude the target ratio at radius 12.

For a separate, local experiment, fix the lens and bring the exact shear measurements down to $1+h$, just outside the stars. With a decreasing density of nonzero slope there, the sharp ambiguity in the Hubble ratio is of order $h^{11}$ under an explicit response test, and of order $h^{10}$ under a second test when only fluxes constrain the image magnifications and the source can move. We give the leading constants and a rule for the exponent at exceptional responses. The small-gap result concerns ideal precision. The finite benchmark optimizes over lenses and uses no extrapolation from either power law.

## The two experiments

Delays determine a distance once differences in the light-travel-time function of the lens are known. Local changes in mass can preserve the images and change this function. Weak lensing farther out probes the mass needed to make such changes. Khadka et al. [2, §§4.3–5] study the precision available from stacked weak lensing profiles and a model for the mass sheets. Here the data are exact in a single spherical system. The question is what information remains missing even then.

We use the thin-lens equations with one lens plane, fixed redshifts and fixed dimensionless cosmology. Write $H$ for the Hubble constant. Distances scale as $1/H$. Radii are in units of the angular tracer cutoff $\theta_\star$. The corresponding length unit at the lens is $D_l\theta_\star$. Use a smooth, nonnegative, nonincreasing spherical total density with finite mass,
$$
\rho(r)=G_N (D_l\theta_\star)^2\rho_{\rm phys}(D_l\theta_\star r),
\qquad k=\frac{2D_{ls}}{c^2D_s\theta_\star}.
$$
The Newtonian potential $\Phi$, zero at infinity, satisfies $\Delta\Phi=4\pi\rho$. The convergence $\kappa$ is $2\pi k$ times the line integral of $\rho$. As functions of squared projected radius $t=R^2$ write
$$
 B(t)=\frac1t\int_0^t\kappa(v)\,dv,\qquad 2\psi'(t)=B(t).
$$
For signed coordinate $s$, source position $\beta>0$ and angular potential $\psi$, set
$$
 G(s)=s(1-B(s^2)),\qquad
 \tau(s)=\tfrac12(s-\beta)^2-\psi(s^2).
$$
An image satisfies $G(s)=\beta$. Its tangential and radial inverse magnification eigenvalues are $1-B=\beta/s$ and $G'=1+B-2\kappa$. The delay in seconds is proportional to $\Delta\tau/H$. Image flux for a fixed intrinsic luminosity is proportional to $H^2$ divided by the absolute product of the eigenvalues. All comparison lenses have the same $\Phi$ throughout $r\le1$. This idealizes exact information on the force **and the potential level**. It permits the same confined tracer equilibrium and spectra. We do not infer $\Phi$ from a particular set of measurements.

Our finite benchmark uses Jung's [1, §§2–3] Case II, reordering by increasing radius,
$$
 (s_1,s_2,s_3)=(-0.25,-0.65,0.88),\quad
 t_i=s_i^2,\,
 \lambda=H_1/H_0=730/673,\quad
 T=\tau_0(s_2)-\tau_0(s_3)=0.020001.
 \tag{1}
$$
The two sources are at $\beta$ and $\lambda\beta$, with $\beta$ free. The images are regular and there are no others. Impose the eight conditions
$$
 D(t)=\psi_1(t)-\lambda\psi_0(t)-(1-\lambda)t/2,\qquad
 D'(t_i)=D''(t_i)=0,\qquad D(t_1)=D(t_2)=D(t_3).
 \tag{2}
$$
Both eigenvalues scale by $\lambda$ and all Fermat differences scale by $\lambda$. Thus all delays and observed fluxes agree, while the geometric magnifications differ by $\lambda^{-2}$. This confluent mass-sheet condition controls more than fluxes. We maintain the positive isotropic cubic tracer of [1]. The common interior and the value of the remaining delay can vary across candidate pairs.

In addition, the reduced tangential shear
$$
 g(R)=\frac{B(R^2)-\kappa(R^2)}{1-\kappa(R^2)}
$$
must agree at **every** $R\ge A$, with $A>1$. We use the same source efficiency, or shear calibrated to it. The radius $A$ is the inner edge of continuous coverage. Common additional material outside $A$ is allowed.

The second experiment fixes one reference lens with its three regular images inside 1. We seek alternatives for $H$, subject to exact agreement on the observations as $A=1+h$ decreases toward 1. The source may scale as in (2), stay fixed, or move freely subject to flux agreement. We treat the three cases separately below.

## Finite benchmark

Use the angular mass moment
$$
 M=12\pi k\int_0^\infty r^2\rho(r)\,dr .
$$
For fixed $\theta_\star$, the physical mass is $c^2 D_l D_s\theta_\star^2 M/(6G_N D_{ls})$. Equality of $M$ allows different physical masses. Let $M(A)$ be the infimum of this common angular moment over the smooth pairs above.

**Theorem 1.** A pair exists exactly for $A>A_\ast$, where
$$
 |A_\ast-14.831358223199437217|<5\cdot10^{-19}.
$$
For every such $A$ one may take both supports strictly inside $A$ or both extending beyond it. The mass infimum has the expansions
$$
\begin{aligned}
 M(A)&=M_\ast-C_\ast\sqrt{A-A_\ast}+O(A-A_\ast),&& A\downarrow A_\ast,\\
 M(A)&=M_\infty+C_\infty/A+O(A^{-2}),&& A\longrightarrow\infty,
\end{aligned}
\tag{3}
$$
where the four constants are respectively
$$
 45.725877106735,\qquad 22.745227360507,\qquad
 12.376796280939,\qquad 89.707681311499
$$
to within $10^{-12}$. Even if only the angular mass is required to agree in place of any outer shear data, $M_\infty$ is the sharp infimum and is unattainable. The following smooth infima have errors below $10^{-8}$.

| $A$ | $M(A)$ | $A$ | $M(A)$ |
|---:|---:|---:|---:|
|14.85|42.768005746|22|19.463343839|
|15|37.638715922|23|18.920949812|
|16|28.655553420|29|16.889542442|
|17|25.316568480|45|14.865681076|
|20|20.924427281|100|13.360857126|

The ten values and both expansions are also sharp if $A$ instead caps the full support and the two moments must agree. The numerical proof specifies no transition radii between the different optimizers in the table. Monotonicity of $M(A)$ gives brackets there.

Jung [1, Theorem 1] attains about $16.8898$ inside 29. The small difference at 29 shows how close that construction is to optimal. The cost of moving to 15 is much larger, more than doubling the required mass. The two questions in [1, §6, items 1 and 3] allow other experiments too. In particular the unequal masses and different delay of Case I fall outside Theorem 1.

## Why the only available freedom lies in a shell

For $R\ge1$, $B(R^2)<1$ because $B$ decreases weakly and $B(t_3)<1$. Also $\kappa\le B$. For $F(R)=1-B(R^2)$ we have
$$
 (\log F)'=\frac{2g}{R(1-g)},\qquad F(\infty)=1.
 \tag{4}
$$
The shear therefore fixes $B$ and $\kappa$ throughout $[A,\infty)$. This is the single-efficiency form of a familiar weak-lensing inversion, compare Mistele and Durakovic [3, Eqs. (9)–(11)]. The limit $R^2 B(R^2)\to2M/3$ fixes $M$. The spherical projection also fixes $\rho$ for $r>A$. Indeed integrating $\kappa(t)$ against $(t-z)^{-1/2}$ from $z$ to infinity gives $2\pi^2 k\int_z^\infty\rho(\sqrt u)\,du$ by changing the order of integration. Differentiation gives the assertion. Conversely equal exterior density and total mass give equal exterior shear.

Inside 1, equality of $\Phi$ fixes $\rho$ by Poisson's equation. The remaining freedom is in $[1,A]$, subject to fixing total mass and the constant potential produced inside that shell. This conclusion applies even when there is a large shared halo outside $A$.

For the finite optimization, follow [1, Eq. (1)] and superpose balls of constant density. In radius coordinates use the positive measure $dP(a)=-4\pi k\,a\,d\rho(a)$. A weight $p$ at $a$ gives density $p/(4\pi k a)$ inside the ball and zero outside, and contributes $p a^2$ to $M$. Write $z=t/a^2$ and define the unit-weight kernels
$$
 K_a(t)=\sqrt{(1-z)_+},\qquad
 B_a(t)=\frac{2(1-K_a(t)^3)}{3z},
$$
$$
 L_a(t)=\frac{a^2}{3}
 \left[\frac23(1-K_a^3)+2(1-K_a)
   +2\log\frac{1+K_a}{2}+\log\max(1,z)\right].
 \tag{5}
$$
Projecting a uniform ball gives $K_a$, and $2L_a'=B_a$, $2t L_a''=K_a-B_a$, also at the join $t=a^2$. Their integrals are $\kappa,B,\psi$ up to a potential constant. The measures agree off $[1,A]$. The three equalities for their difference are
$$
 \int (a^{-1},a,a^2)\,(dP_1-dP_0)=0.
 \tag{6}
$$
The first fixes the interior density, the second the potential at zero by the central potential of a ball, and the third the total mass. These conditions suffice for equal interior potentials and the required shear when the difference is confined to $[1,A]$.

## The optimization and its certificates

We give the arithmetic specification of the proof to make clear how a finite calculation bounds all smooth profiles. Allow arbitrary nonnegative ball measures, dropping the image-count and tracer tests until the construction step. A unit column $C(a,u,v)$ has model weights $u,v$. Shared columns $(1,1)$ are allowed at all $a>0$ and separate columns $(1,0),(0,1)$ on $[1,A]$. Write $B_i=B_a(t_i)$ and likewise $K_i,L_i$. Use $\Delta$ for the two consecutive differences, later minus earlier. With $Q=(B_i)_{i=1}^3\oplus(K_i)_{i=1}^3\oplus\Delta L$, the 14 rows are
$$
 C=\begin{pmatrix}
 (v-u)(1/a,a,a^2)\\
 u\Delta(s_i B_i)\\
 (v-\lambda u)Q\\
 u[L_3-L_2+s_3(s_2-s_3)B_3]
 \end{pmatrix},
\quad
 b=\begin{pmatrix}
 0_3\\
 \Delta s\\
 (1-\lambda)(\mathbf1_6\oplus\Delta t/2)\\
 T-(t_2-t_3)/2+s_3(s_2-s_3)
 \end{pmatrix}.
 \tag{7}
$$
The integral of $C$ must equal $b$. The last row uses $\beta=s_3(1-B(t_3))$ in the first lens. The objective per column is $c=u a^2$.

A vector $y\in\mathbb R^{14}$ and scalar $q\ge0$ test the entire cone if
$$
 S(a,u,v)=y\cdot C(a,u,v)-q c\le0.
 \tag{8}
$$
Every solution then satisfies $y\cdot b\le qM$. Equality forces the measures onto the zeros of (8). We use $q=0,\ y_{14}=1$ to locate the penetration threshold, and $q=1$ for the mass tests. No abstract assertion of dual attainment is needed.

Here is the verified contact pattern. Letters denote moving radii interior to the indicated intervals. All weights are positive. In every case the separate columns, in order by model, lie at
$$
 (1,p_1,p_2),\qquad (p_3,p_4,A),\qquad
 1<p_3<p_4<A,\quad 1<p_1<p_2<A.
$$
Their only contacts in $[1,A]$ are those three each, and the two sets are disjoint. At the two ends 1 and $A$ the derivatives of the respective slacks point strictly down into the interval. The four moving contacts have negative second derivative. The shared contacts below 1 are as follows.

| Test | Shared columns used | Other shared contacts |
|:--|:--|:--|
| Threshold and 14.85 | $0.39,0.57,0.60,0.64,z$ | All $0<a\le0.65$ |
| 15 | $0.42,0.57,0.61,0.64,z$ | All $0<a\le0.65$ |
| 16, 17, 20, 22 | $w,0.65,z$ | None |
| 23, 29, 45, 100 and infinity | $w,0.65,z,0.88$ | None |

Here $0.25<w<0.65<z<0.88$. The moving contacts $w,z$ are strict quadratic maxima. Contacts at the fixed joins have strict one-sided derivative signs in the coordinates given below, except for the indicated identically zero intervals. There are no shared contacts at or above 1. At infinity in the last row, replace the final separate column by the limit described below.

For each row solve simultaneously for the weights $m_i$, moving radii and dual coordinates. The defining equations are
$$
 \sum m_i C_i=b,\qquad S_i=0,\qquad
 \partial_a S_i=0\ \text{at the moving interior contacts}.
 \tag{9}
$$
At the threshold include $A$ itself as an unknown with no derivative equation there. For example, the threshold uses 11 weights, six variable radii including $A$, and 13 variable dual coordinates. The solution gives, approximately,
$$
 \begin{gathered}
 z=0.75926317,\qquad\beta=0.012772585,\\
 (p_1,p_2,p_3,p_4)=(2.037496,10.902273,1.199030,4.831225).
 \end{gathered}
$$

Two rank consequences of the certified nonsingularity of (9) will be useful. The active columns are linearly independent since the weight variables occur only in the first 14 equations. Those 14 rows have full rank in the weights and available radii since they do not use $y$. In the first two patterns any measure on $a\le0.65$ can be replaced for linear algebra purposes by signed coefficients on the four low columns. Indeed all entries there, including cost, are linear combinations of $a^2,B_1,K_1,L_2-L_1$, by (5). A four-row determinant on the displayed columns is nonzero.

At the threshold $y\cdot b=0$ by (9). Thus any feasible solution at the threshold uses only contacts. Compressing the shared interval as just described, linear independence forces **the very same positive terminal weight** at $A_\ast$. No pair is feasible at a smaller $A$, since its separate columns would still be allowed at $A_\ast$ but could not include this endpoint. A smooth profile at $A_\ast$ is also impossible because $dP$ would have no atom. For the ten fixed radii, (8)–(9) likewise certify the displayed masses as minima among ball measures.

### Arithmetic proof of the contact claims

The attached `check.py` contains all twelve starting vectors, in the order just specified, and proves the following statements with Arb ball arithmetic at 288 bits. Its input is the decimal data and equations, with no optimization software needed. To find candidates we first discretized the positive-measure problem, then treated locations of near contacts as variables in (9). Only the verification enters the proof.

* For the function $f$ of (9) and its Jacobian $J$, let $x_0$ consist of the dyadic midpoints of the decimal seed enclosures. Put $r=2^{-120}$ and let $X$ contain the sup-norm box of that radius. For a dyadic approximate inverse $R$ at $x_0$, the program verifies $\|I-RJ(X)\|_\infty<0.01$ and $\|Rf(x_0)\|_\infty<r/2$. Thus $x-Rf(x)$ contracts the closed radius-$r$ box into itself, $R$ is invertible and the root is simple. The resulting enclosures also verify weights above $10^{-5}$, strict node ordering within each measure, and the forward image and delay checks.
* To prove (8) for a continuum, subdivide intervals, enclosing the function on a cell and also testing its centered Taylor expansion through first order with the interval second derivative for the remainder. At a certified double zero, strict negativity of the second derivative on the hull of the cell and the root proves the sign except at the root itself. At a simple endpoint, the corresponding test is the signed first derivative. The code uses the coefficient of degree two in a truncated power series, equal to half the second derivative. All cells must pass before a depth limit. Bounds that merely contain zero do not prove a sign.
* For shared columns split at the three image radii and 1. On $[|s_i|,|s_{i+1}|]$ and on $[s_3,1]$ use $v_i=\sqrt{1-t_i/a^2}$ as coordinate based at the lower end. The square-root term there is exactly $v_i$. Below $0.25$ the slack is a multiple of $a^2$. In the first two patterns the four-column span already proves equality up to $0.65$. For $1\le a\le A$ the shared slack is the sum of the two separate slacks with disjoint contact sets.
* For the shared tail $a\ge14$, use $x=a^{-2}$ and 512 equal cells on $[0,1/196]$ (4096 in the infinite test). Write $v=K_a(t)$, $w=tx/[2(1+v)]$, and $H(w)=-\log(1-w)/w$. Then
$$
 B_a=\frac{2(1+v+v^2)}{3(1+v)},\qquad
 L_a=\frac{t}{3}\left(B_a+\frac{2-H(w)}{1+v}\right).
$$
Here $w<1/900$ and retaining powers zero through seven in $H$ costs less than $2\cdot900^{-8}$. On the shared tail the program checks $y\cdot C<0$ in the threshold problem and $y\cdot C<196$ for the mass tests. This overlaps the previous tests. For the infinite test it checks both separate tails too, as specified next.

### The two ends of the mass curve

At the threshold keep $y_{14}=1$ and vary $q$ in (9) starting at zero. The simple root gives an analytic family. All signs persist for sufficiently small positive $q$. For an interior contact use its negative second derivative and the two continuing contact equations. For an endpoint use its continuing value and strict derivative. On the low shared interval the four-column span continues to give equality. Elsewhere use compactness, including the strictly negative limit of the shared $y\cdot C$ at infinity. The added $-q a^2$ there only improves the inequality.

Let $V=m_A\partial_a S(A,0,1)>0$ and denote differentiation in $q$ by a dot. Differentiating the first 14 rows, multiplying by $y$ and using the contact equations gives
$$
 q\dot M+V\dot A=0.
$$
The program solves the differentiated system at zero using the interval Jacobian and checks $\dot M(0)=-163325.14191258$ to within $10^{-8}$. Consequently $\dot A(0)=0$ and $\ddot A(0)=-\dot M(0)/V(0)>0$. Positive $q$ covers a right neighborhood of $A_\ast$, and inversion gives (3) with $C_\ast=\sqrt{-2\dot M(0)V(0)}$. For $q>0$ the dual proves optimality. For use in a smooth lift at a **fixed** cap on this branch, the 14 primal rows retain full rank even after removing the variable $A$. Indeed if $z$ annihilates all derivatives with respect to the other primal variables, differentiate the primal family to obtain $m_A z\cdot \partial_a C_A\,\dot A=0$. Since $\dot A>0$, $z$ would also annihilate the terminal derivative. The full primal rows still have rank 14, so $z=0$.

At the other end set $x=1/A$ and replace the last separate column by
$$
 \widehat C(x)=x^2 C(1/x,0,1),\qquad \widehat C(0)=e_3.
$$
Its multiplier $m$ now counts **mass** at the terminal radius. This column is analytic at zero by (5), with $\widehat C'(0)=e_2$. At zero the verified solution of (9) has $y_3=0$, $y_2<0$ and $m=3.545575913266$ within $10^{-12}$. For $a\ge14$ the tail test above proves
$$
 a^{-2}S(a,1,0)<0,\qquad a^{-1}S(a,0,1)<0
$$
including the limits. The separate tests now apply at every finite radius from 1 to infinity, so $M_\infty$ is a lower bound even without shear data if the moments agree. Equality would require the positive coefficient of $e_3$ by the support and independence argument. It cannot occur with measures at finite radii, even with unbounded support.

Again the simple root gives an analytic family. For the second tail the function of $v$ given by $v^2 S(1/v,0,1)$ has a simple zero at $v=0$ with derivative $y_2<0$ in the limiting problem. For small positive $x$ its zero moves to $v=x$ with the strict negative sign continuing for $v>x$ nearby. All other signs persist as before. Differentiate the primal constraints with respect to $x$. The contact equations give $M'(0)=-m y_2=C_\infty$. This proves the second expansion and sharpness at infinity.

## From ball measures to physical lenses

The discrete measures and their small continuations have the needed strict physical margins. We give the details since a cone optimum alone need not produce the specified number of images or an admissible tracer.

In each model, label shared interior radii in increasing order $a_j$ with weights $m_j$. Use the model's separate balls for the exterior sums. At each interior radius the checks give
$$
 \sum_{i\le j}m_i a_i^2<
 \frac98 a_j^4\sum_{\rm exterior}\frac{m_i}{a_i^2},\qquad
 3\sum_{i\le j}\frac{m_i}{a_i}<
 4a_j^2\sum_{\rm exterior}\frac{m_i}{a_i}.
 \tag{10}
$$
At infinity omit the escaped mass from these sums. For $0<s\le0.88$, the contribution of an uncrossed ball to $G''$ is at least $3m_i s/(2a_i^2)$ by expanding $B_a=1-z/4-\cdots$ with all subsequent nonconstant coefficients negative. A crossed ball contributes $-4m_i a_i^2/(3s^3)$. Thus the first inequality gives strict convexity, using only exterior balls on the positive side, as in [1, Eq. (3)]. The derivative is continuous at the joins. Between successive radii the left side stays fixed and the right side increases. Oddness and the two equal values $G(0.25)=G(0.65)=-\beta$ give exactly two negative images, and $G(0)=0,\ G(0.88)=\beta>0$ give exactly one positive image. Beyond this, $1-B$ is positive and nondecreasing. Regular slopes and $\tau(s_1)>\tau(s_2)>\tau(s_3)$ are also checked directly in each model.

For the tracer use $u=r^2$, $\nu=(1-u)_+^3$, $Q=d[\Phi(\sqrt u)]/du$ and binding potential $U=\Phi(1)-\Phi(\sqrt u)$. The positive $Q$ is proportional to the enclosed mean three-dimensional density $\bar\rho$. Thus
$$
 -Q'/Q=\frac{3}{2u}(1-\rho/\bar\rho).
$$
The numerator $\bar\rho-\rho$ is at most the cumulative density drop, and $\bar\rho$ is bounded below by the exterior floor. The second inequality in (10) proves $2Q+(1-u)Q'>0$ for $0<u<1$, with $Q$ constant before the first crossing. Consequently $d^2\nu/dU^2>0$. The isotropic distribution function at any positive accessible relative energy $E$ is
$$
 \frac{1}{\sqrt8\pi^2}\int_0^E\frac{d^2\nu}{dU^2}\frac{dU}{\sqrt{E-U}}>0.
$$
This Eddington inversion follows directly by integrating against the velocity volume element, using $\nu(0)=\nu_U(0)=0$ in the binding coordinate. The tracer may carry a small positive gravitating normalization. The remaining matter needs only nonnegative density.

To obtain smooth lenses, replace each atom of $dP$ by a smooth narrow bump of unit integral times its weight. Move the separate endpoints 1 and $A$ slightly into the open interval $(1,A)$ before broadening them. For a fixed cap larger than the threshold one may also start from the threshold solution, allow its terminal radius to move freely below the cap and move only the lower endpoint off 1. Choose 14 independent weight and radius variables as above. The integrated equations and their derivatives in these variables approach the original ones locally uniformly. At a join use its weight and keep its center fixed, so only continuity of the kernel there is required. The implicit function theorem with continuous perturbation parameters, or the contraction with the original inverse derivative on a small ball, solves all rows exactly after smoothing. On the infinite branch this argument is made at each sufficiently large **finite** cap. Positivity of the weights persists.

The resulting total densities are smooth and nonincreasing, flat near zero and positive throughout the tracer. In (10), bound a crossed bump by its whole contribution and use the left edge of that bump for the lower bound on $s$ or $r$. Strict inequalities persist, including for the last shared bump if it straddles an image radius. One may add an arbitrarily small shared ball bump supported in radius above the cap and solve again. Both models then contain matter at some observed radii and agree in shear on all of them by (4)–(6). In either construction the angular mass tends to the certified value wherever a minimum was calculated. This completes Theorem 1.


### A finite smooth example inside the halo

The shared matter need not be negligible. One explicit pair has $A=16$, both supports inside 29, $\kappa(16^2)=0.03$, $0.0918<g(16)<0.0920$ and $g(R)<0.1$ throughout the observed region. More than **27 percent of the projected mass** lies at $R>16$. Its total moment satisfies $62.94336<M<62.94337$. This example is deliberately well above the minimum mass at 16.

For an exact specification let $Z=\sum_{i\ge1}2^{-i}U_i$ with independent uniforms on $[-1,1]$. The law is symmetric on $[-1,1]$ and has a smooth density. Indeed the convolution of any first $n$ factors has $n-2$ continuous derivatives and convolution with the remaining probability preserves them. Each column uses the law of $a+10^{-3}Z$ in radius with the following centers,
$$
\begin{aligned}
 \text{shared interior}&\quad 0.4,\ 0.5,\ 0.59,\ 0.63,\ 0.754,\ 0.765,\\
 \text{first lens}&\quad 1.002,\ 2.05,\ 10,\ 11,\\
 \text{second lens}&\quad 1.21,\ 4.4,\ 4.7,\ 15.98,\\
 \text{shared exterior}&\quad 28.8.
\end{aligned}
$$
The 15 weights are the unique solution of (7) augmented by the convergence row at 16. In `smooth_pair` the moments of $Z$ are computed rationally by $Z\overset{\rm law}=(U+Z')/2$ with $Z'$ an independent copy. Expand each column about its center through degree 31 and bound the remainder by the interval coefficient of degree 32 on the whole bump times $10^{-96}$. All bumps lie strictly on one side of each kernel join. A verified linear solve gives every weight above $0.0008$ and $\beta$ between $0.0127$ and $0.0128$. The replay uses (10) with interval edges, omitting the outermost ball on its right sides. The exterior bump alone contributes the fraction outside 16, via $a^2(1-256/a^2)^{3/2}$ per unit ball weight divided by $M$. For $16\le R\le21$ bound $g$ above using $B(16^2)$ and $\kappa(21^2)$, since $g$ increases in $B$ and decreases in $\kappa$. Beyond 21 use $g\le B\le2M/(3\cdot21^2)$. These checks involve a smooth density over the full support without a limit in the bump width.

## An exclusion without the local mass-sheet condition

Suppose only that positions, the outer delay in seconds, interior potentials and exterior shear agree. Keep the three $s_i$ and $T$ in (1), with both source positions positive. Drop (2), the source scaling, the flux constraints and the second delay constraint. Write $1+\eta$ for the unknown Hubble ratio. The following upper bounds hold without optimizing the common interior.

| $A$ | 1.5 | 2 | 4 | 7 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| Upper bound on $\lvert\eta\rvert$ |0.000176|0.00142|0.0154|0.042|0.0655|0.079|

In particular $730/673-1>0.079$. To prove the bounds, define
$$
 W_a=L_3-L_2-\sum_{i=1}^3 c_i B_i-d/a-ea-fa^2,\qquad
 \sum c_i/s_i=s_3-s_2 .
$$
A change $\delta\beta$ gives $\delta B(t_i)=-\delta\beta/s_i$ and $\delta(\psi(t_3)-\psi(t_2))=\eta T-(s_3-s_2)\delta\beta$. Thus by (6),
$$
 \int W_a\,(dP_1-dP_0)=\eta T.
$$
Each integral of $B_3$ against the full positive measure is below 1. If $|W_a|< T b_0 B_3/2$ on $[1,A]$, then $|\eta|<b_0$. The routine `free_source` supplies five decimal coefficients for each row, obtains $c_1$ from the displayed equality and verifies both strict signs by the same interval Taylor test as before. For example at 12 one may take
$$
 \begin{aligned}
 (c_2,c_3)&=(2.5155483348482,-0.795236601173),\\
 (d,e,f)&=(0.07701053476018,0.004714729686414,-0.0002207244902225).
 \end{aligned}
$$
These are sufficient exclusions. They need not be sharp in this larger class.

## A fixed lens as the gap closes

Now choose any smooth finite-mass nonincreasing spherical reference lens with $\rho'(1)<0$, three distinct regular images strictly inside 1 at $0<t_1<t_2<t_3<1$, no others, and at least one nonzero delay. Use its own $\beta>0,s_i,\tau_i$ and radial eigenvalues $r_i=G'(s_i)$. Put $A=1+h$. Maintain the entire interior $\Phi$ and the exact shear on $[A,\infty)$ as before. Require all three positions, all delays in seconds and all observed fluxes for a common intrinsic point-source luminosity. The theorem applies with any given confined tracer equilibrium since its potential is unchanged. The density alternatives can be arbitrarily smooth. There is no common bound on their higher derivatives.

Define $\eta=H'/H-1$ and $\xi=\beta'/\beta-1$. We need one matrix and three vectors for the response of this reference lens. Use $x=r^{-2}$ for the shell variable here, and write
$$
 L(t,x)=1-\sqrt{1-tx}+\log\frac{1+\sqrt{1-tx}}{2},\quad
 K(t,x)=L_t(t,x)=\frac{1-\sqrt{1-tx}}{2t}.
$$
These are **thin spherical shells**, distinct from the filled balls in (5). Form a ten-vector $F(x)$ in the order
$$
 (1,\sqrt x,K_1,K_{t,1},L_2-L_1,K_2,K_{t,2},L_3-L_2,K_3,K_{t,3})
$$
where subscripts indicate $t_i$. Let $W$ have columns $(-1)^j F^{(j)}(1)/j!$ for $j=0,\ldots,9$. It is invertible as shown below.

For $\eta,\xi$, set $Q=(\eta-\xi)^2/(1+\xi)$. Replace the first two entries of $F$ by zeros and replace the other entries as follows,
$$
 \begin{aligned}
 K_i&\mapsto P_i=-\frac{\beta\xi}{2s_i},\\
 K_{t,i}&\mapsto\frac{-r_i(2\eta-\xi+Q)-2P_i}{4t_i},\\
 L_{i+1}-L_i&\mapsto-\beta\xi(s_{i+1}-s_i)-\eta(\tau_{i+1}-\tau_i).
 \end{aligned}
 \tag{11}
$$
Applying $W^{-1}$ to this vector defines $a\eta+b\xi+cQ$, with indices $0,\ldots,9$. Write $d=a+b$ and $A_0=-2\pi k\rho'(1)>0$.

**Theorem 2.** For the scaled source $\xi=\eta$, assume $d_9\ne0$. As $h\downarrow0$, the sharp range of $\eta/h^{11}$ tends to
$$
 \frac{2^{11}A_0}{10d_9}
 \left[-\frac1{698544},\frac1{582120}\right].
 \tag{12}
$$
For the fixed source $\xi=0$, the same formula holds with $d_9$ replaced by $a_9$ if $a_9\ne0$. For a free source assume $b_9 d_9\ne0$ and $D=a_8-b_8a_9/b_9\ne0$. Then the sharp range of $\eta/h^{10}$ tends to
$$
 \frac{2^{10}A_0}{9D}
 \left[-\frac1{158760},\frac1{158760}\right].
 \tag{13}
$$
A negative multiplier reverses the endpoints. Range convergence means all subsequential limits lie in the indicated interval and every interior point is realized for all sufficiently small $h$. At exceptional responses there is an exact order rule given below. In particular even an arbitrarily large **finite** set of exact shear radii strictly above 1 cannot identify $H$ in this class.

### Why the moment matrix has full rank

A shell of mass $dm=8\pi k r^2\rho(r)\,dr$ contributes a fraction $1-\sqrt{1-t/r^2}$ to the projected mass inside $\sqrt t$ per unit mass when $t<r^2$. Its angular potential is therefore $L(t,x)\,dm$ up to an additive constant. For the difference of the models, only $1\le r\le1+h$ matters. Its mass and its $1/r$ moment must vanish. These are precisely the first two rows of $F$.

The series of $K(t,x)$ is $\sum_{n\ge1}c_n t^{n-1}x^n$ with $c_n>0$. In the other rows differentiate in $t$ or integrate between consecutive nodes. All required series converge absolutely, including their derivatives near $x=1$. For a finite truncation expand the determinant of $W$ by Cauchy–Binet. Each term uses $1,x^{1/2}$ and eight further powers $x^{n_1},\ldots,x^{n_8}$ with $n_1<\cdots<n_8$. The determinant of the ten Taylor rows for these powers is the Vandermonde in their exponents times $(-1)^{45}/\prod_{j=0}^9 j!$, of fixed sign.

The remaining determinant, apart from positive $c_n$ factors, is on the functions $t^{n_i-1}$. By multilinearity integrate two ordinary evaluation rows over the two gaps between the three double nodes. The ordered evaluation determinant at distinct positive arguments is positive. Indeed a nonzero combination has at most seven positive roots counting multiplicity by Descartes' rule of signs, and coalescing all arguments near 1 fixes the sign by the exponent Vandermonde. Replace pairs by evaluation and first derivative by taking positive divided differences. The resulting determinant stays nonzero by the same root count, hence is positive. This proves positivity also after the two integrations. Thus all truncations from eight terms onward have determinant bounded away from zero in absolute value by the first term.

### The exact constraints in a shrinking interval

Put $\ell=1-(1+h)^{-2}$ and $y=(1-x)/\ell$. The reference and alternative densities match at both ends. The common drop $D_\rho=\rho(1)-\rho(1+h)$ equals $-\rho'(1)\ell/2+O(\ell^2)$. Each rescaled negative density derivative $-d\rho/D_\rho$ is a probability measure on $[0,1]$. Denote the reference by $P_0$ and the alternative by $P$. The density of $P_0$ is $1+O(\ell)$ uniformly. We have
$$
 \delta\rho(y)=D_\rho\left(P_0([0,y])-P([0,y])\right),\qquad
 \delta dm=4\pi k\ell(1-\ell y)^{-5/2}\delta\rho(y)\,dy.
$$

All alternatives have $O(\ell^2)$ differences in potential contrasts and the required angular derivatives at the images. Thus $\xi,\eta\to0$ by the position and nonzero-delay equations. Image parities stay fixed. The tangential eigenvalue scales by $1+\xi$ and the radial one must scale by $(1+\eta)^2/(1+\xi)=1+2\eta-\xi+Q$ to preserve flux. Applying $G'=1-2\psi'-4t\psi''$ and taking Fermat differences gives exactly (11). Hence
$$
 R:=a\eta+b\xi+cQ=W^{-1}\int F(x)\,\delta dm .
$$
The Taylor identity $[W^{-1}F(1-\ell y)]_j=(\ell y)^j+O(\ell^{10})$ yields uniformly in the alternative
$$
 \frac{(j+1)R_j}{A_0\ell^{j+2}}
 =\int_0^1 y^{j+1}\,dP(y)-\frac1{j+2}+O(\ell).
 \tag{14}
$$
Here we have integrated the cumulative probabilities against $y^j$. The extra power of $\ell$ from the fixed drop is important.

We record the exact converse to this approximation in the interior of the moment region. Suppose the left sides of (14) tend to the centered first ten moments of a law with a positive uniform component. Then they can be attained **exactly** by smooth monotone alternatives for all sufficiently small $h$. Approximate the remaining component by smooth nonnegative densities and use $P_0$ instead of uniform near both endpoints, on shrinking neighborhoods. Retain a uniform positive lower bound. These approximants have the correct limiting moments and total mass tending to one. Add a linear combination of eleven fixed smooth bumps at distinct interior points. The exact ten scaled equations and total probability are affine in the density. On perturbations of total zero their linear parts tend to integration against $y,\ldots,y^{10}$ by the same Taylor calculation. Together with total mass this gives an invertible matrix for sufficiently narrow fixed bumps, by the ordinary Vandermonde determinant. Equivalently subtract a multiple of one bump from each of the others to make the latter have zero total. The correction coefficients tend to zero. This preserves positivity and matching to the reference near the ends. Integrating $-D_\rho\,dP$ gives the desired smooth density.

There are no additional images in this lift. On the whole projected line the convergence perturbation is uniformly $O(h^{3/2})$ by the $O(h)$ density change and maximum chord length $O(\sqrt h)$ through the shell. Its mean is bounded the same way. Thus $G,G'$ converge uniformly on compact sets. Regularity and separation from the source position off small neighborhoods of the three images suffice there. Beyond the shell the deflection is unchanged, with $G$ increasing on the positive side.

### Exponents including exceptional responses

The preceding argument shows that $R_j=O(\ell^{j+2})$ is necessary, and all sufficiently small multiples of this coordinate box are feasible. For the latter statement the uniform moment vector is interior by the bump argument. Uniformity on a sufficiently small box also follows directly by correcting $P_0$ with the same bounded inverse. Define
$$
 p(v,w)=\max\big(\{j+2:v_j\ne0\}\cup\{(j+2)/2:w_j\ne0\}\big).
$$
The vectors $a,b$ are independent by the position and delay rows. Set $J=\max\{j:d_j\ne0\}$. For $\xi=\eta$, $R=d\eta$ and the sharp order of $\sup|\eta|$ is $h^{J+2}$. For $\xi=0$ it is $h^{p(a,c)}$, since any nonzero linear term dominates the quadratic at zero.

For free $\xi$, write
$$
 t=\frac{\eta-\xi}{1+\xi},\qquad v=\frac{\xi}{1+\xi},\qquad
 \alpha=a_J/d_J,\quad\gamma=c_J/d_J,\quad u=v+\alpha t+\gamma t^2.
$$
In this calculation $t$ is a source parameter. Exactly,
$$
 (1-v)R=d u+(a-\alpha d)t+(c-\gamma d)t^2.
$$
Coordinate $J$ forces $u=O(\ell^{J+2})$. In higher rows $d_j=0$, while in lower rows this term is negligible. Thus $t=O(\ell^p)$ with $p=p(a-\alpha d,c-\gamma d)$. Conversely sufficiently small independent multiples of these two scales are feasible. Since
$$
 \eta=\frac{u+(1-\alpha)t-\gamma t^2}{1-v},
$$
the sharp exponent is the minimum of $J+2$, $p$ if $\alpha\ne1$, and $2p$ if $\gamma\ne0$. Attain the order by varying one of $u,t$ at a time. This proves the exceptional rule and the claim for finite sets of shear radii by choosing a smaller positive gap. The condition $\rho'(1)<0$ matters. A density flat throughout the possible gap would allow no monotone changes with its endpoints fixed.

### Sharp constants in the full-order cases

Let $m_j=\int_0^1 y^j\,dP$. Under the condition in (12), all lower moments $m_1,\ldots,m_9$ tend to those of the uniform law. The possible limiting excesses of $m_{10}$ form $[-1/698544,1/582120]$. For (13) the exponent rule gives $\eta,\xi=O(\ell^{10})$, and coordinate 9 requires $\xi=-a_9\eta/b_9+O(\ell^{11})$. Then $R_8=D\eta+O(\ell^{11})$. The first eight moments approach the uniform ones. The ninth moment excess has range $[-1/158760,1/158760]$ with the tenth free.

For completeness the moment calculation is given here. Given $n$ and the lower uniform moments, take a nonnegative weight $w$ and a monic polynomial $P_k$ of degree $k$ orthogonal to lower degrees on $[0,1]$ for $w(y)\,dy$. Use the following choices.

| $n$ | Bound | $w$ | $k$ | $\int_0^1 wP_k^2\,dy$ |
|---:|---|---|---:|---:|
|10|Lower|$1$|5|$1/698544$|
|10|Upper|$y(1-y)$|4|$1/582120$|
|9|Lower|$y$|4|$1/158760$|
|9|Upper|$1-y$|4|$1/158760$|

In each case $wP_k^2$ has leading coefficient $+1$ or $-1$ in degree $n$. Its integral against a probability is nonnegative, proving the claimed bounds. The norms follow by polynomial integration, with all coefficients checked in the replay. The roots of $P_k$ are simple in $(0,1)$ since the product of its sign-changing factors would otherwise contradict orthogonality. Use them and the zeros of $w$ as quadrature nodes. Polynomial interpolation at these nodes integrates degrees through $n-1$ exactly, by division by $wP_k$ and orthogonality. For an interior node $z$, integrate $w(y)[P_k(y)/(y-z)]^2$, a nonnegative polynomial of degree $n-2$. It is positive at $z$ and vanishes at every other node. For an endpoint $z$ that is a zero of $w$, integrate $w(y)P_k(y)^2/|y-z|$, with the endpoint singularity canceled. On $[0,1]$ this is a polynomial of degree $n-1$ with the same isolation property. Thus every quadrature weight is positive, including in the six-node Lobatto case. Thus the node laws attain the bounds. This is the classical Gauss, Lobatto and Radau construction.

Mix an endpoint law with the uniform law for any strict interior target. In (12) all ten moments are then specified at leading order. In (13) set $\xi=-a_9\eta/b_9+C\ell^{11}$ and choose $C$ to match the tenth moment of the mixture, possible since $b_9\ne0$. The exact smooth lift applies. Finally $\ell/h\to2$, giving (12)–(13).

As a scale check, take $k=1$ and the Plummer lens $\psi(t)=0.09\log(0.08+t)$ with source $\beta=0.1$. The density is $3(0.18)(0.08)(0.08+r^2)^{-5/2}/(8\pi)$. Its three images are $-0.1,-0.2,0.4$ by the cubic lens equation. The radial eigenvalues are $-5/9,1/2,5/4$. The interval solve gives
$$
 d_9\simeq1.16720\cdot10^8,\quad a_9\simeq-9.32946\cdot10^{10},
 \quad b_9\simeq9.34113\cdot10^{10},\quad D\simeq9.55918\cdot10^6 .
$$
Both nondegeneracy tests hold. The endpoints in (12) are about $-1.0361\cdot10^{-13}$ and $1.2433\cdot10^{-13}$, and the magnitude in (13) is about $3.0925\cdot10^{-12}$. Exact nonidentification can therefore coexist with very small ambiguity in a fixed model.

## Scope, comparisons and replication

The starting constraints, positive ball representation and crossed-shell convexity test are from Jung [1]. The new finite statements concern the **necessary** outer radius, the limiting and tabulated mass optima, and the relaxed exclusion. Detecting the exterior projected mass is established lensing theory. Examples include [3], the weak-lensing aperture estimate for Q0957+561 [4, Fig. 7], and the combination of number counts and aperture moments in [5, §3]. The mass-sheet transformation explains why matching images and delays is possible. None of these ingredients alone bounds the missing positive three-dimensional matter that can fit the constraints in (7).

Cao and Xiao [6, §§2.3–2.5] already construct transformations in an arbitrarily narrow projected gap with unchanged exterior shear, preserving finitely many orders of stellar velocity moments and using a changed interior force. Their dynamical requirements include collisionless distribution functions for the total mass. Here we fix the full interior potential and can hold the entire tracer equilibrium fixed. We impose no equilibrium or stability law for the residual mass. Jung [7, Theorems 1, 3 and 4] uses exterior shells with different, continuous aperture data. The powers and constants here concern finite point images and **continuous exterior** shear. Our priority screen through January 1, 2027 found no earlier result with these quantitative conclusions.

The hypotheses matter for interpretation. Changing $H$ changes the physical length and mass scales. A common tracer can be normalized to the same surface brightness and line profiles in angular coordinates at fixed redshift. No independent physical size or gravitating stellar normalization is measured. Holding $\Phi$ equal is stronger than knowing the interior force. The stellar cutoff is exact. Multiple lens planes, departures from spherical symmetry, imaging of extended sources, noise and uncertainty in the mean shear at large radius require other tests. The finite threshold belongs to (1)–(2), with its one specified outer delay and freely optimized common interior. No survey estimate of $H$ or universal minimum radius for other lenses follows.

Run `uv run --python 3.12 check.py` with assertions enabled. It verifies the nonlinear roots, the continuum signs, both derivative calculations, the physical inequalities, the finite smooth pair and the relaxed-source bounds. It also checks the four polynomial norms with rational arithmetic and solves the Plummer response with 384-bit balls. An independent internal calculation using a gridded linear program in angular mass weights, including shared exterior tails, gave approximately 37.6392 at 15 and 16.88956 at 29. These are numerical cross-checks only. The proof uses (8) on the whole continuum. `formal/Sheargap.lean` uses Lean 4.37.1 and `Std` to verify the delay and response identities, the elimination of source displacement, the algebra of the cusp coefficient and four pointwise polynomial inequalities in centered moments. It does not formalize the analytic continuations, the interval programs or the lifting arguments.

## References

1. H. C. Jung, [Galaxy-Halo Mass Witnesses with Finite Time Delays and Identical Stellar Spectra](https://doi.org/10.5281/zenodo.25727334), version 1.0.1, §§2–3 and 6.
2. N. Khadka, S. Birrer, A. Leauthaud and H. Nix, [Breaking the mass-sheet degeneracy in strong lensing mass modeling with weak lensing observations](https://arxiv.org/abs/2404.01513v2), §§4.3–5.
3. T. Mistele and A. Durakovic, [A new non-parametric method to infer galaxy cluster masses from weak lensing](https://arxiv.org/abs/2408.07026v3), §2.1 and Appendix A.
4. R. Nakajima et al., [Improved constraints on the gravitational lens Q0957+561. I. Weak lensing](https://arxiv.org/abs/0903.4182), Fig. 7.
5. M. Rexroth, P. Natarajan and J.-P. Kneib, [A new method to break the mass sheet degeneracy using aperture moments](https://arxiv.org/abs/1604.07836v2), §3.
6. X. Cao and W. Xiao, [Does Spatially Resolved Stellar Spectroscopy Break the Mass-Sheet Degeneracy?](https://doi.org/10.5281/zenodo.25721006), §2.
7. H. C. Jung, [Free-Exterior Analytic Deprojection for Spherical Mass-Sheet and Force Identifiability](https://doi.org/10.5281/zenodo.25708433), version 1.0.5, Theorems 1, 3 and 4.
