import Std
namespace StudyScaffolds

theorem square (a : Rat) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact Rat.mul_nonneg h h
  · have p := Rat.mul_nonneg (show 0 ≤ -a by grind) (show 0 ≤ -a by grind)
    grind

/- x is signed horizontal displacement in the designated child direction.
   t and e are vertical displacement and Euclidean edge length. -/
theorem tangent (v s x t e : Rat)
    (hs : 0 ≤ s) (he : 0 ≤ e)
    (hs2 : s*s = 1+v*v) (he2 : e*e = t*t+x*x) :
    t + v*x ≤ s*e := by
  have pos := Rat.mul_nonneg hs he
  have sq : (s*e)*(s*e) = (t+v*x)*(t+v*x)+(x-v*t)*(x-v*t) := by
    calc
      _ = (s*s)*(e*e) := by grind
      _ = (1+v*v)*(t*t+x*x) := by rw [hs2,he2]
      _ = _ := by grind
  by_cases h : t + v*x ≤ s*e
  · exact h
  · have p := Rat.mul_pos (show 0 < t+v*x-s*e by grind)
        (show 0 < t+v*x+s*e by grind)
    have q := square (x-v*t)
    grind

/- For a fork displaced horizontally by z, d below its earliest possible
   depth, child shifts a,b and delays p,q cancel in the slack bound. -/
theorem fork (v z d a b p q : Rat)
    (ha : a ≤ v*p) (hb : -b ≤ v*q) :
    (v*(d-p)-(z-a))+(v*(d-q)+(z-b)) ≤ 2*v*d := by
  grind

/- Scaled excess in the proof, allowing nonzero stem and edge slack. -/
theorem excess (v s sum root slack diff : Rat)
    (hv : 0 ≤ v) (cap : v ≤ 1) (hs : 1 ≤ s)
    (hs2 : s*s = 1+v*v) (allD : 0 ≤ sum) (stemD : 0 ≤ root)
    (hslack : slack ≤ 2*v*sum)
    (hbound : s*s*(sum+root)-s*root-v*slack ≤ diff) :
    0 ≤ diff := by
  have d := Rat.mul_le_mul_of_nonneg_left hslack hv
  have h := Rat.mul_nonneg (show 0 ≤ 1-v by grind) (show 0 ≤ 1+v by grind)
  have u := Rat.mul_nonneg (show 0 ≤ 1-v*v by grind) allD
  have r := Rat.mul_nonneg (show 0 ≤ s*s-s by
    have h := Rat.mul_nonneg (show 0 ≤ s by grind) (show 0 ≤ s-1 by grind)
    grind) stemD
  rw [hs2] at hbound r
  grind

#print axioms square
#print axioms tangent
#print axioms fork
#print axioms excess
end StudyScaffolds
