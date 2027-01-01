import Std

namespace StudySpinflux
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2500000

variable {R : Type} [CommRing R] [LE R] [LT R]
  [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- A finite list of pairs supplies a projected Gram matrix.
-- For consecutive-power moments use (lambda^m,lambda^(m+1)).
def gram (L : List (R × R)) : R × R × R :=
  match L with
  | [] => (0, 0, 0)
  | (a,b) :: l =>
    let (p,q,r) := gram l
    (a^2 + p, a*b + q, b^2 + r)

def psd (a b c : R) : Prop :=
  ∀ x y : R, 0 ≤ a*x^2 + 2*b*x*y + c*y^2

theorem gramPSD (l : List (R × R)) :
    psd (gram l).1 (gram l).2.1 (gram l).2.2 := by
  induction l with
  | nil =>
    intro x y
    simp only [gram]; grind
  | cons ab l ih =>
    rcases ab with ⟨a,b⟩
    intro x y
    have h := ih x y
    have s : 0 ≤ (a*x+b*y)^2 := sq_nonneg
    simp only [gram]
    grind

-- (16). The polynomial condition also allows infinite convergent sums.
theorem moment {a b c : R} (h : psd a b c) : b^2 ≤ a*c := by
  have hA := h 1 0
  have hC := h 0 1
  by_cases fail : 0 < b^2 - a*c
  · by_cases ha : 0 < a
    · have w := mul_pos ha fail
      have z := h b (-a)
      grind
    by_cases hc : 0 < c
    · have w := mul_pos hc fail
      have z := h c (-b)
      grind
    have s := h 1 1
    have t := h 1 (-1)
    have B : b = 0 := by grind
    have A : a = 0 := by grind
    rw [B, A]
    grind
  grind

-- A disagreement at an even neighbor would give 2*c ≤ v-u
-- after removing the corresponding power of the reference eigenvalue.
theorem chargeMoment {a b c u v : R}
    (h : psd a b c) (band : 0 < u) (upper : u ≤ v) (narrow : v < 2*u)
    (odd : u^2 ≤ b^2) (even : a ≤ v) : v-u < 2*c := by
  have ha : 0 ≤ a := by have z := h 1 0; grind
  have paired := moment h
  have pos := mul_pos (show 0 < 2*u-v by grind) (show 0 < v+u by grind)
  have elim := mul_nonneg (show 0 ≤ v-a by grind) (show 0 ≤ v-u by grind)
  by_cases bad : 0 ≤ v-u-2*c
  · have v1 := mul_nonneg ha bad
    grind
  grind

-- From (24) and z_{2k}/z_k ≤ .0122. The loss X is cumulative
-- on any finite set of doublings, starting at X 0 = 0.
theorem quartet (X Z : Nat → R)
    (base : X 0 = 0)
    (hz : ∀ j, 0 ≤ Z j)
    (rate : ∀ j, 5000 * Z (j+1) ≤ 61 * Z j)
    (step : ∀ j, 1000 * (X (j+1)-X j) ≤ 492 * Z j)
    (j : Nat) : 2 * X j + Z j ≤ Z 0 := by
  induction j with
  | zero => rw [base]; grind
  | succ j ih =>
    have h := hz j
    have i := rate j
    have r := step j
    grind

#print axioms gramPSD
#print axioms moment
#print axioms chargeMoment
#print axioms quartet

end StudySpinflux
