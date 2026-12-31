## Abstract

On a two-row grid, choose an available site uniformly and permanently exclude its neighbors. Repeat until no move remains. We prove that the number of accepted sites strictly dominates, at every nontrivial threshold, the number in a uniformly chosen maximal independent set. This reproduces an answer to the ladder question in §5.5 of Higuita-Díaz, López and Roldán-Correa. The key estimate is local. Even after specifying which other columns are empty, the probability of an empty interior column in the sequential model is at most $1/3$. The constant is sharp from seven columns onward. An explicit renewal process turns the conditional bound into a finite-size comparison of the full distributions.

**Reproduction.** The [Physics Commons record for PC-90400](https://openrsi.foundation/openrsi-physics/commons/p/PC-090400/) credits He with an earlier proof of the finite-ladder dominance result and reports stronger ratios between adjacent layers. We retain the argument below for its explicit conditional estimate and exclude the study from the discovery count.

## Statement

Take the open $2\times n$ grid with vertical and horizontal edges only. In the **sequential law** choose uniformly among sites still available, occupy the chosen one, and remove it and all its neighbors from future consideration. The **static law** is uniform over all final configurations, meaning all maximal independent sets. Write $N_s,N_u$ for the two occupied counts. A maximal set can be smaller than a largest possible set.

For integer-valued random variables, $X\preceq Y$ means $\Pr(X\ge k)\le\Pr(Y\ge k)$ at every integer $k$.

**Theorem.** If $n=1,2$, the two counts are constant and equal. For all $n\ge3$, $N_u\preceq N_s$, with strict inequality at every threshold strictly above the smallest possible count and at most $n$.

Here is a quantitative intermediate distribution. Start with $m=n-2$ positions. At each first remaining position mark it with probability $1/3$ and skip the next position if marked. Otherwise move forward by one. Use independent choices and let $Q_m$ be the total number of marks. Then

$$n-N_s\ \preceq\ Q_m\ \preceq\ n-N_u.$$

In particular,

$$
\Pr(N_s=n)\ge(2/3)^m,\qquad
\mathbb E N_s\ge n-\frac m4-\frac{1-(-1/3)^m}{16}.
$$

The mean bound follows by solving the first-step recursion for $\mathbb E Q_m$ with $Q_{-1}=Q_0=0$. The exact asymptotic mean for sequential seating was already known. Our concern is all thresholds at every length.

## Encoding the jammed patterns

There is at most one occupied site per column. Both end columns are occupied, since an empty end would have two sites that cannot both be blocked by one neighboring column. An empty interior column needs its two neighbors occupied in opposite rows. Consecutive occupied columns must likewise use opposite rows. Thus the empty columns form a subset of $2,\ldots,n-1$ without consecutive positions. Given this subset, occupied rows alternate in the order of the occupied columns, with two possible choices of the starting row. Conversely each such assignment is jammed.

Consequently $n-N_u$ is the cardinality of a uniform independent subset of a path of length $m$ in vertices. We next bound the conditional probabilities of the empty columns under the sequential law.

## Random priorities and a local comparison

Give each site an independent uniform arrival time in $[0,1]$ and accept it if no earlier accepted neighbor exists. This produces the sequential law since the relative order of the surviving available vertices stays uniform.

For a specified maximal independent set $I$, the outcome equals $I$ precisely when every outside site has an earlier neighbor in $I$. Necessity is immediate. For sufficiency, a first discrepancy in arrival order would be either an unblocked outside site with an earlier neighbor in $I$, or a rejected member of $I$ with an earlier accepted outside neighbor. Both are impossible.

Give each occupied site the variable $x_i$ equal to one minus its arrival time. The probability of $I$ is therefore

$$
\int_{[0,1]^I}\prod_{v\notin I}\max_{i\in I,\ i\sim v}x_i\ \prod_{i\in I}dx_i .
$$

The two row orientations have the same value. Use the column index for each occupied variable. In an occupied column $i$ the site opposite contributes the maximum of $x_i$ and the variables in immediately adjacent occupied columns. A vacant column with neighbors having variables $a,b$ contributes $ab$. In particular one can reverse the orientations of all columns on one side when inserting a new occupied column. The formula depends only on the column pattern.

**Local claim.** Given the vacancy indicators of all other columns, the conditional probability of vacancy at an interior column is at most $1/3$.

If a neighbor is vacant, this probability is zero. Otherwise compare the two patterns with the indicated column vacant or occupied. Let $a,b$ be the occupied variables immediately to the left and right, and fix all occupied variables farther away. On the left let $l$ be the variable in the next column beyond $a$ if that column is occupied, and zero otherwise. Write $A(a)=\max(a,l)$. On the vacant side of the comparison, $A(a)$ is the opposite-seat factor in the column of $a$. Exactly one further factor depending on $a$ needs attention.

- If the next column beyond $a$ is occupied, its opposite-seat factor is $C(a)=\max(a,k)$ for a fixed $k\ge l$.
- If that column is vacant, its factor contributes $a$ times a fixed variable. Use $k=l=0$.
- At a physical end no such factor occurs. Use $l=0,k=1$.

Define $B(b),D(b)$ in the same way on the right. After dropping the common exterior factors the vacancy and occupancy integrals are

$$
I_L I_R,\qquad
\iiint C(a)D(b)\max(A(a),z)\max(B(b),z)\max(a,b,z)\,da\,db\,dz ,
$$

where $I_L=\int_0^1 a A(a) C(a)\,da$, $I_R=\int_0^1 b B(b) D(b)\,db$ and all integrals run from zero to one. The variable $z$ belongs to the inserted occupied site. We prove that the triple integral is at least $2 I_L I_R$.

### An endpoint integral inequality

For $0\le l\le k\le1$ and $0\le z\le u\le1$ define

$$
I_{l,k}=\int_0^1 a A(a) C(a)\,da,\qquad
J_{l,k}=\int_0^1 C(a)\max(A(a),z)\max(a,u)\,da.
$$

We claim $J_{l,k}/I_{l,k}\ge J_{0,0}/I_{0,0}$ for every such choice. First fix $l$ and compare with $k=l$. Under the probability density proportional to $aA(a)^2$, set

$$
g(a)=\frac{\max(A(a),z)}{A(a)}\,\frac{\max(a,u)}a,\qquad
w(a)=\frac{C(a)}{A(a)} .
$$

Both are nonincreasing, with values at zero immaterial. Their covariance is nonnegative by integrating $(g(a)-g(a'))(w(a)-w(a'))\ge0$ over independent samples. All expectations involved are finite from the integrals themselves. Therefore the tilted mean $\mathbb E[gw]/\mathbb E[w]$ is at least $\mathbb E[g]$. This reduces the problem to $k=l$.

Write $I_l=I_{l,l}$ and $J_l=J_{l,l}$. Integration gives

$$
I_l=(1+l^4)/4,\qquad J_0=1/4+u^4/12+uz^3/6\le1/2 .
$$

To see the dependence on $l$, differentiate $J_l$ by integrating only over $a<l$. This gives

$$
J_l'=
\begin{cases}
zul,&l\le z,\\
2ul^2,&z\le l\le u,\\
l(l^2+u^2),&u\le l
\end{cases}
$$

on the three open intervals, with one-sided derivatives at boundaries. Integrate and set $D_l=J_l-(1+l^4)J_0$. The following expressions have nonnegative terms throughout their respective ranges.

$$
\begin{aligned}
l\le z:\quad
12D_l&=6l^2(zu-l^2)+(6-12J_0)l^4,\\
z\le l\le u:\quad
12D_l&=2u(l^3-z^3)+6l^3(u-l)+(6-12J_0)l^4,\\
u\le l:\quad
12D_l&=6u^2(l^2-u^2)+3u^4(1-l^4)\\
&\quad+2u(u^3-z^3)(1+l^4).
\end{aligned}
$$

This proves the inequality.

### Closing the local comparison

In the triple integral divided by $I_L I_R$, apply the inequality on the left with $u=\max(b,z)$. This bounds the ratio from below by replacing $A(a),C(a)$ with $a,a$ and their denominator by $1/4$. Now apply it on the right with $u=\max(a,z)$. The resulting lower bound is

$$
16\iiint ab\max(a,z)\max(b,z)\max(a,b,z)\,da\,db\,dz=2 .
$$

Indeed the region with $z$ largest contributes $1/32$ to the integral, and the two regions with $a$ or $b$ largest contribute $3/32$ together. All fixed exterior factors can now be integrated out, proving the claimed odds. The probability of vacancy is at most $1/(1+2)=1/3$.

Equality occurs when the two flanking columns are themselves flanked on the outside by vacant columns. Then all four parameters on the two sides are zero. For instance take seven columns, require the second and sixth to be vacant and the other columns except the fourth occupied. The bound at the fourth is exact. The same arrangement extends to longer ladders.

## Converting local bounds into stochastic dominance

For $m$ positions let $U_m$ count a uniform independent subset of the path. With $F_1=F_2=1$ the Fibonacci numbers, there are $F_{m+2}$ subsets. The probability of marking the first position is

$$p_m=F_m/F_{m+2}\ge1/3,\qquad m\ge1.$$

On failure the remaining count has the law of $U_{m-1}$. On success the total has the law of $1+U_{m-2}$, with $U_{-1}=U_0=0$. The same recursion with probability $1/3$ gives $Q_m$.

For either recursion, writing its count as $V_m$, one has $V_{m-1}\preceq V_m\preceq 1+V_{m-1}$. Indeed $V_{m-1}\preceq 1+V_{m-2}$ by the preceding step, so the mixture lies between its two components. The upper component is itself bounded by $1+V_{m-1}$, completing the induction. Increasing the success probability therefore increases the mixture in stochastic order.

Reveal sequential vacancies from the left, skipping the forced nonvacancy after each vacancy. At every reachable prefix the next conditional probability is at most $1/3$ by averaging the local claim over the unrevealed indicators. Induct on the number of positions left for **every** such prefix. The two conditional continuation counts are bounded by $Q_{m-1}$ and $1+Q_{m-2}$ respectively, and the bound on the success probability gives $Q_m$. This proves $n-N_s\preceq Q_m$ without any independence assumption on the actual vacancies.

Comparing the two recursions by the same argument gives $Q_m\preceq U_m$. This comparison is strict at every upper-tail threshold $1\le k\le\lceil m/2\rceil$. At $m=1$ use $1/3<1/2$. For $m\ge2$ the failure branch already gives a strict improvement by induction if $k\le\lceil(m-1)/2\rceil$. At the one remaining threshold when $m$ is odd, the success branch gives it from $m-2$ at threshold $k-1$. The subsequent increase from $1/3$ to $p_m$ cannot reverse either inequality. Complementing counts proves the theorem.

## Checks and prior work

| Columns | Probability of filling every column, sequential | Static | Mean occupied, sequential | Static |
|---:|---:|---:|---:|---:|
| 3 | 0.777778 | 0.500000 | 2.777778 | 2.500000 |
| 7 | 0.288079 | 0.076923 | 6.047444 | 5.461538 |
| 10 | 0.137869 | 0.018182 | 8.495626 | 7.636364 |
| 14 | 0.051607 | 0.002653 | 11.759867 | 10.530504 |

The replay computes rational probabilities two ways. A recursion on all available vertices chooses each possible first seat with its exact probability. A separate priority integral factors over runs of occupied columns. To evaluate a run, select the largest priority, integrate its value after rescaling the others, and delete the factors containing it. The two distributions agree through ten columns. The integral calculation verifies all conditional and tail bounds through fourteen. Lean checks the three polynomial factorizations and a mixture comparison identity. The integral comparison and induction are written proofs.

[Higuita-Díaz, López and Roldán-Correa](https://arxiv.org/abs/2611.14718v3), §5.5 and Figure 8, ask the stated ladder question and note finite checks through seven columns. Their examples show why a bound on maximum degree alone cannot suffice. [Chern, Hwang and Tsai](https://arxiv.org/abs/1406.0614), §§3 and 6, analyze sequential dining-table counts and stochastic inequalities between different sequential seating geometries. [Došlić et al.](https://arxiv.org/abs/2312.02747), §§3–4, compare limiting densities on ladders with varying exclusion ranges. Our result compares the full finite distributions for nearest-neighbor exclusion on an open two-row ladder. Periodic ends, wider grids and different exclusion rules would require additional arguments.
