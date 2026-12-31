import Std

/-! Algebraic replay of the four-frequency, order-two optimum.
    The analytic dual bound is in the manuscript. -/
namespace StudyShaping
open Lean.Grind

def taps {F : Type} [CommRing F] (z : F) :=
  1 + 2*z + 3*z^2 + 4*z^3 + 5*z^4 + 4*z^5 + 3*z^6 + 2*z^7 + z^8

def delayMoment {F : Type} [CommRing F] (z : F) :=
  2*z + 6*z^2 + 12*z^3 + 20*z^4 + 20*z^5 + 18*z^6 + 14*z^7 + 8*z^8

theorem factor {F : Type} [CommRing F] (z : F) :
    (z-1)^2*taps z = (z^5-1)^2 := by
  unfold taps
  grind

theorem cancel {F : Type} [CommRing F] (z : F)
    (root : 1 + z + z^2 + z^3 + z^4 = 0) :
    taps z = 0 ∧ delayMoment z = 0 := by
  have hv : taps z = (1 + z + z^2 + z^3 + z^4)^2 := by
    unfold taps
    grind
  have hd : delayMoment z =
      2*(1 + z + z^2 + z^3 + z^4)*(z + 2*z^2 + 3*z^3 + 4*z^4) := by
    unfold delayMoment
    grind
  rw [hv,hd,root]
  grind

-- All four nonconstant discrete Fourier coefficients vanishing means
-- each of the two folded vectors is constant. These equations pin down
-- the weights on the nine possible taps without a positivity hypothesis.
theorem unique (a b c d e f g h i : Rat)
    (mass : a+b+c+d+e+f+g+h+i = 25)
    (a0 : a+f=e) (b0 : b+g=e) (c0 : c+h=e) (d0 : d+i=e)
    (a1 : 5*f=4*e) (b1 : b+6*g=4*e) (c1 : 2*c+7*h=4*e) (d1 : 3*d+8*i=4*e) :
    a=1 ∧ b=2 ∧ c=3 ∧ d=4 ∧ e=5 ∧ f=4 ∧ g=3 ∧ h=2 ∧ i=1 := by
  grind

-- Every degree-two conjugate factor in the cut integral is positive.
theorem cut (r a b : Rat) (hb : 0 < b*b) :
    0 < r^2 + 2*a*r + a^2 + b^2 := by
  have hs : 0 ≤ (r+a)*(r+a) := by
    by_cases h : 0 ≤ r+a
    · exact Rat.mul_nonneg h h
    · have z : 0 ≤ -(r+a) := by grind
      have hn := Rat.mul_nonneg z z
      grind
  grind

#print axioms factor
#print axioms cancel
#print axioms unique
#print axioms cut
end StudyShaping
