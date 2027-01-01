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

## Review protocol, version 2

This protocol applies to new admissions after the first 183 drafts. The earlier collection is being rechecked by topic. The presence of a new test on an older study says which check changed. It does not imply a full review under this protocol.

### Look for a reason the result is already known

Reserve time and a separate reviewer for this. First give the reviewer the question, definitions, source and benchmark. Withhold the proposed solution until the reviewer records the closest known result. If there was shared context, describe it. A useful report may end the project by finding a stronger theorem. Record the actual queries and sources in four places.

1. Search journal indexes such as Crossref or OpenAlex. Follow references back to the original papers and look for later corrections.
2. Learn the standard names for the object and method. Search those, equivalent formulations and uses of the same mechanism in other subjects.
3. Find the strongest baseline in a survey, handbook or original derivation. Recompute its constants in the units and parameter regime of this paper. A change of cutoff or benchmark can erase a gain.
4. Read the definitions, preliminaries, lemmas and appendices of the source. List which ingredients it already gives, including by an immediate substitution or restriction.

Repeat the comparison against the actual answer. Point to pages, equations or theorem numbers. Link the primary evidence, give full credit and distinguish a known numerical formula from a new proof of validity or optimality. Describe inaccessible material and leave a material unresolved priority dispute open.

### Try to disprove the claim

Freeze the quantifiers, reference class, normalization and failure criterion. Before showing the proposed proof, ask for an independent solution, experiment or counterexample. Then assign a reader to attack the most consequential inference in the frozen argument. Work on the failure until it is reproduced, resolved or recorded as open. After a repair, ask a reader who did not write it to retest the failing case, a neighboring case and the revised claim. Allow a difficult claim more time. Unresolved work remains outside both totals.

Record what is proved here, formally verified elsewhere, published, only publicly claimed, unverified or open. Remove any disputed input and score the strongest result that survives. Have one reader write the summary from the theorem and hypotheses alone. Ask another to compare that line to the theorem without relying on the introduction. In particular check the direction of the comparison, the range where an improvement holds and whether the theorem concerns an example, a bound or an optimum.

Choose the most consequential feasible step for formalization. Identify the declaration and list the steps still carried by the written proof. If a proof has three essential steps and Lean checks only one, name that one. The number of declarations and axiom reports gives no percentage of mathematical coverage.

### Test the tests

Run the original calculation. Record units, actual slack and tolerances. Check both sides of a quoted number or use exact equality. For a genuinely one-sided theorem, separately challenge the claimed threshold and test near equality. A weaker true bound is a poor negative control. Recomputing a statistic from an archive tests a different claim from regenerating the archive.

Choose material false variants before tuning. Change a sign, baseline, coefficient, endpoint, sample alignment or witness. Try coordinated changes where the same number feeds both sides of a comparison. Keep the original challenge and record what a missed change taught us. A case marked **headline** targets a reported quantity or witness. **Component** targets a supporting fact. Neither label extends the proof beyond what the program actually checks.

From the root, with dependencies as in the [replay guide](REPRODUCE.md), run

```sh
python3 scripts/mutations.py corridors
python3 scripts/mutations.py --jobs 2
python3 scripts/quality.py
```

The first command runs [one suite](studies/corridors/mutations.json). The second runs all available suites. [The runner](scripts/mutations.py) checks the original first, edits disposable copies and requires each deliberately false variant to fail at its specified assertion. A syntax error, a missing dependency and a different assertion all fail the suite. Only run code you trust. A miss calls for a stronger check or a narrower claim of coverage. An aggregate pass rate cannot excuse a missed headline. This is a curated set of regression tests. It gives no probability of catching an unseen error.

The final command checks consistency of scores, test definitions and the [new admission record](scripts/quality.py). New entries carry an `audit.json` with the four searches, shared context, main premise, surviving claim, hard step, formal coverage, objection, recheck, summary check and limitations. It records the reviewed summary and hashes of the exact paper and review. A numerical check needs a suite. A proof without a numerical check needs a documented proof challenge. Passing the structural checks cannot certify what a reviewer read or the reasoning in their report.

## How to read the evidence

Read the line below the finding from left to right. The first part describes the claim and the second part says what we could check computationally. The study guide identifies the step that carries the conclusion and states exactly what the Lean file proves. The written proof may contain an essential passage to a limit, a physical assumption or an extremal argument that no script verifies.

* A **written proof** can rest on established results under stated model assumptions. A **finite result** concerns a bounded search or instance. **Reanalysis** uses existing data or a model to check a specific conclusion. A **numerical study** reports observations at stated tolerances.
* For an **equivalence**, the implication in each direction is the claim. The underlying open problem can remain open. A **conditional extension** adds a consequence to a separate result that survives without the extra premise. A **conditional result** relies on a disputed or unverified input for its main consequence. A **proposed formula** still has an open identification step.
* An **exact certificate** checks a specific witness, obstruction or inequality, using exact arithmetic or verified enclosures. Read the scope note for which one. A **partial check** tests an ingredient. **Examples only** means that even exhaustive testing of those cases leaves the general argument open.
* **Data replay**, **model simulation** and **numerical test** identify what was recalculated. A stored control value is different from a fresh run. The replay guide distinguishes the commands. **No numerical test** means that building the manuscript or checking a few Lean identities is the available automated coverage.

For new studies, write down the most consequential step and the strongest comparison before rating the paper. Give a reviewer the source question before the proposed proof where possible. Have a second pass challenge the actual argument, including its assumptions and the evidence for priority. A side calculation cannot close a gap in the headline. A changed theorem goes back through review. The older entries vary in how closely their tests reach the headline.

## How we rate impact

We ask what someone else could do with the strongest surviving result. We score potential impact **if it holds**. The ratings are editorial judgments. An exact calculation can have limited reach. A conditional theorem can open a new direction while still depending on an unproved assumption. Check the study’s limitations, the closest competing result and the scope of its tests separately.

| Points | Research unlocked | Practical use | Advance over earlier work | Reach |
| --- | --- | --- | --- | --- |
| 0 | No identified follow-up | No concrete use identified | Restates an existing result | One example |
| 1 | Illustrates an approach | Possible use only | Checks a known prediction | One narrow class |
| 2 | Clears a specific technical step | Changes a model, design or test | Useful refinement or transfer | A subfield |
| 3 | Settles a substantive question or enables concrete new work | Actionable method or decision with a quantified benefit in the stated setting | Material improvement, new method or changed conclusion | A broad field |
| 4 | Removes a major barrier for several lines of research | Benefit demonstrated in real use | Externally confirmed resolution of a central problem or major barrier | Distinct fields with demonstrated applications |

**Potential impact out of 20** = 2 × max(Research, Practice) + 2 × Advance + Reach.

- **[Significant](https://phyous.github.io/math/#significant)** requires at least 13 points, at least 3 in Research or Practice and at least 3 in Advance. A material advance on a substantive question within a narrow class meets that threshold (3, 0, 3, 1). A practical improvement of the same scope can also meet it (0, 3, 3, 1).
- **[Minor](https://phyous.github.io/math/#minor)** covers retained findings below those requirements. The label can reflect limited scope, an incremental gain or a lack of a concrete next step.
- Score the contribution left after crediting the closest antecedents. Ask what a reader could prove, decide or measure if a new external conjecture were false. For conditional extensions, rate that independent result. A result that depends entirely on an unverified input or an open identification step earns at most 2 for Advance. A first substantial implication between two open problems may qualify on the strength of the implication itself.
- **Advance 4 requires external confirmation.** Link an independent public assessment, verification or replication and state exactly which claim it confirms. Confirmation of a component, a submission receipt or agreement between our own reviewers is insufficient. The substantive importance requirement still applies.
- An unreviewed record is a comparison point. We distinguish an improved constant from an improved growth rate and check for a qualitative change, a reusable method or demonstrated use. A leaderboard position, a named question and a high number of test cases confer no points by themselves.
- Research and practice are two routes to impact. Taking the larger value lets a foundational theorem or a practical tool earn full marks on its own merits. It also avoids rewarding a speculative application twice. A result tested in a model can earn up to 3 for Practice. A simulation alone cannot establish a deployment benefit.
- We compare against the strongest relevant prior result we could identify, including parallel work. A small numerical improvement can answer a qualitative question. A large percentage gain against an unusually weak baseline can leave a small advance. Reach counts where the actual conclusion applies, regardless of how many disciplines use the underlying mathematics.

One question counts once even if it yields several theorems, counterexamples or parameter regimes. Reproduction alone earns no new finding. We rank by tag and total, with editorial ordering among ties. A point of difference is a judgment call. The four components and the written reason in each study guide are more informative than the total alone. None measure citations, certainty of priority, probability of correctness or external peer review.

[Scoring code](scripts/impact.py) applies the rules to [the catalogue](catalog.json). To check a rating, compare its stated result with the cited question or benchmark, identify the next experiment, proof or decision it enables, and check which assumptions would block that use. Rerating an existing study changes the catalogue totals without adding a discovery.

## Examples of editorial decisions

- **[Hypercube paths](studies/altitude/review.md).** A recent counterexample to the full-dimension conjecture left the growth rate open. We checked when erasing a loop can cost more than the probability estimate allows. A second calculation propagates probabilities of avoiding each possible vertex and reverses the edge orders. The new lower bound settles the order of growth if the proof holds. The best constant remains unknown.
- **[Fatigue monitors](studies/rainflow/review.md).** A monitor with a 1% guarantee on cumulative damage can misstate one change by 11%. We distinguished the two tasks with explicit histories and checked a lower bound for any deterministic monitor using a separate search over future inputs. The limit is specific to this discretization and the approximate bound is not tight. The study is Minor despite strong finite verification.
- **[Vibration control](studies/shaping/review.md).** An earlier inequality gives the duration bound. The equality test, continuation to nearby frequencies and four certified examples survive. We credit the earlier work and classify the narrower contribution as minor.
- **[Climate cycles](studies/thaw/review.md).** An attracting orbit can produce a positive sign in a finite test for chaos. We retested both the nominal constants and the constants computed at the reference temperature. The paper separates the ideal test from the numerical implementation and leaves the prevalence of chaos in the original survey open.
- **[Quantum uncertainty](studies/quadratures/review.md).** The source already suggested a route using a three-measurement result. The draft shows that route and treats many coupled measurements. It characterizes exact attainment and gives a second argument for the bound. These are parts of one finding.

## January 2027 reassessment

A further internal review attacked eight selected arguments and screened 30 entries. One study appeared in both groups, for 37 distinct studies. This was a selected sample. It cannot estimate the fraction of errors in the catalogue. The review identified overgenerous scores, computational tests of supporting steps and incomplete prior-work comparisons. We recalibrated the whole catalogue and separated the scope of each check from the impact score. This was an editorial pass across the collection, with targeted mathematical rechecks. It does not imply every proof received a new line-by-line audit.

The [cubature report](studies/corner/review.md) now includes an obstruction in ordered-ring arithmetic and a second construction check. The [timetable paper](studies/timetable/paper.md) credits the older tight-tree argument. The [Kerr boundary check](studies/kerr/boundary.md) tests a physical assumption at low order while leaving the full coefficient a proposal. The [climate attribution report](studies/thermostat/paper.md) separates reconstruction from rerunning the simulator. The [earthquake study](studies/seismic/paper.md) distinguishes the behavior of released code from the unresolved production of a published figure.

A second review compared 36 more papers with earlier work and proposed 243 changes to 30 studies’ checks on the [earlier snapshot](https://github.com/phyous/math/tree/111f806). It flagged 23 possible overlaps and reported 182 changes detected. The 61 remaining cases include changes that need mathematical interpretation. Some still stated true inequalities. The earlier totals describe that particular exercise, including related variants, and are separate from the targeted tests above. We check the underlying sources before accepting an objection.

For example, the [stellar radius curve](studies/radii/paper.md) was tabulated long ago. The claim now foregrounds its proof on one stable branch and the failure of an additional radius constraint across branches. The [regression paper](studies/unlinked/paper.md) uses a distribution from 1953. Its upper bounds concern whole sets of possible predictors. The [packing study](studies/forecast/paper.md) explains why a prior lower bound for rules unaware of the length cannot be applied to a policy that knows it. Seven previous scores of 4 in Advance fell to 3 under the external confirmation rule.

### What the revised checks caught

On January 1, we ran 200 deliberately false variants across those same 30 studies. Each unmodified program passed. Each changed copy failed at the intended assertion. Of these cases, 121 concern a reported quantity or witness and 79 concern a supporting step. The set includes new challenges chosen while repairing the checks. It cannot be compared as a success rate against the earlier 243 changes. It also tells us little about errors that the authors of these tests did not anticipate.

- The [scheduling scan](studies/dispatch/review.md) had accepted a false factor of 4/3. A 64-machine test approaches 1.5. It still leaves a gap to the published lower bound.
- The [Ford-circle calculation](studies/ford/review.md) used a local matrix and a correlation that could both be changed consistently. A separate count of primitive numerators now catches the coordinated change.
- The [earthquake replay](studies/seismic/review.md) previously printed permutation probabilities without testing their direction. It now checks tail ranks and the reported probabilities. Fresh downloads also reproduced the archived extracts.
- The [climate attribution check](studies/thermostat/review.md) now uses additional model trajectories to detect an altered temperature even if all the saved contributions change with it.
- A proposed change to the [tomography bound](studies/tomo/paper.md) was correct by trace duality. We added the sharper proof and excluded it from the counts.

For objections, please identify the study, precise claim and a counterexample or earlier reference when available. Each study includes a link to the evidence. The project accepts [issue reports](https://github.com/phyous/math/issues).
