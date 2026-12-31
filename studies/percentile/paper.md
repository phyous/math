## Abstract

In a metric election, the $\alpha$-percentile cost of a candidate is the distance to the voter just beyond fraction $\alpha$, in increasing order of distance. How large can this cost be for a candidate in the rank score veto core, relative to the best candidate? For every fixed number of candidates and every positional scoring vector we obtain two explicit thresholds. Below the first, distortion is unbounded. Between them it is exactly 5. From the second onward it is exactly 3. Either finite regime can shrink to an endpoint. With four candidates and two approvals per voter, the thresholds are $2/3$ and $7/9$. The second follows by finding the smallest possible fraction of voters who can prefer a core member to a given rival. Two ballot constraints suffice for this minimum, and a metric construction turns them into matching percentile examples.

## Why fix the number of candidates?

Kizilkaya and Kempe [1, Theorems 5–8] study the percentile and maximum costs of the $k$-approval veto core. They prove a factor of 5 from $\alpha=k/(k+1)$, an unbounded regime below it using $k+1$ candidates, and a factor of 3 for maximum cost. Their general deterministic lower bound in Appendix B chooses the number of candidates as a function of $\alpha$. The finite-candidate range $\alpha<1-1/m$ of the deterministic lower bound is emphasized in [2, §1]. The randomized lotteries studied in [2] use the expected percentile cost of a random winner. Here the guarantee must hold for each member of a particular core.

A shortlist of four candidates allows a sharper distinction. At the 80th percentile, with one approval the worst factor is still 5. With two, three or four approvals it is 3. With two approvals the transition happens at $7/9$, beyond $1-1/m=3/4$. This is a property of the core, separate from the best guarantee that any voting rule can attain.

Rossi [3, §3] defines the rank score veto core and asks about total cost. That conjecture was answered by Levinstein [4]. A subsequent note [5] studies equality in that total-cost bound. Our objective uses one order statistic. The distinction is visible with four candidates and scores $(1,1,0,0)$ and $(1,1,1,0)$. Total-cost distortion increases from 5 to 7 [1, Theorem 4], yet at $\alpha=3/4$ the worst percentile factor drops from 5 to 3.

## Model and result

There are $m\ge2$ candidates and $n\ge1$ voters. Each voter submits a linear order, from nearest to farthest under a common pseudometric $d$ on voters and candidates. Equal distances may be ordered arbitrarily. The percentile cost $P_\alpha(w)$ is the $(\lfloor n\alpha\rfloor+1)$-st smallest voter distance to $w$ for $0\le\alpha<1$. For $\alpha=1$ it is the maximum. Thus for $\alpha<1$, a cost of at most $R$ means that **more** than fraction $\alpha$ have distance at most $R$.

Write $s=(1,s_2,\ldots,s_m)$ for nonincreasing nonnegative scores. Put $b=s_m$, $K=\sum_{i=1}^{m-1}s_i$ and $S=K+b$. Each candidate $u$ gets capacity $q(u)$ equal to the sum of its rank scores divided by $nS$. Candidate $w$ belongs to the veto core if voters can send $1/n$ mass each to the candidates, meeting every capacity exactly. A voter can send mass to $w$ and to any candidate ranked below $w$. Splitting mass is allowed. This matching formulation is equivalent to the veto definition [3, Proposition 3]. Distortion is the smallest universal factor in $P_\alpha(w)\le F\min_c P_\alpha(c)$ over every electorate size, every profile, every consistent pseudometric and every such $w$. A positive cost against zero optimal cost precludes any finite factor.

Define
$$
 A=\frac K{K+1}.
$$
With two candidates put $\beta=1/2$. With $m\ge3$ write $g=s_{m-1}$, $\Delta=K^2-g$, and for $2\le j\le m-1$ put
$$
 R_j=K s_{j-1}+g s_j,\qquad
 Y_j=s_{j-1}+K s_j,\qquad
 \beta=\min_j\frac{R_j}{\Delta+R_j+Y_j}.
 \tag{1}
$$
Here $\Delta>0$ since $K\ge1+g$.

**Theorem.** We have $A\le1-\beta$. At fixed $m$ and $s$, distortion is
$$
 \begin{cases}
 \infty & 0\le\alpha<A,\\
 5 & A\le\alpha<1-\beta,\\
 3 & 1-\beta\le\alpha\le1 .
 \end{cases}                                                  \tag{2}
$$
In particular a middle interval can be empty. For four candidates, awarding one point for each of the first $k$ positions and zero otherwise gives the following exact thresholds.

| $k$ | Finite from $A$ | Factor 3 from $1-\beta$ |
|---|---:|---:|
| 1 | $1/2$ | $1$ |
| 2 | $2/3$ | $7/9$ |
| 3 | $3/4$ | $3/4$ |
| 4 | $3/4$ | $3/4$ |

The theorem is about the full core. A rule that selects a subset of the core inherits the upper bounds, but may exclude the lower-bound witnesses.

## First threshold

Fix a rival $c\ne w$, let $R=P_\alpha(c)$, and suppose first that $A\le\alpha<1$. A fraction $a>\alpha$ of voters are within distance $R$ of $c$. Form a set $U$ containing $c$ and the top choices of these voters. Its capacity is at least
$$
 q(U)\ge\frac{a+(1-a)b}{K+b}>1-a,                            \tag{3}
$$
because $a>K/(K+1)$. Each near voter contributes the top score, and even an outside voter contributes at least the last score for $c$. Some near voter must therefore send mass to $U$.

Every member of $U$ lies within $2R$ of $c$, by the triangle inequality through the voter ranking it first. The near voter sending mass to $U$ has $w$ no farther than the recipient, so $d(c,w)\le R+(R+2R)=4R$. Every near voter is within $5R$ of $w$. This adapts the top-choice argument of [1, Theorem 5], counting the rival's guaranteed contribution from outside the ball.

For $\alpha<A$ take a rational fraction $a$ strictly between $\alpha$ and $A$. Put $c$ at 0 on a line and all other candidates at 2. The $a$ fraction at 0 rank $c$ first and $w$ second. Everyone else at 1 ranks $w$ first and $c$ last. Now $q(c)=(a+(1-a)b)/S\le1-a$, so the latter voters can fill $c$ and both groups can send the remaining mass anywhere else. Candidate $c$ has percentile cost zero while $w$ has cost at least one.

## A sharp pairwise support calculation

Let $h$ be the fraction of voters who prefer $w$ to $c$. We prove that its infimum over profiles with $w$ in the core is exactly $\beta$. Throughout this step profiles can be realized by placing all points together. We construct the metric needed for the percentile bound separately.

For $m=2$, the capacity of $c$ is $(1-h+bh)/(1+b)$. Only voters preferring $w$ to $c$ can fill it, so $h\ge1/2$, with equality possible. Suppose henceforth that $m\ge3$.

Of those preferring $c$ to $w$, let fraction $y$ of the full electorate rank $w$ last and let fraction $x_j$ rank it in position $j$, $2\le j\le m-1$. Write $x=\sum_j x_j$, so $h+x+y=1$. When $x>0$ let $r,t$ be the averages of $s_{j-1},s_j$ with weights $x_j/x$. When $x=0$ use any allowed position to define $r,t$.

Only the $h$ voters can send to $c$, and the $y$ voters have to send to $w$. The first inequality below uses lower bounds on the score of $c$, the second uses upper bounds on the score of $w$.
$$
 gy+rx\le Kh,\qquad Ky\le h+tx.                              \tag{4}
$$
In detail, $Sq(c)\ge bh+gy+rx$ and $Sq(w)\le h+by+tx$. Substituting $y=1-h-x$ into (4) gives
$$
 (K+g)h\ge g+(r-g)x,\qquad (K+1)h\ge K-(K+t)x .
$$
Multiply the first by $K+t$, the second by $r-g\ge0$, and add. The $x$ terms cancel. Consequently
$$
 h\ge\frac{Kr+gt}{\Delta+(Kr+gt)+(r+Kt)}\ge\beta.             \tag{5}
$$
The last quotient is a ratio of weighted sums of the numerators and the positive denominators in (1). This also covers the chosen convention when $x=0$.

### Sufficiency of two constraints

Fix a single $j$ with $r=s_{j-1}$ and $t=s_j$. Write $O$ for a list of the other $m-2$ candidates. Within each group below use all cyclic rotations of $O$ with equal frequency, independently of the other groups.

* Fraction $h$ put $w$ first, followed by $O$, then $c$.
* Fraction $y$ put $O$ first, then $c$, then $w$.
* Fraction $x$ put the first $j-2$ members of $O$ above $c$, then $w$ immediately after $c$, then the remaining members of $O$.

Here the score estimates behind (4) are equalities. The $h$ group can supply $c$, and the $y$ group can go entirely to $w$. Any remaining capacity of $w$ can be filled by the other groups. For example, send the same proportion of their remaining mass to $w$ from each of these voters. The $h$ group can send its residual uniformly to $O$. Each $x$ voter has at least one member of $O$ below $w$. Send its residual uniformly among these lower choices. The rotations give every member of $O$ the same mass, meeting its capacity by symmetry and conservation. Thus (4) is sufficient for this family.

Take the minimizing position in (1) and use the proportions
$$
 (h,y,x)=\frac{(R_j,Y_j,\Delta)}{\Delta+R_j+Y_j}.             \tag{6}
$$
Both inequalities in (4) bind, so the lower bound (5) is tight. The argument is literal for rational scores. For real scores, mix the proportions with arbitrarily little of $(1,0,0)$, making both inequalities strict. Approximate inside the simplex by rational proportions and replicate voters to implement the rotations. This gives the same infimum. Taking $j=2$, $x=K/(K+1)$, $h=1/(K+1)$ and $y=0$ also satisfies (4). Hence $\beta\le1-A$.

## Second threshold and sharpness

Suppose $1-\beta\le\alpha<1$. More than fraction $\alpha$ are within $R=P_\alpha(c)$ of $c$. Since at least fraction $\beta$ prefer $w$ to $c$, some near voter has that preference. Thus $d(w,c)\le2R$ and every near voter has distance at most $3R$ to $w$.

At $\alpha=1$ the same argument works if any voter prefers $w$ to $c$. If none does, then $q(c)=0$. Take a farthest voter of $w$ and any candidate $u$ receiving positive mass from that voter. Since $q(u)>0$, some voter ranks $u$ above $c$, by nonincreasing scores and $q(c)=0$. Hence $d(u,c)\le2R$, and our farthest voter is at distance at most $3R$ from $u$ and therefore from $w$. This uses the maximum-cost comparison of [1, Theorem 8] in the rank score setting.

To attain 3 throughout the last regime, put $c$ at 0 and every other candidate at 2. Half the voters sit at 1 and rank $w$ first, $c$ last. The rest sit at $-1$ and rank $c$ first, $w$ second. Capacity $q(c)=(1+b)/(2S)\le1/2$ permits the matching. For every $\alpha\ge1/2$, the costs are 1 and 3.

### Attaining 5

Let $A\le\alpha<1-\beta$ and $H=1-\alpha$. We have $\beta<H\le1-A\le A$. In particular $m\ge3$. Use the minimizing position $j$ in (1). We need feasible rational group sizes from (4) with
$$
 h<H<h+y.                                                     \tag{7}
$$
Start at (6). Mix slightly toward $(A,1-A,0)$, feasible since $K^2\ge g$. This preserves $h<H$ and makes $y>0$. Then move toward $(1,0,0)$ up to just before $h=H$. At the crossing $y$ is still positive, so (7) holds just before it. Both inequalities in (4) are then strict, allowing rational approximation and replication.

Give the three groups the distances shown below, with ties ordered as in the preceding construction.

| Group | Distance to $c$ | Distance to $w$ | Distance to each candidate in $O$ |
|---|---:|---:|---|
| $h$ | 5 | 5 | 5 |
| $y$ | 1 | 5 | 1 |
| $x$ | 1 | 3 | 1 if above $c$, otherwise 3 |

These are distances in a common metric. To verify this, use the complete bipartite graph of voters and candidates with the displayed edge lengths. For any two candidates the difference between their distances in one row is at most their sum in any other row. A difference at most 2 suffices immediately. A difference of 4 involves $w$, whose distance in every row is at least 3, while every other distance is at least 1. Consequently no three-edge detour shortens an edge. Replacing triples along any longer odd path shows that shortest-path distances agree with the entire table.

More than fraction $\alpha$ have cost 1 for $c$ since $1-h>\alpha$. Fewer than fraction $\alpha$ have cost below 5 for $w$ since $x=1-h-y<\alpha$. All distances are at least 1, giving the ratio 5. This completes (2).

For a concrete case take $s=(1,1,0,0)$, $j=2$ and nine voters, two of type $h$, three of type $y$ and four of type $x$. Use the same order of $O$ for all. Candidate $c$ has capacity $2/9$ and $w$ has $3/9$. The remaining $4/9$ can go to the two others from the four $x$ voters. The distance table gives ratio 5 for $2/3\le\alpha<7/9$. Exactly at $7/9$, the eighth distance enters, so this particular example drops to ratio 1. The separate line example attains the true worst case of 3.

## Replication and limits

Run `python3 check.py`. For 209 positional vectors on two through seven candidates the replay verifies the lower-bound constructions with exact rational masses. It checks every subset of candidate capacities against its eligible voters and recomputes distances by all-pairs shortest paths. It verifies 555 witnesses for factor 5, including percentiles close to the upper transition. It also enumerates 22,189 ballot multisets for three candidates up to seven voters and four candidates up to four voters. With $w,c$ fixed by symmetry, 86,719 profile and score combinations qualify for the core and pass the two support bounds.

Lean checks the first strict capacity comparison, cancellation giving (5), binding of the extremal masses, and the triangle inequality step through a nearby top choice. The matching constructions, metric realizability and passage to arbitrary electorate size are written proofs.

Fixing $n$ as well as $m$ can change what fractions are possible. The theorem does not optimize for that restriction. Pseudometric examples with zero distances can be approximated by adding a small common positive amount to all off-diagonal distances, maintaining weak distance order. We allow ties in distance throughout.

## References

1. F. E. Kizilkaya and D. Kempe, [$k$-ApprovalVeto](https://arxiv.org/abs/2507.17981v1), [§4, pp. 10–15](https://arxiv.org/pdf/2507.17981v1#page=10) and [Appendix B](https://arxiv.org/pdf/2507.17981v1#page=21), 2025.
2. F. E. Kizilkaya, Y. H. Kalayci, D. Kempe and E. Micha, [The Percentile Distortion of Asymmetric Maximal Lotteries and the Surprising Equivalence to the Caccetta–Häggkvist Conjecture](https://arxiv.org/pdf/2612.20914v1#page=2), §1 and §7.1, 2026.
3. M. A. Rossi, [Regularizing the Veto Core](https://arxiv.org/pdf/2610.26535v1#page=7), §§2.3 and 3, 2026.
4. [Exact Metric Distortion of the Rank Score Veto Core](https://doi.org/10.5281/zenodo.24536065), 25 November 2026, result as stated in the repository abstract.
5. [Equality in the metric distortion bound for the rank score veto core](https://doi.org/10.5281/zenodo.24710749), 1 December 2026, scope as stated in the repository abstract.
