## Abstract

We evaluate the dust ambiguity of Zhang and Cui [6] with a varying emissivity index and a specified cloud budget. For nominal 95, 150, 220 and 353 GHz measurements and a 10 microkelvin foreground budget at 353 GHz, about 7.665 nanokelvin can be perfectly hidden. We give upper and lower bounds separated by less than 0.0005 nanokelvin for any number of modified-blackbody components in a continuous parameter rectangle. The ambiguity survives perfect knowledge of dust intensity. Adding a 270 GHz channel reduces the ideal limit to 2.722 nanokelvin or less. With a bounded 5 nanokelvin error per channel its guaranteed benefit falls below 0.0005 nanokelvin. This is an adversarial benchmark, with no inferred bias in a particular survey.

## The question and scale

Hensley and Bull [1] model how clouds with different temperatures and magnetic orientations combine. Pelgrims et al. [2] report evidence for line-of-sight decorrelation in Planck polarization data. Foreground complexity also motivates moment expansions in current CMB analysis [3]. Could dust alone have **exactly** the frequency response of a small cosmic signal at each measured frequency?

We use nominal channel centers from the BICEP/Keck and Planck context [4,5], represented by delta-function passbands. We also study a hypothetical lower channel at 70 GHz. Actual surveys use further bands, broad passbands, sky priors and spatial correlations. Our dust parameter rectangle, error bounds and budget are declared stress-test choices.

In thermodynamic nK let $s$ be frequency-independent CMB polarization in one resolution element. It may be a signed Stokes parameter or the complex $Q+iU$. At channel $i$ we measure

$$
y_i=s+\int g_i(\beta,T)\,d\mu(\beta,T)+e_i,
\quad \|\mu\|_{\rm TV}\le A=10000,\quad |e_i|\le\epsilon .
$$

The measure sums polarized cloud amplitudes at 353 GHz. Its total variation budgets amplitudes **before** cancellation, which can greatly exceed the net polarization. A negative amplitude means a $90^\circ$ change in polarization angle. Complex amplitudes allow arbitrary angles. Set $1.2\le\beta\le2.2$, $15\le T\le25$ K. For frequencies in GHz, $h_*=10^9 h/k_B$ and $T_c=2.7255$ K, put

$$
D(\nu)=\nu^4\frac{e^{h_*\nu/T_c}}{(e^{h_*\nu/T_c}-1)^2},\qquad
g_i=\left(\frac{\nu_i}{353}\right)^{\beta+3}
\frac{e^{353h_*/T}-1}{e^{h_*\nu_i/T}-1}\frac{D(353)}{D(\nu_i)} .
$$

The last factor converts intensity to thermodynamic temperature via the blackbody temperature derivative. All clouds have unit response at 353 GHz.

Zhang and Cui [6, sections 5, 13 and 14] give the absolute-budget dual formula, the exact finite-channel obstruction and a four-cloud certificate. We evaluate this approach over the temperature and emissivity rectangle above. For clarity we give the duality argument in our units.

## A sharp worst-case guarantee

Let $R$ be the smallest worst-case absolute error of any estimate of $s$, including nonlinear estimators. Then

$$
R=\min_{\lambda\cdot{\bf1}=1}
\left[A\max_{\beta,T}|\lambda\cdot g(\beta,T)|
+\epsilon\sum_i|\lambda_i|\right]
$$

with real weights. A matching ambiguity can use at most as many dust components as channels.

First consider real amplitudes. The nuisance vectors form the compact symmetric convex body
$K=A\,\operatorname{conv}\{\pm g(\beta,T)\}+[-\epsilon,\epsilon]^m$
for $m$ channels. This has interior even at zero error. Holding temperature fixed, a linear relation among the channel functions would be a vanishing exponential polynomial in $\beta$ with distinct exponents $\log(\nu_i/353)$. Differentiating up to order $m-1$ and using the Vandermonde determinant forces all coefficients to vanish.

Take the largest $r$ with $r{\bf1}\in K$. Signals $\pm r$ give the same observation zero after opposite nuisance vectors. Every estimator errs by at least $r$ on one. A supporting hyperplane at $r{\bf1}$ has normal with positive dot product against the all-ones vector. Normalize that product to one. The support of $K$ in this direction is precisely the bracketed expression. The weighted sum of measurements has error at most $r$, even for complex amplitudes, by the triangle inequality. The signed lower witness remains admissible in the complex case. The dust contribution lies on an exposed face of dimension at most $m-1$, so Carathéodory's theorem on that face gives the cloud count. This is a specialization of elementary convex duality. Least-response filtering [6] also bounds foreground amplitudes, with an integrated mean-square response criterion.

Knowing total dust intensity at every frequency leaves the worst-case bound intact. Choose each cloud's 353 GHz intensity to be its polarized magnitude divided by a fixed allowed polarization fraction. Rotate all its polarization angles by $90^\circ$ for the second witness. This preserves the entire intensity spectrum. Both witnesses satisfy the same fraction bound. One can also multiply every signed amplitude, error and hidden signal by any prescribed complex polarization pattern of magnitude at most one, keeping cloud intensities fixed and reducing fractional polarization as needed. Full maps can thus share the ambiguity absent further spatial assumptions. We assign no probability to this coordinated pattern.

## Numerical enclosures

The table gives lower and upper bounds for $R$ in nK at the specified error limits, also in nK per channel. The core set is 95, 150, 220 and 353 GHz.

| Channels | $\epsilon=0$ | $\epsilon=0.5$ | $\epsilon=5$ |
|:--|:--|:--|:--|
| Core | 7.66481–7.66522 | 13.63442–13.63483 | 34.46460–34.46501 |
| Core plus 70 | 1.31679–1.31720 | 9.89111–9.89152 | 27.76342–27.76383 |
| Core plus 270 | 2.72144–2.72185 | 12.49230–12.49271 | 34.46460–34.46501 |

For the core noiseless case the following clouds work. Amplitudes are rounded for display.

| $\beta$ | $T$ in K | Signed amplitude at 353 GHz in nK |
|---:|---:|---:|
| 1.2 | 15 | 2149.3310 |
| 2.2 | 15 | 2854.5015 |
| 1.58189096 | 25 | −3764.4414 |
| 1.52542080 | 15 | −1231.7262 |

The unrounded solution has equal response at all four frequencies. The same mixture misses that response by −0.407 nK at 70 GHz and +0.806 nK at 270 GHz. The two extra channels' usefulness against this particular witness therefore ranks in the opposite order from their usefulness against the worst possible mixture.

At $\epsilon=5$ a certified near-optimal estimator for the core and the core plus 270 GHz uses only 95, 220 and 353 GHz with weights approximately $1.43256,-0.47044,0.03788$. The lower witness satisfies the error limits even at the unused frequencies. This explains the loss of guaranteed improvement at 270 GHz. Negative weights suppress dust at the price of adding channel errors with large absolute coefficients.

## Checking the continuum

Linear programming on a grid followed by peak searches supplied candidates. The replay requires neither optimizer nor grid convergence. It contains proposed signed support points and linear weights for every entry.

For a lower bound, write $a_j>0$ for cloud magnitudes with prescribed signs $\sigma_j$. At every channel where the proposed linear weight is nonzero solve

$$
\sum_j \sigma_j a_j g_i(\beta_j,T_j)
+\epsilon\,\operatorname{sign}(\lambda_i)=r,\qquad \sum_j a_j=A .
$$

The determinant intervals exclude zero. Cramer's rule encloses the positive solution and the code checks the remaining channels' required errors directly. This gives a pair of indistinguishable observations. For an upper bound normalize the proposed weights by their sum and enclose the bracketed objective continuously.

Use $b=\beta-1.2$ and $u=1/T=1/25+v(1/15-1/25)$ so $b,v\in[0,1]$. For $\nu_i<353$ the maximum shape is at $b=0,v=1$. The temperature factor is a ratio of integrals $\int_0^a e^{ut}dt$ and $\int_0^{a_i}e^{ut}dt$, with $a=353h_*<17$ and $a_i=\nu_i h_*<a$. Its log derivative is the difference of their tilted means, between zero and $a$. Its second log derivative is a difference of variances, bounded in magnitude by $a^2/4$. The absolute second derivatives of $g_i$ in $b,v$ are therefore bounded by its maximum times $\log^2(\nu_i/353)$ and $(5/4)17^2(1/15-1/25)^2<0.26$, respectively. At 353 GHz both vanish.

Sum with absolute weights to get derivative bounds $M_b,M_v$. On any rectangle of side lengths $h_b,h_v$, two successive one-dimensional linear interpolations bound the absolute response by its maximum corner magnitude plus $(M_b h_b^2+M_v h_v^2)/8$. Subdivide until the upper objective is certified on every box. The largest check uses 32,950 terminal boxes. The replay uses fixed-point enclosing arithmetic in units of $10^{-28}$. Exponentials and logarithms at bounded endpoints use 62-digit correctly rounded Decimal evaluations with two fixed-point units of padding. All other interval operations round outwards. Lean checks the sign-pair obstruction, unit-gain cancellation and interpolation constants.

## Interpretation

The results quantify what extra frequencies can guarantee under the specified amplitude and per-channel error constraints. Synchrotron emission, bandpass uncertainty, correlated noise, realistic polarization-angle distributions and physical priors on dust layers can change the conclusion. In particular this comparison assumes other foregrounds have been removed. The nK bound is a pixel-level polarization amplitude. It gives no estimate of a tensor-to-scalar ratio or evidence of primordial gravitational waves.

## Sources

1. B. S. Hensley and P. Bull, [Mitigating Complex Dust Foregrounds in Future CMB Polarization Experiments](https://arxiv.org/abs/1709.07897), equations 7–9 and two-cloud example.
2. V. Pelgrims et al., [Evidence for Line-of-Sight Frequency Decorrelation of Polarized Dust Emission in Planck Data](https://arxiv.org/abs/2101.09291).
3. S. Vinzl et al., [Galactic moments](https://arxiv.org/abs/2607.21247).
4. BICEP/Keck Collaboration, [BICEP/Keck XIII](https://arxiv.org/abs/2110.00483), channel set and comparison with Planck.
5. L. Moncelsi et al., [Receiver development for BICEP Array](https://arxiv.org/abs/2012.04047), planned 220/270 GHz bands.
6. J.-P. Maillard et al., [Least response method to separate CMB spectral distortions from foregrounds](https://arxiv.org/abs/2401.13415), equations 18–23.
6. X. Zhang and Z. Cui, [How much CMB polarization can warm dust hide?](https://github.com/DelicateNorman/cmb-dust-ambiguity/blob/6cecdb4bce74e2cfb8988e6237192c0d30ff92ab/proof.md), 27 December 2026.
