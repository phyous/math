import Std

namespace StudyStump

-- Scaled quartic lower bound for the two-point inequality.
def quartic (c w a x : Rat) : Rat :=
  x^4 - 4*w*x^3 + c*x^2 - 4*w*x + a-w

def slope (c w x : Rat) : Rat :=
  4*x^3 - 12*w*x^2 + 2*c*x - 4*w

theorem sq (x : Rat) : 0 ≤ x^2 := by
  rcases (show 0 ≤ x ∨ x ≤ 0 from Rat.le_total) with h | h
  · have := Rat.mul_nonneg h h
    grind
  · have := Rat.mul_nonneg (show 0 ≤ -x by grind) (show 0 ≤ -x by grind)
    grind

theorem remainder (c w a x y : Rat) :
    quartic c w a y - quartic c w a x - slope c w x*(y-x) -
      (c-6*w^2)*(y-x)^2 = (y-x)^2*((y+x-2*w)^2+2*(x-w)^2) := by
  unfold quartic slope
  grind

theorem bound (c w a x y : Rat)
    (pos : 0 < c-6*w^2)
    (test : (slope c w x)^2 ≤ 4*(c-6*w^2)*quartic c w a x) :
    0 ≤ quartic c w a y := by
  let m := c-6*w^2
  let g := slope c w x
  have r0 := sq (x-w)
  have r1 := sq (y+x-2*w)
  have v := Rat.mul_nonneg (sq (y-x))
      (show 0 ≤ (y+x-2*w)^2+2*(x-w)^2 by grind)
  have r := remainder c w a x y
  have h : quartic c w a x + g*(y-x) + m*(y-x)^2 ≤ quartic c w a y := by
    dsimp [m,g]
    grind
  have t : 0 < 4*m := by dsimp [m]; grind
  have sum := sq (g + 2*m*(y-x))
  have t1 : 0 ≤ 4*m*(quartic c w a x + g*(y-x) + m*(y-x)^2) := by
    have : g^2 ≤ 4*m*quartic c w a x := test
    grind
  have goal : 0 ≤ 4*m*quartic c w a y :=
    Rat.le_trans t1 (Rat.mul_le_mul_of_nonneg_left h (by grind))
  apply Classical.byContradiction
  intro bad
  have z := Rat.mul_pos t (show 0 < -quartic c w a y by grind)
  grind

#print axioms sq
#print axioms remainder
#print axioms bound
end StudyStump
