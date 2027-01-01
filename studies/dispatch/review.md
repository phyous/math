## Adversarial review

* Checked the [2024 source](https://arxiv.org/abs/2407.16323v2) at §§3.1, 6.2–6.4 and the precise question on p. 12. The pseudocode's drone pointer should be bounded by the number of drones, as in the eligibility rule in the accompanying prose. Our theorem uses that rule. The [publisher abstract of Kovács](https://doi.org/10.1007/s00453-008-9224-9) gives the exact same constant under unrestricted eligibility. The rounded figure 1.58 in the later manuscript could mislead a comparison. We claim the extension only.
* Searched Crossref, zbMATH and GitHub for LPT on uniform machines, the source paper and the drone warehouse problem. The GitHub problem list in JoshWright22/tcs-conjectures and the uniform scheduling note in tamnd/algorithm cover the unrestricted problem. We did not find a competing extension. A newer proof, or a prior proof already valid under expanding eligibility, could affect priority.
* Stress-tested the exact thresholds. A pivot at a repeated length splits the list by index. It is eligible on the machine owning an earlier job in the optimum, even if that machine is never LPT's choice. Light jobs of length exactly $h$ need no deadline guarantee. The case without a pivot uses the half-integer surcharge for *every* nonintegral job, including jobs above two.
* Ran an exhaustive state search over 41,496 finite test inputs with every tie resolution. The branch of the proof allowing overcharged jobs also has two exceptional local weights, verified along with the regular comparison in Lean. The theorem concerns expanding eligibility. A strict, untied two-job counterexample with shrinking eligibility exceeds the claimed bound. A single-machine inequality reaches the proposed constant in a limit and does not prove global sharpness.
* The result improves the provable ceiling for the same algorithm. There is no measured speedup or assumption that a real drone recharges instantly.


## Additional check before inclusion

We verified Question 2 on p. 12 of the second version of the drone paper. We checked the half-integer rounding when two trips tie at the pivot and recomputed the two small-weight exceptions to inequality (8). The bound recovers the unrestricted constant under expanding eligibility. A matching lower example is still missing.

## Second review, 31 December 2026

Two AI-assisted reviews checked the paper again. One rederived every constant and case, including the two exceptional weights. The other checked the overcharged comparison by exact computation. The adjudication confirmed the identities in (2) and the step (8) in exact algebra. None of them found a gap in the proof.

**What it found** · The abstract did not say plainly enough that the constant is not new. Kovács proved $1+1/\sqrt3$ in 2010 for machines without eligibility restrictions. The paper also missed the journal version of the drone paper, published online on 9 December 2025, and earlier work on other algorithms for nested eligible sets.

**What changed** · The abstract and the public summary now credit Kovács for the constant and claim only that it survives expanding eligibility. We cite the [journal version](https://doi.org/10.1145/3749847), whose abstract still states the golden-ratio factor for this rule. We also cite [Epstein and Levin](https://doi.org/10.1016/j.ijpe.2011.04.024) and [Leung and Ng](https://doi.org/10.1016/j.ejor.2017.01.013). Their algorithms have better guarantees than LPT. Leung and Ng assume that machines able to do more jobs are at least as fast, which our model does not. No mathematical statement changed.

**Still open** · The exact ratio of the rule lies between 1.54 and 1.5774 in both models. We read only the abstracts of the journal version, of Epstein and Levin, and of Kovács.

## Prior work recheck, 1 January 2027

Sorting by range places the drone problem within Li and Liu's inclusive eligibility model. Their trial algorithm and Leung and Ng's earlier priority rule differ from the LPT schedule. The paper now gives a hand-checkable failure of each trial implication at the optimum. Neither failure affects the charge argument for LPT. The extension of Kovács's constant is a narrower contribution than a new approximation factor for the whole machine problem.

## False variants and limits, January 1, 2027

The earlier three-machine sweep never exceeded $4/3$. A new exact replay realizes ratios approaching $3/2$ with common eligibility, catching the false replacements $4/3$ and $1.49$. Separate rational tests exercise the heavy rounding boundaries and the regular part of the overcharge comparison. The chain is a check inspired by the classical lower-bound examples. It gives neither a new lower bound nor a global optimality certificate. In particular the numerical test does not reach 1.54.

From the repository root, run `python3 scripts/mutations.py dispatch` to test the [deliberate changes](mutations.json) on disposable copies.
