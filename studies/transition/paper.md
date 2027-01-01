## Abstract

Fix an odd prime power $q$ and sample an $n\times T$ matrix over $\mathbb F_q$, $n$ even. Prescribe arbitrary feasible symplectic pairings of columns on a graph of degree at most $\Delta$. How much does this change the joint law of the right and left kernels as actual subspaces? For $T=n+O(1)$ the sharp worst-case total variation distance from independent uniform entries is of order $\min\{1,(T/\Delta)q^{-n+2\Delta}\}$. For $T\le n$ the exponent becomes $-T+2\Delta$. We give extensions and an obstruction on the longer side. We also treat a geometric model in which blocks of columns are bases of prescribed intersections of independent Lagrangians. At bounded graph degree and bounded intersection dimensions the sharp worst-case error there is of order $nq^{-n/2}$ near square. We obtain relative probabilities outside this window, including a competition between local coincidences and relations with distant support.

## 1. Results

Let $V=\mathbb F_q^n$ carry a nondegenerate alternating form $\langle\, ,\,\rangle$, with $n=2D$. Use $T$ column positions and let $Y:\mathbb F_q^T\to V$ be uniform, so all entries are independent and uniform. Write
$$
 R(X)=\ker X,\qquad S(X)=(\operatorname{im}X)^0\subset V^*,
 \qquad \mathcal K(X)=(R(X),S(X)).
$$
In coordinates $S(X)=\ker X^{\mathsf T}$. We compare laws of the two subspaces together, including their positions. In the uniform model, given the rank, both are independently uniform in their possible dimensions. This follows by invariance under separate changes of basis.

The field is fixed throughout. For Theorem 1 let $n,T$ grow with $T\asymp n$. A simple graph on the $T$ positions specifies which entries of the alternating Gram matrix are fixed. For each specified pair $i<j$, require $\langle Y_i,Y_j\rangle=\tau_{ij}$ for some $\tau_{ij}\in\mathbb F_q$. Let $Y_\tau$ have the conditional law, considering only feasible choices. Let $M(n,T,\Delta)$ be the supremum over graphs of maximum degree at most $\Delta$ and all such choices of the total variation distance between $\mathcal K(Y_\tau)$ and $\mathcal K(Y)$. Total variation is half the sum of absolute point-mass differences. Take $1\le\Delta<T$.

**Theorem 1.** For $T\le n$,
$$
 M(n,T,\Delta)\asymp
 \min\{1,(T/\Delta)q^{-T+2\Delta}\}.                         \tag{1}
$$
For $T\ge n$,
$$
 M(n,T,\Delta)\asymp
 \min\{1,(T/\Delta)q^{-n+2\Delta}\}                          \tag{2}
$$
in any of the following ranges.

* $T-n$ is bounded.
* $4(T-n)\le n-2\Delta$.
* $T\le3n$ and $n-2\Delta\ge T/6+\epsilon n$ for fixed $\epsilon>0$.
* $T\ge3n$ and $T\Delta\le(3/4-\epsilon)n^2$ for fixed $\epsilon>0$.

Constants may depend on $q$, the aspect ratio bounds, any specified $\epsilon$ and, in the first case of (2), the bound on $T-n$. These orders are already required by zero prescriptions. The lower bound in (2) holds throughout $T\ge n$. The upper bound cannot extend to every aspect ratio and degree. Along multiples of six with $T=4n,\ \Delta=n/3-1$ the distance can tend to one.

In particular at bounded positive degree the order is $Tq^{-\min(n,T)}$ for any fixed aspect ratio. On a square matrix the transition is at degree $n/2$. A gap tending to infinity below this value suffices even when the gap is much smaller than $\log n$.

### 1.1. A geometric source of columns

Independently assign to each vertex $i$ of a simple graph a uniform Lagrangian $L_i$ in $V$, that is, a $D$-dimensional subspace with every pairing zero. Prescribe on every edge $e=ij$ an integer $h_e\ge0$. Condition on the exact profile
$$
 \mathcal A=\{\dim(L_i\cap L_j)=h_e\text{ on every edge}\}.
$$
Other pairs are free. Choose independent uniform ordered bases of the nonzero intersections given the spaces. Place them in fixed edge order to form the $n\times T$ matrix $X$, $T=\sum_e h_e$. Assume $O(D)$ vertices, bounded maximum degree and bounded labels. The implied constants hereafter may also depend on these three bounds. The graph and the labels may change with $D$.

**Theorem 2.** The profile has positive probability for all sufficiently large $D$. When $T=2D+c$ with $c$ bounded,
$$
 d_{\rm TV}(\mathcal K(X),\mathcal K(Y))=O(Dq^{-D}).
 \tag{3}
$$
This is sharp in order in the indicated graph class, even using only unit labels and maximum degree two.

For example, for fixed nonnegative $a,b$ with $a-b=c$, put $\Phi_j=\prod_{i=1}^j(1-q^{-i})$ with $\Phi_0=1$ and use $\Phi_\infty$ for the infinite product. Then
$$
 \Pr(\dim R(X)=a,\ \dim S(X)=b)
 =q^{-ab}\frac{\Phi_\infty}{\Phi_a\Phi_b}+O(Dq^{-D}).
 \tag{4}
$$
Conditional on these dimensions, the joint law is within $O_{a,b}(Dq^{-D})$ of the product of uniform subspace laws. Indeed, the uniform probability is $q^{-ab}\Phi_T\Phi_n/(\Phi_a\Phi_b\Phi_{n-b})$ by choosing the kernel and an injection on the quotient. Its limit is classical [1]. The geometric conclusion includes the special cases $c=0$ and $c=1$.

Theorem 2 concerns a model suggested by the intersection count in the Sidorenko construction [2]. In that work the graph and $D$ are fixed and $q$ grows. A related fixed-graph analysis [3] classifies leading dependencies when $D\ge T-1$. Neither of these hypotheses describes the regime here. At $T=2D$ even the dimension deficiency has a nondegenerate limiting distribution. In Section 7 we give relative laws on the two sides of that transition.

### 1.2. Why the two errors differ

The columns incident to a vertex in the geometric model have all pairings zero. Such local equations alone would give the smaller error of Theorem 1. Conditional on the frame of columns, however, the number of Lagrangian extensions increases sharply when incident columns become dependent. The distinction is already visible on two consecutive edges. Their two lines are sampled inside a common $D$-space. Coincidence costs order $q^{-D}$ instead of order $q^{-2D}$.

The proof first counts alternating matrices of each rank on a specified set of entries. The rank bound has a prefactor depending on $T/\Delta$, essential when the allowed graph is dense. Character orthogonality then gives exact two-sided containment probabilities. On the longer side a single subspace inversion recovers both kernels. On the shorter side the alternating type of the image is visible from the left kernel even when the right kernel vanishes. Interpolating on the parity grid of possible radical dimensions retains this information.

## 2. Sparse alternating forms and containment moments

Write $F=\mathbb F_q^T$. Use the coordinate basis to view bivectors in $\bigwedge^2 F$ as alternating matrices, paired with alternating forms by summing over $i<j$. Ranks below are ordinary matrix ranks. A prescription graph gives a coordinate subspace $B\subset\bigwedge^2F$ of dimension $b$, spanned by its specified pairs. For $W\le F$, let $\pi_W$ be the quotient on bivectors induced by $F\to F/W$.

### 2.1. Counting a fixed rank

**Lemma 3.** Fix all alternating matrix entries except for pairs in a graph of maximum degree $\Delta$ on at most $T$ vertices. The number of rank-$2j$ completions, uniformly in the fixed entries, is at most
$$
 (C_q T/\Delta)^j q^{2j\Delta}.                              \tag{5}
$$

**Proof.** Use induction on $j$. There is at most one rank-zero matrix. For positive rank fix a nonzero entry as a two-row pivot. Once the two rows are known, taking the Schur complement of that nonsingular alternating block translates the remaining entries by fixed amounts. The new rank is $2j-2$. The remaining free pairs are an induced subgraph. If some fixed entry was already nonzero, use that pivot at a cost of at most $q^{2\Delta}$ choices.

Otherwise every nonzero entry occurs on a free pair. Fix a small positive $\delta$ depending only on $q$. A completion with at least $\delta^2\Delta^2$ ordered nonzero positions can be counted by trying all at most $T\Delta$ ordered pivots, then the two rows and the remaining completion. Divide by $\delta^2\Delta^2$ for the multiplicity. In a sparser nonzero completion some nonzero row has support at most $\delta\Delta$. Otherwise a nonzero row would already meet more than $\delta\Delta$ other nonzero rows, each with more than $\delta\Delta$ entries. Use a pivot in a small row. Its row has at most
$$
 \sum_{i\le\delta\Delta}\binom{\Delta}{i}(q-1)^i
 \le q^{\Delta/2}
$$
possible values. For example, bound the sum by $z^{-\delta\Delta}(1+(q-1)z)^\Delta$ for fixed small $0<z<1$, then choose $\delta$. The other row costs at most $q^\Delta$. Since $\Delta^2 q^{-\Delta/2}$ is bounded, trying all ordered pivots still costs $O_q((T/\Delta)q^{2\Delta})$ per step. This proves (5). $\square$

### 2.2. Joint containment

Use a fixed nontrivial additive character $\psi$ of $\mathbb F_q$. For $U\le V^*$ of dimension $s$, let $2D_U$ be the rank of the symplectic form on the annihilator $U^0\subset V$. In particular $D_U\ge D-s$. Define
$$
 Z(W,U)=\sum_{\omega\in B}\psi(-\tau\cdot\omega)
                  q^{-D_U\operatorname{rank}(\pi_W\omega)},\qquad Z=Z(0,0).
$$
If $\dim W=r$, then
$$
 \begin{split}
 \Pr(\text{prescriptions on }Y)&=q^{-b}Z,\\
 \Pr(W\subseteq R(Y_\tau),\ U\subseteq S(Y_\tau))
 &= q^{-nr-s(T-r)} Z(W,U)/Z.
 \end{split}\tag{6}
$$
Indeed the two containments constrain the uniform map to a uniform map $F/W\to U^0$, at the indicated power of $q$. Expand the prescribed pairings by character orthogonality. In a symplectic basis of the nondegenerate part of $U^0$, each independent plane contributes the average of $\psi(x(\pi_W\omega)y^{\mathsf T})$ for independent uniform rows $x,y$. Averaging in $y$ first gives $q^{-\operatorname{rank}(\pi_W\omega)}$. Radical directions contribute one. This proves (6). For zero prescriptions the terms are nonnegative and $Z\ge1$.

For later use, whenever $B$ has bounded degree and $T=O(D)$, for each fixed $s$ we have
$$
 Z(0,U)=1+O_s(Dq^{-2D}),\qquad
 |Z(W,U)|\le q^{O(r)}(1+O_s(Dq^{-2D})).                      \tag{7}
$$
The first bound follows by summing (5). For the second delete $r$ pivot coordinates of $W$ so the remaining slots give a basis modulo $W$. Choose all free entries touching deleted slots, at most $q^{O(r)}$ choices. Their projections give a fixed translation on the remaining alternating matrices. Now apply the affine version of (5). For zero prescriptions, if $r$ is bounded and $l_W=\dim(B\cap\ker\pi_W)$, the same argument gives
$$
 Z(W,U)=q^{l_W}+O_{r,s}(Dq^{-2D}).                            \tag{8}
$$

### 2.3. A projection estimate

Write $\mathcal G(N,j)$ for the Gaussian binomial coefficient, the number of $j$-spaces in an $N$-space. We use $q^{j(N-j)}\le\mathcal G(N,j)\le\Phi_\infty^{-1}q^{j(N-j)}$ from ordered bases. Fix a bivector of rank $\ell$ and let $P$ be its $\ell$-dimensional support, the image of its map $F^*\to F$. For a uniform $r$-space $W$, if $i=\dim(W\cap P)$ then
$$
 \Pr(\dim(W\cap P)\ge i)\le C q^{-i(T-r-\ell+i)},\qquad
 \operatorname{rank}(\pi_W\omega)\ge\max(0,\ell-2i).
 \tag{9}
$$
The first inequality takes a union over the $i$-spaces in $P$. The second deletes $i$ rows and columns in a basis of $P$. Thus for any $d_0\ge0$,
$$
 \mathbb E_W q^{-d_0\operatorname{rank}(\pi_W\omega)}
 \le C\sum_{i=0}^{\min(\ell,r)}
 q^{-d_0\ell+i(2d_0-T+r+\ell-i)}.                          \tag{10}
$$
Using the signed lower bound $\ell-2i$ even where negative only enlarges the right side.

## 3. At least as many columns as rows

Put $c=T-n\ge0$, $g=n-2\Delta$, $A=T/\Delta$. We need only treat large positive $g$, since the bound by one suffices when $g$ is bounded above. In the bounded-$c$ range we may assume $4c\le g$. Write $K=\lceil4\sqrt g\rceil$.

### 3.1. An averaged relative estimate

For $0\le i,j\le K$, fix a left $i$-space $U$ and take a uniform source $(c+i+j)$-space $W$. We claim, in the ranges of (2),
$$
 \mathbb E_W |Z(W,U)/Z-1|
       \le C A q^{-g+C(i+j)}.                               \tag{11}
$$
First $|Z-1|\le C A q^{-g}$ by (5). The geometric ratio $C A q^{-g}$ tends to zero with $g$ uniformly, since either $\Delta\ge n/4$ and $A$ is bounded or $g\ge n/2$. It suffices to bound the nonzero terms in the numerator in absolute value.

For rank $\ell\ge2$, take $d_0=D-i\le D_U$ in (10). Denote the support loss index there by $t$. The exponent is bounded above by
$$
 -n\ell/2+(i+j)\ell+t(\ell-t).                              \tag{12}
$$
Indeed $2d_0-T+r=j-i$ here. After (5) we must sum the bounds with $-n\ell/2$ replaced by $-g\ell/2$, and a factor $C(\ell+1)(CA)^{\ell/2}$. For $\ell=2$ the last term in (12) is at most one. This gives (11) for the rank-two contribution.

Suppose $4c\le g$. For $4\le\ell\le g/4$ use $t(\ell-t)\le\ell^2/4\le g\ell/16$. The sum over these ranks is $O(Aq^{-g})$, since $K+\log(2A)=o(g)$ and $7\ell/16\ge7/4$. For $\ell>g/4$ use $t\le c+i+j$, giving exponent after (5) at most $-g\ell/4+O(K\ell)$ apart from the same prefactors. The sum is $q^{-\Omega(g^2)}$.

For the two remaining ranges in (2) we refine (9) at high ranks. Regard the support $P$ as a symplectic $\ell$-space using the form inverse to the nonsingular bivector there. Conditional on $t=\dim(W\cap P)$ the lost subspace $W\cap P$ is a uniform $t$-space of $P$. If its radical has dimension $v$, then
$$
 \operatorname{rank}(\pi_W\omega)=\ell-t-v,\qquad
 \Pr(v\mid t)\le C q^{-v(v-1)/2}.
$$
Indeed, the dual of the projection restricts the nondegenerate pairing to the perpendicular space of the lost subspace. Its radical is the same. For the probability bound generate a uniform independent $t$-frame of $P$. Any specified alternating form on that frame has probability at most $Cq^{-\binom t2}$, by the independent successive pairing constraints and the probability at least $\Phi_\infty$ of independence. For a uniform alternating form, sum over the $\mathcal G(t,v)$ possible radical $v$-spaces. Containment of one such space forces $\binom t2-\binom{t-v}2$ linear conditions, yielding the bound.

Using (9), the contribution of fixed $t,v$ at rank $\ell$ before summing frequencies has exponent bounded by
$$
 -n\ell/2+t(\ell-t-n/2)+nv/2-v^2/2+O(\ell(1+i+j)).
$$
We have $t\ge\ell-n$ since the projected support fits in dimension $n-i-j$, and $0\le v\le t$. For $t\le n/2$ one may replace $v$ by $t$, then maximize $t\ell-3t^2/2$ at $t=\ell/3$. For $t\ge n/2$ replace $v$ by $n/2$. The remaining quadratic in $t$ is maximized on $t\ge\max(n/2,\ell-n)$ at that lower endpoint, giving total main exponent $-3n^2/8$. Thus the cost is at least
$$
 B_n(\ell)=
 \begin{cases}
 n\ell/2-\ell^2/6 & \ell\le3n/2,\\
 3n^2/8 & \ell\ge3n/2
 \end{cases}
$$
up to the displayed error. Here $t\le n/2$ is impossible for $\ell>3n/2$.

By (5) and the trivial count $q^{T\Delta/2}$ the number of frequencies has exponent at most $\min(\ell,T/2)\Delta+O(\ell\log n)$. Since $B_n$ is nondecreasing and $B_n(\ell)/\ell$ nonincreasing, it suffices to check the difference at $\ell=T/2$. There
$$
 B_n(T/2)-(T/2)\Delta=
 \begin{cases}
 (T/4)(g-T/6) & T\le3n,\\
 (3n^2/4-T\Delta)/2 & T\ge3n.
 \end{cases}
$$
Each of the corresponding hypotheses in (2) gives a margin of order $n^2$. Therefore for $\ell\ge n/20$ the combined sum, including the polynomially many $t,v$ and $i,j\le K$, is $q^{-\Omega(n^2)}$. For $4\le\ell<n/20$ use (12) with $t(\ell-t)\le n\ell/80$ and $g\ge n/6$. After (5) this is at most $-17g\ell/40+O(\ell\sqrt n+\ell\log n)$, sufficient for $O(Aq^{-g})$. This completes (11).

### 3.2. Only one inversion is needed

The pair of dimensions is always $(c+i,i)$. For a proposed exact pair $P,U$ of these dimensions it suffices to require $R=P$ and $S\supseteq U$. The latter inclusion then forces equality. Invert the first condition on the subspace lattice. For $a=c+i$, this means summing (6) over $W\supseteq P$ of dimension $a+j$ with coefficient $(-1)^j q^{\binom j2}$.

We recall a useful truncation bound. If $P\subseteq R$ and $h=\dim(R/P)>0$, then
$$
 \sum_{j=0}^{J}(-1)^j q^{\binom j2}\mathcal G(h,j)
 =(-1)^J q^{\binom{J+1}2}\mathcal G(h-1,J).
 \tag{13}
$$
Use zero for an out-of-range coefficient. This follows by cancellation with
$\mathcal G(h,j)=\mathcal G(h-1,j-1)+q^j\mathcal G(h-1,j)$.
Consequently truncation before $j=K$ has absolute pointwise error bounded by the absolute $j=K$ term. Indeed $\mathcal G(h-1,K-1)\le\mathcal G(h,K)$ for $h\ge K$. For $h=0$ the inversion is already exact.

At fixed $i,j$ the sum of absolute weights times the uniform containment probabilities, over all $P,U,W$, is
$$
 \mathcal G(T,a+j)\mathcal G(a+j,a)\mathcal G(n,i)
 q^{-n(a+j)-i(T-a-j)+\binom j2}
 \ll q^{-ai-j(j+1)/2}.                                    \tag{14}
$$
Each $W$ occurs equally often, so multiply (14) by (11) and sum over $i,j<K$. The quadratic decay gives $O(Aq^{-g})$. The $j=K$ error for both laws is $O(q^{-K(K+1)/2})$ after summing $i<K$, by (11) and (14). Finally the probability that $\dim S\ge K$ is $O(q^{-K(c+K)})$ under either law. Count left $K$-spaces by (6) at $W=0$ and use (5) with $D_U\ge D-K$, for which the nonzero terms have sum $O(Aq^{-g+2K})$. This proves the upper bound in (2).

### 3.3. Lower bound and a longer obstruction

When $1\le\Delta<D$, prescribe zero on $\lfloor T/k\rfloor$ disjoint cliques of size $k=\Delta+1$. One clique has ratio of rank-$k-1$ to rank-$k$ counts
$$
 \rho=\frac{\mathcal G(k,1)}{q^{n-k+1}-q^{k-1}}.
 \tag{15}
$$
To see this, choose the unique kernel line in rank $k-1$ and an injective isotropic map of the quotient. The final step for rank $k$ adds a vector perpendicular to the previous $k-1$ and outside their span. Thus the conditional probability of dependence is at least $\rho/(1+\rho)$. For independent entries it is at most $\mathcal G(k,1)q^{-n}$ by a union over lines. Since $k\le D$ and $q\ge3$, $\rho\le1/((q-1)(q-q^{-1}))<1/5$. The second probability is at most $\rho/q^{k-1}$. The difference is bounded below by a constant times $\rho\asymp q^{-n+2\Delta}$.

The cliques remain independent under the conditioning. Dependence in any clique is visible from $R$. With $p=\rho/(1+\rho)$ and $p_0=\mathcal G(k,1)q^{-n}$ the difference for the union is at least $m(p-p_0)(1-p)^{m-1}$, $m=\lfloor T/k\rfloor$. The product $mp$ is bounded uniformly since either $k$ is linear in $n$ or $p$ is exponentially small. This gives the required order. At $\Delta\ge D$ a zero clique of size $D+1$ forces dependence whereas the uniform probability there tends to zero.

For the obstruction in Theorem 1, let $n$ be divisible by six and use twelve disjoint zero cliques of size $k=n/3$ on $T=4n$ positions. A test using only $R$ accepts if the map fails to have row rank $n$ or if the quotient $F/R$ admits a nondegenerate alternating form realizing all zero prescriptions. The conditional law passes surely. Under independent entries the rank failure probability tends to zero. At full row rank a passing form would transfer to the target. For each fixed nondegenerate form on that space, (5)–(6) at $\Delta=k-1$ give probability $O(q^{-12\binom k2})$. There are at most $q^{\binom n2}$ forms, so this part costs $q^{-\Omega(n^2)}$. The total variation distance tends to one. This shows why an unrestricted aspect-ratio extension with the square threshold would be false.

## 4. At most as many columns as rows

Now $T\le n$. Set $g=T-2\Delta$, $A=T/\Delta$. For the upper bound assume $g$ large and let $K=\lceil4\sqrt g\rceil$. For a uniform $u$-space $W\le F$, $u\le2K$, (5) and (10) give
$$
 \mathbb E_W\sum_{0\ne\omega\in B}
       q^{-(T/2)\operatorname{rank}(\pi_W\omega)}
 \ll A q^{-g+2u}.                                         \tag{16}
$$
Indeed in (10) the correction to $-T\ell/2$ is $i(u+\ell-i)\le u\ell$. Sum over even ranks using $CAq^{-g+2u}=o(1)$ uniformly. This gives $Z=1+O(Aq^{-g})$ and, by (6) summed over $K$-spaces, probability $O(q^{-K(n-T+K)})$ for a right kernel of dimension at least $K$ under either law.

### 4.1. The alternating type of the image

For a fixed exact right kernel $W$ of dimension $k<K$, put $r=T-k$. The map on $F/W$ is injective. For each alternating form $H$ on this quotient the number of injections inducing it is
$$
 q^{nr-\binom r2}\gamma_{n,r,s},\qquad
 s=\dim\operatorname{rad} H,\qquad 0\le\gamma_{n,r,s}\le1.
 \tag{17}
$$
The upper bound follows by inserting independent images successively. After $i$ independent images, the next has $i$ independent pairing constraints. The count depends only on $s$ since alternating forms of a given rank are equivalent by basis change. Given $W,s$, the left kernel has the same distribution for every feasible $H$. Indeed, a basis change on the quotient identifies any two such forms and preserves the image of an injection. Consequently it preserves the left annihilator. The prescription depends only on $W,H$.

Take $H$ now uniform among all alternating forms on $F/W$. Let $I$ be the indicator that the pullback meets the prescription and form the signed measure
$$
 \nu_W(s)=\mathbb E_H\big[(q^b I-1)\mathbf 1_{\dim\operatorname{rad}H=s}\big].
$$
By (17), before the final division of the prescribed law by $Z$, the differences for $W,s$ are $q^{-nk}\gamma_{n,r,s}\nu_W(s)$. It therefore suffices to control an average of the absolute masses of $\nu_W$.

### 4.2. Moments and an inversion on one parity

Write $m_j(\nu)=\sum_s q^{js}\nu(s)$. For $0\le j\le K$ we claim
$$
 \mathbb E_W |m_j(\nu_W)|
 \ll A q^{-g+2(k+j)}q^{j(j+1)/2},                           \tag{18}
$$
where the average is uniform over $k$-spaces. Expand $q^{js}$ by counting ordered $j$-tuples in the radical, and classify them by their span $J$ of dimension $t\le j$. For a fixed $J$, containment in the radical costs $q^{-tr+\binom{t+1}2}$, since the residual alternating form is uniform on the quotient by $J$. Expand $q^b I-1$ in nonzero characters indexed by $\omega\in B$. Only those with $\pi_{\widetilde J}\omega=0$ survive, where $\widetilde J$ is the preimage in $F$. Averaging over $W,J$ makes $\widetilde J$ a uniform $(k+t)$-space. Their number is bounded on average by (16). The unsigned moment without the prescription is at most
$$
 C\sum_{t=0}^{j}q^{t(r-t)+jt-tr+\binom{t+1}2}
 \ll q^{j(j+1)/2},
$$
since the exponent differs from its maximum by $-(j-t)(j-t+1)/2$. This proves (18). The same unsigned bound up to constants holds on average with weight $q^b I$.

The possible $s$ have the parity $p=r\bmod 2$. For $x_i=q^{p+2i}$, $0\le i\le K$, define
$$
 P_i(x)=\prod_{0\le h\le K,\ h\ne i}\frac{1-x/x_h}{1-x_i/x_h}.
$$
Its coefficient of $x^j$ is bounded by
$$
 Cq^{-i(i+1)-j(j-1)-pj}.                                   \tag{19}
$$
The denominator is at least a positive constant times $q^{i(i+1)}$ by the two finite Euler products. In the numerator sum over the $j$ chosen indices, and factor out the product of the first $j$ reciprocals. The remaining sum is at most $\prod_{h\ge1}(1-q^{-2h})^{-1}$ by summing successive nondecreasing offsets of the chosen indices. For $x\ge x_{K+1}$, the bound for the top term dominates the sum up to a constant, by the successive ratios in (19).

Consequently the mean absolute error in recovering $\nu_W(p+2i)$ by $\sum_{j=0}^K[x^j]P_i\, m_j(\nu_W)$ is at most
$$
 Cq^{-i(i+1)-K(K-1)-pK+K(K+1)/2}.
$$
Only later nodes contribute to this error, and the bound uses the $K$th moments of both positive measures. The mean total absolute mass on later nodes is at most $Cq^{K(K+1)/2}x_{K+1}^{-K}$. Now (18)–(19) and the convergence of
$\sum_{j\ge0}q^{-j(j-1)+j(j+1)/2+2j}$ give
$$
 \mathbb E_W\|\nu_W\|_1
 \ll A q^{-g+2k}+q^{-K^2/2+O(K)}.
$$
Summing the lift weights costs at most $\mathcal G(T,k)q^{-nk}\ll q^{-k(n-T+k)}$ for each $k$. Include the large-kernel tail and the normalization error $|Z-1|$. This proves the upper bound in (1).

### 4.3. Matching lower bound from the left kernel

Let $E_*$ be the event that the columns are independent and their Gram form has maximal alternating rank $R_*=T-(T\bmod2)$. The form type is visible because $S$ determines the image in $V$. For a uniform alternating matrix the maximal-rank probabilities are
$$
 P_{2d}=\prod_{i=1}^d(1-q^{1-2i}),\qquad
 P_{2d+1}=\prod_{i=1}^d(1-q^{-1-2i}).
$$
For even size, expose a first row, requiring a nonzero entry, and pivot to a uniform smaller alternating matrix. For odd size, choose the unique radical line and a nonsingular form on its quotient. Both probabilities are bounded away from zero. In (17) at maximal rank, insert consecutive symplectic pairs. In remaining dimension $m$ the first member has $q^m-1$ choices and the second $q^{m-1}$, followed by the perpendicular complement. A possible final radical vector has to be nonzero in that complement. Relative to the upper count in (17) this loses only factors $1-q^{-m}$ at distinct positive dimensions. Thus $\Pr(E_*)\gg1$ under independent entries, and given $E_*$ the Gram form is uniform on the maximal-rank orbit.

If $\Delta\ge T/8$, prescribe zero on one clique of size $h=\min(\Delta+1,\lceil T/2\rceil)$. Put $u=T-2h\ge-1$ and $p=T\bmod 2$. For a uniform alternating form with that zero block the ratio of its maximal-rank probability to $P_T$ is
$$
 \prod_{i=0}^{h-1}
 \frac{1-q^{-(u+1+p+i)}}{1-q^{-(u+1+p+2i)}}.                 \tag{20}
$$
To check this, expose the uniform cross rectangle of size $h\times(T-h)$. If it has full row rank, the residual alternating block has size $u$ and is uniform by a basis change in the independent unspecified block. For even $T$ full row rank is necessary, giving probability $\prod_{j=u+1}^{u+h}(1-q^{-j})P_u$. For odd $T$ and $u\ge1$, rank $h-1$ also works, with one forced radical and a residual nonsingular block of size $u+1$. The rank-$h-1$ rectangle probability is $\mathcal G(h,1)q^{-(T-h)}\prod_{j=u+2}^{u+h}(1-q^{-j})$, by its single left kernel line. Using $P_{u+1}/P_u=1-q^{-1}$ gives total $P_u\prod_{j=u+2}^{u+h+1}(1-q^{-j})$. At $u=-1$ the rectangle must have full column rank with probability $\prod_{j=2}^h(1-q^{-j})$. Division by $P_T$ gives (20) throughout.

By Bayes' rule (20) equals $q^{\binom h2}$ times the zero-block probability conditional on $E_*$. All factors are at most one. The factor with $i=1$ gives a deficit at least a positive constant times $q^{-u}$. The further division by $Z\ge1$ in the prescribed matrix law only increases the deficit. Since $A\le8$ this proves the necessary lower bound.

For $\Delta<T/8$ use $\lfloor T/(\Delta+1)\rfloor$ disjoint zero cliques of size $\Delta+1$. In the character expansion of the mask relative to $E_*$, the mean character at a rank-two frequency is
$$
 \chi_2=\frac{q^{T-R_*}-1}{q^T-1}
       -\frac{q^T-q^{T-R_*}}{(q^T-1)(q^{T-1}-1)}.
$$
Indeed evaluate the form on a uniform ordered independent pair. The first vector can lie in its radical. Otherwise the character sum over second vectors outside the first span is $-q$. Thus $\chi_2$ is negative of order $q^{-T}$ in either parity. There are at least $c_q A q^{2\Delta}$ such frequencies since each clique contributes $(q-1)\mathcal G(\Delta+1,2)$.

For higher even rank $\ell$, the absolute character mean is at most $Cq^{-\ell T/2+\ell(\ell+1)/4}$. It is constant on that rank orbit, whose cardinality is $\mathcal G(T,\ell)q^{\binom\ell2}P_\ell$, by choosing the support and a nonsingular bivector. Plancherel applied to the maximal-rank indicator normalized by $P_T$ gives the bound. By (5) their summed contribution is $o(Aq^{-g})$. Indeed after dividing by $Aq^{-g}$, the exponent at each rank is at most
$$
 -(\ell-2)(T/2-\Delta)+\ell(\ell+1)/4+O(\ell\log T).
$$
For $4\le\ell\le T$ and $\Delta<T/8$ this is at most $-c\ell T$ for some $c>0$ and all large $T$, as seen by checking the endpoints of the convex quadratic after adding $c\ell T$. Thus the negative rank-two term supplies the required deficit. Again $Z\ge1$. This completes Theorem 1. $\square$

## 5. Profiles of Lagrangian intersections

For clarity the rest concerns the graph of Lagrangians in Theorem 2. The prescription graph of Theorem 1 will be a *different* graph on the individual columns.

### 5.1. One edge

Let $p(N,h)$ be the probability of intersection dimension $h$ for independent uniform Lagrangians in dimension $2N$. Put $\Psi_N=\prod_{i=1}^N(1+q^{-i})^{-1}$. Then
$$
 p(N,h)=\frac{\mathcal G(N,h)q^{\binom{N-h+1}2}}
                       {\prod_{i=1}^N(q^i+1)}
       =\frac{q^{-\binom{h+1}2}\Psi_\infty}{\Phi_h}
                 (1+O_h(q^{-N})).                            \tag{21}
$$
Counting lines in Lagrangians recursively gives the denominator. Choose the intersection inside the first Lagrangian, reduce by it, and choose a transverse Lagrangian. These are the graphs of symmetric matrices with respect to a complementary pair. Similarly the probability a uniform Lagrangian contains a fixed isotropic $a$-space is
$$
 c(N,a)=\prod_{i=N-a+1}^N(q^i+1)^{-1}
       =q^{-Na+\binom a2}(1+O_a(q^{-N})).
$$

We need a quantitative consequence of the dual polar spectrum [4, Theorem 7.2 and Corollary 7.3]. We include a derivation to track the dependence on $N$. Let $P_h$ send a function on Lagrangians to its average over partners meeting the input in dimension exactly $h$. On the mean-zero subspace of uniform $L^2$ its norm is $O_h(q^{-N})$.

Indeed, for a fixed isotropic $j$-space $Z_0$ consider the indicator that a Lagrangian contains it. At an input $L$ put $t=\dim(L\cap Z_0)$. The value of $P_h$ on this indicator is
$$
 f_j(t)=
 \frac{\mathcal G(N-j,h-t)}{\mathcal G(N,h)}
 q^{-(N-h)(j-t)+\binom{j-t}2},
 \tag{22}
$$
with impossible choices zero. Choose the $h$-intersection in $L$ containing $L\cap Z_0$ and perpendicular to $Z_0$. In the quotient the transverse graph must contain the projected $(j-t)$-space. This prescribes $j-t$ columns of its symmetric matrix in an adapted basis, with $\binom{j-t}2$ repeated entries. The indicators at dimensions up to $j$ span an invariant filtration. In fact $\mathcal G(t,i)$ counts the $i$-subspaces of $Z_0$ contained in $L$, and these functions for $0\le i\le j$ give a triangular basis on the possible $t$. By (13) and the subspace inversion it expresses, the scalar on the $j$th successive quotient is
$$
 \sum_{t=0}^{j}(-1)^{j-t}q^{\binom{j-t}2}\mathcal G(j,t)f_j(t).
$$
With $k=j-t$, each nonzero summand has magnitude at most a constant times
$q^{-j(N-h-k)-k(h+1-t)}$. Here $t\le h$ and $k\le N-h$. For $j\ge1$ the cost is at least $N-h$. There are at most $h+1$ terms. The operator is self-adjoint and the filtration ends in all functions, proving the norm estimate.

### 5.2. Prescribed subspaces at vertices

**Lemma 4.** At each vertex $i$ fix an isotropic subspace $A_i\subset V$ of bounded dimension. Choose independent uniform Lagrangians containing them. Suppose $k_e=\dim(A_i\cap A_j)\le h_e$ on every edge $e=ij$. Then
$$
 \Pr(\mathcal A\mid A_i\subseteq L_i\text{ for all }i)
   =(1+O(Dq^{-D}))\prod_e p(D,h_e-k_e).
 \tag{23}
$$
The bound is uniform in the fixed spaces. In particular all such profiles are feasible for large $D$.

**Proof.** For one edge, quotient by the common $k_e$-space, using its perpendicular modulo itself. This reduces the Lagrangian dimension to $D'=D-k_e$, the desired intersection dimension to $h=h_e-k_e$, and the two required spaces to disjoint isotropic spaces $A,B$. Write $H=A+B$ and
$$
 J=\operatorname{rad}H=A_0\oplus B_0,\qquad
 A_0=A\cap B^\perp,\quad B_0=B\cap A^\perp.
$$
For the first Lagrangian $L\supset A$, call the endpoint good when $L\cap J=A_0$. Failure costs $O(q^{-D})$, by a union bound over the bounded number of lines of $J/A_0$ and containment of one further independent direction. Equivalently one may choose representatives in $B_0$. Define goodness similarly for the other endpoint.

On goodness $L\cap H=A$, since a further vector would give a nonzero vector of $B_0$ in $L$. Therefore $L\cap H^\perp$ has dimension $D'-\dim B$ by the rank of its pairing with $H$. Its projection in $H^\perp/J$ is Lagrangian of dimension $N=D'-\dim B-\dim A_0=D-O(1)$. Conditional on goodness it is uniform. Indeed symplectic automorphisms of the reduced space lift while fixing $H$ pointwise, by choosing a nondegenerate complement of $J$ inside $H^\perp$ and acting as the identity on the complement of that summand in the ambient space. For two good endpoints the dimension of intersection is exactly the dimension of intersection of the two projections. Common vectors must lie in $H^\perp$. When two representatives of a common projection differ in $J$, the difference splits into parts in $A_0,B_0$, so each endpoint can correct its representative. There is no common nonzero vector of $J$.

Divide the edge indicator by $p(D,h)$. Against any pair of bounded test functions, one of each endpoint, this normalized indicator differs from the constant one in expectation by at most $Cq^{-D}$ times their supremum norms. Indeed bad endpoints give this error, and on good endpoints condition the test functions on the projected Lagrangians. Use the norm estimate of Section 5.1 and $p(N,h)/p(D,h)=1+O(q^{-D})$.

For all edges multiply the normalized indicators, which are uniformly bounded by (21). Remove one edge at a time. With variables outside its two endpoints fixed, the other incident factors give two separate bounded functions, since the graph is simple with bounded degree. The resulting error is at most $Cq^{-D}$ times the expectation of the product away from the two endpoints. By induction the expectation for any subgraph on $m$ edges differs from one by at most $(1+Cq^{-D})^m-1$. Since $m=O(D)$ this proves (23). $\square$

## 6. Transfer to the two kernels

In $F=\mathbb F_q^T$ let $F_e$ be the coordinate space of edge $e$ with dimension $h_e$, and $F_i$ the direct sum of incident edge spaces. Write $a_i=\dim F_i$. All these dimensions are bounded. Take the pairings prescribed zero on the pairs of distinct slots lying in some common $F_i$. This mask has bounded degree. Its number of entries is
$$
 b=\sum_i\binom{a_i}2-\sum_e\binom{h_e}2.
$$
Use $\mu$ for the uniform matrix law subject to these zero pairings. Its atom size is $q^{-nT+b}/Z$ by (6).

Call a frame $Y$ in this support admissible if it is injective on every $F_e$ and
$$
 Y(F_i)\cap Y(F_j)=Y(F_e)\qquad(e=ij).
 \tag{24}
$$
These are necessary for the geometric law. In terms of $R=\ker Y$, given edge injectivity, (24) is equivalent to
$$
 R\cap(F_i+F_j)=(R\cap F_i)+(R\cap F_j)
$$
by the dimension formula. Put $k_i=\dim(R\cap F_i)$ and
$L=\sum_i(\binom{a_i}2-\binom{a_i-k_i}2)$.
For every admissible $Y$ the density of $X$ under the exact profile relative to $\mu$ is
$$
 (1+O(Dq^{-D}))\, q^{D\sum_i k_i-L}.                          \tag{25}
$$
It is zero elsewhere.

Indeed the event that the incident spaces $Y(F_i)$ are contained in the respective Lagrangians has probability $\prod_i c(D,a_i-k_i)$. Given these containments, (23) and (24) give $(1+O(Dq^{-D}))\prod_e p(D,0)$ for all intersections to be exact. Divide by the profile probability, itself given by (23) with zero pins, and by the number $\prod_e q^{h_e^2}\Phi_{h_e}$ of basis choices. By (21),
$$
 \frac{p(D,0)}{p(D,h)\,q^{h^2}\Phi_h}
   =q^{-\binom h2}(1+O_h(q^{-D})).
$$
Using $\sum_i a_i=2T$ and (7) gives (25).

A sufficient regular case is injectivity on $F_i+F_j$ at every specified pair, including the pairs of label zero. Under $\mu$ its complement costs $O(Dq^{-n})$ by (6)–(7) for each of $O(D)$ possible kernel lines. Isolated vertices have no columns. On the regular part the density is uniformly $1+O(Dq^{-D})$. Therefore the *full matrix* laws of $X$ and $\mu$ are within $O(Dq^{-D})$ in total variation by mass conservation. Applying Theorem 1 at bounded degree to the kernels of $\mu$ proves (3). In general the full matrix law of $\mu$ need not be close to the unrestricted matrix law.

To see sharpness, take $D$ disjoint paths with two edges each, both of label one. Given the central Lagrangian and the dimension requirements the two incident lines are independent uniform lines in that $D$-space, by symmetry. A coincidence somewhere is visible as a relation in one of the two-column blocks and has probability
$$
 1-\big(1-1/\mathcal G(D,1)\big)^D\sim(q-1)Dq^{-D}.
$$
Under independent entries the probability is $O_q(Dq^{-2D})$. More precisely one block has $q^n+(q^n-1)q$ dependent ordered pairs, all satisfying the zero pairing. Divide this by $q^{2n}$ for independent entries and by $q^n+(q^n-1)q^{n-1}$ for the pairing mask. The difference in probabilities of at least one dependent block under the mask and independent laws is asymptotic to $(q^2-1)Dq^{-n}$. This proves sharpness at $c=0$, and for fixed other $c$ one may take $\lfloor(2D+c)/2\rfloor$ such paths and, if needed, one additional isolated edge of label one. $\square$

## 7. Relative laws away from the square window

Absolute total variation error can exceed the probability of interest. For the geometric model we give two relative results. The constants are uniform for bounded degree, bounded labels and $O(D)$ vertices. This section does not require a lower bound on $T/D$.

### 7.1. Too many columns

**Theorem 5.** Suppose $g=T-n\to\infty$. For each fixed $s\ge0$ and every $s$-space $U\le V^*$,
$$
 \begin{split}
 \Pr(S(X)=U)&=q^{-sT}(1+O_s(q^{-g}+Dq^{-D})),\\
 \Pr(\dim S(X)\ge s)&=\frac{q^{-s(g+s)}}{\Phi_s}
                        (1+O_s(q^{-g}+Dq^{-D})).
 \end{split}                                                    \tag{26}
$$
The second formula holds also for equality.

**Proof.** We first estimate the event $U\subseteq S$. Under $\mu$ it has probability $q^{-sT}(1+O_s(Dq^{-n}))$ by (6)–(7). As in Section 6, the union of failures of injectivity on constrained pairs of stars costs at most $O_s(Dq^{-n})$ relative to this probability, by (7) applied at a single line. With (25) this gives the claimed estimate on the regular part. Among admissible frames, every failure of pair injectivity entails $k_i>0$ for at least one $i$ by (24).

Fix the entire pattern $K_i=R\cap F_i$ of these local kernel spaces. Put $W=\sum_i K_i$, $r=\dim W$. By (25) and (6)–(7), using containment of $W$ only in the probability bound, the contribution jointly with $U\subseteq S$ is at most
$$
 q^{-sT}q^{-D\lambda+O_s(r)}(1+O_s(Dq^{-D})),\qquad
 \lambda=2r-\sum_i k_i.                                      \tag{27}
$$
We show that all patterns with some $k_i>0$ together cost $O_s(Dq^{-D})$ in relative terms.

Consider the graph induced by the vertices with $k_i>0$ using the positive-label edges. Different components use disjoint coordinate sets, so $r$ and $\lambda$ add. In a component of size $x$, let $d_*$ bound the original degree. Choose vertices at pairwise distance at least three in the component with total $k_i$ at least $\sum k_i/(1+d_*^2)$ there. Greedily color the graph joining vertices at distance one or two and take a heaviest color. Drop all the coordinates of their stars. The chosen spaces are disjoint and disappear. Each remaining $K_i$ projects injectively since it loses at most one edge block, on which the frame was injective. In the projected space the sum of the remaining dimensions is at most twice the dimension of their span. Indeed, leading positions in any subspace are among the leading positions of the span, and each coordinate belongs to at most two stars. We obtain
$$
 \lambda_{\rm component}\ge \sum_{\rm chosen} k_i
                  \ge x/(1+d_*^2).
$$

The number of possible marked components of size $x$ is at most $DC^x$. Root a spanning tree and record a traversal of $2(x-1)$ steps, then choose subspaces in the bounded-dimensional stars. Absorb the factor $q^{O_s(r)}$ in (27) into $C^x$. Since the cost exponent is integral, the sum for one component is at most
$$
 D\sum_{x\ge1}C^x q^{-D\lceil x/(1+d_*^2)\rceil}=O_s(Dq^{-D}).
$$
Summing over ordered lists of one or more components preserves this bound, proving the containment estimate.

An extra dimension through $U$ costs only $O_s(q^{-g})$ relatively by a union bound over $\mathcal G(n-s,1)$ extensions and the next containment estimate. This gives the first part of (26). Summing either the exact or the containment probabilities over $\mathcal G(n,s)$ choices now gives the same leading term with the stated errors. $\square$

### 7.2. Too few columns

Call a positive-label edge active. For a nonempty set $J$ of active edges put
$$
 w(J)=\frac{\prod_{e\in J}(q^{h_e}-1)}{q-1}.
$$
Make two lists of supports.

* The local list $\mathcal L$ contains every star of size at least three, including substars, every two-edge star whose leaves form a free pair, and every active triangle.
* The other list $\mathcal P$ consists of supports $J$ covered by no constrained pair. Here a pair covers $J$ if the two vertices together meet every edge in $J$. A constrained pair includes an edge with prescribed label zero. Let $c(J)$ count connected components of the graph on $J$ in which two edges are adjacent when they are vertex-disjoint.

**Theorem 6.** Suppose $g=n-T\to\infty$. Then
$$
 \Pr(R(X)\ne0)
 =(1+O(q^{-g}+Dq^{-D}))
 \left(
    q^{-D}\sum_{J\in\mathcal L} w(J)
    +q^{-n}\sum_{J\in\mathcal P} q^{c(J)-1} w(J)
 \right).                                                     \tag{28}
$$
When both lists are empty the probability is zero. In particular the sum over possibly many nonlocal lines is needed even when there are local mechanisms.

**Proof.** First consider an admissible proposed exact kernel $W$ of dimension $r\le2$. By admissible we mean that it meets no individual edge space nontrivially and satisfies the intersection identity following (24). Under $\mu$, (6) and (8) give the probability of containing $W$. Any extra relation costs a relative $O(q^{-g})$, by applying (7) to each of the $\mathcal G(T-r,1)$ extensions. By (25),
$$
 \Pr(R(X)=W)
 =(1+O(q^{-g}+Dq^{-D}))
   q^{-nr+D\sum_i k_i+l_W-L}.                                \tag{29}
$$

The possible first relations can be described as in [3, Section 7]. We give the details needed for the relative count. If a relation lies in a star, take one with minimal edge support there. With at least three edges its line is admissible, since a pair covering the support must include the center. For two edges the two images share a line. The outer pair cannot have label zero. When it is free this relation line is admissible. When it is active its intersection must contain the same line. We then have a two-dimensional kernel generated by identifying three nonzero vectors on the three edges of the triangle. This kernel is admissible. A pair of triangle vertices covers its two independent local relations, while a pair containing just one triangle vertex can only see the local relation at that vertex. For a star line $\sum k_i=1$, and for the triangle kernel $\sum k_i=3$. In either case the number of these kernels for a fixed support $J$ is $w(J)$. For the triangle, projection determines the three coordinate lines and the quotient determines their identifications up to common scaling.

For these local kernels $l_W=L$. Indeed the dimension of the wedge constraint space after quotient is the sum of the incident wedge dimensions minus $\sum_e\binom{h_e}2$, just as before quotient. For the triangle use one coordinate for the common line and keep all the other coordinates separate. A wedge of two distinct basis vectors occurs twice precisely if both belong to one edge, and never three times. For a star with center $i$, split the quotient into the image of $F_i$ and the separate blocks of edges away from $i$. Internal wedges on each incident edge are already present at $i$. Wedges using only blocks away from $i$ repeat just inside a single edge. For mixed wedges involving a fixed active edge $jk$ away from $i$, any repetition would require an intersection of the images of $F_{ij}$ and $F_{ik}$. Such an intersection could only come from a two-edge star with constrained outer pair, already excluded from the star list. These counts prove the identity and (29) gives $q^{-D}$ to leading order for each such kernel.

If the full kernel has no local relation, every line in it has support in $\mathcal P$ by (24). Conversely each line with such support is admissible. There are $w(J)$ lines with support $J$. Write $W=\langle z\rangle$. The lost wedges are the $z\wedge y$ in the original mask, meaning that
$$
 z_e\otimes y_f=y_e\otimes z_f
 \quad\text{for all disjoint active edges }e,f.
$$
Every active edge has a disjoint partner in $J$ because its endpoints are a constrained pair. Thus $y$ vanishes off $J$, and on $J$ it equals $z$ multiplied by one scalar per disjointness component. Subtract one dimension for the kernel of the wedge map. This gives $l_W=c(J)-1$, and $L=0$. The terms of (29) for these lines are exactly those of the second sum. The distinct exact kernels used so far give the lower bound in (28).

For the upper bound with no local relation, use (25) at $k_i=0$ and the $\mu$-probabilities of *containing* the listed lines. They give the same estimate as (29) to the required precision. With a local relation, we must also control extra local defects. Here a direct count of the witnessing vectors avoids any exponential loss from summing larger kernels.

For a fixed minimal star relation supported on $t$ edges, specify its nonzero coefficient vector in each block. The first $t-1$ image vectors are independent by minimality, are pairwise perpendicular, and determine the last vector. The number of choices is
$$
 \prod_{j=0}^{t-2}(q^{n-j}-q^j)
  = (1+O(q^{-n}))q^{n(t-1)-\binom{t-1}2}
$$
since $t$ is bounded. Pin their span at the center and their respective lines at the $t$ leaves. The containment cost is $c(D,t-1)c(D,1)^t$. In (23) the intersection labels of exactly these $t$ pairs are reduced by one. Indeed the leaf lines are distinct when $t\ge3$, and in the two-edge case their pair is free. For each support edge, the ratio $p(D,h_e-1)/p(D,h_e)=(q^{h_e}-1)(1+O(q^{-D}))$ cancels the cost $1/(q^{h_e}-1)$ of sending its specified coefficient vector to the required nonzero vector by the random basis. Combining the factors gives $(1+O(Dq^{-D}))q^{-D}$.

For a fixed triangle identification choose a common nonzero vector in $q^n-1$ ways. Pin its line at the three vertices at cost $c(D,1)^3$. The same cancellation at the three active edges again gives $(1+O(Dq^{-D}))q^{-D}$. Summing these witness bounds supplies the upper estimate. All relative errors above are uniform over the supports or specified kernels, so they also hold after summation. $\square$

## 8. Scope and related work

Fulman and Goldstein [1, equations (1)–(2) and Theorem 1.1] give the uniform finite and limiting rank laws and a sharp total variation estimate for their difference. For square matrices this error is of order $q^{-n}$. The comparison in Theorem 1 is to the *finite* uniform two-kernel law. Already for a degree-one mask the worst-case error in that comparison has an extra factor $n$ at $T=n$. The event is an orientation-sensitive one, for instance a relation on a specified block.

There are strong universality results beyond uniform entries. Koenig and Nguyen [5, Theorems 1.4 and 1.6] treat independent near-uniform columns with allowed exceptional entries and rectangular rank laws. Luh, Meehan and Nguyen [6, Theorems 1.4–1.6] give rank and normal-vector results, including coordinate tests on a random normal to an independent-column hyperplane. Lee [7, Theorem 1.3] obtains the uniform limiting rank law for independent entries over a prime field with balance $c\log n/n$, $c>1$. Shen [8, Theorem 1.1] goes further for independent entries, giving joint limits of primary partitions at $n\alpha_n-\log n\to+\infty$. Those results do not provide a comparison of two actual random subspaces under a graph of bilinear constraints on the columns. Prescribing even one pairing ordinarily introduces dependence between columns.

For prescribed graph products, Xie and Ge [9, Theorems 1.3–1.4] address density and realization of dot-product data. Kapon [10, Theorem A] studies dimensions and irreducibility of graph varieties for zero pairings. These concerns are different from the distribution within a fixed fibre in the growing-dimensional regime. The pair overlap law and spectrum used in Section 5 belong to the dual polar association scheme [4]. The proof of the profile transfer also needs the estimate with arbitrary bounded spaces already pinned at each vertex.

The fixed-field limit in this paper is distinct from the growing-field question in [2, Section 7.4] and [3, Section 7]. We keep all local supports in (28). Many distant relations can accumulate when the number of columns is close to the dimension. No bound here asserts a new dimension threshold for the whole Sidorenko construction. Nor do Theorems 1 and 2 identify a universal discrepancy for each individual graph. Empty masks give none. The order theorems concern worst-case masks in the indicated classes. We leave a range of longer matrices with growing degrees unresolved, and no uniformity as $q$ grows is asserted.

## 9. Reproduction

The supplied scripts use Python 3.10 or later. All verdicts use exact arithmetic.

* `check.py` enumerates all 531,441 matrices with four rows and three columns over $\mathbb F_3$. For each of the 64 partial Gram specifications it compares direct subspace containment counts to (6), including nonzero phases. A single inversion recovers each of the 144,064 rank-compatible subspace-pair counts across these tests. It also checks the projected rank against the lost-space radical on all subspaces of $\mathbb F_3^4$.
* `frames.py` constructs the forty Lagrangians in four dimensions over $\mathbb F_3$. For two independent paths with two unit edges each, it counts all choices of compatible leaf spaces given each center and records the line pair. It compares the two-kernel law with independent entries and the zero-pairing law on the two blocks. The exact distances from independent entries are $11175657569/27549901440$ for the paths and $2123487040/10983291147$ for the mask. The right kernels are aggregated only within orbits of independent column rescalings, which preserve all three laws and leave the left kernel unchanged. Thus the aggregation preserves total variation. The script also checks (15) against an independent isotropic rank recursion in 644 cases.
* `parity.py` enumerates alternating forms through size five over $\mathbb F_3$, using principal Pfaffians to determine rank. It checks the rank-two character, the even and odd maximal-type formulas (20) and interpolation of signed masses. Additional tests compare (26)–(28) against exact recursions for independent nonzero columns and for a single two-edge path together with independent unit edges, including parameters where both terms in (28) matter.

`formal/Transition.lean` proves the signed recurrence identity and the truncation comparison for (13) over integer-valued Gaussian recurrences, the exponent cancellation (14), the two quadratic inequalities of the refined rank argument, and selected deterministic estimates used in the transfer. Its declarations `cancellation`, `inversion` and `truncation` are in the namespace `StudyTransition`. The interpretation as subspace counts, the character and lifting arguments, probability bounds, and all limiting statements remain written proofs.

### A four-column stress test

One could read the sharpness examples as asserting that the zero prescriptions always give the largest distance. This is false. With $T=4$, $q=3$, $n=8$ and $\Delta=1$, prescribe the value one on two disjoint pairs. The exact distance exceeds $0.0620$. The best zero prescription has distance less than $0.0512$. This concerns the maximum at a particular finite size. The order in Theorem 1 is unchanged.

For reproducibility, the separate checker `python3 challenge.py` calculates all $4^6$ partial specifications at each of $n=4,6,8$. Sum over complete alternating Gram matrices $H$ and proposed right kernels $W\subseteq\operatorname{rad}H$. Write $2j=\operatorname{rank}H$, $u=\dim\operatorname{rad}H-\dim W$ and $m=n-2j$. The number of maps for this pair vanishes if $m<2u$. Otherwise it is
$$
 \prod_{i=0}^{j-1}(q^{n-2i}-1)q^{n-2i-1}
 \prod_{i=0}^{u-1}(q^{m-i}-q^i).
$$
Choose the images of a symplectic basis on the quotient by $W$, then an independent isotropic frame for the remaining radical in the perpendicular complement. For each fixed $W,u$, the possible left kernels form one orbit. Indeed, adapted bases of the images extend to symplectic bases of the ambient space by adding partners to the radical. Thus the conditional law of the left kernel is uniform on that orbit in both models, and distinct $u$ give disjoint orbits. Summing absolute differences for $W,u$ gives the exact distance. This also recovers the independent comparison in §9 for two zero pairs at $n=4$.

## References

1. J. Fulman and L. Goldstein. [Stein's method and the rank distribution of random matrices over finite fields](https://doi.org/10.1214/13-AOP889), Annals of Probability **43** (2015), 1274–1314. [Equations (1)–(2) and Theorem 1.1](https://arxiv.org/abs/1211.0504).
2. OpenAI. [A counterexample to Sidorenko's conjecture](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf), September 23, 2026. Table 1 and Sections 5 and 7.4.
3. Math in the Wild. [A sharp residual bound and the leading dependencies of Lagrangian intersections](https://github.com/phyous/math/blob/5f7bb3448a70ea35de4fd591f05637c1dde05ae2/studies/lagrangians/paper.md), Section 7. Companion research draft.
4. F. Ihringer and K. Metsch. [Large cliques in dual polar graphs](https://arxiv.org/abs/1510.01697), Theorem 7.2 and Corollary 7.3 for the symplectic type.
5. J. Koenig and H. H. Nguyen. [Rank of near uniform matrices](https://arxiv.org/abs/2101.00107), Theorems 1.4 and 1.6.
6. K. Luh, S. Meehan and H. H. Nguyen. [Some new results in random matrices over finite fields](https://arxiv.org/abs/1907.02575), Theorems 1.4–1.6.
7. J. Lee. [Sharp threshold for universality of cokernels of random matrices over finite fields](https://arxiv.org/abs/2511.13070v2), Theorem 1.3.
8. J. Shen. [Sharp threshold for universality of rational canonical forms over a finite field](https://arxiv.org/abs/2609.01413v2), Theorem 1.1.
9. C. Xie and G. Ge. [Dot-product graphs in finite fields](https://arxiv.org/abs/2511.02313), Theorems 1.3–1.4.
10. G. Kapon. [Singularity properties of graph varieties](https://arxiv.org/abs/1905.05847), Theorem A in Section 3.1.
