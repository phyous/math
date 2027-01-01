import Std

namespace StudyPowerlaw
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2000000

variable {R : Type} [CommRing R] [LE R] [LT R]
  [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

def total {X : Type} (f : X → R) : List X → R
  | [] => 0
  | i :: l => f i + total f l

-- Extraction after (21). q=probability off the vacuum,
-- e=unnormalized energy, b=unnormalized central average.
structure Row (R : Type) where
  q : R
  e : R
  b : R

theorem select (w : List (Row R)) (A C D K : R)
    (pa : 0 < A) (pc : 0 < C) (pd : 0 < D)
    (hc : ∀ i ∈ w, 0 ≤ i.q ∧ 0 ≤ i.e ∧ i.b ≤ K*i.q)
    (bias : A ≤ total Row.b w)
    (energy : total Row.e w ≤ C*A)
    (weight : total Row.q w ≤ D*A) :
    ∃ i ∈ w, 0 < i.q ∧ i.e ≤ 3*C*K*i.q ∧ i.q ≤ 3*D*i.b := by
  apply Classical.byContradiction
  intro bad
  have bound : 3*C*D*total Row.b w ≤
      D*total Row.e w + C*total Row.q w := by
    clear bias energy weight
    induction w with
    | nil => simp only [total]; grind
    | cons h t ih =>
      have tail := ih (by intro i hi; exact hc i (List.mem_cons_of_mem _ hi))
        (by rintro ⟨i,hi,p⟩; exact bad ⟨i,List.mem_cons_of_mem _ hi,p⟩)

      have hh := hc h List.mem_cons_self
      have h0 := mul_nonneg (show 0 ≤ D by grind) hh.2.1
      have h1 := mul_nonneg (show 0 ≤ C by grind) hh.1
      have cd := mul_pos pc pd
      have hb : 3*C*D*h.b ≤ D*h.e + C*h.q := by
        by_cases s : h.q ≤ 3*D*h.b
        · by_cases e : h.e ≤ 3*C*K*h.q
          · by_cases q : 0 < h.q
            · exact False.elim (bad ⟨h, List.mem_cons_self, q, e, s⟩)
            have b0 : h.b ≤ 0 := by grind
            have z := mul_nonneg (show 0 ≤ C*D by grind)
              (show 0 ≤ -h.b by grind)
            grind
          have z := mul_nonneg (show 0 ≤ C*D by grind)
            (show 0 ≤ K*h.q - h.b by grind)
          have y := mul_nonneg (show 0 ≤ D by grind)
            (show 0 ≤ h.e - 3*C*K*h.q by grind)
          grind
        have z := mul_nonneg (show 0 ≤ C by grind)
          (show 0 ≤ h.q - 3*D*h.b by grind)
        grind
      simp only [total]
      grind
  have cd := mul_pos pc pd
  have cda := mul_pos cd pa
  have b := mul_nonneg (show 0 ≤ C*D by grind)
    (show 0 ≤ total Row.b w - A by grind)
  have e := mul_nonneg (show 0 ≤ D by grind)
    (show 0 ≤ C*A - total Row.e w by grind)
  have q := mul_nonneg (show 0 ≤ C by grind)
    (show 0 ≤ D*A - total Row.q w by grind)
  grind

-- Finite atomic form of the exclusion test after (30).
-- z.1 abbreviates (lambda/u) and z.2 the spectral mass.
def excess (c r : R) (z : R × R) := ((c-z.1)^2-r^2)*z.2

theorem separated (l : List (R × R)) (c r : R)
    (nonneg : 0 ≤ r)
    (sep : ∀ z ∈ l, 0 ≤ z.2 ∧ (z.1 < c-r ∨ c+r < z.1)) :
    0 ≤ total (excess c r) l ∧
    (0 < total Prod.snd l → 0 < total (excess c r) l) := by
  induction l with
  | nil => simp only [total]; grind
  | cons z t ih =>
    have step := ih (by intro y h; exact sep y (List.mem_cons_of_mem _ h))
    obtain ⟨hz, disj⟩ := sep z List.mem_cons_self
    have d : 0 < (c-z.1)^2-r^2 := by
      cases disj with
      | inl h =>
        have hp := mul_pos (show 0 < c-r-z.1 by grind) (show 0 < c+r-z.1 by grind)
        grind
      | inr h =>
        have hp := mul_pos (show 0 < z.1-c-r by grind) (show 0 < z.1-c+r by grind)
        grind
    have h0 := mul_nonneg (show 0 ≤ (c-z.1)^2-r^2 by grind) hz
    simp only [total, excess] at *
    by_cases h : 0 < z.2
    · have hp := mul_pos d h
      grind
    grind

#print axioms select
#print axioms separated
end StudyPowerlaw
