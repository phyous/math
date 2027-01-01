import Std

namespace StudyGrading
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 850000
variable {R : Type} [CommRing R]
variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- Equation (8). Test traces u=d·τF and v=3d·τG. The weighted test
-- cancels 6τzKF exactly. All errors use e = sqrt(loss·scale).
theorem combine (s u v p w h t c l e : R)
    (base : 1000*(3*s+3*(u-v)) ≤ 1000*(p-6*w+h)+6864*e)
    (weighted : p ≤ 6*w+t+2*c)
    (deficit : t+h ≤ 3*s+6*l)
    (small : 1000*l ≤ e) :
    1000*3*(u-v) ≤ 6870*e + 2000*c := by grind

-- The 21-point smoothing keeps the error below the 16 e budget.
theorem smoothCost (e c a b : R) (he : 0 ≤ e)
    (ha : 1000*a ≤ 3874*e) (hb : 1000*b ≤ 18974*e)
    (hc : 21000*c ≤ 21000*a+500*b+42*e) :
    6870*e+2000*c ≤ 16000*e := by grind

-- Differential test after normalizing the mass by d / sqrt(n).
theorem obstruction (u v a e g : R) (hg : 0 < g)
    (mass : 13*g ≤ 1000*a) (first : 1480*a ≤ 1000*u)
    (second : 1000*v ≤ 1001*a) (upper : 3*(u-v) ≤ 16*e) :
    g < 1000*e := by grind

theorem gain (e g l : R) (hg : 0 < g)
    (scale : e*e = l*g) (test : g < 1000*e) :
    g < 1000000*l := by
  have h : 0 < (1000*e-g)*(1000*e+g) := by
    apply mul_pos <;> grind
  apply Classical.byContradiction
  intro hbad
  have h' : 0 ≤ (g-1000000*l)*g := by
    apply mul_nonneg <;> grind
  grind

#print axioms combine
#print axioms smoothCost
#print axioms obstruction
#print axioms gain
end StudyGrading
