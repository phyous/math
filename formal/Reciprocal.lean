import Std

namespace StudyReciprocal

/- Algebra after clearing positive denominators. -/
theorem determinantPlane (d n a b : Int) :
    d*d + (-n*b)*(n*a) = d^2 - n^2*a*b := by
  grind

theorem productRadius (a b x y : Int) (r : Nat)
    (hx : x.natAbs ≤ r) (hy : y.natAbs ≤ r) :
    ((a+x)*(b+y)-a*b).natAbs ≤ (a.natAbs+b.natAbs)*r+r*r := by
  rw [show (a+x)*(b+y)-a*b = a*y+b*x+x*y by grind, Nat.add_mul]
  refine Nat.le_trans (Int.natAbs_add_le _ _) (Nat.add_le_add ?_ ?_)
  · refine Nat.le_trans (Int.natAbs_add_le _ _) (Nat.add_le_add ?_ ?_)
    · rw [Int.natAbs_mul]; exact Nat.mul_le_mul_left _ hy
    · rw [Int.natAbs_mul]; exact Nat.mul_le_mul_left _ hx
  · rw [Int.natAbs_mul]; exact Nat.mul_le_mul hx hy

theorem determinantRadius (a b c d x y z w : Int) (r : Nat)
    (hx : x.natAbs ≤ r) (hy : y.natAbs ≤ r)
    (hz : z.natAbs ≤ r) (hw : w.natAbs ≤ r) :
    ((a+x)*(d+w)+(b+y)*(c+z) - (a*d+b*c)).natAbs
       ≤ (a.natAbs+d.natAbs+b.natAbs+c.natAbs)*r + 2*r*r := by
  rw [show (a+x)*(d+w)+(b+y)*(c+z) - (a*d+b*c)
      = ((a+x)*(d+w)-a*d)+((b+y)*(c+z)-b*c) by grind]
  refine Nat.le_trans (Int.natAbs_add_le _ _) ?_
  refine Nat.le_trans (Nat.add_le_add (productRadius a d x w r hx hw)
    (productRadius b c y z r hy hz)) ?_
  grind

def series : Nat → Nat
  | 0 => 0
  | m+1 => 16 * series m + 1

theorem evenTail (m : Nat) : 15*series m+1=16^m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [series, Nat.pow_succ, ← ih]
    omega

theorem evenReturns (p q yp zn : Int) (zeroY : p - yp = 0)
    (zeroZ : q - zn = 0) :
    p + yp + q + zn = 2*(p+q) := by
  omega

theorem dyadicGap (a b : Nat) (sep : 2*a ≤ b ∨ 2*b ≤ a) :
    a ≤ 2*((a-b)+(b-a)) := by
  omega

theorem energyLoss (d t h b : Int) :
    2*d*t^2*h*b - d^2*h^2 ≤ t^4*b^2 := by
  have hsq : 0 ≤ (d*h - t^2*b)*(d*h - t^2*b) := by
    rw [← Int.natAbs_mul_self]
    omega
  grind

#print axioms determinantPlane
#print axioms productRadius
#print axioms determinantRadius
#print axioms evenTail
#print axioms evenReturns
#print axioms dyadicGap
#print axioms energyLoss

end StudyReciprocal
