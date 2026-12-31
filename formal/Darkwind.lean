import Std
namespace StudyDarkwind

/- Expand the first observable and eliminate the unknown halo coefficients
at four collinear annual/daily phase combinations. -/
def first {R : Type} [Lean.Grind.CommRing R] (q b e x : R) : R :=
  q*x^2+b*x+e

theorem sideband {R : Type} [Lean.Grind.CommRing R] (q b e A B : R) :
    first q b e (A+B) - first q b e (A-B) -
    first q b e (-A+B) + first q b e (-A-B) = 8*q*A*B := by
  unfold first
  grind

/- If |c| = R and the stream moves at a or r²a along the same unit
direction, the squared distances have ratio r² when ra=R.
The projected coordinate of c along the stream is x. -/
theorem sphericalWitness {R : Type} [Lean.Grind.CommRing R] (d a r x : R)
    (h : d*a=r) :
    (d*r)^2 - 2*(d*r)*x+r^2 = d^2*(a^2-2*a*x+r^2) := by grind

/- Centering the fourth distance moment leaves a known trace and
the five harmonic quadratic coefficients used by the replay. -/
theorem tensor {R : Type} [Lean.Grind.CommRing R]
    (a b c x y z : R) :
    (a*x+b*y+c*z)^2 - (a^2+b^2+c^2)*z^2 =
    a^2*(x^2-z^2)+b^2*(y^2-z^2)+
      2*(a*b*x*y+a*c*x*z+b*c*y*z) := by grind

theorem fourth {R : Type} [Lean.Grind.CommRing R] (u r p : R) :
    (u-2*p+r)^2-r^2+4*p*r-2*u*r=u^2-4*u*p+4*p^2 := by grind

#print axioms sideband
#print axioms sphericalWitness
#print axioms tensor
#print axioms fourth
end StudyDarkwind
