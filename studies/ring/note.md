> **Scope of this earlier working note.** The walk is designed to realize a point count. The parity relation is exact. Predicting all 64 sign patterns requires the joint Sato–Tate law on the sixfold product. See the [revised paper](paper/paper.tex) and the [review](review.md).

# Six coin flips hidden in a circular walk

Imagine 148 spaces on a circular board. Start on space zero and make exactly 74 moves. Each time, stay put, move one space or move seven. Count the possible routes home and the possible routes to the opposite space. Leave out the route that always stays put and the one that always jumps seven.

The two counts have 33 and 34 digits. Round each to the nearest multiple of 149 and keep the signed difference. The first is **+3** and the second is **−7**. Both are odd.

Now use any sufficiently large prime $p$ in place of 149. Use $p-1$ spaces and take half as many moves as there are spaces. Repeat the experiment with the middle jump changed from one to two, then three. This gives six numbers from the same board.

**Exact result.** Each pair agrees on odd versus even, subject to the prime exclusions below. **Conditional prediction.** Across increasing primes, each of the 64 possible plus/minus combinations occurs with limiting frequency $1/64$. Ties at zero have density zero. The signs behave like independent fair coins in the limit even though the paired integers have an exact constraint.

## 1. How to get from paths to curves

Let $m=(p-1)/2$. Write $C_a$ for the number of nontrivial walks home with moves $0,a,7$, where $1\le a\le6$. The opposite-space count for jump $a$ is $C_{7-a}$. Replacing each move $u$ by $7-u$ sends a total $s$ to $7m-s$, which interchanges zero and $m$ modulo $2m$. The two omitted routes correspond under this bijection. Thus it suffices to consider six home counts.

Put $f_a(x)=1+x^a+x^7$. We have

$$ C_a=\sum_{j=1}^3 [x^{j(p-1)}] f_a(x)^m. $$

The term at exponent zero was the omitted stay-put route. Let $X_a$ be the smooth projective curve $y^2=f_a(x)$, of genus three. At odd good primes let $T_a=p+1-\#X_a(\mathbb F_p)$. There is a single point at infinity. With $\chi$ the quadratic character, including $\chi(0)=0$, Euler's criterion and the sums of powers over the field give

$$ T_a=-\sum_x\chi(f_a(x))\equiv-\sum_x f_a(x)^m\equiv C_a\pmod p. $$

The constant term sums to zero modulo $p$. A positive power contributes $-1$ precisely for exponents divisible by $p-1$. The Weil bound $|T_a|\le6\sqrt p$ is strictly below $p/2$ for $p>144$. Thus the signed remainder $R_a$ equals $T_a$ exactly. Exclude primes dividing $2\cdot870199\cdot836043\cdot830455$, accounting for the discriminants below. These exclusions remove only finitely many primes.

The polynomial $f_{7-a}(x)=x^7 f_a(1/x)$ has the same number of roots in $\mathbb F_p$ as $f_a$ since zero is never a root. Modulo two, every nonzero character value is one. Hence $T_a\equiv T_{7-a}\pmod 2$. This explains the exact parity link. Including the two trivial paths changes both answers by one for $p\ge149$ and preserves their shared parity.

## 2. What depends on the release

For good primes in natural order, the proposed joint weak limit is

$$ \frac{(R_1,\ldots,R_6)}{\sqrt p}
 \ \Longrightarrow\ (\mathrm{tr}\,U_1,\ldots,\mathrm{tr}\,U_6), $$

with six independent Haar matrices in the compact symplectic group $\mathrm{USp}(6)$. The source input is the classical cohomological Sato–Tate law applied to the first cohomology of the **product** of these six curves over the rationals. See the [stated result](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37664-L37670), [cohomology clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L24297-L24300) and [definition of the law](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L6580-L6619). We assume its intended classical content. Individual equidistribution of the six traces alone would not establish independence.

First cohomology of the product is the direct sum of the six first cohomologies. We show below that the joint algebraic group at multiplier one is the full product of six symplectic groups. A maximal compact then gives the six independent matrices. The normalized Frobenius traces are exactly the displayed coordinates. The trace law is symmetric under negation and continuous, as also follows from the density below. Hence the boundaries of the sign regions have zero mass, proving the claim about all 64 regions. An additive shift of one in the original counts does not change the limiting law.

## 3. Checking the group rather than guessing it from a histogram

Use the six symplectic spaces of first cohomology over $\mathbb Q_{131}$. The representations have a common similitude character, up to the usual dual convention. Work with the Zariski closure of the joint image. The following argument uses ordinary characteristic-zero algebraic monodromy. No equidistribution assumption enters until the last step above.

### A single transvection for each projection

For $a=1,\ldots,6$ the discriminant is $-(7^7+a^a(7-a)^{7-a})$. At the indicated odd prime it has valuation one and reduction has precisely one double root and all other roots simple.

| Jump | Absolute discriminant | Prime | Double root |
|---:|---:|---:|---:|
| 1 | 870199 | 11 | 8 |
| 2 | 836043 | 17 | 6 |
| 3 | 830455 | 5 | 3 |
| 4 | 830455 | 5 | 2 |
| 5 | 836043 | 17 | 3 |
| 6 | 870199 | 11 | 7 |

Thus the odd-degree hyperelliptic model has one ordinary node, with irreducible normalization and no additional singularity at infinity. The vanishing cycle is nonseparating. By the semistable Picard–Lefschetz formula, inertia in the rational 131-adic representation supplies a nonidentity unipotent with rank-one logarithm. Compare [Hall, Lemma 3 and the appendix](https://arxiv.org/abs/0803.1682) for the toric-dimension-one argument. We use the characteristic-zero logarithm, without needing an assertion of surjectivity for a particular finite image.

### A cyclic orbit spanning the six-dimensional space

Use these good Frobenius characteristic polynomials.

$$x^6+A x^5+B x^4+C x^3+pB x^2+p^2A x+p^3.$$

| Jump | Prime | A | B | C |
|---:|---:|---:|---:|---:|
| 1 | 19 | 3 | 25 | 37 |
| 2 | 23 | 5 | 45 | 238 |
| 3 | 29 | 4 | 30 | 304 |
| 4 | 17 | 6 | 8 | −44 |
| 5 | 7 | 1 | 0 | −14 |
| 6 | 19 | −3 | 5 | −37 |

All six have nonzero trace and are irreducible modulo 131. The downloadable calculation checks the gcd against $x^{131^j}-x$ for $1\le j\le3$. This covers every possible proper factorization since a proper factor can be chosen of degree at most three. In particular each polynomial is irreducible over $\mathbb Q_{131}$. The coefficients were computed by counting points over three extensions and separately by local Euler products.

In each projection the Lie algebra contains $N_v(u)=\langle v,u\rangle v$ for a nonzero vector $v$ from inertia, after rescaling. Let $F$ be the corresponding Frobenius in the table. Conjugation gives $N_{F^i v}$ up to scalars for all integral $i$. These vectors span by irreducibility. Join two of their lines if the symplectic pairing is nonzero. Spans of connected components are mutually orthogonal and together span the nondegenerate space. Each is therefore nondegenerate, and the sum is direct. The components are permuted transitively by $F$. If there were several, its block diagonal would vanish, contradicting its nonzero trace.

For any joined pair $v,w$, the bracket of their rank-one operators gives a nonzero multiple of the symmetric tensor $v\odot w$. Taking successive brackets along a shortest path gives all such tensors. In detail, for the previous pair $u,v$ on a path, bracketing $u\odot v$ with $N_w$ gives a multiple of $\langle v,w\rangle u\odot w+\langle u,w\rangle v\odot w$. The second summand is already available. As the lines span, these tensors span the full symplectic Lie algebra. The argument works over the rational local field before extending scalars.

### Why two factors cannot be copies

The derived Lie algebra surjects onto each simple symplectic factor. A subdirect sum of simple Lie algebras is the full product unless two factors are linked by a graph automorphism. Indeed its solvable radical projects trivially everywhere. Among its simple summands precisely one maps onto each given factor, and sharing a summand forces a graph.

Every automorphism of the type $C_3$ Lie algebra is inner over an algebraic closure. The full joint image normalizes the derived Lie algebra. Under a graph link the two projected elements must therefore be conjugate up to a scalar, since the centralizer in the standard representation is scalar. The common multiplier makes that scalar $+1$ or $-1$. Their squared traces would always agree. In jump order the absolute trace pairs at good primes 19 and 31 are

$$ (3,4),\ (0,3),\ (1,4),\ (1,2),\ (4,1),\ (3,6). $$

Every pair is different. Hence the derived Lie algebra is the whole direct sum. At multiplier one the closure lies inside the product of symplectic groups and has its full Lie algebra. The ambient product is connected, proving equality. This also rules out a hidden diagonal relation among three or more factors.

## 4. Adversarial checks

The finite survey uses all 78,461 eligible primes through one million. For the one-space game, 78,343 pairs had both entries nonzero. Signs agreed in 50.0262% of these pairs, and parity agreed on all 78,461. Across all six counts there were 393 primes with a zero. Among the other 78,068 primes, frequencies of the 64 sign patterns ranged from 1.4411% to 1.6639%. The limiting target is 1.5625%. We report the zero category explicitly to avoid treating it as either sign.

A direct multinomial enumeration checked 7,218 individual remainders. Of these, 354 were also checked by integer path recursion with no reduction until the end. A separate calculation verified 50 local factors by summing quadratic characters of resultants over monic polynomials of degrees one through three. For monic $g$ this character is the product of the local characters of $f_a$ over the irreducible factors of $g$ with multiplicities. Thus these sums are the first three coefficients of the local zeta numerator. The point at infinity is ramified, so it adds no nontrivial character factor.

We also checked a prediction that separates the marginal law from an exact Gaussian. Weyl integration gives a trace $x_1+x_2+x_3$ with joint density proportional to

$$ \prod_{i<j}(x_i-x_j)^2 \prod_{i=1}^3\sqrt{4-x_i^2},\qquad -2<x_i<2. $$

Using the determinant of the three-by-three moment matrix of the exponentially tilted semicircle law gives even moments 1, 3, 15, **104** at orders 2, 4, 6 and 8. Pooling all six entries at all 78,461 eligible primes, including zeros, gives an empirical eighth moment of 103.897702. Restricting instead to the 78,068 rows used for strict signs gives 104.088164. That restriction drops a whole row if any entry is zero. A standard Gaussian would give 105. Finite data do not establish the distribution. No independent random sampling of primes is assumed.

## 5. What this buys us

The exact bridge gives a second way to check very large enumeration results without generating all paths. The proposed independence law gives a family of joint test cases for the broader mathematical claim. The theorem concerns limiting frequencies over primes. It does not predict the next sign or give a rate of convergence.

Point counts, character sums and Sato–Tate groups are established theory. See [Fité, Kedlaya & Sutherland on abelian threefolds](https://arxiv.org/abs/2106.13759) and [effective Sato–Tate under additional assumptions](https://arxiv.org/abs/2002.08807). The priority question is the joint distribution for this specific family of six route counts, including the independence argument for the paired curves. This is an internally checked candidate, awaiting outside review.
