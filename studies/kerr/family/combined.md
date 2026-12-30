# First explicit spin terms at every order

[Combined coefficients through spin 100](leading.json) · [Combined generator](leading.py) · [Projected recurrence](README.md) · [Precession harmonic](../soft/README.md)

The entire proposed leading sequence uses a finite list of projected orbit averages plus a two-step scalar recurrence. This statement combines the [horizon matching](../matching.md), [source](../derivation.md) and [soft-frequency argument](../soft/README.md). It is conditional on those derivations. The checks here independently test the algebra of their combination.

## Rule

Use \(x=e^2,\ D=1-x,\ R=D^{3/2},\ v=p^{-1/2}\). Let \(a=0\) for outgoing axial angular momentum, \(a=1\) for outgoing energy. The normalization factors outside the brackets are
\((32/5)(\mu^2/M)v^7 R\) and \((32/5)(\mu/M)^2v^{10} R\), respectively.

Fix a spin power \(k\ge0\) and eccentricity \(0<e<1\). Let \(T=20+2a,\ N=7+a\). Use \(C_{a,k}(x)\) from [the projected recurrence](README.md), and set
\[
 B(z)=1-\tfrac43 z+\tfrac12 z^2,\quad
 c_k=[z^k]\,B(z)^N\log B(z),\qquad
 S_{a,k}(x)=-\frac{1560060}7(1+2a)c_k x^2 D^5 R^a .
\]
The first proposed explicit spin-\(k\) contribution inside the brackets is \(q^k v^j A_{a,k}\), where
\[
 j=\min(2k+(k\bmod2),\,k+T),\qquad
 A_{a,k}=
 \begin{cases}
 C_{a,k}, & k<T-1,\\
 C_{a,k}+S_{a,k},& k=T-1,T,\\
 S_{a,k},& k>T.
 \end{cases}
\]
The \(k=0\) row denotes the Newtonian term. The proposed result concerns the leading term in the explicit spin decomposition with the paper's special functions left separate. It does not give all PN terms at a fixed spin. At \(e=0\) the coefficient vanishes for \(k>5\), so this rule alone does not locate the first nonzero circular term there.

For example, the angular-momentum coefficient at spin 19 first occurs at \(v^{39}\), with
\[
 A_{0,19}= C_{0,19}+\frac{1415879746037}{84833493174144}x^2D^5 .
\]
At spin 21 its first term has already moved to \(v^{41}\), with
\[
 A_{0,21}=\frac{117396186233749}{149646281959190016}x^2D^5 .
\]
The transition spins of energy are 21 and 22. Its first change of PN order occurs at spin 23.

### Scalar recurrence

Write \(B=1+\alpha z+\beta z^2,\ F=B^N\log B\). The product rule gives
\(BF'-NB'F=B^N B'\). Thus \(c_{-1}=c_0=0\), and for \(k\ge1\)
\[
 k c_k=\alpha(N+1-k)c_{k-1}+\beta(2N+2-k)c_{k-2}
          +[z^{k-1}] B^N B'.
\]
The forcing vanishes for \(k>2N+2\). The [generator](leading.py) uses this recurrence without a coefficient table. For both observables it needs only the first 23 projected functions. At any higher spin it uses two previous rational numbers per observable.

## Sign, eccentricity and nonvanishing

The two contributing mechanisms have distinct eccentricity dependence. The statements below refer to the **coefficient inside the brackets**, excluding the factor \(q^k\) and the common flux normalization.

* Through \(k=T\), the sign is \((-1)^k\) and the magnitude is strictly increasing in \(e\) on \((0,1)\). This includes the four cases in which contributions at equal PN order must be added.
* At \(k>T\), the [nonvanishing argument for the logarithm](../soft/README.md) gives \(c_k\ne0\). The magnitude is then proportional to \(x^2(1-x)^{5+3a/2}\). It vanishes at both endpoints and has a unique maximum at \(x=4/(14+3a)\), by differentiation. Thus it is nonzero throughout \((0,1)\).

For the first claim write \(A=P+R Q\), now including any correction at equal order, and form the polynomial
\[
 Y(y)=(-1)^k\big[P(1-y^2)+y^3 Q(1-y^2)\big],\qquad y=\sqrt{1-e^2}.
\]
For \(d=\deg Y\), put
\[
 b_i=\sum_{r=0}^i\frac{\binom{i}{r}}{\binom{d}{r}}[y^r]Y.
\]
The binomial theorem gives \(Y=\sum_i b_i\binom di y^i(1-y)^{d-i}\). The finite calculation complete_leading in [checks.py](checks.py) verifies
\(b_0=b_1>b_2>\cdots>b_d\ge0\) for each of the 44 rows. It also verifies \(b_d=0\) precisely when \(k>5\). Differentiating this basis gives the degree-\((d-1)\) Bernstein coefficients \(d(b_{i+1}-b_i)\), all nonpositive with at least one strictly negative. Hence \(Y>0\) and \(Y'<0\) throughout \((0,1)\). Since \(y\) decreases as \(e\) increases, this proves the asserted sign and monotonicity. No sampling of eccentricities is involved.

## High-spin signs and decay

The first coefficients after the transition are positive. The first subsequent negative terms occur at \(k=36\) in angular momentum and \(k=40\) in energy, by exact rational recurrence. Their signs cannot stabilize. For each observable, at every fixed \(0<e<1\), the leading coefficients are positive with natural density \(1/2\) and negative with natural density \(1/2\), even if one restricts to a single parity of \(k\). This refers to the coefficient before multiplication by \(q^kv^j\).

Indeed, the two roots of \(B\) are \(\rho=(4+i\sqrt2)/3=\sqrt2\exp(i\theta)\) and its complex conjugate, with \(\sin\theta=1/3\). Put \(d_r=[z^r]B^N\). Splitting the logarithm into the sum of two logarithms gives the exact identity for \(k>2N\)
\[
 c_k=-2\operatorname{Re}\left[\rho^{-k}
    \sum_{r=0}^{2N}\frac{d_r\rho^r}{k-r}\right].
\]
Expanding \(1/(k-r)\) through \(r^N/k^{N+1}\) is uniform over this finite sum. Its moment \(\sum_r d_r\rho^r r^j\) is \((z\,d/dz)^j B(z)^N\) at \(z=\rho\). This vanishes for \(j<N\), and equals \(N!(\rho B'(\rho))^N\) at \(j=N\). Since \(\rho B'(\rho)=e^{2i\theta}-1=(2/3)e^{i(\theta+\pi/2)}\),
\[
 c_k=-2N!(2/3)^N\,2^{-k/2}k^{-N-1}
 \left[\cos\!\big((k-N)\theta-N\pi/2\big)+O(k^{-1})\right].
\]
The error is additive inside the brackets. The envelope therefore decays as \(2^{-k/2}k^{-8}\) for angular momentum and \(2^{-k/2}k^{-9}\) for energy. This also supplies an exact limit superior for the absolute coefficient scaled by the reciprocal envelope, since the cosine comes arbitrarily close to either extremum.

If \(\theta/\pi\) were rational, \(2\cos(2\theta)\) would be an algebraic integer as a sum of two roots of unity, whereas it is \(14/9\). Thus the rotation by \(2\theta\) is irrational. By equidistribution on the circle, within either parity the limiting fractions of angles with cosine positive and negative are both \(1/2\). The additive error can change the sign only inside arbitrarily small neighborhoods of the two zeros of cosine, whose limiting fraction tends to zero. This proves the sign law. The exact nonvanishing at every individual spin still uses the finite-sum proof in [the precession calculation](../soft/README.md).

## Reproduction

From the project directory, run

    uv run --no-project --with python-flint==0.9.0 python family/leading.py --max-spin 100
    uv run --no-project --with python-flint==0.9.0 --with sympy==1.14.0 python family/checks.py

Each JSON row lists the spin power k, the relative exponent j of v, the origin and the two rational coefficient lists in ascending powers of x. Empty lists represent zero. The checks compare the recurrence with both the [separate finite sum](../soft/check.py) and the root formula and verify all saved rows through spin 100. They also compare both projected sequences with the earlier [anomaly calculation](../kerr.py) through spin 16. All high-order comparisons share the physical matching assumptions.
