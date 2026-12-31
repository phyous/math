# Cost and error model review · 31 December 2026

The original count assumes every letter costs a pulse, and a repeated command at the same slot has the same error regardless of history. The history-dependent and virtual-phase variants are controls on different assumptions. In particular, the two-pulse bound allows no coherent dependence of charged errors on the surrounding phases. McKay et al. already provide the nominal decomposition. These finite model results are one finding. They have not been verified on hardware.

## Reproducing the memory certificates

Run `uv run --python 3.12 pulse_history.py` with assertions enabled. It needs only the adjacent JSON file. Floating-point optimization was used to find candidate supports. The verifier reconstructs every rotation, unperturbed product and first derivative from integer matrices. Products are scaled by the appropriate power of the denominator. All large sums and all dual comparisons are exact integers. Floating point is used only for printing the two mean values.

* The two short functional dictionaries encode the impossibility checks. Entries are indexed by zero-based slot, suffix digits and coordinate \(81t+9i+j\) for generator \(t\) and row and column \(i,j\) of the moment matrix. Label digits are \(+x,-x,+y,-y,+z,-z\) in order starting at zero.
* In the cap-attaining samplers each representative has probability \(x_w/d\) and is relabeled uniformly over 24 rotations. The checker expands the distribution onto all physical words. It verifies normalization, every moment and the derivatives at every occupied context. Unoccupied contexts have zero contribution. The quarter-turn and \(V\) constructions respectively have 3,882 and 10,704 physical words with positive mass.
* The dual coefficients are \(y/e\). The fields beginning with “nom” refer to nominal moment entries. For **each** word the average over its relabelings of the certified linear functional of nominal and derivative columns is at most the word length. Its value at the target moments, with zero derivatives, agrees exactly with the primal mean. Relabeling preserves feasibility so the lower bound applies also to asymmetric laws. The checks range over 9,331 words through cap five and 55,987 through cap six, including repetitions and adjacent inverse pairs.

For the phase control run `uv run --python 3.12 pulse_virtual.py`. In the analytic lower bound the perturbation is a common angle increment about each signed axis, which the static model allows. The short symbolic check tests independent generators in the two charged slots.

The full memory lower bound needs quarter-turn products to permute the menu. The overlap of the last two slots also has to include words ending at the penultimate slot. The V proof treats one previous command only. Longer V histories remain open in this calculation.
