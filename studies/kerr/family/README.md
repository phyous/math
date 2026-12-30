# All spin orders of the projected quadrupole flux

[Combined PN rule and sign proof](combined.md) · [Projected coefficients through spin 20](projected.json) · [Generator](sequence.py) · [Checks](checks.py)

This note gives an exact recurrence, including the eccentricity dependence, for two sequences selected by the projected source and orbit. It gives the degrees at every spin and a polynomial law in the spin index for every fixed offset from the highest eccentricity powers. In particular, the degrees at spin nine follow from the source.

**Scope.** Use the [projected source](../derivation.md) and [projected geodesic](../b9_local.md) at fixed \(A=qv^2,\ v=p^{-1/2}\), through first order in \(v\). The result below is a theorem about these inputs. Identifying a projected term with a coefficient of the full physical PN expansion requires [matching](../matching.md) and control of soft frequencies. A harmonic with \(m+n=0\) has a logarithm whose small-\(v\) expansion can generate additional explicit spin powers. See [the separate analysis](../soft/README.md). The tables on this page always give the projected contribution alone. The [combined rule](combined.md) includes the precession correction and the resulting changes of PN order.

## Theorem

Put \(x=e^2,\ D=1-x,\ R=D^{3/2}\). Use the outgoing sign and strip the prefactors
\((32/5)(\mu^2/M)v^7R\) for angular momentum and
\((32/5)(\mu/M)^2v^{10}R\) for energy. Write \(t=A^2,\ \eta=vA\) and denote the observable by \(a=0\) for angular momentum \(L\), \(a=1\) for energy \(E\). Define
\[
 G_{a0}(t)+\eta G_{a1}(t)
   =\sum_{n\ge0}\sum_{b=0}^1 t^n\eta^b C_{a,2n+b}(x)
\]
where the second index of \(G\) denotes parity and that of \(C\) denotes spin. Spin \(k=2n+b\) multiplies \(q^k v^{2k+b}\).

1. For every \(n,b\) the coefficient is uniquely \(P_k(x)+R Q_k(x)\) with \(P_k,Q_k\in\mathbb Q[x]\), with the observable understood. The degree bounds for all \(n\) are \(n+1+a+b\) for \(P\) and \(n-1+a+b\) for \(Q\). The zero polynomial has degree \(-\infty\).
2. For every \(n\ge7\) the **exact degrees** are
   \[
      (\deg P_{2n+b},\deg Q_{2n+b})=(n+a+b-1,\ n+a+b-2).
   \]
   The lower orders are given in the table below.
3. In the variable \(D\), every fixed offset from either of these degrees has an eventually polynomial coefficient as a function of \(n\). The two leading coefficients are particularly simple. In the following table the polynomial part is \(P_k(1-D)\) and the radical multiplier is \(Q_k(1-D)\). The formulas hold for all \(n\ge9\). To convert a leading coefficient to \(x\), multiply it by \((-1)^{\deg}\).

| Observable | Spin | Leading coefficient of P in D | Leading coefficient of Q in D |
|---|---|---|---|
| L | \(2n\) | \((925n+29612)/16384\) | \(1405/2048\) |
| L | \(2n+1\) | \((337357n+358199)/196608\) | \(2631/16384\) |
| E | \(2n\) | \((-24455n+246815)/393216\) | \(-9235/98304\) |
| E | \(2n+1\) | \((-13990n-62409)/65536\) | \(-7805/49152\) |

The following are the exact degree pairs before the common threshold. A dash denotes a vanishing \(Q\).

| n | L even | L odd | E even | E odd |
|---|---|---|---|---|
| 0 | 1, – | 2, – | 2, – | 3, – |
| 1 | 2, – | 3, 1 | 3, – | 4, 2 |
| 2 | 3, 1 | 4, 2 | 4, 2 | 5, 3 |
| 3 | 4, 2 | 5, 3 | 5, 3 | 6, 4 |
| 4 | 4, 3 | **6, 4** | 6, 4 | 7, 5 |
| 5 | 5, 3 | 6, 5 | 6, 5 | 7, 6 |
| 6 | 5, 4 | 7, 5 | 7, 5 | 8, 6 |

As a concrete consequence, at spin 11 the projected angular-momentum function has
\[
\begin{aligned}
 P_{11}={}&-\tfrac{466107}{128}-\tfrac{483517}{24}x
 -\tfrac{12111671}{768}x^2-\tfrac{1770299}{1536}x^3\\
 &+\tfrac{55336163}{49152}x^4+\tfrac{1951877}{12288}x^5+\tfrac{4257}{256}x^6,\\
 Q_{11}={}&\tfrac{466107}{128}+\tfrac{7641059}{768}x+\tfrac{8934671}{3072}x^2
 -\tfrac{267833}{6144}x^3-\tfrac{141279}{4096}x^4+\tfrac{45}{2048}x^5 .
\end{aligned}
\]
At \(x=0\) the constant terms cancel. In fact all projected coefficients beyond spin five vanish at \(x=0\). On a circle \(r=1\), the angular-momentum expression in [the source calculation](../derivation.md) terminates at spin five, and energy differs by the orbital frequency \(1-\eta\) through the retained order.

## Local input

Use \(u=1+e\cos\chi\), \(Z=(u^{-2}+A^2)^{1/2}\exp(i\phi)\),
\(V=\dot Z\), \(H=(1-Dt)^2+4t\), \(h=\sqrt H=1+O(t)\). A dot denotes a derivative in scaled time. Work modulo \(v^2\). The moments and weights in the two fluxes are

| m | \(B_m\) | \(w_{Lm}\) | \(w_{Em}\) |
|---|---|---|---|
| 2 | \(Z^2\) | \(1/32\) | \(1/64\) |
| 1 | \(AZ+v(iA^2 V-2hZ)/3\) | \(1/16\) | \(1/16\) |
| 0 | \(Z\bar Z\) | \(0\) | \(1/192\) |

Here \(B_1=i\bar F_1/2\) in the convention of the projected source. For energy replace the angular-momentum frequency multiplier \(m\,w^5\) by \(w^6\). Here \(r=1/u\) and \(c\) is the spheroidicity in the source calculation. For \(m=0\) the normalized spherical function is \(\sqrt6 s_*(1-\cos^2\theta)\). Its first-order factor is \(1+2c\cos\theta/3\), as follows from the angular equation. At the equator the two angular operators give \(c/3,-4\). Substitution into the [equatorial source](../derivation.md) and integration by parts in the frequency term give
\[
 F_0=-\tfrac{\sqrt6}3(r^2+3A^2)+\tfrac{4\sqrt6}3 v A h .
\]
Only the part \(-\sqrt{2/3}\,B_0\) survives differentiation. The single \(m=0\) sum contributes \((2/3)/128=1/192\). The other two weights account for both signs of \(m\).

The derivative rules and orbit identities are
\[
\begin{aligned}
 \dot u&=-u^3\operatorname{Re}(\bar ZV),&
 \dot V&=-u^3(Z+2i\eta V),\\
 |Z|^2&=u^{-2}+t,& |V|^2&=2u-D+D^2(t-2\eta h),\\
 L_{\rm kin}&=\operatorname{Im}(\bar ZV)=h+\eta(D-4-D^2t+2u),&
 [\operatorname{Re}(\bar ZV)]^2&=|Z|^2|V|^2-L_{\rm kin}^2 .
\end{aligned}
\]
The following equations define four finite polynomials \(U_a,V_a\) without a list of fitted constants.
\[
\begin{aligned}
 hU_0+\eta V_0
 &=u^{-2}\sum_m w_{Lm}\operatorname{Im}(\overline{\ddot B_m}\dddot B_m),\\
 U_1+\eta hV_1
 &=u^{-2}\sum_m w_{Em}|\dddot B_m|^2 .
\end{aligned}
\]
The finite reductions in [sequence.py](sequence.py), functions dt, invariant and local_fluxes, implement exactly these rules. For a monomial \(u^j Z^r\bar Z^s V^l\bar V^m\) the phase cancels, so \(r+l=s+m\). Pair conjugates, then use \(u\bar Z V=u\operatorname{Re}(\bar Z V)+iu L_{\rm kin}\) and its conjugate. The leftover power \(j-r-s-2\) is nonnegative in each term. The odd powers of the real inner product cancel. Reducing \(h^2=H\) gives polynomial coefficients of \(u^0,\ldots,u^9\) and the displayed factors of \(h,\eta\). For example
\[
 U_0=\frac{uD(1-Dt)}4+\frac34 u^3(1+(4-D)t)-\frac{15}{16}u^4t.
\]

## Generating function and recurrence

Let angle brackets denote uniform average in \(\chi\). For an auxiliary variable \(z\) set
\[
 W(z)=(1-z(D+2u))^{-1/2},\qquad
 \mathcal B_z[f]=\frac{\langle W(z) f\rangle}{R\langle W(z)u^{-2}\rangle}.
\]
All local polynomials are evaluated at \(t\), independently of \(z\). Write \(\mathcal B=\mathcal B_t\) and
\(\mathcal B'[f]=\partial_z\mathcal B_z[f]\vert_{z=t}\). Since the radial time element uses \(z=t-2\eta h\), Taylor expansion through first order gives
\[
\boxed{\begin{aligned}
 G_{00}&=h\mathcal B[U_0],&
 G_{01}&=\mathcal B[V_0]-2H\mathcal B'[U_0],\\
 G_{10}&=\mathcal B[U_1],&
 G_{11}&=h\big(\mathcal B[V_1]-2\mathcal B'[U_1]\big).
\end{aligned}}
\]
The derivative acts only on the averaging weight and its denominator. Differentiating the explicit powers of \(t\) in the moments would count a spurious contribution.

Only one three-term recurrence is required to generate the averages. Put
\(M_{nj}=\langle(D+2u)^n u^j\rangle\). Integrating
\(1/(1-z(D+2u))\) gives
\[
 \sum_{n\ge0} M_{n0} z^n =
 [1-2(D+2)z+D(D+8)z^2]^{-1/2}.
\]
Consequently \(M_{00}=1,\ M_{10}=D+2\) and
\[
 (n+1)M_{n+1,0}=(2n+1)(D+2)M_{n0}-nD(D+8)M_{n-1,0}.
\]
Obtain the next nine rows from \(2M_{n,j+1}=M_{n+1,j}-D M_{nj}\). For \(j=-2,-1\) keep \(N_{nj}=R M_{nj}\) and start with \(N_{0,-2}=1,\ N_{0,-1}=D\). Then
\[
 N_{n+1,-2}=D N_{n,-2}+2N_{n,-1},\qquad
 N_{n+1,-1}=D N_{n,-1}+2R M_{n0}.
\]
Multiply each row by \(c_n=\binom{2n}n/4^n\) to obtain the coefficients of the required \(W\) averages. The denominator \(T=R\langle W(t)u^{-2}\rangle\) has constant term 1. For \(g=f/T\), use \(g_n=f_n-\sum_{j=1}^n T_jg_{n-j}\). Obtain \(h\) from \(2Hh'=H'h\) with \(h(0)=1\).

This proves closure in the ring \(\mathbb Q[D,R]/(R^2-D^3)\), including the derivative in the odd terms. Representation in the basis \(1,R\) is unique because \(D^3\) is not a square in \(\mathbb Q(D)\). The algorithm uses \(O(N^2)\) univariate polynomial operations through spin \(2N\).

## Proof of the degree and coefficient laws

Use the formal substitutions \(D=s^{-2}, R=s^{-3}, t=s^2 y,\ \xi=su,\ c=1-y\). This extracts degrees in \(D\) and makes no continuation assumption about the physical orbit. Define
\[
 J=3+a+2b,\qquad F_{ab}(s,y)=s^J G_{ab}(s^2y).
\]
For example a term \(t^nD^i\) in the polynomial part contributes \(s^{J+2n-2i}y^n\) in \(F\). The radical part contributes \(s^{J+2n-2i-3}y^n\). These exponents have opposite parities.

**Claim.** There are no negative powers of \(s\). Write \(F_j=[s^j]F_{ab}\),
\(g=2+b\) for angular momentum and \(g=4\) for energy. Then
\[
 F_j(y)=\frac{B_j(y)}{(1-y)^{m_j}},\qquad
 m_j=\max(0,j-3+a),\qquad \deg B_j\le g+j+m_j .
 \tag{1}
\]
The rows before \(j=1-a\) vanish. In particular the first radical row for \(L\) occurs no earlier than \(j=2\).

To prove the claim, say a series has bounds \((p,q)\) when its \(s^r\) coefficient is rational in \(y\), has no finite pole away from 1, has order at 1 at least \(p-r\), and grows at infinity no faster than \(y^{q+r}\). All series in this count have only nonnegative powers of \(s\). Bounds add under products. A \(y\) derivative lowers both entries by one.

* The moments \(\langle\xi^j\rangle\) are polynomials in \(s\), since \(\xi=s+\sqrt{s^2-1}\cos\chi\) and the odd cosine powers vanish. For odd \(j\) they are divisible by \(s\).
* The common factor \(c^{-1/2}\) in \(W\) cancels. The remaining weight is
  \[
     W_*=\sum_{r\ge0} c_r (2ys\xi/c)^r .
  \]
  Its bounds are \((0,0)\). Each coefficient has growth at infinity of at most degree zero. For the denominator \(T_*=R\langle W_*u^{-2}\rangle\), the terms \(r=0,1\) sum to \(1+y/c=1/c\). Hence
  \[
    cT_*=1+\sum_{r\ge2}c_r\,2^r y^r c^{1-r}s^{r-1}\langle\xi^{r-2}\rangle .
  \]
  The correction has positive \(s\) order and bounds \((0,0)\). Its geometric inverse gives \(1/T_*\) bounds \((1,1)\). The expression \(h=c(1+4s^2y/c^2)^{1/2}\) also has bounds \((1,1)\).
* Multiply \(U_a\) by \(s^{3+a}\), and \(V_a\) by \(s^{5+a}\). For each row \(s^r\xi^j\), the local coefficient in \(y\) has order at 1 at least \(p-r\) and degree at most \(q+r\) with the following \((p,q)\), except that \(U_0\) has degree one at \(r=0\). Its \(r=0\) terms are odd in \(\xi\) and therefore gain the needed power of \(s\) after weighting and averaging. The \(r=0\) terms of \(V_0\) are odd as well.

  | Scaled local polynomial | p | q |
  |---|---:|---:|
  | \(U_0\) | 1 | 0 |
  | \(V_0\) | 2 | 2 |
  | \(U_1\) | 1 | 3 |
  | \(V_1\) | 0 | 2 |

  This finite algebra is checked in local_bounds in [checks.py](checks.py). Specifically, group a monomial \(u^jt^kD^w\) with its coefficient into row \(r=J+2k-2w-j\) of \(\xi^j\), multiplying by \(y^k\). Each \(r\) is nonnegative. Check divisibility of each row by \(c^{\max(0,p-r)}\). The two leading angular rows are \(c(\xi+3\xi^3)/4\) and \(3c^2(\xi+4\xi^3)/4\). The \(s^1\) row of \(V_0\) is divisible by \(c\). For the leading energy row of \(U_1\), substituting \(y=1\) gives zero separately in powers \(2,4,6,8\) of \(\xi\). These are all the required positive orders of vanishing.
* After multiplying by \(W_*\) and averaging, the four numerator bounds in the table hold. The exception for \(U_0\) is removed either by the odd moment or by a positive power of \(s\) in \(W_*\). For the weight derivative \(\mathcal B'\), use \(s^{-2}\partial_y\) on \(W_*\) and its normalization with local rows held fixed. The extra \(s^{-2}\) cancels the extra \(s^2\) in the odd scaling. The remaining derivative lowers both bounds by one. The exception for \(U_0\) is still removed because the derivative of the constant weight vanishes.

Adding the bounds in the boxed generating functions gives \((3,2),(3,3),(2,4),(2,4)\) for \(L\) even, \(L\) odd, \(E\) even, \(E\) odd. This proves (1). The odd angular rows at \(r=0\) have zero average at \(s=0\), giving the additional vanishing there. The first nonnegative \(s\) powers of the appropriate parity now give the general upper bounds on \(\deg P,\deg Q\).

**Finite extraction.** Each fixed \(j\) gives one sequence of coefficients in \(D\), with index \(i=n+(J-j-3\delta)/2\), where \(\delta=(J-j)\bmod 2\) selects \(P\) or \(Q\). Equation (1) implies that each such sequence is eventually polynomial in \(n\) of degree at most \(m_j-1\), or eventually zero when \(m_j=0\). To compute it exactly only \(n=0,\ldots,g+j+m_j\) are needed. Multiply these terms by \(c^{m_j}\) and truncate at the proven degree. This determines \(B_j\) identically.

For \(j\le3-a\), \(m_j=0\) and \(g+j\le6\), so these rows end before \(n=7\). The next two rows are \(j=4-a\) with denominator \(c\), selecting \(Q\), and \(j=5-a\) with denominator \(c^2\), selecting \(P\). The first numerator has degree at most eight, the second at most ten. Thus for \(n\ge9\) the corresponding coefficients are respectively \(B_j(1)\) and \((n+1)B_j(1)-B'_j(1)\). Applying the exact recurrence through \(n=10\) gives the four pairs displayed above. The constants are nonzero and none of the affine expressions has an integer root. Direct extraction at \(n=7,8\) shows both coefficients nonzero there as well. The function edge_certificate in [checks.py](checks.py) executes these finite steps and verifies subsequent terms. This proves the exact degree statement.

More generally, the coefficient at offset \(r\ge0\) below the eventual leading degree corresponds to \(j=5-a+2r\) for \(P\) or \(j=4-a+2r\) for \(Q\). Its eventual polynomial in \(n\) has degree at most \(2r+1\) or \(2r\), respectively. The same holds in \(x\) after removing the alternating sign \((-1)^i\) at power \(i\). Indeed the substitution \(D=1-x\) combines these finitely many higher coefficients with factors \(\binom{i+l}l\) of degree \(l\) in \(n\), while moving \(l\) places toward the leading degree lowers the polynomial bound by \(2l\).

### How many eccentricity coefficients determine a function?

For degree bounds \(p,q\ge0\), the first \(p+q+2\) Taylor coefficients, starting at \(x^0\), determine the function. In the \(D\) basis the columns are \((1-x)^\lambda\) for \(\lambda=0,\ldots,p\) and \(\lambda=3/2,\ldots,3/2+q\). The coefficient in row \(j\) is the degree \(j\) polynomial \((-1)^j\binom{\lambda}{j}\) in \(\lambda\). The determinant is a Vandermonde determinant multiplied by the nonzero product of leading coefficients. Every initial segment of rows has full row rank. For the spin-nine angular term, \(p=6,q=4\), so the data through \(e^{20}\) alone leave one degree of freedom. Adding \(e^{22}\) suffices in this class. The recurrence uses no fitted eccentricity coefficients.

## Reproduce

From the project directory, generate through any selected nonnegative spin power or run the checks.

    uv run --no-project --with python-flint==0.9.0 python family/sequence.py --max-spin 20
    uv run --no-project --with python-flint==0.9.0 --with sympy==1.14.0 python family/checks.py

The generator consumes no flux data. The tests compare the saved exact functions, exercise both families through spin 100 and check the circular cancellations, the finite algebra above and the axisymmetric source. The separate [anomaly code](../kerr.py) is run through spin 16 for both observables. This comparison includes six spin powers above the published tables and shares the same physical projection. Published angular controls and 40 nonzero energy coefficients come from the [references and data release](../README.md#sources-and-data-rights).
