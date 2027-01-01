## Abstract

We give an exponent of **2.8508883801** for deterministic all-pairs shortest paths on directed graphs with polynomially bounded integer weights and no negative cycles. The model is the signed word RAM in [1]. The closest previous claim we found, Joseph Bebel's shared-row algorithm [2], has exponent just above 2.85320838. Two changes work together. We bound the asymptotic rank of its sparse product by a single geometric inequality in place of a search over angles. We then reduce two root parameters together. This makes one product dimension larger, yet lowers the cost of the product, the visits to its addresses and both families of recursive corrections. The child schedules stay fixed.

The argument uses recent results on the asymptotic spectrum of tensors. It gives a theoretical exponent. We have no estimate of a useful crossover size.

## 1. Problem and result

Input a directed graph on $n$ vertices as a zero-one matrix followed by a signed weight matrix, both in row order. Absent entries carry weight zero. For every ordered pair output a reachability bit, followed for a reachable pair by the exact shortest distance. The second output cell of an unreachable pair is unconstrained. Walks can repeat vertices. The empty walk at a vertex costs zero.

**Theorem 1.** Suppose no closed walk has negative weight. For each fixed nonnegative integer $\kappa$ there is a deterministic program for all instances with every input entry of absolute value at most $n^\kappa$, taking time
$$
 O\!\left(n^{28508883801/10000000000}\right).
 \tag{1}
$$
The program and time bound work for every word width $W\ge b(\lfloor\log_2 n\rfloor+1)$ for a suitable constant $b$. Arithmetic is signed fixed-width with wraparound. The instruction set provides the constant one, addition, subtraction, multiplication, indirect loading and storing, branching on negativity, and halting. This is the exact `EndStatement.APSP.SolvedInTime` problem of [1]. The quantifier over widths matters because the algorithm must also work without access to the width.

For integer min-plus multiplication one can in particular recover both minima and witnesses within the same asymptotic time on a word RAM. Use a three-layer acyclic graph with edges from layer one to two of weight $n A_{ik}+k$ and from two to three of weight $n B_{kj}$, $0\le k<n$. Divide each cross-layer distance by $n$ with nonnegative remainder to obtain the minimum as quotient and the first minimizing index as remainder. For a signed distance, save successive doubles of the divisor and the corresponding powers of two. Subtract the saved multiples in descending order when they fit the absolute distance. For a negative input negate the quotient and, if the remainder is nonzero, subtract one more and complement the remainder to $n$. The extra $O(n^2\log n)$ operations and the increase in polynomial input range are harmless. This is a consequence of (1), outside the formal target.

### Context

The truly subcubic algorithm of Alman and Vassilevska Williams [3] led to a long sequence of improvements. Our starting point is the more recent sparse modular listing of Liu [4], whose stated deterministic exponent is 2.8543. Bebel [2] extended that approach using shared rows and supplied Lean source for a stronger numerical bound. The Big O Speedrun table [1] still classified the latter as a claim when we made our comparison. We compare against the claim itself. Its exact rate exceeds $142660419/50000000=2.85320838$. The saving against even this rounded-down number is $0.0023199999$.

We keep the signed machine program construction and the recursive scheduling framework of [2]. Sections 2–4 give a different proof of the seven difficult price bounds it needs, including the new root price. Section 5 shows why that gain survives every other leading cost. Section 6 gives the exact machine proof interface and reproduction details. The use of angular information here is related to recent rank proofs for 3SUM [7–9]. The incidence tensor, its coefficient table and the two-parameter change in the recursion are specific to the shared-row program.

## 2. The interface with sparse listing

Here is the role of the sparse product. To refine a minimum one bit at a time, the previous minima identify a pool of relevant intermediate indices. Work modulo short moduli, count matches by matrix products, and find the comparatively few false matches to subtract. Listing these matches requires recovering the intermediate indices themselves. In Liu's method one groups indices into buckets and reads three moments. An empty bucket has zero count. In a nonempty bucket with $N$ indices and moments $S_1,S_2$, the identity $NS_2=S_1^2$ certifies that all contributing indices agree. This follows from the sum of squared pairwise differences. Multiple bucket partitions recover the sparse list.

A product row can carry several row-bucket pairs. At each requested entry, the other pairs create contributions that must be removed. Bebel's construction controls this cost by permuting bits between the row and bucket addresses and solving smaller correction problems, with different plans for different amounts of overlap. The key remaining multiplication is sparse. A coefficient table specifies which input pairs contribute to which outputs. We exploit the fact that **one auxiliary site holds that entire table**, so the same choice of its location applies to both shared labels and the private output label. For algorithmic details see [4, §§2–4 and Appendix A] and [2, `M37`, `M40`, `M72`, `M119`, `M126`]. Numbered modules in this paper refer to the submitted source derived from [2] unless specified otherwise.

### The incidence tensor

Write $\ell,w,r,m,d$ for nonnegative rational rates with $d\le\min(r,m)$, $r\le\ell$ and $m\le w$. For a block length $N$ form six independent labels. A rate $a$ means alphabet size $2^{\lfloor Na\rfloor}$.

| Label | $BC$ | $AB$ | $AC$ | $ACU$ | $ABU$ | $CU$ |
|---|---:|---:|---:|---:|---:|---:|
| Rate | $1$ | $w-m$ | $\ell-r$ | $r-d$ | $m$ | $d$ |

Each name lists the sites receiving a copy. For a tuple $x$ of all six labels write $x_S$ for the subtuple visible to site $S$. Let $\phi$ be any table of rational numbers indexed by the alphabet of $x_U$. Define
$$
 T_\phi=\sum_x \phi(x_U)\, e_{x_A}\otimes e_{x_B}\otimes e_{x_C}.
 \tag{2}
$$
The table can depend on $N$. The coordinates of the three displayed basis vectors determine all six labels. Thus every entry of the array equals the specified table value when every shared coordinate matches, and is zero otherwise. This is exactly `shareTensor` with `ShareDims.ofAxes` in [2]. The row and middle rates of the three visible legs are encoded in the dimensions above. In particular the three leg sizes are at most $2^{N(\ell+w-d)},2^{N(1+w)},2^{N(1+\ell)}$ respectively.

The required price $P$ means
$$
 \widetilde R_{\mathbb Q}(T_\phi)\le 2^{NP}\qquad\text{for every }N,\phi.
 \tag{3}
$$
Here $\widetilde R$ is the limit of the $j$th root of ordinary tensor rank of the $j$th tensor power. The application only needs the ceiling on the right of (3) and a nonzero table. Using an average over tables would not suffice. Equally, (3) does not assert a bound for the ordinary rank of a single copy. The reduction to the machine in [2] handles this distinction.

## 3. A certificate for the sparse price

We recall the geometric inputs in the precise form needed here. The ordinary spectrum compares asymptotic rank with normalized monotone semiring homomorphisms on tensors under local linear restriction. It is enough to bound the base-two logarithm of each nonzero spectral value by $NP$. Work at one such point. In the geometric realization [5,6] the three sites occupy points $A,B,C$ of a complete CAT(0) space. One can add another site at any point $o$ without changing a tensor confined to the old sites. Prices of independent labels add. A bit shared by two sites costs their distance, a bit shared by three costs at most half their triangle perimeter, and the common bit at all three old sites costs at most one. The auxiliary site is allowed to increase the width of the enlarged configuration.

Put
$$
 x=d(A,B),\qquad y=d(A,C),\qquad z=d(B,C),\qquad
 a_o=d(o,A),\quad b_o=d(o,B),\quad c_o=d(o,C).
$$
Hereafter $d$ with no arguments denotes the last axis rate. Two geometric upper bounds will be used.

* For all positive integers $i,j,k$,
$$
 ijx+iky+jkz\ \le\ (i+j+k)^2/4.
 \tag{4}
$$
This is the rectangular support inequality of OpenAI Math [6]. Apply the product-of-three-wires formula for a matrix multiplication tensor and its rectangular exponent bound. A common scaling of the ordinary spectral logarithms by the original diagonal price, which is at most one, preserves (4). The exact specialization is `RowsPrice.matrix`.

* For $0<b\le a$ and $a^2<2b^2$ there is an $o$ with
$$
 b\,a_o+b\,b_o+a\,c_o\ \le\ \frac{2b^2}{\sqrt{4b^2-a^2}}.
 \tag{5}
$$
This is the weighted isosceles estimate from the universal rank argument [7], in the formal version `BOne.Tripod.center` from [8], with sites in order $C,A,B$. The estimate is specific to spectral geometry. In that argument one inserts a minimizing point, passes to tangent rays and compares the common diagonal with the planar configuration whose unit vectors balance with coefficients $a,b,b$. One cannot assume that the original CAT(0) triangle has the balancing angles.

Insert $o$ as site $U$ in (2). The array is a restriction of the product of the six independent labels. Contract the $U$ leg by the functional with coefficients $\phi$, leaving a scalar leg there. This gives the original array at its old price. Rounding each bit count down cannot increase the upper bound. Consequently the price divided by $N$ for $N>0$ is at most
$$
 z+(w-m)x+(\ell-r)y+
 \frac{r-d}{2}(y+a_o+c_o)+\frac{m}{2}(x+a_o+b_o)+d c_o.
$$
Write
$$
 u=m/2,\qquad v=(r+m-d)/2,\qquad t=(r+d)/2,\qquad
 L(v,u,t)=\inf_o(v a_o+u b_o+t c_o).
$$
The desired price is bounded above by
$$
 z+(w-u)x+(\ell-t)y+L(v,u,t).
 \tag{6}
$$
For $N=0$ the tensor in (2) is scalar and (3) follows directly.

### 3.1. Moving two of the weights

The minimum in (6) lets us change two weights before using (5). We state the displacement inequality of luce442 [9] with the scaling used here. Take $\sigma,u,v,t>0$ and numbers $g,h\ge\sigma+1/8$ such that $v>g$, $t\ge h$ and
$$
 \left(\frac{v^2+t^2-u^2}{2}-gh\right)^2
 \le (v^2-g^2)(t^2-h^2).
 \tag{7}
$$
Set $V(s)=\sqrt{v^2-2gs+s^2}$ and $T(s)=\sqrt{t^2-2hs+s^2}$. Then
$$
 L(v,u,t)\le \sigma y+L(V(\sigma),u,T(\sigma)).
 \tag{8}
$$
To use `Face.Glide.transfer` multiply the five coefficients and the displacement by four, so the minimum gap is $1/2$. Then divide the conclusion by four.

We include a proof to clarify why (8) is valid for the minimum. At a minimizer for $(v,u,t)$ one has
$$
 vt(a_o^2+c_o^2)+(v^2+t^2-u^2)a_oc_o\le vt y^2.
 \tag{9}
$$
Existence of the minimum follows from completeness and convexity of distance in a CAT(0) space, as in [9, `Face/Center.lean`]. If $a_oc_o=0$, (9) is an equality. Otherwise put $p_1=v/a_o$ and $p_2=t/c_o$. Using tangent upper bounds for the square roots shows that the same point minimizes $p_1 a_o^2+p_2 c_o^2+2u b_o$. This new objective increases by at least $(p_1+p_2)d(o,Y)^2$ on replacing the minimizer by $Y$. Apply the CAT(0) squared distance inequality on the geodesic to $Y$, use minimality, divide by the fraction traveled and let it decrease to zero. Take $Y$ at fraction $p_2/(p_1+p_2)$ from $A$ to $C$. With $D=d(o,Y)$ the triangle inequality yields
$$
 p_1a_o^2+p_2c_o^2+(p_1+p_2)D^2
 \le 2uD+\frac{p_1p_2}{p_1+p_2}y^2.
$$
Completing the square gives (9).

Now take a minimizer at $s\in[0,\sigma]$ with weights $V(s),u,T(s)$. Put $\alpha=a_o/V(s)$ and $\beta=c_o/T(s)$. The two-by-two matrix in (7) with diagonal $v^2-g^2,t^2-h^2$ and off-diagonal $(v^2+t^2-u^2)/2-gh$ is positive semidefinite. Its entries are unchanged if $v,t,g,h$ are replaced by $V(s),T(s),g-s,h-s$. Thus (9) implies
$$
 ((g-s)\alpha+(h-s)\beta)^2
 \le V(s)^2\alpha^2+T(s)^2\beta^2+
 (V(s)^2+T(s)^2-u^2)\alpha\beta\le y^2.
$$
At the same point and parameter $s-\eta$ the objective increases by at most $\eta y+\eta^2(\alpha+\beta)/2$, by the tangent bound for square roots. Both moving weights stay above or equal to $1/8$, and testing $o=B$ bounds the minimum by $vx+tz$. Hence $\alpha,\beta$ are uniformly bounded. Sum over a uniform partition from $\sigma$ back to zero and let the mesh tend to zero. This proves (8). It need not hold pointwise at an arbitrary chosen center.

### 3.2. Two transfers in the other direction

We can now give the sparse product bound.

**Theorem 2.** In addition to (7) and the positivity conditions of §3.1, take nonnegative values $V_*,T_*$ with
$$
 V_*^2\ge v^2-2g\sigma+\sigma^2,\qquad
 T_*^2\ge t^2-2h\sigma+\sigma^2.
$$
Choose $e,f\ge0$ and $0<b\le a$ satisfying
$$
 V_*+f\le b,\qquad u+e+f\le b,\qquad T_*+e\le a,\qquad a^2<2b^2.
 \tag{10}
$$
Suppose positive integers $i,j,k$ and $\lambda\ge0$ satisfy
$$
 w-u-f\le\lambda ij,\qquad
 \ell-t+\sigma\le\lambda ik,\qquad
 1-e\le\lambda jk.
 \tag{11}
$$
Then (3) holds for any
$$
 P\ge \lambda\frac{(i+j+k)^2}{4}
       +\frac{2b^2}{\sqrt{4b^2-a^2}} .
 \tag{12}
$$

**Proof.** By (6) and (8), every $o$ gives an upper bound
$$
 z+(w-u)x+(\ell-t+\sigma)y+V_* a_o+u b_o+T_* c_o.
$$
Move $e$ times the $BC$ distance to the legs $BO,CO$, and $f$ times the $AB$ distance to $AO,BO$, with $O=o$. Both replacements can only raise this upper bound. By (10)–(11) it is at most
$$
 \lambda(ijx+iky+jkz)+ b(a_o+b_o)+a c_o.
$$
Take the point in (5) and apply (4). This proves the spectral bound, hence (3). The quantifiers are important. We choose $o$ separately at each spectral point, while $P$ is uniform over those points and all coefficient tables. $\square$

At the seven calls below choose $e=V_*-u$. This forces the first two weights to agree after transfer, even if $f$ changes. The second transfer $f$ is then free to adjust the mix of rectangular and radial costs. Implicitly it also changes the shape ratio $a/b$. A rectangular estimate alone cannot account for the table at $U$. Using (5) on the original weights would require a more expensive enlargement of the smaller coefficients. The combination of a change of minimum, equalization and a remaining adjustable transfer is the useful feature of (12).

## 4. Seven exact certificates

All constants used by (7) and (10)–(12) are rational. The only radical left in (12) is handled by a positive rational upper bound $D$ with
$$
 4b^4\le D^2(4b^2-a^2).
 \tag{13}
$$
The first table gives rounded axes. The second compares prices on the same seven products. “Cost” uses the rational majorant $D$ in (12). “Budget” is the assigned threshold of (3).

| Product | $\ell$ | $w$ | $r$ | $m$ | $d$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Root | 1.176349 | .761711 | 1.172413 | .441552 | .267168 |
| F1a | 1.164055 | .763336 | 1.158808 | .441422 | .260645 |
| F1b | 1.130248 | .750164 | 1.120179 | .421061 | .247715 |
| F2a | 1.167084 | .764172 | 1.157025 | .436748 | .265091 |
| F2b | 1.164287 | .768700 | 1.150696 | .436414 | .265211 |
| F3a | 1.179601 | .758182 | 1.165038 | .411655 | .267043 |
| F4b | 1.005184 | .724158 | .981214 | .346633 | .248573 |

| Product | Cost | Budget |
| --- | ---: | ---: |
| Root | 2.197984016 | 2.197985068 |
| F1a | 2.188458002 | 2.193200242 |
| F1b | 2.155283260 | 2.159921152 |
| F2a | 2.190619495 | 2.195077206 |
| F2b | 2.189591586 | 2.194111128 |
| F3a | 2.199156205 | 2.202760691 |
| F4b | 2.033414021 | 2.036137700 |

For clarity we give the complete root data here. The six rates are
$$
\begin{aligned}
(\ell,w,r,m,d,P)=\frac1{4\cdot10^{19}}\big(&47053966110242990861,\ 30468428252380774861,\\
 &46896536870157456000,\ 17662074265495888000,\\
 &10686731508615240000,\ 87919402702242990861\big).
\end{aligned}
$$
Use the following terminating decimals exactly.
$$
\begin{aligned}
 \sigma&=.3611293,& g&=.6514427234855727,& h&=.7186933728130662,\\
 V_*&=.3367043144914,& T_*&=.3597648907286,\\
 e&=.1159283861727014,& f&=.0255463,\\
 b&=.3622506144914,& a&=.4756932769013014,& D&=.480275366255,\\
 i&=4214267666,& j&=4556403235,& k&=7228943944,\\
 \lambda&=26840489854373/10^{33}.
\end{aligned}
$$
The determinant in (7) has slack greater than $2.2\cdot10^{-9}$. The rectangular term is less than $1.717708649685$. Together the two terms leave a margin over $10^{-6}$ against the assigned price. A test lowering the latter by $2\cdot10^{-6}$ fails for this certificate.

For the six child instances the exact data are `SHAPES` and `CERTS` in the accompanying `check.py`. In order after the shape the fields are $\sigma,g,h,V_*,T_*,e,f,a,b,D,i,j,k,\lambda$. Verification consists of a fixed list of rational operations. Form $u,v,t$, check the positivity and gap constraints, check
$$
 4(v^2-g^2)(t^2-h^2)-(v^2+t^2-u^2-2gh)^2\ge0,
$$
then the two square bounds, (10), (11), (13) and $4D+\lambda(i+j+k)^2\le4P$. All six child margins exceed $0.00272$. The exact product list in the machine proof is identified by `Price/Keys.lean`, not by a decimal comparison. The other 64 child calls keep Bebel's six-cone estimates [2, `M162`, `sr2pfCalls_chk`].

## 5. Passing the saving to the root algorithm

Use base-two log rates for all parameters in the shared-row construction [2]. We detail the change to the cost proof because the product bound alone would still leave a visit cost and a correction cost at the old exponent.

### 5.1. What changes in the schedule

Denote the root parameters in `M72`, `srCert2Primary` by $k_0,y_0,t_0,z_0,x_f,v_y,v_t,\rho$. These names are local to the schedule. The symbols $k_0,t_0$ have no connection to the integer indices and leg weights in (7)–(12). The modulus rate, child scale and old planning target are
$$
 p=.3198591548,\qquad c=.997005,\qquad R_0=2.8532298.
$$
The order parameter $p$, child scale $c$, all mask types and weights, both moment powers, all child plans and $R_0$ remain as in [2]. Starting at the old pair
$$
 k_0=.1730675348,\qquad
 z_0=4582833848477009139/(4\cdot10^{19}),
$$
take
$$
 \delta=.00232,\qquad K=k_0-\delta,\qquad Z=z_0-\delta.
 \tag{14}
$$
In the notation of `check.py` the unchanged values are
$$
\begin{aligned}
 y_0&=.0082591764,&t_0&=.002994981,& x_f&=.0493137955047803,\\
 v_y&=.0058882172111723,& v_t&=.00299498,& \rho&=.1161865762060636 .
\end{aligned}
$$

For a mask family on 17 positions with a set $I$ of marked positions given weight $a_I$, let its source and target counts be $\sum_I a_I |I|$ and $\sum_I a_I(17-|I|)$. Use $F_s,F_t$ and $O_s,O_t$ for the two families in [2]. The count of a third type of column and the product replication rate are respectively
$$
 f_0=K-y_0-t_0-Z,\qquad
 B=1-p-K+Z+t_0+F_t-O_s.
$$
Both stay fixed. The root axes of (2) are [2, `M72`, `sr2LAffineLog` and the definitions of `Sr2ProductRec`]
$$
\begin{aligned}
 \ell&=1-t_0+O_s-F_t-Z,& w&=p+O_s+K-Z-t_0,\\
 r&=O_t+O_s-\rho,& m&=O_s+x_f+v_y,& d&=O_s-\rho-v_t.
\end{aligned}
\tag{15}
$$
Only $\ell$ increases, by exactly $\delta$. The new axes are the first row of §4. In terms of the six labels of §2 only $AC$ becomes larger.

Assign $P=P_{\rm old}-\delta$ where $P_{\rm old}=88012202702242990861/(4\cdot10^{19})$. This is feasible by §4, even for the larger shape. In the schedule the primary product is charged $B+p+P$, the visits $3-p+K$. Thus
$$
 B+p+P=3-p+K=2.85088838=:R .
 \tag{16}
$$
Both costs fall by $\delta$. In particular, one must pay for the longer axis before taking any saving in (16).

### 5.2. Corrections and tails

In [2, `M72`, `sr2LGains`] the two overlap estimates use powers
$$
 q_1=.681378367762,\qquad q_2=.4569599801 .
$$
Write $J_H(q)$ and $S_H(q)$ for the joint and separate estimates on mask family $H$. These are the weighted logarithmic estimates on a common permutation and on separate permutations, respectively. They depend only on that family, the specified trial vector and $q$. At $q_1$ form
$$
\begin{aligned}
 H_1=\min\{&S_O+\min(S_F,J_F+y_0),\\
  &v_t+\min(J_O,\rho+x_f)+\min(S_F+v_y,J_F+y_0)\}.
\end{aligned}
$$
At $q_2$ use $H_2=\min(S_O,v_t+\min(J_O,\rho))$. The two gains at the root are
$$
 G_1=H_1-K,\qquad G_2=H_2-Z-t_0.
$$
Both increase by exactly $\delta$, since the two $H_j$ are unchanged. This also holds for one-sided rational estimates obtained with unchanged trial vectors.

The intervals of [2] have charged right endpoints
$$
 .03105,\quad .04455,\quad .094575,\quad
 .204899697,\quad .285937,\quad .316 .
$$
For each interval let $D_I(x)$ be its affine interpolation of the child savings, extended from the two anchor points of that family. The charged interval lies inside the anchor interval. They can differ. In particular the fourth family uses a right anchor at $.205446$ and the fifth uses a left anchor at $.204878$.

By `sr2LMomentLog` the exponent for that interval and power $q_j$ is the maximum, over its two charged endpoints, of
$$
 3-G_j-c(D_I(x)-q_jx).
 \tag{17}
$$
The tail has rate $3-G_j-c\cdot.316(1-q_j)$. All 24 correction terms and both tails therefore fall by exactly $\delta$. Together with (16), these are 28 charges that move in lockstep. The unchanged outer rates $3-p=2.6801408452$ and $9/4+3p/2=2.7297887322$ are both smaller than $R$.

For an exact arithmetic check of (17), the accompanying script gives the masks `F` and `O` as binary integers specifying subsets of $\mathbb Z/17$, with rational weights. For a family of total mass $M$ and trial vector $z_I>0$, put
$$
 \Theta(I,J;q)=\mathbb E_{a,b}\,2^{-q|(aJ+b)\setminus I|}.
$$
Use uniform $a\ne0$ and $b$ for the separate estimate, and fix $a=1$ for the joint estimate $\Theta_1$. The quantities to bound below are
$$
\begin{aligned}
 J_H(q)&=\sum_I a_I\log_2\frac1{\Theta_1(I,I;q)},\\
 S_H(q)&=\sum_I a_I\log_2
   \frac{z_I M}{\sum_J a_J z_J\Theta(I,J;q)} .
\end{aligned}
$$
The script enumerates the 17 translations or 272 affine maps directly on sets. For $1\le x\le2$ use $\xi=(x-1)/(x+1)$. Keep terms through $\xi^{73}$ in $2\sum_{s\ge0}\xi^{2s+1}/(2s+1)$ for $\log x$, bounding the remaining tail by $2\xi^{75}/(75(1-\xi^2))$. Normalize other arguments by powers of two. For $2^{-q}$ invert a positive Taylor lower bound through degree 31 for $\exp(q\log2)$. Rounding every subsequent power upwards preserves the direction required for $\Theta$. The resulting lower bounds on $G_1,G_2$ exceed $.04978126876549,.00393572899413$ respectively. Using the full rational bounds gives a minimum margin above $10^{-12}$ for the first power and zero for the second against $R$. One must allow equality before the implementation overhead is added.

### 5.3. Remaining inequalities and rounding

We check that (14) preserves the hypotheses of this use of the schedule. In `sr2LStateLog` the positive state margins involving $K$ are $K$ and $p-(3-R_0)-K$. The latter becomes $.00234142$. The column constraints involving $Z$ improve or are unchanged, except for positivity of $Z$, which remains above $.112$. All occurrences of $f_0$ are unchanged. The exact product identity reads
$$
 B+p+\ell+1=3-K,
$$
and the unchanged sparse middle and output parameters satisfy $r\le\ell$, $0<d<\min(r,m)$ and $m<w$. The output still fits, with $P-\ell-1=.0216359148$. The product guard $K-(3-R_0)$ is $.0239773348$ and $\ell+1+K-(3-R_0)-P=.00234142$. The remaining root extension and column inequalities are unchanged. Three small margins are
$$
 (1-c)-t_0=19\cdot10^{-9},\qquad
 c\cdot.00528+1-c-y_0=10^{-8},\qquad
 t_0-v_t=10^{-9}.
$$
Keeping $p$ fixed is helpful. The largest child order parameter $.32082$ satisfies $p-c\cdot.32082=1.07\cdot10^{-8}$.

This accounts for the state, affine, product and moment terms in `sr2LRootLog`. The six family checks and their order and cover conditions have exactly the old input data. Only the proofs of the six exceptional child product prices have changed. This is why the planning reference $R_0$ is retained. It is not the exponent asserted for the root solver. A historical numerical comment in `M39` next to `srBillMargin` refers to an older tuning. The actual difference $R_0-R$ here is $.00234142$.

One local step count in `M187`, `sr2h2ld_exps`, uses a coarser gain bound. Replace the old floor $.0467$ by $.0492$ for the first power and retain zero for the second. Besides the visit term and $11/5$, the two local exponents there are bounded above by
$$
 3+1.2\cdot10^{-7}-c\cdot.316(1-q_j)-g_j,
 \qquad(g_1,g_2)=(.0492,0).
$$
Indeed the additional small terms in that lemma are below $1.2\cdot10^{-7}$ including the factors of $10^{-92}$ on the lower bounds. The resulting numbers are below $2.850418$ and $2.828914$ respectively. This also explains why it would be insufficient simply to replace the integer numerators for the two parameters.

### 5.4. Returning to the machine

The step from price to a program uses the full machine reduction of [2]. We specify the interfaces to make the dependence on that substantial prior result explicit.

1. The solver uses `Sr2CapBridgeOK` for the exceptional children and `Sr2PrimaryPriceOK` for the root. Each is a statement about actual entries of the schedule, including the axes and the price. `RowsPrice.rank` proves (3) in the rational rank definition used by this solver. `RowsPrice.geometry` provides the two interfaces using the seven exact keys. The 64 remaining calls use `sr2sk_sixConeOK_done`.
2. The four low and two high child plans give `SrChildListRate2` in `M379`. With (14) and these checks, `sr2sk_planFactory_done` in `M377` gives a valid recursive plan using the rounding proof in [2]. The factory theorem in `M198` then supplies a fast root solver. These statements include the programs, their correctness and the step bounds. In particular the rank estimates are used through the incidence-product implementation, never as unit-cost operations.
3. The rate passed to the modular list solver by `sr2f_rate_of_rootSolver` in `M119` is
$$
 R_* = R + 253/10^{94}.
$$
Here we use the existing implementation allowances in [2, `M39`, ceiling specification] for rounding, sizes and the other lower order terms. The theorem `sr2oMain_AERate` in `M123` combines the modular lists with the two outer rates in §5.2 by taking the maximum. Both are below $R_*$. The final conversion `apsp_of_AERate` in `M38` works at any rational exponent strictly larger than that maximum. The challenge power bound therefore holds at $R+10^{-10}=28508883801/10000000000$. This proves Theorem 1. $\square$

## 6. Reproduction and limits

We submitted the [full Lean proof](https://github.com/phyous/apsp-28508883801-lean/tree/9f4eeb0772dae14d3840a7ec983886d1714d89a6) of the bound $2.8508883801$ to [Big O Speedrun, issue 475](https://github.com/bigospeedrun/verifier/issues/475) on January 1, 2027 at 11:32 UTC. The local replay passed. External verification was pending at submission.

The complete source uses pinned Lean 4.33.1 and [mathlib at 0df444a3](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). Its target is `Race.bound` in `Submission.lean`. The altered scheduler assumes the two price interfaces via `SparseGeometry`. The top proof supplies an explicit instance before invoking the algorithm, so there is no price hypothesis on the answer. Build the module with `lake build Submission` and replay with `lake env leanchecker --fresh Submission` in the pinned environment. The new code under `Submission/Price` gives the six-label construction, the rank comparison, the two geometric transfers and the matching of the exact rational checks to the schedule. Earlier implementations of OpenAI's geometry in the scheduler occupy a separate namespace from the geometric library used for (12).

The two small files included with this article have narrower scope.

* `python3 check.py` checks all $16{,}384$ basis coefficients of the four-leg tensor with binary labels, the seven price certificates, three deliberately perturbed instances, the mask estimates, all 28 moving charges, the tight guards and the final ceiling.
* `formal/Sparserows.lean` uses only the standard library. It checks the seven certificates by integer arithmetic, the common change of exponents and the endpoint inequality. It does not formalize the geometric or machine theorems.

These results concern a deterministic worst-case asymptotic bound with polynomially bounded integer weights. They do not by themselves improve Liu's real-weight algorithms, which require additional subroutines with their own rates. We do not claim that (12) is optimal, that the constants are practical or that the result has been independently accepted by the competition.

## References

1. [Big O Speedrun, deterministic APSP](https://bigospeedrun.com/apsp). [Canonical Lean statement](https://github.com/bigospeedrun/verifier/blob/main/challenges/3sum-apsp/EndStatement.lean), `Problem.SolvedInTime` and `APSP`, from Anthropic's formalization of [3], revision `e1a4e6508154ea59f030480661590a9fe3018011`.
2. Joseph Bebel. [Shared rows for deterministic integer APSP](https://github.com/bigospeedrun/verifier/tree/39b3e04ab534491b3eee0b3f69ad699f553306d1/submissions/apsp/josephbebel-apsp-shared-rows), revision `39b3e04`. [PR 444](https://github.com/bigospeedrun/verifier/pull/444) and [issue 470](https://github.com/bigospeedrun/verifier/issues/470). See the numbered modules identified throughout and the inherited credits in `Submission.lean`.
3. Josh Alman and Virginia Vassilevska Williams. [Truly Subquadratic 3SUM and Truly Subcubic APSP via Triangles in Sparse Lopsided Graphs](https://arxiv.org/abs/2610.06783), Theorems 19 and 22.
4. Yilin Liu. [Min-plus products via sparse modular listing](https://hexagonmath.org/2612.01673v1), Theorems 1.1 and 3.1, Corollary 10.1, Appendices A and B.
5. Huanyi Zhou. [Asymptotic Spectral Geometry and the Complexity of Tensors](https://arxiv.org/abs/2611.38525v3), Theorems 2.15 and 3.15 and §3.1.
6. OpenAI Math. [Formal mathematical source](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676), including the spectral comparison and rectangular estimates. For the exact Lean formulations used here see [`Rectangle.discrete_bound`](https://github.com/phyous/3sum-18145806374-lean/blob/fe58bb7e828cc63b16175df28337ac91d8c407ff/Submission/OAI/LinearAlgebra/MatrixExponent/UpperBound.lean) and the adjoining `SpectralBooks` modules.
7. Josh Alman, Austin Conner, Mateusz Michałek and Virginia Vassilevska Williams. [The sharp universal exponent for asymptotic tensor rank](https://hexagonmath.org/2612.05793v1), Theorems 1.2 and 2.2 and the comparison in the proof of Theorem 1.2.
8. Chang Xu. [Deterministic All-Target Integer 3SUM on the Word RAM via Rectangular Tensor Rank](https://hexagonmath.org/2612.05326v2). [Formalization](https://github.com/LamKappa/3sum-word-ram-speedrun/tree/58aadcbcb28a2ff72d33ae28bf82279ec9942396), especially `BOne` and `Word3`.
9. luce442. [3SUM in time exponent 363081/200000](https://github.com/luce442/3sum-1815405-lean/tree/987ed7abddd8d01bc0e2fe80edc537b3b5a8c904), `Submission/Face/Glide.lean` and `Center.lean`. The geometric dependency was imported via [the 3SUM source at fe58bb7](https://github.com/phyous/3sum-18145806374-lean/tree/fe58bb7e828cc63b16175df28337ac91d8c407ff), which also credits the intervening work of [Ben Coverston](https://github.com/bcoverston/3sum-1815378547-lean/tree/45c4735e8f78f22d349e00708c125da1e58b3743).
