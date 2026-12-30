import Std

/- Polynomial and degree identities underlying the placement bounds.
   The spectral comparison and hitting-time arguments are in the paper. -/
namespace StudyTraps
open Lean.Grind
variable {R : Type} [CommRing R]

def p (u b a x : R) := u + b*x + a*x^2

-- Quadrature remainder at α=1 after multiplying by z²(z+1)(z−x).
theorem remainder (z x : R) :
    z^2*(z+1) - (z-x)*(z*(z+1)+(z+1)*x+x^2) = x^2*(x+1) := by
  grind

-- Here Q = N sum c_i², H = N cᵀ A c and J = N cᵀ A² c.
-- All factors multiplying Q−2d, H and J−dQ on the RHS are positive.
theorem residual (d u b a Q H J : R) :
    d^2*(u*Q - p u b a 1) + d*b*H + a*J -
      d^2*((2*d-2)*u + p u b a (-1)) =
    (d^2*u+d*a)*(Q-2*d)+d*b*H+a*(J-d*Q) := by
  unfold p
  grind

-- Spectrum of the centered code at the two interpolation nodes.
theorem interpolation (u b a : R) :
    p u b a 0 = u ∧ p u b a (-1) = u-b+a := by
  unfold p
  grind

-- The correction to the linear bound on each squared survivor degree.
theorem degree (d r : R) :
    (d-r)^2 - (d^2-(2*d-1)*r) = r*(r-1) := by
  grind

-- d m is the maximum total degree deficit, v the number of survivors.
theorem aggregate (d m W : R) :
    ((2*d-1)*m)*d^2 - (2*d-1)*W - ((2*d-1)*m)*d*(d-1) =
      (2*d-1)*(d*m-W) := by
  grind

#print axioms remainder
#print axioms residual
#print axioms interpolation
#print axioms degree
#print axioms aggregate
end StudyTraps
