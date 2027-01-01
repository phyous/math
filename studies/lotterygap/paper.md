## Abstract

Two buyers compete for two indivisible goods. Each values a bundle at the sum of its item values and all four values are independent and uniform on $[0,1]$. We give a computer-assisted upper bound of $279416584397/318504960000 < 0.877275458$ for deterministic dominant-strategy truthful revenue with individual rationality. No symmetry or auxiliary price floors are imposed. Even a different mixture of truthful deterministic menus against every rival report, with capacity enforced only on the resulting marginals, satisfies this bound. Sun's randomized mechanism earns at least $0.87734522167395187149$. Thus lotteries strictly improve optimal revenue in this benchmark. Our certificate assigns nonnegative prices to capacity at each report profile, then bounds the best continuous three-price menu net of those charges. An ordered triangulation turns this optimization into two scans of cubic Bernstein coefficients.

## 1. The gap

A seller has one unit of each of two goods $X,Y$ and can withhold either at no cost. Buyers are risk-neutral. Write $v=(x,y)$ and $w=(t,r)$ for their reports in $[0,1]^2$. Marginal allocation probabilities lie in $[0,1]$ and sum to at most one for each good at every profile. Conditional on the rival report, write $q(v)$ for a buyer's two allocation probabilities and $p(v)$ for the expected payment. The constraints are
$$
 v\cdot q(v)-p(v)\ \ge\ \max\{0,v\cdot q(v')-p(v')\}
 \qquad\text{for all }v,v'.
$$
Hence the comparisons average over the seller's lottery, with no averaging over the rival. We assume Borel measurable allocation probabilities and expected payments and use the product uniform law for revenue. Deterministic allocations mean zero or one for both entries. We allow arbitrary payment randomization consistent with these expected utility conditions.

**Theorem 1.** The deterministic supremum $V_d$ and unrestricted supremum $V$ satisfy
$$
 V_d\le U:=\frac{279416584397}{318504960000}
 <0.877275458
 <0.87734522167395187149\le V .
 \tag{1}
$$

The upper bound also applies to the following relaxation. Each buyer against each rival may average any probability distribution over truthful individually rational deterministic menus. The distribution can depend on the rival report but is fixed across the buyer's own reports. Unit supply need hold only in expectation over those choices. It suffices that for almost every rival report the conditional outcome agrees almost everywhere in the buyer’s own type with such a measurable mixture, and that marginal supply holds almost everywhere. Each menu in the mixture must still be truthful and individually rational on the whole buyer square. In particular a mixture of deterministic auctions cannot attain the unrestricted optimum.

The last inequality of (1) uses [Haoran Sun, Theorem 1](https://arxiv.org/abs/2612.38988v1). This lower bound is a prior computer-assisted theorem. The new part is the unconditional upper bound. If realized payments must also be nonnegative and bounded by the reported value of goods actually received, one can implement Sun's expected payment $p$ by charging the fraction $p/(v\cdot q)$ of that value, or zero for a zero denominator. This preserves expected payments at every report. The gap exceeds $0.00006976$. A mechanism earning at least Sun's certified lower endpoint must allocate some good with strictly fractional probability on a set of profiles of probability greater than $0.000009$. Section 6 proves this last assertion.

### Prior work and the missing comparison

[Atashbar, *A revenue-optimal DSIC auction*, v1.4, Theorems 5, 65 and 67](https://doi.org/10.5281/zenodo.25576404) proves deterministic attainment and excludes deterministic optimality under bidder symmetry or price dominance. Averaging a bidder-asymmetric deterministic optimum with its relabeling could itself create lotteries. The symmetric result does not rule out such an optimum.

[Atashbar, *A general theory of optimal multi-item auctions*, v1.5, Theorem 15 and Appendix F.84](https://doi.org/10.5281/zenodo.25550547) imposes structural restrictions on any deterministic optimum. Its Theorem F.133 gives a smaller ceiling under additional price inequalities, which do not hold for all feasible deterministic rules. We build on its useful separation of a discount scan from a premium scan and its use of capacity charges. We price the original payment objective directly, and bound the full continuous menu optimization by polynomial interpolation. No numerical field or conditional exclusion from those papers is needed.

Sun's §5.2 gives a separate deterministic mechanism with revenue at least $0.877036169553$. Comparing a randomized seller with that specific mechanism would leave open the possibility of a better deterministic seller. [Ma, *Advancing Revenue Certificates for DSIC Auction Design*, Table 1](https://arxiv.org/abs/2612.47965) gives bounds on unrestricted revenue. Such bounds necessarily allow the randomized lower endpoint. The present result separates the two classes. The sale condition also matters. [Okada and Mikami, Theorems 1–2](https://arxiv.org/abs/2611.38727) establish deterministic optimality under compulsory sale, and for sufficiently shifted supports under unrestricted sale.

## 2. A dual bound using conditional menus

Fix the rival report. Subtract $u(0)\ge0$ from the truthful utility function, increasing all payments by that constant. The new utility $u$ has $u(0)=0$ and is nonnegative, since all allocations are nonnegative. It is convex, coordinatewise increasing in the weak sense and 1-Lipschitz in each coordinate. These properties follow by taking the supremum of the affine utilities from available reports.

Define
$$
 P=1-u(1,0),\qquad B=1-u(0,1),\qquad C=2-u(1,1).
$$
Then
$$
 0\le P,B\le1,\qquad \max(P,B)\le C\le1+\min(P,B).
 \tag{2}
$$
The utility dominates the four planes
$$
 0,\qquad x-P,\qquad y-B,\qquad x+y-C .
 \tag{3}
$$
If the allocation at $v$ is integral, its plane in (3) attains $u(v)$. Indeed let $a\in\{0,1\}^2$ be the allocation there. The supporting inequality $u(a)\ge u(v)+a\cdot(a-v)$ gives the reverse bound at $v$. Thus away from the finitely many tie lines of (3) the allocation and normalized payment at every such type coincide with the deterministic menu of (3). This argument also works for an otherwise randomized row. Fubini discards the tie lines under the joint law.

Assign nonnegative capacity prices $\lambda_X(v,w),\lambda_Y(v,w)$ to the goods. Choose them symmetric in the two **reports** $v,w$. No symmetry of the mechanisms is needed. For a deterministic menu $T=(P,B,C)$ write $p_T,q_T$ for its payment and allocation. Put
$$
 F(w,T)=\int_{[0,1]^2}
 \left(p_T(v)-\lambda(v,w)\cdot q_T(v)\right)\,dv .
$$
At each profile, adding the capacity charges to both buyers' net payments costs at most $\lambda_X+\lambda_Y$ in total. The two integrated conditional upper bounds are equal by the symmetry of the chosen prices. Hence
$$
 V_d\le
 \iint (\lambda_X+\lambda_Y)\,dv\,dw+
 2\int\max_{T\ \mathrm{satisfying}\ (2)} F(w,T)\,dw .
 \tag{4}
$$
The maximum exists for our bounded prices by compactness and dominated convergence off tie lines. The inequality is unchanged under conditional mixtures by linearity. Each report may have a completely different menu or mixture even within one price cell.

The certificate uses $n=24$ equal intervals on each of the four coordinates. Within each product cell both capacity prices are constant. Thus the last term in (4) needs only $n^2$ optimizations over a continuum of menus.

## 3. Two ordered choices

Fix one rival cell and abbreviate the two capacity prices as functions $X(x,y),Y(x,y)$. All integrals below are over the unit square. Boundary lines have zero area.

### Discount

Suppose $C\le P+B$. Put $c=C$, $a=P$, $k=C-B$, so $b=B=c-k$ and $l=C-P=c-a$. Now
$$
 0\le c\le2,\qquad
 \max(0,c-1)\le k\le a\le\min(1,c).
$$
The first good is awarded above threshold $x=a$ below the line $x+y=c$ and above threshold $x=k$ above that line. The second uses $y=b$ below and $y=l$ above. The areas buying only the first and only the second are $(1-a)l$ and $(1-b)k$. The area buying both is $(1-k)(1-l)-(a+b-c)^2/2$. Multiplying by prices and expanding gives
$$
 \operatorname{Rev}=h(c)+g_c(a)+g_c(b),\qquad
 h(c)=c-2c^2+c^3/2,\quad
 g_c(s)=2cs-(1+3c/2)s^2+s^3 .
$$

Write $F=F_1(c,k)+F_2(c,a)$, with
$$
 \begin{aligned}
 F_1(c,k)&=h(c)+g_c(b)
 -\int_{x>k,\ x+y>c} X-\int_{y>b,\ x+y<c}Y,\\
 F_2(c,a)&=g_c(a)
 -\int_{x>a,\ x+y<c} X-\int_{y>l,\ x+y>c}Y.
 \end{aligned}
 \tag{5}
$$

### Premium

Suppose $C\ge P+B$. Put $d=P-B$, $a=P$, $k=C-B$, so $b=B=a-d$ and $l=C-P=k-d$. The domain is
$$
 -1\le d\le1,\qquad
 \max(0,d)\le a\le k\le\min(1,1+d).
$$
On $x-y>d$, the first singleton beats the second and costs $a$, with the second good added for $l$ if $y>l$. The latter test implies $x>k\ge a$ on this side. On the other side the second singleton costs $b$ and the first good can be added for $k$. Thus $F=F_1(d,a)+F_2(d,k)$ where
$$
 \begin{aligned}
 F_1(d,a)&=\int_{x>a,\ x-y>d}(a-X)
            +\int_{y>b,\ x-y<d}(b-Y),\\
 F_2(d,k)&=\int_{x>k,\ x-y<d}(k-X)
            +\int_{y>l,\ x-y>d}(l-Y).
 \end{aligned}
 \tag{6}
$$

In either case write $z$ for the shared parameter, $s$ for the first threshold and $t$ for the second. In both scans the aim is to maximize $F_1(z,s)+F_2(z,t)$ with $s\le t$ inside the same interval.

## 4. A continuum certificate

Take a multiple $L$ of $n$ and split every parameter axis at multiples of $1/L$. In a square for $(z,s)$ triangulate by ordering the fractional parts of $Lz,Ls$. Do the same for $(z,t)$.

**Lemma 2.** Each component in (5)–(6) is a polynomial of total degree at most three on each closed triangle of its domain.

**Proof.** Intersect a capacity-price cell with a threshold half-plane and a diagonal half-plane. Its vertices are affine functions while the edge pattern is fixed. The pattern can change only when the threshold meets a cell edge, the diagonal meets a cell corner, or the threshold and diagonal meet on a cell edge. Equivalently one of $s,z,z-s$ is on the $1/n$ lattice, with signs reversed where appropriate. These lines are faces in the triangulation. The polygon area is quadratic by the signed area formula. The prices multiplying the areas have degree at most one. The explicit revenue terms in (5) are cubic. Continuity of the integrals extends each polynomial to the edges. $\square$

### From triangles to one scan

Put $m=3L$. For a degree-three polynomial on a simplex with barycentric coordinates $\beta_j$, use its Bernstein coefficients indexed by nonnegative integer counts $\alpha_j$ summing to three. The basis functions
$$
 \frac{3!}{\prod_j\alpha_j!}\prod_j\beta_j^{\alpha_j}
$$
are nonnegative and sum to one. They span the polynomials of degree at most three by homogenization using $\sum\beta_j=1$. The coefficient is **labeled** by the point of barycentric coordinates $\alpha/3$. This label generally differs in meaning from evaluation at that point.

For one triangular component $f$, compute the coefficient table $B_f$ on labels $(z,s)=(j/m,i/m)$ by the following formulas. Denote by $A,B,C$ the three vertices only in this paragraph.

* At $A$ the coefficient is $f(A)$.
* At $P=(2A+B)/3$, writing $Q=(A+2B)/3$, it is
$$
 \left(18f(P)-9f(Q)-5f(A)+2f(B)\right)/6 .
$$
* At the center $G=(A+B+C)/3$, it is
$$
 \left(54f(G)+4\sum_{\rm vertices}f-9\sum_{\rm six\ edge\ points}f\right)/12 .
$$

These identities follow by evaluating the basis first on the two interior points of each edge and then at the center. Edge coefficients agree from either adjacent triangle because only edge values enter them.

**Lemma 3.** Write $B_1,B_2$ for the tables of the two components. The maximum for a scan is bounded above by
$$
 \max_{\substack{z,s,t\in m^{-1}\mathbb Z\\
                  (z,s,t)\ \mathrm{in\ the\ scan\ domain}}}
      \left(B_1(z,s)+B_2(z,t)\right).
 \tag{7}
$$

**Proof.** In three dimensions subdivide each $1/L$ cube into tetrahedra by ordering all three fractional parts. The interval constraints in §3 and $s\le t$ are unions of faces and whole tetrahedra since their boundaries are coordinate or difference planes at lattice levels. Thus the scan domain is covered by the closed tetrahedra it contains. The projection to either pair of coordinates sends tetrahedron vertices to triangle vertices, possibly identifying two of them. The projected barycentric coordinates are sums of the corresponding original coordinates. Expanding the Bernstein basis by the multinomial formula shows that the coefficient at label $\alpha/3$ of a pulled-back polynomial equals its triangle coefficient at the projected label. Equivalently, draw three vertices independently with probabilities $\beta_j$. Projecting the counts has the same law as counting projected vertices. Therefore every Bernstein coefficient of the sum is an entry considered in (7). Taking its maximum bounds all values within each tetrahedron, proving the claim. $\square$

At fixed $z$, walk through the admissible grid thresholds in increasing order. Maintain the largest $B_1$ encountered, including the current position, and add $B_2$ there. The maximum of these sums computes (7). This includes equality of the thresholds. Using values of $F$ directly at grid points instead could miss an interior maximum.

## 5. Exact evaluation and totals

The witness in the companion check uses $n=24$, $L=96$, $m=288$, $D=10000$. Write $b=n^2=576$ here for the number of two-coordinate report cells. A cell with lower indices $(i,j)$ has index $ni+j$. The integer array in the check is the upper triangle, diagonal included, in row order of the symmetric $b\times b$ matrix $D\lambda_X$. Obtain $\lambda_Y$ by interchanging goods in both reports. All entries lie between $0$ and $41354$ before division by $D$.

Here are implementation details for reproducing (7) without a polygon library. Subdivide the buyer square into $m\times m$ small squares. A threshold at an evaluation node lies on a grid line. The diagonal in (5) or (6) divides any crossed square in half. For a fixed first coordinate index $i$, let $H(i,h)$ sum $D X$ over second indices $0,\ldots,h-1$, with $h$ clipped to $[0,m]$. Twice the sum weighted by covered area fractions in that column equals
$$
 \begin{cases}
 H(i,j-i)+H(i,j-i-1),& x+y<j/m,\\
 H(i,i-j)+H(i,i-j+1),& x-y>j/m .
 \end{cases}
$$
Take suffix sums over $i$ to impose the first-coordinate threshold. The other half-plane follows by subtraction. For $Y$ interchange coordinates, negating the difference parameter in the premium case. The same formulas for constant unit cost give the areas needed in (6).

All sampled values of (5)–(6) are integral in units of $1/(2Dm^3)$. All coefficients in §4 are integral in units of $1/(24Dm^3)$. The certificate gives

| Integer total | Value |
|---|---:|
| Sum $T$ of both scaled capacity prices on all ordered cell pairs | $1000410080$ |
| Sum $S$ over rival cells of the larger of the two scan bounds, in coefficient units | $950627491460928$ |

Thus (4) gives
$$
 \frac{T}{D b^2}+\frac{2S}{24Dm^3 b}
 =\frac{279416584397}{318504960000}.
$$
The first term is about $0.30153178$. Each buyer's net term is about $0.28787184$. This proves the upper part of Theorem 1.

The search used real-valued trial prices. We alternated between a projection onto nonnegative symmetric charges and a regularized maximization over mixtures of menus against each rival cell. A linear maximization in this search uses the two ordered scans of §3 on a finite menu grid. We increased that grid from 72 to 144 intervals per price coordinate, averaged the resulting charges with their good exchange, then rounded to the displayed integer units. The search need not have found optimal charges. Only the final integer array enters the proof.

## 6. An explicit lower bound on the need for lotteries

Let $E$ be the event that some marginal allocation lies strictly between zero and one. At a realized profile write $q_{ij},p_i$ for the actual quantities and normalized payments, and $d_{ij},p_i^d$ for the deterministic choices from (3), for bidders $i$ and goods $j$. The latter menus need not jointly obey supply. Since their utilities are lower bounds,
$$
 p_i-p_i^d\le\sum_j v_{ij}(q_{ij}-d_{ij}).
$$
Subtract the expression $\sum_j\lambda_j+\sum_i(p_i^d-\sum_j\lambda_j d_{ij})$ used in the proof of (4) from total normalized payment. The difference is at most
$$
 \sum_j\left[\sum_i v_{ij}(q_{ij}-d_{ij})
      +\lambda_j\left(\sum_i d_{ij}-1\right)\right].
$$
Off $E$ this is nonpositive almost surely by the integral-choice property of §2. On $E$, for any good with both deterministic choices equal to one, the bracket is at most $\lambda_j$. Otherwise it is at most one by supply. The certificate checks $\max_{v,w}\sum_j\max(1,\lambda_j)=7.7208$ on the cells. Hence every truthful auction satisfies
$$
 \operatorname{Rev}\le U+7.7208\,\Pr(E).
$$
Equation (1) gives the probability assertion in §1. There is no symmetry requirement, and this estimate also applies below Sun's lower endpoint. It measures how often a lottery is used, with no lower threshold on its fractional part.

### A quantitative tolerance

The conclusion persists if we ignore probabilities very close to zero or one. For $0<\epsilon<1/2$, let $E_\epsilon$ mean that some allocation probability is strictly between $\epsilon$ and $1-\epsilon$. Then
$$
  \operatorname{Rev}\le U+4\epsilon+
       7.7208\big(\Pr(E_\epsilon)+16\epsilon\big).
  \tag{8}
$$
To see this, outside $E_\epsilon$ round the two coordinates of one buyer's allocation to a corner $a$. The supporting inequality at $v$ shows that the plane for $a$ in (3) falls short of the true utility by at most
$(v-a)\cdot(q(v)-a)\le2\epsilon$.
Thus it is also within $2\epsilon$ of the best deterministic plane. For a fixed rival and a fixed value of the other good, the difference between the best plane taking the first good and the best plane omitting it is $x$ minus a constant. If the rounded first coordinate disagrees with the deterministic menu, that difference must have absolute value at most $2\epsilon$. This strip has conditional length at most $4\epsilon$. The same holds for each of the four coordinates. A union bound gives at most $16\epsilon$ in additional exceptional probability.

Outside both exceptional sets, both buyers' rounded choices agree with their deterministic menus. These rounded choices obey supply since $2(1-\epsilon)>1$. The capacity term in each bracket is nonpositive and each of the four value terms is at most $\epsilon$. On the exceptions the earlier $7.7208$ bound still applies. This proves (8). At the cited lower endpoint, setting $\epsilon=1/4000000$ still forces $\Pr(E_\epsilon)>0.0000048$. This is a conservative finite bound, with no claim of a large practical frequency.

We can also bound the mean total allocation variance
$J=\mathbb E\sum_{i,j}q_{ij}(1-q_{ij})$.
For a normalized buyer row let $e=u-u_d\ge0$, where $u_d$ is the maximum in (3). Using the best of the four corner comparisons gives
$$
  e(v)\le\sum_j\min\{v_jq_j,(1-v_j)(1-q_j)\}
          \le \sum_j q_j(1-q_j).
$$
On a line parallel to a coordinate axis the deterministic choice in that coordinate switches at most once, from zero to one. The derivative of $e$ is $q_j-d_j$ almost everywhere on that line, by convexity of the two utilities and their supporting slopes. Thus $e$ rises and then falls, possibly with one part absent. Its total variation is at most $2\max e$. The function is 1-Lipschitz on the line with $\max e\le1$, so its integral is at least $(\max e)^2/2$ by the triangular lower envelope. Jensen's inequality over lines and rival reports, then Cauchy–Schwarz over buyers, give $\mathbb E\sum_{i,j}|q_{ij}-d_{ij}|\le 8\sqrt J$.

The bracket sum in §6 is bounded above by $\sum_{i,j}(v_{ij}-\lambda_j)(q_{ij}-d_{ij})$ using supply of $q$. The largest absolute coefficient is at most $4.1354$. Consequently
$$
  \operatorname{Rev}\le U+8\cdot4.1354\sqrt J .
$$
The same lower endpoint forces $J>4.4\cdot10^{-12}$. The numerical size is small. Both estimates quantify the strict separation.

### A small positive lower endpoint

The separation also holds if the four values are independent and uniform on $[a,1+a]$ with $0\le a\le 0.000062$. Indeed in moving an auction between these supports, shifting reports by $a$ and adding $a$ per allocated good to payments preserves every utility comparison. A deterministic auction on the shifted support therefore earns at most $U+2a$ by subtracting the shift. The upper bound permits subsidies. Sun's auction shifted upwards earns at least $(1+a)$ times its original revenue, since on the unit support the expected number of allocated goods is at least expected revenue by individual rationality. The asserted range follows from (1). The large-shift result of Okada and Mikami concerns a different regime. We make no monotonicity claim in the shift.

## 7. Replication and limitations

The accompanying check contains the integer prices, encoded as Base64 of an LZMA stream of little-endian signed 32-bit integers. It reconstructs both tables, the integral samples, the Bernstein coefficients and the two maxima for every rival cell. There are no floating-point decisions. An arithmetic bound can be read off from §5. Since $\lambda_j\le 4.1354$, each sampled component and the intermediate polynomial sums have magnitude below $100Dm^3$ in integer units. The largest sum of absolute interpolation multipliers is $120$. Even the sum of two coefficient bounds is below $24000Dm^3<2^{53}$. Products of grid indices are at most cubic, and the prefix maximum uses a sentinel of $-2^{58}$ before the first admissible entry. Signed 64-bit arithmetic suffices within each scan. The final sum and rational comparison use unrestricted Python integers.

Two independent local checks compare the component formulas to direct utility maximization on quartered squares and reproduce all monomials up to degree three by symmetric products of vertices. The Lean supplement proves the capacity step, the discount identity, the interpolation identities, the ordered scan equivalence and the final strict numerical gap. It does not verify the full array, polygon geometry or the lower auction.

For the external lower endpoint see [Sun's release v1.0.0](https://github.com/Haoran0301/randomized-menu-mechanism/releases/tag/v1.0.0) and the [macOS reproduction note](https://github.com/Haoran0301/randomized-menu-mechanism/blob/main/reproduction/macos.md). A separate replay of the paper-pinned files and restored tariff table reproduced the lower and upper fractions in Sun's equation (3). The companion check uses the lower endpoint as an input. A second verifier reads only the embedded integer price table. Run `python3 challenge.py` with a C++17 compiler to repeat the independent midpoint calculation described in the review and the rational bounds in §6.

This result leaves both exact optimal revenues unknown. It does not assert that the seller's best strategy is Sun's mechanism. The bound for deterministic allocations also leaves room for better deterministic menus than the known examples.
