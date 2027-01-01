import Std

namespace StudyBridge

/- The projected cumulative heights on two periods. Cutting after
   height i makes every subsequent strict partial sum positive. -/
def GoodCut (f : Nat → Rat) (n i : Nat) : Prop :=
  i < n ∧ ∀ j, 0 < j → j < n → 0 < f (i+j) - f i

def Lowest (f : Nat → Rat) (n i : Nat) : Prop :=
  i < n ∧ ∀ j, j < n → j ≠ i → f i < f j

variable (f : Nat → Rat) (n : Nat)

theorem minimum_cut (period : ∀ j, j < n → f (n+j) = f j) (i : Nat) :
    GoodCut f n i ↔ Lowest f n i := by
  constructor
  · rintro ⟨hi,h⟩
    refine ⟨hi, ?_⟩
    intro j hj hne
    by_cases ht : i < j
    · have g := h (j-i) (by omega) (by omega)
      rw [show i + (j-i) = j by omega] at g
      grind
    · have g := h (n+j-i) (by omega) (by omega)
      rw [show i + (n+j-i) = n+j by omega, period j hj] at g
      grind
  · rintro ⟨hi,h⟩
    refine ⟨hi, ?_⟩
    intro j hp hj
    by_cases ht : i + j < n
    · have g := h (i+j) ht (by omega)
      grind
    · have hlt : i+j-n < n := by omega
      have g := h (i+j-n) hlt (by omega)
      have e := period (i+j-n) hlt
      rw [show n + (i+j-n) = i+j by omega] at e
      grind

theorem unique_cut (period : ∀ j, j < n → f (n+j) = f j)
    {i j : Nat} (hi : GoodCut f n i) (hj : GoodCut f n j) : i = j := by
  obtain ⟨a,b⟩ := (minimum_cut f n period i).mp hi
  obtain ⟨c,d⟩ := (minimum_cut f n period j).mp hj
  by_cases h : i = j
  · exact h
  · have h1 := b j c (Ne.symm h)
    have h2 := d i a h
    grind

/- Reciprocal edge weights p carry factors k with p*k = 1. -/
theorem conditional_closure (pairs : List (Rat × Rat))
    (unit : ∀ e ∈ pairs, e.1 * e.2 = 1) :
    (pairs.map (fun e => e.1 * e.2)).sum = (pairs.length : Rat) := by
  induction pairs with
  | nil => simp
  | cons a rest ih =>
    have u := unit a (by simp)
    have h := ih (fun e he => unit e (by simp [he]))
    simp only [List.map_cons, List.sum_cons, List.length_cons, u, h]
    grind

/- The unused exponential length has the inverse Laplace factor b.
   B = bⁿ corresponds to n untruncated independent lengths. -/
theorem residual_factor (b l : Rat) (k : Nat) (hb : b ≠ 0)
    (h : l * b = b^(k+1)) : l = b^k := by
  rw [Lean.Grind.Semiring.pow_succ] at h
  have d : (l - b^k) * b = 0 := by grind
  have e := (Rat.mul_eq_zero.mp d).resolve_right hb
  grind

theorem strict_angular_pair (x y u v : Rat) (h : x < y) (j : u < v) :
    0 < x*u + y*v - x*v - y*u := by
  have h1 : 0 < y - x := by grind
  have h2 : 0 < v - u := by grind
  have h3 := Rat.mul_pos h1 h2
  grind

#print axioms minimum_cut
#print axioms unique_cut
#print axioms conditional_closure
#print axioms residual_factor
#print axioms strict_angular_pair
end StudyBridge
