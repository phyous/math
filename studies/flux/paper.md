## Abstract

Can a signed third moment of velocity differences rule out an impending Navier–Stokes singularity? Cancellations make the question quite different from a bound on absolute increments. For unforced flow in three dimensions we obtain a test from **one separation**. It uses the longitudinal third moment integrated over a finite history, all space and all directions, together with a second-order correction from the start of the record. No stationarity, isotropy, small viscosity or energy equality is assumed.

In the dimensionless units below, a reading below $1/5$ guarantees smoothness for the next diffusion time. Each separated singular time already in the record costs at least $34$. These constants are sufficient bounds. A first singularity requires the signed third moment to be negative with magnitude at least of order separation squared. For a Type I event in $L^4$ this power is exact. We also determine the absolute moment exponents, including a logarithmic borderline.

For a flow approaching a profile that repeats up to rotation on shrinking scales, the leading coefficient is periodic in log separation. Its entire curve determines a limiting radial spectrum with a loss of precisely nine halves of a derivative in the linear inverse. This application uses the tracking behavior reported in OpenAI's Navier–Stokes Paper V as a hypothesis. The continuation and counting tests are independent of that construction.

## 1. The observable and the test

[Newton, Gibbon and Sreenivasan, §§11–12](https://arxiv.org/abs/2612.09131v2) contrast local and averaged measurements and ask whether proposed singular scaling laws could be identified in simulations of turbulence. We ask which features survive one particular averaging procedure. The question is especially pointed for a signed structure function. [Drivas, pp. 3–5 and Hypothesis 2](https://arxiv.org/abs/2111.03493) discusses how sign cancellation obstructs regularity arguments based on the four-fifths law. We study one deterministic flow, at **fixed** positive viscosity, measuring right up to or close to a possible event.

Let $u$ be a Leray–Hopf solution on $\mathbb R^3$ of
$$
 \partial_t u+u\cdot\nabla u+\nabla p=\nu\Delta u,\qquad
 \nabla\cdot u=0,\qquad \nu>0.
$$
Use its weakly continuous $L^2$ representative. It suffices to take a global weak solution, including any continuation of an observed strong flow. A time is regular if on an open interval containing it the solution is strong, locally in $C_t H^1_x\cap L^2_t H^2_x$, hence smooth in the interior. Other positive times are singular. We count times, irrespective of the number of sites.

Write $\delta_h v(x)=v(x+h)-v(x)$, let $\langle\cdot\rangle_n$ denote normalized area average over unit vectors in three dimensions, and set
$$
 D(v,r)=\big\langle\|\delta_{rn}v\|_2^2\big\rangle_n .
$$
For a record $[a,b]$ take any good starting time $a$ for the energy inequality, including zero for an ordinary Leray–Hopf launch. Let
$$
 \begin{split}
 L_{a,b}(r)&=\int_a^b\left\langle\int_{\mathbb R^3}
       (\delta_{rn}u(t,x)\cdot n)^3\,dx\right\rangle_n dt,\\
 C_a(r)&=\frac{3}{2\nu^2 r}\int_0^1 y^2(1-y^2)D(u(a),ry)\,dy,\\
 P_{a,b}(r)&=-\frac{L_{a,b}(r)}{\nu^2 r^2}+C_a(r).
 \end{split}                                                        \tag{1}
$$
The sign convention matters. The cube uses the velocity at the forward point minus that at the original point. We integrate over volume and time without dividing by either. If $u(a)\in H^1$, the initial term can be bounded from a single number,
$$
 0\le C_a(r)\le \frac{r}{35\nu^2}\|\nabla u(a)\|_2^2.             \tag{2}
$$
Indeed the squared directional increment is bounded in space integral by $(ry)^2\|\partial_n u(a)\|_2^2$ and the direction average of the last squared norm is $\|\nabla u(a)\|_2^2/3$.

**Theorem 1.** Put $d=r^2/\nu$. For every $r>0$ the reading $P_{a,b}(r)$ is nonnegative. For $b-a\ge d$ the following hold.

* If $P_{a,b}(r)<1/5$, the entire interval $[b,b+d]$ is regular.
* If $N$ singular times in $[a+d,b]$ have consecutive spacings at least $d$, then $P_{a,b}(r)\ge34 N$.

Thus one can also use the upper estimate (2) to certify safety. The large constants separating the two tests reflect how much of the history leading to a possible singularity has already been observed. Their dependence on timing is given in §4.

For the next consequences assume $u(a)\in H^1$ and the forward energy inequality from $a$. Such starting times have full measure. The singular times considered here lie in $(a,b]$, allowing the final time itself. We do not assume forward energy inequalities starting at those singular times. A regular record through $b$ gives $L_{a,b}(r)=O(r^3)$ by integrating the cube of the gradient norm in $L^3$ in time. This is finite by interpolation on a strong interval. If there is even one singular time in $(a,b]$, then
$$
 \liminf_{r\downarrow0}\frac{-L_{a,b}(r)}{\nu^2 r^2}\ge34 .        \tag{3}
$$
An infinite set of such times forces divergence of this quotient. More generally a bound $|L_{a,b}(r)|\lesssim r^{1+\alpha}$ for $0\le\alpha\le1$ implies upper box dimension at most $(1-\alpha)/2$ for the singular times on the record. Indeed an initial strong interval exists, and a maximal $d$-separated subset covers the remaining singular times by intervals of radius $d$. At $\alpha=1$ there are only finitely many. The continuation claim at a single measured scale is sufficient only. A large reading by itself does not predict a singularity.

## 2. A positive identity for the signed measurement

We give the balance including possible loss of weak energy. Define the nonnegative deficit in squared-norm units
$$
 \mathcal A=\|u(a)\|_2^2-\|u(b)\|_2^2
              -2\nu\int_a^b\|\nabla u\|_2^2\,dt .
$$
Then
$$
 P_{a,b}(r)=\frac{3}{2\nu^2 r}\int_0^1 y^2(1-y^2)
 \left[D(u(b),ry)+2\mathcal A+
       2\nu\int_a^b D(\nabla u(t),ry)\,dt\right]dy .                \tag{4}
$$
This is a deterministic Kármán–Howarth balance. We derive it to fix the angular projection, endpoint convention and factors of three.

Use
$$
 F(h)=\int_a^b\int_{\mathbb R^3}\delta_h u\,|\delta_h u|^2\,dxdt,
 \qquad M(r)=\langle n\cdot F(rn)\rangle_n .
$$
The integrated two-point equation in the displacement variable is
$$
 -\nabla_h\cdot F(h)=\|\delta_h u(b)\|_2^2-\|\delta_h u(a)\|_2^2
       +2\mathcal A+2\nu\int_a^b\|\delta_h\nabla u\|_2^2\,dt.      \tag{5}
$$
In fact for the correlation $\int u(x)\cdot u(x+h)\,dx$ the integrated nonlinear contribution is $\nabla_h\cdot F/2$. Expand the cube, use incompressibility and integrate by parts in $x$. Pressure drops out. The viscous contribution is $-2\nu$ times the integrated correlation of the gradients. Substituting the increments and the deficit gives (5).

For weak solutions this computation holds against smooth compactly supported tests in $h$. For instance convolve the equation in space with a smooth approximate identity and form the integrated correlation of the smoothed fields. They are absolutely continuous in time in $L^2$ on this fixed record at each positive smoothing length, by the projected equation and $u\otimes u\in L^\infty_t L^1_x$. Move the nonlinear derivative onto the test. The smoothed product and smoothed velocity converge in spacetime $L^{3/2}$ and $L^3$ respectively, by the energy bounds and interpolation. The gradient terms converge in $L^2$ in both variables before pairing. At each endpoint spatial smoothing converges strongly at the specified $L^2$ value. This procedure never differentiates the unsmoothed total energy. Both $F$ and the right side of (5) are continuous in $h$.

For completeness the exact relation between the two third moments is
$$
             L_{a,b}(r)=\frac3{r^4}\int_0^r s^3 M(s)\,ds .          \tag{6}
$$
Take the isotropic average of the tensor $\int_a^b\int u_i(x)u_j(x)u_k(x+h)\,dxdt$ by transforming all indices and the spatial argument together under the full orthogonal group. This is an integration device and makes no assumption on the solution. At $h=rn$ the averaged tensor has form
$$
    A n_i n_j n_k+B\delta_{ij}n_k+C(\delta_{ik}n_j+\delta_{jk}n_i)
$$
by invariance under the stabilizer of $n$ and symmetry in $i,j$. Its divergence in the last index vanishes. Taking the trace in $i,j$ gives a bounded radial divergence-free vector, necessarily zero, so $A+3B+2C=0$. The transverse diagonal component of the divergence gives $r B'+2B+2C=0$. Both statements hold distributionally away from zero. Expanding the increment cube gives twice the sum over the three choices of the shifted index, by oddness of the averaged tensor. Hence $L=6(A+B+2C)=-12B$ and $M=L+4(B+2C)=L+(rL)'/3$. Integration using boundedness at zero proves (6). Radial integration of (5), then (6), gives (4).

### The frequency weight

Use the unitary Fourier transform with angular frequency $\xi$. Let $E_t$ be the pushforward of $|\widehat u(t,\xi)|^2d\xi$ by $k=|\xi|$. Define a positive finite measure on $[0,\infty]$ by
$$
 d\mu(k)=dE_b(k)+2\nu k^2\int_a^b dE_t(k)\,dt+\mathcal A\,\delta_\infty .
$$
Then
$$
 \begin{split}
 \nu^2 r P_{a,b}(r)&=\int m(rk)\,d\mu(k),\\
 m(q)&=3\int_0^1 y^2(1-y^2)(1-\operatorname{sinc}(qy))\,dy
      =\frac34\int_0^1(1-x^2)^2(1-\cos(qx))\,dx ,
 \end{split}                                                        \tag{7}
$$
where $\operatorname{sinc}(q)=\sin(q)/q$, $\operatorname{sinc}(0)=1$ and $m(\infty)=2/5$. This follows from (4) by Plancherel and integration of the cosine over directions. In particular $-L_{a,b}(r)/r$ tends to $2\mathcal A/5$ as $r\downarrow0$, for arbitrary $L^2$ initial value. The test in Theorem 1 also works when this limit vanishes.

We use the following elementary bound, retaining constants,
$$
       2m(q)\ge k_0\min(q^2,16),\qquad k_0=0.0369.                 \tag{8}
$$
For $0<q\le4$ bound $1-\cos(qx)$ below by its polynomial ending with the negative eighth-order term. This gives
$$
 \frac{2m(q)}{q^2}\ge
 \frac6{105}\left(1-\frac{q^2}{36}
       +\frac{q^4}{2376}-\frac{q^6}{247104}\right).
$$
The bracket is decreasing through $q=4$ and the right side there exceeds $k_0$. For $q\ge4$ direct integration gives
$$
 \frac{m(q)}3=\frac2{15}-
      \frac{(6-2q^2)\sin q-6q\cos q}{q^5}.
$$
The magnitude of the fraction is at most $2\sqrt{q^4+3q^2+9}/q^5\le\sqrt{313}/512$. This gives (8) also in this range.

## 3. How long can a flow with a small weighted spectrum continue?

Rescale a record by $x=r y$, $t=a+r^2 \tau/\nu$, $v(\tau,y)=(r/\nu)u(t,x)$. Equation (1) for the reading becomes exactly its unit-viscosity, unit-length version for $v$. For §§3–4 call this solution $u$ again, with $r=\nu=1$. By (7)–(8), on the rescaled record
$$
 P_{a,b}(1)\ge k_0 \int_a^b E(u(t))\,dt,\qquad
 E(v)=\int_{\mathbb R^3}|\xi|^2\min(|\xi|^2,16)
                                  |\widehat v(\xi)|^2 d\xi .       \tag{9}
$$
Here $a,b$ also denote the rescaled endpoints. This bound allows very large energy in low frequencies. A lifespan estimate based simply on total enstrophy would lose this feature.

### A split made just once

At a good time with $H^1$ data $v$, split the datum into frequencies $|\xi|\le4$ and the rest. Evolve the low part as a full unforced solution $V$, and write the full evolving velocity as $V+w$. The split is made only at the starting time. Define
$$
 \begin{split}
 X=\|\nabla^2 V\|_2^2,\quad Y=\|\nabla w\|_2^2,\qquad
 B=\|\nabla^3 V\|_2,\quad D=\|\nabla^2 w\|_2,\\
 E=X+16Y,\qquad Z=B^2+16D^2 .
 \end{split}
$$
All tensors use Euclidean norms over ordered indices. At launch $E=E(v)$ from (9). Later it need not be the same Fourier expression. We claim that while both flows are strong,
$$
 \frac12 E'+Z
     \le A E^{5/4} Z^{1/4}+B_0 E^{3/4} Z^{3/4},
       \qquad A=\frac7{16},\qquad B_0=0.00882 .                   \tag{10}
$$
The distinction between the cost of low and high frequencies will matter for short delays.

Here are the inequalities used in the proof. Write $S(f)=(\nabla f+\nabla f^\top)/2$ for the strain. For solenoidal $V$ we have
$$
 \|S(V)\|_{L^\infty(\mathrm{op})}
      \le C X^{1/4}B^{1/2},\qquad C=\frac1{\sqrt{15\pi}} .         \tag{11}
$$
Indeed for each unit vector $n$ the multiplier in $\partial_n(V\cdot n)$ pairs $\widehat V$ with $i(\xi\cdot n)\mathbb P_\xi n$, where $\mathbb P_\xi$ projects orthogonally off $\xi$. Use Cauchy–Schwarz with weight $|\xi|^4(\lambda^2+|\xi|^2)$ in Fourier inversion. The average of $\cos^2\theta\sin^2\theta$ over directions is $2/15$. The bound squared is therefore $(\lambda^2 X+B^2)/(30\pi\lambda)$, minimized at $\lambda=B/\sqrt X$. The zero cases are immediate.

We also use
$$
 \|f\|_6\le S_0\|\nabla f\|_2,\qquad
 \|f\|_3\le G\|f\|_2^{1/2}\|\nabla f\|_2^{1/2},
 \quad
 S_0=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},\qquad
 G^3=\frac{3\sqrt3}{16\sqrt\pi}.                                   \tag{12}
$$
The first is the sharp Sobolev inequality, for instance [Miller, (4.46)](https://arxiv.org/abs/1710.05569). For the second use [Beckner's sharp Hausdorff–Young inequality](https://doi.org/10.2307/1970980), giving the factor $\sqrt3/(2\sqrt{2\pi})$ from $L^{3/2}$ on the Fourier side to $L^3$. Hölder bounds the Fourier norm by
$$
 (\lambda^2\|f\|_2^2+\|\nabla f\|_2^2)^{1/2}
 \left(\int_{\mathbb R^3}(\lambda^2+|\xi|^2)^{-3}\,d\xi\right)^{1/6}
 =(\lambda^2\|f\|_2^2+\|\nabla f\|_2^2)^{1/2}
                  \left(\frac{\pi^2}{4\lambda^3}\right)^{1/6}.
$$
Choose $\lambda=\|\nabla f\|_2/\|f\|_2$. Both inequalities apply to tensors by taking their scalar length.

Twice differentiating the equation for $V$ gives
$$
 \frac12 X'+B^2\le3\|S(V)\|_{L^\infty(\mathrm{op})}X .
$$
In fact undifferentiated transport integrates to zero. Each of the other three terms pairs the velocity gradient with a positive semidefinite contraction of two copies of the Hessian. For example the term with one derivative on each factor contracts $\partial_i V_k$ against $\sum_{j,l}\partial_{ij}V_l\,\partial_{kj}V_l$. Thus only strain enters. Differentiating the difference equation once gives
$$
 \frac12 Y'+D^2\le 2\|S(V)\|_{L^\infty(\mathrm{op})}Y
       + S_0 G X^{1/2}Y^{3/4}D^{1/2}
       +\frac{G^3}{3\sqrt3} Y^{3/4}D^{3/2}.                       \tag{13}
$$
The two first-derivative cross terms are estimated as above. The term with two derivatives on $V$ costs $\|w\|_6 X^{1/2}\|\nabla w\|_3$. For self-interaction of $w$, the integrated strain identity [Miller, (1.18)](https://arxiv.org/abs/1710.05569) bounds the magnitude by $4\int|\det S(w)|$. To see the algebra, write $\nabla w=S+O$ with $O$ antisymmetric. The cubic entering the differentiated energy, up to sign, integrates to $\int\operatorname{tr}(S^3-S O^2)$. Since $\operatorname{tr}(\nabla w)=0$, the integral of $\operatorname{tr}((\nabla w)^3)$ is three times the integral of the Jacobian determinant, hence zero by integration by parts. This eliminates $\int\operatorname{tr}(SO^2)$ and gives $4\int\det S$. The determinant bound $|\det S|\le |S|^3/(3\sqrt6)$ follows by maximizing over three trace-free eigenvalues of fixed squared sum, with two equal at an extremum. Plancherel gives $\|S(w)\|_2^2=Y/2$ and $\|\nabla S(w)\|_2^2=D^2/2$. Equation (12) now gives the last term of (13).

To combine the first two costs set $y=16Y/E$ and use Hölder on $B^{1/2},(4D)^{1/2}$. The coefficient of $E^{5/4} Z^{1/4}$ is at most
$$
 \left(
 [C(3-y)(1-y)^{1/4}]^{4/3}
 +[S_0G(1-y)^{1/2}y^{3/4}]^{4/3}
 \right)^{3/4}.
$$
We have $3C\le A$, $S_0G\le1/4$. After division by $A^{4/3}$ inside the parentheses the first term is at most $(1-y/3)^2$ by concavity of the cube root. The second is at most $5y/9$ since $(4/7)^{4/3}<5/9$. Their sum is at most one for $0\le y\le1$. Finally the high-frequency coefficient is at most $G^3/(12\sqrt3)=1/(64\sqrt\pi)<B_0$. This proves (10).

These estimates apply first on smooth subintervals and then from the launch by continuity of the strong norms. Bounded $E$ suffices for continuation of both solutions. Their separate $L^2$ bounds and interpolation give a bounded $H^1$ norm for each. We use the classical local existence, continuation and weak–strong uniqueness theory, as reviewed in [Ożański and Pooley, §§3–4](https://arxiv.org/abs/1708.09787), in particular Corollary 3.11 and the comparison argument of Lemma 4.9. The comparison starts only at times satisfying the forward energy inequality. Such times with $H^1$ data have full measure. On their interval of strong existence the given weak solution must agree by the energy comparison, also when a different continuation has been chosen later.

## 4. Integrating the necessary cost of a singularity

Define
$$
 M(e)=\max_{z\ge0}\big[-2z^4+2A e^{5/4}z+2B_0 e^{3/4}z^3\big],
        \qquad e>0.
$$
Equation (10) implies $E'\le M(E)$ by taking $z=Z^{1/4}$. Thus the available forward lifetime at a good launch is at least $\int_{E(v)}^\infty de/M(e)$, with infinite lifetime at zero. The following parametrization allows direct use of this estimate.

For $x>0$ put
$$
 \begin{split}
 e(x)&=\frac{16 A}{B_0^3}\frac{x^3}{(1+3x)^2},\\
 h(x)&=\frac{B_0^2}{A^2}
       \left(\frac{1}{4x^2}+\frac{1}{3x}-\frac19\log(1+3/x)\right),\\
 j(x)&=\frac{24 k_0}{A B_0}
       \left(\frac1{32}\log\frac{x+3}{x+1/3}+\frac1{12(1+3x)}\right).
 \end{split}                                                        \tag{14}
$$
At the maximum set $x=B_0 z^2/(A\sqrt e)$. The critical point satisfies $4z^3=A e^{5/4}(1+3x)$, equivalent to $e=e(x)$. Since $e(x)$ increases from zero to infinity there is only one positive critical point and it is the maximum. Direct differentiation gives
$$
 -h'(x)=\frac{e'(x)}{M(e(x))}
   =\frac{3 B_0^2}{2A^2}\frac{1+x}{x^3(x+3)},\qquad
 j'(x)=k_0 e(x) h'(x).
$$
Both $h,j$ vanish at infinity. Thus $h(x)$ is the lower lifespan at cost $e(x)$, and
$$
 J(v)=j(h^{-1}(v))=k_0\int_0^v e(h^{-1}(\tau))\,d\tau,\qquad J(0)=0 .
$$
This is increasing and concave.

If $s$ is singular, the launch at almost every $t<s$ must have $E(u(t))\ge e(h^{-1}(s-t))$. Otherwise comparison would give regularity on an open interval containing $s$. This argument starts the split anew at each $t$. By (9) any measured interval $[s-v-w,s-v]$ with $v\ge0$, $w>0$ therefore costs at least
$$
                           J(v+w)-J(v)                             \tag{15}
$$
from the dissipation term alone. Such contributions add over disjoint interiors. In physical units $v,w$ measure time divided by $d$.

For a singular time in $[b,b+d]$ use the last diffusion time in the record. Its cost is at least $J(2)-J(1)$ by concavity. For each singular time in $[a+d,b]$ use the diffusion time immediately preceding it, costing at least $J(1)$. The numerical inequalities needed here are
$$
 J(1)>34,\qquad J(2)-J(1)>1/5.
$$
For example $h(0.0102)<1<h(0.0101)$ and $h(0.0072)<2$. We have $j(0.0102)>34$ and $j(0.0072)-j(0.0101)>0.21$. These loose bounds follow by summing the series for $\log q=2\operatorname{arctanh}((q-1)/(q+1))$ after extracting powers of two. The exact rational check below supplies error bounds. This proves Theorem 1.

## 5. Sharp powers for Type I events

Consider a strong flow starting from smooth $H^3$ data at $a$ with finite first singular time $T$. In this section take unit viscosity by changing velocity and time units. Assume the Type I bound
$$
 \|u(t)\|_4\le C (T-t)^{-1/8},\qquad a<t<T.                       \tag{16}
$$
Define $A_p(r)$ like $L_{a,T}(r)$ but with the absolute $p$th power of the longitudinal increment. Denote by $U_p(r)$ the same statistic using the full vector length. No time beyond $T$ is included.

**Theorem 2.** Under (16), for $2\le p<5$,
$$
 A_p(r)\asymp U_p(r)\asymp
 \begin{cases}
      r^p,&2\le p<5/2,\\
      r^{5/2}\log(1/r),&p=5/2,\\
      r^{5-p},&5/2<p<5 .
 \end{cases}                                                       \tag{17}
$$
For $p\ge5$ both integrals are infinite at each fixed $r>0$. For all sufficiently small $r$ the signed third moments satisfy
$$
  -L_{a,T}(r)\asymp -M(r)\asymp A_3(r)\asymp U_3(r)\asymp r^2,       \tag{18}
$$
where $M$ is the mixed increment of §2 on the same record. The comparison constants can depend on the flow.

These statements concern a single Type I event. In particular the signed and absolute third moments have comparable size **without** assuming alignment of increments. This is the fixed-flow small-scale version of the alignment inequalities discussed in [Drivas, (10)–(11)](https://arxiv.org/abs/2111.03493). No uniformity as $\nu\to0$ or across a turbulent ensemble is asserted.

### Bounds on each time slice

Write $\eta=\sqrt{T-t}$. The rescaled fields $v_t(y)=\eta u(t,\eta y)$ have uniformly bounded $L^4$ and $W^{2,\infty}$ norms and $\|v_t\|_\infty\ge c>0$ near $T$. The lower bound is the elementary Leray rate, as in [Ożański and Pooley, Corollary 3.12](https://arxiv.org/abs/1708.09787). The upper bounds follow by regularization on intervals of length comparable to $\eta^2$ using (16). We detail the estimates needed here, including an $L^2$ estimate that is not an immediate consequence of the $L^4$ scaling.

In rescaled units a uniformly bounded $L^4$ launch gives a uniform short time of mild evolution. The convolution from a product in $L^2$ to $L^4$ costs $C t^{-7/8}$ for $e^{t\Delta}\mathbb P\operatorname{div}$, by Plancherel and the heat estimate. Thus the contraction constant on a bounded ball is $O(t^{1/8})$. With $j$ derivatives use the norm $\sup_{0<t<\tau} t^{j/2}\|\nabla^j u(t)\|_4$ together with the lower orders. Before $t/2$ put the derivatives on the heat operator, costing an additional $O(t^{-j/2})$. After $t/2$ put them on the product, with the same cost by the Leibniz rule. For any fixed finite number of derivatives this gives the same contraction after shortening $\tau$, and the same Lipschitz bound for differences. Sobolev embedding gives the stated $W^{2,\infty}$ estimate. Restarting at $t-c\eta^2$ with small fixed $c$ proves in particular
$$
   \|\nabla u(t)\|_4\lesssim\eta^{-5/4},
       \qquad \|\nabla u(t)\|_\infty\lesssim\eta^{-2}.
$$

For the $L^2$ derivative use the mild equation from $a$. In the nonlinear term put both derivatives on the kernel when $t-s\ge\eta^2$ and one on $u\otimes u$ otherwise. Up to a bounded initial term the resulting estimate is
$$
 \begin{split}
 \|\nabla u(t)\|_2
 &\lesssim 1+\int_{\eta^2}^{T-a} z^{-1}(\eta^2+z)^{-1/4}\,dz
       +\int_0^{\eta^2} z^{-1/2}\eta^{-3/2}\,dz\\
 &\lesssim\eta^{-1/2}.
 \end{split}
$$
Interpolation now gives $\|\nabla u(t)\|_p\lesssim \eta^{3/p-2}$ for $p\ge2$. The estimates can be used over the rest of the record by increasing the constants.

For $\eta\ge r$, the $p$th power of the vector increment has space integral at most $C r^p\eta^{3-2p}$. For $\eta<r$ and $2\le p\le4$, interpolate the $L^2$ bound $Cr\eta^{-1/2}$ for the increment with the $L^4$ bound $C\eta^{-1/4}$. This gives a space integral at most $C r^{4-p}\eta^{-1}$. For $4\le p<5$ interpolate the velocity bounds in $L^4,L^\infty$, giving $C\eta^{3-p}$. Integrating against $2\eta\,d\eta$ proves all upper bounds in (17).

### Why no shape can remove the leading order

We claim that for all these $v_t$ near $T$ and all $d'>0$,
$$
 \left\langle\int |(v_t(y+d'n)-v_t(y))\cdot n|^p\,dy\right\rangle_n
        \ge c_p \min(1,d')^p,\qquad p\ge2 .                         \tag{19}
$$
Suppose a sequence violates every such lower bound, with fixed $p$. Translate each field to put a value bounded away from zero at the origin. By compactness on bounded sets take a $C^1_{\rm loc}$ limit $v$, still in $L^4$ and nonzero there. Pass to a limit of $d'$ in $[0,\infty]$.

If $d'\to0$, dividing the increment by $d'$ gives $n\cdot\nabla v\,n=0$ for every direction and position. Thus the symmetric gradient vanishes. Differentiating and permuting the indices shows that all second derivatives vanish distributionally. An affine field in $L^4$ is zero. For a finite positive limiting distance $l$, the function $n\cdot v$ is invariant under translation by $ln$ for every $n$, again impossible in $L^4$ unless $v=0$. If $d'\to\infty$, the shifted fields tend to zero in $L^4(dy\,dn)$ on every fixed ball in $y$. Indeed each spatial point belongs to the shifted ball for at most $O((d')^{-2})$ of the directions by the cap area bound. The shifted fields therefore tend to zero in measure there, forcing $n\cdot v=0$ almost everywhere. Each case is a contradiction.

Applying (19) with $d'=r/\eta$ gives the lower bound from
$$
     c\int_0^{\eta_0}\eta^{4-p}\min(1,r/\eta)^p\,d\eta .
$$
This proves (17) and the divergence for $p\ge5$. Theorem 1 supplies the signed longitudinal lower bound for (18). For the mixed moment the radial integral of (5) uses weight $y^2$ instead of $\tfrac32 y^2(1-y^2)$ in (4). Its nonnegative part therefore dominates two thirds of the one in (4), and its initial correction is $O(r)$ in the same dimensionless units. Both signed upper bounds follow from $U_3$. This proves Theorem 2.

## 6. Repeating motions and the coefficient seen by the instrument

One way to meet (16) is the tracking property in [OpenAI, Robust blowup in unforced 3D Navier–Stokes V, (1.6)–(1.7) and Theorems 1.5–1.6](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf). We give the precise dependence on that input. Keep unit viscosity. Let $V$ be an ancient mild flow on negative times and write
$$
 V_\rho(y,-t)=e^{-\rho} V(e^{-\rho}y,-e^{-2\rho}t).
$$
Suppose $V_{\rho+D}=R\cdot V_\rho$ for some $D>0$ and some rotation, acting simultaneously on vectors and space. Suppose $V$ is continuous in $L^4$ on negative times and the flow of §5 tracks $V$ at its first singular site $z$ in the sense
$$
 \|\eta u(T-\eta^2,z+\eta\,\cdot)-\eta V(\eta\,\cdot,-\eta^2)\|_4
 \lesssim \eta^\gamma,\qquad \gamma>0.                              \tag{20}
$$
The change by $\sqrt2$ in scale from the cited convention has no effect. The existence of such a flow for smooth data is **not verified here**. These hypotheses specify exactly what is needed from the reported construction.

**Theorem 3.** Put $\rho=\log(1/r)$. For any $0<\gamma'<\min(1,\gamma)$,
$$
 \begin{split}
 P_{a,T}(r)&=\Pi(\rho)+O(r^{\gamma'}),\\
 \Pi(\rho)&=-\int_0^\infty
   \left\langle\int_{\mathbb R^3}
         \big(\delta_n V_\rho(y,-t)\cdot n\big)^3\,dy\right\rangle_n dt .
 \end{split}                                                        \tag{21}
$$
The coefficient is continuous, bounded, periodic with period $D$, and everywhere at least $34$. It could have a shorter period or even be constant. Neither the rotation nor the location can be determined from this statistic.

To prove this, put $u_r(y,-t)=r u(T-r^2 t,z+r y)$. By compactness of one period modulo rotation, (20) gives (16). On the observed interval, the estimates in §5 imply
$$
 \|\delta_n u_r\|_2\lesssim t^{-1/4},\qquad
 \|\delta_n u_r\|_4\lesssim t^{-1/8}\min(1,t^{-1/2}).
$$
The same bounds hold for $V_\rho$ on the entire negative axis. For instance fix $\rho$ and send $r=e^{-\rho-jD}$ to zero. Rotate back by $R^{-j}$ and use the $L^4$ convergence at each fixed time with lower semicontinuity for the $L^2$ increments. No finite total energy of $V$ is required.

For $r^2t$ sufficiently small the $L^4$ bound for the increment difference gains $(r\sqrt t)^{\gamma'}$ on the right. For $t\le1$ use (20) directly. For $t>1$ apply (20) at remaining time $(1+c)r^2t$, rescale to length $r\sqrt t$, and use the Lipschitz regularization bound of §5 on a small fixed time $c$. Scaling the derivative back gives the extra $t^{-1/2}$ in the increment bound. Thus by Hölder with exponents $2,4,4$ the integrated cubic error over those times is bounded by
$$
  C r^{\gamma'}\int_0^\infty t^{-1/2+\gamma'/2}\min(1,t^{-1})\,dt .
$$
The remainder at $t\gtrsim r^{-2}$ costs $O(r)$ for either integral by the same bound without the gain. The initial correction in (1) is also $O(r)$. Scaling the original increment integral gives exactly (21). Continuity follows by the same integrable bounds and $L^4$ continuity on compact time intervals, periodicity by rotation invariance. Taking $r=e^{-\rho-jD}$ in (3) gives the lower bound at every phase.

## 7. What spectrum can be recovered?

The angular and time averages discard information. Nevertheless (7) determines one precise radial spectrum. At all separations, with the initial correction known, it determines the entire measure $\mu$. Indeed $m(q)$ is $2/5$ times one minus the characteristic function at $q$ of the first coordinate of a uniform point of $S^6$. That coordinate has density $\tfrac{15}{16}(1-x^2)^2$ on $[-1,1]$. The mass at infinity is determined by the small-$r$ limit in (7), and the total mass by the large-$r$ limit since there is no mass at zero. The remaining radial transform is the ordinary Fourier transform of the measure in seven dimensions obtained by spreading each finite radius uniformly on its sphere. Uniqueness of the Fourier transform gives the claim. The formula combines endpoint energy and dissipation in one measure. It does not separate them by itself.

Even just the leading small-scale curve in (21) has an inverse. We keep unit viscosity. Here $\mathcal A=0$ by (7) and (18). Push $k\,d\mu(k)$ to log frequency $v=\log k$ to form a locally finite positive measure $\sigma$. Then
$$
 P_{a,T}(e^{-\rho})=\int_{\mathbb R} K(v-\rho)\,d\sigma(v),
 \qquad K(w)=e^{-w}m(e^w).                                        \tag{22}
$$
The kernel is strictly positive and bounded by $C e^{-|w|}$. By (18) the mass of every unit log interval is uniformly bounded, using (22) at large $\rho$ and finiteness of $\mu$ at bounded frequencies. The same two-sided bounds imply that for some fixed $C>1$ and every sufficiently large $k$,
$$
                     \mu([k/C,Ck])\asymp k^{-1}.
$$
Indeed the tails of (22) outside a sufficiently long fixed window contribute less than half the lower bound. This conclusion uses (16) alone.

Under (20), as $j\to\infty$ the measures $\sigma(\,\cdot+jD)$ converge against compactly supported continuous tests to a unique periodic measure $\sigma_*$. Its coefficients are determined by $\Pi$. To prove this take any subsequential limit using the uniform local mass bound. The kernel tails allow passing to the limit in (22), giving $\Pi=K(-\,\cdot)*\sigma_*$. With Fourier phase $e^{-i\tau w}$ the multiplier of $K$ is
$$
 \widehat K(\tau)=
 \frac{3\pi}
 {(2+i\tau)(4+i\tau)(6+i\tau)
      \Gamma(2+i\tau)\cosh(\pi\tau/2)} .                            \tag{23}
$$
In fact the cosine integral in (7) gives a factor
$\int_0^\infty (1-\cos y)y^{-2-i\tau}\,dy=\pi/[2\Gamma(2+i\tau)\cosh(\pi\tau/2)]$.
This follows by expressing $y^{-2-i\tau}$ as a Laplace integral divided by $\Gamma(2+i\tau)$ and integrating $t^{i\tau}/(1+t^2)$ in the Laplace variable. The remaining factor is $\tfrac34\int_0^1 x^{1+i\tau}(1-x^2)^2\,dx$, giving (23).

All derivatives of $\widehat K$ are bounded by the finite absolute moments of $K$. The convolution formula therefore holds for the tempered measures here by testing against Schwartz functions. The multiplier has no real zero. If two limits give the same curve, the difference of their Fourier transforms vanishes, by dividing on each compact test support. This proves uniqueness, convergence of the whole sequence and periodicity by translation through $D$. Every period of the measured limit is a period of the limiting radial measure and conversely. In particular a constant coefficient is equivalent to a flat limiting measure in these weighted log units.

Stirling's formula gives $|\widehat K(\tau)|\asymp(1+|\tau|)^{-9/2}$. On the circle of length $D$ the multiplier is $\widehat K(-2\pi j/D)$ for mode $j$. Thus for every real $s$,
$$
        \|\sigma_*\|_{H^s}\asymp\|\Pi\|_{H^{s+9/2}}
$$
whenever one side is finite. The loss is sharp for the **linear measurement** on periodic spectra, even for differences of positive densities, by testing a constant plus or minus one small high harmonic. We do not assert that arbitrary such spectra are realizable by Navier–Stokes flows.

## 8. Comparison with existing tests

Kármán–Howarth relations, their angular reductions and their use in detecting energy anomalies have a long history. Our claim concerns the **next order** and a regularity test on a single record. For example, a Type I event as in §5 has zero defect on that record and hence $L(r)/r\to0$, just as for a smooth flow. It is $L(r)/r^2$ that distinguishes them.

* [Bedrossian, Coti Zelati, Punshon-Smith and Weber, Proposition 1.7](https://arxiv.org/abs/1803.09695v1) bound the sign and size of the small-scale third moment divided by separation for stationary martingale solutions. [Novack, Theorem 1.1](https://arxiv.org/abs/2310.01375) gives deterministic energy balances with the longitudinal observable. For a sharp spectral cutoff, [Petrillo and Glimm, Lemma 3.1 and Theorem 3.2](https://arxiv.org/abs/2609.23868) relate a nonvanishing time-integrated flux limit to positive energy defect on the torus. Theorem 1 does not require positive defect or a stationary ensemble.
* [Constantin, Theorems 11–12](https://arxiv.org/abs/2301.04489) gives regularity tests using local second-order structure functions with cutoff scales. [Luo, Theorems 1.2–1.3](https://arxiv.org/abs/1707.02372) studies singular times via Besov bounds and [Theorem 1.1 of a second paper](https://arxiv.org/abs/1803.05569) uses time-localized frequency estimates. Here the input for continuation is a signed, space-integrated cubic at one separation, supplemented by the initial correction. The cost estimate counts separated singular times directly.
* Related public research notes of Titov address [four-radius dissipation recovery and a one-scale estimate](https://github.com/OpenRSI-Foundation/physics-commons/issues/650) for stationary, low-mode forced flow, and [longitudinal versus transverse absolute moments](https://github.com/OpenRSI-Foundation/physics-commons/issues/655) for homogeneous fields. We do not claim new general equivalence of the absolute moments. The issues here are cancellation in the signed statistic, forward regularity at fixed viscosity, and the particular exponents at Type I breakdown. Recovering a limiting log spectrum in §7 uses a full phase curve.
* The returning profile is a separate hypothesis for Theorem 3. Theorems 1 and 2 follow from the ordinary Navier–Stokes equation, with the latter conditional on a Type I event. In particular we have no argument here that any singularity occurs. Even a positive continuation certificate refers only to the unforced whole-space equation. A finite aperture, a short list of directions, noisy data or a time-stationary cascade would require additional analysis. No extrapolation to inviscid turbulence is made.

## 9. Reproduction

Run `python3 check.py` with the standard library. The code checks (8), the loose constants in (10) and the numerical comparisons of §4 by rational arithmetic. It uses $\pi>3.141$. To bound a logarithm it removes powers of two and uses 22 terms on $1\le q\le2$, with $x=(q-1)/(q+1)$. The omitted tail is between zero and $2x^{45}/[45(1-x^2)]$. The resulting lower bounds exceed $34.124$ and $0.2119$. The table of the cost in (15) for $w=1$ uses floating bisection only for illustration.

The same program probes the nonlinear terms of (10)–(13) using 48 pairs of divergence-free trigonometric polynomials. The test pairs have overlapping harmonics, since a low and high split need not stay disjoint. For each pair it computes the advective energy derivatives by Fourier convolution, then independently sums the contractions of two Hessians with strain, the two mixed strain terms, the remaining mixed Hessian term and the strain cube. The six contributions agree in the indicated groups in exact integer arithmetic. Dropping any single term changes the result for every tested pair. The torus here only tests the integration and differentiation identities. The constants from the whole-space inequalities are not applied on the torus.

Ten Lean proofs check algebraic parts of the energy and angular reductions, the determinant inequality, coefficient absorption, and the maximization and differentiation in (14). The regularity, compactness, integral identities and external hypotheses have no formal verification in this work.
