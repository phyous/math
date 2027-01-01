## Abstract

How close to a curl eigenfield does a large periodic velocity have to be? Work on the fixed three-torus, with $BMO^{-1}$ norm bounded by $M$ and curl defect measured in $BMO^{-2}$. At frequency $\lambda\gg1$, defect at most $c(M)/\lambda$ suffices for global regularity. At any asymptotically larger allowance there is an opposite result, even for initial data with only positive curl frequencies. From a fixed ball in the stronger space $B^{-1}_{\infty,1}$ one can approximate any prescribed smooth mean-zero solenoidal field in arbitrarily short time. The approximation preserves subsequent regular trajectories, so global smooth examples can have arbitrarily large speed at time one. All these statements are unconditional.

We give a counterexample to a uniform estimate in a proposed subcritical-power criterion, and locate an algebraic obstruction. To go from large growth to actual singularities requires more. Assuming the returning profile and torus estimates specified in §7, the same data restrictions allow finite-time blowup. This last conclusion does not require an open singular basin.

## 1. The question and the quantifiers

Consider unforced Navier–Stokes at viscosity one on $\mathbb T^3=(\mathbb R/2\pi\mathbb Z)^3$,
$$
 \partial_t u=\Delta u-\mathbb P\operatorname{div}(u\otimes u),
 \qquad u(0)=f ,
 \tag{1}
$$
where $f$ is real, solenoidal and mean zero. The projection $\mathbb P$ has symbol $P_k=I-kk^T/|k|^2$ off zero. We use normalized volume, so modes are $e^{ik\cdot x}$ for $k\in\mathbb Z^3$. Signs of spin refer to the eigenvalues $\pm|k|$ of $ik\times$ on the complex transverse plane. Neither the equation nor its nonlinear term is projected to one spin.

Use periodic extensions to $\mathbb R^3$ for $BMO^{-j}$, $j=1,2$, with the divergence norms of [Du and Zhou, arXiv:1711.02286v1, Definition 1.1](https://arxiv.org/pdf/1711.02286v1). Thus each negative order permits one additional divergence of a tensor with components in $BMO$, with the infimum sum norm. Put
$$
 L=\max(1,|\lambda|), \qquad D_\lambda(f)=
 \|(\operatorname{curl}-\lambda)f\|_{BMO^{-2}} .
$$
Theorem 1.3 and (1.6) there propose global periodic solutions for $\|f\|_{BMO^{-1}}\le M$ and $D_\lambda(f)\le\epsilon(M,b)\langle\lambda\rangle^{-b}$, for $0<b<1$, with a threshold independent of $\lambda$. We address that statement as written in the linked version. We separately identify what fails in its quantitative argument.

**Theorem 1 (sufficient condition).** For every finite $M$ there is $c(M)>0$ such that
$$
 \|f\|_{BMO^{-1}}\le M,\qquad L D_\lambda(f)\le c(M)
 \tag{2}
$$
imply a global mild solution, smooth at positive times, unique in the local small Koch–Tataru class specified below. For smooth data this gives global classical regularity. The solution has a decomposition with a uniformly small $L^4$ remainder as in (6).

**Theorem 2 (bounded launches).** There is an absolute $M_*$ with the following property. Fix any positive function $h(\lambda)$ tending to infinity as $\lambda\to+\infty$. Let $Q$ be a compact metric space, $k\ge 3$ an integer, and $v:Q\to H^k$ continuous, with each $v_b$ solenoidal and mean zero. For every $\epsilon>0$ and every sufficiently small **prescribed** $\delta>0$, there are continuous families of real solenoidal trigonometric polynomials $f_b$ at arbitrarily large common frequencies $\lambda$ with
$$
 \begin{aligned}
 &\sup_b\big(\|f_b\|_{B^{-1}_{\infty,1}}+\|f_b\|_{BMO^{-1}}
                     +\lambda^{-1}\|f_b\|_\infty\big)\le M_*,\\
 &D_\lambda(f_b)\le h(\lambda)/\lambda,\qquad
 ik\times\widehat f_b(k)=|k|\widehat f_b(k),\\
 &\operatorname{supp}\widehat f_b\ \subset\ \{k:\big||k|-\lambda\big|\le K\}.
 \end{aligned}
 \tag{3}
$$
Here the Fourier variable in (3) is unrelated to the Sobolev order. The finite $K$ may depend on the task but can be fixed as $\lambda\to\infty$. For each $\lambda$ the family has common finite Fourier support in the sense of inclusion. The solutions are regular through $\delta$ and
$$
 \sup_{b\in Q}\|u(\delta;f_b)-v_b\|_{H^k}<\epsilon .
 \tag{4}
$$
The torus Besov norm uses a fixed smooth dyadic partition and the sum of $2^{-j}\|\Delta_j f\|_\infty$ over nonempty bands, with the usual low block. On an annulus $|\xi|\asymp\lambda$ it is bounded by $C\lambda^{-1}\|f\|_\infty$.

If the uniform bound $M_*$ is allowed to depend on the target and tolerance, one can instead require support on **two shrinking shells**
$$
 \big||k|-\lambda\big|\le o(1)\qquad\text{or}\qquad
 \big||k|-(\lambda+\rho)\big|\le o(1)
 \tag{5}
$$
for any fixed $0<\rho<1$. The two restrictions on the launch should be distinguished. In (3) the ball is universal, while in (5) even the absolute radial spread can be prescribed arbitrarily small.

In particular (3) permits $L^bD_\lambda\to0$ simultaneously for all $b<1$. Sections 4 and 6 show why this defeats any uniform estimate keeping the later solution close to its heat evolution. Section 7 gives the separate implication for singularity formation.

### Prior work and method

[Palasek, Theorem 1.1](https://arxiv.org/pdf/2509.18595) already gives arbitrary growth from a fixed $B^{-1}_{\infty,1}$ ball, using repeated transfer to lower frequencies. The prescribed output there is a decaying sinusoidal shear. Remark 1.4 suggests prescribing a general global trajectory. Here we obtain approximation of any such smooth mean-zero trajectory uniformly away from time zero, with a single sign of spin at launch and a vanishing curl defect. The means must agree for whole-trajectory approximation on the torus.

[OpenAI, Robust blowup in unforced 3D Navier–Stokes V, §§3–4](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf), hereafter Paper V, prepares arbitrary viscosity-dependent targets on $\mathbb R^3$ from smooth compactly supported data. It uses separated frequencies and can keep a different, weaker frequency norm arbitrarily small. Our proof concerns one viscosity on a fixed torus. It uses an equal-frequency limit of rotating waves, a bound on their first nonlinear correction in the Fourier sum norm, and a square-root reduction of the launch cost at each iteration. This permits a uniform bound in a norm summable over all bands as well as the spectral restrictions in (3). The low output of nearly opposite frequencies is a classical mechanism, as in [Bourgain and Pavlović, §3](https://doi.org/10.1016/j.jfa.2008.07.008). Here all nonlinearity would vanish after pressure projection if the positive-spin frequencies had exactly equal lengths.

## 2. The sufficient condition

A spatial reflection changes the sign in the curl relation. Assume $\lambda\ge0$. Write $D=D_\lambda(f)$. Constants denoted by $C$ can change and are independent of $L$.

### Frequency split and regularity class

Let $\chi$ be a smooth radial cutoff supported in $[1/2,2]$, equal to one on $[3/4,4/3]$. Put $f_a=\chi(|\nabla|/L)f$, $g=f-f_a$ and $V(t)=e^{t\Delta} f_a$. Then
$$
 \|g\|_{BMO^{-1}}\le C D,\qquad
 \|V(t)\|_\infty\le CML e^{-cL^2t},\qquad
 \|(\operatorname{curl}-\lambda)V(t)\|_\infty\le C D L^2 e^{-cL^2t}.
$$
Here are details of the multiplier bounds. For $L=\lambda$ the inverse on the complementary frequencies, applied to the defect, has symbol
$$
 (1-\chi(|\xi|/L))\frac{i\xi\times+\lambda I}{|\xi|^2-\lambda^2}
$$
by solenoidality. To handle $\lambda<1$, retain just the high part of the complement, since nonzero torus frequencies have length at least one. After one derivative the symbol satisfies uniform order-zero Mihlin bounds by dilation. It maps $BMO$ boundedly into itself modulo constants, by the classical Calderón–Zygmund estimate. In this application the estimate also follows by testing mean oscillation on a ball, subtracting the mean on the doubled ball, using the $L^2$ multiplier bound and John–Nirenberg on the doubled ball and summing the kernel differences $C 2^{-j}$ times the $O(1+j)$ mean oscillation on larger dyadic annuli. Applying this to one divergence in the representation of the defect leaves one divergence, proving the first bound. The symbols are applied away from zero. There is no zero-frequency ambiguity in the result. Indeed any polynomial discrepancy between the mean-zero periodic $g$ and a divergence of $BMO$ fields vanishes on testing against translated, increasingly large normalized smooth averages, which are $O(R^{-1})$ on such divergences and tend to zero on $g$. For the other two estimates, put all derivatives on the rescaled heat cutoff kernel. This kernel after differentiation has zero integral, and the rescaled Schwartz seminorms apart from the derivative factors are $O(e^{-cL^2t})$. Subtract a local mean and sum dyadic annuli as above.

Take $D$ small enough for the global [Koch–Tataru small-data theorem](https://doi.org/10.1006/aima.2000.1937) applied to $g$. Its solution $z$ is periodic by iteration, smooth for positive time, and has norm at most $C D$ in the space
$$
 \|z\|_{X_T}=\sup_{0<t<T}\sqrt t\,\|z(t)\|_\infty+
 \sup_{x,\,0<r<\sqrt T}
 \left(r^{-3}\int_0^{r^2}\int_{B(x,r)}|z|^2\right)^{1/2}
$$
at $T=\infty$. The uniqueness assertion in Theorem 1 concerns mild solutions small in $X_T$ for some $T>0$ and regular thereafter, by the bilinear estimate of that theorem.

### A uniform remainder bound

We construct
$$
 u=V+z+R,\qquad \sup_{t>0}\|R(t)\|_4\le C(M) L D.
 \tag{6}
$$
Use the mild equation for $R$ with zero initial value. The terms inside the projected divergence are all pair products of $V,z,R$ except $z\otimes z$. The term involving $V\otimes V$ has special form
$$
 -\mathbb P\operatorname{div}(V\otimes V)
 =\mathbb P[V\times(\operatorname{curl}-\lambda)V].
$$
Since $\mathbb P$ is bounded on $L^4$, its time integral after heat propagation costs at most $CML^3D\int_0^\infty e^{-2cL^2s}\,ds\le CMLD$ in $L^4$. The other terms use the bounds on $e^{t\Delta}\mathbb P\operatorname{div}$ from $L^4$ and $L^2$ to $L^4$, respectively
$$
 Ct^{-1/2}e^{-c_0t},\qquad Ct^{-7/8}e^{-c_0t}.
$$
These follow from the heat derivative estimates, with the large-time exponential coming from mean zero. The mixed terms with $z$ cost at most $C D(ML+\sup\|R\|_4)$ by $\int_0^t(t-s)^{-1/2}s^{-1/2}ds=\pi$. The quadratic term in $R$ costs $C(\sup\|R\|_4)^2$ since the second kernel is integrable.

For the remaining terms with $R,V$ use the equivalent norm $\sup_t w(t)\|R(t)\|_4$ with
$$
 w(t)=\exp\left[-B\int_0^{L^2t} e^{-cy}\,dy\right].
$$
Set $r=L^2t$. In the weighted norm the mixed operator costs at most
$$
 CM\int_0^r (r-s)^{-1/2} e^{-cs}
 \exp\left[-B\int_s^r e^{-cy}\,dy\right]ds
 \le CM\sqrt{\pi/B}.
$$
To see this, use $\int_s^r e^{-cy}dy\le r-s$ and substitute that integral. Fix $B=B(M)$ making the last bound less than $1/4$. The weight lies between $e^{-B/c}$ and one. All other estimates therefore persist up to constants depending on $M$ alone. The analogous difference estimates give a contraction on a weighted ball of radius $C(M)LD$ for $LD$ sufficiently small. This proves (6) for all time.

For clarity about the initial trace, $R$ is continuous in $L^4$ at positive times by the mild formula and the integrable kernels. The term with $V,z$ tends to zero in $L^4$ as $t\downarrow0$. Indeed $z\in L^2((0,1)\times\mathbb T^3)$ by the local integral in $X_\infty$ and
$$
 \|z(s)\|_4\le C D^{1/2}s^{-1/4}\|z(s)\|_2^{1/2}.
$$
Use Hölder in time with exponents $4/3,4$ for $(t-s)^{-1/2}s^{-1/4}$ and $\|z(s)\|_2^{1/2}$. The first norm stays bounded and the second tends to zero. Starting the iteration at zero, terms with $R,z$ preserve continuity at zero because the $L^4$ supremum of the input $R$ on a shrinking interval tends to zero. All other terms have positive powers of $t$ for fixed $L$. Hence $R(0)=0$ in $L^4$.

At positive times $u$ is a regular solution by standard subcritical $L^4$ continuation, also obtained by the $t^{-7/8}$ contraction bound above and heat smoothing. We check local $X_T$ smallness. The integral part for $R$ is bounded by $C T^{1/8}\sup\|R\|_4$ for $T\le1$, by spatial Hölder. To estimate the speed, restart the equation for $R$ at $a=t/2$ and take the supremum of $(s-a)^{3/8}\|R(s)\|_\infty$ on $a<s\le t$. The initial contribution is $O(\|R(a)\|_4)$. Terms with one $R$ and one $V$ or $z$ cost at most $C(\sqrt t\, ML+D)$ times that supremum. For the quadratic term put one factor in $L^4$ and use the $L^4$ to $L^\infty$ derivative bound $C(s-r)^{-7/8}$, for a cost $Ct^{1/8}\sup\|R\|_4$ times the supremum. The terms independent of $R$ contribute $O(t^{3/8}(ML)^2\sqrt t+t^{3/8}MLD)$ using the $L^\infty$ derivative kernel $C(s-r)^{-1/2}$ for $e^{(s-r)\Delta}\mathbb P\operatorname{div}$, obtained by periodizing the Euclidean kernel. These estimates bound the supremum uniformly for small $t$ and $D$. Thus $\sqrt t\,\|R(t)\|_\infty\to0$. Together with boundedness of $V$ for fixed $L$ and smallness of $z$, this proves the class assertion and Theorem 1.

## 3. What remains after a packet of high frequencies decays?

Write $\|f\|_{\mathcal A}=\sum_k|\widehat f(k)|$ for the Wiener norm. It controls the uniform norm and is an algebra norm. Suppose $N\to\infty$, $f=f_N$ has positive spin, support in $\big||k|-N\big|\le K$ and $\|f\|_{\mathcal A}\le C_1N$ with finite fixed $K,C_1$. Constants in this section may depend on these two bounds. Direct Fourier summation gives
$$
 D_N(f)\le C K C_1/N .
 \tag{7}
$$
Indeed one can invert two divergences on each mode at cost $C|k|^{-2}$ and use $BMO$ boundedness of bounded functions.

In fast time $r=N^2t$ let
$$
 W(r)=N^{-1} e^{r\Delta/N^2} f,\quad
 R(r)=u(r/N^2)-N W(r),\quad
 F(r)=-\mathbb P\operatorname{div}(W\otimes W).
$$
This $R$ uses different data and time from (6). The key cancellation is
$$
 \|W(r)\|_{\mathcal A}\le C_1 e^{-r/2},\qquad
 \|F(r)\|_{\mathcal A}
 =\|\mathbb P[W\times(\operatorname{curl}-N)W]\|_{\mathcal A}
 \le K C_1^2 e^{-r}
 \tag{8}
$$
for all large $N$. Let $r_N=4\log N$, $t_N=r_N/N^2$. We claim existence through $t_N$ and
$$
 \left\|u(t_N)-\int_0^{r_N}
 e^{(r_N-s)\Delta/N^2}F(s)\,ds\right\|_{\mathcal A}
 =O\big((\log N)^{-1/2}\big).
 \tag{9}
$$

Indeed $R$ has mild forcing $F$, mixed terms $-N^{-1}\mathbb P\operatorname{div}(WR+RW)$ in tensor notation and the quadratic term $-N^{-2}\mathbb P\operatorname{div}(R\otimes R)$. The operator $N^{-1}e^{r\Delta/N^2}\mathbb P\operatorname{div}$ costs at most $C r^{-1/2}$ in $\mathcal A$ by its symbol. Use the weight of §2 with $c=1/2$ in the fast variable. As there, the mixed operator norm can be made less than $1/4$ by choosing the weight parameter large depending on $C_1$. The integrated forcing costs $O(1)$, the quadratic term $O(\sqrt{r_N}/N)$ times the squared path norm, with constants for that fixed weight. Contraction gives $\sup_{r\le r_N}\|R\|_{\mathcal A}=O(1)$. The mild path agrees with the smooth solution from the polynomials by uniqueness and continuation under a bounded speed. For instance, the tame product estimate in $H^k$ and the integrable one-derivative heat bound give continuation on successive intervals depending on the speed bound.

Now evaluate the mixed contribution just at $r_N$. Its norm is
$$
 O\left(\int_0^{r_N}(r_N-s)^{-1/2}e^{-s/2}\,ds\right)=O(r_N^{-1/2}).
$$
The quadratic term is $O(\sqrt{r_N}/N)$ and $N W(r_N)=O(1/N)$, proving (9). The estimate is uniform for parameterized coefficients with the same bounds. It does not require an arithmetic gap for sums of many carrier frequencies.

### Evaluation at fixed offsets

Take finitely many distinct unoriented lines with unit representatives $n_j$. Let $k_j=k_j(N)$ be integer vectors with $k_j-Nn_j=o(1)$. Choose a unit complex vector $e_j$ satisfying $i n_j\times e_j=e_j$ and let $A_j(x)$ be a complex scalar trigonometric polynomial. Put
$$
 f=N\mathbb P_+\sum_j
 \left[A_j(x)e_j e^{ik_j\cdot x}
 +\overline{A_j(x)e_j}\, e^{-ik_j\cdot x}\right],
 \quad
 \mathbb P_+(\xi)=\tfrac12(P_\xi+i\xi\times/|\xi|).
 \tag{10}
$$
The sum is real after projection and mean zero for all large $N$. One can take $e_j=(a+i n_j\times a)/\sqrt2$ for a real unit $a\perp n_j$, so
$e_j\otimes\bar e_j+\bar e_j\otimes e_j=I-n_j\otimes n_j$.

In (9), sums of two frequencies have length comparable to $N$ unless they come from opposite carrier centers on the same line. The high part of the integral therefore vanishes in $\mathcal A$ by (8), splitting the integral at $r_N/2$. At the bounded output frequencies of the other pairs the derivative in $F$ stays bounded. The input heat factors tend to $e^{-s}$, the projections tend to the identity on the chosen polarizations, and the output heat factor tends to one for fixed $s$. Dominated convergence using (8) and $\int_0^\infty e^{-2s}ds=1/2$ gives
$$
 u(t_N;f)\ \longrightarrow\
 \tfrac12\mathbb P\operatorname{div}\sum_j |A_j|^2 n_j\otimes n_j
 \quad\text{in }\mathcal A .
 \tag{11}
$$
We used $\mathbb P\operatorname{div}(a I)=0$. Convergence is uniform for compact families of amplitudes in a fixed finite Fourier space.

We will use standard continuous dependence in two forms. The map from $H^k$, $k\ge3$, to continuous $H^k$ paths on a regular segment is continuous on an open set, by the heat derivative bound and algebra estimate. Starting in $\mathcal A$ instead, there is a common short regular interval on bounded sets by the same argument in $\mathcal A$. At each fixed positive time in that interval the map is continuous into every $H^k$. One direct proof first gains $1/2$ a derivative in the weighted Fourier sum by integrating the kernel $Ct^{-3/4}$ away from the initial time, then iterates in those weighted algebras. In particular, if (11) gives a target family in a fixed compact set, a further arbitrarily short fixed time of evolution permits approximation in $H^k$, uniformly on that family. The time is chosen before letting $N$ grow.

## 4. Two thin shells

Approximate the given compact family uniformly in $H^k$ by a common finite Fourier truncation. For one representative $q$ from each nonzero signed pair of modes choose two unit vectors $n_j$ with
$$
 n_j\cdot q=\rho,\qquad 0<\rho<1.
$$
They can be chosen with $P_q n_j$ spanning the real plane $q^\perp$ while avoiding the finitely many previously used lines, by choosing on a circle of positive radius. For each such line take $A_j=1+a_j e^{iq\cdot x}$. Its contribution at $q$ in (11) is
$$
 \frac{i\rho}{2}\,a_j P_q n_j .
 \tag{12}
$$
The opposite mode is its conjugate and there are no other nonzero output frequencies on this line. Solve linearly for the complex coefficients $a_j$, continuously in the target.

The integer centers exist along a common unbounded sequence. Apply simultaneous approximation to the concatenated vector of all $n_j$ modulo $\mathbb Z^{3J}$. Two among sufficiently many integer multiples lie in one small cube of a finite partition, yielding a positive difference $N$ with all distances to the respective integer vectors small. If these differences stay bounded along finer partitions there is an exact common period, whose multiples suffice. Now $|k_j|=N+o(1)$ and $|k_j+q|=N+\rho+o(1)$, as claimed in (5). For any sufficiently small prescribed $\delta$, continue from $t_N$ to $\delta$ by the smoothing and continuity argument following (11). The error from evolving the truncated target for that short time is arbitrarily small by the $H^k$ continuity at zero, uniformly over the compact family. This proves (4) with (5). The amplitude bounds are finite for the given approximation, and (7) supplies (3) with a target-dependent ball.

For a concrete two-pair example take
$$
 q=(1,0,0),\quad n=(3/5,4/5,0),\quad k=(3m,4m,0),\quad
 N=5m,\quad A=1-\tfrac{25}{12}e^{ix_1}.
 \tag{13}
$$
Here $\rho=3/5$. Formula (12) gives the limit $\sin(x_1)(0,1,0)$. Thus the **full solution** converges to $e^{-t}\sin(x_1)(0,1,0)$ on every fixed compact interval of positive times, in every fixed Sobolev norm. For this conclusion smooth first on a shorter interval and then apply regular-segment continuity about the exact shear. In particular the solutions are global for all large $m$ by continuing past a time when the shear is small. This last step uses small smooth-data theory, also immediate in $H^k$ from the integrable, exponentially decreasing heat derivative bound on the torus.

## 5. A universal bound independent of the target

The preceding construction pays separately for each Fourier coefficient. To remove that cost we allow a finite range of offsets around a common radius, as in (3). For a smooth mean-zero solenoidal velocity $v$ set
$$
 S(v)=\nabla\Delta^{-1}v+(\nabla\Delta^{-1}v)^T,\qquad
 B(v)=\|S(v)\|_\infty .
$$
Then $\mathbb P\operatorname{div} S(v)=v$. The entries of $S$ have order $-1$, so on an annulus $[N/2,2N]$ one has
$$
 B(f)+\|f\|_{B^{-1}_{\infty,1}}+\|f\|_{BMO^{-1}}
 \le C N^{-1}\|f\|_\infty .
 \tag{14}
$$
For the first term use the periodized $L^1$ kernel of the rescaled smooth annular multiplier. For the third use $f=\operatorname{div}S(f)$ and boundedness of $S(f)$. All constants are independent of the number of Fourier coefficients.

### One step

We claim that a compact smooth family $v_b$ can be prepared as in (4), to arbitrary accuracy and at arbitrarily small common time, with launches $f_b$ of the form (10) satisfying
$$
 \sup_b \left(B(f_b)+N^{-1}\|f_b\|_\infty
 +\|f_b\|_{B^{-1}_{\infty,1}}+\|f_b\|_{BMO^{-1}}\right)
 \le C_0\sqrt{\sup_b B(v_b)}
 \tag{15}
$$
for an absolute $C_0\ge1$. A smooth family here is continuous in every spatial Sobolev norm.

For the directions in (10) take the coordinate vectors and the unit vectors $(3e_i\pm4e_j)/5$ for $i<j$, where $e_i$ now denote the real coordinate vectors. Their tensor squares span the symmetric matrices. They also express $I$ with all coefficients strictly positive. Indeed give the six noncoordinate terms the same small positive coefficient, leaving a positive diagonal remainder. Resolve $2S(v_b)$ by a fixed linear right inverse of this spanning map. All coefficients are bounded in modulus by $C R$ where $R=\sup_b B(v_b)$. Add a sufficiently large fixed multiple of $R I$ to this tensor so that all coefficients are positive and bounded above and below by fixed positive multiples of $R$. The case $R=0$ requires only the zero launch. Taking positive square roots gives real smooth amplitudes bounded by $C\sqrt R$. By (11) their desired output is exactly $v_b$ because the added tensor gives zero projected divergence.

Truncate the amplitudes smoothly in Fourier space to common finite support, retaining a bound $C\sqrt R$ by uniform convergence and changing the limiting output by arbitrarily little in $H^k$. These choices are made before choosing $N$. Now take $N$ any sufficiently large multiple of five and $k_j=Nn_j$. In (10), $\mathbb P_+$ on each modulated wave differs from the identity by $o(1)$ in $\mathcal A$ before multiplication by $N$, uniformly on the fixed truncated family. Therefore $N^{-1}\|f_b\|_\infty\le C\sqrt R$ with an absolute $C$, regardless of how many offsets were used. Apply (14). Taking the common observation time small and then $N$ sufficiently large gives the claim by (11) and smoothing, with (7) holding for fixed truncation. The coefficient in (7) may grow with the target.

### Iteration

First replace a general compact $H^k$ family by a common smooth approximation. The one-step procedure can be repeated on the family of launches it produced. In doing so, choose the times and tolerances **backwards**. To prepare a prescribed observation at $\delta$, choose the last step to take strictly less than $\delta/2$, leaving a short interval after its output for continuation near the target. More explicitly choose $\delta$ small enough that every path started sufficiently close to the target family stays within the final error of its corresponding target for any additional time in $[0,\delta]$. This is possible by compactness. Reserve half the permitted initial error in this assertion. Choose a one-step approximation to the smooth target using that smaller error. Once a regular segment has been chosen, compactness of the starting family and regular-segment continuity supply a uniform tolerance on its launches preserving the segment and the desired output accuracy. Use that tolerance in the next step backwards. Require new durations less than $\delta/4,\delta/8,\ldots$. Equivalently at each stage require the composite segment already constructed to have the strict reserved error, and spend part of the remaining margin in the next approximation. No data are changed during evolution.

The bound on successive launch costs is $R_{j+1}\le C_0\sqrt{R_j}$. After finitely many steps the right side of (15) is at most $4 C_0^2$, since its majorant converges to $C_0^2$ for every positive initial value. The last launch chosen is the only datum used at time zero. All later segments are obtained by continuation. The unused time to $\delta$ is spent close to the final target. At the outermost step any sufficiently large multiple of five is available, so (7) gives (3) for the specified $h$. This proves Theorem 2. In fact the $O(1/\lambda)$ constant for the defect is finite for each fixed task, even though there is no claim of smallness for that constant.

### Global trajectories and growth

Let $U$ be any smooth global mean-zero solution and fix $a>0$. For each fixed $k\ge3$, launches obeying (3) can approximate $U$ arbitrarily closely in
$$
 \sup_{t\ge a}\|u(t)-U(t)\|_{H^k},
$$
with global smooth solutions. Indeed some late time has small $H^1$ norm by the energy identity, Poincaré and $\int_0^\infty\|\nabla U\|_2^2<\infty$. Small $H^1$ gives small $L^4$. The $L^4$ contraction from §2 with the integrable exponential kernel makes the solution decay exponentially in $L^4$ by using a smaller exponential weight. Heat smoothing on fixed positive intervals then gives decay in $H^k$. To see the latter explicitly, gain any derivative order less than $1/4$ in $L^4$ from the bilinear kernel. Repeat in fractional Sobolev spaces using the product bound $W^{s,4}\cdot W^{s,4}\to W^{s,2}$ in Bessel potential norms by the fractional Leibniz inequality, always starting a fixed positive distance earlier. Once $U$ is small in $H^k$, its entire remaining trajectory depends continuously in supremum norm on its state there by the small $H^k$ contraction. Up to that time use regular-segment continuity and apply Theorem 2 with target $U(0)$ and $\delta$ small enough that $U(\delta)$ is close to $U(0)$. This proves the assertion and the trajectory approximation suggested by Palasek in Remark 1.4 in the smooth mean-zero setting.

In particular use the shear $U(t)=A e^{-t}\sin(x_1)(0,1,0)$ and let $A\to\infty$. One **fixed** launch bound $M_*$ suffices for arbitrarily large magnitudes of a single Fourier coefficient at time one, even with $h(\lambda)=\log(2+\lambda)$. This is unconditional, including the global existence of the examples.

## 6. The quantitative obstruction in the proposed proof

This section concerns [Du and Zhou, arXiv:1711.02286v1, pp. 19–25](https://arxiv.org/pdf/1711.02286v1). For data entirely of positive spin with frequencies of length between $\lambda/2$ and $2\lambda$, their $u$ in (4.18) is the full heat evolution of the launch. Their $v$ in (4.17) is the difference of the nonlinear and heat evolutions. With $a=2/(b+2)$ the displayed estimate **after** (4.47) bounds
$$
 \sup_{T_1\le t\le T_1+1}
 (t-T_1)^{a/2}\|v(t)\|_\infty\le 4 C_2\epsilon^a ,
 \quad T_1=C(M)\epsilon^2\langle\lambda\rangle^{-2b-4}.
 \tag{16}
$$
Here $0<b<1$ is fixed. For (13) one can take $\epsilon=C N^{b-1}$ with fixed $C$ sufficiently large by (7). Then the right side tends to zero, whereas the left side at $t=1$ tends to $e^{-1}$. The initial heat flow vanishes there in every fixed Sobolev norm. Even a finite bound depending only on the launch norm and a fixed positive allowance at exponent $b$ is impossible, by the global examples at the end of §5.

There is an algebraic problem immediately before (4.37). For solenoidal curl eigenfields $A,B$ with eigenvalues $\alpha,\beta$,
$$
 \nabla(A\cdot B)-\operatorname{div}(A\otimes B+B\otimes A)
 = A\times\operatorname{curl}B+B\times\operatorname{curl}A
 =(\beta-\alpha) A\times B.
 \tag{17}
$$
The sum of eigenvalues multiplies $A\times B$ when one uses $(\operatorname{curl} A)\times B+A\times(\operatorname{curl} B)$, which is antisymmetric in the fields. Replacing that expression by a symmetric gradient and tensor divergence loses the distinction between a sum and a difference. This matters even under projection and summation. On the output $q$ in (13) only one unordered pair contributes. For amplitudes normalized as in $W(0)$ its projected tensor divergence has a nonzero limit by (12). In the tensor with denominator $\alpha+\beta$ preceding (4.37) the factors $(\alpha-N)/(\alpha+\beta)$ and $(\beta-N)/(\alpha+\beta)$ are $O(1/N)$ and the output derivative costs just $|q|=1$. Gradients disappear under projection. Thus no choice of the sign of that tensor in the displayed substitution restores the missing output.

This is an error in a quantitative step. Large smooth solutions by themselves are compatible with a global existence assertion. We isolate the additional input for testing that assertion next.

## 7. When growth can be replaced by a singularity

We give a conditional consequence using [Alpöge and Buckmaster, Finite-time blow-up for the Navier–Stokes equations](https://github.com/tristanbuckmaster/navier-stokes/blob/04d6f97e4a3092e2ab0f210a319eb97b551068ee/paper/finite-time-blow-up-navier-stokes.pdf), denoted AB. The input is the hypothesis of their Theorem 1.1 together with the analytic estimates for the torus construction in §§4 and 6 specified below. In particular it is **not** just existence of a singular solution. We have not independently verified the computer-assisted profile construction or the full torus comparison estimates.

**Theorem 3 (conditional).** Under this input the launches in (3) can yield finite-time blowup for every function $h$ there, at the same universal norm bound $M_*$. The two-shell alternative (5) is also possible with its target-dependent bound. Consequently the global existence assertion in Theorem 1.3 of the specified Du–Zhou version, for every $0<b<1$, is incompatible with this input.

The precise profile in AB (1.2)–(1.3) is a smooth nonzero solution
$$
 W_s+\tfrac12 W+\tfrac12 y\cdot\nabla W-\Delta W+
 (W\cdot\nabla)W+\nabla q=0,\qquad \operatorname{div}W=0
$$
on $\mathbb R\times\mathbb R^3$ with $W(s+S,y)=O W(s,O^{-1}y)$, $S>0$, $O$ orthogonal, $|W|\lesssim(1+|y|)^{-1}$ and $|\nabla W|\lesssim(1+|y|)^{-2}$. Theorem 7.1 of AB is a route to that input with a valid certificate. We use the actual right inverse in §6.4 because the conclusion of Proposition 2.2 alone would supply only one launch.

### A small continuous adjustment

For precision, write $P$ for the large spatial period used as $L$ in AB and let $X$ denote the mean-zero solenoidal homogeneous $H^1$ space on that torus. In the next paragraph the path norm is
$$
 \|z\|_Y=\sup_{0\le t<1}(1-t)^{1/4-\kappa}\|z(t)\|_X
$$
on continuous paths, with $0<\kappa<1/4$. These are the ingredients used from AB.

* The approximate solution $u^a$ of §6 has smooth initial value, residual $F^a$ of norm $O(P^{-1/2})$ in $Y$ and $\|u^a(t)\|_X\ge c(1-t)^{-1/4}$ for large $P$, by Lemma 6.2 and (6.5).
* There is a fixed finite-dimensional space $E$ of smooth corrections with map $J=\Pi_P$ into $X$. The linear operator $\mathcal L$ of (6.6) has a bounded right inverse $\mathcal R:Y\to E\times Y$ with norm bounded independently of $P$. This includes its **first** component, by (6.15) and the Neumann series in §6.4.
* In the sign convention of Lemma 4.8 the nonlinear equation for the correction is
$$
 \mathcal L(\gamma,z)=e^{t\Delta}\chi-F^a+\mathcal B(z,z),
 \qquad u(0)=u^a(0)+\chi+J\gamma .
$$
Here $\|\mathcal B(z,w)\|_Y\le C\|z\|_Y\|w\|_Y$ by (4.19), with a uniform constant by the torus estimate in Lemma 3.7.


Instead of fixing $\chi=0$ as in §6.4, let it vary in a small ball in $X$. The heat term has norm at most $\|\chi\|_X$ in $Y$. For sufficiently large $P$, then sufficiently small ball, the map
$$
 z\longmapsto
 \operatorname{pr}_2 \mathcal R[e^{t\Delta}\chi-F^a+\mathcal B(z,z)]
$$
is a contraction on a common small closed ball in $Y$. Indeed if the forcing norm is at most $\theta$, take radius $2\|\mathcal R\|\theta$ and choose $\theta$ so $4 C\|\mathcal R\|^2\theta<1/2$. The fixed point and the first component $\gamma(\chi)$ of the same expression before projection depend continuously on $\chi$. Both can be made small. In particular $\|z\|_Y<c/2$ gives
$$
 \|u^a(t)+z(t)\|_X\ge (c/2)(1-t)^{-1/4}.
$$
There is no earlier loss of regularity for smooth launches, by the usual $H^1$ continuation criterion, or AB Lemma 2.3.

Fix this $P$ and rescale to the $2\pi$ torus by $u(t,x)\mapsto r u(r^2t,rx)$ with $r=P/(2\pi)$. Consequently there exist a smooth mean-zero launch $a$, a linear map $J_0:E\to C^\infty$ with mean-zero solenoidal values and a continuous $\Gamma$ from a small mean-zero solenoidal $H^1$ ball into a closed finite-dimensional ball $Q\subset E$ such that
$$
 a+\chi+J_0\Gamma(\chi)
 \tag{18}
$$
gives finite-time blowup whenever $\chi$ is smooth and in that ball. This uses only a fixed linear rescaling of the argument of $\gamma$. The bound on its range follows from the uniform contraction bound.

### Matching from a constrained launch

Apply Theorem 2 to $v_e=a+J_0e$ for $e\in Q$. With small enough error, the differences
$$
 \chi(e)=u(\delta;f_e)-v_e
$$
are smooth and inside the $H^1$ ball in (18). They depend continuously on $e$. The map $e\mapsto\Gamma(\chi(e))$ takes $Q$ to itself, so Brouwer gives a fixed point. At that parameter the prepared field **equals** a datum in (18). The flow is regular through the preparation and singular after the additional time $r^{-2}$. The identical argument works with (5). This proves Theorem 3, including the incompatibility with any fixed power $b<1$ by choosing $h(\lambda)=\log(2+\lambda)$.

The finite-dimensional step is essential for this implication. Approximating a single launch that becomes singular would not by itself preserve that singularity. Conversely, none of §§2–6 depends on the existence of the profile, on the numerical certificates, or on a global regularity decision.

## 8. Reproduction and scope

Run `uv run --python 3.12 check.py` with the pinned dependencies. The example (13) is independent of $x_3$. Thus the horizontal vorticity $\omega=\partial_1 u_2-\partial_2 u_1$ evolves autonomously by two-dimensional advection and diffusion, irrespective of the vertical velocity. This gives a separate test of the signs and size of the retained horizontal shear. Take the complex polarization in §3 with real part along the third axis. For each of the two positive-frequency representatives $p=k,k+q$ the initial vorticity coefficient is
$$
 |p|\,N \widehat A(p-k)\,\frac{1+n\cdot p/|p|}{2\sqrt2}.
$$
In fast time the Galerkin code uses the symmetrized coefficients
$$
 \frac{\det(p,s)(|p|^2-|s|^2)}{2N^2|p|^2|s|^2}
$$
for the product $\omega_p\omega_s$ entering mode $p+s$. It checks conservation of horizontal energy and enstrophy by the inviscid term on separate trial data.

We retain modes $\ell k+jq$ with $|\ell|,|j|\le 4$ and repeat with cutoff six, tightening the relative tolerance from $3\cdot10^{-9}$ to $3\cdot10^{-11}$. At $r=4\log N$ the shear amplitude $2\operatorname{Re}\widehat\omega(q)$ for $N=10,80,1280$ is respectively $0.87160047$, $0.99255661$, $0.99969553$. Across eight tested frequencies the two resolutions differed by less than $10^{-9}$ in this measurement. This is a numerical diagnostic, with no rigorous truncation bound or simulation of blowup. The first Duhamel comparison in the script freezes both inputs to the quadratic term at their heat evolutions.

For an exact test of the nine directions in §5, let the six independent entries of a symmetric tensor $S$ range over $\{-1,0,1\}$. Resolve $S+7I$ with coefficients $2\pm25 S_{ij}/24$ on the two directions for each $i<j$ and put the residual diagonal on the axes. All 729 reconstructions have positive coefficients and zero residual in rational arithmetic. The script tests these identities separately from the numerical integration.

`formal/Defect.lean` verifies six algebraic lemmas covering one component of (17), the conjugate pair and projected stress calculations, the rational frame decomposition and the scalar cost recurrence. The checks do not formalize the parabolic or spectral estimates, the limit arguments or the singularity input.

### Version and comparison notes

* The estimate tested in §6 is from [arXiv:1711.02286v1](https://arxiv.org/abs/1711.02286v1). We have not verified whether the [journal version](https://doi.org/10.1360/SCM-2019-0468) has the same hypotheses or argument.
* [Lei, Lin and Zhou, Theorem 1.2](https://arxiv.org/abs/1505.00142) treat a localized thin-band construction in the whole space. [Guo, Theorem 1.2](https://doi.org/10.11948/20250371) concerns MHD, imposing a velocity bound also in $L^\infty$, a $BMO^{-1}$ defect condition depending on $\lambda$, and closeness to the initial magnetic field. Our results do not test either theorem.
* The positive-spin condition in this study holds at time zero. Projecting the entire evolution to one spin gives a different equation, as in [Biferale and Titi](https://arxiv.org/abs/1303.1215).
