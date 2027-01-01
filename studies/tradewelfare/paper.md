## Abstract

Consider deterministic Bayesian trade with a seller whose private cost is zero or $M$, the latter with probability $p$. One buyer can take at most one of several variants of the product. For **every fixed list of buyer type probabilities** we give the sharp worst-case fraction of efficient gains attainable with a deterministic mechanism. The same fraction is sharp when the benchmark itself must use a feasible randomized mechanism. One product already gives both worst cases. As the number of types grows the sharp fraction approaches $(1+p)/(1+2p)$ for uniform buyers.

A polynomial-time algorithm attains the finite guarantee with ex-post participation and exact balance. We address the Bayesian reporting variant of Conitzer's question. Our proof does not address the separate dominant-strategy variant. Computing the optimal deterministic mechanism is polynomial for distinct scalar buyer values. When the variants are part of the input, deciding whether full efficiency is possible is NP-complete. Even a polynomial-time improvement on the finite guarantee by $N^{-1+\epsilon}$ relative to the optimal deterministic welfare would imply $\mathrm P=\mathrm{NP}$, for any fixed $0<\epsilon<1$ and $N$ uniform buyer types. This resolves the Bayesian variants of Conitzer's question on deterministic budget-balanced mechanism design, including both interim and ex-post participation and both exact balance and a burned surplus.

## When a lottery pays for a different sale

One customer wants a particular variant of a product. Another would take either that variant or a second one. Giving the less selective customer a random one of the two can discourage the first customer from asking for the same deal. The extra revenue available this way can determine whether a much larger sale can be made while keeping the seller truthful. We quantify how severely a ban on lotteries can hurt, and connect that cost to the computational difficulty of managing the remaining choices.

[Conitzer, §1](https://arxiv.org/abs/2610.08795v1) asks for the complexity of maximizing welfare using a deterministic mechanism on explicitly listed finite types and outcomes. His variants include reporting in Bayes–Nash equilibrium. [Conitzer and Sandholm, Theorem 2](https://arxiv.org/abs/1408.1486) prove earlier Bayesian hardness in the setting without transfers. Payments can change implementability. An unrefereed preprint by [Wawrzyniak, §1](https://doi.org/10.5281/zenodo.24785629) reports hardness for dominant strategies, including a graph construction with a randomized first best, and explicitly sets aside the Bayesian versions. Under Bayesian incentives a profitable misreport when the seller has one cost can be offset by a loss at the other cost. Dominant-strategy constraints cannot be imposed on each column of the table.

A second question is how much of the gains from trade a truthful mechanism can realize. [Liu, Qin and Wang, Theorem 1.4 and §2](https://arxiv.org/abs/2609.30702) prove a sharp $4/5$ guarantee when one side has two types in the scalar model, allowing randomized allocations. They also give the dependence on the other side’s support size, including $8/9$ for two types on each side. Their benchmark uses interim participation and an expected budget constraint. [Bergemann, Cai, Wang, Wu and Xu, §§1–2](https://arxiv.org/abs/2611.14489) obtain the sharp $1/2$ guarantee for a broader class of multidimensional markets. [Babaioff, Nisan and Shaulker, §1](https://arxiv.org/abs/2611.05505) discuss how the value of burning money depends on the incentive requirement. The welfare ratio studied by [Bellam and Nara, §1](https://arxiv.org/abs/2612.34161) includes the seller's value of keeping the good. We measure gains over keeping it. Adding that baseline changes multiplicative comparisons.

## Model and theorem

The buyer and seller have independent finite types, with known probabilities. The outcome is no trade or delivery of one variant $j$. The buyer has a nonnegative value vector $v$ and receives value $v_j$ for delivery. The seller incurs the same private cost $c\in\{0,M\}$ for any delivery, with $M>0$ and $\Pr(c=M)=p\in(0,1)$. Both have zero gross value for no trade. Types, probabilities, values and costs are explicit. Computational claims use rational data.

The buyer pays $a$ and the seller receives $b$, with signed transfers allowed. Each agent maximizes expected gross value plus the transfer received. Bayesian incentive compatibility means that for each true type, reporting it maximizes this expectation when the other reports truthfully. Interim individual rationality requires each type's expected truthful utility to be nonnegative. Ex-post individual rationality requires nonnegative truthful utility at every profile. Strong balance means $a=b$ pointwise. In the weak version $a\ge b$ and the surplus $a-b$ is lost. Welfare is the sum of the two agents' utilities in expectation, so burned surplus reduces welfare. The first best $F$ is the expected maximum of zero and $\max_j v_j-c$. Ratios are for $F>0$. A randomized mechanism may draw the outcome after the reports, with the incentive comparisons averaging over the draw as well. We use ex-post participation and strong balance even at every realization for our constructions.

Write $w_1,\ldots,w_N$ for the **positive weights** of the buyer types, proportional to their probabilities. Let $w_{(i)}$ be the weights sorted from smallest to largest. Define
$$
 D=\sum_{i=2}^N\frac{w_{(i)}}{\sum_{j=1}^i w_{(j)}},\qquad
 C=2+1/p,\qquad
 \beta(p,D)=1-\frac{D}{1+CD}. \tag{1}
$$

**Theorem.** Each assertion holds under all four combinations of individual rationality and budget balance.

1. For fixed $p$ and fixed buyer weights, a deterministic polynomial-time rule attains at least $\beta(p,D)F$. The infimum of optimal deterministic welfare divided by $F$ is exactly $\beta(p,D)$. The same infimum holds if the denominator is optimal randomized welfare. A single product suffices in the upper examples.
2. The optimal deterministic mechanism can be computed in polynomial time for a single product with distinct buyer values.
3. For every fixed rational $p\in(0,1)$, deciding whether the first best is attainable deterministically is NP-complete when the list of variants can grow. This holds with uniform buyer types, at most two positive values per buyer, and polynomially bounded integer values and costs. Even on this class, a polynomial-time algorithm producing a feasible deterministic mechanism with welfare at least

    $$
    \big(\beta(p,D)+N^{-1+\epsilon}\big)
    \times\text{optimal deterministic welfare}
    $$

    for all sufficiently large $N$, for any fixed $0<\epsilon<1$, would imply $\mathrm P=\mathrm{NP}$. The hard instances admit a first-best randomized mechanism.

For uniform buyers $D=H_N-1$, where $H_N=\sum_{i=1}^N1/i$. For arbitrary weights $D<N-1$ if $N>1$, with supremum $N-1$ approached by geometrically increasing weights of large common ratio. The limit of the guarantee as $D\to\infty$ is
$$
 \alpha_p=\frac{1+p}{1+2p}.
$$
This gives $3/4$ for equal seller probabilities, and a sharp guarantee of $2/3$ over all seller priors as $p$ increases to one.

## The finite guarantee

Set $q=1-p$ and $V=\max_j v_j$. Always deliver a favorite reported variant when trading, with fixed tie breaking. Multiply welfare by $(\sum_i w_i)/q$. In these units each buyer row has weight $w_i$ on the low-cost column and $w_i p/q$ on the high-cost column.

List the low values $V<M$ in decreasing order as $x_1\ge\cdots\ge x_J$, and write $b_j$ for their weights. For each high type $h$ with $V_h\ge M$, put $u_h=(p/q)(V_h-M)$. Define
$$
 X=\sum_{j=1}^J b_j x_j,\qquad Y=\sum_h w_h u_h,\qquad K=\sum_h w_h.
$$
The scaled first best is
$$
 F_* = X + Y/p + KM. \tag{2}
$$
Trading for free only at zero cost loses $Y$. Trading at price $M$ at either cost only for reports with $V\ge M$ loses $X$. Both choices satisfy all requirements. These rules suffice when $X$ or $Y$ vanishes, so assume $K,X,Y>0$.

**Additional menus.** For each $j$ with $x_j>0$ define
$$
 z=x_j,\qquad W_j=K+\sum_{i=1}^j b_i,\qquad
 R_j=W_j x_j,\qquad \lambda_j=(M-R_j/K)_+ .
$$
Offer the following choices.

| Buyer report | At zero cost | At high cost |
|---|---|---|
| $V<z$ | No trade | No trade |
| $z\le V<M+(q/p)\lambda_j$ | Sell at $z$ | No trade |
| $V\ge M+(q/p)\lambda_j$ | Sell at $z+\lambda_j$ | Sell at $M$ |

A sale price goes directly to the seller. Neither party pays anything when no trade occurs. The last option improves the buyer's expected utility over the middle one by $p(V-M)-q\lambda_j$ if a favorite variant is delivered. A different variant can only reduce the return from a misreport. Thus each buyer truthfully chooses a best option. Each truthful sale is affordable since $z+\lambda_j\le M$. The high-cost seller earns zero and all the prices in the other column are at most $M$. For the zero-cost seller let $t\le K$ be the weight choosing the last option. Truthful receipts are at least $R_j+\lambda_j t\ge Mt$, matching or exceeding the receipts from a high-cost report.

**Matching the losses.** Let $L$ be the smallest scaled loss over all these menus and the two initial rules. We prove
$$
 L \le D(KM-L). \tag{3}
$$
Assume $L>0$. Put $A_j=\sum_{i>j} b_i x_i$. Menu $j$ loses at most $A_j$ from low types, counting ties conservatively. Its loss from high types is exactly $\sum_{h:u_h<\lambda_j}w_h u_h$. Therefore
$$
 L-A_j\le \sum_{h:u_h<\lambda_j}w_h u_h. \tag{4}
$$

Lay the low contributions $b_jx_j$ end to end in order of increasing value. On the interval from $A_j$ to $A_j+b_jx_j$ set $R(s)=R_j$. Lay the positive high contributions $w_hu_h$ end to end separately in increasing order of $u_h$, and let $u(t)$ denote the corresponding $u_h$. The lengths are $X$ and $Y$, both at least $L$. Endpoints have no effect on the integrals.

For $0<s<L$ in the interior of interval $j$, (4) says the first $L-s$ of the high contributions are all from types with $u_h<\lambda_j$. Hence
$$
 0<R(s)\le K\big(M-u(L-s)\big).
$$
Indeed $\lambda_j$ must be positive there. The reverse order pairs the losses that every menu would have to leave uncovered.

Because an interval of height $u_h$ has length $w_hu_h$, we have $\int_0^L 1/u(t)\,dt\le K$. By Cauchy–Schwarz, $\int_0^L u(t)\,dt\ge L^2/K$. It follows that
$$
 \int_0^L R(s)\,ds\le L(KM-L),\qquad
 \int_0^L\frac{ds}{R(s)}\le \sum_{j=1}^J\frac{b_j}{W_j}\le D .
$$
For the last inequality put the high weights first in any order, then the low weights in the order $b_1,\ldots,b_J$. Including all but the first weight's contribution can only increase the sum. Sorting all weights increasingly maximizes it. Indeed, including the first contribution as well adds the constant one. For adjacent weights $a,b$ after total weight $T$, their contribution in order $a,b$ minus that in order $b,a$ is
$$
 \frac{(b-a)ab}{(T+a)(T+b)(T+a+b)}.
$$
Applying Cauchy–Schwarz again, $L^2\le\int R\int 1/R$, gives (3). Combining $L\le X,Y$ with (2)–(3) yields $(1+CD)L\le D F_*$. Evaluating all menus before reports and choosing the best takes polynomial time.

The guarantee extends to any two nonnegative common costs $c_0<c_1$. Use $M=c_1-c_0$, replace $V$ by $(V-c_0)_+$, and add $c_0$ to every sale price. Do not trade on reports with $V<c_0$. This last change only omits free sales of zero adjusted value from the first rule. Those buyers have no profitable deviation. The seller's incentives are unchanged by the price shift.

## Why scalar optimization is easier

Suppose distinct buyer values describe a single product. Bayesian incentives imply that the probability of delivery is nondecreasing with value. Add the two incentive inequalities for any two values to see this. Each row has just four possible pairs of trade indicators. When $p\ne1/2$ these give four distinct probabilities $0,q,p,1$. Enumerate the three cut points of the ordered probability sequence. For each table solve the rational linear program for the best transfers with the required incentives, participation and budget constraints.

For $p=1/2$ we must justify how to handle the rows with probability $1/2$. For interim participation, move every such sale to the zero-cost column. Preserve each buyer's expected payment by charging that amount in both columns and giving it to the seller. This preserves buyer incentives. Let $T$ be the original expected total paid by the buyer. In the original table the seller's expected receipts conditional on zero cost are at least the receipts conditional on high cost, which are at least $M$ times the conditional chance of a high-cost sale. Hence $T$ is at least this last amount by budget balance. The new seller receipts are $T$ conditional on either cost, the high-cost sales have only decreased and the low-cost sales are at least as frequent. Both seller incentives and participation hold. Welfare cannot fall.

With ex-post participation a no-trade row entry has both transfers zero. If any half-probability buyer trades at high cost, that buyer pays at least $M$ on the sale. All half-probability buyers must have equal expected payment by truthfulness, hence all value the good at least $M$. Every always-trading buyer also values it at least $M$. Posting price $M$ for both costs then weakly improves welfare. Thus in searching for an optimum we need only consider that posted price and tables where all half-probability sales occur at low cost. Enumerating cut points again suffices.

## Markets attaining the bound

We construct scalar examples for any prescribed weights and graph examples for the computational claim. They share a single financing constraint. In the scalar construction, assume $N\ge2$ and rescale the smallest buyer weight to one. Use that weight for a high buyer $h$. In increasing order the other weights are $b_1,\ldots,b_r$, where $r=N-1$. There are no graph types. Put $A=0$, choose $R>0$, and take any $B\ge4$.

In the graph construction, start from a simple graph with $n\ge1$ vertices and $m$ edges and an integer $0\le k\le n$. Set $A=2n+m$ and $R=A-k$. Choose $B\ge2A$ and any integer $r\ge1$. All weights are one. Add one product per vertex and the following graph buyers. Each vertex buyer values only its own product at two. Each edge buyer values either endpoint at one. This block and its pricing formula are from [Guruswami, Hartline, Karlin, Kempe, Kenyon and McSherry, Theorem 3.1](https://david-kempe.com/publications/pricing.pdf). Our use of their construction is to control a much larger welfare loss through the seller's incentives.

In both constructions there is one special product. The $r$ low special buyers have values $y_i$ for that product and type $h$ has value $H$. All unlisted values are zero. Set
$$
 y_i=\frac{B}{1+\sum_{j=1}^i b_j},\qquad
 U=\sum_{i=1}^r b_i y_i,\qquad
 M=B+U+R,\qquad H=M+\frac qp U. \tag{5}
$$
For the graph construction one can also round each $y_i$ down to an integer when $B$ is a multiple of $r+1$. We only need the decreasing order, the displayed upper bounds, and equality for $i=r$. Let $z=y_r$. The first best in the units of (2) is
$$
 F_* = H+2U+A = C U+B+R+A. \tag{6}
$$
Only the sale to $h$ at high cost has a positive contribution in that column, equal to $U$.

**Claim.** The deterministic optimum is $F_*-U$ in the scalar construction. In the graph construction it is $F_*$ if a vertex cover of size at most $k$ exists and $F_*-U$ otherwise. A cover is a set of vertices meeting every edge.

### How to finance the sale

Given a cover of size at most $k$, set a price of one on its vertices and two on the others. At zero cost sell to each vertex type its own item and to each edge type an endpoint in the cover, at the indicated prices. At high cost give graph buyers no trade. Every graph buyer gets a favorite option at the posted prices, counting no trade among the options. Graph payments at low cost total at least $R$.

At zero cost sell the special product to each low special buyer at price $z$ and to $h$ at price $z+U$. At high cost sell only to $h$ at price $M$. Every price is transferred directly and no trade has zero transfers. Ex-post participation holds. In units divided by $q$, the truthful utility of $h$ is
$$
 H-z-U+(p/q)(H-M)=H-z.
$$
This is precisely what $h$ would receive by imitating any low special buyer. Each low special buyer favors its intended option, since reporting $h$ would pay more at low cost and buy above value at high cost. No buyer benefits by crossing between the graph and special menus.

The zero-cost seller obtains total receipts at least
$$
 (r+1)z+U+R=M
$$
over the buyer types, enough to match the receipts from declaring high cost. The high-cost seller earns zero and would make no positive profit from any of the sales at a low-cost report. All those prices are at most $M$. This realizes the first best. Bayesian incentives matter on both sides. At $h$'s report the zero-cost seller would prefer to claim high cost, and at the zero-cost report $h$ would prefer the low special price.

### How much revenue is necessary

Suppose scaled welfare exceeds $F_*-U$. Gross value less production cost, ignoring transfers, is an upper bound since the budget does not run an expected deficit. Type $h$ must receive the special product at both costs. Otherwise the loss is at least $H$ in the low-cost column or $U$ in the high-cost column. At least one low special buyer must receive that product at zero cost since their total value is $U$.

For each buyer report $i$ write $P_i$ for its expected payment divided by $q$. Let $d$ be the total weight of sales in the high-cost column in addition to $h$. Seller receipts in that column, summed with buyer weights, are at least $(1+d)M$ by interim participation. The zero-cost seller can imitate the high-cost seller and incurs no cost, so receipts in the zero-cost column are at least as large. Thus
$$
 \sum_i w_i P_i\ge (1+d)M/q . \tag{7}
$$
Only the expected budget is needed here. Transfers may have either sign.

**Ruling out extra sales.** Let $i$ be a low special buyer receiving the special product at zero cost. If its high-cost outcome is different, then $P_i\le y_i$ by interim participation. Type $h$ could report $i$ and obtain $H-P_i$ in scaled units, so $P_h\le(p/q)H+y_i$. If $i$ gets the special product at both costs, $P_h\le P_i\le y_i/q$, an even stronger bound. In either case $P_h\le(p/q)H+B/2$. By interim participation all other types together, including $i$, pay at most $U+A+(p/q)dB/2$ in weighted units since each extra high-cost sale is valued at most $B/2$. Subtracting (7), the available payment less the requirement is at most
$$
 U+A-B/2-R-d(M-pB/2)/q .
$$
Here $M/q-(p/q)H=B+R$. If any extra sale occurs then $d\ge1$ by the scaling of buyer weights. The difference would be negative since $A\le B/2$ and $(M-pB/2)/q>U$. Hence $d=0$.

**The revenue requirement.** All low special buyers who receive the product at zero cost have identical outcome pairs, so truthfulness forces their $P_i$ to be equal, say to $z'$. Let $a$ be their total weight and let $l$ be the largest index among them. Then
$$
 z'\le y_l\le\frac{B}{1+\sum_{i=1}^l b_i}\le\frac{B}{1+a}.
$$
The other low special buyers pay at most zero. Type $h$ can imitate a participating low special buyer, giving $P_h\le(p/q)H+z'$. The entire special group pays at most
$$
 (1+a)z'+(p/q)H \le B+(p/q)H=M/q-R.
$$
By (7), graph buyers must pay at least $R$. This is impossible in the scalar construction.

**The graph.** An edge type receiving an endpoint at zero cost pays $P_e\le1$. Every other edge type pays at most zero. Let $S$ be the set of vertices delivered to the former edge types and let $b$ count the latter edge types. A vertex type in $S$ can report an edge receiving that vertex and obtain scaled utility at least $2-1=1$. Its own value is at most two, so it pays at most one. Each remaining vertex type pays at most two. Hence
$$
 A-k=R\le\sum_{\text{graph buyers}}P_i\le 2n-|S|+m-b=A-|S|-b .
$$
Add one endpoint of each of the $b$ remaining edges to $S$ to get a cover of size at most $k$. The argument works even when a buyer is given an unvalued product and payments are split across seller reports.

Trading only at low cost for free attains $F_*-U$. This proves the claim.

## Sharpness against both benchmarks

For the scalar construction $U=BD$ exactly by the order of the weights. Let $R/B$ decrease to zero through positive values. By (6),
$$
 \frac{F_*-U}{F_*}\longrightarrow\beta(p,D).
$$
To compare against feasible randomization, set $\tau=B/(B+R)$. The low special buyers pay $z$ only at low cost and trade only then. Type $h$ trades at low cost for $z+\tau U$ and at high cost with probability $\tau$ for price $M$ when trade occurs. Every transfer is exactly balanced and ex-post participation holds. The high buyer remains indifferent to imitating a low buyer because the expected gain at high cost is reduced by the same factor $\tau$. No low buyer benefits by imitating $h$. Seller receipts at low cost in buyer-weight units are $B+\tau U=\tau M$, matching expected receipts at high cost, and the high-cost seller cannot gain by lying. The scaled welfare is $F_*-(1-\tau)U$. Thus the ratio to the randomized optimum has the same limiting upper bound. The lower bound follows because randomized welfare cannot exceed $F_*$. For $N=1$ the first best is immediate.

The graph construction admits an exactly efficient lottery whether or not the cover exists. In the zero-cost column sell each vertex type its own product for two and each edge type an equal lottery over its endpoints for one. A vertex type gets zero expected utility even by imitating an incident edge. Every edge type gets a valued product with certainty. These buyers pay $A\ge R$, so the earlier special menu works. This exhibits a case in which randomization on small sales changes whether a large sale can take place.

## Computational sharpness

Reduce from [Karp's node cover problem](https://doi.org/10.1007/978-1-4684-2001-2_9). Put $s=n+m+1$, take any fixed positive integer $d$ and set
$$
 r=s^d,\qquad B=2A(r+1)^2,\qquad y_i=\lfloor B/(i+1)\rfloor .
$$
The $y_i$ are distinct, positive, and the last value is exact. Multiplying every value and cost by the numerator of the fixed rational $p$ in lowest terms clears denominators. The resulting integers are polynomially bounded and the table is polynomial in the input size. The claim now decides vertex cover by the first-best test. Conversely, after guessing one outcome at each profile, the transfer, incentive, participation and welfare tests form a polynomial-size rational linear feasibility problem. This proves NP-completeness.

For the approximation statement write $N=r+s$ and $D=H_N-1$. On a no instance the ratio to the first best is exactly $\beta(p,D')$ with $D'=U/(B+R+A)$. We have
$$
 0\le D-D'
 \le \frac{s}{r+1}+\frac{r}{B}
      +\frac{R+A}{B}(H_{r+1}-1)
 = O(s/r).
$$
Indeed the first term bounds the harmonic tail and the second covers rounding. Since the absolute derivative of $\beta$ in its second argument is at most one, the no instance has ratio at most $\beta(p,D)+O(s/r)$. Choose $d>1/\epsilon$ so that $s/r=o(N^{-1+\epsilon})$. An algorithm as in the theorem would return welfare strictly above $F_*-U$ on every sufficiently large yes instance, and could never do so on a no instance. The finitely many smaller graphs can be decided by enumeration. This proves the hardness statement.

## Scope and verification

The sharp formula concerns independent types, a common production cost across the variants and an explicitly listed prior. Values across variants can be dependent. A seller with a private vector of different costs presents a different problem. The computational lower bound requires a growing list of variants. The finite formula gives a worst case over values with the specified type probabilities.

Run `python3 check.py` for exact finite tests. The search considers all deterministic allocation tables on small markets, pruning by the maximum remaining gross gain. It tests interim incentives with utility differences independently of the financing proof. Reporting type $j$ gives type $i$ the utility of $j$ plus their difference in expected value at that allocation. Thus utility lower bounds propagate by longest paths from zero. A positive cycle is infeasible. The seller's least total rent is the low-cost probability times $M$ times the high-cost sale probability, provided the high-cost allocation rate does not exceed the low-cost rate. The budget can fund the two sets of minimum rents exactly when their sum is at most gross gains. To see sufficiency, add any residual gains to all buyer utilities equally. The resulting buyer payments and seller receipts have the same mean. Using as a common transfer their row expectation plus their column expectation minus that mean realizes both interim schedules.

The checks compare 158 small searches with the hard-instance formulas and the scalar cut-point algorithm under interim participation. They also test the menu guarantee on 150 varied markets, check 675 graph contracts and demonstrate 426 profitable deviations when a fair edge lottery is replaced by one endpoint. The Lean file proves the two integral inequalities for rational lists of interval pieces, the resulting efficiency bound, the exclusion of extra sales from the derived payment inequalities, and the equal-weight payment cap for arbitrary subsets of low buyers. The incentive reductions, construction of the interval lists and complexity proof are arguments on paper.
