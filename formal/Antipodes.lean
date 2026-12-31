import Std
namespace StudyAntipodes

-- Genus carried by the residual history and the odd part of the first batch.
theorem batchBudget (b p h z total : Nat) (fiber : h + 1 ≤ p)
    (levels : z ≤ (b+1)*h) (part : total ≤ z+b) :
    total+1 ≤ (b+1)*p := by
  have mono := Nat.mul_le_mul_left (b+1) fiber
  rw [Nat.mul_add, Nat.mul_one] at mono
  omega

-- A selected branch has its measured maximum within the stated tolerance.
theorem selectChild (a best eps report err : Rat)
    (width : 0 < eps) (bounded : err < 1) (yes : 0 ≤ report)
    (query : report*eps = max (-eps) (eps-2*(best-a)) + err*eps) :
    best-a < eps := by
  have neg := Rat.mul_lt_mul_of_pos_right bounded width
  have pos := Rat.mul_le_mul_of_nonneg_right yes (show 0 ≤ eps by grind)
  grind

-- Quadratic comparison in one match. e is the largest permitted deficit
-- of the selected half, before dividing by the root branching factor.
theorem tournament (u other e : Rat) (h : other ≤ u+e) (hu : 0 ≤ u)
    (ho : 0 ≤ other) (he : 0 ≤ e) :
    u^2 + other^2 ≤ 2*(u+e)^2 := by
  have a := Rat.mul_le_mul_of_nonneg_left h ho
  have b := Rat.mul_le_mul_of_nonneg_right h (show 0 ≤ u+e by grind)
  have c := Rat.mul_le_mul_of_nonneg_left (show u ≤ u+e by grind) hu
  have d := Rat.mul_le_mul_of_nonneg_right (show u ≤ u+e by grind) (show 0 ≤ u+e by grind)
  grind

theorem outerBall (norm score step : Rat)
    (h : 0 ≤ norm) (bound : norm ≤ 1) (hp : 0 < step) (win : step ≤ score) :
    norm^2 + step^2 - 2*step*score ≤ 1 - step^2 := by
  have r := Rat.mul_le_mul_of_nonneg_left bound h
  have s := Rat.mul_le_mul_of_nonneg_left win (show 0 ≤ step by grind)
  grind

-- Transverse rotation of the unit vector.  Compare squares first.
theorem obstruction (a delta r b : Rat) (ax : 0 ≤ a) (cap : a ≤ delta)
    (p : r^2=1-delta^2) (q : b^2=1-a^2) :
    (a*r)^2 ≤ (delta*b)^2 := by
  have m := Rat.mul_le_mul_of_nonneg_left cap ax
  have n := Rat.mul_le_mul_of_nonneg_right cap (show 0 ≤ delta by grind)
  have g : (delta*b)^2 - (a*r)^2 = delta^2-a^2 := by grind
  grind

theorem facet (a b m : Rat) (mass : (m+1)*a ≤ 1)
    (small : 0 ≤ b) (opposite : (1-a)*b ≤ a) (dim : 1 ≤ m) :
    m*b ≤ 1 := by
  have u := Rat.mul_le_mul_of_nonneg_left opposite (show 0 ≤ m+1 by grind)
  have v := Rat.mul_le_mul_of_nonneg_right mass small
  grind

#print axioms batchBudget
#print axioms selectChild
#print axioms tournament
#print axioms outerBall
#print axioms obstruction
#print axioms facet
end StudyAntipodes
