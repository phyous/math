import Std

namespace StudyMultisite
open Lean.Grind Lean.Grind.OrderedRing

section Projection

variable {E Z : Type} (V : Z → E) (B : E → Z) (L : Z → Z)

/- L inverts the overlap B V, so the correction P is a retraction. -/
theorem correctedReader (h : ∀ z, L (B (V z)) = z) (z : Z) :
    (L ∘ B) (V z) = z := h z

theorem projection (h : ∀ z, L (B (V z)) = z) (x : E) :
    let P := V ∘ L ∘ B
    P (P x) = P x := by
  simp only [Function.comp_apply, h]

end Projection

section Estimates

variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/- In the forward/backward linear problem, bound the two weighted
   suprema by triangular estimates allowing perturbations in both
   equations. A forcing term is included. -/
theorem blockEstimate (y w c r f : R)
    (hc : 0 ≤ c) (hr : 0 ≤ r) (hr1 : r ≤ 1)
    (hy : 2*y ≤ y + r*w + f) (hw : 2*w ≤ w + c*y + r*w + f) :
    (1-r-c*r)*w ≤ (1+c)*f ∧ (1-r-c*r)*y ≤ f := by
  have h1 := mul_nonneg hc (show 0 ≤ r*w + f - y by grind)
  have h2 := mul_nonneg hr (show 0 ≤ c*y + r*w + f - w by grind)
  have h3 := mul_nonneg (show 0 ≤ 1-r by grind) (show 0 ≤ r*w + f - y by grind)
  grind

theorem noKernel (y w c r : R)
    (hy0 : 0 ≤ y) (hw0 : 0 ≤ w)
    (hc : 0 ≤ c) (hr : 0 ≤ r) (h : r+c*r < 1)
    (hy : 2*y ≤ y + r*w) (hw : 2*w ≤ w + c*y + r*w) :
    y = 0 ∧ w = 0 := by
  have b := blockEstimate y w c r 0 hc hr (by have := mul_nonneg hc hr; grind) (by grind) (by grind)
  have hp : 0 < 1-r-c*r := by grind
  by_cases h0 : 0 < w
  · have := mul_pos hp h0
    grind
  · have ew : w = 0 := by grind
    rw [ew] at hy
    grind

/- A lower bound for the ideal column and an upper bound for
   the error imply a strict lower bound for the actual column. -/
theorem settingRank (a d i e n v : R) (ha : d < a) (hv : 0 < v)
    (hi : a*v ≤ i) (he : e ≤ d*v) (hn : i ≤ n+e) : 0 < n := by
  have := mul_pos (show 0 < a-d by grind) hv
  grind

end Estimates

section Elimination

/- Write a data derivative as two sets of rows (A,B).
   Parametrize the setting derivative by its leading invertible
   rows, leaving the lower rows U. After eliminating the settings,
   the remaining derivative is B - U A. -/
variable {H D N : Type} [Sub N] [Add N]
variable (A : H → D) (B : H → N) (U : D → N)

theorem residualOnto (h : ∀ d n, ∃ f, A f = d ∧ B f = n)
    (cancel : ∀ a b : N, (a+b)-b=a) (d : D) (n : N) :
    ∃ f, A f = d ∧ B f - U (A f) = n := by
  obtain ⟨f, hf, hg⟩ := h d (n+U d)
  exact ⟨f, hf, by rw [hg,hf,cancel]⟩

theorem freelyMove [Neg D] [Neg N] [Zero D] [Zero N] [Add D]
    (h : ∀ d n, ∃ f, A f = d ∧ B f = n)
    (hd : ∀ d : D, -d + d = 0) (hn : ∀ n : N, -n + n = 0)
    (self : ∀ n : N, n - n = 0) (neg : ∀ d, U (-d) = -U d) (d : D) :
    ∃ f, A f + d = 0 ∧ B f + U d = 0 ∧ B f - U (A f) = 0 := by
  obtain ⟨f,hf,hg⟩ := h (-d) (-U d)
  exact ⟨f, by rw [hf,hd], by rw [hg,hn], by rw [hf,hg,neg,self]⟩

end Elimination

/- A site contributes one time, three translations, b pose
   directions and q non-geometric directions. -/
def modes : List (Nat × Nat) → Nat
  | [] => 0
  | (b,q)::xs => 4+b+q+modes xs

def individual : List (Nat × Nat) → Nat
  | [] => 0
  | (b,_)::xs => 3+b+individual xs

def extras : List (Nat × Nat) → Nat
  | [] => 0
  | (_,q)::xs => q+extras xs

theorem count (xs : List (Nat × Nat)) :
    modes xs = individual xs + xs.length + extras xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    cases a
    simp only [modes, individual, extras, List.length_cons]
    omega

theorem fixedCoordinates (xs : List (Nat × Nat)) (h : 0 < xs.length)
    (f : Nat) (hf : f ≤ 1 + individual xs) :
    modes xs - (1 + individual xs - f) = xs.length - 1 + extras xs + f := by
  have := count xs
  omega

#print axioms correctedReader
#print axioms projection
#print axioms blockEstimate
#print axioms noKernel
#print axioms settingRank
#print axioms residualOnto
#print axioms freelyMove
#print axioms count
#print axioms fixedCoordinates

end StudyMultisite
