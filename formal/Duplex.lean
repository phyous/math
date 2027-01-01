import Std

namespace StudyDuplex
open Lean.Grind Lean.Grind.OrderedRing

variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
  [Std.LawfulOrderLT R] [OrderedRing R]

/- A guard which failed at old can never fire after the
   inverse-index allowance has decreased by more than the drift. -/
theorem guard (old new radius before after drift : R)
    (fail : old ≤ radius - before) (move : new - old ≤ drift)
    (decay : after + drift < before) :
    new < radius - after := by grind

/- Rejected flux may have the size of a *sum* of trials.
   Only one absolute error for the remaining marginal enters. -/
theorem trialCharge (f mass a L err init loss rej u d : R)
    (hu : 0 ≤ u) (top : f ≤ mass + err - a*L)
    (bottom : mass - init - loss - u*rej ≤ f)
    (test : rej ≤ 2*d*L) :
    (a - 2*u*d)*L ≤ err + init + loss := by
  have := mul_nonneg hu (show 0 ≤ 2*d*L - rej by grind)
  grind

/- Clearance in encounter units. A first halving is incompatible
   with the displacement bounds on the two bodies. -/
theorem clearance (r t c left right sep : R)
    (budget : 2*c*t + 4*c*c*t*t < r)
    (a : left ≤ c*t+2*c*c*t*t) (b : right ≤ c*t+2*c*c*t*t)
    (initial : 2*r ≤ sep+left+right) : r < sep := by grind

/- Same shifts, different phases. Each end loses at most a quarter. -/
theorem bothShifts (all ok badFuture badPast : R)
    (cover : all ≤ ok+badFuture+badPast)
    (f : 4*badFuture ≤ all) (p : 4*badPast ≤ all) :
    all ≤ 2*ok := by grind

/- Finite-stage approximants to the residual for the reserved prefix. -/
theorem reservation (p pm m mm c a : R)
    (hm : mm ≤ m) (price : a ≤ c)
    (tail : c*(m-mm) ≤ p-pm) (total : c*m ≤ p)
    (nonneg : 0 ≤ mm) :
    pm - a*mm ≤ p - a*m ∧ 0 ≤ p - a*m := by
  have := mul_nonneg (show 0 ≤ c-a by grind) (show 0 ≤ m-mm by grind)
  have := mul_nonneg (show 0 ≤ c-a by grind) (show 0 ≤ m by grind)
  grind

/- Cellwise comparison outside the first rows and columns. -/
theorem offLines (i j u v t : R)
    (hi : 0 ≤ i) (hj : 0 ≤ j) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (a : i ≤ t) (b : j ≤ t) :
    i*i*v + j*j*u ≤ t*(i*v+j*u) := by
  have := mul_nonneg (show 0 ≤ t-i by grind) (mul_nonneg hi hv)
  have := mul_nonneg (show 0 ≤ t-j by grind) (mul_nonneg hj hu)
  grind

/- The witness mass as a fraction of one conditioning event.
   The other conditional law gives the witness measure zero. -/
theorem separation (S a b signal total tv : R)
    (s : 0 < S)
    (lo : a*S ≤ signal) (up : total ≤ b*S)
    (pos : 0 ≤ tv) (lower : signal ≤ tv*total) :
    a ≤ tv*b := by
  have := mul_nonneg pos (show 0 ≤ b*S-total by grind)
  by_cases h : tv*b < a
  · have := mul_pos (show 0 < a-tv*b by grind) s
    grind
  · grind

#print axioms guard
#print axioms trialCharge
#print axioms clearance
#print axioms bothShifts
#print axioms reservation
#print axioms offLines
#print axioms separation
end StudyDuplex
