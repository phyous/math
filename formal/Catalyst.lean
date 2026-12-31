import Std

namespace StudyCatalyst

-- x.1 is the hot drop. x.2.1 is the cold gain. x.2.2 is the
-- signed log-catalyst drop in units of inverse cold temperature.
abbrev Edge := Rat × Rat × Rat

def hot : List Edge → Rat
  | [] => 0
  | x :: xs => x.1 + hot xs
def cold : List Edge → Rat
  | [] => 0
  | x :: xs => x.2.1 + cold xs
def pot : List Edge → Rat
  | [] => 0
  | x :: xs => x.2.2 + pot xs

theorem strict_chain (b : Rat) (l : List Edge)
    (h : ∀ x ∈ l, b*x.1 < x.2.1 + x.2.2) (hne : l ≠ []) :
    b*hot l < cold l + pot l := by
  induction l with
  | nil => contradiction
  | cons a xs ih =>
    have h0 := h a (by simp)
    simp only [hot, cold, pot, Rat.mul_add]
    by_cases e : xs = []
    · subst xs
      simp only [hot, cold, pot]
      grind
    · have hi := ih (fun x hx => h x (by simp [hx])) e
      grind

theorem closed_bound (b r : Rat) (l : List Edge)
    (h : ∀ x ∈ l, b*x.1 < x.2.1 + x.2.2) (hne : l ≠ [])
    (cycle : pot l = 0) (floor : b ≤ r)
    (choice : b*hot l < cold l → 0 < hot l → r*hot l ≤ cold l) :
    r*hot l ≤ cold l := by
  have ht := strict_chain b l h hne
  rw [cycle, Rat.add_zero] at ht
  by_cases ep : 0 < hot l
  · exact choice ht ep
  · have ha := Rat.mul_le_mul_of_nonneg_right floor (show 0 ≤ -hot l by grind)
    rw [Rat.mul_neg, Rat.mul_neg] at ha
    grind

theorem open_bound (r span : Rat) (l : List Edge)
    (h : ∀ x ∈ l, r*x.1 - x.2.1 ≤ span) :
    r*hot l - cold l ≤ (l.length : Rat) * span := by
  induction l with
  | nil => simp [hot, cold]
           grind
  | cons a xs ih =>
    have h0 := h a (by simp)
    have hi := ih (fun x hx => h x (by simp [hx]))
    simp only [hot, cold, Rat.mul_add, List.length_cons]
    have : ((xs.length+1 : Nat) : Rat) = (xs.length : Rat) + 1 := by simp
    rw [this, Rat.add_mul, Rat.one_mul]
    grind

def stair (d a b : Nat) : Bool :=
  (List.range (d+1)).all fun m =>
    (List.range (d+1)).all fun n =>
      decide (3^n > 2^m → a*m ≤ b*n)

set_option maxRecDepth 3000 in
set_option maxHeartbeats 1000000 in
theorem steps :
    stair 2 1 1 ∧ stair 10 2 3 ∧ stair 18 7 11 ∧ stair 41 12 19 ∧
    3^1 > 2^1 ∧ 3^2 > 2^3 ∧ 3^7 > 2^11 ∧ 3^12 > 2^19 := by
  decide +kernel

#print axioms strict_chain
#print axioms closed_bound
#print axioms open_bound
#print axioms steps
end StudyCatalyst
