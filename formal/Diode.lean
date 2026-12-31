import Std

/-! The primitive is multiplied by 12 throughout. For a piece of
    conductivity (T-c)^2 + e, flux times layer length is area / 12.
    We formalize the forward lower bound on arbitrary rational partitions,
    the reverse interval identity, and the cubic summation inequality. -/
namespace StudyDiode

def area (a b c e : Rat) :=
  4*((b-c)^3-(a-c)^3) + 12*e*(b-a)

def cost (a e : Rat) : List (Rat × Rat) → Rat
  | [] => 0
  | (b,c)::l => area a b c e + cost b e l

-- Temperatures increase from a to 1, layer minima c decrease from c₀.
def ordered (a c₀ : Rat) : List (Rat × Rat) → Prop
  | [] => a = 1
  | (b,c)::l => a ≤ b ∧ b ≤ 1 ∧ c ≤ c₀ ∧ ordered b c l

theorem square (a : Rat) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact Rat.mul_nonneg h h
  · have hz : 0 ≤ -a := by grind
    have hn := Rat.mul_nonneg hz hz
    grind

theorem forwardTail (l : List (Rat × Rat)) (a c₀ e : Rat)
    (ha : 0 ≤ a) (h : ordered a c₀ l) :
    area a 1 (1/2) e + 12*(1/2-c₀)*a*(1-a) ≤ cost a e l := by
  induction l generalizing a c₀ with
  | nil =>
    simp only [ordered] at h
    subst a
    simp only [cost]
    unfold area
    grind
  | cons i l ih =>
    rcases i with ⟨b,c⟩
    simp only [ordered] at h
    rcases h with ⟨ab,hb,cc,hl⟩
    have j := ih b c (by grind) hl
    have v := Rat.mul_nonneg (show 0 ≤ b-a by grind) (square (c-1/2))
    have w := Rat.mul_nonneg (show 0 ≤ c₀-c by grind)
      (Rat.mul_nonneg ha (show 0 ≤ 1-a by grind))
    simp only [cost]
    unfold area at j ⊢
    grind

theorem forward (l : List (Rat × Rat)) (e : Rat) (h : ordered 0 1 l) :
    1 + 12*e ≤ cost 0 e l := by
  have v := forwardTail l 0 1 e (by decide) h
  unfold area at v
  grind

theorem reverse (a h e : Rat) :
    area a (a+h) (a+h/2) e = h^3 + 12*e*h := by
  unfold area
  grind

theorem cubic (m h : Rat) (hm : 0 ≤ m) (hh : 0 ≤ h) :
    3*m^2*h-2*m^3 ≤ h^3 := by
  have v := Rat.mul_nonneg (square (h-m)) (show 0 ≤ h+2*m by grind)
  grind

#print axioms square
#print axioms forwardTail
#print axioms forward
#print axioms reverse
#print axioms cubic
end StudyDiode
