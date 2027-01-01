import Std

/-! Two finite steps of the signed-flag APSP argument, using only Std.
The first fixes a block and one projected middle key. A choice of
witnesses for different neighboring rows gives an injective code of
projected target tag and physical target bits. The second checks the
deterministic codimension inequality for a surviving displacement.
Probabilities, geometry, child routines and time are outside this file. -/

namespace StudyFlagrows

section Neighbors

variable {Tag Rep Shift Src Tgt Flag Row : Type}

/-- The row name is the representative and the appended flag. -/
theorem codedRows
    (word : Tag → Rep × Shift → Src × Tgt)
    (flag : Tag → Rep × Shift → Flag)
    (free : ∀ b, Function.Injective (word b))
    (src : Src) (b : Row → Tag) (a : Row → Rep × Shift)
    (name : Row → Rep × Flag)
    (distinct : Function.Injective name)
    (witness : ∀ i, (word (b i) (a i)).1 = src)
    (named : ∀ i, name i = ((a i).1, flag (b i) (a i))) :
    Function.Injective (fun i => (b i, (word (b i) (a i)).2)) := by
  intro i j e
  have hb : b i = b j := congrArg Prod.fst e
  have ht : (word (b i) (a i)).2 = (word (b j) (a j)).2 := congrArg (@Prod.snd Tag Tgt) e
  have hw : word (b i) (a i) = word (b j) (a j) :=
    Prod.ext ((witness i).trans (witness j).symm) ht
  rw [hb] at hw
  have ha := free (b j) hw
  apply distinct
  rw [named i, named j, hb, ha]

end Neighbors

/-- Each nonzero block contributes the factor 1-z^b. A zero block
contributes 1 and is omitted. k truncates the coefficient sum. -/
def coeff : List Nat → Nat → Int
  | [], _ => 1
  | b :: bs, k => coeff bs k - if b ≤ k then coeff bs (k-b) else 0

theorem diagonal (k : Nat) : coeff [] k = 1 := rfl

theorem exhausted (bs : List Nat) (k : Nat) (hk : bs.sum ≤ k) :
    coeff bs k = if bs = [] then 1 else 0 := by
  induction bs generalizing k with
  | nil => rfl
  | cons b bs ih =>
    simp only [List.sum_cons] at hk
    have hb : b ≤ k := by omega
    simp [coeff, hb, ih k (by omega), ih (k-b) (by omega)]


def paid (L h : Nat) (bs : List Nat) :=
  (bs.map (fun b => ((b-1)*h)/L)).sum

theorem rounding (L h : Nat) (hl : 0 < L) (bs : List Nat) :
    bs.sum * h ≤ L * paid L h bs + bs.length * (h+L) := by
  induction bs with
  | nil => simp [paid]
  | cons b bs ih =>
    have step : b*h ≤ L * (((b-1)*h)/L) + (h+L) := by
      cases b with
      | zero => simp
      | succ k =>
        have hdiv := Nat.lt_mul_div_succ (k*h) hl
        rw [Nat.mul_add, Nat.mul_one] at hdiv
        rw [Nat.succ_sub_one, Nat.succ_mul]
        omega
    have hp : paid L h (b :: bs) = ((b-1)*h)/L + paid L h bs := by
      simp [paid]
    rw [hp, List.length_cons, List.sum_cons, Nat.add_mul, Nat.mul_add,
        Nat.add_mul, Nat.one_mul]
    omega

/-- Strict lower bound on codimensions through last containing levels.
No assumption that every block moves. -/
theorem survivor (L h k : Nat) (hl : 0 < L) (hh : 0 < h)
    (bs : List Nat) (foreign : bs ≠ []) (live : coeff bs k ≠ 0) :
    k*h < L * paid L h bs + bs.length * (h+L) := by
  have high : k < bs.sum := by
    apply Nat.lt_of_not_le
    intro hle
    apply live
    rw [exhausted bs k hle]
    simp [foreign]
  exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right high hh) (rounding L h hl bs)

#print axioms codedRows
#print axioms exhausted
#print axioms survivor
#print axioms diagonal
#print axioms rounding

end StudyFlagrows
