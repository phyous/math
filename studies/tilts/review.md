## Claim and scope

Every length $N=2^n$ admits an exact depth-two integer circuit with at most a constant times $N^{1.377017273549}$ wires. The exponent concerns the sum of the two nonzero counts. There is no gate-width limit, efficient-construction promise or claim about elapsed time. Two lower bounds locate the limits of two scoring formulas. They are not lower bounds on the wire count of general circuits.

## Comparison and credit

Checked January 1, 2027. The [race](https://bigospeedrun.com/other/walsh-hadamard-depth-two) lists [Lixi Ye's December 31 revision](https://arxiv.org/abs/2612.27217v2), Theorem 18.14. Our program recovers the central term of (18.17) between 0.377857665035446 and 0.377857665035447. The source adds an arbitrarily small exponent loss. The listed upper bound is 1.377858 after rounding up. Our improvement of about 0.00084039 is small. The stronger conclusion for further research is that tuning either formula even to unlimited precision cannot materially improve its score.

Ye already supplies the nested covers, nearly straight path, marginal price curve, volume accounting and suggestion of a menu of paths. [New Perspectives on Depth-2 Linear Circuits](https://arxiv.org/abs/2612.05835v1), Appendix A.12, already gives query-conditioned routing and (A.28) for partial match. We apply it to the Walsh matrix, choose a schedule of exit speeds and give global certificates over the continuous path and price choices in both estimates. In particular the second result does not contradict the first limit. It changes the column's routing rule.

The comparison included [Iizumi's dictionary construction](https://doi.org/10.5281/zenodo.25220519), the [earlier circuit result for Kronecker powers](https://doi.org/10.1137/1.9781611977554.ch160) and a search for later results by title, formula, exponents, query-conditioned routing and the arXiv identifiers. We checked Crossref, DataCite, arXiv, public repositories, issues and the race board. This search can miss a concurrent result.

## Attempts to disprove it

A separate reader, given the source and target question, obtained the central curve and the need for two tilt intervals before reading our construction. A second independent check examined how blocks of different ambient length could possibly cover the same argument of a convex function. The answer is to match the length **after** extraction, separately on each circuit. The minimum of convex functions need not be convex. Every interpolation is on one fixed circuit. The two interval endpoints need strict slack because the cost of extraction is sublinear but positive.

We then gave the first reader the question of transfer from partial match, with the new schedule withheld. The independent derivation also found the straight line, reciprocal weights and limiting exponent near 1.377017273549. In this transfer each owner may depend on the column and monomial. The core depends only on the row and the preceding root. There must be exactly one successful history for each contained monomial, and the right support is counted by distinct histories even when many monomials reach the same gate. The proof now includes the ownership, averaging and both orbit repairs. It also proves the required forms of extraction and rebalancing directly.

For the lower bounds we checked separately the direction of the entropy relaxation, the saturated boundary in §5 and the use of one dual price per rectangle in §9. Allowing an unconstrained abscissa beyond one weakens the lower bound and is safe. The second certificate crosses an active constraint without interpolating a maximum. The ordinary and conditioned calculations use different values of $g$.

## What ran

* [Direct calculation](check.py) and [conditioned calculation](conditioned.py) use 128-bit Arb intervals. The central conditioned score lies between 0.37701727354877231 and 0.37701727354877233. The upper exponent in the paper has more than $2.27\cdot10^{-13}$ slack.
* [Independent rational calculation](challenge.py) and [integer calculation](replica.py) give the same comparisons by different arithmetic. The latter yields an upper endpoint below 0.377017273548772320 for the center. It bounds the score at the join by 0.376642939853686267 using groups of heights. The outer path at $19/40$ uses the same 20-step formula as in the paper.
* [Ordinary limit](barrier.py) certified 2,204 rectangles and discarded 1,493 outside the relevant region. The conditioned limit used 937 rectangles and 128 additional edge intervals. Both terminated at depth 21.
* All [34 deliberately incorrect changes](mutations.json) were detected at the specified comparisons. Eighteen target headline bounds. They include changing either side by a trillionth, halving the final schedule, forcing the two speeds to agree and returning to the original join. A two-step outer path also passed the loose exponent test but changed the tabulated values. It is tested as a change to the table only.
* Lean checks twelve auxiliary results. In particular `StudyTilts.twoSpeed` proves the scalar product inequality for the split in §9, `StudyTilts.box` combines the two chord bounds, and `StudyTilts.childPotential` handles the completion of the square in §10. No formal circuit theorem is claimed. The combinatorics, analytic reduction and interval comparisons require separate review.

The checks are internal. No external referee decision is implied.

### Competition entry

We submitted [Theorem 3 to Big O Speedrun](https://github.com/bigospeedrun/site/issues/45) on January 1, 2027 at 17:27 UTC for the depth-two Walsh–Hadamard table. The submission links to the [original paper](https://github.com/phyous/math/blob/82b65fb25c310c53010130a58a14c2295ba2e6e4/docs/papers/tilts.pdf) and requests a claimed entry. [The organizers listed the result](https://github.com/bigospeedrun/site/issues/45#issuecomment-8287172774) at 1.377018 after rounding up. They checked the statement and scope. The proof remains a written claim.
