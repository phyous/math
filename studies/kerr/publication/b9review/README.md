# B9 referee check

**Finding.** I find no counterexample to the proposed signed B9 function as a coefficient of the formal post-Newtonian (PN) expansion at fixed eccentricity and fixed subextremal spin. I recommend including the regulator qualifications below with any derivation. The short review note alone relies on its supplements at the central step. This audit used the same perturbation equations, had access to the proposed answer and was conducted within the project. It provides a second calculation of parts of the proof. It gives no external replication, claim of priority, convergence result for finite velocity or verdict on the conjecture at arbitrarily high spin orders.

Run from this directory with Python and SymPy 1.14.0.

    python horizon_normalization.py
    python radial_average.py

Both programs are independent of the surrounding code and data files. [Saved output](checks.txt) gives the two exact polynomials and series through $e^{34}$. The final coefficient $123335169889/68719476736$ is a consequence of the same closed form. The [later fixed-spin test](../README.md) went through e⁴⁰, independently of these scripts.

## What is being tested

[Castillo et al., arXiv:2611.30437v1](https://arxiv.org/pdf/2611.30437v1), Eqs. (2.10)–(2.14), (2.20)–(2.26), (2.30)–(2.35), (2.41)–(2.44), (3.2)–(3.3), (3.26)–(3.28) and (B9), fix the conventions. The authors choose $\hat L=L_z/M-qE>0$ for specific angular momentum and put the orientation sign in $q$. At weak field $L_z$ is also positive. The outgoing flux uses $+m/(4\pi\omega^3)$ including the sign of $\omega$. The net power of $p$ is $-7/2-19/2=-13$. The outer minus sign in B9 is included in $F$.

The superscript S9 labels an explicit monomial. Declare the basis before extracting it. Keep the bare polygammas at $1\pm imq/\kappa$ and $\log\kappa$ separate, shift other arguments by the gamma recursion, and reduce positive pairs of $\kappa$ by $\kappa^2=1-q^2$. The first-party angular data file v3 also calls its dimensionless spin variable $a$. The source paper specifies explicit powers and the special functions, without prescribing a unique polynomial-division algorithm for every conceivable representation. At this order, the bound below prevents inverse powers of $\kappa$ from reaching the top monomial either way. Expanding the whole answer at $q=0$ does mix lower explicit powers into the ninth Taylor coefficient. No result here requires taking a physical spin past extremality.

## Two waves and the integer limit

Use [Sasaki and Tagoshi, gr-qc/0306120](https://arxiv.org/pdf/gr-qc/0306120), abbreviated ST, Eqs. (96)–(106), (121)–(126), (136)–(149). I use the symbols of [matching.md](../../matching.md). The following distinction is important.

* On a fixed small circle $|L-\ell|=\rho$, $0<\rho<1/4$, the negative-branch matching ratio has the factor $b^{2\nu+1}$ times a regular series. This holds on the **circle**.
* Castillo et al., p. 8, give order $\omega^{2\ell-1}$ at the **physical integer**, with an extra power when $mq=0$. Indeed one factor of the negative matching constant is
  \[
  \frac{\Gamma(-2\nu-1)\Gamma(-2\nu)}
       {\Gamma(2-\nu-i\epsilon)\Gamma(2-\nu+i\epsilon)}
  =c_\ell\frac{\delta^2+\epsilon^2}{\delta^2}
  [1+O(\delta,\epsilon)],\qquad \delta=\nu-\ell,\quad c_\ell\ne0.
  \]
  For physical $\delta\sim c\,\epsilon^2$ this costs two orders. The spin gamma quotient gives the additional zero at $mq=0$. Estimating the individual matching ratio at the integer by its contour order would fail.
* The analytic object to which Cauchy's formula applies is the **entire incident-normalized ingoing solution**. Neither matching constant separately has the required regularity. To select only two grades one can avoid using either radial Coulomb numerator after proving the degree bound. The horizon calculation in the next section automatically combines the waves.

Here are details that make the contour argument checkable. At fixed real subextremal spin and nonzero small positive frequency, normalize the horizon Frobenius coefficient once, independently of $L$. For real physical parameters the ingoing exponent has larger real part than the other exponent, and its positive-step recurrence is nonsingular. The separation parameter enters analytically. For analyticity at infinity, factor the outgoing solution as $P Q$ with $P=r^3e^{i\omega r_*}$. Direct substitution in Castillo (2.20) gives
\[
  (JQ')'+J B Q=0,\qquad J=P^2/\Delta,\qquad B=O(r^{-2}),
\]
uniformly in bounded separation parameters at fixed $\omega$. On a ray of angle $0<\theta<\pi/2$ out of large positive $r$, with the exterior logarithm branches, write
\[
 Q(r)=1-\int_r^\infty \frac{dt}{J(t)}
                   \int_t^\infty J(s) B(s) Q(s)\,ds .
\]
For $s=t+\tau e^{i\theta}$ the modulus of $J(s)/J(t)$ is bounded by a constant times $(1+\tau/|t|)^4 e^{-2\omega\tau\sin\theta}$. The integral operator has norm $O_\omega(1/|r|)$ there. The converging iteration is analytic in the separation constant. The ray solution gives the physical outgoing prescription by continuation from $\operatorname{Im}\omega>0$ (deform the ray there, then take the limit on the fixed angled ray). Continue inward over a regular radial interval. Thus the Wronskian defining incidence is analytic throughout the disk. This construction requires no bound uniform down to zero frequency.

Uniformity as $\omega$ decreases is needed on the boundary. There the diagonal-dominated recurrence after fixing $f_0=1$ gives tails bounded by $(C|b|)^k/k!$ at $n=\pm k$, by outward continued ratios $O(b/k)$ or a weighted Neumann series. In the negative Coulomb tail the ratio of gamma functions costs at most a polynomial in $k$ times $(2k)!/k!$ by reflection and Stirling. The confluent function stays uniformly bounded for small argument. In fact its coefficient ratio $(a-k)_j/(c-2k)_j$ is bounded by $C^j$ on the circle. For $j\le k$ compare factors directly. For $j>k$ bound numerator factors by $Cj$ and use the distance of $c$ from integers to bound the denominator product below by $(c_0 j)^j$ for some $c_0>0$, using the product of the distances of consecutive integers from the nearest pole. These estimates give geometric convergence for sufficiently small $|b/\hat z|$. Positive indices converge faster. They also allow fixed-order radial differentiation. The ST matching sums have the same factorial control from (144)–(145). This gives local expansions on the contour with an arbitrarily small power margin for $L-\ell$.

After multiplying incidence by $\omega^{L+3}$ its leading contour limit has the factor
\[
 \frac{\Gamma(3+t)\Gamma(2L+1)\Gamma(2L+2)}
      {\Gamma(L+1+t)\Gamma(L+3)\Gamma(L-1)} .
\]
The omitted factors are nonvanishing powers and phases analytic in the disk. The displayed expression has no zeros on or inside the circle for physical $t=imq/\kappa$. Rouché's theorem then excludes zeros of the rescaled incidence for sufficiently small frequency. Apply Cauchy's formula to the full ratio, using the finite-order expansion on the circle. Taking Laurent constant terms can produce logs from varying exponents, with no reduction in the integer order assigned on the contour.

The degree rule in matching.md passes the following checks. In ST (106) every factor $h$ in a recurrence step is accompanied by a $b$, and any term with a positive power of $d$ has one step of strictly smaller $h$ degree. For positive indices, each obligatory outward step through $\gamma_n$ provides $n+\eta+T$, canceling the spin denominator from ST (144) before any gamma derivatives. The only extra spin gamma quotient splits as in (2) of matching.md. Its finite product has degree $2\ell+1$, covered by the second numerator's $y^{2\ell+1}$ or the denominator's $b^{2\ell+1}$. A monomial at PN order $2N+3K+P$ has explicit spin degree at most $N+K$, strictly less if $d$ occurs. For negative powers of $\kappa$ this follows directly from the strict inequality for the numerator. At grade one, $K+P\le1$ and only $d^0$ is needed. The negative branch coefficient multiplying the gamma quotient is regular there. Its negative indices require only $f^\nu_k$ with $k\ge0$, two outward orders, and the gamma ratio $\Gamma(n-L-2)/\Gamma(2n-2L)$ at $n\le0$ has a finite limit. Thus neither a polygamma nor a variable-exponent logarithm can survive at that degree. Substitution $t=\pm m$ is legal only after this exclusion.

## A shorter quadrupole normalization from the horizon

[The normalization check](horizon_normalization.py) assumes that filtration. Hold small nonzero $y$ fixed and expand in $X$ so $b=yX$. The coefficients of $X^0,X^1$ relative to $X^4$ collect **all** powers of $y$ at these grades. At $d^0$, use $x=(1-r/D)/2$ for the ST horizon coordinate, distinct from the eccentricity variable. The regular coefficients at $L=2$ of $f_{-1},f_1$ divided by $ib$ are $0,5(3+t)/9$. Euler transformation in ST (97), (101)–(102) gives
\[
 R^{\rm in}=(-x)^{2+t/2}(1-x)^{2-t/2}
 \left[1+ib\left(2x+\frac{5(3+t)}9\left(1-\frac{6x}{3+t}\right)\right)\right].
\]
The Gauss polynomials for $n=0,1$ have degrees zero and one. Higher indices cost at least $b^2$ at fixed $y$. The horizon representation is regular in $L$ at these two orders, including the vanishing $n=-1$ term. It contains the full horizon boundary condition.

From ST (144)–(146), the normalized $C_{1,1},D_{-1,1}$ corrections divided by $ib$ are $-5(3-t)/9,0$. Including the exponential in $K_\nu$, the incident factors are
\[
 (2b)^4 K_\nu=\frac54\left[1+ib\left(2-\frac{5(3-t)}9\right)\right],
 \quad A_+^\nu=3i\left[1+ib\frac{5(3+t)}9\right].
\]
The other branch in the incidence is beyond these orders on the contour. Convert the incoming oscillation in $\hat z=\omega(r-r_-)$ to the tortoise convention of Castillo (2.25). The kernel receives $e^{-i\omega r_-}=e^{ib}$ in this projection. ST (149) as printed omits this constant translation when read with (136) in the shifted variable. Either overall unit phase cancels from a flux, and the convention should be stated for an amplitude.

Dividing by $2iK_\nu A_+^\nu$ and restoring the translation gives $-2/15$ times the static factor and a multiplier
\[
 1+ib\left[\tfrac23(1-2x)-\tfrac59 t\right]
 =1+\tfrac{2i}3 X+\tfrac59 ma\omega.
\]
Indeed $b(1-2x)=X$ and $ibt=-ma\omega$. Combining $(2b)^4$ with the horizon powers and putting $D=\pm ia$ yields the same static factor on either sheet,
\[
 X^4(1+a^2/r^2)^2\left(\frac{r-ia}{r+ia}\right)^{m/2}.
\]
This argument bypasses the individual negative-index Coulomb tails. Dropping a bare Coulomb numerator before imposing the horizon condition would remove terms needed for the cancellation in the draft.

## Source, orbit and exact radial-coordinate average

[The orbit check](radial_average.py) uses the **final** point-source coefficients in ST (25), (27), (29), (31). It checks the angular differential equation and full solid-angle normalization to first order, applies the radial derivatives before evaluating the worldline, then integrates the frequency term by parts. The result is the two moments in Eq. (6) of the preprint. The ST angular normalization converts with $\sqrt{2\pi}$, the Fourier comb supplies $2\pi$, and both signs of $m$ yield the factor $1/64$ in the flux. The geodesic residuals are tested against ST (22)–(23), through $v^3$ in the radial potential. Write $s=1-e^2$, $u=1/r$, $U=dr/dT$, $V=U^2$, $D_r=r^2+A^2$ and $L=D_r\dot\phi$. For differentiation one can stay in the radial coordinate, with $\dot u=-u^2 U$ and $\dot U=-u^2 V'/2$ by continuity at turning points. Here the prime differentiates in $u$.

Remove $i^j D_r^{m/2}e^{-im\phi}$ from the $j$th time derivative, and an additional $i$ for $m=1$. The remainder has the form $a_j+i U b_j$. The next pair follows from
\[
 a_{j+1}=-u^2(Vb_j'+V'b_j/2)+m(rV b_j-L a_j)/D_r,\qquad
 b_{j+1}=u^2a_j'-m(r a_j+L b_j)/D_r.
\]
The contraction is $-D_r^m(a_2a_3+V b_2b_3)$. After division by $u^2$ and using $H^2=(1-s A^2)^2+4A^2$, both orders are polynomials. For $I_j=\langle u^j\rangle_\chi$, integration of the derivative of $e\sin\chi\,u^{j-1}$ gives $jI_j=(2j-1)I_{j-1}-(j-1)sI_{j-2}$. The seeds are $1,s^{-1/2},s^{-3/2}$ at indices $0,-1,-2$. Keeping $\sqrt{s}$ as a variable permits an ordinary polynomial calculation. The normalized ratio has form $(H n_0+vn_1)/(d_0+v H d_1)$. Its $vA^9$ coefficient comes from $(n_1d_0-H^2n_0d_1)/d_0^2$. This independently reproduces both displayed polynomials identically. The checks against the proposed polynomials and Eq. (B9) enter only after the average.

For $n=-m$, any residual frequency logarithm after removal of the incident phase starts at the exponent shift or later. At fixed physical spin the scaled frequency is $O(v^2)$ and $\omega M=O(v^5)$, so $w^5(M\omega)^2=O(v^{20})$. This rules it out at $v^{19}$. For ordinary harmonics the Fourier coefficients of each finite-order smooth periodic factor decrease faster than any inverse power of $|n|$ at fixed $e<1$. The Parseval step is valid for the formal coefficient. A uniform asymptotic theorem for the unexpanded exact mode sum, or an exchange of the parabolic and PN limits, would require additional analysis.
