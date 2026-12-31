import Std
namespace StudyHyperhole

theorem denominator {R : Type} [Lean.Grind.CommRing R] (h x : R) :
    3*(h-x^2+(1-h)*x^3) - (3*h-1)*(1-x^3) =
       (1-x)^2*(1+2*x) := by grind

theorem horizon {R : Type} [Lean.Grind.CommRing R] (h z : R) :
    h-(1-z)^2+(1-h)*(1-z)^3 =
      z*((3*h-1)+(2-3*h)*z+(h-1)*z^2) := by grind

theorem monotonicity {R : Type} [Lean.Grind.CommRing R] (h k x L p u : R) :
    (h-x^2+(1-h)*x^3)*p^2+(L+(h-1)*x)*u^2 -
      ((k-x^2+(1-k)*x^3)*p^2+(L+(k-1)*x)*u^2) =
      (h-k)*((1-x^3)*p^2+x*u^2) := by grind

/- Pointwise square identity for φ = u w, with p = u', q = w'.
The cross terms complete the boundary derivative (D u' u w²)'. -/
theorem groundState {R : Type} [Lean.Grind.CommRing R] (D V u w p q : R) :
    D*(p*w+u*q)^2+V*(u*w)^2 =
      D*u^2*q^2+(V*u^2+D*p^2)*w^2+2*D*p*u*w*q := by grind

theorem knownBound :
    (1:Rat)/4-(7/64)^2=975/4096 ∧
    (1:Rat)/4 + (49/100-1)/2= -1/200 := by decide +kernel

#print axioms denominator
#print axioms horizon
#print axioms monotonicity
#print axioms groundState
#print axioms knownBound
end StudyHyperhole
