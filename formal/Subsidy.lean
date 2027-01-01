import Std

namespace StudySubsidy

/- Values and transfers are integers after choosing common units.
   Allocation 1 represents service. -/
theorem priceEquality (s t p q : Int)
    (st : s - p ≥ s - q) (ts : t - q ≥ t - p) :
    p = q := by
  omega

theorem toZero (s z p lose zero x : Int)
    (ir : 0 ≤ s - p) (above : z > s) (nonneg : s ≥ 0)
    (split : -lose ≥ z - p)
    (service : x = 0 ∨ x = 1)
    (truthAtZero : -zero ≥ -lose)
    (truthAtZ : -lose ≥ z*x - zero) :
    x = 0 ∧ zero = lose ∧ -zero ≥ z-s := by
  rcases service with rfl | rfl <;> simp at * <;> omega

/- The alternative win may come from a third report. -/
theorem comparisonThroughThirdReport (s t u p q r : Int)
    (st : s - p ≥ s - q) (ts : t - q ≥ t - p)
    (ut : u - r ≥ u - q) (tu : t - q ≥ t - r) :
    p = r :=
  (priceEquality s t p q st ts).trans (priceEquality u t r q ut tu).symm

/- Multiplying by the probability mass of the zero type.
   P = positive mass, Z = zero mass. -/
theorem dilutedCharge (P Z gap transfer : Nat)
    (mass : P ≤ Z) (fee : gap ≤ transfer) :
    (P+Z)*gap ≤ 2*(Z*transfer) := by
  calc
    _ ≤ (Z+Z)*transfer := Nat.mul_le_mul (Nat.add_le_add_right mass Z) fee
    _ = _ := by simp [Nat.add_mul, Nat.two_mul]

theorem mixtureSum (w c b : Nat → Nat) (A C n : Nat)
    (base : w 0 = 0 ∧ c 0 = 0 ∧ b 0 = 0)
    (step : ∀ i, i < n →
      w (i+1) + A*c i + C*b i ≤ w i + A*c (i+1) + C*b (i+1)) :
    w n ≤ A*c n + C*b n := by
  induction n with
  | zero => simp [base.1]
  | succ n ih =>
    have prev := ih (by intro j hj; exact step j (by omega))
    have added := step n (by omega)
    omega

theorem fundBound (F W D B repayment cap : Int)
    (recovered : repayment ≤ W)
    (balance : D = B - repayment)
    (subsidy : D ≤ cap) (feasible : W ≤ F) :
    B ≤ F+cap := by
  omega

theorem exactGap (p t : Int) :
    3*t*t+2*p*t+p*p - max (2*t*t+4*p*t) (3*t*t+p*t+2*p*p)
      = min ((t-p)*(t-p)) (p*(t-p)) := by
  simp [Int.max_def, Int.min_def]
  split <;> split <;> grind

#print axioms priceEquality
#print axioms toZero
#print axioms comparisonThroughThirdReport
#print axioms dilutedCharge
#print axioms mixtureSum
#print axioms fundBound
#print axioms exactGap

end StudySubsidy
