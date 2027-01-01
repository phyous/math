## Abstract

Can every late decision maker learn quickly from other people's choices when no private signal is decisive? In the binary Bayesian observation model we construct a deterministic network with individual error $O(n^{-c})$ for some $c>0$ and at most $O(\log n)$ observations per person. This holds in every equilibrium, including arbitrary private randomization at ties. The exact condition under common bounded signal laws is that each action is sometimes strictly optimal on private information alone. The network works uniformly under quantitative bounds, even with heterogeneous signals. When the two extreme log likelihood ratios have positive probability, a second construction attains a power rate with a constant observation bound under a specified tie rule. In the other direction the sum of individual error probabilities through $n$ is at least logarithmic, with an explicit information bound.

The construction keeps two families of possible observations. It compresses evidence from one family into decisions that the other can use. A rare, highly persuasive observation prevents any one of those decisions from conveying too much information. A finite correction to the odds then restores a supply of people who still use their private signals.

## 1. Individual learning rates

There is a state $\theta\in\{0,1\}$ with prior $\pi=P(\theta=1)\in(0,1)$ and log odds $z_0$. Person $n$ observes the actions of a fixed subset of $\{1,\ldots,n-1\}$ with their identities, receives a private signal and picks the more likely state. This guess is the action others may see. All neighborhoods and laws are public. The network is fixed before the signals are drawn. Conditional on the state the signals are independent. An equilibrium uses Bayesian best responses at every observation of positive probability, with arbitrary tie rules that may depend on all the person's information and independent private randomness.

Write $P_d$ for probability in state $d$. The two private signal laws of person $n$ are mutually absolutely continuous. Their log likelihood ratio $L_n$ in favor of state 1 is bounded in absolute value by $\Lambda$. The social log odds $z$ given the observed actions become $z+L_n$ after the signal. Let $e_n$ be the unconditional probability that $n$ guesses wrong and $E_N=\sum_{n=1}^N e_n$.

**Theorem 1.** Suppose there are $\eta>0$ and $a>0$ such that, for every $n$ and either state $d$,

$$
P_d(z_0+L_n<-\eta)\ge a,\qquad P_d(z_0+L_n>\eta)\ge a. \tag{1}
$$

One deterministic network depending only on $\Lambda,\eta,a$ gives

$$
e_n\le C n^{-c},\qquad
|\text{neighborhood of }n|\le C\log(2n) \tag{2}
$$

with $c,C>0$ depending only on the same bounds, for all such priors and signal laws, in every equilibrium.

With common bounded signal laws there exists such a network if and only if each action is strictly optimal for the first person with positive probability. Indeed, this implies (1) for suitable constants. Otherwise one action can be chosen regardless of the private signal, and everyone can do that in equilibrium on every network.

**Theorem 2.** For common distinct signal laws with the stated boundedness, every network and equilibrium satisfies

$$
\liminf_{N\to\infty}\frac{E_N}{\log N}
\ge r\left(\frac{\pi}{D_{10}}+\frac{1-\pi}{D_{01}}\right)>0. \tag{3}
$$

Here $D_{ij}$ is the relative entropy of one private signal in state $i$ against state $j$. The number $r$ is the minimum Bayes error from one private signal over prior log odds in $[-\Lambda,\Lambda]$. For a symmetric binary signal correct with probability $\beta>1/2$, take $\Lambda=\log(\beta/(1-\beta))$. Then $r=1-\beta$ and $D_{10}=D_{01}=(2\beta-1)\Lambda$. In particular $e_n=o(1/n)$ is impossible.

**Theorem 3.** Suppose the signal laws are common and satisfy (1), and the minimum and maximum of the private log likelihood ratio are attained with positive probability. There is a deterministic network with

$$
e_n=O(n^{-c}),\qquad |\text{neighborhood of }n|\le C
$$

for some $c,C>0$, in the equilibrium breaking ties for the action preferred on private information alone and breaking any remaining ties for 1. The earliest observed index tends to infinity. For a fixed distribution of private log likelihood ratios with finite support, this applies in every equilibrium outside a countable set of priors satisfying (1). Here the network may depend on the laws and prior.

[Sugano](https://arxiv.org/abs/2612.21919v1), Theorem 1, Proposition 1 and Appendix C, resolves the qualitative question, including the exact condition and uniform extensions. Proposition 1 obtains $o(\exp(-(\log n)^\alpha))$ for every fixed $\alpha<1$. That guarantee permits subpolynomial decay. Sugano's Proposition 2 also rules out one deterministic network that works for every informative bounded signal structure at prior $1/2$. In (2) the network may depend on $(\Lambda,\eta,a)$. No uniformity across degrading margins is claimed. [Chen](https://arxiv.org/abs/2612.33492v1), Theorem 1 and Appendix A.1, obtains convergence with a **constant** neighborhood bound for symmetric binary signals, equal priors and ties favoring the signal. Theorem 3 gives a power rate in that same equilibrium and allows more general signals. Theorem 1 allows logarithmic neighborhoods and dispenses with both the tie rule and endpoint assumption. Both guarantees apply to each individual, including those supplying the information. Neither gives a sharp exponent. The finite networks used to secure it can be very large.

## 2. What must pass between stages

An **observation** $H$ is the vector of actions at a fixed set of indices. Its risk is the minimum unconditional error of a decision based on this vector. Any person seeing $H$ among other things can ignore the extras and attain that risk, so her equilibrium error is at most that much. A **local** group based on $H$ sees exactly $H$ outside the group. Given the state and the full preceding history the group's law depends only on $H$. Disjoint such groups with no links between them use independent fresh information. This remains true when the equilibrium is fixed arbitrarily.

A **responsive** value of $H$ has social log odds in $J=[z_0-\eta,z_0+\eta]$. By (1) and boundedness, $|z|\le\Lambda$ in $J$. Given such a value a person seeing just $H$ supplies fresh information with positive probability. It is vital that $H$ can also have low unconditional risk. Different observations need to be responsive on different histories.

Our induction keeps two families of labels. Each label $i$ specifies an observation $H_i$. The labels are fixed by the network. For analysis in one equilibrium we mark some values $h$ of each $H_i$ as good. The marks can depend on the equilibrium. We require the following properties.

1. Each label has at least one good value. Every good value is responsive. On every feasible history each family has some label at a good value.
2. For **every** opposite-family pair $i,j$ and **every** pair of good values $h,h'$, in both states,

$$
P_d(H_i=h,H_j=h')\ge e^{-D}. \tag{4}
$$

3. Every $H_i$ has risk at most $e^{-\tau}$.

Start with one empty observation per family, marked good, with $D=\tau=0$. In a step we want to raise $\tau$ to $T$. A label can be used as often as needed. Even in a large family, every agent using a label learns at least as well as the previous guarantee.

A difficulty with passing on all earlier information is that its log likelihood ratio could be of order the entire population. Counteracting it to make anybody responsive might cost exponentially many people in the next stage. Compressing it into a single action is insufficient by itself. Even an action with reasonable marginal error might, conditional on a particular $H_i=h$, be overwhelmingly informative in one direction.

For each $i$ we therefore produce a decision $Z_i$ with error at most $e^{-T}$ and a lower bound on the probability of **both** its values in **both** states given any preceding history with $H_i$ good. Sections 3–4 do this with two kinds of evidence. Reports from the opposite family give the accuracy. A shared observation based on $H_i$, called the gate, secures the lower bound. Section 5 supplies finite corrections to the social odds. Section 6 makes the corrections work even for labels that are unneeded on a given history, so that (4) can be used again. Section 7 puts the steps on a calendar.

## 3. Recognizing an informative sample

Throughout the construction unnamed constants depend only on (1) and $\Lambda$. Given an observation $H=h$, a first mover sees just $H$ and her own signal. Write $u_d$ for her conditional probability of voting 1 in state $d$. At a responsive value there are constants $\epsilon,\lambda>0$ with

$$
\epsilon\le u_d\le1-\epsilon,\quad u_1-u_0\ge\epsilon,\quad
\lambda\le\log(u_1/u_0),\ \log((1-u_0)/(1-u_1))\le\Lambda, \tag{5}
$$

where both log ratios lie in the displayed interval. Indeed, (1) forces either action with probability at least $a$. The difference $u_1-u_0$ is the state-0 covariance of the action and $e^L$. In the independent-copy formula for covariance, half the expectation of the product of the two differences, the integrand is nonnegative. Pairs of opposite tails in (1) give a uniformly positive contribution. This is the first-mover estimate of Sugano, Lemma 2. All log likelihood contributions of a group of $k$ fresh people conditional on its fixed common observation have magnitude at most $k\Lambda$, by integrating the joint likelihood ratio of the fresh signals and private randomizations over the relevant event.

We also need control away from $J$. For first movers at the same $h$, let $\bar u_d$ be the mean of their $u_d$ values. For each fixed $\xi>0$,

$$
\bar u_0\in[\xi,1-\xi]\quad\Longrightarrow\quad
\bar u_1-\bar u_0\ge c_\xi>0. \tag{6}
$$

To see this, both positive and negative parts of $e^L-1$ have the same state-0 mean, at least $a(1-e^{-\eta})$ by (1) using the tail away from zero. Thus for some $b>0$ each of $L>b,L<-b$ has probability uniformly bounded below in state 0. If $z\le0$ the threshold $-z$ is nonnegative. When $-z\le b$, all signals with $L>b$ vote 1. Otherwise every vote for 1 has $e^L-1\ge e^b-1$. So $u_1-u_0=E_0[(e^L-1)1_{\{\text{vote 1}\}}]$ is at least a fixed positive constant times $u_0$. For $z\ge0$ use $(1-e^L)1_{\{\text{vote 0}\}}$ instead and bound by a constant times $1-u_0$ from below. The same side applies to every first mover at this $h$. Averaging proves (6).

A **panel** of size parameter $m$ has $m$ visible first movers and $k=\lceil K m\rceil$ additional hidden ones. Its judge sees all those actions and $H$. The report consists of the visible actions and the judge's decision. Call it balanced if each action appears at least $\epsilon m/2$ times in the visible part. For sufficiently large $m$ there are $\gamma,A>0$ with the following properties, conditional on $h$ and either state.

* For any $h$, a balanced report with a wrong judge has probability at most $e^{-\gamma m}$.
* At a responsive $h$, a balanced report with a correct judge has probability at least $1-e^{-\gamma m}$. Each individual report pattern has probability at least $e^{-Am}$.

Indeed choose $\xi$ so small that $e^\Lambda\xi<\epsilon/4$. If (6)'s hypothesis fails, one visible vote share has mean below $\epsilon/4$ in either state by the bounded likelihood ratio. Balance then has exponentially small probability by Hoeffding's inequality. Otherwise (6) lets the judge use the midpoint between the two conditional means as a threshold on the visible average, with exponentially small error in either state. Here $|z|\le\Lambda$, since strictly outside this interval all first movers agree deterministically. Each state therefore has conditional probability bounded below. Optimality of the judge given $h$ bounds her conditional error in **each** state by a constant times that of the benchmark. At a responsive value (5) also gives balance with exponentially high probability. Choose $K$ large enough that $k\lambda>m\Lambda+2\Lambda$. Unanimous hidden votes force the judge to follow them regardless of the visible votes, by (5). The chance of any prescribed visible list and such a hidden list is at least $\epsilon^{m+k}$ under either state. This proves both properties with constants adjusted. The hidden votes prevent a single implausible combination of visible list and decision from spoiling the next argument.

## 4. Accurate decisions with conditional bounds

Suppose each family has at most $G$ labels. Fix $i$ on one side. Make a panel on $H_i$ of size parameter $g$ with report $W$. This is the gate. Its report will be visible to every person making or combining estimates below. To begin, take the first visible vote of this panel as the estimate $Y$.

In one round, for **each** opposite label $j$ make a fresh panel on $H_j$ of size parameter $m$ with report $S_j$. One person sees $Y,W,S_j$. Combine the resulting decisions in a binary tree, each internal person seeing two children and $W$. The root becomes the new $Y$. A single decision needs no tree. Repeat with fresh panels in each round, keeping the gate. All links are fixed. This use of a previous estimate and a possible new source of information is related to Chen, Lemma 5. The tree lets us compare to the best improvement in any equilibrium without knowing its location.

If $Y$ has error $p$, for some $j$ the event that $Y$ is wrong and $H_j$ good has probability at least $p/G$. The person seeing that $j$'s report could copy $Y$ except on balance, then follow the judge. The report is fresh conditional on the full history before this round and the state. Section 3 bounds the probability of losing a correct guess by $e^{-\gamma m}$. On those covered errors the chance of missing a correction is at most the same. Optimality and the ability to copy either child give the next estimate error

$$
p'\le(1-1/G)p+2e^{-\gamma m}.
$$

Take $T\ge1$, $m$ large enough for $2G e^{-\gamma m}\le e^{-T}/2$ and $\lceil G(T+1)\rceil$ rounds. The last estimate $Z_i$ has error at most $e^{-T}$. All intermediate people have error at most $e^{-\tau}$, since they can use either a label or the first gate vote.

Fix a good $h$ for $i$ and a desired action $d$. Of the gate patterns $w$ that are balanced with judge $d$, keep those satisfying

$$
P_d(W=w\mid H_i=h)>
e^{D+Am+2\Lambda}P_{1-d}(W=w). \tag{7}
$$

Notice the unconditional law of $W$ given state $1-d$ on the right. By Section 3 the discarded mass under the left law is at most $e^{D+Am+2\Lambda-\gamma g}$. Choose $g$ large enough that this and $e^{-\gamma g}$ sum to at most $1/2$.

For any such retained $w$, any panel pattern $s$ and any $j$ in any round, take a good $h'$ for $H_j$. From (4) and conditional independence of the two panels,

$$
P_d(W=w,S_j=s)\ \ge\ e^{-D-Am} P_d(W=w\mid H_i=h).
$$

In state $1-d$ this joint probability is at most $P_{1-d}(W=w)$. Even with adverse prior and private signal, (7) therefore forces action $d$ on seeing $w,s$. In the first round $Y$ is already in $W$. Every leaf is forced and hence the internal nodes see only forced decisions conditional on $W=w$. They too are forced by (7), now using $P_d(H_i=h)\ge e^{-D}$. The same applies in every subsequent round because the preceding root is forced given $w$. No union bound over rounds or labels is needed.

The retained set has probability at least $1/2$ in state $d$ conditional on $h$. By the bounded likelihood ratio for the fresh gate signals the probability in the other state given $h$ is at least $\frac12\exp(-\Lambda(g+\lceil Kg\rceil+1))$. Consequently for a constant $B$, both values of $Z_i$ have probability at least $e^{-Bg}$ in **both** states conditional on **any entire pre-stage history** with $H_i=h$. Indeed the gate depends on that history only through $h$, and every continuation at a retained pattern gives the forced decision up to null events. It follows that observing $Z_i$ given $H_i=h$ adds at most $Bg$ to the magnitude of the log odds.

We use separate fresh people to build estimates for all labels on both sides. Conditional on the pre-stage history and the state, their constructions are independent. The parameters can be taken with

$$
m=O(T+\log(2G)),\qquad g=O(1+D+m). \tag{8}
$$

## 5. Correcting arbitrary realized evidence

Here and in Section 6 all groups are local to a common observation $H$ and the analysis is at any responsive $h$. Evidence of a subset of actions means its log likelihood ratio conditional on $h$. The subset is a fixed set of indices when the ratio is evaluated. Later we create labels for all allowed subsets, so the analysis can identify a useful one after the realization.

We need the following version of [Sugano's finite network lemma](https://arxiv.org/abs/2612.21919v1), Lemma 1 and Appendix A, with a lower bound on probabilities of the chosen observations. We give the argument to make that qualification explicit. This section uses his construction of evidence against unanimity and fine adjustment. The probability requirement matters with arbitrary tie rules.

**Correction lemma.** In a fixed group of $M$ people every feasible realization has two subsets with evidence in

$$
[-3\eta/4,-\eta/4]\quad\text{and}\quad[\eta/4,3\eta/4],
$$

respectively. The realized pattern on each chosen subset has conditional probability at least a constant $\rho>0$ in both states.

### 5.1. Making decisions with prescribed precision

For every sufficiently large $R$ we can use $O(R)$ first movers and one observer per initial segment. At some segment length the observer has both error probabilities $\exp(-R+O(\sqrt R))$. The length depends on conditional laws and $h$, independently of the realization.

To verify this, write $X_l$ for the evidence from first mover $l$, $S_r=\sum_{l\le r}X_l$, and

$$
C_r=-\log \min_{0\le t\le1}E_0\exp(t S_r)
$$

with $h$ understood. Each factor of the transform is at most one by Hölder and at least $e^{-\Lambda}$. At $t=1/2$ each is bounded away from one by (5) and compactness. Thus $C_r$ grows at least linearly from zero and has increments in $[0,\Lambda]$. Choose the first $r$ with $C_r\ge R$, so $r$ is of order $R$.

At the interior minimum the probability law tilted by $\exp(t S_r+C_r)$ relative to state 0 makes $S_r$ centered, with independent summands. Its variance is between positive constants times $r$ by (5) and bounded tilting of each vote. The fourth moment is $O(r^2)$ by expanding in centered summands. Hölder gives $E|S_r|\ge (E S_r^2)^{3/2}/(E S_r^4)^{1/2}$ in this law. The positive and negative parts have equal means. Hence each of $S_r,-S_r$ has probability bounded below in $[c_1\sqrt r,c_2\sqrt r]$ for sufficiently small $c_1$ and large $c_2$. Indeed the lower portion contributes at most $c_1\sqrt r$ to the positive-part mean and the upper tail at most $E S_r^2/(c_2\sqrt r)$.

In either band the decision is forced by the sign for large $R$. To return to state 0 multiply by $\exp(-C_r-t S_r)$, and to state 1 by $\exp(-C_r+(1-t)S_r)$. The two bands give the lower error bounds. For the upper bounds an error in state 0 requires $S_r\ge-2\Lambda$ and in state 1 requires $S_r\le 2\Lambda$. This proves the assertion, including the lower bounds under arbitrary ties. A decision of precision $R$ now contributes signed evidence of magnitude $R+O(\sqrt R)$.

### 5.2. Either sign after any history

We first obtain negative evidence bounded away from zero, even if everyone votes 1. Take two independent decisions $U_1,U_2$ of precision $R$. Share these across a fixed number $b_0$ of groups. In each group independently make a decision $Y$ of precision $R/4$, then let a person see $U_1,U_2,Y$ in addition to $H$, producing $V$. For sufficiently large fixed $R$ this is their majority deterministically. Agreement of the two stronger decisions dominates $Y$, while disagreement leaves only $O(\sqrt R)$ from them. Use all candidate segment lengths with the associated observers and continuations so the needed triples are present for every law.

Write $z_{1y}$ for social log odds given $H,V=1,Y=y$. Then

$$
z_{10}=7R/4+O(\sqrt R),\qquad z_{11}=5R/4+O(\sqrt R).
$$

The first observation implies both strong decisions were 1. The second requires at least one to be 1, an event of probability $\exp(-R+O(\sqrt R))$ in state 0 and close to one in state 1, independent of $Y$ given $h$ and the state.

For each group use many fresh lists of first movers. For each list and each nonempty prefix add a person seeing that prefix, $V,Y$ and $H$. In the analysis select the shortest prefix whose all-zero evidence has magnitude exceeding $z_{11}+\Lambda$. By (5) all these lengths are at most a fixed $q$, and the magnitude is at most $z_{11}+2\Lambda<z_{10}-\Lambda$. Thus on $(V,Y)=(1,0)$ all the selected observers vote 1. On $(1,1)$ a zero prefix forces 0 and a positive unanimous prefix forces 1.

Let $U$ be the event $U_1=U_2=1$ and $F$ the event of unanimity for 1 among the selected observers in a group. Given $U$, $V=1$ in every group. In state 0, $F$ has probability at least $3/4$ because $Y=0$ suffices. In state 1, $Y=0$ has probability at most $1/8$ for large $R$. When $Y=1$ each list independently has chance at least $\epsilon^q$ of forcing a zero. Use enough lists that the chance of avoiding this on all lists is at most $1/8$. Thus $P_1(F\mid U,h)\le1/4$. Given $U,h$ and the state the groups are independent. The event $U$ together with all $F$ has evidence at most $3R-b_0\log 3$, negative by at least $\log 2$ with sufficiently many groups. This event has uniformly positive probability in both states, by $U$ and all the $Y=0$ events, using Section 5.1.

On any other realization either some $U_i=0$, giving negative evidence, or $U$ holds and a selected observer votes 0. Then some first mover in her prefix voted 0. That single vote gives negative evidence. Both cases have the required probability bound on the observation actually used. A separate copy with states and action labels exchanged gives positive evidence. We have obtained both signs with magnitudes between fixed $w>0$ and $W<\infty$.

### 5.3. A small difference

We record a calculation used twice. Suppose the visible first votes have total evidence $v$, and a judge sees them and $m$ hidden first votes along with $H$. Write $g_-$ for the magnitude of all-zero hidden evidence. Suppose for a fixed constant $C_0$,

$$
\Lambda< g_--v-\Lambda\le C_0. \tag{9}
$$

Then $v\ge m\lambda-\Lambda-C_0$. Given the visible list, the judge votes 0 with probabilities $r_0,r_1$ in the two states. All hidden zeros force 0. Each hidden 1 adds at least $2\lambda$ relative to that case, so 0 requires at most a fixed number $J_0$ of hidden ones, since $|z|,|L|\le\Lambda$. Hence

$$
\epsilon^m\le r_0\le\sum_{j=0}^{J_0}{m\choose j}(1-\epsilon)^{m-j},\qquad
r_1\le e^{\Lambda-v}r_0.
$$

For the last inequality integrate the likelihood ratio of the hidden votes and judge's signal on the rejection event. On this event that ratio cannot exceed $e^{-z-v}$. For large $m$, both $r_0$ and $r_1/r_0$ are at most $1/2$. Seeing confirmation by the judge adds

$$
\Delta=\log((1-r_1)/(1-r_0))\in[\epsilon^m/2,2r_0].
$$

For $m$ sufficiently large and bounded above by a fixed finite number, this is uniformly positive and can be made uniformly less than $\eta/8$.

Take enough first movers to have $k+m_{\max}$ equal votes on every realization, with $k$ large and $m_{\max}\lambda>k\Lambda+2\Lambda$. Include judges for every possible choice of $k$ visible and up to $m_{\max}$ additional votes. For $k+m_{\max}$ ones, take $k$ as visible and stop at the shortest hidden list with $g_->v+2\Lambda$. Now (9) holds with $C_0=2\Lambda$ and $m$ is large since $v\ge k\lambda$. The judge certainly confirms on the actual votes. Either the visible list or the list with judge can be used. Both observations have uniformly positive probability. With zeros, reverse the signs. Thus the realized evidence admits two choices differing by an amount between $\delta>0$ and $\eta/8$.

Repeat in independent copies until switching each choice in turn from lower to higher moves the sum by more than $2(W+\eta)$. The midpoint of the resulting range is bounded by a fixed constant. Shift it to within $W$ of zero using the appropriately signed choices of Section 5.2 in sufficiently many other copies. Each shift has magnitude in $[w,W]$ and we stop on crossing zero, using empty subsets elsewhere. The resulting increasing list starts below $-\eta$, ends above $\eta$, and has successive gaps less than $\eta/8$. It reaches both intervals required in the correction lemma. Since we combine a fixed number of independent observations each with a uniform conditional probability bound, the lemma follows.

## 6. Keeping every label usable

Section 5 lets us choose a subset to offset almost any realized evidence. We also need a converse. For every **fixed** new label we must exhibit at least one good value with controlled probability, whatever equilibrium is used. Pruning labels retrospectively would change the network. This is why we need the next finite group.

### 6.1. A finite selection of observations

There is a finite local group based on $H$ and a finite list of allowed subsets. At every responsive $h$ the following hold, with positive constants $\rho_*,W_*$.

* For every realization, at least one allowed subset shows a pattern of probability at least $\rho_*$ under either state.
* On **each** allowed subset the possible evidence values include a list from $l$ to $u$ in increasing order, with $u-l>4\Lambda$, gaps at most $\eta/4$, and each pattern used having probability at least $\rho_*$ in both states. The endpoints may depend on the subset and $h$. All evidence magnitudes are bounded by $W_*$.

Start with $k$ visible first votes and two judges. Each sees the visible list, $H$ and her own list of hidden first votes. Their hidden lengths are $m_1,m_2$ with

$$
m_2\lambda>m_1\Lambda+4\Lambda,\qquad
k\lambda>m_2\Lambda+4\Lambda.
$$

Choose $m_1$ sufficiently large for (9) and the arguments below. The permitted subsets consist of the visible votes and **one** judge. At realized visible evidence $v$, if $|v|>m_1\Lambda+2\Lambda$ the shorter judge is forced. Otherwise either outcome of the longer judge can be forced with unanimous hidden votes of its sign. Since each first vote has probability at least $\epsilon$, one of the two choices always shows a pattern with a uniform lower probability bound.

Now fix either judge. Four possible patterns on this subset will provide a small difference, despite potentially different likelihoods for different voters. Start with all visible votes 1. Flip a prefix to zeros until the first time $v<g_--2\Lambda$, where $g_-$ is for this judge. This is possible, and at the crossing (9) holds with $C_0=3\Lambda$. The prefix is long since $k$ can be chosen arbitrarily large compared to $m_2$. Split it into two parts $A,B$, both long enough that restoring either increases the evidence by more than $6\Lambda$.

Let $F(S)$ denote evidence of flipping exactly $S$ from the initial list and seeing the chosen judge vote 1, for $S=\varnothing,A,B,A\cup B$. In the first three cases the judge is forced because $v>g_-+2\Lambda$. In the fourth, her confirmation contributes $\Delta$ from Section 5.3. Thus the visible terms cancel exactly to give

$$
F(\varnothing)+F(A\cup B)-F(A)-F(B)=\Delta\in[\delta_*,\eta/8] \tag{10}
$$

for some $\delta_*>0$. Each of the four patterns has probability at least $\epsilon^k/2$.

Take many disjoint copies of this group, with a fixed choice of judge on each. The vectors of four $F$ values lie in a fixed bounded box. With a fixed finite number of copies large enough, two have corresponding entries within $\delta_*/8$ by partitioning the box. For this pair compare the assignments $(\varnothing,A\cup B)$ and $(A,B)$, using each copy's own sets. By (10) the former has higher combined evidence by an amount in $[\delta_*/2,\eta/4]$. In every unpaired copy use the first pattern. The patterns just constructed are hypothetical, so we may choose them jointly by conditional independence.

Repeat the entire collection in enough disjoint copies that switching one pair at a time spans more than $4\Lambda$. Allow every combination of judge choices. For actual realizations use the shorter or longer judge as appropriate separately in each copy. The number of people is fixed, so a uniform positive lower probability bound for all the selected patterns follows by multiplication. This proves both assertions.

### 6.2. Forming the next families

For each $i$ add three kinds of fresh people local to $H_i$, disjoint from Section 4 and from one another.

1. Use $f$ first movers.
2. Use the group of Section 6.1.
3. Use $b$ copies of the correction lemma.

A child label observes $H_i$, $Z_i$, all $f$ actions, one allowed subset from the second group and **any** subset in each correction copy. Include all these labels in the same family as $i$. The child's risk is at most $e^{-T}$ by $Z_i$. All the new people have error at most $e^{-\tau}$ by $H_i$.

Take $f=O(1+g)$ large enough that

$$
f\lambda>2(Bg+W_*+M\Lambda+2\Lambda+1),
$$

and $b=O(1+g)$ with

$$
b\eta/4> \eta+Bg+f\Lambda+W_* .
$$

Fix a sufficiently small constant $\xi>0$ so that $\xi b\le f\lambda/4$, possible with these linear choices. In a correction copy, for **any fixed subset**, we can choose some pattern with evidence at most $\xi$ and probability at least $\rho_\xi>0$ in both states. Indeed its likelihood ratio $Q$ has state-0 mean one, so $P_0(Q\le e^\xi)\ge1-e^{-\xi}$. There are at most $2^M$ patterns and $Q\ge e^{-M\Lambda}$. Likewise there is a pattern with evidence at least $-\xi$ and the same probability bound.

Mark a child value good when its parent value is good, the final social log odds lie in $J$, the Section 6.1 pattern has probability at least $\rho_*$ and each correction pattern has probability at least $\min(\rho,\rho_\xi)$. These local probability tests are in both states conditional on the parent value. Given that value and the state, the fresh local groups are independent of each other and of $Z_i$, because only $H_i$ enters their behavior from outside. Their evidence contributions therefore add to the updated log odds from $(H_i,Z_i)$.

**Coverage on actual histories.** Take a parent at a good value in each family. Keep the realized $Z_i$ and first votes and choose a subset as in the first assertion of Section 6.1. The log odds differ from $z_0$ by at most $\eta+Bg+f\Lambda+W_*$. In the realized correction copies move toward $J$ until entering it, using the correction lemma. Each step is at least $\eta/4$ and at most $3\eta/4$, so there are enough and none can skip $J$. Use empty subsets in the remaining copies. This gives a good child in each family.

**A witness for every fixed child label.** Fix a good parent value and either value of $Z_i$. For the prescribed correction subsets choose hypothetical patterns as above with evidence at most $\xi$ when the running sum of correction evidence is positive and at least $-\xi$ otherwise. Its final absolute value is at most $M\Lambda+\xi b$, by induction using the bound $M\Lambda$ on each term. For the prescribed choice in Section 6.1 take the midpoint of its list as a temporary contribution. The total offset from $z_0$ including this midpoint, parent, decision and corrections is at most

$$
\eta+Bg+M\Lambda+\xi b+W_*< f\lambda.
$$

The $f$ first votes range from all zeros to all ones by flipping them in order. Their evidence starts at most $-f\lambda$, ends at least $f\lambda$ and changes by at most $2\Lambda$ each time. Choose a prefix of flips bringing the temporary total within $2\Lambda$ of zero. Since the list has half-span greater than $2\Lambda$, replacing its midpoint by a suitable actual list entry leaves an offset of at most $\eta/4$. This is a good child value.

**Opposite-family probability.** Take any two marked child values across the families. Their specified parents jointly occur with probability at least $e^{-D}$ in either state. Given any full pre-stage history with those parent values, each specified decision has probability at least $e^{-Bg}$. Each specified local observation has probability bounded below as in its marking test, and each first vote has probability at least $\epsilon$. The fresh resources are disjoint even across the two families. Multiplication and then averaging over the old histories prove (4) with

$$
D'=D+2\big(Bg+f\log(1/\epsilon)+\log(1/\rho_*)+
b\log(1/\min(\rho,\rho_\xi))\big). \tag{11}
$$

This also verifies feasibility of the witness construction. In particular no bounds on the probability of a full pre-stage history were used.

## 7. Sizes and rates

Let $q$ bound the lengths of the observations $H_i$ and put $R=1+D+q+\log(2G)$. At a step targeting $T\ge1$, (8) gives $m,g=O(R+T)$ and $f,b=O(R+T)$. Formula (11) has the same order. The new labels per old label number at most a constant times $2^{Mb}$ and the new length is at most $q+O(R+T)$. Thus for a fixed $K_0$,

$$
R'\le K_0(R+T).
$$

Every new person sees at most $O(R+T)$ actions. The judges see the inherited observation and their votes. A person in a tree sees a gate, plus at most one report and a previous decision or two child decisions. A local correction uses a fixed number of people beyond the inherited observation. In particular even if $G$ is large there is no agent who needs to see all the reports. Each of at most $2G$ estimates needs $O(G(T+1))$ rounds with $O(G(m+1))$ fresh people per round plus its gate. The total stage size is at most $\exp(O(R+T))$.

Choose a constant $T_1\ge R_1$ for the initial parameters and $T_{k+1}=L T_k$ for fixed $L>2K_0+1$. Then $R_k\le T_k$ at the start of each stage. Before each stage ends include $\lceil e^{T_k}\rceil$ further people observing a fixed newly built label, whose risk is at most $e^{-T_k}$. They are ignored thereafter. These people ensure the bound on the number of observations in terms of the person's own index. The cumulative number of people through stage $k$ is at most $e^{C_1 T_k}$ for a fixed $C_1$. For a person $n$ in stage $k\ge2$,

$$
T_{k-1}\le\log n\le C_1 T_k,\qquad e_n\le e^{-T_{k-1}}.
$$

Hence (2) holds with $c=1/(C_1L)$ after adjusting constants for the finite first stage. Every length and index choice in the network has used only the quantitative bounds. All references to conditional laws, marked values and selected subsets serve to verify that network. This proves Theorem 1.

## 8. The cost of fresh information

For Theorem 2, write $H^{(N)}$ for the complete action history. Let $A_n$ be the event that the social log odds of person $n$ belong to $[-\Lambda,\Lambda]$. It is determined by her observed actions. Conditional on that observation her expected error on $A_n$ is at least $r$. This number is positive since the posterior after one signal then has log odds in $[-2\Lambda,2\Lambda]$. Hence

$$
E_N\ge r\sum_{n\le N}P(A_n).
$$

Outside $A_n$, conditional on the full preceding history the action is deterministic and the same in both states. On $A_n$ it is obtained from the independent signal by a rule with possible independent randomization. By the chain rule for relative entropy and data processing,

$$
D(P_d^{H^{(N)}}\Vert P_{1-d}^{H^{(N)}})
\le D_{d,1-d}\sum_{n\le N}P_d(A_n). \tag{12}
$$

On any subsequence with $E_N=O(\log N)$ choose a person $j\le N$ with error at most $E_N/N$. Her decision has both conditional errors $O(\log N/N)$ because the two prior masses are fixed and positive. Applying data processing to that one bit bounds the left side of (12) below by $(1-o(1))\log N$ for each direction. Indeed if $p=P_d(x_j=d)$ and $q=P_{1-d}(x_j=d)$ the binary divergence is at least $p\log(1/q)-\log2$. Weight the two bounds on $\sum P_d(A_n)$ by the prior probabilities and multiply by $r$. This gives (3) along every such subsequence, which suffices. The binary formulas follow by taking the signal whenever the social odds allow it, including ties, and computing the two-point divergence.

The bound concerns the sum of errors. It does not give a positive lower bound of order $1/n$ on every particular $e_n$. In particular it leaves a wide interval of possible best exponents. We next show how to attain some positive exponent even with bounded neighborhoods under the hypotheses of Theorem 3.

### 8.1. Sharpening the bound by observing what a vote reveals

The signal can be much richer than the vote. Write $\pi_1=\pi,\ \pi_0=1-\pi$ and $d(x,y)$ for the relative entropy between Bernoulli laws of means $x,y$, with $d(x,x)=0$. At social probability $p$ of state 1 let $u_s$ be the conditional chance of voting 1 in state $s$ for any allowed optimal rule on the private signal. Put $R=(1-p)u_0+p(1-u_1)$. For positive weights $w_s$ define

$$
 B_w=\sup \frac{w_0(1-p)d(u_0,u_1)+w_1 p\,d(u_1,u_0)}{R},
$$

where the supremum covers $0<p<1$ and those rules. It is finite. Outside $[-\Lambda,\Lambda]$ in log odds the numerator vanishes, and inside we have $R\ge r$ and data processing. It is positive for distinct signal laws by considering $p=1/2$. Let $\alpha_s$ denote the conditional error in state $s$ of the action at an independently and uniformly selected index up to $N$. Then

$$
 B_w E_N \ \ge\ \sum_{s=0}^1 w_s\pi_s d(1-\alpha_s,\alpha_{1-s}),\qquad
 \liminf_N E_N/\log N\ \ge\ (w_0\pi_0+w_1\pi_1)/B_w.
$$

Indeed, in the chain rule conditional on the full past, the probability of a vote depends only on the observed subvector and state. On averaging the two directional contributions over the prior and that subvector, their weighted sum is precisely the mean numerator above. The mean denominator is the error. Summing and applying data processing to the randomly selected action gives the finite inequality. The subsequence argument of Section 8 applies since $\pi_0\alpha_0+\pi_1\alpha_1=E_N/N$. Choosing $w_s=1/D_{s,1-s}$ gives $B_w\le1/r$, so the family recovers (3).

For a finite signal alphabet it suffices to test the two endpoint rules at each possible signal tie. Between ties the ratio is linear fractional in $p$. At a tie, arbitrary splitting of the tied likelihood class gives a mixture of the two endpoint channels, and relative entropy is jointly convex with the denominator linear.

For example take equal priors and probabilities $(0.6,0.3,0.1)$ in state 0 and $(0.1,0.3,0.6)$ in state 1. With unit weights the candidates up to reflection are deterministic votes or $(u_0,u_1)=(0.1,0.6)$ at $p=1/7,1/2$. They give

$$
 \frac{1}{B_w}
 =\min_{p\in\{1/7,1/2\}}
 \frac{0.1+0.3p}{(1-p)d(0.1,0.6)+p\,d(0.6,0.1)}
 \simeq 0.24663 .
$$

The simpler constant is $1/(3.5\log 6)\simeq0.15946$, since the minimum one-signal error is $1/7$ at either extreme prior. By joint convexity the finite inequality here gives $B_w E_N\ge d(1-E_N/N,E_N/N)$. At a million people its lower crossing is about 3.126 expected errors. These are lower bounds only. A [separate calculation](https://github.com/phyous/math/blob/main/studies/lessons/challenge.py) checks the constants, tie randomization examples and the interpolation step used below.

## 9. Bounded neighborhoods

We now prove Theorem 3. We keep the two families and the bound (4), but replace the panels, the correction mechanism and the way child labels are formed. A child will observe just **three** decisions. Two of them must disagree to certify fresh information. Strengthening one through a series of small changes will restore responsive odds. This is related to [Chen](https://arxiv.org/abs/2612.33492v1), Lemmas 2–6. To obtain the rate we need both a dense enough series of attainable strengths and a limit on how many assignments of people we must try. Sections 10–12 establish these features.

Let $\ell_-<0<\ell_+$ be the extreme private log likelihood ratios, with both endpoint events of probability at least $a_*>0$ in either state. Call $h$ **active** when its social log odds $z$ belong to $[-\ell_+,-\ell_-]$. This includes $J$. At either boundary the specified tie rule favors the endpoint signal's direction because of (1). Thus at any active value each first mover takes either action with probability at least $a_*$. At any inactive value every person in any local group takes the same action. Induct in order, since deterministic predecessors add no information given $h$.

### 9.1. Disagreement and informative positions

There is a fixed finite local group $F$ whose actions include both signs on every feasible realization at any $z\in J$. Take enough copies from the correction lemma that the sum of negative choices is below $-2\Lambda-1$ and the sum of positive choices above $2\Lambda+1$. Add one person for every possible union of subsets, seeing that union and $H$. The two indicated people must disagree.

At **every active value**, the action of **every fixed position** in $F$ satisfies bounds of the form (5) with possibly smaller constants. First, both outcomes occur. If that person always acted 1 given $h$, her social log odds before her own signal would have to exceed $-\ell_-$ strictly at every feasible local observation. Otherwise the negative endpoint would produce 0. The corresponding social probabilities average to $P(\theta=1\mid h)$ because she sees $H$, a contradiction. The same reasoning excludes always acting 0. Every feasible pattern in $F$ has conditional probability at least $a_*^{|F|}$ in each state. At any internal decision either the action is forced or the two endpoint events give both choices.

For the uniform gap, let $p$ be this person's final posterior probability of state 1. At each social log odds, at least one of the two endpoint signals gives final log odds of magnitude at least $(\ell_+-\ell_-)/2$. Thus $E[|p-1/2|\mid h]$ is bounded below by a positive constant. Among those voting 1, $p\ge1/2$, and among those voting 0, $p\le1/2$. The conditional means in these two classes are separated by at least that same constant. Multiplying their difference by the two class probabilities gives $\operatorname{Cov}(\theta,x\mid h)$ for this vote $x$, since the posterior uses all of $h$ and determines the correct class away from ties. More explicitly, $E[\theta\mid h,x]=E[p\mid h,x]$ by conditioning. The covariance equals $P(\theta=1\mid h)P(\theta=0\mid h)(u_1-u_0)$. This proves the gap. The evidence magnitudes are bounded above by $|F|\Lambda$. The argument also applies to a single first mover.

### 9.2. Reliable decisions of adjustable strength

Given an active $h$, use $N$ first movers, or $N$ independent copies of one fixed position of $F$. A further person seeing these $N$ votes and $H$ produces a decision $U$. The votes are identically distributed conditional on $h$ and the state. In the second case the copies use the same fixed tie rule and the same local graph. By Section 5.1 applied at length $N$, the two conditional error probabilities $t_d=P_d(U\ne d\mid h)$ satisfy

$$
-\log t_d=N I+O(\sqrt N),
$$

where $I$ is minus the log minimum of the single-vote transform there. It depends on $h$ and the chosen position but is bounded above and below by positive constants. Indeed the transform of the sum factors into an $N$th power and the tilted-moment argument was uniform. By taking $N$ large we can ensure unanimity among the $N$ votes forces the matching decision, since individual evidence in favor of a vote is bounded below.

Use ternary trees with local observers seeing $H$ and three children, on disjoint fresh subtrees. If the children's two negative log errors are all in $[r,s]$ with large $r$ and $s\le1.7r$, the evidence of each child has magnitude between $r-1$ and $s$. Since $2(r-1)-s>2\Lambda$ for large $r$, majority is forced. If the three error probabilities in a given state are $x,y,z'$, the new error probability is

$$
P(x,y,z')=xy+xz'+yz'-2xyz'. \tag{13}
$$

Its negative log lies in $[2r-\log 3,2s]$, by considering a particular pair of errors for the lower probability bound and all pairs for the upper probability bound. Starting at $[r_0,s_0]$ with $r_0$ large and $s_0/r_0\le1.6$, the interval at height $k$ lies inside

$$
[2^k(r_0-\log 3),\,2^k s_0].
$$

This keeps the ratio below $1.7$ and proves forced majority throughout by induction. In particular, for trees over copies of $U$, both conditional errors have negative logs between $c_2\,2^k$ and $C_2\,2^k$ for fixed $0<c_2<C_2$ uniformly in active $h$. All neighborhood sizes in such trees are bounded provided $H$ has bounded size.

## 10. Compressing both the gate and the reports

A replacement panel of parameter $m\ge1$ consists of two first votes and, separately, the root of a tree over $U$ based on first movers with $m\le2^k<2m$. Only those three decisions are shown. Call the report balanced when the first votes disagree. They are independent of the root given $h$ and the state. Balance implies activity. On any active value it has probability at least $\delta=2a_*^2>0$, and every report pattern has probability at least $e^{-A m}$ with a sufficiently large constant $A$. The probability of balance and a wrong root at any $h$ is at most $e^{-\gamma m}$ for a constant $\gamma>0$, by Section 9.2.

Use Section 4 with these panels. The error recurrence becomes

$$
p'\le(1-\delta/G)p+2e^{-\gamma m}.
$$

Indeed, on covered errors the chance of balance and correction is at least $\delta-e^{-\gamma m}$. Increasing the constants in $m$ and the number of rounds by fixed amounts or factors suffices. In the gate argument the good-state probability of balance and a correct root is at least $\delta-e^{-\gamma g}$, so the same retained-set proof works with $\delta/2$ in place of $1/2$. To transfer this probability to the other state, use the lower bound $e^{-Ag}$ for **each** report pattern on active values. Counting all the tree's raw signals for this transfer would give too weak a bound. We again have (8), error at most $e^{-T}$, and probability at least $e^{-Bg}$ for each $Z_i$ value in each state given every old history with $H_i$ good. The number of people per panel is polynomial in its parameter since a depth $k$ tree has $3^k$ leaves. Each report has just three bits.

## 11. A fine sequence of precisions

We will need a family of possible roots $Y$ whose information ranges from a fixed amount to order $T+D+\log(2G)$. For **both** possible outputs, in **both** states and at **every** active $h$, consecutive log probabilities must be close. A tree with one more level can roughly double the negative log error, so using only the depths would omit too many possible strengths.

Use $U$ based on first movers, let $V$ use $\lceil 1.4N\rceil$ first movers instead, and let $W$ be a majority of three independent $U$ decisions. The letter $W$ here is unrelated to the gate. For $L=NI$ at a fixed $h$, both negative log errors for the respective decisions are in

$$
[0.99,1.01]L,\quad [1.38,1.42]L,\quad [1.96,2.04]L
$$

by taking $N$ sufficiently large in Section 9.2. Fix this $N$.

For a tree of depth $l$ move in two phases, from all leaves of type $U$ to all of type $V$, then from $V$ to $W$. Within a phase consider $j=0,\ldots,3^l$ advanced leaves. Distribute the number $j$ among the three subtrees as evenly as possible, assigning any extras to the first children in order. Recurse in each subtree. Increasing $j$ by one advances just one leaf. Every level computes majority by the interval comparison of Section 9.2 within each phase. At the endpoint the tree has precisely the decision law of depth $l+1$ on $U$ leaves.

Here is why the probability steps become small. In each state measure the largest absolute change of log error between consecutive trees at height $l$. At height zero this is at most a fixed $Q$ for both phases uniformly over active $h$. Suppose the bound at the previous height is $Q'\le Q$. At the top a single child changes, say from error $x$ to $\tilde x$. The two others have errors $y,z'$. Their numbers of advanced leaves are equal or adjacent to those of the changing child at either endpoint. Consequently throughout the interval between $x$ and $\tilde x$ the first argument of (13) is at most $e^Q$ times each of the others. In that interval,

$$
0\le \frac{\partial\log P}{\partial\log x}
=1-\frac{yz'}{P}\le 1-\frac{1}{1+2e^Q}=\sigma<1 .
$$

Thus the bound becomes $\sigma Q'$. By induction the log error changes at most $\sigma^l Q$. The same bound applies to log success probability, since all errors are below $1/2$. Starting at a fixed $l_0$ large enough, consecutive log probabilities for each output differ by at most $\eta/4$. At every height $l$ the negative log errors are between positive constant multiples of $2^l$, by the same comparison as before.

This argument requires neither identical statewise errors nor a vote margin assumption at the bottom decision. In particular, it accommodates ties when the parent observation lies at the boundary of activity.

## 12. Generating useful triples at bounded cost

Fix a parent label $i$. In addition to $Z_i$, use new local groups based on $H_i$, with resources for $X$ trees and $Y$ trees kept disjoint from one another and from $Z_i$. For each candidate pair of roots form a child observing just $(Z_i,X,Y)$. Conditional on the state and $H_i$ the three decisions are independent, since $X,Y$ are separate local constructions. We will keep only children with some positive-probability triple for which $X\ne Y$ and the social log odds are in $J$. Mark all such triple values good. This selection is made **before** any play. With fixed signal law, network so far and tie rule, the probabilities are determined. Omitting unused labels affects only later neighborhoods.

### 12.1. Forcing either side

In a depth $k$ majority tree, prescribing the same action at $2^k$ leaves suffices to force it at the root. Choose the first two children at each internal node and continue recursively there. We only vary assignments to these leaves. Enumerating subsets of size proportional to $3^k$ instead can destroy the power rate.

For $X$ use depth $k$ trees on $U$ decisions based on a fixed position of $F$. Include all positions as options, using one position throughout each tree. In a pool of $|F|N2^k$ independent copies of $F$, on every history with $H_i$ good, each copy contains both actions. For either desired action, at least $N2^k$ copies show it at the same position. Include an assignment for each subset of that size, routing its votes in index order in batches of $N$ to the prescribed leaves. Use separate copies of $F$ for other leaves. These decisions depend only on the specified votes, $H_i$ and their own signals. Uniform unanimity forces the selected leaves and hence the desired root action. There are $\exp(O(2^k))$ assignments with at most polynomial cost in $2^k$ per assignment. Resources shared across candidate assignments cause no problem because only one root of this type enters a child.

For $Y$ use every tree type in Section 11 from depth $l_0$ through a final $l_1$. At most $C_3\,2^l$ first votes prescribed alike suffice to force a desired output at depth $l$, with constant $C_3$. Indeed each of the three possible leaf types can be so forced with a bounded number of unanimous first votes, including all three constituent blocks for a $W$ leaf. Take a pool of $2C_3\,2^{l_1}$ first votes. Some action $b$ occurs at least $C_3\,2^{l_1}$ times. For each tree include every subset of the pool of the required size, with the canonical assignment as before and fresh first votes for the other leaves. Thus there is a **common** $b$ realized at some root of **each** type in the sequence. The number of types is $O(3^{l_1})$, so the total cost is $\exp(O(2^{l_1}))$. At a fixed $h$ the law of a type does not depend on which assignment we inspect.

### 12.2. Crossing back into the responsive interval

Put $R=T+D+\log(2G)+1$. We choose $2^k$ a sufficiently large constant times $R$, rounded up to a power of two, and $2^{l_1}$ a sufficiently large constant times $2^k$ with the same rounding. Fix any history where $H_i$ is good. Use the action $b$ just found, choose an $X$ realizing $1-b$ and write $u$ for the actual $Z_i$. For each successive type $t$ of $Y$ we have an option realizing $b$. Evaluate the likelihood under state $d$ of this particular triple with fixed indices. It is

$$
p_d(t)=\sum_{h\ \mathrm{active}}
P_d(H_i=h)\,P_d(Z_i=u\mid h)\,
P_d(X=1-b\mid h)\,P_d(Y_t=b\mid h). \tag{14}
$$

All inactive terms vanish because the two local constructions then agree. A good value of $H_i$ has probability at least $e^{-D}$ by (4). At that value each $Z_i$ bit has probability at least $e^{-Bg}$ by Section 10.

At the first type, $p_b$ is at most $\exp(-c_4\,2^k)$ due to $X$, while $p_{1-b}$ is at least $c_5 e^{-D-Bg}$ by the good term, since $l_0$ is fixed. Thus the social log odds differ from $z_0$ by more than $\eta$ in favor of $1-b$ when the first constant in the depth choice is large enough. At the last type, $p_{1-b}\le\exp(-c_6\,2^{l_1})$ due to $Y$, while $p_b\ge \frac12\exp(-D-Bg-C_4\,2^k)$ by the good term and the lower error bound for $X$. The direction now favors $b$ by more than $\eta$ with a large enough second constant. Here all $c_j,C_j$ in these inequalities are positive constants independent of the stage.

By Section 11 the last factor of each summand of (14) changes by a ratio between $\exp(-\eta/4)$ and $\exp(\eta/4)$ in each step, uniformly for all active $h$. This passes to each state sum, so the log odds change by at most $\eta/2$. Some triple therefore has social log odds in $J$. This proves coverage and ensures that the corresponding child survived the selection.

### 12.3. Renewal

Every retained child has risk at most $e^{-T}$ by $Z_i$. For a marked triple and **any** good value of its parent, its three specified decisions occur with joint probability at least

$$
\exp(-Bg-C_5(2^k+2^{l_1}))
$$

in each state conditional on the full old history with that parent value. This follows by the lower probability estimates on all three decisions and independence of their fresh resources. For opposite-family children choose one good value of each parent and apply (4) and conditional independence across the families. We recover (4) with $D'=O(R)$, and have $\log(2G')=O(R)$ by the assignment counts. All neighborhoods in the construction have bounded size. The largest leaf blocks, the networks $F$ and the initial interpolation depth are all fixed once the signal laws and prior are fixed.

Use the calendar of Section 7. Intermediates can copy the inherited observation or a first gate vote. The estimates, assignment costs and length-three labels give the same population and error bounds. New labels refer only to decisions from the stage just built, so all observations refer at most one stage back. This proves the power rate, constant neighborhood bound and claim about earliest observed indices.

Finally fix a private log likelihood ratio of finite support. Before a first feasible tie, the actions are deterministic functions of finitely many log likelihood values. Across all finite networks and such functions there are countably many possible likelihood ratios of observed vectors, independent of the numerical prior if the functions are held fixed. A tie with one more log likelihood value fixes the prior. Thus outside a countable set there can be no first tie, even when the network depends on the prior. All equilibria there agree on feasible histories.

This completes Theorem 3. The argument leaves open whether a constant neighborhood bound with a power rate works uniformly over all equilibria in the setting of Theorem 1. Its nonuniform selection of labels and use of endpoint atoms are substantive restrictions.

## 13. Reproduction and scope

Run `python3 check.py` with the standard library. The script computes exact finite Bayes rules before converting any displayed probabilities to decimals. For a local test of Section 4 it starts with four independent private decisions $a,b,c,f$ of accuracy $2/3$, at equal prior. The gate uses $(a,b)$, and the two report labels use $(b,c)$ and $(b,f)$. This shares a vote across the two sides. Each panel with $m$ visible votes has $m+3$ hidden votes, with $m=3$ on the report side. Start the estimate with the gate judge and perform three binary combinations with fresh reports and the same gate. With eight visible gate votes and fair coins at ties, the successive error probabilities are approximately $0.13990,0.08178,0.07036,0.06585$. With twelve visible gate votes they are $0.12708,0.06879,0.05838,0.05224$.

Across the two sizes and three tie rules the computation examines 1,056 joint gate and report patterns, checks forced decisions throughout the trees and tests lower bounds conditional on the full preceding four decisions. These tiny label families do not guarantee coverage. This is a test of the combination mechanism. Separately the script makes 1,053 checks on the two judge lengths and four-pattern differences in Section 6.1. For Section 11 it uses asymmetric signals with state-0 and state-1 probabilities of a positive signal $1/4$ and $4/5$. It enumerates the input patterns at 255 majority nodes with base sizes 100 and 140, tests both private signals, and checks decreasing adjacent log-error changes by integer comparisons at three social odds including both endpoints of activity.

`formal/Lessons.lean` formalizes discrete parts of the argument in Lean with the standard library. In integer units of log odds it verifies the prefix choices for coarse and fine corrections, the four-pattern cancellation and pairing bounds, and the accumulated drift from preselected subsets. It also proves that fixing the specified $2^k$ leaves forces a common root value at any depth in the ternary majority tree. The probability arguments, limiting rates and full network constructions remain mathematical proofs on paper.
