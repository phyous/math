# Review of the correlation guarantee, 31 December 2026

## Prior results and scope

Wang and Zhang, [v2 of 26 December](https://arxiv.org/abs/2609.16278v2), §4, establish the limiting loss and a finite guarantee. We do not claim their dimension threshold. Wu and Yang, [v1 of 4 December](https://arxiv.org/abs/2612.07169v1), Theorem 5.1 and §§5.1–5.2, get the exact leading term for symmetric signs. Their proof is the key methodological precedent. The uniform problem needs to recover a factor of three left open by the sign comparison. It also needs a rank-constrained support estimate. The change from a fixed rank to growing rank, and the dependence on the tail of the requested distribution, are part of this one question.

Searches used Spearman compatibility, attainability, shrinkage, fixed marginals, the elliptope, graph Grothendieck constants, the two paper identifiers and combinations of these terms in arXiv metadata, Crossref, DataCite and public preprint listings. No matching earlier sharp rank formula was found in those checks. An OpenAlex search was rate limited. No search establishes priority. [Hansen's volume question](https://arxiv.org/abs/2612.47577) concerns the relative volume of attainable Kendall matrices, a different quantity from worst-case uniform shrinkage.

## Independent attack and recheck

A second AI researcher received the question and the source of the shrinkage problem without the proposed answer. They independently recovered the rank transition using a fixed-size partition, then read the manuscript. The two approaches use some of the same prior work. The review targeted the possible failure of complementary slackness for low-rank optima. The term involving the full unmasked sum in (2) is essential. A nonzero total occurs in 322 of the nontrivial conditional cases checked by the first script. The reviewer also checked the concavity comparison for a uniform marginal and the tail exponents in Theorem 2. We clarified why the infimum of support ratios cannot exceed one. More generally the claim could fail if a feasible point on one side had a separating quadratic score larger than the bound on the other side. The proof uses every symmetric zero-diagonal score, including indefinite ones.

## Separate finite check

[challenge.py](challenge.py) uses an alternate inequality with the same 364 directions but only 450 repeats. In the notation following (1), sort the absolute coordinates of $Z$ as $x_1\ge\cdots\ge x_6$. Put $y_j=\sqrt{3j}-\sqrt{3(j-1)}$. For each prefix take the matching signed row, up to reversal. Those six rows are distinct, and for their residual magnitudes $u_j$,
$$
 \sum_{i\le j}(x_i-y_i)\le\sqrt j\,u_j.
$$
Indeed the corresponding component of $Y$ has magnitude at most $\sqrt3$. For a decreasing nonnegative vector $w$ put $w_7=0$ and $D(w)^2=\sum_j j(w_j-w_{j+1})^2$. Expanding the squares of sums of the nonnegative decrements gives $D(w)\le\|w\|_2$. Summation by parts against $x+y$, then Cauchy–Schwarz, gives
$$
 \|x\|_2^2-\|y\|_2^2
 \le \|e\|_2 (D(x)+D(y))
 \le \|e\|_2 (\|x\|_2+D(y)).
$$
At retention 0.9 the root mean square $z$ of $\|x\|_2$ is at least $\sqrt{5.4}$. Taking expectations forces
$$
 z^2\le \|y\|_2^2+\sqrt{35.8/450}\,(z+D(y)).
$$
The left side minus the right is increasing on this interval and already exceeds 0.01 at its lower endpoint. The script uses rational bounds and checks the summation identities on 37,128 vector pairs. This sharpens the illustrative obstruction to 163,800 variables. It does not claim a minimum dimension. Neither finite test proves the limiting constants.
