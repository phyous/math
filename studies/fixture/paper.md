## Abstract

A league may try to minimize repeated home or away assignments and also spread out the teams whose opponents it meets next. We prove that the two ideals conflict quantitatively. In large single round robins with the minimum number of venue breaks, the cyclic carry-over score is at least $(2-1/\sqrt{3}-o(1))n(n-1)$. That is about 42% above the perfect-balance benchmark. The same asymptotic bound survives a sublinear number of extra breaks. We also give schedules for 14, 16, 18 and 20 teams in the strong restricted minimum-break class, which allows no break into round 2 or the last round. They improve the four corresponding upper bounds in a table of Xue, Ma and Shigeno (2022). For 20 teams the score falls from 1,172 to 896 while keeping exactly 18 breaks. The comparison is only within this class. Schedules with more breaks can score lower, for example 506 with 44 breaks in Çavdaroğlu and Atan (2022). Our lower bound at 20 teams is 484, far below 896, and we do not claim that it or the asymptotic constant is sharp.

## 1. Two measures of a season

There are $n=2m$ teams, with $m\ge 3$, and $L=n-1$ rounds. Each team plays once per round and every pair meets once. In each game one team plays at home. A **break** is a team playing twice in a row at home or twice in a row away. We count breaks between successive rounds of the season, excluding the last-to-first transition unless specified. There are at least $n-2$ breaks. Indeed, only two teams can alternate perfectly, since identical venue sequences could never meet.

If one team plays $i$ and then $j$, count a carry-over from $i$ to $j$. Write $c_{ij}$ for this count over all teams, **including** the last-to-first transition. The score is

$$
F=\sum_{i\ne j} c_{ij}^2,\qquad \sum_{i\ne j} c_{ij}=n(n-1).
$$

Perfect balance means all $c_{ij}=1$. These are the conventions in [Xue, Ma and Shigeno, Sections 2.2–2.3](https://doi.org/10.1299/jamdsm.2022jamdsm0040). The score measures how evenly opponent sequences are distributed. It cannot establish that the previous opponent affects the result of a match.

**Theorem.** If the number of breaks is $n-2+o(n)$, then

$$
\liminf_{n\to\infty}\frac{F}{n(n-1)}
\ \ge\ 2-\frac{1}{\sqrt{3}}\approx 1.42265 .
$$

This lower bound applies to every such family, regardless of how the games were generated. At 20 teams a separate finite calculation gives $F\ge484$ for every minimum-break schedule. We do not claim either bound is sharp. Our own best 20-team schedule scores 896, so the gap to 484 is large.

## 2. A bound for one cut

Fix a set $Q$ of $m$ teams. At round $t$ let $X_t$ be the set of teams playing a game across this split, and $y_t=|X_t|/2$ the number of those games. There are $m^2$ crossing games altogether. A team gives a successive pair of opponents on different sides precisely when its membership in $X$ changes. Thus the total carry-over across the split is

$$
K(Q)=\sum_t |X_t\mathbin{\triangle} X_{t+1}|
=4m^2-2\sum_t |X_t\cap X_{t+1}|.
$$

Index rounds from zero. Let $P_t$ be the home teams at even times and away teams at odd times. Extend to $t=L$ by $P_L=P_0^c$ because $L$ is odd. Put $\delta_t=2|Q\cap P_t|-m$, and $b_t=|P_t\mathbin{\triangle}P_{t+1}|$. The latter counts breaks at this transition, now including the wrap.

We claim that, writing $[z]_+=\max(z,0)$,

$$
|X_t\cap X_{t+1}|\ \ge\
\left[3\left|\frac{\delta_t+\delta_{t+1}}{2}\right|-m-\frac{b_t}{2}\right]_+ .
$$

To see this, form $A_t=(Q\cap P_t)\cup(Q^c\cap P_t^c)$. It has $m+\delta_t$ members. Each game inside $Q$ consumes one team from either venue group, so exactly $(y_t+\delta_t)/2$ crossing games have their $Q$ team in $P_t$. Both teams of each such game lie in $A_t$, giving $|X_t\cap A_t|=y_t+\delta_t$. Also $|A_t\triangle A_{t+1}|=b_t$. Subtract the size of $A_t\cup A_{t+1}$ from the sum of the two restricted counts. The overlap is at least

$$
y_t+y_{t+1}-m-b_t/2+(\delta_t+\delta_{t+1})/2.
$$

Interchanging the venue signs in both rounds gives the absolute value on the last term. Finally $y_t\ge|\delta_t|$, which proves the claim.

## 3. Putting teams in a circular order

In a minimum-break season two teams alternate perfectly. All others have exactly one break. Counting the wrap, **every** team has one break. For each transition there can be at most one team of each initial sign breaking there because a sign and a break time determine a full row. Since $|P_t|=m$, the changes come in opposite pairs. Consequently $m$ transitions have $b_t=2$ and the other $m-1$ have $b_t=0$.

Order the teams initially in $P_0$ by increasing cyclic break time, then those outside $P_0$ in the same way. In this cyclic order $P_t$ is a block of $m$ teams that advances one position at a paired break. Take the $m$ consecutive half-circle cuts $Q_j$ starting at positions $j=0,\ldots,m-1$. The other half-circle cuts are their complements. If $d(i,j)$ denotes shorter circular distance in steps, exactly $d(i,j)$ of these cuts separate $i$ and $j$. Thus

$$
K=\sum_j K(Q_j)=\sum_{i\ne j}d(i,j)c_{ij}.
$$

At a transition with $b_t=2l$, $l\in\{0,1\}$, the absolute values $|(\delta_t+\delta_{t+1})/2|$ across these cuts form the multiset $|m-2u-l|$, $u=0,\ldots,m-1$. Indeed two blocks of length $m$ whose starts are $u$ steps apart share $m-u$ teams for $0\le u\le m$. Complementing a cut merely reverses both signs.

Set $T_l=\sum_{u=0}^{m-1}[3|m-2u-l|-m-l]_+$. The cut bound gives

$$
K\le4m^3-2\big[(m-1)T_0+mT_1\big].
$$

For $m=10$ this is 1,576. To turn this into a score bound, use each nonnegative integer multiplicity $c$ at distance $d$ in

$$
7c^2\ge (25-2d)c-\max_{z\in\mathbb Z_{\ge0}}((25-2d)z-7z^2).
$$

The correction terms sum to 2,960 because there are 40 ordered pairs at each distance 1 through 9 and 20 at distance 10. Hence $7F\ge25\cdot380-2\cdot1576-2960=3388$, proving $F\ge484$.

## 4. Stability and large leagues

Allow $e$ breaks above the minimum. At most $e$ teams have more than one linear break, since at least $n-2$ teams have some break. Call these exceptional teams. Every other team still has one cyclic break. Their normalized signs switch once, so in the preceding order restricted to these teams, the positive teams form a contiguous interval at every round. Insert all exceptional teams at the end of the order. By taking the suffix of initially positive regular teams together with the prefix of initially negative regular teams, one gets a contiguous set of between $m-e$ and $m$ actual positive teams. Extend that set to an interval of length $m$. It differs from $P_t$ in at most $2e$ memberships. If $e=0$ this is the exact ordering above.

For any half-circle cut, the corresponding ideal absolute imbalance therefore differs from $|\delta_t|$ by at most $2e$, since both positive sets have size $m$. Also $|\delta_t-\delta_{t+1}|\le b_t$. Summing the previous overlap estimate across cuts at time $t$ gives a lower bound

$$
\sum_{u=0}^{m-1}[3|m-2u|-m]_+ - m(6e+2b_t).
$$

The first sum is $(2/3+o(1))m^2$ by integration of $[3|1-2x|-1]_+$ on $[0,1]$. The total $\sum_t b_t$ is $O(m+e)$, even counting the wrap. Thus for $e=o(m)$ the aggregate overlap is at least $(4/3-o(1))m^3$ and $K\le (4/3+o(1))m^3$. Equivalently the average of $x c_{ij}$ over ordered distinct pairs is at most $1/3+o(1)$, where $x=d(i,j)/m$.

The distances $x$ approach a uniform distribution on $[0,1]$ over ordered pairs. Set $\tau(x)=2+\sqrt3-2\sqrt3 x$. Since $0<\tau(x)<4$, for integers $c\ge0$ we have

$$
c^2\ge\tau(x)c-\max(0,\tau(x)-1,2\tau(x)-4).
$$

The maximum is $[\tau(x)-1]_++[\tau(x)-3]_+$, with integral $2/\sqrt3$. The average count is one, while the average weighted count was just bounded. Taking averages proves

$$
F/[n(n-1)]\ \ge\
2+\sqrt3-2\sqrt3/3-2/\sqrt3-o(1)
=2-1/\sqrt3-o(1).
$$

## 5. Constructive schedules

We also searched the strong restricted minimum-break class, which prohibits breaks into round 2 and the last round. The comparator is the successive method in Table 5 of [Xue et al.](https://doi.org/10.1299/jamdsm.2022jamdsm0040). The four entries shown there are feasible upper bounds.

| Teams | Breaks | Table 5 | Supplied schedule |
|---:|---:|---:|---:|
| 14 | 12 | 382 | 372 |
| 16 | 14 | 526 | 514 |
| 18 | 16 | 744 | 688 |
| 20 | 18 | 1,172 | 896 |

For 20 teams the improvement against that table is 23.55%. The remaining gap to the lower bound is large. The schedules give upper bounds, with no optimality or world-record claim.

These scores are not the lowest known for round robins in general. [Çavdaroğlu and Atan](https://doi.org/10.1007/s10951-022-00744-8) (2022), Tables 14 to 16, trade more breaks for less carry-over under the same definition of the score. At 16, 18 and 20 teams their schedules score 330, 418 and 506 with 26, 36 and 44 breaks. Ours score 514, 688 and 896 with 14, 16 and 18 breaks. Their schedules have more than the minimum number of breaks, so they lie outside the class above. Neither set of schedules dominates the other.

We began with a rotated circle schedule, fixing its venue pattern. A step selected a small collection of rounds and reassigned their games to legal rounds by randomized backtracking, starting with the game having fewest available rounds. Simulated annealing accepted some higher scores to escape local minima. The optional C++ search uses seed 142, 200 restarts and 40,000 steps per restart. Standard-library shuffling can change the search path. The saved schedules themselves are the certificates.

The plain-text schedules list home team first in each game. The check reconstructs every match, counts the score by two methods and tests the cut argument. It also tries all 117,600 combinations of a half cut, next venue partition and next matching at eight teams after fixing the first round by relabeling. Lean verifies the 20-team witness directly. The asymptotic argument is separate.

## 6. Scope

[Lambrechts et al.](https://doi.org/10.1007/s10107-017-1115-x) prove maximal carry-over for the traditional circle order. We study a lower bound across low-break schedules after the games are allowed to change rounds. The venue structure used above is consistent with the complementary-pair results reviewed by Xue et al. Our proposed additions are the cut argument, stability estimate and specific witnesses.

This is a fairness metric for fixture design. [Goossens and Spieksma](https://doi.org/10.1177/1527002511402932) found no evidence for a game-result effect in their football study. We make no claim about the causal effect on outcomes or injuries. The calculation is independent of the number-theory release.
