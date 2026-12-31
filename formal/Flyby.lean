import Std
namespace StudyFlyby

variable {R : Type} [Lean.Grind.CommRing R]

def P (e x y : R) := (x^2+y^2-e*x)^2-(x^2+y^2)
def H (e x y z : R) :=
  120*z*P e x y - 20*z^3*(16*(x^2+y^2)-16*e*x+2*e^2-4)+64*z^5

theorem curve (e c s g : R) (h : c^2+s^2=1) (k : g=1+e*c) :
    P e (g*c) (g*s) = 0 := by
  unfold P
  grind

theorem rotation (e c d s g : R) (h : d^2+s^2=1) (k : g=1+e*c) :
    P e (g*d) (g*s) = g^2 * ((1+e*(c-d))^2-1) := by
  unfold P
  grind

/- For total degree at most five the quartic-corrected centered difference
   equals twelve times the second derivative. -/
def stencil (f : R → R) := -f 2+16*f 1-30*f 0+16*f (-1)-f (-2)

set_option maxHeartbeats 1500000 in
theorem harmonic (e x y z : R) :
    stencil (fun t => H e (x+t) y z) + stencil (fun t => H e x (y+t) z) +
    stencil (fun t => H e x y (z+t)) = 0 := by
  unfold stencil H P
  grind

theorem smallTurn :
    (((1:Rat)/100)*(2+3/2/100)/(2+3/2))^5 < 64/10^13 := by decide +kernel

#print axioms curve
#print axioms rotation
#print axioms harmonic
#print axioms smallTurn
end StudyFlyby
