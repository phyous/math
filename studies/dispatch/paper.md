## Abstract

Longest processing time first (LPT) schedules each job on the eligible machine that would finish it earliest. We prove that its makespan is at most $1+1/\sqrt3\approx1.5774$ times optimum when eligible sets expand along the list sorted by decreasing job size. The constant is due to Kovács [2], who proved it in 2010 for related machines without eligibility restrictions. What is new is that it survives expanding eligibility. This answers Question 2 in §7 of Chandran, Gajjala, Mehra and Rahul [1], who proved the golden-ratio bound for warehouse delivery with drones of different ranges and asked whether it can be improved. The exact ratio of LPT stays open in both models, between 1.54 and 1.5774. The proof chooses the rounding rule *after* locating the last late job in a particular size interval. It uses eligibility in one direction only.

## Model and scope

A job of length $x>0$ takes $x/v_i$ on machine $i$ of speed $v_i>0$. Jobs are available at time zero. We minimize the latest completion time, with one machine per job, no interruptions and no overlap on a machine. The list is ordered by nonincreasing length. The nonempty set of eligible machines can grow along the list, including through a tie in lengths. LPT picks an eligible minimizer of $(L_i+x)/v_i$, where $L_i$ is the total length it has assigned to machine $i$ so far.

For example, let a parcel require a round trip of length $x$, and allow a drone with range $d_i$ to make that trip if $x\le d_i$. The closer destinations come later, so all previously eligible drones remain eligible. This is the Drones Warehouse Problem of [1, §3.1]. Each drone returns to base after every delivery and recharge time is negligible. The model allows the short-range drone to be the fastest.

**Theorem.** Under the expanding eligibility assumption, for any way of breaking machine ties, LPT has approximation ratio at most
$$
 a=1+1/\sqrt3=1.577350\ldots .
$$

Chandran et al. prove $(1+\sqrt5)/2=1.618033\ldots$ for the range model [1, Theorem 3.1] and ask whether this can be improved. We use their critical-job normalization and comparison of half-integral loads [1, §6.3]. They charge 1, $3/2$ and $\lfloor x\rfloor$ in three fixed size classes. We move both small thresholds with the schedule and also use half-steps for larger jobs. The comparison must now allow some jobs to be charged **more** than their length. The December 2025 journal version of [1] still states the golden-ratio factor in its abstract. The bound $a$ itself is due to Kovács [2] for machines without eligibility restrictions. That model is contained in this one and has a lower bound of 1.54 [2], so the same lower bound holds here. In both models the exact ratio of LPT remains open between 1.54 and $a\approx1.5774$.

**Other algorithms.** Order drones by increasing range. Eligibility is then a suffix of the machines for every parcel. Li and Liu [5, §3] study this more general inclusive model with arbitrary speed order. Leung and Ng [4, §3] impose a speed order as well. Both report $4/3$ guarantees for trial procedures that fill one machine at a time. A valid improvement for a different algorithm would still leave Question 2 about LPT open. Leung and Ng also cite the approximation scheme of Epstein and Levin [3] for special nested sets. We consulted the abstract of [3] only.

There is a further reason to distinguish these guarantees. Consider speeds $(3,2,2,4,4)$, ranges $(3,3,3,4,4)$ and lengths $(3,2,2,4,4)$. A unit-time schedule exists by pairing each job with its namesake speed. At trial one, AssignC1 of [5] assigns both twos to the first machine because together they exceed three. Neither speed-two machine can take the three. Each speed-four machine picks a four, leaving the three unassigned. This contradicts the asserted success at the optimum in Lemma 3.1.

For [4] take five machines with the following speeds and ranges in the same order.
$$
 s=(100,141,142,142,143),\qquad R=(70,71,99,99,143).
$$
A unit-time schedule assigns the groups $(50,50)$, $(70,71)$, $(99)$, $(99)$ and $(143)$. At trial one the first machine gives priority to the long 70. The second picks the two longest medium jobs, 71 and 50. Each remaining machine picks its long job. The last 50 is too big to be short anywhere, since $50>143/3$. The test therefore fails at the optimum even with increasing speeds. If speeds are normalized to have minimum one, multiply the trial time by 100. These checks refute the stated trial implications. They do not preclude other approximation algorithms.

## A prefix chosen by completion times

Assume there is a violating assignment. Truncate the list just after the first job that LPT finishes later than $a$ times the original optimum. All earlier decisions still apply, and the optimum for the prefix can only improve. Scale lengths and then speeds so this last job has length one and the optimum of the prefix is one. We keep the given eligible sets. Discard machines ineligible for this last job, which were never available. All jobs have length at least one.

On each remaining machine, write $A$ for LPT's total length **before** the last job, $B$ for the optimal total length **including** the last job if assigned here, and $v$ for its speed. Since even the earliest possible completion of that last job violates the bound,
$$
 B\le v,\qquad a v < A+1. \tag{1}
$$
We give each job a fixed positive weight, the same in both schedules. If $K$ and $J$ denote the respective weights of the jobs counted in $A$ and $B$, it suffices to prove $J\le K$ on each machine. Summing that inequality would be impossible, because LPT is missing the final job.

Put
$$
 h=(1+\sqrt3)/2,\qquad b=\sqrt3.
$$
We will use
$$
 b=1+1/h,\quad 2h=2+1/h,\quad
 1-h/b=a-h,\quad 2ah=2h+a,\quad 3a=2h+2.
 \tag{2}
$$

Find the last job of length in $[h,b]$ whose actual LPT completion exceeds one. If such a job exists, call it the pivot and call the whole prefix ending there heavy. Otherwise call just the jobs longer than $b$ heavy. The remaining jobs are light. This is a prefix rule even when equal lengths straddle the boundary. Every heavy job has length at least $h$, every light one has length at most $b$, and each light one longer than $h$ finishes by time one in LPT.

Suppose there is a pivot of length $p$ and the optimum assigns a heavy job to this machine. That job occurs no later than the pivot, so the machine is eligible for the pivot. Also $v\ge p$ by optimal feasibility. The candidate completion of the pivot here exceeded one, even if LPT actually chose a different machine. Thus the machine already had a heavy job before the pivot. Writing $H$ for the LPT heavy length on it gives
$$
 H>0,\qquad v<H+p . \tag{3}
$$
This observation will control the jobs that our rule overcharges.

## Weights and a speed bound

Set $z=\min(p,3/2)$ if there is a pivot, and $z=3/2$ otherwise. Thus $h\le z\le3/2$. Give every light job weight one. A heavy job of length $x$ receives weight
$$
 w(x)=
 \begin{cases}
 3/2 & x<z+1/2,\\
 2 & z+1/2\le x<2,\\
 n+\tfrac12\mathbf1_{\{x-n\ge 1/h\}},\quad n=\lfloor x\rfloor & x\ge2.
 \end{cases}
$$
Every heavy job has length at least $z$ and satisfies
$$
 w(x)-(3/2-z)\le x\le h w(x). \tag{4}
$$
For the lower bound only the first two rows can overcharge. For the upper bound below two use $2<3h/2$. For $n\ge2$, $n+1/h\le hn$ and $n+1\le h(n+1/2)$.

Let $r$ be the LPT heavy weight on this machine. Let $U$ be the length of its $m$ light jobs longer than $h$, all measured before the last job. If $m=0$ then $A\le hK$. If $m>0$, the heavy jobs and these $m$ jobs fit by time one. In that case $H+U\le v$, $U\le bm$, $H\le hr$, so
$$
 \begin{aligned}
 A&\le H+U+h(K-r-m)\\
  &\le hK+(a-h)v-(a-h)hr .
 \end{aligned} \tag{5}
$$
Indeed $U-hm\le(1-h/b)U$ and $1-h/b=a-h$.

It follows from (1) that $v<K+1/h$ always. When $r>0$ we have the stronger bound
$$
 v<K+1/2 . \tag{6}
$$
For $m=0$ use $(a-h)K+a/2\ge1$, since $K\ge r\ge3/2$. For $m>0$ use $(a-h)hr+h/2\ge1$ in (5). Both estimates follow already from $a-h>1/5$, $a>3/2$ and $h>4/3$.

If $r=0$, $K$ is integral. With a pivot, (3) rules out any optimal heavy job here, so $J$ is also integral and $J\le B\le v<K+1$. Without a pivot all weights are at most the lengths. Moreover every nonintegral job weight costs at least $1/h-1/2$ extra in length, because a heavy job then exceeds $b=1+1/h$ or uses the last half-step in the rule. Thus $J>K$ would imply $B\ge K+1/h$, again impossible.

When $r>0$, (6) settles every case with $J\le B$, by half-integrality. We need only treat $r>0$ and $J>B$.

## The overcharged case

There must now be a pivot with $p=z<3/2$ and an optimal heavy job on this machine. By (3) the light jobs longer than $h$ total less than $z$ if any are present, since $H+U\le v$ then. There can be at most one. Consequently
$$
 A\le hK+z-h . \tag{7}
$$

Suppose $J>K$, so $J\ge T=K+1/2$. Each optimal heavy job has weight at least $3/2$ and its overcharge is at most $d=3/2-z$. Thus
$$
 B\ge J-d\lfloor 2J/3\rfloor\ge T-d\lfloor 2T/3\rfloor .
$$
The second inequality holds since a half-step increases the floor by at most one and $d<1/2$. Write $2T=3q+e$, with $0\le e\le2$ integral. Then $q\ge1$ and $B\ge qz+e/2$. Substitution of (7) and (2) yields
$$
 2(aB-A-1)\ \ge\ 2(aq-1)(z-h)+(a-h)(q+e-3). \tag{8}
$$
For $q+e\ge3$ the right side is nonnegative, contradicting (1).

Since $2K\ge3$, the two exceptions are as follows.

* $K=3/2$. LPT has a single heavy job of length below $z+1/2$, and $B\ge z+1/2$. Now $(a-1)(z+1/2)\ge a-1/2>1$ by (2).
* $K=5/2$. LPT has one heavy job of weight $5/2$ and length below three, or one of weight $3/2$ and one light job of length at most $z$. Hence $A\le2z+1/2$, whereas $B\ge2z$. Now $2(a-1)z\ge a>3/2$.

In either case $A+1\le aB$, again impossible. This proves $J\le K$ on every machine and the weight sum contradiction proves the theorem.

## Checks and limits

The script compared every greedy machine tie break against all eligible assignments for 41,496 small instances with three machines, one to five jobs, lengths from $\{2,3,4,5\}$ and 19 speed triples. It varied activation positions for machines two and three independently, keeping the first machine available throughout. The counts include 2,375 instances with common eligibility, 10,925 with a proper range restriction, and 28,196 where eligibility also changes during a run of equal lengths. In 636 instances tie choices changed the makespan. The largest ratio seen was $4/3$. These tests are far from certifying the worst case.

For a separate stress test, consider the classical setting of $m+1$ jobs on $m$ machines [6]. Use common eligibility, speeds $s_1=2$, $s_i=2-(2/3)^{m-i+1}$ for $2\le i\le m$, and jobs $s_2,\ldots,s_m,1,1$. Pairing both units on the first machine and matching the other jobs by speed fills every machine at time one, which is optimal by total capacity. The first $m$ jobs go to empty machines in order. Each finishes by one there and would finish later than one on an occupied machine. For the last unit every candidate except the first gives $3/2$, while the first gives $3/2-(2/3)^{m-1}/2$. The replay checks this rational variant through 64 machines. It is weaker than the known examples in [2].

The comparison itself has a sharp local limit. Take $z=h$, one LPT job just below $2h$ with weight two, and optimal jobs of lengths $h$ and one with weights $3/2$ and one. Then $(A+1)/B$ approaches $(2h+1)/(h+1)=a$. This describes a single machine under the local inequalities. It does not construct a tight instance for the algorithm.

Dropping the eligibility order changes the conclusion. With speeds 101 and 100 let a job of length 101 run on either machine, followed by a job of length 100 restricted to the faster one. LPT sends both to the faster machine, giving a ratio $20100/10201>1.97$. More generally the analogous example with consecutive speeds tends to two. Charging delays, multi-stop routes and payload restrictions would also require separate analysis.

Lean verifies (5), the heavy speed gap (6), the integer case split and the regular and exceptional comparisons in the last section, using an abstract ordered ring for the length inequalities. The scheduling argument and the construction of weights remain on paper.

## References

1. L. Sunil Chandran, R. Gajjala, S. Mehra and S. Rahul, [Two Results on LPT: A Near-Linear Time Algorithm and Parcel Delivery using Drones](https://arxiv.org/abs/2407.16323v2), 2024. See §§3.1, 6.2–6.4 and §7, Question 2. [Journal version](https://doi.org/10.1145/3749847), *ACM Journal on Autonomous Transportation Systems* **3**(2), 1–17, published online on 9 December 2025. We read only the abstract of the journal version.
2. A. Kovács, [New Approximation Bounds for LPT Scheduling](https://doi.org/10.1007/s00453-008-9224-9), *Algorithmica* **57** (2010), 413–433. The publisher abstract gives the exact unrestricted upper bound and the lower bound.
3. L. Epstein and A. Levin, [Scheduling with processing set restrictions: PTAS results for several variants](https://doi.org/10.1016/j.ijpe.2011.04.024), *International Journal of Production Economics* **133** (2011), 586–595. We read only the abstract.
4. J. Y.-T. Leung and C. T. Ng, [Fast approximation algorithms for uniform machine scheduling with processing set restrictions](https://doi.org/10.1016/j.ejor.2017.01.013), *European Journal of Operational Research* **260** (2017), 507–513. See §§1 and 3 of the authors' [accepted version](https://ira.lib.polyu.edu.hk/handle/10397/65937).
5. Li and Liu, [Scheduling uniform machines with restricted assignment](https://doi.org/10.3934/mbe.2022450), *Mathematical Biosciences and Engineering* **19** (2022), 9697–9708, especially pp. 9703–9705.
6. T. Gonzalez, O. H. Ibarra and S. Sahni, *Bounds for LPT schedules on uniform processors*, SIAM J. Comput. 6 (1977), 155–166. We use the discussion in [Mitsunobu, Suda and Suppakitpaisarn, Lemma 1 and §3](https://arxiv.org/abs/2203.02724v1) for the $m+1$ job case. Their exact root and our rational check differ.
