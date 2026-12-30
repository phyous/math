# Referee note on the leading explicit spins

**Recommendation.** I found no counterexample for formal, coefficientwise PN fluxes at fixed \(0<e<1\) and fixed \(|q|<1\), in the stated unshifted special-function basis. The missing step in the fixed-spin route is the first singular pivot at frequency order \(2\ell+1\). The quartic calculation alone cannot justify extrapolation. Below is a proposed repair independent of the MST matching constants. It also yields a common denominator for the tests through \(v^{45}\). The repair is an internal argument for review.

## 1. Remove the singular pivot before expanding

Use the equations and the two residuals of [the fixed-spin derivation, §§1–3](../../fixedproof/fixed-spin.md). Let \(N=2\ell+1\). Deform the first two coefficients of \(\lambda\) as in [matching.md](../../matching.md) and take \(0<|L-\ell|=\rho<1/4\). Higher angular coefficients may retain their physical values. The isolated angular eigenvalue is analytic near zero spheroidicity by bounded analytic perturbation at fixed \(m\).

Put \(\theta=i\omega,\ t=r-M,\ h^2=M^2-a^2\) and
\[
 Z=\theta t,\quad \mu=M\theta,\quad \alpha=a\theta,\quad
 D_*=Z^2-\mu^2+\alpha^2,\quad \beta=im\alpha-2\mu^2.
\]
Seek \(P=p(Z),\ Q=\theta u(Z)\) with \(p(0)=1\). Write \(c=6-4\mu,\ V=(\nu-2+2\mu)(\nu+3-2\mu)\), \(g=V+4-\lambda-10\mu-10Z\).
The two exact zero residuals, after dividing the second by \(\theta\), are
\[
\begin{split}
 D_*p''+(cZ+2\beta)p'+2V(Zu+D_*u')-2D_*(p'+Vu)+gp&=0,\\
 2p'+D_*u''+[(4-c)Z-2\beta]u'-(c-2)u
 -2[p+D_*u'-((c-2)Z+2\beta)u]+gu&=0.
\end{split} \tag{1}
\]
Collect the first constant equation, then rows \(d\ge1\) at powers \(d,d-1\) respectively, dividing both by \(d^2\). On the space of \(\nu\) and coefficient pairs \((p_d,u_{d-1})\) summable with weights \(R^d\), \(R>0\) fixed, this is a bounded analytic map on bounded neighborhoods. All shifts are finite and the derivatives cost at most \(O(d^2)\).

At \(\mu=\alpha=0\) the constant equation fixes \(\nu=L\), with derivative \(2L+1\). With \(\nu\) fixed the remaining linear system is lower bidiagonal. Its diagonal blocks are
\[
 d^{-2}
 \begin{pmatrix} d(d+5)&2d(L-2)(L+3)\\2d&d(d-5)\end{pmatrix},
 \qquad \det=1-(2L+1)^2/d^2.
\]
Their inverses are uniformly bounded on the circle. The subdiagonal is \(O(1/d)\). After diagonal inversion the \(k\)-th power of the subdiagonal has norm at most \((C R)^k/k!\). Hence the base solution exists and the derivative, including the bounded extra \(\nu\) column, is invertible. The analytic implicit-function theorem gives convergent \(p,u,\nu\) for small \(\mu,\alpha\), uniformly on the circle. In particular, all Taylor coefficients at homogeneous degree \(j\) are polynomials in \(M,a\) of degree \(j\) after restoring \(\theta\). The triangular recursion at fixed \(t\) gives \(\nu=L+O(\theta^2)\) and agrees with the earlier construction. Every coefficient of fixed-\(t\) order \(j<N\) extends holomorphically to \(L=\ell\) because its largest descent index is \(j\). No such assertion is needed at \(j=N\).

Insert the same Gauss seed \(F\) as in the fixed-spin derivation. Then \(H=PF+Q(t^2-h^2)F'\), with this prime denoting a \(t\) derivative, solves the full equation. Its value at the outer horizon is \(p(\theta h)\to1\). It therefore has the physical ingoing condition for real small positive \(\omega\). This argument constructs a solution out to any fixed sufficiently small \(X=\omega r>0\).

## 2. Normalize at a finite wave radius

Rescale \(H\) by the Gauss growing multiplier
\[
 S=(2h)^{-A}\Gamma(B)\Gamma(C-A)/[\Gamma(C)\Gamma(2\nu+1)],
 \quad A=2-\nu-2\mu,\quad B=3+\nu-2\mu,\quad
 C=3-2\mu+(ima-2M^2\theta)/h.
\]
Include the elementary prefactor of [§1](../../fixedproof/fixed-spin.md) with the primitive there. Call the resulting radial solution multiplied by \(\omega^{\nu+2}\) \(\mathcal R\). The factors \(r^{2\mu}\) from the Gauss wave and \(r^{-2\mu}\) from the elementary prefactor cancel. With \(Y=1/r\) one obtains on the circle
\[
 \mathcal R=X^{\nu+2}\big[G(Y,X)+(2hY)^{2\nu+1}J(Y,X)\big]. \tag{2}
\]
Here \(G,J\) are ordinary analytic series at \(Y=X=0\) at fixed spin. This follows directly from the two convergent Gauss connection series in \(2h/(t-h)\), (1) and the elementary factors. Radial Euler derivatives preserve this form. The two series can have poles in the regulator when expanded. Their individual integer limits are unnecessary.

Let \(U\) be the outgoing wave in \(X\), normalized to \(e^{iX}X^{3+2iM\omega}\) at infinity. Its value and derivative at a fixed small \(X_0>0\) are analytic in \(M\omega,a\omega,L\). To see this, divide by the displayed leading wave. The residual equation is \((If')'=-I\,O(X^{-2})f\) with
\[
 I=e^{2iX}X^{6+4iM\omega}/[X^2-2M\omega X+(a\omega)^2].
\]
Integrate twice towards \(X+i\infty\) with \(f\to1\) there. The factor \(I(X+is)/I(X)\) is bounded by a polynomial in \(1+s\) times \(e^{-2s}\), uniformly for large \(\Re X>0,\ \Im X\ge0\). Thus the integral operator on bounded functions has norm \(O(1/\Re X)\) and the Neumann solution is analytic. The same estimate after subtracting successive inverse powers gives the outgoing expansion on the positive real axis. Ordinary ODE continuation covers \([X_0,\Re X]\).

Use the Wronskian \(W_X\) divided by \(X^2-2M\omega X+(a\omega)^2\), evaluated at \(X_0\). The kernel is \(\mathcal R/W_X(\mathcal R,U)\) up to the common unit phase \((2M\omega)^{2iM\omega}\). At zero parameters the growing solution is
\(X^{L+2}e^{-iX}{}_1F_1(L+3;2L+2;2iX)\). Its incoming coefficient
\[
 B_L=\Gamma(2L+2)(-2i)^{-L-3}/\Gamma(L-1)
\]
is zero-free in the disk and gives \(2i B_2=-15/2\).

For clarity, Rouché's theorem is applied to the **horizon-normalized** wave with \(H(r_+)=1\), scaled by \(\omega^{L+2}\). This wave is holomorphic throughout the disk by the horizon Frobenius recursion. On the circle its Wronskian tends uniformly to \(2iB_L/S|_{\omega=0,\nu=L}\), since \(p(\theta h)\to1\) and \(\omega^{\nu-L}\to1\). The limit is analytic and zero-free throughout the disk. Hence the physical quotient has no poles there at sufficiently small frequency. Its value at the integer is the constant Laurent coefficient of the contour expression. This avoids assuming holomorphic continuation of the separately constructed \(\nu\) across the disk.

## 3. Spin and logarithm exclusions

Set \(M=1\) for counting. For a term \(Y^p X^j\) in the stripped kernel \(X^{-\ell-2}\mathcal R/W_X\), the numerator degree in \(q,\kappa\) is at most \(p\), before reducing \(\kappa^2=1-q^2\). Count the noninteger branch power in (2) as \(N\) followed by an exponential of logs. The precise reasons are as follows.

* Each \(M\theta,a\theta\) costs \(YX\). Each length in the radial translation, prefactor and inverse-radius series costs \(Y\). In particular the apparently dangerous primitive is \((2h)^{-1}\log[(t-h)/(t+h)]=-\sum_{n\ge0}h^{2n}/[(2n+1)t^{2n+1}]\). At the fixed matching point a power of \(\omega\) also costs \(YX\). Inversion is allowed since the leading Wronskian is spin-independent.
* Use the two terms in [the paired formula (3)](../../fixedproof/fixed-spin.md) separately on the circle. At \(k\ge N\), each degree-\(k\) polynomial in \(z=1+imq/\kappa-2\theta/\kappa\) is accompanied by \(\kappa^k\). The only nonpolynomial dependence besides logs is
\(\Gamma(z+\delta/2)/\Gamma(z-\delta/2)\), \(\delta=2(\nu-\ell)\). Its Taylor coefficients in \(\delta\) and the shift of \(z\) use precisely the unshifted polygammas. Every inverse \(\kappa\) left in a denominator costs an extra \(\theta\) with no spin in its numerator.
* The analytic expansions converge uniformly on the circle for small \(X,Y\). At each requested PN order one can truncate with a margin for \(\Re(L-\ell)\) in each branch. The second branch has strictly positive minimum exponent \(N-2\rho\), so only finitely many powers from Wronskian inversion are needed. In each retained coefficient the recurrence has only finite-order poles in \(L-\ell\). This last fact also follows from (1) by Taylor inversion in \(\mu,\alpha\). In the base bidiagonal inverse the resonant diagonal can occur at most once along a descending path. Laurent extraction adds logs and preserves degree.

Thus ordinary terms have grade at least \(j\), since \(Y=O(v^2), X=O(v)\) on hard modes. At fixed radius, (2) stripped by \(X^{\nu+2}\) has no regulator poles through frequency order two by (1) and the regular Gauss formula. This statement follows also by combining each pair before taking the integer limit.

One small point is essential for the **far** normalization. The coefficients of \(Y^p\) in \(G\) for \(p\le2\) are regular in \(L\) even at fixed \(X_0\). Indeed the Euler pivot in the original radial equation for \([Y^p X^j]G\) is
\[
 d(d+2L+1),\qquad d=j-p .
\]
All source terms come from earlier \((p,j)\), ordered first by \(p\) then \(j\). The second branch is disjoint on the contour. The pivot \(d=0\) uses the chosen growing normalization at fixed-radius order \(j=p\le2\), already regular by (1) and the unpaired Gauss terms \(p<N\). The other resonance \(d=-N\) is impossible. Induction proves regularity. The maximum principle applied coefficient by coefficient transfers convergence on the contour to \(X_0\) in the disk. Thus the inverse incident coefficient through quadratic frequency order introduces no frequency log. This step avoids deducing regularity of a fixed-\(X\) quantity directly from a finite fixed-\(r\) expansion.

At fixed radius the first frequency log after removing the common phase is therefore the static wave times \([\omega^2]\nu\,\omega^2\log|\omega|\). For \(\ell=2\) this gives \(-428\omega^2\log|\omega|/105\) in the squared wave. On a precession mode \(X=O(v^3)\) at fixed \(z=qv\), and \(Y^p X^j\) has weight at least \(p+3j\). For \(j\ge4\) this exceeds ten. At \(j=3,p\le1\) the regularity just proved for the growing series excludes regulator logs, and \(\nu-L\) costs at least \(Y^2\). Only the quadratic log contributes at weight ten. With the multipole and source factors of [the precession note](../../soft/README.md), the unique mode pair at weight \(20+2a_{\rm obs}\) is \((2,\pm2,\mp2)\). The nonvanishing proof by the final summand's 2-adic valuation is sound. The remaining projection, Fourier summation at fixed PN order and four tie cases follow the cited source and [combined rule](../../family/combined.md). This conclusion concerns formal PN coefficients. Uniform control of the unexpanded flux in mode number or at extremality is outside the argument.

For ordinary grades zero and one only \(\ell=2,\ j\le1\) survive. At the integer the static Gauss seed is one. Every nonconstant inverse-radius term at linear frequency contains \((A)_k=O(M\theta)\), including the divided pairs with \(k\ge5\). This costs at least one spin degree and excludes both spin functions and radial logs from these grades. The factor \(p=1+5\theta t/3+\cdots\) combines with the elementary exponential. The regular far order \(p=1\) just established permits the Kummer connection of [§5](../../fixedproof/fixed-spin.md), giving the multiplier \(1+2iX/3+5ma\omega/9\) of the static oblate wave. This checks the precise projection needed for the local moments.

## 4. A common denominator through both transition sweeps

An inverse power \(\kappa^{-s}\), \(s>0\), costs at least \(2N+3s\) velocity powers. It comes from \(s\) shifts of the gamma ratio and at least one second branch. The incident denominator costs at least \(3N+3s\). Products containing multiple insertions pay each separate branch cost.

In fact the near minimum increases to \(2N+3s+3\). With at most two extra powers of \(v\), the only other factors have fixed-radius frequency order at most two after removing the \(s\) shifts. They cannot provide a regulator pole. Differentiating the gamma ratio at least once in \(z\) gives a factor \(\delta\) because the ratio is identically one at \(\delta=0\). This cancels \(1/\sin(\pi\delta)\) in the paired expression. What remains includes \((A)_k\), \(k\ge N\), which vanishes at \(\omega=0,L=\ell\). Its first nonzero physical order costs an additional \(\omega\). The conclusion holds termwise with bare polygamma symbols. A radial derivative cannot change the cost.

Consequently \(\kappa^{10}\) clears all denominators through \(v^{45}\), since \(s=11\) would cost at least \(10+33+3=46\). The same reasoning gives \(s\le2,3,9\) at \(v^{19},v^{23},v^{41}\), respectively. The maximal total numerator degree after clearing \(\kappa^{10}\) at order \(v^D\) is at most
\[
 10+\max\big(\lfloor D/2\rfloor,\ D-20-2a_{\rm obs}\big).
\]
Equality can only use the ordinary grades zero and one or the unique minimal-weight precession log. Both are free of odd \(\kappa\), so an opposite-parity extraction loses at least one degree as required by [transition.py](../../full/transition.py). These bounds address interpolation in characteristic zero and its good reductions. They do not certify the solver, good reduction at every intermediate division or rational reconstruction outside a specified height bound.

## Independent checks

Run `python3 check.py` here. The script substitutes a bivariate expansion into the original radial equation without importing the project solvers. Exact arithmetic checked the fixed-wave Kummer series through index 22, the spin cancellation in the quadratic exponent for multipoles 2–5 and the vanishing static obstruction at quadrupole index five. The next obstruction yields the coefficient of \(\omega r^{-5}\log r\) relative to the leading wave,
\[
 -\frac{8}{15}mq\,(\kappa^2+m^2q^2)(4\kappa^2+m^2q^2),
\]
independently of the free static decaying coefficient. This tests the opposite log sign to the digamma coefficient of the fixed-spin calculation. It does not test the full flux.
