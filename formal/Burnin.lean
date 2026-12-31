import Std

namespace StudyBurnin
open Lean.Grind Lean.Grind.OrderedRing

variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/- Sum the one-step matrix inequalities over any finite path.
   x = v'Mv, y = w'Mw, c = v'Mw, f = squared norm lost.
   4x - 4c + y is the M form at 2v - w. -/
structure Step (A : Type) where
  x : A
  y : A
  c : A
  f : A

def total (p : Step R → R) : List (Step R) → R
  | [] => 0
  | z :: zs => p z + total p zs

theorem pathSum (steps : List (Step R))
    (h : ∀ u ∈ steps, 0 ≤ 4*u.x-4*u.c+u.y ∧ u.y ≤ u.f) :
    4 * total Step.c steps ≤ 4 * total Step.x steps + total Step.f steps := by
  induction steps with
  | nil => simp [total] <;> grind
  | cons z zs ih =>
    have hz := h z (by simp)
    have hi := ih (by grind)
    simp only [total]
    grind

theorem projectionLoss (steps : List (Step R))
    (h : ∀ u ∈ steps, 0 ≤ 4*u.x-4*u.c+u.y ∧ u.y ≤ u.f)
    (endpoints : total Step.f steps ≤ 2 * total Step.c steps) :
    total Step.c steps ≤ 2 * total Step.x steps := by
  have hsum := pathSum steps h
  grind

theorem square (x : R) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact mul_nonneg h h
  · have hn : 0 ≤ -x := by grind
    have h2 := mul_nonneg hn hn
    grind

theorem expectedProjection (q a : R) (h : 1-q ≤ 2*a) :
    1-4*a ≤ q*q := by
  have hu := square (q-1)
  grind

/- Resolvent calculation. Small f at the lower scale would contradict
   the Schur complement bound. Large eigenvalues pay for at most 1/128
   of their contribution at scale 16y. -/
theorem lowTrace (m y s : R)
    (hm : 0 ≤ m) (hy : 0 < y) (hs : s ≤ y)
    (schur : y*y ≤ m*(m+s)) : y < 2*m := by
  apply Classical.byContradiction
  intro hn
  have hz := mul_nonneg hm (show 0 ≤ y-s by grind)
  have hp := mul_nonneg (show 0 ≤ y-2*m by grind)
    (show 0 ≤ 3*y+2*m by grind)
  have hyy := mul_pos hy hy
  grind

theorem traceRatio (e r : R) (he : 256*r ≤ e) (hr : 0 ≤ r) :
    128*r*(e+256*r) ≤ 256*r*(e+r) := by
  have h := mul_nonneg hr (show 0 ≤ e-256*r by grind)
  have h2 := mul_nonneg hr hr
  grind

theorem eigenvalueMass (small large other y : R)
    (low : y ≤ 2*(small+large)) (high : other ≤ 32*y)
    (share : 128*large ≤ other) : y ≤ 4*small := by
  grind

/- An equal independent noise variance on the three rows cancels. -/
omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem noisyVandermonde (x y z n : R) :
    (y-x)*((z*z+n)-(x*x+n)) - (z-x)*((y*y+n)-(x*x+n)) =
      (y-x)*(z-x)*(z-y) := by
  grind

omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem tangentCenter (m s m1 s1 a c d : R)
    (center : d=2*a*c) :
    a*(s1-s)-d*(m1-m) = a*((s1-2*c*m1+c*c)-(s-2*c*m+c*c)) := by
  grind

/- u = E B > 0, w = E B², L = b^t, v = Var(X),
   f = Var(B), c = Cov(X,B). Denominators are cleared. -/
theorem weightedMoment (u w L v f c : R)
    (hv : 0 ≤ v) (hw : w=f+u*u)
    (upper : w ≤ L*u) (cs : c*c ≤ v*f) :
    v*u*u + c*c ≤ v*L*u := by
  have h := mul_nonneg hv (show 0 ≤ L*u-(f+u*u) by grind)
  grind

theorem lengthGrowth (u v x y p : R)
    (hp : 0 ≤ p) (hy : 0 ≤ y) (hx : y ≤ x)
    (h : p*(x-y) ≤ u-v) (hv : p*y ≤ v) :
    p*p*(x*x-y*y) ≤ u*u-v*v := by
  have h₀ := mul_nonneg hp (show 0 ≤ x-y by grind)
  have h₁ := mul_nonneg hp hy
  have h₂ := mul_nonneg (show 0 ≤ u-v-p*(x-y) by grind)
    (show 0 ≤ u+v by grind)
  have h₃ := mul_nonneg h₀ (show 0 ≤ u+v-p*(x+y) by grind)
  grind

#print axioms pathSum
#print axioms projectionLoss
#print axioms square
#print axioms expectedProjection
#print axioms lowTrace
#print axioms traceRatio
#print axioms eigenvalueMass
#print axioms noisyVandermonde
#print axioms tangentCenter
#print axioms weightedMoment
#print axioms lengthGrowth

end StudyBurnin
