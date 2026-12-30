# Fixed-spin interpolation at relative order 23

This extends §§1–7 of [fixed-spin.md](fixed-spin.md). Keep the ingoing horizon condition and the two large-radius branches of the spin −2 radial solution throughout. The quantity considered is the infinity angular flux divided by its Newtonian prefactor, expanded at fixed subextremal spin. The explicit spin power is defined with the paper's logarithms and polygammas retained as functions.

## Result

Let \(F_{23}\) be the coefficient at \(v^{23}\). The same result holds coefficient by coefficient in eccentricity and in PN logarithms. Write \(\kappa^2=1-q^2\). In the function basis below,
\[
 \boxed{\displaystyle F_{23}=\frac{P_{15}(q)+\kappa Q_{13}(q)}{\kappa^4},
 \qquad [q^{11}]_{\rm explicit}F_{23}=[q^{15}]P_{15}.}
\]
Subscripts bound polynomial degree. The sign here is **positive** because \((1-q^2)^2\) is monic of degree four. No other contribution can reach degree 15 after clearing denominators. In particular the top coefficient is independent of the values assigned to the special functions in an algebraic interpolation. The fourth power is a convenient common denominator. The highest inverse power multiplying a bare polygamma is three.

## Which horizon data enter

Use the notation of the earlier proof, with \(h=M\kappa\), \(\theta=i\omega\), \(N=2\ell+1\), and \(D\) here denoting a target relative PN exponent. After extracting the leading radial power, a term \(\omega^j r^{-k}\) has PN exponent \(3j+2k\). The flux adds \(b_\ell=2\ell-4\). The free decaying integration constant enters at \(k=N\). The new condition is
\[
 3j+2N+b_\ell\le 23.
\]
For \(\ell=2\) this allows \(j\le4\), for \(\ell=3\) it allows \(j\le2\), and for \(\ell=4\) it allows only the static solution. Higher multipoles need no new decaying data. In particular the first unknown \(\ell=2\) constant at \(j=5\) would cost \(v^{25}\).

The two-polynomial construction of §2 works unchanged through \(j=4\). Its matrix determinant at descent degree \(d\) is \(d^2[d^2-N^2]\), nonzero for \(1\le d\le4\) and all \(\ell\ge2\). Thus it supplies the expansion of the full regular horizon solution through the extra order. Higher frequency orders *do* contribute below the resonance. For example, \((j,k)=(5,4)\) has order 23 for \(\ell=2\). These terms are fixed by the large-radius ODE recursion with the growing normalization chosen as in §4. A step of positive frequency order increases the PN exponent by at least one and preserves nonnegative excess. No unknown decaying constant can propagate back to an earlier order.

For the far connection, a term at fixed \(\omega r\) has frequency order \(p=j+k\). Only \(p\le7\) can enter, and its decaying datum has \(j=p-N\). Thus even at \(\ell=2\) the far connection requires decaying data only through \(j=2\). After factoring the leading incoming amplitude, the far operator and the variation-of-constants recursion preserve the same degree bound as in §4. Inverting the incoming series does too. Two insertions of the nonpolynomial response cannot occur by this order, since the first is at \(v^{13}\) for \(\ell=2\).

## Special functions at quartic frequency order

The combined resonant pair in equation (3) of the earlier proof is essential. Its bracket vanishes identically at \(\delta=0\), so divide by \(\delta\) before expanding. Here \(\delta=2(\nu-\ell)=O(\omega^2)\) and for \(k\ge N\) the common factor \((A)_k\) starts at \(O(\omega)\). Consequently the divided difference is needed only through the term linear in \(\delta\), since its quadratic term first affects \(j=5\). The spin-dependent gamma ratio contributes
\[
 \log\frac{\Gamma(z+\delta/2)}{\Gamma(z-\delta/2)}
      =\delta\psi(z)+O(\delta^3),
 \quad z=z_0-2M^2\theta/h,
 \quad z_0=1+imq/\kappa.
\]
It occurs with \(\delta\log x\) in (3). Apart from ordinary polynomials in \(q,\kappa\), the required functions after setting \(M=1\) therefore belong to the following list and its complex conjugate, with \(U_m=\log(2\kappa)+\psi(z_0)\),
\[
 U_m,\quad U_m^2,\quad
 \frac{\psi'(z_0)}{\kappa},\quad
 \frac{U_m\psi'(z_0)}{\kappa},\quad
 \frac{\psi''(z_0)}{\kappa^2},\quad
 \frac{\psi'''(z_0)}{\kappa^3}.
\]
The linear-in-\(\delta\) term can contain \(U_m^2\) and admits only one further frequency derivative. This explains the mixed product. The part independent of \(\delta\) permits three such derivatives. Each spin polynomial in (3) is of degree at most \(k\) in \(z\) and is multiplied by \((2h)^k\), so it creates no further pole. For physical \(m\ne0\), Stirling asymptotics give bounded \(U_m\) and \(\psi^{(s)}(z_0)/\kappa^s\) as \(\kappa\to0^+\). This is a statement about fixed PN coefficients and gives no uniform approximation to the extremal solution.

As a check on the new highest derivative, put
\[
 C_m=\frac{8}{15}mq(m^2q^2+\kappa^2)(m^2q^2+4\kappa^2).
\]
In the \(\ell=2\) radial expression of §7 the first \(\omega^4 r^{-5}\psi'''(z_0)/\kappa^3\) term has coefficient \(({-2i})^3 C_m/3!=4iC_m/3\). It follows by expanding the leading digamma term at fixed spin. In the circular flux its first occurrence is \(-64 C_2\bar\Psi^{(3,2)}/(3\kappa^3)\) at relative order 22, with the paper's convention \(i\bar\Psi=\psi^{(3)}(z_0)-\psi^{(3)}(\bar z_0)\).

## Corrected numerator count for both orders

An intermediate degree count in §7 of the earlier proof needs a correction. Factoring out \(h^{-s}\) recovers \(s\) units of degree in the numerator. A term at \(\omega^j r^{-k}\) has total length degree \(j+k\). If it contains a bare spin derivative of order \(s\), its numerator after extracting \(h^{-s}\) has length degree \(j+k+s\). Each shift of \(z\) uses \(M^2\), giving a spin-degree cap of \(j+k-s\) before the additional suppression below. This replaces the intermediate \(j+k-2s\) count. The final order-19 table and interpolation space are unchanged.

For the extra suppression, define \(I_{\ell js}=1\) when \(j-s=1\) or when \(\ell=2\) and \(j-s=2\), and 0 otherwise. Indeed the vanishing factor in \((A)_k\) at \(k\ge N\) is \(-2M\theta-(\nu-\ell)\). At first order it carries \(M\). For the second order at \(\ell=2\), the physical angular eigenvalue also guarantees this factor. To see it, write
\[
 \lambda=4-\tfrac{10}{3}ma\omega+\lambda_2(a\omega)^2+\cdots.
\]
The diagonal cosine matrix element is \(m/3\), the only off-diagonal squared matrix element is \(c_3^2=(9-m^2)/63\), and the angular eigenvalue gap is \(-6\). The quadratic eigenvalue including the \(+a^2\omega^2\) separation shift is
\[
 \lambda_2=1-m^2/9-c_3^2-16c_3^2/6=10(9-m^2)/189.
\]
Substitution in the §2 descending equations gives
\[
 [\theta^2]\nu
 =\frac{214}{105}M^2+
 a^2\left(\frac{2}{21}-\frac{2m^2}{189}-\frac{\lambda_2}{5}\right)
 =\frac{214}{105}M^2 .
\]
Thus the stated extra unit of suppression is valid. No assumption about the spin dependence of higher \(\nu\) coefficients is needed.

Before further multiplications, apply this to the resonant pair, where \(k\ge N\) and \(j\ge s+1\). Allowing all other factors of nonnegative excess, the spin degree of the numerator with the indicated denominator is at most
\[
 j+k-s-I_{\ell js}
 +\left\lfloor\frac{D-b_\ell-3j-2k}{2}\right\rfloor .
\]
This applies also to the mixed product with \(s=1\), and to the two undifferentiated functions with \(s=0\). Multiplication by the elementary factors, the two polynomial operators, the source, the orbit and the other amplitude respects this count. Each radial Euler derivative preserves it. The differential recursion and far normalization may transport the term but cannot lower its excess.

| Bare inverse power \(s\) | Maximum numerator degree at \(D=19\) | Maximum numerator degree at \(D=23\) |
|---|---:|---:|
| 0, terms containing the spin functions | 8 | 10 |
| 1 | 6 | 8 |
| 2 | 5 | 7 |
| 3 | absent | 5 |

The entries are upper bounds, counting each positive power of \(h\) or \(a\) as one before reducing \(h^2=M^2-a^2\). They need not all be attained.

## Clearing the denominator

At order 23, a term of spin degree 11 must have excess one. The only such terms come from the \(\ell=2\) kernel in §5 and the ordinary geodesic, angular and source factors with excess zero or one. These have no odd positive power of \(h\). The static primitive expands through \(h^2\), and the only first-frequency terms at the required excess are the elementary \(2i\omega r/3\) correction and the incoming normalization \(5ma\omega/9\). Every other term without the special functions has degree at most 10. For slow harmonics \(m+n=0\), the frequency-log terms of §6 still start no earlier than \(v^{15}\). The remaining eight powers of \(v\) permit at most eight additional spin powers beyond the first prefactor, which cannot reach 11. More explicitly, at far order \(p\ge1\) the slow prefactor starts at least at \(v^{10+5p}\) for \(\ell=2\) and carries degree at most \(p\), so the degree through order 23 is at most \(13-4p\).

After multiplication by \(\kappa^4\), the table and the ordinary terms of degree at most 10 produce at most degree 14 in \(q,\kappa\). Reducing \(\kappa^2\) then gives at most degree 14 in the polynomial branch and 13 in the branch with one \(\kappa\) extracted. The sole possible degree-15 term comes from multiplying the ordinary \(q^{11}\) coefficient by \(q^4\) in \((1-q^2)^2\). This proves the displayed result. The same count gives degrees 10 and 9 for the remainder after multiplying the order-19 flux by \(\kappa^2\), with the leading order-19 coefficient instead contributing at degree 11 with a minus sign.

## Verification and limitations

Run `python check.py` in this directory with SymPy 1.14 and mpmath. The script includes the quartic eigenvalue test and the physical quadrupole substitution.

The table can also be verified by finite enumeration.

```python
for D, expected in [(19, [8,6,5]), (23, [10,8,7,5])]:
    bounds = {}
    for ell in range(2, 5):
        b = 2*ell-4
        for j in range(1, 5):
            for k in range(2*ell+1, (D-b-3*j)//2+1):
                for s in range(j):
                    extra = int(j-s == 1 or (ell == 2 and j-s == 2))
                    degree = j+k-s-extra + (D-b-3*j-2*k)//2
                    bounds[s] = max(bounds.get(s, 0), degree)
    assert [bounds[s] for s in sorted(bounds)] == expected
```

For interpolation, the shifted gamma functions must first be reduced to the \(z_0\) basis. Hold the bare special-function symbols fixed across samples. Keeping their *physical numerical values* as the spin varies instead would generally violate the polynomial ansatz. The 30 polynomial coefficients are uniquely determined by any 31 distinct nonextremal spin samples in characteristic zero, or over an odd-characteristic field where all required divisions are defined. Indeed the difference of two putative fits would give 31 roots of \(P^2-(1-q^2)Q^2\), a polynomial of degree at most 30. The identity it would force is impossible for nonzero \(P,Q\) since \(1-q^2\) is not a rational-function square. This argument establishes uniqueness under the bound. It does not certify the input samples or evaluate the eccentric torus integral.

The proof is for formal fixed-spin PN coefficients with the near and far matching of §4. It does not assert convergence at finite velocity, a joint extremal and PN limit, or equality to the small-spin Taylor coefficient of the full flux. The present construction cannot simply be iterated through the next \(\ell=2\) horizon constant. At \(j=5\) the polynomial-pair matrix acquires a zero determinant at \(d=5\), requiring a new treatment.
