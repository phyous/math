## Abstract

In a three-dimensional shear flow, the curvature term in the G-equation can either slow a flame or speed it up. A recent question asks if inversion symmetry restores slowdown for every sufficiently weak shear of fixed shape and every positive Markstein diffusivity. We prove **strict decrease in diffusivity at every positive value simultaneously**, outside an exponentially small set of amplitudes. For every small amplitude we also prove strict decrease and slowdown above an exponentially small diffusivity. If the inviscid transport direction is stationary to all formal orders, the exceptional set is empty. The results hold for analytic shears, with improved estimates for trigonometric polynomials.

The proof keeps the front normal fixed. It uses a finite Fourier normalization followed by a convergent small-divisor iteration in which the transport frequency can turn. A complex-diffusivity estimate then gives a uniform derivative formula down to zero. Without reflection symmetry the same method gives a choice between strict decrease and exactly one maximum for the amplitudes with the all-diffusivity estimate. For a previously proposed three-wave shear we prove uniqueness of the positive crossing of the inviscid speed for every sufficiently small amplitude. Whether an exceptional amplitude can actually defeat slowdown in the symmetric case remains open.

## 1. The question

Consider a steady flow $(0,0,\delta f(x))$ with $x\in(\mathbb R/2\pi\mathbb Z)^2$. The laminar speed is one, $\delta>0$ is small and the normal is proportional to $(p,1)$. Write
$$
 H(q)=\sqrt{1+|q|^2},\qquad
 A(q)=I-\frac{qq^T}{H(q)^2},\qquad h=H(p),\qquad b=p/h .
$$
The graph cell problem is
$$
 F_d[v]=H(p+Dv)+\delta f(x)-d A(p+Dv):D^2v=c_\delta(d). \tag{1}
$$
The colon denotes matrix contraction. The periodic solution is understood in the viscosity sense for $d=0$ and classically for $d>0$. The speed per unit normal is $c_\delta(d)/h$.

[Lyu, Xin and Yu, Theorem 1.1(2)](https://doi.org/10.1007/s00220-017-3060-1) proved strict decrease in two dimensions for nonconstant shear and a normal with nonzero component along the flow. Their §2.2 predicts slowdown for weak flows in higher dimensions at fixed diffusivity. [Xin, Yu and Ronney, Question 8](https://doi.org/10.1090/bull/1838) ask whether the derivative is always negative for nonconstant three-dimensional shear. [Tran, Xin and Yu, Theorem 1 and Remark 1](https://arxiv.org/abs/2607.25185v1) disprove this. On p. 3 they ask whether the weak-flow prediction for a Diophantine direction persists as $d\downarrow0$ with amplitude fixed.

[Zhang and Cui](https://github.com/DelicateNorman/weak-shear-curvature/blob/ac6b5407c0675fc64f5af740303eaf4fdce65778/proof.md), pp. 1, 3–4 and 9–11, give a nonsymmetric weak-shear counterexample and ask the following sharper question. Suppose $f$ is a nonconstant real mean-zero trigonometric polynomial, $f(-x)=f(x)$ and $(p,1)$ is Diophantine. Must
$$
 c_\delta(d)<c_\delta(0)\qquad\text{for all }d>0
 \tag{2}
$$
hold for every sufficiently small $\delta>0$? They prove (2) for $d\ge\delta^m$ for each fixed $m$, with smallness depending on $m$. At smaller scales a term linear in $d$ with coefficient smaller than every power of $\delta$ could dominate the predicted loss of order $\delta^2 d^2$.

We give an all-$d$ result with a measure bound on the remaining amplitudes. We also compare two arbitrary positive diffusivities at the amplitudes covered. In particular, any counterexample to (2) requires an amplitude in a very small exceptional set **and** a diffusivity below a corresponding threshold.

For background on (1), [Mitake, Mooney, Tran, Xin and Yu](https://arxiv.org/abs/2303.16304v2), also in [Math. Ann. 391 (2025)](https://doi.org/10.1007/s00208-024-02983-w), Lemma 3.1 and (3.4)–(3.5), give the periodic corrector and a gradient bound uniform for $0<d\le1$ after a change of spatial units. Compactness after normalization, followed by viscosity stability as $d\downarrow0$, gives an inviscid solution. Uniqueness of the constant at zero follows by doubling variables. At a maximum of $v(x)-w(y)-|x-y|^2/(2\epsilon)$ the two test gradients agree and $x-y\to0$, giving $c_v\ge c_w$ in the limit. Interchange $v,w$ for equality. Testing against a smooth periodic trial $V$ at the two extrema of $v-V$ gives
$$
 \min F_d[V]\le c_\delta(d)\le\max F_d[V]. \tag{3}
$$
This proves uniqueness at positive $d$ too. Since $A(q):D^2v=H(q)\operatorname{div}(q/H(q))$ for $q=p+Dv$, the physical cutoff replaces $1-d\operatorname{div}(q/H(q))$ by its positive part. Equation (3) with $V=0$ gives $c_\delta(d)>\delta\max f$ for $2\delta\|f\|_\infty<h$, so the cutoff is inactive. See also Lemma 3.2 of the same reference.

## 2. Results and arithmetic scale

Assume $f$ is real analytic, nonconstant and of mean zero. For $|k|_1=|k_1|+|k_2|$ assume
$$
 |b\cdot k|\ge\gamma_0 |k|_1^{-\tau}
 \quad(0\ne k\in\mathbb Z^2),\qquad \gamma_0,\tau>0 . \tag{4}
$$
This only uses the divisors with zero third component of the original normal. Set $\alpha_k=k^T A(p)k$, $\beta_k=b\cdot k$, and let $f_k$ denote the coefficients in $\sum f_k e^{ik\cdot x}$. The second-order speed coefficient is
$$
 a(d)=\frac1{2h}\sum_{k\ne0}\frac{\alpha_k |f_k|^2}{\beta_k^2+d^2\alpha_k^2}. \tag{5}
$$

The integer $\ell\ge2$ below is the first order at which the formal inviscid transport frequency changes **direction**. It is defined precisely in Section 3 and is allowed to be infinite. For finite $\ell$, put
$$
 T(r)=r^{-\ell/(1+\tau)}L(r),\qquad
 L(r)=
 \begin{cases}
 \log(1/r)&\text{for a trigonometric polynomial},\\
 1&\text{otherwise}.
 \end{cases}
$$
A weaker version always follows by using $2$ in place of $\ell$.

**Theorem 1.** Suppose $f(-x)=f(x)$ after a translation. There exist $c>0$, $r_0>0$ and a measurable set $\mathcal E\subset(0,r_0)$ such that, writing $\rho(r)=\exp(-c T(r))$ for finite $\ell$,
$$
 |\mathcal E\cap(0,r)|\le \rho(r)\qquad (0<r<r_0).
 \tag{6}
$$
For $\ell=\infty$ take $\mathcal E=\varnothing$, $\rho=0$. For $0<\delta<r_0$ the following estimates hold for **all** $d>0$ if $\delta\notin\mathcal E$, and for **all** $d>0$ with $d\ge\rho(\delta)$ in every case. On this range we have
$$
\begin{aligned}
 c_\delta(d)-c_\delta(0)
  &=\delta^2[a(d)-a(0)]+O\!\left(\delta^3\frac{d^2}{1+d^2}\right)<0,\\
 c_\delta'(d)
  &=\delta^2 a'(d)+O\!\left(\delta^3\frac{d}{(1+d^2)^2}\right)<0 .
\end{aligned} \tag{7}
$$
All constants may depend on the fixed shear and normal. In particular the estimate is uniform in $d$. We give no numerical value of $r_0$.

**Theorem 2.** Remove inversion symmetry. With the same quantifiers on $\delta,d$, one can choose a scalar $m_\delta=O(\delta^3)$ such that, on the covered range $0<d\le1$,
$$
\begin{aligned}
 c_\delta(d)-c_\delta(0)
 &=m_\delta d+\delta^2[a(d)-a(0)]+O(\delta^3d^2),\\
 c_\delta'(d)&=m_\delta+\delta^2 a'(d)+O(\delta^3d),\\
 c_\delta''(d)&=\delta^2 a''(d)+O(\delta^3).
\end{aligned} \tag{8}
$$
For $d\ge1$ both estimates in (7) hold. At every amplitude outside $\mathcal E$ the right derivative at zero is $m_\delta$. If $m_\delta\le0$ the speed decreases strictly throughout. If $m_\delta>0$ it increases to a single maximum at
$$
 d_*=\frac{m_\delta}{-\delta^2 a''(0)}(1+O(\delta)),
$$
then decreases strictly. The estimate is relative even when $m_\delta$ is arbitrarily small.

Indeed $a'(d)<0$ for $d>0$, with $-a'(d)\asymp d/(1+d^2)^2$ and $a(0)-a(d)\asymp d^2/(1+d^2)$. For the lower bounds keep any single active mode, and for the upper bounds use (4), exponential Fourier decay and $\alpha_k\asymp |k|_1^2$. Further,
$$
 a''(0)=-\frac1h\sum_{k\ne0}\frac{\alpha_k^3 |f_k|^2}{\beta_k^4}<0,\qquad
 a''(d)=a''(0)+O(d^2).
$$
Hence the derivative is strictly decreasing on a fixed small interval next to zero wherever (8) applies. It is negative from the end of that interval to infinity. Outside $\mathcal E$ this proves the alternatives, with $d_*=O(\delta)$ and the displayed location by the mean value theorem. In the symmetric case the construction gives $m_\delta=0$ exactly.

We next prove the estimates. The main difficulty is that (4) controls the unperturbed drift. It does not promise any arithmetic bound for the true drift. We first prepare almost constant transport at every amplitude and then make it exactly constant away from $\mathcal E$. Section 6 handles positive diffusivity without introducing any new excluded parameters.

## 3. Formal solutions and the frequency

All torus averages use normalized Lebesgue measure, denoted by angle brackets. In the scalar expansion of (1) at fixed $d\ge0$, the linear operator is
$$
 b\cdot D-d A(p):D^2.
$$
Use the mean of each known right-hand term to choose the next constant, then divide nonzero Fourier modes by $i\beta_k+d\alpha_k$ to obtain the mean-zero profile. At any fixed order the resulting analytic profiles exist on a positive strip by (4). The first profile has coefficients $-f_k/(i\beta_k+d\alpha_k)$. In the second constant, the terms from differentiating $A$ have mean zero since
$$
 \langle v_i v_{jl}\rangle=0
$$
for every periodic $v$, with subscripts here denoting spatial derivatives. Pair opposite Fourier modes. The remaining quadratic term uses $H''(p)=A(p)/h$, giving (5) as in Zhang and Cui, p. 9, (12). Compare the earlier fixed-$d$ calculation of [Lyu, Xin and Yu, §2.2, p. 529 following (2.14)](https://www.math.uci.edu/~jxin/CMP_curv_shear_2018.pdf#page=15). For the unit normal $(p,1)/h$ and their diffusivity $d/(2\pi)$, their Fourier denominator becomes ours. Their numerator uses $|k|^2$ where the Hessian of the norm gives the projected square $\alpha_k=|k|^2-\beta_k^2$ in this shear reduction. Both coefficients predict slowdown at fixed diffusivity. Thus by (3) for each fixed $d$,
$$
 c_\delta(d)=h+\delta^2 a(d)+O_d(\delta^3). \tag{9}
$$
This expansion alone says nothing uniform about the sign in (2).

Write $V^N,C^N$ for the inviscid expansions through order $N$. We also make the vector field constant to that order,
$$
 Y^N=x+\sum_{j=1}^N\delta^j Y_j,\qquad
 DY^N\, DH(p+DV^N)=\omega^N+O(\delta^{N+1}),\qquad
 \omega^N=b+\sum_{j=1}^N\delta^j \omega_j. \tag{10}
$$
At each order take the mean of the known part for $\omega_j$ and invert $b\cdot D$ for $Y_j$, choosing zero means. The equations imply $\omega_1=0$. If $f$ is even, $V^N$ and the $Y_j$ are odd. For trigonometric polynomials one may also differentiate the scalar recursion with respect to $p$ at each fixed order. The denominators involved are finite in number. This gives $Y^N=x+D_p V^N$ and $\omega^N=D_p C^N$ by uniqueness. In particular, for a fixed unit $e\perp b$,
$$
 e\cdot\omega_2=-h\sum_{k\ne0}|f_k|^2|k|^2
                   \frac{e\cdot k}{(p\cdot k)^3}. \tag{11}
$$
Here $|k|$ is Euclidean. The same formula follows for analytic $f$ by Fourier truncation and (4), using a smaller strip after each inversion.

Define $\ell$ to be the least $j\ge2$ with $e\cdot\omega_j\ne0$ and $\ell=\infty$ when there is none. Neither convergence of the formal expansions nor a nonzero quadratic turn is assumed.

## 4. A small-divisor iteration at fixed normal

This section gives the iteration with estimates. We use analytic Newton iteration of the kind used in Kolmogorov–Arnold–Moser theory. The cutoff stage and the exclusions will take place in the amplitude variable at the fixed normal $p$.

### 4.1. Variables and step

Allow an auxiliary constant $\lambda e$ in the Hamiltonian by adding $\lambda e\cdot D V$ to the scalar equation. We only use $\lambda\ne0$ during the construction for $\ell=\infty$. Write $y=Y(x)$, $X=Y^{-1}$, and
$$
 \widetilde V=V\circ X,\qquad U=(DX)^{-1},\qquad
 Q=p+U^T D\widetilde V .
$$
Thus $U=DY\circ X$, $Q=(p+DV)\circ X$. All functions below are in the $y$ coordinate. The two errors are
$$
 E=H(Q)+\delta f(X)+\lambda e\cdot(Q-p)-C,\qquad
 B=U(DH(Q)+\lambda e)-\omega. \tag{12}
$$
We work near $X=\mathrm{id}$, $\widetilde V=0$, $\lambda=0$, $C=h$, $\omega=b$. In complex variables the square root uses the branch through $h$, with the quadratic expression extended without conjugation.

Let $R_\omega$ divide modes $0<|k|_1\le K$ by $i\omega\cdot k$ and annihilate all other modes. The cutoff $K=\infty$ is allowed. Put
$$
 P=e\cdot(Q-p),\quad T=Ue,\quad M=U H''(Q)U^T .
$$
Choose the corrections
$$
\begin{aligned}
 w&=-R_\omega(E+\xi P),&
 \Delta C&=\langle E+\xi P\rangle,\\
 Z&=-R_\omega(B+M Dw+\xi T),&
 \Delta\omega&=\langle B+M Dw+\xi T\rangle .
\end{aligned} \tag{13}
$$
In the moving-frequency iteration set $\xi=0$. In the fixed-direction iteration keep $\omega$ parallel to $b$ by solving $e\cdot\Delta\omega=0$ for $\xi$. Its coefficient is
$$
 e\cdot\langle T-M D R_\omega P\rangle.
$$
It stays close to one, as shown below.

Update $C,\omega$ by their increments, $\lambda$ by $\xi$, $V$ by $w\circ Y$ and $Y$ to $(\mathrm{id}+Z)\circ Y$. In the new coordinates $X,\widetilde V,U,Q$ are obtained by composing
$$
 X,\quad \widetilde V+w,\quad (I+DZ)U,\quad Q+U^T Dw
$$
with $(\mathrm{id}+Z)^{-1}$. This representation only inverts the small change of coordinates in the current step. If $f$ is even and $X,\widetilde V$ odd, then $E,B,P,T,M$ are even. Thus $w,Z$ are odd and parity is preserved.

Writing $\Pi_{>K}$ for the projection onto $|k|_1>K$, the new errors before this last composition are
$$
\begin{aligned}
 E_{\rm new}&=\Pi_{>K}(E+\xi P)+B\cdot Dw
             +O(|Dw|^2+|\xi||Dw|),\\
 B_{\rm new}&=\Pi_{>K}(B+M Dw+\xi T)
             +O(|Dw|^2+|DZ|(|B|+|Dw|+|\xi|)).
\end{aligned} \tag{14}
$$
Indeed the first-order scalar term in $Dw$ is $(\omega+B)\cdot Dw$, and the first-order vector terms are $M Dw+\xi T+DZ\,\omega$. Equations (13) remove their prescribed modes and the means. All Taylor coefficients in the remainders stay bounded on a fixed neighborhood of the base state.

### 4.2. Step estimates

Use sup norms on strips $\max_i|\operatorname{Im} y_i|<s$ for periodic functions and for $X-\mathrm{id}$. In the moving-frequency iteration we will sometimes add the Lipschitz seminorm in real $\delta$ on an arbitrary subset of an interval. This seminorm uses all pairs in that subset, including pairs separated by gaps. In the preliminary complex-$\delta$ iterations use just sup norms on the parameter disk. We keep $X-\mathrm{id}$ and $\widetilde V$ small with their first spatial derivatives, the constants near their base values, and all corresponding parameter seminorms bounded when used. In the Lipschitz case these smallness assumptions refer to sup norms, and the seminorm bounds need only be fixed constants.

Assume, for $0<|k|_1\le K$,
$$
 |\omega\cdot k|\ge \gamma |k|_1^{-t},\qquad 0<\gamma\le1.
$$
Let $\epsilon$ bound both errors in the indicated norm. For fixed width lower bound $s_*>0$, $s-8\sigma\ge s_*$, there are constants $C_*,m$ independent of $K,\gamma,\sigma$ such that with
$$
 A_*=C_*[(1+1/\sigma)/\gamma]^m,
$$
the increments of the states on the strip of width $s-8\sigma$, including the first derivatives of the maps, are at most $A_*\epsilon$. The next errors are bounded by
$$
 A_*(\epsilon^2+e^{-K\sigma}\epsilon) \tag{15}
$$
where the exponential term is zero for $K=\infty$. These conclusions hold when $A_*\epsilon$ is sufficiently small compared to $\min(1,\sigma)$. For the fixed-direction variant take $K=\infty$, $t=\tau$ and a fixed $\gamma>0$ from (4) since $\omega$ is a scalar near one times $b$.

Here are details giving the parameter and strip losses in (15). A bounded analytic function has Fourier coefficients bounded by its norm times $e^{-s|k|_1}$. This estimate applies to divided differences too. On losing $\sigma$, $R_\omega$ and its first derivative have norm bounded by a fixed power of $(1+1/\sigma)/\gamma$. For the parameter difference of an inverse divisor use the difference of the frequencies times $\gamma^{-2}|k|_1^{2t+1}$. The sums converge with polynomial loss since there are $4n$ modes with $|k|_1=n$. With loss $2\sigma$ the high projection costs a polynomial in $1+1/\sigma$ times $e^{-K\sigma}$. Products obey the ordinary norm inequality and divided-difference product rule.

For fixed direction, evaluate $D R_\omega P$ **on the real torus** using the fixed margin $s_*$. Its norm is bounded by a constant times the sup norm of $P$, uniformly over the steps. Thus the coefficient of $\xi$ is within $1/2$ of one for small enough states. The same estimate on $D R_\omega E$ gives $|\xi|\le C\epsilon$. This variant does not require Lipschitz seminorms.

Now estimate $w,Dw$ at width $s-\sigma$ and $Z,DZ$ at $s-2\sigma$. Their bounds and those for the constant increments are a fixed polynomial loss times $\epsilon$. Equation (14) therefore gives (15) up to a polynomial loss at $s-4\sigma$, using also the integral Taylor formulas for divided differences of the remainders. To invert $\mathrm{id}+Z$ solve $u=-Z(y+u)$ by contraction with $\|DZ\|<1/2$ and $\|Z\|<\sigma/2$. The inverse displacement has sup norm at most $\|Z\|$ and parameter seminorm at most twice that of $Z$ on a strip narrowed by $\sigma$. It is holomorphic in any complex parameters by uniform convergence. For compositions, the mean value integral for the spatial displacement, the divided-difference product rule and Cauchy's derivative estimate cost only further powers of $1+1/\sigma$. For example compose $X$ by writing its change as $\int_0^1 DX(y+tu)u\,dt$, with the same formula for $\widetilde V$. One more loss of $\sigma$ controls first derivatives. This proves the two step bounds with the stated margin after increasing $C_*,m$. Cauchy estimates here apply also to complex extensions of $f$ on strips where $\delta f$ is bounded. The exponent $m$ can be chosen in terms of $t$ alone.

## 5. Preparing the inviscid problem

### 5.1. No formal turn

Suppose $\ell=\infty$. Use the fixed-direction iteration from the base state on a sufficiently small fixed analytic strip and the whole complex disk $|\delta|\le r_0$. The initial errors are $E=\delta f$, $B=0$. Choose $\sigma_j=s_1 2^{-j}$ for a small constant $s_1>0$, retaining half the strip. Then $A_{*,j}\le D Q_0^j$ for constants $D,Q_0>1$. The elementary induction
$$
 D Q_0^{j+1}\epsilon_j\le (D Q_0\epsilon_0)^{2^j} \tag{16}
$$
follows from (15) without a tail. By reducing $r_0$, the step hypotheses hold at every stage and the sum of increments is as small as desired. All states converge analytically with $E=B=0$.

In particular $\lambda$ is analytic in $\delta$. If its first nonzero Taylor coefficient were $\lambda_j$, the scalar equation through order $j$ would agree with the unmodified scalar recursion because $Q-p=O(\delta)$. In the original coordinate $x$, the vector equation through order $j-1$ then agrees with (10). The scalar and vector profiles at these orders are unique up to additive constants that disappear under differentiation. At order $j$ the vector mean would therefore be $\omega_j+\lambda_j e$, which cannot be parallel to $b$. This proves $\lambda\equiv0$. It also explains the role of analytic dependence in this degenerate case.

### 5.2. A finite cutoff on every amplitude interval

Now suppose $\ell<\infty$. Fix a small $r$ and work on $[r,2r]$. Use
$$
 K=\left\lfloor a_0 r^{-\ell/(1+\tau)}\right\rfloor,\qquad
 J=\lfloor\log_2 K\rfloor,\qquad W=w_0 L(r).
$$
Here $w_0>0$ is small enough for the analytic extensions below. The constant $a_0>0$ will keep the low modes nonresonant.

Start with (10) and its scalar companion through a large fixed order $N$, with $\lambda=0$, for complex $|\delta|\le4r$. The maps are near the identity or zero on the strip of width $W$, and the errors in (12) are at most $r^{N/2}$ for $r$ small. To justify these statements for analytic $f$ on a fixed strip, make the finitely many products, differentiations and Fourier inversions on nested strips retaining a fixed positive margin above $W$. For a polynomial with frequencies $|k|_1\le n_0$, the profiles of order $j$ have frequencies at most $j n_0$. Take $w_0 n_0<1/4$. On the strip of width $W+2$ the profiles multiplied by $\delta^j$, with any fixed number of derivatives, are $O_N(r^{3j/4})$. Taylor's formula in the scalar and vector equations then gives errors $O_N(r^{3(N+1)/4})$. In either case invert $Y^N$ on the smaller strip by contraction. The initial constants are ordinary polynomials independent of the strip.

We will maintain $\omega$ within $O(r^{\ell+3})$ of $\omega^N$. Thus $\omega=z_0 b+z_1 e$ with $|z_0|\ge 3/4$ and $|z_1|\le C r^\ell$, also for complex amplitudes. By (4), choosing $a_0$ small gives
$$
 |\omega\cdot k|\ge(\gamma_0/2)|k|_1^{-\tau}
 \quad(0<|k|_1\le K). \tag{17}
$$
Indeed $C r^\ell K^{1+\tau}$ can be made less than $\gamma_0/4$.

Apply $J$ moving-frequency steps with that same cutoff. Take
$$
 \sigma_j=s_2 W(2^{-j}+2^{j-J}),\qquad 0\le j<J,
$$
where $s_2$ is small enough to retain at least $3W/4$. The first summand keeps the polynomial losses under control early. The second gives $K\sigma_j\ge s_2 W2^j$ even at the last step. We have $A_{*,j}\le D Q_0^j\le r^{-m_1}$ for some fixed $m_1$. This exponent can be chosen independently of $N$ by (15).

For clarity, put $x_j=\exp(-\nu W2^j)$ with $0<\nu<s_2$. Choose $B_0$ much larger than $m_1+\ell+\ell/(1+\tau)+5$, and $N$ large enough that $r^{N/2}\le r^{B_0}x_0$. Then
$$
 \epsilon_j\le r^{B_0}x_j .
$$
Indeed $2 A_{*,j}r^{B_0}\le1$ and $2A_{*,j} e^{-K\sigma_j}\le x_j$. For the latter inequality, the ratio is bounded by
$$
 2D Q_0^J\exp[-(s_2-\nu)W(K2^{-j}+2^j)]
 \le 2D Q_0^J\exp[-2(s_2-\nu)W\sqrt K],
$$
which tends to zero even for fixed $W$. These inequalities in (15) give the next bound since $x_{j+1}=x_j^2$. The increments are summably small compared with $r^{\ell+3}$ and $\min_j \sigma_j$, justifying the induction and (17).

We now have an **approximate** normalization on the full parameter disk with
$$
 \|E\|+\|B\|\le e^{-a_1 K W},\qquad
 \omega=\omega^N+O(r^{\ell+3}) \tag{18}
$$
for some $a_1>0$, since $2^J>K/2$. This is the normalization we keep for arbitrary amplitudes. The extra factor $\log(1/r)$ in the exponent for polynomial shears comes from the width of the analytic strip.

### 5.3. Exact normalization except on short intervals of amplitudes

Keep $K$ as the marker in (17) but now invert **all** modes at each step. The initial data are those of (18). On the real interval $[r,2r]$, Cauchy's estimate in $\delta$ gives the error bound in (18) also in Lipschitz norm with $a_1$ decreased. For the polynomial case the initial parameter seminorms of the states on the large strip can grow like a power of $1/r$. In both cases we use the scaled parameter $u=\delta/r\in[1,2]$ in all Lipschitz estimates of this stage, which makes the seminorms uniformly bounded.

Since $b_1\ne0$, write $s(\omega)=\omega_2/\omega_1$ with subscripts here denoting coordinates. The initial function $s(\omega(ru))$ has derivative in $u$ of constant sign and magnitude $\asymp r^\ell$. Indeed the leading term after $s(b)$ is a nonzero multiple of $(ru)^\ell$ by the definition of $\ell$, and Cauchy's estimate applies to the error in (18).

Choose $t>\max(2,\tau)$ and $\Gamma=e^{-a_2 KW}$ with $a_2>0$ sufficiently small. Before step $j=0,1,\ldots$, remove amplitudes at which the current frequency satisfies
$$
 |\omega\cdot k|<2^{-j}\Gamma |k|_1^{-t}
 \quad\text{for any }k\ne0. \tag{19}
$$
Use the full-mode estimate (15) on what remains, with losses $s_3 2^{-j}$ totaling at most $W/4$ after allowing for the factor eight in the step. This time $A_{*,j}\le D\Gamma^{-m}Q_0^j$. If $m a_2<a_1/4$, (16) with $D$ replaced by $D\Gamma^{-m}$ gives convergence with total changes bounded by $e^{-a_3 KW}$ for some $a_3>0$, including the seminorms in $u$. At every finite step we compare any two parameters still present, restricting each earlier estimate to that subset. No extension across the deleted intervals is required. In particular the angular divided differences retain their original sign and lower bound in magnitude $c_1 r^\ell$, including on the limiting set. The low-mode estimate (17) continues to hold, with a smaller constant if necessary.

On the limiting set cut once more by (19) with the **limit** frequency and the full $\Gamma$ in place of $2^{-j}\Gamma$. This last cut is important since the stepwise thresholds go to zero. To bound each deletion, note that a resonance in (19) forces $|k_2|\asymp |k|_1$ because the first frequency coordinate stays away from zero and the slope stays bounded. The slope must lie within $C2^{-j}\Gamma |k|_1^{-t-1}$ of $-k_1/k_2$. The divided-difference bound thus limits the diameter in $\delta$ for this mode to
$$
 C r^{1-\ell} 2^{-j}\Gamma |k|_1^{-t-1}.
$$
Summing over $k$, the iterations and the last cut gives at most $C r^{1-\ell}\Gamma$ in the block. These are measurable exclusions since all frequency maps are continuous on the surviving sets.

Take disjoint dyadic blocks, assigning boundary points to one side. The sum over blocks meeting $(0,r)$ is at most $\exp(-c T(r))$ after reducing $c$ and $r_0$. Indeed $KW\asymp T(r)$ on each block and $T(r)$ grows at least geometrically under halving. This proves (6). At every retained amplitude $E=B=0$ and the final divisors have the lower bound $\Gamma |k|_1^{-t}$ in addition to (17).

### 5.4. Properties used below

In all cases $\lambda=0$ in the resulting states. On a fixed smaller strip, with any fixed number of derivatives after further shrinkage, we have
$$
 V=\delta v_1+O(\delta^2),\quad
 Y=x+\delta Y_1+O(\delta^2),\quad
 \omega=b+O(\delta^2),\quad
 C=h+\delta^2 a(0)+O(\delta^3). \tag{20}
$$
Here $v_1$ is the first inviscid profile and $Y_1$ is from (10), up to irrelevant additive constants. These estimates follow from the initial profiles and small accumulated changes, or analyticity and the formal recursion in the fixed-direction case. Passing to $x$ coordinates uses inversion of $X$ close to identity. The states and their needed spatial derivatives also remain bounded on a strip of width $c_2 W$ in the finite-$\ell$ case, by retaining a fixed fraction of the width and using Cauchy's estimate. The notation $c_i$ here denotes positive constants independent of $r$.

For an amplitude outside $\mathcal E$ choose the exact normalization for all $d$. For one in $\mathcal E$ choose the approximate one. From (3),
$$
 |C-c_\delta(0)|\le \|E\|_\infty . \tag{21}
$$
In the approximate case we use $d\ge\rho(\delta)$ with $c$ in (6) reduced as necessary. We can thus require $d\ge e^{-a_4 K W}$ with $a_4>0$ as small as needed. This adjustment only enlarges the upper bound on the exceptional measure. The errors in (18) divided by $d^2$ are smaller than any prescribed fixed power of $\delta$.

## 6. Uniform control of the diffusivity derivative

### 6.1. Small and moderate diffusivities

Fix a covered $0<d\le1$ and use the complex disk $|z-d|<d/2$. Consider the trial
$$
 v=V+z\,w\circ Y .
$$
Here $w$ is a new unknown. In $y$ coordinates let $S=D_x^2 V\circ X$ and define
$$
 a_w=U^T Dw,\qquad
 T_w=U^T D^2w\, U+\sum_i (\partial_i w)(D_x^2Y_i\circ X),
 \qquad G=A(Q):S .
$$
Now $Y_i$ denotes the $i$th component of the map. The chain rule gives
$$
 F_z[v]\circ X=C+z(L_z w-G)+z^2 N(z,w),\qquad
 L_z=\omega\cdot D-z A(p):D^2, \tag{22}
$$
where
$$
\begin{aligned}
 N(z,w)={}& E/z^2+B\cdot Dw/z
 +\frac{H(Q+za_w)-H(Q)-z DH(Q)\cdot a_w}{z^2}\\
 &-\frac{A(Q+za_w)-A(Q)}{z}:S
 -A(Q+za_w):T_w+A(p):D^2w .
\end{aligned} \tag{23}
$$
The scalar $m_\delta$ in (8) will be $-\langle G\rangle$ with the average in these coordinates. Under inversion symmetry $G$ is odd, hence $m_\delta=0$.

We give the uniform estimates for solving (22). For fixed small $s>0$ use the Fourier norms
$$
 \|u\|_{s,j}=\sum_k e^{s|k|_1}(1+|k|_1)^j |u_k|,\qquad j=0,2.
$$
Both spaces are Banach algebras by convolution. Derivatives up to order two map the second space to the first, and all coefficient functions in (20) satisfy the corresponding estimates by taking a slightly larger strip for the sup bounds. Let $\Pi$ subtract the mean. Use $L_z^{-1}$ on nonzero modes only. There,
$$
 |i\omega\cdot k+z\alpha_k|
 \ge 6^{-1/2}\big((\omega\cdot k)^2+d^2\alpha_k^2\big)^{1/2}.
$$
Indeed if $z\alpha_k=x+iy$ then $4[(x-d\alpha_k)^2+y^2]\le d^2\alpha_k^2$. Use $x\ge d\alpha_k/2$ and $(\omega\cdot k)^2\le2(\omega\cdot k+y)^2+2y^2$. Consequently $zL_z^{-1}\Pi$ maps norm $0$ to norm $2$ at the same width with a uniform bound since $\alpha_k\asymp |k|_1^2$.

We also need inversion **without** the factor $z$ on one smooth forcing. Let
$$
 G_1=A(p):D^2 v_1,\qquad
 W_1(z)=(b\cdot D-z A(p):D^2)^{-1}\Pi G_1.
$$
Then
$$
 L_z^{-1}\Pi G=\delta W_1(z)+O_{s,2}(\delta^2). \tag{24}
$$
To see this apply $L_z^{-1}\Pi$ to $G-\delta G_1-\delta(\omega-b)\cdot DW_1$. By (4) the coefficients of $W_1$ have uniformly bounded analytic norms on fixed smaller strips. For polynomial $f$, $W_1$ itself has fixed finite support. The input is $O(\delta^2)$ on a fixed strip wider than $s$ by (20). For $\ell=\infty$ all divisors obey (4) up to a constant and the strip margin absorbs polynomial losses. For finite $\ell$ this argument applies through $K$ by (17). Above $K$ the input coefficients are bounded by $C e^{-c_3 W|k|_1}$, using the wide-strip bounds in Section 5.4 and taking $c_3>0$ smaller if needed. For $W$ fixed we have chosen $s<c_3 W/2$. For $W$ growing we use the same inequality after reducing $r_0$. The possible extra factor in inversion is at most $C \Gamma^{-1}|k|_1^t$ with exact normalization, or $C/d$ with approximate normalization. Taking $a_2,a_4$ sufficiently small compared to $c_3$, the high portion in norm $2$ is $O(e^{-c_4 KW})$. This proves (24).

For $\|w\|_{s,2}\le D_1\delta$ with fixed $D_1$, (23) satisfies
$$
 \|N\|_{s,0}=O_{D_1}(\delta^2),\qquad
 \operatorname{Lip}_w N=O_{D_1}(\delta)
 \tag{25}
$$
from norm $2$ to norm $0$. The divided Taylor remainders are bounded by the integral forms of Taylor's formula in the Banach algebra, or by the convergent series near $p$. In particular $T_w-D^2w=O(\delta\|w\|_{s,2})$. The first two terms in (23) satisfy stronger bounds by (18) or vanish. It follows from (24)–(25) that
$$
 w=L_z^{-1}\Pi G-zL_z^{-1}\Pi N(z,w) \tag{26}
$$
is a contraction of that ball into itself for $D_1$ sufficiently large and $\delta$ sufficiently small. Its fixed point is holomorphic in $z$ by uniform convergence and satisfies $w=\delta W_1(z)+O_{s,2}(\delta^2)$. For real $z$ it is real, and (22) is constant. Therefore in a real neighborhood of $d$ the actual speed is the restriction of
$$
 C+z m_\delta+ z^2\langle N(z,w(z))\rangle . \tag{27}
$$

### 6.2. Identifying the leading terms

Equation (20) gives $G=\delta G_1+O(\delta^2)$ with $\langle G_1\rangle=0$. There is a scalar $m_2$ with $m_\delta=\delta^2 m_2+O(\delta^3)$, since the expansions in (20) for $V,Y$ also hold through second order by the same construction. Moreover
$$
 \langle N(z,w(z))\rangle=\delta^2 N_2(z)+O(\delta^3) \tag{28}
$$
on the entire disk, uniformly in its center. Indeed after dropping the negligible error terms, every term of (23) has at least two small factors from $Q-p,U-I,S,D_x^2Y$ or derivatives of $w$. Substitute their first-order profiles to obtain $N_2$. These profiles are independent of the normalization choice, and $N_2$ is uniformly bounded for the real range $0<d\le1$ by (4) and (24).

For fixed real $z=d>0$ let $\delta\to0$ in (27) and compare with (9). We get
$$
 a(d)-a(0)=d m_2+d^2 N_2(d).
$$
Letting $d$ tend to zero proves $m_2=0$ by the even smooth behavior of $a$ there and boundedness of $N_2$. Thus $N_2(d)=[a(d)-a(0)]/d^2$. The holomorphic functions used to define $N_2$ agree across the disks by the common Fourier formulas, so their derivatives agree with those of this expression on the real interval. This also applies at $d=1$ by continuity.

Subtract the leading function in (28). Its holomorphic remainder multiplied by $z^2$ has size at most $C\delta^3 d^2$ throughout the disk. Cauchy's estimates on the circle of radius $d/4$ bound its first and second derivatives at the center by $C\delta^3 d$ and $C\delta^3$. Inserting these bounds into (27) and using (21) gives (8).

### 6.3. Large diffusivity

Put $t=1/d$, $v=t u$ for $0<t\le1$, again allowing a complex disk of radius half the positive center in $t$. Here the equation is
$$
 H(p+t Du)+\delta f-A(p+t Du):D^2u=c .
$$
After subtracting the mean, the linear part $t b\cdot D-A(p):D^2$ has a uniformly bounded inverse from norm $0$ to norm $2$. For each mode use the preceding disk bound with $\alpha_k$ and the imaginary symbol interchanged, or use $|\alpha_k+i t\beta_k|\ge\alpha_k/2$ by the triangle inequality from the real center. The nonlinear part on an $O(\delta)$ ball is $O(\delta^2)$ with Lipschitz constant $O(\delta)$. As in (26) we get a holomorphic solution $u=\delta u_1(t)+O_{s,2}(\delta^2)$, where $u_1$ is the inverse applied to $-f$.

In the mean, all terms of first order in $t$ vanish identically for every $u$, including $\langle DA(p)[Du]:D^2u\rangle$ by opposite Fourier modes. Thus the speed has the form
$$
 h+t^2[\delta^2 a_*(t)+O(\delta^3)] .
$$
Use Taylor's formula with two powers of $t$ factored out, and identify $a_*(t)=a(1/t)/t^2$ at every fixed real $t>0$ by (9). Cauchy's estimate gives derivative error $O(\delta^3 t)$ in $t$, hence $O(\delta^3 d^{-3})$ in $d$. Together with (9) at zero this proves the two claims for $d\ge1$ and completes both theorems.

## 7. A unique crossing for the three-wave example

There is also a conclusion for **every** sufficiently small amplitude in a nonsymmetric example. Take $p=(\sqrt2,\sqrt3)$ and the profile of Zhang and Cui, pp. 12–13,
$$
 u_1=-\cos x_1-\cos x_2-\cos(x_1+x_2),\qquad f=-p\cdot Du_1/h.
$$
Let $D$ denote the derivative at zero of the cubic speed coefficient in the fixed-$d$ expansion. Their calculation gives
$$
 D=(17-5\sqrt6)/144>0,\qquad B=-a''(0)/2=(2095\sqrt6-5106)/216>0.
$$
They show acceleration below any fixed multiple of $\delta$ smaller than $D/B$, and slowdown above any fixed multiple larger than $D/B$, leaving uniqueness of the crossing open.

**Corollary.** For this shear and every sufficiently small $\delta>0$, there is exactly one positive crossing of the inviscid speed, at $d=(D/B)\delta+O(\delta^2)$. The unique global maximum occurs at $d=(D/(2B))\delta+O(\delta^2)$. At that maximum the speed gain is $D^2\delta^4/(4B)+O(\delta^5)$ in the normalization of (1).

Here we use the prior finite-order comparison of Zhang and Cui, p. 3 equation (4) with $m=3$, specifically its consequence on p. 13,
$$
 c_\delta(d)-c_\delta(0)=\delta^2 d\,[D\delta-Bd+O(\delta^2+\delta d+d^3)]\qquad(0<d\le1). \tag{29}
$$
Its $d$ factor is important at the very smallest diffusivities. The new ingredient is derivative control at the transition. Comparing (29) with (8) at $d=\delta^2$ gives $m_\delta=D\delta^3+O(\delta^4)$ for every amplitude. Thus on $d\ge\delta^2$ the derivative has exactly one zero, by the strict concavity near zero and negativity farther away proved in Section 2. It occurs at $d=(D/(2B))\delta+O(\delta^2)$ by (8). Inserting this value into (29) gives the stated gain. For $0<d\le\delta^2$ equation (29) gives positive gain at most $O(\delta^5)$, so that interval contains neither another global maximum nor a crossing. After the maximum the speed decreases strictly and falls below the inviscid value by $d=1$. Applying (29) first at $2(D/B)\delta$ and then at the crossing yields its location. The conclusion permits other local extrema below $\delta^2$ at exceptional amplitudes.

## 8. An example that misses the quadratic turn

Take $p=(\sqrt2,\sqrt3)$, $f=A_1\cos x_1+A_2\cos x_2$. The full normal $(p,1)$ satisfies a Diophantine inequality since the four algebraic conjugates of any nonzero integral combination have nonzero integer product, with the other three bounded by a constant times the coefficient norm. In two coordinates the difference of squares $2k_1^2-3k_2^2$ gives (4) with $\tau=1$.

For $p^\perp=(-\sqrt3,\sqrt2)$, (11) gives
$$
 p^\perp\cdot\omega_2=3 A_1^2/4-A_2^2/3 .
$$
For equal unit amplitudes this is $5/12$. For $(A_1,A_2)=(2,3)$ it vanishes. Translating both coordinates by $\pi$ takes $f$ to $-f$, so the odd scalar coefficients and their derivatives in $p$ vanish. Interval arithmetic on the fourth-order recursion gives
$$
 -361 < p^\perp\cdot\omega_4 < -360 .
$$
Thus in the first example (6) is bounded by $r^{c/r}$ and in the second by $r^{c/r^2}$, for possibly different positive constants. These are upper bounds for the length of the exceptional set, with no assertion of sharpness.

To reproduce the fourth-order calculation square the inviscid equation as a formal identity,
$$
 2p\cdot DV=C^2-h^2-2\delta C f+\delta^2 f^2-|DV|^2 .
$$
At order $n$ keep the known terms on the right in a polynomial $R_n$, excluding $2h C_n$ where $C_n$ here denotes the coefficient of $\delta^n$. Set $C_n=-\langle R_n\rangle/(2h)$. For $k\ne0$ the gradient coefficient is $k(R_n)_k/(2p\cdot k)$. The script carries the derivative in direction $p^\perp$ with each operation. The exact second-order cancellation and the odd-order zeros follow analytically as above.

### An independent finite check of the speed difference

For the second shear at $\delta=10^{-6}$, a direct residual calculation gives
$$
 1.54794142\times10^{-52}
 < c_\delta(0)-c_\delta(10^{-20})
 < 1.54794146\times10^{-52}.
$$
This comparison at specific parameters does not require knowing whether the amplitude was excluded by the iteration. The loss divided by $\delta^2 d^2$ is consistent with
$$
 \frac{a(0)-a(d)}{d^2}
 =\frac1{2\sqrt6}
 \left(\frac{16}{3+4d^2}+\frac{9/2}{2+d^2}\right).
$$
At $d=1$ the direct normalized loss is between $0.77275569268$ and $0.77275569270$.

Here is the independent certificate. For a real trigonometric polynomial $v$ and trial constant $c$, set $q=p+Dv$,
$$
 W=1+|q|^2,\quad J=W\Delta v-q^T D^2 v\,q,\quad
 P=(c-\delta f)W+dJ,\quad R=W^3-P^2.
$$
Verify $c>5\delta+d\sum_k|J_k|$, so $P/W>0$. Then
$$
 R=W^2(\sqrt W+P/W)(F_d[v]-c).
$$
Since the prefactor is at least one, (3) gives $|c_\delta(d)-c|\le\sum_k |R_k|$. This uses all product modes, including those outside the trial space.

Run `uv run check.py` with Python 3.12 and the embedded dependency. The trial retains $|k|_1\le11$ at $d=0,10^{-20}$ and $|k|_1\le5$ at $d=1$. Starting at $v=0,c=h$ the code iteratively subtracts the nonconstant residual modes divided by $2h^5(i\beta_k+d\alpha_k)$ and adds the mean residual divided by $2h^5$ to $c$. This is the inverse linearization at the unperturbed state. Only the trial generator takes midpoints. The final interval calculation imposes conjugate symmetry, encodes the two Fourier indices by a single polynomial index with base $12N+1$ for radius $N$, and computes the full degree-six residual at 236 bits. The base exceeds the largest coordinate span, so products have no index collisions within a given total grade. The residual norm is below $3\times10^{-61}$ for each of the first two trials. No convergence assumption on the generator enters the bounds.

`formal/Curvature.lean` checks the two scalar Newton inductions, the Cauchy disk multiplier inequality, the excluded-span estimate and the polynomial residual inequality. These are algebraic steps in the proof. The analytic argument, Fourier construction and interval implementation are outside the formalization.

For the three-wave example in Section 7, run `uv run --python 3.12 challenge.py`. This second calculation uses a real trial polynomial $s$ for $H(q)$ with $s>2$ and bounds the original speed error by
$$
 \tfrac13\|W-s^2\|_1+
 \left\|W(s+\delta f-d\Delta v-c)+d\,q\cdot DW/2\right\|_1.
$$
Here the norm sums absolute Fourier coefficients. Indeed $H(q)+s>3$ and $W\ge1$. Both residuals retain all product modes. With $\delta=10^{-7}$ and $d/\delta$ equal to $0.2775$ and $0.2777$, respectively, the scaled gains $(c_\delta(d)-c_\delta(0))/\delta^4$ are within $10^{-10}$ of $3.01440\times10^{-6}$ and $-3.58678\times10^{-6}$. This encloses a positive crossing at one finite amplitude. Uniqueness for sufficiently small amplitudes comes from Section 7.

## 9. Comparison and limits

The fixed-$d$ Fourier expansion and the symmetric all-powers comparison are prior work. Equations (6)–(8) give a simultaneous derivative estimate, including the entire interval down to zero on a quantified set of fixed amplitudes. Their distinguishing feature is which variable is allowed to vary. The normal and shear shape both stay fixed. For related analytic Hamiltonian normalization see [Biasco and Chierchia](https://arxiv.org/abs/2306.13527v1), Section 2, especially Theorem 2.1. Small excluded volume in action space on its own does not control this amplitude slice. For regularity of the effective Hamiltonian with a Laplacian viscosity see [Tu and Zhang](https://arxiv.org/abs/2312.15649v4), Theorem 1.1. In (1) the diffusion matrix itself varies with the gradient.

The exceptional set covers parameters where this particular argument loses its divisor bounds. Its existence neither supplies a violating sequence nor proves that such a sequence is impossible. In particular, the full quantifier in Zhang and Cui's question remains unresolved when $\ell$ is finite. The estimates concern a steady graph model. They do not give a prediction for general three-dimensional turbulent flows.
