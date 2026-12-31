## Abstract

Can a facility planner keep total travel within $1+\epsilon$ of optimal and simultaneously limit how much anyone gains by reporting a false location? We study a relaxed geometry in which each facility may carry an access height that is charged to its users as travel. There we prove the sharp order $\Theta_k(1/\epsilon)$ for the worst possible multiplicative gain, for every fixed number $k\ge2$ of facilities. The upper bound extends to arbitrary metrics, public demand weights and coalitions in which every participant seeks a large gain. The lower bound needs only a line of possible reports and permits arbitrary additional facility locations. For two facilities and the unit lift we reduce the individual bound of Fullerton, Hu and Plaxton from about 11.20 to four, and obtain a coalition bound of seven. The lift is theirs. We do not address their conjecture for people and facilities in the same Euclidean space, and our constants need not be tight in $k$.

## The rule and its interpretation

[Fullerton, Hu and Plaxton](https://arxiv.org/abs/2507.04485), §§4.1 and 5, introduce a two-facility rule on the line that lifts facilities into a plane. Their concluding section asks about other metrics, more than two facilities and the tradeoff between efficiency and incentives set by the size of the lift. What they call most pressing is other metric spaces, with the conjecture that constant guarantees are possible when people and facilities both lie in $\mathbb R^d$. That conjecture stays open here, because our facilities use an extra coordinate. We retain their basic rule. Our contributions are the general bounds, the coalition comparison, and a lower bound applying to *any* mechanism in the relaxed geometry.

Let reports be points of a metric space $(X,d)$ where the $k$-median minimum is attained, for instance a finite network metric or Euclidean space. There are positive public demand weights $w_i$. We may place up to $k$ facilities at points $(c,h)$ with $c\in X$ and $h\ge0$. The service distance of a person at $x$ is the least $d(x,c)+h$. One interpretation of $h$ is a final access leg shared by everyone using the site. We charge it to the objective. There are no payments. With a line of reports this is exactly the Manhattan lift of the cited work. We discuss an ordinary Euclidean lift below.

Social cost is the weighted sum of service distances. The unrestricted minimum $C$ never needs a positive height. Choose a minimizing set of base centers and assign each report to a nearest one, breaking ties deterministically. Discard unused centers. Write $m_j$ for the total assigned demand at center $j$. Given $\lambda>0$, set
$$
 h_j=\lambda C/m_j.
$$
Users may then switch to any closer lifted facility. Weighted travel at the assigned sites is at most $C+k\lambda C$. Thus the actual total $T$ is bounded by $AC$ with $A=1+k\lambda$.

Call a factor $b$ an individual guarantee when each person's truthful distance is at most $b$ times their distance after any unilateral misreport. A coalition guarantee means that after any joint misreport, **at least one** coalition member satisfies that inequality at their true location. Equivalently, it rules out a joint deviation making every member strictly better by more than that factor. These conventions also cover a distance of zero without dividing by it.

## Two bounds from one averaging argument

**Theorem.** The rule has individual and coalition guarantees, respectively,
$$
 b_1=\max\left(A,\frac{1+A}{\lambda}\right),
 \qquad b_{\rm all}=A+\frac{1+A}{\lambda}.
 \tag{1}
$$
For $k=2,\lambda=1$ the individual bound is four. The bound $3/(2-\sqrt3)$ in [Fullerton et al., Lemma 4.4](https://arxiv.org/abs/2507.04485) applies to the same rule with unit demands and their tie convention. Both results give total cost at most three times optimal. Equation (1) also gives seven against coalitions.

Let $t_i$ be the true service distance under the honest outcome. The function giving honest service at an arbitrary point is 1-Lipschitz, since each individual site cost has that property. Therefore for any comparison set $Q$ of total mass $q$ and point $x_i$ we have
$$
 q t_i \le T+\sum_{a\in Q}w_a d(x_i,x_a). \tag{2}
$$
Write $F$ for the unlifted optimum on the reported profile after a deviation.

**Single report.** Pick a lifted site serving $x_i$ after the lie. Let $m$ be its assigned mass before lifting on the reported profile and let $D$ be the distance from $x_i$ to its base. The actual service at $x_i$ is $D+\lambda F/m$. Apply (2) to the customers assigned to this base on the reported profile, with the true person $i$ included once whether or not their report was assigned there. Thus $q\ge m$ and $q\ge w_i$. The other customers are truthful. Their summed distances to the base are at most $F$. Also $C\le F+w_i D$, by keeping the reported centers and redirecting person $i$ to the chosen site. Hence
$$
 q t_i\le A(F+w_iD)+(q-w_i)D+F
       \le (A+1)F+AqD .
$$
Dividing proves the first claim, without assuming the same assignments before and after the lift.

**Several reports.** Suppose every coalition member strictly improves by a factor greater than $b=b_{\rm all}$. At the reported outcome redirect each coalition member from their reported assignment to a lifted site best for their true location. Leave nonmembers assigned as before the reported lift. Let $D_i$ be the distance from each member's true location to their new base and $V$ their weighted sum. Then
$$
 bV\le T,\qquad C\le F+V,\qquad T\le A(F+V).
$$
The first inequality uses the supposed improvement and the nonnegative heights. The second evaluates the true data at the reported centers. It follows that
$$
 (b-A)(F+V)\le b F,\qquad
 T+F+V\le (A+1)(F+V)\le b\lambda F . \tag{3}
$$

Some site receiving a coalition member has reallocated mass $q$ at least its reported mass $m$. Indeed at sites receiving no member the mass cannot increase, and all changes sum to zero. Take such a site, a member $i$ redirected there and its entire reallocated group $Q$. The sum of their distances to the base is at most $F+V$. Apply (2) and (3) to get
$$
 t_i\le D_i+\frac{T+F+V}{q}
      \le D_i+b\lambda F/m
      \le b(D_i+\lambda F/m).
$$
This contradicts the proposed joint improvement.

The same argument permits an ordinary perpendicular Euclidean height if the report space is Euclidean. Service then costs $\sqrt{D^2+h^2}$, between $\max(D,h)$ and $D+h$. The individual estimate becomes $\sqrt{A^2+((A+1)/\lambda)^2}$ by Cauchy–Schwarz. For coalitions use $b=1+A+(A+1)/\lambda$. The rightmost bound in (3) can be replaced by $(b-1)\lambda F$ since $(b-1)(b-A)\ge b(A+1)/\lambda$. The resulting $D_i+(b-1)h$ is at most $b\max(D_i,h)$.

## A necessary price of near-optimal travel

**Theorem.** Fix $k\ge2$ and $0<\epsilon<1$. Every deterministic rule with welfare ratio at most $1+\epsilon$ for all finite profiles on the real line has individual factor at least $1/(2\epsilon)$. Facilities may lie in any ambient metric preserving the line distances. In particular the bound holds with or without access heights.

Take $M$ people at zero, one each at $-1$ and $1$, and $k-2$ additional single people at $10,20,\ldots,10(k-2)$. The optimum is one. It is at most one by omitting one endpoint and at least one by the triangle inequality because two distinct locations must share some facility. The welfare guarantee forces a site within $(1+\epsilon)/M$ of zero and a distinct site near each distant person. For sufficiently large $M$ these use $k-1$ sites. The one remaining site cannot be strictly closer than one to both endpoints. Choose an endpoint person at $x=\pm1$ whose service cost is at least $1-(1+\epsilon)/M$.

Let that person report $y=\pm(1+\epsilon+\eta)$ with the same sign and small $\eta>0$. The optimum remains one. Now $y$ must have a dedicated facility. Any facility shared with another location would already cost more than $1+\epsilon$. The remaining $k$ occupied locations share at most $k-1$ facilities and so cost at least one. Thus the facility for $y$ lies within $\epsilon$ of it. At the person's true location the new service costs at most $2\epsilon+\eta$. Send $M$ to infinity and $\eta$ to zero to obtain the bound.

Setting $\lambda=\epsilon/k$ gives $A=1+\epsilon$ and
$$
 \frac1{2\epsilon}\le b_1^{\rm best}
 \le \frac{k(2+\epsilon)}{\epsilon}
$$
in the additive lifted model on the line. The corresponding coalition optimum lies between the same lower bound and the displayed upper bound plus $1+\epsilon$. These are matching orders in $\epsilon$ for fixed $k$. We do not establish tight dependence on $k$. The lower bound here does not grow with $k$, while the upper bound grows linearly in it.

## Adversarial checks and limits

The replay compares every pair of distinct report profiles in four finite settings, including weighted cycle distances and three facilities. All 1,560,000 ordered changes are checked by exact scaled integer travel costs after solving the underlying finite location problem by enumeration. Comparing the changed agents suffices since adding coalition members with unchanged reports cannot erase a witness to (1).

A stronger interpretation of coalition protection fails. With $k=2,\lambda=1$, line reports $(0,0,0,1,2)$ and lexicographic ties, the last two users have distances $1/2,3/2$. Changing their reports to $0,1$ gives distances $0,1$ at their true positions. One individual's gain is unbounded while the other improves by only $3/2$.

Lean checks the aggregate inequality (3) and the selected member's comparison over rational quantities. The metric proof and mechanism-independent lower bound are written arguments. Computing a global $k$-median may itself be costly. We do not require continuity under changing reports. An extra service coordinate is essential to the mechanism described here. The upper bounds say nothing about rules whose sites must lie in the same Euclidean space as the agents, so the conjecture for that setting is untouched.
