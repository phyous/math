## Abstract

We give one compactly supported force from rest that keeps the Newtonian velocity gradient small and continuous but drives the strain to infinity under two proposed material corrections. The same force works simultaneously for every positive relaxation time up to any prescribed ceiling. The equations are three dimensional and incompressible, with convection and a stress in the symmetric gradient. The force is smooth except at one space-time point, belongs to every Lorentz space $L^{5,q}$ with $q>1$, and can be small at any fixed list of those indices. Small $L^{5,1}$ forcing protects the gradient for all the laws. This space is optimal among rearrangement-invariant Banach force spaces on a bounded cylinder, even with the extra Newtonian control. The corrected velocities even converge to the Newtonian velocity in $C_tH^{5/2}_x$ as the material time vanishes. We compute the singular strain at and near the terminal time, and obtain a ratio $9/16$ for the two laws on the iterated logarithm of the time to unit Weissenberg number. This is a forced example under rough endpoint data. The unforced and everywhere smooth forcing problems remain open.

## 1. The question and the scope of the answer

[Mishra, §6.4](https://arxiv.org/abs/2612.08050v1) asks whether the strain in a relaxation-time correction of Navier–Stokes can become unbounded even though the velocity stays bounded. Theorem 4.1 there allows $L^2_t L^2_x$ forces and does guarantee bounded velocity. We work inside that force class. The comparison of interest is between the **same** experiment under the proposed material laws and under ordinary Navier–Stokes. Does small, continuously differentiable Newtonian velocity exclude singular strain under the correction?

In viscosity-one units put $Dv=(\nabla v+\nabla v^T)/2$ with $(\nabla v)_{ij}=\partial_j v_i$, and use Frobenius norms. On $\mathbb R^3$, $0\le t\le1$, consider
$$
 v_t+v\cdot\nabla v+\nabla p=\operatorname{div}S_\tau(Dv)+f,
 \qquad S_\tau(B)=2g(2\tau^2|B|^2)B,\qquad
 \operatorname{div}v=0,\qquad v(0)=0.                       \tag{1}
$$
Fix $0<\Lambda<\infty$ and a compact interval $I\subset(4/5,\infty)$. We include $\tau=0$, the Newtonian case, and simultaneously all $0<\tau\le\Lambda$ with
$$
 \begin{array}{lll}
 \mathrm{I}:&g(z)=1+z, & m=1,\\
 \mathrm{II}:&g(z)=1-\tfrac43 z+b z^2,\quad b\in I,&m=2.
 \end{array}
$$
The two laws of [Mishra, (3.9)–(3.11)](https://arxiv.org/abs/2612.08050v1) are I and II with $b=1$. We also treat the extension of II to the indicated coefficient range. The strain is measured by $Dv$ and the Weissenberg number by $\sqrt2\tau|Dv|$. Denote the Newtonian velocity by $u$. The model has instantaneous stress response. In particular $\tau$ is a coefficient in a nonlinear law, with no separate dynamical variable. The proof uses no assertion about singular unforced Navier–Stokes solutions.

**Theorem 1.** For each such parameter range there is a single compactly supported force $f$, smooth except at $(1,0)$, with all the following properties.

1. It belongs to
$$
 C_tH^{1/2}_x\cap L^2_t H^{3/2}_x\cap C_t L^{3,1}_x\cap L^2_t L^\infty_x,
 \qquad
 \bigcap_{1<q\le\infty}L^{5,q}_{t,x},
 \qquad f\notin L^{5,1}_{t,x}.
                                                               \tag{2}
$$
It also belongs to $L^{p,q}_t L^s_x$ for $2\le p<\infty$, $2/p+3/s=1$, $1<q\le\infty$. All the listed finite norms on any fixed finite list can be made arbitrarily small.
2. The solutions are smooth for $t<1$ and belong to
$$
 \mathcal X=C_t H^{5/2}_x\cap L^2_tH^{7/2}_x\cap H^1_t H^{3/2}_x.
                                                               \tag{3}
$$
Their $\mathcal X$ norms, uniformly over the laws, can also be made arbitrarily small. As $\tau\downarrow0$ the corrected velocities converge to $u$ in $\mathcal X$. The Newtonian gradient is continuous and arbitrarily small throughout.
3. Every corrected gradient for $\tau>0$ is continuous off $(1,0)$ and unbounded near it. More precisely, set
$$
 E=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},\quad
 d=|x|+\sqrt{1-t},\quad L(t,x)=\log\log(1/d).
$$
For each fixed law and $\tau>0$ there is $K>0$ such that
$$
 \nabla v(t,x)=\big(K E+o(1)\big)L(t,x)^{1/(1+7m)}
                 \qquad (0<d\to0).                            \tag{4}
$$
This includes the punctured terminal slice. In particular each diagonal component of the extra stress $S_\tau(Dv)$ is unbounded in magnitude.

The joint behavior as $\tau\downarrow0$ is in §6. For example let $t_\tau$ be the **first** time $\|\sqrt2\tau Dv(t)\|_\infty\ge1$. It satisfies
$$
 \tau^4\log\log\frac1{1-t_\tau}\ \longrightarrow\ c_g>0,\qquad
 \frac{c_{\mathrm{II}}}{c_{\mathrm I}}=\frac9{16}.            \tag{5}
$$
The ratio is independent of $b$. This concerns a specified family of small forces and the iterated logarithm of the reciprocal time gap. It gives no ratio of ordinary waiting times in natural flows.

**Proposition 2.** If $f\in L^2_{t,x}$ and $\|f\|_{L^{5,1}_{t,x}}$ is sufficiently small depending on the parameter range, the solutions from rest in the strong energy class of (1) have bounded continuous gradient up to time one. In particular the secondary Lorentz index in this small-force criterion cannot be enlarged, even under the Newtonian control of Theorem 1.

The strong energy class used here has $v\in C_tH^1_x\cap L^2_tH^2_x$, $v_t\in L^2_{t,x}$ and, for corrected laws, $\nabla v\in L^\infty_t L^{2m+2}_x$. Here and below continuity up to the terminal slice refers to the value obtained by continuous extension wherever asserted. We use inhomogeneous spatial Sobolev spaces. For $q<\infty$ an equivalent $L^{p,q}$ functional is
$(\int_0^\infty [\lambda |\{|f|>\lambda\}|^{1/p}]^q d\lambda/\lambda)^{1/q}$, with the supremum for $q=\infty$.

### Comparison with related work

At low forcing regularity an isolated example for one constitutive law would be easy to manufacture by defining the force *from* a singular velocity. For the stationary problem, [Křepela and Růžička, Theorem 5 and Remark 9](https://arxiv.org/abs/1711.07834) construct a solenoidal field with all finite gradient moments but a failed weight condition on every subdomain. They obtain $L^2$ forcing for stationary $p$-Stokes in dimension three by taking the divergence of its stress. This already gives examples with unbounded symmetric gradient. In our construction the force is set by a regular Newtonian flow. The singularity occurs in the other evolutions in response to that same force, independently of the material time. Its origin can be traced to a squared difference of two diffusion multipliers.

The secondary Lorentz index one is classical in gradient estimates. For a scalar nonlinear parabolic equation [Kuusi and Mingione, Corollary 1.2](https://arxiv.org/abs/1302.0266) give gradient continuity under $L^{n+2,1}$ data. For the stationary generalized Stokes system see [Ma, Zhang and Zhou, Theorem 1.4 and Remark 1.6](https://arxiv.org/abs/2108.03796) on potential estimates for the planar shear rate. Natural second-order regularity for parabolic symmetric-gradient systems is a different question. See [Berselli and Růžička, §1](https://arxiv.org/abs/2111.02211) and, for the stationary symmetric $p$-Laplace system, [Behn et al., §1](https://arxiv.org/abs/2603.17036). Proposition 2 uses the perturbative Stokes estimate near zero. We make no claim of a general large-data gradient regularity theorem. The main issue is exhibiting the singular response while cancelling it exactly in the Newtonian fluid.

Section 7 proves optimality even when the permissible distribution of force magnitudes is specified in advance. For the corresponding optimization over rearrangement-invariant spaces for linear Riesz potentials see [Edmunds, Mihula, Musil and Pick, §6](https://arxiv.org/abs/1903.03808). In the usual order-one kernel in dimension five, aligning level sets with the pole weights the rearrangement by $t^{-4/5}$. The gradient kernel of the heat equation has the same distribution power in three space dimensions and time. This explains the endpoint suggested by the linear comparison. A rearranged positive potential alone gives no way to suppress the Newtonian response with the same force. Related full-gradient parabolic results include [Adimurthi and Kim, Theorem 2.7](https://arxiv.org/abs/2307.02420) on time-independent data and [Andrade et al., Theorem 1.1](https://arxiv.org/abs/2604.21727) on transfer to finite gradient powers.

## 2. Protection at the Lorentz endpoint

Let $\mathbb P$ be the solenoidal projection and $\mathcal L=\partial_t-\Delta$. For zero data the Stokes integral $\mathcal R F=\mathcal L^{-1}\mathbb P F$ on the slab satisfies
$$
 \|\mathcal R F\|_Z\le C\|F\|_{5,1},\quad
 \|w\|_Z=\|(w,\nabla w,\nabla^2w,w_t)\|_{5,1}+\|(w,\nabla w)\|_\infty .
$$
Here $w,\nabla w$ have continuous representatives. For the spatial projection use the $L^p$ Riesz transform bounds and real interpolation on the full slab. For two derivatives of the heat integral, parabolic Calderón–Zygmund theory applies directly. Indeed the multiplier $-\xi_i\xi_j/(|\xi|^2+i\omega)$ is bounded on $L^2$ and the off-origin kernel obeys the size and first derivative bounds $C(|x|+\sqrt{|t|})^{-5-k}$ with $k=0,1,2$ for zero, spatial and time derivatives respectively. Use extension by zero and interpolate the strong estimates on either side of five. The equation then handles time differentiation. For lower derivatives the heat kernels truncated to lag one are integrable. Their weak $L^{5/4}$ bounds follow from the same parabolic scaling with singularity at most $(|x|+\sqrt{|t|})^{-4}$ near zero and Gaussian tails. Lorentz Hölder gives the supremum bounds and density gives continuity.

The fixed point
$$
 w=\mathcal R\left[f-w\cdot\nabla w+
           \operatorname{div}(S_\tau(Dw)-2Dw)\right]
$$
contracts on a small ball in this space, uniformly over the laws. The stress correction is a sum of products of two or four bounded first derivatives with one second derivative, and convection takes one bounded factor. The Picard iterates from zero are also uniformly bounded in $H^1_t L^2_x\cap L^2_t H^2_x$. Apply the $L^2$ version of the same derivative estimates with the small $L^\infty$ factors and sum the geometric bound. Weak compactness gives this property for the limit. In particular $w\in C_t H^1_x$ with $\nabla w$ bounded in $L^4_x\cap L^6_x$ uniformly in time.

The differential of the stress has eigenvalues $2g(z)$ and $2(g(z)+2zg'(z))$ on the orthogonal complement of $B$ and along it, respectively, $z=2\tau^2|B|^2$. Both are bounded below by $c(1+z^m)$ for a common $c>0$. For II the radial polynomial is $1-4z+5bz^2$. Consequently the energy comparison with any other strong solution of the same law and data costs only $\|\nabla w\|_\infty$ times the squared difference in $L^2$. The stress contribution has the good sign. This proves uniqueness and Proposition 2. For I and II with $b=1$ the same comparison identifies our smooth solutions on compact subintervals with the solutions from Theorem 4.1 of Mishra. For the other values of $b$ we obtain the required solutions directly below. The comparison proves uniqueness in the same strong class on each such subinterval, and continuity in $L^2$ then fixes the terminal value.

## 3. The imposed flow and the force

Fix a real smooth radial function $\gamma$ supported in the unit ball, with integral one. Take a smooth nonnegative nonzero $\chi$ compactly supported in $(0,1)$. In pulse variables $s,y$ set
$$
 \begin{split}
 \phi(s,y)&=-\chi(s)\operatorname{curl}\operatorname{curl}
                         (E\nabla(\gamma*\gamma))(y),\\
 q&=(\partial_s-\Delta_y)\phi,\qquad H=(\partial_s-\Delta_y)q .
 \end{split}                                                     \tag{6}
$$
These three fields are solenoidal and compactly supported. With the Fourier convention $\widehat h(\xi)=\int e^{-i y\cdot\xi} h(y)\,dy$, put $n=\xi/|\xi|$, $P_n=I_3-nn^T$. Then
$$
 \widehat\phi=-i\chi(s)|\xi|^2 P_n E\xi\,|\widehat\gamma(\xi)|^2 .
$$
In particular $H$ is nonzero, since $\phi$ is and two heat operations with zero initial data are injective.

Let $V$ be a compactly supported smooth solenoidal field equal to $Ex$ near zero. Specifically take $\operatorname{curl}[\theta(x)(Ex\times x)]/3$ with a radial cutoff $\theta$ equal to one near zero. Fix a smooth time cutoff $\omega$ zero near $t=0$ and one for $t\ge1/2$ on our interval. Write $u_0(t,x)=A\omega(t)V(x)$, where $A>0$ will be small. With two more small positive constants $\delta,\rho$, set
$$
  r_j=\rho^{j^2},\quad e_j=\delta/j,\qquad
  t_j=1-\sum_{i\ge j}r_i^2\quad (j\ge1),\qquad t_1>1/2.
$$
Prescribe
$$
 u=u_0+\sum_{j\ge1} r_j e_j q\left(\frac{t-t_j}{r_j^2},\frac{x}{r_j}\right),
 \qquad f=\mathcal L u+u\cdot\nabla u .                       \tag{7}
$$
Thus zero pressure works for the Newtonian law. The time supports of the pulses are disjoint. Their gradients vanish in supremum norm as $j\to\infty$. In particular $u\in C_t C^1_x$ with small norm. The force may be extended past the endpoint by the background force alone and cut off smoothly in time outside the slab.

During one pulse write $r=r_j,e=e_j,\ s=(t-t_j)/r^2,\ y=x/r$. With $f_0=\mathcal L u_0+u_0\cdot\nabla u_0$ we have
$$
 f(t,x)=f_0(t,x)+(e/r)H(s,y)+e\,J_j(s,y),                     \tag{8}
$$
where $J_j$ comes from advection. It and all its fixed-order derivatives in $s,y$ are bounded uniformly, with common compact support inside the rescaled pulse box. There is no temporal atom at the endpoint by continuity and the convergent derivative estimates below.

For a given pulse the perturbation of $f_0$ has magnitude at most $C e/r$ on a region of spatial volume $O(r^3)$ for time $r^2$. Its $H^{1/2}_x$ and $L^{3,1}_x$ norms are $O(e)$, and its $H^{3/2}_x$ and $L^\infty_x$ norms are $O(e/r)$. For the spatial Sobolev bounds use ordinary dilation, with the low frequencies estimated in $L^2$. This proves the continuous and Hilbert time claims of (2). For space-time $L^{5,q}$ the single-pulse norm is $O_q(e)$. For $L^{p,q}_tL^s_x$ use $e r^{3/s-1}=e r^{-2/p}$. If $q\le p$, the $q$th powers of the distribution-function expressions are subadditive on disjoint supports, by concavity with power $q/p$. Take $p=5$ for the space-time calculation. Since $\sum e_j^q<\infty$ for $q>1$, and the remaining indices follow by inclusion, the stated bounds hold. Conversely on a set of measure at least $c r_j^5$ the leading pulse exceeds $c e_j/r_j$ in magnitude. For all late pulses the same holds for the force with a reduced constant. Disjoint level intervals $[c e_j/(2r_j),c e_j/r_j]$ therefore contribute at least a multiple of $\sum e_j$ to the $L^{5,1}$ integral.

The signed coordinate reflections and the interchange of the first two coordinates preserve $E$. The whole construction is equivariant under this group, including $f$. By uniqueness the corrected solution has these same symmetries, so at the origin its full gradient is diagonal with equal first two entries and trace zero. We may thus write
$$
                    \nabla v(t,0)=a(t) E\qquad(t<1).
$$

## 4. Why one pulse works for both laws

Freeze the strain at $aE$, $a\ge0$. Put $w=\sqrt2\tau a$, $z=w^2$ and $A_0=S_\tau'(aE)$. On symmetric matrices,
$$
 A_0 B=2g(z)B+4z g'(z)(E:B)E .
$$
Consider the solenoidal solution $Z_w$ with zero initial data on $0\le s\le1$ of
$$
          \partial_s Z_w=\mathbb P\operatorname{div}(A_0 D Z_w)+H .
                                                               \tag{9}
$$
The suppressed dependence on $g$ will be understood. In the direction $P_n E n$ the diffusion symbol after projection is $-|\xi|^2 d_w(n)$ with
$$
 \beta(n)=|P_n E n|^2,\qquad
 d_w(n)=g(z)+4z g'(z)\beta(n).
$$
Indeed the term $2g D$ gives $g\Delta$ on solenoidal fields and the other term gives a rank-one form in that direction. Here $\beta=(3/2)n_3^2(1-n_3^2)\in[0,3/8]$. In particular $c(1+w^{2m})\le d_w\le C(1+w^{2m})$, with angular derivatives of every fixed order bounded by the same upper scale. The bounds follow also by testing $A_0$ on symmetric plane-wave gradients.

Every Fourier input in (9) lies along this direction. At the end of the pulse we obtain
$$
\begin{split}
 R_g(w)&=E:D Z_w(1,0)\\
 &=\frac1{(2\pi)^3}\int_{\mathbb R^3}\!\!\int_0^1
   \beta(n)|\xi|^8|\widehat\gamma(\xi)|^2 (1-d_w(n))^2\,
    \chi(s)e^{-(1-s)|\xi|^2d_w(n)}\,ds\,d\xi .
\end{split}\tag{10}
$$
To verify the square, integrate the two copies of $\partial_s+|\xi|^2$ from the forcing onto the terminal heat kernel. Each contributes $|\xi|^2(1-d_w)$. The other four powers are from (6) and the gradient reading. The two operations have different purposes. The first lets the Newtonian motion vanish after the pulse. The second ensures a positive response also for the law whose initial change of viscosity is negative.

Thus $R_g(0)=0$ and $R_g(w)>0$ for every $w>0$. Indeed, vanishing would require $d_w(n)=1$ on an open set of directions. Since $\widehat\gamma(0)=1$ and $\beta$ varies there, this requires $g(z)=1$ and $g'(z)=0$ at the same $z>0$, impossible for both laws.

The solution in (9) satisfies uniformly in $w$
$$
 \sup_{s\in[0,1]}\left(\|Z_w\|_{H^k}+\||y|\nabla^k Z_w\|_2\right)
        \le C_k\quad (k\ge0),
 \qquad |\nabla Z_w(s,y)|\le C/(1+|y|).                      \tag{11}
$$
Indeed the heat multiplier has modulus at most one and its first frequency derivatives are $O(1/|\xi|)$ uniformly, by $x e^{-x}\le1$ and the angular bounds above. Apply Plancherel to the time convolution against the rapidly decreasing input, then Sobolev embedding to weighted derivatives. The apparent singularity at the origin in frequency is harmless, in particular by the cubic zero in (6).

We need three properties of the response, uniform over the stipulated parameter ranges. With $\ell_g>0$ and $h_g>0$,
$$
 \begin{array}{ll}
 R_g(w)=\ell_g w^4+O(w^6) & (w\downarrow0),\\
 R_g(w)\sim h_g w^{-7m} & (w\to\infty),\\
 |wR_g'(w)|\le C R_g(w) & (w>0).
 \end{array}                                                    \tag{12}
$$
In the first line replace $(1-d_w)^2$ under the integral by $w^4g'(0)^2(1+4\beta)^2$ and the diffusivity in the exponential by one. This gives the leading term by Taylor expansion under an integrable Gaussian, also after logarithmic differentiation. Hence $\ell_{\mathrm{II}}/\ell_{\mathrm I}=16/9$. For the second line write $\xi=w^{-m}\eta$ and divide $d_w$ by $w^{2m}$. This ratio tends to the strictly positive $d_\infty(n)=g_m(1+4m\beta)$ where $g_m$ is the leading coefficient. The Jacobian, eighth power and squared difference contribute $w^{-3m-8m+4m}$. Thus $h_g$ is (10) with integration variable $\eta$, $\widehat\gamma$ replaced by one, squared factor $d_\infty^2$ and exponential diffusivity $d_\infty$. Since $\chi$ vanishes near one, Gaussian domination applies, also to the logarithmic derivative in the scaled integral. This and positivity on compact subintervals give the third estimate.

## 5. Controlling the full evolution

The estimate we need is a uniform update at the original radii $r_j$. Successive applications of a local differentiability statement with constants depending arbitrarily on the previous solution would not justify those radii or the observed rates.

Write $a_j=a(t_j)$ and $w_j=\sqrt2\tau a_j$. We will prove, for sufficiently small $A$, then $\delta$, then $\rho$, that $a_j\ge A/3$ and
$$
 \nabla v(t_j+r_j^2s,x)-\nabla v(t_j,x)
   = e_j \nabla Z_{w_j}(s,x/r_j)+\mathcal E_j(s,x),\qquad
 \|\mathcal E_j\|_\infty\le C(1+\log j)^K e_j^2.              \tag{13}
$$
The norms here are ordinary suprema for $s\in[0,1]$ and $x\in\mathbb R^3$. Constants are independent of the material law and $\tau$. Below $P_j$ denotes any bound $C(1+\log j)^K$ with fixed constants, enlarged at finitely many steps. We keep first-order increments uniformly bounded by $C e_j$, since replacing this last bound by $P_j e_j$ in a bootstrap for the previous strain would generally be circular.

### Local theory and initial interval

We recall the short-time argument used here to specify the continuation assumptions. For smooth forcing and $H^5_\sigma$ data there is a strong solution locally in $C H^5\cap L^2 H^6$. It continues while the $H^5$ norm is bounded on a finite interval with smooth forcing. To see this apply the Fourier cutoff to the equation and data, on $|\xi|\le n$, after solenoidal projection. The resulting ordinary differential equation is locally Lipschitz there in $L^2$ by Bernstein inequalities. In the differentiated energy identities the orthogonal cutoffs on the right can be removed. At spatial orders one through five the leading stress is $S_\tau'(Dv)D\partial^\alpha v$. By the coercivity in §2 it controls the next derivative, since $\|Dh\|_2^2=\|\nabla h\|_2^2/2$ on solenoidal fields. The remainder consists of products of at least two differentiated copies of $Dv$ times a polynomial in $Dv$. At most one carries more than two derivatives of $Dv$. Place it in $L^2$ and bound the others in $L^\infty$ by $H^5$. The zeroth-order stress has the same good sign. Integrate convection in divergence form by parts and use the $H^5$ algebra bound. The result is
$$
 \frac{d}{dt}\|v\|_{H^5}^2+c\|\nabla v\|_{H^5}^2
 \le C(\|v\|_{H^5}^2+\|v\|_{H^5}^{K}+\|f\|_{H^4}^2)
$$
for a fixed $K>2$, with constants uniform in the parameters.

The equation bounds $v_t$ in $L^2 H^4$ on this interval. Local compactness in space-time, for instance by local Rellich and equicontinuity in $H^4$, gives convergence on a subsequence sufficient for the polynomial terms, with the cutoffs transferred to tests. The Hilbert trace estimate for $(L^2H^6,H^1H^4)$ gives $C H^5$. This proves the continuation statement with uniqueness by energy comparison. The argument at all higher integer orders gives smoothness for smooth data. More explicitly, for order $k>5$ the product remainder is bounded in $L^2$ by $C(\|v\|_{H^5})\|v\|_{H^k}$, by interpolating products of derivatives of $Dv$ between $\|\nabla Dv\|_\infty$ and $\|\nabla^{k-1}Dv\|_2$, using inhomogeneous norms for lower orders. Equivalently, telescope the Leibniz expansion at one distinguished differentiated factor and apply the Sobolev product estimate to derivatives of $\nabla Dv$ of total order at most $k-2$ on the differentiated factors. Grönwall then propagates every order. These estimates give continuous dependence on $\tau,b$ on fixed smooth intervals with uniform bounds, by compactness and uniqueness locally, or by the difference energy estimate at order zero and interpolation with higher norms globally. In the latter estimate the stress difference from changing a parameter at the same smooth solution tends to zero in $L^2_{t,x}$.

Up to $t_1$, or even up to time one if using $f_0$ alone, the solution has $H^5$ norm $O(A)$ by the displayed estimate. Its difference from $u_0$ there is $O(A^3)$ in $H^4$, since $S_\tau(Du_0)-2Du_0=O(A^3)$ in $H^4$. For instance in the projected heat integral estimate $\|h\|_{C H^4}\lesssim\|F\|_{L^2 H^4}$ for source $\mathbb P\operatorname{div} F$, use the cubic and higher corrections at the $O(A)$ solution and absorb the convective difference with coefficient $O(A)$. Hence $a_1=A+O(A^3)$ uniformly. At $\tau=0$ one has $a_j=A$ exactly at every launch. Throughout later times with a smooth solution the usual energy identity gives $\|v\|_2\le\int_0^1\|f\|_2\,dt\le C(A+\delta)$.

### One normalized time interval

Use $r=r_j,e=e_j$ and
$$
 B(s,y)=v(t_j+r^2s,ry)/r,\qquad B_0=B(0,\cdot).
$$
The choice of amplitude preserves the gradient. The equation becomes
$$
 B_s=\mathbb P\operatorname{div}\big(S_\tau(DB)-r^2 B\otimes B\big)+e H+G,
 \qquad
 \|\nabla^kG\|_2\le C_k(r^{k-1/2}+re),\quad k\ge0 .           \tag{14}
$$
This is (8) after multiplication by $r$ and projection. All spatial norms in this calculation use $y$. Write
$$
 M^2=\sum_{k=3}^5\|\nabla^k B\|_2^2,\qquad
 M_+^2=\sum_{k=3}^5\|\nabla^{k+1} B\|_2^2.
$$
Derivatives of a given order can be summed over ordered indices. Assume provisionally
$$
 \|v\|_\infty\le1,\qquad
 \|\nabla B\|_\infty\le C_0(1+\log j),\qquad M\le1.
                                                               \tag{15}
$$
The constant $C_0$ will be fixed before choosing the small parameters. Initially require $M(0)\le e^2$. The scaling from a previous step $i=j-1$ multiplies its $k$th derivative norm by $(r_j/r_i)^{k-5/2}$. Thus if the previous $M$ is bounded by one, this condition follows for all $j$ by choosing $\rho$ small, since $r_j/r_{j-1}=\rho^{2j-1}$. At step one use the $H^5$ estimate with $r_0=1$. We may also impose $r_j^{1/6}\le e_j^2$.

For $3\le k\le5$,
$$
 \|\nabla^k S_\tau(DB)-S_\tau'(DB)D\nabla^k B\|_2\le P_j M^2.
                                                               \tag{16}
$$
Indeed $\|\nabla^2 B\|_6+\|\nabla^2 B\|_\infty\le CM$ by Sobolev and
$\|h\|_\infty\le C(\|\nabla h\|_2+\|\nabla^2h\|_2)$, the latter from Fourier splitting. If all differentiated factors carry just one derivative on $DB$, there are at least three and one can use $L^6$ three times. Otherwise take a factor carrying the largest number of derivatives in $L^2$ and all others in $L^\infty$. Those others have spatial order at most three on $B$. For $k=2$ a sufficient remainder bound is $P_j M$ by
$\|\nabla^2 B\|_4^2\le C\|\nabla B\|_\infty\|\nabla^3B\|_2$.

The advective tensor at order $k$ costs at most $C r\|\nabla^k B\|_2$ by the homogeneous product estimate and $r\|B\|_\infty\le1$. Testing (14) at orders three through five and using (16) gives
$$
       \frac d{ds}M^2+c M_+^2\le C(M^2+e^2)+P_j M^4 .
$$
The constants outside $P_j$ require no growth in $j$. Thus $M\le C_1 e$ throughout the step. Indeed choose $C_1$ larger than the Grönwall bound with the last term replaced by $M^2$. On $M\le C_1 e$, that replacement is valid once $\delta$ is small because $\sup_j P_j/j^2<\infty$. This also closes $M\le1$.

Equation (14) gives the preliminary bounds
$$
 \|\nabla^k B_s\|_2\le P_j e\quad(k=1,2,3),\qquad
 \|B_s\|_\infty+\|\nabla B_s\|_\infty\le P_j e .              \tag{17}
$$
For $k=2,3$ use (16) and the leading derivative, which involves at most five derivatives of $B$. For $k=1$ use also the order-two bound above and
$$
 \|B\|_2\le Cr^{-5/2},\qquad
 \|\nabla^2B\|_2\le C\|B\|_2^{1/3}M^{2/3}\le C r^{-5/6}.
$$
Thus the order-two advective tensor costs $O(r^{1/6})$. Fourier splitting proves the last estimate in (17).

### An error summable across the intervals

Set $U=B-B_0-e Z_{w_j}$. We have $DB_0(0)=a_j E$ and
$$
  |DB(s,y)-a_j E|\le P_j e+C e^2|y|
$$
by (17) and $\|\nabla^2 B_0\|_\infty\le C M(0)$. For $k=3,4$ differentiate the difference between the stress in (14) and the frozen stress $e A_0 D Z_{w_j}$. The result is
$$
 S_\tau'(DB) D\nabla^k U+
 S_\tau'(DB) D\nabla^k B_0+
 e\big(S_\tau'(DB)-A_0\big)D\nabla^k Z_{w_j}
 +\text{remainder from (16)} .
$$
All terms after the first are bounded by $P_j e^2$ in $L^2$. Here the second term needs at most five initial derivatives, and the third uses the weighted bound (11) and polynomial control of $S_\tau''$ under (15). No global approximation of $DB_0$ by a constant has been assumed. The convection and $G$ terms at these orders are $O(e^2)$.

By the differentiated energy estimate with $U(0)=0$, for $k=3,4$,
$$
 \|\nabla^k U\|_{C L^2}+\|\nabla^{k+1} U\|_{L^2_sL^2_y}
            \le P_j e^2 .
$$
In particular the **whole** differentiated stress difference at those orders is now $O(P_j e^2)$ in $L^2_sL^2_y$. Return to (14) minus (9) multiplied by $e$. It follows that $\nabla^2 U_s,\nabla^3 U_s$ have that same bound and therefore so does $\nabla U_s$ in $L^2_s L^\infty_y$. Integrating from zero proves (13).

For clarity, (15) can be closed simultaneously over the infinite construction. From (11) the first-order change in the gradient costs at most $C_* e_j$ with $C_*$ independent of $C_0$. Choose $C_0>10(1+C_*)$. Make $\delta$ small enough for all preceding absorptions and to have
$\sum_j P_j e_j^2<A/6$. Then (13) keeps the gradient strictly within the asserted bound by summing the harmonic series up to $j$. Also (17) costs $r_j P_j e_j$ for physical velocity change, with sum below $1/4$ by decreasing $\rho$. At the center
$$
         a_{j+1}=a_j+e_j R_g(\sqrt2\tau a_j)+\epsilon_j,\qquad
                    |\epsilon_j|\le P_j e_j^2 .               \tag{18}
$$
Positivity in (10) and the seed estimate keep $a_j\ge A/3$. These arguments use the bounds on a provisional interval first and so justify them by continuity. Bounded $M$ and finite $\|B\|_2$ on each fixed step suffice for $H^5$ continuation. Solutions are smooth through all finite steps. For every fixed $j$, as $\tau\to0$ one has $a_j\to A$ and $\epsilon_j\to0$ by the finite-interval continuous dependence, also uniformly over $b\in I$.

### Regularity up to the terminal slice

On one pulse the time integral of $\|\nabla^{7/2} v\|_2^2$ is $O(e_j^2)$, with a fractional derivative here denoting the homogeneous Fourier multiplier. Indeed its spatial norm scales by $r^{-1}$ from $B$, whose corresponding norm is bounded by $C e$ by interpolation. Likewise $\|\nabla^{3/2}v_t\|_2$ scales by $r^{-1}$ from $B_s$, so the time integral of its square is at most $P_j e_j^2$ by (17).

For the missing low frequencies of $v_t$, (14) gives $\|B_s\|_2\le P_j r^{-5/6}$. The stress derivative costs $P_j\|\nabla^2 B\|_2$, and convection costs $Cr\|\nabla B\|_2\le C r^{-2/3}$ by interpolation between $B$ and its third derivative. The term $G$ costs $O(r^{-1/2})$. The $L^2_x$ norm of $v_t$ scales by $r^{1/2}$, giving a squared integral cost at most $P_j r_j^{4/3}$. All these bounds are summable and can be made small. Together with energy at order zero and the initial interval, they give $L^2 H^{7/2}\cap H^1 H^{3/2}$ on $[0,1]$. The trace in $C H^{5/2}$ follows by pairing orders $7/2$ and $3/2$ in the time derivative of the squared norm, first on bounded frequency ranges and then by convergence of the tails. This proves (3). Finite-interval continuity and the uniform summable tails prove convergence in both time-integral spaces and hence in the trace space. In particular these solutions are bounded in velocity, and are in the strong class of Mishra's Theorem 4.1 by the Sobolev embeddings into all required finite spatial powers of the gradient.

## 6. The singular strain and the small-time-constant limit

### Recovering the field from the center readings

Let $j$ denote the step containing $t$, with $j=\infty$ at $t=1$. Define $l$ as the largest $i<j$ with $|x|\le r_i$, using $l=0$ if there is none. At $(1,0)$ this definition is unnecessary. Then as $d\downarrow0$,
$$
 \nabla v(t,x)=a_{l+1}E+o(1),\qquad L(t,x)=2\log(l+1)+O(1).
                                                               \tag{19}
$$
The error tends to zero uniformly in the parameters. For the first identity, telescope (13) over the finished steps. For $i\le l$ replace the first-order field by its value at zero with error $C e_i |x|/r_i$, using (11) with high derivatives. Their sum tends to zero since adjacent radii decrease at least geometrically and $e_i\to0$. The differences of the residuals at $x,0$ tend to zero by summability and uniform continuity on each finite step. The same holds for the initial profile at $t_1$. For finished $i>l$ the first-order terms have sum bounded by $C\sum_{i>l}e_i r_i/|x|$ when there are any, also tending to zero. The current unfinished increment costs $O(e_j)$ and is omitted at time one. These estimates give convergence of gradients up to time one uniformly on spatial sets away from the origin. The limit gives the classical spatial gradient of the terminal trace there. Finally $r_{l+2}\lesssim d\lesssim r_l$ for large $l$, giving the second identity.

### The scalar clock

For $\tau>0$ and $a\ge A/3$ put
$$
 Q_\tau(a)=\tau^4\int_A^a \frac{dy}{R_g(\sqrt2\tau y)} .
$$
We claim
$$
 Q_\tau(a_j)=\delta\tau^4\log j+O(1),
 \qquad
 \sup_j |Q_\tau(a_j)-\delta\tau^4\log j|\longrightarrow0
                    \quad(\tau\downarrow0).                   \tag{20}
$$
By (12), $Q_\tau'(a)\le C(a^{-4}+a^{7m})$ and $|Q_\tau''(a)|\le C Q_\tau'(a)/a$ uniformly. Taylor's formula in (18) therefore gives increments $\tau^4 e_j$ with errors bounded by $P_j e_j^2$, since $A/3\le a_j\le C(1+\log j)$. For fixed $j$ each error tends to zero with $\tau$, by continuity at zero of $a_j$ and the uniform derivative bound on bounded intervals. The same applies to the initial offset. Dominated summation and the bounded difference between the harmonic sum and $\log j$ prove both assertions.

For fixed $\tau>0$, (20) forces $a_j\to\infty$. By (12) the clock at large $a$ is asymptotic to
$$
       \frac{\tau^4(\sqrt2\tau)^{7m}a^{1+7m}}{(1+7m)h_g}.
$$
This and (19) prove (4) with
$$
        K=\left(\frac{(1+7m)h_g\delta}
                         {2(\sqrt2\tau)^{7m}}\right)^{1/(1+7m)} .
$$
Thus for fixed material time the powers of the iterated logarithm are $1/8$ for I and $1/15$ for II. The scalar viscosity in the stress multiplies the leading nonzero diagonal entries by a positive factor growing as $a^{2m}$, proving the stress assertion.

### The transition as $\tau\downarrow0$

Set $D_g=1/(12\ell_g A^3)$, and consider $j\to\infty$, $\tau\to0$ with $\delta\tau^4\log j\to X\ge0$ finite. For fixed $a\ge A/3$ the clock tends to
$$
           D_g-\frac{1}{12\ell_g a^3}.
$$
For each $y>0$ and $\alpha=(4+7m)/(1+7m)$,
$$
 Q_\tau(y\tau^{-\alpha})
      \longrightarrow D_g+
                \frac{2^{7m/2}y^{1+7m}}{(1+7m) h_g}.            \tag{21}
$$
For the part up to $1/\tau$ use dominated convergence with integrable majorant $C a^{-4}$. For the remaining part use $a=\tau^{-\alpha}z$ and the second line of (12), with majorant $C z^{7m}$. By monotonicity and (20) these give the three regimes
$$
 \begin{array}{ll}
 X<D_g: &a_j\to A(1-X/D_g)^{-1/3},\\
 X=D_g: &a_j\to\infty,\quad \tau^\alpha a_j\to0,\\
 X>D_g: &\tau^\alpha a_j\to
        [(1+7m)h_g\,2^{-7m/2}(X-D_g)]^{1/(1+7m)} .
 \end{array}                                                    \tag{22}
$$
They apply to the scalar coefficient of $E$ in (19) by taking $j=l+1$. In particular, no expansion at $\tau=0$ that stays bounded in uniform gradient can describe the whole interval.

To verify (5), the maximum strain during step $j$ differs from $a_j$ by $O(1)$ uniformly in the parameters, even taking a supremum over space at any fixed time within the step. The lower estimate is from (13) at the center. For the upper estimate use the first comparison of (19) with bounded error everywhere, by the same sums, and $a_i\le a_j+\sum_k|\epsilon_k|$ for $i\le j$ from (18). The first crossing exists by (4), and depends here only on preterminal smooth flows. Its step $j$ tends to infinity as $\tau\to0$ by the uniform bounds on every finite set of steps. At this step $a_j=1/(\sqrt2\tau)+O(1)$ by continuity of the maximum norm. Then $Q_\tau(a_j)\to D_g$ by the same dominated convergence as up to $1/\tau$. Thus
$$
 c_g=\frac{2D_g}{\delta}=\frac1{6\delta\ell_g A^3},
$$
since $\log\log(1/(1-t))=2\log j+O(1)$ throughout step $j$. Equation (12) gives the ratio in (5). Any fixed positive Weissenberg threshold has the same leading law.

The effect can also be seen without asserting a singularity in a smooth experiment. Truncate (7) after a finite number of pulses. Up to the end of that train the input and both solutions are unchanged, and the input can be extended smoothly. Thus finite smooth experiments with bounded norms as above can exhibit arbitrarily high corrected strain while keeping the Newtonian gradient small. The statement refers to observation at the end of the train. We have not established any singularity for a globally smooth force.

## 7. The sharp threshold for any prescribed distribution of force magnitudes

The sparse radii used for (4) are convenient for an explicit time law. They might miss force magnitudes spread across the full range of scales. Here we solve a different extremal question. What condition on a decreasing rearrangement alone suffices to exclude unbounded strain? Keep the fixed cylinder $\Omega=(0,1)\times B(0,4)$ and write $f^*$ for the decreasing rearrangement of $|f|$ in this cylinder. The applied force vanishes outside it on the open time slab. Take a nonnegative nonincreasing majorant $h$, finite almost everywhere on $(0,|\Omega|)$. Inequalities between rearrangements are understood almost everywhere.

**Theorem 3.** The following are equivalent.

* $\int_0^{|\Omega|} t^{1/5} h(t)\,dt/t<\infty$.
* For some $\epsilon>0$, every $L^2$ force with $f^*\le\epsilon h$ gives bounded continuous gradients from rest for the laws in (1).

If the integral diverges, for **each** $\epsilon>0$ there is one force with $f^*\le\epsilon h$ for which the corrected gradients diverge at $(1,0)$ for every $0<\tau\le\Lambda$ under both laws. The gradient in the Newtonian solution remains continuous and arbitrarily small. All the membership, smallness and convergence claims (2)–(3) hold, and the singularity is confined to the one point. Here the rate depends on $h$.

In particular, among rearrangement-invariant Banach function spaces on $\Omega$, a small norm protects the gradient exactly for spaces continuously embedded in $L^{5,1}$. The same characterization holds even after restricting to the intersection of the positive regularity classes for the forces in Theorem 1 and requiring the Newtonian velocity and its first spatial derivatives to be continuous and small. Indeed for such a Banach function space, set inclusion into $L^{5,1}$ implies continuous embedding by the closed graph theorem, since both norms imply convergence in measure. If inclusion fails, take the rearrangement of a member outside $L^{5,1}$ as $h$. The ideal property and invariance then give the desired small norm. We only concern ourselves with norms of the applied force, which may include a gradient part.

The sufficient direction is Proposition 2 by the distribution-function formula. We now prove the converse.

### Amplitudes dictated by the tail

Choose a ball $B(0,R_0)$ inside $B(0,4)$ so small that $h(|B(0,R_0)|)>0$. Arrange the initial spatial cutoff to be supported there. Use the construction (6)–(8) with
$$
 r_j=r_1\lambda^{j-1},\qquad C_\lambda=(1-\lambda^2)^{-1},
 \qquad t_j=1-C_\lambda r_j^2 .
$$
Here $\lambda>0$ is a fixed sufficiently small ratio, $C_\lambda\le2$, and $r_1$ is small enough for all pulse supports to be in this smaller cylinder. The pulse $j$ is in a box $(t_j,t_{j+1})\times B(0,2r_j)$. Denote by $s_j=|B(0,2)|r_j^5/(1-\lambda^5)$ the combined measure of boxes $j,j+1,\ldots$. We take $r_1$ small enough that $s_1<|B(0,R_0)|$. Put
$$
 b_j=\min\{1,r_j h(s_j)\}.
$$
We have $\sum b_j=\infty$. Otherwise beyond the last capped term the integral over $(s_{j+1},s_j)$ is bounded by $5s_j^{1/5} h(s_{j+1})\le C_\lambda' b_{j+1}$. This would imply finiteness since the part away from zero is finite.

Group consecutive indices into blocks, ending each block as soon as its $b_j$ sum reaches one. Its sum is between one and two. Denote the block index, starting at one, by $n_j$. Choose
$$
 e_j=\delta b_j/n_j,\qquad
 d_j=\delta\,2^{1-j}+\sum_{i=1}^j 2^{i-j}e_i .               \tag{23}
$$
Only $e_j$ enters (7). We have $\sum e_j=\infty$ and $\sum e_j^q\le2\delta^q\sum n^{-q}$ for every $q>1$. Thus the positive regularity assertions for $f$ in (2) follow as before. On each pulse box $|f-f_0|\le C\delta h(s_j)$. The rearranged majorant which equals $h(s_j)$ on $(s_{j+1},s_j)$ is bounded by $h$. Adding $f_0$ costs at most $C A$ up to the volume of the smaller cylinder. Choose $A$ and $\delta$ sufficiently small to get $f^*\le\epsilon h$. Also $f\notin L^{5,1}$. Discard the indices with $e_j\le C_* r_j$ for a sufficiently large fixed $C_*$, losing a finite total weight. On each remaining sufficiently late pulse $f^*(c r_j^5)\ge c e_j/r_j$ for a common $c>0$ by (8) and $H\ne0$. Integrate over the disjoint intervals $(c r_j^5/2,c r_j^5)$.

The numbers $d_j$ are used for estimates alone. They satisfy $d_{j-1}\le2d_j$ and
$$
 \sum_{i\le j} d_i\le C\delta(1+\log(n_j+1)),\qquad
 \sum_j (1+\log(n_j+1))^K d_j^2\le C_K\delta^2               \tag{24}
$$
for any fixed $K>0$. Indeed the square of the geometric convolution is bounded by a constant times the same convolution of the squares, by Cauchy–Schwarz. The weight at $j$ is at most $C_K(1+j-i)^K$ times that at $i\le j$, since $n_j\le n_i+j-i$. Interchange the summations and use the block bounds. Below $P_j$ denotes fixed polynomial bounds in $1+\log(n_j+1)$, so both $\sum P_j d_j^2$ and $\sup P_j d_j$ are small by (24).

### Comparing complete pulse trains

With geometric scales the change in strain due to diffusion of the previous pulses **during** one new pulse need not be summable. We compare two solutions at a common terminal time. Denote by $v^{[j]}$ the flow driven by (7) truncated after pulse $j$, with $v^{[0]}$ the flow driven by $f_0$ alone. We construct each one smoothly through $t=1$. They agree up to the first time their forces differ. Let
$$
       a_j E=\nabla v^{[j-1]}(1,0),\qquad w_j=\sqrt2\tau a_j .
$$
These are now the readings of a completed earlier experiment. Extend $Z_w$ in (9) with zero input after $s=1$ through $C_\lambda$. The uniform bounds (11) still hold. Replacing the observation time one by $C_\lambda$ in (10), thus using lag $C_\lambda-s$ in its exponential, defines $R_g^\lambda$. Positivity and (12) continue to hold with the corresponding positive coefficients. We claim
$$
 \begin{split}
 &\nabla v^{[j]}(t,x)-\nabla v^{[j-1]}(t,x)\\
 &\hspace{8mm}=e_j\nabla Z_{w_j}((t-t_j)/r_j^2,x/r_j)
                      +O(P_j d_j^2),\qquad t_j\le t\le1 .
 \end{split}\tag{25}
$$

Here are the changes needed to prove this stronger comparison. In the variables of (14) denote the two solutions by $B$ and $\bar B$, respectively. Both start at the same $B_0$. Equation (14) for $B$ holds on $[0,C_\lambda]$, with $H,J_j$ vanishing after one. For $\bar B$ it omits those two inputs. Keep the upper bounds (15) with $1+\log(n_j+1)$ in place of $1+\log j$. We require $M(0)\le d_j$ and $r_j^{1/6}\le d_j^2$. The latter follows by choosing $\lambda^{1/6}<1/4$ and $r_1$ sufficiently small relative to $\delta$.

The first energy estimate of §5, on an interval of length at most two, yields
$$
 M(B)\le C_1 d_j
$$
given the initial bound. Here $M(B)$ denotes the quantity $M$ for the field $B$, at every step time. In fact $e_j\le d_j$, $M(0)^2\le d_j^2$ and $P_j C_1^2 d_j^2\le1$ in the prior absorption argument. The constant $C_1$ is fixed from the energy inequality with its quartic term replaced by $M^2$, independently of $\lambda$. Choose $\lambda$ small enough for $2C_1\sqrt\lambda\le1$. At every $j>1$ the normalized field $\bar B$ is the preceding truncated solution at its times $1+\lambda^2 s\le C_\lambda$, rescaled. Hence
$$
 M(B_0),\ M(\bar B)\ \le\sqrt\lambda\, C_1d_{j-1}\le d_j .
$$
At $j=1$ these bounds follow from smoothness of the seed by making $r_1$ small. The choices can be made in this order because (24) is uniform independently of how the blocks depend on $r_1,\lambda$.

Thus (17) holds for both fields with $P_j d_j$. In the previous argument take
$U=B-\bar B-e_j Z_{w_j}$. We have
$$
 |DB-D\bar B|\le P_j d_j,\qquad
 |DB(s,y)-a_j E|\le P_j d_j(1+|y|),
$$
using the common launch, (17) and $\|\nabla^2\bar B\|_\infty\le C M(\bar B)$ at $s=C_\lambda$. At orders three and four the differentiated stress difference after removing the frozen stress is now
$$
 \begin{split}
 S_\tau'(DB)D\nabla^k U
 &+(S_\tau'(DB)-S_\tau'(D\bar B))D\nabla^k\bar B\\
 &+e_j(S_\tau'(DB)-A_0)D\nabla^k Z_{w_j}
       +\text{the difference of the remainders in (16)} .
 \end{split}
$$
The new second term costs $P_j d_j^2$ in $L^2$, since the highest derivative here on $\bar B$ is five. The other error terms have the same bound as in §5 with $d_j$ in place of $e$. The difference of the two advections costs at most $C r_j d_j$, even bounding them separately. Hence the estimate on $\nabla U_s$ in $L^2_sL^\infty_y$ holds with $P_j d_j^2$, proving (25).

The bootstrap closes by telescoping (25) **at any common physical time** over all truncations active by then. At that time the first-order terms cost at most $C_* \sum_{i\le j}e_i$ and the errors cost $C\delta^2$ by (24). Fix $C_0$ large first as in (15), allowing for $\sum_{i\le j}e_i\le2\delta(1+\log n_j)$. Take $A$ small and $\delta$ sufficiently small relative to $A$. The velocity bound follows by integrating (17) on consecutive actual steps, including the final extension of the chosen truncation, with total cost $\sum r_j P_j d_j$ arbitrarily small. The same continuation and seed arguments apply as in §5. At the center at $t=1$, (25) gives
$$
 a_{j+1}=a_j+e_j R_g^\lambda(\sqrt2\tau a_j)+O(P_j d_j^2).
$$
The total errors are small compared with $A$, so $a_j\ge A/3$. For each $\tau>0$ this implies $a_j\to\infty$. Indeed subtract the accumulated signed errors to obtain a nondecreasing sequence. If bounded, the responses have a strictly positive minimum on the resulting compact range, contradicting $\sum e_j=\infty$.

### Returning to the actual time

For $t<1$ use whichever truncation includes all pulses begun by $t$. This is well-defined and the regularity and convergence proof at the end of §5 works with $P_j d_j^2$ summable and $\sum_j P_j r_j^{4/3}$ small. The spatial comparison of (19) also holds in the form $\nabla v(t,x)=a_{l+1}E+o(1)$ with the new meaning of $a_j$. Indeed telescope (25) at the actual time. For $i\le l$ the rescaled time differs from $C_\lambda$ by $(1-t)/r_i^2$. On $1\le s\le C_\lambda$ the gradient of $Z_w$ has a uniformly bounded time derivative by the same Fourier formula as (11), since the heat lag from the forcing is bounded below. The extra time error is bounded by
$$
 C\sum_{i\le l}e_i (1-t)/r_i^2\longrightarrow0
$$
by geometric decay of the scale ratios and $e_i\to0$. Spatial differences and tails are as before. On each fixed step the error at the actual time and position tends to the one at the terminal center by continuity. Equation (24) permits summing these differences. This proves the claimed divergence as $d\to0$ and continuity everywhere else, and completes the proof of Theorem 3.

## 8. Checks and limits

For an explicit normalization in (6) take $\gamma(x)$ proportional to $\exp[-1/(1-|x|^2)]$ on $|x|<1$ and zero elsewhere. Take $\chi$ proportional to the corresponding one-variable bump at $4s-2$. Normalize both integrals to one. The numerical check compares (10) at 18 combinations of law and initial Weissenberg number, using $b=1$ for law II. One computation differentiates the stress flux along two transverse directions with a centered six-point rule exact on quintics, then convolves the original twice differentiated time waveform against the projected diffusion. The other uses the positive square. Both use numerical quadrature of the radial Fourier transform and the angle and time integrals.

For example at $w=1/2$ the response to unit pulse amplitude **in the linearization** is about $0.2548$ for law I and $25.52$ for law II. Even at $w=\sqrt{4/3}$, where the scalar viscosity factor of law II equals one, its response is about $0.1466$. Extrapolating the small-argument coefficients from the signed waveforms gives a threshold ratio near $0.5624995$. The check also uses a stepwise rearrangement allowance with jumps at triangular indices to test (23) by rational arithmetic. It verifies a finite segment of 528 boxes.

The calculations are checks on the mechanism. The nonlinear dynamics, cumulative errors and limits require the proofs above. In particular the computed susceptibility need not predict a large-amplitude response. A separate Lean file verifies the scalar escape argument given a positive response on bounded intervals, the discrete one-sided clock bound, a square-summability transfer for geometric memory under slowly increasing weights, and some angular and threshold algebra. For that transfer, a polynomial in $1+\log(n_j+1)$ grows by at most a factor $3/2$ per step after finitely many blocks. Lean does not prove existence of the solutions, the uniform update, the integral evaluation or the limiting rates.

The force has arbitrarily short time and length scales. This gives a test of what can be inferred from force norms and smoothness of an ordinary Newtonian reference flow. It makes no prediction of singular strain under smooth laboratory driving. The quantitative constants in (4)–(5) apply to (7) with the specified scale schedule. Changing that schedule can change the time law.
