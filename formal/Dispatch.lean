import Std

namespace StudyDispatch
open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
  [Std.LawfulOrderLT R] [OrderedRing R]

theorem indices (j q e : Int) (hj : 3 ≤ j)
    (split : j+1 = 3*q+e) (lo : 0 ≤ e) (hi : e ≤ 2) :
    1 ≤ q ∧ (3 ≤ q+e ∨ j = 3 ∨ j = 5) := by
  omega

theorem comparison (a h z A B q e : R)
    (h1 : h ≤ z) (h2 : h ≤ a) (a1 : 1 ≤ a)
    (x : 2*a*h = 2*h+a) (y : 3*a = 2*h+2)
    (q1 : 1 ≤ q) (reg : 3 ≤ q+e)
    (greedy : 2*A ≤ h*(3*q+e-1)+2*(z-h))
    (opt : 2*q*z+e ≤ 2*B) :
    A+1 ≤ a*B := by
  have p := mul_nonneg (show 0 ≤ a by grind) (show 0 ≤ 2*B-2*q*z-e by grind)
  have f := mul_nonneg (show 0 ≤ a-1 by grind) (show 0 ≤ q-1 by grind)
  have g := mul_nonneg (show 0 ≤ a*q-1 by grind) (show 0 ≤ z-h by grind)
  have t := mul_nonneg (show 0 ≤ a-h by grind) (show 0 ≤ q+e-3 by grind)
  have u := congrArg (fun w : R => w*q) x
  grind

theorem exceptional (a h z A B : R)
    (hz : h ≤ z) (ha : 3 ≤ 2*a) (x : 2*a*h = 2*h+a)
    (lower : (2*A ≤ 2*z+1 ∧ 2*z+1 ≤ 2*B) ∨ (2*A ≤ 4*z+1 ∧ 2*z ≤ B)) :
    A+1 ≤ a*B := by
  have p := mul_nonneg (show 0 ≤ a-1 by grind) (show 0 ≤ z-h by grind)
  rcases lower with v|v
  · have j := mul_nonneg (show 0 ≤ a by grind) (show 0 ≤ 2*B-2*z-1 by grind)
    grind
  · have j := mul_nonneg (show 0 ≤ a by grind) (show 0 ≤ B-2*z by grind)
    grind

/- In the branch U > 0 the completed large light jobs
   and all preceding heavy work fit the unit deadline. -/
theorem finished (a h v K H r U m A : R)
    (early : H+U ≤ v) (length : h*m ≥ (1-a+h)*U)
    (heavy : H ≤ h*r) (mix : 0 ≤ a-h) (mix' : a-h ≤ 1)
    (bounds : A ≤ H+U+h*(K-r-m)) :
    A ≤ h*K+(a-h)*v-(a-h)*h*r := by
  have p := mul_nonneg mix (show 0 ≤ v-H-U by grind)
  have t := mul_nonneg (show 0 ≤ 1-a+h by grind) (show 0 ≤ h*r-H by grind)
  grind

theorem heavyGap (a h v K r A : R) (h1 : 4 ≤ 3*h)
    (mix : 1 ≤ 5*(a-h))
    (r1 : 3 ≤ 2*r) (r2 : r ≤ K)
    (finalJob : a*v < A+1)
    (branches : A ≤ h*K ∨ A ≤ h*K+(a-h)*v-(a-h)*h*r) :
    2*v < 2*K+1 := by
  by_cases d : 2*v < 2*K+1
  · exact d
  have dh : 0 ≤ 2*v-2*K-1 := by grind
  have p := mul_nonneg (show 0 ≤ h by grind) dh
  have t := mul_nonneg (show 0 ≤ a by grind) dh
  have n := mul_nonneg (show 0 ≤ 5*(a-h)-1 by grind) (show 0 ≤ K by grind)
  have s := mul_nonneg (show 0 ≤ 3*h-4 by grind) (show 0 ≤ r by grind)
  have o := mul_nonneg (show 0 ≤ 5*(a-h)-1 by grind) (show 0 ≤ h*r by grind)
  grind

#print axioms indices
#print axioms comparison
#print axioms exceptional
#print axioms finished
#print axioms heavyGap

end StudyDispatch
