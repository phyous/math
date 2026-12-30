# Reduction of the formal coefficient ring

The [degree proof](README.md) holds over characteristic zero. Here is
a conservative check that the formal target coefficients have no
scalar denominators involving any of the large test primes. We take
\(d\le45\), \([e^{2h}]\) with \(h\le4\), and the same gamma and
phase convention as in the proof. The same bounds below cover
\(h\le20\). The assertion concerns the regulated target. An alternative
implementation may introduce additional divisions on its way to that
target.

Use the separation deformation of [matching.md](../../matching.md)
with higher angular coefficients constant in \(L\), and put
\(\tau=L-\ell,\ x=\nu-L\). Count all ordinary explicit powers of
\(\omega\), including those inside \(f_n\) needed to cancel negative
powers of the wave coordinate. If their sum is \(p\), the \(Y\)-degree
in the stripped kernel is at least \(p\). Each negative wave power
is accompanied by a corresponding recurrence order or the indicated
matching power. Thus \(p\le22\) through \(d=45\) and only
\(|n|\le22\) is needed on the regulator circle. Any intermediate
recurrence index at order \(p\) lies within \(p\) steps of the
origin. The confluent Taylor index is at most 45, since the remaining
power of \(X\) before that Taylor series is nonnegative. Also
\(\ell\le24\).

## A bound on required Laurent depth

Write \(\mu\) for an upper bound on the pole order at \(\tau=0\).
Poles below are counted **before** relying on cancellations between
the two waves. At order \(p\ge1\), a sufficient bound for both
\(x\) and \(f_n\) is
\[
 \mu\le 6p-2.
\]
The same holds for the positive-index coefficients after dividing out
\(\prod_{j=1}^n\kappa(\eta+j+U)\) as in §1, without dividing out
\(\omega^n\). Indeed one can conjugate the positive half of the
recurrence by this product. The downward coefficient loses one paired
factor and the upward coefficient gains one. Neither acquires a new
regulator denominator.

For the induction, in any positive-frequency recurrence entry the
coefficient of \(\omega^r x^i\), \(r\ge1\), has pole order at most
\(i+1\). Of the consecutive integer arguments in the diagonal
denominator at most one vanishes. The off-diagonals have at most
one vanishing linear divisor as well. The \(n\ne0\) zero-frequency
diagonal pivot costs at most one further pole. Inserting \(i\)
positive-order coefficients of \(x\) leaves an upper bound
\(6(p-r)-2i+i+2\le6p-2\), even if the remaining recurrence coefficient
is \(f_0=1\). In a zero-frequency entry beyond its pivot, a factor of
\(x\) or \(x^2\) multiplies a positive-order \(f_n\) for \(n\ne0\),
paying the one pivot pole. At the central equation the linear term
in \(x\) is the nonsingular pivot \(2L+1\) and the only remaining
zero-frequency term is \(x^2\). This gives the claimed bound on each
product in the induction.

The normalized \(C,D\) matching terms beyond the constant each use
a positive-order \(f_n\) with the spin cancellation made first.
Their remaining descending or ascending linear denominator product
has at most one zero at \(\tau=0\) before expanding in \(x,\epsilon\).
A Taylor term of degree \(i\) in \(x\) and \(r\) in \(\epsilon\)
adds at most \(i+r+1\) poles. The previous estimate gives
\(6(p-r)-2-2i+i+r+1\le6p\). Sums and inverses with unit leading
term preserve \(\mu\le6p\).

For the gamma factors shift to unit arguments as in
[the kernel](../../full/energy/kernel.hpp). In the negative branch of
the matching-times-incoming coefficient the potentially singular
factor is
\[
 \frac{\Gamma(2\eta+1)\Gamma(2\eta+2)}
 {\Gamma(\eta+3-i\epsilon)\Gamma(\eta-1-i\epsilon)}.
\]
Its static factor is regular and nonzero. Away from the static term
the two numerator poles cost at most \(2+i\) poles at Taylor degree
\(i\) in \(x\). The denominator reciprocals are analytic.
For \(i\ge2\) the loss of \(2i\) in the \(x\)-estimate suffices.
For \(i=0,1\) and positive explicit \(\epsilon\)-degree the loss of
at least six suffices. Terms with zero explicit \(\epsilon\)-degree
are Taylor coefficients of the regular static quotient. The positive
branch has regular nonzero static factors. Hence the relative
matching-times-incoming multiplier obeys \(\mu\le6p\). Its integer
powers from the incident reciprocal preserve this bound.

The wave itself has at most one additional pole from the shifted
\(\Gamma(n+\eta-1-i\epsilon)\), costing at most \(1+i+r\) at
Taylor degrees \(i,r\). The confluent denominator is a reciprocal
gamma function with no pole. All remaining unit gamma factors,
variable exponent factors and the spin ratio at \(1+t\) are
analytic before substituting \(x\). Thus \(\mu\le6p+1\le133\)
suffices for a single radial expression. The Laurent constant is
taken separately on each radial expression before products in the
flux.

## Scalar divisors

The preceding count may be applied to each product after combining
the explicitly regular static gamma quotient. One needs at most 133
positive powers of the regulator in analytic factors and at most 22
additional frequency powers. Unit gamma and exponential Taylor
coefficients through order 155 therefore suffice. The following
counts deliberately allow slack.

* All nonzero integer offsets of the shifted gamma factors, recurrence
  entries, matching products and confluent denominators have absolute
  value below 200 by the index bounds above. The slopes of the
  vanishing linear factors have absolute value one or two. Static
  inverse gamma ratios use factorials of these integers. Central
  and noncentral pivots factor into such integer offsets.
* Unit gamma expansions use Euler's constant, zeta values and
  divisions by the Taylor indices. Even zeta values written in terms
  of \(\pi\) use factorials and Bernoulli numbers at the same orders.
  The ordinary Bernoulli recurrence only divides by the index plus
  one. All such primes are below 200.
* The scaled angular chain in [jet.hpp](../../full/energy/jet.hpp)
  uses \(j\le\ell+22\), cosine couplings with squared rational
  factors and the factored gap \((j-\ell)(j+\ell+1)\).
  Squaring the modes removes the overall harmonic normalization
  roots. Its rational prefactor uses factorials of indices below 100.
* In the orbital expansions one can use the explicit turning-point
  formula and the bivariate anomaly variables of
  [orbit.hpp](../../full/energy/orbit.hpp). The unit-series,
  exponential, logarithm and Fourier divisions have indices bounded
  by \(45+2h+2\), with additional powers of two. The nonzero stripped
  leading frequencies use \(m+n\) or \(3m\), with \(|m|\le24\)
  and \(|n|\le h\). Source and flux normalization use only small
  integers and the angular factorials already counted.

It follows that primes above 1000 are ample for the scalar divisions
of this construction. The test primes also admit \(i^2=-1\).
The spin denominators of the final form and the interpolation node
differences must be units at the chosen points. This reasoning
does not bound rational heights, certify ordinary floating-point
calculations or control the internal divisions of an unregulated
continued fraction evaluated directly at integer multipole.
