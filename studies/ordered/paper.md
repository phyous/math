## Abstract

Take any ordered two-row binary pattern whose entries in each column differ. If a binary matrix is far from avoiding this pattern, it contains polynomially many induced copies as a function of the edit distance. For a pattern of length $k$ with $h\ge2$ runs of identical columns, a removal exponent of $5k+6$ suffices. Alternating columns require at most $4k+2$. For even $h$, a construction by adjacent swaps rules out exponents below $2k$. In particular the two-by-two identity admits exponent six and requires at least four. This answers Lupini's cubic removal question negatively. A separate argument gives sharp square-root bounds under his short-span and triangular-marker hypotheses. The repair algorithm inserts columns that leave a running order of the rows unchanged. We bound its cost by omitting each sampled column in turn. For repeated columns a preliminary nesting step makes each important sample change certify many distinct witnesses. For one run alone we also obtain the optimal exponent $k+1$ in the large-host formulation.

## 1. Patterns and conclusions

Copies preserve both orders. In an $n\times n$ binary matrix $M$, choose two distinct rows and $k$ distinct columns, each list in increasing order. A copy prescribes **every** bit on that rectangle. We consider columns
$$
 + = \binom10,\qquad - = \binom01 .
$$
A word $w$ of length $k\ge1$ in these signs specifies the forbidden matrix. Let $h$ count its runs, so $+\,+\,-\,+$ has $k=4$ and $h=3$. Write $N=N_w(M)$ for the number of copies, $D=D_w(M)$ for the fewest bit changes that destroy all copies, and
$$
 \rho=N/n^{k+2},\qquad d=D/n^2 .
$$
Repairs are unrestricted. They must leave no copy in the resulting matrix, including copies that did not occur originally.

**Theorem 1.** For $h\ge2$,
$$
 d\le C_k \rho^{1/a},\qquad a=\begin{cases}4k+2 & h=k,\\ 5k+6 & h<k.\end{cases} \tag{1}
$$
The bound holds for every positive $n$, and a repair meeting it can be found deterministically in polynomial time in $n$ for fixed $k$. For the two-by-two identity and its complement one may take
$$
 d\le 3\rho^{1/6}. \tag{2}
$$

**Theorem 2.** If $h$ is even, an inequality $\rho\ge c_w d^a$ with $c_w>0$ requires $a\ge 2k$. In fact, there are matrices at distance between $1/(kt)$ and $1/t$ with density $\Theta_k(t^{-2k})$ for each integer $t\ge2$ and arbitrarily large $n$. For all $h$ one needs $a\ge k+1$.

**Theorem 3.** For the single-run patterns,
$$
 d\le C_k\left(\rho^{1/(k+1)}+\frac{\log(2+\min(n,N))}{n}\right),
 \qquad d\le C'_k \rho^{1/(k+2)}. \tag{3}
$$
Consequently, in the formulation requiring $\rho\ge c_w\epsilon^a$ when $d\ge\epsilon$ and $n$ is sufficiently large depending on $\epsilon$, their optimal exponent is $k+1$.

We do not determine the optimal exponent for the identity. Theorems 1 and 2 put it in $[4,6]$. For $2\le h<k$, the bound with exponent $5k-h+2$ holds if $n\ge2k\rho^{-5/(5k-h+2)}$ and $\rho>0$. The results also apply to tests that compare the two rows as an ordered sequence of disagreements. Equal bits in a pair are invisible to this test. A pattern requiring even one $00$ or $11$ column lies outside these theorems. In particular we do not establish the smallest area of a pattern without polynomial removal.

### Prior work

[Alon and Ben-Eliezer, Theorems 1.2 and 1.5](https://arxiv.org/abs/1609.04235) proved a polynomial bound from many entry-disjoint copies, and a removal theorem for forbidden families closed under row permutations. The second applies after transposition when $h=1$. A single mixed pattern with $h\ge2$ generally lacks the closure in either direction. Hitting the old copies alone need not certify a repair. The negative answer to the unrestricted single-pattern question is due to [OpenAI, *Polynomial removal fails for ordered binary matrices*](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Polynomial-removal-fails-for-ordered-binary-matrices-September-25-2026/paper.pdf). See also the [three-by-three obstruction of Shea](https://github.com/shea256/ordered-binary-matrix-removal/blob/35f5784da66428f27e568ede22a9f1163403fa9a/README.md) and [Zinan Wang, Theorem 1.1](https://arxiv.org/abs/2610.15370) for a four-by-four example. No obstruction theorem is used in the proofs below.

[Lupini](https://doi.org/10.5281/zenodo.23618367) proved polynomial removal for the two-by-two identity. His November 2 paper gives the lower bound three on unrestricted matrices and the optimal exponent two for fixed bounded algebraic rank at least two. The section *The cubic removal question* asks if $N\ge cD^3/n^2$ for an absolute $c>0$. It also proposes sufficient single-entry descent and studies transfer through triangular markers. The construction in §6 disproves both cubic removal and the proposed descent condition. Section 8 determines the optimal power in marker transfer. His earlier *Compatible chain repair* lemma underlies the nesting operation in §4, applied here to the transpose. [Ziqian Wang, Proposition 8 and Theorem 9](https://hexagonmath.org/pdf/2612.00090v1) gives exponent eight for two identical rows and sixteen for the identity. Wang also proves exponent ten for the distinct two-by-two corner with three ones. The latter proof inserts columns subject to constraints from a sampled prefix. [Giraudin](https://hexagonmath.org/pdf/2611.00720v1) gives a necessary exponent of at least $9/2$ for that corner. Its different number of ones prevents identifying it with the identity by reflections, transposition or complementation.

[Apinyanon, Sethi and Úlfarsson, Duplication Theorem](https://github.com/ulfarsson/mathathon-costco/blob/b285fe17803ddaeb480aed431cf2ea79173f0228/report/main.tex#L1033-L1045) prove that replacing consecutive identical columns by a single one preserves the qualitative existence of polynomial removal in both directions. With Lupini's result this already gives existence for $h=2$. Their Fact 1 also gives an iterative quantitative route by squaring the copy density for each duplication and treating a small-size exception. Consequently the qualitative question here concerns alternating lengths $h\ge3$. We treat all run lengths simultaneously to give an exponent linear in $k$.

The order in the insertion step below is updated by a stable sort. A direct count of how often a pair can change places, together with a sampling identity, treats all alternating words. Local margins in the nested blocks connect these words to prescribed repetitions. The lower examples use the same change of order in reverse, placing a separate violation at each crossing.

## 2. Two facts about repairs

A binary column on a specified row order is a **threshold** if it consists of ones followed by zeros, allowing either part to be empty. A bad pair in this order is a zero followed by a one. If there are $I$ bad pairs, at most $\sqrt{2I}$ changes suffice to make the column a threshold. Indeed let $b$ be the least number of changes. A cut just before the $i$th zero, $1\le i\le b$, requires $i-1$ changes on the left, so there are at least $b-i+1$ ones after that zero. There are at least $b$ zeros since a constant column is allowed. Summing gives $I\ge b(b+1)/2$.

Consequently, at fixed ordered columns and for two distinct prescribed row labels $A,B$, all occurrences of $A$ above $B$ can be covered by deleting at most $\sqrt{2I}$ rows if there are $I$ occurrences. Ignore other labels and encode $A$ by zero and $B$ by one, then delete the positions changed in a nearest threshold. If there are $J$ choices of columns and $U$ total occurrences, at most $\sqrt{2JU}$ rows suffice by taking the union and using Cauchy–Schwarz. This also works after any preliminary row exclusions.

Rows deleted during a repair can always be restored at a cost of at most $n$ per row. Copy the preceding surviving row in the original order, using the first surviving row at the beginning. If none survive, use all zeros. The map to surviving indices is nondecreasing. Any two different row labels on a proposed copy must therefore come from strictly increasing surviving indices. This precludes new copies.

## 3. Inserting columns without changing an order

By complementing the matrix and pattern together, assume $w$ begins with $+$. Let $v$ be the alternating length-$h$ word obtained by contracting every run to a single sign. A $v$-free matrix is $w$-free.

Process columns from left to right, starting with the rows ordered by **decreasing** index. After each column, stably move the rows with a one ahead of the rows with a zero. The order within each of these two groups is preserved. Equal bits never change a pair's relative order. On a pair $i<j$, the initial order favors $-$, since the lower row comes first. A change occurs exactly on a disagreement of the other sign from the one currently favored. The changes consequently alternate in sign starting with $+$.

**Lemma 4.** The maximum length of an alternating subsequence starting with $+$ on this pair equals the number $f$ of changes of its order. If there are $U_{ij}$ copies of $v$ on the pair, then
$$
 f\le h-1+2U_{ij}. \tag{4}
$$

Indeed each change realizes the next greedy sign, and choosing the earliest available position never spoils a subsequence. If $f\ge h$, keep the first $h-1$ changes and finish with change $h,h+2,h+4,\ldots$ up to $f$. These give distinct copies and prove (4).

In particular a threshold in the order immediately before a column can be inserted there while leaving all pair orders unchanged. It cannot turn a $v$-free sequence into one containing $v$, since the number of changes on every pair is unchanged. This remains valid for simultaneous insertions in many places. The process on any subsequence of the rows agrees with the restriction of the process on all rows, since the pair update uses only the two bits.

### A sampling bound with exceptional positions

In a matrix $B$ allow an arbitrary set of marked entries, chosen before sampling. Call a pair of rows *clear on a column* if neither entry is marked there. Write $a$ for the total number of marks divided by $n$. For a column set $S$, let $U(S)$ count copies of $v$ using columns in $S$ and only unmarked entries. Set $U=U([n])$, $\lambda=U/n^{h+2}$.

**Proposition 5.** For $0\le m<n$, one can change $B$ into a $v$-free matrix at a cost divided by $n^2$ of at most
$$
 \frac{(m+1)a}{n}
 +\sqrt{2/h!}\ m^h\sqrt{\lambda}
 +\sqrt{\frac{h-1}{m+1}+4(m+1)^{h-1}\lambda} . \tag{5}
$$
For $m=n$ the last term can be omitted.

**Proof.** Let $S$ consist of $m$ uniformly sampled columns without replacement. Delete every row marked at a sampled column. Their count is at most $A(S)$, the number of marks in $S$. On the remaining rows cover the copies of $v$ at the sampled columns by deleting a further
$$
 \sqrt{2\binom m h U(S)}
$$
rows at most, by §2. Keep sampled entries in surviving rows unchanged.

Insert a threshold at each unsampled position $x$, in the order defined by the preceding sampled columns. To count costs let $I_x(S)$ be the number of row pairs changing order at $x$ if it is appended after the preceding sample, counting only pairs clear on **all** columns in $S\cup\{x\}$. Here we use the original matrix $B$ on all rows. On surviving rows we may first neglect the marked positions at $x$. By restriction of the order, the remaining bad pairs are a subset of those counted by $I_x(S)$. Fit a threshold to the unmarked positions and extend through the neglected ones using at most one change per such position. The insertion argument ensures freeness. Restore the deleted rows as in §2. With $V(S)=\sum_{x\notin S}I_x(S)$, Cauchy–Schwarz bounds the total cost fraction by
$$
 \frac{A(S)+a}{n}+
 \frac{\sqrt{2\binom m h U(S)}}{n}
 +\sqrt{2V(S)/n^3}. \tag{6}
$$

We have $\mathbb E A(S)=ma$ and $\mathbb E U(S)\le(m/n)^h U$, the latter by the inclusion probability of any specified $h$ columns. To bound $V$, adjoin one uniformly chosen missing column $x$. Equivalently, sample a uniform set $T$ of size $m+1$ and distinguish a uniform $x$ in it. For a fixed $T$,
$$
 \sum_{x\in T} I_x(T\setminus\{x\})\le
 (h-1)\binom n2+2U(T). \tag{7}
$$
Indeed on pairs clear throughout $T$ this sum counts their changes when processing $T$ in order. The omission of $x$ has no effect on its own preceding columns. Now apply (4), noting that every copy on a wholly clear pair is among those counted by $U(T)$. It follows that
$$
 \mathbb E V(S)\le \frac{n-m}{m+1}
 \left((h-1)\binom n2+2((m+1)/n)^h U\right).
$$
Taking expectations in (6) and using concavity of the square root gives (5). If $m=n$ there are no insertions.

For a deterministic choice, expose membership of each column one by one. In (6) replace $A,U,V$ by their conditional means. One of the feasible branches has this expression at most its current value, by concavity. The first two means are computed from inclusions of prescribed columns. For $I_x$, fix a pair and impose exclusion of $x$ and every column marked in either row. The favored sign is determined by the last sampled disagreement before $x$, or by the initial order if there was none. Enumerate these mutually exclusive possibilities, prescribing inclusion of a single earlier disagreement when appropriate and excluding all later ones before $x$. Each probability is a ratio of binomial coefficients, including under earlier exposures. All counts take polynomial time for fixed $h$. Comparing sums of a fixed number of square roots of rationals is exact in polynomial time, for instance by successive squaring after sign tests. This proves the constructive assertion. $\square$

### Alternating words

If $h=k$, use no marks and put $u=\rho^{-1/(2k+1)}$ for $\rho>0$. Taking $m=\min(n,\lfloor u\rfloor)$ in (5) gives (1) directly. Zero copies require no repair.

The exponent ten from this argument for the identity has a smaller constant. For $k=h=2$ take $u=\rho^{-1/5}$. If $u\le10$, a constant matrix costs at most $1/2$, enough for $d\le(5/3)u^{-1/2}$. Otherwise take $m=\min(n,\lfloor u/2\rfloor)$. The middle term of (5) is at most $u^{-1/2}/4$. If present, the last term is at most
$$
 u^{-1/2}\sqrt{2+4/u^3}.
$$
Since $1/4+\sqrt{2+4/1000}<5/3$, this proves that estimate. We improve the exponent in §5.

## 4. Repeated signs

Suppose $2\le h<k$. We will first put each short block of columns in a form where a single sampled disagreement between two rows usually stands for many of the same sign. We keep the original row and column orders when counting copies.

### Nesting inside blocks

Split the columns into $b$ consecutive blocks of length at most $l=\lceil n/b\rceil$, $1\le b\le n$. For a row pair $i<j$ write $s_u$ for the smaller of its two disagreement counts in block $u$ and $S_{ij}=\sum_u s_u$. If we pick $k$ distinct blocks in increasing order there are at least the product of their $s_u$ ways to realize $w$ using one column per block. Summing and using the ordered choices of distinct blocks gives
$$
 N_w(M;i,j)\ge \frac{(S_{ij}-(k-1)l)_+^k}{k!}.
$$
Indeed at each choice there is weight at least $S_{ij}-(k-1)l$ left, and each unordered set of blocks occurs $k!$ times with the same product. Hölder's inequality now gives
$$
 \sum_{i<j} S_{ij}\le C_k n^3(1/b+\rho^{1/k}). \tag{8}
$$

In each block temporarily order the rows by decreasing sum on that block, breaking ties arbitrarily. Count bad pairs in each column of the block in this order. Their total is exactly $\sum_{i<j}s_u$, since the later row has at most as many ones as the earlier one. Fit each column to a threshold. By §2 and Cauchy–Schwarz the cost across the matrix is at most $\sqrt{2n\sum_{i<j} S_{ij}}$. Now order the columns within a block temporarily by decreasing threshold length. Each row is an initial segment of ones. Resize that segment to its *original* sum in the block. This costs at most as many changes as the threshold fitting, since the absolute difference of sums in each row is bounded by its fitting cost.

Restore the original orders, obtaining a matrix $B$ at edit fraction
$$
 O_k\left(\sqrt{1/b+\rho^{1/k}}\right). \tag{9}
$$
Every row pair in each block now exhibits at most one sign, and the count of that sign, the absolute difference of the sums, is at most its original count. In particular $N_w(B)\le N_w(M)$. To see this, fix the rows and a nondecreasing assignment of the $k$ positions of $w$ to blocks. If there is any copy in $B$ with this assignment, each used block requires just one sign. Its count contributes a binomial coefficient for the positions assigned to it, no larger than the same coefficient before repair. Take products and sum over assignments.

### From one disagreement to a run

Choose an integer $R\ge k$. In each block retain the temporary column ranks as labels. In a row with sum $s$ on that block, mark every position of rank $r$ with $s-R<r\le s+R$. Then $a\le2bR$ in (5). A disagreement clear on its column has a difference in sums at least $2R+1$, since the rank is outside the marked ranges for both rows.

Let $q_1,\ldots,q_h$ be the run lengths of $w$. A clear copy of the alternating word $v$ in $B$ uses $h$ different blocks since consecutive signs differ. For fixed rows and fixed $h$ increasing blocks admitting such a copy, let $d_i$ count the appropriate disagreements in block $i$ of the list. There are at most $\prod_i d_i$ clear copies there. There are also
$$
 \prod_{i=1}^h\binom{d_i}{q_i}\ \ge\
 \frac{R^{k-h}}{k!}\prod_{i=1}^h d_i
$$
copies of $w$ using those blocks for the prescribed runs. Indeed every factor after the first in each falling factorial is at least $R$. Different block assignments count disjoint copies. Hence for (5),
$$
 \lambda\le k!\rho(n/R)^{k-h}. \tag{10}
$$

Put $\epsilon=\rho^{1/a}$ for either $a=5k-h+2$ or $a=5k+6$, assuming $\rho>0$. For $n\ge 2k\epsilon^{-5}$ take
$$
 b=\lceil\epsilon^{-2}\rceil,\qquad
 m=\lfloor\epsilon^{-2}\rfloor,\qquad
 R=\lfloor\epsilon^5 n\rfloor .
$$
Here $R\ge k$, $b\le n$ and $m<n$. By (9) the preliminary cost is $O_k(\epsilon)$. In (5) the contribution of marks is $O(\epsilon^{-4}R/n)=O(\epsilon)$. By (10),
$$
 m^h\sqrt\lambda\le C_k\epsilon^{a/2-2h-5(k-h)/2}
                      \le C_k\epsilon .
$$
The last term in (5) is also $O_k(\epsilon)$ since $m+1>\epsilon^{-2}$ and $(m+1)^{h-1}\le C_k m^{2h}$. This proves the claimed estimates in this range.

When $a=5k+6$ and $n<2k\epsilon^{-5}$, delete one row of each original copy and restore by duplication as in §2. This gives $d\le N/n=\rho n^{k+1}\le (2k)^{k+1}\epsilon$. All integer scales can be computed by comparison of rational powers. This proves (1) in all cases.

## 5. A stronger repair for the identity

Here $w=+-$ and $N$ counts two-by-two identity matrices. Complementation gives the other case. The identity is symmetric in rows and columns. We now process the *rows* from top to bottom. The key estimate is on the increase in repair cost for a later row caused by committing one additional row.

### Constraints imposed by repaired rows

Write $x_t$ for original row $t$. With rows $1,\ldots,t-1$ already committed and avoiding the identity, impose
$$
 y_i\ge y_j\quad\text{if }i<j\text{ and some committed row has }10
 \text{ on }i,j. \tag{11}
$$
These are precisely the constraints on a single next row $y$. Denote the relation by $P$. If $i<j<k$ and $P$ contains $(i,j)$ and $(j,k)$ but misses $(i,k)$, the witnesses must be $101$ and $010$ on the three positions. In either order they give an identity, a contradiction. Thus $P$ is transitive. Also if $(i,k)\in P$, any intermediate $j$ satisfies $(i,j)\in P$ or $(j,k)\in P$, by the bit at $j$ in the witness.

Maintain the order $\pi$ of the columns by starting with decreasing index and stably sorting ones first with each committed row. For $i<j$, position $i$ precedes $j$ in $\pi$ exactly when $(i,j)\in P$. Indeed a $10$ occurs precisely for such a pair and no later $01$ can follow it. Consequently a threshold in $\pi$ satisfies (11) and does not enlarge $P$.

For every unprocessed row $s\ge t$ let $Y_s$ be a nearest row satisfying (11). These projections refer to $P$ at the present step. Write $I_t$ for the excess distance from $x_t$ of a best threshold in $\pi$ over the distance of $Y_t$. In the order $\pi$ let $F_t$ be the number of pairs on which both $x_t$ and $Y_t$ give $01$. Restricting to coordinates where $x_t=Y_t$, fitting a threshold there and then extending it shows
$$
 I_t^2\le 2 F_t . \tag{12}
$$
The threshold can cost at most the projection distance on the omitted positions. If we commit $Y_t$, every one of these $F_t$ pairs adds a new constraint. In fact the earlier coordinate in $\pi$ must have the larger original index, since otherwise $Y_t$ violates (11). And the corresponding constraint is absent since the larger index still comes first.

### How a projection changes future costs

Let $N_{ts}$ count the original identities on rows $t<s$. If we commit $Y_t$, then
$$
 \text{increase in the minimum distance of }x_s
 \text{ to its feasible rows}\ \le 2\sqrt{2N_{ts}} . \tag{13}
$$

To prove this, list the disagreements of $Y_t,Y_s$ in original column order, as $X$ for $10$ and $Z$ for $01$. Any positions of opposite types are incomparable under $P$, since they are oppositely ordered by the two feasible rows. Any related positions of the same type must lie in a single run of this disagreement list, by the intermediate-position property proved above.

One may therefore flip all bits of any run in $Y_s$ to those of $Y_t$ while preserving (11). More generally one may flip a union of runs. If $y_i\ge y_j$ is violated after a flip, exactly one endpoint changed. If it was $i$, its bit decreased to zero while $j$ stayed at one. The other feasible row had zero at $j$ as well as $i$, so both endpoints were disagreements of the same type. If it was $j$, its bit increased to one while $i$ stayed at zero. The other feasible row had one at $i$ as well as $j$, again giving the same type. Both cases contradict the run property. The identical argument permits flips in $Y_t$.

In a run of length $r$, let $a$ and $b$ denote the respective counts of matches of $Y_t,Y_s$ with their originals. Both are at least $r/2$ by projection optimality and the allowed flip of a whole run. Let $c$ count the positions where both match. Flipping this run in $Y_s$ increases its distance by
$$
 2b-r\le 2(a+b-r)\le 2c.
$$
Mark the simultaneous matches on the disagreement list. Each marked $X$ preceding a marked $Z$ gives an original identity. Fit a cut on the marked list to leave only $Z$ before $X$, costing at most $\sqrt{2N_{ts}}$ marked positions by §2. The cut can be taken at a run boundary of the full list since moving to the favorable end of a split run never increases this cost. Flip in $Y_s$ every $X$ run before that cut and every $Z$ run after it. The resulting disagreements have no $X$ preceding a $Z$, and hence there is no identity involving the newly committed $Y_t$. This proves (13).

### Accounting for either choice

At step $t$ we can commit a best threshold at extra cost $I_t$, leaving $P$ unchanged. Or we can commit $Y_t$, with total future cost increment bounded by
$$
 b_t=2\sqrt{2(n-t)\sum_{s>t} N_{ts}}
$$
by (13) and Cauchy–Schwarz. For any fixed $\alpha>0$, choose the smaller of the two charges
$$
 I_t,\qquad b_t-\alpha F_t .
$$
Projection distances of uncommitted rows start at zero and every increment is bounded by the corresponding $b_t$. The pairs credited through $F_t$ on projection steps are all distinct. Thus actual edits are at most the sum of chosen charges plus $\alpha n^2/2$.

For $0<\theta\le1$, by (12) the smaller charge is bounded by
$$
 \theta b_t+(1-\theta)\sqrt{2F_t}-\alpha\theta F_t
 \le \theta b_t+\frac{(1-\theta)^2}{2\alpha\theta}.
$$
Moreover $\sum_t b_t\le 2n\sqrt N$ by Cauchy–Schwarz. For $N>n$ choose $\theta=(n/N)^{1/3}$ and $\alpha=(n\theta)^{-1/2}$. The total cost is at most
$$
 2n\theta\sqrt N+n^{3/2}/\sqrt\theta
 =3n^{4/3}N^{1/6}.
$$
For $N\le n$ take projections throughout, costing at most $2n\sqrt N\le 2n^{4/3}N^{1/6}$. Division by $n^2$ gives (2).

All projections can be computed by minimum cuts. Put each coordinate on the source side for a one. For an original one add a unit-capacity edge from the source to the coordinate, and for a zero add one from the coordinate to the sink. For $(i,j)\in P$ add an edge from $j$ to $i$ of capacity $n+1$. A constant row costs at most $n$, so no minimum cut violates the constraints. Comparisons in the decision rule use algebraic numbers of bounded degree with polynomial bit size. This completes the deterministic construction.

## 6. Lower bounds by localized copies

Continue to suppose $w$ starts with $+$. Denote the run lengths by $q_1,\ldots,q_h$. Every construction below takes an additional replication factor $p\ge1$, so the dimension can be arbitrarily large with distance at least $1/(kt)$ and $1/(2kt)$ respectively.

### A crossing for every pair

First suppose $h$ is even, so $w$ ends in $-$. Split the rows into $t\ge2$ batches labeled $1,\ldots,t$ in order, each containing $b$ consecutive equal rows. Starting from the decreasing order of the **labels**, transform it to increasing order by adjacent swaps, always exchanging an inverted pair. There are $m=\binom t2$ swaps, one for each pair. The physical rows stay in their original positions. The changing order is used only to prescribe the entries.

Each swap of $j,i$ with $i<j$ supplies $kc$ consecutive columns. In each of them give all batches before the pair in the changing order bit one, and all batches after the pair bit zero. On batches $i,j$, in that order, realize the word $w$ with each letter repeated $c$ times. Then carry out the swap. Set
$$
 b=mkp,\qquad c=tp,\qquad n=tb=mkc .
$$
For rows from batches $i<j$, before their own swap the only possible sign is $-$, since batch $j$ comes first in the changing order. Even at swaps involving one of these labels, any other batch precedes both participants or follows both. After the pair's own swap the only possible sign is $+$. Since $w$ starts with $+$ and ends with $-$, each of its copies lies entirely inside its pair's swap. Within this swap the copy must use every run in order. Thus
$$
 N=m b^2\prod_{r=1}^h\binom{q_r c}{q_r},
 \qquad \rho=\Theta_k(t^{-2k}). \tag{14}
$$

Put $q=\min_i q_i$ and $u=q(c-1)+1$. Within a single swap match the two batches by within-batch row index. For each matched pair one must hit at least $u$ original disagreement positions. Indeed, after hitting fewer than $u$, every run still has at least $q_i$ untouched positions. Selecting that many per run gives an untouched copy. Matched pairs use disjoint entries and swaps occupy disjoint columns, giving a lower bound of $mbu$.

Conversely, in every swap choose a shortest run and change the ones on the crossing pair to zeros in $u$ of its columns. The run has only $q-1$ available positions left, or disappears. A surviving copy would need all $h$ runs inside this swap in order. All comparisons with other batches still obey the changing order, so no copy can cross swaps either. We obtain
$$
 D=mbu,\qquad d=\frac{q(c-1)+1}{ktc}. \tag{15}
$$
Equations (14) and (15) establish the first part of Theorem 2.

For instance at $k=2$, $d=1/(2t)$, $N=mb^2c^2$ and $\rho=1/(4mt^2)$. Thus $N n^2/D^3=2t/m$, tending to zero. This directly answers Lupini's cubic question. His stronger proposed single-flip condition asks if a bit flip can always lower the count by $\kappa(N/n)^{2/3}$ for some absolute $\kappa>0$. A single bit belongs to at most $bc$ original copies by the localization at the unique crossing. Since
$$
 \frac{bc}{(N/n)^{2/3}}=(t/m)^{2/3}(b/c)^{1/3}= (2t/m)^{1/3},
$$
even the number destroyed before accounting for new copies cannot meet this bound uniformly.

### A bound independent of parity

Use $t$ pairs of consecutive batches, each batch of size $b=kp$, and one block of $kc$ columns per pair, where $c=2p$. Thus $n=2tb=tkc$. In each block use the same repeated word as above on the active pair. Set all entries in earlier batches to zero, all entries in later batches to one. Comparisons between different pairs have only sign $-$ or ties, and two rows in the same batch always agree. Each active pair has equal bits outside its own block. The same counting, matched-pair lower bound and repair give
$$
 N=t b^2\prod_{r=1}^h\binom{q_r c}{q_r},\qquad
 \rho=\Theta_k(t^{-k-1}),\qquad D=tbu,\qquad d=u/(2ktc).
$$
In particular these lower bounds hold in the large-host formulation. This completes Theorem 2.

## 7. Identical columns

It remains to prove (3). Here $w=+^k$. If $l_{ij}$ counts columns having $10$ on rows $i<j$, then
$$
 N=\sum_{i<j}\binom{l_{ij}}k.
$$
We may suppose $N>0$. Call a column active if it occurs in a copy. There are at most $\min(n,kN)$ active columns. In each active column $j$, use $d_j$ flips to make the bits nondecreasing from top to bottom, with $d_j$ minimal. These changes remove every original copy and destroy all $10$ comparisons in the altered columns. No new copy is created. It thus suffices to bound $\sum d_j$ over active columns.

**Lemma 6.** If $d_j\ge4r$ for a positive integer $r$, column $j$ has at least $r^2/4$ occurrences of $10$ at row separations less than $2r$.

**Proof.** Partition the row order into consecutive blocks of length $r$, discarding a final shorter block. Assign each full block a majority bit with any fixed tie rule. If consecutive blocks have majority bits $1,0$, all pairs of majority entries across them qualify. Otherwise the majorities are nondecreasing, so the total minority count is at least $d_j-r$. Omit the last zero-majority block and the first one-majority block if present, leaving at least $r$ minority entries. Every such one has at least $r/2$ majority zeros in the next block. Every such zero has at least $r/2$ majority ones in the previous block. Count each pair at most twice. $\square$

For dyadic positive integers $r$ let $m_r$ count active columns with $4r\le d_j<8r$. The lemma gives at least $m_r r^2/4$ comparisons on at most $2rn$ row pairs. For every nonnegative integer $l$ we have $l\le k-1+(k!\binom l k)^{1/k}$ by expanding the binomial coefficient. Sum over these nearby pairs and apply Hölder to get
$$
 r m_r\le C_k\left(n+n^{1-1/k}N^{1/k} r^{-1/k}\right). \tag{16}
$$
The columns with $d_j<4$ and all scales below $r_0=\max(1,(N/n)^{1/(k+1)})$ cost $O(n r_0)$ altogether. Above this cutoff the second term in (16) sums geometrically to $O_k(n r_0)$. The first term contributes at most $O_k(n\log(2+n))$. To see that it also costs at most $O_k(n\log(2+N))$, use the direct bound $rm_r\le rkN$ on scales $r<n/(kN)$, summing to $O(n)$. The other scales have ratio of largest to smallest at most $kN$.

This gives the first inequality in (3) after dividing by $n^2$, since $(N/n)^{1/(k+1)}/n=\rho^{1/(k+1)}$. The logarithmic term is at most $C_k N^{1/(k+2)}/n=C_k\rho^{1/(k+2)}$, proving the second. If $d\ge\epsilon$, take $n$ large enough in terms of $k,\epsilon$ for the first logarithmic term to be at most $\epsilon/2$ including its constant. This gives $\rho\ge c_k\epsilon^{k+1}$, sharp by §6.

## 8. Sharp span and marker transfer for the identity

[Lupini's short-span theorem and weighted short-span lemma](https://doi.org/10.5281/zenodo.23618367) bound the cost of removing identities when the rows of each identity are close. We need no partition into row blocks. Instead, let each comparison between columns become mandatory at a specified time, and close the collection transitively.

**Theorem 7.** Assign nonnegative radii $a_t$ to the $n$ rows. Suppose that every identity on rows $s<t$ has $t-s\le a_s+a_t$. Put $W=\sum_t a_t$. Then
$$
 D\le 3n\sqrt W. \tag{17}
$$
If each span is at most an integer $h\ge1$, then
$$
 D/n^2\le\sqrt{(h+1)/n}. \tag{18}
$$
The square-root powers of $W/n^2$ and $h/n$ are both optimal.

**Proof.** We may assume integer radii at no extra cost. Pick a uniform real $z\in(0,1)$. Round each radius down unless its fractional part reaches $z$ when $t+\lfloor a_t\rfloor$ is even, or $1-z$ when it is odd, in which case round up. For a required pair $s<t$, rounding down at both ends can cause failure only if the sum of the two integer parts is $t-s-1$. Then the two parities are opposite and the fractional parts sum to at least one, so at least one radius rounds up. The expected total is $W$. Choose a realization with total at most $W$.

For every row $u$ in the original matrix and every $i<j$ with bits $10$ in that row, introduce an arc $i\to j$ with time $u+a_u$. Define $\tau_{ij}$ as the minimum possible latest arc time on an increasing path from $i$ to $j$, taking infinity if no such path exists. At step $t$, let $P_t$ consist of pairs with $\tau_{ij}<t$.

Place $i$ before $j$ in the order $\pi_t$ for $i<j$ precisely when $(i,j)\in P_t$. This is a total order. The relation $P_t$ is transitive. If $i<j<k$ and $(i,k)\in P_t$, take a witnessing path. Either it passes through $j$, or the row witnessing the edge crossing $j$ has a bit there that extends one of the two resulting subpaths to $j$. Hence $(i,j)$ or $(j,k)$ also belongs to $P_t$. These properties exclude both orientations of a directed three-cycle in the specified pair order, which proves transitivity of $\pi_t$.

Let $I_t$ be the number of bad pairs in row $t$ read in order $\pi_t$. On positions $i<j$, a bad pair must have $10$ and $\tau_{ij}\ge t$, or $01$ and $\tau_{ij}<t$. In the first case $\tau_{ij}\le t+a_t$ by the row's own arc. In the second case the path achieving $\tau_{ij}$ must contain an edge with $01$ in row $t$, since the bits at its ends are zero and one. The earlier row $u$ witnessing that edge gives an identity with row $t$. Therefore $u+a_u\ge t-a_t$ and hence $\tau_{ij}\ge t-a_t$. In all cases
$$
 I_t\le \#\{i<j:\tau_{ij}\in J_t\},\qquad J_t=[t-a_t,t+a_t]. \tag{19}
$$
If $a_t>0$, change this row to a threshold in $\pi_t$ with at most $\sqrt{2I_t}$ edits. If $a_t=0$, leave it alone. The result is identity-free. Indeed $10$ in an edited or threshold-fitted row $s$ implies $\tau_{ij}<s$, while $10$ in an unchanged zero-radius row implies $\tau_{ij}\le s$. In either case a later threshold-fitted row cannot have $01$, and a later zero-radius row cannot have it either by the second case of (19).

For each positive-radius row let $g_t$ be the normalized indicator vector, on column pairs, of the set counted in (19), using zero for an empty set. Then
$$
 \sum_{t:a_t>0}\sqrt{2I_t}
 \le \sqrt{2\binom n2}\left\|\sum_{t:a_t>0} g_t\right\|_2 .
$$
A nonzero inner product between two different vectors requires that their intervals intersect. Charge the pair to a center with the larger radius, breaking ties arbitrarily. At distance at most $2a_t$ there are at most $4a_t$ other integer centers. Each diagonal term is at most one, hence at most the positive integer $a_t$. Counting both orders of each off-diagonal term gives squared norm at most $W+8W$. This proves (17).

For (18), simply assign the real radius $h/2$ everywhere without rounding, and fit thresholds to all rows. Each time $\tau_{ij}$ belongs to at most $h+1$ intervals. Summing (19) and applying Cauchy–Schwarz gives $D\le\sqrt{2n(h+1)\binom n2}$. $\square$

### The triangular-marker reduction

Let $T_{ij}=\mathbf1_{j\le i}$. Write $E$ for the edit distance of $[T\mid M]$ to avoiding *both* alternating triples $+-+$ and $-+-$. Normalize by $\eta=E/n^2$ as in Lupini's *Marker transfer* lemma. The resulting bound improves the power $1/3$ there.
$$
 d\le 3\sqrt{\eta}. \tag{20}
$$
Indeed write $[T'\mid B]$ for an optimal repair. Let $a_t$ count changes on row $t$ in the marker part, with total $W$. Any identity on rows $s<t$ in $B$ has $t-s\le a_s+a_t$, since otherwise at least one earlier marker $-$ survives to give $-+-$. Thus
$$
 D\le E-W+3n\sqrt W\le3n\sqrt E .
$$
The last inequality uses $W\le E\le n^2$, since making the original part all zeros suffices.

All three square-root powers are sharp. Transpose the crossing construction in §6 at $k=2$. Each event now consists of $2c$ consecutive rows. An identity requires two rows of a single event, so (18) applies with $h=2c-1$. Here $h/n\le1/m$, $d=1/(2t)$ and $m=\binom t2$. The uniform choice of radius $c$ gives $W/n^2=1/(2m)$. These disprove any larger power in (17) or (18).

For (20), round the row lengths of $T$ strictly down to multiples of $2c$, using the *same* length on the whole of each event, namely the number of rows in preceding events. This costs at most $2cn$ flips. Within one event the markers no longer differ. In the original part the only possible disagreements are a block of $+$ followed by a block of $-$. In different events the original part can have only $-$ before $+$, meaning that all minus signs precede all plus signs. Indeed the two row supports are prefixes of the changing batch order just before or just after their respective swaps. If a batch belongs to the first prefix alone, and another belongs to the second alone, then their relative order has switched between the two times. The first batch must have the larger label, by the chosen direction of swaps. Marker disagreements between different events can only be $-$. This leaves no alternating triple, so $\eta\le2c/n=1/m$ and again $d=1/(2t)$.

## 9. Reproduction and limits

Run `python3 check.py`, `python3 pivots.py` and `python3 span.py` from this directory with Python 3.10 or later. All use the standard library.

* The first program constructs both lower-bound families and counts every ordered copy by a subsequence recurrence on each pair of batch types. A separate shortest-path calculation checks the required number of hits within a swap. The exception from repeated letters matters. With $w=++--$ and $c=2$, removing only two of the four $+$ positions still leaves six copies on this pair. Three hits are necessary and sufficient. The program also checks the simultaneous repair across all pairs, the rounded markers, the variable-block lifting estimate, the nearby comparisons of §7 and the sampled repair with arbitrary marked entries.
* The second computes (12) and (13) from exact minimum distances for all six-column orders, including tied nearest choices. It runs the decision rule on every four-by-four host and compares the result with a shortest-path calculation on the entire hypercube of matrices. The finite implementation compares the decision charges in floating point and checks the resulting cost against (2) in integer arithmetic.
* The third reconstructs each earliest path time by repeated minimization of the maximum of two edge times. It tests permutation consistency, both cases of (19), restoration at zero radius, and the resulting repairs under the two span bounds. It also checks the common rounding of fractional radii.

The Lean file proves the alternating-change criterion and (4) from recursive subsequence counts, preservation of freeness under silent insertions on a pair, and the two run-length inequalities in the lower bound. The global repairs, constructions, estimates and optimality arguments remain mathematical proofs. The computational checks concern finite instances.

The principal unresolved numerical issue even within this class is the correct unrestricted exponent for the identity. In particular (17) uses actual control on the spans of copies, which does not follow just from knowing how many there are.
