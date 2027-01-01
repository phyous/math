import Std
namespace StudyFluxgap

open Lean.Grind Std
set_option maxHeartbeats 1500000
variable {R : Type} [CommRing R] [LE R] [LT R]
    [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

-- The upper supports need only be local. No differentiability of the
-- minimum f, or uniqueness of its minimizing trial, is assumed.
def Supports (f : R → R) (C h : R) : Prop :=
  ∀ t, ∃ p : R, ∀ z, -h ≤ z → z ≤ h →
    f (t+z) ≤ f t + p*z + C*z^2

theorem periodicLipschitz (f : R → R) {C h : R}
    (hc : 0 ≤ C) (hh : 0 < h)
    (periodic : ∀ t, f (t+h) = f t)
    (upper : Supports f C h)
    {t z : R} (hz : 0 ≤ z) (small : z ≤ h) :
    -(2*C*h*z) ≤ f (t+z)-f t ∧ f (t+z)-f t ≤ 2*C*h*z := by
  obtain ⟨p, left⟩ := upper t
  obtain ⟨q, right⟩ := upper (t+z)
  have neg := left (-h) (by grind) (by grind)
  have pe := periodic (t + -h)
  rw [show t + -h + h = t by grind] at pe
  have pos := right h (by grind) (by grind)
  rw [periodic] at pos
  have lp : p ≤ C*h := by
    apply Classical.byContradiction; intro gt
    have := OrderedRing.mul_lt_mul_of_pos_right
      (show C*h < p by grind) hh
    grind
  have rq : -q ≤ C*h := by
    apply Classical.byContradiction; intro gt
    have := OrderedRing.mul_lt_mul_of_pos_right
      (show C*h < -q by grind) hh
    grind
  have fwd := left z (by grind) small
  have rev := right (-z) (by grind) (by grind)
  rw [show t+z+ -z = t by grind] at rev
  have a := OrderedRing.mul_le_mul_of_nonneg_right lp hz
  have b := OrderedRing.mul_le_mul_of_nonneg_right rq hz
  have c := OrderedRing.mul_le_mul_of_nonneg_right
    (OrderedRing.mul_le_mul_of_nonneg_left small hc) hz
  grind

-- A possibly infinite family of trial functions, assuming attainment.
theorem minimumLipschitz {ι : Type} (f : R → R) (trial : ι → R → R)
    {C h : R} (hc : 0 ≤ C) (hh : 0 < h)
    (periodic : ∀ t, f (t+h) = f t)
    (lower : ∀ t i, f t ≤ trial i t)
    (attain : ∀ t, ∃ i, f t = trial i t)
    (upper : ∀ i, Supports (trial i) C h)
    {t z : R} (hz : 0 ≤ z) (small : z ≤ h) :
    -(2*C*h*z) ≤ f (t+z)-f t ∧ f (t+z)-f t ≤ 2*C*h*z := by
  apply periodicLipschitz f hc hh periodic _ hz small
  intro u
  obtain ⟨i, hi⟩ := attain u
  obtain ⟨g, hg⟩ := upper i u
  refine ⟨g, ?_⟩
  intro y y₁ y₂
  rw [hi]
  exact Std.IsPreorder.le_trans _ _ _ (lower (u+y) i) (hg y y₁ y₂)

-- In (15)–(16), a is the reference trial value and B is the
-- derivative multiplied by the chosen positive step b sqrt(delta).
theorem sharperLinear {a S δ B C : R}
    (base : S ≤ a) (nonneg : 0 ≤ S) (lo : 0 ≤ δ) (clamp : δ ≤ 1) (cost : 0 ≤ C)
    (right : S - C*δ*S ≤ a+B+C*δ*a)
    (left : S - C*δ*S ≤ a-B+C*δ*a) :
    -(1+2*C)*(a-S+δ*S) ≤ B ∧ B ≤ (1+2*C)*(a-S+δ*S) := by
  have t := OrderedRing.mul_le_mul_of_nonneg_right clamp
    (show 0 ≤ a-S by grind)
  have n := OrderedRing.mul_le_mul_of_nonneg_left t cost
  have p := OrderedRing.mul_le_mul_of_nonneg_left base cost
  have r := OrderedRing.mul_le_mul_of_nonneg_left nonneg lo
  grind

-- For the resolvent circle in §4, x is an eigenvalue minus S, r is
-- the chosen radius and d is its distance from the contour point.
theorem contourRatio {x r d : R} (radius : 0 ≤ r)
    (sep : x = 0 ∨ 2*r ≤ x)
    (outer : x-r ≤ d) (inner : r-x ≤ d) :
    x+2*r ≤ 4*d := by grind

-- Closing the two-copy lower bound (34) before averaging and
-- summing over the random blocks. N,E,T stand for the squared
-- trial norm, the input energy and its total charged squared mass.
theorem twoCopyCost {N E T Z g τ V W : R}
    (energy : V ≤ E*N+W)
    (separation : g*(N-T)+τ*(Z-T) ≤ V) :
    τ*Z ≤ (E-g)*N+W+(g+τ)*T := by grind

#print axioms periodicLipschitz
#print axioms minimumLipschitz
#print axioms sharperLinear
#print axioms contourRatio
#print axioms twoCopyCost
end StudyFluxgap
