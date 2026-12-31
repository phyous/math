## Abstract

Can a scheduler move at most a constant times the size of the arriving or departing job on **every** update and stay within any prescribed factor $1+\varepsilon$ of optimal? We give an affirmative answer for nonpreemptive makespan on uniformly related machines. The constant can depend on $\varepsilon$. It is independent of job sizes, machine speeds and the number of machines. The algorithm is deterministic and needs no bound on future jobs.

We use the rank intervals of Fischer and Jansen. The proof replaces the budget accumulated over many updates by several local stability arguments. In particular, we balance small jobs by a finite iteration of offers and refusals, join schedules using integer programs whose constraints change on the scale of the jobs affected, and keep each machine in a bounded number of successive joins. The result concerns existence. It gives very large constants and we do not claim an efficient running time.

## 1. Question and theorem

A job that arrives with one second of work might warrant moving a few other jobs to improve the schedule. If it has only a microsecond of work, a guarantee on total migration since the start may still let the scheduler move a job taking hours. A bound for each individual update rules this out even after a long period of low migration.

There are $m$ machines with known, fixed speeds $s_i>0$. A job of work $p>0$ takes time $p/s_i$ on machine $i$. The input starts empty. At each update one job arrives or one existing job leaves. Each present job must be assigned wholly to one machine. Write $\mathrm{OPT}$ for the minimum possible maximum machine time at the current update, and $M$ for the work of surviving jobs whose machine changes.

**Theorem 1.** For every $\varepsilon>0$ there is a finite $f(\varepsilon)$ and a deterministic online algorithm such that after every update of work $p$,
$$
 \text{maximum machine time}\le (1+\varepsilon)\mathrm{OPT},
 \qquad M\le f(\varepsilon)p .
$$
There is no advance information about jobs or the duration of the sequence. Real data can be treated with exact comparisons. For rational data the construction uses finite procedures.

Sanders, Sivadasan and Skutella [1, §6] obtained a bound for each arrival on identical machines using integer programming sensitivity. Deppert, Fischer, Mathwieser and Verschae [2, Theorem 1] show that even there an exponential dependence on $1/\varepsilon$ is necessary. Departures and unequal speeds complicate the upper bound. See Skutella and Verschae [3] and the additive guarantee, grouping argument and open questions in Brinkop, Fischer and Jansen [4, Theorems I–III and concluding section].

Our closest comparison is the [December 22 preprint of Fischer and Jansen](https://hexagonmath.org/abs/2612.05705) [5]. Their Theorem 1.1 gives a bound on the **sum** of migrations over each prefix, relative to the work inserted or deleted in that prefix. Their Theorem 10.1 bounds migration on a single update by $1000mp/\varepsilon$. They explicitly ask on p. 2 whether the dependence on $m$ can be removed. Theorem 1 does this. Their Corollary 9.5 gives a doubly exponential lower bound for this question. We leave the optimal dependence on accuracy open. Our proof builds on their architecture, in particular the rank scan, the two kinds of joins, the averaging argument and local integer programming. We give the construction in detail because a bound on summed changes in one subroutine would be insufficient.

### Plan of proof

* Section 2 sets up a distance between assignments and gives a sensitivity principle.
* Section 3 treats arbitrarily small jobs. Its baseline loads can change, subject to an ordering condition.
* Section 4 solves the problem for a bounded number of intervals of speeds, allowing arbitrary gaps. Section 5 compresses speed lists on which total speed grows by a bounded factor.
* Sections 6 and 7 make two partitions into ranks. The outer one cuts at intervals of speeds with little total capacity. Inside each part we schedule overlapping windows. Every window reduces to the previous sections.
* Sections 8 and 9 join consecutive windows. Section 10 bounds the accumulated load of the joined list on each machine, completes the schedule and proves Theorem 1.

A bounded constant may depend on the accuracy and on parameters already fixed in the construction. This convention never permits dependence on a speed ratio, job size or count from the input, except where a lemma explicitly takes a bound as a parameter.

## 2. Comparing individual updates

It suffices to take $0<\varepsilon\le1$. Fix a power of two $b\ge 10^4/\varepsilon$ and put $e=1/b$. In $[2^j,2^{j+1})$ round work up to a multiple of $2^j/b$. The factor is at most $1+e$. Use these works until the final conclusion and let $T$ be their current optimum. Denote the grid by $\mathcal G$. Three facts we use repeatedly are
$$
\begin{aligned}
 \sum_{p\in\mathcal G,\ p\le u}p&\le4bu,\\
 p/(2b)\le h=2^{\lfloor \log_2 p\rfloor}/b&\le p/b,\\
 \text{every grid work at least }p&\text{ is a multiple of }h .
\end{aligned}                                                    \tag{1}
$$
Consecutive grid works have ratio between $1+1/(2b)$ and $1+1/b$. The first bound follows by summing the upper endpoints of dyadic intervals, with at most $b$ entries per interval.

A table gives counts for each size, possibly by machine and by further labels. Its distance to a second table is the sum of absolute count differences times the corresponding sizes. For vectors of work use ordinary $\ell_1$ distance. A procedure is **stable** if on every single change its output distance is bounded by a constant times the input distance. This includes changing a batch of entries in a table.

Read jobs by nonincreasing work. Split this list into any fixed intervals of ranks, padding by zeros. The sum of the changes to the size tables over all the intervals is stable, even with unboundedly many intervals [5, Lemma 2.3]. An insertion of work $p$ shifts later ranks by one. Over a run of equal values only the two ends can change their counts, irrespective of how many boundaries the run crosses. Apply (1) at $p$. Reversing the comparison handles deletion. This holds also for a bounded number of superposed partitions and for subdivisions by additional fixed rank boundaries.

We can give machine assignments additional labels with prescribed totals for each size, stably. In the previous machine-by-label matrix for that size, delete entries exceeding new row totals and then entries exceeding new column totals. Pair the remaining row and column deficits in any fixed order. Deletions are bounded by decreases of the margins and additions by deletions plus the change of total. This argument, also from [5, §2.3], allows us to preserve roles even when ties extend through many ranks. Use fixed tie breaking in all choices.

For fixed shares $\sigma_i\ge0$ summing to one we use a deterministic sequence whose first $n$ entries assign either $\lfloor n\sigma_i\rfloor$ or $\lceil n\sigma_i\rceil$ positions to $i$ for every $n$. Here is one construction. The $k$th occurrence of a positive share may go in positions $\lfloor (k-1)/\sigma_i\rfloor+1$ through $\lceil k/\sigma_i\rceil$. Put the released occurrence of earliest deadline next. A released occurrence always exists, by summing $\lceil n\sigma_i\rceil$ at position $n$. There is no missed deadline. Otherwise take the final consecutive stretch up to a missed deadline during which only occurrences due by that deadline were taken. All those occurrences and a missed one were released within the stretch, by the choice at the preceding position. This exceeds its length. But every occurrence whose range is contained in a stretch can be supplied fractionally there by the portion of its share between times $(k-1)/\sigma_i$ and $k/\sigma_i$, at rate $\sigma_i$. Total rate is one. This proves the assertion. Use a fresh copy of the same sequence for each size. Allocating by these proportions is stable with factor one, since each count change extends or shortens a prefix. The work error at any one recipient is at most $4bu$ for maximum work $u$.

### Integer optimization principle

We specify a form of [5, Lemma 3.3] including the tie breaking that we need. A system has a bounded number of global integer equations and, per machine, a bounded number of local integer equations and variables. Each variable belongs to one machine and can occur in its local equations and in the global ones. Additional bounded groups of variables can be given their own blocks. Coefficients are bounded integers. Right sides can be arbitrary. Variables are nonnegative integers, with optional upper bounds. In particular an inequality can use a nonnegative slack.

Minimize a fixed sum of functions of individual variables with nondecreasing successive differences. Costs may be vectors ordered lexicographically. Resolve ties by the values of the variables in a fixed order. Between two feasible systems with the same matrix and objective the chosen solutions differ in $\ell_1$ by at most a constant times the $\ell_1$ change of right sides and finite bounds. Here we use systems with attained optima. Changed upper bounds can be equations with slack. Differences from a target can be costed using auxiliary variables for their positive and negative parts.

For a proof, bounded integer vectors in a bounded dimension admit a bound on the length of a minimal nonempty multiset summing to zero. There are only finitely many possible vectors. Minimal multiplicity lists are incomparable componentwise and form a finite set by Dickson's lemma. That lemma follows by repeatedly extracting an infinite nondecreasing subsequence in each of finitely many coordinates from any proposed infinite sequence. Explicit bounds are given in [5, Lemma 3.3].

Take signed unit changes of variables from one optimum to the other and add unit changes on the right sides with opposite sign. Partition within each block into minimal multisets with zero local sum. Include global-only changes as singletons. The global images of these pieces are again bounded, so group them into bounded pieces with zero global sum. Each resulting piece consists of boundedly many original units. A piece without changed data could be applied from the first solution and reversed from the second. All coordinates move between their two values, hence stay feasible. The sum of the two cost increments is nonpositive by the nondecreasing differences, coordinate by coordinate. Optimality forces ties, impossible for a nontrivial change under the last tie break. Thus each piece uses changed data, proving the bound. This argument also applies if costs or final tie breaks have many coordinates. A machine's choice among boundedly many fixed configurations can use zero-one variables summing to one. Recording a time by a unit vector at that time, with larger times first, gives a convex cost in any increasing affine integer load variable. Indeed the last positive step always has its leading entry at a strictly larger time. Comparisons of finitely supported vectors suffice.

## 3. Balancing a tail without stored migration credit

Suppose machines have speeds $s_i$, total $S$, and prescribed work $a_i$ of total $A$. Further jobs have total $X$ and maximum $u$, zero for an empty list. The prescribed work consists of jobs at least as large as **every** further job. Its input table includes the machine of each such job.

**Lemma 2.** For $0<\gamma<1/2$ there is a stable assignment of the further jobs with maximum time at most
$$
 \max\left\{\max_i\frac{a_i}{s_i},\frac{A+X}{S}\right\}
 +2\gamma\,\frac{A+X}{S}+C(b,\gamma)\frac{u}{\min_i s_i}.           \tag{2}
$$

**Algorithm.** Use shares $(1-\gamma)s_i/S$ and an extra recipient of share $\gamma$. Let $x$ be the size table of the further jobs and $r_0=0$. At round $k$ offer $x+r_{k-1}$ by the fixed proportions of Section 2. Each real machine refuses the longest prefix, largest jobs first, of work at most $a_i$. Let $r_k$ be the size table of all refusals. The extra recipient refuses nothing. These are calculations with counts, so an offer can include multiple copies of a job size. After a fixed number $k$ of rounds take the final acceptances at real machines. For each size keep at most its true count, deleting surplus entries, and distribute the missing jobs in proportion to the real speeds. For stable trimming one can keep the previous retained entries up to their new availability and then fill or cut to the required total.

**Stability.** With a fixed quota, inserting one job of work $p$ changes the refused prefix by at most $3p$ in distance. If it enters the prefix, displaced work is less than $p$ plus one displaced job of work at most $p$. If the insertion itself fails, any lost suffix has work less than $p$. Reverse for deletions. At fixed offers a quota change costs at most its absolute size plus the largest offered job on that machine, charged only if the quota changes. To compare two states, change quotas on the side with the smaller maximum further work. Any machine whose quota changes has a changed prescribed entry of at least that size. All offers use sizes present in the further list. Thus each round is stable. Trimming is stable because removed old entries are bounded by decreases of availability and of the desired count, and then only unfilled counts have to be added. The number of rounds will depend only on $\gamma$.

**Why few jobs are missing.** Use work in place of counts for comparison with a divisible process. Write
$$
 g(z)=\sum_i\min\{a_i,(1-\gamma)s_i z/S\},\quad
 f_0(t)=0,\quad f_k(t)=g(t+f_{k-1}(t)).
$$
If $t$ is the original cumulative work through a size, the divisible refusal through that size is $f_k(t)$. All $f_k$ are nondecreasing, concave and $1/\gamma$-Lipschitz. The last property follows by induction from the Lipschitz constant $1-\gamma$ of $g$. Also
$$
 \sup_{0\le t\le X}|f_k(t)-f_{k-1}(t)|\le (1-\gamma)^{k-1} A .
$$
For any positive integer $N$ their difference has total variation on this interval at most
$$
 2N(1-\gamma)^{k-1}A+\frac{4X}{N\gamma}.                          \tag{3}
$$
Indeed interpolate each function on $N$ equal intervals. The interpolated difference costs at most the first term. On each interval the error of either function from its chord has variation at most twice the interval length times the drop of the one-sided slopes there, by concavity. Those drops sum to at most $1/\gamma$. The zero-length case is immediate. First choose $N$, then $k$, so (3) is at most $\gamma(A+X)$.

Taking consecutive differences along the ordered sizes shows that the last two divisible refusal tables differ by at most (3) in work distance. To compare discrete and divisible rounds, the operation of taking a divisible prefix up to a fixed quota increases work distance by a factor of at most two. Adding mass at one coordinate can displace at most the same mass elsewhere, and deletions reverse this. Per real machine the fixed proportions give at most $4bu$ absolute error summed over sizes. Taking a whole-job prefix loses at most another $u$. Thus after $k$ rounds the error from the divisible refusal table is at most
$$
 (2^k-1)(8b+1)m u .
$$
In the last round the extra recipient takes at most $\gamma(A+X)+4bu$, since refusals total at most $A$. Missing work after trimming is bounded by this amount plus the distance between $r_k$ and $r_{k-1}$. It is at most $2\gamma(A+X)+C_1 m u$ with $C_1$ depending only on $b,\gamma$.

The load before adding missing jobs, including prescribed work, is at most the larger of $a_i$ and the offered work, plus $u$. The offered work is at most $(s_i/S)(A+X)+4bu$. Assigning the missing work costs at most its average time plus $4bu/\min_i s_i$. Since $m/S\le1/\min_i s_i$, this proves (2), for example with $C=3\cdot2^k(8b+1)+12b+2$.

## 4. A bounded number of intervals of speeds

A **pool** below is just one machine, of speed $P$, possibly carrying prescribed jobs of total work $B_0$. Those jobs are at least as large as every free job and cannot move. They enter the input distance as a size table. A feasible comparison time $U$ includes the prescribed jobs. It is used only in the analysis.

**Lemma 3.** Fix $R\ge1$. If ordinary speeds are in $[1,R]$ and one pool has $P\ge1$, there is a stable schedule of time at most $(1+\rho)U$ for every fixed $0<\rho<1$. The constants can depend on $b,R,\rho$.

The main issue is a change of scale. Dropping the largest job can change which smaller jobs matter. We schedule adjacent size bands together, using a different local problem for each pair. An earlier job charged to the pool in many such problems will have an effect only at a bounded number of scales or through a geometrically summable error.

**Parameters and bands.** Write $S$ for total speed, including $P$. Take $0<\gamma<\rho/100$. Choose a constant $\delta\le1$ with $C(b,\gamma)\delta\le\gamma$. Use the first $\lceil S/\delta\rceil$ free jobs as the head. The remaining jobs have size at most $\delta U$. Write $K_0=1/\delta+1+4b$. On any subset of the head with maximum work $t$, allocation by speed proportions costs at most $K_0 t$ in time, by the count bound and (1). Choose
$$
 K\ge 10K_0/\gamma,\quad D\ge100KR/\gamma,\quad
 C_0\ge100KR/\gamma,\quad J\ge 2K_0 C_0,\quad
 \tau=\gamma/(10DR)
$$
with $D,C_0$ powers of two. For $t=D^j$, $j\in\mathbb Z$, use the band $I_t=[t/D,t)$. Only pairs meeting occupied bands have to be computed.

**A pair schedule.** The problem at $t$ covers the head down to and including $I_{t/D}$. Put all jobs of work at least $C_0 t$ on the pool. Let $A_t$ be their work plus $B_0$. Charge the following reduced baseline on the pool in this optimization, with $h=t/(bD^2)$:
$$
 a_t=h\left\lfloor\frac{\min\{JPt,(A_t-\tau Pt)_+\}}h\right\rfloor,\qquad
 z_+=\max(0,z).                                                   \tag{4}
$$
The local jobs have sizes in $[t/D^2,C_0t)$. Limit ordinary time to $Jt$. On each machine, pool included, limit the work **from each** of the two bands $I_v$, $v=t,t/D$, to $K v$ times its speed. These limits are feasible by allocating all local jobs by speed proportions, using the same sequence separately per size. Minimize the multiset of machine times lexicographically from largest to smallest, including (4) on the pool.

When
$$
                         U\le C_0 t/(2R),                          \tag{5}
$$
the resulting time with the reduced baseline is at most $(1+\gamma)U$. Indeed the jobs forced to the pool cannot use an ordinary machine at $U$. In a comparison schedule restricted to this prefix, remove a band of the pair if $K v<U$, and do this for both if necessary. Reallocate the removed bands by speed proportions. Their added time is at most $2K_0 U/K$. The ordinary time limit holds by (5). This proves the comparison.

**Joining pairs.** For $I_t$ write $X_i,Y_i$ for its work on machine $i$ according to the problems at $Dt,t$, respectively. Let $P_i,P'_i$ be the preceding head work in those problems, meaning all jobs of size at least $t$ at their true works, including forced jobs. Omit $B_0$ from both. Assign the band to satisfy
$$
 Z_i\le Kt s_i,\qquad
 P_i+Z_i\le\max(P_i+X_i,P'_i+Y_i) .                              \tag{6}
$$
Here $s_i=P$ on the pool. Minimize the sum of absolute differences from the counts giving $Y$. The assignment giving $X$ is feasible. When the preceding works agree, (6) preserves $Y$ exactly.

To see the time bound, assume $U>0$ and let $t$ be the band top with $t/D\le 2RU<t$. In the problems at $t,Dt$ and higher scales, all jobs of size at least $t$ are on the pool by (5) and the time bound just proved. Thus all larger bands actually go there and $I_t$ is kept as in its target problem at $t$. Restoring the baseline in this problem adds at most $\tau t+h/P\le\gamma U$, since $A_t\le PU$ and $t\le2DRU$. When a band is empty the corresponding statement follows with zero counts, or one may include its pair in the analysis.

For $I_{t/D}$ use (6). If (5) holds at $t/D$, both prefixes compared on its right side, with $B_0$ restored, have time at most $(1+2\gamma)U$. The actual preceding assignment is precisely the one on the left side of (6). If (5) fails there, this additional band has time at most $Kt/D<2KR U/C_0\le\gamma U$. All still smaller bands together add at most $2Kt/D^2\le\gamma U$. This proves the head bound, at most $(1+4\gamma)U$. The empty instance is immediate.

**Stability.** The local optimization at $t$ has boundedly many types and all local works are bounded integer multiples of $h$. On an ordinary machine the limit $Jt$ gives boundedly many possible configurations since its speed is at most $R$. Use the integer principle of Section 2 with the global equations for the counts of each type and one additional block for pool counts by type. On the pool the limits for the two bands use local slacks in units of $h$, rounding limits down. Its total charged load in those units is one variable with the baseline (4) as part of the right side. Use the time-vector costs of Section 2 and fixed tie breaking. Thus for fixed $t$ the change in assigned local work, measured in table distance, is at most a constant times the change of the local input table plus $|\Delta a_t|$. This comparison can include a problem with no local jobs and zero assigned local work.

Let $E$ be the distance of the two head and prescribed tables together. Local input distances sum to $O(E)$ because each work appears locally at boundedly many scales. To sum the baseline changes, first ignore the floor in (4). At either endpoint there are boundedly many $t$ satisfying
$$
                      \tau Pt\le A_t\le(J+\tau)Pt ,
$$
since $A_t$ is nonincreasing in $t$ and $t$ grows geometrically. At such scales the change before flooring is at most $E$. For a change across the whole range of the truncation, $JPt\le E$ and the sum of these bounds is $O(E)$ by geometric summation. Other scales have no change.

Flooring costs at most another $h$ per affected scale. For a full crossing this is at most $JPt$. At the boundedly many intermediate scales it is at most $E$ whenever there is a local job at either endpoint and any change relevant to (4). Indeed if local supplies differ, one entry costs at least $t/D^2$. If identical and nonempty, all prescribed jobs at both endpoints and the jobs in $A_t$ have at least this work. Empty local tables on both sides need no comparison.

Finally in (6) the capacity can be written using $X_i$ and $Y_i+P'_i-P_i$. The common forced jobs in the two preceding assignments cancel. All remaining terms come from the local assignments of the two pairs. The constraints on $Z_i$ and count distances from the target give another application of the integer principle, with one count equation per size and local load and distance equations. Works here are multiples of $t/(bD)$, and the band limits are fixed. Thus the sum of changes to all actual head bands is $O(E)$. This cancellation is why the true preceding work can be used in (6).

Assign the tail by Lemma 2 with head and prescribed work as the baseline. Its average time including that baseline is at most $U$. The extra terms in (2) are at most $3\gamma U$. The rank split, head and tail procedures are all stable. This proves Lemma 3.

**Lemma 4.** Fix $k,R$. Suppose the ordinary speeds lie in a union of at most $k$ intervals of positive speeds, each with ratio of endpoints at most $R$. Allow a pool at least as fast as every ordinary machine, with prescribed jobs as above. For each fixed $0<\rho<1$ there is a stable schedule of time at most $(1+\rho)U$, independent of the gaps between the intervals.

If a pool is absent, designate a fastest machine as an empty one. With no ordinary machines the assertion is immediate. Speeds can all be divided by a common factor if comparison times are multiplied by the same factor. This does not change works on the grid.

We explain a split based on [5, Lemma 5.1]. Choose $0<\lambda<1/10$ and $0<\eta_0<\lambda/(1+C(b,\lambda))$. Use a gap between ordinary speeds at least $v$ and at most $\eta_0^2v$. The fast group, including the pool, has total speed $P'$. Put the first
$$
                          r=\left\lceil P'/(\eta_0 v)\right\rceil
$$
free jobs on the fast group. Put the rest on the slow group with a new pool of speed $P'$ carrying both the original prescribed jobs and the entire first $r$ as its prescribed list. Both calls are feasible at $(1+4\eta_0)U$. Indeed the work among the first $r$ that a comparison placed on the slow group is at most $r\eta_0^2v U\le 2\eta_0 P'U$. It can be moved greedily to the fast group with the later jobs absent, placing each job at a least current completion time. The last job adds at most $\eta_0^2U$. On the new pool count all the comparison's fast work plus that same extra work. Every job after the cut has work at most $2\eta_0 v U$, since more than $r$ jobs exceeding this size could not fit on the fast group.

Use Lemma 2 with $\gamma=\lambda$ to assign the new pool's free jobs on top of the first call. Their total work plus the actual baseline there is bounded by the pool's total. If both recursive guarantees relative to $(1+4\eta_0)U$ have factor $A\ge1$, the resulting factor relative to $U$ is at most $(1+12\lambda)A$, by (2). The order hypothesis holds because every baseline job belongs to the earlier ranks or was already prescribed. All steps are stable, including changes to the new prescribed list.

To fix the parameters without circular dependence, take $\lambda$ so small that $(1+12\lambda)^{k+1}\le1+\rho$. Merge overlapping intervals and then any successive ones with gap ratio less than $\eta_0^{-2}$. Their merged spans are bounded by $(R/\eta_0^2)^k$. Split at the remaining gaps in decreasing speed order. Each terminal call uses Lemma 3 with accuracy $\lambda$ after normalization, with at most $k$ splits on a path. This proves Lemma 4.

## 5. Compressing a range of speeds

An interval of ranks can use arbitrarily many speed levels even if the total speed available changes by only a bounded factor. We give a reduction that uses the latter condition. This avoids restarting a schedule upon a large cumulative change in work.

**Lemma 5.** Consider a group of machines containing an initial set with total speed $P$ and minimum speed at least $v$. The other speeds are at most $v$ and have sum at most $C'P$, where $C'$ is fixed. One can keep the initial set and replace the other machines by machines with speeds in boundedly many bounded-ratio intervals. Any assignment of time $U$ yields one of time at most $(1+5e)U$ in the replacement, preserving any prescribed jobs in the initial set. Conversely a schedule of time $U'$ in the replacement can be realized stably in time at most $(1+e)U'$ on the original machines. In the forward assertion new jobs added to initial machines are free jobs.

Keep other speeds above $ev$. Set $c=e/(8b)$ and choose $H\ge2/(ce)$. Divide the remaining speeds into consecutive geometric intervals of ratio $H$. Keep intervals of total speed greater than $w=eP$ unchanged. There are at most $C'/e$ of them. Read the other nonempty intervals from fastest to slowest, skipping the kept ones. Collect them into groups by ending each group as soon as its sum reaches $w$. Each has speed at most $2w$ and only the last may have less than $w$. For a group of total speed $V$ and minimum speed $z$, replace it by $\lceil V/(cz)\rceil$ equal machines of the same total speed. Their individual speed is between $cz/2$ and $cz$. This gives the required bound on the number of intervals. The multiplicities can be very large.

For the forward comparison, concatenate all jobs of the replaced groups in their order of groups, without gaps, on a line of work. Provide consecutive capacities on the same line, first $4eU$ times the speed of each initial machine, then $U$ times the speed of each replacement machine, in order of groups. Assign each job to the machine whose interval contains its start, using half-open intervals. A job of group $j$ starts strictly before the end of capacities for the initial machines and replacement groups through $j-2$. Indeed the masses of groups $j-1,j$ sum to at most $4w$, with nonexistent groups ignored. On the initial machines every moved job has work at most $evU$. On a replacement machine of group $i\le j-2$ the job takes time at most $eU$. At least one whole geometric interval separates the source speeds of groups $i,j$, so the largest speed in $j$ is at most $z_i/H$ for the minimum $z_i$ in $i$. One last job per machine bounds the overflow past its interval. This gives the forward comparison. In the reverse direction assign all jobs of a replacement group to its original machines by speed proportions. Their maximum work is at most $czU'$, so (1) gives additional time at most $4bcU'\le eU'$. The assignment is stable by Section 2.

## 6. Cutting where intermediate speeds have little capacity

In the rest of the proof take
$$
 d=e^4,\qquad 0<\eta<\frac{e}{10(1+C(b,e))},\qquad
 B\ge \max\{100/(\eta e),100b/e\}
$$
with $B$ a power of two. Thresholds of speeds are $v_h=s_{\max} B^{-h}$, where $s_{\max}$ is the largest physical speed. Put $S_h^{\rm all}=\sum_{s_i>v_h}s_i$. Let $H$ be the first index with all machines included. Scan $1\le h<H$ in order. Take a cut whenever
$$
 S_h^{\rm all}\ge e^{-1}S_{\rm prev}^{\rm all},
 \qquad S_{h+1}^{\rm all}\le(1+e)S_h^{\rm all},                     \tag{7}
$$
where the previous selected speed sum is initially zero. The cut rank is
$$
                           n_h=\lceil S_h^{\rm all}/(\eta v_h)\rceil .
$$
Use one segment of jobs between consecutive cuts, the first starting at rank one and the last continuing to infinity. At cut $h$ end the corresponding segment of machines with all speeds strictly above $v_{h+1}$, excluding the machines already put in earlier segments. Remaining machines form the last segment. In a segment ending at $h$, let $G_h$ consist of its machines of speed strictly above $v_h$. Its speed $P_h$ satisfies
$$
                  (1-2e)S_h^{\rm all}\le P_h\le S_h^{\rm all}.
$$
Indeed earlier segments together have speed at most $(1+e)e S_h^{\rm all}$. A segment after cut $h$ receives a single additional pool of speed $P_h$ carrying **only the preceding job segment** as prescribed work. That pool is faster than its ordinary machines. No such pool is needed at the beginning.

**Comparison and recombination.** All these problems are feasible at
$$
                              U=(1+10e)T .                        \tag{8}
$$
To check this for a segment after cut $h$, in an optimal schedule charge to the pool its preceding job segment and the current jobs originally assigned on machines of all preceding segments. Those machines have total speed $S_{h+1}^{\rm all}$. Among the first $n_h$ jobs, any work on machines outside them totals at most
$$
                    n_h v_{h+1}T\le e S_h^{\rm all}T .
$$
This bounds the pool time by $(1+10e)T$. At the other end, if the current segment ends at cut $l$, jobs it would have on later machines have total work at most $e S_l^{\rm all}T$ by the same inequality. Move them greedily onto $G_l$, choosing least current time. Each takes at most $T/B$ on its new machine. This proves (8), also when one or both ends are absent.

Suppose each segment has a stable schedule of time at most $(1+40e)U$. To implement the pool after $h$, assign its free jobs on $G_h$ by Lemma 2, using $\gamma=e$. Use as baseline the actual ordinary assignments on $G_h$ of the preceding job segment. They are a subset of the prescribed jobs. Thus both times in the maximum of (2) are at most $(1+40e)U$. All the free jobs after this cut have size at most $2\eta v_h T$. Indeed any larger jobs must be on speeds above $v_{h+1}$ in an optimal schedule and their count is at most $n_h$. Hence the result has time at most $(1+50e)U$. The $G_h$ are disjoint. No pool realization uses another pool realization as its input. By the fixed-rank bound in Section 2, summing changes to all the segment inputs, including the preceding segments, costs a bounded factor. The same holds for the above recombination. In particular the prescribed work does not accumulate contributions from a long chain of segments.

## 7. Windows inside one segment

Use the speeds of the segment, including its inherited pool if present. Write $s_*$ for the largest speed. Thresholds $u_h$ form a consecutive sequence from the same geometric grid as $v_h$, extending it above the original maximum if necessary. Choose $s_*\le u_0<Bs_*$ and $u_h=u_0B^{-h}$. Use local indices. Write $F_h$ for speeds strictly above $u_h$, $S_h$ for their sum and $r_h=\lceil S_h/u_h\rceil$. We identify a set of speeds with the corresponding set of machines, retaining multiplicities. Then $S_0=r_0=0$. Let $H$ now denote the first index including all segment machines. Also allow $H+1$. Jobs ranked here are the segment's free jobs. Let $p(r)$ denote the size at rank $r$ and $W_r$ the work through that rank. For $h\ge1$,
$$
 p(r_h+1)\le u_h U,\qquad S_h/u_h\le r_h\le2S_h/u_h,\qquad
 W_{r_h}\le3 S_h U .                                             \tag{9}
$$
Jobs larger than $u_h U$ have to fit in $F_h$, and the rest of the first $r_h$ have total work at most $r_h u_h U$. Also $p(1)\le u_0U$. Prescribed work is at most $s_*U$, present only at the beginning.

### Rank scan

We use the scan of [5, §2.2], spelling it out to specify our choices of constants. Select disjoint overlaps of ranks, each with one or more reserved indices. Fix large constants $G,K,F\ge4$ in that order as specified in Sections 8–9. Start with no tentative indices. Scan $h=2,\ldots,H$.

1. If $S_h>G S_{h-1}$, clear the tentative list. Select the overlap $(r_{h-1},r_{h+1}]$ with reserved index $h$. Resume at $h+2$. This is a large increase.
2. Otherwise append $h$ to the tentative list if $S_{h-1}\ge F s_*$ and $S_{h-1}$ is at least twice the last comparison sum. That sum is the last tentative $S_{l-1}$, or the most recent reserved speed sum if the list is empty, or zero if neither exists.
3. When the list reaches $K$ entries $h_1<\cdots<h_K$, take the overlap $(r_{h_1},r_{h_K}]$ with reserved indices $h_j-1$ for $1\le j\le K$. Clear the list. This is a gradual increase.

Discard an incomplete list at the end. An overlap with endpoints $r_a,r_c$ will be written $(r_a,r_c]$. In the order of all reserved indices $j$, the sums $S_j$ at least double. In particular for each we can reserve the machines in $F_j$ outside the preceding reserved set $F_{j'}$, of total speed at least $S_j/2$. Those machines still participate in the window schedules. The reservations specify disjoint groups for an additional allocation.

Each window extends from immediately after the starting boundary of the previous overlap to the end of the next overlap. At the outside ends start at rank one and continue to infinity, respectively. Thus neighbors share exactly one overlap. Include the prescribed jobs on their designated machine in the first window only.

Two bounds on the scan will be useful.

* On the index range of any window, the positive cumulative speeds are a bounded number of runs on each of which the ratio of last to first is bounded. Use the starting overlap's $a$, or 1 at the beginning, through the ending overlap's $c$, or $H$ at the end. Here and below an extra endpoint step is harmless. To see the assertion, separate steps with $S_h>G S_{h-1}$. Such a step either makes a large overlap or is the one step skipped immediately afterwards. A window meets at most its two bordering overlaps and the intervening part. Hence there are boundedly many separated steps, including any endpoint exceptions. Between them there can be at most three lists of at most $K$ tentative indices, counting incomplete lists. Before the threshold $Fs_*$ the ratio from the start of a run is at most $FG$, including an overshoot. Subsequently, without a new tentative index the comparison sum can grow by at most a factor two with a one-step overshoot at most $G$. After each accepted index the next comparison uses its own preceding sum. This proves the bound, as in [5, Lemma 2.2]. If a final overlap ends at $H+1$, take the last window through at least its starting index.
* In a gradual overlap put $a=h_1$, $c=h_K$, $Q_j=S_{h_j-1}$. Then
$$
 Q_{j+1}\ge2Q_j,\qquad S_{h_j}\le GQ_j,\qquad
 S_c/Q_1\le C_*:=G(2G^2)^K .                                    \tag{10}
$$
Indeed the first eligible doubling after a tentative index overshoots by at most $G$, and there is no large increase within the list. Moreover $c-a$ is bounded in terms of $G,K,e$ **independently of $F$** once $F\ge4/e$. This last property is the reason for the outer cuts.

For that last claim, once $S_l\ge F s_*$, the threshold includes ordinary machines if there is an inherited pool. Until the end of the segment's physical range, the physical cumulative sum at that threshold is $S_l$ plus a fixed nonnegative constant. Earlier physical groups have been replaced by the inherited pool. The threshold lies below their speeds. Also the physical sum exceeds $e^{-1}$ times the preceding outer cut's speed sum, since $s_*\ge P_h\ge(1-2e)S_h^{\rm all}$ after that cut. At the first segment there is no lower test to meet. Thus each step strictly before the next selected outer cut must grow the physical sum by a factor greater than $1+e$, by (7). Subtracting the fixed constant gives at least this growth locally. At the end of a segment cut at $v_h$, all its speeds are already included at $v_{h+1}$. In the final segment the scan ends when all speeds are included. Allowing two exceptional steps suffices. Consequently
$$
             c-a\le H_*:=3+\lceil\log_{1+e} C_*\rceil .             \tag{11}
$$

### Scheduling one window

**Lemma 6.** Each window admits a stable schedule of time at most $(1+20e)U$. For a window ending at $r_c$ we use only machines of speeds strictly greater than $u_{c+1}$.

In the comparison at $U$, move any jobs from machines excluded at the end onto $F_c$. Their total work is at most $2S_c U/B$, and each takes at most $U/B$ on its new machine. Greedy placement gives time at most $(1+3/B)U$. For the final window use all speeds. The prescribed jobs, when present, lie on the fastest machine.

At the starting rank $r_a$ of a window other than the first, combine all machines faster than $B u_a$ into one machine of their total speed, if there are any. This is a valid relaxation. At the end, assign its jobs back by speed proportions. Every job in this window has size at most $u_aU$, so the time penalty is at most $4bU/B$. No prescribed jobs are combined in this way.

The intervening speed list reduces by Lemma 5 to boundedly many bounded-ratio intervals. Here are the details. Begin with the machines of $F_a$ after the starting combination, or $F_1$ for the first window. Their speeds occupy one bounded-ratio interval and possibly one singleton interval. For each subsequent step append the level of speeds newly admitted. When $S_l>G S_{l-1}$ start a new group with this entire level as its initial set. Its speed sum is at least half of $S_l$, and the ratio within the level is at most $B$. Include the endpoint level $c+1$ for a finite window. The run bound above shows that there are boundedly many groups and, within each, total speed is at most a bounded factor times the initial sum. Earlier aggregation has preserved these sums. Apply Lemma 5 separately in each group, with $v$ the lower threshold of its initial set. The initial machine with any prescribed work stays intact and fastest.

Solve the resulting instance by Lemma 4 with accuracy $e$, then undo the replacements and the starting combination. The comparison factor is at most
$$
 (1+3/B)(1+5e)(1+e)^2+4b/B\le1+20e .
$$
All choices of machine lists depend only on speeds. The mappings for actual assignments are stable. This proves Lemma 6.

## 8. Joining at a large increase

We specify the interface for both kinds of join. In the left window let $P_i$ denote the work preceding the overlap on machine $i$, including any prescribed work, and $X_i$ its work in the overlap. Let $Y_i$ be its overlap work in the right window. We have the size tables as well as the totals. We will choose a partial assignment $R$ of the overlap with work $R_i$ and set
$$
 D_i=(P_i+R_i-Y_i)_+ .
$$
Write $j_*$ for the last reserved index of the overlap. Our requirements are
$$
 P_i+R_i\le\max(P_i+X_i,Y_i),\qquad \sum_i D_i\le d S_{j_*}U .      \tag{12}
$$
Each unassigned job goes to a reserved index $j$ of this overlap. For each such $j$ the work directed there must be at most $d S_j U$, with each individual size at most $u_j U/B$. The output, including these directions, must be stable in the two assignments and the following sample. Let $V$ be the work at ranks $(\lfloor r_a/2\rfloor,r_a]$ in the segment. Put
$$
 P_{\rm tot}=\sum_iP_i,\qquad \omega=(2V+P_{\rm tot})/r_a .
$$
By (9),
$$
 p(r_a+1)\le\omega\le10u_a U,\qquad P_{\rm tot}\le4 S_a U.         \tag{13}
$$
The samples are disjoint since successive $r_a$ more than double. They have stable aggregate changes by Section 2. The preceding jobs are no smaller than any overlap job.

At a large increase $a=h-1$, $j_*=h$. Fischer and Jansen [5, §6] change a size threshold from time to time and pay for those changes on average. Here we change one integer allowance continuously up to rounding. The rules on its two sides agree at the transition.

### Rules for the sizes

Set $C_1=20 B^2$. For consecutive grid values $p,p^+$ classify size $p$ as follows, reading largest first.

* For $\omega\le C_1 p$ it is mandatory.
* For $C_1p<\omega<C_1 p^+$ it is optional. At most
$$
 \left\lfloor L r_a\,\frac{\omega-C_1p}{C_1(p^+-p)}\right\rfloor       \tag{14}
$$
jobs of this size can be left out, for an integer constant $L$ fixed below.
* For $\omega\ge C_1 p^+$ it is passive.

There is at most one optional size. With $\omega>0$, all present mandatory and optional sizes lie between $\omega/(2C_1)$ and $\omega$. If $\omega=0$ the overlap is empty. Call the mandatory and optional sizes active.

For the active sizes let $z_{ip}$ be assigned counts. Require all mandatory jobs and impose (14) on omissions at the optional size, always using at most the available count. For **every active prefix**, through size $p$, impose
$$
 H_{ip}:=P_i+\sum_{q\ge p}qz_{iq}
 \ \le\ \max(P_i+X_{i,\ge p},Y_{i,\ge p}) ,                       \tag{15}
$$
where the subscripts on $X,Y$ denote works. With an empty mandatory prefix its constraints in (15) are vacuous. The left assignment is feasible. Use the following lexicographic objective, completing all objectives for each size before going to the next smaller size.

1. Minimize the total of $(z_{ip}-y_{ip})_+$ over machines, where $y_{ip}$ are the right assignment's counts.
2. Minimize the total of $(H_{ip}-Y_{i,\ge p})_+$.
3. Maximize the number retained of size $p$.
4. Break ties by the vector of the counts $z_{ip}$.

The solutions for fixed classification and allowance are stable. If a side has zero active supply, the entire active output distance is bounded directly by the active supply changes. The same applies to the distance of the two active right tables. This case needs no divisibility of preceding jobs on the empty side. Otherwise add any absent labels at zero supply in both programs as needed and take the common unit of (1) at the smallest active size present in either input. All active sizes have bounded integer coefficients. Every preceding job is also integral in that unit because each side has a present active size. Use global count constraints, local equations for the positive parts and local prefix constraints. The maxima on the right of (15) are computed from the input and change by at most the changes of their arguments. The integer principle in Section 2 applies, with changes to the allowance measured in counts times the optional size. Its constant is independent of $L$.

In particular the active table differs from the corresponding right table in distance at most $g P_{\rm tot}$, for some bounded $g$. This is immediate if active supply is empty. Otherwise compare with $P_i=0$ at the same sizes and allowance, keeping $X,Y$ fixed. The right assignment is then feasible and is selected exactly by the objective. This comparison also holds for a mandatory prefix solved on its own. Increase $g$ if necessary to cover the same bounded size range with one additional adjacent grid value.

**Passive rule.** On machine $i$ let $H_i$ be its work through the active sizes including $P_i$, and $Y_i^+$ the right work through those sizes. From the remaining right list in decreasing order remove the shortest prefix of work at least
$$
                              (H_i-Y_i^+)_+ .                     \tag{16}
$$
If insufficient remove the entire list. Keep all its other jobs. When (16) is zero, remove nothing. Every retained passive suffix either is empty or leaves final load at most $Y_i$. Together with (15) this proves the first bound of (12), also at intermediate sizes.

The sum of (16) is at most $(1+g)P_{\rm tot}$. This bounds $\sum_i D_i$ as well. When (16) is positive and the largest remaining work is $u>0$, the difference in (16) is a positive multiple of a unit at least $u/(2b)$ by (1). Thus the possibly excessive last removal costs at most $2b$ times (16). Total passive removals cost at most $(1+2b)(1+g)P_{\rm tot}$. Active omissions cost at most $g P_{\rm tot}$, being counted in the distance from the right table. Every omitted work is at most $\omega/C_1\le u_h U/B$. Take
$$
            G> 100(1+2b)(1+g)/d .
$$
By $S_h>G S_a$ and (13), (12) and the bounds on directions follow. All omissions go to $h$.

### The transition and its cost

At the lower end of (14) a zero allowance gives exactly the mandatory program. At the upper end, solve the larger mandatory sizes first. For the new last size $p$ the passive rule would remove at most $(1+2b)(1+g)P_{\rm tot}/p$ jobs of that size by the preceding calculation. Since $P_{\rm tot}\le r_a\omega=r_a C_1p^+$, the allowance $L r_a$ suffices if
$$
                    L\ge2 C_1(1+2b)(1+g).
$$
This gives a feasible extension because (15) holds under the passive rule. Thus the earlier choices are exactly those of the mandatory prefix alone, by the order of the objective. For the last size the first objective permits no increases over right counts. The second and third then keep, on each machine, as many right jobs as possible without increasing the unavoidable positive excess over $Y_{i,\ge p}$. If the previous load alone exceeds $Y_{i,\ge p}$, they keep zero. Otherwise they keep the lesser of the right count and the integer part of the space up to $Y_{i,\ge p}$ divided by $p$. This is precisely the prefix removal of (16) at that size. Applying (16) again to smaller jobs gives the same result as one application to the whole list. Any positive amount still required means all jobs at $p$ have been removed. This proves agreement at the upper end.

With fixed classification, the passive step is stable. At fixed target, a sorted shortest prefix reaching a target changes by at most $3p$ in work distance on inserting one job of work $p$. Only a suffix can be lost and its work is at most $p$ plus one last job of work at most $p$ if the insertion matters. Deletions reverse this. Changing the target at fixed list costs at most its absolute change plus one largest entry. Compare on the side with smaller largest passive entry. When this entry is positive, a nonzero target difference is at least that entry divided by $2b$ because both targets use only larger grid works. This comparison does not require any active supply. If one side has none, its target is simply the preceding load, and that load still comes entirely from ranks before its passive list. Thus the extra entry is paid for. These same prefix estimates will be used in Section 10.

For the full comparison, if the two values of $\omega$ differ by a factor greater than two, including one zero, compare each output with its right table. The cost beyond the change of the right table is bounded by a constant times the two preceding totals. Their sum is at most $3r_a|\Delta\omega|$, paid by changes of $V$ and the preceding assignments. If both are zero there is nothing to assign.

Otherwise raise the smaller $\omega$ to the larger with its input fixed, then compare inputs there. Inequalities $p(r_a+1)\le\omega$ and $P_{\rm tot}\le r_a\omega$ persist in the raising step. There are boundedly many transitions. Within each, the allowance change times $p$ is at most a bounded multiple of $r_a|\Delta\omega|+p$ by (14). The additive $p$ from flooring matters only for a present optional size. It too is bounded by a constant times the actual input distance. Indeed a change of $\omega$ requires a changed entry in the preceding table or in the sample. If the overlap is nonempty at both endpoints and the optional size is present on the side being raised, the earlier entries on **that** side are at least $p$. If on the other side the maximum overlap size is less than $p$, the overlap tables themselves differ by at least $p$. Otherwise both sides have earlier entries at least $p$. The same comparison covers an empty second overlap. At the common $\omega$, the fixed-classification comparisons apply. Include absent labels with zero supply when forming the common program. This proves stability through every transition.

## 9. Joining at a gradual increase

Write $t_j=r_{h_j}$ and call $(t_j,t_{j+1}]$ part $j$, $1\le j<K$. Its reserved index is $h_j-1$. In particular every job in the part has work at most $u_{h_j-1} U/B$ by (9). Use $K\ge1000G/d$ in the scan. By (10)–(11),
$$
 S_c\le C_*Q_1,\qquad u_a/u_c\le B^{H_*},\qquad
 r_c/r_a\le 2C_* B^{H_*}.                                       \tag{17}
$$
All these bounds precede the choice of $F$. Fix $0<\tau<d/(1000C_*B^{H_*})$. At each size $p$ of each part with count $n$, declare active exactly
$$
                \left\lfloor n\min\{1,(2-\tau\omega/p)_+\}\right\rfloor
$$
copies, using the same totals in the left and right tables. Assign labels stably as in Section 2. Send the other jobs to the part's reservation. Their combined work is at most
$$
           r_c\tau\omega\le20\tau C_* B^{H_*}Q_1U\le d Q_1U/4 .
$$
All active sizes are in $(\tau\omega/2,\omega]$. Fix an integer $J$ bounding the number of active part-size labels, depending only on $K,b,\tau$, for instance $K b(5+\lceil\log_2(2/\tau)\rceil)$. Choose
$$
                  F\ge\max\{4/e,1000J(J+1)/d\}.
$$
An empty overlap needs no selection. In that case (12) follows from $\sum_i P_i\le 4S_a U\le4G Q_1 U$ and the growth to $Q_K$ in (10).

### An integral selection with small total loss

In this subsection write $X_i^+,Y_i^+$ for the active works in the two tables. Let $Z_l$ be the total preceding work plus the active work in the overlap through rank $t_l$, so $Z_l\le4GQ_lU$. We claim that there is an integral partial assignment of active jobs satisfying
$$
\begin{aligned}
 P_i+R_i&\le H_i:=\max(P_i+X_i^+,Y_i^+),\\
 \text{active work omitted in part }j
   &\le \frac2K\sum_{l\le j} Z_l+J(J+1)\omega,\\
 \sum_i(P_i+R_i-Y_i^+)_+&\le\frac1K\sum_{l=1}^K Z_l .
\end{aligned}                                                     \tag{18}
$$
Use the fractional construction in [5, §7.1]. For each $l$ take the active jobs through $t_l$ from the left and those afterwards from the right. At each machine keep the left portion, including preceding jobs, and append the right portion in rank order until the next job would exceed $H_i$. A failed job is no larger than any job of the left portion on that machine, and a failure requires a nonempty left portion. Rejected work there is at most twice the left work, since the right jobs alone fit up to $H_i$. Excess over $Y_i^+$ is at most the left work. A rejection in part $j$ requires $l\le j$. The uniform average over $l$ now satisfies (18) without the $J(J+1)\omega$ term.

For the integral comparison let each machine mix its $K$ choices, keeping the total count of every active label and total positive excess of the uniform average as linear equalities. In the latter equality a choice has as its coefficient its own positive excess. At a vertex of this polytope at most $J+1$ machines are mixing. There is one normalization per machine and at most $J+1$ further rows. More positive variables than rows would allow a two-sided perturbation. On each mixing machine take the componentwise floors of its **average counts**. The work limit holds, and convexity of the positive part followed by rounding down does not increase the excess. The losses are at most $J(J+1)\omega$ in all. The retained counts are integral and available, so they describe a partial assignment. This proves (18). The rounding here is for existence only.

By doubling, $\sum_{l\le j} Z_l\le8GQ_jU$. Also $J(J+1)\omega\le10J(J+1)u_a U\le dQ_1U/4$, since $u_a\le s_*$ and $Q_1\ge F s_*$. Thus (18) and the initial omissions imply (12) with $j_*=h_K-1$, as well as the required work bounds on all directions. We use $Y_i\ge Y_i^+$ for the actual excess in (12).

### A stable choice

Use (18) as constraints of an integer program. There is a global count equation per active label, with a variable for omissions, and a global work bound on omissions for each part. Local counts give $R_i$. A local variable dominates zero and $P_i+R_i-Y_i^+$, with its sum bounded by the last line. Impose the first line locally. Choose the lexicographically first feasible count table in a fixed order of machines and labels. The integer principle applies after measuring work in a common grid unit and rounding right sides of inequalities down. The solution criterion refers to counts, so changing that unit leaves the criterion unchanged.

Here are details of sensitivity. For $\omega$ differing by more than a factor two, even the whole overlaps can be paid for, since their total works are bounded by $r_c$ times their respective $\omega$ and (17) applies. Both zero is immediate. For positive comparable values put $w$ equal to the smaller. The union of active labels has bounded size and its works lie between $\tau w/2$ and $2w$. To bound changes to active counts, changes of the available counts cost their own distance, up to a fixed factor. The change of multiplier at a common size $p$, times its common count and $p$, is at most the count times $\tau|\Delta\omega|$. Sum this using (17). Floor effects cost at most one per affected label, and multipliers can differ only at boundedly many labels in this range. If $\omega$ changes with a common affected label, the earlier jobs in both states are at least that size, so a changed entry of the preceding table or the sample pays for the floor. Unmatched labels are paid for directly.

If neither side has active jobs the statement follows already. Otherwise take one common unit from (1) at $\tau w/2$. Every active work is a bounded multiple of this unit. Preceding work is integral in this unit on a side with active jobs. In comparing with a side having **no** active jobs one can charge all assigned work directly to the active count changes, so no divisibility on an empty side is needed. With active jobs on both sides use their common matrix, adding absent labels at zero supply. Right-side changes in work units are bounded by a constant times the input distance, including the changes of $Z_l$ and $\omega$. A flooring error of one unit can be charged whenever these data change, since changes involve an earlier job, a sample job or an active entry of at least the unit size. The fixed number of global floors thus presents no problem. Local bounds involving $H_i$ are integral in the chosen unit. The resulting count distance, multiplied by the largest active work, is a bounded multiple of the input distance by Section 2. This proves stability of the join.

## 10. Completing a segment and the proof

Use the partial assignments in overlaps and the unique window lists elsewhere. The unassigned jobs are already directed to reservations. On each machine this gives a tentative list in rank order. Include the prescribed jobs at its beginning. In a part of one size use the order of the fixed rank intervals and subintervals. Equivalently, available copies of a size can be labeled by these parts as in Section 2. At large increases only the full overlap needs a label.

Number the overlaps $1,\ldots,k$ and write $j_z$ for the last reserved index of overlap $z$. On a fixed machine $i$ write $L_i$ for the maximum of its full window loads and $D_{iz}$ for its excess from (12) at overlap $z$. Use intervals $I_0$ through the end of the first overlap, $I_z$ from just after overlap $z$ through the end of overlap $z+1$, and $I_k$ after the last overlap. With no overlaps just use the single schedule. For any rank in $I_z$ the tentative cumulative work obeys
$$
                 \Lambda_i\le L_i+\sum_{y=1}^z D_{iy}.             \tag{19}
$$
This is the prefix comparison of [5, §8.2]. Before an overlap compare with the preceding work in its left window. Inside the overlap (12) bounds that preceding work plus the replacement by $L_i$. At its end the excess over the prefix of the right window is at most the new $D_{iy}$ plus all previous excesses. The intervening lists come directly from the right window. This proves (19) inductively. Also, the tentative work in **any one** $I_z$ is at most $L_i$, by the first inequality of (12) for its ending overlap, or directly for the final interval.

### Removing the excess without a moving global threshold

Choose an integer $l$ with $2^{-l}\le d$. Starting at $z=l+1$, if $i\in F_{j_{z-l}}$ discard its tentative list in $I_z$ and in all subsequent intervals. Each list discarded in an interval $I_y$ goes to reservation $j_y$. The sets increase, so the total work discarded this way in $I_z$ is at most
$$
             (1+20e) S_{j_{z-l}} U\le 2d S_{j_z}U .               \tag{20}
$$
All its sizes are at most $u_{j_z}U/B$, by (9) at the end of the preceding overlap. This argument applies to any job of $I_z$, $z\ge1$.

For the intervals still used on this machine, keep $I_0$ unchanged. Carry a nonnegative outstanding amount, initially zero. At $I_z$, $z\ge1$, add $D_{iz}$ to the amount. Remove the shortest prefix reaching it, or the whole interval if insufficient. Send the removed jobs to reservation $j_z$. Subtract the removed work from the amount and take positive part. In particular a prefix that overshoots resets the amount to zero.

The retained load never exceeds $L_i$. When the outstanding amount is paid off, total removals so far are at least the sum of excesses through that point, so (19) applies. While it is unpaid no more work is kept. In particular a large amount carried to the end causes no difficulty. Prescribed jobs remain fixed.

Every positive amount at the start of a removal is at least the largest size then available divided by $2b$. Indeed all the contributions to it, including earlier removals, are integer sums or differences of works from preceding ranks, and (1) applies. Thus work removed through $I_z$ by this rule is at most $(1+2b)\sum_{y\le z}D_{iy}$. To see this, charge exact payments up to each reset to the amounts added since the preceding reset. At a reset the last job costs at most $2b$ times the amount to be paid at the start of that interval. Summing over machines and using doubling and (12), the removals directed from $I_z$ cost at most
$$
                        2(1+2b)d S_{j_z}U .                       \tag{21}
$$

**Stability of the successive removals.** Each machine participates for only a bounded number of intervals. More precisely, the first interval $I_z$ where its list or the excess used there can be nonzero uses windows ending no later than overlap $z+2$, unless we are within two overlaps of the end. The excess $D_{iz}$ only uses windows at overlap $z$. By Lemma 6 and (12), a nonzero contribution requires speed greater than $u_{c+1}$ where $r_c$ ends overlap $z+2$, or an even higher speed if the supporting window ends earlier. By overlap $z+4$ the last reserved index is at least $c+1$ if that overlap exists. Indeed starting indices of subsequent overlaps are at least the preceding ending indices and each overlap advances at least one index. Thus by $I_{z+4+l}$ this machine's entire list is discarded. This uses only speed eligibility, so the same bound holds for the union of two successive states. Earlier zero intervals contribute nothing.

The outstanding amount has the recurrence $(\text{old amount}+D_{iz}-\text{interval work})_+$, hence its changes are bounded by the sum of the changes of those inputs. At fixed amount the prefix operation is stable by the shortest-prefix estimate in Section 8. For a changed amount use the side with smaller largest remaining size. As in Section 8 the two amounts are integer multiples of a common unit at least that smaller size divided by $2b$. An empty side costs just the change to the list. This proves stability by the bounded number of relevant intervals. Discarding entire later lists is a fixed restriction.

**Finishing.** For each reserved index $j$ put all jobs directed to it on its reserved group by speed proportions. They have work at most $(6+4b)d S_j U$ by the local join, (20) and (21), with individual sizes at most $u_jU/B$. The extra time is at most
$$
                    2(6+4b)dU+4bU/B\le eU .
$$
The groups are disjoint. Thus the segment time is at most $(1+21e)U$, within the bound required in Section 6.

For clarity, the number of windows or reservations never multiplies the stability factor. The window inputs are covered by two partitions up to subdivisions, and the samples by a further partition. Each window table feeds at most two joins. Each excess uses the same two tables and their joined output. The sum of distances of these outputs is bounded at each stage by the sum at the preceding stage times a fixed constant. The only successive operation of unbounded nominal length, the removal pass, has the bounded support just proved. All remaining proportional allocations act on disjoint directed lists. This establishes stability of the segment schedules.

Section 6 now gives time at most $(1+50e)(1+10e)T$. The initial rounding costs a factor at most $1+e$, so the required time ratio holds. For migration, keep all common slots of a rounded size on their previous machines. If a specified departing job occupied a slot to be kept, exchange at most one extra job of its size. Thus actual migration is bounded by the final table distance plus at most the rounded work of the update. Stability gives a constant times the original update size. This proves Theorem 1.

### Parameter order and scope

Choose $b$ and then $d,\eta,B$ as in Section 6. The integer sensitivity constant of Section 8 uses only the bounded range $C_1$ and the grid. It fixes $G$ and $L$ independently of the allowance magnitude. Section 9 chooses $K$, computes $C_*,H_*$ independently of $F$, then chooses $\tau,J,F$. These choices bound the number and speed spans of groups after Section 5. The accuracies and gap thresholds inside Lemma 4, and finally the parameters of Lemma 3, are local to those calls. Constants denoted by the same letter in different local subroutines do not impose conditions back on the scan.

Every integer selection above can, for existence, be made by enumeration of finite count tables with fixed tie breaking. Auxiliary positive parts can be taken minimal and unused slots discarded. No enumeration over future inputs is involved. The constants, virtual machine counts and optimization costs make the construction unsuitable as a practical implementation. We have not bounded its running time by a polynomial of fixed degree or matched the dependence on $\varepsilon$ of the amortized result in [5].

## 11. Verification

Run `python3 check.py` with the Python standard library. The checks use exact rational arithmetic for assertions. In 576 insertions they follow all 16 refusal rounds, check the stability inequality for a change of offers, and verify that smaller arrivals leave all larger sizes untouched. They compare integer refusals with the separate scalar calculation of $f_k$ and test its variation bound.

A numerical example of Section 3 uses speeds $(1,3,8,32)$, prescribed works $(0,8,0,64000)$, additional sizes $(8,6,4,3,2,1)$ with counts $(800,1100,750,780,513,102)$ and $\gamma=1/8$. The distance between successive refusal tables starts at $12410$ work units and is $522$ after eight rounds. The maximum time including the final distribution, relative to the larger of average time and prescribed peak, is $1.16890625$ at one round and $1.080265625$ at eight. These are iterations of a calculation on fixed input. They do not measure migration over a sequence of updates.

The code also enumerates placements for 2,016 small head problems using $D=C_0=4$, $J=16$, $K=2$ and $\tau=1/8$. These deliberately small parameters are outside the sufficient range of Lemma 3. They test (6) when the pair schedules conflict. There are 759 discrepancies of preceding work and 399 required changes to target counts. The largest observed ratio to the exact head optimum is $219/128$, illustrating that short bands do not by themselves give arbitrary accuracy. Finally 48 gradual joins check the fractional construction, reduce its support by exact linear algebra, round 164 mixing machines and test (18).

The Lean file proves the prefix bounds and the retention and removal inequalities of Section 10 for arbitrary finite lists of integer works in a common unit. It assumes the raw prefix inequalities and the bound on a job relative to a positive outstanding amount. Deriving those hypotheses, proving stability, solving the integer programs and composing the scheduler are arguments on paper. The tests do not implement a full scheduler at the theorem's constants.

## References

[1] Peter Sanders, Naveen Sivadasan and Martin Skutella. [Online scheduling with bounded migration](https://doi.org/10.1287/moor.1090.0381). Mathematics of Operations Research 34 (2009), 481–498. See §6 and the account in [2, §1].

[2] Max A. Deppert, David Fischer, Corinna Mathwieser and José Verschae. [An exponential lower bound on the migration factor for online makespan scheduling](https://arxiv.org/abs/2612.11324v1). December 2026. See Theorem 1 and Corollary 2.

[3] Martin Skutella and José Verschae. [Robust polynomial-time approximation schemes for parallel machine scheduling with job arrivals and departures](https://doi.org/10.1287/moor.2015.0765). Mathematics of Operations Research 41 (2016), 991–1021. See also the comparison in [5, p. 3].

[4] Hauke Brinkop, David Fischer and Klaus Jansen. [Robust scheduling on uniform machines. New results using a relaxed approximation guarantee](https://arxiv.org/abs/2508.08979). See Theorems I–III, the concluding open problems and Appendix E.

[5] David Fischer and Klaus Jansen. [Robust makespan scheduling on uniform machines without advance knowledge of job sizes](https://hexagonmath.org/abs/2612.05705). HexagonMath 2612.05705v1, preliminary version dated December 22, 2026. See p. 2, §§2–8, Corollary 9.5 and Theorem 10.1.
