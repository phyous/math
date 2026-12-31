## Adversarial review

* Checked the [2024 source](https://arxiv.org/abs/2407.16323v2) at §§3.1, 6.2–6.4 and the precise question on p. 12. The pseudocode's drone pointer should be bounded by the number of drones, as in the eligibility rule in the accompanying prose. Our theorem uses that rule. The [publisher abstract of Kovács](https://doi.org/10.1007/s00453-008-9224-9) gives the exact same constant under unrestricted eligibility. The rounded figure 1.58 in the later manuscript could mislead a comparison. We claim the extension only.
* Searched Crossref, zbMATH and GitHub for LPT on uniform machines, the source paper and the drone warehouse problem. The GitHub problem list in JoshWright22/tcs-conjectures and the uniform scheduling note in tamnd/algorithm cover the unrestricted problem. We did not find a competing extension. A newer proof, or a prior proof already valid under expanding eligibility, could affect priority.
* Stress-tested the exact thresholds. A pivot at a repeated length splits the list by index. It is eligible on the machine owning an earlier job in the optimum, even if that machine is never LPT's choice. Light jobs of length exactly $h$ need no deadline guarantee. The case without a pivot uses the half-integer surcharge for *every* nonintegral job, including jobs above two.
* Ran an exhaustive state search over 41,496 finite test inputs with every tie resolution. The branch of the proof allowing overcharged jobs also has two exceptional local weights, verified along with the regular comparison in Lean. The theorem concerns expanding eligibility. A strict, untied two-job counterexample with shrinking eligibility exceeds the claimed bound. A single-machine inequality reaches the proposed constant in a limit and does not prove global sharpness.
* The result improves the provable ceiling for the same algorithm. There is no measured speedup or assumption that a real drone recharges instantly.


## Additional check before inclusion

We verified Question 2 on p. 12 of the second version of the drone paper. We checked the half-integer rounding when two trips tie at the pivot and recomputed the two small-weight exceptions to inequality (8). The bound recovers the unrestricted constant under expanding eligibility. A matching lower example is still missing.
