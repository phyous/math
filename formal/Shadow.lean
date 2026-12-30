import Std

/- Polynomial part of the Wronskian proof for the quadratic stellar law.
   F = 3 F_d, G = 2 G_d, A = a K, C = c K in the paper. -/
namespace StudyShadow
theorem wronskianFactor {R : Type} [Lean.Grind.CommRing R] (n A b C r : R) :
    8 * (n-1) *
      ((3*A+6*(n-1)*b*r+3*(2*n-1)*C*r^2) * (b+2*C*r)
      - (3*A*r+3*(n-1)*b*r^2+(2*n-1)*C*r^3) * (2*C)
      - 3*A*b)
    = r * (3 * (4*(n-1)*b+(4*n-3)*C*r)^2
           + (4*n-1)*(4*n-5)*(C*r)^2) := by grind

def K : Nat → Rat
| 0 => 1
| d+1 => K d * (2*(d:Rat)+3)/(2*(d:Rat)+2)

def margin (n : Nat) : Rat := 6*((n:Rat)-1) - (2*(n:Rat)-1)*K (n-2)

theorem margins :
    margin 2 > 0 ∧ margin 3 > 0 ∧ margin 4 > 0 ∧ margin 5 > 0 ∧
    margin 6 > 0 ∧ margin 7 = 207/256 ∧ margin 8 < 0 := by decide +kernel

-- The change from v^j to powers of u with v=1-9u/8 uses binomial
-- expansion. This identity checks the squared-root center and interval.
theorem rescale {R : Type} [Lean.Grind.CommRing R] (x y u : R) (h : 16*x^2 = 9*u) :
    16*(1-x^2-y^2) = 8+(8-9*u-16*y^2) := by grind

#print axioms wronskianFactor
#print axioms margins
#print axioms rescale
end StudyShadow
