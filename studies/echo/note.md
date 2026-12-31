> **Scope of this earlier working note.** This deliberately symmetric surface gives a conditioning benchmark for a known subspace. The claim that this exhausts the eigenspace is conditional on an Artin correspondence with matching conductor. See the [revised paper](paper/paper.tex) and the [review](review.md).

# A thousand identical readings and a way to separate them

**The experiment.** On one particular curved surface, 1,024 distinct standing waves all have the same frequency. Put 1,024 sensors at the sites listed in the data. Any one of the waves gives the same reading at every sensor. Even a mixture gives just one number, repeated 1,024 times.

Now take two signed amplitude readings near each site, equally far from the center on opposite sides. Subtract them and divide by two. Moving vertically or horizontally reveals 512 independent combinations. Moving diagonally reveals all 1,024. The direction has to be defined consistently across sites.

**What depends on the release?** The construction, blind spots and recovery for this explicit family use established mathematics. A separate argument uses the proposed one-quarter eigenvalue correspondence to rule out additional waves at precisely this frequency. If the correspondence holds, the diagonal test recovers the **entire** eigenspace. Without it, an unknown extra mode could fool the reconstruction. This distinction matters even if all the finite calculations are correct.

## A check on the design

The simulation records signed amplitude, including its sign or phase. Intensity alone would not give this linear measurement. The model is an arithmetic surface with curvature $-1$, defined below. The constants in its description are very large. This gives a benchmark for spectral algorithms, with no claim about a physical array.

| Readout | Independent combinations | Condition number |
|---|---:|---:|
| Original centers | 1 | Singular |
| Vertical half-differences | 512 | Singular |
| Horizontal half-differences | 512 | Singular |
| One reading on the diagonal | 1,024 | 4,190 |
| Diagonal half-differences | 1,024 | 1.01644 |
| Half-differences one degree away | 1,024 | 1.04431 |

The condition number measures how unevenly a measurement treats different combinations. The ideal value is one. The diagonal differences have a certified upper bound of 1.037, in the coefficient convention below. This number describes relative conditioning. Absolute errors also depend on signal strength.

One diagonal reading per site already gives full numerical rank in our example. With two readings we can suppress their common signal. Keeping both readings and fitting them together has comparable noise performance to fitting their difference. The difference produces a particularly simple square matrix. The two axes and the diagonal use the same measurement budget when comparing differences.

For one corruption test, we used unit coefficient vectors and independent Gaussian noise with standard deviation 1% of a single wave's center amplitude per raw reading. The root mean square coefficient error over 256 mixtures was 1.66%. At 10% noise it was 16.57%. These figures depend on the chosen noise law and accounting for both readings. A fixed error in placement, correlated noise, an unknown phase or a frequency offset would be different experiments.

## The surface and the wave

Use the upper half plane with line element $|dz|/\operatorname{Im} z$. The quotient $X_L=\Gamma_0(L)\backslash\mathbb H$ identifies points by matrices of determinant one with integer entries and lower left entry divisible by $L$, acting by fractional linear maps. A wave here is a square-integrable cuspidal eigenfunction of the positive Laplacian with eigenvalue $1/4$, weight zero and trivial character. We will specify levels $M$ and $N=MQ$.

Put $p=257$, $M=p^2=66049$, and $B=M(M+1)$. First construct an ordinary dihedral wave $f$ on $X_M$.

1. In the real quadratic field $K=\mathbb Q(\sqrt{257})$, the unit $16+\sqrt{257}$ has norm $-1$. Minkowski gives an ideal of norm at most eight in every class. The primes 3, 5 and 7 are inert and 2 splits. The two primes over 2 are inverse classes. The element $(15+\sqrt{257})/2$ has norm $-8$ and is not divisible by 2. Its ideal is the cube of one of them.
2. No element has absolute norm two. Multiply such an element by a power of the unit to put both embeddings in absolute value at most $\sqrt{2(16+\sqrt{257})}$. Their difference then has absolute value strictly less than $\sqrt{257}$ and must vanish. A rational integer cannot have absolute norm two. The class group has order three. The narrow group agrees since the unit has negative norm.
3. Take either nontrivial class character $\xi$. Classical Hecke induction gives an even cusp form of eigenvalue $1/4$, level $p$ and quadratic character $\chi_p$. See [Humphries and Khan, Appendix A.1](https://arxiv.org/abs/1904.05235). Twist by a quartic character $\chi$ modulo $p$ with square $\chi_p$. It is even since $p\equiv1\bmod8$. The new determinant is trivial. At $p$ both inducing local characters of the twisted principal series have conductor exponent one, giving exponent two. Indeed the original class character is unramified locally and descends through the local norm there since the residue degree is one. The two original characters at $p$ differ by $\chi_p$.
4. The resulting form has a real normalization

$$f(x+iy)=\sqrt y\sum_{m\ge 1}a_m K_0(2\pi m y)\cos(2\pi m x),\qquad
a_m=\chi(m)\sum_{\mathrm N\mathfrak a=m}\xi(\mathfrak a).$$

Here $K_0$ is the decaying modified Bessel function. We have $|a_m|\le d(m)\le m$. The first seven coefficients are $1,-1,0,0,0,0,0$. The split prime 2 gives $-1$ since its ideals are nonprincipal and $\chi(2)=1$.

## How to put the sensors in exactly the wrong places

Let $y_0=\sqrt{(M+1)/M}$ and $z_0=iy_0$. The wave at $z_0$ lies between 0.000915 and 0.000916. Define

$$J=\begin{pmatrix}0&-(M+1)\\ M&0\end{pmatrix},\qquad G_{j,\pm}=a_j^* I\pm J.$$

The starred numbers below are design parameters, distinct from the Fourier coefficients. In order, use

$$66057,\ 66069,\ 66099,\ 65979,\ 65949,\ 65931,\ 65919,\ 66189,\ 65901,\ 66201.$$

Each $q_j=(a_j^*)^2+B$ is prime. Their product is $Q$. Each matrix fixes $z_0$ and has determinant $q_j$. Choose one sign $\epsilon_j$ per prime. For a subset $D$ of the ten indices write $d=\prod_{j\in D}q_j$ and $G_D=\prod_{j\in D}G_{j,\epsilon_j}$. All factors commute. Use $G$ for the full product.

For each sign list choose $h$ modulo $Q$ satisfying

$$a_j^*+h\epsilon_j M\equiv0\pmod{q_j}.$$

Put $T_h(z)=z+h$ and

$$\sigma_\epsilon=\begin{pmatrix}1/Q&0\\0&1\end{pmatrix} T_h G.$$

In matrix products $T_h$ denotes the translation matrix. The first row of $T_h G_{j,\epsilon_j}$ is zero modulo $q_j$ by the determinant identity. Thus $\sigma_\epsilon$ is integral and belongs to $\Gamma_0(M)$. The same argument for a complementary subset gives

$$\begin{pmatrix}d&0\\0&1\end{pmatrix}\sigma_\epsilon
=\gamma_{\epsilon,D} G_D,\qquad \gamma_{\epsilon,D}\in\Gamma_0(M).$$

At level $N$, take the 1,024 waves $f_d(z)=f(dz)$ and the 1,024 sites $\sigma_\epsilon z_0=(z_0+h)/Q$. The wave functions are independent by their different first Fourier frequencies. All site–wave pairs give $f(z_0)$ by the identity above. It was checked over the integers for all 1,048,576 pairs.

**Are the sites really distinct?** The bottom rows of the $\sigma_\epsilon$ have invertible first coordinate modulo $Q$. For each prime the row is proportional to $(\epsilon_j M,a_j^*)$ modulo $q_j$, since the other factors are invertible and commute. Different signs therefore give distinct left cosets of $\Gamma_0(N)$ in $\Gamma_0(M)$. The stabilizer of $z_0$ in the latter group is trivial modulo sign. Every nontrivial translation moves it at least $2\operatorname{arsinh}(1/(2y_0))$, and a nonzero lower left entry has magnitude at least $M$, which moves it much farther by the height formula. The distinct sites on $X_N$ are at least this far apart. The displaced samples below stay inside disjoint neighborhoods.

## How to get all the information back

Define the disk coordinate $Z(w)=iy_0(1+w)/(1-w)$. Near site $\epsilon$ use the frame $\sigma_\epsilon Z(w)$. For $\rho=1/20$ take half the difference of readings at $w=\rho e^{i\varphi}$ and $-w$. Each is distance $2\operatorname{atanh}(\rho)$ from the center. Here zero degrees is vertical in the base frame. Write

$$K(\alpha)=\tfrac12\big[f(Z(\rho e^{i\alpha}))-f(Z(-\rho e^{i\alpha}))\big].$$

Reflection of $f$ gives $K(-\alpha)=K(\alpha)$, and adding $\pi$ reverses its sign. Each factor $G_{j,\epsilon_j}$ acts in the disk by a rotation of angle $-\epsilon_j\theta_j$, where

$$\cos\theta_j=\frac{(a_j^*)^2-B}{q_j},\qquad \sin\theta_j=\frac{2a_j^*\sqrt B}{q_j}.$$

By the exact matrix identities the response in row $\epsilon$, column $D$ is

$$A_{\epsilon,D}=K\left(\varphi-\sum_{j\in D}\epsilon_j\theta_j\right).$$

In the ideal case $\theta_j=\pi/2$ each column is the sign pattern $\prod_{j\in D}\epsilon_j$ times $K(\varphi-|D|\pi/2)$. These sign patterns are mutually orthogonal. At $\varphi=\pi/4$ all column multipliers have the same absolute value. This is the usual Walsh–Hadamard matrix up to sign and scale.

**How close is the actual system?** Write $\delta_j=\theta_j-\pi/2$. The sum $b$ of their absolute values is below 0.0143. Divide the response matrix by $\sqrt{1024}$. Expand $K$ at the four possible ideal angles. For each ordered list of $m$ indices, the corresponding term multiplies Walsh columns by another sign pattern, retains only columns containing those indices, and scales them by a derivative divided by $m!$ and the product of the associated errors. This permutes an orthonormal system before the scaling, so the operator norm of the entire degree-$m$ error is at most

$$b^m\max_{j=0,1,2,3}\frac{|K^{(m)}(\varphi-j\pi/2)|}{m!}.$$

There is no factor of 1,024 in this estimate. The interval check below gives the bounds at $\pi/4$ and hence at all four angles,

$$|K|>0.00039,\qquad |K'|<0.00045,\qquad |K''|<0.002.$$

On complex angle disks of radius $1/2$, the analytic continuation has absolute value below 0.016. Cauchy's estimate bounds the remaining relative error by giving the following bound for the **total** relative perturbation.

$$e\le\frac{0.00045 b+0.001 b^2+0.016(2b)^3/(1-2b)}{0.00039}<0.0181.$$

Using $b=0.0143$ in this expression gives condition number at most $(1+e)/(1-e)<1.037$. Direct singular values give 1.01644.

For either axis, opposite sign lists give identical or opposite rows by reflection, so rank is at most 512. The ideal nonzero half of the columns has normalized singular values $|K(0)|>0.00059$. The entire error has norm at most $0.016(2b)/(1-2b)<0.00048$. That proves rank exactly 512 for these differences.

**Bounds behind the numerical certificate.** For real angles at radius $1/20$, $2\pi y>5.6$. The disk map has first and second angular derivatives of magnitudes below 0.12 and 0.14. Use

$$K_0(t)=\int_0^\infty e^{-t\cosh v}\,dv.$$

For up to two argument derivatives the absolute integral is bounded by $e^{-t}\sqrt{\pi/(2(t-2))}$ for $t>2$, using $1+v^2/2\le\cosh v\le e^{v^2/2}$. By the chain rule, including $|a_m|\le m$, a common bound for each omitted term through two angular derivatives is $1000m^3e^{-5.6m}$. The sum from eight onward is below $2\times10^{-14}$. The first seven terms and their derivatives use real and complex ball arithmetic.

For the complex-angle estimate, analytically extend both the coordinate $Z$ and its reflection $\overline{Z(\overline{\alpha})}$ as functions of the angle, and form the half sum and the difference divided by $2i$ to extend $x$ and $y$. Each coordinate changes from its center by at most $d_0=2y_0 R/(1-R)$ with $R=\rho e^{1/2}$. Hence $u=2\pi(y_0-2d_0)>3.9$. The integral majorant with the growing complex cosine included gives

$$|K|\le \sqrt{y_0+d_0}\sqrt{\frac{\pi}{2u}}\frac{e^{-u}}{(1-e^{-u})^2}<0.016.$$

## Could we be missing more waves?

This is where the new claim enters. Assume that each weight-zero, trivial-character one-quarter cusp newform comes from a finite-image irreducible two-dimensional complex Galois representation with matching determinant, conductor and unramified eigenvalues. This is a specific classical reading of the [one-quarter clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37647-L37648), its [newform source condition](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L24977-L25007) and the [conductor formula](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L20533-L20547). We have not verified the bridge from formal definitions to this statement.

A finite determinant-one matrix fixing a nonzero vector is the identity. Nontrivial inertia therefore costs at least two in the conductor exponent. Every prime in $Q$ occurs only once in $N$, so no such prime can ramify. The newform conductor divides $M$. A representation unramified at all finite primes would be trivial by Minkowski. At $p$ the exponent must be two, with no wild contribution. Complex conjugation is scalar as its square and determinant are one. The projective field is totally real.

Finite irreducible projective images in degree two are dihedral, $A_4$, $S_4$ or $A_5$.

- **Dihedral.** The quadratic quotient must give $K$, the only quadratic field unramified outside $p$. The preimage of the cyclic rotation group is diagonal in a suitable basis. A generator of tame inertia lies in the other coset, so its matrix is antidiagonal and squares to $-I$. Twisting by the inverse quartic character makes the square trivial. Over $K$ the resulting characters are unramified at all finite primes. The narrow class group is cyclic of order three. The two nontrivial characters are conjugate and give just the one induction above. The trivial one would be reducible.
- **Tetrahedral.** The quotient of order three is impossible. A cyclic cubic extension of the rationals unramified outside 257 cannot exist by Kronecker–Weber since $3$ divides neither $256$ nor $257$.
- **Octahedral.** In the degree-four action, inertia must be odd since the sign quotient ramifies. A transposition would give a totally real quartic field of discriminant $257$. A four-cycle would give total ramification and discriminant $257^3$. We exclude both below.
- **Icosahedral.** In the degree-five action inertia cannot have order five. Tame Frobenius would conjugate its generator to its 257th power, the square, which belongs to the other conjugacy class of five-cycles in $A_5$. Orders two and three both give discriminant $257^2$. We exclude this case too.

### A finite check of the exceptional cases

All the target fields of degrees four and five are primitive, by maximality of a point stabilizer. The discriminant exponents above follow by subtracting the number of inertia orbits from the degree in the tame case.

For degree $n$ and candidate field discriminant $D_0$, project the integer lattice in the real embeddings off the constant vector. Its covolume is $\sqrt{D_0/n}$. By Minkowski's convex body theorem, choose a nonzero projected vector within a ball whose volume exceeds $2^{n-1}\sqrt{D_0/n}$. Translate by integers and change sign to make the trace $t$ lie between zero and $\lfloor n/2\rfloor$. The squared length added back is $t^2/n$. Any such nonrational integer generates the field.

The first program checks the ball volumes with the lower bound 3.14 for $\pi$. The following are safe upper bounds $U$ for the sum of squared conjugates, with the number of irreducible totally real polynomials surviving the square-index and local screens.

| Degree | Field discriminant | $U$ | Remaining |
|---|---:|---:|---:|
| 4 | 257 | 8 | 0 |
| 4 | $257^3$ | 252 | 3 |
| 5 | $257^2$ | 21 | 0 |

For coefficient number $k$, Cauchy–Schwarz and the elementary symmetric mean inequality applied to squares give the bound $\binom nk(U/n)^{k/2}$. In the totally ramified case the quartic must reduce to $(X-t/4)^4$ modulo 257. The polynomial discriminant must be the proposed field discriminant times an integer square. Both searches use these constraints. The first uses extra moment and derivative checks. The second tests broad coefficient intervals via the resultant, covering 71,859,550 candidate quintics before discriminant screening.

The three surviving quartics all start with $X^4-X^3-96X^2$. The remaining terms and reasons for exclusion are

| Remaining terms | Obstruction |
|---|---|
| $-241X+256$ | Ramification at 3 |
| $16X+256$ | Its cubic resolvent has root $-32$, incompatible with $S_4$ |
| $273X+770$ | Ramification at 7 |

For the first and last fields the code exhibits a lattice of integral elements and checks every nonzero coset in that lattice divided by 3 or 7 respectively. None is integral, so there can be no remaining index at that prime. The lattice discriminant has valuation two there. This handles the difference between a polynomial discriminant and a field discriminant. A second implementation computed maximal orders directly.

Thus, **conditional on the stated correspondence**, the complete level-$N$ space comes from our one level-$M$ form. Classical newform theory and strong multiplicity one give precisely the span of $f(dz)$ over $d\mid Q$. See [Booker, Lee and Strömbergsson, §2](https://arxiv.org/abs/1803.06016) for the framework.

## How the design fails and what to test next

- Using the same diagonal at the wrong distance can lose an entire column. At disk radii 0.25 and 0.26 the first column has opposite signs by interval bounds, hence a zero in between. The numerical root is about 0.256878.
- There is no guarantee for inconsistent frames. Three trials with independent random angles gave condition numbers from 341 to 4,289. These are examples. The finite proof uses the specified placement.
- For the noise experiment with raw standard deviation $\sigma$, independent errors and response singular values $s_j$, the expected squared coefficient error is $\frac12\sigma^2\sum_j s_j^{-2}$. The download compares this formula to the simulation. The bound and experiment measure coefficient errors in the stated basis.
- [Buser, Conway, Doyle and Semmler](https://arxiv.org/abs/1005.1839) exhibit matching eigenfunction evaluations across two different planar domains. [Alberti and coauthors](https://arxiv.org/abs/2611.19755) study placement errors in sampling. Classical induction, fixed points of Hecke correspondences, oldforms, classification of number fields and Walsh matrices all have extensive prior work. Our candidate contribution is the particular combined construction, its finite conditioning bound, and the conditional completeness check. A targeted search did not settle priority. Independent verification of the field exclusions and reconstruction on this arithmetic surface would be especially useful.
