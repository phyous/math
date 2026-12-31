## Adversarial review, 31 December 2026

This is the drafting researcher's audit. [Weicht and Wein, Conjectures 5.7 and 5.14](https://arxiv.org/pdf/2606.11701#page=29) concern the lifted matrices themselves. Another recovery algorithm would leave these questions untouched. I checked the four mixed terms and two pure terms against equations (40) and (44), including the split entries from $L_2$. The basis listing in (45) appears off by one. The proof uses the $L_2$ congruence specified in §5.2 and the zero-column rule of Lemma 4.19. Complexifying the Fourier variables preserves the real-form generic rank. Specializing all coefficients to one globally would be invalid. The proof uses that point only to separate a cycle multiplier from one.

The finite checks use both a local inverse modulo five in Lean and direct full matrices up to 2414 columns in Python. The Python implementation recovers phases from actual folded noise-free samples at length sixteen and tests perturbed normalized cosines separately. At length 64 one larger perturbation clips a cosine and leaves a zero gap. Correct output in that run does not certify its branch. For paired partners the bound counts occurrences including duplicates, while the common start argument uses the distinct original positions. The concentration argument only needs conditional independence on a disjoint subfamily. It supplies no useful numerical lower bound on the perturbation radius.

I searched arXiv titles and abstracts by author, dihedral and projected MRA, frequency marching, orbit recovery and symbolic matrices, and checked recent AI research indexes by topic and arXiv IDs. DataCite searches included the ID, title, projected multi-reference alignment and the reflection-invariant bispectrum. [Edidin and Katz, Theorem 2.6](https://arxiv.org/abs/2408.09599) establish generic dihedral separation. [Balanov et al., Algorithm 1](https://arxiv.org/abs/2605.25533) use sign consistency on an odd grid. The [Xoryn II deposit](https://doi.org/10.5281/zenodo.24347474) reports dimension-independent stability for a normalized bispectral descriptor with additional sine measurements in its public abstract. I checked that abstract only. I found no prior proof of either rank conjecture or uniform perturbation theorem for this unaugmented fold. Independent priority and proof review remain necessary.

A further search on 31 December checked the HexagonMath and RStation listings by source identifier and name or subject synonyms. It found no matching result for this study. These listings can miss very recent work.

## Separate computational check

[challenge.py](challenge.py)

Recompute the determinant, phase gap and error coefficients by symbolic arithmetic. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
