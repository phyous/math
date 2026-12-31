# Review of the batch and noise thresholds

The starting point was [Ullrich, Remark 6](https://arxiv.org/abs/2610.33781). A search beyond arXiv found [Wang](https://doi.org/10.5281/zenodo.25249810) on 16 December. Sections 5 and A already give the scalar counts for the ball and the genus formulation. Theorem 3 of that paper protects antipodal separation at a noise scale proportional to the inverse square root of the dimension. The present comparison concerns uniform improvement for the ball. The scalar observation count is used as a baseline. The new questions concern simultaneous batches and how the strict improvement threshold depends on the excess number of available sign histories over the dimension.

I compared [Krieg et al.](https://arxiv.org/abs/2510.23213), [Gao and Gao](https://arxiv.org/abs/2612.22873), and the covering inequalities of [Schejter](https://hexagonmath.org/abs/2612.02491) and [Liu](https://hexagonmath.org/abs/2612.04835). An independent derivation of the latter inequality turned up the same boundary simplex averaging argument, so these results are credited and used as inputs. The priority search included DataCite, arXiv and recent research archives for the source identifiers, adaptive continuous and Lipschitz measurements, antipodal separation, noise and precision. Parallel-query results under different terminology may remain.

**Points challenged.** A discontinuous dependence on real past replies is allowed. The lower bound uses the identical previous response on a whole compact symmetric fiber. Maximal-coordinate regions of the same color cannot touch, even on a subdivided face. A positive answer at a saturated negative reading is impossible for an error bound strictly less than one. The sufficiency proof uses arbitrary sensitivity until Theorem 2. There a positive part can be zero at a negative score, so reconstruction uses the guaranteed bound only near the boundary and a separate interior estimate. For the impossibility result the center of the uncertainty ball is inside the unit ball. A query depending on earlier signs can be copied step by step for any other input in that ball. The leaf argument would lose its force with an exact final real answer.

The replay keeps all signs whose contaminated values can cross zero, with a small floating-point allowance to retain near-ties. It includes the limiting change in feasible query count. Lean covers rational versions of the finite comparisons. No finite example verifies the universal genus or sphere covering statements.

## Separate adversarial check

A second review compared the earlier scalar statements, the two covering bounds and the batch argument, including ties, compact fibers and possible zero outputs. Wang's comparison of two norms already gives a sequential strategy for antipodal separation. The covering argument here needs a common reconstruction for **all** inputs allowing a history. The perturbation can be a closed ball at the interior point, since the same path can be chosen at ties. Repeated output directions and the empty list have been addressed explicitly. A second program in `leaves.py` tests bad outputs from the leaf up, independently of the forward simulation. It does not establish the continuum result.

## Separate computational check

[challenge.py](challenge.py)

Optimize finite decision trees to look for a sign query reaching a forbidden leaf. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
