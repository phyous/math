import Std

namespace StudyCanopy

/- The proofs use integer units for rational data.  The first statement
   sums last-marginal estimates against a prefix ordering. -/
theorem quietRank (value cost : Nat → Int) (s : Int) (n : Nat)
    (empty : value 0 = 0 ∧ cost 0 = 0)
    (marg : ∀ j, j < n →
      128 * (value (j+1) - value j) ≥ 128 * (cost (j+1) - cost j) + 2*s) :
    128 * value n ≥ 128 * cost n + 2 * (n : Int) * s := by
  induction n with
  | zero => simp [empty.1, empty.2]
  | succ n ih =>
    have p := ih (by intro j hj; exact marg j (by omega))
    have q := marg n (by omega)
    grind

theorem earlierBoundary (B A L extra : Int) (bound : B ≤ A+300000*(L+extra))
    (spent : 1000000*extra ≤ B) (nonnegative : 0 ≤ B) :
    B ≤ 2*(A+300000*L) := by
  omega

theorem slotBound (m B A RL L rL : Int)
    (progress : m ≤ 128*(5*B + 6*RL))
    (base : B ≤ 2*(A+300000*L))
    (earlier : L ≤ RL)
    (nonnegative : 0 ≤ RL)
    (schedule : rL = 10000000000000000000000*RL)
    (paid : rL ≤ m) :
    rL ≤ 2560*A := by
  omega

/- n, lo, hi stand for the scale times the corresponding counts.
   E is the scale times the bound on external moves. -/
theorem twoThresholds (n n₀ lo hi p₀ saving E : Int)
    (quiet : p₀ ≥ -n₀)
    (survival : n₀ ≤ n + lo)
    (progress : 128*saving - 4*n ≥ p₀ + lo + hi - 384*E) :
    128*saving ≥ 3*n + hi - 384*E := by
  omega

theorem coverBound (X Y E b M z : Int)
    (budget : z ≤ 2*b)
    (cover : 512*b ≤ 768*M + 27*z + 512*(27*X + 3*Y + 15*E)) :
    229*b ≤ 384*M + 256*(27*X + 3*Y + 15*E) := by
  omega

theorem jointCharge (X Y E b M H : Int)
    (saving : 128*H ≥ 3*X + Y - 384*E)
    (high : 0 ≤ Y)
    (coverage : 229*b ≤ 384*M + 256*(27*X + 3*Y + 15*E)) :
    229*b ≤ 384*M + 256*(1152*(H+3*E)+15*E) := by
  omega

theorem outputRatio (W b M H E : Int)
    (cost : W ≤ b-H)
    (delay : 100000000*E ≤ M)
    (base : 100000*b ≤ 200002*M)
    (paid : 229*b ≤ 384*M + 256*(1152*(H+3*E)+15*E))
    (positive : 0 < M) :
    100000*W < 199977*M := by
  omega

#print axioms quietRank
#print axioms earlierBoundary
#print axioms slotBound
#print axioms twoThresholds
#print axioms coverBound
#print axioms jointCharge
#print axioms outputRatio

end StudyCanopy
