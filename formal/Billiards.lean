import Std
/-! The half-turn branch in (3). Set r = (3 - sqrt 5) / 2 so r² - 3r + 1 = 0.
The square identity proves the lower bound once 1 - x² and 3 - r are positive.
The geometric reduction to this branch is in the paper. -/
namespace TwoExits
open Lean.Grind
theorem square {R : Type} [CommRing R] (r x : R) (hr : r^2-3*r+1=0) :
    3-2*x - (3-r)*(1-x^2) = (3-r)*(x-r)^2 := by grind

theorem root {R : Type} [CommRing R] (s r : R) (hs : s^2=5) (h : 2*r=3-s)
    (h2 : ∀ x : R, 4*x=0 → x=0) : r^2-3*r+1=0 := by
  apply h2
  grind

def F (a : Rat) := (1/2-a/3)/(1-a^2)
def K (a : Rat) := (9/(1+a)^2+1/(1-a)^2)/96

theorem values : F 0 = 1/2 ∧ F (3/8) = 24/55 ∧ K (3/8) = 692/9075 ∧
    F (3/8) < 7/16 := by decide +kernel

-- Equation (15). Clearing the common N² denominator gives the third
-- forward difference of a quadratic in log N with step log 2.
theorem filter {R : Type} [CommRing R] (x h a b c : R) :
    let p := fun t => a + b*t + c*t^2
    p (x+3*h) - 3*p (x+2*h) + 3*p (x+h) - p x = 0 := by
  dsimp
  grind
#print axioms square
#print axioms root
#print axioms values
#print axioms filter
end TwoExits
