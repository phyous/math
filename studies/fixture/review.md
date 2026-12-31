# Internal review · 30 December 2026

**Decision** · Candidate theorem plus schedule witnesses. The finite comparison is against named upper bounds. Worldwide priority and mathematical review remain open.

**Direct comparator** · [Xue, Ma and Shigeno, Table 5](https://doi.org/10.1299/jamdsm.2022jamdsm0040) use a cyclic opponent sequence but count venue breaks only inside the season. We applied the same conventions, including no break into the second or last round. The sr-mb-HAT benchmarks are 382, 526, 744 and 1,172. Comparisons with the separate unrestricted [base-matching study](https://doi.org/10.1299/jamdsm.2022jamdsm0042) would not be like for like.

**Adversarial checks** · The schedule checker parses lists of games and recomputes the score both by traversing each team's season and by following pairs of games. At 20 teams the score is 896 and the weighted cut total is 1,038 against a proved cap of 1,576. The Lean witness encodes signed opponent rows. A separate 117,600-case check tests the overlap inequality on eight-team transitions, including transitions that cannot form a season. The supplied C++ heuristic was rerun on 20 teams and reproduced the witness locally.

**Limits** · The cut bound does not show that 896 is optimal. Neither the 42% asymptotic excess nor the 484 finite lower bound estimates an effect on football scores. The [empirical counterpoint](https://doi.org/10.1177/1527002511402932) is explicit. OpenAlex and Crossref searches covered minimum breaks, strong restricted home–away tables, carry-over, fairness and round-robin scheduling. We found the listed table and related methods, but no matching general lower bound or smaller witness for the same 20-team restrictions in the sources checked. A later record or a different convention would change the scope of the comparison.


## Additional check before inclusion

Rechecked the different wrap conventions for opponent sequences and venue repeats. The two alternating teams account for the otherwise missing pair at the wrap. Summing the overlap bound gives the 20-team cut cap of 1,576. The lower bound of 484 leaves room for an even better schedule. The comparison is limited to the stated restrictions and published table.

## Second review, 31 December 2026

Two AI-assisted reviews checked the paper again. They reread the four schedules with separate code. All four are legal single round robins with cyclic carry-over 372, 514, 688 and 896, exactly $n-2$ breaks and no break into round 2 or the last round. One review recomputed the finite lower bound by another choice of slopes and also got 484 at 20 teams. The other evaluated the bound at 20,000 teams and got 1.42248 against the limit 1.42265.

**What it found** · The summary could be read as a record for round robins in general. It is not. [Çavdaroğlu and Atan](https://doi.org/10.1007/s10951-022-00744-8) list schedules with lower carry-over and more breaks, for example 506 with 44 breaks at 20 teams.

**What changed** · The abstract, Section 5 and the public summary now limit the comparison to the strong restricted minimum-break class and give the schedules of Çavdaroğlu and Atan beside ours. They also say that 484 is far below 896 and that neither bound is claimed to be sharp. No score, schedule or proof changed. We recomputed the scores and break counts of their three schedules from the published tables.

**Still open** · The best score in this class at 20 teams, the best asymptotic constant, and whether a better schedule exists in work we did not find.
