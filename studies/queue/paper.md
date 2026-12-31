## Abstract

A switch can get the best possible throughput when a traffic forecast is right. How bad must it be when the forecast is wrong? For a preemptive first-in, first-out queue with capacity $B$, we prove that the optimal worst-case ratio under exact consistency is **$B$**. This holds even for randomized policies evaluated in expectation. On a long stream, with both rewards growing without bound, the same factor $B$ still holds, and that statement needs unbounded packet values. For values capped by $V$ we also determine the exact additive allowance $(B-r)V$ at every multiplier $2-1/B\le r\le B$ with a final drain. We give a version for a known hard stop. This answers the robustness lower-bound question raised by Hsieh and Liang (29 April 2026) in [1, §5]. Their preprint is the source of the question only. A later formalization by Google DeepMind [2] reports that the four headline claims of its Section 4 do not hold as stated for any capacity $B\ge2$. These are Theorems 11, 12 and 14 and Corollary 15 in the arXiv file, which [2] numbers Theorems 3 to 5 and Corollary 1. Nothing below uses those claims or the prefix comparison they rest on. Our lower bound applies to all exactly consistent algorithms, and we give a different matching policy.

## The queue and the forecast

A slot contains a list of arriving packets, followed by one service if the queue is nonempty. The next slot is unknown. Each packet has a positive value and takes one place. Each admission is immediate, subject to capacity $B$. The switch may discard resident packets, including at the end of the arrival phase. The first remaining packet is sent. There is no reordering. This is the preemptive convention of [2, ArrivalStep], with the additional online requirement that admission choices see only the arrivals so far. We use either of two endings.

* In a **drained** stream, allow $B$ empty slots after the arrivals to send anything left. Pad either stream with more empty slots if necessary to compare them on a common horizon.
* With a **hard stop**, the final slot $T$ is known and unsent packets earn nothing.

The switch sees a forecast of the arrival stream before starting. We compare the actual value earned, $L$, to the offline maximum $O$ on that same actual stream. Exact consistency means $L=O$ whenever the entire forecast is correct. The robustness ratio is the least $r$ guaranteeing $O\le rL$ for all inputs and forecasts. For a randomized rule use its expected reward against fixed streams.

**Theorem.** The optimal robustness ratio under exact consistency is $B$ with either ending. In fact a single deterministic policy for each ending satisfies
$$
 O\le rL+(B-r)V \tag{1}
$$
if actual packet values are at most $V$ and
$$
 \begin{cases}
 2-1/B\le r\le B &\text{with a final drain},\\
 2\le r\le B &\text{with a hard stop and } B\ge2 .
 \end{cases}
$$
For each stated $r$ no smaller additive allowance works uniformly for exactly consistent policies. At $B=1$ always serving the largest arrival is optimal. The policy does not use $V$.

Prior work on ordinary competitive performance includes Englert and Westermann [3]. Hsieh and Liang [1] study simultaneous perfect consistency, smoothness and robustness. The Lean project [2] documents, among other problems, why a virtual baseline can earn more on a prefix than a globally optimal forecast schedule even with perfect advice. We do not rely on the disputed prefix comparison or on the identity of any baseline. Our result concerns the price of exact consistency, without a smoothness requirement.

## The unavoidable loss

Let $0<\epsilon<V/3$. The common first batch has $B-1$ packets of value $V-2\epsilon$, followed by one of value $V-\epsilon$. Predict $B$ packets of value $V$ in slot two. There are no further arrivals. Use a final drain or $T=B+1$.

The unique optimal first transmission by value is the last packet of the first batch. One can then send the full second batch, and any cheaper first transmission cannot catch up. Exact consistency forces this action, almost surely even for a randomized rule. By FIFO it discards all predecessors.

Now replace the second batch by $B$ packets of value $\epsilon$. The first decision cannot change. The offline optimum can keep the first batch. Thus
$$
 O\ge BV-(2B-1)\epsilon,\qquad L\le V+(B-1)\epsilon .
$$
Letting $\epsilon$ tend to zero proves the strict ratio lower bound and the additive lower bound in (1). Taking $\epsilon=1$ and $V\to\infty$ forces the same ratio with both rewards diverging. This last conclusion requires the absence of a common value cap. With a fixed cap the additive term in (1) vanishes relative to a growing reward.

## A policy that can change course

For any feasible set of transmitted packets it is feasible to admit just that set and serve in FIFO order as early as possible. Removing packets that would be discarded only frees space. Earlier transmissions of the retained subsequence also only free space. Compute an offline optimal set $S$ for the forecast and use this early schedule. No running time bound is needed.

At slot $t$ use effective capacity $c=B$ in the drained model and $c=\min(B,T-t+1)$ at a hard stop. While the forecast has matched, start the slot with just the unsent members of $S$ that arrived earlier. Process arrivals one by one, retaining the $c$ largest values among this initial queue and the arrivals so far. Break ties in favor of planned packets, which can be recognized by their arrival slots and indices. Retaining the largest means keeping the original order, evicting a minimum when necessary.

If the entire slot still matches, discard the remaining packets outside $S$ and serve its first available packet. On the first mismatch, even one detected at the end of a batch, **keep** the current largest-value queue and serve its head. Continue the same largest-value retention and head service forever after. In particular the fallback in the first mismatched slot works as if begun at the **start** of that slot. Ties anywhere in this fallback are harmless.

### Why a planned packet is never lost before a mismatch

Consider the still untransmitted planned packets already available during the arrival phase of a matching slot. There are at most $c$ since they all have to fit and be served. No newly arrived unselected packet of strictly larger value than one of these packets can exist. Otherwise replace the lower-valued planned packet by this new one in the forecast solution. The removed packet had no service before this slot, so no earlier service changes. All packets of the current batch arrive before service. After admissions, the number to be served is unchanged, so subsequent queue lengths remain feasible. FIFO may change the order of which selected packet gets which later service, but the complete selected set still goes through. This is a strict improvement. The argument applies to each matching partial batch. The tie rule therefore protects all of $S$. This proves consistency and justifies the initial state for the switch.

## Two estimates on the matching prefix

Cut just before the first mismatched slot. If no mismatch occurs the theorem follows from consistency. Write $A$ for the reward already earned and $W$ for the pending planned value at the cut. Split the comparator reward as $O=P+Q$ by **arrival** before or after the cut, regardless of service times. We prove
$$
 P\le BA+W,\qquad P\le A+W+(B-1)V . \tag{2}
$$

For the second inequality, at most $B-1$ packets counted by $P$ are still unsent at the cut. A forecast solution could take the comparator's pre-cut transmissions alone, then all of $S$ arriving from the cut onward. The second set is feasible from an empty queue since it was feasible with earlier traffic present. Optimality of $S$ proves the estimate.

For the first inequality, fix a threshold $u>0$ and call a packet high if its value is at least $u$. Count matching-prefix slots in blocks, starting with an empty planned queue and ending whenever that queue empties after a service. The last block may be truncated by the cut.

In one block let $j$ be the last slot containing a high arrival outside $S$, if one exists. Every service from the start of the block through $j$ is high. Indeed, a lower-valued service in slot $i\le j$ could be deleted from $S$ and the omitted high inserted at $j$. Before $i$ no service changes. From $i$ through $j-1$ the old schedule always had a nonempty queue **after** service. It can advance the next packet each time, keeping one less resident. At $j$ the insertion restores the count. All capacities and the final deadline are respected. An idle service with an omitted high arrival could simply have sent it. This contradicts optimality.

Through $j$, the comparator can take at most $B$ arrivals per slot, all covered by charging $B$ per high service there. After $j$ every high arrival belongs to $S$, hence is sent later in the block or pending at the cut. This latter argument covers the entire block if there is no $j$. Summing blocks gives the first inequality of (2) for high packet counts. Integrate over $u$, using that the integral of the high indicator of a packet equals its value, to get (2).

## Paying for the pending queue

Let $F$ be the fallback reward and put $r_0=2-1/B$ with a final drain and $r_0=2$ at a hard stop. We show
$$
 W+Q\le r_0 F . \tag{3}
$$
It matters here that the pending queue is retained. We again count high packets at a fixed threshold and integrate.

Call a fallback slot saturated if the retained queue before service has $c$ high packets. A saturated slot $s$ forces high service throughout $[s,s+B-1]$ clipped to the horizon. Lower arrivals cannot pass retained high packets. Any evicted high can only be replaced while the effective capacity is filled by highs. This argument includes shrinking the effective capacity near a hard stop, since the previous service already freed one place.

Merge touching or overlapping forced intervals into components. In one component let $s,t$ be its first and last saturated slots. Its length $w$ is $t-s+B$ with a drain and $\min(t-s+B,T-s+1)$ with a hard stop. Every slot in it sends high. Count the high packets charged by the left side of (3) as follows.

1. Comparator packets arriving in $[s,t]$ number at most $w$. There are $t-s$ service opportunities before the end of the arrivals at $t$, then at most $B$ resident packets. The horizon also bounds the total.
2. Previously arrived packets in the fallback queue just before $s$ number at most $B-1$, including any from $W$. At a hard stop they also number at most $T-s+1$, by the effective capacity rule or feasibility of the forecast if $s$ starts the fallback.
3. Every remaining charged packet is sent by the fallback in a slot outside the components, and distinct packets have distinct transmissions. Two cases. First suppose the fallback never sends the charged packet. Nothing is left pending at the end, by the final drain or by the effective capacity rule at a hard stop. So the packet was dropped, on admission or by a later eviction, in some slot $\sigma$. Our rule keeps the $c$ most valuable packets, so dropping a high packet means the $c$ retained ones are all high, that is, $\sigma$ is saturated and belongs to a component with first and last saturated slots $s\le\sigma\le t$. The packet arrived in $[s,\sigma]$, which is group 1, or earlier, in which case it sat in the queue from its arrival through $\sigma$ and in particular just before $s$, which is group 2. Packets counted by $W$ arrived before the cut, so when dropped they belong to group 2. Now suppose the fallback sends the charged packet inside the window of a component. It cannot have arrived after $t$. No slot in $(t,t+B-1]$ is saturated, since its forced interval would overlap $[t,t+B-1]$ and merge into the same component, so no high packet is evicted there, and the $c$ high packets held at $t$ take the $c$ remaining services of the window in order. Hence it arrived in $[s,t]$ or sat in the queue just before $s$, and groups 1 and 2 already count it. What is left is sent outside the components, one service per packet, and the fallback reward $F$ counts every such service.

The first two groups cost at most $w+B-1\le(2-1/B)w$ with a drain, since $w\ge B$. With a hard stop they cost at most $2w$. Overcounting an earlier charge can only increase this upper bound. This proves (3).

Finally $L=A+F$. For $r_0\le r\le B$, (2) and (3) give
$$
 O-rL\le\min\{(B-r)A,\ (B-1)V-(r-1)A\}\le(B-r)V .
$$
Use the first branch for $A\le V$ and the second otherwise. At $r=B$ no cap is needed. This completes the proof.

## Reproduction and limits

The replay computes an independent optimum by enumerating every legal ordered subqueue at each step. It compares every pair of actual and predicted three-slot streams over eight batches, for capacities two and three and both endings. The 1,048,576 comparisons include ties, missing batches, partial matches, and forecasts whose chosen sets differ across futures. All obeyed consistency and (1) at both endpoints. It also checks the forcing example for capacities two through seven with a million-to-one value scale. Lean checks the block arithmetic, both component bounds, the sharp additive envelope and the forcing loss inequality. The changes of schedule and queue-order arguments are on paper.

The policy needs an offline optimizer for the forecast. It can stop using useful advice after one harmless discrepancy. It makes no promise of continuity in prediction error. The finite hard-stop claim assumes the horizon is known and the same for both streams. Other conventions on when a resident can be discarded may require a different policy.

## References

1. W.-H. Hsieh and Y.-C. Liang, [Asymptotically Robust Learning-Augmented Algorithms for Preemptive FIFO Buffer Management](https://arxiv.org/abs/2604.26349v1), 2026, §§2, 3 and 5.
2. Google DeepMind, [formalization and counterexamples for arXiv:2604.26349v1](https://github.com/google-deepmind/formal-papers-2026/tree/f9d1bd914e884d4f49573abc7aa3f2ba82fec413/arxiv/2604.26349). See the README and [arrival rules](https://github.com/google-deepmind/formal-papers-2026/blob/f9d1bd914e884d4f49573abc7aa3f2ba82fec413/arxiv/2604.26349/Papers/arxiv_2604_26349/Defs.lean).
3. M. Englert and M. Westermann, [Lower and Upper Bounds on FIFO Buffer Management in QoS Switches](https://doi.org/10.1007/s00453-008-9236-5), *Algorithmica* **53** (2009), 523–548.
