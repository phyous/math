# Internal review · 30 December 2026

**Decision** · Candidate sharp worst-case bound for ordered indivisible goods or tasks, when only the divider is two-valued.

**Literature checks** · [Bilò et al.](https://arxiv.org/abs/1808.09406) and [Sun and Li](https://www.ijcai.org/proceedings/2026/0393.pdf) give connected EF1 results. Removing a single well-chosen item is weaker than allowing any item. [Davidiuk et al.](https://doi.org/10.1613/jair.1.22553) study EFX with two types, without the fixed physical order and adjacency cost here. [Alijani et al.](https://doi.org/10.1609/aaai.v31i1.10584) study cuts of a divisible cake. Searches on EFX, connected allocations, fragmentation and cuts did not surface this exact threshold. Prior work in discrete necklace splitting or dissimilar terminology could still overlap.

**Adversarial cases** · Simply halving each color count is inadequate for positive unequal weights. The corrected target puts fewer light items in the high-item majority. Returning isolated light items from an interval can incur two cuts each. The proof explicitly removes the extra cut at the original join when the rounded weight ratio is odd. Half-integral ratios test both sides of the ceiling. The alternating lower examples force a high-only majority even when the two people have identical preferences.

**Verification** · The construction checks 18,414 ordered inputs. An independent exhaustive search over all assignments for each of 7,154 small instances confirms both cut bounds. Lean checks the arithmetic core. Arbitrary binary-valued divider order is allowed, but allowing a third positive magnitude or zero would change the hypotheses.


## Additional check before inclusion

We checked the only possible extra handover when the rounded ratio is odd. The high-to-high gap surrounding the artificial join contains at most one low job, which lets a minimum arc end at the join. We also checked the lower example for a nonintegral ratio and for equal unit jobs. The closing boundary on a two-item circle is counted separately.

## Reassessment · 31 December 2026

The exact cut count is for a specific ordered division problem introduced here. The general existence method is due to Plaut and Roughgarden. A necklace-splitting theorem already gives a closely related bound.

We also give a bound of twice the rounded-up price ratio minus two, for arbitrary intermediate values when the ratio exceeds one. The construction was checked on 349,524 short lists and 3,600 longer or more varied cases.
