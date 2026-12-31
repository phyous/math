import Std
namespace StudyPlasma

/- On a three-branch band the boundaries are a < b < c. Write
s = a+c-b, p*b = a*c and q = a²+c²-b². -/
theorem gap {R : Type} [Lean.Grind.CommRing R] (a b c p : R)
    (h : p*b=a*c) :
    b*(a+c-b-p)=(b-a)*(c-b) := by grind

theorem recover {R : Type} [Lean.Grind.CommRing R] (a b c p : R)
    (h : p*b=a*c) :
    a^2+c^2-b^2 - (a+c-b)^2 = 2*(a+c-b-p)*b := by grind

theorem separate {R : Type} [Lean.Grind.CommRing R] (a b c A B C p : R)
    (h : p*b=a*c) (k : p*B=A*C) (s : A+C-B=a+c-b) :
    (A^2+C^2-B^2)-(a^2+c^2-b^2)=2*(a+c-b-p)*(B-b) := by grind

theorem moment2 {R : Type} [Lean.Grind.CommRing R] (u x : R) :
    (u-x)^2+2*x*(u-x)+x^2=u^2 ∧ u*(u-x)+u*x=u^2 := by grind

theorem determinant {R : Type} [Lean.Grind.CommRing R] (a b c : R) :
    (b*c^2-c*b^2)-(a*c^2-c*a^2)+(a*b^2-b*a^2)
      =(b-a)*(c-a)*(c-b) := by grind

#print axioms gap
#print axioms recover
#print axioms separate
#print axioms moment2
#print axioms determinant
end StudyPlasma
