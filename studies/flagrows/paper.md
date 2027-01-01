## Abstract

We prove a deterministic time bound of **$O(n^{2.8490655})$** for directed all-pairs shortest paths with polynomially bounded integer edge weights and no negative cycles. In the modular listing method of Liu and Bebel, a matrix product handles many requests in a common row. Extra labels that separate those requests reduce the number of errors but can be expensive to multiply. We put the extra labels in the private output of a sparse tensor. A signed sum over nested subspaces, adapted from work on integer 3SUM, then suppresses errors for the very same price bound. This changes the top level of the algorithm. We use Bebel's child list solvers as an input. The saving in the exponent relative to the preceding $2.8508883801$ claim is $0.0018228801$. This is a written mathematical proof. We give exact arithmetic checks of the new exponent and make no practical crossover claim.

## 1. Statement and inputs

**Theorem 1.** Fix a nonnegative integer $\kappa$. For every directed graph on $n$ vertices with integer weights of absolute value at most $n^\kappa$ and no negative-weight closed walk, all reachabilities and distances can be computed deterministically in time
$$
 O(n^E),\qquad E=\frac{28490655}{10000000}=2.8490655.
 \tag{1}
$$
The same exponent holds for integer min-plus multiplication with witnesses.

For APSP we mean the precise signed RAM problem of [BOS]. Cell zero holds $n$, followed by the edge-presence matrix and weight matrix in row order, zero weight for missing edges. Write a $0/1$ flag and distance per ordered pair immediately after the input, in row order. The distance field can be zero if unreachable. Empty walks are permitted, as are walks with repetitions. The program accepts after producing the output. For each $\kappa$ one program and one time bound work for every signed word width $W\ge b(\lfloor\log_2 n\rfloor+1)$ for a sufficiently large fixed $b$. The machine has the constant one, addition, subtraction, multiplication, indirect memory operations and branch on negative, with fixed-width wraparound. No step needs the actual width.

All rates use base-two logarithms. Rate $a$ in base $n$ permits $O_\epsilon(n^{a+\epsilon})$ for every fixed $\epsilon>0$, including for running times where the program can depend on $\epsilon$. We give a strict margin in (1), so the final program uses a single fixed choice. Unless otherwise stated, alphabet rates mean logarithmic sizes up to arbitrarily small rounding errors. Large constant block lengths below are chosen in order, independently of the subsequent input size.

We submitted [the paper and its checks](https://github.com/phyous/apsp-signed-flags/tree/bd7e493763f6a72864758dceb221b8c962022c5d) to [Big O Speedrun in issue 48](https://github.com/bigospeedrun/site/issues/48) on 1 January 2027. This is a written claim. The earlier Lean submission covers the exponent $2.8508883801$. For the new exponent Lean checks only the row injection, cancellation and displacement lemmas.

### Prior work and division of the proof

Alman and Vassilevska Williams [AV] proved truly subcubic integer APSP. Liu [L] gives $2.8543$ by sparse modular listing. Bebel [B] proves $2.8532083800000000001$ using shared rows, and the preceding shared-row improvement [S] claims $2.8508883801$. We rely on the **child** theorem in the latter code, which carries over Bebel's six families with previously certified tensor bounds. We state the exact input needed in §2. No claim of formal verification extends from that code to our new algorithm.

Our starting points are the fixed and omitted address sections, orbit estimates and sparse product of [L, Appendix A], the private-output price argument of [S, §§2–4], and the local flags, displacement inequality and rank implementation in Vassilevska Williams [V, Appendix A]. The new step is to use the **whole local translation group** on each omitted block and append a flag value to its orbit name. We show that this does not raise the degree paid in the sparse product. We need flags on displacements including all tags and translations, since a collision in just one kind of label need not mix the others. The resulting signed product is corrected once, after its terms are summed. The cost analysis uses a separate charge for each of three types of foreign displacement, mixtures of affine mask orbits and a third cut of the child dimensions. It uses a non-isosceles version of the radial calculation. In particular, applying the old root schedule to a cheaper tensor is insufficient for (1).

## 2. The two listing interfaces

### 2.1. Outer reduction

At the root we have three $n\times n$ tables $X_{ik},Y_{kj},Z_{ij}$ modulo a power of two $q=\Theta(n^p)$, with Boolean masks on the first two tables and a set of requested entries of the third. We list all enabled $k$ at each request with
$$
 X_{ik}+Y_{kj}=Z_{ij}\pmod q.
 \tag{2}
$$
There are at most $\widetilde O(n^{1-p})$ such names per request. Here and below a tilde permits logarithmic factors. Use $p=.33109801953$.

We use [L, Lemmas 2.1, 2.3 and 4.1 and Proposition 4.2]. To specify their use at this value of $p$, we give the reduction. To multiply two integer matrices in min-plus arithmetic, first transform their entries to $nA_{ik}+k$ and $nB_{kj}$, with $0\le k<n$. Subtract the respective table minima, then pad the nonnegative entries to the same bit length. At each bit step let $U,V$ be the current prefixes and $C$ their min-plus product, initially zero. For new bits $a,b$ the next product is
$$
 C'_{ij}=2C_{ij}+\min_{k:\ U_{ik}+V_{kj}=C_{ij}}(a_{ik}+b_{kj}).
$$
A larger old sum can tie but cannot lower this expression. All indices are considered afresh at the next step.

Use [L, Lemma 4.1] with two stages on the equality of prefixes. It gives polylogarithmically many classes of requested outputs with short tests preserving all solutions and admitting at most $\widetilde O(n^{1-p})$ spurious names per entry. The coordinate orders are $2^{\lceil u\log n\rceil}$ for $u=2p/3,p/3$. For each of constantly many offsets and lifts, take mixed radices twice those orders. No digit sum carries, giving (2) at the asserted order. Passing names have unique offsets and lifts for a given test. Count every pass separately by new bit pair using complete cyclic products. To remove only the spurious passes, expand the violation of the original equality into a union of $O(\log n)$ local patterns. At position $h$ the incoming carry must equal the exclusive-or of the three bits, the initial and final carries must be zero, and the two bits plus incoming carry must equal the target bit plus twice the next carry. Each violation specifies a constant number of patterns on one or two positions. Each pattern factors into the three masks. The resulting lists obey the promised cap. Sort and deduplicate their union, then decrement the corresponding bit-pair counts. Thus the least surviving sum is known. Restore the shifts after the last step and use Euclidean division by $n$ for the product and witness.

The costs outside listing have rates at most
$$
 \max\{3-p,\ 9/4+4p/3,\ 9/4+p\}.
$$
In particular we keep the filter cost explicitly because the comparison with $3-p$ in [L] depends on $p$. The two stages of Lemma 4.1 use no such comparison internally.

For each listing use the deterministic bucket families of [L, Lemma 2.3] at the support cap. There are arbitrarily small rate many batches, each with buckets of rate $1-p$ in number and $p$ in width. Batches are common to all requested entries. A name has at most one location in a batch. Pad with dummy slots. A **point** is a pair (target row $i$, source bucket $P$). For each point and each requested $j$ we compute the three sums over the bucket with marks $1,k+1,(k+1)^2$. With sums $m_0,m_1,m_2$, a singleton is recognized by $m_0>0$ and $m_0m_2=m_1^2$, by the sum-of-squares identity. Recover it and remove it from its other buckets. The strict expansion in the lemma guarantees a singleton in every remaining nonempty support. Decoding has rate $3-p$ overall.


### 2.2. The child theorem used here

Set
$$
 \nu=.00528,\qquad J=.002995/.997005,\qquad H=3+J-\nu.
$$
We use the following existing result. Here $N$ is a sufficiently large power of two, $e$ is a nonnegative integer, and $x=e/\log_2 N\le .316$. In the table take the first row whose stop is at least $x$. Interpolate $w(x)$ and $d(x)$ **between its anchors** $l,r$.

| stop | $l$ | $r$ | $w_l$ | $w_r$ | $d_l$ | $d_r$ |
|---:|---:|---:|---:|---:|---:|---:|
| .03105 | 0 | .03105 | .320215 | .317146 | .1456120170241 | .1598006063248 |
| .04455 | .03105 | .04455 | .315528 | .315728 | .1598011177102 | .1659700730872 |
| .094575 | .04455 | .094575 | .3094 | .3165 | .1659722760627 | .1888944859551 |
| .204899697 | .094575 | .205446 | .305875 | .29797 | .1888324928119 | .2394925821092 |
| .285937 | .204878 | .285937 | .32082 | .32082 | .2392281765401 | .2944600256525 |
| .316 | .285937 | .316 | .32082 | .32082 | .2944602303584 | .3164177172389 |

Write $[a]_N=2^{\lfloor a\log_2 N\rfloor}$. The input is an array $T(h,j)$ with a mask, sets $D(v,h),L(v,j)$, all residues in the cyclic group of order $[w(x)]_N$. The three index ranges $(v,h,j)$ have sizes at most
$$
 4[1-x]_N,\quad 4[1-\nu-x]_N,\quad 4[1+J]_N .
$$
For each $v$ the two set sizes summed over their second indices are at most $4[1-\nu]_N$ and $4[1+J]_N$, respectively. Enumerate all distinct $(v,h,d,j,l)$ with $d\in D(v,h)$, $l\in L(v,j)$, $T(h,j)$ enabled and $d+l=T(h,j)$. If there are $I$ outputs, the time, up to arbitrarily small rate losses, is
$$
 N^{H-x-d(x)}+I N^{w(x)-d(x)}. \tag{3}
$$

This is the specialization of [S, module M379, theorem sr2_childListRate] obtained with the same instance RowsPrice.geometry as in [S, Submission.lean]. The contract SrChildListRate2 and interpolation are in M119, with SrListInst and srListSolsMasked in M70–71. The constants, anchors and stops are [M39, lines 4019–4130](https://github.com/phyous/apsp-28508883801-lean/blob/9f4eeb0772dae14d3840a7ec983886d1714d89a6/Submission/M39.lean#L4019-L4130). M110 defines srExpSizeExact and M116 defines srExchRate. In M119 the order may be up to $16[w(x)]_N$, and the charged reduced count here has reduction parameter equal to the order's bit length, hence is exactly $I$. The input uses flattened tables and offset arrays for the lists. The contract permits polynomial reserved address space, including room for all possible output records. It does not charge an initialization scan of unused space. The four low and two high families in that theorem already include the cost of solving their own recursive subproblems. We do not use the top-level runtime of either [B] or [S] as a child bound.

## 3. Addresses and orbits

Here are the root parameters. All terminating decimals in parameter definitions are exact.
$$
\begin{aligned}
 p&=.33109801953,& K&=.18016348038,&
 y&=.00304768512,& t&=.01003268562,\\
 f&=.01454924915,& \rho&=.23,&
 Z&=K-y-t-f,& D&=\rho-Z,\\
 c&=.98996731436,& K_*&=K+D=y+t+f+\rho .
\end{aligned}
\tag{4}
$$
We use $D$ as the flag budget, distinct from the child demand set $D(v,h)$. Each source bucket has a tag $a$ of rate $y$, each target row a tag $b$ of rate $t$. Each tag is a vector over $\mathbb F_{13}$. The other bits form the physical word. The slots within a bucket are separate. In addition to unchanged bits there will be a fixed section $F$ and an omitted section $O$ as in [L, §A.1]. Their names specify which orbit is recorded in a bin.

Each section consists of sites of 13 bits. In the canonical string at a site the one-bits of its mask, least significant bit first, designate source positions. The rest are target positions. In the table the mass of a type means sites per $\log_2 n$.

| Section | Mask | Source bits | Mass |
|---|---:|---:|---:|
| $F$ | 735 | 8 | .00130274286 |
| $F$ | 1535 | 10 | .00522878922 |
| $F$ | 4095 | 12 | .00742299465 |
| $O$ | 83 | 4 | .05763843533 |
| $O$ | 107 | 5 | .00714674933 |
| $O$ | 151 | 5 | .04400605352 |
| $O$ | 427 | 6 | .00462512811 |

Write $F_s,F_t,O_s,O_t$ for the mass-weighted sums of source and target lengths. We use
$$
 F_s+O_s<1-p-y,\qquad F_t+O_t<1-t.
$$
Use $s=\lfloor(\log_2 n)/m\rfloor$ identical blocks of large constant width parameter $m$. In each block take $\lfloor m\,\mathrm{mass}\rfloor$ sites of a given type. A vector of rate $u$ has $\lfloor mu/\log_2 13\rfloor$ field coordinates per block. All vector lengths can be obtained by exact comparisons of integer powers. Choose the remaining invariant bit lengths to cover all buckets and rows and pad unused words. Thus the product of tag and bit alphabets suffices even with logarithmic factors in the bucket count. Bits, field lengths and padding in these formulas may incur rates $O(1/m)+o_n(1)$.

A frame permutes the prescribed types among sites within each block, then orients each site's mask by an affine permutation $z\mapsto az+b$ of $\mathbb F_{13}$, with $a\ne 0$. Source bits enter its designated positions in increasing order, and target bits enter the complement in increasing order. Equivalently, for a canonical string the frame maps its bits to the two physical strings by a permutation. A site translation is a cyclic permutation on its canonical positions indexed by $\mathbb F_{13}$. Frames and translations will be chosen deterministically by §6.

### 3.1. Fixed section

Use one frame per full $a$. Take an action $T(x)$ on the fixed section by applying a linear form in the full rate-$f$ vector $x$ at each site as translation. Retain words on which this action is free, meaning only $x=0$ fixes the word. Undoing the frame, each such string has a canonical orbit representative $u$ and a unique $x$ such that the string equals $T(x)u$. Use the lexicographically first representative. Thus $(u,a,x)$ specify the physical fixed word.

### 3.2. Omitted section

Take invertible linear maps $U,J_0,V$ on the full spaces of $a,x,b$ respectively and a linear map $H_0$ from the space of $a$ to that of $x$. Define
$$
 A=Ua,\qquad X'=J_0 x+H_0a,\qquad B=Vb.
$$
In each omitted block $j$ use a frame indexed by $A_j,B_j$. Use site translations $S_j(X'_j,k_j)$ given by linear forms in **both** arguments. The local vector $k_j$ has rate $\rho$ in the block. Take free words for the action $S_j(0,k_j)$. Let $r_j$ range over the canonical representatives of these local orbits. The canonical omitted string before applying the frame is
$$
 S_j(X'_j,k_j)r_j .
$$
For fixed projected arguments $A_j,B_j,X'_j$, every usable physical string has exactly one pair $(r_j,k_j)$. First undo the frame and the translation due to $X'_j$, then use freeness. Conversely every such pair works. The $X'_j$ translations preserve the free set since translations commute.

The bin consists of the invariant source bits and $u$. The row in a bin consists of the invariant target bits and all $r_j$. Each usable point in that bin and row is specified by $(a,x,b,k)$, with $k=(k_1,\dots,k_s)$. Before padding, the lengths of the free actions bound the number of fixed representatives by rate $F_s+F_t-f$ and the number of omitted representatives in a block by $2^{m(O_s+O_t-\rho)+O(1)}$. Hence the bin rate is at most
$$
 B_0=1-p-y-f+F_t-O_s. \tag{5}
$$

### 3.3. Cover and displacements

At least half of the fixed strings and at least half of each local omitted block are usable by the construction in §6. This remains true for every frame. Apply a common bitwise exclusive-or on the physical words at the outside of the entire encoding. For every original point a uniform such shift makes it usable with probability at least $2^{-s-1}$. Choose a cover greedily with $O(2^{s+1}\log n)$ shifts, counting newly covered points for every shift by binary convolution at each step. Work separately per tag pair and add the tables. The Walsh transform, implemented by sums and differences with exact final division, takes rate $2-p$ overall up to $O(1/m)$ and arbitrarily small losses. A receiver uses only its first covering shift. In that run **all** usable donors are installed, including donors owned by other shifts.

In one run an ordered donor and receiver sharing a bin and row determine the tuple
$$
 (a_D,a_R,b_D,b_R,\Delta x,\Delta k), \tag{6}
$$
where differences are receiver minus donor. The rate of the tuple universe is $K_*+y+t$. A tuple defines one permutation of the untagged bits, conjugated by the run's shift. In each section undo the donor frame, translate by the difference and apply the receiver frame. In the omitted part the difference in the first translation input is $J_0\Delta x+H_0\Delta a$. Hence the permutation requires neither absolute transporter. Fix the tag values at the two ends. Allow only valid donors and owned receivers, dropping dummy words. These are partial bijections. The identity tuple for each common pair of tags has both differences zero and is precisely the self term. All other edges move to different points by the uniqueness of the labels. Every pair in a bin and row has just one description (6).


## 4. Signed refinement of rows

In every block append coset labels of the vector
$$
 h_j=(A_j,X'_j,B_j,k_j).
$$
Its field dimension $h$ is $mK_*/\log_2 13+O(1)$. Over all blocks this is a bijective linear reparametrization of $(a,x,b,k)$. Its differences are fixed by (6). Choose a large fixed resolution $L$, then $m$ large relative to $L$. Use nested subspaces $V_{j,i}$, $0\le i\le L$, of codimension $\lfloor ih/L\rfloor$ in block $j$, from the whole space down to zero. These are samples from a complete flag. Write $P_{j,i}$ for the indicator that the donor and receiver have the same coset at depth $i$, and take $P_{j,-1}=0$.

In the product, a requested pair of points is to receive coefficient
$$
 C(\Delta h)=
 \sum_{\substack{0\le i_j\le L\\ \sum i_j\le T}}
 \prod_j (P_{j,i_j}-P_{j,i_j-1}),
 \qquad T=\left\lfloor\frac{sLD}{K_*}\right\rfloor.
 \tag{7}
$$
This use of signed differences follows [V, (A.3)]. Expand before doing arithmetic. Each of at most $(2L+1)^s$ terms is one ordinary product with a sign and with one coset appended in each block. If the total appended width is measured in bits per $\log_2 n$, it is at most $D+O(1/m)+o_n(1)$. Every self term has coefficient one.

**Lemma 2.** For independent uniform flags and a given nonidentity tuple, the probability that (7) is nonzero is bounded by
$$
 n^{-D+K_*/L+O(\log(L+1)/m)+o_n(1)} . \tag{8}
$$
This holds even for differences supported on very few blocks.

Indeed in a block with nonzero difference let $b_j$ be the first level excluding it. The generating polynomial of differences in (7) is $1-z^{b_j}$ there, and 1 on zero blocks. Thus (7) is the cumulative sum through degree $T$ of the product. Since some difference is nonzero, survival requires $\sum b_j>T$, summing only on nonzero blocks. A given nonzero difference lies at level $b_j-1$ with probability
$$
 \frac{13^{h-\lfloor (b_j-1)h/L\rfloor}-1}{13^h-1}
 \le 13^{-\lfloor (b_j-1)h/L\rfloor}.
$$
Multiply the bounds and sum over at most $L^s$ possibilities to obtain (8). In particular we can test the signed coefficient once per tuple. We call foreign tuples with nonzero coefficient live. We will correct only live tuples.

### 4.1. Arithmetic in one run

Give each point a phase $\lambda$ modulo $q$, common to **all** products of (7). For each bucket slot $k$ of donor $(i_D,P_D)$ install a monomial at $X_{i_D k}+\lambda_D$ on the left, with its marks, if the entry is enabled. On the right install the monomial at $Y_{kj}$ when enabled. The receiving point $(i_R,P_R)$ reads its row at exponent $Z_{i_R j}+\lambda_R$ for a requested $j$. Arithmetic is cyclic of order $q$. Add all signed results for that receiver using the same ownership and validity masks. Its own terms give exactly (2). A foreign contribution to be subtracted has coefficient (7), times the marks of the donor name, and satisfies
$$
 Y_{kj}-Z_{i_R j}=-X_{i_D k}+\lambda_R-\lambda_D\pmod q.
 \tag{9}
$$
We give the simultaneous phase construction and the listing of these contributions in §7. One must multiply by the actual signed coefficient, which can be negative or larger than one in magnitude. It is bounded by $(2L+1)^s$ and is computable by integer convolution of the block polynomials. All marks returned to the bucket decoder are the ordinary nonnegative ones **after** subtraction.

## 5. Price of the products

### 5.1. Why the flag suffix is cheap

Fix an ordinary term of (7), a bin, and an omitted block. A local row name is its $r_j$ together with the flag coset. At appended width $d_j$ bits divided by $m$, its length is at most
$$
 m(O_s+O_t-\rho+d_j)+O(1).
$$
Fix $g_j=(A_j,X'_j)$ and an actual local omitted source string $P_0$. The number of local row names compatible with this pair is at most $2^{m(O_t+t)+O(1)}$, **independently of $d_j$**. To see this, choose one witnessing $(B_j,k_j)$ per such row. Equal $B_j$ and equal actual omitted word imply equal $r_j,k_j$ by §3.2. All four flag inputs thus agree, so the row names agree. There are at most the stated number of choices of $B_j$ and omitted target bits. This injection uses the entire free local orbit. An arbitrary appended name without uniqueness of $k_j$ would not give this argument.

Pad and permute the row names into a prefix $\alpha$ of length $m(O_t+t)+O(1)$ rounded up to accommodate the degree bound, and suffix $\beta$ of length $m(O_s-\rho-t+d_j)+O(1)$. The latter is positive even at zero depth. As in [L, §A.1.2], permute so that each $(g_j,P_0,\alpha)$ has at most $m$ neighboring suffixes. For a uniform permutation the probability of at least $m$ neighbors for any fixed test is at most $1/m!$ by the factorial moment bound for sampling without replacement. There are $2^{O(m)}$ tests. Exhaustive search is possible for fixed $m$. Split the operator by the ordinal of the neighbor, **before** grouping tensor powers. There are at most $m^s$ ordinal vectors, costing rate $O(\log m/m)$. An ordinal fixes a local zero-one coefficient table testing that $\beta$ is the indicated neighbor.

In detail, write $A,B,C$ for the left input, right input and output legs. For one ordinal vector, use these independent labels, where $U$ means the auxiliary site evaluating the coefficient table.

| Sites | Label | Rate |
|---|---|---:|
| $BC$ | column $j$ of the product | $1$ |
| $AB$ | slot | $p$ |
| $AC$ | invariant target | $1-t-F_t-O_t$ |
| $ACU$ | all prefixes | $O_t+t$ |
| $ABU$ | all $g_j$ and omitted source bits | $O_s+y+f$ |
| $CU$ | all suffixes, padded | $O_s-Z-t$ |

The suffix bound follows from $\sum_j m d_j\le (D+O(1/m)+o_n(1))\log n$. Extra positions may be fixed to zero. For a fixed bin the middle data $AB,ABU$ determine the numerical name $k$. Indeed $(A_j,X'_j)_j$ determine the full $a,x$ by invertibility, the bin supplies the fixed representative and invariant source, and the omitted source bits are explicit. Thus the right input needs no row index. On the left, sum the donor contributions having the indicated prefix, middle data and invariant target, with that ordinal. The table reconstructs their unique suffix. On the output the column and full row are available for the read. Every donor is installed once across ordinals for its product, even if many terms have the same numerical name. Arbitrary gates on individual left entries before summation do not change the incidence table.

In the notation of [S, §2], the rates of the six labels are
$$
 1,\quad w-m_0,\quad \ell-r,\quad r-d_0,\quad m_0,\quad d_0
$$
where
$$
\begin{aligned}
 \ell&=1-t+O_s-F_t-Z,& r&=O_t+O_s-Z,\\
 w&=p+O_s+y+f,& m_0&=O_s+y+f,& d_0&=O_s-Z-t .
\end{aligned} \tag{10}
$$
Here $m_0,d_0$ are axes of the tensor. We reserve $m$ for block size. The difference from recording a global orbit ordinal as independent $AC$ bits is that the added labels remain on $CU$ and do not enter the prefix. The charge below includes them.

### 5.2. Geometry

We give the rank calculation for clarity. Use the characteristic-zero algebraic closure and the spectral space results in [V, §A.8.1] and [ACMV], with base-two logarithms. For a nonzero tensor, bounding all logarithmic spectral values bounds its log asymptotic rank. At each spectral point, terminal sites $A,B,C$ lie in a complete CAT(0) space with diagonal rate one. A bit on two sites costs their distance, one on three sites costs at most half their perimeter. For our estimate it suffices to insert an auxiliary site in the closed convex hull of the three terminals and contract it by a linear functional. The original value of the resulting tensor is preserved when one adds that trivial factor. Apply this to the six independent labels and the functional with entries given by the product of the local tables. Write $s_A=d(B,C)$ and use cyclic notation. Put
$$
 R(a,b,c')=\min_Q\{a\,d(Q,A)+b\,d(Q,B)+c'\,d(Q,C)\}.
$$
The minimum can be taken in the closed convex hull. Per unit logarithmic scale, the cost is at most
$$
 s_A+(\ell-c')s_B+(w-b)s_C+ R(a,b,c'),\qquad
 (a,b,c')=((m_0+r-d_0)/2,\ m_0/2,\ (r+d_0)/2).
 \tag{11}
$$
Indeed the common $ACU$ and $ABU$ bits supply the two half-perimeters, and $CU$ supplies $d_0 d(Q,C)$.

For these data choose plane vectors $V=(a,0),W=(u,v)$ of lengths $a,c'$ at distance $b$, with $u=(a^2+(c')^2-b^2)/(2a)$, $v>0$. By [V, Lemma A.8.1], permuting the terminals, for every $Q'$ in the plane
$$
 R(a,b,c')\le \|Q'\|s_B+R(\|V-Q'\|,b,\|W-Q'\|).
$$
Move amounts $\alpha,\beta$ from edges $BC,AB$ respectively through the radial center, as in [S, §3.2]. This uses the triangle inequality at any center, followed by minimizing the enlarged radial objective. The new edge and radial coefficients are
$$
 \begin{aligned}
 h&=(1-\alpha,\ \ell-c'+\|Q'\|,\ w-b-\beta),\\
 z&=(\|V-Q'\|+\beta,\ b+\alpha+\beta,\ \|W-Q'\|+\alpha).
 \end{aligned} \tag{12}
$$
For $x_1\le x_2\le x_3$ the sorted positive entries of $h$, the rectangular inequality [V, (A.18)] gives
$$
 h\cdot s\le M(h)=x_2+x_3+
 \frac{[x_1(x_2+x_3)-x_2x_3]_+^2}{4x_1x_2x_3}.
$$
All these bounds are valid with coefficients rounded upwards before applying the geometric inequalities.


For the positive sides $z_i$ of an acute triangle use
$$
 R(z)\le U(z)=\frac{2 z_1 z_2 z_3}
 {\sqrt{P(P-2 z_1)(P-2 z_2)(P-2 z_3)}},\qquad P=z_1+z_2+z_3 .
 \tag{13}
$$
Here are details deriving (13) from stationary comparison. At a minimizing point let $r_i$ be the three distances and choose planar unit vectors $e_i$ with $\sum z_i e_i=0$. The sum of the three sides of the planar triangle with vertices $r_i e_i$ is at most two. Indeed the minimizing point is in the hull, so inserting it preserves the diagonal rate one. Apply the tangent comparison [ACMV, Theorem 2.2] as in [V, §A.8.4, (A.20)] at lengths $r_i$. Its stationarity hypothesis follows from first variation of the minimum in every direction. If one distance is zero, say $r_i$, first variation instead bounds the norm of the other two weighted directions in their Euclidean sector by $z_i$ (also true for opposite rays). Their cosine is then at most $e_j\cdot e_k$. The tangent three-point rate at the root and two tips is half their perimeter by [ACMV, Lemma 4.1], giving the same conclusion. With at most one positive radius the two-point formula suffices.

Let $\theta_i$ be the angle opposite $z_i$ in the triangle of weights. The angle between $e_i$ and $-e_j$ for distinct indices is $\theta_k$. Project $r_i e_i-r_j e_j$ on the unit vector making angles $\pi/2-\theta_i,\pi/2-\theta_j$ with those two directions inside their sector. The length is at least $r_i\sin\theta_i+r_j\sin\theta_j$. Summing proves $\sum r_i\sin\theta_i\le1$. Now $z_i/\sin\theta_i$ equals (13) by the sine law and Heron's formula. This proves the estimate without equal side constraints.

Take
$$
 Q'=(.37934530268,.09812031235),\qquad
 \alpha=.08456564720,\qquad\beta=.04035975454.
$$
Section 8 checks all positivity and shape conditions and
$$
 B_0+p+M(h)+U(z) < 2.849065462 . \tag{14}
$$

### 5.3. From asymptotic rank to arithmetic

The use of (14) is uniform in the coefficient table. It requires a step from asymptotic to ordinary rank. Here is our version of the grouping in [V, §A.15.1]. At fixed $m,L$ there is a finite alphabet of possible local tables, including the fixed ordinal and flag depth in a term. Each ordinary operator is a product of those tensors with independent extra identity labels. The local coordinates $g_j$ can be used as independent slots because the full middle map is invertible. Distribute the column, slot and invariant-target bits across the local tensors, padding with $O(1)$ extra bits per block and $O(m+\log\log n)$ total additional bits if necessary. Such bits can also be handled as separate identity labels. At fixed alphabet size $T_0$, choose a large fixed $b_0$. If the multiplicities are $s_i$, form a superblock with $\lfloor b_0s_i/s\rfloor$ copies of type $i$. Take $\lfloor s/b_0\rfloor$ repeats. The remaining at most $T_0 s/b_0+b_0$ blocks are handled by ordinary expansion with arbitrarily small total rate. Use raw local labels without padding the suffix to the same length at each block. The superblock has each label width at most its allowed average times $b_0m$, up to the stated rounding losses, since the counts were rounded down and all widths are nonnegative. Thus (11)–(14), with arbitrarily small losses, apply to each such superblock. In particular large suffixes in some blocks are paid by their **total** length. If necessary pad the six labels independently to these bounds. Arbitrarily small increases in the widths cost arbitrarily little, since all site distances inside the hull are at most one.

Only finitely many superblocks are possible. For each nonzero one choose a fixed tensor power with an ordinary rank decomposition attaining its asymptotic bound up to arbitrarily small rate loss. Leftover copies number at most a constant. The factors of a fixed decomposition lie in one finite extension of the rationals. Fix a basis and clear denominators in all constant data. Evaluate the input linear maps one tensor factor at a time, multiply the corresponding entries, then apply the output maps in the same way. With the larger of the rank and largest leg size as intermediate bound, a sequence of $j$ repeated powers costs a fixed multiple of $j$ times this bound to the $j$th power. The three leg rates $\ell+w-d_0,1+w,1+\ell$ are all below the rank budget. Each local transform has bounded arity and fixed coefficients, and there are $O(\log n)$ stages. Hence the accumulated scaling, structure constants and integer data have polynomial magnitude. After removing the known scale the outputs are the requested integers. This is an existence proof of a fixed program. Finite decompositions need not be found during a run.

Use the same maps over the cyclic coefficient algebra. Each scalar multiplication costs $O_\epsilon(q^{1+\epsilon})$ arithmetic operations by polynomial multiplication and folding. For example split into a large fixed number $a_0$ of blocks, interpolate from $2a_0-1$ evaluations at fixed integers, and recurse. The depth is logarithmic and clearing the fixed interpolation denominators at each level leaves polynomial magnitudes. Summing over bins, shifts, signed terms and ordinals therefore costs at most (14), up to losses made arbitrarily small. Installing input gates and visiting every coordinate of the outputs has already been allowed in the leg sizes. Separately one can walk all actual point-slot pairs in rate two and all point-column pairs in rate $3-p$.

## 6. Counting the live permutations

Call the exchange $e$ of a tuple the number of source positions sent to target positions in its untagged bit permutation. The same number move the other way. Translations of bit **values** by exclusive-or do not affect it. For a class $\mathcal C$ of foreign tuples at power $u$ we will bound
$$
 \sum_{\tau\in\mathcal C\text{ live}} 2^{-u e(\tau)} .
$$

### 6.1. Frame estimates

For either site family let $I_i$ be its subsets of $\mathbb F_{13}$ with masses $m_i$, and $M_0=\sum m_i$. Use the following two scores at power $u$.
$$
\begin{aligned}
 \theta_{ii}^{\rm cyc}&=\frac1{13}\sum_{v\in\mathbb F_{13}}2^{-u |(I_i+v)\setminus I_i|},\\
 \theta_{ij}&=\frac1{156}\sum_{\alpha\ne0,\ \beta\in\mathbb F_{13}}
 2^{-u|(\alpha I_j+\beta)\setminus I_i|},\\
 J_{\rm site}&=-\sum_i m_i\log_2\theta_{ii}^{\rm cyc},\\
 S_{\rm site}&=-\sum_i m_i\log_2
 \frac{\sum_j m_j Y_j \theta_{ij}}{Y_i M_0}.
\end{aligned} \tag{15}
$$
Here $Y_i>0$ are tilts. Use subscripts $F,O$ for these scores.

Choose the site translations by independent uniform linear forms. For each full fixed-section label and each local omitted-frame key, order the mask multiset uniformly and use independent uniform affine orientations at the sites. Make these choices independently across blocks, also for any one fixed-section label, and independently across keys. In a common frame with independent uniform site shifts the expected exchange factor is the product of the cyclic means, since conjugation by an affine map preserves uniform translations. In distinct independent frames the relative orientation is uniform affine even after an arbitrary fixed translation. Hold receiver types fixed. Before conditioning the donor types on their counts, sample them independently with probabilities proportional to the required counts. Multiply each donor factor by $Y_j/Y_i$ when donor type $j$ meets receiver type $i$. This product of tilts is exactly one on the prescribed counts. The probability of those counts is inverse polynomial in $m$ by the multinomial formula. This gives block upper estimates
$$
 2^{-m J_{\rm site}+O(1)},\qquad
 2^{-m S_{\rm site}+O(\log m)}
$$
in the two cases. The prescribed positive masses have only $O(1/m)$ rounding errors. The cyclic assertion would not automatically hold for arbitrary orientations of the masks.

The expected fixed fraction of a uniform site translation acting on all binary words is $(1+12\cdot 2^{-12})/13$, as each nonzero shift has one cycle. Multiply the negative logarithm of this number by the total site mass in each family to obtain $I_F,I_O$. We have $I_F>f,\ I_O>\rho$. For each omitted block condition its local translation table on the sum of the fixed fractions over all nonzero $k_j$ at $X'_j=0$ being at most $1/2$. The mean sum before conditioning is at most $2^{m(\rho-I_O)+O(1)}$, so this costs at most a factor two per block in any nonnegative estimate. The fixed-section sum over nonzero $x$ has expectation tending to zero, since its rate is $f-I_F$ up to vanishing losses. We enforce its bound $1/2$ below. Each sum dominates the unusable fraction.

### 6.2. Three classes

Define the following exponents, evaluating both scores at the power in the same row. Write $J'= \min(J_O,\rho+f)$ and $J''=\min(J_O,\rho)$.

| Class | Condition | Power $u$ | $H_i$ | Gain $G_i$ |
|---|---|---:|---|---|
| 1 | $a_D\ne a_R$ | .75638038784 | $S_F+\min(S_O,y+t+J')$ | $H_1-K$ |
| 2 | $a_D=a_R,\ \Delta x\ne0$ | .68137836776 | $y+J_F+\min(S_O,t+J')$ | $H_2-K$ |
| 3 | $a_D=a_R,\ \Delta x=0$ | .68137836776 | $\min(S_O,t+J'')$ | $H_3-Z-t$ |

The third class omits the self tuples only. In the order of the masks of §3 use these tilts.
$$
\begin{array}{c|c|c}
 i &Y_F&Y_O\\ \hline
 1&(1,1.21809951,1.48408552)&(1,1.39475724,1.39475387,1.95471633)\\
 2,3&\text{unused}&(1,1.35024937,1.35029404,1.83034942)
\end{array}
$$

**Lemma 3.** For every sufficiently large input size the choices in §§3–4 can be made deterministically so the number of live tuples is at most rate $K+y+t$, and in each class, with its displayed power,
$$
 \sum_{\tau\ {\rm live\ in\ class}\ i}2^{-u e(\tau)}
 \ \le\ n^{\,y+t-G_i}
 \tag{16}
$$
up to arbitrarily small rate losses.

**Proof.** First choose $U,J_0,H_0,V$ by independent uniform entries, before requiring invertibility. Count tuples before the flags. In the sum over $\Delta k$ we can average over a uniform such vector and multiply by its alphabet size. This vector is independent across blocks and may vanish at individual blocks. When including the all-zero vector would count a self term, use the larger sum for this estimate only.

For class 1 the total tuple rate before reductions is $K_*+y+t$. Distinct fixed frames give $S_F$. If $b_D\ne b_R$, the omitted frames in a block are independent unless both projected tags coincide. The latter event costs rate $y+t$ in that block because $U\Delta a,V\Delta b$ are independent uniform vectors. In a coincident frame the shift arguments are the corresponding block of $J_0\Delta x+H_0\Delta a$ and the block of $\Delta k$. They are independently uniform and independent of both projected tags. Thus a jointly zero argument costs $\rho+f$ and otherwise the uniform site shifts give $J_O$. Allow the factor two for conditioning. This proves the minimum in $H_1$, in each block up to rounding and a constant factor. If $b_D=b_R$, the tuple count drops by $t$ and the coincidence costs just $y$. Charging the count drop over all blocks gives at least the same minimum. This calculation uses a **single** power even when some blocks use common frames and others use independent ones.

Class 2 has a $y$ reduction in tuple count, and the common fixed frame with $\Delta x\ne0$ gives $J_F$. The first omitted shift argument is still uniform by $J_0$. With distinct targets, an omitted frame coincidence costs $t$. With equal targets that same loss comes from counting. This gives $H_2$. In class 3 the initial tuple rate is $\rho+y+2t$. There is no exchange in the fixed frame. In a common omitted frame only the uniform $\Delta k_j$ remains, so replace $\rho+f$ by $\rho$. Again the loss $t$ comes either from coincidence or counting. The exponents obtained for the three sums before flags are
$$
 K_*+y+t-H_1,\quad K_*+y+t-H_2,\quad \rho+y+2t-H_3.
$$

Here is a deterministic implementation. For each of the three square linear maps $U,J_0,V$ include in the objective the number of **lines** in its kernel. For dimension $d$ the expectation is $(1-13^{-d})/12$ by summing over nonzero vectors and dividing by 12. The three expectations together are at most $1/4$. Include twice the sum of fixed fractions in the fixed section, which has expectation tending to zero. Add the three nonnegative pre-flag moment sums, each divided by a fixed large constant times its own expectation, skipping zero terms. One may replace $2^{-ue}$ by the rational product of upper approximations per block within a factor two there. The total mean is less than one. Thus minimizing by conditional expectations enforces all three ranks, the free fraction and the moment estimates simultaneously.

To compute these expectations enumerate the tuples. Within a tuple, blocks are independent because each global linear map has independent rows. In a block enumerate the possible local images of at most two arguments for each table. Count completions of partially exposed field maps by elementary linear algebra on the unassigned entries. Equal projected labels use the same frame and unequal ones use independent frames. Local frames and conditioned local actions have constant-size tables. The fixed frames indexed by full $a$ can be exposed separately by block and the global fixed shifts by linear entries. The global fixed-fraction sum can be evaluated over the $x$ alphabet using the same local procedure and multiplying fractions, since a word is fixed precisely when all its sites are fixed. Enumerate the kernel lines or count the corresponding linear completions. The number of exposure steps, apart from constants and logarithms, has rate at most $y$ from the full fixed frames. Thus even full re-evaluation at each step costs at most rate $K_*+2y+t$. The local rational approximations are fixed constants computable by raising to integer powers. For conditional means one may use common denominators from the finite local tables and powers of 13 for exposed linear systems. There are $O(\log n)$ blocks and $O(\log^2 n)$ global field entries, hence polylogarithmic bit lengths suffice, even when summing all tuple contributions.

Finally choose flags independently of this first stage. All nonidentity tuples now have nonzero total displacement, by the enforced ranks. Apply (8) to the three moment sums and to the count. In this step omit all self tuples. Again normalize by the expectations and minimize by conditional expectations. For an exact implementation the independent block distributions of the first exclusion levels are finite, and testing the signed coefficient for each possible list of levels takes polynomial time in $\log n$. Even enumeration of all $(L+1)^s$ lists adds only rate $O(\log(L+1)/m)$. This gives the gain $D$ in each sum and the count, proving (16) and the lemma. $\square$


## 7. Correcting the signed product

We now solve (9) with all phases selected in advance. The use of child calls with an output-sensitive bound permits an aggregate first-moment argument. No bound on the number of successes of every single receiver is needed.

### 7.1. Choosing the phases

Fix a run. Let $N=2^{\lfloor c\log_2 n\rfloor}$. For each $e$ with $e/\log_2 N\le .316$ use the order $q_e=[w(e/\log_2 N)]_N$ from §2.2. It divides $q$ for large $n$ since $c\,\max w<p$. At larger exchanges use only the full order.

Let $C_e$ count the live tuples of exchange $e$. We can also count separately within each class. A tuple permits at most rate $2-p-y-t$ points on the donor side, since both tags are fixed there. Each has at most rate $p$ slots. Over all $j$ this gives at most rate $3-y-t$ tests before phases. The donor and receiver of a foreign test are different points, so independent uniform phases make each test pass with probability $1/q$ at full order and $1/q_e$ at the reduced order. All masks are already fixed. Thus in a given exchange group the expected numbers of successful **records**, counting repeated residues with all their preimages, are bounded by
$$
 C_e n^{3-y-t}/q,\qquad C_e n^{3-y-t}/q_e
 \tag{17}
$$
up to rounding. These count raw occurrences, without multiplying by the signed coefficients. Summed over all groups, the full-order bound has rate $3-p+K$ by Lemma 3.

To obtain these bounds simultaneously within logarithmic factors, minimize the sum of the counts normalized by their expectations, omitting identically zero counts. There are $O(\log n)$ groups and orders. Before exposing phases tabulate for each donor name $k$ and receiving target $i_R$ the histogram of $Y_{kj}-Z_{i_R j}$ over $j$ with the two masks. A complete cyclic product gives this table at rate $9/4+p$ by [L, Lemma 2.1]. The projected histograms are obtained by adding entries in a residue class. A test edge with either endpoint unexposed still has uniform phase difference. When exposing a point, try all $q$ values and inspect its incident edges to previously exposed points. For each slot the histogram gives the contribution in constant table lookups per order. There is no need to scan the columns on each trial. Building the incident lists once and testing all values costs at most rate
$$
 (K+y+t)+(2-p-y-t)+p+p=2+K+p.
$$
Here one $p$ counts the slots and the other counts the phase choices. Both endpoints can be charged once each. This also bounds constructing the actual lists of test edges with their slot data. The raw enumeration to identify live tuples comes earlier, at the smaller cost of §6. Exact normalization uses at most polylogarithmic bit lengths. All ordinary terms of the signed product use the resulting single phase assignment in this run.

### 7.2. Turning one tuple into rectangles

For clarity distinguish the target row bits and the bucket bits in the untagged word. A bit coming from the same side of the permutation as its destination will be called stable. There are $e$ bucket bits entering the target and $e$ target bits entering the bucket. Put $x=e/\log_2 N$. When $x\le .316$, fix the following three cuts in rates relative to $n$.
$$
\begin{array}{ll}
 1-t-c & \text{stable target bits},\\
 1-y-c(1-\nu)&\text{stable source bits},\\
 1-c(1+J)&\text{bits of the column index } j.
\end{array}\tag{18}
$$
Source bits here include the bucket and its slot, although we can restrict the second cut to bucket bits. All three quantities are positive. In particular $c+t=.99999999998$ leaves a small but fixed positive target cut. The stable target and stable bucket lengths are respectively $1-t-e/\log_2 n$ and $1-p-y-e/\log_2 n$, up to rounding. These cover the cuts since $x\le .316$ and $p/c<.34$. The cut sum is $3-y-t-cH$. The column cut allows $c$ to be chosen below the original reciprocal $1/(1+J)$.

For each choice at the cuts, fix the $e$ donor bucket bits entering the receiving target. This leaves a rectangle with

* row $v$ consisting of the remaining stable target bits, equivalently the free receiving target bits,
* numerical index $h$ consisting of the remaining donor stable bucket bits and slot,
* column $j$ in the chosen slab.

Their counts are bounded respectively by $4[1-x]_N,\ 4[1-\nu-x]_N,\ 4[1+J]_N$. Concretely keep $\log_2 N-e$ free stable target bits, $\lfloor(1-\nu)\log_2 N\rfloor-e$ stable bucket and slot bits, and $\lfloor(1+J)\log_2 N\rfloor$ column bits, padding as necessary. The remaining cuts pay the rates (18) with rounding losses. The bit permutations may include fixed bit complements from the common shift, which only change the decoding of these indices.

Each $v$ determines the actual receiving target $i_R$, and $h$ determines the donor name $k$. Each $(v,h)$ has at most $2^e$ completions, obtained by filling the donor target bits going into the bucket. Each completion fixes the donor target $i_D$ and both full points. In particular the receiving bucket can be recovered from it. Check usability, padding, masks on $X$ and receiver ownership now. The surviving records contribute the right-hand side of (9) modulo $q_e$ to $D(v,h)$. Store a list of **all** completions for each distinct value. The set $L(v,j)$ contains $Z_{i_R j}$ modulo $q_e$ on a request, empty otherwise. Take $T(h,j)=Y_{kj}$ modulo $q_e$ with the original mask and disable dummy names. Both validity of a numerical name and its right-hand residue are independent of the remaining target bits. Thus the child mask has precisely the allowed two indices. The $D$ cap follows from at most $2^e$ completions per $h$, the $L$ cap from at most one request per $j$ per row. No padding creates a valid record.

Listing the child solutions and traversing their inverse lists now produces every passing reduced-order record exactly once in its tuple. Test (9) at full order on each. Subtract the signed marks at the recovered receiving address on success. A request with no donor of its own at some slot still receives the foreign correction. This construction justifies the use of a genuine set solver even though all multiplicities and addresses are required in the answer.

### 7.3. Charges

There are at most $n^{3-y-t-cH} N^x$ rectangles per tuple, up to small rate losses. Building a single rectangle by enumerating its tables and completion lists costs at most the first term of (3), since
$$
 \max(2-\nu-x,\ 2+J-x)<H-x-d(x).
$$
So the aggregate first term at this exchange is at most
$$
 C_e n^{3-y-t} N^{-d(x)}.
$$
The sum of the child output counts is at most the reduced record count (17). Multiplying that count by $N^{w(x)-d(x)}$ gives the same bound, since $q_e\ge N^{w(x)}/2$. This pays even for traversing every inverse list, as $w(x)\ge d(x)$. All comparisons here allow arbitrary small fixed rate losses. In particular we do not replace a nonuniform per-rectangle count by its mean.

For $x>.316$ no child is used. Fix the $e$ exchanged donor bucket bits as before. For every remaining receiving target and compatible donor bucket-slot pair keep a dictionary of the full right-hand sides in (9), with inverse lists of all completions. Building it takes rate $2-y-t$ per tuple, since each edge and slot is considered once. There are at most $n^{2-y-t}2^{-e}$ compatible pairs in total per tuple. For each pair scan all columns and look up $Y_{kj}-Z_{i_Rj}$. The only inverse entries traversed are actual successes. Thus the non-output work is at most $n^{3-y-t}2^{-e}$ per tuple up to small losses, using $e\le\log_2 n$ up to rounding. We already charged the full-order successes.

Finally apply (16) in each class. Since $C_e\le 2^{ue} n^{y+t-G_i}$ for the class, the rates left to check are
$$
 3-G_i-c(d(x)-u x),\quad 0\le x\le .316,\qquad
 3-G_i-c\cdot .316(1-u) \quad\text{for the tail}. \tag{19}
$$
Each expression in the first range is affine on the corresponding charged interval. Check both endpoints of every piece even when they refer to different schedules on opposite sides of a boundary.

## 8. Certificate, machine and conclusion

The standard-library script [check.py](https://github.com/phyous/math/blob/main/studies/flagrows/check.py) recomputes the exponents using rational arithmetic. For the particular root data of (4) and the mask table, it gives these bounds, with charges rounded up and scores rounded down here.

| Quantity | Bound |
|---|---:|
| Radial cost in (13) | $\le .537430384$ |
| Rectangular cost | $\le 1.813677459$ |
| Total product (14) | $\le 2.849065461$ |
| Visits $3-p+K$ | $\le 2.849065461$ |
| $H_1,H_2,H_3$ | $\ge .254886576,\ .232468823,\ .214871889$ respectively |
| $G_1,G_2,G_3$ | $\ge .074723095,\ .052305343,\ .052305343$ respectively |
| Maximum (19) | $\le 2.849065461$ |
| Other outer and setup costs | $\le 2.691464027$ |

The endpoint check uses the unrounded one-sided scores. To see the directions, on $1\le x\le 2$ use $t=(x-1)/(x+1)$ and sum $2\sum_{j=0}^{44} t^{2j+1}/(2j+1)$ for a lower bound on $\ln x$. The tail is at most $2t^{91}/(91(1-t^2))$. Scale by powers of two for other arguments. A positive Taylor prefix of degree 32 at a lower bound on $u\ln 2$ bounds the reciprocal of $2^{-u}$ from below. Thus we upper bound all exchange factors and lower bound their negative logs. Square roots in the geometry are enclosed by consecutive scaled integers, checking the sign of $v-Q'_2$ in the residual distance before using the upper endpoint. The checker verifies all 39 class endpoint and tail charges. It leaves more than $3.9\cdot10^{-8}$ of strict margin. It checks the new arithmetic, not the mathematical inputs.

For completeness, choose the rates of the auxiliary losses sufficiently small compared to this fixed margin. First choose $L$, then $m$ so large that $K_*/L$, the block errors, cover size and the signed and ordinal enumeration losses are small. Then choose the superblock length, the fixed powers in §5.3, and the losses in the bucket, listing and coefficient algorithms. Each of the finitely many displayed rate bounds has only additions, maxima and multiplication by bounded coefficients of these losses. The remaining polylogarithmic factors can be absorbed for sufficiently large $n$. This proves the fixed exponent in (1) for the listing reduction and for min-plus products.

Every step outside the imported child program can use signed additions, subtractions, multiplications, memory accesses and tests as in §1. Fixed integer data are synthesized from one. Loop counters and addresses have polynomial magnitude. Extraction of bits, division with remainder, sorting and dictionary operations use at most polylogarithmic overhead per operation by doublings, comparisons and subtraction. Exact polylogarithmic-bit computations can also be done with bits stored individually. Data for the rank transformations use the bounded-growth implementation of §5.3. Child calls use the existing polynomial-need machine contract, passing tables in its layout and reserving scratch and output space by polynomial upper bounds. One may give each call fresh addresses to avoid any clearing cost. With $b$ sufficiently large all signed intermediates and addresses fit for every allowed width. Finitely many small input lengths, including zero and one, can use direct algorithms, enlarging the constant in the asymptotic bound for $n\ge 2$.

Finally add zero loops by taking the better diagonal weight. Replace missing entries by $8nM$ where $M$ is the maximum of one and the absolute input weights. Repeated squaring in min-plus arithmetic up to the next power of two at least $n$ suffices. Without negative cycles every reachable minimum admits a simple path and hence costs at most $nM$. A walk using a replacement costs more even with all other steps as negative as possible, since there are fewer than $2n$ steps. Thus the threshold $nM$ recovers reachability, and the other entries are exact distances. All product inputs remain polynomially bounded and the logarithmic number of steps is absorbed in the strict margin. This proves Theorem 1. $\square$


### Finite address test

Run `python3 check.py` and `python3 example.py` with Python 3.10 or later. The second script uses a smaller field and uneven block sizes to test the identity and list recovery. In its two-block example over $\mathbb F_3$ it enumerates 4,608 points in eight overlapping shift domains. It computes all three signed terms as sparse products with neighbor ordinals. Separately it inverts the ordered bit permutations, forms reduced residue lists and full-order tail dictionaries, then tests the corrected count and two moments against direct congruence enumeration at every point. The example exercises multiple preimages, negative coefficients and donors owned by another shift. This tests finite bookkeeping. It does not execute the fast tensor algorithm or prove the cost bound.

A separately written finite check, `python3 challenge.py paper.md`, tests 10,523 dyadic choices of the cut and all 720 permutations of six bits in a small correction problem. It compares decoded and direct multisets with masks and colliding inverse lists. Adding the local path of the `Submission` directory of [S] compares the six rows of seven constants in §2 to the definitions in M39. Neither script re-proves that input theorem.

The optional Lean file [Flagrows.lean](https://github.com/phyous/math/blob/main/formal/Flagrows.lean) uses only Std. Its theorem `codedRows` proves the neighbor injection, `exhausted` checks cancellation when every subset fits, and `survivor` bounds the codimension of surviving displacements. These are local checks. The APSP theorem is a written proof.

## Sources and scope

* [BOS] [Big O Speedrun, deterministic APSP](https://bigospeedrun.com/apsp) and [signed RAM challenge specification](https://github.com/bigospeedrun/verifier/blob/39b3e04ab534491b3eee0b3f69ad699f553306d1/challenges/3sum-apsp/EndStatement.lean). The formal statement and input format derive from Anthropic's formalization of [AV].
* [AV] Josh Alman and Virginia Vassilevska Williams, [*Truly Subquadratic 3SUM and Truly Subcubic APSP via Triangles in Sparse Lopsided Graphs*](https://arxiv.org/abs/2610.06783), Theorems 19 and 22.
* [L] Yilin Liu, [*Min-plus products via sparse modular listing*](https://hexagonmath.org/2612.01673v1), §§2–4, Corollary 10.1, Appendix A. We use the reductions and the address and phase methods. Liu's numerical root theorem has its own fixed parameters.
* [B] Joseph Bebel, [shared rows proof](https://github.com/bigospeedrun/verifier/tree/39b3e04ab534491b3eee0b3f69ad699f553306d1/submissions/apsp/josephbebel-apsp-shared-rows), [PR 444](https://github.com/bigospeedrun/verifier/pull/444). The six families and the machine-level child solvers are his work.
* [S] Philip Youssef, [shared-row price improvement](https://github.com/phyous/apsp-28508883801-lean/tree/9f4eeb0772dae14d3840a7ec983886d1714d89a6), [paper](https://github.com/phyous/math/blob/111f80618f72ac9435a2ed22d515652855a0a72d/studies/sparserows/paper.md), [issue 475](https://github.com/bigospeedrun/verifier/issues/475). Our exact dependency is [M379, sr2_childListRate](https://github.com/phyous/apsp-28508883801-lean/blob/9f4eeb0772dae14d3840a7ec983886d1714d89a6/Submission/M379.lean#L70) with [M119, §5](https://github.com/phyous/apsp-28508883801-lean/blob/9f4eeb0772dae14d3840a7ec983886d1714d89a6/Submission/M119.lean#L1155) and the geometry instance in that revision. We use the incidence formulation and the two edge transfers. See also the work of [luce442](https://github.com/bigospeedrun/verifier/issues/472).
* [V] Virginia Vassilevska Williams, [*Faster Integer 3SUM via Correlated Encodings*](https://github.com/virgito/integer-3sum/tree/2362fd2746a82000f27634b9adcf63910d61816e), Appendix A, especially (A.3), §§A.8 and A.15. The source credits ChatGPT 6.3 Astra. We adapt the signed distinguishing mechanism to the two-section shared-row setting.
* [ACMV] Josh Alman, Austin Conner, Mateusz Michałek and Virginia Vassilevska Williams, [*The sharp universal exponent for asymptotic tensor rank*](https://hexagonmath.org/pdf/2612.05793), Theorem 2.2 and Lemma 4.1. The geometric framework used in [V] also draws on [*Upper and lower bounds for the universal asymptotic rank exponent*](https://hexagonmath.org/pdf/2611.01211) and Huanyi Zhou, [*Asymptotic Spectral Geometry and the Complexity of Tensors*](https://arxiv.org/abs/2611.38525v3).
* For the rectangular bound see [OpenAI Math](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676) and A. Amanov, M. van den Berg and J. Zuiddam, [*Multiplying matrices via polynomials, exposition and barriers*](https://arxiv.org/abs/2610.30054), Theorem 1.2.

This is a deterministic worst-case assertion for polynomially bounded integers. There is no improvement claimed here to the real-weight algorithms of [L]. The constants hidden in the program existence proof can be very large. OpenAI Codex assisted with mathematical discovery, writing, code and adversarial review.
