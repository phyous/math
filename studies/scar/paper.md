## Abstract

The spin-one XY chain in the ScarFinder study has an exact periodic product-state orbit. For a finite even ring, we analyze a local version of its search algorithm that retains independent site variables, uses exact unitary evolution and projects to the closest product state of the target mean energy. Near the balanced orbit each sufficiently short step contracts transverse errors. We prove a heat equation approximation for the derivative of the search with operator-norm error $O(\tau)$ uniform in ring length, phase and **all** iteration counts. The worst infinitesimal error takes $(2\log 2+O(\tau))/(4\tau^2\sin^2(\pi/N))$ iterations to halve. Long spatial twists therefore cost quadratically more iterations as the ring grows. The result has a narrow scope. The rate concerns infinitesimal errors about a known orbit, evolution steps no longer than 1/80 in units of the inverse coupling, and an idealized search in which every site is free. The published convergence test of ScarFinder on this chain repeats a two-site cell, which cannot contain the slow twist, and uses much longer steps.

## The algorithmic question

A quantum many-body scar is a special state, or a family of states, which avoids typical thermal behavior. Ren et al. [1] propose searching for such trajectories by alternating evolution with projection onto a simple class of states. Their spin-one XY example has a known exact target. They give convergence evidence, discuss failures away from the target and motivate a local improvement heuristic in §II. Their contraction statement, Eq. (3), says that evolution followed by projection reduces the weight of the thermalizing part. They write that they have no proof of it and do not expect it for an arbitrary Hamiltonian. We prove a local version for one Hamiltonian and an idealized projection.

Their runs on this chain do not test our rate. Fig. 2 uses an infinite chain with a two-site repeating cell. The projection intervals are $0.2$ in Figs. 2(a) and 3, $0.2$ to $0.5$ in Fig. 2(b), $0.5$ in Fig. 9 and $2.0$ in Appendix B, all well above the $1/80$ allowed here. Figs. 3 and 9 start from random states and do not state the cell. The six-site ring of their Appendix B is cut into two halves and keeps the states of the halves whole. We ask what a search allowing independent errors on **every** site would do near the same orbit.

Use $N\ge4$ even, indices modulo $N$, $\hbar=1$, and ordinary spin-one matrices with $S^z$ eigenvectors $|-\rangle,|0\rangle,|+\rangle$ of eigenvalues $-1,0,1$. Set $P^0=|0\rangle\langle0|$. As in [1, Eqs. (7)–(8)] at field one, take
$$
 H=\sum_j \left(S^x_j S^x_{j+1}+S^y_j S^y_{j+1}
                 +P^0_j S^x_{j+1}\right)-M,\qquad M=\sum_j S^z_j.
$$
The field and XY coupling are fixed here. Write $R(t)=e^{itM}$, $s_j=(-1)^j$ and
$$
 \phi_j=(|-\rangle+s_j|+\rangle)/\sqrt2,\qquad
 \chi_j=(|-\rangle-s_j|+\rangle)/\sqrt2,\qquad
 \Phi=\bigotimes_j\phi_j .
$$
On the orbit $\Phi(t)=R(t)\Phi$, neighboring amplitudes for XY creation of $|00\rangle$ cancel. The perturbation vanishes because there are no zeros. Thus $e^{-iH\tau}\Phi(t)=\Phi(t+\tau)$ and the energy expectation is zero.

Use normalized states modulo overall phase, with Fubini–Study distance $\arccos|\langle u,v\rangle|$. In each iteration evolve exactly by $\tau$ and take the nearest product ray with mean energy zero. We only use this map in a neighborhood of the orbit, where the minimizer is unique. This is a local choice of projection and exact energy control. It differs from the approximate energy correction and numerical tensor truncations of [1].

Gotta, Moudgalya and Mazza [2] already relate long-lived excitations near special momenta to small energy variance. Halder [3] studies perturbations of the Hamiltonian. Paviglianiti and Silva [4] consider physical measurements and revivals in a different spin model. We analyze the number of iterations of an optimization method with a nonlinear projection. This time scale is not a relaxation time of the unmeasured chain.

## Result

In the frame $R(t)$ let $X_j,Z_j$ denote product vectors obtained from $\Phi$ by replacing site $j$ by $\chi_j,|0\rangle$, respectively. Write a transverse tangent vector as
$$
 v=\sum_j(x_j X_j+z_j Z_j),\qquad \sum_j x_j=0 .
$$
Let $\mathcal B_n(t,\tau)$ denote the derivative of $n$ iterations in transverse directions from phase $t$, returning to the moving frame at the end. Set
$$
 (\Delta_N x)_j=2x_j-x_{j-1}-x_{j+1},\qquad
 G=\operatorname{diag}(\Delta_N,\tfrac52 I).
$$
All operator norms use the ordinary Euclidean norm of these coefficients.

**Theorem.** Every step with $0<\tau\le1/80$ strictly contracts transverse vectors. For fixed $N,\tau$ in this range the exact orbit is locally attracting in distance within the zero-mean-energy product manifold. Moreover an absolute constant $C$ satisfies
$$
 \sup_{N\text{ even},\ N\ge4}\sup_{t\in\mathbb R,\ n\ge0}
 \left\|\mathcal B_n(t,\tau)-e^{-n\tau^2G/2}\right\|\le C\tau.     \tag{1}
$$
The supremum over iteration counts here is over integers. For the first $n$ with $\|\mathcal B_n(t,\tau)\|\le1/2$ this gives
$$
 n_{1/2}(t,\tau,N)=\frac{2\log 2+O(\tau)}{4\tau^2\sin^2(\pi/N)}.  \tag{2}
$$
The error in the numerator is uniform. In a joint limit $N\to\infty$, $\tau\to0$, the leading coefficient of $N^2/\tau^2$ is $\log 2/(2\pi^2)$. The derivative describes infinitesimal errors. We give no uniform radius of nonlinear convergence as $N$ grows.

A two-site cell shows none of this. On fields that repeat every two sites, the only $x$ with zero mean alternates in sign, and $\Delta_N$ acts on it as $4$. The slowest rate then comes from the $z$ part, where $G=5/2$. By (1) the halving count at small steps is about $4\log2/(5\tau^2)$ for every ring length.

### Tangent space and the exact step

The unrestricted product manifold has complex tangent spanned by the orthonormal $X_j,Z_j$ in the moving frame, using the horizontal space perpendicular to the ray. Since $H\Phi(t)=-M\Phi(t)$, the real energy differential on this tangent is $2\Re\sum x_j$. It has full rank one. The remaining uniform imaginary $x$ direction is exactly tangent to the phase orbit. Taking the orthogonal complement to this direction inside the energy level gives the stated complex subspace $T$. These are ordinary smooth submanifolds near the orbit and the tubular neighborhood theorem gives local nearest-point projection. Its derivative on the submanifold is orthogonal tangent projection.

Write
$$
 U(b,a)=R(b)^*e^{-iH(b-a)}R(a),\qquad K(t)=R(t)^*(H+M)R(t).
$$
Then $i\partial_b U(b,a)=K(b)U(b,a)$. If $P$ denotes the orthogonal projection onto $T$, the derivative of one step restricted to $T$ is $B(t)=P U(t+\tau,t)|_T$. To see this, the uniform vector $\sum X_j$ and the vacuum $\Phi$ are annihilated by every $K(t)$, as follows also from the calculation below. Hence a transverse input acquires no uniform or phase component. Projecting first to all products and then applying any smooth retraction onto the target energy level that fixes that level gives the same derivative.

### Local leakage calculation

On vectors with a single replacement $X_j$, the two neighboring XY terms produce adjacent zeros. The bond starting at $j$ sees coefficient $s_j(x_{j+1}-x_j)$. On $Z_j$ the XY terms move the zero to either neighbor, leaving $\chi_j$ at site $j$ because $\phi_{j\pm1}=\chi_j$. The extra term creates two zeros with amplitude
$$
 \alpha_{j+1}(t)=\frac{e^{-it}+s_{j+1}e^{it}}{2}.
$$
All outputs have two neighboring replacements. In particular $P K(t)P=0$, and orthogonality gives
$$
 \|K(t)v\|^2=\sum_j|s_j(x_{j+1}-x_j)+\alpha_{j+1}(t)z_j|^2+2\sum_j|z_j|^2.
 \tag{3}
$$
Introduce
$$
 E(v)=\sum_j(|x_{j+1}-x_j|^2+|z_j|^2),\qquad |v|_E=\sqrt{E(v)} .
$$
We have $E(v)/2\le\|K(t)v\|^2\le4E(v)$. The lower estimate follows by bounding the difference term by twice the displayed square plus twice $|z_j|^2$. Both bounds persist with the operator averaged over any time interval, since (3) then holds with the averaged amplitudes, still of modulus at most one.

Although $H$ is extensive, there is a uniform estimate
$$
 \|K(u)K(t)v\|\le15\|K(t)v\|.                       \tag{4}
$$
Group the first output into orthogonal vectors $w_j$ on bonds $j,j+1$, both sites replaced. Every bond term of $K(u)$ kills two untouched background sites. Thus only three bond terms act on $w_j$. Each has norm at most $\sqrt2+1$ by the two-site spin-one matrix. The result is supported in $[j-1,j+2]$ and has no vacuum component by self-adjointness and $K(u)\Phi=0$. In the orthonormal site basis $\phi,\chi,0$, a nonempty output string can occur for at most four choices of $j$, since any one of its replaced sites must lie in that interval. Cauchy–Schwarz gives the bound $2\cdot3(\sqrt2+1)<15$.

Using Duhamel's formula twice, the difference between $U(t+\tau,t)v$ and $v-i\int_t^{t+\tau}K(s)v\,ds$ is bounded by $15\tau^2 |v|_E$ by (4) and unitarity of the remaining propagator. The integral lies outside the product tangent and has norm at least $\tau |v|_E/\sqrt2$. Since $1/\sqrt2-15/80>1/2$, orthogonality yields
$$
 \|B(t)v\|^2\le\|v\|^2-\tfrac14\tau^2 E(v).        \tag{5}
$$
Here $E(v)\ge\min(1,4\sin^2(\pi/N))\|v\|^2$ on $T$. For fixed $N,\tau$ compactness of the phase orbit and continuity of the derivative now give a neighborhood where distance to the orbit decreases by a uniform factor less than one at every step. In normal coordinates this follows by integrating the transverse derivative along a short radial segment from the orbit. Thus the nonlinear iteration is locally attracting.

## Why the heat equation is uniform in chain length and time

A fixed-size small-step expansion would leave open what happens during the many steps needed to damp a long wave. We retain the energy factors on both sides of every error.

Define $L(t)$ on $T$ by $\langle u,L(t)v\rangle=\langle K(t)u,K(t)v\rangle$. Equation (3) shows that its constant Fourier coefficient is $G$, since $\alpha$ has mean zero and $|\alpha|^2$ has mean $1/2$. The remaining frequencies are $\pm1,\pm2$. Every coefficient $L_m$ satisfies $|\langle u,L_m v\rangle|\le4|u|_E |v|_E$.

We claim
$$
 B(t)=I-\tfrac12\tau^2 L(t)+R_t,\qquad
 |\langle u,R_t v\rangle|\le C_1\tau^3 |u|_E |v|_E .   \tag{6}
$$
Indeed the exact compressed matrix element of $I-B(t)$ is
$$
 \int_t^{t+\tau}\int_t^r
 \langle K(r)u,U(r,s)K(s)v\rangle\,ds\,dr .
$$
This follows by expanding first from the output and then from the input, with the single integral zero. Replacing the middle propagator by the identity costs $O((r-s)|u|_E |v|_E)$ in the integrand by (4). Replacing both remaining $K$'s by $K(t)$ costs $O(\tau|u|_E |v|_E)$ by the explicit amplitudes. This proves (6). The integral also gives $\|(I-B(t))v\|\le4\tau^2 |v|_E$, since $|u|_E\le2\|u\|$.

Let $A=I-\tau^2G/2$. Since the eigenvalues of $G$ lie between zero and four and $G$ dominates the form $E$, $A$ obeys (5) as well and $\|(I-A)u\|\le C_2\tau^2 |u|_E$. To compare the two products, start with unit vectors $v,u$, let $v_0=v$, $v_{j+1}=B(t+j\tau)v_j$, and put $u_j=A^{n-1-j}u$ for $0\le j<n$. Telescoping gives
$$
 \langle u,(\mathcal B_n-A^n)v\rangle
 =\sum_{j=0}^{n-1}\langle u_j,(B(t+j\tau)-A)v_j\rangle.
$$
Summing (5) bounds each of $\sum |v_j|_E^2,\sum |u_j|_E^2$ by $4/\tau^2$. Consequently the total contribution of the remainders in (6) is $O(\tau)$ by Cauchy–Schwarz.

For a nonzero frequency set $c_j=\langle u_j,L_m v_j\rangle$. Its variation satisfies
$$
 |c_{j+1}-c_j|
 \le C_3\tau^2 |u_{j+1}|_E |v_j|_E.
$$
Indeed $u_j=A u_{j+1}$ and $v_{j+1}=B(t+j\tau)v_j$. Subtract using the intermediate pairing $\langle u_{j+1},L_m v_j\rangle$ and the preceding step bounds with $|\cdot|_E\le2\|\cdot\|$. The total variation is therefore bounded independently of $n,N,\tau$, as are the endpoint values. The partial sums of $e^{im(t+j\tau)}$ are bounded by $2/|1-e^{im\tau}|=O(1/\tau)$. Summation by parts gives $O(\tau)$ after multiplying by $\tau^2/2$. This proves a uniform $O(\tau)$ bound on the difference from $A^n$.

Finally $(1-x)^n=e^{-nx}+O(x)$ uniformly for $0\le x\le1/2$ and $n\ge0$, by the logarithm expansion and boundedness of $nx e^{-nx}$. Taking $x$ equal to $\tau^2/2$ times each eigenvalue proves (1). The smallest eigenvalue on $T$ is $4\sin^2(\pi/N)\le2$. The first step below half therefore occurs when $n\tau^2\,4\sin^2(\pi/N)/2=\log2+O(\tau)$, with rounding absorbed by the error. This is (2).

## Checks and scope

We formed the full spin matrices of dimensions 81 and 729. We compared the leakage matrix with (3) at four phases and estimated the unconstrained product-projection derivative by six alternating single-site sweeps on a perturbation of size $10^{-5}$. The difference was below $4.4\times10^{-7}$ in both examples. We applied the full laboratory-frame matrix exponential numerically to inputs split into magnetization sectors, retaining the couplings between sectors. This gave the compressed steps without a short-time expansion. Starting at phase zero, the following are the iteration counts for the transverse operator norm to cross one half.

| Sites | Step | Observed count | Leading formula | Largest operator error through twice the predicted count |
|---:|---:|---:|---:|---:|
| 4 | 0.1000 | 71 | 69.31 | 0.10687 |
| 4 | 0.0125 | 4439 | 4436.14 | 0.01716 |
| 6 | 0.1000 | 140 | 138.63 | 0.10331 |
| 6 | 0.0125 | 8874 | 8872.28 | 0.01708 |

The larger step is outside the sufficient range of (5). These checks probe the linearized dynamics. Lean checks bond cancellation, the amplitude and coercivity algebra, finite summation by parts and a scalar contraction identity. The operator estimates are written arguments.

The slow mode needs independent spatial degrees of freedom. Restricting the search to a two-site repeating cell excludes this long-wavelength error, so the published runs with that cell neither show it nor contradict it. The theorem gives no guarantee about global convergence, large time steps, a fixed-bond tensor implementation, or the lifespan of an unprojected physical revival.

## References

1. J. Ren, A. Hallam, L. Ying and Z. Papić, [ScarFinder](https://arxiv.org/abs/2504.12383), §§II–III, Eqs. (7)–(12), Algorithm 1 and Appendix B. [Published version](https://doi.org/10.1103/8g8w-nkwx).
2. L. Gotta, S. Moudgalya and L. Mazza, [Asymptotic Quantum Many-Body Scars](https://arxiv.org/abs/2303.05407).
3. H. Halder, [Thermalization of exact quantum many-body scars in spin-1 XY chain under perturbation](https://arxiv.org/abs/2511.17476).
4. A. Paviglianiti and A. Silva, [Enhancing Revivals Via Projective Measurements in a Quantum Scarred System](https://arxiv.org/abs/2503.22618).
