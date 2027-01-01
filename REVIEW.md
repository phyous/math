# How we select and check a finding

[Illustrated studies](https://phyous.github.io/math/) · [Papers](docs/papers/collection.pdf) · [Sources by study](REFERENCES.md) · [Reproduce the checks](REPRODUCE.md) · [History](HISTORY.md)

Every entry is a research draft. Philip Youssef set the direction. AI systems carried out research, wrote code and manuscripts, and challenged the results. The reviews here are internal. Separate runs can share blind spots. A successful replay, a Lean check of a lemma or a search without a match cannot establish that a paper is correct, original or acceptable to a journal.

## Start from a question someone can use

We look for a precise question in a paper, a quantitative prediction with a testable failure mode or an unresolved limit of a working method. We read the definitions, the quantifiers and the comparison that motivated the question. For an older conjecture we look for subsequent answers. For a new tool we also search older papers for a bottleneck the tool could remove.

For claims motivated by a proposed breakthrough, we identify the exact implication needed. In the [gln source map](studies/source/APPLICATIONS.md) we separate an input needed for a claim from a stronger estimate or a proposed equivalence. The release has its own checks. The collection does not certify it. The independent category means the study needs no claim from gln. A paper in that group can still have assumptions, which are stated separately.

The useful test is what would change. Would a result reverse the answer to an open problem, move a quantitative threshold that people use, explain an observation with a falsifiable prediction or replace a costly procedure with a provably better one? A small exact calculation can also be worth keeping if it tells a reader where an approximation fails.

## Separate solving from review

1. **State the strongest supported claim.** Record the domain, assumptions, normalization, comparison and meaning of the error. A conditional consequence and a finite calculation can have different status within one study.
2. **Try to break it.** Check degenerate cases, signs, boundary values and the step that turns a finite test into a general statement. Where possible use another representation, independent code, exact arithmetic or bounds with explicit errors. For data, compare against the strongest relevant baseline and check sensitivity to choices.
3. **Check who did what first.** Search by problem, paper identifier, authors and alternate terminology. Compare precise statements and proof ingredients. Look beyond journal and arXiv records for contemporary preprints, repositories and public problem boards. Searches differ by field and are incomplete. Overlapping work gets credit in the relevant paper. We judge what remains.
4. **Resolve disagreements against evidence.** For the original hundred candidates, separate Codex and Claude assessments led to a further comparison of disagreements. A revision may change the theorem, the prior-work comparison or only the summary. We check the revised claim again. Individual reviews and study guides identify the available evidence and its limits.
5. **Repeat the checks on the released files.** The replay runner works on temporary copies. Lean is run again with axiom reports, including checks against placeholders. The PDF, index and source links are built from the same catalogue. These checks protect the record. The mathematical and scientific arguments still need outside review.

## How we rate impact

**[Significant](https://phyous.github.io/math/#significant)** marks a result we judge to have a substantive consequence beyond an illustration. Examples include an answer to an explicit open question, a sharp limit with a matching construction, or a change in what a physical measurement could establish.

**[Minor](https://phyous.github.io/math/#minor)** includes narrower examples, applications of known results, corrections and observations whose effect depends strongly on a particular benchmark. A minor finding can be exact. A significant finding can be conditional.

We rate the likely consequences if the claim holds. Each study guide and each score on the site explains the judgment. A higher score says nothing about the probability that a draft is correct.

| Score | Tag | What the result contributes |
| --- | --- | --- |
| 5/5 | Significant | An answer with unusually broad reach or a major consequence for an active question |
| 4/5 | Significant | A substantial advance within a field, such as a new limit or a change in a decision |
| 3/5 | Significant | A consequential answer within a restricted setting |
| 2/5 | Minor | A useful correction, test or application with limited reach |
| 1/5 | Minor | A narrow illustration or a highly specific calculation |

We count one research question once, even when the paper has several theorems, counterexamples or parameter regimes. Reproducing an existing result alone does not add to the count. The default order reflects our estimate of likely impact, including how definite the surviving result is, what the nearest earlier work gives, whether the question is active now and who could use the answer. It is a judgment about these drafts, with no claim of measured citations or community consensus.

## Examples of editorial decisions

- **[Hypercube paths](studies/altitude/review.md).** A recent counterexample to the full-dimension conjecture left the growth rate open. We checked when erasing a loop can cost more than the probability estimate allows. A second calculation propagates probabilities of avoiding each possible vertex and reverses the edge orders. The new lower bound settles the order of growth if the proof holds. The best constant remains unknown.
- **[Fatigue monitors](studies/rainflow/review.md).** A monitor with a 1% guarantee on cumulative damage can misstate one change by 11%. We distinguished the two tasks with explicit histories and checked a lower bound for any deterministic monitor using a separate search over future inputs. This stronger result moved the study into the significant group.
- **[Vibration control](studies/shaping/review.md).** An earlier inequality gives the duration bound. The equality test, continuation to nearby frequencies and four certified examples survive. We credit the earlier work and classify the narrower contribution as minor.
- **[Climate cycles](studies/thaw/review.md).** An attracting orbit can produce a positive sign in a finite test for chaos. We retested both the nominal constants and the constants computed at the reference temperature. The paper separates the ideal test from the numerical implementation and leaves the prevalence of chaos in the original survey open.
- **[Quantum uncertainty](studies/quadratures/review.md).** The source already suggested a route using a three-measurement result. The draft shows that route and treats many coupled measurements. It characterizes exact attainment and gives a second argument for the bound. These are parts of one finding.

For the latest studies, one researcher first recorded the source question without the proposed answer. A second worked from that question before checking the draft. The reviews describe independent calculations and changes made after objections. Each new paper has a written review and a separate computational check in its study directory. We also revisited the older papers and ranked the entire collection together. The ranks reflect how consequential the surviving claim appears and how confident we are in its correctness and originality. Journal acceptance remains open.

For objections, please identify the study, precise claim and a counterexample or earlier reference when available. Each study includes a link to the evidence. The project accepts [issue reports](https://github.com/phyous/math/issues).
