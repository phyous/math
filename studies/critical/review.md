# Adversarial review and evidence

The target is the open comparison in [Ruyao Wang, §9](https://doi.org/10.5281/zenodo.25249810), dated 16 December 2026. Wang's Theorem 5 and Eqs. (24)–(25) provide the fixed-query asymptotic and the adaptive lower bound. The new content is an adaptive sign procedure and two estimates on its growth. The problem fixes the recovery accuracy. It differs from asking for the first strict improvement with as few signs as possible. Both impose a bound on sensitivity.

**Prior work.** I checked Wang's full manuscript and the formulations of [Krieg et al.](https://arxiv.org/abs/2510.23213) and [Gao and Gao](https://arxiv.org/abs/2612.22873). General continuous measurements can have arbitrarily large Lipschitz constants. Their rates do not transfer directly. I checked the halfspace form of the partition theorem in [Lehec, Theorem 3 and Propositions 4–5](https://arxiv.org/abs/1011.2123) and the point and hyperplane separation problem in [Roldán-Pensado and Soberón, §2](https://arxiv.org/abs/1112.5737). The use of zonoid trimmed regions is credited in the paper. Priority searches used article and author identifiers, adaptive continuous queries, adversarial noise, antipodal separation, the critical ratio and Yao–Yao partitions in arXiv, DataCite, Hexagon and recent preprint lists. They do not establish priority.

**What had to survive review.**

1. For atomic measures an equipartition into indivisible groups can fail. Thickening the atoms, retaining supporting labels and allowing overlap gives the actual halfspace property used. Lifting to the paraboloid costs an extra factor of two in the number of groups.
2. At the critical noise the mean squared distance for independent samples can be exactly the separation threshold. Opposite tilts buy a strict inverse-polynomial margin. Projection to the leading eigenvectors preserves enough variance because the required noise radius scales with the square root of the dimension fraction.
3. It is essential to weight sets that require large enclosing balls. Removing isolated candidates with large total count can leave all such obstructions in place. The two-dimensional replay includes clouds in which pairs alone cannot detect failure.
4. The tree is fixed once a sign history is given. The net input can follow the same history with slightly more noise, including when the answer is exactly at zero. The algorithm needs no knowledge of which net point is responsible.
5. The proof for smaller ratios needs centering of the tilted direction, the negative pairing of the auxiliary direction, and the band cost for an independent direction. The density tilt is bounded by $4/R$ since inputs can be distance two from the mean. The individual weighted cap estimate holds for every direction before averaging. The band argument only uses a uniform derivative bound when its latitude is bounded away from one.

The first internal derivation treated two separate cases according to the radius distribution. A separate review derived the opposite tilts and the trimmed-region estimate. The independent numerical implementation uses finite symmetric direction sets to challenge the support estimate. Lean and the finite games do not check the continuous partition theorem or all possible input laws.

A second adversarial check used the witness mixture and a separate shell argument on the lift, then checked the improved tilt and band proofs. Each distinct step matters. Both sides of the halfspace split have to have positive mass **with a common margin**. Opposite tilts of the same law retain a nonzero separation even at the critical level. In the band argument the mean-zero unit direction has to be sampled after weighting by distance from the center. The support calculation uses neither a centrally symmetric body nor a centrally symmetric input distribution. The reviewer also checked the atomic limit and the losses as the noise tends to zero.

## Separate computational check

[challenge.py](challenge.py)

Test the sign-cube obstruction in dimensions 512, 1,024 and 2,048 and evaluate the shrinking-noise band estimate. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.

## False variants and limits, January 1, 2027

The previous alternative check repeated a calculation. Its replacement tests an obstruction on the normalized sign cube with exact rational calculations in dimensions 512, 1024 and 2048. It also evaluates the shrinking-noise directional-band estimate in logarithms. These calculations check constants and a proposed change to the deletion cost. The asymptotic and measure-partition arguments remain on paper.

From the repository root, run `python3 scripts/mutations.py critical` to test the [deliberate changes](mutations.json) on disposable copies.

## Further source check, January 1, 2027

Noiseless real answers already permit logarithmically many adaptive measurements by Krieg, Novak and Ullrich. In that setting a measurement can encode many choices at once. The scope of the claimed gain is the noisy regime near the critical radius, with the upper bound still valid when replies are reduced to signs.
