import Std

namespace StudyCrossbar

/- A tip is charged at most once per direction of its supporting segment.
   A triangle not paid by the extra cell count takes a distinct unused slot. -/
theorem spareDirections {α β γ : Type} (tips : List α)
    (used : List β) (triangle : List γ) (tag : Sum β γ → α × Bool)
    (inSlots : ∀ i ∈ used.map Sum.inl ++ triangle.map Sum.inr,
      tag i ∈ tips.flatMap (fun q => [(q,true), (q,false)]))
    (distinct : ((used.map Sum.inl ++ triangle.map Sum.inr).map tag).Nodup) :
    used.length + triangle.length ≤ 2 * tips.length := by
  let both : List (Sum β γ) := used.map Sum.inl ++ triangle.map Sum.inr
  let slots := tips.flatMap (fun q => [(q,true), (q,false)])
  have aux : both.map tag ⊆ slots := by
    intro v hv
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hv
    exact inSlots i hi
  have len : slots.length = 2 * tips.length := by
    unfold slots
    clear aux inSlots
    induction tips with
    | nil => simp
    | cons head rest ih =>
      simp at ih ⊢
      omega
  have h := List.Nodup.length_le_of_subset distinct aux
  rw [len] at h
  simpa using h

/- Add up the maximal contributions before and after re-extending all free tips. -/
theorem chamberBudget (base direct tips : List Nat)
    (same₁ : base.length = direct.length) (same₂ : direct.length = tips.length)
    (cost : ∀ (i : Nat) h₁ h₂ h₃, base[i]'h₁ ≤ 1 + direct[i]'h₂ + tips[i]'h₃) :
    base.sum ≤ base.length + direct.sum + tips.sum := by
  induction base generalizing direct tips with
  | nil => simp
  | cons a b ih =>
    cases direct with
    | nil => simp at same₁
    | cons d ds =>
      cases tips with
      | nil => simp at same₂
      | cons e es =>
        have c := cost 0 (by simp) (by simp) (by simp)
        have r := ih ds es (by simpa using same₁) (by simpa using same₂)
          (by intro i h₁ h₂ h₃
              exact cost (i+1) (by simpa) (by simpa) (by simpa))
        simp at c ⊢
        omega

theorem linearBound (n b p directions sides inside outside extra : Nat)
    (corners : 3 ≤ b)
    (slots : directions + inside + 2*b ≤ 4*n+extra)
    (wall : outside ≤ b+3)
    (incidence : sides+extra ≤ 4*n+3+directions)
    (polygons : 4*p ≤ sides+inside+outside) :
    p ≤ 2*n := by
  omega

theorem greedyHalf (n m p : Nat) (decompose : n = 2*m+p)
    (unmatched : p ≤ 2*m) : n ≤ 2*(2*m) := by
  omega

#print axioms spareDirections
#print axioms chamberBudget
#print axioms linearBound
#print axioms greedyHalf
end StudyCrossbar
