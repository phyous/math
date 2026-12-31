import Std

namespace StudyQuadratures

-- Finite rational form of the conditional estimate. Each sample is
-- (weight, complex wave amplitude, complex gradient in one direction).
structure Sample where
  w : Rat
  a : Rat
  b : Rat
  x : Rat
  y : Rat

def mass : List Sample → Rat
  | [] => 0
  | s::t => s.w*(s.a*s.a+s.b*s.b) + mass t

def moment : List Sample → Rat
  | [] => 0
  | s::t => s.w*(s.x*s.x+s.y*s.y) + moment t

def cr : List Sample → Rat
  | [] => 0
  | s::t => s.w*(s.a*s.x+s.b*s.y) + cr t

def ci : List Sample → Rat
  | [] => 0
  | s::t => s.w*(s.a*s.y-s.b*s.x) + ci t

theorem square (x : Rat) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Rat.mul_nonneg h h
  · have hn : 0 ≤ -x := by grind
    have z := Rat.mul_nonneg hn hn
    grind

theorem residual (s : Sample) (m u v : Rat) (hw : 0 ≤ s.w) :
    0 ≤ m*m*(s.w*(s.x*s.x+s.y*s.y)) +
       (u*u+v*v)*(s.w*(s.a*s.a+s.b*s.b)) -
       2*m*(u*(s.w*(s.a*s.x+s.b*s.y)) + v*(s.w*(s.a*s.y-s.b*s.x))) := by
  have nn : 0 ≤ (m*s.x-s.a*u+s.b*v)*(m*s.x-s.a*u+s.b*v) +
                (m*s.y-s.b*u-s.a*v)*(m*s.y-s.b*u-s.a*v) := by
    have z := square (m*s.x-s.a*u+s.b*v)
    have k := square (m*s.y-s.b*u-s.a*v)
    grind
  have k := Rat.mul_nonneg hw nn
  grind

theorem finiteResidual (l : List Sample) (m u v : Rat)
    (hw : ∀ s ∈ l, 0 ≤ s.w) :
    0 ≤ m*m*moment l+(u*u+v*v)*mass l-2*m*(u*cr l+v*ci l) := by
  induction l with
  | nil => simp [moment,mass,cr,ci] <;> grind
  | cons s t ih =>
    have hn := residual s m u v (hw s (by simp))
    have ht := ih (by grind)
    simp only [moment,mass,cr,ci]
    grind

theorem conditionalCauchy (l : List Sample)
    (hw : ∀ s ∈ l, 0 ≤ s.w) (hm : 0 < mass l) :
    cr l*cr l+ci l*ci l ≤ mass l*moment l := by
  have h := finiteResidual l (mass l) (cr l) (ci l) hw
  apply Classical.byContradiction
  intro hn
  have hk := Rat.mul_pos hm
    (show 0 < cr l*cr l+ci l*ci l - mass l*moment l by grind)
  grind

-- In (7) the observed real and imaginary parts pay opposite signs.
-- Bo, Bi, Bc are integrated squares divided by p. Capital R, I, C are
-- squares of conditional means divided by m. Retain the hidden loss Bc.
theorem hiddenLoss (Bo Bi Bc R I C E : Rat)
    (observed : Bo+Bi ≤ E) (hi : I ≤ Bi) (hc : C ≤ Bc) :
    2*Bo-(Bo+Bi+Bc)+(R+I+C) ≤ E+R-I := by
  grind

-- Linear support and complementary slackness in scalar trace notation.
theorem supportBound (h g d t k : Rat)
    (identity : h=g+t-d) (relative : d ≤ t+k) (slack : k ≤ 0) :
    g ≤ h := by grind

-- Bound the determinant correction in the low-variance branch.
-- d ≤ a and 4de ≥ 1. Multiplying the difference by 4a
-- avoids division at the endpoint.
theorem smallAxis (d e a : Rat)
    (hd : 0 ≤ d) (ha : d ≤ a) (hp : 1 ≤ 4*d*e) :
    1 - 4*a*a ≤ 4*a*(e-d) := by
  have he : 0 ≤ e := by
    by_cases h : 0 ≤ e
    · exact h
    · have z := Rat.mul_nonneg hd (show 0 ≤ -e by grind)
      grind
  have z := Rat.mul_nonneg (show 0 ≤ a-d by grind) (show 0 ≤ a+e by grind)
  grind

#print axioms square
#print axioms residual
#print axioms finiteResidual
#print axioms conditionalCauchy
#print axioms hiddenLoss
#print axioms supportBound
#print axioms smallAxis

end StudyQuadratures
