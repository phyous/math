## Abstract

Two people divide a line of indivisible goods. One person adds item values, each worth either $1$ or $H\ge1$. The other's preferences may be any monotone valuations. We require that any envy disappear after removal of **any** one good from the other bundle, a condition known as EFX. We prove that the exact worst-case number of cuts between neighboring items is $\lceil H\rceil$. On a circle the corresponding number is the next even integer at least $\lceil H\rceil$. A linear scan constructs the division. The lower examples already use identical preferences. The result also holds for chores with monotone costs and the corresponding own-bundle removal condition.

## Why count cuts?

A cut is a boundary between consecutive items assigned to different people. A line allocation with $c$ cuts has $c+1$ nonempty runs. A circle counts the last-to-first boundary as well. On a two-item circle this convention counts the two distinct gaps between those items. One person may receive multiple runs. Examples include dividing consecutive task slots or parcels where a handover has a cost.

For goods, an allocation $A_1,A_2$ is EFX here if for both agents $i$,
$$
v_i(A_i)\ge v_i(A_j\setminus\{g\})\quad
\text{for every }g\in A_j,\quad j\ne i .
$$
Bilò et al. [1] study connected bundles with the weaker condition that **some** good can be removed, called EF1. Davidiuk et al. [2] study constructions for two types of goods with no fixed physical order. Alijani et al. [3] investigate minimizing cuts in divisible cake. Here we ask a further question about the number of handovers for ordered, indivisible goods under the stronger removal condition. The divide-and-choose step follows Plaut and Roughgarden [5, section 4]. Connected EF1 guarantees for chores [4] address a related distinction.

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

Pálvölgyi [6, Theorem 2.2] allows prescribed rounding of the half-counts of colours in a two-person necklace split. This gets within one line cut. Use one colour for the high items. For odd $a$, split the low items into $b-2t$ odd-sized colours and round all down on the high-heavy side. The number of such colours is at most $M$. When $b=2t$ use a single even colour if needed. For even $a$ one low colour suffices. This uses at most $M+1$ colours. The argument below reaches $M$ cuts on a line, including when the joining gap matters.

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

For $H=3$ the alternating list of six goods already requires three cuts on a line or four on a circle. The same bounds suffice for a million goods with those two weights. The proof does not require the other person's values to use the same two weights. It does require strict positivity and the two-value structure for the divider. The following extension drops the two-value condition for an upper bound.

The Python replay checks the constructive algorithm for 18,414 ordered instances up to ten items. A separate exhaustive minimization computes both minima on 7,154 instances up to nine items, and checks the alternating lower examples for half-unit prices from 1 through 5. Lean proves the integer rounding and parity bounds, the seam-count identity and implications, and the key utility comparisons. The circular scan and full allocation argument are on paper.

## Bounded values beyond the two-price case

Now allow any positive values between one and $H$. The exact two-price lower examples still apply. We can also bound the cut count independently of the number of items.

Scale the minimum to one and round the maximum up to $M$. If $M=1$,
split by count. If $M\ge2$, at most $2M-2$ cuts suffice on either a
circle or a line. An allocation is accepted in either role by the divider
if the heavier share exceeds the other by no more than the smallest
item in the heavier share. As above, this suffices with an
arbitrary monotone chooser for goods, or for chores with own-share removal.

## Proof

Set aside the $M-2$ lightest items, or all of them if fewer. Call their
sum $S$. On the remaining circle seek one arc, allowing empty and full.
We want the heavier side's excess to be at most $S$ plus its smallest
item. If there is a tie we are done with this step.

Given such an arc, add the set-aside items in decreasing order to
whichever side is lighter at the time. Until the first crossing the
excess decreases, so in the absence of a crossing the claimed bound
gives the required result. At any crossing, the excess is at most the
item just placed. Every previously placed item is at least this large.
A tie can be followed by assignment to either share, with the same
argument. Reinsertion in the original order adds at most two cuts per
item. Starting with two cuts and then opening the circle if necessary
gives the bound. If we had set everything aside, start the greedy
assignment with two empty shares.

Suppose no such arc exists. Now $S\ge M-2$ and every arc has a signed
imbalance with absolute value strictly larger than $S+1\ge M-1$.
Adding or dropping an end item of value at most $M-1$ cannot switch
the sign. Such a switch would require a change larger than $2(M-1)$.
Call the remaining items of value greater than $M-1$ large. There
must be at least one, or we could grow an empty arc to the full circle
without ever changing sign.

All arcs with the same number of large items have the same sign.
Moving endpoints over small items preserves sign. To slide a window
of consecutive large items by one, strip the low items at both ends,
extend up to the next large item without including it, then simultaneously
remove the first large item and include the new one. This changes the
imbalance by at most two since the large values lie in $(M-1,M]$.
Then trim again. For a single large item in the window the same operation
uses the gap between consecutive large items. For windows containing no
large items or all of them use the empty or full arc by endpoint moves.
Thus sign depends only on the count. By inclusion it is monotone and
complementation reverses it. Hence the number of large items is odd,
say $2h+1$, and any arc with $h+1$ of them is heavier.

Choose a gap between consecutive large items containing some remaining
small item, if there is one. Take the two arcs from the ends of this
gap away from it up to and including the opposite large item $v$. They
each contain $h+1$ large items, overlap only at $v$, and leave just the
chosen gap uncovered. For $h=0$ use the same singleton twice. The
sum of their two positive excesses is twice the value of $v$ minus
twice the weight of the gap, at most $2(M-1)$. This contradicts the
strict bound. If every remaining item is large, take $v$ to be a
smallest one and use its opposite empty gap. Both excesses then
exceed $S$ plus the value of $v$, although they sum to only twice
its value. This proves existence.

## Stress checks

The script `faircuts_extension.py` checks the construction on all 349,524
nonempty lists of up to nine items valued in {1,2,3,4} and on 3,600
additional varied lists with maxima up to 19 times the minimum.
It independently optimizes the alternating lower examples through
$M=7$. All pass. The upper bound and the two-price lower examples
meet on circles for $M=2,3$. The sharp general count for more than two
prices is left open by this argument.

## References

1. V. Bilò et al., [Almost Envy-Free Allocations with Connected Bundles](https://arxiv.org/abs/1808.09406), Games and Economic Behavior (2022).
2. V. Davidiuk, Y. Dementiev, A. Ignatiev and D. Sagunov, [Efficient Constructions of EFX Allocations for Two Types of Indivisible Goods](https://doi.org/10.1613/jair.1.22553), Journal of Artificial Intelligence Research (2026).
3. R. Alijani et al., [Envy-Free Mechanisms with Minimum Number of Cuts](https://doi.org/10.1609/aaai.v31i1.10584), AAAI (2017).
4. A. Sun and B. Li, [Connected EF1 Allocations Exist in Discrete Chore Cutting](https://www.ijcai.org/proceedings/2026/0393.pdf), IJCAI (2026).
5. B. Plaut and T. Roughgarden, [Almost Envy-Freeness with General Valuations](https://arxiv.org/abs/1707.04769).
6. D. Pálvölgyi, [necklace splitting, Theorem 2.2](https://doi.org/10.37236/168), 2009.
