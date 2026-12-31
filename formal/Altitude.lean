import Std

namespace StudyAltitude

open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/- The sharper root injection uses the final maximum, not the old value. -/
theorem injection (b m s p : R) (hs : 0 ≤ s) (hp : s ≤ p)
    (hm : p ≤ m) (hb : b+s ≤ m) :
    (b+s)*(b+s)-b*b ≤ 2*p*m-p*p := by
  have h := mul_nonneg hs (show 0 ≤ m-b-s by grind)
  have k := mul_nonneg (show 0 ≤ p-s by grind) (show 0 ≤ 2*m-p-s by grind)
  grind

/- A vertex rising by t receives at most twice the new upper bound
   times t in squared-value increase. The same estimate holds if its
   previous maximum was greater than its present value. -/
theorem peakChange (a t m old : R) (ha : 0 ≤ a) (ht : 0 ≤ t)
    (ho : a ≤ old) (hm : a+t ≤ m) :
    (a+t)*(a+t)-old*old ≤ 2*t*m := by
  have h := mul_nonneg (show 0 ≤ old-a by grind) (show 0 ≤ old+a by grind)
  have j := mul_nonneg ht (show 0 ≤ 2*m-2*a-t by grind)
  grind

/- Twice the change of the current weighted energy on one nonroot edge. -/
omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem energyIdentity (p b d r : R) :
    r*(r-1)*((b+d-p*d)*(b+d-p*d)-(b+d)*(b+d)) +
    r*(r+1)*((b+p*d)*(b+p*d)-b*b) =
    2*p*(2*r*b*d-(r*(r-1)-p*r*r)*d*d) := by
  grind

theorem radialLoss (p r : R) (hr : 2 ≤ r) :
    (1-2*p)*r*r ≤ 2*(r*(r-1)-p*r*r) := by
  have h := mul_nonneg (show 0 ≤ r by grind) (show 0 ≤ r-2 by grind)
  grind

private theorem square (a : R) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact mul_nonneg h h
  · have h' : 0 ≤ -a := by grind
    have s := mul_nonneg h' h'
    grind

/- Eliminate the two peak norms from the energy inequalities without
   dividing by a possible zero or introducing square roots. -/
theorem coupled (p u z y : R) (hp : 0 < p)
    (peaks : u*u+z*z ≤ 2*p*u-p*p+2*p*y*z)
    (energy : 7*p*y*y ≤ 2*u-p+2*y*z) :
    17*y*y ≤ 10 := by
  have s := square (3*(u-p)-2*p)
  have t := square (3*(z-p*y)-2*p*y)
  have a := mul_nonneg (show 0 ≤ p by grind)
    (show 0 ≤ 2*u-p+2*y*z-7*p*y*y by grind)
  have h : 17*p*p*y*y ≤ 10*p*p := by grind
  by_cases g : 17*y*y ≤ 10
  · exact g
  · have bad := mul_pos (mul_pos hp hp) (show 0 < 17*y*y-10 by grind)
    grind

theorem farPeak (p u z y : R) (hz : 0 ≤ z)
    (peaks : u*u+z*z ≤ 2*p*u-p*p+2*p*y*z) :
    z ≤ 2*p*y ∨ z = 0 := by
  have h := square (u-p)
  by_cases k : z ≤ 2*p*y
  · exact Or.inl k
  · by_cases t : z = 0
    · exact Or.inr t
    · have a := mul_pos (show 0 < z by grind) (show 0 < z-2*p*y by grind)
      grind

#print axioms injection
#print axioms peakChange
#print axioms energyIdentity
#print axioms radialLoss
#print axioms coupled
#print axioms farPeak
end StudyAltitude
