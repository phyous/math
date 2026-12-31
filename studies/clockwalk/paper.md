## Abstract

A quantum walker on a path can have an exactly uniform final site distribution if its observation time is chosen at random. What if every programmed time comes with an independent Gaussian timing error of known size? We find a sharp limiting standard deviation for exact uniformity, between 0.484846237 and 0.484846238 in inverse hopping units. Above it no sufficiently long path permits exact uniformity from every initial site. Below it every sufficiently long path in a class including one less than a prime or a power of two permits exact uniformity. The limit concerns exactly equal odds. Past it the odds can still be nearly equal, within $1/n$ in total variation on $n$ sites. An earlier public manuscript (Quantum4242, 27 November 2026) compensates a known timing error of standard deviation up to $1/(25\sqrt n)$, a tolerance that shrinks to zero with length. To our knowledge the constant limit and the impossibility above it are new. The threshold comes from a compact integral operator. Necessity uses the positive semidefinite matrix of the programmed phases. Sufficiency uses randomly selected modes, a construction of weak sign correlations with prescribed continuous profile, and a transfer from phase distributions to actual times.

## What the clock controls

Let $A$ be the adjacency matrix of $P_n$ with unit hopping and write $q=n+1$. Draw a programmed time $t>0$ by a law of our choice. Add an independent error $Z\sim N(0,\sigma^2)$. Read the site at time $|t+Z|$ and discard the time. The absolute value gives exactly the same site probabilities as the signed time, since $A$ is real. This convention matters. Clipping a negative time to zero would give a different model. We require
$$
 \mathbb E\left|(e^{i(t+Z)A})_{vu}\right|^2=1/n
 \qquad\text{for all sites }u,v . \tag{1}
$$
One programmed law must work for every initial site. It may depend on the length and the known noise level. The units set the off-diagonal coupling to one. For hopping rate $J>0$ in angular-frequency units, multiply a physical timing standard deviation by $J$ before applying the result.

For $x(s)=2\cos(\pi s)$ write
$$
 W_\sigma(s,t)=\exp\left(\tfrac12\sigma^2[x(s)-x(t)]^2\right)
$$
and let $\Lambda(\sigma)$ be the largest eigenvalue of the integral operator with that kernel on $L^2([0,1],ds)$. Let $\mathcal P(q)$ consist of the distinct odd primes dividing $q$.

**Theorem.** There is a unique $\sigma_*>0$ with $\Lambda(\sigma_*)=2$. It satisfies
$$
 0.484846237<\sigma_*<0.484846238 .
$$

1. For each fixed $\sigma>\sigma_*$, every sufficiently large $q$ fails (1), whatever the time law.
2. Along any sequence $q\to\infty$ with $\sum_{p\in\mathcal P(q)}1/p\to0$, each fixed $0\le\sigma<\sigma_*$ admits (1) for all sufficiently large members. A finite distribution of strictly positive programmed times suffices. A smooth compactly supported programmed density also works.

Thus the supremum tolerable noise converges to $\sigma_*$ on these sequences. For the upper statement the same obstruction works for any larger noise by monotonicity. The class includes powers of two and any bounded number of growing odd prime factors with arbitrary exponents. It excludes, for example, powers of three. We make no claim at equality, about efficient waiting times, or about a uniform lower bound on the chain length from which the asymptotic statement applies. A separate finite criterion below gives explicit guarantees.

**Exactly equal and nearly equal.** Failure of (1) above $\sigma_*$ does not mean that the odds become visibly uneven. Spread the programmed times over a long enough interval. Every average of $\cos((\theta_j-\theta_k)t)$ with $j\ne k$ then tends to zero, where the $\theta_j$ are the eigenvalues of $A$, and the timing error only shrinks it further. The matrix of mean site probabilities tends to
$$
 D=\frac{2\mathbf J+I+R}{2q},
$$
where $\mathbf J$ is all ones and $R$ reverses the path. This is Godsil's average mixing matrix of the path [(Lemma 4.3)](https://arxiv.org/abs/1103.2578), rederived below. From any initial site the walker is then found at most sites with probability $1/q$. It is found at the initial site and at its mirror image with probability $3/(2q)$ each, or $2/q$ if they coincide. In this limit the total variation distance from the uniform law is at most $(n-1)/(n(n+1))$, so a long enough finite spread stays below $1/n$. This holds at every noise level. On a long chain the threshold therefore separates exact from inexact uniformity, and an experiment with ordinary counting errors would see no transition there. We added this paragraph in revision.

### Prior work

[Baptista, Coutinho and Marques, §§4 and 7](https://arxiv.org/abs/2308.16378) study random observation laws including a Gaussian choice on three sites. [Kang](https://arxiv.org/abs/2609.14463) gives the coherence criterion and arithmetic obstructions. [Viren](https://arxiv.org/abs/2612.12347v2) gives finite certificates and poses a classification conjecture. [Patel](https://gist.github.com/Kapersky1337/3aba4c2ba1fc4db5b814948f3ef3e1a6) and [Newton](https://doi.org/10.5281/zenodo.25166576) develop related phase constructions. [Kuprel](https://github.com/Kuprel/oqm-60/blob/2602d5b91d18651999a5c4e627177b79b2536927/A60.tex) and [other public proofs](https://github.com/jpbruneton/open_quantum_problems/blob/d68c1bb267d008830a1a835ff752b54993f17d71/docs/reviews/2026-12-17-literature-update.md) report a full classification without jitter. The [Quantum4242 supplement](https://github.com/Quantum4242/path-uniform-mixing-classification/blob/c0e1f43f125be06b5c2e1a58767e40931906c808/publication/supplement.md) distinguishes its grid theorem from separate conditional timing-noise work. We claim no new noiseless classification.

Timing errors have been treated before as well. The [Quantum4242 manuscript of 27 November 2026, Corollary 5](https://github.com/Quantum4242/path-uniform-mixing-classification/releases/tag/v0.1.0), takes any independent timing error with a known law, finite mean and standard deviation at most $1/(25\sqrt N)$ on $N$ sites. Conditional on Theorem 4 of that manuscript, a finite law of planned times restores exact uniformity. This tolerance tends to zero as the path grows, and there is no impossibility statement. The account godot-attendant studied [uniform mixing with an unknown readout delay](https://github.com/godot-attendant/quantum-path-readout/tree/7fde10a0bc04906f7cf3d293d10a891961ce54c3) (12 December 2026) and asked how many fixed clock offsets a single time law can serve exactly. On six or more sites the answer is at most two. The error there is an unknown constant. Ours is random with a known law, and the time law may be adapted to it. Neither result implies the other.

What we add is the limiting critical standard deviation of an independent Gaussian added to an optimally chosen programmed time. It is a constant that does not shrink with length. Exact uniformity fails above it on all sufficiently long paths and is possible below it on the stated families.

## The required correlations and the upper bound

Write $\theta_j=x(j/q)$ for $1\le j\le n$. Put $W_{jk}=W_\sigma(j/q,k/q)$. Kang's criterion, with the Gaussian characteristic function applied, reads
$$
 \mathbb E\cos((\theta_j-\theta_k)t)=
 \begin{cases}
 -W_{jk}/n & j\equiv k\pmod 2,\\
 0 & j\not\equiv k\pmod 2
 \end{cases}
 \qquad(j\ne k). \tag{2}
$$
Here the expectation is only over the programmed time. We recall both directions. The normalized eigenvectors have $v_j(a)=\sqrt{2/q}\sin(\pi ja/q)$. Write $E_j=v_jv_j^t$, and use $\circ$ for entrywise products. For the actual time the target same-parity correlation is $-1/n$ because the error multiplies the programmed moment by $1/W_{jk}$. This suffices. Indeed $D=\sum_j E_j\circ E_j=(2\mathbf J+I+R)/(2q)$ by squared sine expansion, where $\mathbf J$ is all ones and $R$ reverses the path. Summing $E_j\circ E_k$ over all ordered same-parity pairs gives $(I+R)/2$ since $\sum E_j=I$ and $\sum(-1)^{j+1}E_j=R$. The mean probability matrix is therefore $(1+1/n)D-(I+R)/(2n)=\mathbf J/n$.

For necessity put $c_r(a)=\cos(\pi ra/q)$. Then $v_j\circ v_k=(c_d-c_s)/q$ where $d=|j-k|$ and $s=\min(j+k,2q-j-k)$. For a distinct pair $0<d<s\le q$ and $d,s$ have like parity. Cosine orthogonality on $0,\ldots,q$ with endpoint weights one half gives
$$
 c_r^t(v_j\circ v_k)=1_{r=d}/m_d-1_{r=s}/m_s,\qquad
 m_r=\begin{cases}1&r=q,\\2&0<r<q.\end{cases}
$$
Here $1\le r\le q$, and extending the sum to the endpoints adds zero. Subtract the sufficient moment expansion from any uniform one. Testing between $c_d$ and $c_s$ leaves only the terms with those labels. They are related by exchange and reflection, so they all carry the same gap cosine and the same required moment. Each surviving multiplier is strictly negative. This proves necessity, including for laws with atoms.

The full cosine correlation matrix is positive semidefinite, being the mean Gram matrix of unit vectors in the plane. Its two parity blocks must equal $((n+1)I-W)/n$ with $W$ restricted accordingly. The largest eigenvalue of each restricted $W$, divided by $n$, tends to $\Lambda(\sigma)/2$. Indeed divide $[0,1]$ into equal cells, one per index in that parity, and use the sampled values on the cell rectangles. The step kernels converge uniformly by continuity, their operators converge in norm, and each block size divided by $n$ tends to $1/2$. This proves impossibility above the threshold.

The operator is compact and symmetric with a strictly positive continuous kernel. A largest-eigenvalue eigenfunction can be taken strictly positive by maximizing the Rayleigh quotient first with absolute values and then applying the operator. Testing the same function at a larger $\sigma$ gives strict increase. Continuity follows from uniform convergence, $\Lambda(0)=1$, and the quotient for the constant function grows without bound by integrating on separated subintervals. This proves existence and uniqueness of the crossing.

## An exact sign construction

Below the threshold the two required covariance blocks have a spectral gap above zero. Positive semidefiniteness alone does not in general yield random signs with those correlations. We give the extra argument for these matrices.

**Sign lemma.** Fix a continuous symmetric kernel $W$ on $[0,1]^2$ with largest operator eigenvalue less than 2. For every sufficiently large $n$ there exist random signs $Y_j$ of mean zero, $1\le j\le n$, whose cross-parity correlations vanish and whose same-parity correlations for distinct indices equal
$$
 -\frac{W(j/q,k/q)+e_{jk}}{n}
$$
for any prescribed symmetric perturbations with $\sup|e_{jk}|\to0$.

Work separately in the two parity groups. Choose $0<\eta<1$ small enough that the largest eigenvalue of $W/(1-\eta)$ is less than 2. Partition $[0,1]$ into $b$ equal intervals, with fixed $b$ large enough that replacing $W$ by its midpoint step kernel $V$ changes its entries by less than $\eta/4$ and preserves this strict spectral inequality after rescaling. In a parity group write $k_a$ for the number in interval $a$, so $k_a/n\to1/(2b)$.

Choose a centered random vector $X$ of length $b$ with covariance
$$
 H_{ac}=\delta_{ac}-\frac{\sqrt{k_a k_c}V_{ac}}{n(1-\eta)}.
$$
For large $n$ this matrix is uniformly positive definite by the step-kernel inequality, since it tends to $I-V/(2b(1-\eta))$ in matrix notation. We may take the positive square root times independent fair signs. Thus $X$ is uniformly bounded with $b$ fixed.

Round each $\sqrt{k_a}X_a$ to one of the two adjacent integers of parity $k_a$, using conditional probabilities preserving its mean. For large $n$ the values are in $[-k_a,k_a]$. Round independently given $X$ and call the results $S_a$. In interval $a$ take a uniform list of $k_a$ signs with sum $S_a$, independently given these sums. Between intervals the correlation is exactly $-V_{ac}/[n(1-\eta)]$. Within an interval it is
$$
 \frac{\mathbb E S_a^2-k_a}{k_a(k_a-1)}
 =-\frac{V_{aa}}{n(1-\eta)}+O_b(n^{-2})
$$
because each rounding adds at most one to the second moment.

Give this law weight $1-\eta$. The residual correlations required of the law with weight $\eta$ are now smaller than $1/n$ in magnitude, uniformly for large $n$. Any such array is attainable. Match the indices uniformly at random leaving one out for odd group size. A specified edge has probability at least the reciprocal of the group size. Conditional on a matched edge, use two fair signs with correlation equal to its required residual divided by this probability. Use independent draws for different edges and for any singleton. Unmatched pairs have zero conditional correlation. This gives the claimed exact values and proves the lemma.

## From signs to phases

The eigenvalues occur in pairs $\theta_j,-\theta_j=\theta_{q-j}$ and possibly one zero. For each nonzero pair take a representative $j$ and form
$$
 z_j=(Y_j+Y_{q-j})/2+i(Y_j-Y_{q-j})/2,\qquad z_{q-j}=\overline{z_j}.
$$
Each has modulus one. If there is a zero mode, multiply all phases by its sign and set its phase to one. For any indices the real part of $z_j\overline{z_k}$ is $(Y_jY_k+Y_{q-j}Y_{q-k})/2$, interpreting the initial zero phase as its real sign before the common rotation. Consequently sign correlations invariant under simultaneous reflection are preserved.

Select one representative frequency $x_j$ from each pair $\pm x_j$ of nonzero eigenvalues. We work first on the compact group
$$
 \mathcal T=\overline{\{(e^{it x_j})_j:t\in\mathbb R\}}.
$$
A coordinate is written $z_j$. Opposite eigenvalues have conjugate phases. The zero eigenvalue, if present, has phase one. The cosine moments in (2) are the real parts of products of phases with conjugates.

A subset $S$ of representatives will have the following property. The frequencies in $S$, together with up to two arbitrary additional representatives, are linearly independent over the rationals. By the continuous form of Kronecker's approximation theorem, projection of $\mathcal T$ onto any such list is onto the full product of circles. Assign the phases in $S$ at will, then use translated Haar measure on the fiber over that assignment. One or two omitted phases have uniform joint law on the respective circles, even given the assignment. Indeed the kernel of projection onto $S$ maps onto those circles by surjectivity for the larger list. Thus all the required off-diagonal moments involving omitted modes vanish. This includes the second harmonic of a single omitted phase.

## Selecting independent modes

Write $q=LM$ with $L$ a power of two and $M$ odd. Assume all odd prime factors are at least 11, true eventually under the theorem's hypothesis. Put
$$
 C=\prod_{p\in\mathcal P(q)}\frac{p-4}{p},\quad
 T=\prod_{p\in\mathcal P(q)}\frac{p-5}{p-1},\quad
 B=\prod_{p\in\mathcal P(q)}\frac{(p-5)(p-7)}{(p-1)(p-3)} .
$$
Empty products equal one. Factor $M=\prod p^{e_p}$. Each coordinate of $b\bmod M$ in the Chinese remainder representation has the unique form
$$
 b_p=u_p+p^{e_p-1}v_p\pmod{p^{e_p}},
$$
where $u_p$ is the centered residue modulo $p^{e_p-1}$ and $v_p$ is taken modulo $p$. In particular taking a negative negates both digits. For each $p$, independently choose two distinct pairs $\{\pm v\}$ uniformly from the nonzero pairs modulo $p$. Call their union $A_p$, a set of four digits. Keep a residue $b$ when $v_p\notin A_p$ for every $p$. The kept set $K$ is closed under negation, contains zero, and has constant size $M'=CM$.

For a single residue its chance of being kept is at least $T$. For any two residues the joint probability is at least $B$. The worst case at each prime requires avoiding two different nonzero pairs when drawing two pairs from $(p-1)/2$. Counting the choices gives the stated factors. No independence between the two residues is needed.

**Mixed difference lemma.** Let $\xi$ be a primitive $M$th root. Suppose a rational array $F$ on $\mathbb Z/M$ satisfies $\sum_b F(b)\xi^b=0$. Fix all lower digits $u_p$. Choose two distinct high digits at each $p$. The alternating sum of $F$ on this box is zero.

Indeed the relation holds at every primitive $M$th root by conjugacy. The finite Fourier transform of $F$ vanishes at every unit frequency. Each remaining character is constant when we vary the high digit at some prime dividing its frequency. The alternating sum kills it in that coordinate.

**Consequence.** The only such array supported on $K$ and at most two extra individual residues is zero. The same holds if we allow up to two extra *sign pairs* and impose $F(0)=0$.

To see this, first isolate any extra point $x$ outside $K$. Use $x$ as one corner of a box. For each coordinate take the alternative high digit in $A_p$, different from that of $x$. There are at least three choices. Every other corner is outside $K$. An unwanted extra point with the same lower digits differs from $x$ in at least one high digit. Choose one such coordinate and forbid that value there. This keeps it out of the box. There are at most three unwanted points.

The only possible failure is three different prohibitions exhausting a single coordinate's three choices. This requires four distinct extra points. If any unwanted point differs in another coordinate we can place its prohibition there. Thus the only case left has all four points on a single coordinate line. They are two full sign pairs, so the fixed digits at the other primes are zero, and so is the common lower digit at the varying prime. This follows because the fixed residues are equal to their own negatives in groups of odd order. At that prime take zero as the alternative. The corner changing just this digit is the origin, where $F=0$. All other changed corners use an excluded digit at another prime and cannot be one of the four points. Again the mixed difference forces $F(x)=0$. With all extras eliminated, using any excluded alternative in each coordinate isolates each kept point. This proves the consequence. When $M=1$ the array consists of one entry, forced to vanish by the relation itself.

### From arrays to modes

Following the mode indexing in Patel’s prime-power and even-modulus notes cited above, for odd $q=M$ take the even-index eigenvalues $x_b=\xi^b+\xi^{-b}$, one per nonzero sign pair. Their negatives have odd indices. Keep the pairs in $K$. A rational relation after adding two further pairs gives a symmetric array as above with $F(0)=0$. Thus these representatives have the required independence property.

For even $q=LM$ choose primitive roots $\rho,\xi$ of orders $2L,M$. Up to sign, the nonzero eigenvalues are
$$
 x_{h,b}=\rho^h\xi^b+\rho^{-h}\xi^{-b},\qquad 0\le h\le L/2 .
$$
Use all $b$ at interior $h$ and one $b$ per nonzero sign pair at each endpoint. This follows by writing every $2q$th root as $\rho^h\xi^b$ and identifying inversion and multiplication by $-1$. The discarded cases $b=0$ at the endpoints give $\pm2$ outside the spectrum and the zero eigenvalue. The two indices of each pair have the parity of $h$. Zero has the parity of $L/2$.

Keep exactly the representatives with $b\in K$. The powers $1,\rho,\ldots,\rho^{L-1}$ are independent over $\mathbb Q(\xi)$ by the cyclotomic degree formula. Comparing their coefficients in a relation separates the values of $h$, since $\rho^{-h}=-\rho^{L-h}$ for $0<h\le L/2$. Each interior $h$ gives a relation on an array of individual residues, and the two endpoints give symmetric and antisymmetric arrays with $F(0)=0$. The consequence above proves independence even after two extra representatives are added.

## Attaining the threshold

Retain both eigenvalues of each kept pair. Always retain zero if present. Write $P_{jk}$ for the probability that indices $j,k$ are both retained. It is invariant under reflection and at least $B$. Under the hypothesis on prime factors, $B\to1$ by the product bound $1-\prod(1-a_i)\le\sum a_i$ for $0\le a_i\le1$.

For $\sigma<\sigma_*$ choose $\gamma>1$ so that $\gamma\Lambda(\sigma)<2$. Independently of the selection draw full signs with same-parity off-diagonal correlations
$$
 -\frac{\gamma W_{jk}}{nP_{jk}},
$$
and zero across parities. This is allowed by the sign lemma with $W=\gamma W_\sigma$, since division by $P_{jk}$ perturbs its entries by $o(1)$ uniformly. Convert the signs to phases. Use those assignments only on the retained pairs, and fill the omitted phases by the fiber law. If either index is omitted, the conditional moment is zero. If both are present, the target for the full signs is preserved. Multiplication by $P_{jk}$ therefore gives precisely the moments (2) amplified by $\gamma$.

**A finite guarantee.** At a given length set $h=\lceil(LM'-1)/2\rceil$ and suppose $h\ge1$. It suffices that
$$
 e^{8\sigma^2}< nB/h . \tag{3}
$$
Indeed at most $h$ retained indices have either parity. For odd $q$ each parity has $(M'-1)/2$ indices. For $L=2$ the endpoints contribute $M'-1$ each and zero adds one in one parity. For $4\mid L$ the two endpoints together with zero contribute $2M'-1$ even indices. Counting the interior slices gives $LM'/2-1$ even and $LM'/2$ odd indices. Within each retained parity match uniformly as in the sign lemma. Each same-parity pair has unconditional edge probability $r_{jk}\ge B/h$. Conditional on a match, use signs with correlation $-\gamma W_{jk}/(nr_{jk})$ for some common $\gamma>1$ close to one. The magnitude is less than one by (3). All other signs are fair and independent across separate edges and singletons. After averaging the original and reflected products the amplified moments are again exact. The retained-index event is identical for each pair and its reflection, which is all that the phase conversion requires. For $q=17\cdot19=323$, $M'=195$ and $B=5/16$, so (3) guarantees any $\sigma$ below $\sqrt{\log(322\cdot5/(97\cdot16))/8}$, about 0.0677. This finite guarantee is conservative.

### Actual observation laws

We have a distribution on the closure of the phase flow. Give it weight $1/\gamma$ and give the remaining weight to Haar measure on $\mathcal T$. Haar measure has zero moments for every nonzero eigenvalue difference because the corresponding character is nontrivial. Thus the law has full support and the required moments.

Let $F$ denote the continuous vector of off-diagonal cosine moments evaluated at one phase point. The target is in the relative interior of the convex hull of $F(\mathcal T)$. Otherwise a supporting affine functional nonnegative on the image, not identically zero there, would have expectation zero despite full support.

Positive times are dense in the phase group by recurrence. In the affine hull take a small cross-polytope around the target within the convex hull. Express its finitely many corners as finite convex combinations of phase images. Approximate those images by positive-time images. Small perturbations preserve strict enclosure of the target, so a convex combination of actual observations realizes it exactly. Replacing each observation by the average under a sufficiently narrow smooth probability bump centered there preserves enclosure once more. This gives the density claim and completes the proof.

## A rational certificate for the limiting number

Change variables to $x=2\cos(\pi s)$ with the probability measure induced by uniform $s$. Its even moments are $m_j=\binom{2j}{j}$ at power $2j$, and odd moments vanish. Put $a=\sigma^2/2$. Truncate $\exp(a(x-y)^2)$ at Taylor order $D=18$ to get an operator $H$. On even polynomials in the monomial basis $1,x^2,\ldots,x^{2D}$ its entries are
$$
 H_{ij}=\sum_{k=i}^{D}\frac{a^k}{k!}\binom{2k}{2i}m_{k-i+j}.
$$
All are positive. Use the positive polynomial $f=H^{16}1$. A uniform upper bound on the omitted kernel is
$$
 R=\frac{(16a)^{D+1}}{(D+1)!}\frac{1}{1-16a/(D+2)}.
$$
At $\sigma=484846237/10^9$, every coefficient of $Hf-2f$ is negative, and the constant coefficient stays negative after adding $R\int f$. At $484846238/10^9$ all coefficients of $Hf-2f$ are positive. The replay clears denominators and checks the inequalities using integers only. It repeats the test after normalizing the constant coefficient to $10^{58}$ and rounding all coefficients down. These latter integer polynomials are the witnesses in Lean. Thus the original operator applied to $f$ lies strictly below or above $2f$, respectively. Taking inner products with the positive leading eigenfunction proves the claimed bracket.

## Checks and limitations

We reduce the path eigenvalues directly in the cyclotomic basis and project out the selected ones by exact elimination. If a remaining column vanishes or two become proportional, the independence argument fails. This test passes at $q=323,646,1292$ and in additional prime-power and three-prime tests. With only one excluded sign pair per prime, the $323$ test gives 16 lost directions counted as zero or duplicate residual columns. This explains the two-pair precaution.

For $M=323$ the program enumerates all 1,008 choices of exclusions, checks the coverage minima, and tests the matching probabilities on both parities. It also expands the spectral readout at several input and output sites. Lean checks the sign-to-phase identity, the rounding correction, finite coverage counts and the integer comparisons used for the limiting threshold. The integral-operator limit, sign lemma and independence argument use written proofs.

The limit applies to exact uniformity under one source of timing noise in a specific Hamiltonian. Beyond it the odds can still be close to equal, as computed above. It gives no tolerance to disorder in the couplings, decoherence of the state, measurement errors or truncating the time law. The selection argument discards a vanishing fraction of modes in the asymptotic regime. For sequences with a fixed odd prime divisor it need not yield the same limit.
