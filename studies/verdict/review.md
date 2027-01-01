## Author’s adversarial check, 31 December 2026

[Contet, Grandi and Mengin](https://arxiv.org/pdf/2608.23446v2#page=12) ask the algorithmic question in §5 and repeat it in §6. The coalition criterion, single-rival upper bound and observation that disclosing losses is advantageous are prior work, including [their Appendix, p. 25](https://arxiv.org/pdf/2608.23446v2#page=25). Their [earlier paper](https://arxiv.org/abs/2509.09312) §4.4 studies constructive supports. The present result is the exact optimization and witness construction, plus minimization of secondary disclosure costs at fixed smallest size.

Searched arXiv metadata for destructive supports, necessary losers, minimal supports, Borda and Copeland. Also checked the article ID and phrases against recent AI publication listings, two public formalization collections, DataCite including Zenodo, and a Crossref title search. These checks surfaced no competing solution. Indexing gaps and unpublished work remain possible.

The main risk was treating every shortest proof as all losses plus one kind of win. That can miss singleton ties. The secondary optimization retains their full overlap and allows tradeoffs among the other results. It also includes a three-contender exception and tied coalitions that leave two rivals out in small tables. The score comparison must be strict since a tied target is a winner. Exhaustive completion tests include ties, signed prices and tables with multiple winners. Separate all-cut tests include large multiplicities. A further test on small random instances used a per-coalition integer dynamic program with prices and found no discrepancy.

The program and four Lean inequalities do not certify the entire algorithm. In particular, Hall’s argument and the completeness of the secondary choices are written proofs. This is an author audit, pending independent review.

## Separate computational check

[challenge.py](challenge.py)

Compare certificate costs with exhaustive completions on small tournaments. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.

## False variants and limits, January 1, 2027

On eight small tables the added optimizer enumerates rival subsets and possible counts of losses, with both positive and negative prices. Separate checks solve residual feasibility with up to 24 teams and game multiplicities as high as $10^{80}$. These experiments include changes confined to even fields past the sizes of the old tests. They leave the proof for arbitrary tournaments and prices to the paper.

From the repository root, run `python3 scripts/mutations.py verdict` to test the [deliberate changes](mutations.json) on disposable copies.
