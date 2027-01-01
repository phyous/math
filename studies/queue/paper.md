## Abstract

For preemptive first-in, first-out service with room for $B$ packets, exact optimality whenever the forecast is right costs a sharp worst-case factor $B$. Randomization in expectation cannot improve it. We give a policy attaining this factor even when required to be optimal on every stream sharing the forecast's optimal packet set. The policy tests whether *any* continuation can still justify that set. A buffer of marginal values and a single order statistic of the unseen forecast suffice. It also attains the sharp additive allowance $(B-r)V$ for values capped by $V$ at every $2-1/B\le r\le B$ with a final drain, with a version for a known hard stop.

These results answer the strict-consistency lower-bound question in Hsieh and Liang [1, §5]. We also determine the exact worst-case ratio at every value of their unnormalized output error. Normalizing by the actual optimum does not remove the jump. When packet identities allow arrival times to change, the sharp limiting ratio just above zero relative error is $2-1/B$ with a drain. The same policy attains both bounds. We give a separate deterministic obstruction for packets whose arrival times must match.

## 1. The queue and the question

A slot has a list of arrivals followed by one service if the queue is nonempty. Each packet has a unique identity in its stream, a positive value and unit size. If zero values are allowed as in [2], ignore them in both streams. This leaves the optima and the error contributions of the chosen sets unchanged. We see arrivals one at a time. Admission is immediate subject to capacity $B\ge1$. The switch can discard residents, including at the end of the arrival list. It sends the first remaining packet. It cannot reorder or recover discarded packets. This follows the preemption convention of [2, ArrivalStep] with the online requirement that no decision uses unobserved actual arrivals. We distinguish two endings.

* A **drain** lets the switch clear its queue after all arrivals. We can pad with $B$ empty slots.
* A **hard stop** fixes the last slot $T$ in advance for both streams. Anything left unsent earns nothing.

The switch receives a forecast before starting. Let $L$ be the total actual value it sends and $O$ the optimal offline total on the same actual stream. Exact consistency means $L=O$ on a correct forecast. A robust factor $r$ means $O\le rL$ for *every* forecast and actual stream. For randomized policies take expected reward against fixed streams.

Fix one optimal transmitted set $S$ for the forecast and one $S^*$ for the actual stream, with arbitrary deterministic tie choices. A match of packets means the same identity and value. Definition 6 of [1] uses packet sets. We adopt the explicit packet convention of [2, Packet and predictionError], in which a packet has an identifier and value and the arrival slot belongs to the stream. Thus a matching packet can change slots. We also address the alternative in which a match requires the same arrival slot. The output error is
$$
 \eta=\sum_{p\in S\triangle S^*}v(p).
$$
Our positive statements at zero error hold whenever $S$ is an optimal set on the actual stream, regardless of how an optimizer breaks ties.

**Theorem 1.** With either ending the optimal robust factor under exact consistency is $B$. One deterministic policy for each ending is optimal at $\eta=0$ and satisfies
$$
 O\le r L+(B-r)V,\qquad
 r_0\le r\le B,\qquad
 r_0=
 \begin{cases}
  2-1/B &\text{with a drain},\\
  2 &\text{at a hard stop}
 \end{cases}                                                   \tag{1}
$$
whenever actual values are bounded by $V$ and $B\ge2$. The policy does not use $V$. For each indicated $r$, no smaller uniform additive allowance is possible under exact consistency, even in expectation. For $B=1$ always sending a largest arrival is optimal.

**Theorem 2.** Under exact consistency, the simultaneous best worst-case ratio as a function of raw error is $1$ at zero and $B$ at every positive error. Even at arbitrarily small positive *relative* error $\eta/O$, the ratio can approach at least $2-1/B$ for $B\ge2$ when packets can move. That lower bound is sharp with a drain. Both impossibilities hold also for randomized policies in expectation.

Even if matching requires the same arrival slot, at $B=2$ a deterministic, exactly consistent, $2$-robust policy satisfying $O\le L+c\eta$ must have $c\ge3/2$. This obstruction holds along instances with $\eta/O\to0$.

The unbounded-value robust lower bound persists as both rewards diverge. With fixed $V$ the additive allowance in (1) vanishes relative to growing rewards. These two regimes have different meanings.

**Prior work.** Kesselman et al. [3] already proved the drained Greedy factor $2-1/B$ without advice, after converting capacity conventions. Their §5 gives the offline matroid structure and efficient optimization. Section 6 below identifies precisely the part of the fallback estimate supplied by [3]. Our results concern the extra constraint of exact consistency, its sharp cost and the decision to abandon advice. Hsieh and Liang [1] ask the lower-bound question. A subsequent formalization by Google DeepMind [2] reports that the four headline claims in §4 of [1] fail as stated for every capacity at least two. These are Theorems 11, 12 and 14 and Corollary 15 of [1], numbered Theorems 3–5 and Corollary 1 in [2]. The formalization also gives bounded-value repairs for their switching framework. The earlier work of Liang, Stein and Wei [5, §2] permits choosing an available job subject to its individual deadline. That freedom would remove the forced FIFO order used here. None of our arguments uses the disputed claims or assumes a forecast-optimal schedule has outperformed a baseline on every prefix.

## 2. What exact consistency forces

Choose $0<e<V/3$. A first slot contains $B-1$ packets of value $V-2e$ followed by one worth $V-e$. Predict $B$ new packets of value $V$ in slot two, with no later arrivals. Allow a drain or take $T=B+1$.

A correct forecast requires sending the last packet first. One can then send all of the second batch. A cheaper first service cannot catch up, since at most $B$ more packets can earn value. Even a randomized exactly consistent rule must take the forced action almost surely. All predecessors have to be discarded.

Instead let the second batch consist of $B$ new packets of value $e$. The first decision cannot change. The comparator can keep the first batch, giving
$$
 O\ge BV-(2B-1)e,\qquad V-e\le L\le V+(B-1)e.                    \tag{2}
$$
Taking $e\downarrow0$ proves both lower bounds in Theorem 1. Taking $e=1$ and $V\to\infty$ gives the ratio with both rewards diverging.

For Theorem 2 the optimal actual set includes the whole first batch and one cheap packet. The forecast optimum includes the last first-batch packet and the whole valuable second batch. The raw error is positive and unchanged by the choice among equal cheap packets. Scale all values by the same positive factor to set $\eta$ to *any* prescribed positive number. Every scaled instance has the same forced decision and the same ratio bound from (2). This argument does not assume scale invariance of the policy. The upper side follows from Theorem 1.

## 3. A prefix test for the promised packet set

For any feasible transmitted set we can admit just that set and send in FIFO order as early as possible. Removing packets that would be discarded only frees space. At each slot the earliest schedule has the smallest unsent count among schedules selecting the same arrivals. These statements also hold when a selected prefix set can leave some packets pending.

After a prefix, let $H(p)$ be the largest total value of a subset of the arrivals so far that can be selected with at most $p$ packets still pending. These packets count at full value in $H$. For now impose only the buffer constraint within the prefix, with $0\le p\le B-1$. Initially all $H(p)=0$. In a slot write $D(j)$ for the sum of the $j$ largest arrival values, padding by zeros. Then
$$
 H_{\rm new}(p)=\max_{0\le i\le\min(B-1,p+1)}
       \{H(i)+D(p+1-i)\}.                                       \tag{3}
$$
Indeed, before the slot's service at most $p+1$ selected packets can be waiting. Every term is attainable by combining two such sets. Conversely the old pending count of any early schedule is one of the indices in (3).

There is a simple representation
$$
 H(p)=G+\sum_{j=1}^p u_j,\qquad u_1\ge\dots\ge u_{B-1}\ge0.     \tag{4}
$$
To update, merge the old marginal values $u$ and the new arrivals. Retain the top $B$, credit the largest to $G$ and let the rest be the new $u$, padding with zeros. Equation (3) is exactly the sum of the largest $p+1$ merged entries plus the old $G$, proving (4). This is a computation on values, never a reordering of the physical queue. To recover an optimal set for the forecast keep the identities credited by this computation. They were retained until credit, so admitting just those identities and serving them in FIFO order is feasible by the same count argument. At a hard stop the credited total is $H(0)$. With a drain include the clearing slots.

Call the forecast-set members **marked**. At the cut after a slot, write $b$ for the pending count of the early schedule selecting all observed marks, $D$ for their total value including pending marks, $n$ for the number of unseen marks and $h$ for the remaining number of slots. Use $h=\infty$ with a drain. A marked identity seen with a changed value makes the set impossible. Also reject infeasibility of the early schedule or $b+n>h$. Put
$$
 c=\min(B,h),\quad m=\min(B-1,h),\quad k=\min(n,c-b),\qquad
 p_0=\min(m,c-k).
$$
Then $b\le p_0$. Let $w_1\ge\cdots\ge w_n$ be the unseen marked values.

**Lemma 3.** Some continuation of this prefix makes $S$ an optimal transmitted set if and only if
$$
 H(p_0)=D,\qquad
 u_{p_0+1}\le w_k\quad\text{if }p_0<m.                         \tag{5}
$$
The second test occurs only for $k>0$. Future marked arrivals may be placed freely in this existence test. If the forecast model specifies their times, we can still use (5) as a test allowing extra freedom.

**Proof.** It is enough to consider futures consisting solely of the unseen marks. Deleting unselected future arrivals preserves optimality. One particular future puts the $k$ largest unseen marks in the very next slot and the rest one per slot thereafter. When $n=0$ there are no new arrivals. This placement fits. If $n>k$ then $c=B$ and $k=B-b$, and there are enough slots by $b+n\le h$.

For $0\le p\le m$, let $d=(p+k-c)_+$ and let $R(d)$ be the sum of the smallest $d$ among the first $k$ values, with $R(0)=0$. The necessary and sufficient comparisons are
$$
 H(p)\le D+R(d)\qquad(0\le p\le m).                            \tag{6}
$$
They suffice for the particular future. A competing early schedule leaving $p$ packets pending as part of its ultimate transmitted set must omit at least $d$ of the next batch because of capacity or the remaining service count. Its loss on those marks is at least $R(d)$.

For necessity, suppose a placement makes $S$ optimal. Take the prefix set attaining $H(p)$ and carry at most $p$ of it. From the *first* $k$ future marks in this placement, drop the $d$ least valuable and keep all other future marks. The loss is at most $R(d)$ by order statistics. Through the first $k$ arrivals the total of carried packets and new admissions is at most $p+k-d\le c$. If more arrivals follow, then $p-d\le b$. To check capacity thereafter, for any slot count $j\ge1$ let $N_j$ be the number of future arrivals through that slot in the placement of $S$. The bounds involving the carry-in are $b+N_j\le B+j-1$ and at a hard stop $b+n\le h$. After all $d$ deletions these remain true with $p$ in place of $b$ and the reduced arrival counts. Bounds on intervals strictly within the suffix can only improve. These inequalities suffice by the early queue recurrence $q_{\rm next}=(q+\text{arrivals}-1)_+$, expanded back to the most recent empty queue or the cut. Thus the competitor is feasible. Its reward cannot exceed that of $S$, proving (6).

For $p\le p_0$, (6) reduces to $H(p_0)\le D$, with equality forced by $H(b)\ge D$. Beyond $p_0$, the successive increments on the left decrease while those on the right increase, starting at $w_k$. Comparing the very first increment is necessary and sufficient. This gives (5). $\square$

## 4. The online policy

Use effective capacity $c_t=B$ with a drain and $c_t=\min(B,T-t+1)$ at a hard stop. Compute $S$ once. Until switching, begin each slot with just the outstanding earlier marks. During arrivals, keep the $c_t$ largest values seen in this slot or present initially, favoring marks at ties. This is incremental. Evict a lowest-priority packet when needed, always keeping the FIFO order of survivors.

After the batch evaluate Lemma 3, including its feasibility checks.

* On success discard remaining unmarked packets and serve the head if present.
* On the first failure retain the largest-value queue as it stands and serve the head if present. From then on use the same largest-value retention and head service without further tests.

Thus the fallback starts as if selected at the *beginning* of the first failing slot, even when failure is only visible at its end. The previous service has already made room for any unit decrease in effective capacity.

Why is the early schedule physically available on passing slots? In a witnessing optimum from Lemma 3, replace any pending marked packet by a higher unmarked arrival in this batch. No earlier service changes, capacity remains feasible and after the batch the selected count is unchanged. The order of later services can change without changing the selected set's feasibility. This strict improvement would contradict optimality. Thus every unmarked arrival is worth at most every mark present for selection at service. Their total marked count fits $c_t$, and the tie rule protects them through every partial batch. This proves the assertion inductively. The policy actually earns $O$ whenever $S$ is an actual optimal set. Every prefix then has the true continuation as a witness. With a drain, continue to allow arbitrary futures in the test even during the last clearing slots. Section 5 shows why no explicit notice of the end is needed.

For implementation, maintain (4) in an ordered tree with subtree sums and counts, the unseen marks by value and their identities in dictionaries, and the real queue with a priority index. The arithmetic and comparison cost after computing $S$ is $O(\log(2+B)+\log(2+|S|))$ per arrival and per slot, amortized. Each deletion of an unmarked resident can be charged to its admission. The space bound is $O(B+|S|)$. These counts concern exact comparisons and arithmetic.

## 5. Comparing a prefix with an arbitrary optimum

Cut immediately before the first failed slot. Write $A$ for the reward already sent, $W$ for the pending marked value and $b$ for its packet count. Split $O=P+Q$ by *arrival*, with $P$ from before the cut and $Q$ from the cut onward, regardless of service dates. We claim
$$
 P\le A+W+(B-1-b)\min(A,V).                                    \tag{7}
$$
In particular $P\le BA+W$ and $P\le A+W+(B-1)V$.

By (5), $H(b)=A+W$. This also holds for the empty prefix. Every unmarked arrival in the prefix was worth at most the marked transmission in its slot. Indeed the replacement argument in §4 applies if a mark was served. An unmarked arrival could itself have been served in an otherwise idle slot. Thus such an arrival is worth at most $A$. Every transmitted mark is also worth at most $A$. Consequently there are at most $b$ packets in the entire prefix worth more than $A$. All the virtual marginal values are actual packet values or zero. In particular those beyond the first $b$ are bounded by both $V$ and $A$. The comparator's prefix selection is feasible with at most $B-1$ pending packets, so $P\le H(B-1)$ proves (7).

In a hard-stop stream with no failed slot, at the end (5) gives $H(0)=A=O$. For a drain with no failure, the last $B$ empty slots leave an empty real and virtual queue, so $H(0)=A=O$ there too. This justifies the no-notification convention above.

## 6. The fallback and the allowance

Let $F$ be the fallback reward. The needed estimate is
$$
 W+Q\le r_0 F.                                                 \tag{8}
$$

**Credit for the drained case.** Kesselman et al. [3, §§2–3.1, Theorem 3.5 and Appendix A] use a capacity $B-1$ *after* service, permitting temporary excess during selection. They keep the top $B$ including the service packet, with arbitrary ties. This is implementable by incremental admission. The ordinary Greedy ratio in their convention is exactly $2-1/B$ in ours. Even (8) with pending packets follows by adding an artificial prefix. First supply $b+1$ packets worth $\delta$ each. Then supply the $b$ pending packets one per slot in their order. Greedy sends only the cheap packets, leaving exactly the required initial queue. A comparator can send the pending packets immediately as they arrive and start the suffix empty, where it can take all the packets counted in $Q$. Apply their bound and let $\delta\downarrow0$.

Here is a self-contained verification covering both endings. Fix a threshold $u>0$ and call packets of value at least $u$ high. A saturated slot has $c_t$ high packets after retention and before service. Such a slot $s$ forces high service throughout $[s,s+B-1]$, clipped to the hard stop. Lower packets cannot pass retained highs, and replacing a high requires the effective capacity to be filled with highs.

Merge touching or overlapping forced intervals into components. In a component let $s,t$ be its first and last saturated slots. Its length $w$ is $t-s+B$ with a drain and $\min(t-s+B,T-s+1)$ at a hard stop. Every slot in it sends high.

* Charge the high packets selected by the comparator that arrive in $[s,t]$. There are at most $w$, from the $t-s$ earlier service opportunities and the $c_t$ places at the end of arrivals in slot $t$.
* Also charge relevant high packets already in the fallback queue before $s$, including any from $W$. There are at most $B-1$, and at most $T-s+1$ at a hard stop, since the last service already freed a place or the forecast witness guaranteed feasibility.
* Every remaining relevant high packet is served outside these components. If it was dropped, on admission or later, that slot was saturated. So the packet either arrived since the start of the containing component or was pending there already. If it was sent inside a component, it cannot have arrived after $t$. No later slot in that component is saturated. Thus no high packet is evicted in the final part, and the high packets held at $t$ take all its remaining services in order. In both cases one of the first two charges already covers the packet.

The first two groups cost at most $w+B-1\le(2-1/B)w$ with a drain, since $w\ge B$. At a hard stop the cost is at most $2w$. Repeated charges only enlarge this upper bound. Outside the components the residual packets use separate services. Integrate the count inequality over thresholds to obtain (8).

Combining (7) and (8) with $L=A+F$ yields the slightly stronger estimate
$$
 O-rL\le (B-1-b)\min(A,V)-(r-1)A\le (B-b-r)_+V.                \tag{9}
$$
To get the last inequality consider $A\le V$ and $A\ge V$ separately. Equation (1) follows. Taking $r=B$ requires no prior value cap. In particular, if the cut leaves the full $B-1$ pending, the additive term already disappears at $r_0$. The lower bound in §2 establishes sharpness of the *uniform* allowance.

## 7. How a better advice-free algorithm transfers

The range of multipliers in (1) is sufficient. Its lower endpoint is not asserted optimal. Here are two links to the ordinary online problem. The first is useful if a stronger ordinary guarantee is available for the chosen ending and admission model.

**Proposition 4.** Let $B\ge 2$. Suppose an advice-free rule is strictly $\beta$-competitive with $1\le\beta\le r_0$. For any $1\le r\le B$ with
$$
 \theta=\frac{r-1}{B-1},\qquad
 \theta r_0+(1-\theta)\beta\le r,                            \tag{10}
$$
there is one randomized, exactly consistent rule satisfying (1) in expectation at every multiplier in $[r,B]$. It is still optimal at zero error.

**Proof.** With probability $\theta r_0/r$ use the fallback of §6. Otherwise start the advice-free rule in the first failed slot. Feed it the retained top $c_t$ packets **as one new input batch**, including old packets in their order. Its chosen subqueue can be implemented by deletions before service. Subsequent arrivals are supplied normally. This truncated stream has optimum at least $\max(W,Q)$. It can match the pending packet total by taking the same number of largest packets in the new batch and ignoring later slots. It can separately match the comparator's suffix selection by substituting top packets in that batch for its first-slot admissions, then retaining its later selected set. These substitutions at identical or earlier availability preserve feasibility by counts. Thus this branch earns at least $\max(W,Q)/\beta$ in expectation. It is important that the first failed slot is simulated only on what is still available.

By (8) and (10) the combined expected suffix reward $F'$ satisfies
$$
 rF'\ge\theta(W+Q)+(1-\theta)\max(W,Q).
$$
This implies $BF'\ge W+Q$ since $B(1+\theta)\ge2r$. It also gives $rF'\ge Q+\theta W$. Consequently the robust bound follows from $P\le BA+W$, and (7) gives
$$
 O-r(A+F')\le\big[(1-\theta)b+(B-b-r)_+\big]V\le(B-r)V.
$$
For the final step use $(1-\theta)(B-1)=B-r$ and $0\le b\le B-1$. Interpolate the two endpoint inequalities in the multiplier. $\square$

Conversely a uniform sharp allowance at $r$ for a fixed ceiling implies an ordinary strictly $r$-competitive rule for that ceiling and ending. Insert the forcing batch of §2 before an arbitrary suffix, with enough empty slots to reset both queues. The prediction still calls for the valuable second batch and is otherwise independent of the suffix. The comparator gets $BV-(2B-1)e$ before the suffix, the policy gets $V-e$. Subtract these rewards from the alleged guarantee. The resulting advice-free suffix rule satisfies $Q\le rF+(2B-1-r)e$. As $e\downarrow0$, take a limit point of these policies in the product of the finite action simplexes over histories, including the policy's own past actions. Compactness applies also to arbitrary real values. The reward on each fixed finite stream uses finitely many coordinates and is continuous. This gives the strict bound. For deterministic rules restrict to the finite pure actions. The construction preserves the given horizon convention.

## 8. Error relative to the value of the stream

### An exact jump with a drain

The raw-error argument in §2 allows unrestricted scaling. The following obstruction keeps **all values bounded by one** while $\eta/O$ tends to zero.

For $B\ge2$ use $B-1$ opening slots. At the start of the first, give $B-1$ cheap packets of value $e$, where $0<e<1$. Next give one unit-valued packet in each opening slot, including that first slot. Forecast $B-1$ empty slots, then a batch of $B$ more unit packets. Allow a drain or take $T=3B-2$. In the actual input move just the last batch to slot $B$. All packets retain identity and value.

The forecast can send everything. Thus exact consistency forces service of one cheap packet in each opening slot almost surely. The early service order is FIFO and no packet can be sacrificed. On the actual input the opening observations are identical. After them at most $B$ more packets can earn anything, because all remaining arrivals form one batch. In contrast a comparator can take a unit packet in every opening slot and the entire final batch. These are the unique optimal packets, since there are only $2B-1$ earning opportunities. Thus
$$
 O=2B-1,\qquad L\le B+(B-1)e,\qquad \eta=(B-1)e.              \tag{11}
$$
The example needs no robustness assumption. A positive false-positive error tending to zero forces a ratio at least $2-1/B$ in the limit even though there are **no false negatives**.

Our policy also satisfies
$$
 O\le r_0 L + \sum_{p\in S^*\setminus S}v(p)\le r_0 L+\eta.          \tag{12}
$$
Indeed every packet counted in $P$ that is marked contributes to $A+W$. Use (8) for $W+Q$ and $A\le r_0A$. If no switch occurs the conclusion is immediate. For a drain, (11) and (12) prove that the limit, as $x\downarrow0$, of the worst-case ratio over $0<\eta/O\le x$ is optimally $2-1/B$. The very same rule has ratio one at zero and obeys the sharp uniform allowance in Theorem 1. At a hard stop the two arguments bound the optimal right limit between $2-1/B$ and $2$.

### Even when matching packets must keep their slots

If the arrival slot is part of the identity, moving the last batch is no longer a small error. The following lower bound preserves every common packet's slot and position within it. It uses two successive constraints on a deterministic rule. Set $B=2$, choose $0<e<1/10$ and let
$$
 M=2-3e,\qquad d=1-6e,\qquad K>H>M+d .
$$
Use the forecast
$$
 ((e,1),\ \varnothing,\ (H-d,H),\ (K,K),\ \varnothing).
$$
Take five slots with a hard stop or allow a drain. The optimal forecast sends $e,1,H,K,K$. Both initial packets can be sent, the third slot cannot earn more than $H$, and from the fourth onward only two packets can still earn anything. The first service is forced.

Introduce $(1,M)$ at slot two while otherwise following the forecast. This second value-one packet is new. At slot two the rule cannot send $M$. On a completion with all later slots empty this earns at most $e+M$, whereas sending the last initial packet then both new packets earns $2+M>2(e+M)$. Slot two therefore earns at most one.

At slot three the rule cannot send $H$. On a completion with all later slots empty this earns at most $e+1+H$, whereas the comparator can send $1,M,H-d,H$, worth $1+M+2H-d>2(e+1+H)$. Both completions have the same forecast and observations up to the decision tested. Determinism matters for these implications.

On the actual stream, slot three earns at most $H-d$, and slots from the fourth onward earn at most $2K$. The unique optimal transmitted set attains $O=1+M+H+2K$ by taking the maximum in each of the first three slots, then both $K$s. The two optimal sets differ just by the packets of values $e$ and $M$. Thus
$$
 \frac{O-L}{\eta}\ge\frac{M+d-e}{e+M}=\frac{3-10e}{2-2e}\longrightarrow\frac32.
$$
We can take $H,K$ diverging to get the same obstruction at vanishing relative error $\eta/O$. The optimal coefficient and the effect of randomization in this fixed-slot problem remain open here.

## 9. Reproduction and limits

The replay compares a separate exhaustive offline schedule optimizer with both the policy and the marginal-value computation on 1,048,576 pairs of three-slot streams, capacities two and three, both endings. It checks exact zero-error performance, the robust and additive endpoints, movable packet identities, the feasibility test against enumeration of future placements, the forcing construction and both normalized-error probes. Lean covers the scalar parts of the prefix and saturation arguments, the continuation certificate, the allowance, the mixture inequalities of §7 and the obstruction in §8. The online strategy, the interpretation of the marginal-value recurrence and the choice of a witnessing continuation are written proofs.

The queue policy trusts advice until it is inconsistent with **every** completion. It can still abandon the advice permanently after one meaningful error. The raw-error bound deliberately includes a jump at zero. The packet identities, allowance for end-of-batch deletions and horizon convention are part of the model.

## References

1. W.-H. Hsieh and Y.-C. Liang, [Asymptotically Robust Learning-Augmented Algorithms for Preemptive FIFO Buffer Management](https://arxiv.org/abs/2604.26349v1), 29 April 2026, §§2–3 and 5.
2. Google DeepMind, [formalization and counterexamples for arXiv:2604.26349v1](https://github.com/google-deepmind/formal-papers-2026/tree/f9d1bd914e884d4f49573abc7aa3f2ba82fec413/arxiv/2604.26349), README and [Defs.lean](https://github.com/google-deepmind/formal-papers-2026/blob/f9d1bd914e884d4f49573abc7aa3f2ba82fec413/arxiv/2604.26349/Papers/arxiv_2604_26349/Defs.lean#L215-L225).
3. A. Kesselman, Z. Lotker, Y. Mansour, B. Patt-Shamir, B. Schieber and M. Sviridenko, [Buffer Overflow Management in QoS Switches](https://www.cs.tau.ac.il/~mansour/papers/01-stoc.ps), [authors' manuscript listed under STOC 2001](https://www.cs.tau.ac.il/~mansour/pub-tmp.htm), §§2, 3.1, 5 and Appendix A. [Journal version](https://doi.org/10.1137/S0097539701399666), *SIAM Journal on Computing* **33** (2004), 563–583.
4. M. Englert and M. Westermann, [Lower and Upper Bounds on FIFO Buffer Management in QoS Switches](https://doi.org/10.1007/s00453-008-9236-5), *Algorithmica* **53** (2009), 523–548. For background on stronger ordinary algorithms. Proposition 4 in this study uses only its explicitly stated hypothesis.
5. Y.-C. Liang, C. Stein and H.-T. Wei, [Learning-Augmented Online Packet Scheduling with Deadlines](https://arxiv.org/abs/2305.07164v2), §2, February 2024 revision.
