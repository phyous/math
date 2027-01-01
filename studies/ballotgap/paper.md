## Abstract

How much information is lost by publishing only head-to-head vote counts? For randomized voting with percentile travel costs we give a strict, unconditional separation. At every fixed $(\sqrt5-1)/2<\alpha<2/3$, a polynomial-time rule with access to individual rankings has worst-case distortion at most $4-\gamma(\alpha)$ with $\gamma(\alpha)>0$ independent of electorate and candidate counts. The worst-case distortion of any rule using only the labeled pairwise counts is at least four on this interval, by Kizilkaya, Kalayci, Kempe and Micha [1, Theorem 8]. This answers the existence question in [1, §8]. Our rule augments a game on the majority graph with one additional lottery. When the graph game is nearly tight, almost every pair under a dual distribution lies on a directed triangle. The rankings impose incompatible demands on how frequently a single voter can witness the elimination of both candidates in such a pair.

## The question and the result

There are $n\ge1$ voters and $m\ge1$ candidates. Each ballot gives a strict order of all candidates from nearest to farthest in an unknown common metric $d$, with free tie breaking. Fix $1/2\le\alpha<1$. Define

$$
k=\lfloor\alpha n\rfloor+1,
\qquad P(c)=\text{the }k\text{th smallest of the distances }d(v,c).
$$

A rule returns a distribution $p$ over candidates. Its guarantee $L$ means that for every profile and every consistent metric,

$$
\sum_c p_c P(c)\le L\min_c P(c).
$$

In particular the expectation is taken after computing the percentile separately for each possible winner. A weighted tournament rule receives the counts of voters preferring $x$ to $y$ for all labeled pairs. An unrestricted rule can also tell which comparisons occur on the same ballot.

Kizilkaya et al. [1, Theorems 7 and 8, §8] give worst-case lower bounds of $5-2\alpha$ for all randomized rules and $3+2/\lfloor1/(1-\alpha)\rfloor$ for weighted tournament rules. They ask if the two classes genuinely differ. Between one half and two thirds the second bound is four. The upper bounds $4-1/m$ in [1, §5] and $4-2/m$ reported in [2] for different lotteries on a graph both tend to four. We seek a saving that persists as $m$ grows.

**Theorem.** For $(\sqrt5-1)/2<\alpha<2/3$ set

$$
q=1-\alpha,\qquad e=2\alpha-1,\qquad K=\alpha^2-q,
\qquad
\gamma(\alpha)=\frac{K e^2}{20\alpha q^2+2K e}.
$$

There is an unrestricted randomized rule with guarantee $4-\gamma(\alpha)<4$. Given $k$, its running time is polynomial in the size of the ballot profile. No weighted tournament rule has such a guarantee uniformly over $m$ and $n$.

At $\alpha=33/50$ the saving is $7648/1239925>0.006$. Even at a fixed size of 729 candidates and three voters the comparison below gives a strict separation. This is a worst-case statement about which information the voting rule gets. It does not estimate a typical loss at that percentile.

## Keeping a common set of witnesses

Write $x\to y$ in $G$ if at least $k$ voters prefer $x$ to $y$. This is an oriented graph, meaning no loops or opposite arcs. Denote its in-neighborhoods by $N^-(x)$. Following the idea behind the uncovered set [1, Definition 2], we wish to eliminate candidates that could be arbitrarily far away. We impose an additional requirement on the voters themselves.

Say $x$ eliminates $y$, for $x\ne y$, if at least $k$ voters **each** rank every candidate in

$$
\{x\}\cup N^-(x)
$$

above $y$. This implies $\{x\}\cup N^-(x)\subseteq N^-(y)$. If $w$ eliminates $x$ and $x$ eliminates $y$, the voters witnessing the second elimination also witness that $w$ eliminates $y$. The relation is acyclic since the cardinality of the in-neighborhood strictly increases along it.

Let $C$ be the nonempty set of surviving candidates, those that nobody eliminates. Give each candidate $i$ a representative $z_i\in C$. Use $i$ itself if it survives, and otherwise any survivor that eliminates it. Such a survivor exists by transitivity and finiteness. For each eliminated $i$ let $T_i$ consist of the voters witnessing the elimination by $z_i$. Thus $|T_i|\ge k$. If $x\to z_i$, then $x\to i$ and, for eliminated $i$, every voter in $T_i$ prefers $x$ to $i$. The choices of representatives are used only in the analysis.

## A game with an extra column

Fix any comparison candidate $i$, write $R=P(i)$, and choose $k$ voters $S$ within distance $R$ of $i$. Any $x\to i$ is within $2R$ of $i$ since at least one voter in $S$ prefers $x$ to $i$. If $d(y,i)>4R$, all voters in $S$ strictly prefer $i$ and all its in-neighbors to $y$. Thus $i$ eliminates $y$. Every survivor $y$ therefore has $P(y)\le5R$.

If some voter in $S$ ranks $y$ at least as high as $i$, then $d(y,i)\le2R$ and $P(y)\le3R$. This is automatic for $y=i$ and whenever $i\to y$ is absent. These arguments adapt the metric estimates of [1, §3] to the new elimination rule.

Let $p^0$ choose a uniformly random voter and elect that voter's favorite member of $C$. If $i\in C$, every voter in $S$ chooses a candidate with cost at most $3R$. For eliminated $i$, this is true of every voter in $S\cap T_i$, since such a voter prefers $z_i$ to $i$. Write $b=(n-k)/n<q$. The chance of exceeding $3R$ under $p^0$ is at most $b$ in the first case and $2b$ in the second.

Form a zero-sum loss matrix with one row per candidate $i$. The minimizing player chooses from the following columns.

* For each $y\in C$ a pure column elects $y$ with loss $\mathbf1[i\to y]$.
* One extra column implements $p^0$ with loss $b$ for $i\in C$ and $2b$ for eliminated $i$.

The loss in a row bounds the probability of exceeding three times that candidate's cost. The extra column uses the common set of near voters to certify the lottery as a unit. Its losses can be smaller than the corresponding averages of the pure-column losses.

Let $t$ be the game value. Compute a minimax mixture of columns and return the resulting distribution on winners. Since every outcome costs at most $5R$, the rule has guarantee $3+2t$ on this profile. The matrix has at most $m+1$ columns and rational entries with denominator dividing $n$. Ballot scans and a rational linear program suffice. Equilibrium selection can be made deterministic by lexicographic optimization if desired.

## Directed triangles near the extremal value

We give a counting lemma for an arbitrary oriented graph with vertex probability weights $\mu$. Zero weights are allowed. Suppose the incoming weight $d_j$ at each vertex $j$ is at least $t$. Let $B$ be the probability that two independent draws from $\mu$ do not lie together on a directed triangle. Equal draws are included in $B$. Then

$$
t\le\tfrac12,\qquad B\le5(1-2t). \tag{1}
$$

Indeed the mean incoming weight $D=\sum_j\mu_j d_j$ is at most $1/2$, since each adjacent pair has only one direction. Write $u_j$ for the weight of nonneighbors, counting $j$ itself, so its mean is $1-2D$. Let $A_j$ be the set of vertices $i\to j$ for which there is no path $j\to h\to i$, and $a_j$ its weight.

If $i\in A_j$, any predecessor of $i$ either points to $j$ or is nonadjacent to $j$. Otherwise we would have the missing return path. Thus $i$ has incoming weight at least $t-(d_j-a_j)-u_j$ from $A_j$ itself. Sum over $i\in A_j$ with weights $\mu_i$. The internal arc weight is at most $a_j^2/2$, so

$$
a_j\big(t-d_j+a_j-u_j\big)\le a_j^2/2,
\qquad a_j\le2(d_j-t+u_j).
$$

The second inequality also holds if $a_j=0$. Counting both orders of each arc that misses a triangle gives

$$
B=1-2D+2\sum_j\mu_j a_j
\le 1-2D+4(D-t+1-2D)
\le 5(1-2t).
$$

## Why the extra column forces a gap

Take a maximizing row distribution $\mu$ of the loss game. Each column now has mean loss at least $t$. Let $M$ be the total $\mu$-mass of eliminated candidates. The extra column gives

$$
t\le b(1+M)\le q(1+M). \tag{2}
$$

To apply (1), form a second graph $H$ on **all** candidates. Put $i\to j$ in $H$ exactly when $i\to z_j$ in $G$. This entails $i\to j$ in $G$, so $H$ is oriented, including when representatives coincide. The incoming weight at $j$ in $H$ is the loss against the pure column $z_j$, hence at least $t$.

Consider two eliminated candidates $i,j$ on a directed triangle of $H$. Relabel them if necessary so the triangle reads $h\to i\to j\to h$. Every voter in $T_i\cap T_j$ ranks $h$ above $i$ and $i$ above $j$. Yet $j\to h$ in $G$. Thus

$$
|T_i\cap T_j|/n\le b\le q. \tag{3}
$$

This is where common witnesses matter. Inclusion of the in-neighborhoods alone would not give two sets of voters that work for all such triangles.

Choose a voter $v$ uniformly and set $X(v)=\sum_{i\notin C}\mu_i\mathbf1[v\in T_i]$. Then $\mathbb E X\ge\alpha M$. On expanding the square, (3) bounds the intersection fraction by $q$ for all ordered pairs of eliminated candidates on a triangle. The others have total pair weight at most $B$ and intersection fraction at most one. Therefore

$$
\alpha^2 M^2\le (\mathbb E X)^2\le\mathbb E X^2
\le q M^2+\alpha B,\qquad
K M^2\le5\alpha(1-2t). \tag{4}
$$

For clarity, if the game value approached one half, (4) would force $M$ to vanish while (2) would force it to stay positive. The numerical gap follows by putting $z=1-2t\ge0$. From (2) we have $e\le z+2qM$, whence $e^2\le4q^2 M^2+2ez$. For $e\ge z$ this follows by squaring $e-z\le2qM$, and for $e<z$ the last term suffices. Multiplying by $K>0$ and using (4) yields

$$
K e^2\le (20\alpha q^2+2Ke)z.
$$

Consequently $3+2t=4-z\le4-\gamma(\alpha)$, as claimed.

## The comparison with pairwise counts

For completeness, specialize [1, Theorem 8 and Appendix F.2] to three voters. Use the $m=3^r$ strings of length $r$ over $\{0,1,2\}$ as candidates. Voter $s$ orders strings lexicographically with digit preferences $s,s+1,s+2$ modulo three. Let $o$ be the zero string. Let $A$ and $B'$ be the strings with first nonzero digit two and one, respectively. Use voter-candidate distances

$$
\begin{array}{c|ccc}
 &o&A&B'\\ \hline
0&1&3&3\\
1&5&5&5\\
2&1&1&5
\end{array}
$$

which respect the ballots. In any row, the difference of distances to two columns is bounded in absolute value by the sum in any other row on those columns. The only difference exceeding two involves a column of $B'$, which costs at least three in every row. These inequalities ensure the complete bipartite graph with the displayed edge lengths preserves them under shortest-path completion, by successively shortening three-edge subpaths. For $1/2\le\alpha<2/3$ we have $k=2$, giving costs $1,3,5$.

Translate the labels in all ballots and in the metric by the same string, adding coordinatewise modulo three. Pairwise counts are unchanged because they depend only on the digit difference at the first differing position. Every weighted tournament rule must therefore output the same lottery across the $m$ translations, with no neutrality assumption. Each label has mean cost

$$
\frac{1+(3+5)(m-1)/2}{m}=4-3/m.
$$

At least one translation gives that much expected cost or more. The optimum is one, so taking $r$ arbitrarily large proves the comparison. At $r=6$ this lower bound already exceeds $3.995$.

## Scope and replay

The separation does not compute the optimal unrestricted guarantee. For example at $\alpha=0.66$ the general lower bound [1] is $3.68$, well below our upper bound. Our second-moment argument loses its force at $\alpha=(\sqrt5-1)/2$, and the pairwise lower bound changes at two thirds. The theorem uses no conjecture about directed girth.

Run `python3 check.py`. It checks the triangle bound on every oriented graph on five labeled vertices with two weight vectors each. An exact rational simplex solver verifies both sides of 4,427 small games. The replay enumerates all sets of $k$ near voters for each rival, checks the one- and two-step ranking implications directly, and reconstructs the lower example under every translation for 9, 27 and 81 labels. The finite tests cannot certify the argument over arbitrary elections. `formal/Ballotgap.lean` checks the weighted arc inequality, its averaging step, the second-moment comparison and elimination of $M$. The graph, voting and minimax reductions remain written proofs.

## References

[1] Fatih Erdem Kizilkaya, Yusuf Hakan Kalayci, David Kempe and Evi Micha. [The Percentile Distortion of Asymmetric Maximal Lotteries and the Surprising Equivalence to the Caccetta–Häggkvist Conjecture](https://arxiv.org/abs/2612.20914v1), 13 December 2026. See [§8, p. 24](https://arxiv.org/pdf/2612.20914v1#page=24) for the question, [§3](https://arxiv.org/pdf/2612.20914v1#page=12) for the metric comparison and [Appendix F.2](https://arxiv.org/pdf/2612.20914v1#page=42) for the lower example.

[2] [Exact 1-3-5 maximal lotteries narrow the finite-candidate distortion gap](https://doi.org/10.5281/zenodo.25833411), Zenodo, 31 December 2026. Compared via the public abstract, which reports a finite-candidate matrix bound and a nine-label profile.
