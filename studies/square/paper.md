## Abstract

In a dense open shop schedule, whenever a machine and job are both idle, their joint operation has already been processed. For $m$ machines and any number of jobs, Tong, Xu and Dong proved the sharp makespan guarantee $2-1/m$. For exactly $m$ jobs they obtained a further improvement of order $m^{-3}$. We prove that the square case improves the guarantee by order $m^{-2}$, matching the order in the known constructions. For every $m\ge2$ the ratio is at most $2-1/(m-1/160)$. The proof estimates how early work can be distributed across two sets of idle intervals. It then bounds the cost of postponing this work until one set has sustained a high average number of active machines. The sharp leading constant in the improvement remains open.

## How much is gained with just as many jobs as machines?

There are $m$ machines and $m$ jobs. An edge of their bipartite graph represents a positive-length operation on the given machine and job. Missing edges cost zero. All operations are initially available. Each must run uninterrupted, the operations in process form a matching, and there is no prescribed order. A dense schedule maintains a maximal matching in the sense that it never leaves both endpoints of an unstarted operation idle. Write $C$ for its makespan, $C^*$ for the minimum possible makespan and $\beta$ for the maximum total processing time incident to a vertex. Thus $C^*\ge\beta$. Assume there is at least one operation.

The Chen–Strusevich conjecture concerned the bound $2-1/m$ on $C/C^*$ with unrestricted job count. [Tong, Xu and Dong, Theorems 1–2][1] proved it, obtained the same bound on $C/\beta$, and showed that attaining it requires at least $m+1$ jobs. For square shops they proved the exact ratio $2-1/(m-1)$ when $m\le9$ or all positive durations are equal. Their general square bound [1, Theorem 3] replaces $m$ in the denominator by $m-(m-1)^2/m^3$. They ask in §6 if unequal processing times could ever give a ratio above $2-1/(m-1)$.

**Theorem.** With $m\ge2$ machines and $m$ jobs of arbitrary processing times, every dense schedule satisfies
$$
       \frac{C}{C^*}\le \frac C\beta
             \le 2-\frac{1}{m-1/160}.
$$
Consequently, writing $R_{m,m}$ for the supremum of $C/C^*$ over these schedules,
$$
 \frac{1/160}{m(m-1/160)}
 \le (2-1/m)-R_{m,m}
 \le \frac{1}{m(m-1)}.                                      \tag{1}
$$

The right inequality follows from the example in [1, Lemma 5]. To recall it, label each side by $0,\ldots,m-1$ and put a unit edge on every off-diagonal pair. Start with $m-2$ rounds of the nonidentity cyclic shifts on indices $1,\ldots,m-1$. The idle vertices are nonadjacent. Then schedule $(0,j)$ and $(j,0)$ together for each successive $j>0$. This is dense, takes $2m-3$ rounds and the nonidentity shifts on all indices give an optimum of $m-1$. The new result is the left inequality in (1). It fixes the order of the gap while leaving a sizable range for its coefficient.

## Busy times in reverse order

If $C=\beta$ there is nothing to prove. Fix a last operation, with machine $u$ and job $v$. For any operation seen in a backward scan, at least one of its endpoints is busy throughout every later step of that scan. This follows from density before the operation starts in ordinary time and nonpreemption while it runs. In particular $u$ and $v$ are never both idle before completion and overlap for positive time. Thus $x=2\beta-C>0$. Scale all times by $1/x$, retaining the same symbols, so
$$
                x=1,\quad S=C-\beta=\beta-1>0 .
$$

Each of $u,v$ is idle for at least $S$ units. Select $S$ units of idle time of $u$ and call them $A$, and $S$ units of idle time of $v$ and call them $B$. These sets are disjoint. On $A$ the job $v$ is busy, on $B$ the machine $u$ is busy. The selected sets can be finite unions of intervals and we scan **only those intervals**, backward throughout. An earlier point in the scan is later in the original schedule. Ignore individual endpoints in all integrals.

Write $r_t$ for the number of running operations at time $t$, and $T_A,T_B$ for the integrals of $r_t$ on the two sets. Put
$$
 T=T_A+T_B,\qquad \delta=m\beta-1-T,\qquad \alpha=m-\beta .
$$
Since at least one operation is always running and the omitted duration is one, $\delta\ge0$. Our target is $\alpha\ge1/160$.

### The potential and the part of its increase we will need

Here we give the argument of [1, §§3.1–3.2 and 5.1] in continuous time. At a cut in the scan let $a,b$ be one plus the durations of $A,B$ already scanned. They both rise from one to $\beta$. Count each operation's work once, at the job on $A$ and at the machine on $B$. For a vertex $i$, call its counted set $K$ and the other set $O$. Define

* $X_i$ as the busy time already scanned on $K$,
* $Y_i,Z_i$ as the busy times on the scanned and remaining parts of $O$, respectively,
* $D_i$ as one plus the scanned duration of $O$, so it is $b$ for jobs and $a$ for machines,
* $\lambda_i=\beta-\text{(total busy time on }A\cup B\text{)}$.

All $\lambda_i$ are nonnegative, $\lambda_u=\lambda_v=1$, and on each side the sum over the remaining vertices is $\delta$. Call these remaining vertices regular. Set
$$
 U_i=\beta-\text{(remaining busy time on }K\text{)}
     =\lambda_i+X_i+Y_i+Z_i,\qquad V_i=D_i+Z_i.
$$
Both denominators are nondecreasing and lie in $[1,\beta]$. The potential is
$$
      \Phi=\frac1{ab}+\sum_i \frac{X_i}{U_i V_i}.
$$
For every regular vertex active on its counted set, write
$$
 \rho_i=\frac{\lambda_i+(1-Y_i/D_i)Z_i}{V_i U_i^2},
$$
and set $\rho_i=0$ otherwise. In particular these quantities are nonnegative. Then
$$
   1\le\Phi\le\Phi_{\rm end}=\frac{T+1}{\beta^2}\le\frac m\beta,
   \qquad
   \alpha\ \ge\ \frac{\delta}{\beta}
                  +\beta\int\sum_i\rho_i(t)\,dt .                 \tag{2}
$$

Indeed on a $B$ interval the derivative of the term for a busy machine is
$$
       \frac{U_i-X_i}{V_iU_i^2}
        =\frac{Y_i}{a U_i^2}+\frac{\lambda_i+(1-Y_i/a)Z_i}{V_iU_i^2}.
$$
The machine $u$ contributes exactly $1/(ab^2)$, canceling the first term's decline. The only other declines are at idle jobs $j$, of magnitude $X_j/(U_j V_j^2)\le X_j/(a V_j^2)$. Each unit of $X_j$ ran on a machine $i$ which must now be busy by the backward scan property. Over the remaining $B$ time all idleness of $i$ must be covered by activity of $j$. Hence $U_i\le V_j$, as these are $b$ plus those two durations. Charge that unit to $Y_i$. The resulting declines are covered by $\sum_i Y_i/(a U_i^2)$. The argument on $A$ interchanges jobs and machines. Integrating the derivative and using the endpoint values gives (2).

Take a pair of times, one from each set. If $A$ comes first in the scan, count jobs busy on both. Otherwise count machines busy on both. Let $I$ be the integral of this count over pairs. It equals the integral of $Z_i$ over active regular vertices on their counted sets, summed over vertices. Since $D_i-Y_i\ge1$, (2) gives
$$
   \alpha\ge\frac{\delta}{\beta}+\frac{I}{\beta^3},
   \qquad I\ge S(T-mS)=S(m-1-\delta).                         \tag{3}
$$
The last bound uses the pointwise lower bound $r_s+r_t-m$ for either order. In particular $\alpha\ge0$.

In what follows suppose for contradiction that $\alpha<1/160$. Then $\beta>150$. Indeed (3) gives $\alpha\ge (\beta-1)(m-1)/\beta^3\ge(m-1)^2/m^3$, since $\beta>m-1/160$ and $(z-1)/z^3$ decreases above $3/2$. This excludes $2\le m\le150$. Also $\delta\le\alpha\beta$. We next use information lost by replacing every denominator in $\rho_i$ by $\beta$.

## One of the two sets must have a high average

Stop when either selected duration first reaches $l=p\beta$, where $p=2/25$, and let $L=1+l$. By transposition assume it is $A$. Write $h=rl$ for the duration reached in $B$, with $0\le r\le1$, and put $d=1/160$. Write $T_0$ for all processing scanned up to this cut. We claim
$$
          T_0\le (l+h)L\frac m\beta + (l+h+\beta)L\alpha .             \tag{4}
$$
To see this, consider the values of the variables at the cut. A regular vertex active earlier on its counted set contributed at rate at least
$$
          \beta\rho_i(t)\ge\frac{\lambda_i+Z_i}{L U_i V_i}
$$
using the cut values on the right. This holds because $1-Y_i(t)/D_i(t)\ge1/L$, $Z_i$ decreases, $U_i,V_i$ increase and $U_i\le\beta$. Thus $\sum_{i\ \mathrm{regular}} X_i(\lambda_i+Z_i)/(U_i V_i)\le L\alpha$. At the cut
$$
 U_i V_i\le (l+h)L+(l+h+\beta)(\lambda_i+Z_i)
$$
by $X_i+Y_i\le l+h$, $V_i\le L+Z_i$ and $V_i\le\beta$. For $u,v$ we have $U_i V_i=ab=(1+l)(1+h)\le(l+h)L$. Multiply by $X_i/(U_iV_i)$ and sum to obtain (4).

**Count both early portions.** Let $N$ be the integral of the negative part of $r_s+r_t-m$ over all pairs, one time from each set. Its positive part is bounded by the common-vertex count. From (3),
$$
 N\le I-S(m-1-\delta)\le d\beta^3-S(m-1),
$$
since the coefficient of $\delta$ in the upper bound is $S-\beta^2<0$. Write $P=T_A/S$ and $Q=T_B/S$. Count the deficit on the union of the two strips in the pair rectangle where at least one time belongs to the early portion. Subtract at most $lhm$ for double counting, giving
$$
 N\ge l S(m-Q)+h S(m-P)-S T_0-lhm.
$$
Indeed on each strip the negative part dominates $m-r_s-r_t$. We also have $m-P=Q-(m-1-\delta)/S\ge Q-m/S$.

Divide by $lS\beta$, use (4), and write $w=1/\beta<1/150$, so $1\le m/\beta\le1+dw$. Rearranging yields
$$
\begin{aligned}
 (1-r) Q/\beta &\ge C_0-rC_1,\\
 C_0&=1-(p+w)(1+dw+(1+1/p)d)
                   -\frac{d}{p(1-w)}+\frac{w(1-w)}p,\\
 C_1&=(p+w)\left(1+dw+d+\frac{1+dw}{1-w}\right).
\end{aligned}
$$
Here $C_1<0.18$ by substitution of $1/150$ for $w$. Also $C_0\ge6681/8000>0.835$. Indeed the value at $w=0$ is $6681/8000$, and the change divided by $w$ is
$$
 \frac{1-w}{p}-1-(1+1/p)d-(p+w)d-\frac{d}{p(1-w)}>0 .
$$
This excludes $r=1$ and gives
$$
   \frac{T_B}{S}>0.835\beta,\qquad T_A<0.171\beta^2,             \tag{5}
$$
using $T_A\le m\beta-T_B$. Counting just the first strip would lose the term proportional to $h$ needed to offset the extra early processing in (4).

## How late can the remaining work be?

Cut at the first scanned duration $\tau\ge1$ of $B$ for which the cumulative average of $r_t$ on $B$ is at least $0.82\beta$. Such a cut exists by (5). Unless $\tau=1$, the average is exactly $0.82\beta$ by continuity. Take the cut immediately when the duration is reached. Call everything through the cut early and the remainder late. Put
$$
       L=1+\tau,\qquad H=\text{late duration of }A .
$$
Here and below $L$ refers to this new cut.

Every late $A$ matching has size at least $0.41\beta$. Indeed some early $B$ matching has size at least $0.82\beta$ and each later matching must cover all its edges by busy endpoints. We will prove
$$
                              H<0.9.                              \tag{6}
$$

**An early second moment.** For a machine $i$, let $E_i$ be its early busy time on $A$ and $e_i=(E_i-L)_+$. The time $i$ is idle on $B$ is at least $E_i-1$ by the load limit. At least $e_i$ of this idle time is late. For every early $A$ operation on $i$ its job $j$ must cover this late idleness. If $e_i>0$, this rules out $j=v$, so that job contributes at rate
$$
           \beta\rho_j\ge \frac{Z_j}{L\beta^2}\ge \frac{e_i}{L\beta^2}.
$$
Consequently (2) gives
$$
              \sum_i e_i^2\le\sum_i E_i e_i\le\alpha L\beta^2.    \tag{7}
$$

**A lower bound from late work.** Assume $H>0$. Pair an early $B$ time $s$ with a late $A$ time $t$. For each machine busy on both with $\lambda_i\le1$, use the weight $w_i=1-Y_i(s)/a(s)$. All other weights are zero. We claim that their sum, averaged over these pairs, is at least $c\beta$ with $c=0.05$.

For $r_s\ge0.59\beta$, all $A$ matchings following $s$ have size at least $0.295\beta$. By (5) this implies
$$
    \sum_i Y_i(s)\le T_A-0.295\beta(\beta-a(s))
                       \le 0.171\beta a(s).
$$
The number of common machines is at least $r_s+0.41\beta-m$, all regular. At most $\delta$ machines have $\lambda_i>1$. Therefore the total weight is at least $r_s+0.41\beta-m-0.171\beta-\delta$. This bound remains valid for smaller $r_s$, when it is negative. Averaging gives the claim since $m=\beta+\alpha$ and $\delta\le\alpha\beta$.

For a positive weight,
$$
       U_i(s)\le 1+\tau+E_i+H\le2L+H+e_i.
$$
Integrate $\beta\rho_i$ over the early $B$ times, retaining only the part of $Z_i$ on late $A$. With $V_i\le\beta$ we get
$$
 \alpha\ge\int\!\!\int\sum_i\frac{w_i}{(2L+H+e_i)^2}\,dt\,ds
       \ge\frac{c\beta\tau H}{(2L+H+\sqrt{\alpha\beta L/c})^2}.   \tag{8}
$$
For the second bound the total weight is at least $c\beta\tau H$. The weighted mean square of $e_i$ is at most $\tau H\sum_i e_i^2/(c\beta\tau H)\le\alpha\beta L/c$. Use Cauchy–Schwarz and convexity of the reciprocal square.

If $H\ge0.9$, divide the denominator inside the square in (8) by $\sqrt{\beta\tau H}$. The first two terms together are less than $2.14$ after division. To see this, write
$$
 \frac{(2L+H)^2}{\beta\tau H}
 =\frac{4L^2}{\beta\tau H}+\frac{4L}{\beta\tau}+\frac H{\beta\tau}.
$$
This is convex as a function of $H$, so its maximum on $[0.9,\beta]$ is at an endpoint. Use $L/\tau\le2$ and $L^2/(\beta\tau)\le150/149$, the latter from $1\le\tau\le\beta-1$. At $H=0.9$ the bound is $4(150/149)/0.9+(8+0.9)/150$, and at $H=\beta$ it is $4/149+8/150+1$. Both are below $2.14^2$. The remaining square root after division is at most $\sqrt{2d/(0.9c)}<0.53$. Hence $\alpha\ge0.05/(2.67)^2>1/160$, proving (6).

## The early work cannot fit

For every regular job $j$, write $d_j,d'_j$ for its early and late idle times on $B$ and $z_j=S-\tau-d'_j$ for its late busy time there. Its total busy time on $A$ is $1+d_j+d'_j-\lambda_j$. By (6) more than $0.1+d_j-\lambda_j$ of that work is early. On each such early interval $Z_j\ge z_j$ and $D_j\le L$. Hence
$$
      \alpha L\beta^2\ge\sum_j (0.1+d_j)z_j-\delta\beta .         \tag{9}
$$
If $\tau\le10$ then $0.1\sum_j z_j\ge0.1(T_B-10m)>12d\beta^2$ by (5) and $\beta>150$. But $L\le11$ and $\delta\beta\le d\beta^2$, contradicting (9).

If $\tau>10$ the early average is exactly $0.82\beta$. Thus
$$
 \sum_j d_j=(m-1-0.82\beta)\tau,
 \qquad \sum_j(d_j+d'_j)=T_A-S-(m-1)+\delta .
$$
The second identity sums the job load equations, excluding $v$. Since $d_j\le\tau$,
$$
\begin{aligned}
 \sum_j d_jz_j
 &\ge S\sum_j d_j-\tau\sum_j(d_j+d'_j)\\
 &=\tau\{S(m-0.82\beta)+(m-1)-T_A-\delta\}\\
 &>0.009\beta^2\tau .
\end{aligned}
$$
For the last step use $m\ge\beta$, $T_A<0.171\beta^2$ and $\delta<d\beta$. Substitution in (9) forces $d(2+\tau)>0.009\tau$, impossible for $\tau>10$. This contradiction proves the theorem. $\square$

## Interpretation and checks

Unequal durations make the backward scan continuous, so the integrality argument for unit operations in [1, §5.2] no longer applies. The new estimates use both an early portion of the scan and a later cut determined by the observed matching sizes. They control concentration of work even when a small number of machines could otherwise account for most of the early processing.

The replay enumerates dense schedules with all durations in $\{0,1,2,3,4\}$ for $m=2$ and $\{0,1\}$ for $m=3$, using exact rational arithmetic after rescaling. It also tests selected cuts of larger examples and the constants used in the contradiction. Lean checks the prefix product bound, the two-strip inequality, the late idleness implication, the loss estimate in the weighted count, the supporting line for the reciprocal square and two steps in the final job balance. The continuum potential argument and the global theorem are proved on paper. The coefficient $1/160$ is a convenient explicit choice. Whether it can be raised to one for every $m$ remains the question of [1, §6].

## Reference

[1] Weitian Tong, Yao Xu and Jianming Dong, [A sharp makespan bound for dense open shop schedules: Resolving the Chen–Strusevich conjecture][1], arXiv:2612.32663v1 (2026), §§3–6.

[1]: https://arxiv.org/abs/2612.32663
