## Abstract

Consider a two-dimensional lattice of unit area, up to rotations, with the usual attractive and repulsive Lennard–Jones lattice sums. We construct one real statistic from their product and the signed area of their shape gradients, using only the original lattice and cells of indices two and four to remove divergence. It has mean zero, and its averages over all finite-index sublattices span the entire mean-zero square-integrable space of lattice shapes. The gradient term detects the odd Maass spectrum that ordinary distance sums miss. Consequently repeated averaging of this fixed statistic recovers the full operator norm for every finite real polynomial in the prime Hecke averages. At index $p$, its root mean square decays at exponential rate $2\sqrt p/(p+1)$ if and only if the level-one weight-zero Ramanujan bound holds there.

## A single observable for changing cells

Changing the cell of a periodic calculation can change a measured quantity. Here we ask a theoretical inverse question. If we know the average of **one** quantity over all sublattices of each index, how much information about shape can that family represent? We use signed linear combinations of those averages and measure error in mean square over the starting shape.

Write $z=x+iy$ with $y>0$. The lattice $\Lambda_z=y^{-1/2}(\mathbb Z+z\mathbb Z)$ has area one. Its shape, modulo rotations and changes of positively oriented basis, lies on
$X=\mathrm{PSL}_2(\mathbb Z)\backslash\mathbb H$. We distinguish reflections. Use probability measure $d\mu=(3/\pi)dx\,dy/y^2$ on a fundamental region. For $s>1$ put
$$
 E_s(z)=\frac{1}{2\zeta(2s)}\sum_{v\in\Lambda_z\setminus\{0\}}|v|^{-2s}.
$$
Thus $E_6,E_3$ are normalized inverse twelfth and sixth power sums, respectively. These are the two terms in the Lennard–Jones energy [1, Eqs. (1.1)–(1.4)]. We keep them separately.

Let $A_m$ average an observable over all index-$m$ sublattices, rescaling each to area one and retaining multiplicities. In coordinates,
$$
 A_m f(z)=\frac1{\sigma_1(m)}
 \sum_{ad=m}\sum_{b=0}^{d-1} f((az+b)/d),
 \qquad \sigma_j(m)=\sum_{d\mid m} d^j .
$$
These are the probability-normalized Hecke operators. In particular $A_1=I$.

Define the signed gradient product
$$
 D=\frac{y^2}{18}\big(\partial_x E_6\,\partial_y E_3
                     -\partial_y E_6\,\partial_x E_3\big),\qquad B=E_6 E_3+D .
$$
The factor $y^2$ makes the determinant invariant under orientation-preserving hyperbolic coordinate changes. The derivatives measure the responses to changing shear and aspect ratio at fixed area. Reflection $x\mapsto-x$ reverses the sign of $D$ and preserves $E_6 E_3$.

Set
$$
 \tau_s=(2^s+2^{1-s})/3,\qquad
 P(v)=(1-v/\tau_4)(1-v/\tau_9),\qquad F=P(A_2)B .
$$
Here $\tau_4=43/8$, $\tau_9=43691/256$. Since $9 A_2^2=7 A_4+2I$, this is a finite linear combination of $B,A_2B,A_4B$. All three can be evaluated at each starting shape. The subtraction matters because $B$ alone is unbounded and has no finite mean.

**Theorem 1.** The function $F$ is bounded, real, smooth and of mean zero. In real $L^2(X,\mu)$,
$$
 \overline{\operatorname{span}}\{A_mF:m\ge1\}=L^2_0(X,\mu).
$$
Here the subscript means mean zero. The equality is unconditional.

**Theorem 2.** For any real polynomial $Q$ in finitely many prime averages, put $T=Q(A_{p_1},\dots,A_{p_k})$. Then
$$
 \lim_{n\to\infty}\|T^n F\|_2^{1/n}=\|T\|_{L^2_0\to L^2_0}.
$$
In particular for each prime $p$,
$$
 \lim_{n\to\infty}\big(\operatorname{Var}_\mu A_p^n F\big)^{1/(2n)}
 =\frac{2\sqrt p}{p+1}
 \quad\Longleftrightarrow\quad
 |\lambda_u(p)|\le2\ \text{for every }u ,
$$
where $u$ runs through level-one weight-zero Maass cusp eigenforms. We normalize $A_pu=\sqrt p\,\lambda_u(p)u/(p+1)$. The rate concerns repeated averaging including returns. This differs from a uniform draw at index $p^n$.

### What is already known

The Hecke algebra, its diagonalization and the operator norm consequence of Ramanujan are classical. Herrero, Menares and Rivera-Letelier [2, Theorem A, Eq. (2.1), §3] give the bounds in precisely this probability normalization. In particular their lower bound already gives $2\sqrt p/(p+1)$ for the norm at a prime. D'Hoker and Kaidi [3, Eq. (6.27)] construct the odd derivative products. Our $D$ is proportional to their $P_1(6,3)$ up to normalization. Subtracting Eisenstein series to control products at infinity and unfolding their spectral overlaps are standard techniques, illustrated in [4, §4]. Our claim concerns the **specific fixed statistic** above, its finite cell construction and its ability to access every spectral component simultaneously, including both parities. No new bound toward Ramanujan is claimed.

## Why the subtraction works

Use $\xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$ and $\phi(s)=\xi(2s-1)/\xi(2s)$. The standard constant term of $E_s$ is $y^s+\phi(s)y^{1-s}$. The other terms and their first derivatives decay exponentially up to powers of $y$. The Eisenstein eigenvalue for $A_2$ is $\tau_s$. Thus if
$$
 H=E_6E_3-E_9-\phi(3)E_4,
$$
then $F=P(A_2)(H+D)$. The two subtractions remove $y^9$ and $\phi(3)y^4$. We have $H=\phi(6)y^{-2}+O(y^{-3})$ while $D$ decays exponentially. In particular $H,D$ are bounded and square integrable. This proves the same for $F$. The argument uses pointwise Hecke identities on the individual growing terms, before applying any Hilbert space reasoning.

The odd term has zero integral. To see this for $H$, integrate with $dx\,dy/y^2$ over the usual fundamental region cut at height $Y$. Green's identity, using $y^2(\partial_x^2+\partial_y^2)E_s=s(s-1)E_s$, turns the integral of $E_6 E_3$ into
$$
 \frac1{24}\int_{-1/2}^{1/2}
 (E_3\partial_yE_6-E_6\partial_yE_3)(x+iY)\,dx
 = Y^8/8+\phi(3)Y^3/3+o(1).
$$
Identified sides cancel. Applying the same identity against the constant gives $\int E_j=Y^{j-1}/(j-1)+o(1)$ for $j=9,4$. The finite difference tends to zero. Each probability average preserves the mean of integrable functions.

## Detecting every cusp eigenform

We work with the complexification until the end. We use standard level-one spectral theory as in [2, §3]. Besides constants there is a discrete basis of simultaneous Hecke–Maass cusp eigenforms, which can be taken of definite reflection parity, and a multiplicity-one continuous Eisenstein integral indexed by $r>0$.

Normalize the positive first Fourier coefficient of a cusp form to one, so the positive-frequency coefficients are $\lambda_u(n)$ multiplying $\sqrt y K_{ir}(2\pi ny)e^{2\pi i n x}$ for Laplace eigenvalue $1/4+r^2$. At negative frequencies they are multiplied by the reflection sign. This normalization is possible because the Hecke relations determine the positive coefficients from the first and parity then determines the rest. The parameter $r$ is real or purely imaginary with $|\Im r|<1/2$. No spectral conjecture is needed.

For an even form the $E_9,E_4$ pairings vanish by unfolding against a cusp form. The pairing with $E_6E_3$ unfolds the first factor to $y^6$ on the strip. For an odd form only $D$ contributes. In its first gradient we may similarly unfold each transform of $y^6$ by invariance of the area determinant. The resulting integrand before multiplying by the conjugate form is $-y^7\partial_x E_3/3$. Both unfoldings converge absolutely. In hyperbolic norm the gradients of the individual summands of $E_s$ are bounded by $s$ times the summands, and the cusp form decays exponentially at infinity.

The nonzero Fourier terms of $E_3$ are
$$
 \frac{2\sqrt y}{\xi(6)}
 \sum_{n\ne0}|n|^{5/2}\sigma_{-5}(|n|)K_{5/2}(2\pi|n|y)e^{2\pi i n x}.
$$
The constant term drops out against $u$. On integrating first in $x$, the two frequencies of magnitude $n$ add in the even case. For odd $u$ the sign from $\partial_x$ cancels the sign change of its coefficients. Hence up to nonzero factors independent of $n$, the corresponding pairings are
$$
 I_j(r)\sum_{n\ge1}\frac{\lambda_u(n)\sigma_{-5}(n)}{n^{7/2}},
 \qquad I_j(r)=\int_0^\infty v^{j-1}K_{ir}(v)K_{5/2}(v)\,dv,
$$
where $j=6$ for even and $j=7$ for odd. The derivative's extra $n$ is canceled by the extra power of $y$. The Bessel product integral equals
$$
 \frac{2^{j-3}}{\Gamma(j)}
 \prod_{\epsilon,\delta=\pm1}
 \Gamma\big((j+\epsilon ir+\delta\,5/2)/2\big)
$$
and never vanishes. This standard Mellin identity also follows by inserting the two exponential-integral representations of $K$ and using the beta integral.

For the Dirichlet factor the local generating series, with $a=\lambda_u(p)$ and $x=p^{-5}$, is
$$
 \sum_{k\ge0}\lambda_u(p^k)(1+\cdots+x^k)t^k
 =\frac{1-xt^2}{(1-at+t^2)(1-axt+x^2t^2)}.
$$
The result is $L(7/2,u)L(17/2,u)/\zeta(12)$, nonzero by absolute Euler convergence. Indeed $A_p$ is a self-adjoint contraction, so $|a|\le\sqrt p+1/\sqrt p$ and both roots of $X^2-aX+1$ have modulus at most $\sqrt p$. The same bound implies absolute summability when integrating the Fourier series above. Finally $P$ never vanishes on $[-1,1]$. Thus $F$ has a nonzero component on **every** cusp eigenform.

## Continuous spectrum and completeness

The continuous coefficient is real analytic locally in the real spectral parameter. This follows by pairing the meromorphic Eisenstein series with $F=O(y^{-2})$, using the constant term and locally uniform exponential estimates for its nonconstant terms near the spectral line. It cannot be identically zero. Indeed the horocycle average at large height satisfies
$$
 \int_0^1 F(x+iy)\,dx
 =\phi(6)P(\tau_{-2})y^{-2}+O(y^{-3}).
$$
This follows by applying the finite averages to the power terms. The leading coefficient is nonzero since $\tau_{-2}=11/4$. The continuous part cannot vanish since every cuspidal function has zero horocycle average there. The last assertion passes to $L^2$ limits on each finite strip above height one by Cauchy–Schwarz. Real analyticity now implies a nonzero coefficient almost everywhere.

For clarity, the simultaneous prime eigenvalues separate spectral points up to a null set.

- Two cusp eigenforms with identical prime eigenvalues have the same Dirichlet series by the Hecke relations. This is the classical multiplicity-one statement. One can also see parity and parameter directly from the functional equations. The gamma factors are proportional, up to powers of $\pi$, to $\prod_\pm\Gamma((s+\epsilon\pm ir)/2)$ with parity $\epsilon=0,1$. The quotient of the two completing factors at $s$ equals its value at $1-s$ up to a constant sign. Far to the left the quotient can therefore have neither zeros nor poles. The two gamma pole sequences must coincide there with multiplicities, forcing equal parity and equal parameters up to sign since $|\Im r|<1/2$. Normalized Fourier series then agree.
- The continuous eigenvalues are $2\sqrt p\cos(r\log p)/(p+1)$. If two positive parameters agree for all primes, for each prime either their sum or difference times $\log p$ lies in $2\pi\mathbb Z$. Two of the primes $2,3,5$ must use the same sign. The irrational ratio of distinct prime logarithms forces the corresponding sum or difference to vanish. Only equality is possible. A coincidence with one of the countably many cusp tuples therefore costs at most a null set.

Push the finite spectral measure of $F$ to the compact product $[-1,1]^{\{\text{primes}\}}$ via the eigenvalue tuple. On the disjoint union of the discrete labels and the positive line the map is Borel and injective after the null set removal, so it admits a measurable inverse on its image. As the coefficient of $F$ is nonzero almost everywhere, multiplication by that coefficient identifies the resulting $L^2$ space with the entire nonconstant spectral space. Coordinate polynomials are dense by Stone–Weierstrass and density of continuous functions for finite Borel measures. The Hecke multiplication rule [2, Eq. (2.1)] expresses every finite product of prime averages as a linear combination of the $A_m$. This proves Theorem 1 after taking real parts.

## The norm test and its arithmetic premise

In the preceding representation $\|T^nF\|_2^2$ is the integral of $|Q|^{2n}$ against the spectral measure of $F$. The root limit is the essential supremum of $|Q|$, proving Theorem 2. On the continuous component the essential supremum at $p$ is $2\sqrt p/(p+1)$. Every cusp eigenvalue in the discrete spectrum contributes positive weight. The stated equivalence follows.

The **conditional** numerical rate at every prime uses exactly the finite-place level-one weight-zero interpretation of the [Ramanujan–Selberg statement](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632). See the [Hecke representation condition](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31026-L31049) and [rational normalization](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L31119-L31133). At trivial character the two roots of $X^2-\lambda_u(p)X+1$ must have modulus one. This is equivalent to $|\lambda_u(p)|\le2$. We do not certify the external formalization. At $p=2$ the predicted rate is $2\sqrt2/3$ per averaging step, and the corresponding variance rate is $8/9$. Neither the construction nor cyclicity uses this premise.

## Numerical checks and limits

Direct lattice summation on a square of integer indices through 150 agrees with the Fourier values and shape derivatives at $z=0.257+1.14i$ to $1.2\times10^{-9}$ or better. The filtered even and odd values there are approximately $-0.05941186$ and $0.07802420$. The replay compares modular transforms, the index two and four composition, the cusp limit $y^2F(iy)\to0.37158156\ldots$ and exact local Euler coefficients. The large cancellations in $P(A_2)$ can be unstable at large heights. The replay uses 64 decimal digits for that part.

The result provides a complete family for mean-square approximation of lattice shape statistics. It does not promise good conditioning, fast recovery, a prescribed finite set of cell sizes or a faithful reading of a real crystal from one number. The gradient determinant requires orientation information. Ordinary mirror-invariant energy measurements alone cannot recover odd observables. Lean verifies the local algebra, determinant law, finite filter and rational nonvanishing checks. The spectral analysis is a written proof.

## References

1. S. Luo and J. Wei, [On minima of difference of Epstein zeta functions and exact solutions to Lennard-Jones lattice energy](https://arxiv.org/abs/2212.10727).
2. S. Herrero, R. Menares and J. Rivera-Letelier, [Statistical properties of Hecke correspondences](https://arxiv.org/abs/2607.21505), Theorem A, Eq. (2.1), §3.
3. E. D'Hoker and J. Kaidi, [Modular graph functions and odd cuspidal functions](https://arxiv.org/abs/1902.04180v3), §6.4, Eq. (6.27).
4. D. Dorigoni and R. Treilis, [Two string theory flavours of generalised Eisenstein series](https://arxiv.org/abs/2307.07491v2), §4.
