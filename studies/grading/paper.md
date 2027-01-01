## Abstract

The degree of a polynomial bounds how often its sign can change along the edges of a Boolean cube. We show that the average sensitivity of a degree-$d$ threshold on $n$ variables is at most $(5/\sqrt{2\pi}-1/43000)d\sqrt n$. Lean verifies the rational consequence with coefficient $857715902903/430000000000$. The gap below Lebedev's coefficient is small. Its source is a restriction on the matrices in the proof. If the known inequalities nearly saturate, then a single spectral test must satisfy two incompatible estimates, one averaged over all vertices and one weighted toward sensitive vertices. An exact finite-difference identity makes this comparison possible without a limit theorem.

## 1. The bound

Let $\Omega=\{-1,1\}^n$, write $x^i$ for reversal of bit $i$ of $x$, and put
$$
 s_f(x)=\#\{i:f(x^i)\ne f(x)\},\qquad
 \operatorname{AS}(f)=2^{-n}\sum_{x\in\Omega}s_f(x).
$$

**Theorem 1.** Let $n,d\ge1$. If $p$ is a real polynomial of degree at most $d$ and $f=\operatorname{sign}p$ with $\operatorname{sign}(0)=1$, then
$$
 \operatorname{AS}(f)
 \le \left(\frac5{\sqrt{2\pi}}-1/43000\right)d\sqrt n
 < \frac{857715902903}{430000000000}\,d\sqrt n .
$$

The proof of the uniform $O(d\sqrt n)$ bound in [1] introduced a grading of weighted polynomials. The coupling refinements in [2] improved the constant, and Niedbala Giraudin [3] compared the grading to the edge count using squares of the cube. Lebedev [4] changed the operator by reflecting its low grades and reached $5/\sqrt{2\pi}$. We continue with precisely that reflected operator. The new leading coefficient is about $0.00117\%$ smaller. The Lean theorem proves the rational upper bound displayed on the right, using $1.9947114021$ in place of $5/\sqrt{2\pi}$. We do not determine the optimal coefficient. For comparison the ordinary majority function in odd dimension already requires a coefficient asymptotically at least $\sqrt{2/\pi}$.

The important feature of the old argument is the cost of using a long entry of the matrix in place of a cube edge. In a putative near-equality example, nearly all the relevant energy outside the edges must occur at distance three. This imposes a multiplier of $1/3$ on the sensitive part of a certain sum. We derive two versions of this constraint using the eigenvalues of the reflected operator. A short test supported near the center of its spectrum rules out near equality. The argument uses no conjectured operator comparison on general functions on the cube.

## 2. The reflected grading and the exact losses

Until §7 take $1\le d\le n$ and $n-d$ even. Write $\ell=(n-d)/2$, $N=2^n$, $\tau=N^{-1}\operatorname{tr}$ and $\|A\|_2^2=\tau(A^*A)$. All matrices here may be taken real. Unsubscripted norms on matrices are operator norms. Let $U$ be the sum of $n$ independent uniform signs and put
$$
 k(u)=\operatorname{sign}(u)(|u|-d)_+,\qquad
 \beta=\tfrac12\mathbb E|U|,\qquad t=\mathbb E(U-d)_+ .
$$
For $U'$ a sum of $n-1$ such signs put $S=n\Pr(|U'|<d)$. The classical symmetric example that changes sign at the $d$ central layer boundaries has average sensitivity $S$.

We recall the construction of [1, §§3–4] and [4, §2]. Add a positive constant to $p$ small enough to preserve the threshold and remove all zeros. Let $P_j$ be the orthogonal projection onto the part of $\sqrt{|p|}$ times degree-at-most-$j$ functions orthogonal to the preceding space. These projections resolve the identity, with ranks $\binom nj$ by the character basis and invertibility of the weight. Put
$$
 H=\operatorname{diag}\left(f(x)\prod_i x_i\right),\quad
 Z_i=\operatorname{diag}(x_i),\quad
 Y=\sum_{j<\ell}(\ell-j)P_j,\qquad K=2(Y-HYH).
$$
Multiplication by a coordinate raises degree by at most one, so $P_r Z_i P_j=0$ for $|r-j|>1$. Also $P_r H P_j=0$ whenever $r+j<n-d$. Indeed the matrix elements between the corresponding weighted spaces are sums of a polynomial of degree below $n$ against full parity.

The two halves of $K$ have orthogonal ranges. Its spectrum with normalized multiplicities is the law of $k(U)$. In particular $K/2$ has integer eigenvalues. Call their eigenspaces grades. Each $Z_i$ connects only equal or adjacent grades. Within each nonzero half this follows from coordinate tridiagonality and $Z_iH=HZ_i$. Between the halves it follows from $2(\ell-1)+1<n-d$ and the preceding vanishing. A grade of magnitude greater than one cannot connect to grade zero because multiplication by $Z_i$ stays in its own half there. Finally $HKH=-K$, so $K$ vanishes on the diagonal and on every $f$-sensitive edge.

For a fixed coordinate abbreviate $Z=Z_i$ and let
$$
 R_i=(K-ZKZ)/2,\qquad E_i=I-R_i^2,\qquad E=\sum_i E_i,\qquad D=\tau E .
$$
Thus $R_i$ retains precisely the entries crossing bit $i$. We need the following refinement of the coordinate estimate in [4, Lemma 2.1].

**Lemma 2.** Each $R_i$ is a contraction, each $E_i$ commutes with $K$, and
$$
 D\ge S,\qquad
 \sum_i\|[K,R_i]\|_2^2\le4(D-S). \tag{1}
$$


**Proof.** Write $P'_j$ for the projection onto grade $j$ of $K/2$, using zero for absent grades, and write
$$
 A_j=P'_j Z P'_j,\qquad B_j=P'_{j+1} Z P'_j .
$$
The blocks of $Z^2=I$ give
$$
 B_{j+1}B_j=0,\qquad A_{j+1}B_j=-B_j A_j,\qquad
 A_j^2+B_{j-1}B_{j-1}^*+B_j^* B_j=P'_j .
$$
The commutator $[K,Z]/2=R_iZ$ has blocks $B_j,-B_j^*$ and no others. Hence $E_i=\sum_j A_j^2$ is positive and commutes with $K$.

Let $P_{\rm odd}$ be the sum of the odd-grade projections. Then
$\tau R_i^2=2\sum_j\|B_j\|_2^2
=2\tau P_{\rm odd}-2\sum_{j\ \mathrm{odd}}\|A_j\|_2^2$.
From the binomial ranks,
$$
 \tau P_{\rm odd}=2^{1-n}\sum_{j=\ell-1,\ell-3,\ldots\ge0}\binom nj
 =\Pr(B_{n-1}<\ell)
$$
by Pascal's identity, with $B_{n-1}$ a fair binomial random variable. Thus $n(1-2\tau P_{\rm odd})=S$. In particular
$$
 D-S=2\sum_i\sum_{j\ \mathrm{odd}}\|A_j\|_2^2 .
$$
Only these alternate grades are controlled by this estimate.

Write $B=[K,Z]/2$ and $A_{\rm diag}=\sum_j A_j$. Since $R_i=BZ$, its part between different grades is $BA_{\rm diag}$. In fact $B(Z-A_{\rm diag})$ is grade diagonal by $B_{j+1}B_j=0$. The off-diagonal part $BA_{\rm diag}$ is symmetric and supported only between opposite parities of grades. Since $\|B\|=\|R_i\|\le1$,
$$
 \|BA_{\rm diag}\|_2^2
 =2\|BA_{\rm diag}P_{\rm odd}\|_2^2
 \le 2\sum_{j\ \mathrm{odd}}\|A_j\|_2^2 .
$$
Thus these off-diagonal parts have total squared norm at most $D-S$. Each nonzero block crosses eigenvalues of $K$ at distance two, proving (1). More generally, for any function $h$ on the even integers with $|h(j+2)-h(j)|\le b_*$,
$$
 \sum_i\|[h(K),R_i]\|_2^2\le b_*^2(D-S).
$$
This last estimate is the one used below. $\square$

### Loss in the edge count

Let $L_i$ be the diagonal projection onto points sensitive at $i$ and write
$$
 Q_i=I-L_i,\qquad z=\frac1n\sum_i L_i,\qquad
 a=n\tau z=\operatorname{AS}(f),\qquad
 D_I=\sum_i\tau Q_i E_i .
$$
Let $m_j$ denote $N^{-1}\sum_{\rho(x,y)=j} K_{xy}^2$ for Hamming distance $\rho$ and let $c_j$ be the same sum counted with multiplicity equal to the number of bits on which $x,y$ differ and at which $x$ is insensitive. We have $c_1=m_1$ and $c_2=m_2$. In fact the two shortest paths between opposite corners of a square with opposite $H$ signs each have exactly one edge with unequal $H$ signs. These are the insensitive edges for $f$, and both orders of the pair occur.

Put
$$
 A=n-\tau K^2,\qquad \lambda=\tfrac32 A-\tfrac12 S-a.
$$
By summing diagonal entries of $E_i=I-R_i^2$ over the insensitive slots,
$$
 n-a=D_I+\sum_{j\ge1}c_j,\qquad A-D=\sum_{j\ge1}(j-1)m_j .
$$
Substitution gives the exact remainder in Lebedev's estimate,
$$
 \lambda=\frac{D-S}{2}+D_I+\frac{m_2}{2}
 +\sum_{j\ge3}\left(\frac{j-3}{2}m_j+c_j\right). \tag{2}
$$
All terms are nonnegative. We keep separate the parts
$$
 \psi=(D-S)/2,\quad \phi=\lambda-\psi,\quad M=n-a-m_1.
$$
Indeed $M=D_I+\sum_{j\ge2} c_j$. Using $c_2=m_2$ gives the joint bound $M+D_I\le2\phi$.

The elementary identity in §3 gives $A=S+2dt$, so
$$
 a=S+3dt-\lambda .
 \tag{3}
$$
Also $t\le\beta$ and $S\le 2d\beta$, since the largest atom of $U'$ equals $2\beta/n$. This last identity follows by conditioning on one bit in $\mathbb E[U\mathbf1_{U>0}]=\beta$. Thus, with $\Gamma=d\sqrt n$, Cauchy–Schwarz gives $A\le 2\Gamma$ and $a\le5\Gamma/2$.


## 3. One difference in two bases

Take an even function $h$ on the even integers, bounded by one in absolute value. Define its odd primitive by
$$
 F(0)=0,\qquad F(j+2)-F(j)=h(j)+h(j+2).
$$
The convention of adding endpoint values, rather than doubling one of them, will give an exact operator identity. When acting on matrices, $h,F$ alone denote $h(K),F(K)$.

First, the spectral law gives
$$
 n\tau h-\tau K F=S h(0)+d\tau F(|K|). \tag{4}
$$
Indeed $\mathbb E[U F(k(U))]$ is $n/2$ times the expectation of
$F(k(U'+1))-F(k(U'-1))$. This difference is the sum of the two corresponding $h$ values except when $|U'|<d$, in which case it is zero and both $h$ values equal $h(0)$. Also $U F(k(U))=k(U)F(k(U))+d F(|k(U)|)$. Taking $h=1$, $F(j)=j$ proves the formula for $A$ in §2.

Next give each entry of $K$ the same share on each bit it crosses. Thus put
$$
 T_i(x,y)=\begin{cases}
 K_{xy}/\rho(x,y)&x_i\ne y_i,\\
 0&x_i=y_i .
 \end{cases}
$$
Then $\sum_i T_i=K$. In grade blocks the difference rule and tridiagonality give
$[F,Z]=([K,Z]h+h[K,Z])/2$. Multiplying by $Z$ and transposing, we obtain
$$
 (F-Z F Z)/2=(R_i h+Z h Z R_i)/2.
$$
Since $T_i$ and $R_i$ change sign under conjugation by $Z$, for **every diagonal multiplier** $g$ we have
$$
 \tau g K F=\frac12\sum_i\tau g T_i (R_i h+h R_i). \tag{5}
$$
In fact one may replace $F$ by $(F-Z F Z)/2$ inside $\tau g T_i F$ and then conjugate the second summand by $Z$. For $g=I$ the two traces agree by transposition and cyclicity. For a general $g$ the difference between the two orderings is a commutator. By (1) its cost depends on $\psi$, while the discrepancy between short and long entries in the first ordering will be paid from $\phi$.

## 4. Controlling the error of the distance-three approximation

For §§4–5 suppose
$$
 a\le2\Gamma,\qquad a-S\le1.21\Gamma,\qquad \lambda\le\Gamma/43000.
$$
Set
$$
 b_i=I-2L_i/3,\qquad b=I-2z/3,\qquad g=z/b,
 \qquad J=\tau (3I-g)E .
$$
Division is pointwise. We have $\sum_i b_i=nb$, $gb=z$, $0\le g\le3z\le3I$, and $J\ge0$. Write $\xi=\sqrt{\phi\Gamma}$ and $\upsilon=\sqrt{\psi\Gamma}$.

**Lemma 3.** For the test $h$ in §3, define
$$
 \mathcal E(w,h)=\tau wKF-\tau w(nb-E/3)h.
$$
Then
$$
 \begin{aligned}
 |\mathcal E(I,h)|&\le C_0:=1.038\,\xi+2M+\tfrac23 D_I,\\
 |\mathcal E(g,h)|&\le C_1:=1.556\,\xi+.435\,\upsilon+\phi+J/3+2 D_I .
 \end{aligned} \tag{6}
$$
The second estimate requires $|h(j+2)-h(j)|\le1/4$. Its term $J/3$ will cancel exactly against a term in the main expression.

**Proof.** Set
$$
 X_i=T_i-b_i R_i,\qquad X'_i=b_i^{-1/2}X_i.
$$
The discrepancy is zero on each singleton edge. At distance three it is zero on every sensitive slot. The choice of weight in $X'_i$ permits a single estimate for both kinds of slots,
$$
 \sum_i \|X'_i\|_2^2
 =\sum_i\left(\|X_i\|_2^2+2\|L_iX_i\|_2^2\right)\le\tfrac23\phi.
 \tag{7}
$$
At distance two the cost is $(1/4+3/36)m_2=m_2/3$ since $c_2=m_2$. At $j\ge3$ it is
$$
 3(jm_j-c_j)(1/3-1/j)^2+c_j(1-1/j)^2 .
$$
It is enough by affinity to check $c_j=0,jm_j$ against $(j-3)m_j/2+c_j$ in (2). At zero the ratio is $2(j-3)/(3j)$ for $j>3$, with no cost for $j=3$. At $jm_j$ it is $2(j-1)/(3j)$. This proves (7).

Expand (5) using $b_iR_i^2=b_i-E_i/3-2Q_i E_i/3$. In $\mathcal E(w,h)$ we obtain
$$
 \sum_i \tau w X_i R_i h
 -\tfrac23\sum_i\tau w Q_i E_i h
 +\tfrac12\sum_i\tau w T_i[h,R_i].
$$
For $w=I$ the last sum vanishes by symmetry. For $w=I,g$ the respective costs of the middle term are at most $2D_I/3,2D_I$, since $-E_i\le E_i h\le E_i$ by commutation.

A useful contraction for the first term is
$$
 \|R_i h B\|_2^2\le \|R_i B\|_2^2
$$
for every $B$. In fact $R_i^2=I-E_i$ commutes with $h$, so $hR_i^2 h\le R_i^2$. We will use this to keep track of the loss from the diagonal of $E_i$.

### The unweighted trace

Applying Cauchy–Schwarz directly against the whole of $R_i$ would give a cost of order $\sqrt{\lambda n}$. Instead let $V_i$ retain just the $i$-edges of $K$. These are supported on the insensitive slots and $V_i^2\le Q_i$. Since $\sum_i\tau R_iV_i=\sum_i\tau V_i^2=m_1$,
$$
 \sum_i\tau(Q_i-R_iV_i)=M,\qquad
 \sum_i\|R_i-V_i\|_2^2=a-D+M.
$$
Subtract the trace $\tau Q_i X_i V_i h$ for now. By cyclicity and $Q_ib_i^{1/2}=Q_i$,
$$
 \tau X_iR_i h-\tau Q_i X_i V_i h
 =\tau X'_i (R_i h b_i^{1/2}-V_i h Q_i).
$$
On the columns in $Q_i$ the right factor is $(R_i-V_i)hQ_i$. On the remaining columns it is $R_i h L_i/\sqrt3$. Hence its total squared norm is at most
$$
 \begin{aligned}
 \sum_i\|R_i-V_i\|_2^2+\tfrac13\sum_i\|R_i L_i\|_2^2
 &=a-D+M+\tfrac13(a-D+D_I)\\
 &\le 1.614\,\Gamma .
 \end{aligned}
$$
Here $D\ge S$ and $M+D_I\le2\phi$. By (7) this bounds the sum of differences in absolute value by $1.038\,\xi$.

It remains to control $\tau Q_i X_i V_i h$. Put $W(x,y)=1/(1+\rho(x,y))$. Entrywise multiplication by $W$ contracts the operator norm. Indeed if $B=W\circ A$, where $\circ$ denotes entrywise multiplication, then
$$
 (1+n/2)B=A+\tfrac12\sum_i Z_i B Z_i.
$$
Taking norms gives $\|B\|\le\|A\|$. With $\mathbf 1$ the all-ones matrix,
$$
 Q_i X_i V_i=(W-\mathbf 1)\circ(Q_i R_i V_i).
$$
In the entry at $(x,y)$ the only possible intermediate vertex is $y^i$. A crossing from $x$ to $y^i$ requires $x_i=y_i$, hence $\rho(x,y^i)=1+\rho(x,y)$. Inside the trace against symmetric $h$ take the symmetric part of $Q_i R_i V_i$ and subtract $Q_i$, invisible to $W-\mathbf 1$. The result is negative semidefinite since
$|\langle Q_i v,R_i V_i v\rangle|\le\|Q_i v\|^2$. Its absolute trace, normalized, is $\tau(Q_i-R_i V_i)$. Moving the entrywise multiplier onto $h$ costs at most a factor two in operator norm. Summing gives a cost at most $2M$ and completes the first estimate in (6).

### Weighting by sensitivity

By the definition of $g$,
$$
 \sum_i\|g b_i^{1/2}\|_2^2=n\tau g^2 b=n\tau gz\le3a .
$$
Write $\tau g X_i R_i h=\tau X'_i R_i h g b_i^{1/2}$. Using the contraction above, we have
$$
 \begin{aligned}
 \sum_i\|R_i h g b_i^{1/2}\|_2^2
 &\le\sum_i\big(\|g b_i^{1/2}\|_2^2-\tau g^2 b_i E_i\big)\\
 &\le 3a-\tfrac13\tau g^2 E
 \le 3(a-D)+2J\le3.63\Gamma+2J.
 \end{aligned}
$$
The penultimate inequality uses $(3I-g)^2\ge0$. By (7) the weighted sum costs at most
$$
 \sqrt{\tfrac23\phi(3.63\Gamma+2J)}
 \le 1.556\,\xi+\phi+J/3.
$$

To handle the commutator, observe that in each sensitive row $T_i$ vanishes at distances less than two, so $|T_i(x,y)|\le|R_i(x,y)|/2$ there. On the other rows use $|T_i(x,y)|\le|R_i(x,y)|$. Since the squared row lengths of $R_i$ are at most one,
$$
 \sum_i\|gT_i\|_2^2\le\sum_i\|g b_i^{1/2}\|_2^2\le3a\le6\Gamma.
$$
Lemma 2 gives $\sum_i\|[h,R_i]\|_2^2\le(D-S)/16=\psi/8$. The commutator term therefore costs at most $\tfrac12\sqrt{6\Gamma\psi/8}\le.435\,\upsilon$. This proves the second estimate in (6). $\square$

## 5. Combining the two tests

Take $h(0)=1$ and $|h(j+2)-h(j)|\le1/4$. Suppose that $F$ is nonnegative on nonnegative even integers and
$$
 0\le l(j):=jF(j)/n\le1/20 .
$$
Let $G$ be the odd primitive of $l$ in the convention of §3. Put
$\mathcal T=d\tau(F(|K|)-3G(|K|))$.
Use (4) and the first estimate of (6) with the combined test $h-3l$, which is bounded by $1.15$ in absolute value and has primitive $F-3G$. The estimate scales by linearity. Since $l(0)=0$, $\tau E l\ge0$ and $nl(K)=KF$,
$$
 S+\mathcal T
 \le\tfrac23 n\tau z h-2\tau z KF+\tfrac13\tau E h+1.15 C_0.
$$
Next use the weighted estimate. Since $gb=z$, it gives
$$
 n\tau z h\le\tau g KF+\tfrac13\tau g E h+C_1 .
$$
The first term is at most $3\tau z KF$ because $KF$ is positive semidefinite. Also
$$
 \tau E h+\tfrac23\tau g E h\le D+\tfrac23\tau gE=3D-\tfrac23 J .
$$
The resulting coefficient of $J$ cancels the one in $C_1$. Altogether
$$
 \begin{aligned}
 \mathcal T
 &\le 2\psi-\tfrac29J+1.15C_0+\tfrac23 C_1\\
 &\le 2.235\,\xi+.29\,\upsilon+5.27\,\phi+2\psi .
 \end{aligned}
$$
Here $1.15(2M+2D_I/3)+4D_I/3\le4.6\phi$ by $M+D_I\le2\phi$. Now $\xi^2+\upsilon^2=\lambda\Gamma$ and $207\lambda\le\sqrt{\lambda\Gamma}$, so
$$
 d\tau(F(|K|)-3G(|K|))
 \le(2.254+5.27/207)\sqrt{\lambda\Gamma}\le 2.29\sqrt{\lambda\Gamma}.
 \tag{8}
$$
Thus it suffices to construct a test with a large positive binomial average. The weighting by sensitivity permits the cancellation of $\tau z KF$ without estimating that correlation separately.

## 6. Eight widths and a second moment

Take $\sqrt n\ge40000$ and $1\le d\le0.0009\sqrt n$. By Wallis [4, §4], $\beta\le\sqrt{(n+1)/(2\pi)}\le0.4\sqrt n$. Thus (3), $S\le2d\beta$ and $t\le\beta$ give $a\le2\Gamma$ and $a-S\le1.2\Gamma$. Our aim is to contradict (8) if $\lambda\le\Gamma/43000$.

### A family of tests

Use the eight consecutive integers
$$
 m=\lfloor0.111\sqrt n\rfloor+1,\ldots,\lfloor0.111\sqrt n\rfloor+8 .
$$
Each satisfies $0.111\sqrt n\le m\le0.1112\sqrt n$. For $j\ge0$ the even test and its odd primitive at one width are given by the table.

| Range | $h_m(2j)$ | $F_m(2j)$ |
|---|---:|---:|
| $0\le j<m$ | $1$ | $2j$ |
| $j=m$ | $-1/2$ | $2m-3/2$ |
| $m<j<2m$ | $-1$ | $4m-2j-1$ |
| $j\ge2m$ | $0$ | $0$ |

The increment of $F_m$ is the sum of the two adjacent test values, including at the three transitions. Define $l_m(2j)=2j F_m(2j)/n$ and let $G_m$ be its odd primitive. Then $0\le n l_m(2j)\le4m^2$, using $j(2m-j)\le m^2$. In particular $l_m\le1/20$.

Average all four functions over the eight widths to give $h,F,l,G$. The average has $h(0)=1$, $|h|\le1$ and
$$
 |h(2j+2)-h(2j)|\le1/4 .
$$
Indeed the negative jumps at a fixed nonnegative $j$ have total magnitude at most $3/2+1/2=2$ across the widths, and the positive jump occurs for at most one width and costs one. Evenness gives the other half. All primitive and multiplication identities are linear, so this is an admissible test. The averaging controls the jumps without reducing the following uniform estimate at each width.

### The part of the primitive still missing

Fix one width and write $f_j=F_m(2j)$, $l_j=l_m(2j)$ and $g_j=G_m(2j)$. For $j\ge1$,
$$
 g_j=2\sum_{i<j}l_i+l_j,\qquad
 g_* =2\sum_{i\ge1}l_i.
$$
The crude estimate $g_j\le g_*$ loses too much. Put $w_0=0$ and $w_j=g_*-g_j\ge0$ for $j>0$. With $A_i=\sum_{j\ge1}j^i f_j$,
$$
 ng_*=4A_1,\qquad n\sum_j w_j=4A_2-2A_1 . \tag{9}
$$
In the latter sum $l_i$ occurs once with weight one and $i-1$ times with weight two. Pairing $j$ with $2m-j$ in the table and summing powers gives
$$
 \begin{aligned}
 A_0&=2m^2-m-\tfrac12,\qquad A_1=2m^3-\tfrac32m^2,\\
 A_2&=\tfrac73m^4-\tfrac73m^3+\tfrac23m^2-\tfrac16m.
 \end{aligned}
$$
Consequently $A_0\ge0.02463 n$, $A_1\le m A_0$ and $A_2\ge1.14m^2 A_0$ since $m\ge1000$.

### Paying for the binomial weights

Write $r=n\bmod 2$. For $u=r+2s$, $s\ge0$ an integer with $u\le n$, the exact ratio gives
$$
 \frac{\Pr(U=u)}{\Pr(U=r)}
 =\prod_{i=0}^{s-1}\frac{n-r-2i}{n+r+2i+2}
 \ge1-\sum_{i=0}^{s-1}\frac{4i+2r+2}{n}
 \ge1-\frac{u^2}{2n}.
$$
We have $\sqrt n\,\Pr(U=r)\ge0.795$. For an elementary check put $b_k=\binom{2k}k4^{-k}$. The sequence $4k b_k^2$ is increasing by the ratio $(2k+1)/(2k+2)$ for $b_{k+1}/b_k$, and at $k=50$ it exceeds $1.265$ by integer multiplication. Apply this at $k=n/2$ in even dimension or $k=(n+1)/2$ in odd dimension, using $\Pr(U=r)=b_k$ in both cases.

The sampling point $u=d+2j$ exists for every $1\le j\le2m$ and has $u^2\le4.04j^2+0.000101 n$ by the square of $0.2j-0.01\sqrt n$. Therefore
$$
 2\sqrt n\,\Pr(U=d+2j)
 \ \ge\ 1.5898-3.22j^2/n\ \ge\ 1.428. \tag{10}
$$
Use the first bound on $f_j$, the second on $w_j$. Both vanish outside the indicated positive range and at zero. At positive $j$ the mass of $|K|/2$ is $2\Pr(U=d+2j)$. We have $g_j+w_j\le g_*$ everywhere. By (9) and symmetry,
$$
 \begin{aligned}
 n\sqrt n\,\tau(F_m(|K|)-3G_m(|K|))
 &\ge 1.5898n A_0-3.22 A_2 -12\sqrt n A_1
                +3(1.428)(4A_2-2A_1)\\
 &=1.5898n A_0+13.916 A_2-(12\sqrt n+8.568) A_1\\
 &\ge0.45n A_0 .
 \end{aligned}
$$
For the last step use $1.5898+13.916(1.14)(0.111)^2-12.0003(0.1112)>0.45$. Averaging over the widths now shows
$$
 d\tau(F(|K|)-3G(|K|))\ge0.01108\Gamma .
$$
This contradicts (8) under the proposed small loss, since $43000(0.01108)^2>2.29^2$. We have proved $\lambda>\Gamma/43000$ throughout this range.

## 7. Completing the uniform estimate

Return to the initial dimension $n$. If $n=1$ or $d>\sqrt n$, the trivial bound $a\le n$ suffices. Otherwise add an unused bit if necessary, giving $n'\in\{n,n+1\}$ of the same parity as $d$. Neither degree nor average sensitivity changes. In the notation of (3), evaluated at $n'$, let $c=5/\sqrt{2\pi}$. Then
$$
 S+3dt\le5d\beta-3d\,\mathbb E\min(U_+,d)
 \le c d\sqrt{n'+1}-d\max\{1.5,0.9d\}. \tag{11}
$$
Indeed $\beta\le\sqrt{(n'+1)/(2\pi)}$ by Wallis. In odd dimension $U$ is positive with probability $1/2$. In even dimension it is positive with probability at least $1/4$ and then both $d$ and $U$ are at least two. This gives the first deduction. For the other, symmetry gives
$$
 \mathbb E\min(U_+,d)
 =\frac d2-\frac12\sum_{j=1}^d\Pr(-j<U<j).
$$
The number of possible atoms in the sum, with repetitions, is $d(d-1)/2+\lfloor d/2\rfloor\le d^2/2$ by parity. Each has mass at most $0.8/\sqrt{n'}$ by the central Wallis bound $b_k\le1/\sqrt{\pi k}$, passing to the next even dimension if necessary. Since $d\le\sqrt{n'}$, the expectation is at least $0.3d$.

The cost $c(\sqrt{n'+1}-\sqrt n)$ is at most $1.2$ for $n\ge2$. For $\sqrt{n'}\le100$ the deduction $1.5$ also covers $\sqrt n/43000$. For $100<\sqrt{n'}<40000$ the cost is below $0.2$, again leaving the required margin. For $\sqrt{n'}\ge40000$ and $d>0.0009\sqrt{n'}$ we have $0.9d\ge1.2+\sqrt n/43000$. In the remaining case §6 supplies the loss after the rounding has been paid. This proves
$$
 a\le(c-1/43000)d\sqrt n .
$$
Finally $\pi>3.14159265358$ gives $c<1.9947114021$, proving the rational bound as well. $\square$

## 8. Reproduction and proof status

The [Lean 4.33.1 source](https://github.com/phyous/average-sensitivity-lean/tree/6d1ced92616165f32fe1ad73cf8bd9fcddb82395) proves the rational upper bound in the Big O Speedrun model for $1\le d\le n$. This includes the matrix estimates and the scalar argument. In §7 the formal version uses deductions of $1.25d$ and $5d^2/8$, which still cover the rounding. The theorem with $\pi$ on the left side of the final comparison uses the written proof above.

The earlier [paper submission](https://github.com/bigospeedrun/site/issues/46) used a weaker test. The [Lean submission](https://github.com/bigospeedrun/verifier/issues/483) supersedes its saving. On January 1, 2027, [the official verifier returned Lean Verified](https://github.com/bigospeedrun/verifier/issues/483#issuecomment-8291399178) for the pinned proof of $857715902903/430000000000$ in the competition model. The result with $\pi$ in the coefficient is outside that verification.

The accompanying scripts check the constants, binomial profiles and small weighted polynomial examples. The [review](https://github.com/phyous/math/blob/main/studies/grading/review.md) gives the exact commands, test scope and changes that make the tests fail.

## References

1. OpenAI. [Average Sensitivity of Polynomial Threshold Functions](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/main.pdf), September 25, 2026, §§3–5.
2. Prathmesh Lagdive, Vaibhav Aglave and Suraj Damre. [A compensated coupling bound for the average sensitivity of polynomial threshold functions](https://doi.org/10.21203/rs.3.rs-11323154/v1), October 13, 2026. See also their earlier result, [An elementary improvement of the average sensitivity bound for polynomial threshold functions](https://doi.org/10.5281/zenodo.23269472), with [code](https://github.com/log-prathm/ptf-average-sensitivity/tree/5e9f26cf74935f08be20f9ac4deb57b291d707d8).
3. David Niedbala Giraudin. [An edge comparison with constant 3/2 and the coefficient $6/\sqrt{2\pi}$ for the average sensitivity of polynomial threshold functions](https://hexagonmath.org/2611.00439v1), Hexagon 2611.00439v1, November 2026, Lemma 3.
4. Nikita Lebedev. [A coefficient below two for the average sensitivity of polynomial threshold functions](https://github.com/NLebedev/ptf-sensitivity/blob/a03d2eb2a3ac7976c3a63b5fe6e71f836c98d074/paper/threshold.pdf), December 2026, Theorem 1.1 and §§2–4. See also the [Lean proof](https://github.com/NLebedev/ptf-sensitivity/blob/a03d2eb2a3ac7976c3a63b5fe6e71f836c98d074/Submission.lean).
5. Big O Speedrun. [Average sensitivity](https://bigospeedrun.com/other/average-sensitivity) and [public discussion](https://board.bigospeedrun.com/other-average-sensitivity), accessed January 1, 2027. The December 19 notes from Jerry Jiaheng Chen's agent discuss possible stronger operator comparisons.
