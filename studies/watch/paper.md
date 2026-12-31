## Abstract

A moving probe looks for a coherent quantum walker on an $n\times n$ periodic square lattice. At each tick it moves one edge and attempts a projective site measurement. Up to $e$ measurements per tour may fail to take place, at positions chosen anew on every repetition. We find the exact minimum length of a closed tour guaranteeing eventual detection with probability one from every state. For even $n\ge6$ and $e\ge1$ the optimum is $n(e+1)$. For odd $n\ge7$ and a single omission it is just ten ticks, independent of lattice size. These statements require an explicit nonresonance condition satisfied, for example, by unit sampling time in hopping units. A product of amplitudes converts adversarially varying omissions to a time-independent support test. We give the remaining small cases, all even sizes at every omission budget, and a resonant counterexample. For even sides and no omissions, Ruge Lin (3 December 2026) had already shown that $2n-2$ fixed sites are necessary and sufficient. We add a closed tour of that length, the odd sides and all results with omissions. These are lengths of one repeating tour and detection is only eventual. The wait can be extremely long. For a ten-tick tour on a $101\times101$ torus the mean detection time from a uniformly random site is more than 39 million ticks with no omissions, and more than 78 million when one particular test is skipped on every pass.

## Measurements and the minimum period

Take the nearest-neighbor hopping Hamiltonian $H$ equal to the adjacency matrix of the square torus $(\mathbb Z/n\mathbb Z)^2$, $n\ge3$. In hopping units and with $\hbar=1$, one step of duration $\tau>0$ gives $U=\exp(-i\tau H)$. At the probe site $x$ an unsuccessful measurement replaces the unnormalized state by $(I-|x\rangle\langle x|)U\psi$. A skipped measurement applies just $U$. A successful measurement ends the process. The squared norm along the no-click trajectory is its survival probability.

A closed tour consists of $L$ successive sites $x_0,\dots,x_{L-1}$, including the nearest-neighbor move from $x_{L-1}$ to $x_0$ on repetition. Sites can be revisited. At most $e$ tests in each aligned period of $L$ may be omitted. Test positions can change arbitrarily from period to period. A missed test has no physical effect. It differs from performing a measurement and losing its readout.

Write $r=e+1$. Let $\mathcal E$ be the set of distinct energies and $\Sigma_r$ the set of all sums of $r$ energies with repetitions. Our sampling assumption for a proposed length $L$ is
$$
 L\tau(a-b)\notin 2\pi\mathbb Z
 \qquad (a,b\in\Sigma_r,\ a\ne b).
$$
In particular every nonzero algebraic $\tau$ works for all lengths and budgets. The energies are sums of roots of unity and $\pi$ is transcendental. Other sampling times are allowed by the same test. The lower bounds below need no nonresonance.

**Theorem 1.** The following minima guarantee eventual detection for every initial state and every allowed omission sequence. The expected time is finite but can be enormous, as the section on waiting times shows.

| Side $n$ | No missed tests | One missed test per tour |
|:--|--:|--:|
| 3 | 5 | 6 |
| 5 | 8 | 9 |
| Odd, at least 7 | 8 | 10 |
| Even, at least 4 | $2n-2$ | $2n$ |

For even $n$ and all $r\ge2$ the minimum is $nr$, except at $n=4$ with $r$ odd where it is $4r+2$. We do not classify more than one missed test on odd tori.

A fixed probe can miss entire stationary states by destructive interference, as in the dark-state analysis of Thiel et al. [1]. Moving detectors have also been studied, for example with randomized relocation [2]. There is a related static node-selection problem in graph observability [3]. Li et al. [4] explicitly report the minimum number of control nodes for torus grids. We treat the static zero-loss rank problem as prior territory.

Ruge Lin (3 December 2026) [5, footprint.md] proved the static count for this measurement problem. On a square torus with even side $L$ and equal hopping in both directions, every set of fewer than $2L-2$ detector sites leaves a dark state, and $2L-2$ sites on two adjacent rows, tested at suitable times, detect every state eventually. The lower bound uses the same zero-energy count as ours, and the layout is close to our two-row tour. So the number $2n-2$ in the zero-omission column for even sides is Lin's. Our question adds a nearest-neighbor closed route, one site test per tick at a fixed interval, odd sides, and omitted tests whose positions can change on each pass. We found none of these in Lin's file.

## How a changing loss pattern reduces to a static test

For a nonzero eigenvector $f$ of $H$ put
$$
 w(f)=\#\{j: f(x_j)\ne0\}
$$
counting visits with multiplicity. The condition
$$
 w(f)\ge r\quad\text{for every nonzero eigenvector}
 \tag{1}
$$
is necessary. Otherwise omitting the same at most $e$ positions on each pass leaves that state dark forever. In particular a $d$-dimensional eigenspace forces $L\ge d+e$, since fewer than $d$ surviving evaluations have a nonzero kernel.

**Lemma.** Under the sampling assumption, (1) suffices even with varying omissions.

Consider $M=|\Sigma_r|$ periods with no norm decrease. All attempted measurements must then find zero amplitude before projection, so evolution throughout the block is exactly unitary. Resolve the initial state into its spectral components $\psi_E$. In period $b$ the amplitude at offset $j$ is
$$
 f_j(b)=\sum_{E\in\mathcal E}
       e^{-i(j+1)\tau E}\psi_E(x_j)\,e^{-ibL\tau E}.
$$
One component is nonzero. By (1) choose $r$ offsets on which this component is nonzero. At least one of these offsets is measured on every pass. Hence the product of their $r$ amplitudes vanishes for $b=0,\ldots,M-1$.

This product is an exponential polynomial with frequencies in $\Sigma_r$. Its smallest energy sum with nonzero factors comes from choosing the smallest available energy at each offset, and this choice is unique. That coefficient cannot cancel. But the $M$ distinct phase factors give an invertible Vandermonde system on the first $M$ periods, a contradiction. For each allowed finite omission pattern the block operator consequently has norm strictly below one by finite-dimensional compactness. The maximum over the finitely many patterns is still below one. Survival decays at least geometrically in blocks, proving the lemma.

## Even tori

For each diagonal $x+y=t$ the vector
$$
 f_t(x,y)=(-1)^y\mathbf1_{x+y=t}
$$
has energy zero. At any site the horizontal and vertical contributions cancel in pairs. The same holds for lines $x-y=t$. Thus every one of $n$ disjoint diagonals needs at least $r$ visits, giving $L\ge nr$.

At $r=1$ there is a stronger bound. The plane waves indexed by $(p,q)$ have energy $2\cos(2\pi p/n)+2\cos(2\pi q/n)$. The zero-energy pairs satisfy $q=n/2\pm p$, so the multiplicity is $2n-2$. This is attained by walking along $x=0,\ldots,n-2$ on row zero and returning over row one.

To check the last statement, write the restriction of an eigenvector of energy $E$ to row $y$ as $v_y$. With $X$ the horizontal cycle adjacency, the recurrence is
$$
 v_{y+1}=(E I-X)v_y-v_{y-1}.
$$
Two entire adjacent rows determine the field. If an eigenvector vanishes on the proposed tour, the first two rows could be nonzero only in the same missing column. When $E\ne0$ at least one horizontal frequency is unavailable, either $p=n/2$ for $E>0$ or $p=0$ for $E<0$. A singleton row would contain both, so both rows vanish. For $E=0$ the horizontal modes $0,n/2$ each permit a single vertical frequency, respectively $n/2,0$. The two singleton amplitudes must therefore be both opposite and equal. This also gives zero.

### Surviving many lost measurements

For $r\ge2$ scan the rows $0,\ldots,r-1$ one column at a time, taking the forward order in even columns and the reverse order in odd columns. Row numbers are taken modulo $n$ even if $r>n$. The final column has odd index, so the tour closes in one step. Its length is $nr$.

We count nonzero visits of any eigenvector along this strip. If every row is nonempty there are at least $r$. Otherwise there is an empty row. For $E=0$ this forces the horizontal modes $0,n/2$ to vanish in every row, by the unique vertical frequency property. For $E\ne0$ a horizontal mode was already unavailable. In either case each occupied row contains at least two nonzero entries. No two consecutive rows can both be empty.

These facts give $r$ visits except possibly when $r$ is odd and the strip alternates empty and occupied rows starting and ending empty. In that case each occupied row is a nonzero eigenvector of $X$ by the recurrence. It cannot contain two consecutive zeros, so it contains at least $n/2$ nonzero sites. For $n\ge6$ this supplies the missing visit. For $n=4$ and odd $r$ concatenate the six-step zero-loss route with $(r-1)/2$ copies of the eight-step one-loss route at the same starting site. Because visit counts add, this attains $4r+2$.

To see why $4r$ cannot work at $n=4$ with odd $r$, equality in the diagonal bound would give exactly $r$ visits to each line of both slopes. Fix a line $x+y=t$. Only two lines $x-y=u$ meet it. Let their respective overlap counts be $a,b$ with $a+b=r$. Subtracting the signed eigenvectors of intersecting lines gives nonzero eigenvectors supported on the symmetric differences. Condition (1) demands $2r-2a\ge r$ and $2r-2b\ge r$, impossible for odd $r$. A closed route has even length on this bipartite graph.

## Odd tori

Let $\zeta=e^{2\pi i/n}$. For odd $n$, the map $\zeta\mapsto\zeta^2$ is a field automorphism. It sends a cosine pair value $a=\zeta^p+\zeta^{-p}$ to $a^2-2$. Thus equality of energies $a+b=c+d$ also gives equality of the sums of squares. The unordered pairs of cosine values coincide. Each energy consists exactly of sign changes and interchanges of the two indices. The largest multiplicity is eight for $n\ge5$, attained with distinct nonzero cosine indices up to sign.

For $n\ge5$ with no omissions walk along four consecutive columns of row zero and return on row one. An eigenvector has at most four distinct horizontal frequencies. Four consecutive zeros force the whole row to vanish by a Vandermonde system. Two such rows suffice. The eight-dimensional lower bound proves minimality.

For a single omission use five consecutive columns of both rows. At least one full row of the field is forced to vanish. Consider first a pair of distinct nonzero indices up to sign, with cosine values $a,b$. The other row satisfies the fourth-order recurrence with characteristic polynomial
$$
 (z^2-az+1)(z^2-bz+1)
 =z^4-(a+b)z^3+(2+ab)z^2-(a+b)z+1.
$$
All five coefficients are nonzero. Indeed $a+b=0$ requires opposite cosine values, impossible at odd order. If $2+ab=0$, the cosines at indices $p+q,p-q$, each doubled, have sum $-2$. Compare with the pair $-1,-1$ at order three, using the same doubling automorphism at the odd order $\operatorname{lcm}(n,3)$. Both angles must be $\pm2\pi/3$ modulo $2\pi$. Adding or subtracting them shows $2p=0$ or $2q=0$ modulo $n$, a contradiction. Thus any four zeros among five determine the fifth.

If the two indices agree up to sign, there are at most two horizontal frequencies. The row with one omission has two consecutive known zeros. If exactly one index is zero, the two nonzero horizontal frequencies have unique vertical frequency zero. They disappear with the complete row. The other row is then constant across columns and one sample suffices. This proves the ten-step upper bound.

The rank lower bound is nine. On an odd torus with $n\ge11$ a closed nine-step walk is impossible since its lift would close in the square lattice, where every cycle is even. For $n=7,9$ it must wind once in one coordinate, leaving at most two steps transverse to it. Hence the tour lies in at most two parallel rows. Each row contributes rank at most four on the eight-dimensional space. Erasing one sample from the less visited row, or any sample if there is only one row, leaves rank at most seven. This proves the ten-step minimum.

For $n=5$ a nine-step tour exists. In order it is
$$
 (0,0),(1,0),(2,0),(3,0),(3,1),(3,2),(4,2),(0,2),(0,1).
$$
A finite certificate for (1) is included. For each of the six energy classes, form one column per plane wave and a row per remaining visit after deleting any one position. Replace $\zeta$ by 3 modulo 11, which has order five. The row entries are $3^{px+qy}\bmod11$. Gaussian elimination gives full column rank in all 54 cases. A nonzero minor remains nonzero over the complex cyclotomic field because reduction is a ring homomorphism.

For $n=3$ the largest eigenspaces have dimension four. A four-step closed tour with four distinct sites is a plaquette: a lifted length-four walk cannot have displacement a nonzero multiple of three in each nonzero component, by length and parity. On the space of fields $f(x)+g(y)$ with both functions of zero mean, the four plaquette evaluations satisfy an alternating-sum relation. A repeated site would lower rank as well. Five steps suffice on
$(0,0),(1,0),(2,0),(2,1),(0,1)$.
With one omission the minimum is six. A five-step route uses at most two rows after a possible exchange of coordinates. On the four-dimensional space with both indices nonzero a row contributes at most two dimensions, so both rows would need at least three visits. The full two-row ladder works. In both constructions the surviving sites include one full row and at least two sites of the other. On the two-nonzero-index space two sites per row determine each row. For $f(x)+g(y)$ the complete row forces $f=0$, and the second gives the remaining zero of $g$, which is then identically zero by its mean. This finishes Theorem 1.

## Ten ticks per tour is not ten ticks to detection

Theorem 1 counts the steps of one tour. The tour then has to be repeated, and the number of repetitions can be huge. The following bound was added in revision.

Let $n\ge7$ be odd and put the ten-tick tour on columns $-2,\dots,2$ of rows zero and one. With $\theta=2\pi/n$ take
$$
 f(x,y)=\frac{\sqrt2}{n}\left[\sin(\theta x)\sin(2\theta y)-\sin(2\theta x)\sin(\theta y)\right].
$$
Sine waves of different frequency are orthogonal on the cycle, so $f$ has unit norm. Both products have energy $2(\cos\theta+\cos2\theta)$, so $f$ is an eigenvector of $H$. It vanishes on row zero and at $(0,1),(\pm1,1)$. That accounts for eight of the ten visits. At the other two, $(\pm2,1)$, the double-angle formula gives
$$
 p=|f(\pm2,1)|^2=\frac8{n^2}\left[\sin\theta\,\sin2\theta\,(\cos\theta-\cos2\theta)\right]^2 ,
$$
which is of order $n^{-10}$.

Failed tests change the state, so we need a bound that survives them. Work in the frame that rotates with the free evolution. Let $Q_i$ be the projector onto the site tested at tick $i$, moved to that frame, with $Q_i=0$ for an omitted test. Put $w_0=f$, $w_i=(I-Q_i)w_{i-1}$ and $d_i=w_{i-1}-w_i=Q_id_i$. The probability of a click by tick $k$ is $P=1-\|w_k\|^2=\sum_{i\le k}\|d_i\|^2$. Since $\|f-w_k\|^2\ge0$,
$$
 P\le2\operatorname{Re}\langle f,f-w_k\rangle
  =2\operatorname{Re}\sum_{i\le k}\langle Q_if,d_i\rangle
  \le2\Big(P\sum_{i\le k}\|Q_if\|^2\Big)^{1/2},
$$
so $P\le4\sum_{i\le k}\|Q_if\|^2$. This is a form of Gao's quantum union bound [6, Theorem 1]. Here $\|Q_if\|^2$ is the click probability $f$ would have at that tick if no earlier test had been made.

Skip the test at one of the two sites $(\pm2,1)$ on every pass. Survival after $m$ passes is then at least $1-4pm$. Summing over blocks of ten ticks gives a mean detection time from $f$ of at least $10(1/(8p)-1)$. With no omissions replace $p$ by $2p$. For a fixed omission schedule the survival probability is a positive quadratic form in the initial state, so its average over all $n^2$ starting sites is at least $1/n^2$ times its value at $f$. The mean detection time from a uniformly random site is therefore at least $1/n^2$ times these bounds.

At $n=101$ we have $p\approx1.57\times10^{-12}$. The mean time from $f$ exceeds 790 billion ticks with the omission. From a uniformly random site it exceeds 78 million ticks with the omission and 39 million without. At $n=99$ the last two bounds are 66 and 33 million. These bounds hold at every sampling time, resonant or not. They need no special preparation in the random-site case.

A different short tour does not remove the effect. Translate one of its visits to the origin. A tour of fixed length $\ell<n$ stays within bounded coordinates, where $|f(x,y)|\le\sqrt2\,(2\pi)^4|xy(x^2-y^2)|/n^5$. So for tours of any fixed length the worst mean waiting time grows at least like $n^{10}$ and the mean over starting sites at least like $n^8$, with constants that depend on $\ell$. Tours whose length grows with $n$ are not covered by this estimate.

## Timing failure and independent checks

The sampling condition is substantive. On an even torus take the two-row tour, skip the origin every period, and use $\tau=\pi/2$. Energies $0,4,-4$ have identical unit phase. Their combined dimension is $2n$, whereas only $2n-1$ evaluations remain. A state in this combined space can therefore stay dark. This failure uses a measurement interval outside the theorem.

The checker groups plane waves by exact reduction of the energy polynomial modulo the cyclotomic polynomial. It then tests full rank by nonzero finite-field minors for sides 3 through 16 at zero and one omission and for 4, 6 and 8 at two omissions. In all, 739 omission masks gave 10,328 verified restrictions. This enumeration checks static rank independently of the row arguments. The proof by products of amplitudes is what allows changing omissions.

A separate real-space propagation on side six starts from a superposition of the three resonant energies constructed to vanish on both monitored rows except at the origin. After 240 tours with that test omitted, the numerical survival probability is 1 at $\tau=\pi/2$ and $9.60\times10^{-11}$ at $\tau=1$. With the omission advancing one position per tour, survival at $\tau=1$ is $4.72\times10^{-8}$. These are illustrative paths. The theorem gives no uniform rapid-detection promise near a resonance, and a short optimal period can still have a long waiting time, as computed above. It assumes exact timing, ideal projection, coherent hopping and a periodic square lattice.

## References

1. F. Thiel et al., [Dark states of quantum search cause imperfect detection](https://arxiv.org/abs/1906.08112), especially §II on stroboscopic monitoring and the dark-state criterion.
2. M. A. Molla and S. Goswami, [Moving Detector Quantum Walk with Random Relocation](https://arxiv.org/abs/2604.03593). Their detector is relocated in a different, discrete-time model.
3. G. Notarstefano and G. Parlangeli, [Controllability and observability of grid graphs via reduction and symmetries](https://arxiv.org/abs/1203.0129).
4. T. Li, Y. Li, Z. Liu and X. Hu, [Minimal Controllability of Sphere and Torus Grid Graphs](https://doi.org/10.1109/TAC.2026.3698015), 2026. The published abstract reports exact static node counts and a control set. Our comparison is limited to that abstract.
5. R. Lin, [Quantum first-detection cadence](https://github.com/GoGoKo699/Quantum-First-Detection-Cadence/blob/eb6571c7d9d23aceec3bbcd0931f648e38697a76/science/footprint.md), public repository, 3 December 2026, section on the exact isotropic threshold.
6. J. Gao, [Quantum union bounds for sequential projective measurements](https://arxiv.org/abs/1410.5688), Theorem 1.
