import Std
namespace StudyHorizons

/- Each pair is (weighted sound difference, diffusion-to-sound ratio). -/
abbrev Row := Rat × Rat
def S : List Row → Rat
 | [] => 0
 | b :: bs => b.1 + S bs
def D : List Row → Rat
 | [] => 0
 | b :: bs => b.2*b.1 + D bs

def ordered (k : Rat) (b : Row) :=
    (b.1 ≤ 0 ∧ k ≤ b.2) ∨ (0 ≤ b.1 ∧ b.2 ≤ k)

theorem wedge (k : Rat) (b : Row) (h : ordered k b) :
    b.2*b.1 ≤ k*b.1 := by
  rcases h with ⟨h1,h2⟩ | ⟨h1,h2⟩
  · have h3 : 0 ≤ -b.1 := by grind
    have h4 := Rat.mul_le_mul_of_nonneg_right h2 h3
    grind
  · exact Rat.mul_le_mul_of_nonneg_right h2 h1

theorem singleCross (k : Rat) (bs : List Row)
    (h : ∀ b ∈ bs, ordered k b) : D bs ≤ k*S bs := by
  induction bs with
  | nil => simp [D,S]
  | cons b bs ih =>
    have a := wedge k b (h b (by simp))
    have z := ih (by intro q hq; exact h q (List.mem_cons_of_mem b hq))
    simp only [D,S]
    grind

theorem strictBound (k : Rat) (b : Row) (bs : List Row)
    (h : ∀ q ∈ bs, ordered k q)
    (front : b.1 < 0) (high : k < b.2) (matched : S (b::bs)=0) :
    D (b::bs) < 0 := by
  have p : 0 < b.2-k := by grind
  have w := (Rat.mul_neg_iff_of_pos_left p).mpr front
  have t := singleCross k bs h
  simp only [S] at matched
  have v : k*(b.1+S bs)=0 := by rw [matched]; simp
  simp only [D]
  grind

theorem target {R : Type} [Lean.Grind.CommRing R] (p : R) :
    1-(1-p)^2 = 2*p-p^2 := by grind

#print axioms wedge
#print axioms singleCross
#print axioms strictBound
#print axioms target
end StudyHorizons
