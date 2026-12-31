## Abstract

We optimize a positive, separately conserved addition to the expansion rate subject to prescribed reductions of three early-universe length scales. For fixed ionization history and last-scattering redshift, a single-crossing argument gives a sharp lower bound on the added density at last scattering. Its optimizer alternates between the steepest and shallowest allowed redshift slopes. At a 7% reduction of the sound, photon diffusion and matter–radiation equality lengths, a reference numerical integration gives a minimum energy share near 22.31%. Recomputing ionization invalidates this number as a general bound. We construct a smooth expansion history in CAMB that reaches all three targets with a 14.35% share at the reference redshift, where the expansion rate rises by 8.05%. Pedrotti [3] (April 2026) argued that these targets impose a stringent lower bound of about 15% on that increase. The bound does not hold once ionization responds. The extra expansion in our example peaks earlier, at 24.3% near $z=1689$. The example fails the measured angular-scale test by a wide margin. We prove no sharp bound for the responding case. This example isolates which claims about an expansion history can follow from matching the three lengths alone.

## The three targets

The Hubble tension has motivated models of early dark energy [1,2]. One geometric test asks whether three characteristic lengths in the cosmic microwave background can all shrink by a common factor. Pedrotti [3, Eqs. (9)–(11), Fig. 1 and Appendix IV] studies approximately 7% decreases with linear response and a smooth reconstruction. He concludes that the diffusion length “imposes a stringent lower bound on the amplitude of the transition” and that the three scales “mandate” an increase of about 15% in the expansion rate at last scattering. His response kernels hold the free electron density fixed, and he neglects the shift of last scattering. What such kernels leave out was known. Faster expansion leaves more free electrons at a given redshift, which shortens the photon mean free path and adds to the change of the damping length. Hou et al. [4, §II] included this numerically for extra neutrinos. Knox and Millea [6, Appendix A] (2019) described it for a general change of the expansion rate and wrote “we have not calculated this effect”. We calculate it below. We take the three numerical targets as an experiment. They are not three independent empirical measurements of a 7% shift.

Use a flat reference cosmology with expansion rate $H_f$, last scattering at $z_*$, and equality of the ordinary matter and radiation densities at $z_e>z_*$. Hold their physical densities fixed. Write

$$
 f(z)=\frac{H_f(z)^2}{H_f(z_*)^2},\qquad
 H(z)^2=H_f(z)^2+X(z)H_f(z_*)^2.
$$

Thus $X$ measures the added density in units of the total reference density at $z_*$. Take $X>0$ locally absolutely continuous and impose

$$
 0\le\frac{d\log X}{d\log(1+z)}=3(1+w)\le6
$$

almost everywhere. This is the background conservation equation with $-1\le w\le1$. It does not ensure a stable microscopic model. Equality here means the original matter–radiation crossing, irrespective of the added component's pressure.

First freeze the ionization history and $z_*$. In units with light speed one, use the tight-coupling sound length $r_s$ and diffusion length proportional to $k_D^{-1}$,

$$
 r_s=\int_{z_*}^\infty \frac{dz}{H\sqrt{3(1+R)}},\qquad
 k_D^{-2}=\int_{z_*}^\infty
 \frac{R^2/(1+R)+16/15}{6(1+R)\,\dot\tau H}\,dz ,
$$

where $R=3\rho_b/(4\rho_\gamma)$, $\dot\tau=n_e\sigma_T/(1+z)>0$ is the magnitude of the conformal opacity, and $n_e$ is the free electron density. These are the sound and diffusion approximations, with diffusion accumulating in the **squared** length [4]. The equality length is proportional to $(1+z_e)/H(z_e)$.

Normalize the two reference integrands to unit mass and denote them $s(z),d(z)$. Define

$$
 t(z)=1-\sqrt{\frac{f(z)}{f(z)+X(z)}}.
$$

For a fractional reduction $p$ of all three lengths the exact frozen equations become

$$
 \int s\,t\,dz=p,\quad \int d\,t\,dz=2p-p^2,\quad
 X(z_e)=U=f(z_e)[(1-p)^{-2}-1].
$$

No perturbative expansion of $1/H$ is used. Our theorem assumes that $d/s$ is strictly decreasing with redshift. This holds if the free electron fraction is nondecreasing toward the past. Indeed $R\propto(1+z)^{-1}$, so up to constants the ratio is $R^2[R^2/(1+R)+16/15]/(\sqrt{1+R}\,x_e)$, with numerator after the square-root division increasing in $R$. The numerical implementation checks the ratio throughout both grids.

## Minimum added density in the frozen problem

Set $g(z)=((1+z)/(1+z_*))^6$ and $g_e=g(z_e)$. For $r,C>0$ define

$$
 X_0(z)=\min\{r g(z),\ \max[C,\ U\min(1,g(z)/g_e)]\}.
$$

**Theorem.** Suppose $r,C$ solve the two integral conditions for $X_0$, and the transition redshifts obey

$$
 z_*<z_1=(1+z_*)(C/r)^{1/6}-1
 <z_2=(1+z_e)(C/U)^{1/6}-1<z_e .
$$

Then every admissible history satisfying the three targets has $X(z_*)\ge r$. The bound is attained. For every later epoch $z<z_*$ where the same conservation conditions continue to hold, $X(z)\ge r g(z)$, simultaneously sharp.

**Proof.** From small to large redshift the four pieces of $X_0$ are $r g$, $C$, $U g/g_e$ and $U$. They join continuously, have logarithmic slopes six or zero, and give the required density at equality. For any competitor with $X(z_*)<r$, the upper slope bound implies $X<r g$ on the first piece. Applied backward from equality, it gives $X\ge U g/g_e$ on the third. The lower slope bound gives $X\ge U$ on the fourth. Across the intervening plateau the competitor is nondecreasing. Hence $X-X_0$ can change sign only once, from negative to positive, allowing a zero interval.

Since $t$ is strictly increasing in density, the same holds for $\Delta t=t(X)-t(X_0)$. Equal sound integrals require some positive difference. Choose a crossing $z_c$ and put $k=d(z_c)/s(z_c)$. Then

$$
 \int d\,\Delta t\,dz
 =\int s\,(d/s-k)\Delta t\,dz<0 .
$$

The integrand is nonpositive and is strictly negative over the initial interval. This contradicts the second target. The bound at later epochs follows by integrating the upper slope bound backward. Continuing the first piece there attains it.

This is a conditional optimizer theorem. The existence and location of the ordered solution below are evaluated numerically. The proof also works for two different integral targets and a separately specified equality value whenever the ordered solution exists.

## Numerical experiment with fixed ionization

Use CAMB 2.1.0 [5] with $H_0=67.36$ km/s/Mpc, $\omega_b=0.02237$, $\omega_c=0.1200$, $\sum m_\nu=0.06$ eV, $N_{\rm eff}=3.046$, $Y_{\rm He}=0.2454$, optical depth $0.0544$ and the default RECFAST model. This gives $z_*=1089.8980$ and $z_e=3401.9664$. We independently integrate the two kernels using CAMB's expansion and opacity outputs. The high-redshift tails use the radiation-era powers $(1+z)^{-2}$ and $(1+z)^{-4}$.

| Intervals | Upper $1+z$ | $r_s$ in Mpc | $k_D$ in inverse Mpc | $r$ | $C$ |
|:--|--:|--:|--:|--:|--:|
| 20,000 | $2\times10^7$ | 144.43433 | 0.14088133 | 0.2870906 | 1.408669 |
| 80,000 | $10^8$ | 144.43432 | 0.14088153 | 0.2870902 | 1.408670 |
| CAMB reference | | 144.43405 | 0.14088154 | | |

For $p=0.07$, $U=7.1794770$ and the transition redshifts are 1421.05, 2593.04 and 3401.97. The minimum added share is $r/(1+r)\simeq22.305\%$ at $z_*$ and about 3.10% at $z=500$. Reducing $r$ by 5% or 15% and retuning the plateau to preserve the sound condition leaves the diffusion reduction too small, as predicted. The table shows convergence of the numerical model, without a rigorous quadrature enclosure.

## Recomputing ionization overturns the numerical floor

A real change of $H$ affects the free electron abundance and the recombination redshift. We therefore tested the frozen prediction against a second calculation that recomputes both. Write $u=\log(1+z)$, with analogous $u_*,u_1,u_2,u_e$, and use $J(v)=\epsilon\log(1+e^{v/\epsilon})$ with $\epsilon=0.002$. Smooth the four pieces by setting

$$
 \log X=\log r+6[u-u_*-J(u-u_1)+J(u-u_2)-J(u-u_e)].
$$

The ordered logistic derivatives keep the logarithmic slope in $[0,6]$. Now $U$ parametrizes the early plateau. It need not equal $X(z_e)$ after smoothing. CAMB receives a table for the combined cosmological constant and added component,

$$
 w_{\rm eff}=-1+\frac{1}{3}
 \frac{\rho_X}{\rho_\Lambda+\rho_X}\frac{d\log X}{du}.
$$

The code accounts for today's extra density and checks the computed expansion against the analytic function. We use background quantities only. The parameterization is related to earlier conversion of potential to kinetic energy [2]. Its alternating slopes here are dictated by the extremal proof.

At the frozen parameters the three recomputed length reductions are 7.136%, 9.933% and 6.948%. Thus the frozen optimum fails its original test, especially for diffusion. Retuning $r,C,U$ to approximately $(0.16753949,2.31575521,7.23944624)$ gives transition redshifts 1688.97, 2813.20 and 3401.97, and a recomputed last-scattering redshift of 1091.38.

At 6,400, 12,800 and 25,600 background table points plus local refinement, every fractional reduction is within $10^{-6}$ of 0.07. We use CAMB's derived sound length, inverse diffusion wavenumber and inverse equality wavenumber, checking the last directly with $H(z_e)$. The added share at the original $z_*$ is now 14.35%, and the expansion increase there is 8.05%. Near $z=1689$ the increase reaches 24.30%. The two calculations differ because the second lets ionization and the lower integration limit respond. This furnishes a numerical counterexample to applying the frozen floor unchanged when recombination moves. We do not establish a sharp minimum in the responding model.

## The published lower bound of 15 percent

With ionization frozen our minimum share of 22.3% corresponds to an expansion rate $\sqrt{1.28709}-1\simeq13.45\%$ above the reference at $z_*$. That is close to the 15% of [3], which also rests on linear response and a smoothness prior. With ionization recomputed the same three targets are met at 8.05%. An increase of 15% at last scattering is therefore not required.

The transition itself is not small. Its increase grows from 8.05% at last scattering to 24.3% near $z=1689$ and passes 15% near $z=1385$. The extra expansion moves to earlier times.

A second test, added in this revision, asks whether the damping length alone forces an amplitude near 15%. Take the logistic step of [3, Eq. (15)], $\delta H/H=\delta_{\max}/(1+e^{(z-z_e)/1000})$, continued below $z_*$ with the added density falling as $(1+z)^6$. With the ionization history frozen, a 7% shorter damping length needs $\delta_{\max}=0.181$. When CAMB recomputes ionization, $\delta_{\max}=0.119$ is enough, with an increase of 10.8% at $z_*$. A separately written three-level recombination code gives 0.181 and 0.119 as well. At 0.119 the sound and equality lengths shrink by only 5.6%, so this step does not meet all three targets. The argument from the damping length, on which the published bound rests, thus overstates the amplitude for a smooth step as well. This test is not part of check.py.

## Why this does not solve the Hubble tension

The angular sound scale is smaller than the reference by 6.95% in the retuned example. Changing only the late cosmological constant to give a present expansion rate near 73.04 still leaves a 5.46% deficit. Restoring the angle along this restricted one-parameter path would require approximately 95.44 km/s/Mpc. That number is a diagnostic of a failed model, not an inferred Hubble constant. Even matching the angle would leave perturbations, radiation driving, polarization, late distances and structure growth to check.

The practical use is to separate inexpensive screening of expansion histories from the more complete calculation required to rule one out. The theorem gives a sharp screening test when the kernels are held fixed. The ionization effect itself was known [4,6]. We add its size for these targets and an explicit history that meets them below the published bound. The smooth example quantifies a large failure of that approximation for a concrete benchmark. No empirical likelihood, measured new component or resolution of the tension is claimed. Lean checks the single-crossing inequality for arbitrary finite rational sums, including strictness, and the squared-length identity. The continuum proof and the two numerical calculations are separate.

## References

1. V. Poulin et al., [Early Dark Energy Can Resolve The Hubble Tension](https://arxiv.org/abs/1811.04083), sound and damping length response.
2. M.-X. Lin et al., [Acoustic Dark Energy](https://arxiv.org/abs/1905.12618), Eq. (1), and M.-X. Lin, W. Hu and M. Raveri, [Testing H0 in Acoustic Dark Energy Models with Planck and ACT Polarization](https://arxiv.org/abs/2009.08974).
3. D. Pedrotti, [Geometric Constraints on the Pre-Recombination Expansion History from the Hubble Tension](https://arxiv.org/abs/2604.25813), Eqs. (9)–(11), Fig. 1, reconstruction method and caveats.
4. Z. Hou et al., [How Massless Neutrinos Affect the Cosmic Microwave Background Damping Tail](https://arxiv.org/abs/1104.2333), discussion of diffusion and ionization dependence.
5. [CAMB](https://github.com/cmbant/CAMB), [background calculations and derived parameters](https://camb.readthedocs.io/en/latest/results.html), [dark energy models](https://camb.readthedocs.io/en/latest/dark_energy.html). Code pins the exact versions used.
6. L. Knox and M. Millea, [The Hubble Hunter's Guide](https://arxiv.org/abs/1908.03663), Appendix A, Physical Review D 101, 043533 (2020).
