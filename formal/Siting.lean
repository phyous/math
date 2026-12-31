import Std
namespace StudySiting

/-! The coalition inequality uses exact rational quantities.
F is fake unlifted cost, V is coalition travel to fake centers at true
locations, T is total truthful cost and t is one selected member's cost.
m is the reported mass at its chosen center, q is its comparison mass.
A is the welfare factor, b the improvement threshold and l the lift. -/
theorem collective (A b l F V T : Rat)
    (lpos : 0 < l) (Fpos : 0 ≤ F) (Vpos : 0 ≤ V)
    (choice : A+1 ≤ (b-A)*l)
    (budget : T ≤ A*(F+V))
    (gain : b*V ≤ T) :
    T+F+V ≤ b*(l*F) := by
  have P := Rat.mul_le_mul_of_nonneg_right choice (show 0 ≤ F+V by grind)
  have Q := Rat.mul_le_mul_of_nonneg_left
    (show (b-A)*(F+V) ≤ b*F by grind) (show 0 ≤ l by grind)
  grind

theorem member (b l F V T m q t d : Rat)
    (bpos : 1 ≤ b) (dpos : 0 ≤ d) (spos : 0 ≤ l*F)
    (mpos : 0 < m) (heavy : m ≤ q)
    (fund : T+F+V ≤ b*(l*F))
    (average : q*t ≤ q*d + T+F+V) :
    m*t ≤ b*(m*d+l*F) := by
  by_cases ht : d ≤ t
  · have P := Rat.mul_nonneg (show 0 ≤ q-m by grind) (show 0 ≤ t-d by grind)
    have Q := Rat.mul_nonneg (show 0 ≤ b-1 by grind)
      (Rat.mul_nonneg (show 0 ≤ m by grind) dpos)
    grind
  · have Q := Rat.mul_nonneg (show 0 ≤ b-1 by grind)
      (Rat.mul_nonneg (show 0 ≤ m by grind) dpos)
    have X := Rat.mul_nonneg (show 0 ≤ b by grind) spos
    have R := Rat.mul_le_mul_of_nonneg_left (show t ≤ d by grind) (show 0 ≤ m by grind)
    grind

#print axioms collective
#print axioms member
end StudySiting
