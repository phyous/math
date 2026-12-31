## Adversarial review

* [Hsieh and Liang](https://arxiv.org/abs/2604.26349v1) ask in §5 for a lower bound on the robustness of strictly 1-consistent algorithms. The [Google DeepMind formalization](https://github.com/google-deepmind/formal-papers-2026/tree/f9d1bd914e884d4f49573abc7aa3f2ba82fec413/arxiv/2604.26349) already challenges their specific switching algorithm, including its use of prefix comparisons, and proves bounded-value repairs. We claim neither that counterexample nor a new critique of the original proof. Our result is the sharp lower bound for all policies, a matching construction and a sharp additive envelope. Targeted GitHub and Crossref searches did not identify a competing solution.
* The lower bound uses indistinguishable first batches and holds also for randomization because exact consistency forces an optimal first action almost surely. Both rewards diverge under scaling. No such divergence is inferred with a fixed value ceiling.
* Challenged a switch inside a batch, a shorter-than-forecast batch, shrinking capacity near a hard deadline and an old backlog. The policy retains the most valuable packets through the whole matching batch before purging surplus. It never retrieves an evicted packet. The convention allowing end-of-arrivals discards is explicit and matches the formalization.
* Replayed 1,048,576 forecast/actual pairs against independent exhaustive post-admission subqueue optimization. Included both endings and the lower-bound examples for two to seven places. Lean checks only the stated inequalities. Full correctness also depends on the busy-block replacement and saturation arguments.
* The policy drops all reliance on the forecast after one disagreement. A good output-based error metric or a smoothness tradeoff would require additional work.


## Additional check before inclusion

We checked §5 and Definition 4 of the source and the earlier formalization’s ArrivalStep convention. The prefix exchange needs a block with a nonempty queue after each earlier service. Saturation protects a run of full-value-threshold services even with a shrinking hard-stop capacity. The proof permits discarding residents at the end of the arrival list. It gives no smoothness guarantee.
