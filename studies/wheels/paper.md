## Abstract

OpenAI's 35-vertex counterexample to Sidorenko's conjecture uses a joint moment formula for rank-half symmetric matrices over finite fields. We prove that the least positive even matrix size at which that formula holds for all prescribed incidence sets and signs is **12**. At size 10 even the leading coefficient fails, by a factor of at least 2,048 for one moment. At size 12 we prove an $O(q^{-1})$ bound for the full unsigned singular term, using the local estimates of the original paper. The new step recovers the cost of closing a path of intersections inside a single Lagrangian. A positive comparison of transition matrices on Grassmannians permits a spectral bound on this closing probability. An integer certificate combines 44 choices of exposure order. The result concerns the matrix size for one fixed incidence system. It gives neither an explicit field size nor an optimal host graph.

## 1. The moment and the obstruction

Label thirteen points by $0,\ldots,12$, abbreviated $0,\ldots,9,A,B,C$. The following list gives the faces in order, starting at index zero, from Table 1 of [1].

```text
013 019 023 029 13A 17A 17C 19C 234 249 34B
3AB 489 48B 567 56B 57A 5AB 67C 68B 68C 89C
```

There are 66 incidences $(i,j)$ of points with faces and 33 unordered pairs $e$ of points that occur together. Each such pair occurs in exactly two faces. Write $U_e$ for the four incidences between its two endpoints and those two faces. The bipartite incidence graph $H$ has 35 vertices.

Fix $D=2r>0$. Work over $\mathbb F_q$, with $q$ tending to infinity through odd primes. Put $b(a)=a(a+1)/2$. Let $S_D$ be the space of symmetric $D$ by $D$ matrices. Give a rank-$r$ matrix the sign of its nondegenerate quotient form, meaning the quadratic character of its determinant. Write $p_\xi$ for the probability that a uniform matrix has rank $r$ and sign $\xi$. Let $K_\xi$ be the indicator of that event divided by $p_\xi$. Draw all $X_i,Y_j$ independently and uniformly in $S_D$.

**Theorem 1.** The least positive even $D$ for which the following assertion holds is $12$. For every subset $B$ of the incidences and assignment $\xi_\kappa\in\{1,-1\}$ to $\kappa\in B$,
$$
 \mathbb E\prod_{(i,j)\in B}K_{\xi_{ij}}(X_i-Y_j)
 =
 \prod_{e:\ U_e\subseteq B}
 \left(1+\prod_{\kappa\in U_e}\xi_\kappa\right)+o(1).
 \tag{1}
$$
The same least size applies with all differences reversed.

This is the assertion of [1, Lemma 3.1, (3.2)–(3.4)] at a single dimension. It is sufficient for the construction in [1, §3] at that dimension. The construction gives some finite simple graph $G$ for which $t(H,G)<p(G)^{66}$, where $t$ is homomorphism density and $p$ is edge density. That counterexample is due to OpenAI. Our question is how small the underlying matrices can be while retaining (1). Here we certify a single working size and exclude every smaller allowed size. We do not need monotonicity in $D$.

**Necessity.** Activate all incidences with signs $+1$. The right side tends to $2^{33}$. Restrict the nonnegative expectation to $X_0=\cdots=X_{12}$. Conditional on this event, all 22 differences against the separate $Y_j$ are independent uniform matrices. Within each face the three differences coincide. The restricted contribution is exactly
$$
 q^{-12 b(2r)}p_+^{-44}.
 \tag{2}
$$
The rank-$r$ probability is asymptotic to $q^{-b(r)}$. Indeed choose an $r$-space as radical, with $(1+o(1))q^{r^2}$ choices by the Gaussian coefficient, then a nonsingular form on the quotient, with $(1+o(1))q^{b(r)}$ choices by the determinant polynomial. Divide by $q^{b(2r)}$. For $1\le r<5$, using $p_+$ at most the rank probability, (2) grows at least as a constant times
$$
 q^{44b(r)-12b(2r)}=q^{2r(5-r)}.
$$
At $r=5$ multiplication by a nonsquare exchanges the two sign classes bijectively. Therefore (2) tends to $2^{44}$. This alone exceeds the proposed limit by a factor $2^{11}$. The identical restriction works for reversed differences. This proves the lower bound for the signed statement itself.

### The positive direction and its sources

OpenAI proves (1) at all sufficiently large even dimensions. The large-dimension arguments of [1, §7] have several separate requirements. In particular, 1,642 is a sufficient size for one residual estimate. Improvements to that estimate [2] need not give full dimensions. The Erebos Labs release [3] gives a different quantitative treatment reaching a sufficient size 600 and explicit host parameters under its stated analytic inputs. Our calculation bypasses the separation of small-slack cases used in [1, §7]. We use no proposed improvement to those residual estimates.

We recall precisely the earlier results used here. In a symplectic space of dimension $2D$, let $\mathcal L$ be the set of Lagrangians, the totally isotropic $D$-spaces. For independent uniform $L,M\in\mathcal L$ define
$$
 \pi_h=\Pr(\dim(L\cap M)=h),\qquad
 J(L,M)=\frac{\mathbf 1_{\dim(L\cap M)=r}}{\pi_r}.
$$
Use independent uniform labels $L_i$ at points and $M_j$ at faces. An edge in the following argument means a **pair of points** in the table, as distinct from an incidence. Write $h_e$ for the dimension of the intersection at that pair, and $c_j$ for the dimension common to all three labels of a face.

**Theorem 2.** At $D=12$ and for every $B$,
$$
 \mathbb E\left[\mathbf 1_{\exists e:\ h_e>0}
       \prod_{(i,j)\in B}J(L_i,M_j)\right]=O(q^{-1}).
 \tag{3}
$$

By [1, Proposition 4.7], already valid for every even $D\ge12$, the part of (1) on which all $X_i-X_k$ on the 33 pairs are invertible has the asserted limit. Lemma 5.2 there bounds the remaining contribution by a bounded multiple of (3), via graphs of symmetric matrices. Thus Theorem 2 suffices. Negating a matrix multiplies each sign by the same character of $(-1)^r$, which disappears in all four-incidence products. This proves the reversed assertion as well.

## 2. What must be paid for a profile?

A profile specifies the 33 values $h_e$ and 22 values $c_j$. All constants below may depend on the fixed dimension. A probability bounded by $O(q^{-a})$ has cost at least $a$. Conditional on the point labels, the integrations over $M_j$ are independent. A face factor bounded by $O(q^g)$ has gain at most $g$.

Within one face suppress $j$, write its three pair dimensions $h_i=c+s_i$, and put $d=D-c$. Necessarily $s_i\ge0$ and $\sum_i s_i\le d$. The following are the pair and face inputs from [1, Lemma 5.1, Proposition 5.3, Proposition 6.3 and Lemma 6.4].

* The pair probability $\pi_h$ is asymptotic to $q^{-b(h)}$. Ordered pairs of fixed dimension form one symplectic orbit.
* The cost of the face profile is at least $C=(D+1)c+\sum_i b(s_i)$. When only a fresh third point is drawn against a fixed pair of the right dimension $h$, the cost is at least $C-b(h)$.
* With zero or one active incidence the gain is zero. With two it is bounded by $b(\lfloor h/2\rfloor)$ for their pair. With three, use the maximum of (4) below over the relaxed tuples allowed in [1, (7.7)]. If this set is empty the three-active factor vanishes.

Here is that last calculation in full for reproducibility. Take nonnegative integers $u,p_i,t_i,v$ satisfying
$$
\begin{gathered}
 0\le u\le c,\quad \delta=2u-c,\quad p_i+t_i=s_i,\quad
 t_i,v\le p_i+\delta,\\
 P=\sum_i p_i,\qquad w=(d-3\delta)/2-P+v\ge0.
\end{gathered}
$$
A possible three-active gain in [1, (6.17)] is
$$
 g=(r+c+1)u-2u^2 + \sum_i\big(b(s_i)-p_i^2-b(t_i)\big)
       -\delta P-vw+b(v).
 \tag{4}
$$
We maximize over these tuples and the lower-activity bounds, including zero, to obtain $g_j$. Allowing tuples that do not arise and making separate choices of activity at every face only enlarges the estimate. A direct substitution with $z_i=2p_i-t_i$ gives
$$
\begin{aligned}
 6C-2\sum_i b(h_i)-12g
 &=3\big(c(d+\delta-1)-\delta(d+2)+2\delta^2\big)\\
 &\quad+\sum_i\big(2z_i(z_i-1)+12\delta p_i-2cs_i\big)
    +12(vw-b(v)).
\end{aligned}\tag{5}
$$
This is [1, (7.8)] multiplied by 12. For fixed $w_0=w-v$, the last parenthesis is $v(2w_0+v-1)/2$ and its forward difference is $w_0+v$. Its minimum occurs at the smallest feasible $v=\max(0,-w_0)$ if this satisfies the upper bounds. One checker takes this shortcut. Another uses (4) directly for every allowed $v$.

It remains to prove that every singular profile costs at least $1+\sum_j g_j$. The number of profiles is bounded independently of $q$.

## 3. The extra constraint in a cycle of faces

Choose a set $S$ of eleven faces covering all thirteen points, such that their adjacency graph under shared pairs is a tree. Write $I(S)$ for the pairs in two chosen faces. Expose in parent-first order. After the first triple each face can introduce at most one new point, so it must introduce exactly one. As in [1, Proposition 7.1], the cost of the profiles in $S$ is at least
$$
 B_S=\sum_{j\in S} C_j-\sum_{e\in I(S)} b(h_e).
 \tag{6}
$$

Suppose a selected point $v$ has six incident faces forming a cycle, of which $S$ contains five. Start with those five in their path order. Around $v$ label the neighboring points by $1,\ldots,6$ locally so the omitted face is $(v,6,1)$. Write $V=L_v$, $U_i=V\cap L_i$ and $x_i=\dim U_i$. With cyclic indices let $a_i$ be the prescribed common dimension in the face $(v,i,i+1)$. For feasible profiles put
$$
\begin{aligned}
 k_i &= a_i(D-x_i-x_{i+1}+a_i),\\
 \psi_i &= \max_{0\le t\le \min(a_i,D-x_i,D-x_{i+1})}
 \left(\frac{t(D-t)}6-\frac t2(x_i+x_{i+1}-2a_i)\right)
\end{aligned}
\tag{7}
$$
where $t$ is integral.

**Lemma 3.** The full profile has cost at least
$$
 B_S+k_6-\sum_{i=1}^6\psi_i.
 \tag{8}
$$
In fact, it has cost at least the ceiling of this expression.

**Proof.** Work first conditional on $V$ and the profiles **in $S$ only**. We claim that $U_1$ is uniform among $x_1$-spaces in $V$, and that the next step from $U_i$ is uniform among $x_{i+1}$-spaces in $V$ meeting it in dimension $a_i$. This claim includes conditioning on the rim dimensions of the exposed faces.

To see it, hold the pair $(V,L_i)$ fixed. Choose symplectic coordinates $V\oplus V^*$ with $L_i=U_i\oplus\operatorname{ann}(U_i)$. Such coordinates follow by taking a basis of $U_i$, complementary dual bases in the transverse quotients in $U_i^\perp/U_i$, and dual partners to the basis of $U_i$. Every automorphism of $V$ preserving $U_i$ then extends by its inverse transpose to an automorphism fixing the pair. This group acts transitively on the proposed $U_{i+1}$ by adapted bases and preserves the rim condition on $L_i,L_{i+1}$. The new label was independent and uniform. Hence, when the profile is possible, the conditional distribution is as claimed. Transitivity on the first subspace proves the initial assertion. Later attachments do not tilt these laws. Indeed, their conditional probabilities, integrated in reverse tree order, depend only on the dimension of the attaching pair, already fixed. This uses the pair transitivity in §2 at each attachment.

Write $P_i$ for these row-stochastic matrices, defining $P_6$ by the same prescription for the omitted face. To upper bound the full profile probability, impose the missing intersection dimension alone, discarding the missing rim condition and any further constraints outside $S$. With $x=x_6,y=x_1,a=a_6$, the probability that a fresh uniform $y$-space meets a fixed $x$-space in dimension $a$ is
$$
 p=\frac{\genfrac{[}{]}{0pt}{}{x}{a}_q\genfrac{[}{]}{0pt}{}{D-x}{y-a}_q q^{(x-a)(y-a)}}
              {\genfrac{[}{]}{0pt}{}{D}{y}_q}
   \asymp q^{-k_6}.
$$
Here $\genfrac{[}{]}{0pt}{}{n}{k}_q$ counts $k$-spaces in dimension $n$. Choose the intersection, the image modulo the $x$-space, and the linear map back into it modulo the intersection. Infeasible profiles contribute zero throughout. Since a nonzero entry of $P_6$ equals $1/(p\genfrac{[}{]}{0pt}{}{D}{y}_q)$, the actual conditional probability of closing is exactly
$$
 p\,\operatorname{tr}(P_1P_2\cdots P_6).
 \tag{9}
$$
The trace is ordinary. The initial uniform denominator has already been canceled.

For each $i$ replace $P_i$ by $Q_i$, which draws a uniform $a_i$-space inside the starting space, then a uniform $x_{i+1}$-space containing that subspace. Conditional on exact intersection this gives $P_i$. The probability of exact intersection is bounded below by a positive constant. In the quotient of dimension $n=D-a_i$, the two dimensions are $u=x_i-a_i$, $w=x_{i+1}-a_i$, with $u+w\le n$. The required probability is
$$
 q^{uw}\genfrac{[}{]}{0pt}{}{n-u}{w}_q/\genfrac{[}{]}{0pt}{}{n}{w}_q\asymp 1.
$$
Thus $P_i$ is bounded **entrywise** by a constant times $Q_i$. All entries are nonnegative. This gives an upper bound on (9) with the same replacements up to a bounded factor. The following degree cutoff is used only for $Q_i$.

### Bounding the trace

For completeness we derive the needed singular values, which are standard [4, Theorem 1.2]. Write $[j]=(q^j-1)/(q-1)$. Let $A_j$ send a function on $j$-spaces to its sum over the $j$-spaces in a given $(j+1)$-space, and $B_{j+1}=A_j^\mathsf T$ in counting measure. The diagonal counts and the unique span and intersection of adjacent $j$-spaces give
$$
 B_{j+1}A_j-A_{j-1}B_j=([D-j]-[j])I.
$$
Take the nonexistent lower map to be zero. Lift $\ker B_t$ successively by the $A$'s. On its lift to level $j$, induction in the displayed identity gives the eigenvalue of $B_{j+1}A_j$ as
$$
 \sum_{a=t}^j([D-a]-[a])=q^t[j+1-t][D-j-t].
$$
At each level the image from below and the new kernel are orthogonal complements. Different lifts stay orthogonal by the scalar formula. There are no new kernels above half dimension, since the commutator there makes $A_{j-1}B_j$ positive definite. A lift of degree $t$ ends at $D-t$. Its dimension is bounded by $\genfrac{[}{]}{0pt}{}{D}{t}_q=O(q^{t(D-t)})$.

Under uniform measures the two adjacent averaging maps are adjoint. Their squared singular value on degree $t$ is
$$
 \frac{q^t[j+1-t][D-j-t]}{[j+1][D-j]}=O(q^{-t})
$$
when the lift survives. Longer uniform inclusions factor into adjacent ones by flag symmetry. Hence $Q_i$ acts between the matching degree spaces with norm
$O(q^{-t(x_i+x_{i+1}-2a_i)/2})$. The action vanishes unless $t\le\min(a_i,D-x_i,D-x_{i+1})$. On each degree use dimension times operator norm to bound the trace of the product. Its total exponent is at most
$$
 A=\max_{t\text{ surviving all six}}
 \left[t(D-t)-t\sum_i(x_i-a_i)\right]\le\sum_i\psi_i.
 \tag{10}
$$
The inequality splits a single degree into six separate maximizations. The common maximum $A$ is an integer, as are $k_6$ and $B_S$. Multiplying the probability in (6) by (9) gives cost at least $B_S+k_6-A$. This proves both assertions. $\square$

## 4. A finite certificate at dimension twelve

Use $D=12$ throughout this section. A row $(w,S,v)$ of `certificate.json` has positive integer weight $w$, a set $S$ as in (6) and a marked point $v$ as in Lemma 3. There are 44 rows of total weight 240. For clarity, the first row has weight 3,
$$
 S=\{0,2,4,5,6,8,9,11,12,14,18\},\qquad v=3 .
$$
The links at the marked points are single cycles of size six, and each row omits exactly one incident face. We will use the **average of costs**, without treating the rows as independent events. If one row gives sufficient cost, the full profile is bounded by that row.

### How the calculations separate

Write $f_j$ for total weight using face $j$, $i_e$ for total weight using both faces at $e$, $w_v$ for weight marking $v$ and $o_{jv}$ for weight marking $v$ with $j$ its omitted face. The nonzero $w_v$ for $v=1,3,9,11$ are respectively $41,48,55,96$. For any incidence $v\in j$ with $w_v>0$, compute $k_{jv}$ and $\psi_{jv}$ from (7) using $a=c_j$ and the dimensions of the two pairs containing $v$ in $j$.

Consider the weighted average of (8) minus $\sum_j g_j$, in units $1/2880$. Each term $12i_e b(h_e)$ to be subtracted belongs jointly to two faces. Split it as $d_{je}(h_e)+d_{j'e}(h_e)$. Payments can be negative. The file orders pairs $e$ lexicographically by the two **face indices** $j<j'$ meeting there. Each payment row gives $d_{je}(1),\ldots,d_{je}(12)$ for the lower face index. Set $d_{je}(0)=0$ and use the complementary amount on the other face. Thus the quantity to check is a sum of local integers
$$
\begin{aligned}
 L_j={}&12 f_j C_j-2880g_j-\sum_{e\subset j} d_{je}(h_e)\\
       &+\sum_{v\in j:\ w_v>0}
        (12o_{jv} k_{jv}-12w_v\psi_{jv}).
\end{aligned}\tag{11}
$$
All arguments of (11) are known from the face profile alone. The coefficients $12\psi$ are integers. The factor 12 in front of the unaveraged terms accounts for this scale.

**Lemma 4 (finite calculation).** All $L_j\ge0$. Unless the profile satisfies one of
$$
 \begin{array}{ll}
 \mathrm{I}.&c=1,\quad h=(1,1,1),\\
 \mathrm{II}.&c=0,\quad h\in\{0,2\}^3 ,
 \end{array}
$$
we have $L_j\ge29$. In case I at all faces, the sum of $L_j$ is 2,880. In case II, $g_j$ is the number of entries equal to two. For every pair $e$ shared by faces $j,j'$,
$$
 3(f_j+f_{j'}-i_e)\ge480.
 \tag{12}
$$
The equality pairs form a forest on the points.

**Verification.** The data and two integer verifiers accompany this proof. Here is pseudocode specifying the exhaustive calculation. Values of $c,s_1,s_2,s_3$ range over weak compositions of at most 12, in a fixed order of pairs. There are $\binom{16}{4}=1820$ choices.

```
Check the weight, tree, link and coverage conditions on each row
Accumulate f, i, w and o from the rows
For c, s1, s2, s3 with total at most 12
    h = (c+s1, c+s2, c+s3)
    g = b(floor(max(h)/2))
    For u from 0 to c and each pi from 0 to si
        delta = 2u-c and ti = si-pi
        Skip if any ti exceeds pi+delta
        For v from 0 through min(pi)+delta
            Compute w from section 2 and skip if negative
            Update g with the larger of g and (4)
    For every face, test (11) and the exceptional cases
Test (12) on the 33 pairs and delete leaves of the equality graph
```

In this pseudocode $w$ inside the loop is the local integer in §2. The tests give 21,441 feasible three-active tuples in the relaxed calculation. Among the 40,040 face inequalities, 198 have exceptional input, 97 of those have zero slack, and 108 ordinary entries attain 29. The eleven equality pairs in (12), in the point notation of §1, are
$$
 02,\ 03,\ 13,\ 17,\ 19,\ 49,\ 5A,\ 67,\ 89,\ 8B,\ 9C.
$$
Deleting leaves removes all eleven. The ordinary calculation uses (5) and the least admissible $v$, while the independent verifier evaluates (4) for all $v$ and also checks (5). Both verify all signs and scales by integer comparisons. The search used linear programming to choose and round a small collection of rows and payments. The proof uses only the final integers. $\square$

### From the local tests to one strict exponent

If a nonexceptional face occurs, the weighted average is strictly positive. Some selected row therefore gives a positive difference, which rounds up to at least one by Lemma 3 and integrality of $\sum_j g_j$.

Otherwise case I propagates to every adjacent face since a shared dimension one rules out II. The face adjacency graph is connected. With case I everywhere, every row has base cost $11\cdot13-10=133$. The six $\psi$ terms sum to $11=k_6$, and $22\cdot6=132$ bounds the gain. We have the required unit of saving.

The remaining possibility has case II everywhere. Let $m$ count the pairs of dimension two, so $m>0$ for a singular profile. The gains total $2m$. There is no wheel correction, and a row has cost three times the number of such pairs touched by at least one selected face. This follows from $b(2)=3$ and the internal-pair subtraction in (6). If any of the $m$ pairs is strict in (12), the average cost exceeds $2m$, so an integer cost is at least $2m+1$.

If all are tight, keep just these $m$ pair requirements, discarding every other profile condition. They form a forest. Exposing the independent point labels from a root in each component gives probability $\pi_2^m=O(q^{-3m})$ by pair transitivity. This costs at least $2m+1$. This estimate bounds the probability of the full profile, on which the original face gain bounds still apply.

Thus every singular profile contributes $O(q^{-1})$ or less. Summing over the bounded number of profiles gives (3), completing Theorems 2 and 1. $\square$

## 5. Scope and reproduction

All estimates are for fixed dimension as $q$ grows. The positive result gives the entire family (1), including partially activated moments. It supplies no explicit prime beyond which the graph inequality holds. The negative result concerns this exact formula and these incidences. Other constructions may use other laws, graphs, or fewer required moments. The residual constant for the separate count on a restricted class of profiles is a different quantity.

Run `python3 check.py` and `python3 challenge.py` in the study directory. Both use only the standard library. With the same payments, deleting the correction in (8) produces a local minimum of $-7393/2880$. This demonstrates a failure of that shortened certificate. It does not rule out different certificates without a correction.

The separate calculation `uv run --python 3.12 incidences.py` enumerates subspaces at small $q,D$ and checks the ordinary trace normalization and incidence spectra on four-step walks. It also checks the conditional transition counts on a small symplectic space. The numerical examples test Lemma 3. The further test `python3 traces.py` inverts the subspace counts to recover exact-intersection transitions at dimension 12 and checks 8,000 sampled six-step walks over four fields. Both are finite checks. The proof of Lemma 3 for all odd primes is in §3.

The file `formal/Wheels.lean` contains `StudyWheels.traceBound` for an entrywise positive majorant on a product of rectangular matrices, `wheelSplit` for the six terms in (10), `selectSide` for the strict integer saving, and the minimization in (5). It does not formalize symplectic geometry, the singular values or the certificate enumeration.

## References

1. OpenAI. [A counterexample to Sidorenko's conjecture](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf), September 23, 2026. Table 1, §§3–7.
2. Rohan Arun. [Sidorenko template refinements](https://github.com/rohanarun/sidorenko-template-refinements), especially the scope statement and sequential counting estimate. See also the [competition's definition](https://bigospeedrun.com/other/sidorenko) of the residual constant.
3. Erebos Labs. [Sidorenko sharp relaxed coercivity, release 1.5.0](https://github.com/erebos-labs/sidorenko-sharp-coercivity/releases/tag/v1.5.0), host-parameter analysis and dependence on earlier inputs.
4. Murali K. Srinivasan. [The Goldman–Rota identity and the Grassmann scheme](https://arxiv.org/abs/1304.6244), Theorem 1.2, formula (8).
