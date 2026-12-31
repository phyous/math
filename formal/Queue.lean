import Std
namespace StudyQueue

/- A run before the switch. There are s early high transmissions, f further
   high transmissions, and b pending selected high packets. All high arrivals
   after the last omitted high belong to the plan. -/
theorem prefixCount (B s f b early late : Int)
    (hb : 2 ≤ B) (hf : 0 ≤ f)
    (cap : early ≤ B*s) (kept : late ≤ f+b) :
    early+late ≤ B*(s+f)+b := by
  have h := Int.mul_nonneg (show 0 ≤ B-1 by omega) hf
  grind

/- A connected component of slots protected by saturation. -/
theorem component (B width prior incoming : Int)
    (hb : 2 ≤ B) (span : B ≤ width)
    (cap : prior ≤ B-1) (count : incoming ≤ width) :
    B*(prior+incoming) ≤ (2*B-1)*width := by
  have p := Int.mul_nonneg (show 0 ≤ B-1 by omega) (show 0 ≤ width-B by omega)
  have q := Int.mul_nonneg (show 0 ≤ B by omega) (show 0 ≤ width-incoming by omega)
  have t := Int.mul_nonneg (show 0 ≤ B by omega) (show 0 ≤ B-1-prior by omega)
  grind

theorem clipped (span prior incoming : Int) (p : prior ≤ span)
    (q : incoming ≤ span) : prior+incoming ≤ 2*span := by omega

open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
  [Std.LawfulOrderLT R] [OrderedRing R]

/- P,Q are the comparator's rewards from the prefix and suffix arrivals.
   A,F are the policy's two transmission totals. W is the pending value. -/
theorem frontier (B r V P Q A F W : R)
    (b : r ≤ B) (p : 1 ≤ r)
    (pre : P ≤ B*A+W) (alternate : P ≤ A+W+(B-1)*V)
    (post : W+Q ≤ r*F) :
    P+Q ≤ r*(A+F)+(B-r)*V := by
  by_cases h : A ≤ V
  · have u := mul_nonneg (show 0 ≤ B-r by grind) (show 0 ≤ V-A by grind)
    grind
  · have u := mul_nonneg (show 0 ≤ r-1 by grind) (show 0 ≤ A-V by grind)
    grind

theorem forcedLoss (B r V e opt gain : R)
    (hr : 0 ≤ r) (upper : gain ≤ V+(B-1)*e)
    (lower : B*V-(2*B-1)*e ≤ opt) :
    (B-r)*V-(2*B-1+r*(B-1))*e ≤ opt-r*gain := by
  have p := mul_nonneg hr (show 0 ≤ V+(B-1)*e-gain by grind)
  grind

#print axioms prefixCount
#print axioms component
#print axioms clipped
#print axioms frontier
#print axioms forcedLoss
end StudyQueue
