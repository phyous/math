## Author’s adversarial check, 31 December 2026

[Kizilkaya and Kempe](https://arxiv.org/pdf/2507.17981v1#page=12), Theorems 5–8 and Appendix B, establish key percentile and maximum bounds. Their unbounded construction uses k+1 candidates. Their factor-five lower bound selects a candidate count depending on the percentile. The [December treatment](https://arxiv.org/pdf/2612.20914v1#page=2), §1, explicitly identifies the fixed-count interval of the general deterministic lower bound. Its randomized lotteries and [the recent finite-candidate improvement](https://doi.org/10.5281/zenodo.25833411) optimize a different objective. [Rossi](https://arxiv.org/pdf/2610.26535v1#page=7) introduced the positional model. The [November solution](https://doi.org/10.5281/zenodo.24536065) and [December equality result](https://doi.org/10.5281/zenodo.24710749) concern total cost. Zenodo comparisons used the public abstracts.

The specific result at issue is the exact percentile threshold pair for the full positional veto core, holding the number of candidates fixed. Searches included article IDs, veto core, approval veto, percentile distortion, and metric distortion across arXiv, Crossref, DataCite including Zenodo, recent AI publication indexes and two public formalization collections. No equivalent classification surfaced. A miss does not establish priority.

I challenged the strict endpoint convention, support infima with irrational scores, ballots placing the winner last, two candidates, zero last score, a vanishing fivefold interval and the maximum at a zero support floor. The two constraints are necessary for arbitrary profiles. Their sufficiency is used only for the constructed rotated profiles. A single near voter preferring the winner gives the threefold upper bound. Near the second threshold, a separate last-place group makes the fivefold metric possible. Taking the crossing fraction itself would violate the strict condition on the number of near voters.

The checks compute the full capacity cuts and distances independently of the two inequalities. The nine-voter example itself falls to ratio one at seven ninths. A different profile supplies the sharp threefold lower bound there. Lean covers four algebraic steps. Neither the finite replay nor this audit substitutes for independent review of the coherent metric construction and the proof over all real scores.

## Separate computational check

[challenge.py](challenge.py)

Minimize pairwise support in the core with a separate linear program over ballots and recipients. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
