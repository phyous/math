## Adversarial audit, 31 December 2026

The source is [Meunson and Deesuwan, arXiv:2606.31205v1](https://arxiv.org/pdf/2606.31205v1), Eqs. (29)–(32), (193), (201), Fig. 1 and §VIII.C. The channel at flip probability 0.7 preserves commutation. The input floor equals half the regularizer, the inputs genuinely fail to commute, the output support condition is automatic, and the two scores use opposite input orders. Discarding the sign in the definition of Q would reverse its test. Direct exponentiation by a series reproduces the finite example, and the proof avoids a machine-precision sign decision. The examples do not contradict any claim about the actual random samples.

I checked arXiv metadata for the source ID, relative surprisal, cumulant-based quantum Rényi measures, Golden–Thompson, commutativity preservation and pure outputs. I also checked recent research indexes including EDGE, World Research and public problem records, queried Zenodo and DataCite by title and ID, and checked Crossref. The 2025 paper [DOI 10.1088/1742-6596/3168/1/012014](https://doi.org/10.1088/1742-6596/3168/1/012014) predates the question. Its abstract and the account in §VIII.C of the primary paper were available. I could not retrieve its full text from the publisher. I found no earlier answer to Conjecture 15 or the unbounded-gain classification. Priority remains provisional, especially for individual numerical violations away from order one.

[Braun et al., §IV.B](https://arxiv.org/pdf/1306.0495v2) already classify qubit channels by pure outputs. [Hu et al., discussion of Theorem 1](https://arxiv.org/pdf/1112.3141v2) give the commutativity criterion. The added claim is the link to unbounded score increases and their sharp leading scale. The fourth-order determinant case is needed for amplitude damping. The quadratic off-diagonal case occurs even for a channel that measures and then prepares one of two noncommuting states. The direct checks include both cases. The constants in the lower bounds depend on the fixed channel and order. No fixed-cutoff optimum or uniform statement at order one is asserted.

## Separate computational check

[challenge.py](challenge.py)

Recompute the scores via spectral projections in decimal arithmetic. The additional ball-arithmetic calculation checks a moderate example and the direction of the changes in the table. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
