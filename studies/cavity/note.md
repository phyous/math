> **Scope of this earlier working note.** Cancellation is a generic possibility for nearby waves. The comparison changes the spatial profiles as well as the frequency spacing. Its separate uniform bound assumes generalized Lindelöf estimates. See the [revised paper](paper/paper.tex) and the [review](review.md).

# One detector for every mixture of waves

**Question.** Suppose a small detector receives enough energy from each of six standing waves, tested one by one. Can a mixture still fool it? Yes. We can even calculate which mixture gives the lowest reading. Our proposed bound identifies a regime where that problem becomes rare even if someone chooses the mixture and the detector radius after seeing the location.

The system is a mathematical model of waves on a negatively curved surface. The numbers below are numerical checks. The bound is a separate conditional argument about very high frequencies. Both need external review.

## What happens in the calculation

Normalize each wave to have average squared amplitude one over the whole surface. Give every mixture the same total energy. Call a signal weak if a disk of radius 0.10 sees less than half the global average intensity. We compare two sets of six waves, matched for parity and similar average frequency. The detector location changes, but the sets of waves are fixed.

| Sample | Spacing | At least one weak solo | Weakest mixture below half | Only a mixture failed |
|---|---|---:|---:|---:|
| 512 positions | Close | 113 | 428 | 315 |
| 512 positions | Wide | 101 | 131 | 30 |
| 1,024 fresh positions | Close | 234 | 828 | 594 |
| 1,024 fresh positions | Wide | 235 | 261 | 26 |

“Only a mixture failed” means that all six waves passed on their own, and some mixture failed. One mixture can be chosen separately at each location. These are worst cases, not the frequency of a randomly mixed wave being weak. In the second sample, among the 790 locations where all six close waves passed, 594 allowed a weak mixture. That is about 75%. Among the 789 where all six widely spaced waves passed, 26 did, about 3%.

The second sample has different locations and different waves. The close frequencies are 131.84–132.28 versus 95.00–170.05 for the wide set. The smallest gap in the wide set is 14.94. In the first sample the ranges are 128.60–128.94 and 90.96–166.03. The simulated frequency is the spectral parameter below. Our comparisons involve a few particular wave sets. Frequency, wave shape and bandwidth all change. These data cannot by themselves identify a causal effect of spacing.

## The conditional statement

Take the modular surface $X=\mathrm{PSL}_2(\mathbb Z)\backslash\mathbb H$ with curvature $-1$ and probability area $d\mu$. Its cusp goes infinitely far up but has finite area. A disk is drawn in the covering plane and projected to the surface. It counts points as many times as they are covered. Its average $B_r$ divides the integral upstairs by the ordinary area $2\pi(\cosh r-1)$. It need not be the average over a set of distinct points downstairs.

Fix an orthonormal family of $k$ real level-one Hecke–Maass cusp forms $\phi_i$, with Laplace eigenvalues $1/4+t_i^2$ and $T\le t_i\le 2T$. For a center $x$ let

$$M_r(x)_{ij}=B_r(\phi_i\phi_j)(x).$$

The local energy of a mixture is its quadratic form with this matrix. The minimum is the least eigenvalue. Even allowing all unit complex coefficient vectors at once, the worst absolute error is

$$D_r(x)=\sup_{\|a\|_2=1}\left|B_r\!\left(\left|\sum_i a_i\phi_i\right|^2\right)(x)-1\right|=\|M_r(x)-I\|_{\rm op}.$$

For $T^{-1}\le R\le 1$, let $m_R$ count the largest number of selected frequencies in **any** closed interval of length $1/R$, counting multiplicity. Under the analytic input below, we obtain the proposed bound

$$\int_X\sup_{R\le r\le 1}D_r(x)^2\,d\mu(x)\ll_\epsilon T^\epsilon\frac{k\,m_R}{T R}.$$

The implied constant is independent of the selected family. Dividing this upper bound by $\eta^2$ bounds the fraction of locations with an error larger than $\eta$ for some radius and mixture. If $k\,m_R\le TR\,T^{-\delta}$ for fixed $\delta>0$, the fraction tends to zero for any fixed positive tolerance. For a tightly packed group the numerator can be $k^2$. If every pair is more than $1/R$ apart, it is $k$. These are sufficient conditions. We have no matching necessity claim.

The space of permissible waves is fixed before choosing $x$. A single good center then works at all times for any evolution that changes only the coefficients while preserving their norm. This is a spatial, fixed-time intensity test. A real instrument that averages for a long time may remove the cross terms.

## Which math is needed

We assume the classical conductor-uniform generalized Lindelöf bound for degree-eight triple products at the center and degree-four Rankin–Selberg products on the central line in the spectral ranges used here. At fixed degree the ordinary generalized Riemann hypothesis with tempered Euler factors would imply these subpower upper bounds by the usual logarithm-of-an-L-function estimate. The [tensor-pair specification](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22069-L22073) can be applied first to two degree-two forms and then to their degree-four product and a third form, provided it and the [Ramanujan and Riemann clauses](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37637) have the intended classical content. No claim that this interpretation or the anonymous proofs have been verified here. The arithmetic hypothesis is longstanding.

## Derivation

**1. Spectral mass of one pair.** Put $F=\phi_i\phi_j-\delta_{ij}$, $\Delta=|t_i-t_j|$, $S=t_i+t_j$. The constant term has been removed. The spectral decomposition at level one consists of the remaining discrete cusp forms and the continuous Eisenstein integral, with no exceptional eigenvalues below the continuous threshold to include. Use nonnegative spectral parameter $u$, folding both halves of the continuous line. Write $C(u)$ for one spectral coefficient, with the discrete multiplicities retained.

For cusp forms apply [Watson, Theorem 3](https://arxiv.org/abs/0810.0425). For Eisenstein series the unfolded inner product has the completed Rankin–Selberg function at $1/2+iu$ divided by the completed zeta function at $1+2iu$ and the square roots of the two completed adjoint values at one, up to a bounded constant. This follows by integrating two Fourier series against $y^{1/2+iu}$ by continuation from large real part. Opposite parities give zero in the Eisenstein case. For comparison see [Humphries, §2](https://arxiv.org/abs/1705.05488). Adjoint reciprocal bounds of Hoffstein–Lockhart type and the zeta reciprocal bound on the one-line cost a subpower. At $u=0$ the reciprocal zeta factor vanishes.

For allowed parity the nonzero gamma factors in the triple product have the eight sign choices of $t_i,t_j,u$ with real part $1/2$. Pairing complex conjugates and using Stirling gives the following common upper bound for squared coefficients, with $\langle v\rangle=1+|v|$ and some absolute $c>0$.

$$|C(u)|^2\ll_\epsilon\frac{(T+u)^\epsilon\exp[-c((\Delta-u)_++(u-S)_+)]}{\sqrt{\langle S+u\rangle\langle S-u\rangle\langle u+\Delta\rangle\langle u-\Delta\rangle}}.$$

Here $v_+=\max(v,0)$. In particular the exponential loss is outside the interval between the two triangle edges. Losing the lower edge would erase our frequency separation gain. In the continuous case the same four factors come from the four gamma functions of the unfolded integral after taking its modulus squared.

Let $P_Q$ select $[Q,2Q)$ for dyadic $Q\ge 2$, with $P_1$ covering $[0,2)$. We claim, for each fixed $A>0$,

$$\|P_Q F\|_2^2\ll_{\epsilon,A} T^\epsilon \min(1,Q/T)(1+\Delta/Q)^{-A}.$$

For $2Q\le T$ the two factors involving $S$ contribute a denominator at least $T$. When $\Delta\le4Q$, the factor $\langle u+\Delta\rangle^{1/2}$ gives at least order $\sqrt Q$. The sum of $\langle u-\Delta\rangle^{-1/2}$ over the unit intervals in the band is $O(\sqrt Q)$, using the maximum on each. The number of forms per unit interval is $O((1+u)\log(2+u))$ by the level-one Weyl law. Continuous spectral measure per interval is bounded. For $\Delta>4Q$ the exponential covers any fixed power.

When $u\ge T/2$ and $u\le 8T$, the first and third factors together give at least order $T$ in the denominator. At least one distance to $S$ or $\Delta$ is $\ge T$ since the edges are separated by at least $2T$. Summing the inverse square root of the nearer distance as above gives $O(\sqrt T)$ over unit intervals. This proves the order-one bound up to $T^\epsilon$. The tail above $8T$ is exponentially small. This also controls the band that straddles $T$.

**2. Moving the radius.** The sharp disk multiplier is given immediately before Lemma 4.2 of [Humphries](https://arxiv.org/abs/1705.05488).

$$h_r(u)=\frac{r}{\pi\sinh(r/2)}\int_{-1}^1\sqrt{1-\left(\frac{\sinh(rv/2)}{\sinh(r/2)}\right)^2}\ e^{iurv}\,dv.$$

Uniformly for $0<r\le1$,

$$|h_r(u)|\ll(1+ru)^{-3/2},\qquad |r\partial_r h_r(u)|\ll(1+ru)^{-1/2}.$$

Indeed the amplitude factors as $\sqrt{1-v^2}$ times a smooth function with bounded derivatives, also after applying $r\partial_r$. This follows by factoring the difference of the two squared hyperbolic sines and extending at zero. For $ru>1$ bound the two strips of length $1/(ru)$ at the endpoints directly, then integrate twice by parts on the interior. The endpoint terms and integral of the second derivative give the same decay. Differentiating the exponential costs at most one factor $ru$.

By Plancherel the squared norm of $B_rF$ is bounded by the sum of the spectral mass bounds times $(1+rQ)^{-3}$. For $Q\le T$ and $\Delta\le1/r$ split the geometric sums at $1/r$. If $\Delta>1/r$, start at $Q$ comparable to $\Delta$, absorbing lower bands by taking $A>3$. Above $T$ the sum is $O(T^\epsilon(Tr)^{-3})$. For the derivative use $(1+rQ)^{-1}$ instead. It costs at most a logarithm from the bands between $1/r$ and $T$. Absorbing logarithms by starting with smaller $\epsilon$ gives

$$\|B_r F\|_2^2\ll_\epsilon \frac{T^\epsilon}{Tr}(1+r\Delta)^{-2},\qquad
\|r\partial_r B_r F\|_2^2\ll_\epsilon \frac{T^\epsilon}{Tr}.$$

For $v(r,x)=B_rF(x)$, the supremum of $|v|^2$ is at most its value at $R$ plus twice the integral of $|v||r\partial_r v|$ against $dr/r$. Apply Cauchy–Schwarz in $x$ inside the integral, then integrate the resulting $1/r$ decay against $dr/r$. We obtain

$$\int_X\sup_{R\le r\le1}|B_r F(x)|^2\,d\mu(x)\ll_\epsilon\frac{T^\epsilon}{TR(1+R\Delta)}.$$

**3. All mixtures.** The squared operator norm is at most the sum of the squares of the entries. In each row group the other frequencies by distance from $t_i$ in steps of $1/R$. Each group contains at most $2m_R$ terms. Summing their harmonic weights costs $O(m_R\log(2+TR))$ per row. Absorb the logarithm once again. This proves the asserted estimate under the stated input.

## Attempts to break it

- **Every location?** No. High in the cusp all these waves decay exponentially at fixed frequency, uniformly on disks of bounded radius as their centers go to infinity. That follows directly from their Fourier expansions with decaying Bessel functions. A test at height 75 confirms very small values. Numerical truncation makes some values exactly zero, so we do not interpret their precise size.
- **Only a cusp artifact?** Restrict the second sample to heights at most two. The lowest mixture failed in 430 of 540 cases for close waves and 39 of 540 for spread waves.
- **Does spread always win?** In the second sample there were 21 positions where a spread mixture failed and the close group passed every mixture. There were 588 with the reverse outcome.
- **Did fixing the radius hide failures?** Allowing any of the five tested radii from 0.10 to 0.50 raised the second-sample failure counts to 837 and 261. A finite grid does not certify a continuum of radii.
- **Could the numerical solver have created the effect?** We rebuilt Fourier series by modular transformation, with a separate set of test heights, Hecke identities, an extended inversion test and a high-precision Bessel comparison. We discovered that the short Fourier expansion is unreliable if applied below the standard domain. We reduce first and use a longer expansion for the inversion check. Global inner products missed the identity by less than $5\times10^{-14}$. Two independent coordinate systems for integration gave the same 3,072 decisions about the least eigenvalue at radius 0.10. The largest discrepancy was under $7\times10^{-14}$ and the closest threshold was more than $0.00029$ away. These are consistency checks in floating point.

## Prior work and further checks

[Humphries, Theorem 1.17](https://arxiv.org/abs/1705.05488) gives conditional concentration in shrinking disks for a single Hecke eigenfunction at a prescribed radius. See also [Humphries on quantitative equidistribution](https://arxiv.org/abs/2512.15664) and [Chatzakos, Frot and Raulf on failures near exceptional locations](https://arxiv.org/abs/2007.11473). The proposed extension is the combination of an arbitrary fixed growing family, its frequency crowding, and simultaneous sharp radii. It uses established triple-product and spectral methods. A targeted literature search cannot establish priority.

The download includes frequency seeds and parities from the [LMFDB Maass data](https://www.lmfdb.org/api/maass_rigor/?level=i1&_format=json), our reconstructed coefficients, detector outputs, cross-checks and code. An independent reconstruction of the off-diagonal bound and a larger survey with many wave sets would be the most useful checks.
