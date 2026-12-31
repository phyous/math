## Author’s adversarial check, 31 December 2026

I checked [Li and Lin](https://arxiv.org/pdf/2610.23130v1), working from their triangle-free **crossing graph** definition. Their upper bound for the blocker count is quadratic. Their construction and upper bound of two thirds on greedy survive. Their two-layer algorithm attains four fifths by maintaining a separate constraint. The result here is the linear upper bound for the blocker problem and a first constant lower guarantee I could locate for every ordinary greedy algorithm. Conjecture 5.1 asks for the sharper coefficient one. Queries included the article identifier, geometric matching, segments blocking points, triangle-free crossing and noncrossing matching in arXiv, recent AI research listings, DataCite including Zenodo, and Crossref. I found no other proof of a linear upper bound. Unindexed or differently phrased work remains possible.

My initial count missed a real obstruction. At a T corner of a triangular cell the through wall can continue through the next T corner too. Two crossing stems can both terminate on that same wall. No unused direction need exist for such a triangle. I added the further-cell count after testing this configuration. Every cell beside an erased portion reaches a base cell in the opened region, including across intervening T contacts. Counting only original cells that meet the base would lose this saving. The five-segment wedge in the replay forces this case.

Other checks targeted a separating wall that remains in two pieces, support of the far end of a cut, a newly extended tip cutting off a point from the original base, repeated straight angles, triangles with two terminal ends and the additive constant from the enclosing boundary. An intervening proper crossing cannot be passed on a cut. Triangle freedom keeps its other wall intact. A terminal-to-terminal side with no internal X would have been isolated and discarded. Counting enclosure contacts by the hull of the extended walls gives at least three.

The replay uses rational face reconstruction and samples in every cell. It cannot exhaust all point locations. The tangent control demonstrates that the order fails without triangle freedom. The Lean file covers abstract counting once the geometric estimates are granted. This is an author audit, with independent scrutiny of the surgery still needed.

## Separate computational check

[challenge.py](challenge.py)

Rebuild the planar dual by deleting atomic edges of extended walls, and test reachability. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
