import Std

/-! Partial signed subspace inversion on the Gaussian recurrence. -/
namespace StudyTransition

def G (q : Int) : Nat → Nat → Int
  | 0, 0 => 1
  | 0, _+1 => 0
  | _+1, 0 => 1
  | h+1, j+1 => G q h j + q^(j+1)*G q h (j+1)

def mu (q : Int) : Nat → Int
  | 0 => 1
  | j+1 => -(q^j * mu q j)

def partialSum (q : Int) (h : Nat) : Nat → Int
  | 0 => G q h 0
  | j+1 => partialSum q h j + mu q (j+1) * G q h (j+1)

theorem base (q : Int) (n : Nat) : G q n 0 = 1 := by
  cases n <;> rfl

theorem zeroAbove (q : Int) (n j : Nat) (hj : n < j) : G q n j = 0 := by
  induction n generalizing j with
  | zero => cases j <;> simp [G] at * <;> omega
  | succ n ih =>
    cases j with
    | zero => omega
    | succ j => simp [G, ih j (by omega), ih (j+1) (by omega)]

theorem gaussianNonnegative (q : Int) (hq : 0 ≤ q) (n j : Nat) : 0 ≤ G q n j := by
  induction n generalizing j with
  | zero => cases j <;> simp [G]
  | succ n ih =>
    cases j with
    | zero => simp [G]
    | succ j =>
      exact Int.add_nonneg (ih j) (Int.mul_nonneg (Int.pow_nonneg hq) (ih (j+1)))

theorem cancellation (q : Int) (h j : Nat) :
    partialSum q (h+1) j = mu q j * q^j * G q h j := by
  induction j with
  | zero => simp [partialSum, base, mu]
  | succ j ih =>
    rw [partialSum, ih, G, mu]
    grind

theorem inversion (q : Int) (h j : Nat) (hj : h < j) :
    partialSum q (h+1) j = 0 := by
  rw [cancellation, zeroAbove q h j hj, Int.mul_zero]

theorem truncation (q : Int) (hq : 0 ≤ q) (h j : Nat) :
    (partialSum q (h+1) j).natAbs ≤ (mu q (j+1) * G q (h+1) (j+1)).natAbs := by
  have hn := gaussianNonnegative q hq h j
  have hp := gaussianNonnegative q hq h (j+1)
  have hk := Int.mul_nonneg (show 0 ≤ q^(j+1) from Int.pow_nonneg hq) hp
  have ha : (G q h j).natAbs ≤ (G q (h+1) (j+1)).natAbs := by
    rw [G]
    omega
  rw [cancellation, Int.natAbs_mul, Int.natAbs_mul (mu q (j+1)), mu,
      Int.natAbs_neg, Int.mul_comm (mu q j)]
  exact Nat.mul_le_mul_left _ ha


theorem layerExponent (n a j i : Int) :
    2*((a+j)*(n-i-j)+j*a+i*(n-i)-n*(a+j)-i*(n-i-j))+j*(j-1)
    = -2*a*i-j*(j+1) := by
  grind

theorem shortCorrection (u r i : Int) (h : i ≤ u) (j : i ≤ r) :
    i*(u+r-i) ≤ u*r := by
  have hpos := Int.mul_nonneg (show 0 ≤ u-i by omega) (show 0 ≤ r-i by omega)
  grind

theorem longCorrection (l i : Int) : 4*i*(l-i) ≤ l*l := by
  have h : 0 ≤ (l-2*i)*(l-2*i) := by
    by_cases k : 0 ≤ l-2*i
    · exact Int.mul_nonneg k k
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  grind

theorem localDefect (r full selected projected : Nat)
    (ker : projected + selected ≤ r)
    (piv : full ≤ selected + 2*projected) :
    selected ≤ 2*r - full := by
  omega

theorem spectralCost (v j h t k : Nat)
    (jk : 1 ≤ j) (hk : h+k ≤ v) (ht : t ≤ h) :
    v-h ≤ j*(v-h-k) + k*(h+1-t) := by
  have a := Nat.mul_le_mul_right (v-h-k) jk
  have b := Nat.mul_le_mul_left k (show 1 ≤ h+1-t by omega)
  rw [Nat.one_mul] at a
  rw [Nat.mul_one] at b
  omega

theorem squareNonneg (z : Int) : 0 ≤ z*z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

/-- Twice the cost in the refined rank estimate of §3.1. -/
def energy (n l t v : Int) : Int :=
  n*l + t*(2*t+n-2*l) + v*(v-n)

theorem smallLoss (n l t v : Int) (h : 2*t ≤ n) (hv : v ≤ t) :
    3*n*l-l*l ≤ 3*energy n l t v := by
  have a := squareNonneg (3*t-l)
  have b := Int.mul_nonneg (show 0 ≤ t-v by omega) (show 0 ≤ n-t-v by omega)
  have id : 3*energy n l t v - (3*n*l-l*l) =
      (3*t-l)*(3*t-l) + 3*((t-v)*(n-t-v)) := by
    unfold energy
    grind
  omega

theorem largeLoss (n l t v : Int) (h : n ≤ 2*t) (hl : l ≤ n+t) :
    3*n*n ≤ 4*energy n l t v := by
  have a := squareNonneg (2*v-n)
  have b := Int.mul_nonneg (show 0 ≤ 2*t-n by omega) (show 0 ≤ t+n-l by omega)
  have id : 4*energy n l t v - 3*n*n =
      (2*v-n)*(2*v-n) + 4*((2*t-n)*(t+n-l)) := by
    unfold energy
    grind
  omega

#print axioms squareNonneg
#print axioms smallLoss
#print axioms largeLoss

#print axioms base
#print axioms zeroAbove
#print axioms gaussianNonnegative
#print axioms cancellation
#print axioms inversion
#print axioms truncation
#print axioms layerExponent
#print axioms shortCorrection
#print axioms longCorrection
#print axioms localDefect
#print axioms spectralCost
end StudyTransition
