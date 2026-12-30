# A finite interpolation bound through relative order 45

**Claim.** In the formal infinity-flux calculation below, ten powers of
\(\kappa=\sqrt{1-q^2}\) suffice to clear all explicit spin denominators
through \(v^{45}\). Nine suffice through \(v^{41}\). The assertion applies
separately to the angular and energy brackets, the isolated precession
pair and the same pair with the positive-\(v\) part of its frequency
logarithm deleted. It applies with nonzero \(\pi\). The argument retains
the second Coulomb solution in the wave and in the incoming normalization.

## Statement and scope

Use \(M=1\), \(v=p^{-1/2}\) and the normalization of
[the precession calculation](../../soft/README.md). Let \(F_d\) denote a
coefficient of \(v^d\), \(0\le d\le45\), in either bracket. We may further
extract a coefficient in eccentricity or in the PN logs. Define
\[
 T_L=20,\quad T_E=22,\qquad
 c=\max(\lfloor d/2\rfloor,d-T),\quad
 b_d=\max(0,\lfloor(d-13)/3\rfloor).
\]
Write each contribution as \(\kappa^{-s}P(q,\kappa)\), \(s\ge0\).
Total degree counts both variables in the numerator. A representation
exists with
\[
 s\le b_d,\qquad \deg P\le c,\qquad
 \text{no monomial of degree }c\text{ with an odd positive power of }\kappa
 \text{ when }s=0.                                             \tag{1}
\]
In fact the terms at degree \(c\) for \(s=0\) can be taken to use \(q\)
alone. Here and below, existence of a representation suffices because we
interpolate in the single variable \(\kappa\) after selecting parity.

The inputs are the separated equations, the two-branch MST connection
formulas with the first ratio of sums, and the small-circle construction
in [matching.md](../../matching.md), including its overlap and incident
analyticity assumptions. We use its quadrupole reduction at grades zero
and one, the source power count of [§6](../../fixedproof/fixed-spin.md),
and the quadratic frequency logarithm in
[§2](../../soft/README.md). We give the additional degree and pole
arguments here. All statements concern formal weak-field coefficients
at fixed \(|q|<1\). No convergence of the PN series or limit at extremal
spin is required.

**Basis.** Keep \(\log\kappa\) and
\(\psi^{(j)}(1\pm imq/\kappa)\) as bare symbols with their numeric
arguments shifted to real part one first. At \(m=0\) use the expansion
of \(\log\Gamma\) at unity. The fixed values of all symbols, including
the signs labeling the two spin arguments, are held constant under
\(q\mapsto-q\) in the parity extraction. The same convention applies to
\(\pi\), Euler's constant, zeta values and constant logs. Expand the
nonconstant parts of the orbital and frequency logarithms in the
specified PN and eccentricity variables. This defines a representation
before any numerical substitution. No assertion of algebraic
independence for the physical special functions is needed. An appendix
below explains the relation to atom substitutions in an integer-index
MST expansion.

## 1. The only source of bare inverse powers

Put \(Y=1/r\), \(X=\omega r\), \(\epsilon=2\omega\),
\(N=2\ell+1\). Strip \(X^{\ell+2}\) and the common unit phase from the
kernel. Use \(L\) on the small circle around \(\ell\) of
[matching.md](../../matching.md), with
\(\nu=L+O(\omega^2)\), \(\delta=\nu-\ell\).
Write \(t=imq/\kappa\), \(\xi=-2i\omega/\kappa\), \(U=t+\xi\).
We show that a term with \(s\) *unpaired* shifts \(\xi\) is of the form
\[
 Y^a X^j\,\kappa^{-s} P(q,\kappa),\qquad
 a,j\ge0,\quad \deg P\le a-s.                                  \tag{2}
\]
Logarithms are temporarily separate. Variable exponents differing by
multiples of \(L-\ell\) are expanded in that regulator when taking the
Laurent constant. They supply logs and no extra inverse power.

* On the circle, use \(\omega\) as the recurrence variable. The two
  off-diagonals use \(\omega\kappa(x\pm U)\) up to factors regular in
  spin, and the diagonal uses \(\epsilon(\epsilon-mq)\). The angular
  eigenvalue has coefficients in powers of \(q\omega\). The diagonal
  pivots at zero frequency for \(n\ne0\) are \(n(n+2L+1)\) and the
  central derivative is \(2L+1\). Thus coefficients at order \(p\) of
  \(\nu-L\), \(f_n\), sums and unit inverses have degree at most \(p\)
  in \(q,\kappa\) with no spin denominator. Also \(f_n=O(\omega^{|n|})\).
  For either \(\eta=\nu,-\nu-1\), \(f_n^\eta\) at \(n>0\) contains
  \(\prod_{h=1}^n\omega\kappa(\eta+h+U)\) from the outward steps.
  The apparently dangerous divisor \((\eta+1+U)_n\) in the normalized
  \(C_{n,n}\) matching sum cancels and its replacement numerator has
  the same number of paired factors. The \(D\) sum has no such divisor.
  This works on the contour even where the integer-index formulas
  would require singular pivots.
* The Coulomb waves and their incoming coefficients obey (2) with
  \(s=0\) after stripping the respective branch powers. For \(n<0\)
  combine \(\omega^{|n|}\) with the negative wave power
  \(\hat z^{-|n|}\), where \(\hat z=X[1-(1-\kappa)Y]\).
  This leaves \(Y^{|n|}\) times a unit series. For \(n>0\) the first
  possible term is \(Y^n X^{2n}\). The apparent free \(U\) in the
  wave prefactor multiplies a log difference proportional to
  \[
    \log(1-(1+\kappa)Y)-\log(1-(1-\kappa)Y).
  \]
  At \(Y^p\) its numerator is divisible by \(\kappa\), leaving degree
  at most \(p-1\) after division. Hence this factor introduces no
  inverse power. Gamma functions with spin-independent base arguments,
  and derivatives \(r\partial_r\) at fixed \(\omega\), preserve (2).
* In the ratio of matching constants, the common horizon gamma factor
  cancels. The only remaining spin gamma ratio is
  \[
  \frac{\Gamma(\nu+1+U)}{\Gamma(-\nu+U)}
   =\prod_{h=1}^{\ell}(U+h+\delta)
    \prod_{h=-\ell}^{0}(U+h-\delta)\,
    G(\xi,\delta),\qquad
  G=\frac{\Gamma(1+t+\xi+\delta)}{\Gamma(1+t+\xi-\delta)} .
  \]
  The negative wave in the numerator has the factor
  \((\kappa\omega)^N X^{-N}=(\kappa Y)^N\). Each insertion in
  the geometric expansion of the incoming denominator has
  \((\kappa\omega)^N\). Numeric constants and deviations of exponents
  from integers are left implicit. The \(N\) powers of \(\kappa\)
  pair with all \(N\) finite factors because
  \(\kappa U=imq-2i\omega\). Only the Taylor expansion of \(G\) can
  supply an unpaired shift. Each such shift contributes
  \(-2iYX/\kappa\), proving (2). In particular a polygamma derivative
  caused by the regulator alone costs no inverse spin factor.

All products obey (2). At each requested order only finitely many terms
and finite Laurent principal parts occur. The contour extraction
preserves this support. This count uses neither a growth estimate of a
physical polygamma nor an expansion around zero spin.

## 2. The extra three powers

For the ordinary frequency scaling \(X=O(v)\), \(Y=O(v^2)\), a
numerator insertion carrying \(s>0\) costs at least \(2N+3s\) powers
of \(v\), a denominator insertion at least \(3N+3s\). A second
insertion of either kind adds at least ten powers beyond the shift
cost. The flux supplies \(2(\ell-2)\) more powers. The only way a
term with \(s>0\) can occur below \(13+3s\) is a *single* second-wave
numerator at \(\ell=2\), with zero, one or two powers left after
\(Y^5\omega^s\) is accounted for.

At this accuracy every remaining ordinary frequency series is taken at
its constant term, including \(\delta=L-\ell\). For \(s>0\),
\[
 [\xi^s]G(\xi,L-\ell)=O(L-\ell)
\]
because \(G(\xi,0)=1\) identically. This identity holds even for
arbitrary bare gamma jets. A pole from a different factor would spoil
the conclusion. Here none occurs.

1. The two normalized matching sums start at one. The static
   \(\Gamma(2\eta+1)\Gamma(2\eta+2)/\Gamma(\eta+3)^2\) at
   \(\eta=-L-1\) has its two simple poles canceled. The incoming gamma
   quotient \(\Gamma(\eta+3)/\Gamma(\eta-1)\) is a polynomial nonzero
   at both branch indices.
2. The remaining possibilities in the stripped wave are
   \(1,X,X^2,Y\). A positive index would cost at least \(YX^2\).
   For \(n=0\) the ratio
   \(\Gamma(n+\eta-1)/\Gamma(2n+2\eta+2)\) is regular at the negative
   index and the first two confluent denominators start at \(-4\)
   and \(-3\). For \(n=-1\) only the constant confluent term is
   needed, its gamma ratio is again regular, and
   \(f_{-1}^{-\nu-1}=f_1^\nu\) uses a nonresonant step.
   Elementary prefactors and Euler derivatives introduce no
   regulator pole.

Thus the Laurent constant vanishes in every exceptional case. The
combined flux, also with a slower frequency, has \(d\ge13+3s\) for
\(s>0\). This proves the pole part of (1). The argument does not
assume that powers of two individually resonant waves can be estimated
by setting \(L=\ell\) separately at general orders.

| Largest \(d\) | 19 | 23 | 41 | 45 |
|---|---:|---:|---:|---:|
| Maximum bare inverse power from this bound | 2 | 3 | 9 | 10 |
| Convenient even padding | 2 | 4 | 10 | 10 |

## 3. Numerator degree, including the precession logarithm

Set \(w=\omega/v^3\). With frequency logarithms kept separate, the
source and flux give the prefactor
\[
 v^{2(\ell-2)}w^{2\ell+1+\sigma},\qquad
 \sigma=0\ (L),\quad 1\ (E).
\]
All remaining orbital and source factors expand in nonnegative powers
of \(v,qv^2\) and \(w\), with \(w\) itself of nonnegative grade
\(d-2\deg P\). This follows from the two turning points and the
dimensionless source factors in
[§6 of the fixed-spin proof](../../fixedproof/fixed-spin.md). In
particular there is no remaining division by \(w\). By (2) a stripped
radial term has grade at least \(j+2s\). Modes with \(m+n\ne0\) keep
this bound on expanding their frequency logarithm, because the
constant term of \(w\) is nonzero and spin independent. With no
variable frequency log, the same count applies for \(m+n=0\).

For degree \(\lfloor d/2\rfloor\) only grades zero and one can enter.
They require the quadrupole and \(s=0\). The explicit reduction in
[matching.md, Supplement A](../../matching.md) gives the stripped
kernel at these grades up to its constant normalization,
\[
 (1+q^2Y^2)^2\exp[-im\arctan(qY)]
 \left(1+\tfrac{2i}3 X+\tfrac59 m q\omega\right).
\]
In particular no unpaired \(\kappa\) occurs. In that calculation the
second-wave coefficient at the retained grades is regular in the
regulator before taking its limit. Thus changes of the bare jets in
\(G\) or \(\log\kappa\), each carrying a factor of \(\delta\), have
no effect there. Constant gamma and phase changes carry either an
explicit \(\epsilon\), a correction of order \(\omega^2\), or a common
factor regular in \(L\) which is one at \(L=\ell,\omega=0\). The
combined grade-zero and grade-one coefficients are regular as shown
by the two-branch cancellation. All other factors at these grades
already use only \(q\).

For \(m+n=0\), \(m\ne0\), use the weight \(d-\deg P\). With
\(z=qv\), the orbital calculation of
[the precession harmonic](../../soft/README.md) gives
\[
 w=3m(1-e^2)^{3/2}v^2
     [1-\tfrac43z+\tfrac12 z^2+O(v^2)]
\]
at fixed formal \(z\). Its logarithm has nonnegative weight. The flux
prefactor has weight at least \(6\ell-2+2\sigma\), and (2) has weight
at least \(a+3j+s\), since \(X=v w/(1+e\cos\chi)\).
To use the improved bound for terms involving a frequency logarithm,
the following low-order exclusions matter.

* At fixed \(Y\), \(j\) is the frequency order. After removal of the
  common phase, the fixed-radius horizon solution and the growing
  incident factor have regular coefficients through \(j=2\) on
  taking \(L\to\ell\), apart from the explicit
  \((2\kappa\omega)^{\nu-\ell}\). In the MST proof only the first
  two neighbours on each side enter. The \(D\)-sum divisors
  \(\nu-1-h-i\epsilon\), \(h=1,2\), cancel against the two
  corresponding outward steps. The remaining diagonals are nonzero
  at this accuracy. The incident second branch starts at order
  \(2\ell+1\). Thus \(j=0,1\) give no frequency log. At \(j=2\) the
  only such term for \(\ell=2\) is the static kernel times
  \(-107\epsilon^2\log|\omega|/210\), up to frequency-independent
  logs. The cancellation of \(q^2\) in this factor follows from
  the quadratic angular eigenvalue, as derived in
  [§2 of the precession calculation](../../soft/README.md).
  The analytic deformation in the appendix preserves this argument.
* For \(\ell=2\), \(j\ge3\), a competing term of weight at most ten
  in the kernel would require \(j=3\) and \(a\le1\).
  Neither second-wave factor can enter. The positive wave at
  \(a\le1\) has only \(n=0,\pm1\) and first-order frequency
  coefficients. At \(n=-1\) the possible \(\Gamma(L-2)\) pole is
  canceled by \((L-2)^2\) from the first step. There is no regulator
  pole to give a log from \(X^{L-\ell}\), and \(\nu-L\) begins at
  order \(\omega^2\). Thus no frequency log occurs. For
  \(\ell\ge3\) the prefactor and \(j\ge2\) already give weight
  greater than \(20+2\sigma\).

It follows that terms using the variable precession logarithm have
weight at least \(T=20+2\sigma\). Equality can use only the displayed
quadrupole log factor, the leading frequency polynomial and the
weight-zero part of the remaining source and static kernel.
That part has no \(\kappa\) by (2) and the ordinary source count.
The stationary mode has zero flux. Removing the variable logarithm
removes this exception to the grade count. The same reasoning holds
for the isolated precession pair.

Combining the two counts gives \(\deg P\le c\).
When \(\lfloor d/2\rfloor\) controls \(c\), an ordinary term at the
bound has grade zero or one. When \(d-T\) controls it, a term using
the variable log at the bound has weight \(T\). Ties admit both
mechanisms. This proves the last part of (1). For the finite
eccentricity tests \(|n|\) is bounded by the half-degree.
At fixed eccentricity \(e<1\), the coefficientwise Fourier convergence
argument in [the precession calculation](../../soft/README.md)
also permits summation. Only finitely many multipoles occur.

## 4. Exactly what the parity interpolation extracts

For parity \(p=0,1\) choose \(k=c-((c-p)\bmod2)\), skipping \(k<0\).
Use even \(B\ge b_d\) and set
\[
 H(\kappa)=\frac{\kappa^B}{2q^p}
       \big(F_d(q)+(-1)^p F_d(-q)\big).
\]
After \(q^2=1-\kappa^2\) this is polynomial of degree at most
\(B+k-p\). To see the case \(k=c-1\), a contribution at the larger
degree \(B+c-p\) would require \(s=0\), total degree \(c\) and
an odd positive power of \(\kappa\). The last assertion of (1)
excludes it. A total-degree bound alone would leave one degree too
many in this parity.

Reduce each numerator by \(\kappa^2=1-q^2\), leaving at most one
positive \(\kappa\), or equivalently expand in Laurent monomials
\(\kappa^h q^u\) with positive even powers already eliminated.
The requested coefficient of \(q^k\) with no remaining \(\kappa\)
is
\[
 \boxed{\quad(-1)^{\lfloor k/2\rfloor}
       [\kappa^{B+k-p}] H(\kappa).\quad}                       \tag{3}
\]
Odd residual powers of \(\kappa\) cannot contribute to this even
index. An even negative power would require at least \(k+2>c\)
numerator powers of \(q\). Thus leaving inverse powers explicit or
splitting off polynomial quotients gives the same result here.
Equation (3) applies to the two highest parity indices at each
order, exactly the calls made by [transition.py](../../full/transition.py)
through its terminal orders. Extracting lower indices in general
would need subtraction of higher terms first.

The calculation is algebraic. Where the coefficients reduce modulo a
prime and the nodes are distinct with \(q\kappa\ne0\), the same
interpolation statement holds in that field. A [Laurent depth and
scalar divisor count](prime-reduction.md) covers the formal coefficients
at the test primes. The result certifies the degree
of the **formal target**. The proof does not certify a particular
integer recurrence implementation, its truncations or modular
pivots, or the rational height of a coefficient recovered from
residues. It also does not turn the finite tests into evidence of
uniqueness of an all-order physical model.

## Appendix. Bare gamma jets and continuation through the integer index

A subtlety with the contour proof is that regularity of a sum at the
*physical* values of special functions would not, by itself, justify
assigning independent values to them before removing a resonance.
Here the substitutions can be realized by analytic changes of the two
linear combinations used in the transfer function. This also explains
which integer-index representation the bound concerns.

Work at fixed physical spin and small nonzero frequency. Let
\(\mathcal M\) be counterclockwise continuation of radial Cauchy data
around both finite singularities, on a loop in the Coulomb overlap.
The coefficients of the radial equation and its initial-value problem
on the loop are analytic in the deformed separation parameter and in
\(\omega\) at zero. Its Wronskian is a constant times \(\Delta\), so
\(\det\mathcal M=1\). On the bounding circle the two convergent
Coulomb series are eigenvectors with eigenvalues \(e^{\pm2\pi i\delta}\).
Indeed \(\hat z\) makes one turn, \(1-2\kappa\omega/\hat z\) makes
none, and all confluent powers apart from the branch exponent differ
by integers. These eigenvalues are distinct there for sufficiently
small frequency. At zero frequency the eigenvalues are
\(e^{\pm2\pi i(L-\ell)}\) by the static exponents at infinity, also
following by analytic continuation of the trace. Choose a disk
strictly smaller than radius \(1/4\). For small frequency throughout
the disk the spectrum avoids the cut of the principal matrix logarithm.
Consequently
\[
 \mathcal J=\frac{\operatorname{Log}\mathcal M}{2\pi i},
 \qquad u=\tfrac12\operatorname{tr}\mathcal J^2
\]
are analytic there, even for a Jordan block. On the circle the
eigenvalues of \(\mathcal J\) are \(+\delta,-\delta\), and
\(u=\delta^2\). For any analytic odd function
\(A(x)=x\,a(x^2)\), the analytic operator
\[
 \mathcal E_A=\exp[-a(u)\mathcal J/2]
\]
multiplies the two waves by \(e^{-A(\delta)/2}\) and
\(e^{A(\delta)/2}\). The ratio of their multipliers is \(e^{A(\delta)}\).
This construction avoids division by a coalescing eigenvalue gap.

Here are the multipliers for exactly the unit-argument gamma convention
of [mst.hpp](../../full/energy/mst.hpp) and
[kernel.hpp](../../full/energy/kernel.hpp). Shift gamma factors by
integer recurrences first. Preserve integer phases such as \(i^{-N}\).
Let \(f(z)\) change \(\log\Gamma(1+z)\) and \(g(z)\) change
\(\log\Gamma(1+t+z)\), using analytic functions vanishing at zero.
Any prescribed finite collection of jets is possible by polynomials.
Use \(g=f\) at \(m=0\). Write \(l,h,p\) for changes of
\(\log 2,\log\kappa,\pi\) in the radial expressions, and set
\[
 D(x)=f(x-i\epsilon)-f(2x),\quad
 D_o(x)=D(x)-D(-x),\qquad
 S(x)=g(\xi+x)-g(\xi-x).
\]
The change of the log of the common positive-wave multiplier and
those of the two negative-to-positive ratios in the numerator and
incident denominator are respectively
\[
 \begin{aligned}
 C(x)&=D(x)+(x+i\epsilon)l+(\epsilon-i x)p/2,\\
 A(x)&=D_o(x)+2x(l+h)+S(x),\\
 B(x)&=2D_o(x)+2x(2l+h)-ixp+S(x).
 \end{aligned}                                                 \tag{4}
\]
For example, the unit gamma ratio of the positive wave contributes
\(D(x)\). The ratio of the two matching-times-incoming factors
contributes \(2D_o(x)\) because each uses the unit gamma factor
\(\Gamma(1+2x)^2/\Gamma(1+x-i\epsilon)^2\). The wave in the
numerator restores \(D(-x)-D(x)\). The powers of 2 and \(\kappa\)
and the incident phase give the remaining linear terms. All spin
gamma changes are confined to \(S\). When using these deformations,
effects of \(\pi\) on even zeta values are included in \(f\).
Other numeric and orbital logs can be assigned after radial matching.

Both \(A,B\) are odd. Moreover
\[
 C(x)+(A(x)-B(x))/2
 =\tfrac12[D(x)+D(-x)]+i\epsilon l+\epsilon p/2
 =:H(x^2)
\]
is even. Let \(R\) be the physical horizon solution and
\(\mathcal I\) its incoming coefficient functional. Up to the common
unchanged Wronskian normalization, the deformed quotient on the
circle is precisely
\[
 e^{H(u)}\,
 \frac{\mathcal E_A R}{\mathcal I(\mathcal E_B R)}.              \tag{5}
\]
The operators act on the solution data before evaluation at the
desired radius. They commute with continuation of the data to that
radius in the sense of conjugating the monodromy by the transport
matrix. Thus Euler differentiation gives the same construction for
the source derivatives.

At fixed positive frequency the numerator and incident functional are
analytic in the disk by the horizon Frobenius and outgoing solution
assumptions of [matching.md](../../matching.md). On the circle the
incoming second wave is uniformly smaller by a positive power of
\(\omega\). The leading rescaled incident coefficient is changed only
by \(e^{-B(L-\ell)|_{\omega=0}/2}\), analytic and nonzero in a
sufficiently small disk. The same Rouché argument excludes zeros of
the deformed incident denominator. This proves that (5) extends
through the disk and the contour gives its value at the integer.
At fixed exterior radius the deformed numerator is analytic in
\(\omega\) at zero. Its static value at \(L=\ell\) is unchanged,
since the static ingoing solution is the elementary horizon factor
times the terminating degree \(\ell-2\) polynomial and its
monodromy around both horizons is one. In the incident coefficient
through quadratic frequency order the change of the positive wave
is an analytic multiplier with unit static value at \(L=\ell\).
It introduces no frequency log, so the first log used in §3 persists.

Only finitely many gamma derivatives occur at any fixed order of the
contour calculation. Taking the analytic changes to be polynomials
with those jets proves the bare-symbol statement over characteristic
zero. This argument concerns the exact continued two-wave expression.
Approximating it by finite continued fractions and finite Laurent jets
in a program is a separate verification problem.

## Finite checks

Run from the project root with Python 3.10 or later.

    python3 publication/bounds/check.py

The script enumerates the possible exceptions in §§2–3. Independently
of the forecast table, it fits all available paired nodes by Newton
interpolation after padding by 12 and checks **both** ends of the
allowed Laurent support at every order. The six existing high-order
probes give maximum observed pole orders \(9,9,9\) in angular momentum
and \(10,10,10\) in energy. In the [new joint run](../testdata/joint.json)
with nonzero \(\pi\), both full brackets reach pole order 10 at or
before \(v^{45}\). The isolated slow-mode and muted-log rows
also pass. Across these archives the script checks 7,296
parity, order and eccentricity combinations. These data are internal
consistency checks on the predicted support. The analytic bounds above do not depend on the fitted values.
