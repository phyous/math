import Std
namespace StudyHelicity

/- In the Fourier frame with first axis along k and second axis
perpendicular, recover the two components of W k / |k|. -/
theorem first {R : Type} [Lean.Grind.CommRing R] (c A B C J : R) :
    (c^2*A-B+2*J*c*C)+(c^2*A-B-2*J*c*C) =
       2*((1+c^2)*A-(A+B)) := by grind

theorem second {R : Type} [Lean.Grind.CommRing R] (c A B C J : R) :
    (1+c^2)*((c^2*A-B+2*J*c*C)-(c^2*A-B-2*J*c*C)) =
      4*J*c*((1+c^2)*C) := by grind

/- Pair the tangent tensor with a normal derivative at an arc. -/
theorem normal {R : Type} [Lean.Grind.CommRing R] (c a x y : R)
    (h : x^2+y^2=1) :
    y^2*((1+c^2)*a*x^2-a)-2*x*y*((1+c^2)*a*x*y)
        +x^2*((1+c^2)*a*y^2-a) = -a := by grind

theorem loop {R : Type} [Lean.Grind.CommRing R] (u w : R)
    (hw : w^2 = 1-4*u) :
    (8*u^3*w)*(-w)-u*(8*u^2*(2*u-3*w^2))=16*u^3*(1-5*u) := by grind

theorem loopIntegral :
    16*((1:Rat)/140-5/630) = -4/315 := by decide +kernel

#print axioms first
#print axioms second
#print axioms normal
#print axioms loop
#print axioms loopIntegral
end StudyHelicity
