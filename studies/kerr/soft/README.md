# The precession harmonic changes the leading explicit spin series

This note concerns the two infinity fluxes of [Castillo et al., arXiv:2611.30437](https://arxiv.org/abs/2611.30437) for eccentric equatorial Kerr geodesics. It tests an extrapolation of their observed spin pattern. The first change occurs far beyond their 10PN data. All calculations refer to a formal PN expansion at fixed subextremal spin, leading mass ratio and fixed \(0<e<1\). At \(e=0\) the correction vanishes.

## Result

Write \(s=1-e^2,\ v=p^{-1/2},\ z=qv\), and use the dimensionless **brackets** of the paper, with the factors \((32/5)(\mu^2/M)v^7s^{3/2}\) for angular momentum and \((32/5)(\mu^2/M^2)v^{10}s^{3/2}\) for energy already removed. Positive flux means outgoing radiation. Use the explicit power convention in [matching.md](../matching.md), retaining \(\log\kappa\) and the unshifted polygammas as separate functions.

Define
\[
 P(z)=1-\frac43z+\frac12 z^2,\qquad c_{N,k}=[z^k]P(z)^N\log P(z).
\]
In addition to the local quadrupole terms, the pair \((\ell,m,n)=(2,\pm2,\mp2)\) gives
\[
\begin{aligned}
\Delta C_k &= -\frac{1560060}{7}\,e^4s^5\, c_{7,k}\,q^kv^{k+20},\\
\Delta A_k &= -\frac{4680180}{7}\,e^4s^{13/2}\, c_{8,k}\,q^kv^{k+22}.
\end{aligned} \tag{1}
\]
The first line gives the correction at \(k=19,20\) and the **entire leading term** at each \(k\ge21\). The second gives the correction at \(k=21,22\) and the entire leading term at each \(k\ge23\). These claims use the degree bound of [matching.md](../matching.md) and its local source reduction in [derivation.md](../derivation.md). The new log calculation and the nonvanishing proof appear below.

| Flux | Explicit monomial in brackets | Positive multiplier | Additional factor |
|---|---|---:|---|
| Angular momentum | \(q^{19}v^{39}\) | \(1415879746037/84833493174144\) | \(e^4 s^5\) |
| Angular momentum | \(q^{20}v^{40}\) | \(31902379453963/9501351235504128\) | \(e^4 s^5\) |
| Angular momentum | \(q^{21}v^{41}\) | \(117396186233749/149646281959190016\) | \(e^4 s^5\) |
| Energy | \(q^{21}v^{43}\) | \(393807779245/28213854064704\) | \(e^4 s^{13/2}\) |
| Energy | \(q^{22}v^{44}\) | \(377382794278093/149646281959190016\) | \(e^4 s^{13/2}\) |
| Energy | \(q^{23}v^{45}\) | \(1366940755301777/2581398363796027776\) | \(e^4 s^{13/2}\) |

As an identity in eccentricity, the first failure of the *order* rule \(v^{2k+(k\bmod 2)}\) is angular momentum at spin 21 (20.5PN instead of 21.5PN), then energy at spin 23 (22.5PN instead of 23.5PN). The first two rows for each observable already change the *values* at the previously expected orders. The corrections contain no factor of \(\log p\). They arise when a logarithm of the harmonic frequency is expanded at fixed \(q\).

To combine these expressions with the [local family](../family/README.md), let \(x=e^2\). In the representation \(P_k(x)+s^{3/2}Q_k(x)\), the first two angular corrections add a multiple of \(x^2(1-x)^5\) to \(P_k\), and the first two energy corrections add a multiple of the same polynomial to \(Q_k\). This degree-seven addition cannot cancel the higher-degree terms in the projected functions at those four thresholds. For all larger \(k\) the earliest term only uses (1).

## 1. Two ways to count powers

For a term \(q^k v^j\), let its grade be \(j-2k\) and its weight be \(j-k\). Weight is conveniently read by writing \(q^k v^j=z^k v^{j-k}\). This reindexing does not require a physical large-spin orbit. For modes with \(m+n\ne 0\), the scaled frequency \(w=M\omega/v^3\) has nonzero constant term \((m+n)s^{3/2}\). Expanding a logarithm of its absolute value therefore preserves nonnegative grade. The same is true of all nonnegative integer powers of \(w\), including for \(m+n=0\).

With frequency logarithms temporarily set aside, the incident-normalized kernel, its radial derivatives and source have nonnegative grade after factoring the leading multipole and frequency powers, by the two linked derivations. The grades 0 and 1 are the local answer. At grade 0 the geodesic and mass source are even in \(qv^2\) and the \(m=1\) moment is odd, so the summed flux is even. The only possible exception at either grade comes from expanding a frequency logarithm at \(m+n=0\). There is no flux from the stationary \(m=n=0\) mode. It suffices to use \(m>0\) and include the partner \((-m,-n)\).

These are coefficientwise statements. For each fixed PN order only finitely many \(\ell\) enter, owing to \(v^{2(\ell-2)}\). For the remaining sum over \(n\), choose radial mean anomaly \(\Omega_r t\) as integration variable. The phase is then a single Fourier exponential of index \(n\) times a periodic factor independent of \(n\). At a fixed expansion order the hard modes give a finite sum of Fourier coefficients of smooth periodic functions multiplied by factors growing at most polynomially in \(|n|\) and \(\log(2+|n|)\). Indeed \(w\) is affine in \(n\), derivatives of its log involve only powers of \((m+n)^{-1}\), and the orbit stays away from \(u=0\) for \(e<1\). Integration by parts arbitrarily many times gives absolute convergence at this order. This does not assume uniform convergence of the unexpanded PN series.

### Frequency of the precession harmonic

Set \(u=1+e\cos\chi,\ J=v\mathcal L_z/M,\ H=J-z\mathcal E\). The radial turning points give
\[
 \mathcal E^2=1-sv^2+s^2v^4 H^2,\quad
 J^2=1+(4-s)v^2H^2-z^2(1-\mathcal E^2).
\]
Indeed the Carter polynomial divided by \(r^4v^2\) becomes
\((2u-u^2-s)[1-v^2H^2(s+2u)]\).
The branch with \(\mathcal E,J\to1\) is regular in \(v^2\) at fixed formal \(z\). The azimuth equation yields
\[
 \frac{d\phi}{d\chi}=\frac{J-2v^2 H u}{(1-2v^2u+z^2v^2u^2)\sqrt{1-v^2 H^2(s+2u)}}
 =1+v^2\left[
 \frac{(4-s)(1-z)^2-sz^2}{2}+2zu-z^2u^2+
 \frac{(1-z)^2}{2}(s+2u)\right]+O(v^4).
\]
Use \(\langle u\rangle_\chi=1,\ \langle u^2\rangle_\chi=(3-s)/2\). The dimensionless time \(T=v^3t/M\) satisfies \(dT/d\chi=u^{-2}[1+O(v^2)]\), so \(M\Omega_r/v^3=s^{3/2}+O(v^2)\). It follows that
\[
 w_{m,-m}=3ms^{3/2}v^2\big[P(z)+O(v^2)\big]. \tag{2}
\]
Here and in this counting argument the remainder is at fixed formal \(z\). Expanding first at fixed \(q\) yields exactly the coefficient rule in (2). Since \(P(0)=1\), the logarithm of this frequency contains \(\log P(z)\) with weight zero. All higher corrections to this logarithm have positive weight.

## 2. The first frequency logarithm and why it is unique at this weight

Write \(X=\omega r,\ y=M\kappa/r,\ b=M\kappa\omega=yX,\ \epsilon=2M\omega\), with \(\kappa^2=1-q^2\). Here \(r\) is the physical radius. Strip \(X^{\ell+2}\) and the common unit phase \(\exp(i\epsilon\log\epsilon)\) from \(R^{\rm in}/W\). The phase is independent of position and drops out of the squared mode, including all radial source derivatives.

We first work at fixed \(y\) and fixed physical spin, so a logarithm of \(y\) is independent of frequency. In the notation of [matching.md](../matching.md), regulate \(\ell\) by \(L\) on its small circle. The horizon solution and incident coefficient of [Sasaki and Tagoshi, sections 4.2–4.5](https://arxiv.org/abs/gr-qc/0306120) give the stripped kernel as
\[
 (2b)^{\nu-\ell}\,\frac{\mathcal H(L,b,y)}{1+(2b)^{2\nu+1}\mathcal G(L,b)},
 \qquad \nu=L+O(b^2).
\]
Indeed \(K_\nu=(2b)^{-2-\nu}\widetilde K_\nu\), and \(\mathcal H\) equals the horizon series times \((2y)^{\ell+2}\) and an analytic translation phase divided by \(2i\widetilde K_\nu A_+^\nu\). The functions \(\mathcal H,\mathcal G\) have ordinary expansions on the circle. The second term in the denominator starts beyond quadratic order for all \(\ell\ge2\).

For clarity, the first three coefficients of \(\mathcal H\) are **regular at \(L=\ell\)**. To verify this, only \(f_0=1,f_{\pm1},f_{\pm2}\) enter, since the remaining minimal coefficients start at \(b^3\) or higher on the circle. In the three-term recurrence the leading diagonals at \(n=\pm1,\pm2\) are \(n(n+2L+1)\), nonzero at \(\ell\). The first diagonal corrections needed only for \(n=\pm1\) are regular. The off-diagonal steps to \(n=-1,-2\) have denominators containing \(L,L-1\), respectively, which are nonzero. The Gauss functions at fixed exterior radius are regular in their parameters and the positive-index matching terms have no singular denominator. In the negative-index \(D_{-j,j}\) sum for \(\widetilde K_\nu\) the factors
\[
 \prod_{a=1}^{j} (\nu-1-a-i\epsilon)^{-1},\qquad j=1,2,
\]
cancel against the factors \((\nu-1-a-i\epsilon)(\nu-1-a+i\epsilon)\) of the \(j\) successive \(\alpha_{-a}\) steps. This cancellation can be made before differentiating at zero frequency. Other gamma factors are regular, with nonvanishing leading incident coefficient for physical spin. The zero-index recurrence for \(\nu\) through quadratic order uses only the first neighbours, also regular. Hence Laurent extraction at \(L=\ell\) through this order introduces no frequency log from a regulator pole.

It follows that through order \(b^2\) the only frequency logarithm of the stripped kernel is its static value multiplied by
\[
 \nu_2\epsilon^2\log(2b),\qquad
 \nu=\ell+\nu_2\epsilon^2+O(\epsilon^3).
\]
For \(\ell=2\), inserting the spin \(-2\) separation eigenvalue through \((a\omega)^2\) into the \(n=0\) recurrence gives
\[
 5\nu_2+2+\frac46-\frac{q^2}{4}\frac{50(9-m^2)}{945}
 -\frac{25}{210}\left(1-q^2+\frac{m^2q^2}{9}\right)=0,\qquad
 \nu_2=-\frac{107}{210}.
\]
The last term is the \(n=1\) neighbour. The \(n=-1\) neighbour vanishes at this order because of \((\ell-2)^2\). The complete cancellation of \(q^2\) is essential. The multiplier is independent of \(r\), so it factors through the radial source and orbit integral. Squaring therefore gives, relative to the static kernel flux,
\[
 -\frac{428}{105}(M\omega)^2\log|M\omega| \tag{3}
\]
up to terms independent of the frequency logarithm. As a normalization check, the corresponding \(\log X\) coefficient for the circular \(m=2\) mode with \(X=2v\) at lowest order is \(-1712/105\) times \(v^6\).

### Separate radial-equation check of the coefficient

Work in \(M=1\) units and take \(\ell=2\). Set \(t=imq,\ \sigma=i\omega,\ \Delta=r^2-2r+q^2,\ K=(r^2+q^2)\omega-mq\), and factor
\[
 R^{\rm in}=\Delta^2\exp\left(-i\int K\,dr/\Delta\right)h.
\]
At zero frequency the ingoing solution has constant \(h\). Its normalization drops out of \((\log h)'=\sigma f+\sigma^2g+\cdots\), with prime denoting \(d/dr\). Define \(\mathscr D=\Delta\partial_r+6(r-1)+2t\). Substitution in the homogeneous equation of [derivation.md](../derivation.md) gives
\[
 \mathscr D f=10r+\frac{10}{3}t,\qquad
 \mathscr D g=2(r^2+q^2)f-\Delta f^2-\lambda_2 q^2,\qquad
 \lambda_2=\frac{50(9-m^2)}{945}.
\]
An independent check of \(\lambda_2\) uses the normalized first-order angular perturbation \((2/3)(x-m/3)S^0\), \(x=\cos\theta\). Projecting the second-order angular equation onto \(S^0\) gives \(\lambda_2=\langle 1-x^2-(8/3)x(x-m/3)\rangle_{|S^0|^2}\).

Matching successive powers of \(r\) fixes the asymptotics
\[
 f=\frac53+\frac2r+\frac{2-t}{r^2}+O(r^{-3}),\qquad
 g=\frac{5r}{63}+\frac{37}{63}-\frac{5t}{189}
       +\frac{214}{105r}+O(r^{-2}).
\]
The homogeneous solution of \(\mathscr D\) decays as \(r^{-6}\), so no integration constant affects these coefficients. The \(1/r\) in \(g\) produces \(-428\omega^2\log r/105\) in the logarithm of the squared kernel. The prefactor phase has unit modulus. To identify the frequency dependence, hold \(X=\omega r\ne0\) fixed in the overlap. After removing the common phase, the first Coulomb branch has an ordinary power series in \(b\) on the regulator contour, with variable powers of \(X\) and no variable powers of \(b\). The second branch is \(O(b^{2\Re L+1})\) there. Consequently no separate \(\log b\) survives through \(b^2\) at fixed \(X\). The order-\(\omega^2\), radius-independent log must complete \(\log r\) to \(\log|X|\), confirming (3) without using the MST value of \(\nu_2\).

### Excluding earlier logarithms in the joint small-frequency and large-radius expansion

One must still check that a higher order at fixed radius cannot move ahead of (3) when \(r\sim M/v^2\). The overlap bound (1) of [matching.md](../matching.md) gives explicit spin degree at most \(N+K\) for \(y^N b^K X^B\), with \(N,K,B\ge0\) after stripping the universal power. For a precession harmonic, (2) gives the lower weight bound
\[
 (2N+5K+3B)-(N+K)=3j+a,\qquad j=K+B,\quad a=N+K.
\]
Here \(j\) counts powers of frequency at fixed \(y\) and \(a\) counts powers of \(y\) at fixed \(X\). Logs are treated as separate symbols before substitution. The fixed-radius argument excludes frequency logs at \(j=0,1\) and gives (3) at \(j=2\), of weight 10 because \(M\omega=v^3w\). For \(j\ge4\) the bound is already at least 12.

Only \(j=3,\ a=0,1\) could compete at weight 10. In the two Coulomb waves of the normalized kernel, the second numerator branch starts at \(y^{2L+1}\) and the denominator correction at \(b^{2L+1}\) on the regulator circle. At \(a\le1\) the positive branch uses only \(n=0,\pm1\), with at most first-order coefficients in \(b\) and with \(\nu=L+O(b^2)\). The \(n=-1\) wave can carry \(\Gamma(L-2)\), whose simple pole is canceled by \((L-2)^2\) from its first recurrence step. Its confluent hypergeometric denominator starts at \(2L\), regular. All other coefficients are regular as well. Thus no pole can convert \(X^{L-\ell}\) into a frequency logarithm here. The same reasoning holds with radial derivatives at fixed frequency.

For the angular bracket the source and transfer give \(v^{2(\ell-2)}w^{2\ell+1}\), of weight \(6\ell-2\), before a possible frequency log. For energy the power of \(w\) increases by one, adding two to the weight. At \(\ell=3\) the angular weight is already 16 before the log, and \(j\ge2\) adds at least 6. At \(\ell\ge4\) the angular weight starts at 22. Within \(\ell=2\), the \(m=1\) source is \(O(v)\) at fixed \(z\), since its only grade-zero term is proportional to \(qv^2=vz\). Its square adds at least two. Consequently (3) with \(\ell=m=2,n=-2\) and its partner is the only contribution involving \(\log P(z)\) at angular weight 20 or energy weight 22, and none occurs at smaller weight.

## 3. Evaluating the eccentric coefficient

At fixed \(z\), the leading source on the precession harmonic is the Newtonian time average of the conjugate position squared in units of \((pM)^2\). In eccentric anomaly \(U\) this is
\[
 \widehat F_{2,-2}^{(0)}
 =\frac{1}{2\pi s^2}\int_0^{2\pi}
  (\cos U-e-i\sqrt{s}\sin U)^2(1-e\cos U)\,dU
 =\frac{5e^2}{2s^2}.
\]
Here \(w\to0\), so the Fourier phase \(\exp(iwT)\) tends to unity over a radial period. The paired angular flux is \(2w^5 |\widehat F|^2/(64s^{3/2})\), and the energy bracket is \(w/2\) times this. Multiply by (3), substitute \(w=6s^{3/2}v^2P(z)\) and keep \(\log P(z)\) from the log. This gives (1). The remaining terms of \(\log |M\omega|\) at this weight multiply \(P(z)^N\), which stops at degree \(2N\). Terms independent of frequency logarithms keep their ordinary grade and are already covered by the local projection at grades 0 and 1.

For angular momentum the correction at a given spin has grade \(20-k\). It first meets the odd-spin local answer at \(k=19\), then the even-spin answer at \(k=20\). Beyond this point the grade is negative, earlier than any local term. The identical argument for energy uses \(22-k\). In particular the 9.5PN \(q^9\) angular term lies safely below the threshold.

## 4. Nonvanishing at every subsequent spin

For \(k>2N\), differentiate \([x^k](1-x+9x^2/32)^\alpha\) at \(\alpha=N\) and put \(x=4z/3\). Each falling factorial of length \(k-j\) has one simple zero at \(\alpha=N\), giving
\[
 c_{N,k}=\left(\frac43\right)^k(-1)^{N+1}N!
 \sum_{j=0}^{\lfloor k/2\rfloor}
 \left(-\frac9{32}\right)^j
 \frac{(k-N-j-1)!}{j!(k-2j)!}. \tag{4}
\]
To rule out cancellation, write \(k=2h+r\), \(r=0,1\). The ratio of summand \(h-d\) to summand \(h\), for \(1\le d\le h\), is
\[
 \left(-\frac{32}{9}\right)^d
 \frac{(k-N-h)_d\,h(h-1)\cdots(h-d+1)}{(2d+r)!},
\]
where \((\cdot)_d\) is rising. The denominator factorial contains at most \(2d\) factors of two and the numerator contains at least \(5d\). Every such ratio is even over an odd denominator. After division by the final summand the sum is therefore odd over an odd denominator, hence nonzero. This proves nonvanishing for every \(k>2N\) and every \(0<e<1\) in (1).

## Reproduction and scope

Run from the project root with Python and SymPy 1.14.

    uv run --no-project --with sympy==1.14.0 python soft/check.py

The [check](check.py) verifies the turning-point factorization, mean advance, eccentric Fourier coefficient, cancellation of spin in the quadratic MST exponent, independent angular and radial calculations, normalization and the six rational entries. It compares two independent coefficient algorithms through \(k=120\). The proof above extends the finite checks to all \(k\). The program does not evaluate the unprojected 20PN flux or establish the analytic continuation assumptions of the linked radial argument. Formula (1) covers the first affected diagonals and the subsequent earliest explicit powers. At later orders in \(v\) for a fixed \(k\), further corrections to the precession harmonic and other modes matter.
