## Abstract

Start Brownian motion at a point, stop it at an independent exponential time and read the Green function at the endpoint. What can a single quantile comparison say about the surrounding geometry? On a complete manifold with a Ricci lower bound, we prove monotonicity of a ratio of tail probabilities for the radius inferred from that reading. The shortfall in **one** tail probability bounds the volume lost in every smaller metric ball, with an explicit linear estimate. We also prove linear volume control from the excess volume of a single Green superlevel set measured with any positive eigenfunction of the same spectral parameter. Both orders are optimal. The arguments include dimension two, where the weighted result yields a sharp integral inequality with constant $8\pi$. We require no initial volume bound or information about the topology at infinity.

## 1. One reading of a screened potential

Take a complete connected smooth Riemannian manifold $M^n$ without boundary, $n\ge2$, a point $o$, and
$$
\operatorname{Ric}\ge -(n-1)\kappa^2 g,\qquad \kappa\ge0,\qquad \lambda>0 .
$$
Write $\Delta=\operatorname{div}\nabla$. Let $G=G_\lambda(o,\cdot)$ be the minimal positive Green kernel of $-\Delta+\lambda$, with source of mass one. Use a star for the simply connected space of constant curvature $-\kappa^2$, and $H(r)$ for its radial kernel. Set
$$
r=d(o,\cdot),\qquad b=H^{-1}(G),\qquad b(o)=0,\qquad \Omega_R=\{b<R\}.
$$
Thus the measurement in the abstract needs only the level $H(R)$. The source probability law is $\lambda G\,dV$. Indeed the heat kernel has total mass one by stochastic completeness under the Ricci bound, and integrating it against $\lambda e^{-\lambda t}\,dt$ gives this law. The Brownian generator here is $\Delta$.

Let $A$ be the model sphere area, $V_*(R)=\int_0^R A$, $V(R)=|B_R(o)|$. Define
$$
F(R)=\int_{b>R}\lambda G\,dV,\qquad F_*(R)=-A(R)H'(R),\qquad
\delta(R)=1-F(R)/F_*(R).
$$

**Theorem 1.** The ratio $F/F_*$ starts at one and is nonincreasing. It is identically one in the model. Else it is strictly below one at every positive radius. For every $0<s\le R$,
$$
0\le V_*(s)-V(s)\le
\delta(R)\left(V_*(s)+\frac{F_*(s)}{\lambda H(s)}\right).
\tag{1}
$$
There is a stronger clipped bound. If $\delta(R)<1-F_*(s)$, define $s'$ by $F_*(s')=F_*(s)/(1-\delta(R))$. Then $V(s)\ge(1-\delta(R))V_*(s')$.

The comparison concerns the distribution of the **value** of a potential. A radial-distance tail alone uses a different observation. A particle at a given distance can see very different values along different directions. The theorem allows compact manifolds, where $F$ can vanish for all large radii.

No common factor below one can multiply the whole right side of (1) for every radius. Fix a flat three-torus with $\kappa=0,\lambda=1$ and set $s=R$. The positive minimum of $G$ gives $\delta(R)=1$ eventually, and $V(R)$ is then constant. Since $V_*(R)=4\pi R^3/3$ and $F_*(R)/H(R)=4\pi R(1+R)$, the ratio of the loss to the bound tends to one. This does not imply optimality at a fixed radius.

For the second observation let $N>0$ satisfy $\Delta N=\lambda N$, $N(o)=1$. Denote the regular radial solution on the model with this normalization by $\Phi$. On the model every such $N$ has this spherical average by the radial equation. Define
$$
W(R)=\int_{\Omega_R}N\,dV,\quad
W_*(R)=\int_0^R A\Phi,\quad E(R)=W(R)-W_*(R).
$$

**Theorem 2.** For every $R>0$, $E(R)\ge0$ with equality only on the model. In fact for constants depending only on $n,\kappa,\lambda,R$,
$$
 c\,\delta(R)\le E(R)\le C\,\delta(R),\qquad 0<c\le C<\infty .
\tag{2}
$$
In particular one weighted volume excess controls the ordinary volume deficit of every concentric ball up to that radius via (1). Neither linear order in the resulting volume bounds can be improved to a little-oh estimate, even for rotationally symmetric metrics. In general an exact model ball of a fixed radius does not suffice for equality in either observation.

There are manifolds with no such $N$, including closed manifolds. Theorem 1 has no eigenfunction hypothesis. The constants in (2) are uniform over all the eligible functions on all eligible manifolds. They may depend strongly on the observation radius.

### Earlier comparisons

[Colding, Theorem 3.1](https://arxiv.org/abs/1111.4715) obtained a sharp gradient bound for the Green radius on nonparabolic spaces with nonnegative Ricci curvature. [Mari, Rigoli and Setti, Definition 2.11 and Theorem 2.19](https://arxiv.org/abs/1905.00216) already give the model inverse construction, Lipschitz bound and rigidity under more general curvature bounds for unscreened $p$-Green functions. [Wang, Theorems 1.2–1.5](https://arxiv.org/abs/2611.32756) develops further elliptic identities. For the spherical comparison see [Manea, Theorem 1.1](https://arxiv.org/abs/2512.05467), on closed manifolds of dimension $n\ge3$ with $\operatorname{Ric}\ge(n-1)kg$, $k>0$ and zeroth-order term $n(n-2)k/4$. Here the reference curvature is nonpositive and $\lambda$ is free. In that setting [Kim and Park, Theorem 1.1 and Proposition 2.4](https://arxiv.org/abs/2609.03739) derive an optimal linear **total** volume estimate from an integral gradient gap. Their transfer from an unweighted to a weighted gap is particularly relevant to §5.

[Avetisyan, Theorems 1 and 2](https://arxiv.org/abs/2503.03859) studies radial tails and decay of resolvent kernels. We use the elementary radial comparison in §3. It also implies $F\le F_*$ once $b\le r$ is known. The new claims concern the normalized tail, the explicit inference from one kernel level, and the two-sided transfer to a positive eigenfunction measurement. We give the screened gradient argument we need, without claiming novelty for the inverse-radius method. The sign of the reaction in [Han, Sun, Wang and Zhang](https://arxiv.org/abs/2612.43489) for positive entire solutions of $-\Delta_p u=f(x,u)>0$ differs from the sign away from our pole.

## 2. The screened radius

Let $m=n-1$, $S(r)=\sinh(\kappa r)/\kappa$ with $S(r)=r$ when $\kappa=0$, $c=S'/S$, $h=mc$. Then $A=|\mathbb S^m|S^m$, $c'=\kappa^2-c^2$ and
$$
 H''+hH'=\lambda H,\qquad -AH'\longrightarrow1\quad(r\downarrow0).
$$
The model kernel decreases strictly to zero. Indeed $AH'$ is strictly increasing, and the kernel is positive and integrable. The same facts give $-AH'\to0$ at infinity by integrating the equation using $\lambda\int H A=1$. Write
$$
 a=-H'/H,\qquad B=\lambda/a,\qquad
 D=h+B-c,\qquad P=m\kappa^2+2cB+B'.
$$
We have $a'=a^2-ha-\lambda<0$. If $a$ reached or exceeded the positive root of the right side, that root would continue decreasing, so $a$ would increase strictly above it. The derivative could then never tend to zero and the quadratic growth would force finite-time blowup. Thus $a$ decreases to the positive limiting root, since a nonzero limiting derivative is impossible. In particular $B>0$, $B'>0$ and $P>0$. All these coefficients are bounded outside any neighborhood of zero.

Weak Laplacian comparison $\Delta r\le h(r)$ and $H'<0$ imply $G\ge H(r)$. For example compare with $(1-\epsilon)(H(r)-H(L))$ on $0<r<L$, using the matching principal singularity on a small inner sphere, then let $L\to\infty$ and $\epsilon\downarrow0$. The sign of the singular part at the cut locus is favorable. Thus $b\le r$. Standard local fundamental solution asymptotics give $\limsup_{x\to o}|\nabla b|\le1$. In dimension at least three, the leading kernel and radial derivative agree with the Euclidean ones up to relative $o(1)$, with tangential error of smaller order. In dimension two,
$$
G=-(2\pi)^{-1}\log r+c_o+o(1),\qquad
\nabla G=-(2\pi r)^{-1}\nabla r+o(1/r).
$$
Here $c_o\ge c_*$ by comparison, giving $b/r,|\nabla b|\to e^{-2\pi(c_o-c_*)}$. These local expansions follow by subtracting the leading Euclidean fundamental solution in normal coordinates. Its off-pole error is $O(r^{2-n})$ for $n>2$ and $O(1+|\log r|)$ for $n=2$. A local Dirichlet Green potential of that error is $O(1+r^{4-n}+|\log r|)$ for $n>2$ and continuous for $n=2$, by the usual local kernel bound and splitting at $2r$. Interior estimates on rescaled annuli, subtracting the limiting constant in dimension two, give the gradient errors.

Off a fixed ball, $G$ is bounded by its maximum on the inner sphere, by Dirichlet exhaustion. It tends uniformly to zero at infinity. If $G\le M_0$ on a ball of radius $L$ avoiding the pole, compare it with
$$
 M_0\cosh(\gamma\,d(x,\cdot))/\cosh(\gamma L)
$$
where $x$ is its center and $\gamma^2+m\gamma\max(\gamma,\kappa)\le\lambda$, $\gamma>0$. Laplacian comparison gives a supersolution since $c(t)\tanh(\gamma t)\le\max(\gamma,\kappa)$. Use $L=r(x)/2$ for distant $x$. This also makes $b$ proper. The Cheng–Yau local log-gradient bound applied on small product balls to the positive harmonic function $G(y)\cos(\sqrt\lambda\,v)$ on $M\times\mathbb R$ bounds $|\nabla\log G|$ uniformly away from the pole. Since $a$ has a positive infimum, $z=|\nabla b|^2$ is bounded.

Set $e=1-z$. The chain rule in $\Delta G=\lambda G$ gives
$$
 \Delta b=hz-Be .
$$
Put $T=\nabla^2 b-c(zg-db\otimes db)$ and $Q=(\operatorname{Ric}+m\kappa^2g)(\nabla b,\nabla b)$. Coefficients without arguments at manifold points are evaluated at $b$. Bochner's identity gives the exact square
$$
 \tfrac12\Delta e-D\langle\nabla b,\nabla e\rangle-Pze=-|T|^2-Q .
\tag{3}
$$
Indeed $|zg-db\otimes db|^2=mz^2$ and its contraction with the Hessian is $z\Delta b-\langle\nabla b,\nabla z\rangle/2$. Substitute these two identities and $c'=\kappa^2-c^2$. In particular $\operatorname{tr} T=-Be$.

If $\sup z>1$, take an Omori–Yau maximum sequence for $z$, with the function smoothly cut down around the pole where it stays strictly below that supremum. The Ricci hypothesis suffices. Along that sequence $b$ is bounded away from zero by properness at infinity and positivity off $o$, $|\nabla e|\to0$ and $\liminf\Delta e\ge0$. But $|T|^2\ge B^2 e^2/n$ and $B$ has a strictly positive lower bound there. This contradicts (3). This trace term is useful especially when $\kappa=0$.

Hence $0\le e\le1$. At a zero off the pole the strong minimum principle applied to (3) forces $e\equiv0$ on the connected punctured manifold. In this case gradient lines run back to the pole in length $b$, by properness and unit speed. Thus $b=r$ and $T=0$ gives $\nabla^2 r=c(g-dr\otimes dr)$. Flowing out from small spheres supplies global polar coordinates. Integrating the metric equation with its Euclidean initial limit gives $dr^2+S^2g_{\mathbb S^m}$. This proves rigidity.

## 3. The measured tail and volume

Critical points of $G$ have zero volume. At each, $\Delta G=\lambda G>0$ gives a nonzero second derivative, so the critical set lies locally in a smooth hypersurface obtained by setting a first derivative to zero. This and coarea give local absolute continuity in positive levels for all volume integrals below. For regular levels put
$$
 L_N(u)=\int_{b=u}\frac{Ne}{|\nabla b|}\,dA,\qquad L=L_1 .
$$
Sard's theorem allows use of these expressions almost everywhere. Empty levels have zero integral. Integrating the source equation over $\Omega_u$ gives
$$
 F(u)=-H'(u)\int_{b=u}|\nabla b|\,dA,\qquad
 F'=-\lambda H\left(\frac{F}{-H'}+L\right)=-BF-\lambda HL .
$$
The model solves $F_*'=-BF_*$ with $F_*(0)=1$. Consequently
$$
 \delta(R)=\int_0^R\frac{\lambda H}{F_*}L\,du
          =\int_{\Omega_R}\frac{\lambda G}{F_*(b)} e\,dV .
\tag{4}
$$
The limiting value at zero follows by integrability of $G$. This proves monotonicity and strictness by §2. The argument never divides by $F$.

For comparison let $\mu=\lambda G\,dV$. Then
$$
 \mu\{r\ge s\}\le F_*(s).
\tag{5}
$$
To prove it, solve $(-\Delta_*+\lambda)U=\lambda\mathbf1_{\{r\ge s\}}$ by the model resolvent. The bounded radial solution is $F_*(s)\Phi$ inside and $1-dH$ outside for some $d>0$. Indeed its value at the pole is the model exterior mass, regularity gives the inner solution and the bounded outer solution has only the decaying homogeneous component. The derivative is continuous at $s$, and $(A\Phi')'=\lambda A\Phi$ gives strict increase. Thus $U(r)$ on $M$ is a nonnegative weak supersolution by Laplacian comparison, including across $s$ and the cut locus. Comparing with the Dirichlet potentials on an exhaustion and evaluating at $o$ proves (5).

Since $b\le r$, the identity $1/H(b)=\int_0^b(1/H)'(u)\,du$ gives
$$
\begin{aligned}
 \lambda V(s)
 &=\int_0^s (1/H)'(u)\,\mu\{b>u,\ r<s\}\,du\\
 &\ge\int_0^s (1/H)'(u)\,[(1-\delta(R))F_*(u)-F_*(s)]_+\,du .
\end{aligned}
\tag{6}
$$
For the model at $\delta=0$ equality holds. Drop the positive part and subtract from the model expression. Integration by parts gives
$$
 \int_0^s (1/H)' F_* = F_*(s)/H(s)+\lambda V_*(s),
$$
which proves (1) with Bishop comparison. Keeping the positive part instead gives the model expression at $s'$ times $1-\delta(R)$ when $s'$ exists. This proves Theorem 1.

## 4. A weighted observation

For a positive $N$ as in Theorem 2, Green's second identity on $\Omega_u$, including the unit source, gives
$$
 -H'(u)\int_{b=u}N|\nabla b|\,dA=1-\lambda H(u)W(u).
$$
The second term uses $\int_{\partial\Omega_u}\partial_\nu N=\lambda W(u)$ and the constant boundary value of $G$. In particular $W(u)\le1/(\lambda H(u))$ by continuity. Coarea now yields
$$
 W'=\frac1{-H'}-BW+L_N,\qquad
 E(R)=F_*(R)\int_{\Omega_R}\frac{N}{F_*(b)}\,e\,dV .
\tag{7}
$$
Indeed the model has $L_N=0$, both volumes vanish at zero and $F_*'=-BF_*$. This proves the sign and rigidity in the second theorem. Equations (4) and (7) weight the same defect by two quite different functions. Bounding $N$ near the pole cannot by itself account for the singular factor $G$ in (4).

### Local control obtained from the observation

Below, constants may change and depend only on the four parameters in (2). Put $J=\int_{\Omega_R}e\,dV$. We first show that if either $\delta(R)$ or $E(R)$ is sufficiently small, then
$$
 |B_1(o)|\ge c_0>0,\qquad \Omega_R\subset B_{C_0}(o).
\tag{8}
$$
For small $\delta(R)$ use (1) at $s=\min(1,R)$. For small $E(R)$ choose a fixed $t<R$ so small that $a(t)$ exceeds twice the uniform log-gradient bound for $G$ on $r\ge1$. Then $z\le1/4$ on $\Omega_t\setminus B_1$. By (7) its $N$-weighted volume is at most $4E(R)/(3F_*(R))$, while $W(t)\ge W_*(t)>0$. The same product argument as in §2 gives $|\nabla\log N|\le C$ everywhere, so $N\le e^C$ on $B_1$. This proves the first part of (8).

For clarity, the heat estimates used with this lower bound are the classical Li–Yau Gaussian upper bound at times $0<t\le1$, in the form
$$
 p_t(x,y)\le
 \frac{C\exp(-d(x,y)^2/(Ct))}
 {\sqrt{|B_{\sqrt t}(x)|\,|B_{\sqrt t}(y)|}},
$$
and on-diagonal monotonicity and semigroup Cauchy–Schwarz for $t\ge1$. Bishop relative comparison based at points within a fixed distance of $o$ now bounds the displayed prefactor by $Ct^{-n/2}$ there. Integrating against $e^{-\lambda t}$ gives a uniform bound on $r=1$, hence on $r\ge1$ by exhaustion, and for $r<1$ gives
$$
 G\le C r^{2-n}\ (n>2),\qquad G\le C(1+|\log r|)\ (n=2).
\tag{9}
$$
The exterior cosh barrier in §2 proves the second part of (8). In particular $N$ is bounded above and below by uniform positive constants throughout $\Omega_R$. From (4) and (7),
$$
 E(R)\asymp J,\qquad cJ\le\delta(R)\le C\int_{\Omega_R}G e\,dV .
\tag{10}
$$
The comparison signs here mean bounds by fixed positive multiples. If neither observation is small, (2) already follows from $\delta\le1$ and $E\le 1/(\lambda H(R))$ together with their positive lower bounds.

## 5. Paying for the pole

We prove $\int_{\Omega_R}Ge\le CJ$ under (8). This is the remaining implication in (2). We include details because an uncontrolled concentration of the error near the pole could otherwise destroy a linear estimate.

### Dimensions at least three

Near the pole, uniformly by (9), $c_1 r\le b\le r$ with $c_1>0$. Also $b$ small forces $r$ small, by the bound away from the pole. Here $c(b)=1/b+O(b)$, $B(b)=O(b)$ and $B'=O(1)$ by the radial equation and principal asymptotics. Thus $P=O(1)$.

Test (3) with a nonnegative function $\phi(b)$ supported in $0<b<R$, put $p=\phi'+2D\phi$, and integrate twice by parts. The exact identity is
$$
 \int e\{z(p'+hp-2P\phi)-Bep\}
   +2\int\phi(|T|^2+Q)=0 .
\tag{11}
$$
Use $\phi=b^{4-n}$ up to a small fixed $s$, cut off smoothly to zero by $2s<R$. To justify the singular test, first multiply by a cutoff vanishing below $\epsilon$ and equal to one above $2\epsilon$ with derivatives of orders $O(\epsilon^{-1})$, $O(\epsilon^{-2})$. The first integral's inner transition is $O(\epsilon^2)$ by $b\asymp r$, $0\le e,z\le1$ and Bishop comparison. Use Fatou on the nonnegative second integral. Now
$$
 p=n b^{3-n}+O(b^{5-n}),\quad
 p'+hp-2P\phi=2n b^{2-n}+O(b^{4-n}),\quad Bp=O(b^{4-n}).
$$
The derivative expansion follows directly from $c'=\kappa^2-c^2$ and the bound on $B'$. We get
$$
 \int_{b<s}b^{2-n}ze+\int_{b<s} b^{4-n}|T|^2
 \le C s^2\int_{b<s} b^{2-n}e + C_s J ,
\tag{12}
$$
with $C$ independent of sufficiently small $s$. Here and below $C_s$ can also depend on $s$. The factor $z$ on the left may vanish. We cannot simply cancel it.

We show that on an annulus $U_t=\{t<r<2t\}$ of small radius,
$$
 \int_{U_t}e
 \le C\int_{c_2t<r<4t}(ze+t^2|T|^2)
\tag{13}
$$
for fixed $c_2>0$. We use local doubling and the weak ball Poincaré inequality $\int_B|v-v_B|^2\le C\,\operatorname{rad}(B)^2\int_{2B}|\nabla v|^2$ on these scales. These are the usual Ricci lower bound estimates, with $v_B$ the average. The inequality also follows by integrating squared differences over pairs, applying Cauchy–Schwarz along minimizing segments, splitting them in half and using radial Jacobian comparison on the farther half from each endpoint. Such segments stay in $2B$.

Fix $x\in U_t$. Along its minimizing segment to $o$ take $y$ at radius $c_1t/4$, decreasing $c_1$ to at most one. Join $x$ to $y$ by a chain of balls of radius $\rho=c_1 t/100$ with centers spaced by at most $\rho/2$ along the segment. There are boundedly many. The averages of $b$ on the endpoint balls differ by at least $c_1t/2$ by the Lipschitz estimate and the pointwise bounds at their centers. Thus one neighboring pair differs by at least $c_3 t$. For any pair, both averages differ from the average on the concentric double of the first ball by at most
$$
 C t\left(\frac1{|4B|}\int_{4B}|\nabla b|^2\right)^{1/2}
$$
by doubling and Poincaré. Hence some fourfold ball has average $z\ge c_4>0$.

Let $\bar e$ be the average on the starting ball. The same chain calculation for $e$ and Poincaré on the selected fourfold ball give
$$
 \int_{4B}|e-\bar e|^2
 \le C t^2\int_{\mathcal U}|\nabla e|^2 ,
$$
where $\mathcal U$ is the union of the eightfold balls. Indeed telescope the differences of consecutive averages, including the last change of radius, and use comparability of all their volumes by doubling. Since $0\le e\le1$,
$$
 |B(x,\rho)|\bar e^2\le C\bar e^2\int_{4B}z
 \le C\left(\int_{4B}ze + t^2\int_{\mathcal U}|\nabla e|^2\right).
$$
Poincaré once more bounds the starting ball's integral of $e^2$ by the same right side. Finally $e=e^2+ze$ and $\nabla e=-2T(\nabla b,\cdot)$, so $|\nabla e|^2\le4|T|^2$. A bounded number of such starting balls covers $U_t$ by doubling. All eightfold balls stay in $c_2t<r<4t$ for $c_2=c_1/10$. This proves (13).

Multiply (13) by $t^{2-n}$ and sum over dyadic radii with $4t<s$. The enlarged annuli overlap a bounded number of times. Use $b\asymp r$ and bound the remaining part of $\{b<s\}$, where $r$ is at least a fixed multiple of $s$, by $C_s J$. Thus
$$
 \int_{b<s} b^{2-n}e
 \le C\left(\int_{b<s} b^{2-n}ze+\int_{b<s} b^{4-n}|T|^2\right)+C_sJ .
$$
Choose $s$ uniformly small and absorb using (12). Since $H(b)\le Cb^{2-n}$ there and is bounded elsewhere, the required estimate follows.

### Dimension two

Now $D=B=O(b(1+|\log b|))$, $|B'|+P\le C(1+H)$ near zero. Write $q=\exp(-\int_0^b B)\,e$. Equation (3) implies on $\Omega_R$
$$
 0\le q\le1,\qquad \Delta q\le C_1(1+G)q.
\tag{14}
$$
Indeed the coefficient after the product rule is $2Pz+(B^2-B')z-B\Delta b$. The inequality extends distributionally over the pole. One can first use smooth logarithmic cutoffs in normal radius rising from zero to one on $\epsilon^2<r<\epsilon$, with $L^1$ norms of the gradient and Laplacian tending to zero. For the latter, in dimension two $\Delta\log r=O(1)$ in these coordinates and the term with two cutoff derivatives has integral $O(1/|\log\epsilon|)$. Boundedness of $q$ and local integrability of $G$ suffice.

Use a second resolvent to compensate the logarithmic singularity. For $L>\lambda$ set
$$
 U_L=\frac{G_\lambda-G_L}{L-\lambda},\qquad (-\Delta+L)U_L=G .
$$
It is nonnegative and bounded, continuous across the pole, and $\|U_L\|_\infty\to0$ uniformly under (8). To see this, integrate the heat kernel against $(e^{-\lambda t}-e^{-Lt})/(L-\lambda)$. On $r\le1$ the kernel is bounded by $C/t$ for $t\le1$ and by $C$ later. The multiplying factor is at most $t e^{-\lambda t}$ and tends pointwise to zero. On $r\ge1$ use $G/(L-\lambda)$. Choose a fixed $L$ with $2C_1\|U_L\|_\infty\le1/2$ and put $\psi=2\|U_L\|_\infty-U_L$.

Test (14) with $\chi(b)\psi$, where $0\le\chi\le1$ is smooth, one up to $R/3$, zero from $2R/3$ on. This test is legitimate by local elliptic regularity, since $G$ belongs locally to every finite $L^p$ and $U_L$ can be approximated in $W^{2,p}$ by smooth functions, preserving nonnegativity of the test by the positive margin in $\psi$. The transition terms are uniformly bounded. Indeed there $r\ge R/3$, both kernels are bounded by $H(R/3)$, and the product gradient estimates from §2 apply also with the fixed parameter $L$. Since $\Delta\psi=G-LU_L$, this gives
$$
 \tfrac12\int \chi(b)Gq\le C\int_{\Omega_R}q .
$$
On $\Omega_R$, $q\asymp e$ and the omitted region has bounded $G$. This finishes the transfer and proves (2).

## 6. Sharp order, and information beyond the ball

For fixed $R$ take a smooth nonnegative nonzero $\chi$ supported inside $(R/4,R/2)$. Consider the smooth warped metric $dr^2+f_\tau^2 g_{\mathbb S^m}$ with
$$
 f_\tau''=\kappa^2 f_\tau-\tau\chi,\qquad
 f_\tau(0)=0,\quad f_\tau'(0)=1.
$$
For small $\tau>0$, the formula $f_\tau=S-\tau\int_0^r S(r-u)\chi(u)\,du$ gives $f_\tau'>0$ globally. Indeed the integral of $S'$ here is at most $S'(r)\int\chi$. Also $(f_\tau'^2-\kappa^2 f_\tau^2)'=-2\tau f_\tau'\chi\le0$. Thus radial and tangential sectional curvatures are at least $-\kappa^2$. The volume loss at $R$ has strictly positive first derivative at zero.

Both observation gaps are $O(\tau)$. Here are details addressing the boundary at infinity. Beyond the support, $f_\tau$ is a positive multiple of a translate of $S$ with parameters smooth at zero, by $f_\tau'^2-\kappa^2 f_\tau^2>0$. There the decaying solution is a multiple of the same translate of $H$. Propagate back across the fixed compact perturbation by the radial equation. In the unchanged inner interval expand in $H,\Phi$. The coefficient of $H$ is one at $\tau=0$ with the exterior normalization just used, so division by that coefficient enforces the source and depends smoothly on $\tau$. The solution is the minimal kernel by uniqueness with decay. It is radial and strictly decreasing by the integrated radial equation. The radius at level $H(R)$ depends smoothly on $\tau$ by $H'(R)<0$. The flux formula in §3 and integration of the regular radial positive eigenfunction, propagated from $\Phi$, give the asserted orders. Together with (1)–(2) this proves sharpness of the powers.

If the bump is instead placed beyond $2R$, the ball of radius $R$ is exactly the model ball. The manifold as a whole differs, so both observation gaps at $R$ are strictly positive. This explains why a global conclusion from one potential level does not contradict the existence of exact local model patches.

## 7. A sharp surface integral

On any complete surface with Gaussian curvature at least $-1$, for every positive $\Delta N=2N$, with no normalization required,
$$
 8\pi\int_M G_2(o,x)^2 N(x)\,dV(x)\ge N(o).
\tag{15}
$$
Equality holds precisely on the hyperbolic plane among eligible examples. The left side can be interpreted in the extended sense. Indeed layer integration with $2t\,dt$ over $G_2>t$ uses (7) at $R=H^{-1}(t)$ and reduces the calculation to the model. Normalize $N(o)=1$. Set $u=\cosh r$, $\ell=\operatorname{arccoth}u$ and $Q_0=u\ell-1$. Direct substitution and the pole flux give $H=Q_0/(2\pi)$ and $\Phi=u$. Thus the model left side equals $4\int_1^\infty u Q_0^2\,du$. With $P_0=(u^2-1)\ell-u$ we have
$$
 \frac{d}{du}\left(\frac{P_0^2}4+\frac{(u^2-1)\ell^2}2\right)=uQ_0^2 .
$$
The endpoint values are $1/4$ and $1/2$. This proves (15). The same layer argument gives other sharp coefficients. In the flat model in dimension two, take $N(x)=\exp(\sqrt\lambda\,x_1)$, since its spherical average is the required $\Phi$. Integrating two heat kernels at times $s,t$ against this exponential gives $(4\pi(s+t))^{-1}\exp(\lambda st/(s+t))$ by completing the square. With the screening factors and the variables $s+t$ and $v=s/(s+t)$, the model integral of $G^2 N$ is
$$
 \frac1{4\pi\lambda}\int_0^1\frac{dv}{1-v(1-v)}
 =\frac1{6\sqrt3\,\lambda}.
$$
In dimension three let $\alpha=\sqrt{\lambda+\kappa^2}$. The model eigenfunction is $\sinh(\alpha r)/(\alpha S(r))$. Substitution of the kernel in §8 gives the sharp lower bound
$$
 \frac1{8\pi\alpha}\int_0^\infty
 \frac{e^{-\alpha r}-e^{-3\alpha r}}{S(r)}\,dr ,
$$
equal to $\log(3)/(8\pi\sqrt\lambda)$ for $\kappa=0$. These statements use $N(o)=1$. They are strict away from the respective models.

## 8. Checks and limitations

The two measurements refer to a unit point source, the minimal positive kernel and a fixed screening parameter. The constants in (1) are explicit. We make no optimal coefficient claim for (1) or (2). A finite or noisy sample of the endpoint law would require its own uncertainty bound. Neither theorem estimates tracer concentration from laboratory observations.

The first computational check uses the dimension-three radial formula
$$
 H_\kappa(r)=
 \frac{\exp(-\sqrt{\lambda+\kappa^2}\,r)}{4\pi S(r)}
$$
and compares spaces of strictly larger curvature to the chosen model. It recomputes both gaps by matching values and fluxes, checks the clipped estimate, and follows the first-order limit. It also treats a compact sphere where the endpoint tail stops altogether. An independent radial integration on perturbed surfaces compares the fluxes with (4) and (7). It also checks the example with an unchanged inner ball and verifies the planar constant by Bessel quadrature. The last program tests (15) on a nonradial family. These tests do not prove the manifold comparisons.

For the latter test use the complete strip metric $d\rho^2+d(\rho)^2d\sigma^2$ on $\mathbb R^2$, where $d^2=(1+\beta\cosh(2\rho))/2$ for $0<\beta\le1$. The curvature is $-1+(1-\beta^2)/(4d^4)$ and $N=d\cosh\sigma$ satisfies $\Delta N=2N$. This example is motivated by a spatial section of a Janus wall. The calculation concerns the scalar kernel alone. It makes no claim about a gravitational response with additional fluctuating fields.

With pole at $(0,0)$, parity lets us replace $\cosh\sigma$ by $e^\sigma$ in the integral. Set $dy=d\rho/d$. In conformal coordinates Fourier transformation in $\sigma$ after multiplication by $e^{\sigma/2}$ gives the one-dimensional operator
$$
 -\partial_y^2+2d^2+(k+i/2)^2 .
$$
The shift is harmless since $2d^2\ge1$ gives exponential decay in the strip direction at every rate below one, for instance by the heat kernel comparison with $-\partial_y^2-\partial_\sigma^2+1$ on the plane. The decaying solution at the right end has leading order $e^{-2\rho}$. Its logarithmic derivative and the integral of its squared magnitude with weight $d^2\,d\rho$ are propagated to zero. The jump in the derivative fixes the normalization. The script compares two truncations and quadrature orders, with a leading large-frequency tail correction. The reported integral ratios are numerical estimates.

The Lean file checks finite algebra used in the Bochner calculation, monotonicity, the volume estimate and transfer. Curvature comparison, elliptic estimates, limiting arguments and the differential identities as statements about smooth functions remain in the written proof.
