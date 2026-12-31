import Std

namespace StudyTolman
open Lean.Grind
set_option maxHeartbeats 2600000

variable {R : Type} [CommRing R]

-- First component for the stress S = |p|^2 I - p p^T.
-- The other two are cyclic permutations. The factors in the
-- second lemma are product-rule derivatives in x, y and z.
theorem stressKillsGradient (x y z : R) :
    ((x^2+y^2+z^2)-x^2)*x-x*y*y-x*z*z = 0 := by grind

theorem stressDivergence (x y z a b c d f : R) :
    (2*(x*a+y*b+z*c)-2*x*a) - (b*y+x*d) - (c*z+x*f)
    = a*x+b*y+c*z-(a+d+f)*x := by grind

-- For a radial profile, v = u', a = u'', b = u'/r.
-- Clearing r verifies both curvature terms in the radial energy.
theorem radialEnergy (r v a b t m g : R) (hb : r*b=v) :
    let d := (a-(a+b+b))*v
    r^2*(-2*t*g*v*d+m*g^2*d^2) =
      4*t*r*g*v^3+4*m*g^2*v^4 := by
  have hd : r*((a-(a+b+b))*v) = -(2*v^2) := by grind
  dsimp
  grind

-- Euler equation of the reduced functional. Here w is the derivative
-- of the bulk grand-density in u, and h the derivative of g in u.
theorem radialEquation (r v a t m g h w : R) :
    (2*r*v+r^2*a + 6*t*(g*v^2+r*h*v^3+2*r*g*v*a)
       + 8*m*(2*g*h*v^4+3*g^2*v^2*a))
      -(r^2*w+2*t*r*h*v^3+4*m*g*h*v^4)
     = (r^2+12*t*r*g*v+24*m*g^2*v^2)*a
       -(r^2*w-2*r*v-6*t*g*v^2-4*t*r*h*v^3-12*m*g*h*v^4) := by grind

-- With q = a*h+b*h^2+o(h^2), s1 and s2 are the two retained
-- coefficients. The hypotheses are the true bulk coefficients.
theorem sectorSum (r A B D a b : R)
    (ha : a*(1-r)=r)
    (hb : 2*(1-r)^3*b=r*(B-2*D*(1-r)^2)) :
    let s1 := 2*(r-1)*b+r*A*a^2+2*r*A*a
    let s2 := r*(A-2*D)
    (s1+s2)*(1-r)^2 = r*(A-B) := by
  have h2 : (a*(1-r))^2 = r^2 := by rw [ha]
  dsimp
  grind

-- Cubic expansion at the surface of tension, after clearing constants.
-- Replacing the dividing radius by another bounded distance away
-- changes the bulk-plus-surface energy only to second order in s.
theorem dividingSurface (p r s : R) :
    3*p*r*(r+s)^2 - 2*p*(r+s)^3 - p*r^3
    = -p*s^2*(3*r+2*s) := by grind

open Lean.Grind.OrderedRing
variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- Nonnegativity per coordinate after subtracting the planar term
-- and inserting the divergence. x is the shifted gradient component,
-- z the corresponding cutoff times stress divergence.
theorem calibration (x z t m : R) (large : t^2 ≤ m) :
    0 ≤ x^2-2*t*x*z+m*z^2 := by
  have q : 0 ≤ (x-t*z)*(x-t*z) := by
    by_cases h : 0 ≤ x-t*z
    · exact mul_nonneg h h
    · have g : 0 ≤ -(x-t*z) := by grind
      have b := mul_nonneg g g
      grind
  have zz : 0 ≤ z*z := by
    by_cases h : 0 ≤ z
    · exact mul_nonneg h h
    · have g : 0 ≤ -z := by grind
      have b := mul_nonneg g g
      grind
  have p := mul_nonneg (show 0 ≤ m-t^2 by grind) zz
  grind

-- Ratio bound after writing t=(A-2D)/C. A tolerance less than one
-- excludes t≥1 and leaves exactly the two displayed linear bounds.
theorem ratioInterval (t d : R) (hd : 0 ≤ d) (small : d < 1) :
    ((0 ≤ 1-t ∧ -d*(1-t) ≤ t ∧ t ≤ d*(1-t)) ∨
     (1-t ≤ 0 ∧ -d*(t-1) ≤ t ∧ t ≤ d*(t-1))) ↔
    (-d ≤ (1-d)*t ∧ (1+d)*t ≤ d) := by
  by_cases h : 0 ≤ 1-t
  · by_cases h' : 1-t ≤ 0
    · have ht : t = 1 := by grind
      rw [ht]
      grind
    · grind
  · have n := mul_nonneg (show 0 ≤ 1-d by grind) (show 0 ≤ t-1 by grind)
    have p := mul_nonneg hd (show 0 ≤ t-1 by grind)
    grind

#print axioms stressKillsGradient
#print axioms stressDivergence
#print axioms radialEnergy
#print axioms radialEquation
#print axioms sectorSum
#print axioms dividingSurface
#print axioms calibration
#print axioms ratioInterval
end StudyTolman
