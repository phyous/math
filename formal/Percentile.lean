import Std

namespace StudyPercentile
open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/- K is the sum excluding the last score b. Candidate mass near the
   optimum has to exceed the supply of voters outside its ball. -/
theorem firstCut (a K b : R) (many : K < (K+1)*a) :
    (K+b)*(1-a) < a+b*(1-a) := by
  grind

/- h supports w over c, y puts w last, and the remaining x voters
   contribute at least r to c and exactly t to w per ballot. -/
theorem pairBound (K g r t h x y : R)
    (hr : g ≤ r) (ht : 0 ≤ K+t) (mass : h+x+y = 1)
    (column : g*y + r*x ≤ K*h)
    (last : K*y ≤ h + t*x) :
    K*r+g*t ≤ (K*K-g + (K*r+g*t) + (r+K*t))*h := by
  have a := mul_nonneg ht (show 0 ≤ K*h-g*y-r*x by grind)
  have b := mul_nonneg (show 0 ≤ r-g by grind)
    (show 0 ≤ h+t*x-K*y by grind)
  have c : (h+x+y)*(K*r+g*t) = K*r+g*t := by rw [mass]; grind
  grind

/- Unnormalized masses of the single-rank extremizer. Both cut
   inequalities bind simultaneously at these masses. -/
omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem tight (K g r t : R) :
    g*(r+K*t)+r*(K*K-g) = K*(K*r+g*t) ∧
    K*(r+K*t) = (K*r+g*t)+t*(K*K-g) := by
  grind

/- A matched near voter with a near top choice forces distance ≤ 4R.
   u ranks w at least as high as v's first choice f. -/
theorem nearTop (radius cw uw uc uf cf vf vc : R)
    (uNear : uc ≤ radius) (vNear : vc ≤ radius)
    (winner : uw ≤ uf) (first : vf ≤ vc)
    (tri1 : cw ≤ uc+uw) (tri2 : uf ≤ uc+cf) (tri3 : cf ≤ vc+vf) :
    cw ≤ 4*radius := by
  grind

#print axioms firstCut
#print axioms pairBound
#print axioms tight
#print axioms nearTop
end StudyPercentile
