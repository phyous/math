# Adversarial review

## Priority and dependencies

* [Sharma and Cutler](https://arxiv.org/abs/1803.00650) use observability hypotheses and discuss Doppler examples after Corollary 5. [Mancini, Leykin and Christian](https://arxiv.org/abs/2308.05223) use multiple receivers with polynomial equations at an epoch. The paper also cites [Christian et al. 2022](https://doi.org/10.2514/6.2022-1000) as an important Doppler-only predecessor. We could verify its bibliographic record but could not inspect that full paper. Earlier methods or an earlier identifiability result may exist. Searches included Doppler-only and single-station orbit determination, range-rate observability, identifiability, Kepler anomalies and public working repositories.
* [Jaoui and Kirby](https://arxiv.org/abs/2510.26248), Corollary 5.13, treat functions solving the same equation $w-\sin w=z$. We use the proven [power-series Ax theorem](https://arxiv.org/abs/1204.0498) to handle distinct elliptic eccentricities and mean motions with extra rotating-station exponentials. No numerical or unproved transcendence claim is involved.
* The general almost-everywhere finite experiment argument is due to [Sontag](https://arxiv.org/abs/math/0111135). We apply it after global and infinitesimal uniqueness. Normalizing out one gain and the common drift reduces the paired parameter count. We make no minimality claim for 19.

## Falsification attempts

* An additive offset can appear after integrating a Doppler curve. We retain it through two squarings, prove the eccentric anomalies and spins agree, then remove it by the simple pole in the independent station variable. Using the pole before resolving commensurate spins would be unsafe.
* At equal orbital and station periods the phase variables might appear linked. The eccentric anomaly contains a nonzero periodic correction. Ax gives independence even here. For a separate test, Newton’s ODE and its Cartesian variational equations give nonzero exact rational six- and ten-parameter jet determinants at exact synchronism.
* A pure circle can defeat the theorem with two different masses. An equatorial station leaves a reflection ambiguity and a polar one leaves a rotation ambiguity. The replay reproduces the first two and breaks them under perturbation.
* A full-rank numerical fit would establish no global result. The argument treats arbitrary competitors, with analyticity extending an exact arc. The short-arc limit actually predicts poor conditioning. An observation interval obscured by the planet, realistic propagation and non-Kepler accelerations are outside the model. No applied accuracy or observational verification is claimed.

## Replay

Run **python3 check.py**. Lean checks the distance elimination identity, the parity obstruction for pole orders, the two extremum-ratio identities, gain elimination from harmonic coefficients and exact example geometry. The functional transcendence input, differential analysis, analytic sampling arguments and numerical ODE variations are separate.


## Additional check before inclusion

We verified the analytic version of Ax’s theorem against Corollary B of Kuhlmann, Matusinski and Shkop. Keeping the distance offset until the two spin frequencies match prevents a false square-root obstruction. We checked the dimension count after removing the common gain and drift. The 19 readings suffice with a constant offset. The ninth power is a short-interval local sensitivity result.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper independently and an adjudication compared them. Both find the proof sound. The adjudication rederived the three global steps and the count of $18+m$ parameters for a pair of states. No earlier identifiability theorem was found. The searches turned up fitting procedures for one station, such as [Coyle and Pernicka 2001](https://doi.org/10.1007/BF03546325). The result settles what an ideal record can determine. It changes nothing in tracking practice.

What changed in the paper:

- The first version made no minimality claim for 19. A new section shows that 18 readings are not enough. It gives two explicit orbits, 18 times at which their readings coincide and a nonzero determinant, so an open set of 18-time schedules is ambiguous. We recomputed the coincidences and determinants with two separate programs for this revision. The same calculation covers $m=1,2$ and shows that 13 cannot be lowered to 12 in the calibrated case.
- The paper now states and proves that one reading per station rotation always leaves a reflected twin orbit, unless the orbit lies in one plane. It follows that no evenly spaced schedule separates all states of the model.
- Coyle and Pernicka are cited for the single-station problem, from their published abstract.

Still open: the smallest count for larger $m$ and for each fixed station latitude, any statement for noisy data, and independent expert review. We still could not read the full text of [Christian et al. 2022](https://doi.org/10.2514/6.2022-1000), so an earlier overlap there cannot be excluded.
