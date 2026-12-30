# Horizon matching for the two highest-spin grades

This concerns the **infinity** transfer kernel of spin −2 with the Wronskian convention of arXiv:2611.30437. It is a statement about coefficients in a weak-field expansion, without assuming a physical black hole with `|q|>1`. The explicit spin powers are those of the paper, with log κ and the polygammas at arguments \(1\pm i m q/\kappa\) regarded as separate symbols. Taylor expansion of those symbols at \(q=0\) would answer a different question.

## Result

Let \(v=p^{-1/2},\ q=a/M,\ A=qv^2\). At fixed scaled radius \(rv^2/M\) and \(M\omega/v^3\), the two grades 0 and 1 (order in v minus twice the explicit spin power) of the incident-normalized homogeneous kernel are obtained by the **regular flat oblate** solution. No separate horizon-response term, no polygamma and no log κ contributes to these grades. This holds coefficient by coefficient in the formal series in A. The result includes radial derivatives, with the usual radial dimensions factored out.

For the quadrupole, writing \(X=\omega r,\ c=a\omega\), it gives
\[
 \frac{R^{\rm in}}W =
 -\frac{2}{15}X^4 (1+a^2/r^2)^2
 \left(\frac{r-ia}{r+ia}\right)^{m/2}
 \left(1+\frac{2i}{3}X+\frac59 m c\right)
 +X^4 O_{\rm grade}(2).
\]
The fractional power is expanded from 1 at \(a/r=0\). The phase here uses \(r_* =r+2M\log(r/(2M))+o(1)\) at infinity. An overall constant unit phase does not affect the mode flux.

## Nonsingular bookkeeping

Use Sasaki & Tagoshi, [gr-qc/0306120](https://arxiv.org/pdf/gr-qc/0306120), equations (95)–(106), (119)–(126), (132)–(149), abbreviated ST. Set
\[
 D=M\kappa,\quad y=D/r,\quad b=D\omega=yX,\quad
 d=M/D,\quad h=a/D,\quad t=i m h,\quad
 \epsilon=2bd,\quad T=-i\tau=t-2i b d^2.
\]
Then \(c=bh,\ \hat z=\omega(r-r_-)=X[1+(1-d)y]\).
Expand first for physical subextremal q. A monomial \(y^N b^K X^P d^J h^j\) has ordinary v-order \(2N+3K+P\) and spin factor \(q^j\kappa^{N+K-J-j}\). We use nonnegative \(N,K,P,J,j\), after removing the universal \(X^{\ell+2}\) and keeping logarithms separately. Below we show
\[
 j\le N+K,\qquad J>0\ \Longrightarrow\ j<N+K. \tag{1}
\]
This bound also applies before rationalizing any inverse powers of κ. Reducing nonnegative powers of κ by \(\kappa^2=1-q^2\) cannot produce greater spin power than \(N+K\), and any positive d power strictly lowers this maximum. Inverse powers are harmless by (1), since polynomial division cannot increase their numerator degree. Thus the first two grades require \(d^0,\ K+P\le 1\). For their maximum spin degrees one may substitute \(D=\pm ia\) in the surviving expressions, with the two signs separating even and odd κ sectors. This argument will keep the polygammas as symbols through the projection.

### Regulate the integer multipole before doing any power counting

Let L be complex on a small circle around ℓ with radius less than 1/4. Deform the constant and linear coefficients of the separation constant to
\[
 \lambda=L(L+1)-2-2mc\left(1+\frac4{L(L+1)}\right)+O(c^2)
\]
and keep the higher physical coefficients analytic in L, for example constant. This deformation is solely of the radial equation. On the circle the root \(\nu\to L\) and the minimal recurrence coefficients \(f_n, f_0=1\) in ST (105)–(106) are ordinary power series in b. Indeed, the diagonal at \(b=0, n\ne0\) is \(n(n+2L+1)\), the zero index has derivative \(2L+1\), and the off-diagonals are \(O(b)\). The tails can be inverted by a Neumann series after diagonal division, since off-diagonal ratios are uniformly \(O(b/(1+|n|))\) on the circle. The zero-index equation then gives the root by the implicit-function theorem. In particular \(f_n=O(b^{|n|})\) and \(\nu=L+O(b^2)\), the linear term cancelling by the displayed choice of λ.

Every coefficient of order k in b has h-degree at most k, strictly less if it also contains d. This follows by induction in the recurrence using \(\epsilon\kappa=2b,\ \epsilon(\epsilon-mq)=4b^2d^2-2mbh\), and the formula for T. The same rule holds for products and inverses with spin-independent nonzero constant. Moreover, for either branch \(\eta=\nu,-\nu-1\),
\[
 f_n^\eta\text{ contains } (\eta+1+T)_n \qquad (n>0).
\]
This follows by multiplying the n successive minimal ratios, each with numerator proportional to \(\gamma_k\propto k+\eta+T\). The other factors after division are regular power series on the circle, and the remaining h-degree budget is reduced by n. This uses no division by a spin-dependent polynomial. Equivalently, substitute the factorized form into the Neumann expansion of the tridiagonal system. The negative branch is obtained by index reversal.

### Remove the apparent spin poles in the matching constants

Use the **first** ratio of sums in ST (146), with matching index zero, and (144)–(145). Factoring \(C_{0,0},D_{0,0}\) gives
\[
 K_\eta=e^{2ib}(2b)^{-2-\eta}2^{-\eta}
 \frac{\Gamma(3-i\epsilon+T)}{\Gamma(\eta+1+T)}
 \frac{\Gamma(2\eta+1)\Gamma(2\eta+2)}
 {\Gamma(\eta+3-i\epsilon)\Gamma(\eta+3+i\epsilon)}\, Q_\eta,
 \qquad Q_\eta=1+O(b).
\]
In \(C_{n,n}/C_{0,0}\) for \(n>0\), the apparent divisor \((\eta+1+T)_n\) cancels the factor just proved. The remaining numerator \((-n-\eta+T)_n\) costs at most n powers of h. The normalized D sum has no such divisor. Hence \(Q_\eta\) obeys the same degree rule. There is no leftover \(1/(j+t)\) from these sums.

In the ratio \(K_{-\nu-1}/K_\nu\), the only spin-dependent gamma ratio outside ordinary b-series is
\[
 \frac{\Gamma(\nu+1+T)}{\Gamma(-\nu+T)}
 =
 \prod_{k=1}^{\ell}(k+T+\delta)
 \prod_{k=-\ell}^{0}(k+T-\delta)
 \frac{\Gamma(1+T+\delta)}{\Gamma(1+T-\delta)},\qquad
 \delta=\nu-\ell. \tag{2}
\]
Use this identity **before** expanding in either b or \(L-\ell\). The last ratio expands at \(1+t\) in precisely the polygamma symbols of the paper. The finite product costs at most \(2\ell+1\) extra powers of h. No rational factors with poles at \(t=\pm1,\ldots,\pm\ell\) need to be introduced, even at higher b order. This is why one must not estimate the separate large-q growth of shifted polygammas or of the two individually resonant Coulomb waves.

### Incoming normalization and the integer limit

Let \(B_\eta=A_+^\eta\) of ST (138), i.e. the incoming coefficient in units of \(\hat z^{-1}e^{-i(\hat z+\epsilon\log\hat z)}\), and \(U_\eta=R_C^\eta/B_\eta\). The Wronskian evaluated at infinity is \(2i\omega B^{\rm inc}\) when the up solution has unit outgoing amplitude. Thus
\[
 \frac{R^{\rm in}}W=\frac{e^{-i\omega r_-+i\epsilon\log\epsilon}}{2i}
 \frac{U_\nu+\rho U_{-\nu-1}}{1+\rho},\qquad
 \rho=\frac{K_{-\nu-1}B_{-\nu-1}}{K_\nu B_\nu}.
 \tag{3}
\]
Here ω is positive. Negative frequencies follow by conjugation with simultaneous m reversal. Keep the translation phase when converting the wave in \(\hat z\) to one in \(r_*\). It is common to both branches.

On the circle, ρ is \(b^{2\nu+1}\) times (2) and a regular b-series. The B factors have spin-independent, nonzero leading terms there. The Coulomb representation ST (121), (124), (126) gives \(U_\eta/X^{\eta+2}\) as a series with bound (1). In detail, negative-index terms use \(b^{|n|}\hat z^{-|n|}=y^{|n|}[1+(1-d)y]^{-|n|}\), positive indices have extra factors \(b^n\hat z^n\), and the exponent of \(1-2b/\hat z\) is affine in T and ε. Expanding this last factor pays for each additional t with at least one y. The other factors, including \(\hat z/X\), obey (1) directly. The hypergeometric series at the origin is regular on the contour. These expansions apply on a small overlap \(|y|,|X|\ll1\). For example the minimal tails are bounded by factorially decreasing factors in the positive direction, while after the gamma factors of the negative tail the convergence factor is \(O(|b/\hat z|)\), as in ST (129)–(130). At any given integer power only finitely many indices are needed.

The extra \(2\ell+1\) powers in (2) are paid for by \(b^{2\ell+1}\) in each denominator expansion of (3), and by \(y^{2\ell+1}\) in the numerator's second branch since \(b^{2\nu+1} X^{-2\nu-1}=y^{2\nu+1}\). Expanding differences of exponents only introduces logs and factors of \(\nu-L\). Taking the constant Laurent coefficient in \(L-\ell\) preserves (1). In particular the denominator cannot affect either grade, even though the second solution **in the numerator** must be retained in the argument.

To justify Laurent extraction for the actual solution, take the horizon Frobenius coefficient fixed, removing the common \(\sum f_n=1+O(b)\) from the ST normalization. For fixed real subextremal q the ingoing solution and its physical incident coefficient are analytic in the deformed separation parameter in the disk at nonzero small ω. This follows from the horizon Frobenius solution whose larger exponent has nonsingular positive-index recursions even in the static axisymmetric case, and analytic dependence of the outgoing solution at infinity on λ (equivalently the outgoing Volterra problem on a ray with exponential damping, continued to the physical radius). On the bounding circle the incident coefficient times \(\omega^{L+3}\) tends uniformly, up to nonzero power and phase factors analytic in L, to
\[
 \frac{\Gamma(3+t)\Gamma(2L+1)\Gamma(2L+2)}
 {\Gamma(L+1+t)\Gamma(L+3)\Gamma(L-1)} .
\]
This follows from the leading K and B factors above and \(\rho=o(1)\). This limit is analytic and zero-free throughout the small disk for physical t. Rouché's theorem excludes zeros of the rescaled incident coefficient there for sufficiently small ω. Thus the exact ratio has its physical value at ℓ given by the contour average, without importing poles of the separate MST branches. One can truncate uniformly on the circle at any finite desired order, allowing a small margin in the powers for \(\Re(L-\ell)\), then apply Cauchy's formula. Poles in separate terms produce logs, never extra inverse powers of ω. The same proof handles the potentially soft frequencies by first treating X and y independently. The kernel starts at \(X^{\ell+2}\), even when a harmonic's leading frequency subsequently vanishes.

### Why no polygamma or log survives the two leading grades

For clarity, one must still exclude a pole in \(L-\ell\) multiplying (2) at these grades. At \(d=0\) through first order in b, \(T=t,\ \epsilon=0,\ \nu=L+O(b^2)\). Each branch has
\[
 f_1^\eta=ib\,\frac{(\eta+3)^2(\eta+1+t)}{(\eta+1)^2(2\eta+1)}+O(b^2),\quad
 f_{-1}^\eta=ib\,\frac{(\eta-2)^2(\eta-t)}{\eta^2(2\eta+1)}+O(b^2).
\]
For \(\eta=L,-L-1\) the prefactor
\(\Gamma(2\eta+1)\Gamma(2\eta+2)/\Gamma(\eta+3)^2\)
has a finite, nonzero limit. In the negative branch the two poles cancel the double pole below. The corrections to \(Q_\eta\) only involve \(C_{1,1}/C_{0,0}\) and \(D_{-1,1}/D_{0,0}\). Up to regular factors, possible poles are
\(f_1/[(\eta+3)(\eta+1+t)]\) and \(f_{-1}/(\eta-2)\), respectively, both removed by the displayed coefficients. The incoming B factors are regular too, since \(\Gamma(\eta+3)/\Gamma(\eta-1)\) is a polynomial, nonzero at both indices.

The only term of (3) with possible polygammas at these grades is the second numerator branch. In its Coulomb wave no \(n>0\) can contribute, since \(b^n\hat z^n\) has grade at least two. At \(n\le0,\ \eta=-L-1\), the factors
\[
 \frac{\Gamma(n+\eta-1)}{\Gamma(2n+2\eta+2)},\qquad
 \frac{n+\eta+3}{2n+2\eta+2}
\]
from the constant and linear confluent-hypergeometric terms are finite at \(L=\ell\). The other gamma ratios from ST (126) are regular as well. The recurrence coefficients themselves can have apparent resonances at large negative indices in the **positive** branch. In the negative branch used here, \(f_{-k}^{-\nu-1}=f_k^\nu\), \(k\ge0\). At these grades only the first two nonzero orders \(b^k,b^{k+1}\) of \(f_k^\nu\) enter. They come solely from outward steps and first-order diagonal corrections at positive indices, with \(\nu=L+O(b^2)\), so no such resonance is visited. Thus the entire coefficient multiplying (2) is regular at both required orders.

Consequently (2) can be evaluated simply by putting \(\delta=0\) there. It becomes \(\prod_{k=-\ell}^{\ell}(k+t)\). Neither polygammas nor logarithms of b or y from variable exponents occur. The positive branch is independent of (2), and its only possible variable-exponent log at these orders comes from \(X^{L-\ell}\). Regularity of the full coefficient can alternatively be seen directly from the regularized horizon expression below. This argument permits the subsequent substitution \(t=\pm m\) even at negative integer arguments of the paper's polygammas. Substituting into the polygammas at the outset would be invalid.

### Which flat solution is selected

The two projected orders may now be evaluated using the horizon expansion at fixed \(y\ne0\) and small X. In the overlap the ST expressions coincide on the regulator contour. At fixed y, the horizon series through order b uses only \(n=0,\pm1\), with first-order coefficients as above. Divide it by \(\Gamma(3-i\epsilon+T)\), which also divides out of the incident normalization. Every Gauss function then uses the regularized series with coefficient \(1/\Gamma(3-i\epsilon+T+j)\) at power j. These functions and their continuations away from the singularities are regular in their parameters. The leading normalized growing coefficient contains \(1/\Gamma(\ell+1+t)\), which is nonzero at both \(t=\pm m\). The first-order connection correction is regular by the preceding calculation. Thus at these orders one may take \(L=\ell\) directly in the combined horizon representation, without a leftover variable-exponent log. This identity matches the overlap expansion coefficient by coefficient in y.

For \(d=0,\ D=\pm ia,\ x=r/D,\ z_H=(1-x)/2\), the zero-frequency regularized horizon solution is proportional to
\[
 (-z_H)^{2+t/2}(1-z_H)^{2-t/2}
 \frac{{}_2F_1(2-\ell,\ell+3;3+t;z_H)}{\Gamma(3+t)} .
\]
This follows by Euler transformation of ST (99). When \(t<-2\), the series starts at \(j=-2-t\), which is at most \(\ell-2\). Its coefficient is nonzero. The exponent is then \(-t/2\). For \(t\ge-2\) it is \(2+t/2\). In both cases the exponent is \(1+|2+t|/2\), including the repeated-root case \(t=-2\) without any logarithm. Through order b all three hypergeometric terms have the same lower parameter \(3+t\) and the same prefactor exponent at the horizon, so no smaller exponent or logarithmic solution can enter. This also explains why an unregularized normalization would be misleading at negative m.

At zero projected mass the radial equation under
\[
 R=(r^2+a^2) S(u),\qquad u=i r/a
\]
is exactly the spin −2 angular equation of 2611.30437, with spheroidicity \(c=a\omega\). For example on \(D=ia\), \(u=-x\). Regularity at \(x=1\) gives exactly the endpoint exponent just computed. With the physical separation constant the angular solution regular at this endpoint is regular at the other endpoint as well. Uniqueness of the Frobenius solution of larger exponent (of the analytic solution for the repeated root), then incident normalization, selects the same flat oblate wave on both sheets. No response coefficient is left to specify independently. For higher multipoles this also proves that the usual \(X^{\ell+2}\) suppression of the kernel is not lost.


For the **unexpanded special functions** there is also a direct consistency check. In the scaled radial equation take \(d\to0\) on either sheet of \(h^2=d^2-1\), with fixed small y. Then \(t\to\pm m\) and \(b=yX=O(v)\). On the same L contour the regularized horizon series and its incident coefficient are regular in these parameters after removing their displayed powers and phases. In particular (2) in its original single gamma-ratio form is analytic there because the numerator argument stays close to \(\ell+1\pm m\ge1\) and the reciprocal gamma factor is entire. The regularized incident coefficient retains its nonzero leading factor \(1/\Gamma(L+1+t)\) throughout the disk. The contour argument therefore applies locally on either sheet, with continuation of the radial coordinate avoiding the two regular singular points. The explicit tail phase \(\epsilon\log\epsilon=O(v^3\log v)\) is harmless. Hence the unexpanded formal continuation likewise gives the same first two orders. This separate check by itself would not isolate the paper's explicit spin powers, since a polygamma taken in isolation may have a pole as \(t\) approaches a negative integer.

### Independent check of quadrupole normalization

The static solution at \(\ell=2\), normalized to grow as \(r^4\), is
\((r^2+a^2)^2[(r-ia)/(r+ia)]^{m/2}\). Factoring the Jacobi endpoint powers out of the angular equation leaves the first-order angular correction \(1+(2/3)cu\), up to a constant multiple. Indeed the reduced zero-order operator acts on u as \(2m-6u\), and the angular perturbation is \(4u-4m/3\). Thus only the constant multiplier at order c remains to be fixed.

At \(a=0\) in the flat problem the regular incident-normalized wave is
\(U_0=-(2/15)X^4 e^{-iX}{}_1F_1(5;6;2iX)\), directly from ST (124),(138) divided by \(2i\). Its leading correction is \(2iX/3\). At fixed X, to first order in \(mc\) the flat operator is
\[
 {\cal D}+mc(4/3-4i/X),\qquad
 {\cal D}=X^2\partial_X^2-2X\partial_X+X^2-4iX-4.
\]
A solution with zero correction to the incoming amplitude is
\[
 U_1=\frac i3(U_0/X-U'_0)+\frac13 U_0 .
\]
Direct substitution gives \({\cal D}U_1=(-4/3+4i/X)U_0\). Its incoming part cancels at infinity, and it has no singular homogeneous solution at the origin. An independent decaying-branch term cannot enter at first order in c, since the second branch in (3) starts at \(b^5\) at fixed X. Thus \(U_1/U_0=-i/X+5/9+O(X)\). The first term is the expansion of the static radial factor, giving the stated \(+5mc/9\) normalization. This independent check also keeps track of the translation phase in (3).


Equivalently, at \(\ell=2\) retain only terms through first power in y to find the multiplier of the static factor from (3). The \(n=-1\) wave term vanishes because \(f_{-1}\) has a double zero at \(L=2\) against at most a simple gamma pole, and \(n\le-2\) starts at \(y^2\). The \(n=0\) term has \(\hat z=X+b\), giving a factor \(1+2i(X+b)/3\). The reciprocal incoming sum contributes \(1-5ib(3+t)/9\) and the translation factor gives \(1+ib\). At linear order the net extra multiplier is therefore \(1-5ibt/9=1+5mc/9\), in agreement with the direct radial calculation.

## Scope of the conclusion

The radial argument is modewise and independent of eccentricity. It applies to kernels before multiplication by the particle source. Products of factors of nonnegative grade preserve the estimate. In the spin −2 infinity formula, two kernel factors and the angular-momentum prefactor \(\omega^{-3}\) leave at least \(\omega^{2\ell+1}\) from the transfer at small frequency. Hence a near-static harmonic needs no division by a vanishing leading frequency from the response. An all-eccentricity result additionally needs the orbit, source and harmonic summation, which are separate from horizon matching.

The estimate concerns *explicit powers*. Expanding nonpolynomial spin functions in a Taylor series would change that definition. It does not justify dropping the second Coulomb solution term by term at integer ℓ, nor does it assert that a superextremal retarded boundary-value problem has a physical horizon.

## Supplement A. Direct two-branch cancellation for the quadrupole

This gives a second route to the projected kernel using only the two Coulomb series. It avoids evaluating special functions at nonphysical spin. Run [mst.py](mst.py) for rational identities in the recurrence index, with the formal spin parameter \(t\) left free. The polynomial identities in [Certificate.lean](formal/Certificate.lean) cover the step ratio, linear shift and two small-index terms after clearing denominators.

First apply (1), retaining \(d^0\) and \(K+P\le1\). Set \(z=X+b\) for the shifted wave variable. In this paragraph \(k\) counts negative Coulomb indices. For \(\eta=L,-L-1\), each index \(n=-k\le0\) relative to its branch's leading term contributes
\[
 (2b/z)^k g_{\eta k}(1+i b B_{\eta k}+i z Z_{\eta k}),\qquad
 g_{\eta k}=\frac{(2-\eta)_k(t-\eta)_k}{k!(-2\eta)_k},
\]
\[
 B_{\eta k}=\frac{8t}{\eta(\eta+1)}\left(\frac1{\eta-k}-\frac1\eta\right),\qquad
 Z_{\eta k}=\frac{\eta+3-k}{\eta+1-k}.
\]
To verify this, take \(u=\eta-k\). The coefficient \(\alpha_{-k}/b\) is \(2i(u-1)^2(u+1-t)/[(u+1)(2u+3)]\) at this order. The diagonal is \(u(u+1)-\eta(\eta+1)\) plus \(8ibt[1/(u(u+1))-1/(\eta(\eta+1))]\). A step backwards in the recurrence costs two additional orders through a return trip. The Coulomb gamma and power factors between successive terms contribute \(i(2u+3)(2u+2)/(4(u-1))\) after removing the factor \(2/z\). This gives the ratio \(g_{\eta k}/g_{\eta,k-1}\). The diagonal corrections telescope to \(B_{\eta k}\), and the first confluent hypergeometric correction gives \(Z_{\eta k}\).

The matching factors in the two numerator waves must be compared before taking the integer limit. At leading order their ratio, with the bare wave factors included, is
\[
 (2b/z)^{2L+1}
 \frac{\Gamma(-2L-1)\Gamma(L+3)}{\Gamma(2-L)\Gamma(2L+1)}
 \frac{\Gamma(L+1+t)}{\Gamma(-L+t)} .
\]
The first gamma quotient tends to \(-1/240\). The second one tends to \(\prod_{j=-2}^{2}(t+j)\). The correction to the first matching sum minus the correction to the second sum defining \(Q_\eta\) in ST, divided by \(ib\), is
\[
 A_\eta=
 \frac{(2\eta+1)(\eta+1-t)(1-\eta)}{(\eta+1+t)(\eta+3)}
 \frac{f_1^\eta}{ib}
 +\frac{(2\eta+1)(\eta+2)}{\eta-2}\frac{f_{-1}^\eta}{ib}
\]
using the leading \(f_{\pm1}\) given earlier. After cancellation \(A_{-3}-A_2=-10t/9\). The common prefactors independent of the branch cancel in this ratio.

Take the limits of the products. At \(k=5\), \(g_{2,5}=\prod_{j=-2}^2(t+j)/240\). The next-step ratios agree for all \(k\ge6\) in the two series after shifting index by five. Thus for \(k\ge5\)
\[
 g_{2,k}=g_{2,5}g_{-3,k-5},\quad
 Z_{2,k}=Z_{-3,k-5},\quad
 B_{2,k}-B_{-3,k-5}=-10t/9 .
\]
The two tails cancel even for formal \(t\). For \(k=1,4\) both orders vanish. The products with apparent poles at \(k=2,3\) have nonzero limits, but their sum is
\[
 i(t-2)(t-1)t\left[-(2b/z)^2 b/18+(2b/z)^3 z/36\right]=0.
\]
This leaves \(1+5iz/3\). Restoring the exponential \(e^{-iX}\) and dividing by the incoming sum gives \(1+2iX/3-5ibt/9=1+2iX/3+5mc/9\). The static factor is \((1+y)^4[(1-y)/(1+y)]^{2+t/2}\). Both sign choices of \(D\) yield the kernel at the top of this document. This check covers the full tail by a rational recurrence identity, without a numerical truncation in \(k\).

## Supplement B. Explicit powers and the exceptional frequencies

The decomposition used here holds the unshifted polygammas and \(\log\kappa\) as separate functions. Reduce every nonnegative pair of \(\kappa\) by \(\kappa^2=1-q^2\). For inverse powers one can keep them as in the source files or split polynomial terms from proper remainders over \(1,\kappa\). By (1) an inverse power occurs only below the maximum explicit power at the target order. This states the convention behind the conclusion. Arbitrary rewrites such as \(q^9=q^7(1-\kappa^2)\) do not preserve the apparent spin index.

A mode with \(m+n=0\) needs extra care. Write \(\Omega=M\omega/v^3\). For those modes the leading nonzero \(\Omega\) is \(3m(1-e^2)^{3/2}v^2\) by the periastron advance. The sign is fixed for each physical spin in the weak field. Naively expanding a frequency logarithm after this substitution could create powers of \(qv\) and defeat simple grade counting.

The phase \(e^{i\epsilon\log\epsilon}\) cancels from the squared amplitude first. At fixed \(y\) the remaining horizon series through first order in \(b\) uses only indices \(0,\pm1\) and is regular as \(L\to\ell\) for physical spin. Its normalized growing factor is proportional to \(X^{L+2} b^{\nu-L}\). The first frequency log from \(\nu-L\) thus costs \(b^2\), and the second branch in the incident denominator starts at \(b^{2\ell+1}\). For the quadrupole the flux then costs at least \(\Omega^5 b^2=O(v^{20})\), beyond the requested \(v^{19}\). The near-static modes themselves are included in the calculation.

One can also check directly in the overlap. The quadrupole carries \(\Omega^5=O(v^{10})\), so possible earlier logs require \(2N+5K+3P<10\). At \(K=0\) only negative indices \(k\le4\) are reached. The double zero in \(\alpha_{-1}\) covers the possible simple pole of \(\alpha_{-3}\) and the possible simple Coulomb gamma pole. At \(K=1\) only \(k\le2\) occur. A single diagonal insertion or a single gamma derivative costs at most one additional pole, again covered by the double zero. Positive indices are regular. The second branch starts at \(y^5\). At \(\ell=3\) the prefactor is already \(v^2\Omega^7=O(v^{16})\), leaving at most \(k=1\), with no resonance. Higher multipoles are beyond the requested order. This excludes a promoted frequency logarithm in the target coefficient.
