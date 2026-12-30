import Std
namespace StudyShearlayers

/- The two real directions of a layer, fast (c,s), slow (-s,c).
A delay multiplies the slow component by z. -/
def first {R : Type} [Lean.Grind.CommRing R] (c s z x y : R) : R :=
  c*(c*x+s*y) - s*z*(c*y-s*x)

def second {R : Type} [Lean.Grind.CommRing R] (c s z x y : R) : R :=
  s*(c*x+s*y) + c*z*(c*y-s*x)

theorem strip {R : Type} [Lean.Grind.CommRing R] (c s z x y : R)
    (h : s^2 = 1-c^2) :
    c*first c s z x y+s*second c s z x y = c*x+s*y ∧
    c*second c s z x y-s*first c s z x y = z*(c*y-s*x) := by
  unfold first second
  grind

theorem inverse {R : Type} [Lean.Grind.CommRing R] (c s x y : R)
    (h : s^2 = 1-c^2) :
    c*(c*x+s*y)-s*(c*y-s*x)=x ∧
    s*(c*x+s*y)+c*(c*y-s*x)=y := by grind

theorem cross {R : Type} [Lean.Grind.CommRing R] (a b x y u v : R) :
    a*x*(b*v)-a*y*(b*u)=a*b*(x*v-y*u) := by grind

/- Mirror stacks at ±45 degrees have doubled outputs
(1+z, 1-z), (1+z, z-1) for total slow phase z. -/
theorem alias {R : Type} [Lean.Grind.CommRing R] (z : R) :
    (1+z)*(z-1)-(1-z)*(1+z)=2*(z^2-1) := by grind

-- A=a+ib and B=c+id. The two intensities of A±iB give
-- twice the total intensity and twice the signed determinant gap.
theorem intensities {R : Type} [Lean.Grind.CommRing R] (a b c d : R) :
    ((a-d)^2+(b+c)^2)+((a+d)^2+(b-c)^2) = 2*(a^2+b^2+c^2+d^2) ∧
    ((a-d)^2+(b+c)^2)-((a+d)^2+(b-c)^2) = 4*(b*c-a*d) := by grind

#print axioms intensities
#print axioms strip
#print axioms inverse
#print axioms cross
#print axioms alias
end StudyShearlayers
