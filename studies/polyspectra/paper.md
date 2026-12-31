## Abstract

Bendory, Edidin and Kreymer conjectured recovery of a generic length-$n$ signal from $O(n)$ random entries of its high-order spectrum, without fixing the random law. Under uniform sampling of the ordered entries the conjecture fails, since some frequencies stay unseen. For any fixed order $q\ge3$ we determine the sharp threshold. For complex signals the threshold is $(n/q)\log n$. With probability tending to one, exact recovery first becomes possible at the sample that covers the last Fourier frequency. For real signals the analogous statement holds with conjugate pairs as the units of coverage. For any fixed number $s$ of erasures, $(s+1)$-fold coverage is the corresponding hitting time. Theorems of this kind are not new. Łuczak and Peled (2016) proved one for integral homology, and Xu (2026) proved one for rows whose $q$ positions draw from $q$ separate lists. Most of our method is already in Xu's paper. New here are the case of one shared list of frequencies, with repeats allowed, and the extension to real signals and erasures. Our argument controls exact multiplicative ambiguities, including finite phase ambiguities that ordinary matrix rank can miss.

## The question

Products of Fourier coefficients record information that survives shifting a signal. The third-order version is a bispectrum. For example, optical interferometric imaging uses products around closed triples of spatial frequencies [2]. Here we study the discrete cyclic model of Bendory, Edidin and Kreymer [1], including their convention for complex signals. Observing a linear combination of many products and picking one product at random have different sample requirements.

Let $G=\mathbb Z/n\mathbb Z$ and let $X:G\to\mathbb C$ be the Fourier coefficients of a signal. Assume no Fourier coefficient is zero. Fix $q\ge3$. An entry is
$$
 M_X(a_1,\ldots,a_q)=\prod_{j=1}^q X(a_j),
 \qquad a_1+\cdots+a_q=0 .
$$
Uniform sampling chooses an ordered tuple by drawing $q-1$ independent uniform frequencies and completing the sum. There are $n^{q-1}$ entries by this indexing, including permutations with equal values. We allow independent sampling with replacement or a uniform ordering of the entries without replacement. Every pair of distinct **positions** in a tuple is independent and uniform. The frequencies occupying the positions may coincide.

The unavoidable equivalences are $X(a)\mapsto b\chi(a)X(a)$ with $b^q=1$ and $\chi$ a character of $G$. These correspond to a global factor and a cyclic time shift. For real signals $X(-a)=\overline{X(a)}$ and $b$ must be real. Recovery means uniqueness up to these equivalences.

### Sharp result

For complex signals a class is one frequency and $h=1$. For real signals a class is $\{a,-a\}$, counted only once, and $h=2$. In the latter case there are also at most two classes of size one. Define $N=n/h$, allowing fractional $N$ in the real case. A row covers a class if it contains at least one of its members, counting that row once.

**Theorem.** Fix a nonnegative integer $s$. With probability tending to one as $n\to\infty$, the earliest time when every signal with nonvanishing spectrum is recoverable after deletion of any at most $s$ sampled rows equals the earliest time when every class has been covered by at least $s+1$ rows. The result holds under either sampling convention above. More precisely, for fixed real $c$ and
$$
 m(c)=\left\lfloor\frac{n}{hq}
 \big(\log N+s\log\log N+c\big)\right\rfloor ,
$$
the recovery probability tends to $\exp(-e^{-c}/s!)$.

Consequently the linear sample conjecture [1, Conjecture 5.1] fails for uniform random entries in this fixed-order regime. This half needs only the coupon collector argument below. The conjecture speaks of random samples and its authors do not define the law, so we refute that reading of it and no other. For $s=0$ the sharp leading counts are $(n/q)\log n$ for complex signals and $(n/(2q))\log(n/2)$ for real signals. Their theorem on generic dense linear measurements remains intact, as do results on deliberately selected coefficients [3]. The extra logarithm arises from waiting to see every class.

The obstruction before coverage is exact. If a class has been seen at most $s$ times, delete those rows and change its amplitude, respecting conjugacy in the real case. This preserves every remaining entry and cannot be a shift or a root of unity. The main issue is sufficiency.

### Earlier hitting-time theorems

Integer recovery at the last coverage has precedents, and our proof follows them closely.

* Łuczak and Peled [5, Theorem 1] add random triangles to a complete graph. With probability tending to one the first integral homology vanishes at the moment every edge is covered.

* Xu [6, Theorem E.2 and Corollary 11.5] has the closest statement. Each row there meets each of $q$ disjoint coordinate classes of size $n$ exactly once. Under bounds on the pool of rows and a stability hypothesis, which hold for the product table of any finite group, the sampled integer row lattice becomes complete at the last coverage. Lemma D.1 there is our Lemma 2 for a separate map on each position, with the same comparison of translates. Lemma E.1 is the same kind of count over small sets as our Lemma 3. The paper was first posted on 25 October 2026. We read the revision of 16 December.

* A second paper of Xu [7, Theorem 2.1] follows the whole late process for dense regular row systems in which two coordinates lie in at most one row. One shared list is allowed there. For $q=3$ and $n\equiv3\pmod 6$, the triples of distinct frequencies with sum zero, apart from $\{0,n/3,2n/3\}$, form such a system. In that case Theorem 2.1 can replace much of our argument for complex signals without erasures. One still needs Lemma 2 and a count over small sets like Lemma 3.

* Balister, Illingworth, Scott and Tamitegama [8, Theorem 6] reveal random entries $g_ig_j=g_k$ of an unknown group table of order $n$. The table can be reconstructed as soon as $n-1$ elements have appeared, after $(n/3)(\log n+O_{\Pr}(1))$ entries. There the elements do form one shared list. The conclusion concerns consistent group tables, not integer relations.

None of these implies the theorem above. With separate lists each position must collect its own $n$ coordinates, so the clock is about $n\log(qn)$ rows, roughly $q$ times ours. A shared list lets a frequency repeat within a row. Real signals tie $a$ to $-a$, and erasures ask for $(s+1)$-fold coverage. Lemma 1 below uses growth of covolume in place of the zero-pattern count and sample splitting in [6, Lemmas D.3 and D.4]. The proof is best read as an extension of that method to one shared list, real signals and erasures.

## From a random collection to an almost affine map

Write $r(a)=\sum_{j=1}^q e_{a_j}\in\mathbb Z^n$, with repetitions, for the row of multiplicities. Let $\Lambda$ be the subgroup generated by observed rows. Use the quotient $H=\mathbb Z^n/\Lambda$ and write $f(x)$ for the image of $e_x$. Thus an entry relation is forced in this quotient precisely when $\sum_j f(a_j)=0$. Using an abelian group here keeps track of finite-order elements as well as real linear dependencies.

**Lemma 1.** Fix any $\epsilon>0$ and $C>0$. With probability tending to one, after *every* deletion of at most $s$ rows from the first $m(-C)$ rows, the surviving quotient satisfies
$$
 \Pr_a\{\textstyle\sum_j f(a_j)\ne0\}\le\epsilon
$$
for a fresh uniform tuple in the entire entry set.

*Proof.* At each revelation a new row either belongs to the current subgroup or strictly enlarges it. There can be at most $n(1+\log_2 q)$ strict enlargements. To see this, track the Euclidean covolume of the subgroup in its real span, initially one. A rank increase multiplies it by the height of the new row above the old span, at most its norm $q$. At fixed rank a strict enlargement divides covolume by an integer at least two. The final covolume is at least one because the squared volume of an integral basis parallelepiped is a positive integer Gram determinant.

Until the bad-tuple probability falls below or equals $\epsilon$, the conditional chance of strict enlargement is at least $\epsilon$. This remains true without replacement because previously drawn rows are already good. Couple these events by independent uniform variables. If the bad probability still exceeds $\epsilon$ after $m'$ draws, a binomial variable with $m'$ trials and success probability $\epsilon$ must be at most $n(1+\log_2 q)$. At $m'=m(-C)-O(1)$ the binomial lower tail is $\exp(-\Omega(n\log n))$. For each fixed subset of deletions the surviving prefix has the corresponding sampling law. A union bound over $O((n\log n)^s)$ deletions proves the lemma. $\square$

**Lemma 2.** For sufficiently small fixed $\epsilon$, any $f:G\to H$ into any abelian group passing the test in Lemma 1 with failure probability at most $\epsilon$ agrees off at most $2\epsilon n$ frequencies with
$$
 f_0(x)=d(x)+b,\qquad d:G\to H\ \text{a homomorphism},\qquad qb=0.
$$

*Proof.* Fix $u$. Compare a uniform tuple to the tuple obtained by adding $u$ to its first coordinate and subtracting $u$ from its second. Both are uniform. With probability at least $1-2\epsilon$ both pass. Hence two independent copies of $f(x+u)-f(x)$ agree with at least that probability, by pairwise independence of the original positions. Their collision probability is at most the largest atom, so this difference has a unique modal value $d(u)$ of probability at least $1-2\epsilon$.

For any $u,v$, the three increments from $x$ to $x+u$, then to $x+u+v$, and from $x$ to $x+u+v$ are all modal for some $x$ since $6\epsilon<1$. Telescoping gives $d(u+v)=d(u)+d(v)$. Averaging the modal assertion over uniform $x,u$ shows that two independent copies of $f(x)-d(x)$ agree with probability at least $1-2\epsilon$, giving an atom $b$ of that size. Since $(2q+1)\epsilon<1$, some passing tuple has all its entries in the agreement set. Summing there gives $qb=0$. $\square$

## Small exceptional sets are eliminated by coverage

Fix $C>0$ and abbreviate $m_-=m(-C)$, $m_+=m(C)$. For a union $S$ of classes define a singleton row as one containing exactly one **position** in $S$, and a multiple row as one containing at least two. We prove the following simultaneous assertion.

**Lemma 3.** For small enough fixed $\rho>0$, with probability tending to one no nonempty union $S$ of at most $\rho n$ frequencies has both at most $s$ singleton rows by $m_-$ and a multiple row by $m_+$.

*Proof.* Put $u=|S|$, $r=u/n$, and let $J$ count its positions in a uniform row. Pairwise independence gives $\mathbb E J=qr$ and $\mathbb E[J(J-1)]=q(q-1)r^2$. Consequently
$$
 p_1=\Pr(J=1)\ge qr-q(q-1)r^2,\qquad
 p_2=\Pr(J\ge2)\le \tbinom q2 r^2 .
$$
Also $p_1\le qr$. For a fixed set the probability of the event in Lemma 3 is bounded by
$$
 K m_+p_2(1+m_-p_1)^s \exp[-(m_--1-s)p_1] . \tag{1}
$$
Here and below constants may depend on $q,s,C$. Mark the position of a multiple row and union bound over it. Conditional on that row there are at least $m_--1$ remaining early positions. Choose at most $s$ designated singleton positions and require no other singleton. Without replacement the marked multiple removes no singleton from the population. Requiring $j\le s$ designated hits costs at most $(2p_1)^j$ for large $n$. For the remaining misses the per-draw success fraction is at least $p_1-O(s/n^{q-1})$ since misses do not reduce the number of successes left. This gives (1) with a bounded correction since $m_+=O(n\log n)$. With replacement it follows directly.

For completeness count $d$ ordinary classes of size $h$ and $b$ exceptional size-one classes, so $u=hd+b$, $0\le b\le2$ and $b=0$ in the complex case. There are at most $4N^d/d!$ such sets. When $u\le n/\log n$,
$$
 (m_--1-s)p_1\ge
 (d+b/h)(\log N+s\log\log N)-K u .
$$
Insert this in (1). After counting sets the total for fixed $d,b$ is bounded by
$$
 K\frac{(\log n)^{s+1}}n
 \frac{e^{Ku}(1+u)^{s+2}}{d!}.
$$
Here we even discarded the extra negative powers from the log-log term and exceptional classes. Summation tends to zero. For $n/\log n<u\le\rho n$ choose $(q-1)\rho<1/2$. The negative exponent is at least a positive constant times $u\log n$ in magnitude, while $\binom nu\le(en/u)^u$ contributes only $\exp(O(u\log\log n))$. The polynomial factors and the sum over $u$ do not offset this. $\square$

### Applying the lemmas

Consider any time between $m_-$ and $m_+$ at which all classes have $(s+1)$-fold coverage, and delete at most $s$ rows. Every surviving candidate $Y$ matching a nonvanishing $X$ must itself have nonvanishing coefficients by coverage, including conjugacy for real signals. The ratio $R(x)=Y(x)/X(x)$ gives a homomorphism from the surviving **prefix** quotient into $\mathbb C^\times$ since every recorded product of ratios is one.

Lemmas 1 and 2 applied to the surviving prefix show that $R$ agrees outside at most $2\epsilon n$ frequencies with some $R_0(x)=\beta\chi(x)$, $\beta^q=1$, where $\chi$ is a character. For real signals there is a pair $x,-x$ both in the agreement set. The conjugacy of $R$ forces $\beta=\overline{\beta}$, since characters have unit modulus. Thus in either setting the exact disagreement set $S$ is a union of classes. Choose $2\epsilon\le\rho$.

A surviving row with exactly one position in $S$ is impossible. Dividing its product by the corresponding product for $R_0$ would force that last position to agree as well. Hence the prefix had at most $s$ singleton rows. If $S$ were nonempty, coverage after deletion would require some surviving multiple row by the current time. Lemma 3 excludes this. Thus $S$ is empty simultaneously for all candidates and allowed deletions.

## Location of the coverage threshold

At $m=m(c)$ set $\lambda=mqh/n=\log N+s\log\log N+c+o(1)$. For any fixed $j$ distinct ordinary classes, one row hits each specified class alone among these $j$ classes with probability $qh/n+O(n^{-2})$ and hits two or more distinct specified classes with probability $O(n^{-2})$. This follows from pairwise independence. The probability that all $j$ counts are at most $s$ is
$$
 (1+o(1))e^{-j\lambda}\frac{\lambda^{js}}{(s!)^j}. \tag{2}
$$
Indeed the leading event has exactly $s$ single-class hits of each type and no joint hits. There are $(m)_{js}/(s!)^j$ allocations of those rows, with $(m)_d$ a falling factorial. The remaining rows all miss with probability $(1+o(1))e^{-j\lambda}$. For sampling without replacement the same estimate follows by multiplying the miss probabilities. The logarithmic correction is $O(m/n^2+m^2/(n\,n^{q-1})+m/n^{q-1})=o(1)$ and the boundedly many specified hits use populations of order $n^{q-2}$ each. Fewer single hits lose a power of $\lambda$. Any allocation with a joint hit has a factor $O(m/n^2)=o(1)$ for that hit and uses fewer single hits. There are only boundedly many allocation types because at most $js$ rows can touch these classes. This proves (2).

There are $N+O(1)$ ordinary classes. Thus the factorial moments of their count with at most $s$ covers tend to those of a Poisson variable with mean $e^{-c}/s!$. The exceptional size-one real classes have mean coverage $\lambda/2$ each and probability $o(1)$ of at most $s$ hits. This proves the displayed coverage law. By first fixing $C$ and then taking it large, coverage first occurs between $m_-$ and $m_+$ with probability arbitrarily close to one. The simultaneous sufficiency in that interval and necessity at all earlier times prove the hitting-time assertion. $\square$

## Exact checks and limits

For complex signals the quotient of **all** rows is exactly $\mathbb Z/q\oplus\mathbb Z/n$. The full relations imply $qf(0)=0$ and $f(a)+f(b)=f(a+b)+f(0)$ by comparing tuples with the same remaining positions. Conversely $f(a)\mapsto(1,a)$ realizes both factors. Thus a sample reaches the full subgroup precisely at index $nq$ in $\mathbb Z^n$. A strictly larger quotient has an extra character to $\mathbb C^\times$ distinguishing a missing relation by the structure theorem for finitely generated abelian groups.

The replay uses integer row operations and checks that method against greatest common divisors of full minors on small instances. An exact finite warning is given by $n=7,q=3$ and the rows
$$
 (5,2,0),(6,6,2),(1,5,1),(0,6,1),(6,4,4),(4,2,1),(3,1,3).
$$
All frequencies are covered and the determinant has magnitude 42. The required index is 21. Changing the sign of frequency 3 preserves every sampled product but changes $(3,0,4)$. Lean checks that ambiguity, singleton counting inequalities, cancellation and two group identities in Lemma 2.

In 40 seeded complex bispectrum trials per length, exact identification at the first cover occurred 2, 20, 30 and 37 times for $n=12,24,48,96$ respectively. For the fourth-order spectrum at $n=48$ it occurred 19 times. The script also tests every single-row deletion at first double coverage in eight small trials. For real signals the replay uses one variable per conjugacy class. The log-amplitude equations count occurrences irrespective of sign and must have full rational rank. Phase equations count occurrences with opposite signs on opposite frequencies and add the row $2e_j$ at each self-conjugate frequency to force a real sign. Their required index is $n\gcd(q,2)$ by the same character argument. At the first conjugate cover, 30 of 40 length-96 bispectrum trials passed both tests. These are finite illustrations. The theorem is asymptotic, so coverage alone is an unsafe exact stopping test at small $n$.

No result here asserts stable inversion under noise, recovery through spectral zeros, the same threshold under nonuniform sampling, or a physical array realizing independent uniform entries. The proof concerns exact product information and fixed $q,s$.

## References

1. T. Bendory, D. Edidin and S. Kreymer, [Signal recovery from a few linear measurements of its high-order spectra](https://arxiv.org/abs/2103.01551), Theorems 1.1 and 3.1, Experiment 3, Fig. 3 and Conjecture 5.1. [Journal article](https://doi.org/10.1016/j.acha.2021.10.003).
2. J. Birdi, A. Repetti and Y. Wiaux, [A regularized tri-linear approach for optical interferometric imaging](https://arxiv.org/abs/1609.00546), §§1–2.
3. S. Mataigne et al., [The Selective G-Bispectrum and its Inversion](https://arxiv.org/abs/2407.07655), Theorems 4.1–4.3. Selected coefficients and the authors' group-bispectrum convention.
4. C. Cooper, A. Frieze and W. Pegden, [On the rank of a random binary matrix](https://arxiv.org/abs/1806.04988), Theorems 1.3–1.4. Related hitting times for uniform fixed-size subsets over the binary field. The constrained zero-sum rows here can repeat coordinates and require integral relations.
5. T. Łuczak and Y. Peled, [Integral homology of random simplicial complexes](https://arxiv.org/abs/1607.06985), Theorem 1.
6. S. Xu, [Rank and Arithmetic Structure of Random Latin-Host Incidence Matrices](https://doi.org/10.5281/zenodo.23643868), Zenodo, revision of 16 December 2026, Corollary 11.5, Lemmas D.1, D.3, D.4 and E.1, Theorem E.2.
7. S. Xu, [When Integer Recovery Lags Behind Rank in Random Group Tables](https://doi.org/10.5281/zenodo.25267904), Zenodo, 16 December 2026, Theorem 2.1.
8. P. Balister, F. Illingworth, A. Scott and Y. Tamitegama, [Reconstructing Groups](https://arxiv.org/abs/2612.23357), 14 December 2026, Theorem 6.
