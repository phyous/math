import Std
namespace StudyGapped

variable {α : Type}
abbrev Region (α : Type) := α → Bool

def joined (I J : Region α) : Region α := fun x => I x || J x

def size (I : Region α) : List α → Nat
  | [] => 0
  | x::xs => (if I x then 1 else 0) + size I xs

-- Every two-coloring constant across internal edges is constant on I.
def Connected (adj : α → α → Prop) (I : Region α) : Prop :=
  ∀ c : α → Bool,
    (∀ x y, I x → I y → adj x y → c x = c y) →
      ∀ x y, I x → I y → c x = c y

theorem connected_join {adj : α → α → Prop} {I J : Region α} {t : α}
    (h : Connected adj I) (k : Connected adj J) (it : I t) (jt : J t) :
    Connected adj (joined I J) := by
  intro c e x y hx hy
  have left := h c (by
    intro a b ha hb ab
    exact e a b (by simp [joined, ha]) (by simp [joined, hb]) ab)
  have right := k c (by
    intro a b ha hb ab
    exact e a b (by simp [joined, ha]) (by simp [joined, hb]) ab)
  have one : ∀ z, joined I J z → c z = c t := by
    intro z hz
    simp only [joined, Bool.or_eq_true] at hz
    cases hz with
    | inl hz => exact left z t hz it
    | inr hz => exact right z t hz jt
  exact (one x hx).trans (one y hy).symm

theorem size_join (xs : List α) (I J : Region α) :
    size (joined I J) xs ≤ size I xs + size J xs := by
  induction xs with
  | nil => simp [size]
  | cons x xs ih => cases h : I x <;> cases k : J x <;> simp [size, joined, h, k] at * <;> omega

def Covers (I S H : Region α) : Prop := ∀ x, I x ∨ S x → H x = true

structure Shortest (adj : α → α → Prop) (xs : List α)
    (I S H : Region α) : Prop where
  connected : Connected adj H
  covers : Covers I S H
  minimal : ∀ K, Connected adj K → Covers I S K → size H xs ≤ size K xs

variable {adj : α → α → Prop} {xs : List α} {I S T J H K : Region α}

theorem extension (h : Shortest adj xs I S H) (k : Shortest adj xs I T K)
    (j : Connected adj J) (hs : ∃ t, S t ∧ J t)
    (out : ∀ x, J x = false → S x = T x) :
    size K xs ≤ size H xs + size J xs := by
  obtain ⟨t, st, jt⟩ := hs
  have ok := connected_join h.connected j (h.covers t (.inr st)) jt
  refine Nat.le_trans (k.minimal _ ok ?_) (size_join xs H J)
  intro x hx
  simp only [joined, Bool.or_eq_true]
  cases a : J x with
  | true => exact .inr rfl
  | false =>
    apply Or.inl
    apply h.covers
    rw [out x a]
    exact hx

theorem oscillation (h : Shortest adj xs I S H) (k : Shortest adj xs I T K)
    (j : Connected adj J) (hs : ∃ t, S t ∧ J t) (ht : ∃ t, T t ∧ J t)
    (out : ∀ x, J x = false → S x = T x) :
    max (size K xs) (size H xs) - min (size K xs) (size H xs) ≤ size J xs := by
  have a := extension h k j hs out
  have b := extension k h j ht (by intro x hx; exact (out x hx).symm)
  omega

#print axioms connected_join
#print axioms size_join
#print axioms extension
#print axioms oscillation
end StudyGapped
