# Roman WFI 1400 · observational companion

[Read the report](note.md) · [Full public study](https://phyous.github.io/roman-1400/) · [Original snapshot](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6)

This study concerns follow-up candidates. A match to earlier observations or an updated orbit can change their status. There is no claim of discovery priority.

Run `python3 check.py` here with Python 3.11 or newer. The program checks the follow-up filter, withheld-position controls, raw-readout summary, pair and variable counts, second search and mean cluster shapes. From the repository root `python3 scripts/check.py --lean` also checks that the compact Lean tables agree with these CSVs. Only the shortlist and two readout counts are in Lean.

The [full replay instructions](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6#replaying-the-evidence) cover individual images, source selection and the Python environment. Large image products stay in that archive. All local CSVs are unmodified extracts of the same revision.

| Local files | Directory in the original Roman study |
|---|---|
| cases, motion and observations | data |
| Tables in review | Corresponding review folders |
| Tables in readouts | extension/ramps/release |
| ranges, extended and far | extension/range/release |
| additional | extension/scan/release |
| W14_phase, W53_local and changes | extension/changes/release, with verdicts.csv renamed changes.csv |
| clusters | extension/deep/release |

The data come from the Roman archive at MAST and from the surveys and catalogues acknowledged in the linked reports. Please retain those attributions when reusing tables.
