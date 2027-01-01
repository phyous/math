import Std

namespace StudyInduction
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2500000

variable {R : Type} [CommRing R]

-- One component of the symmetrized Fourier identity curl(NS)=induction(curl).
-- Wave vectors are p,q and their amplitudes u,v. The other components
-- follow by cyclic permutation. This is the non-viscous part of (10).
theorem pairedCurl (p q r a b c u v w x y z : R)
    (hp : p*u+q*v+r*w=0) (hq : a*x+b*y+c*z=0) :
    (q+b)*((u*a+v*b+w*c)*z+(x*p+y*q+z*r)*w)
      -(r+c)*((u*a+v*b+w*c)*y+(x*p+y*q+z*r)*v)
    = (u*a+v*b+w*c)*(b*z-c*y)+(x*p+y*q+z*r)*(q*w-r*v)
      - ((q*w-r*v)*a+(r*u-p*w)*b+(p*v-q*u)*c)*x
      - ((b*z-c*y)*p+(c*x-a*z)*q+(a*y-b*x)*r)*u := by
  have e : (p*u+q*v+r*w)*(b*z-c*y)=0 := by rw [hp]; grind
  have f : (a*x+b*y+c*z)*(q*w-r*v)=0 := by rw [hq]; grind
  grind

-- This is the critical cone of a two-dimensional real block. Here t
-- is its trace and d its determinant. The expression is the product
-- over the four ordered eigenvalue pairs, written using two formal roots.
theorem pairDetector (x y d t : R) (h : x*y=d) (k : x+y=t) :
    (1-x^2)*(1-y^2)*(1-x*y)^2=(1-d)^2*((1+d)^2-t^2) := by
  rw [← h, ← k]
  grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- n is the first coordinate vector. The lower right 2x2 block
-- has trace -s. This is the solenoidal gain used before (11).
theorem traceSaving (a b c d s : R) (h : a+d = -s) :
    s^2 ≤ 2*(a^2+b^2+c^2+d^2) := by
  have v : 0 ≤ (a-d)^2 := sq_nonneg
  have y : 0 ≤ b^2 := sq_nonneg
  have z : 0 ≤ c^2 := sq_nonneg
  have u : s = -(a+d) := by grind
  rw [u]
  grind

-- Weighted trace identity in the frame n = first axis.
-- The products w*t and W*T are transverse pairs.
omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem nullSplit (s w W t T a b c d p : R) :
    s^2 + 2*w*t + 2*W*T + a^2 + d^2 + 2*b*c
    + (p-2)*(s^2 + w*t + W*T)
    = (p-1)*s^2 + p*(w*t+W*T) + a^2 + d^2 + 2*b*c := by grind

theorem tangentBound (a b c d : R) : a^2+d^2+2*b*c ≤ a^2+b^2+c^2+d^2 := by
  have h : 0 ≤ (b-c)^2 := sq_nonneg
  grind

-- Exact completed square for one tangential pair after adding
-- the weighted divergence. Parameter e is positive in the application.
theorem transverse (e w t p l b : R) :
    4*e*((w-b*t)^2 + l*p*w*t) ≤
       4*e*((1+e)*w^2+b^2*t^2) + (2*b-p*l)^2*t^2 := by
  have h : 0 ≤ (2*e*w+(2*b-p*l)*t)^2 := sq_nonneg
  grind

-- Numerator controlling the sign of the ratio derivative.
omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem ratioPeak (x a d r : R) :
    4*a*(d+x) - 7*(a*x+r) = 4*a*d-7*r-3*a*x := by grind

-- The full optimization over dissipation in (11). Put x=H_p^(1/8).
-- The denominator-cleared form holds for all real parameters.
theorem dissipation (a e x : R) :
    8^8*e^7*(a*x^7-e*x^8) ≤ 7^7*a^8 := by
  have aux (u v : R) : 0 ≤ 7*u^8-8*v*u^7+v^8 := by
    have p : 0 ≤ (v^4-u^4)^2 := sq_nonneg
    have q : 0 ≤ (u^2*(v^2-u^2))^2 := sq_nonneg
    have r : 0 ≤ (u^3*(v-u))^2 := sq_nonneg
    grind
  have h := aux (8*e*x) (7*a)
  grind

-- Single step of (16)–(17) after normalization by the proposed factor.
-- e,l are the pre-step cone norms and E,L the post-step ones.
theorem coneAdvance (e l E L : R) (he : 0 < e) (hl : l ≤ e)
    (ha : 8*E ≥ 32*e-(e+l)) (hb : 8*L ≤ 2*l+(e+l)) :
    L < E ∧ 2*e < E := by grind

#print axioms pairedCurl
#print axioms pairDetector
#print axioms traceSaving
#print axioms nullSplit
#print axioms tangentBound
#print axioms transverse
#print axioms ratioPeak
#print axioms dissipation
#print axioms coneAdvance
end StudyInduction
