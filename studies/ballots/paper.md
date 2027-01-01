## Abstract

Consider an election in which each voter approves a set of candidates. Can one score a committee just by the list of counts of approved winners, yet always explain every winning committee by equal voter budgets and a common price per seat? We prove the negative conjecture of Peters and Skowron, even for two seats and even for a score that treats all voter labels differently. We also quantify the loss. If the supporters of a losing candidate may retain at most $\alpha$ times a seat price, the best possible worst-case $\alpha$ is $k/2+O(1)$ for $k$ seats. We determine the exact optimum for every odd size and for two seats, and at every size within the class of nonnegative nonincreasing Thiele weights. The proof combines an extremal choice of a labeled count vector with a tight payment cut. A separate construction works with only two approvers per candidate. For two seats we also prove that a priceable Pareto optimum always exists if the rule can use the full ballots.

## 1. Which information has been lost?

Suppose two voters each approve one winner. They could have paid for two different winners or they could both be financing the same person. The representation counts hide this difference. An election rule can respond by choosing other counts. The question is whether it can always escape the problem that way.

Let $N$ be a finite set of voters and $C$ a finite set of candidates. Each $i$ approves $A_i\subseteq C$. Write $N(c)$ for the voters approving $c$, and $N(T)$ for their union over $c\in T$. Assume every candidate has an approver and $1\le k\le |C|$. We elect exactly $k$ candidates. A **welfarist** rule returns all maximizers of

$$
g(x(W)),\qquad x_i(W)=|A_i\cap W|,\qquad |W|=k.
$$

The real-valued function $g$ may depend on the elector and candidate sets and $k$, but its only argument from the election is the labeled vector $x$. There is no continuity, symmetry, separability or monotonicity condition. A constant score followed by a ballot-dependent selection from ties falls outside this definition.

Voters each have budget one. Payments are nonnegative, go only to approved winners, and sum to at most one per voter. Write $r_i$ for what remains. A committee is **$\alpha$-priceable**, $\alpha\ge1$, if at some common price $p>0$ each winner receives exactly $p$ and

$$
  \sum_{i\in N(c)} r_i \le \alpha p \quad\text{for every loser }c.
  \tag{1}
$$

At $\alpha=1$ this is priceability in [Peters and Skowron, §4.1](https://arxiv.org/abs/1911.11747v3). We vary only the permitted balance on losing candidates. Payments to elected candidates and the initial budgets stay exactly equal across candidates and voters, respectively.

### Main result

Let $D_k$ be the infimum of the factors for which some welfarist rule always returns only $\alpha$-priceable committees. Put

$$
  M_k=\max_{1\le j\le k}\sqrt{j(k-j+1)}
      =\sqrt{\lfloor(k+1)^2/4\rfloor}.
$$

**Theorem 1.** $D_1=1$, and for every $k\ge 2$,
$$
 \max\{9/8,\lfloor k/2\rfloor\}\le D_k\le M_k.
 \tag{2}
$$
Equality with the upper bound holds at every odd size. At two seats $D_2=9/8$. The lower bounds persist if every voter must approve at least $k$ candidates. The upper bound works even for local maxima under exchanges of one winner for one loser. Among fixed nonnegative nonincreasing Thiele weights the optimum is exactly $M_k$.

In particular no welfarist rule guarantees priceability at any fixed size $k\ge2$. The bounds in (2) leave a gap of at most one price. For a single seat elect a most approved candidate at a price equal to its number of approvers.

Peters and Skowron's Definition 1 specifies the maximizer correspondence used here. Their Theorem 4 rules out Pareto-optimal welfarist rules using 57 seats. Immediately before that theorem they conjecture the conclusion without Pareto optimality. The distinction matters even if one expects scores to be monotone. With no monotonicity one cannot force a high-support candidate into a maximizing committee by pointing out that replacing another candidate would please more voters.

The question is separate from the existence of a committee that is both Pareto optimal and priceable. [Becker, Greger and Peters, §6 and Appendix D](https://arxiv.org/abs/2609.11912v2) resolve core existence and point out that the priceability question remains. Section 6 below treats that second question for $k=2$ only.

## 2. Two seats have exact factor $9/8$

### Lower bound

Write the histogram of a vector as the numbers of voters receiving zero, one and two approved seats. Consider two histograms on 25 voters,
$$
  X=(9,10,6),\qquad Y=(5,20,0).
$$
For a given labeled score, let $G(X)$ denote its maximum over all assignments of the entries specified by $X$ to voter labels, and likewise for $Y$. Suppose a bad committee with histogram $X$ can be displayed in a profile where every acceptable committee has histogram $Y$. Then a rule that always gives acceptable outcomes must have $G(Y)>G(X)$. Indeed, permute the whole profile to attain $G(X)$ on that committee. Its score must be strictly below the maximum, since every maximizer must be acceptable. Priceability is unchanged by this permutation.

For both elections fix $1\le\alpha<9/8$ and 18 candidates.

**Election I.** Five voters approve $A$, five others approve $B$, six approve both, and the remaining nine approve $C$. Give each of the 15 other candidates one approver as an additional approval. Electing any singleton forces $p\le1$ and leaves some loser with at least nine supporters and at least seven unspent. Electing $A,B$ gives $X$ and forces $2p\le16$, yet the nine $C$ voters retain nine. The only possible acceptable pairs are $A,C$ and $B,C$, both with $Y$. Thus $G(Y)>G(X)$.

**Election II.** Sixteen voters approve $A$, four other voters approve $B$ and five approve nobody. The remaining 16 candidates have support sets among the $A$ voters given by the translates of
$$
 S=\{3,7,11,12,13,14\}
$$
in the four-dimensional binary vector space, numbering vectors by their binary digits. This is a small symmetric block design. Each point lies on six blocks and any two distinct blocks meet in two points. For the latter, the 15 unordered pairs in $S$ have the 15 different nonzero vector sums, so each nonzero translation gives two points of intersection.

Omitting $A$ and electing two blocks implies $2p\le 6+6-2=10$. The $A$ supporters retain at least six. Electing $B$ and a block gives $p\le4$ and leaves even more. Electing $A,B$ gives $Y$, but $p\le4$ and the mean amount remaining on a block is
$$
  \frac{6}{16}(16-p)\ \ge\ 9/2>\alpha p.
$$
Every other pair containing $A$ has $X$. Thus $G(X)>G(Y)$, a contradiction. At the boundary $\alpha=9/8$, $A,B$ itself is feasible in each profile. In the first, split the six joint budgets evenly. In the second, let each $A$ voter pay one quarter.

### Upper bound

Set $\alpha=9/8$. If $s$ voters approve at least one winner and $t$ approve both, maximize
$$
    F(s,t)=s+\frac{ts}{\alpha s+t}.
$$
This is an increasing function of both counts for $s>0$. We give a common payment scheme for every local maximum. Name the two winners $A,B$ with the smaller support size $d=|N(B)|$. Write $z$ for the number of voters outside the union approving a particular loser.

If $d\ge s/2$, exhaust the union to pay $p=s/2$ to both. This is possible by dividing the joint supporters' budgets between the winners after the exclusive supporters pay. A violation would mean $z>\alpha s/2$. Replacing $B$ by this loser covers at least
$$
    (s+t)/2+z>((1+\alpha)s+t)/2\ \ge\ F(s,t).
$$
The last inequality follows from $((\alpha-1)s+t)(\alpha s+t)-2ts=(t-3s/8)^2$. Coverage alone gives an improvement.

If $d<s/2$, every $B$ supporter pays one to $B$ and every voter approving just $A$ among the pair pays $d/(s-d)$ to $A$. Set $p=d$. Write $v$ for the number of the latter voters approving the loser. A violation gives
$$
    z+v\big(1-d/(s-d)\big)>\alpha d.
$$
Replacing $B$ by this loser gives coverage $s'=s-d+t+z$ and overlap at least $v$. If $z>d$, then $s'>s+t\ge F(s,t)$. Otherwise
$$
 v\big(1-(d-z)/s'\big)
 \ \ge\ v\big(1-d/(s-d)\big)
 \ >\ \alpha d-z\ \ge\ \alpha(d-z).
$$
Hence $vs'/(\alpha s'+v)>d-z$ and $F(s',v)>s+t\ge F(s,t)$. Both cases contradict local optimality. This proves $D_2=9/8$.

### Extending an obstruction

Two devices extend the argument and will also be used below.

* **More seats.** For a counterexample with $k_0$ original seats on $n$ voters, add $k-k_0$ disjoint candidates with private groups of $H>\alpha n$ new voters each. Some original candidate must win, so $p\le n$. Each new candidate must then win by (1). On such committees the new entries of the score vector are fixed at one and restricting payments to the original voters gives a witness for the original instance. The score induced by these fixed entries is still arbitrary.
* **Long ballots.** Replace every voter by the same integer number $B>k+\alpha$ of copies. Give each copy $k$ further candidates approved only by that copy. Selecting any such candidate forces $p\le1$ and leaves some original candidate unelected with at least $B$ supporters retaining at least $B-k>\alpha$. If none wins, averaging payments within copies and dividing the price by $B$ gives the original conditions. The induced score evaluates the vector with each entry repeated $B$ times. This works for arbitrary labeled scores, including scores depending on the enlarged candidate count. The enlarged voter and candidate sets are fixed before choosing a profile.

In either argument a maximizer of the induced score is a global maximizer if all global maximizers satisfy the forced restrictions. Otherwise one already has a bad maximizer.

## 3. A family closed under the feasible exchanges

For an odd committee size $k=2L+1$ with $L\ge1$ put $R=L+1$. We show that **every** $\alpha<R$ fails. This will match $M_k$ exactly. Adding a forced seat then gives the lower bound $\lfloor k/2\rfloor$ for even $k\ge4$.

Choose an integer $d>L/(R-\alpha)$ and put $D=LRd$. Take
$$
  n>D+2R+(k+\alpha)R+d.
$$
Consider the finite family of labeled vectors
$$
  0\le x_i\le R,\quad x_i\text{ integral},\qquad
  \sum_i x_i=nL-D,\qquad 1\le \#\{i:x_i=R\}\le R .
  \tag{3}
$$
For instance take one entry $R$, lower $D+1$ other entries from $L$ to $L-1$, and leave the rest at $L$. Fix $k+d$ candidates and choose a vector in (3) of maximum score. Let $t$ be its number of entries equal to $R$. All entries below $L$ have total deficit $D+t$ from $L$, so their number is at least $Rd$ and at most $D+t$. Thus there are at least $n-D-2R$ entries equal to $L$. We need at least $d$ such entries and more than $(k+\alpha)R$. Both follow from the choice of $n$.

Build a profile after this choice of $x$.

1. The $t$ voters at $R$ approve the same $R$ candidates and nobody else approves these candidates.
2. There are $L$ further candidates. Each other voter approves any $x_i$ of these. In particular each of these candidates has at least $n-D-2R$ approvers.
3. There are $d$ last candidates with mutually disjoint sets of $t$ approvers each. For each take one voter at $L$ and $t-1$ voters strictly below $L$, adding these approvals to their previous ones. The counts just established suffice.

The first two sets together form a committee $W$ with vector $x$. Its price is at most $t/R$. Among the $dt$ voters in step 3, at most $Lp$ can be spent. But
$$
  dt-Lp > d\alpha p
$$
by $d(R-\alpha)>L$. At least one losing candidate therefore violates (1).

Every committee contains a candidate from step 1 or 3, so $p\le t\le R$. Omitting a step 2 candidate leaves a loser with more than $(k+\alpha)R$ supporters who together spend at most $kp$. Thus all acceptable committees include step 2.

Now any committee containing step 2 and differing from $W$ has exchanged some $1\le j\le R$ of the concentrated seats in step 1 for $j$ candidates in step 3. All old $R$ entries fall to $R-j$. Precisely $j$ entries rise from $L$ to $R$, one per new candidate. The other promoted entries stay at most $L$ because the groups are disjoint. Exactly $jt$ approvals are gained and $jt$ lost. This returns a vector in (3).

If every maximizer were acceptable, its vector would thus belong to (3). Its score could not exceed $g(x)$, making the unacceptable $W$ a maximizer too. This proves the lower bound. The argument allows arbitrary dependence between the entries in the score. The bound on the number of entries at the very top is what keeps each exchange inside the same finite family.

## 4. The matching score on odd sizes

A Thiele score gives a voter with $a$ representatives the value $\sum_{j=1}^a w_j$, then sums over voters. Suppose first that
$w_1\ge \cdots\ge w_k>0$. We prove the exact factor
$$
   D_k(w)=\max_{1\le r\le k}\frac{r w_r}{w_{k-r+1}}.
   \tag{4}
$$
Here a weight vector is fixed at the given size across elections. With $w_k=0$ and $w_1>0$ the factor is infinite.

**Upper bound.** Take any committee $W$ with no strictly improving single exchange. Use the greatest common seat price permitted by the payment constraints alone,
$$
   p=\min_{\varnothing\ne T\subseteq W}\frac{|N(T)|}{|T|}.
$$
Indeed, connect a source to voters with capacity one, voters to approved winners with unrestricted capacity, and winners to a sink with capacity $p$. In any finite cut the winners on the sink side have all their approvers on the sink side. The displayed inequalities therefore make every cut at least $kp$, so a flow of $kp$ exists. The converse follows by summing budgets. Every candidate is supported, hence $p>0$.

Choose a minimizing $T$, put $r=|T|$ and $V=N(T)$. Its $rp=|V|$ units use **all** the budgets in $V$. For $i\in V$ write $\ell_i=|A_i\cap T|$. Summing the deletion costs of members of $T$ gives
$$
 \sum_{i\in V}\ell_i w_{x_i}
 \le |V|\,\max_{1\le j\le r} j w_j .
$$
This follows from $1\le \ell_i\le x_i$ and nonincreasing weights. Thus one member costs at most $p\max_{j\le r} j w_j$ to delete. After that deletion, adding a particular loser $c$ gives at least $w_{k-r+1}$ per approver outside $V$, since they have at most $k-r$ representatives. All other gains are nonnegative. Local optimality bounds the number of these outside approvers, hence also the residual budget of the loser, by
$$
 p \max_{1\le j\le r} \frac{j w_j}{w_{k-r+1}}
 \ \le\ p \max_{1\le j\le k} \frac{j w_j}{w_{k-j+1}} .
$$
This one flow works for every loser.

**Lower bound.** Fix $r$ and a proposed factor $\alpha$ less than its term in (4). Choose positive integers $a,b$ with
$$
     b w_{k-r+1}\le a w_r,\qquad rb>\alpha a.
$$
This is possible by density of rational numbers. Have $a$ voters approve a common set of $r$ candidates alone. Have $d$ further disjoint groups of $b$ voters each approve all the other $k-r$ members of $W$ and one extra candidate specific to their group. Take $d$ large enough that $d(rb-\alpha a)>(k-r)a$.

The committee $W$ is a global maximum. A competing committee missing any of the $k-r$ common candidates can restore it in place of an extra candidate without lowering any utility. With all common candidates present, exchanging $j$ of the first $r$ for $j$ different extras gains $jbw_{k-r+1}$ and loses at least $jaw_r$. But $p\le a/r$, and the extra groups retain at least $db-(k-r)p>d\alpha p$. Thus even a global maximizer fails. When $w_k=0$ use $r=1$ and the same construction with arbitrary $b>\alpha a$. An identically zero score also offers no finite guarantee.

The product of the terms indexed by $j$ and $k-j+1$ in (4) is $j(k-j+1)$. Their maximum is at least the square root of that product. Taking $w_j=1/\sqrt j$ attains all these bounds simultaneously. This proves Theorem 1 and gives $D_{2L+1}=L+1$. For example at 21 seats the best universal factor is 11, and both the ordinary approval score and the harmonic score have factor 21. The Thiele lower construction concerns fixed weights. The lower bounds of Sections 2–3 allow the entire function to change with the numbers of candidates and voters.

## 5. Two approvers per candidate suffice for an unbounded loss

The large common support sets in Section 3 might seem essential. The following weaker bound uses only 14 voters, every candidate has exactly two approvers, and every voter approves at least $k$ candidates. It does allow different candidates with the same two approvers.

**Proposition 2.** At $k=140d$ for positive integral $d$, no welfarist rule guarantees factor $d$ on these profiles, even with a bipartite approval graph on voters whose edges are candidates.

Label the voters $H_1,H_2,A_i,B_i$ for $1\le i\le6$, with just two $H$ voters in total. For each index $i$ form a profile with $k$ copies of each edge
$$
 H_1A_j,\quad H_2B_j\quad(1\le j\le6),\qquad H_1H_2
$$
and $9d$ copies of $A_iB_i$. There are no other edges. Put $H_1$ and all $B_j$ on one side. Use the same labels for candidates across the six profiles, changing the approvers of the last $9d$ candidates.

Rescale so the price is one, each voter has budget $b=1/p$, and the allowed balance on an unsold edge is $d$. For any acceptable committee,
$$
   10d\le b\le11d.
$$
The lower bound follows from the total paid. No $k$-fold edge is completely elected, since that would leave another disjoint edge with two untouched budgets. Hence each voter retains at most $d$ by (1) applied to an incident unsold edge. Total spending gives the upper bound.

For $j\ne i$ let $x_j,y_j$ be the counts elected on $H_1A_j,H_2B_j$. Each is at least $9d$ because the corresponding outer voter must spend at least $b-d$ on that edge type alone. The ten outer voters in these five pairs and the two hubs pay at most $12b$ altogether. Choose $j\ne i$ with
$$
  x_j+y_j\le 12b/5\le 132d/5.
$$
Write $t$ for the elected count on $A_iB_i$. Transfer to profile $j$ as follows.

* Replace the $t$ old pair edges by $t$ additional copies on **each** of the two spokes incident to $A_i,B_i$.
* Elect all $9d$ new pair edges, reducing $x_j$ and $y_j$ by $9d$ each.
* Increase the count on $H_1H_2$ by $9d-t$.

The counts are nonnegative, add to $k$ and meet all multiplicity limits. Every voter has exactly the old degree, so the labeled score is unchanged. Yet $A_j,B_j$ can together spend only on at most
$$
  x_j+y_j-9d\le 87d/5<18d
$$
winners. They need to spend at least $18d$ in any acceptable committee. This is impossible. Starting from a highest-scoring committee across all six profiles, either that committee already fails or the transfer makes a failing committee with the same globally highest score. This proves the proposition.

## 6. What becomes possible with the full approvals?

A Pareto improvement over a committee means weakly raising all voters' counts and strictly raising at least one. The following result separates the loss of information from the requirement of Pareto optimality itself.

**Theorem 3.** Every two-seat instance admits a Pareto-optimal priceable pair.

Write $A,B,D$ for the support sets of candidates $a,b,d$, and use analogous capitals for other candidates. Choose $a$ with largest support $M=|A|$. Put
$$
  s=\max_{d\ne a}\frac{|D|}{1+|D\cap A|/M}.
$$
Charging every member of $A$ the amount $s/M$ to fund $a$ leaves exactly $s$ on the supporters of a maximizing candidate, and at most $s$ on each other candidate except $a$. Spending the former amount funds a priceable pair.

Among all priceable pairs containing $a$ choose $\{a,b\}$ with $m=|B|$ largest. In particular $m\ge s$. We claim
$$
  d\ne a,\quad |D|>m\quad\Longrightarrow\quad |D\setminus A|\le 2m-M .
  \tag{5}
$$
Otherwise $p=\min\{|D|,|D\cup A|/2\}>m$. If $p=|D\cup A|/2$, both supports have size at least $p$, so exhaust the union as in Section 2. If $p=|D|<|D\cup A|/2$, exhaust $D$ and charge members of $A\setminus D$ uniformly to pay $p$ to $a$. Their number exceeds $p$. In either case every member of $A$ has spent at least $s/M$. All outsiders therefore have at most $s$ remaining among their supporters, contradicting maximality of $m$.

A Pareto improvement retaining $b$ would replace $a$ with a strict support superset, impossible. One retaining $a$ would replace $b$ with a strict support superset. Transferring the payments keeps each voter's spending unchanged. The new loser $b$ has approvers contained in those of the old loser who replaced it, so (1) still holds, contradicting the choice of $m$.

Consider any improving pair $\{y,z\}$ disjoint from $\{a,b\}$. Then
$$
 |Y|+|Z|>M+m,\qquad Y\cup Z\supseteq A\cup B.
$$
Both sizes exceed $m$, so (5) implies $2m-M\ge0$. Set $p=\min\{|Y|,|Z|,|Y\cup Z|/2\}$. If $p$ is the last quantity, exhaust the union. This price is at least the original price, as the original winners together collected at most $|A\cup B|$. Outside the new union no voter had spent anything originally. The old winners have no supporters there, so all losers are covered by the original bound or have zero residual.

Otherwise suppose $p=|Y|<|Y\cup Z|/2$. Exhaust $Y$ and pay $p$ from $Z\setminus Y$. Inside $Y\cup Z$ the total residual is $|Z\setminus Y|-p\le M-p$. Any loser with more than $m$ approvals has at most $2m-M$ supporters outside this union by (5), also true of $a$ by containment. Its total remaining support is at most $2m-p<p$. Smaller losers meet the bound automatically. This proves priceability of every strict improvement. If the original pair can be improved, take a terminal improvement, which exists by finiteness.

## 7. Scope and related guarantees

[Gölz and Yaghoubizade, Proposition D.12](https://arxiv.org/abs/2608.27605v1) already rule out every constant $\alpha$ for **Pareto-optimal** welfarist rules under this same residual-budget test. We remove the strict increase assumption on the score, obtain an obstruction already at two seats and determine the leading growth and several exact optima. Their Theorem 2.3 gives a positive result for locally optimal PAV when the same party can receive multiple seats. Here a candidate can win only once.

[Brill and Peters, §§3–4](https://arxiv.org/abs/2312.08187) study affordable partial committees and completion. [Baychkov, Corollary 12](https://arxiv.org/abs/2611.33521) gives priceable completions under deletion stability for a sufficiently high threshold. Optimizing a score over partial committees and then using approval information to complete the result permits choices that the fixed-size maximizer correspondence cannot make.

[Boehmer, Kreisel and Peters, §4.1](https://arxiv.org/abs/2604.24307) keep residual stability and minimize a discrepancy between voter budgets. Here the budgets are equal, and (1) measures the balance on each losing support set. Neither the factors here nor the bounds on the existence of a Pareto optimum are claims about Lindahl prices, core stability or any particular tie-breaking algorithm. [Berker et al.](https://arxiv.org/abs/2512.16895) mention the 57-seat example when discussing the scale of earlier counterexamples. The precise hypothesis and conjecture we use are those of §4.3 of Peters and Skowron's October 2022 text.

The exact value of $D_{2L}$ for $L\ge2$ is left between $L$ and $\sqrt{L(L+1)}$. We have no general Pareto compatibility theorem beyond two seats. The exact two-seat score shows that interactions between counts can strictly improve on all fixed nonnegative nonincreasing Thiele weights.

## 8. Reproducibility

Run `python3 check.py` for exact fractional payment witnesses and Pareto comparisons on 14,129 profiles. The program starts with the pair charging $s$ in Section 6 and updates its companion whenever (5) fails or a strict support superset exists. Each update increases its support size, so the same proof then applies. The cases include every multiset of five nonempty candidate supports on four voters, seeded larger cases, and an explicit disjoint improvement with unequal supports.

Run `python3 challenge.py` for an independent replay. It checks the block design and the two scores, enumerates 168,143 three-candidate ballot multisets with 15 voters, and tests 11,294 transitions in Section 3 and 2,000 transfers in Section 5. In 36,567 three-candidate cases the indicated pair and its specified funding failed the residual test. Replacing its smaller member strictly improved the score in every such case. Failure of one proposed payment scheme by itself would not rule out all payment schemes.

The Lean companion proves the abstract maximum argument, preservation of the vote total under exchange, the disjoint-group budget contradiction, the two score inequalities after clearing denominators, and the final budget inequalities in the graph and Pareto arguments. Election constructions, existence of the flow and the reduction of arbitrary profiles to these inequalities are proved in the text. The finite computations test the arguments and do not establish the general result.
