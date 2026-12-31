## Abstract

How many distinct peaks can a mixture of $k$ planar Gaussian densities have? Tarkenton constructed equal-weight mixtures with $(2/3)k^2+O(k)$ modes and asked whether that leading coefficient can be exceeded. We give equal-weight mixtures with at least
$$
                 (2/3+1/10368)k^2-O(k)
$$
nondegenerate modes. The improvement is small but quadratic. At a second distance scale, some nearly parallel components that would normally produce simple pair crossings form another family of triangles. A calculated change in Gaussian amplitude along each ridge creates an extra peak per matched triple. We pay for all crossings lost in producing this change. Ordering the construction in growing bands and applying Pang's dimension lift also improves the known asymptotic ratio $4/3$ to the binomial benchmark for every fixed dimension at least two.

## The benchmark

Let $M(d,k)$ be the largest possible number of nondegenerate local maxima of a positive mixture of $k$ Gaussians with positive definite covariance matrices on $\mathbb R^d$. Use $M_{\rm eq}$ for equal mixture weights. The conjectural count
$$
                     B_d(k)=\binom{k+d-1}{d}
$$
was recorded by [Améndola, Engström and Haase, Conjecture 5](https://arxiv.org/abs/1702.05066). Their Theorem 6 uses crossings of narrow ridges. [Kabata, Matsumoto and Okuno, Theorem 1](https://arxiv.org/pdf/2608.01776#page=3) proved the existence of seven peaks from three planar components. A small central peak coexists with three near crossings and three near the means.

[Tarkenton, *An Infinite Family of Counterexamples to the Planar Gaussian Mixture Mode Conjecture*, Theorem 1.3 and §7](https://doi.org/10.5281/zenodo.25646920) arranged three arrays of ridges to get $B_2(3m)+\lfloor 3m^2/2\rfloor$ modes with equal weights. His [§7, p. 16](https://zenodo.org/records/25646920/files/Tarkenton-Planar-Gaussian-Mixtures.pdf) asks whether $2/3$ is optimal as a leading quadratic coefficient. His [all-dimensions paper, Theorem 1.1](https://doi.org/10.5281/zenodo.25642053) combined simultaneous prefix counts with [Pang's Lemma 2.1](https://arxiv.org/pdf/2612.22240#page=2), achieving asymptotic ratio $4/3$ to $B_d(k)$ as $k$ grows with $d$ fixed.

**Theorem.** We have
$$
 \begin{aligned}
 M_{\rm eq}(2,k)&\ge (2/3+1/10368)k^2-O(k),\\
 \liminf_{k\to\infty} M(d,k)/B_d(k)&\ge 4/3+11/2322432,\qquad d\ge2 .
 \end{aligned}
$$
Only the first guarantee requires equal weights. The construction uses increasingly disparate length scales. We give no upper bound or claim of practical visibility for its smallest peaks.

## Where the extra peaks come from

For $k=3m$, the existing planar construction counts $3m^2$ crossings between different families, approximately $3m^2/2$ triangle centres, and $3\binom m2$ distant crossings within the families. These already account for $(2/3)k^2+O(k)$, before any modes near component means.

We change one family. Within a block, label three groups left, middle and right, with $r,r/2,r$ lines respectively. At the new scale we retain every crossing between groups. When the outer indices $i,j$ and middle index $h$ satisfy $i+j=2h$, three such crossings together yield four peaks. We retain the within-left and within-right crossings at later scales. We count **none** of the within-middle crossings. Each block gains
$$
                3r^2/8-\binom{r/2}{2}=(r^2+r)/4.
$$
The new local pattern needs a narrower middle line with a higher amplitude than it had in the first pattern. Shifting the Gaussian along its length produces the change while keeping every integral equal. We first prove both local patterns, then assemble them using actual Gaussians. The first pattern and the idea of distant pair crossings follow Tarkenton, §§2–3. We modify the widths and amplitudes to make the second pattern possible.

## Elementary estimates

Write
$$
 g(u)=e^{-u^2/2},\qquad h(u)=u g(u),\qquad p(u)=(1-u^2)g(u).
$$
Thus $g'=-h$ and $g''=-p$. We repeatedly use the following test. If the partial derivatives point strictly inward on the corresponding opposite faces of a closed rectangle and the Hessian is negative definite throughout, its maximum is interior and nondegenerate. These properties survive sufficiently small perturbations of the function and its first two derivatives. A nondegenerate maximum also persists under such perturbations by choosing a sufficiently small ball with strict boundary drop and negative Hessian.

Set $L=4.96$ and $\nu=0.55$. Decimals in inequalities and parameter choices are exact. In a one-sided train of standardized distances starting at $t\ge3.9$ and increasing by at least $L$, the sum of $(1+u^2)g(u)$ is bounded by
$$
                       T(t)=\frac{100}{99}(1+t^2)g(t).
$$
Indeed the ratio of successive upper envelopes is at most $(1+L/t)^2 e^{-Lt-L^2/2}<1/100$. This controls values and both derivatives. We use
$$
 T(3.97)<.007,\quad 2T(4.9)/\nu<.001,\quad
 T(5.9)<.000002,\quad T(6.7)<10^{-8}.
$$
For reproducible rational checks of the decimal estimates below, put $S_j=\sum_{\ell=0}^j x^\ell/\ell!$ for $x\ge0$. For $x<j+1$ use
$$
 S_j\le e^x\le S_j+\frac{x^j}{j!}\frac{x}{j+1-x}.
$$
This follows by summing a geometric majorant. Reciprocals give bounds on $g$ with $x=u^2/2$. The replay uses $j=76$ and lists the endpoint comparisons. Monotonicity follows from $h'=p$ and $p'(u)=u(u^2-3)g(u)$.

## The first pattern

Use three coordinates $X=x,y,-x-y$, respectively, on the same plane. In the first two families put lines at $Lj$ and in the third at $Lj+L/2$. The indices in each are $m$ consecutive integers centred to within one of zero. Each line contributes
$$
                         v g((X-c)/v)
$$
at offset $c$. The width $v$ is one except on designated intervals in the first family, where $v=\nu$. At this stage these are limiting ridges. For a single band construction the designated interval is the middle third of the first family.

For the full periodic train $f_v(u)=v\sum_{j\in\mathbb Z}g((u-jL)/v)$, both zero and $L/2$ have zero derivative. The tail estimates give
$$
                   f_v''(0)<-.999,\qquad f_v''(L/2)<.48
$$
for either width. At a crossing use the two active residuals as coordinates. The third train is at half spacing, so its nonnegative contribution to the second derivative is bounded by $.48(du+dv)^2$, less than the negative contribution in magnitude. The same crossing works if the third family is absent in the local limit.

A triple with index sum $0$ or $-1$ has residual sum $\pm L/2$. Consider the positive case, since reflection gives the other. Equal widths give a critical point at three residuals $L/6$ with strictly negative curvature in each train. For first-family width $\nu$, use residuals $u,y,y$ with $y=(L/2-u)/2$. The equation is $-f_\nu'(u)+f_1'(y)=0$. At $u=.518$ the left side is below $-.00038$, and at $.524$ it exceeds $.00032$. For example the three terms
$$
                h(u/\nu)-h(y)+h(L-y)
$$
give bounds $-.00039$ and $.00033$ in the indicated directions. The neglected contributions have magnitude below $.00001$ by the tail bound. On this interval $u/\nu<.953$ and $.978\le y\le.981$. The inequalities $p(.953)>.05$ and $p(.981)>.023$ dominate the tails of the two second derivatives. The resulting critical point is strictly concave in all directions.

These peaks persist for finite trains away from boundaries. More precisely, discard a constant number of index rows on either side of each end or width transition. At a crossing apply the same exclusion to the predicted third index, allowing indices well outside that family's range. The omitted tails tend to zero in two derivatives as the chosen exclusion width grows, and there are only finitely many local patterns. With $b$ ends and width transitions this costs $O(bm)$ points. Different centres have different nearby lines or opposite signs of their residuals. A crossing has two residuals near zero and no third near zero. The centre of a triangle has three absolute residuals between $.5$ and $1$. Small disjoint neighbourhoods can therefore be used.

There are $3m^2$ cross-family pairs. The two index sums give $3m^2/2+O(m)$ triples since among two centred indices the fraction whose sum remains in the centred interval is $3/4+O(1/m)$, by subtracting the two corner triangles. Thus we keep $9m^2/2-O(bm)$ modes at the first scale. This count is unchanged to the indicated precision if family sizes differ by a bounded amount.

We will also need the elementary fact that in **any subset** of a single train, even with mixed widths in $\{\nu,1\}$, there is one nondegenerate maximum within $.01$ of each included offset. On the interval of radius $.01$ the other terms have derivatives and second derivatives bounded in total by $2T(4.9)/\nu$. The central term gives inward derivative magnitude above $.009$ at both ends and second derivative below $-.99$ throughout.

## Reusing one family at a greater distance

Let $J=16$, $r$ a positive multiple of four, $m=6Jr$, $P=2L$ and $B=JrP$. Split the first family into three consecutive thirds, each into $J$ groups of $2r$ consecutive indices. For each group position and each parity take the corresponding $r$ indices in each third. This gives $2J$ blocks. Within a block remove the outer halves of the middle list in total, retaining its central $r/2$ indices. The removed lines will be handled separately and stay in the first pattern. After subtracting a common offset the three lists at the first scale have positions
$$
       Pi-B,\quad Ph,\quad Pj+B,
 \qquad i,j\in I=[-r/2,r/2)\cap\mathbb Z,\quad
 h\in \mathcal H=[-r/4,r/4)\cap\mathbb Z .
$$

At the new scale take coordinates $(x,z)$ translated and sheared separately for each block. Use the following centres as functions of $z$, with amplitudes and widths as indicated.

| List | Centre | Amplitude | Width |
|---|---|---:|---:|
| Left | $Pi+B(z-1)$ | 1 | 1 |
| Right | $Pj-B(z-1)$ | 1 | 1 |
| Middle | $Ph+\delta z$ | $\nu 2^z$ | $\nu$ |

Here $\delta=1.415$. For a chosen left-right pair use coordinates $u=x-Pi-B(z-1)$ and $v=x-Pj+B(z-1)$. Then
$$
 z=z_0+(v-u)/(2B),\qquad z_0=1+(j-i)/(2Jr)\in[31/32,33/32].
$$
Put $a=2\nu=1.1$. A middle residual, with sign reversed and divided by its width, is
$$
         w=\frac{P(2h-i-j)+2\delta z-u-v}{a}.
$$
Call the triple matched if $i+j=2h$. On bounded $(u,v)$ sets the three participating terms in a matched triple differ by $O(1/B)$ in two derivatives from
$$
 F=g(u)+g(v)+a b g(w),\quad
 w=(D-u-v)/a,\quad D=2.83 z_0,\quad b=2^{z_0-1}.             \tag{1}
$$
The constants are uniform in the indices. We first work with this fixed value of $z_0$. In particular $.978<b<1.022$.

### Four maxima around a matched triple

Use $s=(u+v)/2,\ t=(u-v)/2$. In these variables $w=(D-2s)/a$. At $t=0$ the negative half of the $s$ derivative equals
$$
                     H(s)=h(s)-b h((D-2s)/a).
$$
On $|t|\le.001$ its change is below $.000002$ by the symmetric Taylor bound on $h$ for $0\le s\pm t\le1$.

**Centre.** Take $T_*=.995$ and
$$
            (D-aT_*)/2\le s\le T_*,\qquad |t|\le.001 .
$$
On this rectangle $0<w\le T_*$, $.82<s<1$ and $p(s\pm t)>.004$. The Hessian is negative definite, with a strict inward $t$ derivative of magnitude above $.000008$ on the two $t$ faces. The $s$ signs follow from
$$
            H((D-aT_*)/2)<-.006,\qquad H(T_*)>.002 .
$$
For the first bound, $b h(T_*)-h((D-aT_*)/2)$ increases in $z_0$ since $.978(.69)h(T_*)>1.415(.24)$ and $p(.82)<.24$. For the second, the largest subtracted term occurs at $z_0=33/32$. The endpoint comparisons use $.69<\log 2<.70$.

**Near the left-right crossing.** Use $.08\le s\le.33$, $|t|\le.001$. Here $1.89<w<2.51$. We have $H(.08)<-.01$ and $H(.33)>.003$. For the upper face, $b h(w)$ decreases with $z_0$, since its logarithmic derivative is $\log 2+(2.83/a)(1/w-w)<0$. Use $b<.979$ at $31/32$. The lower face uses $b>.978$ and the largest $w$. For curvature,
$$
                 p(.331)+2(1.022)p(1.89)/a>.03 .
$$
Indeed the first two terms of (1) contribute at most $-2p(.331)(ds^2+dt^2)$ and the third at most $-4(1.022)p(1.89)ds^2/a$. The $t$ derivatives are again inward.

**Near each outer-middle crossing.** Use $0\le v,w\le.16$ with $u=D-v-aw>2.4$. The derivatives are $h(u)-h(v)$ and $a(h(u)-b h(w))$. The zero faces give inward margins above $.04$, and the upper faces have margins above $.019$, using $.978h(.16)-h(2.4)>.019$. The negative Hessian is bounded below by
$$
           \big[.978 p(.16)+(1+a^2)p(2.4)\big]I>.3 I.
$$
Exchanging $u$ and $v$ gives the other rectangle.

All four rectangles are separated by their residual ranges. The remaining lines in the three lists have absolute standardized residuals at least $6.7$ throughout these tests. The bounds here use $|u|,|v|<3$ and $|w|<2.51$. In the limiting charts their residual gradients have entries bounded by two, amplitudes are at most $1.2$ and the terms in each direction are spaced by at least $P$. Hence each omitted gradient or Hessian entry costs less than $6\cdot1.2\cdot4 T(6.7)<10^{-6}$ in total. In the centre rectangle the smallest curvature magnitude is at least $.008$, and even the smaller inward margin survives. Unfreezing $z$ changes the full local sums by $O(1/B)$ in two derivatives. To see uniformity, differentiate the translated trains also in $z$, treating it temporarily as independent. Every derivative through order three is bounded by summing a polynomial times a Gaussian at points separated by at least $P$ in standardized units. Composing with the affine $z=z_0+O(1/B)$ gives the bound. These arguments need only $r$ sufficiently large. They still work if arbitrary other lines have been deleted.

### Unmatched crossings

Each pair of different lists belongs to at most one matched triple. For a pair without a present match, centre a chart at its intersection and use its own two signed standardized residuals in the square $[-.02,.02]^2$. At a left-right intersection $z=z_0$. At an outer-middle intersection, $|z-1|\le(3rP/4+\delta)/(B-\delta)<.05$ for large $r$. In all charts the variation of $z$ has slopes $O(1/B)$. No third-list term is close in the frozen chart, since its residual numerator has a nonzero integer multiple of $P$ and
$$
              P-2.83(1.05)-(1+a).02>6.7 .
$$
This uses the same linear relation for $u,v,w$, solved for whichever residual is missing. Division by $a$ with the displayed numerator bound alone would not suffice for a missing middle term. In that case the precise lower bound is $(P-2.83(33/32)-.04)/a>6.3$. Using $T(6.3)<1.1\cdot10^{-7}$ here still leaves the total entry error below $.00001$. The two active terms have amplitudes above $.95$, and by direct differentiation give inward margins above $.018$ and negative Hessian at most $-.9I$. Thus one peak persists. Unmatched charts have only two absolute standardized residuals below $3.5$, and matched charts have exactly three. These labels and the disjoint rectangles distinguish all counted maxima.

The $r^2+2r(r/2)=2r^2$ cross-list pairs therefore yield at least $2r^2+3r^2/8$ modes. To count matches, for fixed $h$ there are $r-|2h+1|$ pairs summing to $2h$. Summing over $\mathcal H$ gives $3r^2/8$.

## Realizing both scales with equal Gaussian weights

We specify all remaining tilts to ensure that the ordinary crossings coexist with the new patterns. A line has coordinates $(X,Y')$ equal to $(x,y)$, $(y,x)$ or $(-x-y,y)$ according to family. Each change of coordinates has absolute determinant one. A line of width $v$ and original offset $c$ becomes
$$
 v g\left(\frac{X-c-\sigma Y'}v\right)
             \exp(\lambda z-\gamma z^2),\qquad z=\epsilon^H Y'.       \tag{2}
$$
Here $H$ denotes a positive integer scale exponent. The slope $\sigma$ tends to zero. For active middle lines use $\gamma=\epsilon$ and $\lambda=\log 2+\epsilon$. For all other lines take $\lambda=0$ and
$$
        \gamma=(v/\nu)^4\epsilon\exp[-(\log 2+\epsilon)^2/(2\epsilon)] .
$$
All quadratic parts are negative definite. The integral of (2) is proportional to $v^2\epsilon^{-H}\gamma^{-1/2}\exp(\lambda^2/(4\gamma))$, the same for every term by substitution. Normalizing the sum therefore gives an equal-weight Gaussian mixture. At bounded locations (2) converges in two derivatives to the first pattern.

For each family organize its lines into a finite binary tree. In the first family treat each special block as a single leaf for now, along with separate leaves for all unused lines. The other two families have individual leaves. Number the internal nodes by positive integer exponents increasing down each branch, all less than $H$. At a node of exponent $\ell$, add zero to the slopes of its left child and $\epsilon^\ell$ to those of its right child. At each special block add slopes $B\epsilon^H,-B\epsilon^H,\delta\epsilon^H$ to the left, right and middle lists respectively. Continue binary splitting separately within its left and right lists, now with exponents greater than $H$. Stop at individual lines. Leave the middle list unsplit.

At a binary split with earlier common slope $c_0$, take coordinates
$$
        U=X-c_0Y',\qquad V=X-(c_0+\epsilon^\ell)Y'.
$$
For a selected pair in different children, $U,V$ range within $.01$ of their two distinct original offsets. Thus $|Y'|$ has order $\epsilon^{-\ell}$. Later tilts vanish in this chart. If $\ell<H$ then $z\to0$. If $\ell>H$ the children consist only of ordinary outer lines with $\lambda=0$ and superpolynomially small $\gamma$. The limit is the sum of two independent one-dimensional trains. The single-train test gives one nondegenerate maximum per pair.

At a special block use $z=\epsilon^H Y'$ and subtract the earlier shear $c_0Y'$ and the block's common offset from $X$. The limiting lines and amplitudes are precisely the displayed three lists. Later binary tilts disappear on their bounded charts.

In both types of chart all other families escape in transverse residual, since $Y'$ diverges and $X/Y'\to0$ in the chosen family's coordinates. Within the same family a line separated at an earlier split has transverse residual growing at least as a constant times $\epsilon^{-1}$. Its transverse Gaussian beats even the largest longitudinal multiplier $\exp(O(1/\epsilon))$. Derivatives introduce at most polynomial factors in $\epsilon^{-1}$ on the chart. This proves convergence in two derivatives for each fixed finite arrangement. It also separates the charts. Different scales have different orders of $|Y'|$, and at one scale different branches are separated by an earlier tilt. Within one binary chart different pairs use distinct offset boxes. Choose $\epsilon$ sufficiently small only after the entire finite arrangement is fixed.

## Counting and extending to every fixed dimension

The binary splits account for every within-family pair except pairs within a special block assigned to different lists or both assigned to its middle list. The former were counted in the new pattern and the latter are forgone. Consequently with $k=18Jr$ the gain over the pair and first-triangle count is at least
$$
     2J\left(\frac{3r^2}{8}-\binom{r/2}{2}\right)
         =\frac J2(r^2+r)\ge k^2/10368 .
$$
There are only a bounded number of width transitions. This proves the first bound on this subsequence. The step size is fixed. Padding with the bounded number of missing equal-weight components centred sufficiently far away preserves all the specified nondegenerate modes and changes the quadratic estimate by $O(k)$.

To lift the improvement we need a single ordered family working simultaneously for every prefix up to a chosen length. Cycle through the three original directions, taking in each direction successive offsets indexed $0,-1,1,-2,2,\ldots$. In the first direction partition each half of the index axis, nonnegative and negative separately, into consecutive bands of lengths
$$
                 W_j=6Jr_j,\qquad r_j=4\lceil(4/3)^j\rceil .
$$
Apply the block organization independently to every sufficiently large band, with width $\nu$ on its middle third. Leave finitely many small bands ordinary. The earlier binary tree separates all blocks as before. Design the whole finite list, completing bands beyond the final prefix if needed, then delete the excess lines. For each prefix only $O(\log k)$ width transitions matter. The estimates for each split and each retained crossing apply to subsets. A broken matched triple leaves its two surviving lines with an unmatched crossing. The finite choice of $\epsilon$ can accommodate all prefixes.

A complete band of width $W$ gains at least $W^2/(72J)$ over ordinary within-family pairs. An incomplete band can lose at most $W^2/(144J)$ since the only missing pair guarantees are within middle lists. On one half-axis let $W$ be the length of the currently filling band. Completed squared lengths sum to $(9/7+o(1))W^2$ by the geometric series. The number of first-family indices on this half-axis is $k/6+O(1)$ and is at most $(4+o(1))W$. Hence $W\ge (1-o(1))k/24$. Summing the two half-axis gains gives a planar prefix lower bound
$$
 \left(\frac23+\frac{2(9/7-1/2)}{24^2\cdot72J}-o(1)\right) k^2
           =\left(\frac23+\frac{11}{4644864}-o(1)\right) k^2 .
$$
The $O(k\log k)$ boundary losses are absorbed here. These bounds depend on prefix length independently of the final list size.

For completeness, [Pang, Lemma 2.1](https://arxiv.org/pdf/2612.22240#page=2) turns prefix counts $N_j$ into counts $\sum_{j\le l}N_j$ at prefix $l$ in one higher dimension. Multiply the $i$th term by $g(\tau^{-3i}(y-\tau^{3i+1}))$ in a new coordinate. Near $y=\tau^{3j+1}(1+u)$ with $|u|\le1/3$, the earlier factors converge to one with first two $u$ derivatives $O(\tau^5)$ or smaller. The later factors and derivatives are superpolynomially small. The $j$th factor is $g(\tau u)$. Near any chosen nondegenerate maximum of prefix $j$, the old Hessian stays negative definite. The $u$ curvature is $-\tau^2$ times the positive $j$th term plus $o(\tau^2)$, and the mixed derivatives are $O(\tau^2)$. The full Hessian is negative definite by completing the square. On a sufficiently small fixed old ball the old boundary drop persists uniformly, and the $u$ faces have inward derivatives. Distinct $j$ use disjoint intervals. Choosing $\tau$ sufficiently small works simultaneously for the finite list. This lift generally changes the weights.

Since $\sum_{j\le k} B_d(j)=B_{d+1}(k)$, a lower bound on the limiting prefix ratio survives each fixed number of lifts. The planar prefix bound divided by $B_2(k)$ proves the second assertion.

## Replication and limitations

The accompanying Python replay checks rational bounds for the derivatives, sums the matches independently by enumerating integer pairs and checks the count constants. A separate floating-point Newton test retains the entire three-list pattern, including the variation of $z$ across a chart. At $r=4,8,16$ it finds 38, 152 and 608 distinct stationary peaks, respectively. At $r=16$ the smallest eigenvalue of the negative Hessian at the reported peaks is about $.05185$ in coordinates $x,B(z-1)$. These are local rescaled tests. They do not construct a numerically well-conditioned global density.

Lean checks the exact match counts, the gain arithmetic and rational comparisons at the delicate sign changes. The exponential enclosures, multiscale limits and dimension lift are analytical arguments. The new coefficient answers a question about how many modes can exist. It says nothing about recovering these modes from a finite sample. In particular, normalization can make the mass in the displayed windows extremely small.
