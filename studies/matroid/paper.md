## Abstract

One independent sample per option suffices to get at least $1/17970$ of the expected offline optimum of any finite matroid, even if the arrival order is chosen after the values, samples and random bits are known. This is a relative increase of $2699/17970$, about $15.02\%$, over the $1/20669$ certificate of Awasthi [2]. We use the existing finite-bit algorithm with different parameters. The largest change to its analysis is to count residual sets only on coordinates where two tilted probability laws can be distinguished. An independent erasure mask implements this comparison. We also bound an overload loss by adding labels at an auxiliary sampling density, and separate small candidate groups from the exponential estimate. A complete Lean proof accompanies the bound.

## 1. One sample and an informed adversary

A matroid describes a family of feasible sets. Subsets of a feasible set are feasible. From a larger feasible set one can always add some element to a smaller feasible set while keeping the latter feasible. For instance, when the elements are links in a network, the allowed sets might be forests. Given link values, the offline optimum is the weight of a maximum-weight feasible set.

Suppose the links arrive one at a time, a decision is irrevocable and the value is seen only on arrival. Each distribution is unknown. The only training data consist of one independent draw per link. Even a private random choice of strategy would be a serious advantage if the arrival order had to be fixed before seeing it. Here the adversary sees that choice as well.

**Theorem 1.** For any matroid $M$ on $n$ labeled elements there is a single measurable policy with $53n+27$ independent fair bits and the following guarantee. Let $S_e,V_e$ be mutually independent nonnegative random variables with $S_e$ and $V_e$ identically distributed for each $e$. The policy sees $S$ in advance. It sees the realized values $V_e$ in any measurable order, including one chosen using $S,V$ and the entire independent seed. It keeps an independent set after every prefix and, for integrable $\operatorname{OPT}_M(V)$, earns integrable reward satisfying
$$
 \mathbb E\,\mathrm{reward}\ \ge\ \frac{1}{17970}\mathbb E\,\operatorname{OPT}_M(V).
 \tag{1}
$$
The policy has no other information about the distributions. There is no restriction on computation in this benchmark.

The formal statement is `Race.bound` at the unchanged `OAI.MatroidProphet.Bound` of [1]. Its stronger finite-bit version is `OAI.MatroidProphet.oneSample_matroid_prophet_improved`. The constant remains small. It is a guarantee for all matroids and all allowed inputs. It says little about a typical instance, or even the best attainable worst case.

OpenAI [3] proved a positive constant for this model. We build directly on the subsequent Lean proofs [2,4–6]. In particular, the structure of the online rule, its feasibility, common contraction of a candidate group, the affine sign count and the telescoping external protection estimate are prior work. We state the parts of those arguments that we use and give the new estimates in full. The proof files recheck the dependencies from source.

The motivating problem in the estimate is simple to state. A finite sample of 0s and 1s may be explained by one of many possible subsets of the coordinates. A separate likelihood bound for every subset can be much too expensive. What matters is how many subsets can actually be distinguished over the noise. We start with this question because the resulting bound does not require matroids.

## 2. The cost of distinguishing subsets

For a finite family $\mathcal R\subseteq 2^Y$ and $H\subseteq Y$ put
$\mathcal R|_H=\{R\cap H:R\in\mathcal R\}$.
Choose $0<s<p<1$, and put $\lambda=s/p-s$. Under the hypothesis $R$, let $P_R$ be the law of independent bits on $Y$ with success probability $s/p$ on $R$ and $s$ elsewhere.

**Lemma 2 (random projection).** If each label is retained in $H$ independently with probability $\lambda$, then
$$
 \sum_{D\subseteq Y}\ \max_{R\in\mathcal R} P_R(D)
       \ \le\ \mathbb E_H\#(\mathcal R|_H) .                    \tag{2}
$$
We interpret the maximum over an empty family as zero. On the right we count distinct traces.

**Proof.** The masses shared by the two possible laws, in order 0 and 1, are $(1-s/p,s)$. This part has mass $1-\lambda$. The remaining mass $\lambda$ is at the input bit. Thus we can generate the output by revealing each input bit independently with probability $\lambda$, and otherwise sampling from the normalized common part.

Give the observer $H$ as well. Distributing the maximum inside the sum over $H$ can only increase the left side. At fixed $H$ two hypotheses with the same trace give the same conditional law. Distinct traces have disjoint output supports because the bits in $H$ are known exactly. The sum of the conditional maxima is therefore exactly the number of traces. This proves (2). $\square$

The sum in (2) is the normalizing sum for maximum likelihood, also called the Shtarkov sum. The shared-mass decomposition is a standard comparison of binary experiments. The useful step here is introducing this comparison *before* counting residuals and after forcing some coordinates to be present. For the full Boolean cube the two sides coincide at $(1+\lambda)^{|Y|}$. A smaller reveal rate would already fail on a single bit. For the empty set and all singletons on $n$ coordinates the cost of counting every hypothesis is $n+1$. The projected bound is $1+n\lambda$ and the actual sum is
$$
 1+\frac{\lambda}{s}\big[1-(1-s)^n\big].
$$
Indeed the empty hypothesis is best on the all-zero output, and otherwise a singleton at any 1 is best. This also shows some room left by (2).

### Forcing generators

Here is the precise form needed below. On a finite universe $U$ let $Y\subseteq U$ be tested, and draw $D$ with independent probabilities $s$ on $Y$ and $\eta$ elsewhere. Write $\widetilde{\mathbb E}$ for this law, where $0<\eta<1$. Set $t=(p-s)/(1-s)$ so $p=s+(1-s)t$. For a prescribed $J\subseteq U$ and $R\subseteq Y$ define
$$
 A_R(D)=p^{-|R\cap D|}(t/p)^{|R\setminus D|},\qquad
 g(e)=\begin{cases}s/p&e\in Y,\\ \eta&e\notin Y.\end{cases}
$$
For families $\mathcal R_J\subseteq 2^Y$,
$$
 \widetilde{\mathbb E}\left[\mathbf 1_{J\subseteq D}
                \max_{R\in\mathcal R_J} A_R(D)\right]
 \ \le\ \prod_{e\in J}g(e)\ \mathbb E_{H\subseteq Y\setminus J}
                  \#(\mathcal R_J|_H),                              \tag{3}
$$
where $H$ has independent retention $\lambda$. Each tested coordinate forced into $D$ costs at most $s/p$, regardless of its membership in the maximizing residual. An untested forced bit costs $\eta$. On $Y\setminus J$ the factor $A_R$ changes each bit law exactly into the law in Lemma 2 since $(1-s)t/p=1-s/p$. The other bits sum out. This proves (3), including overlaps $J\cap Y$.

In `Reveal.lean`, the namespace `TightCorner.Static` contains the proofs `cover` and `mean_budget`. They construct a single pointwise majorant. This majorant sums the mass of a trace once per reveal set. This has the same upper bound and avoids selecting a maximizer.

## 3. A score bound with multiple witnesses

The calculation below is finite. It is useful to spell out its hypotheses so the improvement can be separated from the matroid construction.

Fix $k\ge6$, $N\ge0$ integers. There are families $\mathcal R_J\subseteq2^Y$ and parameters $0<v,\delta\le1$ satisfying for all $J\subseteq U$, $H\subseteq Y\setminus J$,
$$
 \delta^N v^{|J|}\#(\mathcal R_J|_H)
       \ \le\ (1+\delta)^{|J|}(1+v)^{|H|}.                      \tag{4}
$$
A score $S(D)$ is at most $|U|-kN$ and $S(\varnothing)\le0$. For every nonempty $D\subseteq U$ there is a residual $R$ and some integer $0\le j\le |D|/k$ such that at least $k^j$ **distinct** generators $J\subseteq D$ of size $j$ have $R\in\mathcal R_J$. For $L,m>0$ the same residual satisfies
$$
 S(D)\le |R\cap D|-L|R\setminus D|-\frac{m}{k}|D|.               \tag{5}
$$
Neither the residual nor its generators need to be independent of $D$.

Use $x,z\ge0$ and $d>0$ with
$$
 e^{-xd}\le\delta,\quad e^d\le1/p,\quad e^{-Ld}\le t/p,\quad
 e^{-md}\le kz.
$$
For nonnegative $a,b,\ell$ require
$$
 \begin{split}
 1+(1+\delta)z\eta/v&\le e^a,\\
 1+\lambda v+(1+\delta)zs/(vp)&\le e^{a+b},\\
 \eta\log(\eta/s)+(1-\eta)\log((1-\eta)/(1-s))&\le\ell .
 \end{split}                                                    \tag{6}
$$

**Proposition 3.** Write $\mathbb E_\eta$ for independent sampling of all of $U$ at rate $\eta$. At the parameters of §7, if $|U|\ge2$ or $N>0$ then
$$
 d\,\mathbb E_\eta[S(D)-xN]
 \ \le\ a|U|+(b+\ell)|Y|+7/50 .                                  \tag{7}
$$

**Proof for $|U|\ge6$.** By (5) and $j\le |D|/k$ the quantity $e^{d S(D)}$ is at most $(kz)^j A_R(D)$ for $D\ne\varnothing$. Each of the distinct generators can pay $z^j A_R(D)$, so for every $D$
$$
 e^{d S(D)}\le\mathbf1_{D=\varnothing}
       +\sum_{J\subseteq U} z^{|J|}\mathbf1_{J\subseteq D}
                   \max_{R\in\mathcal R_J} A_R(D).
$$
Multiply by $e^{-xdN}$ and take the tilted expectation. By (3) and (4) the term for $J$ is bounded by
$$
 \left(\frac{(1+\delta)z}{v}\right)^{|J|}
 \prod_{e\in J}g(e)\,(1+\lambda v)^{|Y\setminus J|}.
$$
This is the probability calculation that changes the constant. A tested coordinate either contributes the generator factor or has a chance to reveal its bit. The two charges never multiply at one site. The earlier estimate [2, `StaticMoment`] used $(1+v)(1+(1+\delta)zs/(vp))$ for a tested bit. Our replacement is the second left side in (6).

Sum over $J$ by multiplying the two choices independently at each site. The result is at most $\exp(a|U|+b|Y|)$. For the empty-mask exception we have $s,\eta\ge7/25$, hence probability at most $(18/25)^6<7/50$. Adding this to an exponential with nonnegative exponent increases its logarithm by at most $7/50$. Finally Jensen's inequality for the log of the tilted mean, written under the $\eta$ law using the density ratio, gives
$$
 d\,\mathbb E_\eta[S-xN]
 \le \log\widetilde{\mathbb E}\exp(d(S-xN))
          + |Y|\operatorname{KL}(\operatorname{Ber}(\eta)\Vert\operatorname{Ber}(s)).
$$
This proves (7). The KL direction is essential.

**Small groups.** For $|U|\le5$ and $N>0$, $S(D)\le0$. Otherwise $N=0$ and $2\le u=|U|\le5$. Necessarily $j=0$. Equation (4) with $J=\varnothing,H=Y$ gives $\#\mathcal R_\varnothing\le(1+v)^5<2$. Thus one fixed $R$ works for every nonempty $D$. On the empty mask use zero, removing the negative term $-L|R|$ that (5) would have given. Consequently
$$
 \mathbb E_\eta S
 \le [\eta-L(1-\eta)+L(1-\eta)^u]|R|-m\eta u/k .
$$
For $0\le |R|\le |Y|\le u$, (7) follows from four scalar tests
$$
 u\big[d(\eta-L(1-\eta)+L(1-\eta)^u-m\eta/k)-(a+b+\ell)\big]\le7/50
 \qquad (u=2,3,4,5).
$$
Indeed the other two vertices of the triangle in $(|R|,|Y|)$ have $|R|=0$, where the claim is immediate. The tests use the exact parameters below. $\square$

## 4. The online rule and the existing matroid estimates

We specify how the score enters the policy. The source for the prior lemmas in this section is [2] at commit `024ab44d`. Names such as `StaticRank` refer to files in its `Submission/Sampled` directory. We keep its mask architecture, set $k=25$ and use the rates in §7. The proof uses the structural lemmas from those files with the numeric instantiations checked anew.

### First fix all the values

In the auxiliary problem a seed selects an observation mask. Its values are visible from the start and its elements cannot be accepted. Every other value is hidden until arrival. For every fixed vector of nonnegative values we will bound the expectation over the seed of the *minimum over all orders*, with the minimum taken separately at each seed.

This suffices by the sample simulation of [3], formalized in `Simulation` and `Gluing`. Use the training draw $S_e$ on the observation mask and the real value $V_e$ off it. Conditional on any seed the resulting vector has exactly the product law of $V$, so the resulting vector and the seed are independent. The reward of the simulated rule is the reward on that vector, since it can never accept an observed label. For every realization it is at least the minimum over orders. This argument even permits dependence of the order on unused coordinates of both draws. Integrability follows from feasibility and domination by the actual offline optimum.

### Rounding and masks

Write $P=2^{25}$, $\theta=1+2299/2^{34}$, $B=\theta^P$. Draw a uniform phase $q=0,\ldots,P-1$. For $q<20787$ use the auxiliary maximum rule with probability $1/2$, and otherwise run the main rule. The maximum rule observes each item with an independent fair bit and takes the first unobserved positive nonloop beating every observed positive nonloop by fine level $\lfloor\log_\theta w\rfloor$ and a fixed label tie break. Its expected worst-order reward is at least one quarter of the largest fine-rounded nonloop weight. It suffices that the top-ranked one be hidden and the runner-up observed. With just one positive nonloop hiding it suffices.

The main rule rounds each positive value down to $w_i=\theta^q B^i$. Zero values have no level. Priority is higher level first, smaller label first within a level. Use independent masks $H_0,D,C_{\rm raw},T_{\rm raw}$ with rates $h,r,\tau,\tau$, respectively. Set $C=C_{\rm raw}\setminus D$, $T=T_{\rm raw}\setminus D$. The observation mask is $H_0\cup D\cup C$. An independent fair bit chooses a parity. These choices, including the maximum mask, require $1+8+8+18+18=53$ bits per item and $25+1+1=27$ common bits.

An item is a candidate if positive, outside $H_0$ and outside the matroid closure of earlier-priority $H_0$ items. Here $\operatorname{cl}(S)$ consists of the items whose addition would leave the rank of $S$ unchanged. Write $U_i$ for all candidates at level $i$. A level is *listed* if $D_i=D\cap U_i$ is nonempty. Process listed levels in **increasing** level order. All listed levels and the sets $D_i,C_i=C\cap U_i$ on them are known from the observation mask.

### The path of flats

A flat equals its own closure. Given a base flat $F$ and set $D_i$, expand $F$ to the largest flat $X\supseteq F$ maximizing
$$
                 |D_i\cap X|-k\,\operatorname{rank}(X).           \tag{8}
$$
Supermodularity of the objective and closure give existence of a largest maximizer. Start with a path of flats $F(t)$ at integer times, equal to the loops for $t<0$ and the entire ground set for $t\ge0$. At listed position $j$, numbered from zero, set $a_j=-3(j+1)$. Form $X(t)$ by expanding $F(t)$ with $D_i$ at each $t\ge a_j$, leaving it unchanged earlier. Keep this nominal path for level $i$. Replace the working path by
$$
           F_{\rm next}(t)=\operatorname{cl}(X(t)\cup(C_i\cap X(t+1))).
$$
Call the final path $F_*$. For a candidate in this listed group its nominal birth $b$ is the first $t\ge a_j$ with the item in $X(t)$.

At arrival, an unobserved candidate must be in $T$, belong to a listed level and have birth $b\ge a_j+2$ of the chosen parity. In layer $b$ accept greedily in arrival order after contracting $F_*(b-2)$, meaning accept when adding the item raises rank above the base and previously accepted items of that layer. In particular, items in the base are ineligible. Any item in an earlier accepted layer belongs to this base because the paths grow, and eligible birth times differ by at least two. Thus the union is independent after every prefix. This finite collection of mask choices, countably valued comparisons and matroid operations is measurable. See `ChenPolicy.mainCore_feasible` and `hidden_feasible` for the exact rule.

### Three inputs from earlier work

We give the estimates in the form used here. All expectations in them hold for a fixed vector and phase.

* For each listed level $i$ define $\Lambda_i$ as a sum over eligible times $b$ of the rank gained by adding the unobserved tested candidates of that level born at $b$, above the base $F_*(b-2)$ together with all lower listed groups' $T$-candidates entering their respective nominal paths at $b$. Use the increments $X(b)\setminus X(b-1)$ for these lower groups even when their eligibility test would fail. Set $\Lambda_i=0$ for unlisted levels. The count of accepted elements of weight at least $w_i$ dominates $\Lambda_i$. Indeed greediness spans every eligible item in the layer and all its lower-weight accepted competitors are covered by the enlarged base. Multiplying these inequalities by $\beta w_i$, $\beta=(B-1)/B$, and summing gives a reward lower bound $\beta\sum_i w_i\Lambda_i$, by geometric summation. This is the rank statistic of `ChenRankPayoff` and `ChenFixedVector`.
* Fix a candidate group $U_0=U_i$, a tested subset $Y_0\subseteq U_0$ and all masks needed outside this group to form its incoming path. Here “tested” is an analytic subset, separate from the random policy mask $T$. Use a common protection set $V$ fixed before drawing the internal masks. Write $D,C$ for their restrictions to $U_0$ for the remainder of this paragraph. For a listed level let $M_i(V)$ count the $e\in Y_0\setminus D$ for which, at some $a_j+2\le b\le0$,
$$
      e\in X(b),\qquad e\notin\operatorname{cl}(X(b-1)\cup V\cup C).
$$
  Use zero on unlisted levels. Let $Q_k(D)$ be (8) with the loop flat as base and $D$ in place of $D_i$. Put $\Delta=|(U_0\setminus D)\cap Q_k(D)|$. For $D\ne\varnothing$, the residual $R\subseteq Y_0\setminus C$ consists of the labels whose nominal birth is unchanged when $V\cup C$ is adjoined starting at activation. Then
$$
 |Y_0\cap D|\le k(|V|+|C|)+|R\cap D|,\qquad
 |R\setminus D|\le M_i(V)+\Delta.                               \tag{9}
$$
  These are `StaticRank.retained_count` and `retained_misses` with the initial flat separated as in `StaticResource.resource`. The first two activation positions share that flat. The second inequality therefore counts all exceptions before the eligible range.
* For $U=U_0\setminus C$, $Y=Y_0\setminus C$, $N=|V|+|C|$, the residual in (9) has the multiplicity required before (5), with families satisfying (4). Here the incoming path is fixed for every nonempty internal $D$, because the level is then listed at a position determined by the outside masks. `StaticCodes.many` produces at least $k^j$ generator sets. The time slices are recoverable from the generator set and the increments of the nominal path, so they are distinct as sets. A generator schedule inserts each $e\in J$ at an integer time between activation and zero. It generates a path by closing the incoming flat together with the generators inserted so far. The admissible schedules are those retaining all generators in the uncontracted greedy scan. Split the schedules by which generators that scan drops under contraction. For each fixed pattern the affine comparison estimate `StaticSigns.family_weight` bounds the number of residuals on $H$ by $v^{-|J|}(1+v)^{|H|}$. At most $N$ generators can be dropped, by `StaticLoss.skipped_le`. A pattern with $b'$ drops gets a factor $\delta^N\le\delta^{b'}$. Summing over patterns gives (4), as in `StaticLoss.discounted`. Restriction to $H$ just changes the labels at which birth times are compared. The scan itself and admissible schedules are unaffected. This last property allows the use of (3).

The common protection step also uses a prior estimate, stated where applied in §5. It is essential that $V$ be independent of the internal masks. A choice tailored to their actual realization need not have the trace count just used.

## 5. From one level to the main reward

Put
$$
 \begin{split}
 c&=(1-r)\tau,\qquad \eta=r/(1-c),\qquad K=k+x,\qquad b_* =K\tau/L,\\
 \gamma&=\frac r4-\frac{(1-c)(b+\ell)}{4d},\qquad
 u_0=\frac{mr}{4k}+\frac{(1-c)a}{4d}+\frac{Kc}{4},\qquad
 f_0=\frac{7/50}{4d}.
 \end{split}
$$
Although the rule generates $D$ first, the joint distribution within a fixed group can be generated by drawing $C$ at rate $c$, then $D$ at rate $\eta$ on $U_0\setminus C$. This follows by checking the three mutually exclusive outcomes at a single label.

If $|U_0|\ge2$, condition on $C$ and use the notation in the last bullet above. Define
$$
 S(D)=|Y_0\cap D|-kN-\frac m k|D|-L(M_i(V)+\Delta).
$$
The upper bounds on $S$ are automatic. Inequality (9) gives (5). If $|U|\le1$ then $N>0$, so Proposition 3 applies throughout. Average (7) over $C$. We have $\mathbb E|D|=r|U_0|$, $\mathbb E|Y_0\cap D|=r|Y_0|$ and $\mathbb E|Y|=(1-c)|Y_0|$. After dividing by $4d$ and rearranging we obtain
$$
 \gamma |Y_0|-u_0|U_0|-f_0-\frac L4\mathbb E\Delta
 \ \le\ \frac L4\mathbb E M_i(V)+\frac K4|V|.                 \tag{10}
$$
For original groups with $|U_0|\le1$ this holds directly since $\gamma\ge0$ and $\gamma-u_0\le f_0$. This check comes before the mask reversal.

### A common protection set

Use $Y_0=U_0$. Write $U_>$ for the candidates of higher level. After the outside density mask and the higher-level guard mask are fixed, let $I$ and $W$ be the elements of $U_>$ in $D$ and $C$ respectively. The prior transfer lemma [2, `StaticTransfer.common`] supplies a choice of $V$, common across the focal density and guard draws, such that
$$
 |V|\le |W|+\frac{14|I|}{5k},\qquad
 \frac{\tau}{4}\mathbb E M_i(V)
       \le \mathbb E\Lambda_i+ F_0\,|I|/k,\qquad
 F_0=\frac{1283111}{25000000}.                                \tag{11}
$$
The expectations here also average over lower guards, the test mask and parity where relevant. In that lemma the temporary protection cost depends on the guard draw, so one first averages the costs, then selects a common set. The telescope in [2, `StaticSelect.averaged_descent`] leaves the factor $(1-14/(5k))^k$ or less, bounded by $F_0$ at $k=25$. The proof checks this new instantiation in `StaticSelect`.

Multiply (10) by $\tau/L=b_*/K$, use (11), then take the remaining expectations conditional on $H_0$. The means of $|I|,|W|$ are $r|U_>|,c|U_>|$. This gives
$$
 \mathbb E[\Lambda_i\mid H_0]\ \ge\
 \frac{b_*}{K}\left[(\gamma-u_0)|U_i|-f_0
      -\frac L4\mathbb E[\Delta_i\mid H_0]-P_0|U_>|\right],
\quad
 P_0=\frac{Kc}{4}+\frac{Kr}{k}\left(\frac{14}{20}+\frac{F_0}{b_*}\right).
 \tag{12}
$$
Here $\Delta_i$ denotes the initial flat loss $\Delta$ of the focal group.

Let $A=\sum_i w_i|U_i|$. The sum is over all nonempty candidate levels, even if unlisted. The weight of lower levels counted for any candidate is at most its own rounded weight divided by $B-1$. The sum of all distinct positive levels present is at most $m_q/\beta$ for $m_q$ the largest rounded nonloop weight, set to zero if none exists. Using the first rank bound in §4, the main reward in phase $q$, minimized over orders before averaging, has expectation at least
$$
 \frac{b_*}{K}\left[
  \beta\left(S_B\,\mathbb E A-\frac L4\sum_i w_i\mathbb E\Delta_i\right)
  - f_0 m_q\right],\qquad
       S_B=\gamma-u_0-\frac{P_0}{B-1}.                           \tag{13}
$$
The sum involving $\Delta_i$ can be taken over every weight level in the fixed vector, using zero on empty groups. The observation mask $H_0$ is now also averaged.

## 6. Measuring the missed labels at higher density

Fix $U_i=U$ temporarily and write
$$
 L_j(Z)=\max_X\big[|Z\cap X|-j\,\operatorname{rank}(X)\big].
$$
Write $Q_j(Z)$ for its largest maximizing flat. This is the expansion in (8) from the loop flat. The previous estimate of $\mathbb E\Delta$ used a smaller rank coefficient $j<k$ to control the part of the initial flat already in $D$ [2, `FloodMass`]. We keep $k$ fixed.

**Lemma 4.** Draw $D\subseteq U$ independently at rate $r$. For $r<r'<1$ set $\alpha=(r'-r)/(1-r)$. Let $D'$ be an independent-coordinate draw on $U$ at rate $r'$. Then
$$
 \alpha\,\mathbb E|(U\setminus D)\cap Q_k(D)|
       +\mathbb E L_k(D)\ \le\ \mathbb E L_k(D').                  \tag{14}
$$

**Proof.** Couple the two draws by adding each absent label independently with probability $\alpha$. The old flat is feasible in the new maximization. Its objective increases by exactly the number of added elements in that flat. Condition on $D$ and average. $\square$

No larger density is used by the actual policy. Combine (14) with the joint decay argument of [4, `Joint.joint_decay`]. Write
$$
       q'=\frac{(1-h)r'}{h+(1-h)r'} .
$$
On averaging over the initial observations as well, the decay estimate is
$$
               \mathbb E L_k(D')\le (q')^{k-1}\mathbb E L_1(D'). \tag{15}
$$
To see this, sample the auxiliary $r'$ mask on the entire ground set and condition on its union with $H_0$. Within this union the observation bits are independent at rate $1-q'$. The members of the auxiliary sample that are candidates in the chosen level are precisely its unobserved labels outside the span of earlier observations. This accounts for the dependence of the candidate group on $H_0$.

Scan in priority order within the union. For fixed $j\ge1$ consider an element in the chosen level outside the span of earlier observations and in the largest maximizing flat of the earlier sampled candidates at coefficient $j$. Whether it passes these two tests is decided before its own observation bit. If unobserved it contributes one unit of overload to $L_j$. These are all increases in overload. Indeed adding an item raises the integer maximum by one exactly when a previous maximizer already contains it. If observed, such elements are independent by the span test and belong to the final maximizing flat. For this last assertion the largest maximizing flat grows when labels are added, by supermodularity of the objective and monotonicity of the added term under inclusion. Thus
$$
 (1-q')\mathbb E L_j(D')\le q'\mathbb E\operatorname{rank}(Q_j(D')).
$$
Testing $Q_j(D')$ at $j-1$ bounds $L_j(D')+\operatorname{rank}(Q_j(D'))$ by $L_{j-1}(D')$. Combining and iterating from $j=k$ down to 2 proves (15).

Let $G_i$ consist of the elements in this level from the full priority greedy optimum that survive outside $H_0$. They belong to $U_i$ because passing the span test against all earlier elements implies passing it against the observed subset. Since $G_i$ is independent, $L_1(D')\le|D'\setminus G_i|$. Equations (14)–(15) now give
$$
 \mathbb E\Delta_i\le
       \frac{r'}{\alpha}(q')^{k-1}\,\mathbb E(|U_i|-|G_i|).       \tag{16}
$$
The subtraction matters. A bound just proportional to $|U_i|$ would eat into the guaranteed greedy mass, including when there is no excess at all.

Put $G=\sum_i w_i|G_i|$. By the greedy theorem,
$\mathbb E G=(1-h)W_q$, where $W_q$ is the offline optimum under phase-$q$ rounding. Moreover $A\ge G$. At our parameters
$$
 \frac{Lr'}{4\alpha}(q')^{k-1}
       \le 0.333971\,\gamma\le S_B .                            \tag{17}
$$
Use (16) in (13) and retain the nonnegative coefficient of $\mathbb E(A-G)$. The resulting phase guarantee for the main rule is at least
$$
 \frac{b_*}{K}\big[\beta S_B(1-h)W_q-f_0 m_q\big].                \tag{18}
$$

## 7. Phase sum and exact numerical certificate

Let $m_*$ be the largest fine-rounded nonloop value, or zero if there is none. Write $p_q$ for the probability of using the auxiliary maximum branch and $E=\sum_q p_q=20787/2$. For each positive value the $P$ coarse roundings over the phases are exactly its fine rounding times $1,\theta^{-1},\ldots,\theta^{-(P-1)}$ in some order. Thus $\sum_q m_q\le \theta m_*/(\theta-1)$. As
$$
        \frac{b_* f_0}{K}\frac{\theta}{\theta-1}\le E/4 ,
$$
the auxiliary branch pays for the entire maximum deficit in (18), even without its discount by $1-p_q$.

The sum of the coarse roundings of each individual value is at least $\beta/(\theta-1)$ times that value. Evaluate on one original optimal independent set, then use $W_q\le\operatorname{OPT}_M$ to obtain
$$
 \sum_q(1-p_q)W_q
       \ge\left(\frac{\beta}{\theta-1}-E\right)\operatorname{OPT}_M.
$$
Substitute into (18) and divide by $P$. The certified fraction of the fixed-vector optimum is
$$
     \frac{b_*(1-h)\beta\,[\beta-E(\theta-1)]S_B}
          {KP(\theta-1)} .                                    \tag{19}
$$
All claims include the zero-optimum case. For an empty matroid the empty policy works.

Here are the exact parameters. Terminating decimals stand for rationals.
$$
 \begin{array}{c|rrrr}
 \text{masks}&h=20/256&r=131/256&\tau=2491/2^{18}&r'=89/125\\
 \text{tilt}&p=.397676&t=.15279827&s=(p-t)/(1-t)&d=.92211767\\
 \text{count}&v=.048984&\delta=.35363357&z=.0010678515&x=1.12729\\
 \text{score}&k=25&L=1.037307&m=3.92925&F_0=.05132444\\
 \text{bounds}&a=.01505689&b=.02694148&\ell=.11110652&
 \end{array}
$$
For orientation, $\gamma\simeq0.09067645$, $u_0\simeq0.05447659$ and $P_0\simeq0.51934211$. We have $q'=5251/5876$ and $\alpha=6409/15625$. For the second inequality in (17) even $B\ge89$ leaves more than $0.000014$ of slack.

We describe a short rational verification of every nonrational comparison. To enclose $\log t_0$ for $t_0\ge1$ set $w=(t_0-1)/(t_0+1)$ and sum $2w^{2i+1}/(2i+1)$ for $0\le i<23$. The remainder lies between zero and $2w^{47}/(47(1-w^2))$. Use reciprocals below one. To bound a positive exponential from below use terms of orders 0 through 31. These checks establish (6), the preceding four exponential inequalities and the numerical tests in §3. To bound $B$ below, sum orders 0 through 43 of the binomial for $(1+2299/2^{34})^{2^{25}}$. This yields $B>89.142308$. The reciprocal in (19) decreases with $B$ in this range. At $B=89.142308$ it lies strictly between $17969.11447$ and $17969.11449$. Thus (19) implies (1), by the fixed-vector reduction of §4. $\square$

## 8. Scope and reproduction

The competitive fraction in (1) uses the strong information model of [1]. With known distributions or with order fixed independently of the data and seed, substantially larger fractions are known [7,8]. Sharp asymptotic rates in the number of copies of a matroid [9] also address a different question. Here the constraint is a single arbitrary matroid. We make no optimality claim for the parameters, nor any claim about speed of the policy.

The new formal modules `Reveal` and `Rise` prove the projected likelihood estimate and the version of (14) with the nonnegative old load dropped. The changes in `StaticMoment`, `StaticEntropy`, `StaticRate` and `StaticResource` implement the witness, entropy and small-group estimates. The parameter verification runs through `StaticNumbers`, `Parameters`, `FloodMass` and `BranchRetune`. The inherited matroid accounting, including the fixed-vector reduction, is checked as part of the full theorem. The final proof uses 199 source modules with Lean 4.34.1 and [Mathlib at d13f23b7](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612). Its binomial comparison uses two blocks.

We submitted the [full Lean proof](https://github.com/phyous/matroid-prophet-17970-lean/tree/64ff6a85f0ed36276385c3dbd8c3c6211888e4b3) of the bound $1/17970$ to [Big O Speedrun, issue 476](https://github.com/bigospeedrun/verifier/issues/476) on January 1, 2027 at 11:32 UTC. The local replay passed. External verification was pending at submission.

The separate `formal/Matroid.lean` here proves (2) for binary codebooks of arbitrary finite length with common integer weights, including repeated words, by induction on the bits. Clearing denominators gives the rational form used here. The separate `check.py` uses Python 3 integer and rational arithmetic. It tests all 65,536 families on four bits in an asymmetric binary channel. It also enumerates 98,610 possible enlargements for matroids on six elements and checks the averaged surplus bound for each matroid and rank coefficient. It recomputes (19) from the displayed parameters. Additional controls by an independent reviewer within the project test all 128 choices of a forced set in one seven-coordinate example and 193 lengths of a parallel class, including nonzero overload at $k=25$. A separate high-precision calculation at the actual $B$ gives a reciprocal of about $17969.11442$, consistent with the rigorous anchor bound. Neither auxiliary file is required by the full Lean proof.

## References

1. Big O Speedrun. [One-sample matroid prophet inequality](https://bigospeedrun.com/other/matroid-prophet). [Model](https://github.com/bigospeedrun/verifier/blob/main/challenges/other-matroid-prophet/Statement.lean), `Feasible` and `OneSampleAtAnySeed`.
2. Priyam Awasthi. [Certificate for $1/20669$](https://github.com/priyam-awasthi/matroid-prophet-20669/tree/024ab44d5bf6503bb16478b0b13a23ef60d17880/Submission/Sampled). The selection argument uses `StaticSelect` and the code count uses `StaticSigns`, `StaticLoss` and `StaticCodes`. For the static estimates see `StaticTransfer` and `StaticRate`. [Verifier issue 437](https://github.com/bigospeedrun/verifier/issues/437).
3. OpenAI. [One sample suffices for matroid prophet inequalities against an almighty adversary](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/One-Sample-Suffices-for-Matroid-Prophet-Inequalities-against-an-Almighty-Adversary-September-23-2026/final.pdf), main theorem and fixed-vector reduction.
4. Alex Lipkinz. [Common contraction and surplus analysis at $1/20844$](https://github.com/bigospeedrun/verifier/issues/427), especially `Joint` and `FloodDecay`. [Earlier revision](https://github.com/bigospeedrun/verifier/issues/388).
5. Jerry Jiaheng Chen. [Certificate for $1/34537$](https://github.com/bigospeedrun/verifier/issues/395).
6. Max Petersen. [Certificate for $1/50000$](https://github.com/bigospeedrun/verifier/issues/341).
7. H. Abdi, K. Banihashem, M. Hajiaghayi, D. Mittal. [Optimal matroid prophets against almighty adversaries and delegation](https://arxiv.org/abs/2611.30933), Theorem 1.1.
8. H. Abdi, K. Banihashem, M. Hajiaghayi, Z. Huang, D. Mittal, S. Singla. [As easy as rank one](https://arxiv.org/abs/2611.08869), Theorem 1.2.
9. Y. Zhang and Y. Yang. [Sharp rates for one-sample matroid prophets and secretaries](https://hexagonmath.org/2612.07479v1), §1 and the main theorem for a $k$-fold union.
