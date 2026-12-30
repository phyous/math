import Std

/-! Records are (retention ratio weight, optional power cap in energy
    units of the faster-leaking store, comparator allocation). -/
namespace StudyLeakage

abbrev Slot := Rat × Rat × Rat

def valid (w : Rat) : List Slot → Prop
  | [] => True
  | (r,p,x)::l => 0 ≤ r ∧ r ≤ w ∧ 0 ≤ x ∧ x ≤ p ∧ valid r l

def spent : List Slot → Rat
  | [] => 0
  | (_,_,x)::l => x + spent l

def saved : List Slot → Rat
  | [] => 0
  | (r,_,x)::l => r*x + saved l

def greedy (a : Rat) : List Slot → Rat
  | [] => 0
  | (r,p,_)::l => r*min a p + greedy (a-min a p) l

theorem nonnegative (l : List Slot) (w : Rat) (h : valid w l) :
    0 ≤ spent l := by
  induction l generalizing w with
  | nil => simp [spent]
  | cons i l ih =>
    rcases i with ⟨r,p,x⟩
    simp only [valid] at h
    rcases h with ⟨_,_,hx,_,hl⟩
    have tail := ih r hl
    simp only [spent]
    grind

-- Quantitative exchange bound for arbitrary list length.
theorem exchange (l : List Slot) (w a : Rat) (h : valid w l)
    (hw : 0 ≤ w) (ha : 0 ≤ a) :
    saved l - greedy a l ≤ w*max 0 (spent l-a) := by
  induction l generalizing w a with
  | nil =>
    simp only [saved,greedy,spent]
    grind
  | cons i l ih =>
    rcases i with ⟨r,p,x⟩
    simp only [valid] at h
    rcases h with ⟨hr,hrw,hx,hp,hl⟩
    have tt := ih r (a-min a p) hl hr (by grind)
    have pos := nonnegative l r hl
    have bounds :
        x-min a p + max 0 (spent l-(a-min a p)) ≤ max 0 (x+spent l-a) := by
      grind
    have mul := Rat.mul_le_mul_of_nonneg_left bounds hr
    have big := Rat.mul_le_mul_of_nonneg_right hrw
      (show 0 ≤ max 0 (x+spent l-a) by grind)
    simp only [saved,greedy,spent]
    grind

theorem dominance (l : List Slot) (a : Rat) (h : valid 1 l)
    (ha : 0 ≤ a) (budget : spent l ≤ a) :
    saved l ≤ greedy a l := by
  have b := exchange l 1 a h (by decide) ha
  grind

-- Two indistinguishable continuations cannot be served by the same
-- first action unless the extra energy covers their scaled separation.
theorem separation (hi lo y extra r : Rat) (hr : r ≤ 1)
    (peak : hi ≤ y+extra)
    (total : (1-r)*y ≤ (1-r)*lo + r*extra) :
    (1-r)*(hi-lo) ≤ extra := by
  have v := Rat.mul_le_mul_of_nonneg_left peak (show 0 ≤ 1-r by grind)
  grind

#print axioms nonnegative
#print axioms exchange
#print axioms dominance
#print axioms separation
end StudyLeakage
