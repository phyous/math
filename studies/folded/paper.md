## Abstract

A real signal is viewed at uniformly random cyclic shifts. Each view is either reversed with probability one half or folded by adding mirror pixels. We prove both symbolic rank conjectures of Weicht and Wein for extending an even-frequency reconstruction to the odd frequencies from third moments. The result holds whenever their half-length $d$ is divisible by four. One determinant of order 20 and a three-step reflection argument replace the rank tests of growing size. We also give a different decoder on the same local frequency sets. For dyadic length $N\ge16$, it uses $O(N\log N)$ real bispectrum entries. With any fixed high probability over independent uniform phases, its local worst-case phase error is at most a constant times the largest normalized entry error. Both the constant and the allowable perturbation are independent of $N$. The decoder pairs frequencies so that errors from earlier stages cancel. The stability result concerns this new decoder. Conditioning of the original large linear systems remains open.

## Which information survives a fold?

In the reversal model the observation is a random shift of $x\in\mathbb R^N$, possibly reflected. In the fold model it is
$$
 y_j=x_{j-h}+x_{N-1-j-h},\qquad 0\le j<N/2 ,
$$
with $h$ uniform and indices cyclic. Both models erase orientation. Folding also erases the alternating component at $N/2$, which we take to be zero in this model. These are the models of [Weicht and Wein (2026), equations (2)–(4)](https://arxiv.org/pdf/2606.11701#page=3), with a complete set of mirror pairs indexed from zero. Their recursive exact algorithm depends on [Conjectures 5.7 and 5.14, pp. 29 and 33](https://arxiv.org/pdf/2606.11701#page=29). Section 5.3 reports numerical rank evidence through $d=16$ and a failure of the numerical method to converge at $d=32$. Section 9 asks about proofs and noise.

Write $X_k$ for the unitary Fourier transform with negative exponent. Put $X_k=r_k e^{i\phi_k}$ and $\phi_{-k}=-\phi_k$ modulo $2\pi$. Use only triples with $p,q,p+q$ avoiding zero and Nyquist. Provided their magnitudes are nonzero, both models give
$$
 C(p,q)=\cos(\phi_p+\phi_q-\phi_{p+q}).
$$
In the reversal model take the real part of the mean triple product at $(p,q,-p-q)$ and divide by the three magnitudes. For the fold, extend the data back to length $N$ by mirror duplication, transform and multiply bin $k$ by $e^{-\pi i k/N}$. For integer $k$ this gives
$$
 F_k=e^{-\pi i k/N} X_k e^{-2\pi i k h/N}+
      e^{\pi i k/N} X_{-k} e^{2\pi i k h/N}.
$$
In $\mathbb E F_p F_q F_{-p-q}$ only the all-plus and all-minus choices survive. Any other choice requires one of the three frequencies to double to zero. The two terms sum to $2r_pr_qr_{p+q}C(p,q)$. Use consistent integer lifts since $F_{k+N}=-F_k$. Also $\mathbb E F_k^2=2r_k^2$ at ordinary frequencies. The mean recovers DC. When DC is nonzero these lower moments follow also by inserting deterministic DC factors into third moments.

[Edidin and Katz, Theorems 2.6 and 3.2](https://arxiv.org/abs/2408.09599) address generic separation by dihedral invariants. [Balanov, Katz, Bendory and Edidin, §§3.1–3.2 and Algorithm 1](https://arxiv.org/pdf/2605.25533#page=11) give a constructive cosine and sign method for a different, odd-length projection. We borrow their chain consistency equations at a fixed base length. A [separate image reconstruction study, Xoryn II](https://doi.org/10.5281/zenodo.24347474) reports stable normalized bispectrum recovery with augmented measurements, including sine information. Our decoder uses only reflection-invariant cosines on ordinary frequencies. Its target is the orbit under translation **and** reflection.

## The symbolic ranks

**Theorem 1.** For every positive multiple $d$ of four, both matrices in [Weicht and Wein, equations (40) and (44)](https://arxiv.org/pdf/2606.11701#page=29) have full column rank over the rational function field of their signal parameters. Consequently their Theorems 1.2 and 1.3 on exact generic recovery hold without rank hypotheses in the dyadic ranges stated there.

Here is the linear algebra in ordinary symmetric matrix coordinates. Work at length $2d$ and index the odd rows by $a=2j+1$ modulo $2d$. Denote the even coefficients by $Y_s=X_s$ and the odd ones by $z_a=X_a$. The problem at one step is to recover $zz^\top$ from linear measurements
$$
 Y_{-s} Z_{ab}+Y_s Z_{-a,-b},\qquad s=a+b .
$$
The fold omits the measurements with $s=d$. Work over complexified variables. The pairs $X_k,X_{-k}$ are independent indeterminates there, by the invertible change from real and imaginary parts in their Remark 5.8. A nonzero polynomial after this change cannot vanish on the whole real parameter space.

Let $K$ be the common nullspace. Its symmetric matrix $U$ satisfies
$$
 U_{a,-a}=0,\qquad U_{-a,-b}=-\frac{Y_{-s}}{Y_s}U_{ab}\quad(s\ne 0,d).
$$
In the reversal model add this relation at $d$ with factor $-1$. In the fold model the reflected entries at $d$ are free separately. The latter gives a larger $K$, so it suffices to prove the span assertion below for the fold. We use $s=d$ for the split entries throughout, equivalently $j+k+1\equiv d/2\bmod d$ as in their definition of $L_2$ on page 32. The reflection on page 29 is understood to send both odd-index labels $j$ to $-j-1$ as in (41), despite an extra subtraction in the first slot of the printed $-C$. The index $d/2-j$ displayed in (45) on the next page would require a correction to $d/2-j-1$ under zero-based indexing.

For $U\in K$, restrict all two-by-two minors to
$$
                   Z=tzz^\top+U .
$$
Each is a quadric in $t$ and the coordinates of $K$, without $t^2$. The claim is that they span **every** such quadric. To see its equivalence to the conjectures, parameterize a regular pair of entries by $Y_s u,-Y_{-s}u$ in reflected order, orienting the sign as in (40). Use one coordinate per entry at a split pair with the prescribed sign and $Y_d$ replaced by one. Multiplying out $Z_{ab}Z_{ce}-Z_{ae}Z_{cb}$ gives exactly the four mixed and two pure terms in (40) or (44), up to fixed nonzero coordinate scalings for symmetric tensors. The minor list there spans all minors by their Proposition 5.4. In elementary terms, on sorted indices $i\le j\le k\le l$ the differences of the three pairings are generated by $(ij)(kl)-(il)(jk)$ and $(ik)(jl)-(il)(jk)$, deleting trivial differences and using symmetry when indices coincide. There are $c(c+3)/2$ columns with $c=\dim K$, where $c=d^2/4$ or $d(d+1)/4$. Spanning passes to the smaller reversal space by restriction.

### A local minor

Scale row and column $a$ by $1/z_a$ so that every planted entry is $t$. Choose two distinct unsigned orbits $\{\pm p\},\{\pm q\}$. Orient $q$ so $p-q\ne d$. At most one of $p-q,p+q$ can equal $d$. Neither $2p$ nor $2q$ can equal $d$ by parity. On rows $p,-p,q,-q$, **free** the two increments at $(p,q)$ and $(-p,-q)$ even when they were constrained. The resulting matrix is
$$
 t{\bf 1}{\bf 1}^\top+
 \begin{pmatrix}
 a&0&e_1&c\\
 0&Aa&Cc&e_2\\
 e_1&Cc&b&0\\
 c&e_2&0&Bb
 \end{pmatrix}.
$$
With $R(s)=-Y_{-s}/Y_s$, $u=z_p/z_{-p}$ and $v=z_q/z_{-q}$, the three multipliers are
$$
        A=R(2p)u^2,\qquad B=R(2q)v^2,\qquad C=R(p-q)u/v .
$$
They are algebraically independent. Indeed $A/(BC^2)$ is a nonconstant Laurent monomial up to sign. The exponent of $Y_{p-q}$ from $R(p-q)^{-2}$ is two. Neither $2p$ nor $-2q$ equals $p-q$, as either would force $q=-p$. Hence the two remaining factors cannot reduce that exponent. The $u,v$ exponents already have rank two, with only the relation generated by $(1,-1,-2)$. All three exponent vectors are thus independent, and distinct monomials in $A,B,C$ map to distinct monomials.

At $(A,B,C)=(2,3,4)$ the 20 minors indexed as follows have determinant $-4381776$ in the monomials other than $t^2$. Use variable order $(a,b,c,e_1,e_2,t)$ and lexicographic order of pairs with replacement for the columns. List the axes $01,02,03,12,13,23$ and take row and column axes in lexicographic order with replacement, omitting $(03,12)$. For an exact short check reduce modulo five and multiply by the left inverse in the accompanying Lean file. The product is the identity. This one nonvanishing proves the generic local span. Imposing any discarded relation again preserves spanning on the restricted variables.

### From four rows to all columns

Let a linear functional on the target quadrics vanish on all the minors. The local result kills every mixed $tU_{ab}$ and all products supported on at most two unsigned orbits. Use the original unscaled coordinates. Thus
$$
 T(a,b,c,e)=\mathcal L(U_{ab}U_{ce})
$$
is fully symmetric in the four indices. Indeed the minor relations equate all three pairings once the mixed terms vanish. An opposite pair forces zero. Reflecting the signs of any regular pair of arguments multiplies $T$ by $R$ of their sum. This is reversible.

If there are three unsigned orbits, a repeated orbit occurs. Its two arguments must agree or we are done by opposition. Of the two other arguments at least one makes a regular pair with the repeated argument, since the only forbidden new argument is its mate $d-a$. Reflect that pair, producing opposition.

For four distinct unsigned orbits the possible mate relations on unsigned orbits form a matching, since the mate of $\{\pm a\}$ is $\{\pm(d-a)\}$. We can choose three arguments $i,j,k$ so that $i,j$ are regular and neither of the edges to $k$ is even a possible mate relation. With at most one matched pair just avoid taking both endpoints. With two matched pairs, take a currently regular matched pair first. If both are split, first reflect one argument from each pair together. This makes both matched pairs regular.

Now reflect $(i,j)$, then $(-j,k)$, then $(-k,-i)$. The original tuple returns, so
$$
             T=R(i+j)R(k-j)R(-k-i)\,T .
$$
The multiplier is not identically one. Setting all participating $Y$ equal to one gives $-1$, regardless of collisions of sums. Hence $T=0$ in the rational function field. These products contain all pure monomials up to nonzero factors. The functional vanishes identically, proving the span and Theorem 1. This proof concerns generic signals. The very specialization used to test the three-step multiplier can fail other rank conditions.

## A stable decoder from paired observations

**Theorem 2.** Take $N=2^j$, $j\ge4$. Suppose ordinary Fourier magnitudes are positive and the $N/2-1$ positive ordinary phases are independent uniform angles. For any $\eta>0$ there are $K_\eta<\infty$ and $\delta_\eta>0$ independent of $N$ with the following property. Outside a phase event of probability at most $\eta$, **every** perturbation bounded by $\delta\le\delta_\eta$ in each queried $C(p,q)$ admits reconstruction by the decoder below with maximum ordinary phase error at most $K_\eta\delta$ after a single shift and possible reversal. It uses a deterministic set of $O(N\log N)$ cosine entries. At zero error it also works generically. For full reversal observations the Nyquist sign can be recovered with one further cosine when its magnitude is positive.

Only a subset of the moment coordinates is queried. We give the details because algebraic identifiability alone gives no dimension-independent error estimate.

### Base at sixteen

At any smaller dyadic length use the even-frequency subsequence, retaining the same normalized cosines. At length 16 write
$$
 a_i=\phi_1+\phi_i-\phi_{i+1}\quad(1\le i\le6).
$$
Choose the sign of $a_1$ by reflection. Try the remaining signs of the inverse cosines and minimize the largest residual in
$$
       C(2,i)=\cos(-a_1+a_i+a_{i+1}),\qquad 2\le i\le5 .
$$
The four constraints identify all signs generically. The $a_i$ are independent uniform angles because the change from $\phi_1,\ldots,\phi_7$ to $\phi_1,a_1,\ldots,a_6$ is triangular and unimodular. In each triple a false sign choice would require equality of cosines of two linear forms unequal up to overall sign. This happens on a null set.

Two wrapping triples give the cosines of $D=\phi_2+2\phi_7$ and $H=\phi_3+\phi_6+\phi_7$. Since $D-H=a_2-a_6$, recover $\sin D$ by subtracting $\cos D\cos(a_2-a_6)$ from $\cos H$ and dividing by $\sin(a_2-a_6)$. Then
$$
       16\phi_1=D+a_1+2\sum_{i=1}^6 a_i \pmod {2\pi}.
$$
Any root fixes a shift, and the chain gives all remaining phases. The inverse cosines, the sign choice and this two-cosine inversion are locally Lipschitz away from finitely many degeneracies of zero probability. More explicitly, impose a positive lower bound on $|\sin a_i|$, on $|\sin(a_2-a_6)|$ and on the best incorrect exact residual. By taking that bound sufficiently small one loses arbitrarily little probability. On the remaining set perturbations below a fixed threshold preserve the signs and give a fixed Lipschitz bound, using circular distances and choosing the closest true root for comparison.

### One extension

At length $n=2d\ge32$, align the even phases with the truth up to maximum error $E$. A shift or reflection of the even solution lifts to one of the full signal. There are two choices of lift differing by the common sign of the odd coefficients. Write $e_s$ for the small signed errors on even bins, with $e_{-s}=-e_s$ and $e_0=e_d=0$ for bookkeeping.

For a positive ordinary odd $p$ and odd partner $q$, omit $q=\pm p,d\pm p$ modulo $n$. The remaining triples give the cosines of
$$
 A=\phi_p+\phi_q-\phi_{p+q},\qquad
 B=\phi_p-\phi_q-\phi_{p-q},\qquad
 G=2\phi_q-\phi_{2q} .
$$
The eight candidate sign choices for these three angles can be scored by the circular residual of
$$
              A-B-G=\phi_{2q}-\phi_{p+q}+\phi_{p-q}.
$$
Use the estimated even phases on the right and clip cosine readings to $[-1,1]$ before inversion. Select the least residual. Score a partner by the gap between second and first residuals. We specify how many partners to keep below.

The exact gap is positive generically. In fact for any admissible partner, even conditional on $\phi_p$,
$$
       \Pr(\text{exact gap}\le\rho\mid\phi_p)\le 7\rho/\pi,\qquad 0<\rho<\pi .
$$
Each wrong choice changes the residual argument by twice a nonempty subsum of $A,-B,-G$ up to sign. Every such sum is a nonconstant integer phase form conditional on $\phi_p$. The coefficient of $\phi_q$ suffices except for $A-B-G$. This last sum uses three ordinary even terms with coefficients $1,-1,1$ before collecting. An odd number of terms of unit size cannot cancel in pairs. Each resulting angle is uniform modulo $2\pi$, so the union bound proves the inequality. These gaps are invariant under the unknown shift and reflection, so alignment choices introduce no conditioning assumption.

If at least the required number have exact gap $\ge\rho$, keep that many **largest measured gaps**, counting multiplicities. Every single residual changes by at most $3E+O(\sqrt\delta)$, by uniform continuity of inverse cosine with its square-root modulus. Order statistics change by at most the same amount. When this is below $\rho/8$, each retained exact gap is at least $\rho/2$ and the selected signs are correct. Flipping just one sign shows each retained angle is at least $\rho/4$ from $\pi\mathbb Z$. Hence the selected angle errors are at most $D_0=c_\rho\delta$ by the ordinary derivative bound, after further decreasing the perturbation threshold. These statements also cover adversarially correlated errors.

For each retained partner, form
$$
  U_{pq}=\widehat A+\widehat\phi_{p+q},\qquad
  V_{pq}=\widehat B+\widehat\phi_{p-q}.
$$
These estimate $\phi_p+\phi_q$ and $\phi_p-\phi_q$. Average $U_{pq}+V_{pq}$ on one common lift near any retained value. This lift is unambiguous relative to that value when $4(E+D_0)<\pi$. Divide by two to get $\phi_p$ modulo $\pi$. If there are $k$ retained occurrences, the error modulo $\pi$ is bounded by
$$
            D_0+\frac1{2k}
            \left|\sum_{\rm kept}(e_{p+q}+e_{p-q})\right| .
$$

### Choosing the partners and controlling every level

Put $L=8\log_2 n$. If $L\ge d$, use all $d$ odd partners before omissions and keep $k=\lceil 2d/3\rceil$. At least $d-4\ge k$ are admissible. Over the full set the even errors sum to zero by antisymmetry. Thus discarded occurrences, including omissions, cost at most $2(d-k)E$, making the bound at most $D_0+E/2$.

When $L<d$, start with $q=1,3,\ldots,2L-1$ and take two occurrences per start, $q$ and $q+2p$ modulo $n$. Keep $k=7L/4$ of these $2L$. There are at most eight omitted occurrences, as each of the two lists has distinct entries. The two interior errors cancel exactly,
$$
 e_{p+q}+e_{p-q}+e_{3p+q}+e_{-p-q}=e_{p-q}+e_{3p+q}.
$$
The full sum is therefore bounded by $2LE$. Adding $2(2L-k)E$ for discards and dividing by $2k$ gives at most $5E/7$. This bound holds for **any** selected subset of the specified size.

To fix the halves, choose a lift for $p=1$. Each $p$ and $1$ have a common retained partner. In the unpaired case more than half the full list survives. In the paired case each row retains at least $3L/4$ of the original starts, counting them by position. Use $U_{pq}-U_{1q}$ to select the nearer half relative to bin 1. The comparison error is at most $2(E+D_0)+2(D_0+5E/7)$, below $\pi/2$ when the errors are small. Thus the lift is consistent. The maximum error at the next stage is at most
$$
                 \max(E,\ D_0+5E/7).
$$
Consequently it stays below the larger of the base error and $7D_0/2$ regardless of the number of stages. Choosing the input tolerance sufficiently small makes every preceding small-error requirement hold by induction.

It remains to show that one fixed $\rho>0$ suffices at all levels with the asserted probability. For the paired case write $m=2L\ge112$. Failure of the required count at a given $p$ requires at least $m/8+1$ bad occurrences including omissions, hence at least $m/8-7\ge m/16$ admissible ones with low exact gap. Conditional on $\phi_p$, each occurrence uses at most four other independent phases, at unsigned indices $q,2q,p+q,p-q$. Each such phase appears in at most 16 occurrences. In each of the two lists the equations $q=\pm s$, $2q=\pm s$ and $p\pm q=\pm s$ give at most two, four and four places respectively, with odd and even cases disjoint. A greedy selection from the bad occurrences therefore gives at least $m/1024$ with disjoint phase sets. The probability of failure is at most
$$
                 2^m(7\rho/\pi)^{m/1024}
$$
by conditional independence and a union bound over subsets. Taking $\rho$ sufficiently small makes this at most $2^{-m}$. The sum over $p$ and dyadic $n$ converges, since $m=16\log_2 n$. By decreasing $\rho$ again it is arbitrarily small. All unpaired levels are a fixed finite set, where we can demand positive margins for every admissible partner. The same union bound over individual gaps suffices. The bound is deliberately conservative and offers no useful numerical tolerance by itself.

Finally, if the Nyquist sign is needed in the reversal model, use the normalized triple $(1,N/2-1,N/2)$. Its cosine equals that sign times $\cos(\phi_1+\phi_{N/2-1})$ in the chosen representative. The absolute latter cosine has a dimension-independent distribution and is bounded away from zero outside an event of arbitrarily small probability. The extra measurement then determines the sign. All excluded zero-gap conditions for exact recovery are finite trigonometric equalities for each $N$, expressible as proper algebraic exceptions on the phase circles. This proves Theorem 2. The number of queried entries is bounded by the sum of $O(n\log n)$ over the halving sequence.

## From noisy samples to normalized entries

Suppose each observed real coordinate has independent centered Gaussian noise of known variance $\sigma^2$, independently across views. Assume all ordinary magnitudes lie in $[a,b]$ for fixed $0<a\le b$, with the same bound on any requested nonzero Nyquist magnitude. A linear Fourier coordinate after duplication has noise standard deviation at most $\sqrt{2}\sigma$ since duplication has operator norm $\sqrt2$. For a product of three coordinates subtract each of the three pairwise noise covariances times the remaining observed coordinate. For a square subtract its noise second moment. This gives unbiased moment estimates conditional on each view by Gaussian centering. For complex products use bilinear covariances with the actual conjugations of the product.

The clean coordinates are bounded by $2b$ on the bins used. Gaussian sixth moments and Hölder's inequality bound each corrected cubic variance by $O_b((1+\sigma)^6)$, also covering lower moments on these bins. To reach entry error $\epsilon$, block means of size $O_b((1+\sigma)^6/\epsilon^2)$ each miss with probability at most $1/8$ by Chebyshev. The median of $O(\log(N/\beta))$ independent blocks misses any requested entry with probability at most $\beta$, by a binomial tail bound and the union bound. Normalization by estimated magnitudes is Lipschitz on this bounded range for sufficiently small $\epsilon$. Therefore
$$
        O_{a,b,\eta}\!\left((1+\sigma)^6\epsilon^{-2}\log(N/\beta)\right)
$$
views suffice for ordinary phase and magnitude error at most $\epsilon$ with probability at least $1-\eta-\beta$ for small $\epsilon$. The sixth power is the familiar third-moment cost. Our result controls its dimension dependence for this signal class and decoder. No optimality of this sample bound is claimed. The assumption on magnitudes uses unitary Fourier scaling, so total energy generally grows with dimension.

## Replication and limits

Run the Python replay to build the two global polynomial matrices directly at integer specializations, then eliminate modulo 1000003. The ranks are as follows.

| Half-length $d$ | Reversal | Fold |
|---:|---:|---:|
|4|14|20|
|8|152|189|
|12|702|819|
|16|2144|2414|

All equal the column counts. At the constant specialization the folded rank at $d=8$ drops to 185 in the modular calculation. The Lean certificate checks the local minor by a different finite inverse and verifies the two scalar error-budget inequalities for integer bounds. The field, probability and phase arguments are on paper.

A direct reconstruction from mirror-paired spatial views at length 16 matches 168 signed cosine entries within $6\cdot10^{-15}$ in the replay. Two length-eight signals remain separated by more than $0.97$ radians after alignment despite agreeing folded moments, a control inspired by [Weicht and Wein, Theorem 6.2](https://arxiv.org/pdf/2606.11701#page=38). The rank result at $d=4$ refers to the extension from length four to length eight given the even solution and does not fix that base ambiguity.

With deterministic random seeds, perturbing normalized entries uniformly within $10^{-6}$ yields maximum aligned ordinary phase errors below $3.2\cdot10^{-5}$ radians across the included tests at lengths 16 through 1024. Six trials are used per length through 256 and one at each larger length. In one length-64 noisy test a retained gap ties at zero after clipping. Its small final error therefore lies outside the sufficient gap check. The replay is a stress test, not a finite-sample validation of the probabilistic constants. Neither theorem gives a uniform guarantee over all phase patterns, spectral zeros or unmodeled changes in the shift distribution.
