import Std

namespace StudySheargap
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 1400000

variable {R : Type} [CommRing R]

-- All Fermat differences rescale under the common value and first
-- derivative conditions at the two image positions.
theorem delayScaling (s t p q v l b : R) :
    ((s-l*b)^2 - (2*l*p+(1-l)*s^2+2*v)) -
    ((t-l*b)^2 - (2*l*q+(1-l)*t^2+2*v))
    = l*((s-b)^2 - 2*p - ((t-b)^2 - 2*q)) := by grind

-- Linear combination of image and delay equations eliminating a free
-- change d in the source position. The three h's stand for c_i/s_i.
theorem eliminatePosition (v T d s t b1 b2 b3 h1 h2 h3 D : R)
    (h : h1+h2+h3 = t-s)
    (hD : D = v*T-(t-s)*d)
    (i1 : b1 = -h1*d) (i2 : b2 = -h2*d) (i3 : b3 = -h3*d) :
    D - b1 - b2 - b3 = v*T := by grind

-- Remove the rational flux coupling and separate the last nonzero
-- scaled-source coordinate. All identities are after clearing denominators.
theorem fluxRemainder (eta xi : R) :
    (1+eta)^2 - (1+xi) = (1+xi)*(2*eta-xi) + (eta-xi)^2 := by grind

theorem pivot (a b c alpha gamma u t : R) :
    let v := u-alpha*t-gamma*t^2
    a*(v+t)+b*v+c*t^2 =
      (a+b)*u + (a-alpha*(a+b))*t + (c-gamma*(a+b))*t^2 := by
  dsimp
  grind

-- For the normalized cost parameter q, V A' = -q M'. At q=0 this gives
-- V A'' = -M'. The next identity supplies the squared cusp coefficient.
theorem cuspBalance (V A M : R) (h : V*A = -M) :
    (-2*M*V)*A = 2*M^2 := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

theorem sq (x : R) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact mul_nonneg h h
  · have g : 0 ≤ -x := by grind
    have h' := mul_nonneg g g
    grind

-- The four pointwise majorants/minorants in centered coordinates
-- z_i=(i+1)x^i-1. All lower coordinates integrate to zero when
-- the corresponding moments are those of the uniform law.
theorem lowerTen (x : R) :
    0 ≤ 1 - 330*(2*x^1-1) + 4840*(3*x^2-1)
      - 37730*(4*x^3-1) + 173712*(5*x^4-1) - 501424*(6*x^5-1)
      + 932360*(7*x^6-1) - 1115730*(8*x^7-1) + 830060*(9*x^8-1)
      - 349272*(10*x^9-1) + 63504*(11*x^10-1) := by
  have h := sq (252*x^5 - 630*x^4 + 560*x^3 - 210*x^2 + 30*x - 1)
  grind

theorem upperTen (x : R) (hx : 0 ≤ x) (hy : 0 ≤ 1-x) :
    0 ≤ 5 + 825*(2*x^1-1) - 15950*(3*x^2-1)
      + 138600*(4*x^3-1) - 674520*(5*x^4-1) + 2009700*(6*x^5-1)
      - 3808200*(7*x^6-1) + 4608450*(8*x^7-1) - 3449600*(9*x^8-1)
      + 1455300*(10*x^9-1) - 264600*(11*x^10-1) := by
  have h := sq (210*x^4 - 420*x^3 + 280*x^2 - 70*x + 5)
  have h1 := mul_nonneg (mul_nonneg hx hy) h
  grind

theorem lowerNine (x : R) (hx : 0 ≤ x) :
    0 ≤ 1 + 125*(2*x^1-1) - 2000*(3*x^2-1)
      + 14250*(4*x^3-1) - 56000*(5*x^4-1) + 131600*(6*x^5-1)
      - 189600*(7*x^6-1) + 164150*(8*x^7-1) - 78400*(9*x^8-1)
      + 15876*(10*x^9-1) := by
  have h := sq (126*x^4 - 280*x^3 + 210*x^2 - 60*x + 5)
  have h1 := mul_nonneg hx h
  grind

theorem upperNine (x : R) (hy : 0 ≤ 1-x) :
    0 ≤ 1 - 245*(2*x^1-1) + 2920*(3*x^2-1)
      - 18310*(4*x^3-1) + 66752*(5*x^4-1) - 148960*(6*x^5-1)
      + 206320*(7*x^6-1) - 172970*(8*x^7-1) + 80360*(9*x^8-1)
      - 15876*(10*x^9-1) := by
  have h := sq (126*x^4 - 224*x^3 + 126*x^2 - 24*x + 1)
  have h1 := mul_nonneg hy h
  grind

#print axioms delayScaling
#print axioms eliminatePosition
#print axioms fluxRemainder
#print axioms pivot
#print axioms cuspBalance
#print axioms sq
#print axioms lowerTen
#print axioms upperTen
#print axioms lowerNine
#print axioms upperNine
end StudySheargap
