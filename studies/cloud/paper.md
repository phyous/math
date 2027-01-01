## Abstract

We localize one sample of the Gaussian Beltrami field of Enciso, Peralta-Salas and Romaniega with a growing compact cutoff. Almost surely, at every sufficiently large real dilation $L$, every multiplier up to $c\sqrt{\log L}$ gives a global smooth solution of the ordinary unforced Navier–Stokes equation on $\mathbb R^3$. At the top of this range a critical heat norm grows like $\log L$. For each fixed positive multiplier, a positive density of regions with prescribed knotted or chaotic structure persists in both the instantaneous velocity and vorticity fields up to $(1-o(1))\log L$ in viscous time. This statement concerns integral curves at each fixed time.

We also calculate the threshold of a sufficient second-iterate test on the same launches. With the norm conventions specified below the threshold multiplier is asymptotic to a constant times $(\log L)^{-1/4}$. Thus even fixed positive multipliers eventually fail that test. The proof of regularity uses a local energy estimate with a loss linear in the peak amplitude in its exponent, and a bounded potential for the centered random stress. No singularity construction is assumed.

## 1. Which random flow?

Use the curl-one Gaussian field $W$ on $\mathbb R^3$ from [Enciso, Peralta-Salas and Romaniega, §3](https://arxiv.org/abs/2006.15033), abbreviated EPR. Its law is centered, real and stationary. With area measure on the unit sphere, its covariance is
$$
 \mathbb E[W(x)W(y)^{\mathsf T}]
 =\int_{S^2}e^{i(x-y)\cdot\xi}p(\xi)p(\xi)^*\,dS(\xi),
$$
where
$$
 p(\xi)=\frac{\sqrt{15/\pi}}8(1+i\sqrt7\,\xi_1)
 (\xi_1^2-1,\ \xi_1\xi_2-i\xi_3,\ \xi_1\xi_3+i\xi_2)^{\mathsf T}.
 \tag{1}
$$
The one-point covariance is the identity. The spectral weight is **not** rotation invariant. EPR, Propositions 3.2 and 3.4 and Corollary 3.5, give smoothness, the covariance and the normalization. In particular $\operatorname{curl} W=W$, $\operatorname{div}W=0$ and $\Delta W=-W$. The covariance entries are derivatives of $4\pi\sin |x-y|/|x-y|$ with constant coefficients, so decay as $O((1+|x-y|)^{-1})$.

Let $\phi$ be smooth, radial, between zero and one, one on the unit ball and zero outside the ball of radius two. For $L>1$ let
$$
 \ell=\log L,\qquad \Phi=\phi(\cdot/L),\qquad
 C_L=\operatorname{curl}(\Phi W),\qquad u(0)=M C_L .
 \tag{2}
$$
At viscosity one consider
$$
 \partial_t u=\Delta u-\mathbb P\operatorname{div}(u\otimes u),
 \qquad \operatorname{div} u=0,
$$
with $\mathbb P$ the Leray projection. For viscosity $\nu>0$ apply the formulas with $M/\nu$ and time $\nu t$ to the velocity divided by $\nu$. There is no forcing or noise in the equation after the sample is drawn.

**Theorem 1.** With probability one, for all sufficiently large real $L$, simultaneously for $0<M\le c\sqrt\ell$, the solution is global and smooth, with the finite-energy identity. Here $c>0$ is deterministic and the threshold in $L$ may depend on the sample. In the heat convention for the homogeneous Besov norm,
$$
 \sup_{t>0}\sqrt t\,\|e^{t\Delta} M C_L\|_\infty
       =(1+o(1)) M\sqrt{(3/e)\ell}.
 \tag{3}
$$
Use Euclidean length in the velocity norm. There are deterministic $C_0,C_1$ such that through $3\ell$,
$$
 \|u(t)-M e^{-t} C_L\|_{C^6(\mathbb R^3)}
 \le C_0 M L^{-1}\ell^6\exp(C_1 M\sqrt\ell).
 \tag{4}
$$

**Theorem 2.** Fix a knot type. For almost every sample and all sufficiently large $L$, there are at least $b L^3$ disjoint balls of a fixed radius inside $|x|<L$ on each of which **both** $u(t)$ and $\operatorname{curl}u(t)$ have a hyperbolic periodic orbit of this knot type at every time
$$
 0\le t\le \ell-C_1 M\sqrt\ell-8\log\ell . \tag{5}
$$
One may decrease $c$ so the time window is nonempty throughout Theorem 1's range. The same conclusion, with their own balls and constants, holds for horseshoes and for positive inner volume of invariant tori of each fixed embedded torus type. In the last case the volume per successful ball for each field is bounded below by a fixed positive number. The balls for a feature can be kept fixed throughout the time and multiplier ranges. The threshold for $L$ can depend on the feature. In particular the assertions can be imposed simultaneously for any given finite list.

The result concerns the topology of frozen vector fields. It does not track a material tube transported by the time-dependent velocity. No optimal lifetime for the structures is claimed.

[Ciampa and Lucà, Theorem 1](https://arxiv.org/abs/2311.01369) establish regularity for localizations of fixed bounded Beltrami fields in a finite $L^q$, $q>3$. They use the nonlinear smallness test of Chemin and Gallagher. Here a single sample has growing maxima and nonvanishing mean energy per unit volume. Theorem 3 below quantifies why the same smallness test misses this range. [Enciso, Lucà and Peralta-Salas, Theorems 1.1 and 1.4](https://arxiv.org/abs/1606.06176) construct changes in vortex topology on the torus. EPR show abundance of complex topology in the undamped random field. The new issue is simultaneous persistence in a growing, finite-energy region under full viscous evolution with diverging critical size.

## 2. Critical size and the nonlinear test

For exact constants we take angular Fourier frequencies. Let $S_j$ have a fixed smooth radial symbol $\chi(2^{-j}\xi)$ equal to one for $|\xi|\le1$ and zero for $|\xi|\ge2$. Write $\Delta_j=S_{j+1}-S_j$ and
$$
 B_q(f)=\left\|\left(2^{-j}\|\Delta_j f\|_\infty\right)_{j\in\mathbb Z}\right\|_{\ell^q}.
$$
These are homogeneous $\dot B^{-1}_{\infty,q}$ norms. For an input $f$ write $f_t=e^{t\Delta}f$ and set
$$
 \begin{aligned}
 F(t)&=\mathbb P[(f_t\cdot\nabla) f_t],\\
 E(F)&=\int_0^\infty B_1(F(t))\,dt+
 \sum_{j\in\mathbb Z}2^{-j}
 \left(\int_0^\infty t\|\Delta_j F(t)\|_\infty^2\,dt\right)^{1/2}.
 \end{aligned}
$$
The sufficient test of [Chemin and Gallagher, Theorem 1](https://arxiv.org/abs/math/0611044), also in [Ciampa and Lucà, (1.7), (2.1)–(2.3) and (2.17)–(2.18)](https://arxiv.org/abs/2311.01369) reads
$$
 E(F)\le (C_*)^{-1}\exp(-C_* B_2(f)^4) .                       \tag{6}
$$
The positive constant here is fixed for the norm conventions. The threshold calculation holds for **any** fixed $C_*>0$, whether or not that constant makes the test sufficient.

**Theorem 3.** Almost surely, for all sufficiently large $L$ and $f=M C_L$,
$$
 \begin{aligned}
 B_2(f)&=(1+o(1))\,2M\sqrt{6\ell},\\
 \frac{c' M^2}{L\ell}&\le E(F)\le\frac{C'M^2\ell^3}{L}.
 \end{aligned}                                                   \tag{7}
$$
The bounds are homogeneous in $M>0$. Section 9 sharpens the second line to $E(F)\asymp M^2\ell^{3/2}/L$. Consequently the largest multiplier passing (6) is
$$
       (1+o(1))(576 C_*\log L)^{-1/4}.                           \tag{8}
$$
Indeed the two sides are continuous and strictly monotone in opposite directions. At $M=a\ell^{-1/4}$ the logarithms divided by $\ell$ approach $-1$ and $-576C_*a^4$, respectively. The factor two in $B_2$ comes from the index of the unique active annulus on the unit sphere in this convention. Changing norms can change the coefficient in (8). The contrast of the two powers in (8) and Theorem 1 survives fixed equivalent norm choices.

## 3. Estimates on one sample

We give details to keep the assertions simultaneous in the continuous parameter $L$. Below $C$ can change from line to line. The notation $X\lesssim Y$ means $X\le CY$ with constants independent of $L,M$ and the eventual sample. All probabilistic assertions may be intersected on one event of probability one.

### Derivatives and extremes

For every fixed integer $m\ge0$,
$$
             \|W\|_{C^m(B_{10L})}\le C_m\sqrt\ell                 \tag{9}
$$
eventually almost surely. On a unit cube the $L^p$ norm in probability of the $C^m$ norm is at most $C_m\sqrt p$ for $p\ge6$, by $W^{m+1,6}$ embedding, Minkowski's inequality and Gaussian moments. Take $p$ proportional to $\log L$ and a large constant in (9), sum over cubes and use Borel–Cantelli at dyadic $L$. Enlargement to the next scale covers every real $L$.

In addition
$$
       \|\Phi W\|_\infty\sim\sqrt{6\ell}.                           \tag{10}
$$
At dyadic $n$, use a mesh of spacing $(\log n)^{-1}$ in the ball of radius $4n$. The norm of a Gaussian with covariance $I$ has tail at most $C(1+b)e^{-b^2/2}$ at threshold $b$. Taking $b=(1+\epsilon)\sqrt{6\log n}$ and union bounding over $O(n^3\log^3 n)$ sites gives a summable probability. Use (9) between points. For the lower bound use just $W_1$ in $B_n$ on a grid of spacing $\log^4 n$. At $b=(1-\epsilon)\sqrt{6\log n}$ the expectation of the number $Z$ of exceedances grows at least as a positive power of $n$ for $0<\epsilon<1$. The absolute pair correlations are $O(\log^{-4}n)$. The derivative of the joint upper tail in the correlation $r$ is the joint density at $(b,b)$, by differentiating the density and integrating its mixed derivative. For the indicated correlations this is $O(e^{-b^2})$. The univariate upper tail is at least $c e^{-b^2/2}/(1+b)$. Hence
$$
 \frac{\operatorname{Var} Z}{(\mathbb E Z)^2}
 \le \frac1{\mathbb E Z}+C\log^{-3}n .
$$
Chebyshev and Borel–Cantelli at dyadic scales prove the lower bound. Use $n\le L\le2n$, the plateau in $B_n$, and countably many $\epsilon\downarrow0$. This also proves (10) for $C_L$ by $C_L=\Phi W+\nabla\Phi\times W$.

### Centering the stress on all scales

The stationary symmetric tensor
$$
 G=W\otimes W-\tfrac12|W|^2I+\tfrac12 I
$$
has mean zero by (1), and $\operatorname{div}G=0$ by the Beltrami equation. In particular
$$
 \mathbb P\operatorname{div}(\Phi^2 W\otimes W)
             =\mathbb P(G\nabla\Phi^2).                             \tag{11}
$$
For every sufficiently large dyadic $n$ let $Q$ be the cube $[-4n,4n)^3$. On every dyadic subcube $Q'$ of side $a\ge1$,
$$
            \left|\frac1{|Q'|}\int_{Q'}G\right|\lesssim(\log n)/a .            \tag{12}
$$
Indeed for each component of $G$ its covariance at displacement $h$ is $O((1+|h|)^{-2})$ by the Gaussian fourth moment formula. Integration over two copies of the cube bounds the variance of its average by $C a^{-2}$. A centered Gaussian quadratic form $Z$ has $\|Z\|_{L^p}\le Cp\|Z\|_{L^2}$ for $p\ge2$. To see this diagonalize to $\sum \lambda_i(g_i^2-1)$ with independent standard Gaussian $g_i$. For $|t|\max|\lambda_i|\le1/4$ the log moment generating function is at most $Ct^2\sum\lambda_i^2$. Take $|t|=1/(4\sqrt{\sum\lambda_i^2})$ for a nonzero form, use both signs and integrate the exponential tail. Riemann sums converge in $L^2$ by covariance continuity and pass the estimate by Fatou. Thus the probability that any of the $O(n^3)$ averages violates (12) with a sufficiently large fixed constant is summable over dyadic $n$.

On $Q$ there is consequently an array $V$ with
$$
 G_{ij}=\partial_b V_{ijb}+(G_Q)_{ij},\qquad
 \|V\|_\infty\lesssim(\log n)^2,\qquad |G_Q|\lesssim(\log n)/n .   \tag{13}
$$
Here $G_Q$ is the mean, $b$ is summed and the derivatives are distributional. To construct $V$, telescope the successive piecewise constant averages down to unit side, including the difference between the field and its unit averages. Each component of a difference has zero mean on its parent and sup norm $O((\log n)/a)$ for parent side $a$, using (9) at the last scale. For a scalar $h$ of mean zero on a cube, write $A_j$ for averaging over coordinate $j$. Split
$$
 h=(h-A_1h)+(A_1h-A_2 A_1h)+(A_2 A_1h-A_3 A_2 A_1h).
$$
The successive integrals of the three summands in their respective coordinates from the lower face vanish at both end faces. They give a vector whose divergence is $h$, of sup norm at most $C a\|h\|_\infty$, with zero normal trace. Extensions by zero add no surface terms. Summing the $O(\log n)$ levels proves (13).

Take $n\le L<2n$. Since $\Phi$ is supported inside $Q$, (13) and the product rule give a compactly supported decomposition
$$
 G\nabla\Phi^2=\operatorname{div} H+g,\qquad
 \|H\|_\infty\lesssim\ell^2/L,\qquad
 \|g\|_\infty\lesssim\ell^2/L^2,\qquad \|g\|_3\lesssim\ell^2/L . \tag{14}
$$
Indeed $H_{ib}=V_{ijb}\partial_j\Phi^2$ and the term with a second derivative of $\Phi^2$ goes into $g$. The same bounds, with the same $g$ and a changed $H$, hold for $\mathbb P\operatorname{div}(C_L\otimes C_L)=\mathbb P(\operatorname{div}H+g)$ because the missing tensor terms each have at least one cutoff derivative. This argument uses one-point isotropy only where the mean tensor disappears under projection. Discarding the mean without that property would leave a term of order one in $L^3$.

## 4. Stability during the decay of the large wave

We prove (4). In this section let
$$
 A=M e^{-t} C_L,\quad v=u-A,\quad D_L=\operatorname{curl}C_L-C_L,
 \qquad h=M\sqrt\ell .
$$
All derivatives of $A$ through order 12 are bounded by $C h e^{-t}$ by (9). Directly,
$$
 \begin{aligned}
 D_L&=(\nabla^2\Phi)W-W\Delta\Phi-(\nabla\Phi\cdot\nabla)W,\\
 (1+\Delta) C_L
   &=\operatorname{curl}\big((\Delta\Phi)W+2\partial_j\Phi\,\partial_jW\big).
 \end{aligned}                                                    \tag{15}
$$
Here $\nabla^2\Phi$ is the Hessian and $j$ is summed. Removing the gradient in the self-advection of $A$, the equation for $v$ is
$$
 \begin{aligned}
 (\partial_t-\Delta)v+(A+v)\cdot\nabla v+v\cdot\nabla A+\nabla p
    &=\mathbb P f,\\
 f&=M e^{-t}(1+\Delta) C_L+M^2e^{-2t} C_L\times D_L .
 \end{aligned}                                                    \tag{16}
$$
The pressure $p$ is the double Riesz transform of the tensor
$B=A\otimes v+v\otimes A+v\otimes v$ with the sign chosen to cancel divergence. The forcing $f$ is supported in $B_{2L}$ with $C^8$ norm at most $C(h+h^2)e^{-t}/L$. We need to avoid a quadratic loss in the exponent from the size of the large drift.

### Local estimates with a growing radius

Put $R=\sqrt\ell$ and assume $R\ge2$. For a smooth cutoff $\zeta$ equal to one on the unit ball and supported on the ball of radius two let $\zeta_z(x)=\zeta((x-z)/R)$. Write
$$
 X(t)^2=\sup_{z\in\mathbb R^3} E_z(t),\qquad
 E_z(t)=\sum_{|\alpha|\le8}\int\zeta_z^2|\partial^\alpha v|^2 .
$$
At any regular time the $H^8$ norm on $B_{8R}(z)$ is at most $CX$ by a finite covering independent of $R$. Unit-ball Sobolev embedding gives $\|v\|_{C^6}\le CX$. The product rule therefore gives
$$
 \|B\|_{H^8(B_{8R}(z))}
       \le C(h e^{-t}+X)X=:J .
$$
For each term with two factors from $v$ at least one factor has at most four derivatives. All constants here and in the following local estimates are independent of $R$.

Use a smooth cutoff on $B_{8R}(z)$ equal to one on $B_{4R}(z)$ to split the pressure source. The corresponding near pressure has global $H^8$ norm at most $CJ$ by the $L^2$ multiplier bound. For the far pressure and $0\le j\le8$ one has
$$
      \|\nabla^{j+1}p_{\rm far}\|_{L^2(B_{2R}(z))}\le C_j R^{-1-j} J .
$$
Indeed the differentiated kernel has size $O_j(d^{-4-j})$ at distance $d$. A shell of radius comparable to $d\ge4R$ about $z$ is covered by $O((d/R)^3)$ balls, each contributing at most $C R^{3/2}J$ to the $L^1$ norm of the source. Sum dyadic distances and multiply by $C R^{3/2}$ for the output volume. Taking a gradient on the far kernel is essential for summability.

For the known forcing, at every center
$$
 \|\mathbb P f\|_{H^8(B_{2R}(z))}
   \le C R^{3/2}(1+\ell)(h+h^2)L^{-1}e^{-t}=:F_0 e^{-t}.
$$
Apply the same near estimate to each derivative of $f$. For the far part apply the undifferentiated projection kernel to each derivative. The $d^{-3}$ integral costs $O(1+\log L)$ for centers within $4L$ of the origin. For more distant centers the support volume and the distance bound give a constant.

Test the differentiated equation by $\zeta_z^2\partial^\alpha v$. Diffusion leaves a cost at most $C R^{-2}X^2$ after absorption. The undifferentiated transport integrates onto the cutoff by solenoidality, costing $C R^{-1}(h e^{-t}+X) X^2$. In the commutators at least one derivative hits the advecting field. When both factors come from $v$, neither then needs more than eight derivatives and one needs at most four. With $v\cdot\nabla A$ included these contributions are at most $C(h e^{-t}+X)X^2$. For near pressure integrate the outer gradient onto the cutoff since each differentiated $v$ is solenoidal. The cost is at most $C R^{-1}J X$. For the far pressure use the gradient estimate directly. Finally bound the forcing by $C e^{-t}(X^2+F_0^2)$. As $v(0)=0$, integrate first and then take the supremum to obtain
$$
 X(t)^2\le C F_0^2+
 C\int_0^t \big[R^{-2}+(1+h)e^{-s}+X(s)\big]X(s)^2\,ds.             \tag{17}
$$
This avoids differentiating a moving maximizing center. On compact subintervals of smooth existence $X$ is continuous by global Sobolev continuity.

Bootstrap $X\le L^{-1/2}$ through $3\ell$. Gronwall gives $X\le C F_0\exp(C_1 h)$ because $3\ell/R^2=3$ and $\ell L^{-1/2}=o(1)$. Choose $c\le1$ with $C_1 c<1/4$. Then $h\le c\ell$, and the resulting bound strictly improves the bootstrap for large $L$. The bound on the speed prevents loss of smoothness on this finite interval, for example by the velocity continuation criterion. Equivalently, on a bounded time interval the mild equation and the product bound $\|u\otimes u\|_{H^8}\le C\|u\|_\infty\|u\|_{H^8}$ close the estimate by subdivision with the integrable heat kernel derivative. This proves (4), allowing the stated slack in the logarithms.

## 5. Passing to a small global solution

Use the $BMO^{-1}$ norm given by the supremum over balls of radii $r$ of
$$
 \left(r^{-3}\int_0^{r^2}\int_{B_r}|e^{s\Delta}w|^2\,dx\,ds\right)^{1/2}.
$$
We use two bounds,
$$
 \|\mathbb P\operatorname{div} D\|_{BMO^{-1}}\lesssim\|D\|_\infty,
 \qquad
 \|\mathbb P b\|_{BMO^{-1}}\lesssim\|b\|_3 .
$$
For the first, split at twice the ball radius. Plancherel and integration in heat time bound the squared near contribution before normalization by $C r^3\|D\|_\infty^2$. The far contribution has pointwise size at most $Cr^{-1}\|D\|_\infty$, using the bound $C(\sqrt s+|x|)^{-4}$ on the kernel of $e^{s\Delta}\mathbb P\operatorname{div}$. This follows by integrating third heat kernel derivatives in time from $s$ to infinity for the projection term. The second bound follows by the $L^3$ multiplier bound, heat contraction and spatial Hölder. Both estimates are unchanged if an additional heat evolution of any nonnegative duration is applied first, by contraction on the inputs.

At $T=3\ell$ use the mild equation. The linear part $M e^{T\Delta} C_L$ has $BMO^{-1}$ norm at most $C h(e^{-T}+1/L)$. Indeed write it as curl of the heat evolution of $M\Phi W$. Its potential differs from $M e^{-T}\Phi W$ in sup norm by at most $C h/L$ by integrating the exponentially decaying error in (15) before taking the curl. For the term from $A\otimes A$ use (14), obtaining a cost at most $C M^2\ell^2/L$. The remaining terms together cost at most
$$
 C\int_0^T(h e^{-s}+X(s))X(s)\,ds
       \le C(h L^{-1/2}+T L^{-1}).
$$
All three estimates tend to zero uniformly in the multiplier range.

The [Koch–Tataru small-data theorem](https://doi.org/10.1006/aima.2000.1937) therefore gives a global mild evolution from $u(T)$. The smooth solution lies in the small uniqueness class on sufficiently short intervals from the restart, since the norm there is bounded by a constant times the square root of duration times the speed bound. Away from the restart the small global solution has bounded speed on each compact time interval, and the preceding continuation argument applies. Finite-energy smoothness gives the energy identity. This proves the regularity part of Theorem 1.

## 6. A common set of successful regions

From (4) and (5), on $B_L$ the velocity and the vorticity, each divided by $M e^{-t}$, differ from $W$ in $C^4$ by at most $C\ell^{-2}$. This uses the plateau, $\operatorname{curl}W=W$ and one spare derivative in (4).

EPR, Propositions 4.1–4.2, give a model curl-one field with a hyperbolic orbit of the chosen knot type and a neighborhood on a fixed ball on which that property persists. Propositions 5.1–5.2 give a corresponding model and open neighborhood for a horseshoe. For invariant tori use Propositions 4.6–4.7 and Corollary 4.8, with a fixed positive lower bound on inner volume under $C^4$ divergence-free perturbations. In each case choose a ball of radius $r_0$ in physical space and a $C^4$ tolerance $2\epsilon_0$ about the model on it. By EPR, Proposition 3.8, $W$ has positive probability of lying within $\epsilon_0$ of the model there.

By the translation ergodic theorem of EPR, Proposition 3.7, the set of such centers in $B_{L/2}$ has volume at least $c' L^3$ eventually almost surely. A maximal packing by disjoint balls with these centers has at least $c'L^3/|B_{2r_0}|$ members since doubling their radii covers all eligible centers. For $L$ sufficiently large these balls lie inside the plateau. The deterministic error is smaller than $\epsilon_0$ for the whole time and multiplier range. Both normalized fields are divergence-free and positive scalar multiplication preserves the integral curves and invariant sets. This proves Theorem 2.

## 7. Heat evolution and amplitude

We prove (3) and the first part of (7). Write $C=C_L$, $D=D_L$ for the two fields in (15), using subscripts $t$ on them in this section and the next to mean heat evolution. The following estimates also control the late-time contribution to the nonlinear test. For $Z=C,D$ put $\alpha=0,1$ respectively. For any fixed integer $m\ge0$,
$$
   \|(1+\Delta)^m Z\|_{L^p}
      \lesssim_m \sqrt\ell\, L^{3/p-m-\alpha},
             \qquad 1\le p\le\infty.                              \tag{18}
$$
Indeed on each product of a cutoff derivative and a derivative of $W$, one application costs at least one additional cutoff derivative since $(1+\Delta)W=0$. Use (9) and the support volume.

Split by a smooth low multiplier supported on $|\xi|\le3/4$ and equal to one for $|\xi|\le1/2$. On this low part division by $(1-|\xi|^2)^m$ with cutoff has a bounded $L^1$ kernel. Taking $m=10$ in (18) makes even the $L^1$ norm small. On the complementary part the heat semigroup has operator norm $O(e^{-ct})$ on each $L^p$. For $t\le1$ use contraction and the low cutoff. For $t\ge1$ the inverse transform has the indicated $L^1$ bound by the frequency gap and integration by parts through four derivatives. Duhamel with residual $e^{-t}(1+\Delta)Z$ on this part, and the $L^1$ heat estimate on the low part at $t\ge1$, give
$$
 \|Z_t-e^{-t}Z\|_p\lesssim \sqrt\ell\,L^{3/p-\alpha-1}
        (1+t)^{-\frac32(1-1/p)},\qquad p=2,\infty.                 \tag{19}
$$
Equation (3) follows by (10), since $\sup_t \sqrt t\, e^{-t}=1/\sqrt{2e}$.

For (7), apply these same multiplier facts to $\Delta_j C$. For the low portion use
$\|\Delta_j C_{\rm low}\|_\infty\lesssim 2^{3j}\|C_{\rm low}\|_1$
on the indices meeting its support. For large positive $j$ the annular multiplier can be divided by $1-|\xi|^2$ at $L^1$ kernel cost $O(2^{-2j})$ by rescaling. For the finitely many remaining annuli, on a compact neighborhood of the unit sphere the symbol of $\Delta_j$ minus $\mathbf 1_{\{j=-1\}}$ vanishes on the sphere. Division by $1-|\xi|^2$ is smooth there. More explicitly, to estimate $\Delta_{-1}C-C$, first subtract a compactly supported multiplier equal to one near that sphere. The omitted high-frequency tail of $C$ costs $O(\sqrt\ell/L)$ by the summable large-$j$ estimate and the bounded-frequency terms away from the sphere cost the same by division. Thus
$$
 \|\Delta_{-1} C-C\|_\infty+
 \sum_{j\ne-1}2^{-j}\|\Delta_j C\|_\infty=O(\sqrt\ell/L).
$$
This proves the claimed factor two.

## 8. Why the second-iterate test has a different threshold

By homogeneity take $M=1$. Write $F(0)=\mathbb P\operatorname{div}(C\otimes C)$. The alternate formula
$$
             F(t)=-\mathbb P(C_t\times D_t)
$$
follows from the identity for advection in terms of curl, including at $t=0$. We first prove $B_1(F(0))\lesssim\ell^3/L$. At frequency $\kappa=2^j$ an annular projection followed by $\mathbb P$ costs a constant from $L^\infty$ to itself and $C\kappa^3$ from $L^1$ to $L^\infty$. A derivative costs another $C\kappa$. These are smooth annular multiplier estimates. Use the following three ranges.

* For $\kappa\ge1$, (15) and (9) bound $\|C\times D\|_\infty$ by $C'\ell/L$. Sum with weight $\kappa^{-1}$.
* For $1/L\le\kappa<1$ use (14), including the cutoff terms, at cost $O(\ell^2/L)$ per index after weighting. There are $O(\ell)$ indices.
* For $\kappa<1/L$ use the same representation with $L^1$ norms from multiplying the sup bounds by $O(L^3)$. The weighted cost per index is at most $C'\ell^2(\kappa^3 L^2+\kappa^2 L)$, summing to $O(\ell^2/L)$.

Thus the part $e^{-2t}F(0)$ has the required $E$ bound. For the rest let
$$
              J_t=C_t\times D_t-e^{-2t} C\times D.
$$
Equation (19) bounds $\|J_t\|_\infty\lesssim\ell L^{-2}(1+t)^{-3/2}$ and $\|J_t\|_1\lesssim\ell L(1+t)^{-3/2}$, using $L^2$ for both factors in the latter. Apply the sup bound above frequency $1/L$ and the integral bound below. The resulting weighted geometric sums are $O(\ell/L)$ times the common time factor. This factor has finite integral and finite $L^2(t\,dt)$ norm, so both terms in $E$ are controlled.

### A local lower bound that survives projection

We give a test that works for every radial direction. Let
$$
 w=(\sin x_3+\cos x_2,\ \sin x_1+\cos x_3,\ \sin x_2+\cos x_1).
$$
It is a curl-one field. For a constant unit vector $b$ set $T_b(w)=w\times(b\cdot\nabla)w$. Then
$$
 \operatorname{curl}T_b(w)(0)=2(b_2,b_3,b_1).                     \tag{20}
$$
Indeed the two divergence-free fields give
$\operatorname{curl}T_b(w)=((b\cdot\nabla)w\cdot\nabla)w-(w\cdot\nabla)(b\cdot\nabla)w$.
At zero $w=(1,1,1)$ and the two terms are $(b_2,b_3,b_1)$ and its negative. With a nonnegative smooth mollifier $\psi$ of integral one supported on a sufficiently small ball, use the test
$$
             \Psi_b=\operatorname{curl}\big(\psi(x)\,(b_2,b_3,b_1)\big)
$$
where the product inside the curl means the scalar function $\psi(x)$ times the constant vector $(b_2,b_3,b_1)$. The pairing of $T_b(w)$ against $\Psi_b$ exceeds one uniformly in $b$, by integration by parts. It stays above $1/2$ if $w$ is replaced by a field sufficiently close in $C^1$ on the ball.

By the same support and ergodicity argument as in §6, such translated samples occur eventually for every $L$ in the annulus $aL<|x|<a'L$ where $1<a<a'<2$ and $|\phi\nabla\phi|\ge c'>0$ at the corresponding unit-scale points. Such an interval exists by radiality and the cutoff conditions. Subtract the two ball averages times their volumes to obtain a positive density in the annulus. At a successful center $x_0$ take $b$ in the direction of $\phi\nabla\phi$ at $x_0/L$. In the translated ball (15) gives
$$
 C\times D=-L^{-1}|(\phi\nabla\phi)(x_0/L)|\, T_b(W)+O(L^{-2}).
$$
The local approximation bounds $W,\nabla W$ there by a constant. The translated test eliminates the pressure, so the absolute pairing of $F(0)$ is at least $c''/L$. The time derivative of $C_t\times D_t$ has sup norm at most $C'\ell/L$ by heat contraction and the $C^2$ bounds in (15). Thus the absolute pairing stays above half its initial lower bound for $0\le t\le c'''/\ell$.

For any of these test fields the absolute pairing is bounded by $C' B_1(F(t))$ uniformly in the center and $b$. Indeed a smooth slightly larger annular multiplier applied to the test has $L^1$ norm bounded by $C'\min(1,2^{-2j})\le C'2^{-j}$, using two derivatives at positive $j$. Insert it against each block and sum. There is no polynomial ambiguity since $F(t)$ is in $L^2$. This proves the lower bound in (7) and finishes Theorem 3.

## 9. The sharp logarithmic power in the nonlinear test

We prove the stronger estimate
$$
             E(F)\asymp M^2\ell^{3/2}/L .                          \tag{21}
$$
This removes the gap between the bounds used for (8). It explains why estimating the test by one local interaction can be misleading. There are order $\ell$ useful annuli, each contributing order $\sqrt\ell/L$ at multiplier one. The maxima need not be in the same place. By the estimate for $J_t$ in §8 it suffices to prove
$B_1(F(0))\asymp\ell^{3/2}/L$ at $M=1$. Indeed the term $e^{-2t}F(0)$ has $E$ norm exactly $3B_1(F(0))/4$.

### The size of a filtered quadratic field

Write $Y=W\otimes W-I$, so $G=Y-(\operatorname{tr}Y)I/2$. For a fixed compactly supported smooth scalar $b$ and a fixed smooth annular multiplier $D_\kappa$ with symbol $m(\xi/\kappa)$, consider
$$
       D_\kappa[b(\cdot/L)Y_{uv}](x),\qquad \kappa=2^j .
$$
Here $u,v$ on $Y$ denote component indices. We use real-preserving multipliers. Uniformly for $n\le L\le2n$ at every sufficiently large dyadic $n$, almost surely the sup norm is at most
$$
 C A(\lambda\sqrt{\log n}+\lambda^2\log n),
 \quad n^{-2}\le\kappa\le1,\quad
 \lambda=\max(\kappa,1/n),\quad A=\min(1,(\kappa n)^3).              \tag{22}
$$
Only finitely many choices of masks and multipliers will be used.

For details, represent $W_i(x)$ by the Gaussian linear functional of
$e^{ix\cdot\xi}p_i(\xi)$ on the real Hilbert space of Hermitian functions on the sphere with area measure. This gives exactly (1). A centered product of two linear functionals corresponds to the symmetric tensor product of their representing vectors. Equivalently the tensor is the kernel of a self-adjoint operator, with one argument reflected when writing its integral kernel using complex conjugation. In an orthonormal basis its evaluation is the quadratic form $\sum B_{ij}(g_i g_j-\delta_{ij})$ with independent standard normal coordinates. For a Hilbert–Schmidt kernel this converges in mean square, with variance $2\|B\|_{\rm HS}^2$. One may first use finite-rank projections and then take limits by this identity.

The kernel of the displayed variable in symmetric tensor coordinates has absolute value at most
$$
             C_m A(1+|\xi+\eta|/\lambda)^{-m}                       \tag{23}
$$
for any fixed integer $m$. In fact it involves the Fourier transform of the function of $y$ given by $\kappa^3 K(\kappa(x-y)) b(y/L)$, evaluated up to sign at $\xi+\eta$, where $K$ is Schwartz. Its $L^1$ norm is at most $C A$. Derivatives of order $m$ cost at most $C_m A\lambda^m$ in $L^1$ by the product rule using either the kernel integral or the mask volume. The $p$ factors are bounded. On the sphere a cap of chordal radius $\lambda$ has area $\pi\lambda^2$. Hence (23) gives Hilbert–Schmidt norm at most $C A\lambda$ and operator norm at most $C A\lambda^2$ by the absolute row and column integral bounds. The moment generating argument for (12), now optimizing the parameter up to the inverse operator norm, gives a two-sided tail at most $2e^{-u}$ at
$C A(\lambda\sqrt u+\lambda^2 u)$ for $u\ge1$.

On $|x|\le n^4$ and $n\le L\le2n$ use a mesh of spacing $n^{-12}$ in all four parameters. There are polynomially many sites and $O(\log n)$ indices. Choose $u$ a sufficiently large multiple of $\log n$ and sum the failure probabilities. Interpolation costs $O(n^{-12}\log n)$ by (9) and the $L^1$ kernel bounds for one spatial derivative or one derivative of the mask in $L$. This is below the smallest right side. Outside this ball the Schwartz decay and (9) give $O(n^{-10})$ by taking enough powers, since $\kappa\ge n^{-2}$. This proves (22).

### Summing the upper estimates

Put $d=\nabla\phi$, $b=\nabla(\phi^2)$ and write subscripts $L$ on these two functions for evaluation at $x/L$. Define
$$
 \begin{aligned}
 B&=\Phi\big(W\otimes(d_L\times W)+(d_L\times W)\otimes W\big),\\
 D'&=(d_L\times W)\otimes(d_L\times W).
 \end{aligned}
$$
Both are tensors, with $B$ a linear combination of entries of $Y$ times fixed rescaled masks because the sum of a skew matrix and its transpose is zero. Then
$$
 LF(0)=\mathbb P\left[G b_L+\operatorname{div}B+
                         L^{-1}\operatorname{div}D'\right].          \tag{24}
$$
For $1/n\le\kappa\le1$ the first term in (24) costs $O(\sqrt\ell+\kappa\ell)$ per weighted annulus by (22), summing to $O(\ell^{3/2})$. Below $1/n$ down to $n^{-2}$ it costs $O((\kappa n)^2(\sqrt\ell+\ell/n))$. The second term has the extra factor $\kappa$ so costs $O(\ell)$ in total. The last costs $O(\ell^2/L)$ in these two ranges by the sup bound. Below $n^{-2}$ the crude mask volume estimate gives $O(\kappa^2 n^3\ell)$ per weighted annulus for (24). Above one use the first estimate of §8 for $F(0)$. These prove the upper half of (21).

### Why projection leaves enough variance

For small $\kappa$ define the stationary scalar
$$
 Z_\kappa(x)=\kappa^{-1} e_1^{\mathsf T}
       \Delta_j\mathbb P(G e_1)(x),\qquad 2^j=\kappa,
$$
where $e_1$ is the first coordinate unit vector. The kernel estimates in (23) hold for the unmasked annulus with $A=1,\lambda=\kappa$ before dividing by $\kappa$. Thus $Z_\kappa$ has bounded variance and its quadratic operator has norm $O(\kappa)$. Its standard deviation $s_\kappa$ is bounded **below** by a fixed positive constant as well.

Indeed the tensor coefficient of $G$ at two directions $\xi,\eta$ before filtering is
$$
 \tfrac12\left(p(\xi)p(\eta)^{\mathsf T}+p(\eta)p(\xi)^{\mathsf T}
                         -(p(\xi)\cdot p(\eta)) I\right)
$$
with bilinear dot product. At $\eta=-\xi$ this is
$-|p(\xi)|^2\xi\xi^{\mathsf T}/2$, by (1) or by the real part of the positive curl projection. On $1/3\le\xi_1\le2/3$ the contraction with $e_1$ on both sides is bounded away from zero. Projection on the left at frequency $\xi+\eta$ changes the limiting tensor by $O(|\xi+\eta|)$ since
$\xi\cdot(\xi+\eta)=|\xi+\eta|^2/2$. The cutoff difference $\chi(\cdot/2)-\chi$ has modulus bounded below near radius two. Hence for each such $\xi$ a ring of $\eta$ of area at least $c\kappa^2$ gives a uniformly nonzero coefficient before the factor $\kappa^{-1}$. Integrating its squared modulus proves the lower bound.

The absolute correlation at two points a distance $d_0\ge 1/\kappa$ apart is at most $C(\kappa d_0)^{-2}$. Indeed convolve the covariance bound $C/(1+|x|)^2$ for the entries of $G$ with both Schwartz kernels and divide by $\kappa^2$. After rescaling this reduces to the convolution of $|x|^{-2}$ with a rapidly decaying function, bounded by $C(1+|x|)^{-2}$ by splitting at half the distance.

### High values on every intermediate scale

Use one or two variables $X_i=Z_\kappa(x_i)/s_\kappa$ at any locations, and let $N$ be an independent centered Gaussian vector with the same covariance. For smooth bounded $\varphi$ with bounded first and second derivatives,
$$
       |\mathbb E\varphi(X)-\mathbb E\varphi(N)|
          \le C\kappa\sup|\nabla^2\varphi| .                       \tag{25}
$$
Here is a proof. For finite Gaussian coordinates $g$ and symmetric quadratic matrices $B_i$ as above, Gaussian integration by parts gives
$$
 \mathbb E[X_i H(X)]
  =2\sum_j\mathbb E[(g^{\mathsf T}B_i B_j g)\,\partial_j H(X)].
$$
The mean of twice the quadratic factor is the covariance entry $2\operatorname{tr}(B_iB_j)$. Its standard deviation is $O(\|B_i\|_{\rm op}\|B_j\|_{\rm HS})=O(\kappa)$ by symmetrizing. Differentiate the expectation of $\varphi(\sqrt r X+\sqrt{1-r}N)$ in $0<r<1$. Applying this identity to the first derivative in the $X$ term and ordinary Gaussian integration by parts to the $N$ term cancels the covariances. The remaining terms are bounded by the right side in (25), uniformly in $r$. Integrate and pass from finite-rank approximations by mean-square convergence and convergence of the covariances.

Choose $1<a<a'<2$ so $|b|$ is bounded away from zero on that radial interval. Take $n=\rho^m$ for integer $m$ and fixed $1<\rho<a'/a$. On the segment $x=x_1 e_1$, $a\rho n<x_1<a'n$, take points spaced by $n^{3/5}$. Their number is comparable to $n^{2/5}$. For **every** $n\le L\le\rho n$, $b_L(x)$ on this segment is a multiple of $e_1$ of magnitude bounded below.

Take every dyadic $\kappa$ in $[n^{-1/5},n^{-1/10}]$. Let $q_n$ be a translate of a fixed smooth function between zero and one, zero below $\sqrt{\log n}/10$ and one above $\sqrt{\log n}/10+1$. Its expectation $p_n$ under a standard Gaussian is at least $n^{-1/50}$ eventually by the univariate tail bound. By (25) the mean of $q_n(X_i)$ is $p_n+O(n^{-1/10})$. For distinct grid sites the expectation of the product is $p_n^2+O(n^{-1/10})$. Indeed the correlation is $O(n^{-4/5})$, and changing it to zero in the Gaussian product costs at most a constant times this by differentiating in the correlation and integrating by parts. Both tests have uniformly bounded second derivatives. Chebyshev applied to the sum of the $q_n(X_i)$ shows the probability that there are no positive summands is
$$
 O\big((n^{-2/5}+n^{-1/10})/p_n^2\big)=O(n^{-3/50}) .
$$
There are $O(\log n)$ annuli. Summation along $n=\rho^m$ gives a successful site for every one of these annuli eventually almost surely.

At such a site freeze $b_L$ at the value there in the first term of (24). After applying the weighted block $\kappa^{-1}\Delta_j\mathbb P$, the cost of freezing is $O(\ell/(\kappa^2 n))=o(1)$ by the Lipschitz bound on $b_L$ and the first absolute moment of the convolution kernel. For the tail of the convolution (9) gives the almost sure global bound $|G(y)|\le C(W)\log(2+|y|)$, sufficient since the kernel is Schwartz. The second term in (24) contributes at most $C(\kappa\sqrt\ell+\kappa^2\ell)=o(1)$ by (22), using a dyadic enclosing scale for $L$. The third contributes $O(\ell/L)$. Thus every such annulus contributes at least $c\sqrt\ell$ to $B_1(LF(0))$ by the first component at its successful site. There are at least $c'\ell$ of them. This finishes (21).

## 10. An exact calibration of the random stress

The inverse-length root mean square used in (12) has a measurable counterpart with Gaussian windows. Let $Z_R$ be the average of $|W|^2-3=-2\operatorname{tr}G$ against the centered Gaussian probability density of covariance $R^2 I$. With $P_4(t)=(35t^4-30t^2+3)/8$,
$$
 \operatorname{Var}Z_R=
 \int_{-1}^1\!\big(9+P_4(t)\big)
     \left(\frac{1+t}{2}\right)^2 e^{-2R^2(1-t)}\,dt ,
 \qquad R^2\operatorname{Var}Z_R\longrightarrow 5.                 \tag{26}
$$
For the proof normalize sphere area to probability and write the spectral matrix as $s(\xi_1)\Pi_\xi$. Here $s(\xi_1)=4\pi|p(\xi)|^2=3(1-P_4(\xi_1))$ and $\Pi_\xi=(I-\xi\xi^{\mathsf T}+i\xi\times)/2$ is the positive curl projection of rank one. Therefore
$\operatorname{tr}(\Pi_\xi\Pi_\eta)=(1+\xi\cdot\eta)^2/4$
by direct multiplication. Wick's identity gives twice the squared Frobenius norm of the covariance for the covariance of the centered squared speeds. Integrating the resulting spectral double integral against the two Gaussian windows contributes $e^{-R^2|\xi-\eta|^2}$. For independent uniform directions, $t=\xi\cdot\eta$ has density $1/2$ on $[-1,1]$. Conditional on $t$ the average of $s(\xi_1)s(\eta_1)$ is $9+P_4(t)$ by the degree-four spherical harmonic addition formula. Equivalently, integrate $s(x)s(tx+\sqrt{(1-x^2)(1-t^2)}\cos\theta)$ with $x$ uniform on $[-1,1]$ and $\theta$ uniform on $[0,2\pi]$. This proves (26). At $R=0$ the variance is six, and the substitution $y=2R^2(1-t)$ gives the limit by dominated convergence.

There is a finite-radius error bound as well. Put $y=1-t$ in the angular factor, and set the resulting function $f(y)$ to zero beyond two. For $y\ge0$,
$$
 10-20y\le f(y)\le10,\qquad
  5-5/R^2\le R^2\operatorname{Var} Z_R\le5\quad (R>0).
$$
Indeed $0\le1-P_4(t)=(1-t^2)(5+35t^2)/8\le10y$ on the interval, and $1-(1-y/2)^2\le y$. Integrate the two bounds against the exponential on the whole positive half-line. The coefficient five in the error is asymptotically attained since $f'(0)=-20$, by the same substitution as in (26) applied to the difference.

This calibration concerns the scalar trace before taking the divergence and applying pressure projection. It gives no lower bound for the resulting solenoidal velocity. In particular (20) serves a different purpose.

## 11. Scope and reproduction

The estimates require a fixed cutoff shape and the scale-one ensemble (1). They give an almost sure eventual result, without a numerical dilation threshold for a given realization. Equation (8) concerns one sufficient test. It says nothing about the largest globally regular multiplier. The one-point covariance, decay and local support each enter a different step. In particular a finite sum of random waves can fail the covariance averaging used in (12). The sharp order (21) does not identify a limiting constant for the nonlinear test.

Run `python3 check.py` to compute the one-point covariance from (1) using rational sphere moments. It also verifies the conditional angular average at 17 rational inner products, more than the polynomial degree, and reconstructs the polynomial after $y=1-t$ by finite differences. A high-precision exponential-moment recurrence and separate numerical integration agree on 15 radii from zero to 1,024. For instance at $R=8$ the product $R\sqrt{\operatorname{Var}Z_R}$ is about $2.219$, compared with its limit $\sqrt5$.

Run `python3 challenge.py` for the independent exact test of (20). It differentiates advection for the affine perturbation of a constant envelope in three coordinate directions and computes the nonzero curl modes. This checks 108 ordered mode pairs including transverse projection, with a common lower bound for small radial mollifiers. Seven algebraic proofs in `formal/Cloud.lean` include the spin overlap, spectral moments, angular factor and finite-radius bound on its integrand. None of these finite calculations proves the random-field estimates or the Navier–Stokes evolution.
