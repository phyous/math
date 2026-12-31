# Internal adversarial review

The exact homogeneous path capacity and the weighted spider question are in [Abdoli Masinan et al., Appendix B and §5](https://arxiv.org/abs/2612.02839). [Yu, §5](https://arxiv.org/abs/2612.24508) explicitly leaves the spider case open after refuting the full conjecture. The ordinary result and sharper arm-specific thresholds are established by [Bonato and Lidbetter](https://arxiv.org/abs/1707.09968) and [Tan and Teh](https://arxiv.org/abs/1910.04399). We checked related work on multiple-source burning and weighted graph burning. Contemporary preprints could change priority.

- Simply matching the largest remaining slot to each longest tail can fail. The proof bounds every shortfall and proves enough spare slots unless shifting the hub is necessary for this allocation. The replay exercises both cases.
- Every arm partition of sizes 2 through 24 and each delay bound up to the size were tested with an independent event simulator. We included 1,500 mixed-delay runs and an exhaustive neighborhood test on Yu's 20-vertex four-hub counterexample.
- Lean checks the core inequalities including all equality cases. The reduction to homogeneous covers and placement are written proofs. The theorem gives a sufficient deadline. It makes no claim that an arbitrary weighted spider takes that long.


## Additional check before inclusion

We checked the question in section 5 of Abdoli Masinan and coauthors and the later four-hub counterexample in Yu. We verified the rounding convention at exact multiples of the delay, the tail count in both shortfall cases and the shifted placement needed at equality. A worst-case path attains the bound.
