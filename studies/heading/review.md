## Adversarial review

Bordenave and Mathien [2, §1] already contrast mixing of positions with exact preservation of joint total variation by deterministic geodesic flow. Golubev and Kamber [1] supply the scalar spectral estimate. Our earlier flight study [3] treats positions only. Here an observation channel sits between those two extreme experiments. Even without a single turn, one error distribution separates the total variation and squared-error thresholds. We then address the distinct problem of hiding the last-turn time from a direction-sensitive observer.

ArXiv, Crossref and GitHub searches covered geodesic cutoff, the authors and identifiers of [1, 2], angular noise, Rényi entropy, fractal directions, Pareto flights, coarse graining and renewal aging. Related work includes the entropy criteria for Markov chains [6, 7], Basrak's joint renewal limit [4], Orsingher et al. [8], Gnetov and Konakov on scaled walks (arXiv:2512.04667) and Vergara on fractional diffusion (arXiv:2611.09890). None of the results we found gives this cell-probability bound for measured phase points. Different terminology for coarse observations of homogeneous flows remains a priority risk. No general entropy principle or renewal limit is claimed as new.

- Exact direction is a negative control. In deterministic motion the full distance to equilibrium is preserved for all times. A proof treating angular uncertainty as a new isotropic direction at departure would predict the wrong outcome. The reverse-trace bound and the two-frame correlation include the endpoint rotation explicitly.
- A large second moment alone cannot prove a total variation lower bound. The proof uses separate acceptance sets for high-probability cells. For the biased digits, at 2.7 times log area the variation tends to zero while the second moment diverges.
- In the renewal model, telling the observer the elapsed time since the last turn would make the lower bound easier. Instead the acceptance event tries every relevant age interval. Its total equilibrium volume stays small. Conditioning on all lengths is used only for the upper bound. Paths with no turns remain singular.
- The limiting turn count and last-turn time are dependent. Independent substitution predicts 0.308538 at the tested precision edge. The joint distribution gives 0.190391 and a direct cosine-law simulation at log area 65,536 gave 0.189575. The numerical replay measures the random scores, geometry and spectral kernel. It does not simulate total variation on huge quotients.
- The upper bound needs a spectral hypothesis. The proposed release is used conditionally on the stated arithmetic family. The external theorem and the analytic arguments have no full Lean proof in this package.


## Additional check before inclusion

We checked the spherical averaging estimate against Golubev and Kamber, Proposition 1.4. We recomputed the interpolation exponents, the mixed renewal normalization and the limiting probability with a hidden last-turn time. The no-turn observation theorem, different entropy thresholds and noisy direction channel address a different question from the position-only flight study. The numerical experiment samples the score in the probability bounds.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper again and agree on its value. One checked the bound with an unknown last-turn time, equation (8), which earlier readers had left open. The acceptance sets add up as stated, and the loss from smoothing cancels the gain in cell mass. No gap was found and no earlier result on a noisy heading was found.

What changed. The two thresholds, 2.47 and 2.95, come from an error law built to separate the two tests. The abstract and the public text now say so. They also say that the spectral bound is Selberg's conjecture for the named family of surfaces. The paper now records what is known without it. Booker, Lee and Strömbergsson prove the bound up to level 880, so the finite inequalities hold for the surfaces of our family up to that level. The limits for large area stay conditional. The link to the companion flight study now points to the first edition, because that study is not in this one.

Still open. One review outlined a route to the limits for a fixed starting point that uses Selberg's proved bound of 3/16 and a lattice count. It is not in the paper and nothing here relies on it.
