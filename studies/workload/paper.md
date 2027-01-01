## Abstract

In a nonpreemptive open shop, a job visits each machine once, in any order. We prove that for every fixed $\varepsilon>0$ and all sufficiently large numbers $m$ of machines, the longest machine load $M$ is an attainable makespan whenever $M\ge(2+\varepsilon)mK$, where $K$ is the longest operation. Together with Sevastyanov's 1995 examples failing arbitrarily close to $(2m-2)K$, this determines the leading constant of the sufficient-load threshold. We give no explicit first machine count for a specified tolerance. The proof gives a randomized algorithm of expected polynomial running time for rational data in the stated range. We construct short stretches of nearly equal operations on each machine, allowing permutations with very small changes in timing. A weighted matching assigns operations to positions and separated time intervals. We complete it by local exchanges whose effect on other machines is bounded using additional weighted tests in the matching step.

## 1. The sufficient load

An operation $(i,j)$ occupies machine $i$ and job $j$ simultaneously for one uninterrupted interval of duration $p_{ij}\ge0$. Here $1\le i\le m$ and $1\le j\le n$. An interval may end when another begins. Zero operations require no resources. There are no precedence constraints. Write
$$
 K=\max_{i,j}p_{ij},\qquad M=\max_i\sum_j p_{ij}.
$$
The makespan is the finish time of the last operation when all start times are nonnegative. Every schedule has makespan at least $M$. Let $\eta(m)$ denote the sufficient-load threshold, the infimum of $\rho$ such that every instance with $M\ge\rho K$ can finish by $M$.

The question is how much total work ensures enough flexibility to attain this lower bound **exactly**. [Woeginger, Open Problem 6, p. 4:7](https://doi.org/10.4230/LIPIcs.STACS.2018.4) asks for good upper and lower bounds. [Cherniavskii, Koshelev, Kupavskii, Moiseev, Ozhegov and Shekhovtsov, Theorem 1](https://arxiv.org/abs/2611.38982v1) recently proved a linear upper bound $23m$ with a deterministic polynomial-time algorithm. They also announce $6m$ on p. 2 and omit the proof. The [1995 lower bound of Sevastyanov](https://doi.org/10.1287/moor.20.1.90) is $2m-2$. The proportionate case, in which all machines see the same length for each job, already has that sharp threshold by [Sevastyanov, 2019](https://doi.org/10.33048/semi.2019.16.023).

**Theorem 1.** For every fixed $\varepsilon>0$ and all sufficiently large $m$, every open shop with $M\ge(2+\varepsilon)mK$ admits a schedule of makespan $M$. For rational durations one can construct a schedule in expected polynomial time on these instances. In particular
$$
                   \lim_{m\to\infty}\frac{\eta(m)}m=2.
$$

Here is the obstruction that explains the constant. Take a job of duration one on each machine and $2m-3$ further jobs of duration $a$ on each, with $0<a<1$. To finish by $M=1+(2m-3)a$, no machine may idle. The unit operations therefore start at times $ka$ with integers $0\le k\le2m-3$. Two cannot have the same or consecutive indices. The $m-1$ pairs $\{0,1\},\{2,3\},\dots$ permit at most $m-1$ choices, a contradiction. Let $a$ increase to one.

### Strategy

The difficulty is that even a very small upward error per operation can break feasibility. A machine with load $M$ cannot pay for that error. We permute a group of operations of nearly equal length within an interval of exactly their total length. We call such a group, along with a small amount of additional work, a packet. Its regular positions have spacing $p$, the group's average length. The small amount of additional work can include one operation of arbitrary length, called an anchor, at a position chosen before the regular assignment.

Give each job its own grid of cells of width just over one. Make nearly half the cells active with no active neighbors. Assign each operation's nominal midpoint to a different active cell of its job. Even after a small timing error this prevents simultaneous use of the job. The factor two in our upper bound comes from this separation.

A regular assignment uses an operation, a position and a job cell. We need an exact matching on the first two sides. Simple uniform weights can overload job cells when their width is a noninteger multiple of the local spacing. We correct multiplicities in each cell by using a fictitious infinite lattice. Random grid offsets then balance the weights at the positions as well.

We use a partial matching with small losses against many tests, including tests that depend on **pairs of packets**. Colors, meaning active job cells, held out from this matching allow us to repair every loss. An exchange in one packet can remove options at distant machines. The pair tests bound this effect even at the particular positions left empty by the first matching.

We give the proof for $K=1$ by scaling. The all-zero case is immediate. By the $23m$ theorem it suffices to consider
$$
              (2+\varepsilon)m\le M\le23m,\qquad 0<\varepsilon\le1.
\tag{1}
$$
Set $L=\lceil m^{1/10}\rceil$. Constants in the proof are fixed before $m$ grows. All families over which we take union bounds have polynomial size unless expressly indicated. Events said to hold with high probability have probability tending to one as $m$ grows, uniformly over (1).

## 2. Matching while controlling many losses

We give the needed version of the random matching argument. It is related to [Ehard, Glock and Joos, Theorem 1.2](https://arxiv.org/abs/1907.09946), which finds pseudorandom matchings for many edge weights in uniform hypergraphs with small pair degrees. Here an elementary version suffices and makes the algorithm explicit.

We use the following estimates throughout. For independent inputs with changes bounded by $c_i$, a function deviates from its mean by $t$ in either direction with probability at most $2\exp(-2t^2/\sum c_i^2)$ by bounded differences. For Bernoulli inputs with probabilities $q_i$ we will also use
$$
  2\exp\left[-c\min\left\{t^2/\sum_i q_i c_i^2,\ t/\max_i c_i\right\}\right]
\tag{2}
$$
as a bound, with an absolute $c>0$. Indeed the martingale of conditional means has increments bounded by $c_i$ and conditional variances at most $q_i c_i^2$. For a mean-zero increment $Z$ and $|\lambda Z|\le1$, use $e^{\lambda Z}\le1+\lambda Z+\lambda^2 Z^2$, take conditional expectations, and iterate. Choosing $|\lambda|$ as the smaller of $1/\max c_i$ and $t/(2\sum q_i c_i^2)$ proves (2). This argument also proves the same estimate for sums of independent centered variables using bounds on absolute values and the sum of their variances.

**Lemma 2.** Consider polynomially many vertices and edges, each edge containing two or three vertices. Assign nonnegative edge weights $d_e$. Write $d(v)=\sum_{e\ni v}d_e$. Suppose every pair of distinct vertices has weight of incident common edges $O(1/L)$. Fix a set of target vertices. A test gives values $a_v\in[0,1]$ supported on targets, with at most one positive value on any edge, and a scale $B\ge L$. Suppose we have polynomially many tests, each with $\sum_v a_v\le C B$ for a common fixed $C\ge1$.

For every $\xi>0$ there is $\zeta>0$, depending only on $C,\xi$, such that if
$$
 d(v)\le1+\zeta\ \text{for all vertices},\qquad
 d(v)\ge1-\zeta\ \text{for targets},
$$
then with high probability a randomized procedure finds a matching leaving unmatched weight at most $\xi B$ in every test. It uses polynomially many operations and rational probabilities of polynomial bit length for rational input weights, taking fixed rational parameters.

**Proof.** We may assume $\xi<1$. Choose small positive constants $b,\lambda$, to be specified, and take $\zeta\le b/8$. Multiply all weights by $1-b/2$. They now give maximum degree at most $1-b/4$ and target degrees at least $1-b$.

A round uses the current weights and proceeds as follows.

1. Select each edge independently with probability $\lambda d_e$. Keep as matching edges precisely the selected edges meeting no other selected edge.
2. Delete every vertex on a selected edge, including those on discarded selections. Use an additional independent coin for each vertex so that its probability of survival is exactly $1-\lambda$. The survival factor from this coin is
$$
                 (1-\lambda)\Big/\prod_{e\ni v}(1-\lambda d_e).
$$
This is at most one by the union bound when $d(v)\le1$. Each auxiliary deletion probability is at most $\lambda$.
3. Keep only edges whose vertices all survive and multiply their weights by $(1-\lambda)^{1-|e|}$.

Run $R$ rounds where $R$ is the least integer with $C(1-\lambda)^R\le\xi/8$. Abort if the degree bound of one fails or if any surviving target drops below $1-2b$. We show that abort has vanishing probability and the losses are small. The pair bound remains $O(1/L)$ deterministically, since $R$ is constant.

**Degrees.** Conditional on the past before a round, a set $S$ of up to three vertices survives with probability
$$
 (1-\lambda)^{|S|}
 \prod_{e:\,e\cap S\ne\varnothing}(1-\lambda d_e)^{1-|e\cap S|}
 = (1-\lambda)^{|S|}(1+O(1/L)).
$$
Indeed, multiplying their marginal probabilities counts one proposal coin multiple times only for an edge containing at least two of them. The total weights of such edges are $O(1/L)$, and each factor $1-\lambda d_e$ is bounded away from zero. On conditioning that $v$ survives, all coins touching it are fixed at no deletion and the others remain independent. Thus the next degree of $v$ has conditional mean $d(v)+O(1/L)$ by the chosen rescaling.

For another vertex $u$, the total rescaled weight of current edges containing $u,v$ is $O(1/L)$. Use this as the influence of deleting $u$ on the degree of $v$. A coin has change bound the sum of at most three such influences, hence $\max c_i=O(1/L)$. Also $\sum_i q_i c_i=O(1)$, since the sum of influences over $u$ is $O(1)$ and the sum of deletion probabilities from individual coins touching a given $u$ is at most $2\lambda$. By (2) the degree changes by at most $b/(8R)$ with probability $1-\exp(-\Omega(L))$ conditional on survival. This holds simultaneously for all surviving vertices and rounds with high probability, so the stated abort conditions are avoided.

**Selections and collisions.** In a fixed test let $W$ be its current total over surviving vertices before a round and let $a_e=\sum_{v\in e}a_v\le1$. Fix a small $\eta>0$. All deviations in this paragraph and the next two are allowed absolute error $\eta B$. The surviving test weight has mean $(1-\lambda)W$ and concentrates within that error by (2), with $\max c_i\le3$ and $\sum_i q_i c_i\le2\lambda W$. The selected test weight $\sum_e X_e a_e$, with $X_e$ the proposal indicators, has mean at least $\lambda(1-2b)W$ and also concentrates, with $\max c_i\le1$ and $\sum_i q_i c_i\le\lambda W$. Failure probabilities are $\exp(-\Omega(B))$.

To bound the selected weight lost in collisions, independently split the edges into red and blue by fair coins for analysis. For a fixed split expose the blue proposals first. Put
$$
 Y=\sum_{f\ {\rm blue}} X_f
       \sum_{\substack{e\ {\rm red}\\e\cap f\ne\varnothing}}d_e a_e.
$$
The coefficients of $X_f$ are at most three. By interchanging the sums the mean is at most $3\lambda W$. Thus $Y\le3\lambda W+\eta B$ except with probability $\exp(-\Omega(B))$. Now expose the red proposals. The selected red weight touching a selected blue edge has conditional mean at most $\lambda Y$ and coefficients at most one. It is therefore at most $3\lambda^2W+2\eta B$ with the same type of error probability.

Given all selections, let $T$ be the total selected weight on edges meeting other selections. The expected red weight touching selected blue edges, over the auxiliary split, is at least $T/4$ by fixing one witness for each collision. This red weight is at most $T$, so it is at least $T/8$ with probability at least $1/7$. Consequently
$$
                      T\le24\lambda^2 W+16\eta B
$$
except with probability $\exp(-\Omega(B))$. This removes the split entirely from the procedure.

**Total loss.** In one round, deleted weight minus weight on kept matching edges is at most
$$
              (2b\lambda+24\lambda^2)CB+18\eta B
$$
on the good events. The final surviving weight is at most $(\xi/8+R\eta)B$. Take $b=\lambda$ small enough that $26R\lambda^2 C\le\xi/4$, possible as $R=O_{C,\xi}(1/\lambda)$, and then $19R\eta\le\xi/4$. Conditional bounds at every step and a union bound over all rounds and tests prove the assertion. Products in the auxiliary coins have polynomially many factors and each surviving weight is just a fixed multiple of an original weight. This proves the arithmetic assertion as well. $\square$

## 3. Building and scattering packets

Choose fixed $\gamma,\theta>0$ smaller than $1/10$ and $\rho>1/(2+\varepsilon)$ so that, with $\tau=1+\gamma$,
$$
                    \frac{2\tau\rho}{1-\theta}<1.
\tag{3}
$$
Here $\theta$ will be the proportion of colors held in reserve. Fix $0<h<\gamma/100$. We use a further small fixed $\delta>0$ to bound exceptional losses. It can be taken arbitrarily small at fixed $\gamma,\theta,h$. The order of the remaining choices is specified in §8.

Pad each machine's load to $M$ by private dummy jobs with operations at most one. Merge any two jobs whose lengths sum to at most one on every machine, taking coordinatewise sums. Repeat until impossible. A schedule of the merged instance can be split back by running each pair of constituents consecutively inside its operation. Distinct occurrences of the merged job were disjoint, so splitting in this way is safe. After merging, at most one job has all lengths at most $1/2$. Total work is $mM$, hence the new number of jobs is at most $2mM+1=O(m^2)$. Each job has at most one positive operation per machine. We will use this property repeatedly.

### Removing sparse duration classes

On each machine separately set aside lengths below $m^{-4}$. Divide the rest into geometric bins, with successive endpoints in ratio $1+h/L$. There are $O_h(L\log m)$ bins per machine. Perform the following steps until neither applies.

* If a nonempty bin has remaining total length less than $L$, mark all its remaining operations as rare and remove them from that bin.
* If a job not yet designated exceptional has at least $\delta m$ rare operations of length greater than $h/4$, designate it exceptional and remove its remaining operations from all bins.

Rare marks persist. No bin can be marked twice. The total rare length on any machine is $O_h(L^2\log m)$, so there are $O_{h,\delta}(L^2\log m)$ exceptional jobs by charging at least $\delta m h/4$ rare work to each. We classify all positive operations as follows.

* All operations of exceptional jobs are anchors. For every other job, called ordinary, its rare operations longer than $h/4$ are also anchors. Each ordinary job has fewer than $\delta m$ anchors.
* Among the remaining operations, those set aside or marked rare are called tiny. They have length at most $h/4$ for large $m$.
* All others are regular. Each belongs to a bin whose remaining total is at least $L$.

On any one machine the number of anchors and the total tiny length are $O_{h,\delta}(L^2\log m)$. This uses the bound on the number of jobs for lengths below $m^{-4}$ and at most one appearance per exceptional job.

### Time templates

In each remaining bin form groups of regular operations. Accumulate until the sum reaches $L$, repeating and appending a final remainder below $L$ to the last group. For a group with $N$ regular operations write $p$ for their average and $\ell=Np$ for their total. Then
$$
 L\le\ell\le2L+2,\qquad m^{-4}\le p\le1,\qquad N\ge L.
\tag{4}
$$
Any subset has total length differing from its size times $p$ by at most $4h$, since the diameter of the bin is at most $ph/L$. There are $\Omega(m/L)$ groups on each machine. Place at most one anchor in each group and scatter the tiny operations in loads of at most $h$ per group. This is possible because $L^2\log m=o(m/L)$ and every tiny operation fits in a quarter of such a load. For example, fill groups sequentially, wasting at most $h/4$ of capacity at each change of group.

A resulting packet $P$ has length $D_P=\ell_P+q_P+t_P$, where $q_P$ is the anchor length or zero and $t_P\le h$ is the tiny total. In particular $L\le D_P\le3L$ for large $m$. Every job represented in a packet occurs there just once. Write $J_P$ for the set of its **regular** jobs, so $|J_P|=N_P$.

Arrange the packets on each machine in any cyclic order on a circle of circumference $M$. Initially put $N_P$ nominal regular slots of width $p_P$ first in each packet, then the anchor if any, then a trailer of length $t_P$. Choose an independent uniform cut on each machine, conditioned to lie inside regular slots of an anchor-free packet, and snap to the beginning of the containing slot. The conditioning discards an $o(1)$ fraction of the circumference, since packets containing anchors occupy $O_{h,\delta}(L^3\log m)=o(m)$ length in total and the tiny totals are $o(m)$. Snapping moves the cut by at most one. Open out the templates on the time interval $[0,M]$. A packet crossing the cut now consists of two pieces, still considered one packet. It has no anchor.

**Lemma 3 (density).** With high probability the following bounds hold for every job $j$ and real $x$. Sum over packets containing an operation of $j$ with a piece meeting $[x-6,x+6]$. Then
$$
             \sum_P\frac1{\ell_P}\le\rho .
\tag{5}
$$
Restricting to packets where $j$ is an anchor and $j$ is ordinary, the bound is $\delta$.

**Proof.** It suffices to check integer centers with radius seven in the range near $[0,M]$. Contributions come from independent machines, one possible packet per machine for the job. Before conditioning and snapping the probability to meet the enlarged window of radius eight on the circle is at most $(D_P+16)/M$. Conditioning costs a factor $1+o(1)$. Hence each expected contribution is at most $(1+o(1))/M$ by (4). The full sum has mean at most $1/(2+\varepsilon)+o(1)$, and the restricted sum at most $\delta/(2+\varepsilon)+o(1)$. Each term is bounded by $1/L$, so the sum of variances is $O(1/L)$. Estimate (2) and a union bound give both conclusions. $\square$

In particular, an interval of length at most $30L$ meets $O(L)$ packets of a job, or $O(\delta L)$ of its anchor packets if ordinary. To see this, use a grid of spacing $L$ on the circle extending the interval by $3L$ on each side. Every contributing packet contains a grid point there. At a point use (5) and $\ell_P\le3L$. The same reasoning works across the cut by splitting into two intervals. These counting constants are absolute.

### What moves and what stays fixed

From now on a packet's nominal endpoints and its cut, if any, are fixed. In an anchored packet we will move the anchor from the end of the nominal regular slots to immediately before one of them, shifting subsequent slots by $q_P$. The nominal midpoint of a regular assignment is the center of its slot after this move. The nominal midpoint of an anchor is its inserted center. A tiny operation is specified by a **start** at a regular slot's left endpoint after the anchor move. Its nominal midpoint for the assignment is taken to be that start. Several tiny operations may choose the same start.

To execute the template, place the regular operations in the assigned slots in order with their true lengths. Place the anchor where indicated, and run tiny operations consecutively just before their indicated regular operations. The trailer disappears. On a cut packet perform the cut at the corresponding regular boundary before any tiny operations assigned there. Use the resulting linear order without idle time. Every nominal midpoint just defined differs from its actual counterpart by at most $12h$. Indeed, before cutting, any regular prefix differs from its nominal length by at most $4h$, and any rearrangement of tiny work contributes at most $h$ of shift. A regular midpoint has a further change at most $h$ from its own half-length, and a tiny midpoint is within the same $h$ of tiny mass. The cut introduces a common origin shift of at most $5h$. The order relative to the cut is preserved, so the comparison holds on the line, including at the two ends. Complete packet totals have no error. Thus nominal midpoints of one job separated by at least $\tau$ ensure its actual disjointness, since $\tau-24h>1$.

## 4. Colors and anchors

On the entire time line, independently per job $j$, choose a uniform offset in $[0,\tau)$ for its grid of half-open cells of width $\tau$. Use indices in $\mathbb Z$. Choose a uniform integer shift modulo a large fixed integer $A$ to partition the cells into consecutive blocks of size $A$. In each block always leave its last cell inactive and independently choose one parity of the remaining positions by a fair coin. Cells of this parity are active. Each given cell is active with probability
$$
                      \beta=\frac{A-1}{2A}.
$$
Two active cells cannot be adjacent, including across block boundaries. An active job cell will be called a color. We assign at most one operation to each color, with its nominal midpoint inside that cell. This suffices by §3. We can take $A$ as large as needed. Require
$$
                 \tau\rho/(\beta(1-\theta))<1,
\tag{6}
$$
which is possible by (3).

A cell is interior to a piece if it lies entirely in it at distance at least four from its endpoints. For an anchor, any interior cell of its packet permits the anchor's nominal midpoint there. The possible midpoint locations before regular slots form a progression of step $p_P\le1<\tau$ from $q_P/2$ after the beginning to within four of the end. Use the first possible location in the assigned cell. For a tiny operation we use interior cells also at distance at least four from any inserted anchor interval. After insertion each such cell contains a regular slot start by the same mesh bound, including in either piece of a cut packet. We take the first such start. These requirements exclude only $O(1)$ cells per packet beyond those lost at its endpoints.

For every job and each of its packets the number of active interior cells, before excluding any anchor interval, is
$$
                    \beta\ell_P/\tau+o(L)
\tag{7}
$$
with high probability simultaneously. Indeed the relevant cells form at most two intervals of total cardinality $\ell_P/\tau+O(1)$. Conditional on the grid and block shift, the complete blocks have expected fraction $\beta$, with only $O(A)$ error on the ends. Independent parity choices give deviations at most $L^{2/3}$ except with probability $\exp(-\Omega_A(L^{1/3}))$ by bounded differences. The same estimate applies for a fixed job upon union over its packets. For definiteness condition on the corresponding good count event for each job separately. This preserves independence across jobs and changes probabilities and expectations of bounded variables for each job by at most $\exp(-\Omega_A(L^{1/3}))$ times a constant times their bounds. All these events together have probability tending to one.

Assign the anchors of each job to distinct active interior cells of their packets. To see this is possible, give each anchor a uniform fractional distribution over these colors. The total received by any color is at most
$$
                  (1+o(1))(\tau/\beta)\rho <1
$$
by (5) and (7), evaluating at the cell center. Thus the fractional assignment is a convex combination of injective assignments. One may pad the matrix to a square doubly stochastic matrix with extra rows, repeatedly take a perfect matching on positive entries by Hall's theorem, subtract the least matched entry from the matching and continue. The subtracted amounts give the required mixture. Draw from it independently per job. The positions of all anchors, and hence of all regular slots, are now fixed for a given outcome.

We record two distinct controls on anchor use for an ordinary job $j$.

* In a packet or its two pieces, only $O(\delta L)$ cells of $j$ can be consumed by its anchors elsewhere, counting all cells meeting these pieces. This follows from the interval count after Lemma 3.
* At a fixed point $x$, conditional on the job's grid and active cells, the probability that its cell there is consumed is $O(\delta)$. This follows by summing the uniform anchor marginals using the restricted version of (5).

The constants are absolute for sufficiently large $A,m$. In particular they require no bound on how an individual anchor's assignment depends on other anchors of its job. For each packet $P$ the slot positions depend only on the randomness of its own anchor's job, if present. That job is distinct from every regular or tiny job of $P$. Thus **conditional on those positions alone**, the random data of these latter jobs are still mutually independent with their original per-job laws.

## 5. Assigning regular and tiny operations fractionally

Mark each color independently for the reserve with probability $\theta$. This can equivalently be done with independent marks on all cells, using only marks on active cells. A main color is an active, unconsumed, nonreserve cell. A reserve color is an active, unconsumed, marked cell. The following random properties are all required simultaneously. We may prove a within-packet property conditional on the positions in that packet and then take a union bound. In arguments using independent blocks we can ignore conditioning on good counts (7) and then divide failure probabilities by the probability of those good counts, $1-o(1)$. The anchor losses will either be subtracted deterministically or estimated with the anchor marginals.

The hypergraph for the main assignment has vertices for each regular or tiny operation, each regular slot and each main color. The operations and slots are targets. In formulas within packet $P$ abbreviate $N_P,\ell_P,p_P$ by $N,\ell,p$ and put
$$
                     F=\frac{\tau}{\beta(1-\theta)\ell}.
$$

* For each regular operation in $P$, consider every slot center $x$ of $P$. If the operation's job cell $I$ at $x$ is a main color, include the triple consisting of that operation, slot and color. Give it weight
$$
                   \frac F{n(x,I)},\qquad
             n(x,I)=|(x+p\mathbb Z)\cap I|.
\tag{8}
$$
* For each tiny operation include an edge to each main color of its job meeting the interior and anchor-distance conditions of §4 in this packet. Give it weight $F$.

Here and below a slot is identified by its packet and its index there. Consecutive slot centers in a packet have separation at least $p$ even on opposite sides of the anchor. In a cut packet the two pieces are separated on the line by $M-D_P$. Within either uninterrupted stretch the centers form a segment of the lattice in (8).

**Lemma 4.** All color degrees are at most $\tau\rho/(\beta(1-\theta))$. Every pair degree is $O(1/L)$. Given any fixed $\zeta>0$, for small enough $\delta$ and large enough $A,m$, with high probability all target degrees are between $1-\zeta$ and $1+\zeta$.

**Proof.** For a regular operation and a particular color, its total weight is at most $F$. Indeed from any of its slots in that cell, the number of other centers there on either side is at most the number of lattice points on that side by minimum separation. Thus $n(x,I)$ is at least the actual count for every one of these slots. A tiny operation contributes at most $F$ as well. Sum over the job's packets meeting the cell, using (5) at its midpoint. This proves the color bound. A regular edge weighs at most $C_0/N$ for an absolute $C_0$, since $n(x,I)\ge\lfloor\tau/p\rfloor\ge\tau/(2p)$. A slot and a color determine at most one incident edge by job distinctness within the packet. The same is true for an operation and slot. These facts give all pair bounds.

**Operation degrees.** If all cells were used, each full cell away from endpoints, the cut and the anchor interval would have total $F$ in (8) because the actual count equals the lattice count there. Only $O(1)$ cells close to these boundaries need be discarded or treated partially. The analogous statement for tiny operations holds directly. The number of full cells in the remaining bounded number of stretches is $\ell/\tau+O(1)$. After activity and nonreserve requirements, but before subtracting consumed colors, the sum is
$$
             F\left(\beta(1-\theta)\ell/\tau+o(L)\right)=1+o(1)
$$
with high probability. Use the block estimate of (7) with the independent marks included in each block. This holds at the random positions of the packet by the independence in §4. All these jobs are ordinary. Removing their consumed colors costs at most $O(\delta L)F=O(\delta)$ per operation.

**Slot degrees.** For fixed $x$ with a uniform cell offset,
$$
                   \mathbb E\,n(x,I)^{-1}=p/\tau .
\tag{9}
$$
In fact the distance $y$ from the left end of the cell to $x$ is uniform on $[0,\tau)$. For $y$ with a given residue modulo $p$, the number of representatives of that residue in $[0,\tau)$ is precisely $n(x,I)$. Integrating the reciprocals first over representatives gives one for every residue in $[0,p)$, proving (9).

Conditional on the slot position in this packet, its $N$ possible contributions are independent across regular jobs. Before conditioning on (7) and ignoring consumed colors, each has mean
$$
                   \beta(1-\theta)F\,p/\tau=1/N
$$
by (9) and the uniform block shift. Conditioning on (7) costs $o(1/N)$ because each contribution is bounded by $C_0/N$. The probability bound on anchor consumption at $x$ costs at most $O(\delta/N)$ more in expectation. By bounded differences the sum differs from its mean by any fixed tolerance with failure probability $\exp(-\Omega(N))$. This completes the proof by a union bound. $\square$

### What the reserve offers

For each packet form the bipartite graph on regular operations and regular slots in which a pair is an edge if the operation's job cell at that slot center is a reserve color. Several edges of one row may use the same color. The number using any particular color is at most
$$
                  1+\tau/p\ \le\ 3N/L .
\tag{10}
$$
Write $\kappa=\theta/20$.

**Lemma 5.** With high probability each tiny operation has at least $\kappa L$ eligible reserve colors. In every packet the reserve graph has minimum degree at least $\kappa N$ on both sides. Moreover, for every pair of subsets $U,V$ of its two sides with $|U|,|V|\ge\kappa N/4$, the number of edges between them is at least $\kappa |U||V|$.

**Proof.** For tiny operations use the proof of Lemma 4 with probability $\theta$ in place of $1-\theta$ when counting marked cells, then deduct $O(\delta L)$ colors. For each slot the independent contributions of its rows now have means at least $\beta\theta-O(\delta)-o(1)$. This gives the minimum slot degree.

For the other conclusions fix the slot geometry, all offsets and block shifts of the rows, and ignore consumption and good-count conditioning initially. In any row the number of positions in last cells of blocks is
$$
              O((1+\ell/A)(1+\tau/p))=O(N/A+N/L).
$$
Thus for every $V$ of size at least $\kappa N/4$, at least $9|V|/10$ of its positions in the row are outside these always blank cells, for $A$ and then $m$ large. Each such position is a reserve choice before consumption with probability $\theta/2$. The independent variables are the parity and cell marks within each block, grouped as one variable per block of a row. There are $O(NL)$ relevant variables, each affecting $O(A N/L)$ entries. For fixed $U,V$ of the stated sizes the expected edge count is at least $0.45\theta |U||V|$. Bounded differences give probability at most $\exp(-\Omega_{A,\theta}(NL))$ of falling below $0.3\theta |U||V|$. This pays for all $4^N$ pairs of subsets. For a single row against all $N$ positions the same argument with $O(L)$ variables gives failure probability $\exp(-\Omega_{A,\theta}(L))$.

Reinstate good-count conditioning as described above. By (10) the deterministic loss from anchor consumption in any row is $O(\delta N)$. For small enough $\delta$ this preserves the stated lower bounds, simultaneously over packets. $\square$

## 6. The tests for the partial matching

Use integer grid points $z$ from $-\lceil30L\rceil$ through $\lceil M+30L\rceil$. All intervals below are on the line. Cells of interest have centers within two of $[0,M]$. Take three families of tests in Lemma 2.

1. For each packet $P$ count its regular operations, with scale $N_P$.
2. For each job $j$ and $z$ count its regular and tiny operations whose packets have a piece meeting $[z-12L,z+12L]$, with scale $L$.
3. For each packet $P$ and $z$, give to each regular slot of packet $Q$ with center in $[z-4,z+4]$ the weight
$$
                          \frac{|J_P\cap J_Q|}{N_Q}.
\tag{11}
$$
Use scale $N_P$.

Each test counts at most one vertex per edge, and individual weights are at most one. Total weights are at most an absolute constant $C$ times the respective scales. This is immediate for the first family and follows from Lemma 3 for the second. For the third, each $Q$ has $O(N_Q/L)$ slot centers in the short interval by (4) and minimum separation. Hence its contribution is at most $O(|J_P\cap J_Q|/L)$. Over all contributing $Q$,
$$
               \sum_{Q:\,Q\ \mathrm{meets}\ [z-4,z+4]}
                           |J_P\cap J_Q|=O(N_P L),
\tag{12}
$$
since each job of $J_P$ has $O(L)$ such packets by Lemma 3. This proves the required bound.

Take a small fixed $\xi>0$ and then $\zeta$ from Lemma 2. With the parameters of Lemmas 4 and 5 chosen accordingly, we obtain a partial matching with the following properties.

* Each packet has at most $\xi N_P$ unmatched regular operations and the same number of empty slots.
* Each job has at most $\xi L$ unmatched operations in any window of the second test.
* The sum of (11) on empty slots is at most $\xi N_P$ for every $P,z$.

The third property controls a potential concentration of losses at one time. A bound on the total number of empty slots per packet alone allows nearly every slot in a short interval to be empty on many machines at once.

## 7. Completing every assignment

We now use reserve colors only for the new assignments. Never reuse a reserve color, even in another packet. Keep the partial matching fixed except for exchanges described below. Say a matched pair of regular operation and slot is untouched if it belongs to the initial matching and has never entered an exchange.

Pair each initially unmatched regular operation with an initially empty slot of its packet, arbitrarily and in advance. List all these requests and the unmatched tiny operations in any fixed order. For an unmatched tiny operation, choose a uniformly random still available reserve color among its eligible choices. For a regular request with operation $u$ and slot $s$ in packet $Q$, choose an ordered pair of distinct untouched matches
$$
                              (v,w),\ (y,z')
$$
in $Q$ for which the following three edges are still available in the reserve graph,
$$
                         (u,w),\quad (v,z'),\quad (y,s).
\tag{13}
$$
Choose uniformly among all such ordered pairs and use these three edges in place of the two untouched matches. Their colors belong to three distinct jobs. The two removed matches used main colors, which can simply be retired. Consequently each exchange fills the request without disturbing any other pending one.

We prove there is enough choice throughout. Fix $0<\mu\ll\kappa$ sufficiently small as below. Track two kinds of counts.

* For a job $j$ and integer center $z$, count consumed **reserve** colors of $j$ whose cell midpoints are within $8L$ of $z$.
* For every slot $s_0$ of every packet $P$, count how many reserve edges originally incident with that slot have been lost because their colors have been consumed, whether or not $s_0$ has been used.

Stop after a request if any count of the first kind reaches $\mu L$, or any count of the second kind reaches $\mu N_P$. We show that a stop has probability tending to zero.

### Availability before stopping

A packet has at most two pieces of length at most $3L$. Thus all colors of a row meeting its packet have midpoints covered by at most two of the monitored windows. A tiny operation retains at least $\kappa L-2\mu L\ge\kappa L/2$ choices. In a regular packet with $N$ slots, a row has lost at most $6\mu N$ edges by (10), and a slot has lost at most $\mu N$ by the second stopping rule. Take $6\mu\le\kappa^2/8$. Every degree remains at least $\kappa N/2$, and every cut from Lemma 5 retains at least $(\kappa/2)|U||V|$ edges by the row bound.

At most $3\xi N$ vertices on either side fail to belong to untouched matches, including all initially unmatched vertices. Take $3\xi\le\kappa/4$. There are at least $\kappa N/4$ choices of $w$ adjacent to $u$ in the available reserve graph with an untouched mate $v$. Likewise there are at least $\kappa N/4$ choices of $y$ adjacent to $s$ with an untouched mate $z'$. Between the resulting sets of $v$ and $z'$ the cut bound gives at least $\kappa^3 N^2/32$ available edges. Discard at most $N$ choices giving the same match twice. Therefore there are at least
$$
                        c_*N^2,\qquad c_*=\kappa^3/64,
\tag{14}
$$
choices for (13) for large $m$.

### Bounding the risks

Here all estimates concern conditional probabilities before a stop, with the initial matching and all geometry fixed. The constants in $O(\cdot)$ may depend on $\kappa$ but are independent of $\xi,\delta,A$. Set increments to zero after a stop.

For a job and window of the first kind, the direct requests of the job can add at most $\xi L$ in total. Indeed a chosen color with midpoint in that window meets a packet of the job within $12L$ of the same center. For a helper role $v$ or $y$ in a given request in $Q$, the probability of involving that job is $O(1/N_Q)$ by (14) and the uniqueness of the job in $Q$. There are at most $\xi N_Q$ requests of this type in $Q$. At most $O(L)$ packets of the job can contribute here by Lemma 3. Thus the sum of conditional expected increments is bounded by $O(\xi L)$.

For the second kind fix a slot $s_0$ of $P$, write $x$ for its center and let $z$ be a nearest integer. To lose an edge here the consumed color must belong to a job of $J_P$ and contain $x$. Every slot center or tiny start using that color is within $\tau$ of $x$, thus within four of $z$. A unit loss per such use is an upper bound. We separate the three roles of (13).

**Direct requests.** For each job of $J_P$, at most $\xi L$ unmatched operations in the second test at $z$ can matter. A tiny operation has probability $O(1/L)$ of choosing its one possible cell containing $x$. For a regular $u$ in $Q$, only $O(N_Q/L)$ slots $w$ fall near $x$ and each determines its untouched mate. By (14) this again costs probability $O(1/L)$. Summing gives $O(\xi N_P)$.

**The middle assignment $(v,z')$.** Only $|J_P\cap J_Q|$ helpers $v$ can matter, and at most $O(N_Q/L)$ choices of $z'$ are near $x$. Each such pair specifies both untouched matches. By (14) the probability of a loss through this role is
$$
                       O\left(\frac{|J_P\cap J_Q|}{L N_Q}\right).
$$
Sum over at most $\xi N_Q$ requests in each $Q$ meeting the short interval, and use (12). The sum is $O(\xi N_P)$.

**The final assignment $(y,s)$.** Here $s$ is prescribed. If its center is in the short interval, the probability of a loss is at most $O(|J_P\cap J_Q|/N_Q)$ by (14), with no extra $1/L$ saving. Each such $s$ is an initially empty slot used in just one request. The third test therefore bounds the sum by $O(\xi N_P)$. This is the role of the weights in (11).

### Simultaneous completion

For any one of the counts let $B$ be $L$ or $N_P$ as appropriate. Its increments $X_i$ lie in $[0,3]$, and with $b_i$ their conditional means we have just shown $\sum_i b_i\le C_* \xi B$ along every stopped history, for a constant $C_*$ depending only on $\kappa$ and absolute counting bounds. Convexity gives
$$
 \mathbb E[e^{X_i/3}\mid\text{past}]
               \le 1+(e-1)b_i/3\le e^{(e-1)b_i/3}.
$$
Iterating with the conditional means subtracted in the exponent bounds the probability of reaching $\mu B$ by
$$
                 \exp\left(-\frac{\mu-(e-1)C_*\xi}{3} B\right).
$$
Take $\xi$ small enough that $(e-1)C_*\xi\le\mu/2$. A union bound now works since there are polynomially many counts and $B\ge L$. With high probability the list is exhausted and every assignment is made. All used colors, including those of anchors, are distinct. Executing the real lengths as in §3 and undoing merging and padding gives makespan $M$.

## 8. Parameters and implementation

For clarity, fix the constants in the following order.

1. Choose $\gamma,\theta,\rho$ by (3), then $h<\gamma/100$ and $\kappa=\theta/20$.
2. Choose $\mu$ and then $\xi$ as in §7. The constants used there depend only on $\kappa$ and the absolute counting bounds from (4), (5). In particular they do not depend on the constants of Lemma 2.
3. Apply Lemma 2 with the absolute test bound $C$ from §6 to choose $\zeta$ and its round parameters. Take $A$ large enough for (6) and Lemma 5. Take $\delta$ small enough for Lemmas 4 and 5. All required strict inequalities allow fixed rational choices.
4. Take $m$ sufficiently large depending on these constants. Even the bounds for the sparse bins, whose implicit constants depend on $h,\delta$, then suffice.

The probability estimates prove existence for real lengths. For the algorithm assume rational input given in binary. We can replace a fixed positive $\varepsilon$ by a smaller positive rational. On inputs above the range (1) use the algorithm of Cherniavskii et al. On (1), padding, merging and binning are polynomial-time operations. In particular the geometric endpoints involve only $O_h(L\log m)$ powers of a fixed rational ratio for a given $m$. All packet counts, slots and operation counts are polynomial. The random cut after snapping can be sampled exactly by weighting the eligible regular slots by their lengths.

Only finitely many cells and blocks meeting a bounded enlargement of $[0,M]$ are needed. A continuous grid offset can also be simulated exactly for all decisions of the procedure. After the cuts, enumerate for each packet all possible anchor positions, one before each slot if an anchor is present. This gives polynomially many possible slot centers, slot starts and anchor centers and endpoints. Membership in a cell, the interior and distance tests, and the choices of first eligible positions change only at rational breakpoints of the offset, obtained by translating the compared times by integer multiples of $\tau$. For the lattice count (8), include also positions $x+kp$ within $\tau$ of each possible center $x$. There are $O(m^4)$ of these per center by (4). Include the comparisons of cell midpoints with the finitely many monitoring windows. These data partition $[0,\tau)$ into polynomially many intervals of constant decisions apart from measure-zero boundaries. Sample an interval by length and use its midpoint. Enumerating all possibilities in advance avoids any dependence of the phase sampling on later anchor choices.

The fractional anchor decomposition uses polynomially many matchings, since each subtraction removes a positive entry. A common denominator can be formed by multiplying the polynomially many input denominators. This has polynomial bit length, and padding can use that denominator as well. The matching rounds of Lemma 2 and the explicit enumeration of exchange choices are polynomial-time procedures. Rational coins are sampled with expected polynomial bit cost, for example by uniform binary proposals below the next power of two and rejection outside the desired denominator.

There is no need to test exponentially many cuts of the reserve graph. Generate all data unconditionally, abandoning a trial if a required assignment cannot be made, a probability would be invalid or the procedure stops early. In particular we need not explicitly condition on (7). Verify the final schedule and repeat independently on failure. All high-probability events used in the proof hold jointly with probability tending to one, including (7) and the conclusions derived conditional on it. The expected number of trials is therefore bounded for sufficiently large $m$. This proves Theorem 1.

## 9. Scope

The theorem determines the leading constant in Woeginger's sufficient-load question. It leaves open whether $2m-2$ suffices in the general case or how far above it the threshold can be for any specified $m$. It gives no usable estimate of the first $m$ at which a chosen $\varepsilon$ works. Even for fixed slack the polynomial construction can be very large. The guarantee assumes arbitrary visit order, no release dates and at most one operation per machine-job pair. It concerns exact attainment of $M$ in this high-load regime. It gives no general approximation ratio for lighter shops and does not address the computational transition in Woeginger's Open Problem 7.

## 10. Reproducibility

The accompanying standard-library script runs with `python3 check.py`. It computes the maximum number of nonoverlapping unit visits in the opening obstruction for $3\le m\le20$ and checks how one additional short job changes the set of possible starts. It integrates (9) exactly for 561 integer pairs of grid widths and spacings, with 39,270 more trials of the color cap on positions with a gap. It exhausts 92 joint survival events and 4,096 selection and split patterns in a weighted hypergraph with six edges to test the calculations in §2.

The script also constructs and verifies 15 finite schedules with a total of 12,960 operations at $m=6,8,10,12,14$. Each machine has one packet, with length $6m$ in units of the duration cap. The test uses bipartite matching search on each machine to obtain the starting assignments. It deletes a main assignment and repairs it through (13) on each machine, giving 150 reserve exchanges. It includes true unequal lengths, a cut inside a packet, anchors and tiny insertions, and checks both machine and job constraints from a fresh execution of the resulting orders. Failed trials are retried with a fixed seed and a finite cap. These are component tests, with a separate finite matching method and substantial load slack. They neither run the large asymptotic algorithm nor estimate its onset.

The Lean file verifies the deterministic counting step of (14) given the endpoint and cut bounds, including removal of the diagonal and absence of duplicate paths. It verifies that every counted choice uses permitted new edges and extends a partial matching by exactly the requested row and slot. It does not establish the probabilistic or timing hypotheses of that step.
