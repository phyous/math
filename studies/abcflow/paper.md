## Abstract

A periodic Arnold–Beltrami–Childress wave decays by diffusion alone. What happens when a single positive envelope localizes the wave to a large region in three-dimensional space? If its three coefficients have equal squares, every fixed sufficiently regular envelope gives a global smooth evolution for all sufficiently large dilations. Otherwise write $\Delta_*$ for the spread of the three squared coefficients. For envelopes of maximum one and wave multiplier $M$, the relevant amplitude is $M\sqrt{\Delta_*}/\nu$, where $\nu$ is the viscosity.

Below an absolute constant the global conclusion remains true. Above another absolute constant, the localized waves can approximate **every** smooth finite-energy solenoidal target of the specified Sobolev class. One envelope works for all sufficiently large dilations. On any fixed compact viscosity interval one can even prescribe a continuous curve of targets, with an amplitude bound independent of the curve and the accuracy. A version uses only positive curl frequencies in an arbitrarily thin shell and admits nearly complete reversal of the sign of helicity. These results are unconditional. The implication that some fixed positive envelopes give finite-time singularities for all sufficiently large dilations requires an open singular basin.

## 1. The localization question

[Ciampa and Lucà, Theorem 1 and the question on p. 4](https://arxiv.org/pdf/2311.01369) ask about extending their global regularity theorem to ABC waves. Their data on $\mathbb R^3$ have the form
$$
 u_0(y)=M\operatorname{curl}\,[\phi(y/L)W(y)],\qquad M,L>0 ,
 \tag{1}
$$
where $W$ is a Beltrami field. They assume boundedness and integrability in some finite $L^q$, $q>3$. A nonzero periodic wave fails this last condition. In particular consider
$$
 W(y)=
 \begin{pmatrix}
 A\sin y_3+C\cos y_2\\
 B\sin y_1+A\cos y_3\\
 C\sin y_2+B\cos y_1
 \end{pmatrix},\qquad
 \Delta_*=\max(A^2,B^2,C^2)-\min(A^2,B^2,C^2).
 \tag{2}
$$
We allow real coefficients, not all zero, and $\operatorname{curl}W=W$. Any fixed normalization of $W$ can be absorbed in $M$.

We study the ordinary unforced Navier–Stokes equation
$$
 \partial_t u=\nu\nabla^2 u-\mathbb P\operatorname{div}(u\otimes u)
$$
where $\mathbb P$ is the Leray projection and $\nabla^2$ denotes the Laplacian. Take a viscosity interval $[\nu_0,\nu_1]$ with $0<\nu_0\le\nu_1<\infty$ and put
$$
 c=\nu_0/\nu,\qquad a=\nu_0/\nu_1,\qquad P=M\sqrt{\Delta_*}/\nu_0 .
$$
Thus $a\le c\le1$. The one-viscosity case means $a=1$. Observe the velocity in the coordinates of the envelope,
$$
 U(t,x)=\frac L{\nu_0}u(L^2t/\nu_0,Lx),\qquad
 U(t)=\Phi_c(t/c,U(0)),
 \tag{3}
$$
where $\Phi_c(s,v)$ solves $\partial_s U=\nabla^2 U-c\mathbb P\operatorname{div}(U\otimes U)$ from $v$. The rescaling in (3) is important. A regular observation at a short fixed $t>0$ here is at a time of order $L^2$ in the original variables.

**Theorem 1 (regularity at large dilation).** Fix $M,W$ and an envelope $0<\phi\le1$ in $W^{20,1}\cap W^{20,\infty}(\mathbb R^3)$. For all sufficiently large $L$, solutions are globally regular for every viscosity in the interval if either of the following conditions holds.

* $P\le p_0$ for an absolute $p_0>0$. In particular this covers **all** fixed amplitudes when the three squared coefficients are equal.
* Exactly two of the three squared coefficients are equal and $\phi$ is axisymmetric about the remaining axis in $\operatorname{diag}(B^2,C^2,A^2)$. There is no amplitude restriction in this case.

Regularity means a unique global strong solution, smooth for positive times, with the finite-energy identity. The dilation required may depend on the full envelope and coefficients. There is no claim of a uniform dilation threshold for all envelopes. A fixed bounded positive envelope can always be normalized by scaling $M$.

There is also a sense in which the small-amplitude hypothesis cannot be relaxed beyond its order in $\Delta_*$. Write $H^k_\sigma$ for the real solenoidal subspace of $H^k(\mathbb R^3)$.

**Theorem 2 (one envelope, a curve of velocities).** Suppose $\Delta_*>0$, $k\ge4$ an integer and
$$
 P\ge p_1(a)
$$
for a finite constant depending only on the viscosity ratio. Let $Q$ be a compact metric space, $v:[a,1]\times Q\to H^k_\sigma$ continuous. For every $\varepsilon>0$ and every sufficiently small prescribed $t>0$ one can choose a continuous family of strictly positive Schwartz envelopes $\phi_b$, $b\in Q$, each of maximum one, such that for all sufficiently large $L$ the solutions are regular through the observation time and
$$
 \sup_{a\le c\le1,\, b\in Q}
 \|U(t;\phi_b,c,L)-v(c,b)\|_{H^k}<\varepsilon .
 \tag{4}
$$
Continuity of the envelopes holds in every spatial Sobolev norm. In particular for a single curve, $Q$ a point, one fixed envelope works for all viscosities and dilations in (4). The amplitude bound is independent of the target, tolerance and Sobolev order. For one viscosity one may take $p_1(1)=90$. At $P\le p_0$ the approximation property for arbitrary targets is impossible. We identify the order of the separating scale, without asserting a unique sharp constant.

Theorem 2 also holds if, after taking the curl in (1), the launch is projected onto **positive spin** in Fourier variables. In that version the envelopes may be chosen bandlimited, so the launch has Fourier support in the union of at most six balls of radius $K/L$ centered on the unit sphere, with finite $K$ independent of $L$. The evolution is always the full equation. Section 7 includes unconditional reversal of the dominant spin, and explains the precise dependence of the singularity application on a separate theorem.

### Comparison

The preparation method comes from [OpenAI, Robust blowup in unforced 3D Navier–Stokes V, Theorem 1.1 and §§3–4](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf), referred to below as Paper V. That result permits arbitrary smooth compactly supported solenoidal launches. Its independent-phase method, quadratic production of lower waves, and signed products modulo pressure are used here. [Palasek, Theorem 1.1](https://arxiv.org/abs/2509.18595) already gives arbitrary growth from a fixed ball of data on the torus by iterating transfers. The restrictions in (1) raise different questions. Only one positive scalar can be chosen, the whole periodic carrier is fixed in advance and the same envelope has to work under all sufficiently large dilations. The effective tensor can even annihilate the entire leading effect. The proof needs control of the scalar's maximum through all iterations.

## 2. A fast decay calculation

We give details of a variant of Paper V, Lemma 3.1. It handles both multidirectional Beltrami waves, whose fast self-interaction is a gradient, and scalar potentials whose solenoidal projections are nonlocal. Let $y$ denote an independent phase variable in $\mathbb T^j$, $j=1$ or $3$, with normalized volume and period $2\pi$ in each direction. Write $B:\mathbb R^j\to\mathbb R^3$ for a linear isometry. We use either the identity or the map sending $1$ to a unit direction $n$. For $0<h<1$ set
$$
 D_h=h\nabla_x+B\nabla_y,\quad E_h F=F(x,B^\top x/h),\quad
 \mathbb P_h(\xi,m)=P_{h\xi+Bm},
 \qquad P_q=I-qq^\top/|q|^2
$$
with $P_0=I$. Write $\langle\cdot\rangle$ for phase average. In this section $\mathbb P_0$ refers to the operator at $h=0$.

**Lemma 3.** Let $k\ge4$, $m_0=2k+5$. Suppose the physical launch for $\Phi_c$ in the scaled coordinates is $h^{-1}E_hF_h^{\rm in}$ with
$$
 D_h\cdot F_h^{\rm in}=0,\quad
 \langle F_h^{\rm in}\rangle=h v,\quad
 \|F_h^{\rm in}-Z\|_{H^{m_0}(\mathbb R^3\times\mathbb T^j)}\le C h .
$$
The leading field $Z$ has only phase frequencies of length one and
$$
 \mathbb P_0 D_0\cdot(Z\otimes Z)=0 .
$$
Assume $Z$ bounded in $H^{m_0+2}$ and $v$ in $H^{m_0}$. Then the solution exists up to $s_h=h^2 R_h$ with $R_h=32(k+3)\log(1/h)$ and
$$
 \Phi_c(s_h,h^{-1}E_hF_h^{\rm in})
 =v-\frac c2\mathbb P\operatorname{div}\langle Z\otimes Z\rangle
    +O_{H^k}(h) .
 \tag{5}
$$
The assertion is uniform for $0\le c\le1$ and families with the stated uniform bounds.

**Proof.** Evolve $F$ on the product with time $r=s/h^2$,
$$
 \partial_r F=D_h\cdot D_h F-c\mathbb P_h D_h\cdot(F\otimes F).
$$
On every product $H^m$ used below, $m>3$, multiplication is continuous. The semigroup is contractive, and its derivative $D_h$ costs $C r^{-1/2}$ uniformly in $h$ by the symbol. Thus the mild equation is locally well posed with continuation under a norm bound. For evaluation in the physical variables use
$$
 \|E_h G\|_{H^k}\le C_k h^{-k}\|G\|_{H^{k+2}}.
 \tag{6}
$$
Indeed each phase coefficient has its spatial Fourier frequency shifted by $Bm/h$. Sum by Cauchy–Schwarz using $\sum_{m\in\mathbb Z^j}(1+|m|^2)^{-2}<\infty$. The frequency shift intertwines $\mathbb P_h$ with $\mathbb P$, $D_h$ with $h\nabla$, and the heat propagators with the corresponding time change. Evaluation respects products, so the evaluated mild equation gives the claimed evolution under division by $h$.

Set $Z_r=e^{-r}Z$. Its residual in the product equation is $O(h e^{-r})$ in $H^{m_0}$. For the heat part expand the square using $D_0\cdot D_0 Z=-Z$. For the quadratic part the multiplier $T\mapsto P_q Tq$ is globally Lipschitz as a function of $q$ in operator norm, by homogeneity, smoothness on the sphere and vanishing at zero. The difference between using $Bm+h\xi$ and $Bm$ costs at most $C h|\xi|$. This is where a pure gradient at fast scale is as useful as zero acceleration.

It follows that
$$
 \sup_{0\le r\le R_h}\|F(r)-Z_r\|_{H^{m_0}}\le C' h .
 \tag{7}
$$
For clarity, in the mild difference equation the initial error and integrated residual cost $O(h)$, the mixed term has kernel $C(r-s)^{-1/2}e^{-s}$ and the quadratic term costs at most $C\sqrt{R_h}$ times the squared supremum. In the equivalent supremum norm with weight $\exp[-A(1-e^{-r})]$ the mixed operator costs at most $C\sqrt{\pi/A}$. Use $r-s\ge e^{-s}-e^{-r}$ and substitute $e^{-s}-e^{-r}$. Choose $A$ large and fixed. Since $h\sqrt{R_h}\to0$, a ball of radius a sufficiently large fixed multiple of $h$ is invariant and contractive for all small $h$.

The nonzero phase part needs more decay before applying (6). Work in $H^{k+2}$. The tail $|\xi|>1/(2h)$ has norm $O(h^{k+3})$ by (7). For $m\ne0$ on the remaining frequencies the heat symbol has $|Bm+h\xi|\ge1/2$. Denote by $Y(r)$ the norm on this remaining nonzero phase region. The product of two means has no such output. Thus
$$
 Y(r)\le C e^{-r/4}
 +C\int_0^r (r-s)^{-1/2}e^{-(r-s)/8}
    (e^{-s}+h)\big[Y(s)+h^{k+3}\big]\,ds .
$$
Consequently $Y(r)\le C(e^{-r/16}+h^{k+3})$. Indeed in the integral over $s$ after a fixed large $s_0$, divide by this proposed weight and bound the weight ratio by $e^{(r-s)/16}$. The integral operator costs less than $1/2$ for large $s_0$ and small $h$. The bounded earlier interval contributes $O(e^{-r/16})$ using (7). At $R_h$ the nonzero phase part after evaluation and division by $h$ is therefore $O(h^2)$ in $H^k$.

Finally the phase mean divided by $h$ evolves from $v$ by heat diffusion $h^2\nabla^2$ and forcing $-c\mathbb P\operatorname{div}\langle F\otimes F\rangle$. Replacing the product by $Z_r\otimes Z_r$ costs $O(h+h^2R_h)$ after integration by (7). Replacing the heat operators on the remaining smooth terms by the identity costs $O(h^2R_h)$ by two more derivatives. Now $\int_0^\infty e^{-2r}dr=1/2$, with an exponentially small omitted tail. This proves (5). $\square$

## 3. Why the squared coefficients matter

For (1), use $h=1/L$, $j=3$, $B=I$ in Lemma 3 and
$$
 F_h^{\rm in}=(M/\nu_0)D_h\times[\phi(x)W(y)],\qquad
 Z=(M/\nu_0)\phi(x)W(y).
$$
There is no mean in the initial field. The fast acceleration is a gradient by $\operatorname{curl} W=W$. Its phase covariance is
$$
 \langle W\otimes W\rangle
 =\tfrac12[(A^2+B^2+C^2)I-\operatorname{diag}(B^2,C^2,A^2)] .
$$
Here and below $A,B,C$ in the ABC formula denote the original scalar coefficients. For $\Delta_*>0$ define
$$
 E=\frac{\operatorname{diag}(B^2,C^2,A^2)-\min(A^2,B^2,C^2)I}{\Delta_*},
 \qquad \mathcal L f=\mathbb P E\nabla f .
$$
The smallest and largest eigenvalues of $E$ are zero and one. With the convention $\mathcal L=0$ in the balanced case, (5) gives
$$
 U(c s_h)=c\,\frac{P^2}{4}\mathcal L(\phi^2)+O_{H^k}(L^{-1}) .
 \tag{8}
$$
Projection eliminates the isotropic part exactly. At $k=4$ the envelope hypotheses of Theorem 1 more than suffice by interpolation of the integrable and bounded derivatives. Larger $k$ below are used for Schwartz envelopes.

The growth of the physically occupied volume does not make the launch small in every critical norm. For fixed $\phi,W$, the homogeneous $\dot B^{-1}_{\infty,\infty}$ norm is comparable to $M$ for large $L$. In the heat characterization the upper bound follows by applying the derivative kernel to the potential in (1), and the lower bound by testing at heat time one and a fixed point where $W$ is nonzero. The heat value divided by $M$ tends to $\phi(0)e^{-1}W$ at that point by dominated convergence. The physical squared $L^2$ norm has leading order $M^2L^3\|\phi\|_2^2\langle|W|^2\rangle$ by periodic averaging, with envelope derivative corrections lower by at least one power of $L$.

### Small effective amplitude

For a velocity $u$ in diffusion coordinates the field $cu$ solves the coefficient-one equation. The $BMO^{-1}$ norm of $c^2P^2\mathcal L(\phi^2)/4$ is at most $C P^2$ with an absolute constant. Indeed $\mathbb P$ is a combination of Riesz transforms, bounded from $L^\infty$ to $BMO$ modulo constants, and one derivative is outside. The error in (8) also tends to zero in $BMO^{-1}$, for instance by the $L^3$ embedding and $H^k$ convergence. For a direct check of that embedding, the local heat square integral on a ball of radius $r$ up to $r^2$ is bounded by $C r^3\|f\|_3^2$ by spatial Hölder and heat contraction.

The [Koch–Tataru small-data theorem](https://doi.org/10.1006/aima.2000.1937) gives global regularity from (8) when $P$ is sufficiently small and then $L$ sufficiently large. The small solution agrees initially with the strong one, since the strong path is small on short intervals in the Koch–Tataru norm. Subsequent continuation uses the speed bound away from the initial time and the tame $H^k$ product estimate in the mild equation. In particular
$$
 \sup_{\tau>0}\sqrt{\tau}\,
 \|c U(c(s_h+\tau))\|_\infty\le C(P^2+o(1)).
 \tag{9}
$$
This also rules out arbitrary approximation at small $P$. At $c=1$ fix a nonzero smooth target and a short $\tau_*>0$ such that the evolution from it has nonzero speed norm at $\tau_*$. The norm stays bounded below for all sufficiently close $H^4$ inputs. Reaching any such input at a prescribed positive time after $s_h$ would contradict (9) at the further time $\tau_*$ if $p_0$ is small enough. This argument uses the same target at $c=1$ for every viscosity ratio.

### Axisymmetric envelopes

If $E$ has a repeated eigenvalue and $\phi$ has the symmetry in Theorem 1, $E\nabla(\phi^2)$ and its Leray projection are equivariant under rotations and reflections fixing the distinguished axis. Thus the limit in (8) is axisymmetric without swirl. This is a statement about the **later** velocity. There is no requirement that the fast ABC motion have that symmetry.

For completeness such limiting data have a global regular neighborhood. For the coefficient-one equation in cylindrical coordinates let $\omega$ be vorticity, $r$ the cylindrical radius and $q=\omega_\theta/r$. By symmetry only the azimuthal vorticity component remains. The equation for $q$ is scalar advection and diffusion with extra term $(2/r)\partial_r q$. Its $L^2$ norm is nonincreasing by integration in $r$ with weight $r$, since the extra term contributes a nonpositive axis boundary term. This norm is finite initially because the angular variation of the vector $\omega$ contributes $|\omega_\theta/r|^2$ to $|\nabla\omega|^2$. The vorticity stretching integral is bounded by
$$
 \|u\|_6\|q\|_2\|\omega\|_3
 \le C\|q(0)\|_2\|\omega\|_2^{3/2}\|\nabla\omega\|_2^{1/2}.
$$
Young's inequality and Gronwall bound $\|\omega\|_2$ on finite intervals. This suffices for regularity by the local $H^1$ theory. The energy identity gives a sequence of late times with $\|\nabla u\|_2\to0$ and $\|u\|_2$ bounded, hence with $\|u\|_3\to0$. At such a time invoke the previous small-data argument. Continuous dependence up to this fixed time proves openness in $H^4$. Compactness of the coefficient-one limiting family for $a\le c\le1$ and (8) finish the proof of Theorem 1. The energy identity for the full solution follows by the solenoidal cancellation and finite-energy regularity.

## 4. Using only one scalar potential

For the construction assume $\Delta_*>0$. Write
$$
 \mathcal D S=-\mathbb P\operatorname{div} S
$$
for symmetric real tensor fields. Temporarily allow signed scalar potentials $f$ and launches $c\mathcal L f$ at diffusion time zero. We show how to prepare prescribed polynomial families of velocities and keep track of $\|f\|_\infty$. A smooth family here has common compact spatial support, is smooth in space, and depends continuously on the external parameter in every Sobolev norm. The velocities after applying the projections need not be compactly supported.

### Available polarizations

A signed scalar oscillation $f(x)=d(x)\sin(Nn\cdot x)$, $|n|=1$, has initial velocity with leading polarization $P_n E n$. For $e=P_n E n/\gamma$ with $\gamma=|P_n E n|>0$, adding $c\mathcal L f$ to any fixed smooth Sobolev background produces the increment
$$
 \frac{c^3}{4}\mathcal D(\gamma^2 d^2\,e\otimes e)
 \tag{10}
$$
in the short-time limit of (5), while retaining that background. Indeed take $h=N^{-1}$, $j=1$, $B(1)=n$ and lifted initial field $c\mathbb P_h E D_h(d\sin y)$ plus $h$ times the background. Its leading term is $c\gamma d e\cos y$. The multipliers on the two phase frequencies differ from their limits by at most $C h|\xi|$ since those frequencies stay away from zero for $h|\xi|\le1/2$ and the projections are always bounded. Thus the required initial error bound holds. The leading shear has zero fast acceleration, and averaging its square gives (10).

For a unit $e$ let $e_\mu$ denote its orthogonal components in the eigenspaces of $E$. Assume all eigenspaces occur with nonzero component. Between consecutive eigenvalues the function
$$
 \sum_\mu |e_\mu|^2/(\mu-\lambda)
$$
has a root. Put $v=\sum_\mu e_\mu/(\mu-\lambda)$ and $n=v/|v|$. Then $v\perp e$ and $(E-\lambda I)v=e$, so $P_n E n=e/|v|$.

Here is a quantitative choice of directions valid even for repeated eigenvalues. In the coordinate eigenbasis use the twelve unoriented lines represented by
$$
 e_{i,\sigma}=\frac1{\sqrt6}(\sigma_1,\ldots,2\sigma_i,\ldots,\sigma_3),
 \qquad i=1,2,3,\qquad \sigma\in\{-1,1\}^3/\{\pm1\},
$$
where just the $i$th entry is doubled. Each active eigenvalue has weight at least $1/6$. Choose a root in a longest eigenvalue gap, of length $g\ge1/2$. If its distances to the left and right ends are $l,r$, the balance of the two sides gives $1/(6l)\le5/(6r)$ and $1/(6r)\le 5/(6l)$. Hence $lr\ge5g^2/36$. The numbers $X_\mu=1/(\mu-\lambda)$ have weighted mean zero and lie in $[-1/l,1/r]$. Averaging $(X_\mu+1/l)(1/r-X_\mu)\ge0$ gives
$$
 |v|^2=\sum_\mu |e_\mu|^2 X_\mu^2\le 1/(lr),\qquad
 \gamma\ge\sqrt5/12 .
 \tag{10a}
$$

The tensor squares of these twelve lines sum to $4I$. They resolve a symmetric matrix $T$ with coefficients
$$
 b_{i,\sigma}(T)=\tfrac12 T_{ii}-\tfrac1{12}\operatorname{tr}T+
 \tfrac3{10}\sum_{j<k}\sigma_j\sigma_k T_{jk}.
 \tag{10b}
$$
Indeed in each group of four signs the three sign products are orthogonal to constants and to each other. The sum of the four squares $e_{i,\sigma}\otimes e_{i,\sigma}$ in that group is $\tfrac23 I+2 e_i^{\rm ax}\otimes e_i^{\rm ax}$ for coordinate unit vector $e_i^{\rm ax}$. For a fixed off-diagonal position, the three groups contribute the factors $(4/6)(2+2+1)$ multiplying $3/10$.

### Positive squares and signed products

Let $S$ be a smooth symmetric tensor family of maximum absolute entry at most $R>0$, uniform in the external parameter. The coefficients $s_j=b_{i,\sigma}(4S)$ from (10b), indexed by the twelve lines, obey $|s_j|\le(89/15)R<6R$ by the triangle inequality, combining the diagonal terms first. Choose a nonnegative compactly supported smooth $\chi\le1$ equal to one near all supports. The amplitudes
$$
 d_j=\gamma_j^{-1}\sqrt{s_j+6R\chi^2}
$$
are smooth by strict positivity near the supports and the smooth expression proportional to $\chi$ elsewhere. The twelve kicks (10) now generate $c^3\mathcal D S$ since the added scalar tensor $24R\chi^2 I$ is annihilated by $\mathcal D$. The sum of the corresponding scalar pulses costs at most $(144/\sqrt5)\sqrt{12R}<224\sqrt R$ in sup norm.

For higher powers use a second type of launch. Given any unit $e$ choose a unit $n\perp e$. Put
$$
 S_{N,d}=-d(x)\sin(Nn\cdot x)(e\otimes n+n\otimes e).
$$
A launch $\mathcal D S_{N,d}$ has leading term $N d e\cos(N n\cdot x)$. The same proof as for (10), using $-\mathbb P_h D_h\cdot$ on the lifted tensor, gives the increment
$$
 \frac c4\mathcal D(d^2 e\otimes e).
 \tag{11}
$$
The amplitudes $d$ may now depend on $c$.

Suppose $m\ge2$, $l=\lfloor m/2\rfloor$, $r=m-l$. Resolve $S$ linearly in a fixed finite basis of tensor squares $e\otimes e$. For one coefficient $s$ use $A=\sqrt R\,\chi$ and $B=s/\sqrt R$, with $AB=s$. Complete $e$ to an orthonormal basis $e,e',e''$ and use three amplitudes
$$
 d_+=c^{4l-1}A+c^{4r-1}B,\qquad
 d_-=c^{4l-1}A-c^{4r-1}B
$$
with $d_+$ for $e$ and $d_-$ for both $e',e''$. The sum of the stresses in (11) is
$$
 \frac c4 d_-^2 I+c^{4m-1}s\, e\otimes e .
 \tag{12}
$$
This is the signed product identity of Paper V, (4.1), here with the indicated exponents. Summing realizes $c^{4m-1}\mathcal D S$. All input tensors needed for this power together have coefficient sup norm at most $C\sqrt R$ at each of the two indices $l,r$. This remains true if they coincide. A zero tensor needs no pulses.

### Adding limiting increments

For any **finite** list of these pulses one can choose all frequencies before the flow begins, with total observation time as short as desired and total error as small as desired in $H^k$. This uses the separated-frequency argument of Paper V, Corollary 3.2. For clarity, suppose the first pulses have already been arranged to work from the desired background plus the limiting increment of the last pulse. The corresponding regular segment tolerates sufficiently small $H^k$ perturbations of its launch, uniformly on the compact parameter family. Use (5) for the last pulse at a much higher frequency, retaining all the already chosen initial fields as its background. In time less than the remaining budget the launch enters this tolerance. Induct from one pulse, splitting the accuracy and time budgets at each step. Continuous dependence here follows from the integrable heat derivative bound in the $H^k$ algebra and compactness. The number or size of derivatives of a fixed amplitude can force very large frequencies. They do not enter the scalar sup norm bound.

## 5. A bound independent of the curve to be prepared

### Cost through the iterations

Consider a target
$$
 c\,\mathcal L f_0+\sum_{m\in I} c^{4m-1}\mathcal D S_m
 \tag{13}
$$
with $I$ a finite subset of the positive integers and all coefficient fields smooth families independent of $c$. Write $R=\sup_{b,m}\|S_m\|_\infty$, $R=0$ for an empty list. A single use of §4 prepares (13) to any accuracy in arbitrarily short positive diffusion time, starting from an expression of the same form with these changes.

* If $1\in I$, add a scalar to $f_0$ of sup norm at most $C\sqrt R$, using (10). Otherwise the scalar is unchanged.
* Each $m\ge2$ is replaced by $\lfloor m/2\rfloor,\lceil m/2\rceil$ as in (12). Collect like coefficients. Their new maximum sup norm is at most $C\sqrt R$ with an absolute constant. Indeed a child index $j$ can have only the parents $2j-1,2j,2j+1$. The number of pulses for any one parent is bounded absolutely, independently of degree. One can take $C=224$ in both rules. Indeed use the coordinate axes and the three normalized pair sums to resolve $S$ for (12). The coefficients are $S_{ii}-\sum_{j\ne i}S_{ij}$ and $2S_{ij}$, bounded by $3R$. Then $|A|+|B|\le4\sqrt R$. The matrix $e\otimes n+n\otimes e$ has operator norm one, and there are at most $3\cdot6\cdot3=54$ pulses contributing to any child.

The first existing scalar is retained as a background. The pulse frequencies can depend on the desired accuracy but never on $b,c$. The construction also covers the case of no pulses, using ordinary short-time continuity. Repeat until all that remains at launch is $c\mathcal L f$. At each repetition choose the new tolerance by regular-segment continuity for the composition already fixed, and take the added time below a geometrically decreasing share of the budget. The procedure stops after finitely many steps, since every index above one strictly decreases and one disappears. The only evolving field is the unforced velocity.

For later use suppose $f_0=0$, the initial list is contained in
$$
 \theta N\le m\le N,\qquad 0<\theta\le1,\qquad R\le 4^N.
 \tag{14}
$$
After $j$ replacements the maximum coefficient is at most $C^2 4^{N/2^j}$, taking $C\ge1$. Every remaining index lies between $\lfloor\theta N/2^j\rfloor$ and $\lceil N/2^j\rceil$ by repeated rounding. Scalar contributions are possible only when the lower endpoint is at most one, so $N/2^j<2/\theta$. Once the upper endpoint is one, the next step removes the last index. Thus at most $3+\lceil\log_2(1/\theta)\rceil$ steps can add to the scalar and each costs at most $C^2 4^{1/\theta}$. We have proved
$$
 \|f\|_\infty\le C(\theta)
 \tag{15}
$$
independently of the number of powers, the coefficient fields obeying (14), $k$ and the approximation accuracy.

### Putting a curve in the required powers

First approximate $v(c,b)$ in $H^k$ by $\mathcal D S(c,b)$ with a continuous smooth tensor family of common compact support. For completeness, truncate the Fourier transforms to $1/R<|\xi|<R$ and denote the resulting velocities by $v_R$. On this annulus take
$$
 \widehat S=\frac{i}{|\xi|^2}
     (\widehat v_R\otimes\xi+\xi\otimes\widehat v_R).
$$
Then $\mathcal D S=v_R$. For fixed $R$ the tensors depend continuously in every Sobolev space. Multiply by a smooth cutoff tending to one on growing balls, with convergence in $H^{k+1}$ uniform over the compact parameter family. Both approximations follow from strong convergence of uniformly bounded operators on compact sets. This is the stress inversion in Paper V, Lemma 4.2.

Set $x=c^4$, $\theta=a^4/2$. Extend
$$
 F(x,b)=c S(c,b),\qquad a^4\le x\le1,
$$
continuously to $[0,1]$ by setting it to zero below $\theta$ and interpolating linearly to $a^4$. Its Bernstein polynomials
$$
 \sum_{i=0}^N F(i/N,b){N\choose i}x^i(1-x)^{N-i}
 =\sum_{m=1}^N x^m S_m(b)
$$
approximate $F$ uniformly in $H^{k+1}$ over $x,b$, by uniform continuity and the binomial variance bound. No power with $m<\theta N$ occurs. The coefficient sup norms are at most $3^N\sup_{x,b}\|F\|_\infty$ by the absolute coefficient sums on the left. Taking $N$ sufficiently large absorbs this fixed family-dependent factor into $4^N$. Substitute $x=c^4$, divide by $c\ge a$ and apply $\mathcal D$. The resulting polynomial approximates the desired velocities arbitrarily well and has exactly (13)–(14). The absence of low powers, achieved before expanding the polynomial, is essential for (15).

We conclude that a signed scalar $f_b$ with common compact support and $\|f_b\|_\infty\le C(a^4/2)$ suffices for uniform approximation of the curve from $c\mathcal L f_b$ at any required accuracy and some arbitrarily early common diffusion time. No bound on its spatial derivatives or its support is implied.

### An explicit bound for one viscosity

If $a=1$ there is no need for polynomials in viscosity. We show that $P\ge90$ suffices. Starting with the compact smooth stress $S$ just constructed, resolve $4S$ in the six directions
$$
 e=(e_i^{\rm ax}\pm e_j^{\rm ax})/\sqrt2,\qquad i<j .
$$
These tensor squares sum to $2I$, and the coefficients are $2(S_{ii}+S_{jj}-S_{kk})\pm4S_{ij}$ for the remaining index $k$. As before add a common sufficiently large multiple of $\chi^2$ to make smooth square roots available. Use these roots as the amplitudes in (11), always choosing $n$ with the opposite sign in the same coordinate plane. Then
$$
 e\otimes n+n\otimes e
 =e_i^{\rm ax}\otimes e_i^{\rm ax}-e_j^{\rm ax}\otimes e_j^{\rm ax}.
$$
Consequently, however large the prescribed output, the next tensor to be prepared is **diagonal and trace-free**, of finite maximum entry.

For any such tensor with maximum absolute entry at most $R>0$, the six coefficients reduce to $-4 S_{kk}$. Add $(33/8)R\chi^2$ to each before taking square roots. Each new diagonal entry is a sum of four scalar pulses up to signs. For entry $i$ the two pairs involve the other two indices $j,k$. Its absolute value is bounded pointwise by
$$
 2\sqrt{(33/8)R-4S_{jj}}+2\sqrt{(33/8)R-4S_{kk}}
 \le 4\sqrt{(33/8)R+2S_{ii}}\le\sqrt{98R}.
$$
We used $0\le\chi\le1$, concavity of the square root and trace zero. Thus after finitely many iterations the input stress has maximum entry at most $100$.

Use (10) once now, with (10b) reducing to $2S_{ii}$ for $T=4S$. Add $(9/4)R\chi^2$ to those coefficients. At every point, by concavity and trace zero,
$$
 |f|\le\frac{48}{\sqrt5}\sum_{i=1}^3\sqrt{(9/4)R+2S_{ii}}
 \le\frac{216}{\sqrt5}\sqrt R\le\frac{2160}{\sqrt5}<90^2/8 .
$$
All steps are uniform in the external parameter and are composed in the order described after (13).

## 6. Restoring positivity, normalization and common observation time

We need a positive square in (8). Simply adding a constant to the scalar would destroy localization. A generic compact cutoff of a constant can also produce an appreciable velocity. Instead use an eigenaxis of $E$ as first coordinate. After subtracting its eigenvalue times $I$ we have
$$
 \|\mathcal L g\|_{H^k}\le \|\nabla_\perp g\|_{H^k}
$$
where only the two transverse derivatives occur. Indeed the remaining matrix has operator norm at most one and vanishes on the first axis.

For any fixed compact set choose $g$ positive Schwartz, at most one, equal to one on a neighborhood of the set and with arbitrarily small right side. Use $g=G(x_1)^2 H_R(x_\perp)^2$, with $G$ a fixed positive Schwartz cutoff equal to one on a sufficiently long interval. In the transverse plane use a smooth radial cutoff equal to one on a disk of radius $r_0\ge1$ and decreasing on a logarithmic scale. More precisely take $0\le\zeta\le1$ smooth, one up to $1/2$ and zero from $1$ onwards. With $r=|x_\perp|$ set
$$
 H_R=\zeta\big(\log(r/r_0)/\log R\big)
     +\big[1-\zeta\big(\log(r/r_0)/\log R\big)\big]e^{-r^2}
$$
for $R>2$, interpreted as one at the origin. A derivative of order $l\ge1$ of the first term is $O_l(r^{-l}/\log R)$ in its transition annulus. The modified Gaussian terms have exponentially small derivative norms there and beyond. Integrating the squared derivatives of $H_R^2$ in polar coordinates gives $\|\nabla_\perp H_R^2\|_{H^k}=O_k((\log R)^{-1/2})$. We can alternatively obtain a compactly supported plateau by omitting the Gaussian and taking $G$ compactly supported.

Take $K_0=P^2/4$ with $K_0/2>\sup_b\|f_b\|_\infty$ by the choice of $p_1(a)$. For $a<1$ we may use $p_1(a)=4\sqrt{C(a^4/2)}$ with the bound in (15). For $a=1$ the preceding single-viscosity estimate gives the strict inequality with $P\ge90$. Let $g'$ be a compact plateau supported on a slab in the first coordinate disjoint from all supports of $f_b$, equal to one near a common ball. Choose $g$ positive and equal to one near that ball and the supports of $f_b$. Set
$$
 \phi_b^2=\frac{g+g'}2+\frac{f_b}{K_0}.
 \tag{16}
$$
It lies in $(0,1]$ everywhere, equals one near the chosen ball and stays uniformly positive on the supports of $f_b$. The positive square root is Schwartz because outside a compact set it agrees with the product $G H_R/\sqrt2$. The family is continuous in every Sobolev norm. Choosing the transverse cutoffs sufficiently slow makes $K_0\mathcal L(\phi_b^2)$ arbitrarily close to $\mathcal L f_b$ in $H^k$. This choice is made **after** obtaining the tolerance on the launch for the signed-scalar construction, with $K_0$ already fixed independently of that tolerance.

Choose the observation time $t$ in (4) so small that trajectories starting sufficiently close to $v(c,b)$ stay within the required final error of $v(c,b)$ for diffusion time up to $t/a$. Compactness and ordinary local well-posedness give this uniform choice and tolerance. Use §5 to achieve less than half that tolerance at a common diffusion time $s_*<t/2$ from $c\mathcal L f_b$. Approximate this launch using (16) and then (8), with enough accuracy that the solutions after the additional time $s_*$ meet the tolerance, by compact-family continuity. For every sufficiently large $L$, $s_h+s_*<t\le t/c$. Continue for $t/c-s_h-s_*$ to obtain (4). This order of choices proves the claimed uniformity in $L$ and completes the unprojected version of Theorem 2.

## 7. Spin and consequences for singularity formation

### A thin shell of one sign

Define $\mathbb P_\pm$ at frequency $\xi\ne0$ by
$$
 \mathbb P_\pm(\xi)=\tfrac12\left(P_\xi\pm i\xi\times/|\xi|\right).
$$
For the positive-spin alternative first approximate (16)'s envelopes in as many Sobolev norms as needed by convolution with a nonnegative bandlimited Schwartz approximate identity. For example square the modulus of a Schwartz function with compactly supported smooth Fourier transform, normalize the integral and dilate. The resulting envelopes are strictly positive. Divide each by its maximum to restore the normalization, which preserves the approximation by uniform convergence. The frequency cutoff is finite and common to all parameters. Choose this approximation before taking $L$ large so that its error in the leading term of (8) stays within the allowed accuracy.

Now project the launch in (1) by $\mathbb P_+$. In Lemma 3 this means applying the same spin symbol at $m+h\xi$ to the lifted field. The leading modes at $|m|=1$ already have positive spin. The symbol changes by $O(h|\xi|)$ there, as in §4. It is bounded on the initial error and creates no mean. Thus (8) and (4) are unchanged. The physical Fourier support is as asserted, and with fixed choices
$$
 \|\widehat u_0\|_1=O(1),\qquad
 \|\widehat{\operatorname{curl}u_0-u_0}\|_1=O(L^{-1}).
$$
Indeed modulation and spatial dilation preserve the Fourier $L^1$ norm of each envelope contribution, and the curl symbol is bounded on the indicated support. The constants need not be small or independent of the desired curve.

For a nonzero solenoidal velocity define the signed helicity fraction
$$
 \mathcal H(u)=
 \frac{\int u\cdot\operatorname{curl}u}
      {\|u\|_{\dot H^{1/2}}^2}
 =\frac{\|\mathbb P_+u\|_{\dot H^{1/2}}^2
        -\|\mathbb P_-u\|_{\dot H^{1/2}}^2}
       {\|u\|_{\dot H^{1/2}}^2}.
$$
It is invariant under (3). In the projected version $\mathcal H(u_0)=1$ for all sufficiently large $L$ since the leading wave is nonzero and the projection preserves it to leading order. Choose a real nonzero smooth negative-spin target with Fourier support away from zero, for example by projecting a suitable real annular field. Take the target constant in $c$ and sufficiently small for global regularity, including all sufficiently close launches, by the argument of §3. Continuity away from zero gives, at the observation time, $\mathcal H<-1+\varepsilon$ for every viscosity in the interval. Thus globally smooth solutions can reverse the sign almost completely. The comparison is a fraction of the **remaining** homogeneous Sobolev norm. It does not say that the original magnitude of the helicity survives. By taking small target curves one can also select either near-extreme sign separately on finitely many disjoint compact sets of viscosities.

This is compatible with [Lerner and Vigneron, Theorem 19 and Remark 20](https://arxiv.org/pdf/2203.07950), which discuss a sign restriction persisting through evolution, and with [Biferale and Titi](https://arxiv.org/abs/1303.1215), who project the dynamics itself. [Lei, Lin and Zhou, Theorem 1.2 and Remark 1.3](https://arxiv.org/pdf/1505.00142) study particular thin-band fields with spatial cutoff and a perturbation condition. The statement here needs neither angular delocalization nor propagation of the launch spin.

### What is conditional?

Suppose there is a nonempty $H^3_\sigma$-open set of initial velocities at viscosity one whose solutions have a finite-time singularity. At any one prescribed viscosity and $P\ge p_1(1)$, select a smooth target in that open set. The coefficient-one evolution from the observed state in (3) starts at $cU$, where $c=1$ for a single viscosity. By (4) a **single fixed envelope** then gives finite-time singularities for every sufficiently large $L$. This holds also in the projected construction. Thus an affirmative answer to unrestricted global regularity under ABC localization with unequal squared coefficients would exclude an open singular set for the ordinary equation.

More generally prescribe on each of finitely many disjoint compact viscosity sets a nonempty open outcome in the coefficient-one equation, for example small-data global regularity or membership in a particular open singular basin. Choose one smooth velocity $v_j$ in each and use the value $v_j/c$ as target on its set. Interpolate continuously between the sets, for instance by a partition of unity on the interval. At $P\ge p_1(a)$ the same conclusion holds simultaneously for all prescribed sets. No long-time outcome is asserted on the intervening viscosities.

[Paper V, Theorem 1.5](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf) reports open singular basins in the indicated topology. We have not independently verified its profile construction and use the existence of an open basin only as an explicit hypothesis in these last implications. The approximation theorem, the positive regularity results and the helicity reversal do not require it. A single singular trajectory without a stability statement would not justify the same conclusion for an envelope fixed independently of $L$.

## 8. Checks and limits

Run `python3 check.py` with the standard library. The script first checks the limiting covariance in (8) by a separate calculation on a periodic test cell. Take
$$
 q=(1,2,-1),\quad p=(-2,1,1),\quad
 \phi(x)=1+\tfrac12\cos(q\cdot x)+\tfrac14\cos(p\cdot x)
$$
and the exact trigonometric launch $u_N=\operatorname{curl}_x[\phi(x) W(Nx)]$. This positive periodic test is for the algebra and uses no normalization of $\phi$. For each nonzero low output $j$ in the support of $\widehat{\phi^2}$, evaluate
$$
 -iP_j\sum_{l+h=j}
 \frac{\widehat u_N(l)\,[j\cdot\widehat u_N(h)]}
 {|l|^2+|h|^2-|j|^2}.
$$
This integrates the first nonlinear correction with both inputs evolved by heat and the output heat factor divided out. The denominators on the contributing pairs are positive. At $j=q$ the imaginary part of the second component should tend to zero for $(A,B,C)=(1,1,1)$ and $13/24$ for $(2,1,3)$. At $N=1280$ the values are about $0.000000153$ and $0.541667379$ respectively. All sums and error tests before display rounding use rational arithmetic. This checks the sign, the order of the three coefficients in the tensor and the factor $1/4$. It does not compute the full nonlinear solution. That limit needs (5).

The script also tests the twelve-line formula on all 64 extreme sign patterns of a symmetric matrix with entries bounded by one. The maximum absolute coefficient for $4S$ is $89/15$. It uses 153 rational root approximations including eigenvalue collisions, and checks 2,560 schedules for the power recursion. `formal/Abcflow.lean` verifies eight component lemmas for the frame sums, the signed product, the exponent split, the polarization estimate and the two final scalar cost bounds at one viscosity. The files do not formalize the analytic estimates or establish a singularity.

The construction concerns an unrestricted choice of smooth positive envelope. It can have a large extent in the transverse plane and rapid oscillations within it. The proof does not estimate the dilation required for a particular tolerance. Nor does it classify the fate of a prescribed nonsymmetric envelope when the effective amplitude is large. For a carrier $W(\lambda y)$ of positive frequency $\lambda$, ordinary Navier–Stokes scaling reduces (1) to the stated case with dilation $\lambda L$ and the same multiplier, since the derivative in the curl supplies the extra power of $\lambda$.
