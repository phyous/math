import Std

/-! Two arithmetic and combinatorial steps for the angular-moment argument. -/
namespace StudyCompass
open Lean.Grind

-- Elimination of two purported cancellations, valid in particular over a field.
theorem forbiddenRatio {R : Type} [CommRing R] (a b c d u v : R)
    (h : a*u + b*v = 0) (j : c*u + d*v = 0) :
    (a*d-b*c)*u = 0 ∧ (a*d-b*c)*v = 0 := by
  constructor
  · calc
      _ = d*(a*u+b*v)-b*(c*u+d*v) := by grind
      _ = 0 := by rw [h,j]; grind
  · calc
      _ = a*(c*u+d*v)-c*(a*u+b*v) := by grind
      _ = 0 := by rw [h,j]; grind

variable {α : Type}
def size (items : List α) (s : α → Bool) : Nat := (items.filter s).length

theorem weakExpansion (items : List α) (s t : α → Bool)
    (h : ∀ x, s x = true → t x = true) : size items s ≤ size items t := by
  unfold size
  induction items with
  | nil => simp
  | cons x xs ih =>
    by_cases h1 : s x = true
    · simp [h1,h x h1,ih]
    · simp [h1,List.filter_cons]
      split <;> first | omega | simp only [List.length_cons] <;> omega

theorem strictExpansion (items : List α) (s t : α → Bool)
    (h : ∀ x, s x = true → t x = true)
    (b : α) (hb : b ∈ items) (hs : s b = false) (ht : t b = true) :
    size items s < size items t := by
  induction items with
  | nil => simp at hb
  | cons x xs ih =>
    rcases List.mem_cons.mp hb with eq|tail
    · subst x
      have hp := weakExpansion xs s t h
      simp [size] at hp
      simp [size,hs,ht]
      omega
    · have hp := ih tail
      simp [size] at hp
      by_cases h1 : s x = true
      · simp [size,h1,h x h1,hp]
      · simp [size,h1,List.filter_cons]
        split <;> first | omega | simp only [List.length_cons] <;> omega

-- Moving the coset origin back by the first translation turns a prime step
-- into the union of the old support and one translate.
def adjoin (s : α → Bool) (shift : α → α) (x : α) := s x || s (shift x)

theorem newClass (items : List α) (s : α → Bool) (shift : α → α)
    (b : α) (hb : b ∈ items) (hs : s b = false) (ht : s (shift b) = true) :
    size items s < size items (adjoin s shift) := by
  apply strictExpansion items s _ _ b hb hs
  · simp [adjoin,ht]
  · intro x h
    simp [adjoin,h]

theorem fills (count : Nat → Nat) (total : Nat)
    (start : 0 < count 0) (bounded : ∀ i, count i ≤ total)
    (grow : ∀ i, count i < total → count i < count (i+1))
    (keep : ∀ i, count i = total → count (i+1) = total) :
    count (total-1) = total := by
  have lower (i : Nat) : min total (i+1) ≤ count i := by
    induction i with
    | zero => omega
    | succ i ih =>
      rcases Nat.lt_or_eq_of_le (bounded i) with h|h
      · have hh := grow i h
        omega
      · rw [keep i h]
        omega
  have h1 := lower (total-1)
  have h2 := bounded (total-1)
  omega

-- Complete the square in an integer basis after the shear.
theorem conductor (a b c p x y : Int) :
    a*(p*x)^2 + (p*b)*(p*x)*y + (p^2*c)*y^2 =
      p^2*(a*x^2+b*x*y+c*y^2) := by grind

#print axioms forbiddenRatio
#print axioms weakExpansion
#print axioms strictExpansion
#print axioms newClass
#print axioms fills
#print axioms conductor
end StudyCompass
