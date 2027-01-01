import Std

namespace StudyCurvature
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 1200000

variable {R : Type} [CommRing R]
variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

private theorem sq (x : R) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact mul_nonneg h h
  · have g : 0 ≤ -x := by grind
    have h' := mul_nonneg g g
    grind

-- Finite-cutoff Newton induction. At step j take x = r^(ν 2^j),
-- H = r^B and t = exp(-Kσ_j). Both terms of the mixed recursion
-- fit the next target if the two scaled growth bounds hold.
theorem truncatedStep (A H x t e f : R)
    (ha : 0 ≤ A) (hh : 0 ≤ H) (hx : 0 ≤ x)
    (ht : 0 ≤ t) (he : 0 ≤ e) (he' : e ≤ H*x)
    (h1 : 2*A*H ≤ 1) (h2 : 2*A*t ≤ x)
    (h : f ≤ A*(e^2+t*e)) : f ≤ H*x^2 := by
  have h0 := mul_nonneg hh hx
  have l := mul_nonneg ha (mul_nonneg (show 0 ≤ H*x-e by grind)
    (show 0 ≤ H*x+e+t by grind))
  have m := mul_nonneg (mul_nonneg h0 hx) (show 0 ≤ 1-2*A*H by grind)
  have n := mul_nonneg h0 (show 0 ≤ x-2*A*t by grind)
  grind

-- Full-frequency iteration. Use M_j = A_j Q, M_{j+1} A_j = M_j².
theorem fullStep (A M N x e f : R)
    (hm : 0 ≤ M) (hn : 0 ≤ N) (he : 0 ≤ e)
    (h : M*e ≤ x) (hp : N*A = M^2)
    (hf : f ≤ A*e^2) : N*f ≤ x^2 := by
  have h0 := mul_nonneg hm he
  have h1 := mul_nonneg (show 0 ≤ x-M*e by grind) (show 0 ≤ x+M*e by grind)
  have h2 := mul_nonneg hn (show 0 ≤ A*e^2-f by grind)
  have heq : N*A*e^2 = M^2*e^2 := by rw [hp]
  grind

-- x+iy is z times the diffusion symbol, d its disk center.
-- This bound controls the complex resolvent on the whole Cauchy disk.
theorem resolventDisk (x y d b : R)
    (h : 4*((x-d)^2+y^2) ≤ d^2) :
    d^2+b^2 ≤ 6*(x^2+(y+b)^2) := by
  have h1 := sq (2*x-d)
  have h2 := sq x
  have h3 := sq (2*b+2*y)
  have h4 := sq (b+2*y)
  have h5 := sq y
  grind

-- Exclusion of one resonance. An angular map with a divided-difference
-- lower bound m cannot stay in a strip for longer than 2γ/(k m).
theorem excludedSpan (m u v a b k n g : R)
    (hk : 0 ≤ k) (hl : m*(v-u) ≤ b-a)
    (hu : -g ≤ k*a+n) (hv : k*b+n ≤ g) :
    k*m*(v-u) ≤ 2*g := by
  have h := mul_nonneg hk (show 0 ≤ b-a-m*(v-u) by grind)
  grind

-- W = H² and p is the polynomial expression F in the certificate.
-- If Y = p/W is nonnegative, bound the unsquared residual by the
-- polynomial residual, including both signs without taking roots.
theorem residualBound (H W p Y E : R) (hH : 1 ≤ H) (hY : 0 ≤ Y)
    (hw : W = H^2) (hp : p = W*Y)
    (hl : -E ≤ W^3-p^2) (hu : W^3-p^2 ≤ E) :
    -E ≤ H-Y ∧ H-Y ≤ E := by
  have hf : W^3-p^2 = (H-Y)*((H+Y)*W^2) := by rw [hp,hw]; grind
  have ha := mul_nonneg (show 0 ≤ H-1 by grind) (show 0 ≤ H+1 by grind)
  have hb := mul_nonneg (show 0 ≤ W-1 by grind) (show 0 ≤ W+1 by grind)
  have hc := mul_nonneg (show 0 ≤ H+Y-1 by grind) (show 0 ≤ W^2-1 by grind)
  have hd : 0 ≤ (H+Y)*W^2-1 := by grind
  by_cases h : H ≤ Y
  · have h' := mul_nonneg (show 0 ≤ Y-H by grind) hd
    grind
  · have h' := mul_nonneg (show 0 ≤ H-Y by grind) hd
    grind

#print axioms truncatedStep
#print axioms fullStep
#print axioms resolventDisk
#print axioms excludedSpan
#print axioms residualBound
end StudyCurvature
