## Abstract

Two people divide a line of indivisible goods. One person adds item values, each worth either $1$ or $H\ge1$. The other's preferences may be any monotone valuations. We require that any envy disappear after removal of **any** one good from the other bundle, a condition known as EFX. We prove that the exact worst-case number of cuts between neighboring items is $\lceil H\rceil$. On a circle the corresponding number is the next even integer at least $\lceil H\rceil$. A linear scan constructs the division. The lower examples already use identical preferences. The result also holds for chores with monotone costs and the corresponding own-bundle removal condition.

## Why count cuts?

A cut is a boundary between consecutive items assigned to different people. A line allocation with $c$ cuts has $c+1$ nonempty runs. A circle counts the last-to-first boundary as well. On a two-item circle this convention counts the two distinct gaps between those items. One person may receive multiple runs. Examples include dividing consecutive task slots or parcels where a handover has a cost.

For goods, an allocation $A_1,A_2$ is EFX here if for both agents $i$,
$$
v_i(A_i)\ge v_i(A_j\setminus\{g\})\quad
\text{for every }g\in A_j,\quad j\ne i .
$$
Bilò et al. [1] study connected bundles with the weaker condition that **some** good can be removed, called EF1. Davidiuk et al. [2] study constructions for two types of goods with no fixed physical order. Alijani et al. [3] investigate minimizing cuts in divisible cake. Our objective is the exact number of handovers for ordered, indivisible goods under the stronger removal condition. Connected EF1 guarantees for chores [4] address a related distinction.

## The cut theorem

Let $M=\lceil H\rceil$. The guaranteed number of cuts is exactly $M$ on a line and $2\lceil M/2\rceil$ on a circle, with the worst case taken over all finite lists and all allowed preferences. The proof constructs a partition that the first person accepts in **either** role. The second chooses a preferred bundle, so monotonicity ensures the second person has no envy after any removal. The same partition works for costs if the second person chooses a cheaper bundle. The first person then compares their own cost after removing any one of their chores against the cost of the other bundle.

For the first person's additive weights, the needed condition is that the higher bundle exceeds the lower by at most its own smallest item. Call the items of weight $H$ high and those of weight one low. If there is only one weight, a contiguous division with counts differing by at most one suffices. Assume now that $M\ge2$ and that both counts $a,b$ of high and low items are positive.

### Which counts are needed?

Set $d=\lceil a/2\rceil$. We will put $d$ high items in the first bundle, together with
$$
t=
\begin{cases}
\lfloor b/2\rfloor,&a\text{ even},\\
\max(0,\lceil (b-M)/2\rceil),&a\text{ odd}.
\end{cases}
$$
For even $a$ the two values differ by at most one. For odd $a$ and $b\ge M$ the signed difference is $H+2t-b$. Since $M+2t-b$ is zero or one and $M-1<H\le M$, the absolute value is at most one. If $a$ is odd and $b<M$, then $t=0$. The high-only bundle exceeds the other by $H-b\le H$, its smallest item. Thus these counts always work.

### Finding a short division

Temporarily close a line into a circle. Index the high items cyclically. For each starting high $i$, take the arc from it to the $d$th high, inclusive. Let $s_i$ count its internal low items. Let $e_i$ count the lows if we extend the arc up to, but excluding, the next high. Every low item belongs to $d-1$ of the internal counts and $d$ of the extended ones, so
$$
\frac1a\sum_i s_i=\frac{(d-1)b}{a}<\frac b2,\qquad
\frac1a\sum_i e_i=\frac{db}{a}\ge\frac b2.
$$
If $s=\min_i s_i\le t$, there is an index with $s_i\le t\le e_i$. Indeed $M\ge2$ gives $t\le\lfloor b/2\rfloor$. Start at a minimum and scan until $e_i\ge t$. On each step the next internal arc is contained in the previous extension apart from a high item. Therefore $s_i\le t$ still holds. Extend to take exactly $t$ lows, costing at most two circular cuts.

Otherwise $s>t$, possible only for odd $a$. Start with a shortest internal arc and return $s-t$ of its low items to the other person. This costs at most
$$
2+2(s-t)
$$
circular cuts. From $2s<b$ and $b\le M+2t$, we have $2(s-t)<M$. Hence the even cut bound is at most $2\lceil M/2\rceil$.

### Saving the last cut on a line

The only case needing improvement is when that bound equals $M+1$ for odd $M$. Then $b=2s+1$ by the same inequalities. Since $a=2d-1$, for any chosen gap between adjacent high items the remaining $a-1$ high-to-high gaps split into two consecutive blocks of $d-1$ gaps each. If $g$ is the number of low items in the chosen gap, the two blocks have counts $s',s''\ge s$ satisfying
$$
s'+s''+g=2s+1.
$$
Consequently $g\le1$. At least one block has count $s$, and if $g=1$ both do.

Apply this to the gap containing the line's original end-to-start join. If $g=0$, use a minimum arc starting just after or ending just before that join. If $g=1$, both minimum arcs are available. Pick the one touching the high item adjacent to the join. This puts a bundle boundary exactly at the artificial join. Returning internal low items does not change that boundary. Opening the line saves one cut. All gap counts can be obtained from the high-item positions and prefix sums in linear time.

## Matching obstructions

Take both people to have the specified additive valuations. Use $b=M$ lows. For odd $M$, alternate low and high items with $a=M$. For even $M$ use $a=M-1$, alternating from a low to a low. The case $H=1$ reduces to two equal items.

The number of highs is odd. If the bundle with more highs contained even one low, its value advantage would be at least $H+2-M>1$. Removing a low would leave envy. Thus all of its high items must be isolated singletons in the alternating order. For odd $M$ there are at least $(M+1)/2$ such singletons, costing $M+1$ circular cuts. At most one can be at a line endpoint, leaving at least $M$ cuts. For even $M$ there are at least $M/2$ singletons and both endpoints are low, forcing at least $M$ cuts on either geometry. These examples also give the cost version of the lower bound.

## Audit and limitations

For $H=3$ the alternating list of six goods already requires three cuts on a line or four on a circle. The same bounds suffice for a million goods with those two weights. The proof does not require the other person's values to use the same two weights. It does require strict positivity and the two-value structure for the divider. A third item value, many agents or a cap per person's number of runs would be different questions.

The Python replay checks the constructive algorithm for 18,414 ordered instances up to ten items. A separate exhaustive minimization computes both minima on 7,154 instances up to nine items, and checks the alternating lower examples for half-unit prices from 1 through 5. Lean proves the integer rounding and parity bounds, the seam-count identity and implications, and the key utility comparisons. The circular scan and full allocation argument are on paper.

## References

1. V. Bilò et al., [Almost Envy-Free Allocations with Connected Bundles](https://arxiv.org/abs/1808.09406), Games and Economic Behavior (2022).
2. V. Davidiuk, Y. Dementiev, A. Ignatiev and D. Sagunov, [Efficient Constructions of EFX Allocations for Two Types of Indivisible Goods](https://doi.org/10.1613/jair.1.22553), Journal of Artificial Intelligence Research (2026).
3. R. Alijani et al., [Envy-Free Mechanisms with Minimum Number of Cuts](https://doi.org/10.1609/aaai.v31i1.10584), AAAI (2017).
4. A. Sun and B. Li, [Connected EF1 Allocations Exist in Discrete Chore Cutting](https://www.ijcai.org/proceedings/2026/0393.pdf), IJCAI (2026).
