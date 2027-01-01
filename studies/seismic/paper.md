## Abstract

How much can an inequality score say about the size of the *next* earthquake? We show how including the target event in a reset window can make almost every extreme event look anticipated, even under independent sampling. We also give a sharp finite-population bound and an exactly centered alternative for area under the receiver operating characteristic curve (AUC) when the score really does use only earlier marks. For 33,085 earthquakes in four published regions, Gini AUC at magnitude 7 averages 0.529 with past information and 0.822 with the current event included. Randomly reordering magnitudes and **recomputing** the two scores gives means of 0.477 and 0.828. Indonesia has a distinct past-only association. In four additional regions the corresponding observed means are 0.497 and 0.826. The public reset program implements the second alignment in its output rows. Which transformations produced the published figures remains unresolved. This is an audit of event ordering, with no operational earthquake predictions.

## 1. Two ways to read a row

[Sarkar and Biswas, version 3](https://arxiv.org/abs/2601.08356v3) study the concentration of released energy as an indicator of large earthquakes. Section II assigns scores to a subsequent event. The caption of Fig. 3 specifies that the window excludes both the event of interest and the last event of magnitude at least 7.5. Figure 9(a) reports 95 to 100 percent of each region's twenty largest events above an inequality threshold near 0.865. The authors discuss the potential importance of heterogeneity and catalog incompleteness. We anchor all figure references to that public version. There is also a [journal record](https://doi.org/10.1103/x98d-gtg4).

In the linked [reset program, lines 126–173](https://github.com/soumya-84/gk_earthquake/blob/7ccc28f3f2ae08dde9c57936d2ad51332749c95a/gk_reset.c#L126-L173), the window ends at row $i$ inclusive. It writes its scores with the index and energy of event $i$. It then uses the reset to start a fresh history on the next iteration. There is no problem with this convention as a description of a completed sample. Reading such a row as a predictor of the energy in it would leak the target. Shifting rows also requires handling resets.

We compared the compiled program with an independent implementation on all 33,085 primary rows, supplying $10^{1.5m}$ as the fifth column for catalog magnitude $m$. Both output scores match the inclusive calculation within $5.01\times10^{-7}$ on every row, consistent with printing six decimals. The past-only Gini differs by more than that tolerance on 32,771 rows. This identifies a consequential difference in conventions. It does not tell us whether someone subsequently realigned the scores, used other data or ran a different program.

## 2. A mechanism with no temporal signal

Let $x=10^{1.5(m-4.5)}$ denote a scaled energy. A reset is a mark $m\ge7.5$. For each target, form the list of energies strictly after the last reset and before this target, starting empty at catalog inception. Write $n$ for its length and $S$ for its sum. The Lorenz curve $L$ joins cumulative shares of the sorted energies at equally spaced population fractions, starting at zero. The empirical Gini index and Kolkata index are
$$
G=\frac{\sum_{i<j}|y_i-y_j|}{nS},\qquad L(K)+K=1.
$$
For zero or one observation take $G=0,K=1/2$. A joint hit means both scores are at least $t=0.865$. This is one explicit interpretation of being above the intersection. We also compute each marginal condition and $G>K$ separately. Denote the scores including the target, prior to clearing the list, by $G_+,K_+$.

**Proposition 1.** Suppose $x$ is at least as large as each earlier energy in the list. For $n\ge1$,
$$
G_+=\frac{nSG+nx-S}{(n+1)(S+x)}.
$$
The score increases strictly with $x$. A joint hit is impossible for $n<7$. For $n\ge7$ a hit occurs exactly when
$$
x\ \ge\ \max\left\{
\frac{S((n+1)t+1-nG)}{n-(n+1)t},
\frac{B_t}{1-t}-S
\right\},
$$
where $B_t$ is the sum of the smallest $(n+1)t$ old energies, taking the corresponding fraction of the last term.

*Proof.* The new unordered pair distances sum to $nx-S$. For two ordered choices of $x$ the sign of the difference of Ginis is positive because $(n+1)S-nSG>0$. Even in the limit the Gini cannot exceed $n/(n+1)$, which is below $t$ when $n\le6$. For $n\ge7$ it suffices to rearrange $G_+\ge t$ and observe that $(n+1)t\le n$. Thus $L_+(t)=B_t/(S+x)$ and $K_+\ge t$ exactly when $L_+(t)\le1-t$. This proves both directions. $\square$

For fixed history, as $x$ tends to infinity, $G_+\to n/(n+1)$ and $K_+\to(n+1)/(n+2)$. The limiting Lorenz curve is zero until the last segment, then rises to one. The root there gives the second limit. These statements include the empty history.

**Corollary.** Take two-sided independent identically distributed marks with unbounded upper support and reset probability $\rho>0$. Conditional on $x>T$, the inclusive joint hit probability tends to $(1-\rho)^7$ as $T\to\infty$.

Indeed the number of preceding nonresets is independent of $x$, with mass $\rho(1-\rho)^n$. For every fixed history the hit indicator eventually equals $\mathbf 1_{\{n\ge7\}}$. Integrate the conditional probabilities by bounded convergence. Past-only hits instead have their ordinary marginal probability at every magnitude threshold. With independent draws from the conditional score populations, past-only AUC is exactly one half.

For an illustrative Gutenberg–Richter tail $\Pr(m\ge4.5+z)=10^{-z}$, $z\ge0$, the limit is 0.99302. In 500,000 independent simulated draws rounded down to tenths, 1,624 had $m\ge7$. For those, 87.38% passed both past-only thresholds versus 99.26% including the target. Overall hit rates were 87.62% and 87.72%. The corresponding empirical Gini AUCs were 0.4863 and 0.7848. No magnitude dependence between successive draws is needed.

## 3. Why a correct lag can still have a biased reference AUC

There is a second issue even when the target has been removed. A long mark sequence creates many pairs of scores that share data. If a positive mark tends to end a cycle, its position relative to the negative mark can itself tell us about the age of the window.

Fix a finite population of distinct event identifiers with marks, a binary label and a reset indicator, in uniform random order. Repeated magnitudes are allowed. Both labels occur. There are $r$ reset identifiers. Each cycle includes its terminal reset, and the terminal incomplete cycle is allowed. Apply the same deterministic real function to the ordered list of previous marks in the current cycle at each row. Include every target, using the same empty-list convention. Write $W_{ij}$ for the win of positive $i$ over negative $j$, counting a tie as $1/2$. AUC is the mean of these wins over all positive-negative pairs.

**Theorem 2.** Let $a_{ij}$ be the number of nonreset identifiers among $i,j$. Then
$$
q_{ij}=\Pr(i,j\text{ in one cycle})=\frac{a_{ij}}{r+a_{ij}}.
$$
With bars denoting pair averages,
$$
\left|\mathbb E\,\mathrm{AUC}-\tfrac12\right|\le \tfrac12\overline q .
$$
The bound can be sharp in either direction. Replacing every same-cycle win by $1/2$, **retaining the full denominator**, gives expectation exactly $1/2$.

*Proof.* Mark as separators all resets and the two identifiers of interest, counting each identifier once. In their relative order, two resets are always in different cycles. If exactly one is a reset, the two are in one cycle exactly when the nonreset immediately precedes that reset among separators. If neither is a reset, either adjacency suffices. This gives zero, $1/(r+1)$ and $2/(r+2)$ respectively by treating an ordered adjacent pair as one object. When $r=0$ the last case gives one.

Condition on the separator order. The remaining identifiers form ordered strings in the gaps, including the two outer gaps. Every assignment of these strings using the identifiers exactly once corresponds to one full order. Hence exchanging any two entire strings, even of different lengths, preserves the conditional law.

When the targets are in different cycles their histories are precisely the strings immediately preceding their own separators. In particular, if the earlier target itself ended a cycle, it contributes nothing to the later history. Swapping the two strings preserves the separator order and exchanges the scores. The two wins sum to one, including ties. Thus the different-cycle term has conditional mean one half wherever that case occurs. In the other case the win differs from one half by at most one half. Averaging proves the claims.

When positives are exactly the resets, $r>0$, a same-cycle positive always follows its negative. The age score $n$ therefore always wins such comparisons. Its mean AUC is $1/2+1/(2(r+1))$. Negating age gives the opposite extreme. $\square$

With two resets and five other marks the ordinary age score accordingly averages $2/3$ over all 5,040 orders. The modified score averages $1/2$. This modification sacrifices real within-cycle information too. It supplies a reference statistic, without a variance or power guarantee. In particular the theorem does not cover history-dependent eligibility, tuned thresholds, differing score functions across time or nonexchangeable marks. We use full recomputation under each mark-order null for empirical comparisons.

## 4. A catalog reconstruction

We took the geographic boxes in Section III.B of the preprint literally, retaining its short region names even where a box covers a different geographical extent than a reader might infer. We downloaded [USGS ComCat](https://earthquake.usgs.gov/fdsnws/event/1/) on 31 December 2026. We used events with reported magnitude at least 4.5 from 1 January 1975 UTC through 31 October 2025 UTC inclusive. We retained type earthquake and sorted by origin time. Event identifiers, coordinates, times, types, magnitude, URLs and raw response digests accompany the study. A new query can yield revised records. Mixed magnitude types and incomplete detection make the transformed energies proxies. An event-index score supplies no calendar-time or location forecast.

We set the threshold for a positive at $m\ge7$ and used $G$ as the scalar score, with larger values predicting larger events. For the top twenty, take all magnitudes strictly above the twentieth, then choose uniformly among the boundary ties. We give the expected count and, where needed, the range over possible selections. The target, score, reset, primary regions, comparisons and time split were written down internally before examining these extracts. They were informed by the article. There was no public preregistration.

The table gives event counts, positive counts, reset counts, ordinary past-only AUC, the modified AUC from Theorem 2 and inclusive AUC.

| Region | Rows | M7 | Resets | Past | Modified | Inclusive |
|:---|---:|---:|---:|---:|---:|---:|
| Japan | 9,205 | 17 | 3 | .488 | .501 | .735 |
| Indonesia | 7,630 | 20 | 8 | .655 | .655 | .902 |
| SE Asia | 4,759 | 13 | 5 | .494 | .532 | .851 |
| N. America | 11,491 | 53 | 18 | .480 | .482 | .799 |

Here are joint hits per twenty, with the baseline fraction of **all** targets that pass the past-only rule and the percentage read from Fig. 9(a) before shuffling.

| Region | Past | Range | Inclusive | Range | Baseline | Fig. 9(a) |
|:---|---:|---:|---:|---:|---:|---:|
| Japan | 16.67 | 16–17 | 20 | 20 | 82.9% | 100% |
| Indonesia | 17 | 17 | 20 | 20 | 66.9% | 100% |
| SE Asia | 16.75 | 16–17 | 19.75 | 19–20 | 77.7% | 100% |
| N. America | 15.60 | 15–16 | 19 | 19 | 84.0% | 95% |

This threshold can pass most of the catalog. The two past-only diagnostics need not agree, even within a region. The top twenty by magnitude include all twenty M7 positives in Indonesia. They omit 33 of the 53 M7 positives in North America.

A resemblance to one figure cannot identify an analysis pipeline. At the thresholds 7.2, 7.2, 6.6 and 6.8 labeled for maximum AUC in Fig. 8(a), the displayed AUCs in this order are 0.658, 0.606, 0.529 and 0.507. Our scalar $G$ gives 0.609, 0.758, 0.468 and 0.479 with the past, and 0.841, 0.972, 0.677 and 0.711 including the target. Neither calculation reproduces this comparison exactly. The figure alone leaves the precise scoring, eligibility, ties, input snapshot and threshold search insufficiently specified for us to infer which operations were used.

## 5. Two randomizations with very different meanings

The article describes permuting the computed $(G,K)$ pairs together and displaying an extreme low-AUC choice among 1,000 shuffles. Permuting fixed score pairs is a useful way to sever score-label links. It also severs any link made by including the target in the score. To see what the algorithm itself would generate without temporal ordering we instead permuted magnitudes within each region, **rebuilt all windows, scores and resets**, and evaluated against the permuted targets. A permutation replicate uses independent permutations for different regions.

Here are unweighted means of the four regional AUCs and sums of the four joint hit counts out of eighty. Each randomization row gives means over replicates. The first two AUCs use past and inclusive windows respectively, as do the two counts.

| Order or randomization | Past | Inclusive | Past hits | Inclusive hits |
|:---|---:|---:|---:|---:|
| Recorded | .529 | .822 | 66.02 | 78.75 |
| Recompute, full shuffle | .477 | .828 | 66.62 | 79.32 |
| Recompute, decade | .468 | .817 | 63.67 | 79.14 |
| Recompute, blocks of 500 | .489 | .814 | 62.80 | 78.86 |
| Fixed scores | .500 | .500 | 62.20 | 62.28 |

We used 4,999 full shuffles and 999 draws per sensitivity, including partial final blocks and calendar decades. Under full shuffling the middle 95% of the simulated hit counts runs from 61.91 to 71.17 for the past and from 77.50 to 80 for the inclusive rule. Counting draws at least as large as observed, adding one to the count and the number of draws, yields upper tails of 0.6128 and 0.8440. Reassigning fixed inclusive scores gives 0.0010. The difference between these reference distributions is the main empirical point. A high number of inclusive hits can survive the loss of essentially all temporal information.

The past-only mean AUC has upper tail 0.0608 under full reordering, 0.018 within decades and 0.045 within 500-event blocks. The underlying exchangeability assumptions differ and can all fail for real sequences. We report these as diagnostics, without a joint significance claim. A Monte Carlo proportion near 0.05 has simulation standard error about 0.0031 with 4,999 draws and 0.0069 with 999. A true physical null need not be represented by any of these permutations.

### The regional exception matters

For Indonesia, the past-only AUC of 0.6555 has upper tail 0.0054 under full reordering. The corresponding tails for Japan, SE Asia and North America are 0.3544, 0.3950 and 0.6138. Within Indonesia we also obtained 0.002 within decades, 0.001 within 500-event blocks and 0.002 when holding all reset events in place and permuting only the remaining magnitudes within decades. This last null preserves the entire age process. The evidence is regional and sensitive to which question is asked. For instance, just 17 joint hits among the top twenty yield a full-shuffle tail of 0.2888.

In the same four-region order, past-only $K$ gives AUC 0.469, 0.673, 0.507 and 0.480. Age alone gives 0.630, 0.380, 0.628 and 0.535. A rolling Gini over exactly 100 earlier events gives 0.545, 0.641, 0.458 and 0.479, excluding the first hundred targets. Thus a different past-only window reaches a similar score in Indonesia. Merely shifting the inclusive array by one without clearing it for the first event following a reset changes all four past-only Gini AUCs by less than 0.002. Including all catalog event types changes them by less than 0.001.

We also scanned $m\ge6.0,6.1,\ldots,7.9$ where both classes exist. Comparing Indonesia's observed 0.758 at 7.2 with the **maximum** across this grid in each full permutation gives 0.0302, versus 0.0006 at that one threshold. These are exploratory comparisons. The largest past-only Gini AUC for Japan is 0.864 at a cutoff with only a single positive. Such extremes make comparisons of selected curves especially fragile.

For 2010 onward, carrying forward earlier history, the strict AUCs are 0.545, 0.890, 0.318 and 0.434, based on 8, 4, 5 and 21 positives. In the earlier period Indonesia had 16 positives and AUC 0.559. Both periods were already covered by the original article. The four late positives do not establish stability. As an additional sensitivity we omitted targets whose preceding regional $m\ge6.5$ event was within seven days, leaving score histories intact. Indonesia retained 16 positives with AUC 0.694. One and thirty days gave 0.691 and 0.690. This is a time-spacing check within a large rectangle, insufficient to remove spatial clustering or control changes in detection.

### A second statistical check

An independent implementation also tested the binary rule $s_i=1$ for past $G>0.865$ and $-1$ otherwise. For each magnitude threshold let $Y_i$ be its indicator and $p_i$ the fraction of positives remaining in the permutation block just before step $i$, conditional on the block totals and the past. Under exchangeability, for fixed $b$,
$$
\prod_i\frac{\exp(b s_iY_i)}{1+p_i(\exp(b s_i)-1)}
$$
has expectation one, since each factor has conditional expectation one. Average these products over $b=2^{-4},\ldots,2^1$ in powers of two and thresholds 6.0 through 7.8 in tenths. Linearity preserves the mean. These e-values are 10.91, 1.57, 0.40 and 0.40 under full shuffling, and 0.78, 0.50, 2.59 and 0.38 for 500-event blocks. This checks a coarse binary alarm averaged over thresholds. A small value supplies no proof of absence of a rank association. Including the current mark invalidates the conditional-mean calculation.

## 6. Four additional regions

After seeing the primary contrast, we chose four more nonoverlapping rectangles along active margins and recorded the following comparison before examining their data. Latitudes and longitudes are in degrees, south and west negative. The Philippines uses $[5.8,20.5]\times[116,130]$, Alaska $[47,66]\times[-180,-146]$, the Andes $[-46,-5]\times[-82,-66]$ and the southwest Pacific $[-12,-2]\times[145,170]$. The same years, magnitude, reset and scoring definitions apply. Two Alaska identifiers share the exact timestamp, magnitude and coordinates. We combined them once. Retaining both changes AUC by less than 0.00004 and leaves the reported hit counts unchanged.

| Region | Rows | M7 | Past | Inclusive | Past hits | Incl. hits |
|:---|---:|---:|---:|---:|---:|---:|
| Philippines | 11,662 | 33 | .544 | .809 | 16.70 | 19 |
| Alaska | 6,493 | 18 | .487 | .888 | 16.80 | 20 |
| Andes | 16,464 | 54 | .475 | .803 | 17.00 | 19 |
| SW Pacific | 20,282 | 69 | .480 | .804 | 13.86 | 19.71 |

The past-only mean is 0.4966 with one region above 0.5. The inclusive mean is 0.8259 with all four above 0.5. With 1,999 new full permutations the means are 0.4876 and 0.8366. The past-only mean and number of regions above 0.5 have upper tails 0.3665 and 0.8710. The mean joint hit counts per twenty are 16.09 and 19.43, compared with random-order means of 16.73 and 19.84. The past-only AUC mean has tails 0.6525 and 0.6945 under decade and 500-event shuffles. The strong inclusive association recurs here too. The past-only result in Indonesia does not generalize uniformly to these four areas.

These additional regions are a geographic check chosen by the analysts. They have no sampling design for inference about all earthquake zones. The registries can share changes in network quality and magnitude determination. Even a genuine rank association for already observed earthquakes need not improve prospective forecasts of time, place or magnitude over seismicity models. Such a claim would call for a frozen, time-stamped protocol with as-of catalogs, comparison forecasts, proper scoring at the intended horizon and independent prospective testing.

## 7. Reproduction

The archive includes the two catalog extracts and manifests. The public [USGS event service](https://earthquake.usgs.gov/fdsnws/event/1/) is needed only for an optional fresh query. The two regional groups contain 87,986 analyzed earthquakes in total. The tables use rounded numbers. Replays compute from event rows.

Compile the C++17 source as specified in the study README. The main script builds the Lorenz curve implicitly with a tree of counts and energy sums, rounds the scores to ten decimals and uses midranks. It compares both alignments to direct calculations on 8,800 test rows, alongside rolling-window and pairwise AUC checks. The independent script uses a histogram integral and a second implementation of the Kolkata crossing. It also enumerates small chronologies. The exact comparison script exhausts all permutations of seven marks under several label definitions. The Lean file checks algebra for growth of $G_+$, the threshold transition and the sum of wins given a grouping by matched exchanges. The distributional, catalog and history-exchange arguments are outside Lean.

For an optional comparison with the external program, first inspect and separately obtain the [pinned source](https://github.com/soumya-84/gk_earthquake/blob/7ccc28f3f2ae08dde9c57936d2ad51332749c95a/gk_reset.c). The source comparison script verifies its digest and runs it on the primary extract. All ordinary numerical tests can be run without that external file.
