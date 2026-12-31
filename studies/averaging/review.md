# Internal review · 30 December 2026

**Decision** · Candidate general deletion theorem with an exact consequence for averaging and a contrasting round model. The unprotected call bound is prior work.

**Prior art** · [Shi et al., Theorem 1](https://arxiv.org/abs/1206.0992) give the unrestricted symmetric gossip minimum in node updates. Their two updates are one call here. [Falsone et al.](https://arxiv.org/abs/1608.08358) allow different weights on a ring. The indexed abstracts for [Hóu and Shigeno](https://doi.org/10.1002/net.20259) and [Oróstica and Núñez](https://doi.org/10.1109/ACCESS.2018.2886130) concern message dissemination and robustness in a network testbed, respectively. A similar rank-one argument might appear under terminology outside distributed averaging. No worldwide priority claim.

**Attacks** · A missed call earlier in a word can change the effect of later calls. The proof uses the intact prefix only to establish an equality of suffix maps valid on every input. It then removes marked calls backwards. Higher-rank failures genuinely behave differently. A three-round schedule on four agents survives loss of any one whole matching but fails for two single-pair omissions. Repeating a successful word gives the matching upper bound because every allowed call preserves both sum and consensus.

**Tests** · Exhaustive dyadic replay on four agents covered every ordered word through length eight, and every robust length-eight word split into two exact words. The eight-agent two-failure checks cover 667 call patterns and 22 whole-round patterns. Lean proves the deletion argument for arbitrary words under the explicit local condition. Approximate or adaptive protocols have different guarantees.


## Additional check before inclusion

We checked the order of removals in the splitting lemma. An intact prefix is used only to prove a suffix identity on all inputs. Removing the selected calls in reverse preserves the suffix despite earlier faults. The intact-copy upper bound needs preservation of the global sum and fixation of the mean. A whole-round failure has higher rank, explaining why that proof does not apply.


## Second review, 31 December 2026

Two AI-assisted reviews accepted the deletion lemma. One checked the ten-line proof by hand, the other compiled an independent Lean development that proves the lemma for arbitrary one-direction actions and arbitrary targets and the exact $f+1$ cost law on any finite allowed graph with nonnegative edge costs. Neither review found prior art for the lemma in gossip, consensus, Kaczmarz or matrix-word vocabularies, including a sweep of 2026 deposits. Both made the same criticism, which the paper's own limits section already concedes: the model is self-posed, and the doubling applies only to silent loss with a fixed schedule, no feedback, no retries and no memory beyond the single value. If a pair could notice a miss and try again, one extra call would replace the doubling for a single miss. A scheme that stores more than one value needs its own analysis.

What changed here. The abstract now states the failure model in full and credits Shi, Li, Johansson and Johansson (2016) by name for the fault-free minimum $nk/2$ that the factor $f+1$ multiplies. The public summary states the model as well. A last check restored the sentence order in the abstract, so that the claim about total call cost again refers to the factor $f+1$. It also removed a statement that any acknowledgement or running sum avoids the doubling, which is not proved here. No mathematical claim changed.

Still open. The mixed model of lost rounds together with lost calls is not in this paper. One review reported that $g$ lost rounds and $f$ lost calls need $(f+1)k+g$ rounds for $g\le1$ and strictly more for $g\ge2$, which we have not checked and do not claim here. Retry feedback, auxiliary state and approximate answers remain outside the model.
