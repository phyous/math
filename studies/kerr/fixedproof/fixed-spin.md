# Fixed-spin proof for the explicit leading spin sector of the infinity flux

This argument starts from the physical ingoing boundary condition for the spin −2 Teukolsky equation. It never takes a superextremal spin limit. All orders refer to formal PN expansions at fixed subextremal spin. The result concerns the *explicit polynomial* coefficient as in arXiv 2611.30437. Taylor expanding every nonpolynomial spin function around zero defines a different coefficient.

Set \(a=Mq\), \(h=\sqrt{M^2-a^2}=M\kappa\), \(t=r-M\), \(D=t^2-h^2\), \(\theta=i\omega\), and \(T=D\partial_t\). The spin degree of a term is bounded by counting every explicit \(a\) or positive power of \(h\) as one. In particular reducing \(h^2=M^2-a^2\) can never exceed this bound. Keep logs, \(\psi^{(j)}(1\pm imq/\kappa)\) and their combinations as functions, as in the paper. Inverse powers of \(h\) can be left in denominators. No multiplication by an arbitrary spin-dependent identity is intended in this basis.

## 1. Impose the horizon condition before any spin selection

With \(K=\omega(r^2+a^2)-ma\), put
\[
 R=D^2\exp\left(-i\int^r K/D\,dr\right)H.
\]
The exact radial ODE becomes
\[
 D H''+[6t-2iK]H'+(4-\lambda-10\theta r)H=0.             \tag{1}
\]
Regularity of \(H\) at \(r_+=M+h\) is precisely the ingoing prescription. The arbitrary overall multiplier cancels in \(R/W\). The primitive may use \(\int dr/D=(2h)^{-1}\log[(t-h)/(t+h)]\), whose expansion starts at \(-1/r\). The \(\omega\) part of the primitive is \(\omega[r+M\log D+2M^2\int dr/D]\).

At \(\ell=2\), \(H_0=1\) exactly. First-order angular perturbation gives \(\lambda=4-(10/3)ma\omega+O(\omega^2)\). Writing \(H=1+\omega H_1+\cdots\) and \(J=\int dr/D\), one obtains
\[
 H_1'=\frac{5i}{3}+10iM D^{-3} e^{-2imaJ}
       \int_{r_+}^r D(u)^2 e^{2imaJ(u)}\,du.                 \tag{2}
\]
The lower endpoint matters. This term contains the full dispersive response. Below we bound it and the higher-frequency integration constants without discarding any second branch.

## 2. A single hypergeometric seed suffices at the required orders

Take
\[
 c=6-4M\theta,\quad b=ima-2M^2\theta,\quad
 V=(\nu-2+2M\theta)(\nu+3-2M\theta),\qquad
 L=D\partial_t^2+(ct+2b)\partial_t-V.
\]
Then (1) is \([L+V+4-\lambda-10M\theta-2\theta T-10\theta t]H=0\).
A horizon-regular solution of \(LF=0\) is
\[
 F={}_2F_1(A,B;C;-X),\quad
 A=2-\nu-2M\theta,\ B=3+\nu-2M\theta,\ C=c/2+b/h,\quad X=(t-h)/(2h).
\]
Seek \(H=PF+QY\) where \(Y=TF\) and \(\nu=\ell+O(\omega)\). At order \(\omega^j\) let \(P,Q\) be polynomials in \(t\) of degree at most \(j,j-1\). Fix the constant term in \(P\) to 1 at order zero and 0 otherwise. Using \(Y'=VF-[(c-2)t+2b]Y/D\), the coefficient pair for \(L(PF+QY)\) is
\[
 \big(DP''+(ct+2b)P'+2V(tQ+DQ'),\ 
     2P'+DQ''+[(4-c)t-2b]Q'-(c-2)Q\big).
\]
For \(T(PF+QY)\) it is
\[
 \big(DP'+DVQ,\ P+DQ'-[(c-2)t+2b]Q\big).
\]
At order \(j\) solve from \(d=j\) down to 1 for \([t^d]P,[t^{d-1}]Q\). The matrix at zeroth frequency is
\[
 \begin{pmatrix} d(d+c-1)&2dV\\2d&d(d+1-c)\end{pmatrix},\qquad
 \det=d^2[d^2-(2\ell+1)^2].
\]
Degree zero fixes \([\omega^j]\nu\) with coefficient \(2\ell+1\). All pivots are nonzero through \(j=3\) for every \(\ell\ge2\). Thus this constructs a regular solution to that order, uniquely up to scalar, directly by residual cancellation. At fixed \(r>r_+\) it is the expansion of the full ingoing solution by the regular horizon Frobenius recursion.

Each coefficient of \(\omega^jt^d\) in \(P\) is homogeneous polynomial in \(M,a,h\) of degree \(j-d\), in \(Q\) of degree \(j-d-1\), and \([\omega^j]\nu\) has degree \(j\). The pivots introduce no spin-dependent denominators. This uses only that the angular eigenvalue has a regular series in \(a\omega\). At first order the matrix gives \([\theta]P/t=1+4/[\ell(\ell+1)]\) and \([\theta]Q=2/[\ell(\ell+1)]\). The constant equation then gives \([\theta]\nu=0\) because \([\theta]\lambda=2ima(1+4/[\ell(\ell+1)])\). In particular for \(\ell=2\), \([\omega]P=5it/3\) and \([\omega]Q=i/3\). The static seed is one, so the last term does not contribute at first order. For general \(\ell\), the static seed is a polynomial of degree \(\ell-2\).

## 3. Keep both large-radius branches and cancel their common resonance

Let \(d=B-A=N+\delta\), \(N=2\ell+1\), \(u=C-A\), \(z=1+b/h\), so \(u=z+\ell+\delta/2\), and put \(x=X^{-1}\). Rescale \(F\) by the allowed overall scalar
\[
 (2h)^{-A}\frac{\Gamma(B)\Gamma(u)}{\Gamma(C)\Gamma(d)}.
\]
Its large-\(X\) expansion starts with \((t-h)^{-A}\). After this common factor is extracted, for \(k<N\) the coefficients of \(x^k\) are
\[
 (-1)^k\frac{(A)_k(1-u)_k}{k!(1-d)_k}.
\]
For \(k=N+s\), \(s\ge0\), the *sum* of the first-branch term \(k\) and the second-branch term \(s\) is
\[
 \frac{(-1)^{k+s}\pi x^k (A)_k}{\sin(\pi\delta)\Gamma(d)}
 \left[
 \frac{(u-k)_k}{k!\,\Gamma(1+s-\delta)}
 -
 \frac{x^{\delta}\Gamma(B+s)}{\Gamma(A+k)\,s!\,\Gamma(1+k+\delta)}
  (z+\delta/2)_\ell (z-\delta/2-k+\ell)_{k-\ell}
   \frac{\Gamma(z+\delta/2)}{\Gamma(z-\delta/2)}
 \right].                                                     \tag{3}
\]
This follows from the Gauss connection formula and reflection of \(\Gamma(\delta-s)\) and \(\Gamma(-d-s)\). The bracket vanishes identically at \(\delta=0\) **for independent** \(A,z\). Divide it by \(\delta\) before expanding in \(\omega\). There is no inverse power of \(\nu-\ell\). Both spin polynomials in the bracket have degree \(k\) in \(z\), canceled dimensionally by the \((2h)^k\) in \(x^k\). All shifted polygammas have already been reduced to the paper's argument by the displayed gamma ratio. In particular no hidden denominators \(j\pm imq/\kappa\) have to be rationalized. Higher derivatives of \(z\) can only supply \(M^2/h\) factors. The logs here contain \(h\), \(t-h\) or numeric constants.

Consequently, after factoring the leading \(r^{\ell-2}\), the coefficient of \(\omega^j r^{-k}\) in \(H\), and that of the same monomial in \(R/r^{\ell+2}\), has explicit degree at most \(j+k\) for \(0\le j\le3\), with \(k\ge-j\). This follows by expansion of \((t-h)^{-A}\), the finite polynomial operators in §2 and the elementary exponential in §1. Negative powers from differentiating \(z\) use two powers of \(M\) per inverse \(h\), so discarding the denominator in a numerator-degree count still respects this inequality. For \(j=1,\ell=2\), (3) has the additional factor \((A)_k=O(M\omega)\) for \(k\ge1\), as does every nonconstant term of the seed. The first-order seed supplies at most degree \(k\) at \(\omega r^{-k}\), even for the static resonance \(k=5\). This is the explicit form of the suppression visible in (2).

## 4. Why the near calculation stops at third order

For \(j>3\) expand (1) at large \(r\) at fixed \(\omega\)-order. At relative index \(k\) in \(H/r^{\ell-2}\), the Euler indicial coefficient is \(k(k-2\ell-1)\), up to the equivalent logarithmic derivative acting on powers of \(\log r\). The free growing constant at \(k=0\) fixes normalization and may be set to zero order by order. The independent decaying constant occurs at \(k=2\ell+1\). Its earliest PN power is \(3j+2(2\ell+1)\ge22\). Propagation of a lower-order solution by any positive frequency step increases PN power by at least one, since an extra \(\omega\) raises the greatest radial power by at most one. Thus no unknown higher integration constant can reach relative order 19. Coefficients before that resonance are computed by integer pivots, preserving the degree bound. All statements also hold for radial derivatives expressed using \(r\partial_r\).

For clarity about infinity normalization, set \(w=\omega r\) in the far equation. The coefficient of \(\omega^j r^{-k}\) corresponds to order \(\omega^{j+k}\) at fixed \(w\). The far operator is analytic order by order in \(M\omega,a\omega\) off \(w=0\), with the usual common Coulomb logarithms at infinity. Its zeroth-order connection map is independent of \(M,a\). Variation of constants at each successive order therefore preserves the same degree bound, provided the two small-\(w\) integration constants do. The growing one is the chosen near normalization. The decaying one at far order \(p\) is the near constant at \(j=p-2\ell-1\). The incoming connection coefficient is needed only through \(p=6\), as it multiplies no negative relative PN powers. Thus those constants have all been covered. Inversion of the incoming amplitude after factoring its nonzero leading term preserves the bound by series multiplication. This is formal matched asymptotics for PN coefficients, with no convergence claim at finite PN velocity.

Set \(M=1\) and define the excess of \(v^d q^b\) to be \(d-2b\). On inserting \(r\sim v^{-2}\), \(\omega=v^3W\), the bound gives excess at least \(j\) for a near term, or at least \(p\) for a far multiplier. In particular the full decaying response at \(j\ge2\) is ineligible for excess 1. At \(j=1,\ell=2\) the nonconstant seed instead has excess at least 3. The entire homogeneous horizon response has been retained in establishing this fact.

## 5. Compute the surviving normalized radial kernel

The only needed mode family is \(\ell=2\) by §6. At excess 0 the full static solution contributes
\[
 \frac{R}{r^4}= (1+a^2/r^2)^2\exp[-im\arctan(a/r)] .
\]
Here the power series for \(J\) at infinity gives \(-\arctan(a/r)/a\) in its part independent of \(M\) as an algebraic coefficient extraction. At excess 1 the term \(5i\omega t/3\) from \(P\) combines with \(-i\omega r\) from the elementary exponential, giving \(+2i\omega r/3\). A possible constant multiplying \(H\) cancels against the incoming coefficient.

To compute that coefficient independently, keep the terms linear in \(a\omega\) and independent of \(M\omega\) in the far equation. With \(Z=2i\omega r\), the zeroth-order solution and first correction, normalized at the origin, are
\[
 H_0={}_1F_1(5;6;Z),\qquad
 H_a=\frac m9[{}_1F_1(5;6;Z)-{}_1F_1(5;7;Z)] .
\]
Indeed the first-order right side under \(Z[Z\partial_Z^2+(6-Z)\partial_Z-5]\) is \(4mH_0'-10mH_0/3\). The incoming, nonexponential large-\(Z\) pieces have ratio 6 for parameters \((5,7)\) versus \((5,6)\). Thus the incoming coefficient is multiplied by \(1-5ma\omega/9\). The elementary prefactor has no constant linear-in-\(a\omega\) correction at infinity with the primitive of §1.

The normalized radial expression relative to its leading incoming normalization, through excess 1, is consequently
\[
 \boxed{\displaystyle (1+a^2/r^2)^2 e^{-im\arctan(a/r)}
           [1+2i\omega r/3+5ma\omega/9] .}
\]
All source derivatives apply at fixed frequency before the radial coordinate is specialized to the orbit.

## 6. Other possible sources of negative excess

With \(y=1+e\cos\chi\), \(U=v L_z\), \(C_E=(E^2-1)/v^2\), the two turning point equations are
\[
 0=C_E+2y-[U^2-C_E(qv^2)^2]y^2+2(vU-qv^2E)^2y^3,
 \qquad y=1\pm e.
\]
They follow from the exact geodesic radial potential. Their regular Newtonian solution has \(U=1,C_E=e^2-1\). Thus \(U,C_E\) expand in nonnegative powers of \(v,qv^2\) by implicit inversion (take the divided difference at \(e=0\)). The rescaled proper and coordinate times, azimuthal derivatives, harmonics \(W=\omega/v^3\), torus phases, and angular spheroidal functions preserve nonnegative excess. The tetrad source uses \((L_z-qE)/r=y(vU-qv^2 E)\), \(q/r\), \(rK/D\), \(dr/d\tau\), \(D/r^2\), \(r\rho\), \(a\omega\) and angular and Euler radial derivatives. By the explicit spin −2 source formulas of Sasaki and Tagoshi each piece scales as \(r^{-2}\) times these dimensionless quantities when acting on the radial function. None introduces negative excess.

For a near solution normalized to \(r^{\ell+2}\), its incoming coefficient scales as \(\omega^{-\ell-3}\) by rescaling to fixed \(\omega r\) and using the incoming \(r^{-1}\) behavior. The invariant Wronskian is proportional to \(\omega\) times this coefficient. Therefore the angular flux after division by \(v^7\) carries \(v^{2\ell-4}W^{2\ell+1}\) times dimensionless products. There are no remaining inverse frequencies. This excludes \(\ell\ge3\) at excess 1.

For \(m+n=0\), \(W=O(v^2)\) with nonzero leading coefficient for \(m\ne0\) by the Schwarzschild periastron advance. Terms polynomial in \(W\) obey the preceding count without division. Frequency logarithms can be treated separately. They first arise with at least one extra factor of \(M\omega\) or \(a\omega\) in the far connection. Their slow-mode prefactor starts no earlier than \(v^{15}\) for \(\ell=2\), since it contains \(v^3W^6\). In \(W/v^2\) the coefficient at order \(v^j\) has degree at most \(j\) for \(j\ge1\) by the preceding regular expansion and the spin-free leading term. The same holds for its log. Thus through order 19 such terms have at most four further spin powers beyond the first prefactor degree. They cannot reach degree nine. The \(m=0\) angular flux vanishes.

This leaves exactly the displayed kernel with the ordinary geodesic, angular and source contributions at excess zero and one. The proof concerns the full black-hole response in the physical PN expansion. It does not identify an explicit \(q^9\) monomial with a small-spin Taylor coefficient of the entire flux.

## 7. A common denominator for fixed-spin interpolation

Here is a more precise bound for the physical angular flux through relative order 19. It also holds for the \(\ell=2\) normalized radial kernel at the same order. Set \(M=1\). Treat logs and polygammas as formal atoms while interpolating their coefficients. It is essential to distinguish this operation from fitting a polynomial to the numerical values of these special functions.

In (3), \((A)_k=O(\omega)\) when \(k\ge N\), since \(A(0)=2-\ell\). We also have \(\delta=O(\omega^2)\). Only the constant and first-order terms in \(\delta\) of the regular divided difference can therefore enter through \(j=3\). The only gamma ratio with spin-dependent argument satisfies
\[
 \log\frac{\Gamma(z+\delta/2)}{\Gamma(z-\delta/2)}
     =\delta\psi(z)+O(\delta^3).
\]
In (3) this appears together with \(\delta\log x\), and \(\log x=\log(2\kappa)-\log(r-1-\kappa)\). Set \(z_0=1+imq/\kappa\) and \(U_m=\log(2\kappa)+\psi(z_0)\). At most the following spin functions can appear, and their complex conjugates,
\[
 U_m,\qquad U_m^2,\qquad
 \psi'(z_0)/\kappa,\qquad \psi''(z_0)/\kappa^2.
\]
The last two arise from expanding \(z=z_0-2i\omega/\kappa\). In the term quadratic in \(U_m\) no frequency derivative of \(z\) is affordable. The polynomial factors in (3) cause no additional poles, because \(\kappa^k\) multiplies a polynomial of degree at most \(k\) in \(z\). All powers from unpaired terms obey the same rule. The first spin function enters at \(v^{13}\) for \(\ell=2\) and at \(v^{19}\) for \(\ell=3\) including the multipole factor. Two such insertions cannot occur together. The bounds are unchanged by the far connection and series inversion. For \(m\ne0\) the physical functions remain bounded as \(\kappa\to0^+\) by Stirling's expansion, since \(\psi(z)=\log z+O(1/z)\), \(\psi^{(s)}(z)=O(z^{-s})\) for \(s\ge1\). This statement concerns the finite PN coefficients and does not exchange the extremal and PN limits.

Consider a term of (3) multiplying a bare atom \(\psi^{(s)}(z_0)\), before any further multiplication by \(P,Q\), elementary prefactors, or the source. For \(\ell=2\) its onset is \(j\ge1+s\), \(k\ge5\). Each of the \(s\) shifts supplies \(M^2/h\). At the first allowed order \(j=1+s\), the factor \((A)_k\) must be taken at linear order and therefore supplies a further \(M\). One also obtains a factor of \(M\) for \(\ell=2,j-s=2\) from the physical angular eigenvalue. After extracting \(h^{-s}\), the numerator has degree at most \(j+k-s-I_{\ell js}\), where the indicator is one for these two cases and zero otherwise. The [quartic extension](extension.md) derives the count including the extra \(s\) numerator units recovered upon extracting the denominator. At relative order 19, allowing all other factors of nonnegative excess, the degree is bounded above by
\[
 j+k-s-I_{\ell js}+\left\lfloor\frac{19-3j-2k}{2}\right\rfloor
 \ \le\ \begin{cases}8&s=0,\\6&s=1,\\5&s=2.\end{cases}
\]
The bound continues to hold under outward propagation by the ODE. A step of order \(\omega\) can raise a radial exponent by at most one and has excess at least one. The \(\ell=3\) insertion has two fewer available PN powers and no inverse \(h\). In the atom-free part only the explicitly computed kernel and other factors of excess at most one reach degree 9, and these have no odd power of \(h\). Any term with odd positive \(h\) thus has at most degree 7 left after extracting one \(h\).

It follows that a safe common interpolation space at relative order 19 is
\[
 \boxed{\quad\kappa^{-2}\left[P_{11}(q)+\kappa P_9(q)\right]\quad}
\]
where subscripts are upper bounds on polynomial degree and the coefficients may carry the bare log or polygamma atoms. Indeed positive even powers reduce by \(\kappa^2=1-q^2\) and an odd positive power leaves one \(\kappa\). The \(q^{11}\) coefficient in the first polynomial can only come from multiplying the ordinary explicit \(q^9\) coefficient by \(-q^2\). This avoids extrapolation of a physical spin beyond unity. For formal finite-field checks the atom values must be held fixed in the chosen basis. Holding a *shifted* argument polygamma at a fixed dummy value without applying its shift identity need not preserve this interpolation space.

A simple normalization check on (3) is the first nonpolynomial term for \(\ell=2\). Its coefficient of \(\omega r^{-5} U_m\) in \(H\), hence also in \(R/r^4\) with the stated normalization, is
\[
 \frac{8}{15}mq\,(m^2q^2+\kappa^2)(m^2q^2+4\kappa^2).
\]
The same coefficient times \(-2i\) and \(-2\) gives, respectively, the first \(\omega^2r^{-5}\psi'(z_0)/\kappa\) and \(\omega^3r^{-5}\psi''(z_0)/\kappa^2\) factors. The first expression actually has degree three at \(|m|=1,2\), since one quadratic factor is constant.

One can check the first coefficient without the connection formula. In (2) use \(y=(t-h)/(t+h)\) and \(\eta=imq/\kappa\). The integral becomes \((2h)^5\int_0^y u^{2+\eta}(1-u)^{-6}du\). Set \(c_j=(-1)^j\binom{2+\eta}{j}\). After removing its endpoint powers and the term \(-c_5\log(1-y)\), the finite part of the dimensionless integral is \(c_5[\psi(6)-\psi(\eta-2)]\), by the finite part of the beta function at its second argument \(-5\). Shift the latter digamma to \(1+\eta\). The three rational shift denominators cancel factors of \(c_5\). Integrating the resulting \(r^{-6}\) term in \(H_1'\) gives \(2i(2h)^5c_5\) as the coefficient of \(r^{-5}U_m\), in agreement with the expression above.

In the circular Newtonian mode \(m=2\), write \(C_*=(64/15)q(1+3q^2)\). At the first appearance of each new polygamma only the leading source multiplies that atom, so use \(\omega=2v^3\), \(r=v^{-2}\) and cross with the leading amplitude. In the paper's notation (sum for \(\Psi\), difference divided by \(i\) for \(\bar\Psi\)) the angular flux divided by its Newtonian circular value then contains
\[
  2C_* \Psi^{(0,2)}v^{13},\qquad
  8C_* \bar\Psi^{(1,2)}v^{16}/\kappa,\qquad
 -16C_* \Psi^{(2,2)}v^{19}/\kappa^2.
\]
These are individual terms, omitting the log and lower-order polygammas. The first gives the circular linear-in-explicit-spin factor \((128/15)q\,[\Psi^{(0,2)}+2\log\kappa]\) after reinstating the associated log. It agrees with the displayed 6.5PN energy expression in arXiv 2611.30437. The energy and angular first appearances agree in the circular limit because the factor converting them, \(\Omega_\varphi/v^3\), has unit leading coefficient and no polygammas.

## Checks and scope

Run `python check.py` with SymPy and mpmath. The exact checks substitute the constructed polynomial coefficients into the ODE through quartic frequency order for \(\ell=2,3,4\), with symbolic spin and free quadratic through quartic angular coefficients. They check the Kummer recurrence through degree 100. The numerical checks compare the sum of both rearranged large-radius branches with a direct hypergeometric evaluation at eight physical spin and resonance settings, including \(q=0.999999\) and \(\delta=-10^{-26}\). Independent quadrature of the horizon integral at three spins checks its derivative and its finite part, after local endpoint subtractions, to better than 77 decimal digits. These tests use no flux value. No target eccentricity coefficient was input. This file establishes radial selection and interpolation bounds. It does not by itself compute the torus integral.

Primary equations used here are the separated radial and angular equations, geodesic potential, Wronskian and spin convention in arXiv 2611.30437, and the tetrad source coefficients in Sasaki and Tagoshi, *Analytic black hole perturbation approach to gravitational radiation* (2003), section 2. The Gauss and Kummer identities are the ordinary hypergeometric connection formulas.
