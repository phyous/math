import Std

namespace StudyDisorder
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2000000

variable {R : Type} [CommRing R] [LE R] [LT R]
  [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- a, b are the log pair traces at beta and 2 beta.
-- c, d are the analogous log single-block traces.
structure TraceRow (R : Type) where
  a : R
  b : R
  c : R
  d : R

def logRatio (w : List (TraceRow R)) (hot : Bool) : R :=
  match w with
  | [] => 0
  | h :: t =>
    (if hot then h.a - h.c else h.b - h.d) + logRatio t hot

def countW (w : List (TraceRow R)) : R :=
  match w with
  | [] => 0
  | _ :: t => 1 + countW t

-- A bound on -log T for pair traces. The single trace only needs T <= 1.
theorem pairs (w : List (TraceRow R)) (x : R)
    (bound : ∀ r ∈ w, 1000 * (2*r.a - r.b) ≤ 1002*x ∧ r.d ≤ 2*r.c) :
    1000 * (2 * logRatio w true - logRatio w false) ≤
    (countW w) * (1002*x) := by
  induction w with
  | nil => simp only [logRatio, countW]; grind
  | cons h t ih =>
    have h1 := bound h (List.mem_cons_self)
    have h2 := ih (by intro r hr; exact bound r (List.mem_cons_of_mem _ hr))
    simp only [logRatio, countW]
    grind

-- (17)-(19), one side of the two log error estimates suffices.
-- u,v are log Z for the cycle and e bounds each log error.
theorem cycle (w : List (TraceRow R)) (x u v e : R)
    (positive : 0 < x) (cap : (countW w) ≤ 18)
    (bound : ∀ r ∈ w, 1000 * (2*r.a - r.b) ≤ 1002*x ∧ r.d ≤ 2*r.c)
    (hot : 2*u ≤ logRatio w true + 2*e)
    (cold : logRatio w false ≤ 2*v + 2*e)
    (error : 5*e ≤ 3*x) : 2*u-v < 11*x := by
  have h1 := pairs w x bound
  have h2 := mul_nonneg (show 0 ≤ (18:R) - (countW w) by grind)
      (show 0 ≤ 1002*x by grind)
  grind

-- Physical squaring in (20) closes x' = 100 x².
theorem squareStep (x y z : R)
    (positive : 0 < x) (small : 1100*x ≤ 1)
    (defect : 0 ≤ y) (upper : y ≤ 11*x)
    (square : 2*z*(1-y)^2 ≤ y^2) : z < 100*x^2 := by
  have h : 0 < x^2 := by have k := mul_pos positive positive; grind
  have h1 := mul_nonneg (show 0 ≤ 11*x-y by grind) (show 0 ≤ 11*x+y by grind)
  have h2 := mul_nonneg (show 0 ≤ 1-100*y by grind) (show 0 ≤ x^2 from sq_nonneg)
  have h3 : 0 ≤ (x*y)^2 := sq_nonneg
  by_cases bad : 0 ≤ z-100*x^2
  · have h4 := mul_nonneg bad (show 0 ≤ (1-y)^2 from sq_nonneg)
    grind
  grind

-- In (27) choose a probe -k*delta on each large block.
-- S is sum of squared deviations. C bounds the seam cost.
theorem sparse (C k S M : R)
    (nonneg : 0 ≤ S) (hp : 0 < k) (radius : 2*M*k ≤ 1)
    (trial : k*S ≤ C + M*k^2*S) : k*S ≤ 2*C := by
  have h := mul_nonneg (show 0 ≤ 1-2*M*k by grind)
      (mul_nonneg (show 0 ≤ k by grind) nonneg)
  grind

-- Final comparison on two complementary arcs. A is central, B exterior.
-- i,o account for the old and reset crossing terms in the line comparison.
-- r,t are the new and optimal crossing terms in the ring.
theorem repairs (A B i o r t a b cost loss : R)
    (line : A + i ≤ a + o)
    (center : o - i ≤ 2*cost)
    (outside : B ≤ b + cost)
    (seam : r ≤ t + cost)
    (gap : a + b + t + loss ≤ A + B + r) :
    loss ≤ 4*cost := by
  grind

#print axioms pairs
#print axioms cycle
#print axioms squareStep
#print axioms sparse
#print axioms repairs
end StudyDisorder
