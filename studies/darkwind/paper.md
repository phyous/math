## Abstract

A recoil detector can measure energy without recording direction. We ask whether the known motion of such a detector could, in principle, determine a dark matter particle mass without specifying a velocity distribution. For one target nucleus, ideal elastic scattering and a stationary compactly supported velocity distribution, we give an exact criterion. The mass is identifiable for all distributions precisely when the sampled detector velocities do not lie on one sphere. Earth's orbital motion alone admits exact smooth ambiguities. In a tilted two-circle model, adding daily rotation determines the mass and even the full three-dimensional velocity distribution from noiseless time-resolved spectra. Nine generic snapshots suffice for the mass, mean velocity and covariance. A ten-part-per-million perturbation in one synthetic measurement moves a 100 GeV mass estimate by 1.33 GeV. A positive recoil threshold can hide a whole ball of velocities. These limitations are severe.

## Data and assumptions

Let the hypothetical particle have mass $m>0$ and the single target nucleus mass $N$. Assume nonrelativistic elastic contact scattering with known nonzero nuclear response up to isolated zeros. Divide the energy spectrum by that response, treating isolated zeros as irrelevant to integration. Set

$$
s=c_{\rm light}\sqrt{E/(2N)},\quad k=1+N/m,\qquad
G_c(s)=C\int_{|v-c|\ge ks}\frac{d\mu(v)}{|v-c|}.
$$

Here mass and recoil energy use common energy units, $c$ denotes detector **velocity**, and $c_{\rm light}$ is the speed of light. This is the standard mean inverse speed model [1, equation 1.1]. We allow unknown positive normalization $C$. The velocity probability measure $\mu$ is compactly supported in a common inertial frame and stationary throughout the experiment. Assume no atoms at measured detector velocities. We require ideal coverage of all $s>0$ with absolute energy calibration, no backgrounds, no gravitational focusing and no change of interaction law.

Drees and Shan [2] match recoil-derived speed moments from two target species. They and Kavanagh and Green [3] discuss the single-experiment degeneracy when the lab speed law is free. That degeneracy is important for static spectra. Our extra input is the known **translation** of the same distribution over many dates, including the small rotational velocity. Lee, Lisanti and Safdi [1] study daily and higher harmonics. Kavanagh and O'Hare [4] reconstruct velocity structure using recoil directions. We ask what is identifiable using only the changing energy spectrum.

For integers $j\ge 0$, integration in $s$ gives

$$
D_j(c)=
\frac{(2j+1)\int_0^\infty s^{2j} G_c(s)\,ds}
{\int_0^\infty G_c(s)\,ds}
=k^{-2j} H_j(c),\qquad
H_j(c)=\int |v-c|^{2j}\,d\mu(v).
$$

Indeed the inner upper limit is $|v-c|/k$, and the denominator is $C/k$. This identity removes the interaction normalization separately at each date.

## A sharp geometric criterion for mass

**Theorem 1.** For any nonempty set $S$ of sampled detector velocities, all admissible halos have identifiable mass if and only if $S$ is contained in no sphere in velocity space.

Write $u=\int v\,d\mu$ and $e=\int |v|^2d\mu$. The first observable is

$$
D_1(c)=q(|c|^2-2u\cdot c+e),\qquad q=k^{-2}.
$$

If two fits have different $q$, subtraction puts every observed $c$ on a sphere by completing the square. A singleton is also contained in a sphere of positive radius. Otherwise $q$ and hence $m=N/(\,1/\sqrt q-1)$ are fixed. Five velocities for which the columns $1,c_x,c_y,c_z,|c|^2$ are independent suffice.

Conversely suppose $|c-z|=R>0$ on $S$. Pick any two distinct masses and let $d=k'/k$. For any unit vector $a$ choose stream velocities $v=z+(R/d)a$ and $v'=z+dRa$. Then $|v'-c|=d|v-c|$ at every measured velocity. Replacing $C$ by $dC$ gives identical complete spectra. The ambiguity even survives a smoothness requirement. Add a radial smooth compactly supported random offset $W$ to the first stream and $dW$ to the second. At each $c$ the two shifted distance laws still scale by $d$, by rotational invariance of $W$. Thus smooth normalized velocity densities and distinct masses can agree exactly. $\square$

## Two periods and three dimensions

After absorbing the steady boost into the halo coordinates, model the velocity as

$$
c=A(e_1\cos\phi+e_2\sin\phi)+B(e_1\cos\psi+e_3'\sin\psi),
$$

where $e_1$ is the common line of the two planes and $e_2,e_3'$ are independent unit vectors perpendicular to $e_1$. Both amplitudes are positive. For the Earth $A$ is about 29.79 km/s, and $B$ at the equator is about 0.46 km/s [1]. The orbital circle by itself is cospherical. For the combined motion, take the four phase combinations with each cosine $\pm1$. The signed sum of $D_1$ with weights given by the product of these signs is $8qAB$. Thus the mass information survives the unknown mean and dispersion. The small factor $B$ also warns of instability.

**Theorem 2.** With full coverage of the two phases, the detector identifies the compact velocity law. For $K\ge2$, $(K+1)^2$ generic snapshots suffice to determine mass and every ordinary velocity moment through degree $K$.

First observe that no nonzero harmonic polynomial can vanish on the whole velocity surface. In the possibly oblique coordinates $c=xe_1+u_2 e_2+u_3 e_3'$, define $p=\sqrt{A^2-u_2^2}$ and $r=\sqrt{B^2-u_3^2}$. The surface consists of $x=\pm p\pm r$. It contains the entire boundary of the bounded nonempty open region

$$
|u_2|<A,\qquad |u_3|<B,\qquad |p-r|<x<p+r .
$$

At $p=0$ or $r=0$ this last interval collapses. Applying the ordinary Euclidean maximum principle in physical velocity coordinates forces a harmonic polynomial vanishing on the boundary to vanish in an open region and hence everywhere. Harmonic-polynomial obstructions are classical in spherical-mean tomography [5].

After mass recovery, compare two possible distributions and write $\Delta H_j$ for the difference of their polynomials. We have $\Delta H_0=0$. In three dimensions

$$
\nabla_c^2\Delta H_j = 2j(2j+1)\Delta H_{j-1}.
$$

Inductively, if all previous differences vanish identically, $\Delta H_j$ is harmonic and has degree at most $j$. Indeed subtracting $|c|^2$ inside the $j$th power changes the difference only by lower moments, and $(|v|^2-2v\cdot c)^j$ has degree at most $j$ in $c$. Vanishing on the velocity surface therefore forces $\Delta H_j=0$ identically. Its degree-$j$ term in the subtracted expression gives agreement of $\int(v\cdot c)^j d\mu(v)$ for every $c$, which gives every homogeneous moment of degree $j$. All moments determine a compactly supported measure by polynomial approximation on a common compact box.

Harmonic polynomials of degree at most $K$ in three dimensions have dimension $\sum_{j=0}^K(2j+1)=(K+1)^2$. Their restrictions are independent on the surface, so evaluation at that many generic points has full rank. To see this, keep selecting evaluations that do not annihilate the remaining kernel until it is zero. The corresponding determinant is analytic and nonzero somewhere. The five mass columns also have full rank generically since the surface is neither planar nor cospherical. The same induction now works through $K$. This count is sufficient. We do not assert it is minimal.

An ideal time series need not independently command both phases. If both advance linearly at incommensurate rates, the resulting orbit is dense in the phase torus. Every moment along that orbit is real analytic in time. Therefore exact agreement on any open time interval implies equality everywhere on the orbit and then on the torus. The generic snapshot statement likewise holds for generic dates in an open interval since the evaluation determinants are analytic and nonzero somewhere by density. These are uniqueness arguments, with no stable analytic continuation guarantee.

## Numerical stress tests

We simulate six cold streams and one nucleus of mass 122 GeV at nine specified dates. The code integrates the piecewise constant recoil spectrum between its edges, with no directional data. It solves the five-column system and a second nine-column system from $H_2$. In the latter, subtract the known $|c|^4-4|c|^2c\cdot u+2|c|^2e$. The remaining polynomial has a constant, three linear terms and $4c^T\!\left(\int vv^T d\mu\right)c$, with known matrix trace $e$. Subtracting $uu^T$ gives the covariance.

At 60-digit arithmetic the mass, mean and raw second moments agree with the input to better than $10^{-43}$ in the displayed units. Perturbing only the first $D_1$ by ten parts per million moves the five-date mass solution from 100 to 101.3341 GeV. This is a conditioning test of that estimator. It makes no statistical precision claim. For a separate 100 versus 50 GeV stream pair, full spectral edges agree to $3\times10^{-17}$ in relative $s$ under orbital motion alone. Including 0.35 km/s of spin separates them by up to 0.00482 over these dates.

The zero threshold assumption matters. At 1 keV for the 122 GeV target and a 100 GeV particle the minimum speed exceeds $A+B$ by 12.47 km/s. Any distribution within the open ball of that radius around the boost origin is completely invisible above threshold. Redistributing probability inside the ball preserves all measured spectra. Thus real detectors cannot automatically inherit the uniqueness result. No dark matter detection or practical mass estimate follows from these synthetic tests.

Lean verifies the mixed-phase cancellation, the spherical ambiguity and the quadratic identities for the nine-date inversion. The analytic identifiability argument is separate.

## References

1. S. K. Lee, M. Lisanti and B. R. Safdi, [Dark-Matter Harmonics Beyond Annual Modulation](https://arxiv.org/abs/1307.5323), equations 1.1 and 2.4.
2. M. Drees and C.-L. Shan, [Model-Independent Determination of the WIMP Mass](https://arxiv.org/abs/0803.4477), introduction and recoil moments.
3. B. J. Kavanagh and A. M. Green, [Improved determination of the WIMP mass from direct detection data](https://arxiv.org/abs/1207.2039), benchmark experiments and single-experiment analysis.
4. B. J. Kavanagh and C. A. J. O'Hare, [Reconstructing the three-dimensional local dark matter velocity distribution](https://arxiv.org/abs/1609.08630).
5. M. L. Agranovsky, [Ruled nodal surfaces of Laplace eigenfunctions and injectivity sets for the spherical mean Radon transform](https://arxiv.org/abs/1504.01250), discussion of harmonic-polynomial zero sets.
