## Abstract

For any fixed primitive positive integral binary form we show that, on a relative density one set of occupied shells, every angular harmonic divisible by the field unit order is nonzero simultaneously up to any subpower cutoff. This is the **density** version of the design obstruction in Bannai and Miezaki's Conjecture 7.1 (9 April 2010) for arbitrary orders and class numbers. Their conjecture is about every nonempty shell, and that stronger statement stays open here. At fixed harmonic the relative exceptional fraction is at most $(\log X)^{-1/4+o(1)}$. The key is that for each partial product, class and harmonic, at most one new split prime of a given class can cause a particular cancellation. For fundamental discriminants we also give a class-by-class discrepancy estimate with the Erdős–Hall exponent, so these shells approach angular uniformity without attaining exact balance. That estimate removes the one-class-per-genus hypothesis from Dias's Theorem 3 (24 April 2014) and keeps his exponent. A bound on the size of an angular sum cannot exclude an exact zero, which is what the density theorem supplies. A separate estimate bounds the primes needed to enforce nonvanishing at a prescribed shell, and that one is conditional on Riemann hypotheses for ring class field zeta functions.

## The question

Draw all points of a planar lattice at the same distance from zero. If their squared projections average to the same value in every direction, they pass the second angular test. Opposite pairs alone do not suffice. More generally a finite nonempty set of directions on the circle is a spherical $t$-design exactly when its first $t$ nonconstant Fourier sums vanish. This follows by restricting monomials in $z,\bar z$ to $|z|=1$.

Fix a primitive integral positive definite form
$$
 Q(x,y)=ax^2+bxy+cy^2,\qquad b^2-4ac=-D=f^2D_K,
$$
where $D_K$ is the fundamental discriminant of the imaginary quadratic field $K$. Use the complex embedding $z=2ax+by+i\sqrt D\,y$, so $|z|^2=4aQ$. For $n>0$ let $r_Q(n)$ count representations and set
$$
 H_j(n)=\sum_{Q(x,y)=n}(z/|z|)^j.
$$
The field unit order $w$ is four for the Gaussian field, six for the Eisenstein field and two otherwise. We deliberately use the unit group of the maximal order even when $f>1$.

**Theorem 1.** Take $B=B(X)\ge1$ with $\log B=o(\log X)$. Except for $o(X/\sqrt{\log X})$ occupied levels $n\le X$,
$$
 H_{wk}(n)\ne0\quad\text{for all integers }1\le k\le B.
$$
The exceptional fraction among occupied levels for fixed $B$ is at most $(\log X)^{-1/4+o(1)}$. If the class group of the order has exponent dividing two, there are no exceptions for any $k$.

Bernays' theorem gives $\asymp_Q X/\sqrt{\log X}$ occupied levels [1]. Thus for almost every occupied shell the test at $w$ fails. The prediction in [2, Conjecture 7.1] concerns **every** occupied shell. It asserts that for a planar form no nonempty shell is a spherical 6-design when the discriminant is a square times $-3$, none is a 4-design when it is a square times $-4$, and none is a 2-design otherwise. This paper leaves that stronger assertion open in general and proves the density version instead. Theorems 1.5 and 1.6 there settle class numbers one and two, and [3] gives an elementary approach to the same family of questions. The density result controls exact zeros, which are invisible to upper bounds on discrepancy alone.

## Reduction to class sums

First take $(n,f)=1$. Write $G$ additively for the group of proper invertible ideal classes of the order $\mathcal O_f=\mathbb Z+f\mathcal O_K$. We work with ideals prime to $f$, which factor uniquely by extension and contraction from the maximal order. We use the classical form–ideal correspondence [4]. A representative lattice is an invertible integral ideal $I$ of norm prime to $f$, with form $|z|^2/N(I)$ up to integral change of coordinates and a similarity. One can choose the leading coefficient coprime to $f$ by choosing a primitive vector with nonzero form value modulo every prime of $f$. For instance choose a primitive first column modulo the squarefree product, extend to a determinant-one matrix there, and lift by elementary matrices.

Extend $(\alpha)\mapsto\alpha^w$ on principal fractional ideals prime to $f$ to a multiplicative complex character $\lambda$ on all fractional ideals prime to $f$. This is well defined on principals because units disappear. Choose lifts of cyclic generators of $G$ and take the corresponding roots of the prescribed values on their powers. Then $|\lambda(J)|=N(J)^{w/2}$. For fixed $k$ define
$$
 S_c(n)=\sum_{NJ=n,\ [J]=c}\lambda(J)^k,\qquad c\in G,
$$
where $J$ runs over integral ideals. The shell of $I$ maps onto the ideals of class $-[I]$ by $z\mapsto(z)I^{-1}$, with each fiber a unit orbit. Thus vanishing of the harmonic at $wk$ is precisely vanishing of this class sum. Changing $\lambda$ multiplies each class by a constant.

Summed over all classes, these are the coefficients of a Hecke theta series with complex multiplication, of weight $wk+1$. The literature on nonvanishing of coefficients of CM forms asks a different question. Gun and Murty, [A variant of Lehmer's conjecture, II: The CM-case](https://arxiv.org/abs/1403.4706), Canad. J. Math. **63** (2011), 298–326, give an asymptotic for the number of $n$ with $(n,a(n))=1$ for a normalized Hecke eigenform of weight two with rational integer coefficients and complex multiplication. That is a statement about a common factor at a fixed weight, not about simultaneous nonvanishing of a growing range of angular harmonics on occupied shells. We read its abstract and found no density statement of the present kind, and we did not read the full text.

**Lemma 1.** If ideals of norm $n$ exist, the vector $S(n)$ is nonzero, and its support lies in a coset of $2G$.

At a split prime $p=P\bar P$ the two ideal classes are opposite. Choices above $p^e$ therefore differ by elements of $2G$. At an inert or ramified prime the choice, if possible, is unique. To show the vector is nonzero, simply sum it over all classes. This factors as geometric sums. The ratio $\lambda(P)^k/\lambda(\bar P)^k$ cannot be a root of unity. Otherwise taking powers until the ideals become principal and then killing that root would give equality of a positive power of $P$ with the same power of $\bar P$. Unique factorization forbids this. Each geometric sum is nonzero.

## A fresh split prime can cancel only once

If $p\nmid mfD_K$ is split with $[P]=g$, then
$$
 S_c(mp)=\lambda(P)^k S_{c-g}(m)+\lambda(\bar P)^k S_{c+g}(m).
 \tag{1}
$$
For fixed $m,c,g,k$, suppose both inputs are nonzero. The ratio of the two weights is forced if the output is zero. Two distinct rational primes cannot give the same ratio. In fact for another choice $P'$ of the same class the quotient $P/P'=(\alpha)$ is principal, and equality would give $(\alpha/\bar\alpha)^{wk}=1$. This implies $P\bar P'=\bar P P'$, a contradiction. With just one nonzero input cancellation is impossible.

Call a step bad if it cancels a nonempty sum in any output class for any $1\le k\le B$. For fixed $m$ there are at most $|G|^2 B$ bad rational primes. Let
$$
 y=(B+1)(\log X)^3 .
$$
Rule out **every** $n\le X$ divisible by a bad $mp$ with $p>y$ and $p\nmid m$. Their number is at most
$$
 \sum_{m\le X/y}|G|^2 B\,X/(my)\ll_G X/(\log X)^2 .
$$
Counting multiples is important. It protects intermediate products in any ordering of the selected primes.

For every remaining $n$ remove all split primes above $y$ occurring to the first power. Begin with the nonempty support of the remaining factor for any one of the harmonics. Upon restoring a prime of class $g$, (1) replaces a support $A$ by $(A-g)\cup(A+g)$. After translation, this adjoins a translate by $2g$. The operation increases cardinality unless $2g$ stabilizes $A$.

Write $L=2G$ and $l=|L|$. As long as $A$ is a proper nonempty subset of its coset, its stabilizer in $L$ lies in some maximal proper subgroup $M<L$. Suppose for every such $M$ there were at least $l-1$ removed primes with $2g\notin M$. After fewer than $l-1$ growth steps there is still a prime available outside the current stabilizer. Therefore we can fill the coset within $l-1$ steps. All remaining additions preserve fullness. This works separately for each harmonic, with the same exceptional set. If $L$ is trivial, Lemma 1 alone applies with no primes removed.

## Counting the integers that lack growth steps

For fixed $M$, let $\mathcal P$ be the split primes whose doubled class lies outside $M$. The choice of orientation of $P$ is immaterial. By the ring class field correspondence and Chebotarev, their density among rational primes is
$$
 \delta=\tfrac12(1-1/[L:M])\ge1/4.
$$
Indeed the field over $\mathbb Q$ has group of order $2|G|$ with conjugation acting by inversion. Doubling maps $G$ onto $L$ with constant fiber size. The Mertens estimate for these primes is $\sum_{p\le t,\ p\in\mathcal P}1/p=\delta\log\log t+O(1)$ [5]. All split primes have the analogous estimate with density $1/2$.

For clarity we give the elementary mean bound used here. For a nonnegative multiplicative function $F$ with $F(p^e)\le2$,
$$
 \sum_{n\le X}F(n)\ll \frac X{\log X}
 \exp\left(\sum_{p\le X} F(p)/p\right).
 \tag{2}
$$
Weight by $\log n$, expand it over exact prime powers and use $\sum_{p^a\le u}2a\log p\ll u$ to bound the weighted sum by $O(X\sum_{m\le X} F(m)/m)$. The sum up to $\sqrt X$ is at most $\sqrt X\sum_{m\le X} F(m)/m$. The Euler product upper bound on the latter harmonic sum gives (2).

Set $V=\log(\log X/\log y)$ and $t=1/(1+V)$, for sufficiently large $X$. Use $F(p)=0$ on inert primes, $t$ on $\mathcal P$ above $y$, and 1 on other primes. Use value 1 on all higher prime powers. Integers admitting ideals and having at most $l-2$ of the required first-power factors have weight at least $t^{l-2}$. By (2) their number is
$$
 \ll_G\frac X{\sqrt{\log X}}(1+V)^{l-2}
       \exp[-\delta(1-t)V].
$$
Here and below constants can depend on the fixed discriminant. Since $V\to\infty$ this is a relative zero-density set. For fixed $B$, $V=(1+o(1))\log\log X$. Taking the finite union over maximal subgroups proves the claimed exponent.

### Levels meeting the conductor

Suppose $p\mid(n,f)$. After changing basis we may assume $p\nmid a$. A shear makes $b$ divisible by $p$ and $c$ divisible by $p^2$. For odd $p$, make $b$ divisible by $p$ and use the discriminant. For $p=2$, the discriminant divided by four is $0$ or $1$ modulo four. Choose the parity of $b/2$ accordingly by adding a multiple of the odd $a$ to it. The discriminant equation then makes $4\mid c$.

Thus $p\mid x$ on this shell and $p^2\mid n$. Put $x=px'$ and divide the form by $p^2$. The new coefficients are $(a,b/p,c/p^2)$, primitive, and the conductor drops by $p$. The shell directions agree up to orthogonal transformation. Iterate until the level is coprime to the new conductor. There are only finitely many possible reductions for fixed $Q$, with the original level a fixed square multiple of the reduced one for each choice. The smaller order class groups in the sense of smaller conductor are quotients under ideal extension [4]. In particular exponent dividing two passes to them. This completes Theorem 1.

The same reduction at level $f^2$ reaches level one in the maximal order. In the two fields of unit order four and six that order has class number one. The corresponding shell is a regular square or hexagon, giving the existence part of the examples in [2].

## Near uniformity on typical shells

**Theorem 2.** For fundamental discriminants, write $\Delta_Q(n)$ for the largest absolute difference between the fraction of directions in an arc and the arc's fraction of the circle. For every $\epsilon>0$, outside a relative zero-density set of occupied levels up to $X$,
$$
 \Delta_Q(n)\ll_{Q,\epsilon}(\log X)^{-\frac12\log(\pi/2)+\epsilon}.
$$
This estimate extends the class-by-class argument in [6, Theorem 3] beyond one class per genus. Dias proves the same shape of bound for a single form, with the same exponent, under the hypothesis that the discriminant has one class per genus. Only finitely many fundamental discriminants satisfy it, and he lists them. His Theorem 2 is the corresponding bound with all classes taken together. We remove the genus hypothesis and keep his exponent, and we use his Theorem 1, the sector form of the prime ideal number theorem due to Kubilyus, as an input. A discrepancy bound of this kind limits the size of an angular sum and cannot rule out an exact zero, so Theorem 1 above does not follow from it. The two theorems are independent. We include the proof to account for the class restriction.

Let $r(n)$ count all ideals of norm $n$ and $r_c(n)$ count those in class $c$. For typical admissible $n$ every class in the represented coset has $r_c(n)\ge 2^{1-l}r(n)$. Indeed among simple split prime factors choose at most $l-1$ whose orientation choices cover the whole coset, by the growth argument with a singleton start, now for ordinary positive counts. For each assignment of the other factors, at least one of the at most $2^{l-1}$ orientations works for each target in that coset. The preceding exceptional-prime count covers the failures of the supply condition.

Project $S_c$ onto the characters $\psi$ of $G$. For a frequency $j=wk>0$ define the nonnegative multiplicative function
$$
 F_{j,\psi}(n)=\frac1{r(n)}
 \left|\sum_{NJ=n}\psi([J])\frac{\lambda(J)^k}{n^{j/2}}\right|
$$
when $r(n)>0$, and zero otherwise. Its prime-power values are at most one. For a split prime, the two unit complex summands are conjugate, since $\lambda(P)\lambda(\bar P)=p^w$. Thus the prime value is an absolute cosine. In each fixed class it equals $|\cos(j\theta+\beta)|$ for an ideal-number argument $\theta$ and a fixed shift for that class and harmonic. Equivalently, choose one reference ideal per class and measure principal quotient arguments. The unit ambiguity disappears.

By the prime ideal sector theorem [6, Theorem 1], uniformly for $1\le j\le\log X$ and the finite set of characters,
$$
 \sum_{p\le X}F_{j,\psi}(p)/p
 \le(1/\pi+o(1))\log\log X.
$$
In detail the angular average is $2/\pi$. Sum the sector estimate against the absolute cosine using its $O(j)$ variation. Each ideal yields $w$ ideal numbers with the same tested cosine. Divide by $w$, then halve for the two prime ideals per split prime. Prime ideals of residue degree two give a bounded harmonic sum. Discard primes below $\exp((\log\log X)^4)$ at cost $O(\log\log\log X)$. Above that threshold the factor $O(j)$ times the sector error $O(t\exp(-c\sqrt{\log t}))$ is harmless under partial summation. The discarded finite ramified primes also cost $O(1)$.

Let $\omega_s(n)$ count distinct split prime factors. For each fixed small $\eta>0$, typically $\omega_s(n)>(1/2-\eta)\log\log X$ among integers admitting ideals. Apply (2) to the ideal-existence indicator times $b^{\omega_s(n)}$ with $b<1$ close to one. The exceptional relative exponent is $(b-1)/2-(1/2-\eta)\log b<0$. Now apply (2) to $(\pi/2)^{\omega_s(n)} F_{j,\psi}(n)$. Its mean sum is at most $X(\log X)^{-1/2+o(1)}$. Summing these bounds with weights $1/j$ through $\log X$ costs only a factor $O(\log\log X)$. Divide off the typical weight and use Markov's inequality with arbitrarily small positive exponent slack. The class count bound above and finite Fourier inversion bound the normalized class sums by a constant times the sum over $\psi$ of these $F_{j,\psi}$. Frequencies not divisible by $w$ vanish by symmetry. The Erdős–Turán discrepancy inequality with cutoff $\lfloor\log X\rfloor$ proves Theorem 2.

## A conditional size bound for deliberately chosen levels

For $(m,f)=1$ admitting ideals, any specified class $c$ and any **one** $k$, a single fresh split prime can give $S_c(mp)\ne0$. Choose any occupied nonzero class $b$ of $S(m)$ and set $g=c-b$. All primes of this class except those dividing $mD$ and at most one other work, by (1). For **all** $1\le k\le B$ at once, prescribe $l-1$ classes whose doubled shifts fill $L$ starting from a singleton. For example take each cyclic basis element of $L$ one fewer time than its order and pad with zeros if necessary. Greedily choose primes in those classes avoiding bad steps and previous factors. Then all classes of the resulting coset have nonzero sums for every tested harmonic. The coset is determined by the chosen classes. The simultaneous statement imposes no specific target class.

Everything in the preceding paragraph is unconditional. The effective bound below is not. Assume GRH for the ring class Hecke functions, equivalently the required zero bound for the ring class field zeta function by abelian factorization over $K$. This is the degree-one setting relevant to [7]. With $h=|G|$ and $Z=3+D+hB+\log(2m)$ the primes can all be chosen
$$
 p\ll h^2 Z^2\log^4(2Z).
$$
Indeed the prime count for each prescribed form class through $x$ is at least $\operatorname{Li}(x)/(2h)-O(\sqrt x\log(Dx))$ [8, Eq. 1.3]. Exclude the $O(\log(2mD)+h)$ old or ramified primes and at most $hB$ primes for that fixed class at each step. Taking $x$ a sufficiently large absolute multiple of the displayed bound makes the main term dominate both costs. This conservative bound is a conditional illustration. Qualitative existence and Theorems 1–2 require no result from the release.

## Computation and limits

Exact integer arithmetic tested 512 reduced primitive forms of discriminant magnitude at most 240, at levels through 1,500. The 126,931 occupied form-level pairs passed 634,655 tests at $w,2w,\ldots,5w$. In contrast 1,822 of the second moments vanished when we allowed fields where the second test can be forced by symmetry. A second enumeration over a rectangle checked one large shell per form.

For discriminant $-23$, where the class group is cyclic of order three, the two nonprincipal classes see both 2 and 3. Multiplying gives all three classes at 6. On the principal form $x^2+xy+6y^2$ the raw second sum at 6 is $-88$, using the complex coordinates above before normalization. There were 14,320 direct comparisons of support with its predicted translates and 1,467 transitions from two classes to three. The tests do not prove the density estimates. The theorem gives no practical radius after which every single shell passes our nonvanishing test.

## References

1. P. Bernays, 1912 dissertation. See the modern statement of the per-class theorem in [J. Heimrath, §2, Input A](https://arxiv.org/abs/2611.32160).
2. E. Bannai and T. Miezaki, [Toy models for D. H. Lehmer's conjecture II](https://arxiv.org/abs/1004.1520), especially Theorems 1.5–1.6 and Conjecture 7.1.
3. E. Bannai, T. Miezaki and V. A. Yudin, [An elementary approach to toy models for D. H. Lehmer's conjecture](https://arxiv.org/abs/1003.4414).
4. D. Cox, *Primes of the Form $x^2+ny^2$*, second edition, Chapters 2 and 3, on proper ideals, ring class groups and fields.
5. S. Arango-Piñeros, D. Keliher and C. Keyes, [Mertens' theorem for Chebotarev sets](https://arxiv.org/abs/2103.14747), Theorem A.
6. D. Dias, [The angular distribution of integral ideal numbers with a fixed norm in quadratic extensions](https://arxiv.org/abs/1404.6271), Theorems 1–3, including the sector result of Kubilyus.
7. [Anonymous gln, proposed Riemann hypotheses](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637). A statement of the target is distinct from acceptance of a proof.
8. A. Zaman, [Primes represented by positive definite binary quadratic forms](https://arxiv.org/abs/1710.08914), §1.
