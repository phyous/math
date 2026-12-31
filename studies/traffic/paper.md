## Abstract

In the deterministic traffic rule $R_{2,2}$ the front two cars of a queue can move together. Fukś found a current relaxation exponent $-0.489\pm0.005$ numerically at the transition from free flow and suggested the exact exponent is $-1/2$. We prove this exponent, find the exact amplitude and derive a normal crossover profile as the initial density approaches criticality. At the transition the deficit is asymptotic to $\rho_*/\sqrt{\pi t}$ with $\rho_*=(6-2\sqrt2)/7$, or $0.255624/\sqrt t$. The key is that while the eventual groups of cars are random, their boundaries stabilize locally at an exponential rate. We identify independent blocks of those boundaries and retain their random sizes when converting a queue maximum into an instantaneous, per-road-site current. The relaxation theorem is self-contained in terms of a drift defined below. Identifying the transition density in radicals uses the published equilibrium diagram of Kujala and Lukka. The exact amplitude uses their counting algorithm for the final number of groups.

## Road, measurements and result

Each site of an infinite one-dimensional road independently contains a car with probability $\rho$ at time zero. At each boundary $1^x0^y$, the front $\min(2,x)$ cars advance $\min(2,y)$ sites together. All boundaries update simultaneously. Let $J_t(\rho)$ be the expected distance traveled in update $t\to t+1$, per road site. The rule is invariant under exchanging cars and spaces and reflecting the road, so $J_t(\rho)=J_t(1-\rho)$. We work at $0<\rho<1/2$.

Kujala and Lukka [1] found the equilibrium current from a stack analysis. Fukś [2, §§5–6, Fig. 3 and Eq. (29)] studied how rapidly that current is approached. The fitted exponent suggests that four times as many updates halve the remaining error. The exact queue results for $R_{m,1}$ in [2, §4] do not settle the case in which pairs can move together.

Here is a finite random experiment defining our constants. Put $p=1-\rho$. Draw independent gaps with $\Pr(g=j)=\rho p^j$ for $j=0,1,\ldots$. Give a positive gap sign $+1$ and a zero gap sign $-1$. Stop the first time the sum of signs equals one. Reverse the resulting list. Its length is $L$, its sum of gaps is $G$. Run the list of gaps on a ring using (1) below until there are no two successive zeros and count the positive gaps $K$. Put
$$
 Y=2K-G,\qquad m(\rho)=\frac{\mathbb E Y}{\mathbb E K}.
$$
At any zero $\rho_*$ of $m$, define $\sigma^2=\mathbb E_*Y^2/\mathbb E_*K$, where the star on the expectation here means evaluation at $\rho_*$. All moments used here are finite and $\sigma>0$.

**Theorem.** The infinite-road current converges to $J_\infty(\rho)=\rho(2-m(\rho)_+)$, where $x_+=\max(x,0)$. There is at least one drift zero in $(1/3,0.49)$. At any drift zero,
$$
 J_\infty(\rho_*)-J_t(\rho_*)
 \sim \frac{\rho_*\sigma}{\sqrt{2\pi t}}.
$$
More generally if $\rho_n\to\rho_*$ and $\sqrt n\,m(\rho_n)\to u$, then with $\varphi,\Phi$ the standard normal density and distribution,
$$
 \sqrt n\,[2\rho_n-J_n(\rho_n)]\ \longrightarrow\
 \rho_*\left[\sigma\varphi(u/\sigma)+u\Phi(u/\sigma)\right].
$$
For the deficit relative to equilibrium, subtract $\rho_*u_+$ from this limit.

**Identification using [1].** At the free to intermediate transition
$$
 \rho_*=(6-2\sqrt2)/7=0.4530818393\ldots,\qquad
 \rho_n=\rho_*+x/\sqrt n
 \quad\Longrightarrow\quad u=(9\sqrt2-8)x .
$$
The reflected transition has the same profile with the direction of the density shift reversed. The variance at the transition is also explicit. The appendix proves that $\sigma^2=2$, so
$$
 \sqrt t\,[J_\infty(\rho_*)-J_t(\rho_*)]\ \longrightarrow\
 \frac{\rho_*}{\sqrt\pi}=0.255624054\ldots .
$$
The same calculation shows that the drift has only one zero below $1/2$. We separate these uses of [1] from our dynamical proof.

## Stable groups in car coordinates

View the initial configuration from a typical car and number cars increasingly by $i\in\mathbb Z$. The gap $g_i$ is the number of empty sites immediately ahead. Initially these are independent geometric variables as above. Car order is preserved. With time arguments suppressed and primes denoting the next step,
$$
 v_i=\min(2,\ g_i\text{ if }g_i>0\text{ else }g_{i+1}),\qquad
 g_i'=g_i+v_{i+1}-v_i . \tag{1}
$$
By translation invariance $J_t=\rho\,\mathbb E v_0(t)$ in these coordinates. This follows also by charging each car's distance to its initial site, since displacements up to any fixed time are bounded.

Call $i$ occupied in gap coordinates when $b_i=1_{\{g_i>0\}}=1$. Call $D_i$ the event $g_i=g_{i+1}=0$. Direct substitution in (1) gives the following rules.

1. $D_i(t+1)$ requires $D_{i+2}(t)$.
2. A birth at $i$ requires $D_i$ and $g_{i+2}>0$. A loss requires $D_{i+1}$ and $1\le g_i\le2$. These conditions are also sufficient.
3. Every occupied $j$ has an occupied successor at $j-1$ if $b_{j-1}=1$, otherwise at $j-2$. These destinations preserve strict order. For adjacent occupied sites the right one moves just one step, and sites initially at least two apart cannot collide. At most one successor crosses any given cut per step.

If $D_i(t)$ holds, the empty pair began at $i+2t$ and moved left two sites per step. Every occupied site initially in $[i,i+2t-1]$ stays strictly to its left when followed by rule 3. A successor moves at least one step left and cannot land on the new empty pair. All such sites must therefore have crossed the cut before $i$ in $t$ steps. There were at most $t$ of them. Including the two initial zeros gives
$$
 D_i(t)\quad\Longrightarrow\quad
 \sum_{j=i}^{i+2t+1}(2b_j(0)-1)\le-2.                   \tag{2}
$$
The mean sign is positive. A binomial tail bound and rule 2 imply
$$
 \Pr\{b_i(s)\text{ changes at some }s\ge t\}\le C e^{-ct}.
$$
Here and below constants can be uniform on compact density intervals inside $(0,1/2)$. Thus $b_i$ stabilizes to a value $b_i^\infty$, and its zeros are isolated. Call the positive positions **leaders**. Each leader heads a group of one or two cars.

## Independent blocks of leaders

Write $S_{i+1}-S_i=2b_i(0)-1$. Mark $j$ if $S_k>S_j$ for every $k>j$. These marks are the last visits to successive integer levels of the two-sided positive-drift walk, and occur infinitely often in both directions. Equation (2) forbids $D_{j-1}(t),D_j(t),D_{j+1}(t)$ at all times at a mark. Indeed the starting heights are at most $S_j+1$, and the terminal height exceeds $S_j$. Every mark remains a leader.

Consider successive marks $l<j$. The final support in $[l,j)$ is determined by the initial gaps there alone. For clarity, an event $D_i(t)$ with $l\le i<j$ must be false if $i+2t\ge j-1$, since its ancestry would pass a forbidden position. Otherwise its full cone ends at $i+2t+1\le j-1$. In the birth test, $g_{i+2}>0$ under $D_i$ is equivalent to absence of $D_{i+1}$. In the loss test, $g_i(t)$ uses values only through $i+2t$. Hence every support update is determined internally. Periodically repeating the block gives the same answer, since its partial sign sums are strictly positive and its total is one. This proves that the finite experiment defining $K$ terminates and is valid.

Condition on a mark at zero. A possible first block has all partial sums positive and ends at one. The event that this particular block occurs and its end is marked automatically guarantees that zero is marked with no intervening mark. The probability of the future mark cancels the conditioning probability. Thus each block has exactly the product probability of its gaps, and successive blocks are independent. Reversing the block gives precisely a first passage to $+1$. Its length has an exponential tail by the positive drift. Given the signs, positive gaps have independent shifted geometric laws, so $L+G$ also has exponential moments. This proves convergence of the moment sums and their real analyticity in $\rho$ by locally dominating the weights $\rho^L p^G$ in a small complex neighborhood. One-gap blocks with gaps one and two both have positive probability, so $\sigma^2>0$ at zero drift.

Write $\lambda=\Pr(b_0^\infty=1)$. Counting along many blocks gives
$$
 \lambda=\mathbb E K/\mathbb E L,\qquad
 \mathbb E G/\mathbb E L=p/\rho,\qquad
 m=2-p/(\rho\lambda).
$$
At $\rho=1/3$, $\lambda<1$ because the sign block $++-$ has an isolated zero. Thus $m<0$. On the other hand $\lambda\ge p+p^3\rho^2$. All initial supports have distinct successors, and if $g_i>2$ with $g_{i+1}=g_{i+2}=0$, site $i$ survives in addition to those successors. Expected density cannot decrease on subsequent updates by the same injection. At $\rho=0.49$ this lower bound gives $m>0$. Continuity proves existence of a zero.

## From a maximum to an instantaneous deficit

Now condition on a leader at car zero and denote this expectation by $\mathbb E_{\rm L}$. Index the leaders by $\ell_j$ with $\ell_0=0$. Their spacings $s_j=\ell_j-\ell_{j-1}$ are one or two. The marked process viewed in leader coordinates is stationary. Equivalently, the block containing the origin is sampled with probability proportional to $K$, with the origin uniform among its leaders and independent ordinary blocks on either side. This follows by counting occurrences of any finite pattern from all leaders in a long concatenation and applying the law of large numbers. In particular $\mathbb E_{\rm L}s_0=1/\lambda$.

Set $d_j(t)=2-\min(2,g_{\ell_j}(t))$, $a_t=\mathbb E_{\rm L} d_0(t)$. Once support is settled over the two intervening sites, putting $h_j(t)=g_{\ell_j}(t)$ gives
$$
 h_j(t+1)=(h_j(t)-2)_++\min(2,h_{j+1}(t)),\qquad
 d_j(t+1)\le d_{j+1}(t).
$$
By stationarity and the exponential support bound, $a_{t+1}\le a_t+C e^{-ct}$. Conditioning on a leader costs at most $1/\lambda$ for a fixed neighborhood.

Let $M_n$ be the maximum, including the empty sum, of the first $n$ partial sums in leader order of
$$
 R_j=2-\sum_{i=\ell_j}^{\ell_{j+1}-1}g_i(0).
$$
We claim
$$
 \sum_{t=0}^{n-1} a_t=\mathbb E_{\rm L} M_n+O(\log(n+2)).       \tag{3}
$$
Choose $T$ a sufficiently large multiple of $\log(n+2)$, rounded up. Except on an event of probability $O(n^{-3})$, all car positions from zero through $2n+2$ have settled by $T$. Consider the cumulative deficits $A_j(k)=\sum_{t=T}^{T+k-1}d_j(t)$ within the necessary triangle $j+k\le n$. Gap conservation gives $h_j(T+k)=h_j(T)+A_j(k)-A_{j+1}(k)$ there. Consequently
$$
 A_j(k+1)=\max\{A_j(k),2-h_j(T)+A_{j+1}(k)\}.
$$
Iteration gives the running maximum of sums of $2-h_j(T)$. For every endpoint $\ell_r$, the sum of gaps over $[0,\ell_r)$ at $T$ differs from the initial sum by at most $2T$ by telescoping (1). At $T$ only leaders contribute. The first $T$ steps cost at most $2T$ and adding the last $T$ terms to the maximum increases it by at most $2T$. Both random maxima and cumulative deficits are bounded by $2n$ even on the exceptional event. This proves (3).

The block sum of $R_j$ is $Y$, with $K$ terms. Thus $M_n/n\to m_+$ in mean by the law of large numbers for the independent blocks, with negligible endpoint blocks by the exponential tail. Equation (3) and monotonicity of $a_t+C'e^{-ct}$ for large enough $C'$ give $a_t\to m_+$.

### Diffusive scaling

For the sequence $\rho_n$ in the theorem, the polygonally interpolated partial sums of $R_j/\sqrt n$ in time $j/n$ converge on each bounded time interval to
$$
 X(s)=\sigma W(s)+us,
$$
where $W$ is standard Brownian motion. Here are details because the choice of clock changes the amplitude. The independent centered block rewards $Y-mK$ have uniformly bounded fourth moments and variance tending to $\mathbb E_*Y^2$. Their partial sums divided by $\sqrt n$ converge in block time by the independent triangular-array central limit theorem and tightness from the fourth-moment bound $C k^2$ for $k$ terms. The number of complete blocks by leader $\lfloor ns\rfloor$, divided by $n$, converges uniformly in probability to $s/\mathbb E_*K$ by the maximal inequality for centered sums of $K$. Composing with this time change divides the variance by $\mathbb E_*K$. The initial biased block and every incomplete block are bounded in absolute reward by a constant times $L+G$. The maximum over $O(n)$ such blocks is $O(\log(n+2))$ in second-mean norm. The centered complete-block maxima divided by $\sqrt n$ are bounded in second mean by the martingale maximal inequality. Thus expectation of the running maximum converges too.

By (3), for fixed $s>0$,
$$
 \frac1{\sqrt n}\sum_{t<\lfloor ns\rfloor} a_t(\rho_n)
 \longrightarrow F(s)=\mathbb E\max_{0\le v\le s} X(v).
$$
The reflection principle with drift gives, for $y>0$,
$$
 \Pr(\max_{v\le s}X(v)>y)=
 \Phi((us-y)/(\sigma\sqrt s))+
 e^{2uy/\sigma^2}\Phi((-us-y)/(\sigma\sqrt s)).
$$
Differentiating in $s$ and integrating in $y$ gives
$F'(s)=\sigma\varphi(u\sqrt s/\sigma)/\sqrt s+u\Phi(u\sqrt s/\sigma)$.
The differentiated Gaussian tails dominate locally in $s>0$. Sandwich the decreasing sequence $a_t+C'e^{-ct}$ at $t=n$ between averages on the adjacent time intervals with endpoints $1-\delta,1,1+\delta$ in scaled units. Letting $\delta\downarrow0$ yields $\sqrt n\,a_n\to F'(1)$. The same sandwich applies at any index $n+o(n)$.

### Converting leaders to cars

It is essential to account for group size. By counting cars behind each leader and using local stabilization,
$$
 2-J_t/\rho=\lambda\,\mathbb E_{\rm L}[s_0d_0(t)]+O(e^{-ct}).
$$
The mark $s_0$ is generally correlated with its gap. We show why this correlation disappears at the scale required.

The sequence of complete blocks in leader order has an exponentially decaying renewal error. Indeed $K$ has exponential tail and $\Pr(K=1)>0$. The generating function $1/(1-\mathbb E z^K)$ has just the simple pole at one in some disk of radius greater than one. Removing $1/[(1-z)\mathbb E K]$ gives exponentially decreasing coefficients. The same bounds hold locally uniformly in $\rho$. Starting at a fresh block, the law of the current block at leader $k$ with age $b$ is the ordinary marked-block law restricted to $K>b$ times the renewal coefficient at $k-b$, for $0\le b\le k$. Replacing that coefficient by $1/\mathbb E K$ and allowing all ages gives the stationary law, at exponentially small total variation cost after summing the tails. All subsequent blocks are fresh. Conditioning first on the origin block and its past changes this estimate only by an exponentially small averaged error, since the origin block has an exponential residual tail. Therefore for every $t$
$$
 \mathbb E_{\rm L}[s_0d_k(t)]=\mathbb E_{\rm L}s_0\,a_t+O(e^{-c'k}).
$$
This uniformity uses the one-sided dependence in (1). The leader at $k$ needs only its current marked block and future blocks to calculate its speed deficit at any time.

Take $k=\lfloor\sqrt n\rfloor$. Except with probability $O(k e^{-c(n-k)})$, the queue inequality gives $d_0(n)\le d_k(n-k)$. The expected absolute difference is at most $a_{n-k}-a_n+O(k e^{-c(n-k)})$. This tends to zero at fixed density and is $o(n^{-1/2})$ in the critical scaling by the two preceding sandwiches. As $s_0\le2$, we can now replace $d_0(n)$ by $d_k(n-k)$ in the weighted average. Decorrelation and $\lambda\mathbb E_{\rm L}s_0=1$ give both current assertions.

## Locating the transition and testing the result

Use the equilibrium description of [1, §6, Eqs. (38)–(41), Proposition 4 and the preceding transition formula]. Immediately below $\rho_*$ the flow is $2\rho$ and immediately above it the flow $C<2\rho$ satisfies
$$
 P(\rho,C)=16A^2+8AC^2-36AC^3+(1+27A)C^4-C^5=0,\qquad
 A=\rho^2(1-\rho)^2 .
$$
We use [1] directly for this equation. In particular its constant term is $16A^2$. From the current formula above $m\le0$ on the left and $m>0$ on the right, so $m(\rho_*)=0$. Substitution gives
$$
 P(\rho,2\rho)=16\rho^4(2\rho-1)^2(7\rho^2-12\rho+4).
$$
At the lower transition $P_C(\rho_*,2\rho_*)\ne0$. On the right $m=(2\rho-C)/\rho$. Implicit differentiation and analyticity give
$$
 m'(\rho_*)=
 \left.\frac{(2\rho-1)(14\rho-12)}{27\rho^3-54\rho^2+28\rho-4}\right|_{\rho=\rho_*}
 =9\sqrt2-8 .
$$

The replay checks local gap updates against independently moved binary cars on 16,369 nonempty rings through length 13. The exact values are $\sigma=\sqrt2=1.41421$ and coefficient $0.255624$. As a check, 60,000 independent first-passage blocks give $\hat\sigma=1.43025$ and coefficient $0.25852$. This is about one percent high, a deviation of about one standard error. An earlier version of this paper quoted that estimate as the amplitude. A separate run of 60 million blocks gives $\hat\sigma^2=2.0010\pm0.0014$. The first thousand isolated supports match their context in the concatenation. Separately, direct binary updates of 20 independent roads of length 32,768 give scaled deficits $0.2571,0.2606,0.2642,0.2680$ at steps $64,128,256,512$. The last between-road standard error is $0.0133$. At step 384 and shifts $x=-0.25,0.25$ the predicted limits of the raw scaled deficits are $0.0723,0.6078$, versus simulation estimates $0.0810,0.6477$ with standard errors $0.0097,0.0395$. The experiment subtracts current from twice the sampled car density, an unbiased centering for the raw deficit.

Lean verifies local support propagation, births and losses, the queue and maximum identities and the equilibrium polynomial factorization. The regenerative construction and probability limits use written arguments. The theorem concerns independent initial occupations in this specific deterministic rule. It neither establishes universality for arbitrary traffic rules nor predicts driver behavior.

## Appendix. The amplitude in closed form

This appendix was added in the revision of 31 December 2026. It proves that $\sigma^2=2$ at the transition. It uses the counting algorithm of Kujala and Lukka [1, §4]. The algebraic curve (4) below is also theirs [1, Eq. (35)]. We derive it again by counting finite words, because the second moment needs the generating function itself.

### Blocks as words

Split a block, before its reversal, into symbols. A symbol is a positive gap $y+2$ followed by $x+1$ zero gaps, where $x,y\ge-1$. Its probability is $\rho^{x+2}p^{y+2}$, and these numbers sum to one. Its signs add to $-x$. Every nonempty proper prefix of the block has positive sign sum and the whole block has sum one. So if the symbols are read in reverse order they are independent, and the block ends the first time the running sum of $x$ equals $-1$.

The rule is unchanged when the road is reflected and cars are exchanged with spaces. The reversed symbols therefore stand for successive strings $0^{x+2}1^{y+2}$, as in [1, Eq. (13)]. The algorithm of [1, Fig. 3] keeps a stack of pairs with positive first entry and nonpositive second entry. To process $(x,y)$, subtract 2 from both entries as long as both are positive, and count one extra group each time. If the first entry is still positive, push the pair and stop. Otherwise, discard the pair if the stack is empty. If it is not empty, remove its top pair, add it to the current pair and repeat.

The final number of groups on the ring is the number of symbols plus the number of extras, provided the stack is empty after the last symbol. We check this proviso. Suppose the stack is not empty at the end, and go back to the last time it was empty. The first entries now on the stack add up to the change in the running sum of $x$ since then, minus twice the number of extras since then. The running sum was nonnegative at that time and is $-1$ now, so this total is negative. But every stored first entry is positive. Hence $K$ equals the number of symbols plus the number of extras. We also compared this count with direct evolution of the ring on all 5,189,303 blocks with at most six symbols and positive gaps in $\{1,2,3,4,5,6,8\}$. They agree.

### Smaller independent pieces

Stop instead at the first time the stack is empty after at least one symbol. Call this word an exit. Let $K_1$ be its number of symbols plus extras, $(x,y)$ the pair discarded at its end and $G_1$ the sum of its positive gaps. Adding entries gives $G_1=2K_1+y$, so $Y_1=2K_1-G_1=-y$. A block is a sequence of independent exits, stopped the first time the running sum of $x$ is $-1$. This number of exits is a stopping time with an exponential tail. Wald's first identity gives $\mathbb EY/\mathbb EK=\mathbb EY_1/\mathbb EK_1$. If this ratio is zero, his second identity gives $\mathbb EY^2/\mathbb EK=\mathbb EY_1^2/\mathbb EK_1$.

### Counting the words

Weight a word by $w^K$. Let $a_{x,y}$ be the generating function of words that start with an empty stack, never empty it again and end with the single stored pair $(x,y)$, so $x>0\ge y$. Let $e_{x,y}$ be the generating function of exits that discard $(x,y)$, so $x\in\{-1,0\}$. Each word of either kind is one symbol, or a shorter word of the first kind followed by an exit, with the two pairs added and then reduced by subtractions. The cut is the last earlier time at which just one pair is stored, so it is unique.

In a merge that ends in $(x,y)$ with $x>0$, the stored first entry is fixed by the other data and is positive, since the exit contributes a nonpositive one. If $y>0$ the same holds for the second entry of the exit. By induction on $K$, $a_{x,y}=a_{1,y}$ for all $x>0$ and $e_{x,y}=e_{x,1}$ for all $y>0$. Define
$$
 U(z)=\sum_{y\le0}a_{1,y}z^y,\qquad \beta=1+U,\qquad F_x(z)=\sum_y e_{x,y}z^y .
$$
Take a final pair with both entries at least $-1$ and not both positive. Words of one symbol, and merges with at least one subtraction, together contribute the same amount to each such pair, namely
$$
 D=\frac{w}{1-w}\,[1+U(1)(e_{-1,1}+e_{0,1})].
$$
They contribute nothing to other pairs. A merge without subtraction cannot end with first entry $-1$. It ends with 0 only from a stored entry 1 and an exit entry $-1$. For a positive final entry both exit entries occur, and only $y\le0$ is kept. Therefore
$$
 F_{-1}=\frac{D}{z(1-z)},\qquad F_0=\beta F_{-1},\qquad
 U=[z^{\le0}]\,\beta^2F_{-1},
$$
where $[z^{\le0}]$ keeps the nonpositive powers. In particular $e_{-1,1}=D$ and $e_{0,1}=D\beta(1)$, so $D=w(1+D\beta(1)^2)$. Each positive power of $z$ in $\beta^2F_{-1}$ has coefficient $D\beta(1)^2=D/w-1$. With $C=w/D$ this becomes
$$
 w\beta^2-Cz(1-z)\beta-z(z-C)=0 . \tag{4}
$$

Put $\alpha=1/z$ and $H(\alpha,\beta)=w\alpha^2\beta^2-C(\alpha-1)\beta+C\alpha-1$, so that (4) reads $H=0$. As a power series in $w$, $\beta$ starts at 1 and has polynomial coefficients in $\alpha$. At $w=0$ we have $C=1$ and $H_\beta=1-\alpha$. So there is a unique power series $T(w)$ with $T(0)=1$ and $H_\beta=0$ at $\alpha=T$. Differentiating $H(\alpha,\beta(\alpha))=0$ shows that $H_\alpha=0$ there as well. Since $\alpha H_\alpha-\beta H_\beta=C(\alpha-\beta)$, also $\beta=T$. Solving gives
$$
 w=\frac{T-1}{T^4(3-T)},\qquad C=\frac{2}{T(3-T)} . \tag{5}
$$
On $1\le T\le3/2$ the first expression increases from 0 to $16/243$. The series $D=w/C$ has nonnegative coefficients and continues analytically along this interval. By Pringsheim's theorem it converges for $|w|<16/243$, which includes $w=(\rho p)^2<1/16$.

### The two moments

An exit that discards $(x,y)$ has probability $\rho^{2K_1+x}p^{2K_1+y}$. Hence
$$
 M(w,z)=\rho^{-1}F_{-1}+F_0=\frac{w}{Cz(1-z)}\left(\rho^{-1}+\beta\right)
$$
equals one at $w=(\rho p)^2$, $z=p$. This gives $\beta=(C-p)/(\rho p)$ there. By (5) $8/9<C<1<2p$, so the $\beta$ derivative of (4), which is $\rho p(C-2p)$, is not zero. An exit is no longer than a block, so its length has an exponential tail and its moments are derivatives of $M$ at this point. At this $w$ and $z$, equation (4) gives $M=1$ for every nearby value of $C$, so the dependence of $C$ on $w$ does not matter. Implicit differentiation gives
$$
 \mathbb EK_1=w\,\partial_wM=\frac{p^2}{C(2p-C)},\qquad
 m=\frac{\mathbb EY_1}{\mathbb EK_1}=2-\frac C\rho .
$$
As $\rho$ increases to $1/2$, $w$ and $T$ increase and $C$ decreases. So $C=2\rho$ holds at exactly one density. It is $\rho_*=(6-2\sqrt2)/7$, where $T=2-\sqrt2/2$. Differentiating twice and then setting $C=2\rho$ gives
$$
 \mathbb EY_1^2=(z\,\partial_z)^2M=\frac{p^2}{2\rho(1-2\rho)},\qquad
 \mathbb EK_1=\frac{p^2}{4\rho(1-2\rho)} .
$$
Their ratio is $\sigma^2=2$. We checked these derivatives by computer algebra. The simulation of 60 million blocks quoted above used the original rule and none of this appendix.

## References

1. J. V. Kujala and T. J. Lukka, [Exact limiting solutions for certain deterministic traffic rules](https://arxiv.org/abs/nlin/0105045), Physical Review E 65, 026115 (2002), §§2, 4–6.
2. H. Fukś, [Critical behaviour of number-conserving cellular automata with nonlinear fundamental diagrams](https://arxiv.org/abs/nlin/0610078), [Journal of Statistical Mechanics P07005 (2004)](https://doi.org/10.1088/1742-5468/2004/07/P07005), §§4–6.
3. H. Fukś and N. Boccara, [Convergence to equilibrium in a class of interacting particle systems evolving in discrete time](https://arxiv.org/abs/nlin/0101037), Physical Review E 64, 016117 (2001).
