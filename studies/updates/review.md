## Reassessment · 31 December 2026

The two-gap ordering and price interval already follow from an earlier affine recursion. The remaining result reduces Markov losses to this recursion and proves a sufficient certificate against all positive integer periods and mixtures at nonnegative correlation.

The earlier independent-error formulas agree on 2,130 exact comparisons including negative correlation and flat examples. Its sufficient test for larger menus in the paragraph “Checking a constant in a larger menu” controls deviations of one sign. The completed square in this paper also handles opposite signs for shorter and longer gaps. We retain the price calculations with explicit credit. The 54% reduction is for a channel switching with probability 90% per tick. On the stated persistent examples the effect ranges from almost zero to 3.25%.

## Original checks before the priority correction

# Internal review · 30 December 2026

**Decision** · Candidate with a proof and exact controls. Independent review is outstanding.

**What would falsify it** · A lower mean at the same long-gap share, a competitor beating the optimum within a quoted price interval, or missing dependencies in the conditional-age recurrence. The paper conditions on the single failure state. A partially observed model where either state can emit an erasure does not have the requisite factorization.

**Checks** · Running `python3 check.py` gave 4,016 two-gap words, including 802 unbalanced ties in the singular case, and 124 exact price calculations. The slot-by-slot state moments agree with the period formula on the test grid. The unrestricted certificate survived 49,128 comparisons with every composition of each size through 11 for three channels at both endpoint prices and four target periods. We also verified the finite-list, centering and residual identities in Lean. Infinite convergence, physical validity and priority need separate scrutiny.

**Negative controls** · A seemingly stronger statement about every measured deadline fails. At loss probability and persistence both one half, the alternating waits minimize mean age but make a four-slot deadline less reliable than paired waits. When the channel is antipersistent with second eigenvalue minus one half and gaps two and three, every ordering ties at a fixed mix. The 54% example in the paper compares two schedules in a specified channel. It is not a typical field estimate.

**Closest work** · We checked [cyclic update scheduling](https://arxiv.org/abs/2406.15541), [channel memory](https://arxiv.org/abs/2206.12797), [Gilbert–Elliott feedback control](https://arxiv.org/abs/2012.02958) and [balanced lattice energies](https://arxiv.org/abs/2611.02429). Searches of arXiv and Crossref covered cyclic age, channel memory, scheduled packet drops, balanced sequences, price staircases and Markov scheduling. Balanced words, and plateaus in other models, are established results. We found no match for the stated Markov-channel price interval or the unrestricted square certificate in this search. Priority across all scheduling and stochastic-control literature remains open.


## Additional check before inclusion

Recomputed the age as a sum of probabilities of no successful transmission in the last j slots by running the Markov chain backward. At 440 slots the remaining single-lag probability is below 10⁻²². This calculation reproduces the 53.996% improvement and the reversal of which schedule is preferable under a deadline. The mean comparison applies to the specified channel, with equal transmission counts and energy per attempt.
